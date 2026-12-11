#!/usr/bin/env python3
"""
Pure-stdlib exact arithmetic verification of PROOF.md for
targets/green-tr95-027-modq-approx-mrep (Frederic Green, ECCC TR95-027 / CC 2000).

Zero float, zero complex, zero ast.Div, zero ast.Pow, zero pow(), zero random.
Uses exclusively int, Fraction, itertools, and exact integer math.{comb, gcd}.

Verified items:
1. Exact cyclotomic ring identities in Z[X]/(Phi_q(X)) and Z[X]/(X^q - 1) for prime
   and composite q = 2..10:
   - (1 - X) * prod_{a=2}^{q-1} (1 - X^a) == q (mod Phi_q(X)),
   - y^2 == (1 + X)y - X and y * (1 + X^{q-1} - X^{q-1}y) == 1 (mod X^q - 1) for y in {1, X},
   - Degree-push identity (prod_i y_i) * y_A == sum_{T <= A} (1+X)^{|T|} (-X)^{|A|-|T|} y_{T u A^c}.
2. Lemma 1: exact full column rank over F_p (for 25 prime & composite q cases with p nmid q)
   of degree <= ceil(n/2) - 1 monomials on B_r, plus sharpness d_B = n/2 at (6,3) and (10,5).
3. Lemma 2: exact surjectivity rank == |S_r| at degree <= floor(n/2) and exact rank lower bound
   on subsets U <= S_r across all 0 <= ell <= floor(n/2).
4. Lemma 3: exact integer Wallis inequality C(n, floor(n/2))^2 * n <= 4^n for n = 1..500,
   exact character-sum identity in Z[X]/(X^q - 1), and exact rational |S_r| bounds for q = 2, 3, 4, 6.
5. Theorem 1: exact weighted bound (2), unweighted bound (3), and quantitative bound (4) on
   prime-power (including p = 2, huge k) and composite moduli (s = 2, 3) with strictly positive RHS.
6. Lemma 4 (Beigel-Tarui Q_K exact Z[z] divisibility and congruences mod m^K) and
   Lemma 5 (exhaustive deterministic enumeration of all p^{ell * u} Razborov-Smolensky OR vectors,
   verifying exact error Fraction(1, p^ell)).
7. Theorem 2: exact rational |theta| > W algebraic inequality, exhaustive exact counting
   identities in Theorem 2(b) (each point of E_B counted once, each point of E_r counted q-1 times),
   and exact residue-class bijection in Theorem 3 Case 2.
8. Theorem 3: exhaustive exact Fraction verification of the q=3 linear dual inequality (k=1..25),
   general-q geometric dual inequality (q=3,4,5), and exact Fraction verification of Eq. (10)
   on finite-n polynomials over Z/p^k Z.
"""

from fractions import Fraction
import itertools
from math import comb, gcd


def int_pow(base: int, exp: int) -> int:
    """Exact integer exponentiation without ast.Pow or pow()."""
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def frac_pow(base: Fraction, exp: int) -> Fraction:
    """Exact Fraction exponentiation without ast.Pow or pow()."""
    res = Fraction(1, 1)
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def mod_inv(a: int, p: int) -> int:
    """Exact modular inverse mod prime p via extended Euclidean algorithm."""
    a %= p
    assert a != 0
    t, new_t = 0, 1
    r, new_r = p, a
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    assert r == 1
    return t % p


def prime_factor_count(m: int) -> int:
    tmp = m
    s = 0
    f = 2
    while f * f <= tmp:
        if tmp % f == 0:
            s += 1
            while tmp % f == 0:
                tmp //= f
        f += 1
    if tmp > 1:
        s += 1
    return s


def rank_mod_p(rows, ncols: int, p: int) -> int:
    """Exact rank over F_p via Gaussian elimination."""
    M = [[v % p for v in r] for r in rows]
    rank = 0
    nrows = len(M)
    for col in range(ncols):
        pivot = -1
        for r in range(rank, nrows):
            if M[r][col] != 0:
                pivot = r
                break
        if pivot == -1:
            continue
        if pivot != rank:
            M[rank], M[pivot] = M[pivot], M[rank]
        inv = mod_inv(M[rank][col], p)
        if inv != 1:
            M[rank] = [(v * inv) % p for v in M[rank]]
        prow = M[rank]
        for r in range(rank + 1, nrows):
            fac = M[r][col]
            if fac:
                row = M[r]
                for c in range(col, ncols):
                    row[c] = (row[c] - fac * prow[c]) % p
        rank += 1
    return rank


def gf2_rank_bits(cols_bits) -> int:
    """Fast exact rank over F_2 using bit-packed columns."""
    basis = {}
    for c in cols_bits:
        x = c
        while x:
            lsb = x & -x
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
    return len(basis)


def poly_trim(a):
    res = list(a)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_add(a, b):
    n = max(len(a), len(b))
    res = [0] * n
    for i, c in enumerate(a):
        res[i] += c
    for i, c in enumerate(b):
        res[i] += c
    return poly_trim(res)


def poly_sub(a, b):
    n = max(len(a), len(b))
    res = [0] * n
    for i, c in enumerate(a):
        res[i] += c
    for i, c in enumerate(b):
        res[i] -= c
    return poly_trim(res)


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                res[i + j] += ca * cb
    return poly_trim(res)


def poly_divmod_monic(a, b):
    """Exact polynomial division in Z[X] by a monic polynomial b."""
    assert b[-1] == 1
    rem = list(a)
    db = len(b) - 1
    if len(rem) - 1 < db:
        return [0], poly_trim(rem)
    quot = [0] * (len(rem) - db)
    for i in range(len(rem) - 1, db - 1, -1):
        c = rem[i]
        if c:
            quot[i - db] = c
            for j in range(db + 1):
                rem[i - db + j] -= c * b[j]
    return poly_trim(quot), poly_trim(rem)


def cyclotomic_poly(q: int):
    """Compute exact Phi_q(X) in Z[X] via X^q - 1 = prod_{d|q} Phi_d(X)."""
    phis = {}
    for d in range(1, q + 1):
        if q % d != 0:
            continue
        num = [0] * (d + 1)
        num[0] = -1
        num[d] = 1
        for k in range(1, d):
            if d % k == 0:
                num, rem = poly_divmod_monic(num, phis[k])
                assert rem == [0]
        phis[d] = num
    return phis[q]


def ring_mul_xq(a, b, q: int):
    """Multiply two polynomials in Z[X]/(X^q - 1) represented as length-q lists."""
    res = [0] * q
    for i in range(q):
        ai = a[i]
        if ai:
            for j in range(q):
                res[(i + j) % q] += ai * b[j]
    return res


def ring_add_xq(a, b, q: int):
    return [a[i] + b[i] for i in range(q)]


def ring_pow_xq(a, exp: int, q: int):
    res = [0] * q
    res[0] = 1
    b = list(a)
    e = exp
    while e > 0:
        if e & 1:
            res = ring_mul_xq(res, b, q)
        b = ring_mul_xq(b, b, q)
        e >>= 1
    return res


def det_stream(seed: int, count: int, mod: int):
    """Deterministic integer sequence via LCG (zero random module)."""
    state = seed
    out = []
    for _ in range(count):
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        out.append(state % mod)
    return out


def test_cyclotomic_identities():
    print("[1/8] Testing exact cyclotomic, inversion, and degree-push identities in Z[X]...")
    for q in range(2, 11):
        phi_q = cyclotomic_poly(q)
        # Compute prod_{a=1}^{q-1} (1 - X^a) mod Phi_q(X) and verify == q
        prod = [1]
        for a in range(1, q):
            fac = [0] * (a + 1)
            fac[0] = 1
            fac[a] = -1
            prod = poly_mul(prod, fac)
            _, prod = poly_divmod_monic(prod, phi_q)
        assert prod == [q], f"Unit identity failed for q={q}: {prod} != [{q}]"

        # Check y^2 == (1 + X)y - X and y * (1 + X^{q-1} - X^{q-1}y) == 1 in Z[X]/(X^q - 1)
        one = [1] + [0] * (q - 1)
        X = [0] * q
        X[1] = 1
        Xinv = [0] * q
        Xinv[q - 1] = 1
        one_plus_X = ring_add_xq(one, X, q)
        neg_X = [-v for v in X]
        one_plus_Xinv = ring_add_xq(one, Xinv, q)
        neg_Xinv = [-v for v in Xinv]
        for y in (one, X):
            y2 = ring_mul_xq(y, y, q)
            rhs_y2 = ring_add_xq(ring_mul_xq(one_plus_X, y, q), neg_X, q)
            assert y2 == rhs_y2
            y_inv_expr = ring_add_xq(one_plus_Xinv, ring_mul_xq(neg_Xinv, y, q), q)
            assert ring_mul_xq(y, y_inv_expr, q) == one

    # Exact degree-push identity in Z[X]/(X^q - 1) on {1, X}^n for n=4, q in {2,3,4,5}
    n = 4
    for q in (2, 3, 4, 5):
        one = [1] + [0] * (q - 1)
        X = [0] * q
        X[1] = 1
        one_plus_X = ring_add_xq(one, X, q)
        neg_X = [-v for v in X]
        for A_size in range(n + 1):
            for A in itertools.combinations(range(n), A_size):
                A_set = set(A)
                comp = [j for j in range(n) if j not in A_set]
                for bits in itertools.product((0, 1), repeat=n):
                    ys = [X if b else one for b in bits]
                    lhs = list(one)
                    for y in ys:
                        lhs = ring_mul_xq(lhs, y, q)
                    for i in A:
                        lhs = ring_mul_xq(lhs, ys[i], q)
                    rhs = [0] * q
                    for t_size in range(len(A) + 1):
                        c1 = ring_pow_xq(one_plus_X, t_size, q)
                        c2 = ring_pow_xq(neg_X, len(A) - t_size, q)
                        coeff = ring_mul_xq(c1, c2, q)
                        for T in itertools.combinations(A, t_size):
                            mon = list(one)
                            for idx in list(T) + comp:
                                mon = ring_mul_xq(mon, ys[idx], q)
                            rhs = ring_add_xq(rhs, ring_mul_xq(coeff, mon, q), q)
                    assert lhs == rhs
    print("  PASS: All exact cyclotomic ring identities verified (zero floating-point).")


def test_lemma1_exact_rank():
    print("[2/8] Testing Lemma 1 (exact weak Mod_m-degree on B_r >= ceil(n/2)) and sharpness...")
    cases = [
        (3, 2, 3, 0), (3, 3, 2, 0), (3, 4, 3, 1), (3, 5, 2, 2),
        (4, 3, 2, 0), (4, 3, 5, 1), (4, 4, 3, 2), (4, 5, 2, 0), (4, 6, 5, 3),
        (5, 3, 2, 0), (5, 3, 5, 2), (5, 4, 3, 1), (5, 5, 2, 4), (5, 6, 5, 0),
        (6, 3, 2, 0), (6, 3, 5, 1), (6, 4, 3, 0), (6, 5, 2, 2), (6, 6, 5, 1),
        (7, 3, 2, 0), (7, 3, 5, 0), (7, 5, 2, 1), (7, 5, 3, 2), (7, 4, 3, 3),
    ]
    for n, q, p, r in cases:
        assert gcd(p, q) == 1
        dmax = (n + 1) // 2 - 1
        Br = [x for x in itertools.product((0, 1), repeat=n) if sum(x) % q != r]
        monos = [c for deg in range(dmax + 1) for c in itertools.combinations(range(n), deg)]
        rows = [[1 if all(x[i] for i in c) else 0 for c in monos] for x in Br]
        rk = rank_mod_p(rows, len(monos), p)
        assert rk == len(monos), f"Lemma 1 failed at n={n}, q={q}, p={p}, r={r}: {rk} < {len(monos)}"

    # Verify sharpness d_B = n/2 at (6,3) over F_2 and F_5 and at (10,5) over F_2
    for n, q, p in [(6, 3, 2), (6, 3, 5), (10, 5, 2)]:
        Br = [mask for mask in range(1 << n) if mask.bit_count() % q != 0]
        if p == 2:
            var_bits = [0] * n
            for idx, mask in enumerate(Br):
                m = mask
                while m:
                    lsb = m & -m
                    var_bits[lsb.bit_length() - 1] |= (1 << idx)
                    m ^= lsb
            all_ones = (1 << len(Br)) - 1
            cols_less = []
            for deg in range(n // 2):
                for c in itertools.combinations(range(n), deg):
                    col = all_ones
                    for i in c:
                        col &= var_bits[i]
                    cols_less.append(col)
            assert gf2_rank_bits(cols_less) == len(cols_less)
            cols_eq = list(cols_less)
            for c in itertools.combinations(range(n), n // 2):
                col = all_ones
                for i in c:
                    col &= var_bits[i]
                cols_eq.append(col)
            assert gf2_rank_bits(cols_eq) < len(cols_eq)
        else:
            monos = [c for deg in range(n // 2 + 1) for c in itertools.combinations(range(n), deg)]
            rows = [[1 if all((mask >> i) & 1 for i in c) else 0 for c in monos] for mask in Br]
            assert rank_mod_p(rows, len(monos), p) < len(monos)
    print("  PASS: Lemma 1 full column rank verified on 24 cases; sharpness verified at (6,3) and (10,5).")


def test_lemma2_rank_on_Sr():
    print("[3/8] Testing Lemma 2 (exact surjectivity on S_r and subset rank lower bounds)...")
    cases = [
        (5, 3, 2, 0), (5, 3, 5, 1), (5, 4, 3, 2),
        (6, 3, 2, 0), (6, 3, 5, 2), (6, 5, 2, 1), (6, 4, 3, 0),
        (7, 3, 2, 1), (7, 5, 3, 0), (7, 6, 5, 4),
    ]
    for n, q, p, r in cases:
        D = n // 2
        Sr = [x for x in itertools.product((0, 1), repeat=n) if sum(x) % q == r]
        monos_D = [c for deg in range(D + 1) for c in itertools.combinations(range(n), deg)]
        rows_D = [[1 if all(x[i] for i in c) else 0 for c in monos_D] for x in Sr]
        rk_D = rank_mod_p(rows_D, len(monos_D), p)
        assert rk_D == len(Sr)

        for ell in range(D + 1):
            ncols_ell = sum(comb(n, i) for i in range(ell + 1))
            loss = sum(comb(n, i) for i in range(ell + 1, D + 1))
            # Deterministic subsets of sizes ~1/3, ~1/2, ~2/3 of |S_r|
            for stride, offset in [(2, 0), (2, 1), (3, 0)]:
                sub_rows = [rows_D[idx][:ncols_ell] for idx in range(offset, len(Sr), stride)]
                if not sub_rows:
                    continue
                rk_U = rank_mod_p(sub_rows, ncols_ell, p)
                assert rk_U >= len(sub_rows) - loss
    print("  PASS: Lemma 2 exact surjectivity and subset rank bounds verified.")


def test_lemma3_quantitative():
    print("[4/8] Testing Lemma 3 (exact integer Wallis bound, character sum, and exact rational |S_r| bounds)...")
    # 1. Exact Wallis bound: C(n, floor(n/2))^2 * n <= 4^n for all n = 1..500
    for n in range(1, 501):
        c = comb(n, n // 2)
        assert c * c * n <= (1 << (2 * n))

    # 2. Exact character sum identity in Z[X]/(X^q - 1):
    #    (1 + X)^n == sum_{r=0}^{q-1} |S_r| X^r (mod X^q - 1)
    for q in range(2, 9):
        one_plus_X = [0] * q
        one_plus_X[0] = 1
        one_plus_X[1] = 1
        for n in range(1, 13):
            poly_n = ring_pow_xq(one_plus_X, n, q)
            counts = [0] * q
            for w in range(n + 1):
                counts[w % q] += comb(n, w)
            assert poly_n == counts

    # 3. Exact rational verification of |(|S_r|/2^n - 1/q)| <= ((q-1)/q) * cos(pi/q)^n
    #    for q in {2, 3, 4, 6} where cos^2(pi/q) is exact rational: 0, 1/4, 1/2, 3/4!
    exact_cos_sq = {
        2: Fraction(0, 1),
        3: Fraction(1, 4),
        4: Fraction(1, 2),
        6: Fraction(3, 4),
    }
    for q, csq in exact_cos_sq.items():
        for n in range(1, 20):
            counts = [0] * q
            for w in range(n + 1):
                counts[w % q] += comb(n, w)
            rhs_sq = frac_pow(Fraction(q - 1, q), 2) * frac_pow(csq, n)
            for r in range(q):
                diff = Fraction(counts[r], 1 << n) - Fraction(1, q)
                assert diff * diff <= rhs_sq

    # 4. Exact rational verification of 1 - 2/q^2 <= 1/(1 + 2/q^2) -> e^{-2/q^2} bound via (1 - 2/q^2)
    #    Check the elementary chord inequality used in Lemma 3(3): for q >= 3,
    #    cos^2(pi/q) <= (1 - 2/q^2)^2 at exact values q=3 (1/4 <= 49/81), q=4 (1/2 <= 49/64), q=6 (3/4 <= 289/324)
    for q in (3, 4, 6):
        lhs = exact_cos_sq[q]
        rhs = frac_pow(Fraction(1, 1) - Fraction(2, q * q), 2)
        assert lhs <= rhs
    print("  PASS: Lemma 3 exact integer and rational certificates verified.")


def test_theorem1_nontrivial():
    print("[5/8] Testing Theorem 1 (exact prime-power & composite bounds with strictly positive RHS)...")
    nontrivial_cases = [
        (11, 3, int_pow(2, 20), 0, 1),
        (11, 2, int_pow(3, 10) * int_pow(5, 8), 1, 1),
        (11, 4, int_pow(3, 15), 2, 1),
        (13, 3, int_pow(5, 12), 2, 1),
        (13, 2, int_pow(3, 7) * int_pow(7, 9), 1, 1),
        (15, 5, int_pow(2, 18), 2, 1),
        (15, 2, 3 * 5 * 7, 1, 0),
    ]
    for idx_case, (n, q, m, r, d) in enumerate(nontrivial_cases):
        assert gcd(m, q) == 1
        s = prime_factor_count(m)
        half_ceil = (n + 1) // 2
        half_floor = n // 2
        loss = sum(comb(n, i) for i in range(half_ceil - d, half_floor + 1))
        Sr_cnt = sum(comb(n, w) for w in range(n + 1) if w % q == r)
        rhs_weighted = Sr_cnt - s * loss
        rhs_delta_frac = Fraction(Sr_cnt, s) - Fraction(loss, 1)
        assert rhs_delta_frac > 0, f"Expected strictly positive RHS, got {rhs_delta_frac}"

        min_delta = 1 << n
        for trial in range(12):
            if trial == 0:
                c0, cs = 0, [0] * n
            elif trial == 1:
                c0, cs = 1, [0] * n
            elif trial == 2:
                c0, cs = 0, [1] * n
            elif trial < 7:
                stream = det_stream(1000 * idx_case + 17 * trial + 1, n + 1, 11)
                c0 = stream[0] - 5
                cs = [v - 5 for v in stream[1:]]
            else:
                stream = det_stream(5000 * idx_case + 31 * trial + 7, n + 1, m)
                c0 = stream[0]
                cs = stream[1:]
            vals = [c0 % m]
            wts = [0]
            for i in range(n):
                ci = cs[i] % m
                vals = vals + [(v + ci) % m for v in vals]
                wts = wts + [(w + 1) % q for w in wts]
            dB = 0
            dr = 0
            for v, w in zip(vals, wts):
                if w == r:
                    if v == 0:
                        dr += 1
                else:
                    if v != 0:
                        dB += 1
            assert s * dB + dr >= rhs_weighted
            assert Fraction(dB + dr, 1) >= rhs_delta_frac
            min_delta = min(min_delta, dB + dr)
        print(f"    n={n:2d} q={q} s={s}: |S_r|={Sr_cnt}, min|Delta|={min_delta} >= RHS={rhs_delta_frac} (>0)")
    print("  PASS: Theorem 1 exact integer & Fraction inequalities verified on all nontrivial cases.")


def test_lemma4_and_lemma5():
    print("[6/8] Testing Lemma 4 (Beigel-Tarui Q_K in Z[z]) and Lemma 5 (exhaustive Razborov-Smolensky)...")
    # 1. Exact Z[z] polynomial divisibility and congruences for Q_K(z)
    for K in range(1, 9):
        one_minus_z_K = [((-1) if (j & 1) else 1) * comb(K, j) for j in range(K + 1)]
        series_K = [comb(K + j - 1, j) for j in range(K)]
        prod = poly_mul(one_minus_z_K, series_K)
        Q = [-c for c in prod]
        Q[0] += 1
        assert len(Q) == 2 * K and Q[-1] != 0
        for j in range(K):
            assert Q[j] == 0
        for m in (2, 3, 4, 5, 6, 7):
            mk = int_pow(m, K)
            for z in range(-20, 21):
                val = 0
                zp = 1
                for c in Q:
                    val += c * zp
                    zp *= z
                if z % m == 0:
                    assert val % mk == 0
                if z % m == 1:
                    assert val % mk == 1

    # 2. Exhaustive deterministic verification of Lemma 5 randomized OR over F_p
    for p, u, ell in [(2, 4, 2), (2, 3, 3), (3, 3, 2), (5, 2, 2)]:
        total_vecs = int_pow(p, u * ell)
        # Test zero input x = (0,...,0): exact 0 error
        # Test nonzero input x = (1, 0, 1, ...) and x = (0, ..., 1): exact error == 1 / p^ell
        test_inputs = [
            tuple([0] * u),
            tuple([1] + [0] * (u - 1)),
            tuple([1 if (i % 2 == 0) else 0 for i in range(u)]),
        ]
        for x in test_inputs:
            true_or = 1 if any(x) else 0
            errs = 0
            for flat_r in itertools.product(range(p), repeat=u * ell):
                prod_val = 1
                for a in range(ell):
                    s = 0
                    for j in range(u):
                        s += flat_r[a * u + j] * x[j]
                    s %= p
                    s_pow = int_pow(s, p - 1) % p
                    prod_val = (prod_val * (1 - s_pow)) % p
                out = (1 - prod_val) % p
                if out != true_or:
                    errs += 1
            if true_or == 0:
                assert errs == 0
            else:
                assert Fraction(errs, total_vecs) == Fraction(1, int_pow(p, ell))
    print("  PASS: Lemma 4 exact Z[z] identities and Lemma 5 exhaustive exact error 1/p^ell verified.")


def test_theorem2_exact_counting_and_algebra():
    print("[7/8] Testing Theorem 2 (exact |theta|>W algebra and exact suffix counting identities)...")
    # 1. Exact rational verification of the |theta| > W algebraic inequality:
    #    For all q >= 3 and rational eps_m in (0, 1):
    #    q(q - 2) - (q^2 - 3q + 1) * eps_m > 0
    for q in range(3, 31):
        for num in range(1, 20):
            eps_m = Fraction(num, 20)
            val = Fraction(q * (q - 2), 1) - Fraction(q * q - 3 * q + 1, 1) * eps_m
            assert val > 0

    # 2. Exact counting identities in Theorem 2(b) and Theorem 3 Case 2
    n, m = 8, 3
    n_prime = n - m
    for q in (3, 4, 5):
        for r in range(q):
            Sr = [x for x in itertools.product((0, 1), repeat=n) if sum(x) % q == r]
            Br = [x for x in itertools.product((0, 1), repeat=n) if sum(x) % q != r]
            Er = {Sr[i] for i in range(0, len(Sr), 3)}
            EB = {Br[i] for i in range(0, len(Br), 4)}
            W = {j: [u for u in itertools.product((0, 1), repeat=m) if sum(u) % q == j] for j in range(q)}
            Sp = {j: [xp for xp in itertools.product((0, 1), repeat=n_prime) if sum(xp) % q == j] for j in range(q)}

            # Case 1 counts every element of EB exactly once
            cnt_EB = 0
            for a0 in range(q):
                for xp in Sp[(r - a0) % q]:
                    for s in range(1, q):
                        for u in W[(a0 + s) % q]:
                            if (xp + u) in EB:
                                cnt_EB += 1
            assert cnt_EB == len(EB)

            # Case 2 counts every element of Er exactly (q - 1) times
            cnt_Er = 0
            for a0 in range(q):
                for s0 in range(1, q):
                    for xp in Sp[(r - a0 - s0) % q]:
                        for u in W[(a0 + s0) % q]:
                            if (xp + u) in Er:
                                cnt_Er += 1
            assert cnt_Er == (q - 1) * len(Er)

            # Exact residue-class bijection in Theorem 3 Case 2
            for xp in itertools.product((0, 1), repeat=n_prime):
                bx = (r - sum(xp)) % q
                for s0 in range(1, q):
                    a0 = (bx - s0) % q
                    lhs_set = {(a0 + s) % q for s in range(1, q) if s != s0}
                    rhs_set = {(bx + j) % q for j in range(1, q) if j != (q - s0)}
                    assert lhs_set == rhs_set
    print("  PASS: Theorem 2 exact algebraic inequality and suffix counting/bijection identities verified.")


def test_theorem3_dual_weights_and_eq10():
    print("[8/8] Testing Theorem 3 (exact Fraction dual inequalities and exact Eq. (10))...")
    # 1. Exhaustive exact Fraction verification for q=3, k=1..25
    for k in range(1, 26):
        lam = [Fraction(k, 2 * k - 1)] + [Fraction(1, 2 * k - 1)] * (k - 1)
        assert sum(lam) == Fraction(1, 1)
        target = Fraction(2 * k - 2, 2 * k - 1)
        for x1 in range(k):
            for x2 in range(k):
                val = Fraction(0, 1)
                for a in range(k):
                    w = (1 if x1 < a else 0) + (1 if x2 < a else 0) + (1 if x1 + x2 >= k + a else 0)
                    val += lam[a] * w
                assert val <= target
                if x1 + x2 >= k:
                    assert val == target

    # 2. Exhaustive exact Fraction verification for general q >= 3 geometric weights
    for q, max_k in [(3, 6), (4, 5), (5, 4)]:
        for k in range(1, max_k + 1):
            N = (q - 2) * (k - 1)
            W = [int_pow(q, N - a) for a in range(N + 1)]
            Z = sum(W)
            assert Z == (int_pow(q, N + 1) - 1) // (q - 1)
            target = Fraction(Z - 1, Z)
            for X in itertools.product(range(k), repeat=q - 1):
                S = sum(X)
                val = Fraction(0, 1)
                for a in range(N + 1):
                    w = sum(1 for j0 in range(q - 1) if (S - X[j0]) < a) + (1 if S >= k + a else 0)
                    val += Fraction(W[a], Z) * w
                assert val <= target

    # 3. Exact Fraction verification of Eq. (10) on n=8, m=3, q=3 (exact eps_m = 3/8!)
    n, m, q = 8, 3, 3
    n_prime = n - m
    eps_m = Fraction(3, 8)  # exact: 3 * (1/2)^3 = 3/8
    one_minus_eps = Fraction(1, 1) - eps_m
    W_sets = {j: [u for u in itertools.product((0, 1), repeat=m) if sum(u) % q == j] for j in range(q)}

    def vp_cap(val: int, p: int, cap: int) -> int:
        if val == 0:
            return cap
        c = 0
        while c < cap and val % p == 0:
            val //= p
            c += 1
        return c

    for idx_t, (p, k) in enumerate([(2, 2), (2, 3), (5, 2)]):
        mod = int_pow(p, k)
        r = 0
        stream = det_stream(9001 + 37 * idx_t, n + 1, mod)
        c0 = stream[0]
        cs = stream[1:]
        t_val = {}
        Er, EB = 0, 0
        for x in itertools.product((0, 1), repeat=n):
            v = c0 + sum(ci * xi for ci, xi in zip(cs, x))
            t_val[x] = v
            if sum(x) % q == r:
                if v % mod != 0:
                    Er += 1
            else:
                if v % mod == 0:
                    EB += 1
        for a in range(k):
            mod_ka = int_pow(p, k + a)
            lhs_sum = Fraction(0, 1)
            for a0 in range(q):
                W1 = W_sets[(a0 + 1) % q]
                W2 = W_sets[(a0 + 2) % q]
                sub_err = 0
                for u1 in W1:
                    for u2 in W2:
                        for xp in itertools.product((0, 1), repeat=n_prime):
                            prod_v = (t_val[xp + u1] * t_val[xp + u2]) % mod_ka
                            in_S = (sum(xp) % q == (r - a0) % q)
                            if (in_S and prod_v == 0) or ((not in_S) and prod_v != 0):
                                sub_err += 1
                lhs_sum += Fraction(sub_err, len(W1) * len(W2) * (1 << n_prime))
            lhs_exp = lhs_sum * Fraction(1, q)

            w_exp_sum = Fraction(0, 1)
            for xp in itertools.product((0, 1), repeat=n_prime):
                bx = (r - sum(xp)) % q
                U1 = W_sets[(bx + 1) % q]
                U2 = W_sets[(bx + 2) % q]
                s_loc = 0
                for u1 in U1:
                    x1 = vp_cap(t_val[xp + u1], p, k - 1)
                    for u2 in U2:
                        x2 = vp_cap(t_val[xp + u2], p, k - 1)
                        s_loc += (1 if x1 < a else 0) + (1 if x2 < a else 0) + (1 if x1 + x2 >= k + a else 0)
                w_exp_sum += Fraction(s_loc, len(U1) * len(U2))
            w_exp = w_exp_sum * Fraction(1, 1 << n_prime)
            rhs_exp = Fraction((q - 1) * Er + EB, 1 << n) * Fraction(one_minus_eps.denominator, one_minus_eps.numerator) + w_exp * Fraction(1, q)
            assert lhs_exp <= rhs_exp, f"Eq (10) failed at p={p}, k={k}, a={a}: {lhs_exp} > {rhs_exp}"
    print("  PASS: Theorem 3 exact Fraction dual inequalities and exact Eq. (10) verified.")


if __name__ == "__main__":
    test_cyclotomic_identities()
    test_lemma1_exact_rank()
    test_lemma2_rank_on_Sr()
    test_lemma3_quantitative()
    test_theorem1_nontrivial()
    test_lemma4_and_lemma5()
    test_theorem2_exact_counting_and_algebra()
    test_theorem3_dual_weights_and_eq10()
    print("\nALL 8 PURE-STDLIB EXACT VERIFICATION SUITES PASSED SUCCESSFULLY.")
