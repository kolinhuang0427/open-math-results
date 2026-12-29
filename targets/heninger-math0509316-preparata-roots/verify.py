"""Zero-import, zero-float, exact-integer verifier for Heninger-Rains-Sloane
(arXiv:math/0509316v4, L738-740): Preparata code weight enumerators in P_{2^{2m-3}}.
"""


def exact_div(a, b):
    q, r = divmod(a, b)
    if r != 0:
        raise AssertionError("Non-exact division: " + str(a) + " by " + str(b))
    return q


def v2(n):
    if n == 0:
        raise AssertionError("v2(0) undefined")
    if n < 0:
        n = -n
    c = 0
    while (n & 1) == 0:
        n >>= 1
        c += 1
    return c


def comb_row(n):
    row = [1] * (n + 1)
    for k in range(1, n + 1):
        row[k] = exact_div(row[k - 1] * (n - k + 1), k)
    return row


def pmul(a, b, mod=0, max_len=0):
    la = len(a)
    lb = len(b)
    out_len = la + lb - 1
    if max_len > 0 and out_len > max_len:
        out_len = max_len
    out = [0] * out_len
    for i in range(la):
        ai = a[i]
        if ai == 0:
            continue
        hi = out_len - i
        if hi > lb:
            hi = lb
        if mod > 0:
            for j in range(hi):
                out[i + j] = (out[i + j] + ai * b[j]) % mod
        else:
            for j in range(hi):
                out[i + j] += ai * b[j]
    return out


def ppow(a, e, mod=0, max_len=0):
    res = [1]
    base = [x % mod for x in a] if mod > 0 else list(a)
    if max_len > 0 and len(base) > max_len:
        base = base[:max_len]
    while e > 0:
        if e & 1:
            res = pmul(res, base, mod, max_len)
        e >>= 1
        if e > 0:
            base = pmul(base, base, mod, max_len)
    return res


def kerdock_dist(m):
    # N = 4^m = 2^(2m), s = 2^m
    N = 1 << (2 * m)
    s = 1 << m
    half = N >> 1
    shalf = s >> 1
    outer = (N * N >> 1) - N
    B = {
        0: 1,
        half - shalf: outer,
        half: (N << 1) - 2,
        half + shalf: outer,
        N: 1,
    }
    total = 0
    for cnt in B.values():
        assert cnt > 0
        total += cnt
    assert total == N * N
    return N, s, B


def preparata_macwilliams(m):
    N, s, B = kerdock_dist(m)
    A = [0] * (N + 1)
    for j, cnt in B.items():
        km2 = 1
        km1 = N - (j << 1)
        A[0] += cnt * km2
        A[1] += cnt * km1
        for w in range(1, N):
            kw = exact_div((N - (j << 1)) * km1 - (N - w + 1) * km2, w + 1)
            A[w + 1] += cnt * kw
            km2 = km1
            km1 = kw
    denom = 1 << (4 * m)
    A = [exact_div(val, denom) for val in A]
    # Basic invariants of W_{P(2m)}
    assert A[0] == 1
    assert A[N] == 1
    for w in range(1, 6):
        assert A[w] == 0
    for w in range(N + 1):
        if w & 1:
            assert A[w] == 0
        assert A[w] == A[N - w]
    assert 360 * A[6] == N * (N - 1) * (N - 2) * (N - 4)
    return N, s, A


def direct_gk(k):
    s = 1 << k
    shalf = s >> 1
    row_s = comb_row(s)
    row_sh = comb_row(shalf)
    div = 1 << (2 * k - 1)
    g = [0] * (s + 1)
    for w in range(0, s + 1, 2):
        idx = w >> 1
        sgn = -1 if (idx & 1) else 1
        num = row_s[w] - sgn * row_sh[idx]
        g[w] = exact_div(num, div)
    return g


def check_in_P_2power_mod(f, r, max_deg):
    # By Theorem ThTaylor (verified separately below), for r = 2^a (a >= 1),
    # f in P_r iff f mod (2*r) in P_r. Returns (ok, bad_k, rem).
    assert r >= 2 and (r & (r - 1)) == 0
    mod = r << 1
    g = [0] * (max_deg + 1)
    g[0] = 1
    for k in range(1, max_deg + 1):
        gr = ppow(g[:k], r, mod, k + 1)
        val = gr[k] if k < len(gr) else 0
        rem = (f[k] - val) % mod
        q, r_rem = divmod(rem, r)
        if r_rem != 0:
            return False, k, rem
        g[k] = q % mod
    return True, -1, 0


def check_exact_integral_root_mod_x(f, r, max_deg):
    # Directly extract h(x) in 1 + x Z[x] such that h(x)^r === f(x) (mod x^{max_deg+1})
    # using exact unreduced integer arithmetic up to max_deg.
    h = [0] * (max_deg + 1)
    h[0] = 1
    for k in range(1, max_deg + 1):
        hr = ppow(h[:k], r, 0, k + 1)
        val = hr[k] if k < len(hr) else 0
        h[k] = exact_div(f[k] - val, r)
    check = ppow(h, r, 0, max_deg + 1)
    for k in range(max_deg + 1):
        assert check[k] == f[k]


def main():
    # 1. Verify Lemma 1 (exact g_k in Z[x] and recursion g_{k+1} = (1-x^2)^{2^{k-1}} g_k + 2^{2k-2} g_k^2)
    g_list = {}
    for k in range(1, 7):
        g_list[k] = direct_gk(k)
    assert g_list[1] == [0, 0, 1]
    assert g_list[2] == [0, 0, 1, 0, 0]
    for k in range(1, 6):
        gk = g_list[k]
        qk = ppow([1, 0, -1], 1 << (k - 1))
        t1 = pmul(qk, gk)
        t2 = pmul(gk, gk)
        scale = 1 << (2 * k - 2)
        gkp_exp = [0] * len(g_list[k + 1])
        for i, v in enumerate(t1):
            gkp_exp[i] += v
        for i, v in enumerate(t2):
            gkp_exp[i] += scale * v
        assert gkp_exp == g_list[k + 1]
    print("OK Lemma 1: recursion verified for k=1..6")

    # 2. Verify Lemma 2 squaring congruence: (1-x^2)^{2^{j+3}} === (1+x^8)^{2^{j+1}} (mod 2^{j+2})
    for j in range(0, 7):
        mod = 1 << (j + 2)
        lhs = ppow([1, 0, -1], 1 << (j + 3), mod)
        rhs = ppow([1, 0, 0, 0, 0, 0, 0, 0, 1], 1 << (j + 1), mod)
        assert lhs == rhs
    print("OK Lemma 2: squaring congruence verified for j=0..6")

    # 3. Verify ThTaylor coefficient integrality: 2^{r(a+1)} * C(1/2^a, r) in Z for a=1..6, r=1..18
    for a in range(1, 7):
        n = 1 << a
        fact = 1
        prod_num = 1
        for r in range(1, 19):
            fact *= r
            prod_num *= 1 - (r - 1) * n
            num = (1 << r) * prod_num
            exact_div(num, fact)
    print("OK ThTaylor: 2-adic coefficient integrality verified for a=1..6, r=1..18")

    # 4. Verify Parts 1, 2, 3 and exact decomposition (3) for m = 2, 3, 4, 5
    for m in range(2, 6):
        N, s, A = preparata_macwilliams(m)
        r = 1 << (2 * m - 3)
        mod = 1 << (2 * m - 2)
        assert mod == (r << 1)
        assert N == (r << 3)

        # Verify exact decomposition (3) non-tautologically for all m = 2, 3, 4, 5
        gm = g_list[m]
        g2m = direct_gk(2 * m)
        q2m = ppow([1, 0, -1], N >> 1)
        q_diff = ppow([1, 0, -1], (N - s) >> 1)
        mid = pmul(q_diff, gm)
        scale = 1 << (2 * m - 1)
        recon = [0] * (N + 1)
        for i, v in enumerate(q2m):
            recon[i] += v
        for i, v in enumerate(mid):
            recon[i] += (scale - 1) * v
        for i, v in enumerate(g2m):
            recon[i] += v
        assert recon == A

        # Verify telescoping congruence g_{2m} === (1-x^2)^{(N-s)/2} g_m (mod 2^{2m-2})
        # directly against g2m = direct_gk(2*m)!
        gm_mod = [x % mod for x in gm]
        g2m_mod = [x % mod for x in g2m]
        q_diff_mod = ppow([1, 0, -1], (N - s) >> 1, mod)
        prod_mod = pmul(q_diff_mod, gm_mod, mod)
        assert g2m_mod == prod_mod

        # Also verify exact Lemma 1 step mod 2^{2m-2} from k=m to k=2m-1 for m=4,5
        cur_g = gm_mod
        for k in range(m, 2 * m):
            qk_mod = ppow([1, 0, -1], 1 << (k - 1), mod)
            cur_g = pmul(qk_mod, cur_g, mod)
        assert cur_g == g2m_mod

        # Verify Part 1: W_{P(2m)}(x) === (1 + x^8)^{2^{2m-3}} (mod 2^{2m-2})
        tgt = ppow([1, 0, 0, 0, 0, 0, 0, 0, 1], r, mod)
        assert len(tgt) == N + 1
        for w in range(N + 1):
            assert A[w] % mod == tgt[w]

        # Verify Part 2 via mod mu_r check (full degree N) and literal 2^{m-3} for m >= 4
        ok, bk, rem = check_in_P_2power_mod(A, r, N)
        assert ok, (m, bk, rem)
        if m >= 4:
            r_lit = 1 << (m - 3)
            ok_lit, bk_lit, rem_lit = check_in_P_2power_mod(A, r_lit, N)
            assert ok_lit, (m, bk_lit, rem_lit)

        # Direct exact integer root extraction up to min(N, 64) for m=2,3,4,5 (full N for m=2,3)
        lim = N if m <= 3 else 64
        check_exact_integral_root_mod_x(A, r, lim)

        # Verify Part 3: exact sharpness v_2(A_8) == 2m-3 and W_{P(2m)} not in P_{2^{2m-2}}
        assert A[8] % mod == r
        assert v2(A[8]) == 2 * m - 3
        ok_next, bk_next, rem_next = check_in_P_2power_mod(A, mod, 16)
        assert (not ok_next) and bk_next == 8 and (rem_next % mod) == r
        print(
            "OK m="
            + str(m)
            + " N="
            + str(N)
            + " r=2^"
            + str(2 * m - 3)
            + "="
            + str(r)
            + " A_6="
            + str(A[6])
            + " v2(A_8)="
            + str(v2(A[8]))
        )

    print("PASS")


if __name__ == "__main__":
    main()
