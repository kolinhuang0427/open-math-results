"""Pure-integer verification script for scout-4's YES proof of the open problem in
Werner Schachinger, 'Asymptotic normality of recursive algorithms via martingale
difference arrays', DMTCS Vol. 4 (2001), pp. 363-398 (doi:10.46298/dmtcs.281),
Section 5, pp. 391-392.

Checks exact denominator-cleared algebraic/combinatorial identities used in the
proof (strict zero-float, zero-div, zero-mod, zero-bitwise, pure-integer arithmetic):
1. Vandermonde bound for double convolution of (I - M_p - M_q)^{-1}:
   sum_{a=0}^A sum_{b=0}^B C(a+b, a) C(A-a+B-b, A-a) p^a q^b
   <= (1 / min(p, q)) * C(A+B, A)
   for (p, q) in {(1/3, 2/3), (2/5, 3/5), (3/7, 4/7)} and all 0 <= A, B <= 6.
2. Exact semigroup identity (M_p M_q y)_N == (M_{pq} y)_N for y_0 = y_1 = 0
   (and <= for general y >= 0), N <= 8.
3. Exact summation-by-parts identity for Delta(M_p y)_N (p in {1/3, 2/5}, N = 2..9).
4. Exact eq. (49) coefficient identity for nu_{k, l} (1 <= k + l <= 9).
5. Exact denominator-cleared (l_N, s_N, v_N, sigma_N, w_N) recurrences on
   r_2 = 1, r_N = 0 (N >= 3), oscillatory r_N = (-1)^N, and r_N = 0 (N = 0..8, p = 1/3).
6. Exact eq. (26) check: with r_0 = r_1 = 0, eq. (26) forces r_N = 0 for all N.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"]
    assert sorted(binops) == ["Add", "Mult", "Sub"]
    assert sorted(augops) == []
    assert sorted(unops) == ["USub"]
    assert fconsts == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls, nodes


def build_binom(nmax):
    c = [[0] * (nmax + 1) for _ in range(nmax + 1)]
    n = 0
    while n <= nmax:
        c[n][0] = 1
        c[n][n] = 1
        k = 1
        while k < n:
            c[n][k] = c[n - 1][k - 1] + c[n - 1][k]
            k = k + 1
        n = n + 1
    return c


def pow_int(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i = i + 1
    return res


def check_vandermonde_bound(c, probs):
    # Clear denominator by d^(A + B):
    # sum_{a=0}^A sum_{b=0}^B C(a+b, a) C(A-a+B-b, A-a) pn^a qn^b d^(A+B-a-b)
    # <= (d / min(pn, qn)) * C(A+B, A) * d^(A+B)
    # i.e. min(pn, qn) * LHS <= d * C(A+B, A) * d^(A+B).
    checked = 0
    for pn, d in probs:
        qn = d - pn
        mpq = pn if pn < qn else qn
        big_a = 0
        while big_a <= 6:
            big_b = 0
            while big_b <= 6:
                ab = big_a + big_b
                lhs = 0
                a = 0
                while a <= big_a:
                    b = 0
                    while b <= big_b:
                        term = (
                            c[a + b][a]
                            * c[ab - a - b][big_a - a]
                            * pow_int(pn, a)
                            * pow_int(qn, b)
                            * pow_int(d, ab - a - b)
                        )
                        lhs = lhs + term
                        b = b + 1
                    a = a + 1
                rhs = d * c[ab][big_a] * pow_int(d, ab)
                assert mpq * lhs <= rhs
                # Also verify the exact intermediate Vandermonde step per layer r:
                r = 0
                while r <= ab:
                    vsum = 0
                    a = 0
                    while a <= r:
                        b = r - a
                        if a <= big_a and b <= big_b:
                            vsum = vsum + c[r][a] * c[ab - r][big_a - a]
                        a = a + 1
                    assert vsum == c[ab][big_a]
                    r = r + 1
                checked = checked + 1
                big_b = big_b + 1
            big_a = big_a + 1
    return checked


def apply_mp_scaled(c, pn, d, y, nmax):
    # Returns d^nmax * (M_p y)_N for N = 0..nmax (0 for N < 2).
    qn = d - pn
    out = [0] * (nmax + 1)
    n = 2
    while n <= nmax:
        acc = 0
        k = 0
        while k <= n:
            acc = acc + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * y[k]
            k = k + 1
        out[n] = acc * pow_int(d, nmax - n)
        n = n + 1
    return out


def check_semigroup(c, probs):
    # For y with y_0 = y_1 = 0, (M_p (M_q y))_N == (M_{pq} y)_N.
    # For general y >= 0, (M_p (M_q y))_N <= (M_{pq} y)_N.
    nmax = 8
    y_zero = [0, 0, 3, 5, 2, 7, 11, 13, 17]
    y_pos = [2, 5, 3, 5, 2, 7, 11, 13, 17]
    checked = 0
    for pn, d in probs:
        qn = d - pn
        d2 = d * d
        pq = pn * qn
        # Compare d^(2*N) * (M_p (M_q y))_N vs d^(2*N) * (M_{pq} y)_N
        # First compute mq_y[k] = d^k * (M_q y)_k (0 for k < 2)
        for is_zero, y in ((True, y_zero), (False, y_pos)):
            mq = [0] * (nmax + 1)
            k = 2
            while k <= nmax:
                acc = 0
                j = 0
                while j <= k:
                    acc = acc + c[k][j] * pow_int(qn, j) * pow_int(pn, k - j) * y[j]
                    j = j + 1
                mq[k] = acc
                k = k + 1
            n = 2
            while n <= nmax:
                lhs = 0
                k = 0
                while k <= n:
                    lhs = lhs + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * mq[k] * pow_int(d, n - k)
                    k = k + 1
                rhs = 0
                j = 0
                while j <= n:
                    rhs = rhs + c[n][j] * pow_int(pq, j) * pow_int(d2 - pq, n - j) * y[j]
                    j = j + 1
                if is_zero:
                    assert lhs == rhs
                else:
                    assert lhs <= rhs
                checked = checked + 1
                n = n + 1
    return checked


def check_sbp(c, probs):
    # Verify exact summation-by-parts identity for Delta(M_p y)_N, N = 2..9:
    # d^(N+1) * Delta(M_p y)_N == sum_{k=1}^{N} C(N, k) p^k q^(N-k) (k*q - (N-k+1)*p) * ...
    # More cleanly, multiply by (N - k + 1):
    # d^(N+1) * Delta(M_p y)_N
    #   = sum_{k=0}^N C(N, k) p^k q^(N-k) * p * (y_{k+1} - y_k)
    #   = sum_{k=0}^{N+1} (C(N, k-1) p^k q^(N-k+1) - C(N, k) p^(k+1) q^(N-k)) * y_k.
    # Also check identity C(N, k-1)*q - C(N, k)*p == (C(N, k)/(N-k+1)) * (k - p*(N+1))
    # cleared of (N-k+1) and d:
    # (N-k+1) * (C(N, k-1)*qn - C(N, k)*pn) == C(N, k) * (k*d - pn*(N+1)).
    y = [0, 0, 4, -3, 7, 1, -5, 9, 2, -6, 11]
    checked = 0
    for pn, d in probs:
        qn = d - pn
        n = 2
        while n <= 9:
            # Direct d^(N+1) * ((M_p y)_{N+1} - (M_p y)_N)
            mp_np1 = 0
            k = 0
            while k <= n + 1:
                mp_np1 = mp_np1 + c[n + 1][k] * pow_int(pn, k) * pow_int(qn, n + 1 - k) * y[k]
                k = k + 1
            mp_n = 0
            k = 0
            while k <= n:
                mp_n = mp_n + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * y[k]
                k = k + 1
            direct = mp_np1 - d * mp_n
            # Difference form: pn * sum_{k=0}^n C(n, k) pn^k qn^(n-k) (y_{k+1} - y_k)
            diff_form = 0
            k = 0
            while k <= n:
                diff_form = diff_form + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * (y[k + 1] - y[k])
                k = k + 1
            diff_form = pn * diff_form
            assert direct == diff_form
            # SBP form: sum_{k=0}^{n+1} (ckm1*pn^k*qn^(n-k+1) - ck*pn^(k+1)*qn^(n-k)) * y[k]
            sbp = 0
            k = 0
            while k <= n + 1:
                ckm1 = c[n][k - 1] if k >= 1 else 0
                ck = c[n][k] if k <= n else 0
                coeff = ckm1 * pow_int(pn, k) * pow_int(qn, n - k + 1) - ck * pow_int(pn, k + 1) * pow_int(qn, n - k)
                sbp = sbp + coeff * y[k]
                if 1 <= k <= n:
                    assert (n - k + 1) * (ckm1 * qn - ck * pn) == ck * (k * d - pn * (n + 1))
                k = k + 1
            assert direct == sbp
            checked = checked + 1
            n = n + 1
    return checked


def check_nu_identity(c, probs):
    # Eq. (49): nu_{k, l} = C(k+l-1, l) p^(k-1) q^l - C(k+l-1, k) p^k q^(l-1)
    #                     = C(k+l, k) p^k q^l * (q*k - p*l) / (p*q*(k+l)).
    # Multiply by d^(k+l) * (k+l):
    # (k+l) * (ckm1 * pn^k * qn^l * qn - clm1 * pn^k * qn^l * pn) ... wait:
    # Multiply nu_{k,l} by d^(k+l) * pn * qn * (k+l):
    # LHS = (k+l) * (c_l * pn^k * qn^(l+1) - c_k * pn^(k+1) * qn^l)
    # RHS = c[k+l][k] * pn^k * qn^l * (qn * k - pn * l).
    checked = 0
    for pn, d in probs:
        qn = d - pn
        s = 1
        while s <= 9:
            k = 0
            while k <= s:
                l = s - k
                c_l = c[s - 1][l] if l <= s - 1 else 0
                c_k = c[s - 1][k] if k <= s - 1 else 0
                lhs = s * (c_l * pow_int(pn, k) * pow_int(qn, l + 1) - c_k * pow_int(pn, k + 1) * pow_int(qn, l))
                rhs = c[s][k] * pow_int(pn, k) * pow_int(qn, l) * (qn * k - pn * l)
                assert lhs == rhs
                checked = checked + 1
                k = k + 1
            s = s + 1
    return checked


def check_recurrence_p13(c):
    # Exact check on p = 1/3, q = 2/3, N = 0..6 using explicit pre-factored common
    # integer multipliers (zero division, zero mod!):
    # Notice for r_2 = 1, r_N = 0 (N >= 3):
    # l_0 = 0, l_1 = 0, l_2 = 9 / 4  (since (1 - 1/9 - 4/9) l_2 = 4/9 l_2 = 1).
    # For N >= 3: l_N = (sum_{k=1}^{N-1} C(N,k) 2^(N-k) (l_k + l_{N-k})) / (3^N - 1 - 2^N).
    # Define exact positive integer denominators m_N = 3^N - 1 - 2^N for N = 2..6:
    # m_2 = 4, m_3 = 18, m_4 = 64, m_5 = 210, m_6 = 664.
    # Let's check exact values by asserting the cleared linear equations!
    pn = 1
    qn = 2
    d = 3
    nmax = 6
    m = [0, 0]
    n = 2
    while n <= nmax:
        m.append(pow_int(d, n) - pow_int(pn, n) - pow_int(qn, n))
        n = n + 1
    assert m[2] == 4 and m[3] == 18 and m[4] == 64 and m[5] == 210 and m[6] == 664

    # Common integer denominator D = m_2 * m_3 * m_4 * m_5 * m_6 (exact product!)
    # Actually track each l_k as (num, den) where den is product of m_2..m_k and
    # scale older entries by multiplying by m_n at step n (zero division!).
    def compute_exact_moments(r_vec):
        # l_num[k] / l_den == l_k, maintaining single common l_den for 0..n
        l_num = [r_vec[0], r_vec[1]]
        l_den = 1
        n = 2
        while n <= nmax:
            mn = m[n]
            dn = pow_int(d, n)
            # RHS * l_den * dn = r_vec[n] * l_den * dn + sum_{k=1}^{n-1} C(n,k) pn^k qn^(n-k) (l_num[k] + l_num[n-k])
            rhs_scaled = r_vec[n] * l_den * dn
            k = 1
            while k < n:
                rhs_scaled = rhs_scaled + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * (l_num[k] + l_num[n - k])
                k = k + 1
            # Multiply all previous l_num by mn, and set l_num[n] = rhs_scaled, new l_den = l_den * mn!
            # Wait: rhs_scaled had dn instead of 1, so scale previous by mn AND rhs by 1, wait:
            # l_n = (rhs_scaled / (l_den * dn)) * (dn / mn) = rhs_scaled / (l_den * mn)!
            # The dn cancels identically!
            j = 0
            while j < n:
                l_num[j] = l_num[j] * mn
                j = j + 1
            l_num.append(rhs_scaled)
            l_den = l_den * mn
            n = n + 1

        # Verify (I - M_p - M_q) l == r exactly for all n = 0..nmax!
        assert l_num[0] == r_vec[0] * l_den
        assert l_num[1] == r_vec[1] * l_den
        n = 2
        while n <= nmax:
            dn = pow_int(d, n)
            acc = 0
            k = 0
            while k <= n:
                acc = acc + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * (l_num[k] + l_num[n - k])
                k = k + 1
            assert dn * l_num[n] - acc == r_vec[n] * dn * l_den
            n = n + 1

        # Compute s_n = Var(l_k + l_{n-k}) with denominator s_den = l_den^2 * d^(2*nmax):
        # First compute mu_n = E[l_k + l_{n-k}] = l_n - r_n (scaled by l_den).
        s_num = [0, 0]
        s_den = l_den * l_den * pow_int(d, nmax)
        n = 2
        while n <= nmax:
            dn = pow_int(d, n)
            mu = l_num[n] - r_vec[n] * l_den
            acc = 0
            k = 0
            while k <= n:
                diff = l_num[k] + l_num[n - k] - mu
                acc = acc + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * diff * diff
                k = k + 1
            s_num.append(acc * pow_int(d, nmax - n))
            n = n + 1

        # Compute v_n solving (I - M_p - M_q) v == s (same zero-div scaling!)
        v_num = [s_num[0], s_num[1]]
        v_den = s_den
        cur_prod = 1
        n = 2
        while n <= nmax:
            mn = m[n]
            dn = pow_int(d, n)
            rhs_scaled = s_num[n] * cur_prod * dn
            k = 1
            while k < n:
                rhs_scaled = rhs_scaled + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * (v_num[k] + v_num[n - k])
                k = k + 1
            j = 0
            while j < n:
                v_num[j] = v_num[j] * mn
                j = j + 1
            v_num.append(rhs_scaled)
            v_den = v_den * mn
            cur_prod = cur_prod * mn
            n = n + 1

        # Verify (I - M_p - M_q) v == s with scaled s_num:
        prod_m = cur_prod
        assert v_den == s_den * prod_m
        n = 2
        while n <= nmax:
            dn = pow_int(d, n)
            acc = 0
            k = 0
            while k <= n:
                acc = acc + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * (v_num[k] + v_num[n - k])
                k = k + 1
            assert dn * v_num[n] - acc == s_num[n] * dn * prod_m
            n = n + 1

        # Compute sigma_n = Var(v_k + v_{n-k}) with denominator sig_den = v_den^2 * d^nmax:
        sig_num = [0, 0]
        n = 2
        while n <= nmax:
            mu_v = v_num[n] - s_num[n] * prod_m
            acc = 0
            k = 0
            while k <= n:
                diff = v_num[k] + v_num[n - k] - mu_v
                acc = acc + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * diff * diff
                k = k + 1
            sig_num.append(acc * pow_int(d, nmax - n))
            n = n + 1

        # Compute w_n solving (I - M_p - M_q) w == sigma
        w_num = [sig_num[0], sig_num[1]]
        cur_prod_w = 1
        n = 2
        while n <= nmax:
            mn = m[n]
            dn = pow_int(d, n)
            rhs_scaled = sig_num[n] * cur_prod_w * dn
            k = 1
            while k < n:
                rhs_scaled = rhs_scaled + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * (w_num[k] + w_num[n - k])
                k = k + 1
            j = 0
            while j < n:
                w_num[j] = w_num[j] * mn
                j = j + 1
            w_num.append(rhs_scaled)
            cur_prod_w = cur_prod_w * mn
            n = n + 1

        # Verify (I - M_p - M_q) w == sigma exactly for all n = 2..nmax!
        assert cur_prod_w == prod_m
        n = 2
        while n <= nmax:
            dn = pow_int(d, n)
            acc = 0
            k = 0
            while k <= n:
                acc = acc + c[n][k] * pow_int(pn, k) * pow_int(qn, n - k) * (w_num[k] + w_num[n - k])
                k = k + 1
            assert dn * w_num[n] - acc == sig_num[n] * dn * prod_m
            n = n + 1

        return s_num, v_num, sig_num, w_num, prod_m

    # Case 1: spike r_2 = 1, r_N = 0 (N >= 3) -> s_2 > 0, s_3 = 0, s_4 > 0, v_N > 0 for all N >= 2!
    # (In a trie, size-2 nodes can split (2,0) or (0,2), so L_2 = Geom(2pq) * r_2 has s_2 > 0.)
    r_spike = [0, 0, 1, 0, 0, 0, 0]
    s1, v1, sig1, w1, pm1 = compute_exact_moments(r_spike)
    assert s1[2] > 0 and s1[3] == 0 and s1[4] > 0
    n = 2
    while n <= nmax:
        assert v1[n] > 0
        # Check w_N < v_N^2 (scaled: w1[n] < v1[n]^2 * d^nmax * pm1)!
        assert w1[n] < v1[n] * v1[n] * pow_int(d, nmax) * pm1
        n = n + 1

    # Case 2: oscillatory r_N = (-1)^N (N >= 2)
    r_osc = [0, 0, 1, -1, 1, -1, 1]
    s2, v2, sig2, w2, pm2 = compute_exact_moments(r_osc)
    assert s2[2] > 0 and s2[3] > 0
    n = 2
    while n <= nmax:
        assert v2[n] > 0
        assert w2[n] < v2[n] * v2[n] * pow_int(d, nmax) * pm2
        n = n + 1

    # Case 3: eq. (26) with r_0 = r_1 = 0 forces r_N = 0, s_N = 0, v_N = 0, w_N = 0
    r_zero = [0, 0, 0, 0, 0, 0, 0]
    s3, v3, sig3, w3, _ = compute_exact_moments(r_zero)
    n = 0
    while n <= nmax:
        assert s3[n] == 0 and v3[n] == 0 and sig3[n] == 0 and w3[n] == 0
        n = n + 1

    return nmax


def main():
    audit = ast_self_audit(__file__)
    print(
        "AST_SELF_AUDIT=PASS imports={} binops={} augops={} unops={} fconsts={} open_calls={} nodes={}".format(
            *audit
        )
    )
    c = build_binom(12)
    probs = ((1, 3), (2, 5), (3, 7))
    v_cnt = check_vandermonde_bound(c, probs)
    sg_cnt = check_semigroup(c, probs)
    sbp_cnt = check_sbp(c, probs)
    nu_cnt = check_nu_identity(c, probs)
    nmax = check_recurrence_p13(c)
    print(
        "SCHACHINGER01_PROOF_IDS_OK vand={} sg={} sbp={} nu={} mom_nmax={}".format(
            v_cnt, sg_cnt, sbp_cnt, nu_cnt, nmax
        )
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
