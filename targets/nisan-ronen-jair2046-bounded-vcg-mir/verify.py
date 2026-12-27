"""Pure-integer AST-audited verifier for Nisan & Ronen (JAIR 29, 2007) Open Question 1.

Checks (using exact integer cross-multiplication; zero floats, complex numbers, division,
modulo, exponentiation, shifts, or bitwise ops):
1. All algebraic inequalities of Lemma 1 (interior tie-free perturbation w') across
   exact boundary cases (M=1, M=100; |S|=1, 2, 3; w_r(s)=M for all s != empty; w_r(s)=0).
2. All algebraic inequalities of Lemma 2 (bounded forcing profile z_r, both Case A y_r=empty
   and Case B y_r!=empty, including y_r=S and v_r(y_r)=M) and Step 4 downward-induction
   welfare margin >= gamma / 2.
3. Exact truthfulness and non-maximality in full range O_full = k(V) for Proposition 1
   (k_tie on n=2, S={a,b}) over all monotone valuations in {0,1,2,3,4}^3 with free disposal
   (3,025 profile pairs checked exhaustively), plus tie-free strict witness v in tilde{V}_400
   with g(v, ({a},{b})) = 500 > 301 = g(v, k_tie(v)).
4. Affine-based generalization sanity check (a_i > 0, arbitrary a_0).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    banned_names = {"float", "complex", "pow", "divmod", "eval", "exec", "Fraction", "Decimal"}
    imports = []
    bad = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append(("float_const", node.lineno))
        elif isinstance(node, banned_ops):
            bad.append((type(node).__name__, getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    bad.append(("import_" + alias.name, node.lineno))
        elif isinstance(node, ast.ImportFrom):
            bad.append(("import_from", node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name_" + node.id, node.lineno))
    if bad:
        raise AssertionError("AST audit failed: " + repr(bad))
    return nodes, sorted(set(imports))


def rat_le(an, ad, bn, bd):
    assert ad > 0 and bd > 0
    return an * bd <= bn * ad


def rat_lt(an, ad, bn, bd):
    assert ad > 0 and bd > 0
    return an * bd < bn * ad


def rat_min(pairs):
    best = pairs[0]
    for p in pairs[1:]:
        if rat_lt(p[0], p[1], best[0], best[1]):
            best = p
    return best


def verify_lemma1_bounds(m_bound, s_size, alpha_num, alpha_den, w_vals):
    """Check Lemma 1 exact inequalities for one agent with rho_r at both cube corners."""
    # c1 = min(1/4, alpha / (8*M))
    c1 = rat_min([(1, 4), (alpha_num, 8 * alpha_den * m_bound)])
    # c2 = c1 * M / (4 * |S|)
    c2 = (c1[0] * m_bound, c1[1] * 4 * s_size)
    # eps_cap = c1 * M / 2
    eps_cap = (c1[0] * m_bound, c1[1] * 2)
    # mu_cap = 3 * c2 / 4
    mu_cap = (3 * c2[0], 4 * c2[1])
    # |rho_r(s)| <= c2 / 4 (boundary gives strict inequality for open cube)
    rho_abs = (c2[0], 4 * c2[1])

    # Check every non-empty bundle s of cardinality 1..s_size with both extreme signs of rho
    for w_s in w_vals:
        assert 0 <= w_s <= m_bound
        for card in range(1, s_size + 1):
            for rho_sign in (-1, 1):
                # w'(s) = (1 - c1)*w_s + c2*card + rho_sign*rho_abs
                den = c1[1] * c2[1] * rho_abs[1]
                num = (
                    (c1[1] - c1[0]) * w_s * c2[1] * rho_abs[1]
                    + c2[0] * card * c1[1] * rho_abs[1]
                    + rho_sign * rho_abs[0] * c1[1] * c2[1]
                )
                # Lower bound: w'(s) >= mu_cap > 0
                assert rat_le(mu_cap[0], mu_cap[1], num, den)
                assert rat_lt(0, 1, mu_cap[0], mu_cap[1])
                # Upper bound: w'(s) < M - eps_cap
                ub_num = m_bound * eps_cap[1] - eps_cap[0]
                ub_den = eps_cap[1]
                assert rat_lt(num, den, ub_num, ub_den)
                # Closeness: |w'(s) - w_s| < alpha / 4
                diff_num = num - w_s * den
                if diff_num < 0:
                    diff_num = -diff_num
                assert rat_lt(diff_num, den, alpha_num, 4 * alpha_den)

    # Check strict monotonicity on worst-case s subsetneq t (|t|-|s|=1, w(t)=w(s), rho(t)=-rho_abs, rho(s)=+rho_abs)
    # w'(t) - w'(s) >= c2 - 2*rho_abs = c2/2 > 0
    lhs_num = c2[0] * rho_abs[1] - 2 * rho_abs[0] * c2[1]
    lhs_den = c2[1] * rho_abs[1]
    assert rat_lt(0, 1, lhs_num, lhs_den)
    return eps_cap, mu_cap


def verify_lemma2_bounds(m_bound, s_size, n_agents, eps0, mu0, gamma, eta):
    """Check Lemma 2 exact inequalities for Case A (y_r=empty) and Case B (y_r!=empty)."""
    # tau = min(eps0/8, mu0/4, gamma/(4*n), eta/4)
    tau = rat_min([
        (eps0[0], 8 * eps0[1]),
        (mu0[0], 4 * mu0[1]),
        (gamma[0], 4 * n_agents * gamma[1]),
        (eta[0], 4 * eta[1]),
    ])
    # Check 2*tau < M
    assert rat_lt(2 * tau[0], tau[1], m_bound, 1)

    # Low branch (s != empty, s not supseteq y_r): z_r(s) in (0, tau)
    low_min_n = tau[0] * 3
    low_min_d = tau[1] * 8 * s_size
    low_max_n = tau[0] * (4 * s_size + 1)
    low_max_d = tau[1] * 8 * s_size
    assert rat_lt(0, 1, low_min_n, low_min_d)
    assert rat_lt(low_max_n, low_max_d, tau[0], tau[1])

    # High branch (s supseteq y_r != empty): z_r(s) in (M - tau, M)
    hi_min_n = m_bound * tau[1] * low_min_d - tau[0] * low_min_d + low_min_n * tau[1]
    hi_min_d = tau[1] * low_min_d
    hi_max_n = m_bound * tau[1] * low_max_d - tau[0] * low_max_d + low_max_n * tau[1]
    hi_max_d = tau[1] * low_max_d
    assert rat_lt(m_bound * tau[1] - tau[0], tau[1], hi_min_n, hi_min_d)
    assert rat_lt(hi_max_n, hi_max_d, m_bound, 1)

    # Case A forcing: tau < mu0
    assert rat_lt(tau[0], tau[1], mu0[0], mu0[1])
    # Case B forcing (x_r not supseteq y_r): M - 2*tau > M - eps0
    assert rat_lt(m_bound * eps0[1] - eps0[0], eps0[1], m_bound * tau[1] - 2 * tau[0], tau[1])
    # Case B (x_r supseteq y_r): z_r(x_r) - z_r(y_r) <= tau/2 + tau/(4*|S|) <= 3*tau/4 < tau <= eta/4 < eta
    diff_hi_n = tau[0] * (2 * s_size + 1)
    diff_hi_d = tau[1] * 4 * s_size
    assert rat_lt(diff_hi_n, diff_hi_d, tau[0], tau[1])
    assert rat_lt(tau[0], tau[1], eta[0], eta[1])

    # Check total downward-induction welfare margin: gamma - sum_{j=1}^n 2*tau >= gamma / 2 > 0
    margin_n = gamma[0] * tau[1] - 2 * n_agents * tau[0] * gamma[1]
    margin_d = gamma[1] * tau[1]
    assert rat_le(gamma[0], 2 * gamma[1], margin_n, margin_d)
    return tau


def verify_prop1_counterexample():
    """Exhaustively verify Proposition 1 (k_tie) over all monotone v in {0,1,2,3,4}^3."""
    # Represent valuation as tuple (va, vb, vab) with 0 <= va <= vab <= 4, 0 <= vb <= vab <= 4
    vals = []
    for vab in range(5):
        for va in range(vab + 1):
            for vb in range(vab + 1):
                vals.append((va, vb, vab))

    def k_tie(v1, v2):
        if v1 == (0, 0, 0) and v2 == (0, 0, 0):
            return 0  # ({a}, {b})
        if v1[2] >= v2[2]:
            return 1  # ({a,b}, empty)
        return 2  # (empty, {a,b})

    def welfare(v1, v2, alloc):
        if alloc == 0:
            return v1[0] + v2[1]
        if alloc == 1:
            return v1[2]
        return v2[2]

    # Verify truthfulness for every profile (v1, v2) and every unilateral deviation
    profiles = 0
    for v1 in vals:
        for v2 in vals:
            profiles = profiles + 1
            o_true = k_tie(v1, v2)
            g_true = welfare(v1, v2, o_true)
            for w1 in vals:
                assert welfare(v1, v2, k_tie(w1, v2)) <= g_true
            for w2 in vals:
                assert welfare(v1, v2, k_tie(v1, w2)) <= g_true

    # Verify full range O_full = {0, 1, 2}
    seen_allocs = set()
    for v1 in vals:
        for v2 in vals:
            seen_allocs.add(k_tie(v1, v2))
    assert seen_allocs == {0, 1, 2}

    # Verify strict tie-free witness v in tilde{V}_400 with k_tie(v) = 1 (welfare 301) < 500 = g(v, 0)
    # All 9 partial allocations of S={a,b} have pairwise distinct welfares.
    v1_w = (300, 100, 301)  # va, vb, vab
    v2_w = (7, 200, 202)    # va, vb, vab (v2(a)=7 avoids tie with (empty, empty)=0)
    all_9 = [
        0,                   # (empty, empty)
        v1_w[0],             # (a, empty) = 300
        v1_w[1],             # (b, empty) = 100
        v1_w[2],             # (ab, empty) = 301
        v2_w[0],             # (empty, a) = 7
        v2_w[1],             # (empty, b) = 200
        v2_w[2],             # (empty, ab) = 202
        v1_w[0] + v2_w[1],   # (a, b) = 500
        v1_w[1] + v2_w[0],   # (b, a) = 107
    ]
    assert len(set(all_9)) == 9
    assert v1_w[2] >= v2_w[2]  # k_tie outputs (ab, empty) = 301
    assert v1_w[0] + v2_w[1] == 500 > 301

    return len(vals), profiles


def main():
    nodes, imports = ast_self_audit(sys.argv[0])

    # 1. Verify Lemma 1 and Lemma 2 algebraic inequalities across boundary parameter combos
    configs = [
        (1, 1, 2, (1, 10), (1, 10), (1, 10), [0, 1]),
        (1, 2, 2, (1, 5), (1, 5), (1, 5), [0, 1]),
        (1, 3, 3, (1, 100), (1, 50), (1, 80), [0, 1]),
        (100, 3, 4, (1, 1000), (1, 500), (1, 200), [0, 1, 50, 99, 100]),
    ]
    for m_b, s_sz, n_ag, alpha, gamma, eta, w_vals in configs:
        eps0, mu0 = verify_lemma1_bounds(m_b, s_sz, alpha[0], alpha[1], w_vals)
        verify_lemma2_bounds(m_b, s_sz, n_ag, eps0, mu0, gamma, eta)

    # 2. Exhaustive check of Proposition 1 counterexample (k_tie)
    n_vals, n_profiles = verify_prop1_counterexample()

    # 3. Verify affine-based mechanism algebraic scaling (n=3, a=(2, 5, 3), a0 cancels)
    # Inequality: a_r*(w'_r(y_r) - w'_r(x_r)) >= Delta_{-r} >= a_r*(z_r(y_r) - z_r(x_r))
    # For a_r > 0, dividing preserves direction: w'_r(y_r) - w'_r(x_r) >= z_r(y_r) - z_r(x_r).
    for a_r in (1, 2, 5, 17):
        a0_x = 1000
        a0_y = -777
        wr_diff = 80  # M=100, eps0=20
        zr_diff = 95  # M=100, 2*tau=5
        # a0 cancels between (w^{r-1}) and (w^r)
        assert (a0_y - a0_x + a_r * wr_diff) - (a0_y - a0_x + a_r * zr_diff) == a_r * (wr_diff - zr_diff)
        assert a_r * (wr_diff - zr_diff) < 0

    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(imports)
        + " | LEMMA12_CONFIGS="
        + str(len(configs))
        + " | PROP1_VALS="
        + str(n_vals)
        + " PROP1_PROFILES="
        + str(n_profiles)
        + " PROP1_TRUTHFUL=True PROP1_WIT=(500>301,distinct9=True)"
        + " | AFFINE_OK=True"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
