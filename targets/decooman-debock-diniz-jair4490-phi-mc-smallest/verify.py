"""Independent pure-integer verifier for de Cooman, De Bock & Diniz (JAIR 52, 2015).

Scope: targets/decooman-debock-diniz-jair4490-phi-mc-smallest/PROOF.md
Verifies (pure reduced (num, den) integer-pair rationals, zero float/div/pow):
  1. SUITE1_PS_SEPARATION: exact p_s(theta_H, theta_T) = 1 - (4(s+1)/s) theta_H theta_T
     across 8 exact rational s > 0 and 32 (s, s') pairs: p_s in Phi_SC,
     AM-GM + monotonicity and Di_A(p_s | alpha) > 0 on Delta^s_A,
     Di_A(p_s | (a/2, a/2)) == (s - a)/(s(a + 1)) < 0 on Delta^{s'}_A, and
     Bernstein/multinomial degree-2 lift f_s = s/(2(s+1)) - I_{HT^}.
  2. SUITE2_PHI_MC_AND_Q: exact Dirichlet moment identity (2) for q_{n,n,mu}
     across n = 1..5 and 8 s > 0 values (lower bound mu < n/(n+s), upper bound
     mu >= n/(n+s) via exact witness alpha in Delta^{s'}_A, strict separation at
     mu = n/(n+s) via q_{1,1,1/(1+s)}, and exact q_{n,k,mu} evaluation confirming
     phi_{Psi^s}(n,k) = phi^s_MC(n,k) = 0 for n = k = 0 and 0 <= k < n <= 5).
  3. SUITE3_CLOSED_SP3_AND_PREV: closed-simplex (SP3) failure witness
     I^0_{B,A}(p_s) (cross-checked via trivariate Dirichlet moments), radial-
     scaling norm bound on Delta^{s+delta} setminus Delta^s, monotonicity
     H^{s2}_IDM <= H^{s1}_IDM, and B1 exclusion of 0 via general bivariate
     polynomial evaluation and Dirichlet expectation.
"""

import ast
import signal


def ast_audit(path):
    """Self-audit enforcing pure-integer, stdlib-minimal, no-CLI contract."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {"pow", "eval", "exec", "compile", "input", "__import__", "float", "complex"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden true division operator '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden power operator '**'")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"forbidden float/complex literal: {node.value!r}")
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "sys" and node.attr == "argv":
                raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden_calls, f"forbidden call: {node.func.id}"
                if node.func.id == "open":
                    assert len(node.args) >= 1
                    arg0 = node.args[0]
                    assert isinstance(arg0, ast.Name) and arg0.id in ("__file__", "path")
    return nodes


def gcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y:
        x, y = y, x % y
    return x


def qnorm(num, den):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = gcd(num, den)
    return (num // g, den // g)


def qadd(a, b):
    return qnorm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return qnorm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return qnorm(a[0] * b[0], a[1] * b[1])


def qdiv_exact(a, b):
    assert b[0] != 0
    return qnorm(a[0] * b[1], a[1] * b[0])


def qabs(a):
    return (-a[0], a[1]) if a[0] < 0 else a


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qeq(a, b):
    return a[0] == b[0] and a[1] == b[1]


def qmin(a, b):
    return a if qle(a, b) else b


def rising(x, r):
    """Exact rational rising factorial x^{(r)} = x (x+1) ... (x+r-1)."""
    res = (1, 1)
    for j in range(r):
        res = qmul(res, qadd(x, (j, 1)))
    return res


def binom(n, k):
    """Exact integer binomial coefficient C(n, k)."""
    assert 0 <= k <= n
    r = k if k <= n - k else n - k
    res = 1
    for i in range(r):
        res = (res * (n - i)) // (i + 1)
    return res


def qpow(x, e):
    """Exact rational non-negative integer power x^e (with 0^0 = 1)."""
    assert e >= 0
    res = (1, 1)
    for _ in range(e):
        res = qmul(res, x)
    return res


def eval_bivar(poly, th, tt):
    """Exact evaluation of bivariate monomial dict {(eh, et): (num, den)}."""
    acc = (0, 1)
    for (eh, et), coeff in poly.items():
        acc = qadd(acc, qmul(coeff, qmul(qpow(th, eh), qpow(tt, et))))
    return acc


def di_bivar(poly, ah, at):
    """Exact bivariate Dirichlet expectation Di_A(poly | (ah, at))."""
    aa = qadd(ah, at)
    acc = (0, 1)
    for (eh, et), coeff in poly.items():
        mom = qdiv_exact(qmul(rising(ah, eh), rising(at, et)), rising(aa, eh + et))
        acc = qadd(acc, qmul(coeff, mom))
    return acc


def di_trivar(poly, ah, at, au):
    """Exact trivariate Dirichlet expectation Di_A(poly | (ah, at, au))."""
    aa = qadd(qadd(ah, at), au)
    acc = (0, 1)
    for (eh, et, eu), coeff in poly.items():
        num = qmul(qmul(rising(ah, eh), rising(at, et)), rising(au, eu))
        mom = qdiv_exact(num, rising(aa, eh + et + eu))
        acc = qadd(acc, qmul(coeff, mom))
    return acc


def ps_poly(s):
    """Monomial dict for p_s(theta_H, theta_T) = 1 - (4(s+1)/s) theta_H theta_T."""
    coeff = qdiv_exact(qmul((4, 1), qadd(s, (1, 1))), s)
    return {(0, 0): (1, 1), (1, 1): qsub((0, 1), coeff)}


def q_nk_mu_poly(n, k, mu):
    """Monomial dict for q_{n,k,mu} = (theta_H - mu) C(n, k) theta_H^k theta_T^{n-k}."""
    c = (binom(n, k), 1)
    return {
        (k + 1, n - k): c,
        (k, n - k): qmul(qsub((0, 1), c), mu),
    }


def eval_ps(s, th, tt):
    """p_s(th, tt) = 1 - (4(s+1)/s) * th * tt."""
    coeff = qdiv_exact(qmul((4, 1), qadd(s, (1, 1))), s)
    return qsub((1, 1), qmul(coeff, qmul(th, tt)))


def di_ps(s, ah, at):
    """Di_A(p_s | (ah, at)) = 1 - (4(s+1)/s) * (ah*at)/(aA*(aA+1))."""
    aa = qadd(ah, at)
    moment = qdiv_exact(qmul(ah, at), qmul(aa, qadd(aa, (1, 1))))
    coeff = qdiv_exact(qmul((4, 1), qadd(s, (1, 1))), s)
    return qsub((1, 1), qmul(coeff, moment))


def di_theta_h_pow(ah, at, r):
    aa = qadd(ah, at)
    return qdiv_exact(rising(ah, r), rising(aa, r))


def di_q_nn_mu(n, mu, ah, at):
    """Exact Dirichlet expectation Di_A((theta_H - mu) theta_H^n | (ah, at))."""
    return qsub(di_theta_h_pow(ah, at, n + 1), qmul(mu, di_theta_h_pow(ah, at, n)))


def s_grid():
    return [
        (1, 100), (1, 3), (1, 2), (1, 1),
        (2, 1), (7, 5), (10, 1), (100, 1),
    ]


def suite1_ps_separation():
    """Verify p_s in Phi^s_MC, p_s not in Psi^s, and degree-2 Bernstein lift f_s."""
    one = (1, 1)
    zero = (0, 1)
    half = (1, 2)
    ps_pos = 0
    ps_neg = 0
    lift_checks = 0

    for s in s_grid():
        # Vertices: p_s(1, 0) = p_s(0, 1) = 1 > 0 => p_s in Phi_SC
        assert qeq(eval_ps(s, one, zero), one)
        assert qeq(eval_ps(s, zero, one), one)

        # Probes inside open ball Delta^s_A (alpha_H > 0, alpha_T > 0, alpha_A < s)
        for frac_total in ((1, 100), (1, 4), (1, 2), (9, 10), (9999, 10000)):
            aa = qmul(s, frac_total)
            assert qlt(zero, aa) and qlt(aa, s)
            for frac_h in ((1, 100), (1, 5), (1, 2), (4, 5), (99, 100)):
                ah = qmul(aa, frac_h)
                at = qsub(aa, ah)
                assert qlt(zero, ah) and qlt(zero, at)
                # AM-GM + monotonicity check
                mom = qdiv_exact(qmul(ah, at), qmul(aa, qadd(aa, one)))
                amgm = qdiv_exact(aa, qmul((4, 1), qadd(aa, one)))
                lim = qdiv_exact(s, qmul((4, 1), qadd(s, one)))
                assert qle(mom, amgm) and qlt(amgm, lim)
                val = di_ps(s, ah, at)
                assert qlt(zero, val), f"s={s} alpha={(ah, at)} val={val}"
                ps_pos += 1

        # Exact separation for s' > s via a = (s + s')/2, alpha = (a/2, a/2) in Delta^{s'}_A
        for bump in ((1, 1000), (1, 10), (1, 1), s):
            sp = qadd(s, bump)
            assert qlt(s, sp)
            a = qmul(half, qadd(s, sp))
            assert qlt(s, a) and qlt(a, sp)
            ah = qmul(half, a)
            at = ah
            got = di_ps(s, ah, at)
            expected = qdiv_exact(qsub(s, a), qmul(s, qadd(a, one)))
            assert qeq(got, expected) and qlt(got, zero)
            ps_neg += 1

        # Degree-2 Bernstein / multinomial lift f_s = s/(2(s+1)) - I_{HT^}
        c_fs = qdiv_exact(s, qmul((2, 1), qadd(s, one)))
        assert qlt(zero, c_fs)
        # On A^2: f_s(H, H) = c_fs, f_s(H, T) = f_s(T, H) = c_fs - 1, f_s(T, T) = c_fs.
        # Mn^2_A(f_s) = c_fs * th^2 + 2*(c_fs - 1)*th*tt + c_fs * tt^2 = c_fs - 2*th*tt = c_fs * p_s
        for th in (zero, (1, 5), (1, 3), half, (3, 4), one):
            tt = qsub(one, th)
            mn2 = qadd(
                qadd(
                    qmul(c_fs, qmul(th, th)),
                    qmul(qmul((2, 1), qsub(c_fs, one)), qmul(th, tt)),
                ),
                qmul(c_fs, qmul(tt, tt)),
            )
            rhs = qmul(c_fs, eval_ps(s, th, tt))
            assert qeq(mn2, rhs)
            lift_checks += 1

    return f"SUITE1_PS_SEPARATION=PASS ps_pos={ps_pos} ps_neg={ps_neg} lift={lift_checks}"


def suite2_phi_mc_and_q():
    """Verify exact equation (2) for q_{n,n,mu}, phi_{Psi^s}(n,k) = phi^s_MC(n,k), and separation."""
    zero = (0, 1)
    one = (1, 1)
    half = (1, 2)
    eq2_checks = 0
    lower_checks = 0
    upper_checks = 0
    sep_q11 = 0

    for s in s_grid():
        for n in range(1, 6):
            nq = (n, 1)
            phi_val = qdiv_exact(nq, qadd(nq, s))

            # Check equation (2) identity matches raw Dirichlet moment subtraction
            for frac_t in ((1, 5), (1, 2), (9, 10)):
                aa = qmul(s, frac_t)
                ah = qmul(aa, (1, 3))
                at = qsub(aa, ah)
                mu_test = qmul(half, phi_val)
                lhs = di_q_nn_mu(n, mu_test, ah, at)
                lhs_bivar = di_bivar(q_nk_mu_poly(n, n, mu_test), ah, at)
                factor = di_theta_h_pow(ah, at, n)
                rhs = qmul(factor, qsub(qdiv_exact(qadd(ah, nq), qadd(aa, nq)), mu_test))
                assert qeq(lhs, rhs) and qeq(lhs, lhs_bivar)
                eq2_checks += 1

            # Lower bound: mu <= 0 and 0 < mu < n/(n+s)
            mu_cands = [(-1, 2), zero, qmul((1, 2), phi_val), qmul((99, 100), phi_val)]
            for mu in mu_cands:
                assert qlt(mu, phi_val)
                if qle(mu, zero):
                    sp = qadd(s, one)
                else:
                    sp = qmul(half, qadd(s, qsub(qdiv_exact(nq, mu), nq)))
                assert qlt(s, sp)
                assert qlt(mu, qdiv_exact(nq, qadd(nq, sp)))
                # Boundary values q_{n,n,mu}(0, 1) == 0, q_{n,n,mu}(1, 0) == 1 - mu > 0
                assert qlt(zero, qsub(one, mu))
                # Check positive on Delta^{sp}_A probes
                for ft in ((1, 10), (1, 2), (99, 100)):
                    aa = qmul(sp, ft)
                    for fh in ((1, 100), (1, 2), (99, 100)):
                        ah = qmul(aa, fh)
                        at = qsub(aa, ah)
                        assert qlt(zero, di_q_nn_mu(n, mu, ah, at))
                        lower_checks += 1

            # Upper bound: mu >= n/(n+s) via exact PROOF.md Step 3(2) witness
            for mu in (phi_val, qadd(phi_val, (1, 100))):
                for bump in ((1, 1000), (1, 10), one):
                    sp = qadd(s, bump)
                    a = qmul(half, qadd(s, sp))
                    ah = qmin(
                        qmul(half, a),
                        qdiv_exact(qmul(nq, qsub(a, s)), qmul((2, 1), qadd(nq, s))),
                    )
                    at = qsub(a, ah)
                    assert qlt(zero, ah) and qlt(zero, at)
                    assert qeq(qadd(ah, at), a) and qlt(a, sp)
                    assert qlt(di_q_nn_mu(n, mu, ah, at), zero)
                    upper_checks += 1

        # Strict separation of D^1_{H,T}|(1,0) via q_{1,1,1/(1+s)} in Phi^s_MC minus Psi^s
        mu1 = qdiv_exact(one, qadd(one, s))
        assert qlt(zero, qsub(one, mu1))  # q_{1,1,mu1}(1,0) > 0 => in Phi_SC
        for ft in ((1, 10), (1, 2), (999, 1000)):
            aa = qmul(s, ft)
            for fh in ((1, 100), (1, 2), (99, 100)):
                ah = qmul(aa, fh)
                at = qsub(aa, ah)
                assert qlt(zero, di_q_nn_mu(1, mu1, ah, at))  # in Phi^s_IDM
                sep_q11 += 1
        # Fails Psi^s for s' = s + 1/100
        sp1 = qadd(s, (1, 100))
        a1 = qmul(half, qadd(s, sp1))
        ah1 = qmin(qmul(half, a1), qdiv_exact(qsub(a1, s), qmul((2, 1), qadd(one, s))))
        at1 = qsub(a1, ah1)
        assert qlt(di_q_nn_mu(1, mu1, ah1, at1), zero)

    # Verify phi_{Psi^s}(n, k) = phi^s_MC(n, k) = 0 for n = k = 0 and 0 <= k < n <= 5
    # via exact evaluation of q_{n,k,mu} = (theta_H - mu) C(n, k) theta_H^k theta_T^{n-k}.
    zero_pairs = [(0, 0)] + [(n, k) for n in range(1, 6) for k in range(n)]
    zero_cases = 0
    zero_witnesses = 0
    neg_mu = (-1, 100)
    int_probes = (((1, 5), (4, 5)), (half, half), ((4, 5), (1, 5)))
    for n, k in zero_pairs:
        # For mu > 0: q_{n,k,mu} fails Phi_SC (hence fails Phi^s_MC and Psi^s).
        for mu in ((1, 100), half):
            qp = q_nk_mu_poly(n, k, mu)
            if k == 0:
                val_t = eval_bivar(qp, zero, one)
                assert qeq(val_t, qsub(zero, mu)) and qlt(val_t, zero)
                zero_witnesses += 1
            else:
                assert qeq(eval_bivar(qp, one, zero), zero)
                assert qeq(eval_bivar(qp, zero, one), zero)
                th_neg = qmul(half, mu)
                th_pos = qmul(half, qadd(one, mu))
                assert qlt(eval_bivar(qp, th_neg, qsub(one, th_neg)), zero)
                assert qlt(zero, eval_bivar(qp, th_pos, qsub(one, th_pos)))
                zero_witnesses += 1
        # For mu = -1/100 < 0: q_{n,k,mu} satisfies Phi_SC and Di_A > 0 on probes.
        qp_neg = q_nk_mu_poly(n, k, neg_mu)
        if k == 0:
            val_t = eval_bivar(qp_neg, zero, one)
            assert qeq(val_t, qsub(zero, neg_mu)) and qlt(zero, val_t)
            if n == 0:
                assert qlt(zero, eval_bivar(qp_neg, one, zero))
            else:
                assert qeq(eval_bivar(qp_neg, one, zero), zero)
        else:
            assert qeq(eval_bivar(qp_neg, one, zero), zero)
            assert qeq(eval_bivar(qp_neg, zero, one), zero)
        for th, tt in int_probes:
            assert qlt(zero, eval_bivar(qp_neg, th, tt))
            zero_witnesses += 1
        for ah, at in (((1, 10), (1, 10)), ((1, 2), (3, 2)), ((5, 1), (1, 2))):
            assert qlt(zero, di_bivar(qp_neg, ah, at))
            zero_witnesses += 1
        zero_cases += 1

    return (
        f"SUITE2_PHI_MC_AND_Q=PASS eq2={eq2_checks} lower={lower_checks} "
        f"upper={upper_checks} sep_q11={sep_q11} zero_cases={zero_cases} "
        f"zero_w={zero_witnesses}"
    )


def suite3_closed_sp3_and_prev():
    """Verify closed-simplex SP3 failure, radial scaling, monotonicity, and B1 exclusion."""
    zero = (0, 1)
    one = (1, 1)
    half = (1, 2)
    sp3_checks = 0
    sp3_tri = 0
    rad_checks = 0

    # 1. Closed-simplex (SP3) failure for B = {H, T} subset A = {H, T, U}, r = 0
    for s in s_grid():
        coeff = qdiv_exact(qmul((4, 1), qadd(s, one)), s)
        # I^0_{B,A}(p_s) = (theta_H + theta_T)^2 - coeff * theta_H * theta_T
        i0_ps = {
            (2, 0, 0): one,
            (1, 1, 0): qsub((2, 1), coeff),
            (0, 2, 0): one,
        }
        ps_p = ps_poly(s)
        for frac_a in ((1, 4), (1, 2), (9, 10), one):
            aa = qmul(s, frac_a)
            for frac_u in ((1, 100), (1, 4), (1, 2)):
                au = qmul(aa, frac_u)
                ab = qsub(aa, au)
                assert qlt(zero, au) and qlt(zero, ab) and qlt(ab, s)
                for frac_h in ((1, 10), (1, 2), (9, 10)):
                    ah = qmul(ab, frac_h)
                    at = qsub(ab, ah)
                    num = qsub(
                        qmul(ab, qadd(ab, one)),
                        qmul(coeff, qmul(ah, at)),
                    )
                    den = qmul(aa, qadd(aa, one))
                    lhs = qdiv_exact(num, den)
                    lhs_tri = di_trivar(i0_ps, ah, at, au)
                    assert qeq(lhs_tri, lhs)
                    sp3_tri += 1
                    rhs = qdiv_exact(qmul(ab, qsub(s, ab)), qmul(s, den))
                    assert qle(rhs, lhs) and qlt(zero, rhs) and qlt(zero, lhs)
                    sp3_checks += 1
        # At (s/2, s/2) in closed ball: Di_B(p_s | (s/2, s/2)) == 0
        sh = qmul(half, s)
        assert qeq(di_ps(s, sh, sh), zero)
        assert qeq(di_bivar(ps_p, sh, sh), zero)

    # 2. Equal-lower-prevision radial scaling on Delta^{s+delta} setminus Delta^s
    for s in ((1, 3), (1, 1), (7, 5), (10, 1)):
        min_1_sh = qmin(one, qmul(half, s))
        for d_frac in ((1, 10), (1, 100)):
            delta = qmul(min_1_sh, d_frac)
            assert qlt(zero, delta) and qlt(delta, min_1_sh)
            scale_target = qsub(s, qmul(half, delta))
            for off_frac in (zero, (1, 2), (9, 10)):
                aa = qadd(s, qmul(delta, off_frac))
                assert qle(s, aa) and qlt(aa, qadd(s, delta))
                for fh in ((1, 5), (1, 2), (4, 5)):
                    ah = qmul(aa, fh)
                    at = qsub(aa, ah)
                    ratio = qdiv_exact(scale_target, aa)
                    ah_p = qmul(ratio, ah)
                    at_p = qmul(ratio, at)
                    aa_p = qadd(ah_p, at_p)
                    assert qeq(aa_p, scale_target)
                    assert qlt(qmul(half, s), aa_p) and qlt(aa_p, s)
                    l1_diff = qadd(qabs(qsub(ah, ah_p)), qabs(qsub(at, at_p)))
                    exp_diff = qadd(qsub(aa, s), qmul(half, delta))
                    assert qeq(l1_diff, exp_diff)
                    assert qlt(l1_diff, qmul((2, 1), delta))
                    rad_checks += 1

    # 3. Monotonicity check: H^{s2}_IDM <= H^{s1}_IDM for s1 < s2 (witness p_{s1})
    s1, s2 = (1, 1), (2, 1)
    a_mid = (3, 2)
    ps1_poly = ps_poly(s1)
    ps2_poly = ps_poly(s2)
    assert qlt(di_ps(s1, qmul(half, a_mid), qmul(half, a_mid)), zero)
    assert qeq(di_bivar(ps1_poly, qmul(half, a_mid), qmul(half, a_mid)),
               di_ps(s1, qmul(half, a_mid), qmul(half, a_mid)))
    assert qlt(zero, di_ps(s1, (1, 4), (1, 4)))
    assert qeq(di_bivar(ps1_poly, (1, 4), (1, 4)), di_ps(s1, (1, 4), (1, 4)))
    assert qeq(eval_bivar(ps1_poly, (1, 3), (2, 3)), eval_ps(s1, (1, 3), (2, 3)))

    # B1 check: 0 polynomial vanishes identically (failing Prop. 18 p != 0)
    # and satisfies Di_A(0 | alpha) == 0 (not > 0) across Delta^s_A probes.
    b1_probes = 0
    zero_polys = ({}, {(0, 0): zero}, {(0, 0): zero, (1, 1): zero})
    for zp in zero_polys:
        for th in (zero, (1, 5), half, (4, 5), one):
            assert qeq(eval_bivar(zp, th, qsub(one, th)), zero)
            b1_probes += 1
        for s in s_grid():
            for ft in ((1, 10), half, (9, 10)):
                aa = qmul(s, ft)
                for fh in ((1, 4), half, (3, 4)):
                    ah = qmul(aa, fh)
                    at = qsub(aa, ah)
                    dval = di_bivar(zp, ah, at)
                    assert qeq(dval, zero) and not qlt(zero, dval)
                    b1_probes += 1

    # 4. Also confirm (s2 > s1) witness p_{s2} lies in H^{s2}_IDM <= H^{s1}_IDM
    assert qlt(zero, di_ps(s2, (1, 2), (1, 2)))
    assert qeq(di_bivar(ps2_poly, (1, 2), (1, 2)), di_ps(s2, (1, 2), (1, 2)))
    assert qlt(zero, di_ps(s2, qmul(half, a_mid), qmul(half, a_mid)))
    assert qeq(di_bivar(ps2_poly, qmul(half, a_mid), qmul(half, a_mid)),
               di_ps(s2, qmul(half, a_mid), qmul(half, a_mid)))

    return (
        f"SUITE3_CLOSED_SP3_AND_PREV=PASS sp3={sp3_checks} sp3_tri={sp3_tri} "
        f"radial={rad_checks} b1_probes={b1_probes} mono_b1=OK"
    )


def main():
    signal.alarm(30)
    nodes = ast_audit(__file__)
    print(f"AST_AUDIT=PASS nodes={nodes}")
    print(suite1_ps_separation())
    print(suite2_phi_mc_and_q())
    print(suite3_closed_sp3_and_prev())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
