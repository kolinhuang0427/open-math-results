"""Pure-stdlib zero-import exact-integer verification for targets/richardson-math9905079-filbert-binomial-int.

Zero floats, zero complex, zero ast.Div, zero ast.Pow, zero imports.

Verifies:
1. Lemma 1 (Beta integral): I(p, s) == p! * (s-1)! / (p+s)! via recurrence I(0, s) = 1/s
   and I(p, s) = (p/s) * I(p-1, s+1) for p = 0..16, s = 1..12+16-p.
2. Lemma 2 (Shifted Jacobi polynomials): Q_k(x) from the Rodrigues-Leibniz sum satisfies
   exact degree k, [x^k] Q_k = C(2k+r-1, k), Q_k(0) = (-1)^k, matches the monomial expansion
   sum_{a=0}^k (-1)^{k-a} C(k, a) C(k+a+r-1, a) x^a, and satisfies orthogonality and norm
   <Q_k, Q_m> = delta_{k,m} / (2k+r) for r = 1..8, 0 <= m <= k <= 8.
3. Lemma 3 (Explicit inverse): R_n(b_k(r)) * S(n, r) = r * I_n and S(n, r) * R_n(b_k(r)) = r * I_n
   (exact cross-multiplied integer arithmetic) for r = 1..10, n = 1..12, plus symmetry of S.
4. Necessity formula: S_{1,1}(n, r) = n * (n + r - 1) for r = 1..16, n = 1..24.
5. Three-term recurrence and Christoffel-Darboux identity:
   (2n+r-1) * K_{n,r}(x, y) == n * (n+r-1) * P_{n,r}(x, y) with exact integer polynomial
   quotient P_{n,r}(x, y) = (Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y)) / (x - y) in Z[x, y]
   for r = 1..8, n = 1..8.
6. Exact conjecture check: r divides every entry of S(n, r) iff n mod q in (0, 1) for every
   prime power q | r, for all r = 1..16, n = 1..24 (exceeding Richardson's r <= 10, n <= 20).
"""


def gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (a // gcd(a, b)) * b


def neg_one_pow(k):
    return 1 if (k % 2 == 0) else -1


def fact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def comb(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def rat_norm(num, den):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    g = gcd(num, den)
    return (num // g, den // g)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def poly_add(p, q, sp=1, sq=1):
    n = max(len(p), len(q))
    res = [0] * n
    for i in range(n):
        pv = p[i] if i < len(p) else 0
        qv = q[i] if i < len(q) else 0
        res[i] = sp * pv + sq * qv
    return res


def poly_mul(p, q):
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_pow(p, e):
    res = [1]
    for _ in range(e):
        res = poly_mul(res, p)
    return res


def poly_trim(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def Q_rodrigues_leibniz(k, r):
    """Q_k(x) = sum_{a=0}^k (-1)^{k-a} C(k, a) C(k+r-1, a) x^a (1-x)^{k-a}."""
    res = [0]
    one_minus_x = [1, -1]
    for a in range(k + 1):
        coeff = neg_one_pow(k - a) * comb(k, a) * comb(k + r - 1, a)
        term = [0] * a + [coeff]
        term = poly_mul(term, poly_pow(one_minus_x, k - a))
        res = poly_add(res, term)
    return poly_trim(res)


def Q_monomial(k, r):
    """Equivalent expansion sum_{a=0}^k (-1)^{k-a} C(k, a) C(k+a+r-1, a) x^a."""
    return [neg_one_pow(k - a) * comb(k, a) * comb(k + a + r - 1, a) for a in range(k + 1)]


def beta_rat(p, s):
    return rat_norm(fact(p) * fact(s - 1), fact(p + s))


def inner_prod(f, g, r):
    h = poly_mul(f, g)
    acc = (0, 1)
    for p, c in enumerate(h):
        if c != 0:
            acc = rat_add(acc, rat_mul((c, 1), beta_rat(p, r)))
    return acc


def prime_powers_dividing(r):
    """Return all prime powers q = p^e (p prime, e >= 1) dividing r."""
    out = []
    temp = r
    p = 2
    while p * p <= temp:
        if temp % p == 0:
            q = 1
            while temp % p == 0:
                temp = temp // p
                q *= p
                out.append(q)
        p += 1
    if temp > 1:
        out.append(temp)
    return out


def cond_holds(n, r):
    for q in prime_powers_dividing(r):
        rem = n % q
        if rem != 0 and rem != 1:
            return False
    return True


def check_lemma1_beta():
    memo = {}
    for p in range(0, 17):
        for s in range(1, 13 + (16 - p)):
            if p == 0:
                val = (1, s)
            else:
                val = rat_mul((p, s), memo[(p - 1, s + 1)])
            memo[(p, s)] = val
            assert val == beta_rat(p, s), (p, s, val, beta_rat(p, s))
    return "Lemma 1 Beta integral OK (p=0..16, s=1..12+16-p)"


def check_lemma2_jacobi():
    for r in range(1, 9):
        qs = []
        for k in range(0, 9):
            qk = Q_rodrigues_leibniz(k, r)
            qm = Q_monomial(k, r)
            assert qk == qm, (r, k, qk, qm)
            assert len(qk) == k + 1, (r, k, len(qk))
            assert qk[k] == comb(2 * k + r - 1, k), (r, k, qk[k])
            assert qk[0] == neg_one_pow(k), (r, k, qk[0])
            qs.append(qk)
        for k in range(0, 9):
            for m in range(0, k + 1):
                ip = inner_prod(qs[k], qs[m], r)
                exp = (1, 2 * k + r) if k == m else (0, 1)
                assert ip == exp, (r, k, m, ip, exp)
    return "Lemma 2 Rodrigues-Leibniz, degree, leading, Q(0), orthogonality OK (r=1..8, 0<=m<=k<=8)"


def biv_add(A, B, scale_b=1):
    for key, val in B.items():
        nv = A.get(key, 0) + scale_b * val
        if nv == 0:
            A.pop(key, None)
        else:
            A[key] = nv


def check_cd_and_recurrence():
    for r in range(1, 9):
        qs = [Q_rodrigues_leibniz(k, r) for k in range(0, 10)]
        # Verify 3-term recurrence in exact rational arithmetic (no division operator)
        for k in range(0, 9):
            # (2x - 1) Q_k(x) = alpha_k Q_{k+1}(x) + beta_k Q_k(x) + gamma_k Q_{k-1}(x)
            # Clear denominator d = (2k+r-1)(2k+r)(2k+r+1) for k >= 1, or (r+1) for k == 0
            lhs_poly = poly_mul([-1, 2], qs[k])
            alpha = rat_norm(2 * (k + 1) * (k + r), (2 * k + r) * (2 * k + r + 1))
            if k == 0:
                gamma = (0, 1)
                beta = rat_norm(1 - r, r + 1)
            else:
                gamma = rat_norm(2 * k * (k + r - 1), (2 * k + r - 1) * (2 * k + r))
                beta = rat_norm(-(r - 1) * (r - 1), (2 * k + r - 1) * (2 * k + r + 1))
            # Common denominator of alpha, beta, gamma
            cd = lcm(lcm(alpha[1], beta[1]), gamma[1])
            lhs_s = [cd * c for c in lhs_poly]
            a_s = alpha[0] * (cd // alpha[1])
            b_s = beta[0] * (cd // beta[1])
            g_s = gamma[0] * (cd // gamma[1])
            rhs_s = poly_add([a_s * c for c in qs[k + 1]], [b_s * c for c in qs[k]])
            if k >= 1:
                rhs_s = poly_add(rhs_s, [g_s * c for c in qs[k - 1]])
            assert poly_trim(lhs_s) == poly_trim(rhs_s), (r, k, lhs_s, rhs_s)

        # Verify Christoffel-Darboux incrementally for n = 1..8
        K = {}
        for n in range(1, 9):
            k = n - 1
            wt = 2 * k + r
            qk = qs[k]
            for a, ca in enumerate(qk):
                if ca == 0:
                    continue
                for b, cb in enumerate(qk):
                    if cb == 0:
                        continue
                    key = (a, b)
                    nv = K.get(key, 0) + wt * ca * cb
                    if nv == 0:
                        K.pop(key, None)
                    else:
                        K[key] = nv

            # Build P_{n,r}(x, y) = (Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y)) / (x - y) in Z[x, y]
            qn = qs[n]
            qnm1 = qs[n - 1]
            P = {}
            for u, au in enumerate(qn):
                if au == 0:
                    continue
                for v, bv in enumerate(qnm1):
                    if bv == 0 or u == v:
                        continue
                    coeff = au * bv
                    if u > v:
                        for t in range(u - v):
                            key = (u - 1 - t, v + t)
                            nv = P.get(key, 0) + coeff
                            if nv == 0:
                                P.pop(key, None)
                            else:
                                P[key] = nv
                    else:
                        for t in range(v - u):
                            key = (v - 1 - t, u + t)
                            nv = P.get(key, 0) - coeff
                            if nv == 0:
                                P.pop(key, None)
                            else:
                                P[key] = nv

            # Check (x - y) * P == Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y)
            diff_check = {}
            for (i, j), c in P.items():
                biv_add(diff_check, {(i + 1, j): c})
                biv_add(diff_check, {(i, j + 1): -c})
            num = {}
            for u, au in enumerate(qn):
                for v, bv in enumerate(qnm1):
                    if au * bv != 0:
                        biv_add(num, {(u, v): au * bv})
                        biv_add(num, {(v, u): -au * bv})
            assert diff_check == num, (r, n)

            # Check (2n+r-1) * K == n*(n+r-1) * P
            m_lhs = 2 * n + r - 1
            m_rhs = n * (n + r - 1)
            lhs_map = {key: m_lhs * val for key, val in K.items()}
            rhs_map = {key: m_rhs * val for key, val in P.items()}
            assert lhs_map == rhs_map, (r, n)
    return "3-term recurrence & Christoffel-Darboux OK (r=1..8, n=1..8)"


def check_inverse_and_conjecture():
    total_pairs = 0
    int_pairs = 0
    for r in range(1, 17):
        max_n = 24
        qs = [Q_rodrigues_leibniz(k, r) for k in range(max_n)]
        # Incrementally maintain S[i][j] for i, j in 0..n-1
        S = [[0] * max_n for _ in range(max_n)]
        for n in range(1, max_n + 1):
            k = n - 1
            wt = 2 * k + r
            qk = qs[k]
            for a in range(n):
                ca = qk[a]
                if ca == 0:
                    continue
                row = S[a]
                wca = wt * ca
                for b in range(n):
                    row[b] += wca * qk[b]

            # Necessity identity S_{1,1}(n, r) == n*(n+r-1)
            assert S[0][0] == n * (n + r - 1), (r, n, S[0][0])

            # Exact matrix inverse check R_n * S == r * I_n and S * R_n == r * I_n for r<=10, n<=12
            if r <= 10 and n <= 12:
                # Common denominator of all entries b_{i+j-1}(r) = C(i+j+r-2, r) (0-indexed: C(i+j+r, r))
                den_list = [comb(s + r, r) for s in range(2 * n - 1)]
                L = 1
                for d in den_list:
                    L = lcm(L, d)
                # Scaled integer matrix M = L * R_n
                M_row = [L // d for d in den_list]
                for i in range(n):
                    for j in range(n):
                        acc_rs = 0
                        acc_sr = 0
                        for t in range(n):
                            acc_rs += M_row[i + t] * S[t][j]
                            acc_sr += S[i][t] * M_row[t + j]
                        exp = r * L if i == j else 0
                        assert acc_rs == exp, (r, n, i, j, acc_rs, exp)
                        assert acc_sr == exp, (r, n, i, j, acc_sr, exp)
                        assert S[i][j] == S[j][i], (r, n, i, j)

            # Conjecture check: r | S_{i,j}(n, r) for all i, j iff cond_holds(n, r)
            all_div = True
            for i in range(n):
                row = S[i]
                for j in range(n):
                    if row[j] % r != 0:
                        all_div = False
                        break
                if not all_div:
                    break
            pred = cond_holds(n, r)
            assert all_div == pred, (r, n, all_div, pred)
            total_pairs += 1
            if all_div:
                int_pairs += 1

    return f"Inverse, S_11, and conjecture OK ({total_pairs} pairs r=1..16, n=1..24; {int_pairs} integer inverses)"


def main():
    print(check_lemma1_beta())
    print(check_lemma2_jacobi())
    print(check_cd_and_recurrence())
    print(check_inverse_and_conjecture())
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
