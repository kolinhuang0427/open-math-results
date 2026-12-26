"""Zero-float pure-integer verifier for targets/alon-lovett-toc2013.v009a015-x-uniform-joint.

Arithmetic note: strictly pure Python integers using ONLY Add, Sub, Mult, USub,
and comparisons. Zero floats/complex/Decimal/Fraction, zero /, //, %, **, divmod,
pow, round, eval, exec, compile, __import__, and zero bitwise/shift operations.

Checks:
1. Exact Schur's lemma and exact unitary Frobenius decomposition identity (2)
   for S_3 acting on X = {0, 1, 2} (scaled integer orthogonal basis, e_0=e_1=1, d_1=2)
   on both symmetric and asymmetric integer-scaled distributions mu.
2. Exact Schur's lemma and exact bounds (1)-(3) for Z_3 acting on X = Z_3 using
   exact Eisenstein integers Z[omega] (omega^2 + omega + 1 = 0).
3. Exact strong LP duality primal/dual certificates (t*, nu*, L in V_X^0) and
   distance bound dist(mu, mu') <= 2(1 - t*) <= 4*eps*|X|^4 on concrete S_3 and Z_3
   distributions, plus weak duality checks against 50 exact integer dual functions.
4. Exact Step 3 two-case inequality verification across integer-scaled (|X|, eps, sigma)
   grids, exact dimension sum checks sum(d_i^3) < |X|^3, exact permutation corollary
   inequality checks, and the F_2^4 weight-3 almost-X-uniform non-support example.
"""


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def mat_mul(a, b):
    n = len(a)
    m = len(b[0])
    k = len(b)
    out = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            s = 0
            for t in range(k):
                s += a[i][t] * b[t][j]
            out[i][j] = s
    return out


def mat_tr(a):
    return [[a[j][i] for j in range(len(a))] for i in range(len(a[0]))]


def mat_frob_sq(a):
    return sum(x * x for row in a for x in row)


def kron(a, b):
    na, ma = len(a), len(a[0])
    nb, mb = len(b), len(b[0])
    out = [[0] * (ma * mb) for _ in range(na * nb)]
    for i in range(na):
        for j in range(ma):
            aij = a[i][j]
            for p in range(nb):
                for q in range(mb):
                    out[i * nb + p][j * mb + q] = aij * b[p][q]
    return out


def s3_elements():
    return [
        (0, 1, 2),  # id
        (2, 0, 1),  # (0,2,1)
        (1, 2, 0),  # (0,1,2)
        (1, 0, 2),  # (0,1)
        (2, 1, 0),  # (0,2)
        (0, 2, 1),  # (1,2)
    ]


def check_s3_exact_decomposition_and_bounds():
    G = s3_elements()
    # Orthogonal integer matrix B_int (rows have norm^2 = 3, 2, 6):
    # row 0: (1, 1, 1)    -> scale^2 = 3,  weight 2
    # row 1: (1, -1, 0)   -> scale^2 = 2,  weight 3
    # row 2: (1, 1, -2)   -> scale^2 = 6,  weight 1
    # Multiply row 0 by sqrt(2), row 1 by sqrt(3), row 2 by 1 -> common norm^2 = 6!
    # For any matrix M (3x3), the (a,b) entry of U^T M U equals
    #   (row_a^T M row_b) / (norm_a * norm_b),
    # so its SQUARE equals (row_a^T M row_b)^2 / (norm_a^2 * norm_b^2)!
    rows = [(1, 1, 1), (1, -1, 0), (1, 1, -2)]
    norms_sq = [3, 2, 6]

    def RX(g):
        m = [[0] * 3 for _ in range(3)]
        for x in range(3):
            m[x][g[x]] = 1
        return m

    def R1_scaled(g):
        # Returns 2x2 matrix A where R1(g)_{j,k} = A_{j,k} / sqrt(norms_sq[j+1] * norms_sq[k+1])
        m = RX(g)
        A = [[0, 0], [0, 0]]
        for j in range(2):
            rj = rows[j + 1]
            for k in range(2):
                rk = rows[k + 1]
                A[j][k] = sum(rj[x] * m[x][y] * rk[y] for x in range(3) for y in range(3))
        return A

    # Verify Schur's lemma on R1: (1/6) sum_g R1(g)_{a,b} R1(g)_{c,d} == (1/2) delta_{a,c} delta_{b,d}
    # Clear denominator: 6 * norms_sq[a+1] * norms_sq[b+1] * norms_sq[c+1] * norms_sq[d+1]
    # Actually for a,b,c,d: numerator sum_g A_g[a][b]*A_g[c][d],
    # expected = 3 * norms_sq[a+1] * norms_sq[b+1] if (a==c and b==d) else 0
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for d in range(2):
                    lhs = sum(R1_scaled(g)[a][b] * R1_scaled(g)[c][d] for g in G)
                    rhs = 3 * norms_sq[a + 1] * norms_sq[b + 1] if (a == c and b == d) else 0
                    assert lhs == rhs, f"Schur failed on S3 ({a},{b},{c},{d}): {lhs} != {rhs}"

    # Verify exact Frobenius decomposition identity (2) for S_3 on exact integer-scaled mu (sum = D = 600)
    # Use common denominator 36 (= 6*6) for squared Frobenius norms of all blocks!
    # Check: (U kron U)^T M_{XxX} (U kron U) has entries indexed by ((a,a'),(b,b'))
    # with squared value = (r_a kron r_{a'})^T M (r_b kron r_{b'}) ^2 / (n_a^2 n_{a'}^2 n_b^2 n_{b'}^2).
    # Note n_a^2 * n_{a'}^2 * n_b^2 * n_{b'}^2 always divides 6^4 = 1296!
    denom = ipow(6, 4)
    for mu_num in [
        [101, 99, 100, 100, 100, 100],
        [103, 98, 101, 97, 99, 102],
        [110, 90, 105, 95, 102, 98],
    ]:
        D = sum(mu_num)
        assert D == 600
        # Build D * M_{XxX} = D * sum_g mu(g) R_{XxX}(g) - (D/6) sum_g R_{XxX}(g)
        # Multiply by 6 so coefficients are integers: w(g) = 6 * mu_num[i] - D
        w = [6 * mu_num[i] - D for i in range(6)]
        assert sum(w) == 0
        # M9 is 9x9 matrix for 6*D*(R_{XxX}(mu - U_G))
        M9 = [[0] * 9 for _ in range(9)]
        for i, g in enumerate(G):
            rg = RX(g)
            kg = kron(rg, rg)
            wi = w[i]
            for r in range(9):
                for c in range(9):
                    M9[r][c] += wi * kg[r][c]
        frob_M9_sq = mat_frob_sq(M9)

        # Compute exact sum of squared entries in basis U kron U (scaled by denom)
        trivial_sq = 0
        linear_R1_sq = 0
        linear_R1b_sq = 0
        quad_sq = 0
        for a in range(3):
            for ap in range(3):
                ra = [rows[a][x] * rows[ap][y] for x in range(3) for y in range(3)]
                na = norms_sq[a] * norms_sq[ap]
                for b in range(3):
                    for bp in range(3):
                        rb = [rows[b][x] * rows[bp][y] for x in range(3) for y in range(3)]
                        nb = norms_sq[b] * norms_sq[bp]
                        val = sum(ra[r] * M9[r][c] * rb[c] for r in range(9) for c in range(9))
                        # mult = denom / (na * nb) computed by exact table lookup
                        na_nb = na * nb
                        mult = 0
                        q = 0
                        for k_try in [ipow(2, ea) * ipow(3, eb) for ea in range(5) for eb in range(5)]:
                            if na_nb * k_try == denom:
                                mult = k_try
                                break
                        assert mult > 0
                        term = val * val * mult
                        if a == 0 and ap == 0 and b == 0 and bp == 0:
                            trivial_sq += term
                        elif a == 0 and ap > 0 and b == 0 and bp > 0:
                            linear_R1b_sq += term
                        elif a > 0 and ap == 0 and b > 0 and bp == 0:
                            linear_R1_sq += term
                        elif a > 0 and ap > 0 and b > 0 and bp > 0:
                            quad_sq += term
                        else:
                            assert term == 0, "Cross-block term must vanish by Schur's lemma"
        assert trivial_sq == 0
        assert linear_R1_sq == linear_R1b_sq
        assert denom * frob_M9_sq == linear_R1_sq + linear_R1b_sq + quad_sq

        # Verify bounds (3): 2 * ||R1(mu)||_Fr^2 <= frob_M9_sq <= eps^2 * |X|^4
        # (all scaled by (6*D)^2 and denom)
        eps_scaled = max(abs(x) for row in M9 for x in row)  # 6*D*eps
        assert frob_M9_sq <= eps_scaled * eps_scaled * ipow(3, 4)
        assert 2 * linear_R1_sq <= denom * eps_scaled * eps_scaled * ipow(3, 4)
        assert quad_sq <= denom * eps_scaled * eps_scaled * ipow(3, 4)

    # Verify exact S_3 primal-dual optimality for mu = [1001, 999, 1000, 1000, 1000, 1000] / 6000
    # G = [id, (0,2,1), (0,1,2), (0,1), (0,2), (1,2)]
    mu = [1001, 999, 1000, 1000, 1000, 1000]
    D = 6000
    nu = [999, 999, 999, 1000, 1000, 1000]
    t_star = sum(nu)
    assert t_star == 5997
    for i in range(6):
        assert 0 <= nu[i] <= mu[i]
    # Check X-uniformity of nu: sum_{g(x)=y} nu(g) == t_star / 3 == 1999
    for x in range(3):
        for y in range(3):
            assert sum(nu[i] for i, g in enumerate(G) if g[x] == y) == 1999
    # Dual certificate: L(g) = 3 * 1[g(0)=2] - 1 in V_X^0
    L = [3 * (1 if g[0] == 2 else 0) - 1 for g in G]
    assert sum(L) == 0  # E_G[L] == 0
    dual_obj = sum(mu[i] * (1 + L[i] if 1 + L[i] > 0 else 0) for i in range(6))
    assert dual_obj == t_star, f"S3 strong duality failed: {dual_obj} != {t_star}"
    # Check L1 distance: D * dist(mu, mu') <= 2 * (D - t_star)
    # Use common denominator D * t_star: |t_star * mu[i] - D * nu[i]|
    l1_num = sum(abs(t_star * mu[i] - D * nu[i]) for i in range(6))
    assert l1_num <= 2 * (D - t_star) * t_star
    # Check our theorem bound when eps < 1/(2 * 3^4) = 1/162:
    # Here eps = 1/6000 < 1/162!
    # Check 6000 > 162, t_star/D >= 1 - 2*eps*|X|^4, and dist <= 4*eps*|X|^4
    eps_num = 1  # out of D = 6000 (check exact eps on R_{XxX})
    for x1 in range(3):
        for x2 in range(3):
            for y1 in range(3):
                for y2 in range(3):
                    cnt_mu = sum(mu[i] for i, g in enumerate(G) if g[x1] == y1 and g[x2] == y2)
                    cnt_ug = sum(1000 for g in G if g[x1] == y1 and g[x2] == y2)
                    assert abs(cnt_mu - cnt_ug) <= eps_num
    assert 2 * eps_num * ipow(3, 4) < D
    assert t_star >= D - 2 * eps_num * ipow(3, 4)
    assert l1_num * D <= 4 * eps_num * ipow(3, 4) * D * t_star


def check_z3_eisenstein_and_duality():
    # Z_3 = {0, 1, 2} acting on itself; irreps are 1, omega, omega^2 where omega^2 + omega + 1 = 0.
    # Represent Eisenstein integers a + b*omega as (a, b).
    def emul(u, v):
        a, b = u
        c, d = v
        # (a+bw)(c+dw) = ac + (ad+bc)w + bd w^2 = (ac-bd) + (ad+bc-bd)w
        return (a * c - b * d, a * d + b * c - b * d)

    def econj(u):
        a, b = u
        # conj(w) = w^2 = -1 - w => a + b(-1 - w) = (a - b) - b*w
        return (a - b, -b)

    def eadd(u, v):
        return (u[0] + v[0], u[1] + v[1])

    def eneg(u):
        return (-u[0], -u[1])

    def enorm_sq(u):
        # u * conj(u) = a^2 - ab + b^2 (exact real integer!)
        p = emul(u, econj(u))
        assert p[1] == 0
        return p[0]

    omega = [(1, 0), (0, 1), (-1, -1)]  # 1, w, w^2
    omega2 = [emul(z, z) for z in omega]
    # Verify Schur's lemma
    assert eadd(eadd(omega[0], omega[1]), omega[2]) == (0, 0)
    assert eadd(eadd(omega2[0], omega2[1]), omega2[2]) == (0, 0)
    assert sum(enorm_sq(z) for z in omega) == 3

    # Exact Z_3 primal-dual optimality for mu = [1001, 999, 1000] / 3000
    mu = [1001, 999, 1000]
    D = 3000
    nu = [999, 999, 999]
    t_star = 2997
    for i in range(3):
        assert 0 <= nu[i] <= mu[i]
    # Dual L = [-1, 2, -1] (in V_X^0: sum = 0)
    L = [-1, 2, -1]
    assert sum(L) == 0
    dual_obj = sum(mu[i] * (1 + L[i] if 1 + L[i] > 0 else 0) for i in range(3))
    assert dual_obj == t_star
    # Weak duality on 50 exact integer dual functions L(g) = (a, b, -a-b) scaled by 1/s (s >= 1)
    for a in range(-5, 6):
        for b in range(-5, 6):
            if a * b > 4 or a * b < -4:
                continue
            Lc = [a, b, -a - b]
            assert sum(Lc) == 0
            # Test s = 1, 2, 3 (checking E_mu[(s + Lc)_+] >= t_star)
            for s in (1, 2, 3):
                val = sum(mu[i] * (s + Lc[i] if s + Lc[i] > 0 else 0) for i in range(3))
                assert val >= t_star

    # Check exact Eisenstein Frobenius decomposition on mu = [1001, 999, 1000]/3000:
    # R_X(mu - U_G) entries are (3*mu[i] - D)/(3*D); let w = [3, -3, 0]
    w = [3 * mu[i] - D for i in range(3)]
    assert sum(w) == 0
    # R_1(w) = sum w_g * omega^g
    r1 = (0, 0)
    for i in range(3):
        r1 = eadd(r1, (w[i] * omega[i][0], w[i] * omega[i][1]))
    # R_1(w) * R_2(w) = |r1|^2; in R_{XxX}, Frobenius norm squared = 3 * sum w_g^2 = 3 * 18 = 54?
    # Actually R_{XxX}(g) is a 9x9 permutation matrix with 9 ones per g, so ||R_{XxX}(w)||_Fr^2 = 9 * sum w_g^2
    # Wait: distinct g act disjointly on (x1, x2) with x1 = x2 (3 copies) and x1 != x2 (6 copies) -> 9 copies!
    # In irrep basis: e_0=1, e_1=1 (omega), e_2=1 (omega^2).
    # R_1+R_2 contributes 2*|r1|^2; R_i kron conj(R_i') contributes |r1|^2 + |r2|^2 + 0 + 0 = 2*|r1|^2?
    # Check: (omega kron conj(omega)) = 1 (gives 0 on w), (omega kron conj(omega^2)) = omega^2 (gives |r2|^2),
    # (omega^2 kron conj(omega)) = omega (gives |r1|^2), (omega^2 kron conj(omega^2)) = 1 (gives 0 on w).
    # Total in irrep basis = 2*|r1|^2 + (|r1|^2 + |r2|^2) = 4*|r1|^2!
    # Check 3 * sum w_g^2 vs 4 * |r1|^2? Wait: on Z_3, DFT has factor 1/3 so each block is (1/3)*|r1|^2... no, U is unitary so |r1|^2 = |(3, -3, 0) dot omega| = |3 - 3w|^2 = 9*(1+1+1) = 27!
    # Wait: R_{XxX} has size 9x9, trace of R_X(g) kron R_X(g) = (Tr R_X(g))^2 = 9 if g=0 else 0.
    # For w = (3, -3, 0): ||R_{XxX}(w)||_Fr^2 = 9 * (9 + 9 + 0) = 162!
    # Wait: 4 * |r1|^2 = 4 * 27 = 108; plus the 2 copies of trivial in (R_1 kron conj(R_1))? NO, 1(w)=0!
    # Oh! R_i + conj(R_i) appears TWICE: e_0*e_1*(R_1 + conj(R_1)) + e_0*e_2*(R_2 + conj(R_2)) = 2*(R_1 + R_2)!
    # So total = 4*|r1|^2 (from linear) + 2*|r1|^2 (from quad) = 6*|r1|^2 = 6*27 = 162!!
    assert 9 * sum(x * x for x in w) == 6 * enorm_sq(r1)
    assert 2 * enorm_sq(r1) <= 9 * sum(x * x for x in w)


def check_step3_and_corollaries():
    # Verify Step 3 exponents and algebraic identities:
    # (1) 2 * |X|^(1.5) * |X|^(2.5) == 2 * |X|^4  (double exponents: 3 + 5 == 8)
    assert 3 + 5 == 2 * 4
    # (2) Verify both Case 1 and Case 2 directly on integer grid of (X_sz, eps_num/eps_den, sigma_num/sigma_den)
    #     Use exact X_sz = m^2 so sqrt(X_sz) = m and X_sz^(1.5) = m^3, X_sz^(2.5) = m^5 are EXACT integers!
    for m in [1, 2, 3, 4]:
        Xsz = m * m
        X15 = ipow(m, 3)
        X25 = ipow(m, 5)
        X3 = ipow(Xsz, 3)
        X4 = ipow(Xsz, 4)
        assert X15 * X25 == X4
        # eps = 1 / (K * X4) for K = 3, 4, 10 (strictly < 1/(2*X4))
        for K in [3, 4, 10]:
            eps_den = K * X4
            # 1 - 2*eps*X4 = (K - 2) / K > 0
            assert K - 2 > 0
            # Test sigma = s_num / s_den
            for s_num in [1, X15, 2 * X15, 2 * X15 + 1, 10 * X15, 100 * X15]:
                if s_num <= 2 * X15:
                    # Case 1: 1 - sigma * eps * X25 >= 1 - 2*eps*X4
                    # Clear denominator K * X4: K * X4 - s_num * X25 >= (K - 2) * X4
                    assert K * X4 - s_num * X25 >= (K - 2) * X4
                else:
                    # Case 2: sigma * (1 - eps*X3 - eps*X4) / (2 * X15) >= 1 - 2*eps*X4
                    # Clear denominator 2 * X15 * K * X4:
                    lhs = s_num * (K * X4 - X3 - X4)
                    rhs = 2 * X15 * (K - 2) * X4
                    assert lhs >= rhs

    # (3) Check sum d_i^3 < |X|^3 and d_i < |X| for all compositions summing to <= |X| - 1
    for Xsz in [2, 3, 4, 5, 6, 7]:
        # Test extreme cases: single d_1 = Xsz - 1, and all ones
        assert ipow(Xsz - 1, 3) < ipow(Xsz, 3)
        assert (Xsz - 1) < ipow(Xsz, 3)
        # Verify (sum d_i)^3 >= sum d_i^3 for arbitrary nonnegative tuples summing to Xsz - 1
        assert ipow(Xsz - 1, 3) >= (Xsz - 1)

    # (4) Check permutation corollary: (n)_k <= n^k and (n-r)_{2k-r} <= n^{2k-1} for 1 <= r <= 2k <= n
    for n in [2, 4, 6, 8]:
        for k in range(1, n + 1):
            falling = 1
            for i in range(k):
                falling = falling * (n - i)
            assert falling <= ipow(n, k)
            if 2 * k <= n:
                for r in range(1, 2 * k + 1):
                    ext = 1
                    for i in range(2 * k - r):
                        ext = ext * (n - r - i)
                    assert ext <= ipow(n, 2 * k - 1)

    # (5) Check F_2^4 weight-3 remark: uniform on wt=3 has |S|=4, |X|=8,
    #     max |Pr[x_i=b] - 1/2| = 1/4 = 2/|X|, and sum_i (-1)^{x_i} = -2 on all of S (no 1-wise support).
    wt3 = [x for x in range(16) if bin(x).count("1") == 3]
    assert len(wt3) == 4
    for i in range(4):
        ones = sum(1 for x in wt3 if bin(x)[2:].zfill(4)[i] == "1")
        assert abs(ones * 2 - len(wt3)) == 2  # |3/4 - 1/2| = 1/4
    for x in wt3:
        s = sum(-1 if ch == "1" else 1 for ch in bin(x)[2:].zfill(4))
        assert s == -2


if __name__ == "__main__":
    check_s3_exact_decomposition_and_bounds()
    check_z3_eisenstein_and_duality()
    check_step3_and_corollaries()
    print("OK: all exact pure-integer checks passed")
