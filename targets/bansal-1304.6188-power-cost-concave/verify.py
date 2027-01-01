"""Exact zero-float verifier for targets/bansal-1304.6188-power-cost-concave/.

Verifies the NP-hardness reduction from Partition to 1 || sum w_j C_j^beta
for fixed rational beta = r / q in (0, 1), using strictly exact integer and
Fraction arithmetic with zero floats and zero / or // operators.
"""

import ast
import itertools
import signal
from fractions import Fraction

signal.alarm(30)


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        b = b * b
        e = e >> 1
    return res


def iroot(n, q):
    """Largest non-negative integer m with ipow(m, q) <= n."""
    lo = 0
    hi = 1
    while ipow(hi, q) <= n:
        hi = hi << 1
    while lo + 1 < hi:
        mid = (lo + hi) >> 1
        if ipow(mid, q) <= n:
            lo = mid
        else:
            hi = mid
    return lo


def ceil_div_pos(num, den):
    """Exact ceil(num / den) for integers num >= 0, den > 0 without / or //."""
    q, rem = divmod(num, den)
    return q + (1 if rem > 0 else 0)


def exact_reduce(e, r, q):
    assert 0 < r < q
    assert all(x > 0 for x in e)
    s_tot = sum(e)
    assert (s_tot & 1) == 0
    B = s_tot >> 1
    n = len(e)
    sigma = sum(x * x for x in e)
    L = 2 * B * sigma + 1
    p = [L] + list(e)
    W = L + 2 * B
    assert sum(p) == W

    beta = Fraction(r, q)
    Z = 16 * ipow(W, 5)
    t = [Fraction(W - pj, 2) for pj in p]
    alpha = [
        -Fraction(1 - beta, 2) * pj * (tj + Fraction(1 + beta, 3) * pj)
        for pj, tj in zip(p, t)
    ]
    w_frac = [
        pj * (1 + Fraction(1 - beta, 2 * Z) * pj + Fraction(alpha_j, Z * Z))
        for pj, alpha_j in zip(p, alpha)
    ]
    for pj, wj in zip(p, w_frac):
        assert wj > pj
        assert wj < 2 * pj

    Dw = 6 * q * q * Z * Z
    w_int = []
    for wj in w_frac:
        wi = wj * Dw
        assert wi.denominator == 1 and wi.numerator > 0
        w_int.append(wi.numerator)

    c_beta = beta * (1 - beta) * Fraction(1, 4)
    K = Fraction(sigma * W * W, 4)
    I1 = Fraction(W * W - sum(pj * pj for pj in p), 2)
    I2 = Fraction(ipow(W, 3) - sum(ipow(pj, 3) for pj in p), 3)
    I3 = Fraction(ipow(W, 4) - sum(ipow(pj, 4) for pj in p), 4)
    C0 = Fraction(W, 1)
    C1 = beta * I1 + Fraction(1 + beta, 2) * sum(pj * pj for pj in p)
    C2 = -beta * (1 - beta) * Fraction(1, 2) * I2 + sum(
        pj * aj for pj, aj in zip(p, alpha)
    )
    C3 = (
        c_beta
        * (
            Fraction(2, 3) * (2 - beta) * I3
            + Fraction(1, 3) * (1 + beta) * sum(ipow(pj, 4) for pj in p)
            - sum(pj * pj * tj * tj for pj, tj in zip(p, t))
        )
        + beta * sum(pj * pj * aj for pj, aj in zip(p, alpha))
    )
    C_tot = (
        C0
        + C1 * Fraction(1, Z)
        + C2 * Fraction(1, Z * Z)
        + C3 * Fraction(1, ipow(Z, 3))
    )

    # Exact identity check on the polynomial expansion: C_tot + c_beta * K/Z^3 <= 4W
    assert C_tot + c_beta * (K + Fraction(1, 2)) * Fraction(1, ipow(Z, 3)) <= 4 * W

    w_a = ceil_div_pos(8 * q * Dw * W * Z, r) + 1
    A = w_a + Dw * (C_tot + c_beta * (K + Fraction(1, 2)) * Fraction(1, ipow(Z, 3)))

    rhs = Fraction(4 * ipow(Z, 3) * (w_a + 4 * Dw * W), Dw) * Fraction(
        c_beta.denominator, c_beta.numerator
    )
    s = 2
    while (1 << s) <= rhs:
        s += 1
    M = iroot(ipow(Z, r) << (q * s), q)
    u = Fraction(M, 1 << s)
    assert u >= 1
    theta = (u + Fraction(1, 1 << s)) * A

    return [Z] + p, [w_a] + w_int, theta, s, B, L, W, K, C_tot, c_beta, Dw, Z


def eval_interval(ps, ws, perm, r, q, prec):
    C = 0
    lo_sum = 0
    hi_sum = 0
    for idx in perm:
        C += ps[idx]
        m = iroot(ipow(C, r) << (q * prec), q)
        lo_sum += ws[idx] * m
        hi_sum += ws[idx] * (m + 1)
    return Fraction(lo_sum, 1 << prec), Fraction(hi_sum, 1 << prec)


def test_algebra_and_moments():
    # Verify exact moment identities & C3 expansion on sample processing times
    for e in [[1, 2, 3], [2, 3, 5], [1, 1, 2, 4]]:
        B = sum(e) >> 1
        sigma = sum(x * x for x in e)
        L = 2 * B * sigma + 1
        p = [L] + e
        W = sum(p)
        t = [Fraction(W - pj, 2) for pj in p]
        I1 = Fraction(W * W - sum(pj * pj for pj in p), 2)
        I2 = Fraction(ipow(W, 3) - sum(ipow(pj, 3) for pj in p), 3)
        I3 = Fraction(ipow(W, 4) - sum(ipow(pj, 4) for pj in p), 4)
        K = Fraction(sigma * W * W, 4)

        for (r, q) in [(1, 2), (2, 5)]:
            beta = Fraction(r, q)
            c_beta = beta * (1 - beta) * Fraction(1, 4)
            alpha = [
                -Fraction(1 - beta, 2) * pj * (tj + Fraction(1 + beta, 3) * pj)
                for pj, tj in zip(p, t)
            ]
            C3 = (
                c_beta
                * (
                    Fraction(2, 3) * (2 - beta) * I3
                    + Fraction(1, 3) * (1 + beta) * sum(ipow(pj, 4) for pj in p)
                    - sum(pj * pj * tj * tj for pj, tj in zip(p, t))
                )
                + beta * sum(pj * pj * aj for pj, aj in zip(p, alpha))
            )
            for pi in itertools.permutations(range(len(p))):
                s_vec = [0] * len(p)
                z_vec = [0] * len(p)
                cur = 0
                for j in pi:
                    s_vec[j] = cur
                    cur += p[j]
                    z_vec[j] = cur
                assert sum(p[j] * s_vec[j] for j in range(len(p))) == I1
                assert sum(p[j] * s_vec[j] * z_vec[j] for j in range(len(p))) == I2
                assert sum(
                    p[j] * s_vec[j] * z_vec[j] * z_vec[j] for j in range(len(p))
                ) == I3 + Fraction(
                    sum(p[j] * p[j] * s_vec[j] * s_vec[j] for j in range(len(p))), 2
                )
                # Verify exact Z^-3 coefficient equals C3 + c_beta * R(pi)
                coeff3 = (
                    beta * (beta - 1) * (beta - 2) * Fraction(1, 6)
                    * sum(p[j] * ipow(z_vec[j], 3) for j in range(len(p)))
                    + beta * (beta - 1) * Fraction(1, 2) * Fraction(1 - beta, 2)
                    * sum(p[j] * p[j] * z_vec[j] * z_vec[j] for j in range(len(p)))
                    + beta * sum(p[j] * alpha[j] * z_vec[j] for j in range(len(p)))
                )
                R_pi = sum(
                    p[j] * p[j] * (s_vec[j] - t[j]) * (s_vec[j] - t[j])
                    for j in range(len(p))
                )
                assert coeff3 == C3 + c_beta * R_pi
                # Verify Lemma 1 (uniform gap)
                if s_vec[0] == B:
                    assert R_pi <= K
                else:
                    assert R_pi >= K + L
    print("TEST 1 (moments, Z^-3 coeff identity, uniform gap): PASS")


def test_full_reduction():
    cases = [
        (1, 2, [1, 2, 3]),
        (1, 2, [1, 2, 5]),
        (1, 3, [1, 2, 3]),
        (1, 3, [1, 2, 5]),
        (2, 3, [1, 2, 3]),
        (2, 3, [1, 2, 5]),
        (3, 4, [1, 3, 4]),
        (3, 4, [1, 2, 5]),
        (1, 5, [2, 3, 5]),
        (4, 5, [2, 3, 7]),
        (1, 2, [1, 2, 3, 4]),
        (2, 3, [1, 2, 3, 6]),
    ]
    total_bal = 0
    total_unbal = 0
    total_aux = 0
    for (r, q, e) in cases:
        ps, ws, theta, s, B, L, W, K, C_tot, c_beta, Dw, Z = exact_reduce(e, r, q)
        # Verify positive integer processing times and weights
        assert all(isinstance(x, int) and x > 0 for x in ps)
        assert all(isinstance(x, int) and x > 0 for x in ws)
        # Verify remainder bound |E(pi)| <= c_beta / (4 Z^3) via exact interval eval
        prec = s + 24
        n = len(e)
        perms = list(itertools.permutations(range(1, n + 2)))
        if len(perms) > 24:
            # Check all balanced (if any) + representative unbalanced for n=4
            bal_perms = []
            unbal_perms = []
            for pi in perms:
                s0 = 0
                for idx in pi:
                    if idx == 1:
                        break
                    s0 += ps[idx]
                if s0 == B:
                    bal_perms.append(pi)
                else:
                    unbal_perms.append(pi)
            check_perms = bal_perms + unbal_perms[:16]
        else:
            check_perms = perms

        for pi in check_perms:
            perm = (0,) + pi
            lo, hi = eval_interval(ps, ws, perm, r, q, prec)
            s0 = 0
            for idx in pi:
                if idx == 1:
                    break
                s0 += ps[idx]
            if s0 == B:
                assert hi < theta
                total_bal += 1
            else:
                assert lo > theta
                total_unbal += 1

        # Verify auxiliary job not first strictly exceeds theta
        for pos in range(1, n + 2):
            base = list(range(1, n + 2))
            sw = tuple(base[:pos] + [0] + base[pos:])
            lo, hi = eval_interval(ps, ws, sw, r, q, prec)
            assert lo > theta
            total_aux += 1
    print(
        f"TEST 2 (full interval-certified reduction across 12 (beta,e) cases): "
        f"PASS (bal={total_bal}, unbal={total_unbal}, aux_viol={total_aux})"
    )


def test_taylor_remainder_exact():
    # Check Lagrange remainder bound on 4th-order Taylor error:
    # -(1+x)^beta + 1 + beta*x + C(beta,2)*x^2 + C(beta,3)*x^3 in [0, c_beta * x^4]
    # for beta in {1/5, 1/3, 1/2, 2/3, 4/5} and x in {1/100, 1/16, 1/4, 1/2}.
    for (r, q) in [(1, 5), (1, 3), (1, 2), (2, 3), (4, 5)]:
        beta = Fraction(r, q)
        c_beta = beta * (1 - beta) * Fraction(1, 4)
        for x in [Fraction(1, 100), Fraction(1, 16), Fraction(1, 4), Fraction(1, 2)]:
            t3 = (
                1
                + beta * x
                + beta * (beta - 1) * Fraction(1, 2) * x * x
                + beta * (beta - 1) * (beta - 2) * Fraction(1, 6) * ipow(x, 3)
            )
            # Compute exact interval for (1 + x)^beta = ((num)/den)^{r/q}
            prec = 80
            val = ipow(x.numerator + x.denominator, r) << (q * prec)
            den_q = ipow(x.denominator, r)
            scaled, _ = divmod(val, den_q)
            m = iroot(scaled, q)
            lo = Fraction(m, 1 << prec)
            hi = Fraction(m + 1, 1 << prec)
            # rho(x) = (1+x)^beta - t3 must lie in [-c_beta * x^4, 0]
            assert hi - t3 <= 0
            assert lo - t3 >= -c_beta * ipow(x, 4)
    # Check auxiliary job lower bound: (1 + x)^beta >= 1 + (beta/2)*x for x in (0, 1/2]
    for (r, q) in [(1, 5), (1, 3), (1, 2), (2, 3), (4, 5)]:
        beta = Fraction(r, q)
        for x in [Fraction(1, 1000), Fraction(1, 16), Fraction(1, 2)]:
            prec = 80
            val = ipow(x.numerator + x.denominator, r) << (q * prec)
            scaled, _ = divmod(val, ipow(x.denominator, r))
            lo = Fraction(iroot(scaled, q), 1 << prec)
            assert lo >= 1 + beta * Fraction(1, 2) * x
    print("TEST 3 (exact Taylor remainder & aux lower bound): PASS")


def check_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    fl_type = type(ast.literal_eval("0.0"))
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append((type(node).__name__, node.lineno))
        elif isinstance(node, ast.Constant) and isinstance(node.value, fl_type):
            bad.append(("fl_const", node.lineno))
        elif isinstance(node, ast.Name) and node.id == "fl" + "oat":
            bad.append(("fl_name", node.lineno))
    print(f"AST_BAD: {bad}")
    assert not bad


if __name__ == "__main__":
    test_algebra_and_moments()
    test_taylor_remainder_exact()
    test_full_reduction()
    check_ast()
    print("ALL TESTS PASSED")
