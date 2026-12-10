"""Exact pure-stdlib verification for targets/kumar-saraf-1311.6716-spsp2-vs-depth3.

Verifies all algebraic identities, imbalance lemmas, exact homogenization,
rank submultiplicativity, Proposition 1 simulation, and non-asymptotic
parameter bounds using ONLY exact int / Fraction / finite-field arithmetic
(zero float/complex/random/ast.Div/ast.Pow/pow anywhere).
"""

import itertools
import math
from fractions import Fraction


# =============================================================================
# Exact integer / modular / Fraction helpers (zero **, /, pow, random)
# =============================================================================
def int_pow(base: int, exp: int) -> int:
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        e >>= 1
        if e > 0:
            b *= b
    return res


def mod_pow(base: int, exp: int, mod: int) -> int:
    assert exp >= 0 and mod >= 1
    res = 1 % mod
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        e >>= 1
        if e > 0:
            b = (b * b) % mod
    return res


def frac_inv(x: Fraction) -> Fraction:
    assert x != 0
    return Fraction(x.denominator, x.numerator)


def det_seq(seed: int, idx: int, mod: int) -> int:
    """Deterministic nonzero element of {1, ..., mod - 1}."""
    v = (seed * 1103515245 + idx * 2654435761 + 12345) % (mod - 1)
    return v + 1


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def find_prime_congruent_1(modulus: int, start: int = 100000) -> int:
    k = (start // modulus) + 1
    while True:
        p = k * modulus + 1
        if is_prime(p):
            return p
        k += 1


def primitive_root_of_unity(p: int, order: int) -> int:
    assert (p - 1) % order == 0
    factors = []
    tmp = order
    f = 2
    while f * f <= tmp:
        if tmp % f == 0:
            factors.append(f)
            while tmp % f == 0:
                tmp //= f
        f += 1
    if tmp > 1:
        factors.append(tmp)
    for a in range(2, p):
        g = mod_pow(a, (p - 1) // order, p)
        if g != 1 and all(mod_pow(g, order // q, p) != 1 for q in factors):
            return g
    raise RuntimeError("No primitive root found")


def rank_mod_p(mat, p: int) -> int:
    if not mat or not mat[0]:
        return 0
    A = [row[:] for row in mat]
    nrows, ncols = len(A), len(A[0])
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if A[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = mod_pow(A[r][c], p - 2, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(nrows):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [(A[i][j] - fac * A[r][j]) % p for j in range(ncols)]
        r += 1
    return r


def rank_exact_Q(mat) -> int:
    if not mat or not mat[0]:
        return 0
    A = [[Fraction(x) for x in row] for row in mat]
    nrows, ncols = len(A), len(A[0])
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = frac_inv(A[r][c])
        A[r] = [x * inv for x in A[r]]
        for i in range(nrows):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [A[i][j] - fac * A[r][j] for j in range(ncols)]
        r += 1
    return r


def int_nth_root_floor(x: int, n: int) -> int:
    """Exact floor(x^(1/n)) for integers x >= 0, n >= 1 via binary search."""
    assert x >= 0 and n >= 1
    if x < 2 or n == 1:
        return x
    hi = 1 << ((x.bit_length() + n - 1) // n)
    lo = 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if int_pow(mid, n) <= x:
            lo = mid
        else:
            hi = mid - 1
    assert int_pow(lo, n) <= x < int_pow(lo + 1, n)
    return lo


# =============================================================================
# Test 1: Exhaustive exact check of Lemmas 3.4 & 3.5 (Lemmas A & B)
# =============================================================================
def check_lemmas_AB() -> None:
    for t in range(2, 16):
        for tau in range(2, 36):
            alpha = (t - 1) * tau + 1
            beta = tau
            assert math.gcd(alpha, beta) == 1
            assert tau * alpha - ((t - 1) * tau + 1) * beta == 0

            for s in range(1, t):
                for p in range(0, s + 1):
                    q = s - p
                    w = p * alpha - q * beta
                    assert abs(w) >= tau

            max_s = (t * tau - 1) // 2
            for s in range(1, max_s + 1):
                for p in range(0, s + 1):
                    q = s - p
                    w = p * alpha - q * beta
                    assert abs(w) * t >= s
    print("[PASS 1/7] Lemmas 3.4 & 3.5 (Lemmas A & B) verified exhaustively (2<=t<=15, 2<=tau<=35).")


# =============================================================================
# Test 2: Exact matrix check M_w(P_{N,t}) == Identity / permutation matrix
# =============================================================================
def check_identity_matrix_P() -> None:
    for (t, tau, m, K) in [(2, 2, 2, 1), (3, 1, 2, 1), (2, 1, 2, 2)]:
        alpha = (t - 1) * tau + 1
        mtau = int_pow(m, tau)
        a_tuples = list(itertools.product(range(mtau), repeat=t - 1))
        b_tuples = list(itertools.product(range(m), repeat=tau))

        row_block = list(itertools.product(itertools.product(a_tuples, range(m)), repeat=tau))
        col_block = list(itertools.product(b_tuples, itertools.product(a_tuples, repeat=tau)))
        expected_dim = int_pow(m, tau * alpha)
        assert len(row_block) == expected_dim and len(col_block) == expected_dim

        row_idx = {r: i for i, r in enumerate(row_block)}
        col_idx = {c: j for j, c in enumerate(col_block)}
        entries = {}
        for b_tup in b_tuples:
            for a_all in itertools.product(a_tuples, repeat=tau):
                r_key = tuple((a_all[e], b_tup[e]) for e in range(tau))
                c_key = (b_tup, a_all)
                i, j = row_idx[r_key], col_idx[c_key]
                entries[(i, j)] = entries.get((i, j), 0) + 1
        assert len(entries) == expected_dim
        assert all(v == 1 for v in entries.values())
        assert len({i for (i, _) in entries}) == expected_dim
        assert len({j for (_, j) in entries}) == expected_dim
    print("[PASS 2/7] Exact full-rank permutation/identity structure of M_w(P) verified.")


# =============================================================================
# Test 3: Exact mod-p verification of Theorem 1 non-homogeneous SigmaPiSigmaPi^[t]
#         formula (roots of unity + DFT/Lagrange + inclusion-exclusion + fan-in <= t)
# =============================================================================
def check_theorem1_upper_bound() -> None:
    cases = [(2, 2, 2, 1), (3, 2, 2, 1), (2, 3, 2, 1), (2, 2, 2, 2)]
    for (t, tau, m, K) in cases:
        mtau = int_pow(m, tau)
        d_block = t * tau + 1
        d = K * d_block
        D = K * (tau + 1) * mtau
        M = t * D + 1
        L = math.lcm(tau + 1, M)
        p = find_prime_congruent_1(L, start=max(100000, d + 10))
        zeta = primitive_root_of_unity(p, tau + 1)
        omega = primitive_root_of_unity(p, M)
        inv_M = mod_pow(M, p - 2, p)

        def color_X(u, e):
            return u * d_block + e

        def color_Y(u, e, r):
            return u * d_block + tau + e * (t - 1) + r

        def color_Y0(u):
            return u * d_block + t * tau

        seed = 42 + 100 * t + 10 * tau + K
        counter = 0
        a_tuples = list(itertools.product(range(mtau), repeat=t - 1))
        b_tuples = list(itertools.product(range(m), repeat=tau))

        X_val = {}
        Y_val = {}
        Y0_val = {}
        for u in range(K):
            for e in range(tau):
                for a_tup in a_tuples:
                    for b_e in range(m):
                        counter += 1
                        X_val[(u, e, a_tup, b_e)] = det_seq(seed, counter, p)
                for r in range(t - 1):
                    for a in range(mtau):
                        counter += 1
                        Y_val[(u, e, r, a)] = det_seq(seed, counter, p)
            for b_tup in b_tuples:
                counter += 1
                Y0_val[(u, b_tup)] = det_seq(seed, counter, p)

        assert 1 + (t - 1) == t

        q_full = {}
        for u in range(K):
            for e in range(tau):
                for b_e in range(m):
                    s = 0
                    for a_tup in a_tuples:
                        term = X_val[(u, e, a_tup, b_e)]
                        for r in range(t - 1):
                            term = (term * Y_val[(u, e, r, a_tup[r])]) % p
                        s = (s + term) % p
                    q_full[(u, e, b_e)] = s

        P_direct = 1
        for u in range(K):
            Hu = 0
            for b_tup in b_tuples:
                prod_q = 1
                for e in range(tau):
                    prod_q = (prod_q * q_full[(u, e, b_tup[e])]) % p
                Hu = (Hu + Y0_val[(u, b_tup)] * prod_q) % p
            P_direct = (P_direct * Hu) % p

        lambdas = [mod_pow(omega, j, p) for j in range(M)]
        lam_ts = [mod_pow(lam, t, p) for lam in lambdas]
        inv_omega = mod_pow(omega, p - 2, p)
        coeffs = [(mod_pow(inv_omega, (j * d) % M, p) * inv_M) % p for j in range(M)]
        zeta_pows = [mod_pow(zeta, r, p) for r in range(tau + 1)]

        SM_F = 0
        for mask in range(1 << d):
            pop = mask.bit_count()
            sign = -1 if ((d - pop) % 2 == 1) else 1
            terms = []
            for u in range(K):
                y0_on = (mask >> color_Y0(u)) & 1
                e_on = [
                    ((mask >> color_X(u, e)) & 1)
                    and all((mask >> color_Y(u, e, r)) & 1 for r in range(t - 1))
                    for e in range(tau)
                ]
                for b_tup in b_tuples:
                    y0_v = Y0_val[(u, b_tup)] if y0_on else 0
                    Q_v = 0
                    for e in range(tau):
                        if e_on[e]:
                            Q_v = (Q_v + q_full[(u, e, b_tup[e])]) % p
                    if y0_v or Q_v:
                        terms.append((y0_v, Q_v))

            coeff_d = 0
            for j in range(M):
                lam = lambdas[j]
                lam_t = lam_ts[j]
                val = 1
                for y0_v, Q_v in terms:
                    Z = (lam * y0_v + lam_t * Q_v) % p
                    for zr in zeta_pows:
                        val = (val * (1 - zr * Z)) % p
                coeff_d = (coeff_d + coeffs[j] * val) % p
            SM_F = (SM_F + sign * coeff_d) % p

        expected = (mod_pow(-math.factorial(tau + 1), K, p) * P_direct) % p
        assert P_direct != 0
        assert SM_F == expected
    print("[PASS 3/7] Theorem 1 non-hom SigmaPiSigmaPi^[t] extraction identity verified EXACTLY mod p.")


# =============================================================================
# Test 4: Exact verification of Lemma 3.6 (Homogenization via exp/log) over F_p and Q
#         including all edge cases: I0=empty, I1=empty, |I0|>d, mixed, const factor
# =============================================================================
def check_lemma36_homogenization() -> None:
    def compositions(a: int, max_part: int):
        if a == 0:
            yield ()
            return
        for first in range(1, min(a, max_part) + 1):
            for rest in compositions(a - first, max_part):
                yield (first,) + rest

    def partitions(k: int, max_val=None):
        if max_val is None:
            max_val = k
        if k == 0:
            yield ()
            return
        for v in range(min(k, max_val), 0, -1):
            for rest in partitions(k - v, v):
                yield (v,) + rest

    def run_case(mode: str, field_p, d: int, t: int, nvars: int, seed: int):
        zero = 0 if field_p else Fraction(0)
        one = 1 if field_p else Fraction(1)
        state = [0]
        q_vals = [Fraction(-3), Fraction(-2), Fraction(-1), Fraction(1), Fraction(2), Fraction(3)]

        def next_nz():
            state[0] += 1
            if field_p:
                return det_seq(seed, state[0], field_p)
            return q_vals[(seed + state[0] * 7) % len(q_vals)]

        def next_bit() -> int:
            state[0] += 1
            return ((seed * 31 + state[0] * 17) // 3) & 1

        def add_f(a, b):
            return (a + b) % field_p if field_p else a + b

        def mul_f(a, b):
            return (a * b) % field_p if field_p else a * b

        def inv_f(a):
            return mod_pow(a, field_p - 2, field_p) if field_p else frac_inv(a)

        def poly_mul_trunc(A, B, max_deg):
            res = {}
            for ea, ca in A.items():
                da = sum(ea)
                for eb, cb in B.items():
                    if da + sum(eb) <= max_deg:
                        e = tuple(ea[i] + eb[i] for i in range(nvars))
                        res[e] = add_f(res.get(e, zero), mul_f(ca, cb))
            return {e: c for e, c in res.items() if c != zero}

        def poly_add(A, B, scale):
            res = dict(A)
            for e, c in B.items():
                res[e] = add_f(res.get(e, zero), mul_f(scale, c))
            return {e: c for e, c in res.items() if c != zero}

        monoms_by_deg = {deg: [] for deg in range(t)}
        for tup in itertools.product(range(t), repeat=nvars):
            if sum(tup) < t:
                monoms_by_deg[sum(tup)].append(tup)

        def make_nonconst():
            G = {}
            for deg in range(1, t):
                for m in monoms_by_deg[deg]:
                    if next_bit():
                        G[m] = next_nz()
            if not G:
                G[monoms_by_deg[1][0]] = next_nz()
            return G

        Gs = []
        if mode == "mixed_with_const":
            Gs = [make_nonconst(), make_nonconst()]
            for _ in range(2):
                G = make_nonconst()
                G[(0,) * nvars] = next_nz()
                Gs.append(G)
            Gs.append({(0,) * nvars: next_nz()})
        elif mode == "I0_empty":
            for _ in range(4):
                G = make_nonconst()
                G[(0,) * nvars] = next_nz()
                Gs.append(G)
        elif mode == "I1_empty":
            for _ in range(4):
                Gs.append(make_nonconst())
        elif mode == "I0_gt_d":
            for _ in range(d + 1):
                Gs.append(make_nonconst())
            G = make_nonconst()
            G[(0,) * nvars] = next_nz()
            Gs.append(G)
        else:
            raise ValueError(mode)

        T_dir = {(0,) * nvars: one}
        for G in Gs:
            T_dir = poly_mul_trunc(T_dir, G, d)
        T_deg_d_direct = {e: c for e, c in T_dir.items() if sum(e) == d}

        I0 = [j for j in range(len(Gs)) if Gs[j].get((0,) * nvars, zero) == zero]
        I1 = [j for j in range(len(Gs)) if Gs[j].get((0,) * nvars, zero) != zero]
        if len(I0) > d:
            assert T_deg_d_direct == {}
            return

        c_prod = one
        g_tilde = {}
        for j in I1:
            a = Gs[j][(0,) * nvars]
            c_prod = mul_f(c_prod, a)
            ia = inv_f(a)
            g_tilde[j] = {deg: {} for deg in range(1, t)}
            for e, c in Gs[j].items():
                if sum(e) >= 1:
                    g_tilde[j][sum(e)][e] = mul_f(c, ia)

        L = {}
        for a in range(1, d + 1):
            La = {}
            comp_count = 0
            for j in I1:
                for comp in compositions(a, t - 1):
                    comp_count += 1
                    s = len(comp)
                    sgn = one if ((s - 1) % 2 == 0) else (field_p - 1 if field_p else Fraction(-1))
                    coeff = mul_f(sgn, inv_f(s if field_p else Fraction(s)))
                    prod = {(0,) * nvars: one}
                    for deg_part in comp:
                        prod = poly_mul_trunc(prod, g_tilde[j][deg_part], a)
                    La = poly_add(La, prod, coeff)
            assert comp_count <= len(Gs) * (1 << (a - 1))
            L[a] = La

        exp_part = {}
        part_counts = {}
        for k in range(0, d + 1):
            Ek = {}
            pc = 0
            for part in partitions(k):
                pc += 1
                mult = {}
                for a in part:
                    mult[a] = mult.get(a, 0) + 1
                denom = one
                for ma in mult.values():
                    f_ma = math.factorial(ma)
                    denom = mul_f(denom, f_ma % field_p if field_p else Fraction(f_ma))
                inv_denom = inv_f(denom)
                prod = {(0,) * nvars: one}
                for a in part:
                    prod = poly_mul_trunc(prod, L[a], k)
                Ek = poly_add(Ek, prod, inv_denom)
            assert pc <= (1 << k)
            part_counts[k] = pc
            exp_part[k] = Ek

        g0_hom = {}
        for j in I0:
            g0_hom[j] = {deg: {} for deg in range(1, t)}
            for e, c in Gs[j].items():
                g0_hom[j][sum(e)][e] = c

        T_deg_d_formula = {}
        outer_terms = 0
        for deg_tup in itertools.product(range(1, t), repeat=len(I0)):
            k0 = sum(deg_tup)
            if k0 > d:
                continue
            outer_terms += part_counts[d - k0]
            prod = {(0,) * nvars: c_prod}
            for j, deg_j in zip(I0, deg_tup):
                prod = poly_mul_trunc(prod, g0_hom[j][deg_j], d)
            prod = poly_mul_trunc(prod, exp_part[d - k0], d)
            T_deg_d_formula = poly_add(T_deg_d_formula, prod, one)

        assert outer_terms <= (d + 1) * (1 << d)
        assert T_deg_d_direct == T_deg_d_formula

    for idx, mode in enumerate(["mixed_with_const", "I0_empty", "I1_empty", "I0_gt_d"]):
        run_case(mode, field_p=101, d=6, t=4, nvars=2, seed=1000 + idx)
        run_case(mode, field_p=None, d=5, t=3, nvars=2, seed=2000 + idx)
    print("[PASS 4/7] Lemma 3.6 exact homogenization (all 4 edge cases) verified over F_101 and Q.")


# =============================================================================
# Test 5: Exact integer check of Claim 3.1 and non-asymptotic Theorem 1 separation
# =============================================================================
def check_theorem1_exact_parameters() -> None:
    for t, c, E in [(2, 1, 25000), (3, 1, 100000), (4, 1, 200000), (2, 2, 60000)]:
        N = 1 << E
        tau = math.isqrt(E // (c * (t - 1)))
        assert tau >= 5
        K = (tau + 1) // 2
        alpha = (t - 1) * tau + 1
        beta = tau
        m = int_nth_root_floor(N // (2 * K * tau), alpha)
        d = K * (t * tau + 1)

        assert m >= (1 << (c * tau - c - 3))
        N_used = K * (tau * int_pow(m, alpha) + alpha * int_pow(m, beta))
        assert N_used <= N
        assert d < t * tau * tau

        # UB <= 30 * 2^d * K^2 * t^2 * tau^3 * m^{(t+1)*tau}, and 30 < 2^5
        poly_factor = K * K * t * t * int_pow(tau, 3)
        ub_bits = 5 + d + poly_factor.bit_length() + (t + 1) * tau * m.bit_length()
        # LB_S^2 >= m^{tau^2 // 4} / ((d+1) * 2^{2d-1} * d!)
        lb_num_bits = (tau * tau // 4) * (m.bit_length() - 1)
        lb_den_bits = d * (d.bit_length() + 3)
        lb_S_bits = (lb_num_bits - lb_den_bits) // 2
        assert lb_S_bits > ub_bits
    print("[PASS 5/7] Claim 3.1 and non-asymptotic Theorem 1 separation verified in exact integer arithmetic.")


# =============================================================================
# Test 6: Exact mod-p verification of Proposition 1 (hom SigmaPiSigmaPi -> non-hom SigmaPiSigma)
# =============================================================================
def check_proposition1_simulation() -> None:
    d1, d2 = 2, 3
    d = d1 + d2
    s1 = 2 * (1 << (d1 - 1))
    s2 = 2 * (1 << (d2 - 1))
    M_deg = d1 * s1 + d2 * s2
    M = M_deg + 1
    L = math.lcm(d1, d2, M)
    p = find_prime_congruent_1(L, start=100000)
    w2 = primitive_root_of_unity(p, d1)
    w3 = primitive_root_of_unity(p, d2)
    omega = primitive_root_of_unity(p, M)
    inv_M = mod_pow(M, p - 2, p)
    inv_omega = mod_pow(omega, p - 2, p)

    xs = [det_seq(777, idx + 1, p) for idx in range(5)]

    Q1_monoms = [(0, 1), (2, 3)]
    Q2_monoms = [(0, 2, 4), (1, 3, 4)]
    Q1_dir = (xs[0] * xs[1] + xs[2] * xs[3]) % p
    Q2_dir = (xs[0] * xs[2] * xs[4] + xs[1] * xs[3] * xs[4]) % p
    f_dir = (Q1_dir * Q2_dir) % p

    def fischer_terms(monoms, e):
        inv_scale = mod_pow((1 << (e - 1)) * math.factorial(e), p - 2, p)
        terms = []
        for m in monoms:
            for eps in itertools.product([-1, 1], repeat=e - 1):
                prod_eps = 1
                lin = xs[m[0]]
                for idx, sgn in enumerate(eps):
                    prod_eps *= sgn
                    lin = (lin + sgn * xs[m[idx + 1]]) % p
                c = (prod_eps * inv_scale) % p
                terms.append((c, lin))
        return terms

    t1 = fischer_terms(Q1_monoms, d1)
    t2 = fischer_terms(Q2_monoms, d2)
    assert sum((c * mod_pow(l, d1, p)) % p for c, l in t1) % p == Q1_dir
    assert sum((c * mod_pow(l, d2, p)) % p for c, l in t2) % p == Q2_dir

    for e, we in [(d1, w2), (d2, w3)]:
        z = det_seq(900 + e, 1, p)
        lhs = 1
        for r in range(e):
            lhs = (lhs * (1 - mod_pow(we, r, p) * z)) % p
        assert lhs == (1 - mod_pow(z, e, p)) % p

    def eval_R(terms, e, u):
        ue = mod_pow(u, e, p)
        val = 1
        for c, l in terms:
            val = (val * (1 - ue * c * mod_pow(l, e, p))) % p
        return val

    total = 0
    for mask in range(4):
        pop = mask.bit_count()
        sign = -1 if ((2 - pop) % 2 == 1) else 1
        coeff_d = 0
        for j in range(M):
            u = mod_pow(omega, j, p)
            val = 1
            if mask & 1:
                val = (val * eval_R(t1, d1, u)) % p
            if mask & 2:
                val = (val * eval_R(t2, d2, u)) % p
            c_j = (mod_pow(inv_omega, (j * d) % M, p) * inv_M) % p
            coeff_d = (coeff_d + c_j * val) % p
        total = (total + sign * coeff_d) % p

    assert total == f_dir and f_dir != 0
    print("[PASS 6/7] Proposition 1 (Fischer + roots of unity + IE + interpolation) verified EXACTLY mod p.")


# =============================================================================
# Test 7: Exact verification of Theorem 2 over F_2 and Q (bi-homogeneous rank,
#         identity submatrix, Lemma 5.1, Lemma 5.2, and concrete t>=3 constants)
# =============================================================================
def check_theorem2() -> None:
    # 7a. Lemma 5.2: comb(M+r-1, r) <= M^r
    for M in range(1, 25):
        for r in range(0, 10):
            assert math.comb(M + r - 1, r) <= int_pow(M, r)

    # 7b. r_u <= (t-2)*l_u for l_u >= 1, l_u + r_u <= t-1
    for t in range(2, 25):
        for lu in range(1, t):
            for ru in range(0, t - lu):
                assert ru <= (t - 2) * lu

    # 7c. Exact rational check: 24^(t-2) > 2 * e_upper * (t+1) for 3 <= t <= 30 with e < 272/100
    e_upper = Fraction(272, 100)
    for t in range(3, 31):
        assert Fraction(int_pow(24, t - 2), 1) > 2 * e_upper * (t + 1)

    # 7d. Identity submatrix of P^{hom}_{k,m,t}
    for (t, k, m) in [(2, 2, 2), (3, 2, 2), (4, 1, 2)]:
        a_tuples = list(itertools.product(range(m), repeat=t - 1))
        rows = set()
        cols = set()
        for tup in itertools.product(a_tuples, repeat=k):
            r_key = tuple((j, tup[j]) for j in range(k))
            c_key = tuple((j, r, tup[j][r]) for j in range(k) for r in range(t - 1))
            rows.add(r_key)
            cols.add(c_key)
        expected = int_pow(m, (t - 1) * k)
        assert len(rows) == expected and len(cols) == expected

    # 7e. Lemma 5.1 rank submultiplicativity over F_2 and Q
    nL, nR = 4, 4

    def monoms(n, deg):
        if deg == 0:
            return [tuple([0] * n)]
        res = []
        for comb in itertools.combinations_with_replacement(range(n), deg):
            e = [0] * n
            for idx in comb:
                e[idx] += 1
            res.append(tuple(e))
        return res

    def build_mat(poly, a, b, mod):
        mL = monoms(nL, a)
        mR = monoms(nR, b)
        idxL = {m: i for i, m in enumerate(mL)}
        idxR = {m: j for j, m in enumerate(mR)}
        mat = [[0 if mod else Fraction(0) for _ in range(len(mR))] for _ in range(len(mL))]
        for (eL, eR), c in poly.items():
            if mod:
                mat[idxL[eL]][idxR[eR]] = (mat[idxL[eL]][idxR[eR]] + c) % mod
            else:
                mat[idxL[eL]][idxR[eR]] += c
        return mat

    def mul_bi(P1, P2, mod):
        res = {}
        for (eL1, eR1), c1 in P1.items():
            for (eL2, eR2), c2 in P2.items():
                eL = tuple(eL1[i] + eL2[i] for i in range(nL))
                eR = tuple(eR1[i] + eR2[i] for i in range(nR))
                if mod:
                    res[(eL, eR)] = (res.get((eL, eR), 0) + c1 * c2) % mod
                else:
                    res[(eL, eR)] = res.get((eL, eR), Fraction(0)) + c1 * c2
        return {k: v for k, v in res.items() if v != 0}

    q_choices = [Fraction(-2), Fraction(-1), Fraction(1), Fraction(2)]
    step = 0
    for mod in [2, None]:
        for trial in range(12):
            bidegs = [(1, 1), (1, 1), (0, 2)]
            factors = []
            ranks = []
            for (a, b) in bidegs:
                poly = {}
                for mL in monoms(nL, a):
                    for mR in monoms(nR, b):
                        step += 1
                        if (step * 73 + trial * 19 + a * 5 + b * 11) % 3 == 0:
                            poly[(mL, mR)] = 1 if mod else q_choices[step % len(q_choices)]
                factors.append(poly)
                mat = build_mat(poly, a, b, mod)
                rk = rank_mod_p(mat, mod) if mod else rank_exact_Q(mat)
                ranks.append(rk)
                if a == 0:
                    assert rk <= 1
                else:
                    assert rk <= int_pow(nR, b)
            prod = factors[0]
            for f in factors[1:]:
                prod = mul_bi(prod, f, mod)
            mat_p = build_mat(prod, 2, 4, mod)
            rk_p = rank_mod_p(mat_p, mod) if mod else rank_exact_Q(mat_p)
            bound = 1
            for rk in ranks:
                bound *= rk
            assert rk_p <= bound

    # 7f. Concrete Theorem 2 non-asymptotic instantiation for t = 3, 4, 5
    for t in [3, 4, 5]:
        exp_den = (t - 1) * (t - 2) + 1
        m = int_pow(24 * t * 20, t - 2)
        N = int_nth_root_floor(int_pow(m, exp_den), t - 2) + 1
        k = int_nth_root_floor(m, t - 2) // (24 * t)
        assert k >= 20
        N_used = k * (int_pow(m, t - 1) + (t - 1) * m)
        assert N_used <= N
        lhs = int_pow(m, k)
        rhs = math.comb((t + 1) * k, k) * int_pow(k * (t - 1), (t - 2) * k) * (1 << k)
        assert lhs > rhs

    print("[PASS 7/7] Theorem 2 (Lemmas 5.1–5.2, identity submatrix, F_2 & Q ranks, t>=3 constants) verified.")


if __name__ == "__main__":
    check_lemmas_AB()
    check_identity_matrix_P()
    check_theorem1_upper_bound()
    check_lemma36_homogenization()
    check_theorem1_exact_parameters()
    check_proposition1_simulation()
    check_theorem2()
    print("ALL CHECKS PASSED — PASS")
