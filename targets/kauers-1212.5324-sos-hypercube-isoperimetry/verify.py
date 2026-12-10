"""Exact rational verification suite for PROOF.md.

Verifies every matrix identity, spectral bound, polynomial SoS identity,
Schrijver theta' Krawtchouk spectrum, and rational Lukacs certificate in
`targets/kauers-1212.5324-sos-hypercube-isoperimetry/PROOF.md` using pure
stdlib exact integer / `fractions.Fraction` arithmetic (no float, no complex,
no `/` division operator, no negative exponents, no random).
"""

from fractions import Fraction
from math import comb, factorial


# ---------------------------------------------------------------------------
# Exact rational helpers (avoiding ast.Div '/' and negative ast.Pow)
# ---------------------------------------------------------------------------

def q(num, den=1):
    """Construct exact Fraction(num, den) from integers."""
    return Fraction(num, den)


def qinv(x):
    """Exact multiplicative inverse of nonzero Fraction x."""
    assert x != 0, "Division by zero"
    return Fraction(x.denominator, x.numerator)


def qdiv(a, b):
    """Exact quotient a / b of Fractions (or ints) without using `/`."""
    fa = Fraction(a)
    fb = Fraction(b)
    assert fb != 0, "Division by zero"
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def qpow(x, k):
    """Exact nonnegative integer power x**k."""
    assert isinstance(k, int) and k >= 0
    res = Fraction(1)
    base = Fraction(x)
    exp = k
    while exp > 0:
        if exp & 1:
            res = res * base
        base = base * base
        exp >>= 1
    return res


def hamming(x, y):
    return (x ^ y).bit_count()


def popcount(x):
    return x.bit_count()


def chi(S, x):
    """Walsh-Fourier character chi_S(x) on {0,1}^n identified with {-1,+1}^n."""
    return -1 if ((S & x).bit_count() & 1) else 1


def cheb_eval(r, val):
    """Exact evaluation of Chebyshev polynomial T_r(val) over Fraction."""
    if r == 0:
        return Fraction(1)
    if r == 1:
        return Fraction(val)
    t_prev = Fraction(1)
    t_curr = Fraction(val)
    for _ in range(2, r + 1):
        t_prev, t_curr = t_curr, 2 * val * t_curr - t_prev
    return t_curr


def krawtchouk(j, k, n):
    """Exact Krawtchouk polynomial K_j(k; n) = sum_i (-1)^i C(k,i) C(n-k,j-i)."""
    total = 0
    for i in range(j + 1):
        if i <= k and (j - i) <= (n - k):
            term = comb(k, i) * comb(n - k, j - i)
            if i & 1:
                total -= term
            else:
                total += term
    return total


# ---------------------------------------------------------------------------
# Sparse multivariate polynomial arithmetic over Fraction
# A polynomial is dict[tuple[int, ...], Fraction] mapping exponent tuples -> coeff.
# ---------------------------------------------------------------------------

def poly_clean(p):
    return {e: c for e, c in p.items() if c != 0}


def poly_add(p, r):
    out = dict(p)
    for e, c in r.items():
        out[e] = out.get(e, Fraction(0)) + c
    return poly_clean(out)


def poly_sub(p, r):
    out = dict(p)
    for e, c in r.items():
        out[e] = out.get(e, Fraction(0)) - c
    return poly_clean(out)


def poly_scale(p, s):
    fs = Fraction(s)
    if fs == 0:
        return {}
    return {e: c * fs for e, c in p.items() if c != 0}


def poly_mul(p, r):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in r.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            out[e] = out.get(e, Fraction(0)) + c1 * c2
    return poly_clean(out)


def poly_pow(p, k, nvars):
    assert isinstance(k, int) and k >= 0
    res = {(0,) * nvars: Fraction(1)}
    base = p
    exp = k
    while exp > 0:
        if exp & 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        exp >>= 1
    return res


def poly_const(c, nvars):
    fc = Fraction(c)
    return {} if fc == 0 else {(0,) * nvars: fc}


def poly_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): Fraction(1)}


def poly_deg(p):
    if not p:
        return -1
    return max(sum(e) for e in p.keys())


# ---------------------------------------------------------------------------
# Exact Q(sqrt(n)) arithmetic for Lemma 2.1(4): elements (a, b) = a + b*sqrt(n)
# ---------------------------------------------------------------------------

def qsqrt_mul(x, y, n):
    a, b = x
    c, d = y
    return (a * c + b * d * n, a * d + b * c)


def qsqrt_pow(x, r, n):
    res = (Fraction(1), Fraction(0))
    base = x
    exp = r
    while exp > 0:
        if exp & 1:
            res = qsqrt_mul(res, base, n)
        base = qsqrt_mul(base, base, n)
        exp >>= 1
    return res


# ---------------------------------------------------------------------------
# Exact Chebyshev matrix builder on Q_n
# ---------------------------------------------------------------------------

def matmul(X, Y):
    N = len(X)
    return [[sum(X[i][k] * Y[k][j] for k in range(N)) for j in range(N)] for i in range(N)]


def build_cheb_matrices(n):
    """Return list [M^{(n,0)}, ..., M^{(n,n-1)}] over exact Fraction."""
    N = 1 << n
    inv_nm1 = q(1, n - 1)
    B = [
        [
            inv_nm1 if (hamming(x, y) == 1 or x == y) else Fraction(0)
            for y in range(N)
        ]
        for x in range(N)
    ]
    T0 = [[Fraction(1) if i == j else Fraction(0) for j in range(N)] for i in range(N)]
    mats = [T0]
    if n >= 2:
        mats.append(B)
    for _ in range(2, n):
        BM = matmul(B, mats[-1])
        T_next = [
            [2 * BM[i][j] - mats[-2][i][j] for j in range(N)]
            for i in range(N)
        ]
        mats.append(T_next)
    return mats


# ---------------------------------------------------------------------------
# Suite 1: Lemma 2.1 (Chebyshev Operator on Q_n)
# ---------------------------------------------------------------------------

def verify_suite_1_lemma21():
    print("Suite 1: Verifying Lemma 2.1 (Chebyshev operator M^{(n,r)} on Q_n)...")
    for n in (2, 3, 4, 5):
        N = 1 << n
        mats = build_cheb_matrices(n)
        for r in range(n):
            M = mats[r]
            lams = [cheb_eval(r, q(n + 1 - 2 * k, n - 1)) for k in range(n + 1)]
            # (1) Symmetry & distance support
            for x in range(N):
                for y in range(N):
                    assert M[x][y] == M[y][x]
                    if hamming(x, y) > r:
                        assert M[x][y] == 0
            # (2) Exact Walsh-Fourier eigenbasis
            for S in range(N):
                lam_S = lams[popcount(S)]
                for x in range(N):
                    lhs = sum(M[x][y] * chi(S, y) for y in range(N))
                    rhs = lam_S * chi(S, x)
                    assert lhs == rhs
            # (3) Non-constant eigenvalue bound
            for k in range(1, n + 1):
                assert -1 <= lams[k] <= 1
            # (4) Principal eigenvalue >= 1
            lam0 = lams[0]
            assert lam0 >= 1
            # (5) Diagonal entries & exact bounds (2.3)
            M00 = q(1, N) * sum(comb(n, k) * lams[k] for k in range(n + 1))
            for x in range(N):
                assert M[x][x] == M00
            assert q(1, N) * (lam0 + 1) - 1 <= M00 <= 1 + q(1, N) * (lam0 - 1)
            assert M00 < 1 + q(1, N) * lam0
            assert M00 + 1 >= q(1, N) * (lam0 + 1) > 0

    # Exact Q(sqrt(n)) verification of (2.1) and z_n = (sqrt(n)+1)/(sqrt(n)-1)
    # Note: (sqrt(n)+1)/(sqrt(n)-1) = (n+1)/(n-1) + (2/(n-1))*sqrt(n),
    #       (sqrt(n)-1)/(sqrt(n)+1) = (n+1)/(n-1) - (2/(n-1))*sqrt(n).
    for n in range(2, 21):
        z = (q(n + 1, n - 1), q(2, n - 1))
        z_inv = (q(n + 1, n - 1), q(-2, n - 1))
        assert qsqrt_mul(z, z_inv, n) == (Fraction(1), Fraction(0))
        for r in range(n + 1):
            zr = qsqrt_pow(z, r, n)
            zmr = qsqrt_pow(z_inv, r, n)
            avg_a = q(1, 2) * (zr[0] + zmr[0])
            avg_b = q(1, 2) * (zr[1] + zmr[1])
            lam0 = cheb_eval(r, q(n + 1, n - 1))
            assert avg_b == 0 and avg_a == lam0
            # Verify strict bound (2.2): lam0 > (1/2) * exp(2*r/sqrt(n))
            # Using exact rational upper bound on sqrt(n) -> lower bound on 1/sqrt(n) not needed:
            # Wait: to verify lam0 > (1/2)*exp(2*r/sqrt(n)), we need an UPPER bound on exp(2*r/sqrt(n)),
            # hence a LOWER bound s_lo <= sqrt(n) so u_hi = 2*r / s_lo >= 2*r / sqrt(n)!
            # Compute rational s_lo <= sqrt(n) with s_lo^2 <= n using Newton from integer root.
            # Multiply n by 10^12 so isqrt gives 6 digits of accuracy:
            scale = 1000000
            # Find largest integer t with t^2 <= n * scale^2 via binary search (exact int)
            target = n * scale * scale
            lo_i, hi_i = 1, target
            while lo_i < hi_i:
                mid = (lo_i + hi_i + 1) >> 1
                if mid * mid <= target:
                    lo_i = mid
                else:
                    hi_i = mid - 1
            s_lo = q(lo_i, scale)
            assert s_lo * s_lo <= n
            u_hi = qdiv(2 * r, s_lo)  # u_hi >= 2*r / sqrt(n)
            # Upper bound exp(u_hi) via Taylor series to order K > 2*u_hi + 10:
            # For K > u_hi, remainder sum_{j>=K} u^j/j! <= (u^K/K!) * (1 / (1 - u/K)).
            K = max(20, 2 * (2 * r + 2) + 10)
            exp_hi = Fraction(0)
            term = Fraction(1)
            for j in range(K):
                exp_hi += term
                term = qdiv(term * u_hi, j + 1)
            rem = qdiv(term, Fraction(1) - qdiv(u_hi, K))
            exp_hi += rem
            assert lam0 > q(1, 2) * exp_hi
    print("  Suite 1 PASS (Lemma 2.1 exact on Q_2..Q_5 + Q(sqrt(n)) closed form & exp bound on n=2..20).")


# ---------------------------------------------------------------------------
# Suite 2: Theorem 1 (Degree-2 SoS Hypercube Vertex Isoperimetry)
# ---------------------------------------------------------------------------

def verify_suite_2_theorem1():
    print("Suite 2: Verifying Theorem 1 (exact degree-2 polynomial identities (3.1)-(3.4))...")
    for n in (2, 3, 4, 5):
        N = 1 << n
        mats = build_cheb_matrices(n)
        # Precompute exact integer sum_{S!=0} chi_S(z) for all z in 0..N-1 (note chi_S(x)*chi_S(y) = chi_S(x^y))
        sum_chi_nz = [sum(chi(S, z) for S in range(1, N)) for z in range(N)]
        for d in range(1, n + 1):
            r = d - 1
            M = mats[r]
            lams = [cheb_eval(r, q(n + 1 - 2 * k, n - 1)) for k in range(n + 1)]
            lam0 = lams[0]
            for k in range(1, n + 1):
                assert 0 <= abs(lams[k]) <= 1
            sum_lam_chi = [
                sum(lams[popcount(S)] * chi(S, z) for S in range(1, N))
                for z in range(N)
            ]
            for t in (q(1, 3), q(1, 1), q(5, 2)):
                inv_t = qinv(t)
                for x in range(N):
                    for y in range(N):
                        z = x ^ y
                        # Coeff of a_x a_y
                        c_Q_aa = q(1, 2) * t * q(sum_chi_nz[z], N * N)
                        c_bool_aa = q(1, 2 * N) * t if x == y else Fraction(0)
                        assert c_Q_aa - c_bool_aa == -q(1, 2 * N * N) * t

                        # Coeff of b_x b_y
                        c_Q_bb = q(1, 2) * inv_t * q(sum_chi_nz[z], N * N)
                        c_bool_bb = q(1, 2 * N) * inv_t if x == y else Fraction(0)
                        assert c_Q_bb - c_bool_bb == -q(1, 2 * N * N) * inv_t

                        # Coeff of a_x b_y
                        c_Q_ab = q(1, N * N) * sum_lam_chi[z]
                        c_ax_ab = q(1, N) * M[x][y] if hamming(x, y) < d else Fraction(0)
                        assert c_Q_ab - c_ax_ab == -q(1, N * N) * lam0

    # Symbolic verification in Q[u, v] of (3.2) and (3.3) for all n=2..10, d=1..n
    u = poly_var(0, 2)
    v = poly_var(1, 2)
    one = poly_const(1, 2)
    half = poly_const(q(1, 2), 2)
    u_1mu = poly_mul(u, poly_sub(one, u))
    v_1mv = poly_mul(v, poly_sub(one, v))
    uv = poly_mul(u, v)
    upv = poly_add(u, v)
    umv = poly_sub(u, v)

    for n in range(2, 11):
        for d in range(1, n + 1):
            lam0 = cheb_eval(d - 1, q(n + 1, n - 1))
            H = poly_sub(
                poly_add(poly_scale(u_1mu, q(1, 2)), poly_scale(v_1mv, q(1, 2))),
                poly_scale(uv, lam0),
            )
            # Universal bound (3.2): 1/(4*lam0) - uv
            lhs_univ = poly_sub(poly_const(qdiv(1, 4 * lam0), 2), uv)
            rhs_univ = poly_add(
                poly_scale(H, qinv(lam0)),
                poly_scale(
                    poly_add(poly_pow(poly_sub(u, half), 2, 2), poly_pow(poly_sub(v, half), 2, 2)),
                    qdiv(1, 2 * lam0),
                ),
            )
            assert lhs_univ == rhs_univ

            # Tightened bound for lam0 > 1: 1/(8*(lam0 - 1)) - uv
            if lam0 > 1:
                lhs_hi = poly_sub(poly_const(qdiv(1, 8 * (lam0 - 1)), 2), uv)
                rhs_hi = poly_add(
                    poly_scale(H, qinv(lam0 - 1)),
                    poly_scale(poly_pow(poly_sub(upv, half), 2, 2), qdiv(1, 2 * (lam0 - 1))),
                )
                assert lhs_hi == rhs_hi

            # Tightened bound for 1 <= lam0 <= 3: 1/(lam0 + 1)^2 - uv
            if 1 <= lam0 <= 3:
                lhs_lo = poly_sub(poly_const(qdiv(1, (lam0 + 1) * (lam0 + 1)), 2), uv)
                c_shift = poly_const(qdiv(2, lam0 + 1), 2)
                inner = poly_add(
                    H,
                    poly_add(
                        poly_scale(poly_pow(poly_sub(upv, c_shift), 2, 2), qdiv(lam0 + 1, 8)),
                        poly_scale(poly_pow(umv, 2, 2), qdiv(3 - lam0, 8)),
                    ),
                )
                rhs_lo = poly_scale(inner, qdiv(2, lam0 + 1))
                assert lhs_lo == rhs_lo
    print("  Suite 2 PASS (Theorem 1 exact degree-2 SoS identities (3.1)-(3.4) verified).")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 2 (Degree-4 SoS Chung-Grigor'yan-Yau Bound)
# ---------------------------------------------------------------------------

def verify_suite_3_theorem2():
    print("Suite 3: Verifying Theorem 2 (exact degree-4 SoS identities (4.1)-(4.4))...")
    # 1. Full symbolic degree-4 expansion of (4.3) and (4.4) directly in Q[a_0..a_3, b_0..b_3] for n=2
    n = 2
    N = 1 << n
    nvars = 2 * N
    a_vars = [poly_var(i, nvars) for i in range(N)]
    b_vars = [poly_var(N + i, nvars) for i in range(N)]
    one = poly_const(1, nvars)
    mats = build_cheb_matrices(n)

    ahat = []
    bhat = []
    for S in range(N):
        pa = {}
        pb = {}
        for x in range(N):
            c = q(chi(S, x), N)
            pa = poly_add(pa, poly_scale(a_vars[x], c))
            pb = poly_add(pb, poly_scale(b_vars[x], c))
        ahat.append(pa)
        bhat.append(pb)

    u = ahat[0]
    v = bhat[0]
    Ea = {}
    Eb = {}
    for x in range(N):
        Ea = poly_add(Ea, poly_scale(poly_sub(poly_mul(a_vars[x], a_vars[x]), a_vars[x]), q(1, N)))
        Eb = poly_add(Eb, poly_scale(poly_sub(poly_mul(b_vars[x], b_vars[x]), b_vars[x]), q(1, N)))

    u_1mu = poly_mul(u, poly_sub(one, u))
    v_1mv = poly_mul(v, poly_sub(one, v))

    for d in range(1, n + 1):
        r = d - 1
        M = mats[r]
        lams = [cheb_eval(r, q(n + 1 - 2 * k, n - 1)) for k in range(n + 1)]
        lam0 = lams[0]

        X = {}
        for S in range(1, N):
            X = poly_add(X, poly_scale(poly_mul(ahat[S], bhat[S]), lams[popcount(S)]))
        Y = poly_scale(poly_mul(u, v), lam0)
        R = {}
        for x in range(N):
            for y in range(N):
                if hamming(x, y) < d and M[x][y] != 0:
                    R = poly_add(R, poly_scale(poly_mul(a_vars[x], b_vars[y]), q(1, N) * M[x][y]))
        assert R == poly_add(X, Y)

        U4 = {}
        for S in range(1, N):
            lS = lams[popcount(S)]
            for T in range(S + 1, N):
                lT = lams[popcount(T)]
                diff = poly_sub(
                    poly_scale(poly_mul(ahat[S], bhat[T]), lS),
                    poly_scale(poly_mul(ahat[T], bhat[S]), lT),
                )
                U4 = poly_add(U4, poly_mul(diff, diff))
        for S in range(1, N):
            wS = Fraction(1) - lams[popcount(S)] * lams[popcount(S)]
            assert wS >= 0
            if wS != 0:
                for T in range(1, N):
                    prod_ST = poly_mul(ahat[S], bhat[T])
                    U4 = poly_add(U4, poly_scale(poly_mul(prod_ST, prod_ST), wS))
        assert poly_deg(U4) <= 4

        F_lhs = poly_sub(poly_mul(u_1mu, v_1mv), poly_mul(Y, Y))
        F_rhs = poly_sub(
            poly_sub(
                poly_add(U4, poly_mul(R, poly_sub(X, Y))),
                poly_mul(Ea, poly_add(v_1mv, Eb)),
            ),
            poly_mul(Eb, u_1mu),
        )
        assert F_lhs == F_rhs

        sum_u_bT2 = {}
        sum_v_aS2 = {}
        for S in range(1, N):
            ub = poly_mul(u, bhat[S])
            va = poly_mul(v, ahat[S])
            sum_u_bT2 = poly_add(sum_u_bT2, poly_mul(ub, ub))
            sum_v_aS2 = poly_add(sum_v_aS2, poly_mul(va, va))
        u2_v1mv = poly_sub(sum_u_bT2, poly_mul(poly_mul(u, u), Eb))
        v2_u1mu = poly_sub(sum_v_aS2, poly_mul(poly_mul(v, v), Ea))
        assert u2_v1mv == poly_mul(poly_mul(u, u), v_1mv)
        assert v2_u1mu == poly_mul(poly_mul(v, v), u_1mu)

        denom = lam0 * lam0 + 1
        sq = poly_sub(poly_mul(u, v), poly_const(qinv(denom), nvars))
        lhs_44 = poly_sub(poly_const(qinv(denom), nvars), poly_mul(u, v))
        rhs_44 = poly_add(
            poly_add(F_lhs, poly_add(u2_v1mv, v2_u1mu)),
            poly_scale(poly_mul(sq, sq), denom),
        )
        assert lhs_44 == rhs_44

    # 2. Exact symbolic verification of Lagrange identity in Fourier coordinates Q[ahat_1..ahat_{m}, bhat_1..bhat_{m}]
    #    for n=3 (m=7 Fourier modes -> 14 vars, instant!) and exact rational point evaluation of full (4.3) on n=3, 4!
    for n in (3, 4):
        N = 1 << n
        mats = build_cheb_matrices(n)
        if n == 3:
            m_nz = N - 1
            ah = [poly_var(i, 2 * m_nz) for i in range(m_nz)]
            bh = [poly_var(m_nz + i, 2 * m_nz) for i in range(m_nz)]
            sum_ah2 = {}
            sum_bh2 = {}
            for i in range(m_nz):
                sum_ah2 = poly_add(sum_ah2, poly_mul(ah[i], ah[i]))
                sum_bh2 = poly_add(sum_bh2, poly_mul(bh[i], bh[i]))
            prod_norm2 = poly_mul(sum_ah2, sum_bh2)
            for d in range(1, n + 1):
                lams = [cheb_eval(d - 1, q(n + 1 - 2 * k, n - 1)) for k in range(n + 1)]
                X_f = {}
                for idx in range(m_nz):
                    X_f = poly_add(X_f, poly_scale(poly_mul(ah[idx], bh[idx]), lams[popcount(idx + 1)]))
                U4_f = {}
                for i in range(m_nz):
                    li = lams[popcount(i + 1)]
                    for j in range(i + 1, m_nz):
                        lj = lams[popcount(j + 1)]
                        diff = poly_sub(
                            poly_scale(poly_mul(ah[i], bh[j]), li),
                            poly_scale(poly_mul(ah[j], bh[i]), lj),
                        )
                        U4_f = poly_add(U4_f, poly_mul(diff, diff))
                for i in range(m_nz):
                    wi = Fraction(1) - qpow(lams[popcount(i + 1)], 2)
                    assert wi >= 0
                    if wi != 0:
                        for j in range(m_nz):
                            pij = poly_mul(ah[i], bh[j])
                            U4_f = poly_add(U4_f, poly_scale(poly_mul(pij, pij), wi))
                assert poly_sub(prod_norm2, poly_mul(X_f, X_f)) == U4_f

        # Exact evaluation of full (4.3) on multiple deterministic rational assignments (incl. mu(A)=0 & non-Boolean)
        test_vecs = [
            ([q(0) for _ in range(N)], [q(x + 1, N) for x in range(N)]),
            ([q((x * 3 + 1) % 7 - 3, 5) for x in range(N)], [q((x * 5 + 2) % 11 - 4, 7) for x in range(N)]),
            ([q(1 if popcount(x) <= 1 else 0) for x in range(N)], [q(1 if popcount(x) >= n - 1 else 0) for x in range(N)]),
        ]
        for d in range(1, n + 1):
            M = mats[d - 1]
            lams = [cheb_eval(d - 1, q(n + 1 - 2 * k, n - 1)) for k in range(n + 1)]
            lam0 = lams[0]
            for av, bv in test_vecs:
                ahv = [q(1, N) * sum(av[x] * chi(S, x) for x in range(N)) for S in range(N)]
                bhv = [q(1, N) * sum(bv[x] * chi(S, x) for x in range(N)) for S in range(N)]
                uv_a, uv_b = ahv[0], bhv[0]
                Eav = q(1, N) * sum(av[x] * av[x] - av[x] for x in range(N))
                Ebv = q(1, N) * sum(bv[x] * bv[x] - bv[x] for x in range(N))
                Xv = sum(lams[popcount(S)] * ahv[S] * bhv[S] for S in range(1, N))
                Yv = lam0 * uv_a * uv_b
                Rv = q(1, N) * sum(M[x][y] * av[x] * bv[y] for x in range(N) for y in range(N) if hamming(x, y) < d)
                assert Rv == Xv + Yv
                U4v = sum(
                    qpow(lams[popcount(S)] * ahv[S] * bhv[T] - lams[popcount(T)] * ahv[T] * bhv[S], 2)
                    for S in range(1, N) for T in range(S + 1, N)
                ) + sum(
                    (Fraction(1) - qpow(lams[popcount(S)], 2)) * qpow(ahv[S] * bhv[T], 2)
                    for S in range(1, N) for T in range(1, N)
                )
                assert U4v >= 0
                Fl = uv_a * (1 - uv_a) * uv_b * (1 - uv_b) - Yv * Yv
                Fr = U4v + Rv * (Xv - Yv) - Eav * (uv_b * (1 - uv_b) + Ebv) - Ebv * uv_a * (1 - uv_a)
                assert Fl == Fr

    # 3. Symbolic verification of (4.4) in Q[u, v] for all n=2..10, d=1..n
    u2 = poly_var(0, 2)
    v2 = poly_var(1, 2)
    one2 = poly_const(1, 2)
    u2_1mu = poly_mul(u2, poly_sub(one2, u2))
    v2_1mv = poly_mul(v2, poly_sub(one2, v2))
    uv2 = poly_mul(u2, v2)
    for n in range(2, 11):
        for d in range(1, n + 1):
            lam0 = cheb_eval(d - 1, q(n + 1, n - 1))
            denom = lam0 * lam0 + 1
            F2 = poly_sub(poly_mul(u2_1mu, v2_1mv), poly_scale(poly_mul(uv2, uv2), lam0 * lam0))
            sq2 = poly_sub(uv2, poly_const(qinv(denom), 2))
            lhs = poly_sub(poly_const(qinv(denom), 2), uv2)
            rhs = poly_add(
                poly_add(F2, poly_add(poly_mul(poly_mul(u2, u2), v2_1mv), poly_mul(poly_mul(v2, v2), u2_1mu))),
                poly_scale(poly_mul(sq2, sq2), denom),
            )
            assert lhs == rhs
    print("  Suite 3 PASS (Theorem 2 exact degree-4 SoS identities (4.1)-(4.4) verified symbolically).")


# ---------------------------------------------------------------------------
# Suite 4: Corollaries 1 & 2 (Threshold FR and BHK24 Noisy Hypercube)
# ---------------------------------------------------------------------------

def verify_suite_4_corollaries():
    print("Suite 4: Verifying Corollaries 1 & 2 (Threshold FR & BHK24 Noisy Hypercube)...")
    # 1. Corollary 1 (Threshold FR G_{>=(1-gamma)n}) and Corollary 2(a) (Noisy Hypercube IS)
    #    exact degree-2 coefficient-by-coefficient verification on Q_2..Q_5
    for n in (2, 3, 4, 5):
        N = 1 << n
        mask = N - 1  # x ^ mask = -x in {-1,+1}^n
        mats = build_cheb_matrices(n)
        for r in range(n):
            M = mats[r]
            lams = [cheb_eval(r, q(n + 1 - 2 * k, n - 1)) for k in range(n + 1)]
            lam0 = lams[0]
            M00 = M[0][0]
            assert M00 + 1 > 0

            for k in range(1, n + 1):
                sgn_k = -1 if (k & 1) else 1
                assert 1 + sgn_k * lams[k] >= 0
                assert 1 + lams[k] >= 0

            # Precompute Walsh sums indexed by w = x ^ z (using chi_S(x)*chi_S(z) = chi_S(x^z))
            c1_table = [
                sum(
                    (1 + (-1 if (popcount(S) & 1) else 1) * lams[popcount(S)]) * chi(S, w)
                    for S in range(1, N)
                )
                for w in range(N)
            ]
            c2_table = [
                sum((1 + lams[popcount(S)]) * chi(S, w) for S in range(1, N))
                for w in range(N)
            ]

            for x in range(N):
                for z in range(N):
                    w = x ^ z
                    # Corollary 1
                    c_Q = q(1, N * N) * c1_table[w]
                    y = z ^ mask
                    c_ax = q(1, N) * M[x][y] if hamming(x, y) <= r else Fraction(0)
                    assert (hamming(x, y) <= r) == (hamming(x, z) >= n - r)
                    c_bool = q(1, N) if x == z else Fraction(0)
                    assert c_Q - c_ax - c_bool == -q(lam0 + 1, N * N)

                    # Corollary 2(a): exact degree-2 identity (5.4)
                    c_U = q(1, N * N) * c2_table[w]
                    c_edge = q(1, N) * M[x][z] if 1 <= hamming(x, z) <= r else Fraction(0)
                    c_bool2 = q(1, N) * (M00 + 1) if x == z else Fraction(0)
                    assert c_U - c_edge - c_bool2 == -q(lam0 + 1, N * N)

            # Check completion-of-square identity for Corollary 1 & Corollary 2(a) in Q[mu]
            mu = poly_var(0, 1)
            c1 = qinv(lam0 + 1)
            assert poly_sub(poly_const(c1, 1), mu) == poly_add(
                poly_sub(mu, poly_scale(poly_mul(mu, mu), lam0 + 1)),
                poly_scale(poly_pow(poly_sub(mu, poly_const(c1, 1)), 2, 1), lam0 + 1),
            )
            c2 = qdiv(M00 + 1, lam0 + 1)
            assert poly_sub(poly_const(c2, 1), mu) == poly_add(
                poly_scale(
                    poly_sub(poly_scale(mu, M00 + 1), poly_scale(poly_mul(mu, mu), lam0 + 1)),
                    qinv(M00 + 1),
                ),
                poly_scale(poly_pow(poly_sub(mu, poly_const(c2, 1)), 2, 1), qdiv(lam0 + 1, M00 + 1)),
            )

    # 2. Corollary 2(b) (BHK24 certified (6, 1/32)-SSVE):
    # (i) Exact identities (5.5) in Q[xv, yu]
    xv = poly_var(0, 2)
    yu = poly_var(1, 2)
    one2 = poly_const(1, 2)
    omy = poly_sub(one2, yu)
    bx = poly_sub(poly_mul(xv, xv), xv)
    by = poly_sub(poly_mul(yu, yu), yu)
    lhs_55a = poly_mul(xv, omy)
    rhs_55a = poly_sub(
        poly_sub(
            poly_mul(poly_mul(xv, xv), poly_mul(omy, omy)),
            poly_mul(poly_mul(omy, omy), bx),
        ),
        poly_mul(xv, by),
    )
    assert lhs_55a == rhs_55a
    lhs_55b = poly_scale(poly_mul(xv, omy), -1)
    rhs_55b = poly_sub(
        poly_mul(poly_mul(xv, xv), poly_sub(yu, xv)),
        poly_mul(poly_sub(poly_sub(yu, xv), one2), bx),
    )
    assert lhs_55b == rhs_55b

    # (ii) Step 2 identity & lam0 > 4 for all n=4..16 and gamma >= 2/sqrt(n)
    xbar = poly_var(0, 2)
    ybar = poly_var(1, 2)
    for n in range(4, 17):
        # Smallest integer r >= floor(2 * sqrt(n))
        # Exact int: r_min = floor(2*sqrt(n)) = largest int r with r^2 <= 4*n
        r_min = 1
        while (r_min + 1) * (r_min + 1) <= 4 * n:
            r_min += 1
        for r in range(r_min, n):
            lam0 = cheb_eval(r, q(n + 1, n - 1))
            assert lam0 > 4
            t = qdiv(3, lam0)
            term_H = poly_sub(
                poly_add(
                    poly_scale(poly_mul(xbar, poly_sub(one2, xbar)), q(1, 2) * t),
                    poly_scale(poly_mul(ybar, poly_sub(one2, ybar)), qdiv(1, 2 * t)),
                ),
                poly_scale(poly_mul(xbar, poly_sub(one2, ybar)), lam0),
            )
            sq_step2 = poly_pow(poly_sub(ybar, poly_scale(xbar, t * lam0)), 2, 2)
            comb_step2 = poly_add(poly_scale(term_H, 2 * t), sq_step2)
            expected = poly_add(
                poly_sub(ybar, poly_scale(xbar, t * (2 * lam0 - t))),
                poly_scale(poly_mul(xbar, xbar), t * t * (lam0 * lam0 - 1)),
            )
            assert comb_step2 == expected
            # Check excess over ybar - (5*xbar - 9*xbar^2) has strictly positive coeffs on xbar and xbar^2
            assert t * (2 * lam0 - t) > 5
            assert t * t * (lam0 * lam0 - 1) < 9

    # (iii) Step 3 polynomial p(z) in Q[z]
    z = poly_var(0, 1)
    one1 = poly_const(1, 1)
    omz = poly_sub(one1, z)
    p_z = poly_add(
        poly_mul(poly_mul(omz, omz), poly_sub(poly_scale(z, 5), poly_scale(poly_mul(z, z), 9))),
        poly_mul(poly_mul(z, z), poly_sub(poly_const(2, 1), z)),
    )
    p_expected = poly_add(
        poly_add(poly_scale(z, 5), poly_scale(poly_pow(z, 2, 1), -17)),
        poly_add(poly_scale(poly_pow(z, 3, 1), 22), poly_scale(poly_pow(z, 4, 1), -9)),
    )
    assert p_z == p_expected
    # Verify (1-z)^2 + z(2-z) == 1
    assert poly_add(poly_mul(omz, omz), poly_mul(z, poly_sub(poly_const(2, 1), z))) == one1
    # Check p(0)=0, p(1)=1, and p(z) - 3z == z * ((2 - 17z) + z^2*(22 - 9z))
    p_m_3z = poly_sub(p_z, poly_scale(z, 3))
    factored = poly_mul(
        z,
        poly_add(
            poly_sub(poly_const(2, 1), poly_scale(z, 17)),
            poly_mul(poly_mul(z, z), poly_sub(poly_const(22, 1), poly_scale(z, 9))),
        ),
    )
    assert p_m_3z == factored
    # Verify p(0)=0, p(1)=1 and p(z) >= 3z across rational grid in [0, 2/17]
    def eval_u(poly, val):
        return sum(c * qpow(val, e[0]) for e, c in poly.items())

    assert eval_u(p_z, q(0)) == 0
    assert eval_u(p_z, q(1)) == 1
    assert q(1, 32) < q(2, 17)
    for num in range(0, 101):
        zv = q(num, 850)  # spans [0, 2/17]
        assert eval_u(p_z, zv) >= 3 * zv
    print("  Suite 4 PASS (Corollaries 1 & 2 exact identities and BHK24 (6,1/32)-SSVE verified).")


# ---------------------------------------------------------------------------
# Suite 5: Proposition 3 (Exact-Distance FR(n, m) Structural Boundary)
# ---------------------------------------------------------------------------

def verify_suite_5_proposition3():
    print("Suite 5: Verifying Proposition 3 (Schrijver theta' barrier & degree-6 dictator obstruction)...")

    # --- Part 1: Schrijver theta' witness M_1 ---
    # Exact rational upper bound e < e_hi = 27182819 / 10000000
    e_hi = q(27182819, 10000000)
    # Confirm e < e_hi via exact Taylor sum + remainder: sum_{j=0}^{12} 1/j! + 1/(13!*12/13) < e_hi
    e_taylor_hi = sum(q(1, factorial(j)) for j in range(13)) + q(13, 12 * factorial(13))
    assert e_taylor_hi < e_hi

    test_cases = [
        (4, 3), (5, 4), (6, 5), (8, 6), (8, 7),
        (12, 10), (16, 12), (20, 16), (24, 20), (40, 36),
        (200, 198), (400, 398),
    ]
    for n, m in test_cases:
        gamma = q(n - m, n)
        assert 0 < gamma <= q(1, 4)
        # r = floor(1 / (4 * gamma)) = n // (4 * (n - m))
        r = n // (4 * (n - m))
        assert r >= 1 and 4 * r * gamma <= 1 < 4 * (r + 1) * gamma
        rho_m = q(n - 2 * m, n)
        assert rho_m == -(1 - 2 * gamma)
        u = qpow(1 - 2 * gamma, 2 * r - 1)
        alpha = qinv(1 + 2 * r * u)
        P_min = (1 - alpha) * rho_m + alpha * qpow(rho_m, 2 * r)
        # Verify exact closed form P_min == -(1-2*gamma)*(2r-1)*u / (1 + 2*r*u)
        assert P_min == -qdiv((1 - 2 * gamma) * (2 * r - 1) * u, 1 + 2 * r * u)
        assert P_min < 0
        c0 = qdiv(-P_min, 1 - P_min)
        c1 = qdiv(1 - alpha, 1 - P_min)
        c2r = qdiv(alpha, 1 - P_min)
        p = c0
        assert c0 > 0 and c1 > 0 and c2r > 0 and c0 + c1 + c2r == 1

        # Verify Q(t) at all discrete Hamming distances dist in {0, ..., n}
        vals_by_dist = []
        for dist in range(n + 1):
            t = q(n - 2 * dist, n)
            Q_t = c0 + c1 * t + c2r * qpow(t, 2 * r)
            val = p * Q_t
            vals_by_dist.append(val)
            assert val >= 0
            if dist == 0:
                assert val == p
            if dist == m:
                assert val == 0

        # Verify PSD of M_1 - p^2 J across ALL discrete Krawtchouk levels k = 0..n
        # Eigenvalue of M_1 - p^2 J on chi_S (|S|=k) is:
        #   lam_k = sum_{dist=0}^n (vals_by_dist[dist] - p^2) * K_dist(k; n)
        if n <= 40:
            for k in range(n + 1):
                eig_k = sum((vals_by_dist[dist] - p * p) * krawtchouk(dist, k, n) for dist in range(n + 1))
                assert eig_k >= 0, f"Negative eigenvalue at n={n}, m={m}, k={k}: {eig_k}"

        # Verify explicit lower bound (6.1): p > 1/2 - (e + 2)*gamma (using e < e_hi!)
        assert p > q(1, 2) - (e_hi + 2) * gamma

        # For n <= 6, explicitly check full 2^n x 2^n matrix and E_{M_1}[W^1[2f-1]] == 4*p*c1
        if n <= 6:
            N = 1 << n
            M1 = [[vals_by_dist[hamming(x, y)] for y in range(N)] for x in range(N)]
            w1_F = Fraction(0)
            for i in range(n):
                S = 1 << i
                # E[fhat({i})^2] = (1/N^2) sum_{x,y} chi_S(x) chi_S(y) M1[x][y]
                e_fi2 = q(1, N * N) * sum(chi(S, x) * chi(S, y) * M1[x][y] for x in range(N) for y in range(N))
                w1_F += 4 * e_fi2
            assert w1_F == 4 * p * c1

        # Verify 4*p*c1 > 97/100 for small gamma (n=200,400 have gamma=1/100,1/200)
        if gamma <= q(1, 200):
            assert 4 * p * c1 > q(97, 100)

    # --- Part 2(a): Exact degree-2 subcube bound (6.2) ---
    for n in (2, 3, 4):
        N = 1 << n
        for m in range(1, n):
            # Test T = {0, ..., t_sz - 1} for all 0 <= t_sz <= n - m and all sigma
            for t_sz in range(n - m + 1):
                for sig_int in range(1 << t_sz):
                    C = [x for x in range(N) if (x & ((1 << t_sz) - 1)) == sig_int]
                    D = comb(n - t_sz, m)
                    assert D >= 1
                    # Verify every vertex in C has exactly D neighbors at dist m in C
                    edge_pairs = []
                    for x in C:
                        nbrs = [y for y in C if hamming(x, y) == m]
                        assert len(nbrs) == D
                        for y in nbrs:
                            edge_pairs.append((x, y))
                    # Check exact identity 1 - f_x - f_y == (1 - f_x - f_y)^2 - (f_x^2 - f_x) - (f_y^2 - f_y) - 2 f_x f_y
                    # Verified symbolically once below; here check averaging produces 1 - 2*E[f | C]
                    cnt = {x: 0 for x in C}
                    for x, y in edge_pairs:
                        cnt[x] += 1
                        cnt[y] += 1
                    for x in C:
                        assert q(cnt[x], len(edge_pairs)) == q(2, len(C))

    # Symbolic check of 1 - fx - fy == (1 - fx - fy)^2 - (fx^2 - fx) - (fy^2 - fy) - 2*fx*fy
    fx = poly_var(0, 2)
    fy = poly_var(1, 2)
    one2 = poly_const(1, 2)
    om_xy = poly_sub(poly_sub(one2, fx), fy)
    bx = poly_sub(poly_mul(fx, fx), fx)
    by = poly_sub(poly_mul(fy, fy), fy)
    assert om_xy == poly_sub(poly_sub(poly_sub(poly_mul(om_xy, om_xy), bx), by), poly_scale(poly_mul(fx, fy), 2))

    # Symbolic check of factorization (1 - 2*mu)^2 - Fhat_i^2 == 4*(1/2 - mu_p)*(1/2 - mu_m)
    mup = poly_var(0, 2)
    mum = poly_var(1, 2)
    mu_avg = poly_scale(poly_add(mup, mum), q(1, 2))
    fhat_i = poly_sub(mup, mum)
    lhs_fac = poly_sub(poly_pow(poly_sub(one2, poly_scale(mu_avg, 2)), 2, 2), poly_mul(fhat_i, fhat_i))
    rhs_fac = poly_scale(
        poly_mul(poly_sub(poly_const(q(1, 2), 2), mup), poly_sub(poly_const(q(1, 2), 2), mum)),
        4,
    )
    assert lhs_fac == rhs_fac

    # --- Part 2(b): Exact two-square degree-6 FKN identity (6.5) in Q[t, s] ---
    t = poly_var(0, 2)
    s = poly_var(1, 2)
    t2 = poly_pow(t, 2, 2)
    t3 = poly_pow(t, 3, 2)
    t4 = poly_pow(t, 4, 2)
    t6 = poly_pow(t, 6, 2)
    s2m1 = poly_sub(poly_mul(s, s), one2)

    lhs_65 = poly_sub(
        poly_add(poly_scale(poly_pow(poly_sub(t, s), 2, 2), 37), poly_scale(t6, q(1, 36))),
        poly_pow(poly_sub(t2, one2), 2, 2),
    )
    sq1 = poly_add(poly_sub(poly_scale(s, 6), poly_scale(t, q(37, 6))), poly_scale(t3, q(1, 6)))
    sq2 = poly_sub(poly_scale(poly_mul(t2, s), q(51, 50)), poly_scale(t, q(50, 51)))
    rhs_65 = poly_add(
        poly_add(poly_mul(sq1, sq1), poly_mul(sq2, sq2)),
        poly_add(
            poly_add(poly_scale(t2, q(115, 10404)), poly_scale(t4, q(341, 22500))),
            poly_mul(poly_sub(one2, poly_scale(t4, q(2601, 2500))), s2m1),
        ),
    )
    assert lhs_65 == rhs_65
    assert poly_deg(sq1) == 3 and poly_deg(sq2) == 3

    # --- Exact expectation identities E[F_1^4] and (6.6) E[F_1^6] in Q[c_0..c_{n-1}] ---
    for n in (2, 3, 4):
        c_vars = [poly_var(i, n) for i in range(n)]
        N = 1 << n
        # Compute E_x[(sum_i c_i x_i)^4] and E_x[(sum_i c_i x_i)^6] directly by summing over x in {-1,+1}^n!
        e4 = {}
        e6 = {}
        for x in range(N):
            lin = {}
            for i in range(n):
                sgn = -1 if ((x >> i) & 1) else 1
                lin = poly_add(lin, poly_scale(c_vars[i], sgn))
            lin2 = poly_mul(lin, lin)
            lin4 = poly_mul(lin2, lin2)
            lin6 = poly_mul(lin4, lin2)
            e4 = poly_add(e4, poly_scale(lin4, q(1, N)))
            e6 = poly_add(e6, poly_scale(lin6, q(1, N)))

        w_poly = {}
        sum_c4 = {}
        sum_c6 = {}
        for i in range(n):
            ci2 = poly_mul(c_vars[i], c_vars[i])
            ci4 = poly_mul(ci2, ci2)
            ci6 = poly_mul(ci4, ci2)
            w_poly = poly_add(w_poly, ci2)
            sum_c4 = poly_add(sum_c4, ci4)
            sum_c6 = poly_add(sum_c6, ci6)

        assert e4 == poly_sub(poly_scale(poly_mul(w_poly, w_poly), 3), poly_scale(sum_c4, 2))
        w3 = poly_mul(poly_mul(w_poly, w_poly), w_poly)
        # Verify (6.6): 15 w^3 - E[F_1^6] == 14 sum c_i^6 + 30 sum_{i!=j} c_i^4 c_j^2
        sos_66 = poly_scale(sum_c6, 14)
        for i in range(n):
            ci4 = poly_pow(c_vars[i], 4, n)
            for j in range(n):
                if i != j:
                    cj2 = poly_pow(c_vars[j], 2, n)
                    sos_66 = poly_add(sos_66, poly_scale(poly_mul(ci4, cj2), 30))
        assert poly_sub(poly_scale(w3, 15), e6) == sos_66

    # --- Exact rational Lukacs certificate (6.7) and (6.8) in Q[w] ---
    w = poly_var(0, 1)
    one1 = poly_const(1, 1)
    w2 = poly_pow(w, 2, 1)
    w3 = poly_pow(w, 3, 1)
    P_cub = poly_add(
        poly_add(poly_const(36, 1), poly_scale(w, -33)),
        poly_add(poly_scale(w2, -5), poly_scale(w3, q(5, 12))),
    )
    # Check derivation of P_cub from 37(1-w) + (5/12)w^3 - (3w^2 - 2w(1-w) - 2w + 1)
    P_cub_from_steps = poly_sub(
        poly_add(poly_scale(poly_sub(one1, w), 37), poly_scale(w3, q(5, 12))),
        poly_add(
            poly_sub(
                poly_sub(poly_scale(w2, 3), poly_scale(poly_mul(w, poly_sub(one1, w)), 2)),
                poly_scale(w, 2),
            ),
            one1,
        ),
    )
    assert P_cub == P_cub_from_steps

    p_L = poly_add(
        poly_add(poly_const(q(79, 700), 1), poly_scale(w, q(-2131, 12600))),
        poly_scale(w2, q(277, 2520)),
    )
    q_L = poly_add(
        poly_add(poly_const(q(853, 12600), 1), poly_scale(w, q(-4, 25))),
        poly_scale(w2, q(1, 10)),
    )
    # Verify (6.7): 97/100 - w == (1/42)*P_cub + (1-w)*p_L + w*q_L
    lhs_67 = poly_sub(poly_const(q(97, 100), 1), w)
    rhs_67 = poly_add(
        poly_scale(P_cub, q(1, 42)),
        poly_add(poly_mul(poly_sub(one1, w), p_L), poly_mul(w, q_L)),
    )
    assert lhs_67 == rhs_67

    # Verify (6.8): exact sum-of-squares completions
    p_L_sos = poly_add(
        poly_scale(poly_pow(poly_sub(w, poly_const(q(2131, 2770), 1)), 2, 1), q(277, 2520)),
        poly_const(q(3336719, 69804000), 1),
    )
    q_L_sos = poly_add(
        poly_scale(poly_pow(poly_sub(w, poly_const(q(4, 5), 1)), 2, 1), q(1, 10)),
        poly_const(q(233, 63000), 1),
    )
    assert p_L == p_L_sos and q_L == q_L_sos

    # Sanity check on true independent sets of FR(5, 4) (Clebsch) and FR(7, 6):
    # Hamming ball {x : sum x_i > gamma*n} has W^1[2f-1] <= 97/100!
    for n, m in ((5, 4), (7, 6)):
        N = 1 << n
        gamma_n = n - m
        f_vals = [1 if (n - 2 * popcount(x)) > gamma_n else 0 for x in range(N)]
        # Verify it is a genuine independent set in FR(n, m)
        for x in range(N):
            if f_vals[x]:
                for y in range(N):
                    if f_vals[y]:
                        assert hamming(x, y) != m
        F_vals = [2 * fx - 1 for fx in f_vals]
        w1 = sum(
            qpow(q(sum(F_vals[x] * chi(1 << i, x) for x in range(N)), N), 2)
            for i in range(n)
        )
        assert w1 <= q(97, 100)

    print("  Suite 5 PASS (Proposition 3 Schrijver theta' Krawtchouk PSD & degree-6 SoS FKN/Lukacs verified).")


def main():
    verify_suite_1_lemma21()
    verify_suite_2_theorem1()
    verify_suite_3_theorem2()
    verify_suite_4_corollaries()
    verify_suite_5_proposition3()
    print("ALL 5 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
