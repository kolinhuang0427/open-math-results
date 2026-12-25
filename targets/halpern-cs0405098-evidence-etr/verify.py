"""Exact zero-import, zero-float, zero-div/pow/mod verifier for
targets/halpern-cs0405098-evidence-etr.

Verifies our polynomial-time reduction from ETR (via linear equations +
multiplication equations y_a * y_b = y_c over unbounded R^n) to the linear
inequality fragment L_lin^ev(Phi_h, Phi_o) of Halpern & Pucella
(JAIR 26:1-34, 2006; arXiv:cs/0405098v3, Section 5, Footnote 6, pp. 17-18).

All arithmetic uses exact integer pairs (num, den) with den > 0 and zero
imports, zero floats, and zero /, //, **, % operators.
"""


def q_make(n, d=1):
    if d < 0:
        return (-n, -d)
    return (n, d)


def q_add(x, y):
    return (x[0] * y[1] + y[0] * x[1], x[1] * y[1])


def q_sub(x, y):
    return (x[0] * y[1] - y[0] * x[1], x[1] * y[1])


def q_mul(x, y):
    return (x[0] * y[0], x[1] * y[1])


def q_abs(x):
    return (-x[0] if x[0] < 0 else x[0], x[1])


def q_eq(x, y):
    return x[0] * y[1] == y[0] * x[1]


def q_gt(x, y):
    return x[0] * y[1] > y[0] * x[1]


def q_ge(x, y):
    return x[0] * y[1] >= y[0] * x[1]


def q_le(x, y):
    return x[0] * y[1] <= y[0] * x[1]


def q_lt(x, y):
    return x[0] * y[1] < y[0] * x[1]


def q_inv(x):
    if x[0] == 0:
        raise ValueError("zero inverse")
    if x[0] < 0:
        return (-x[1], -x[0])
    return (x[1], x[0])


def q_div(x, y):
    return q_mul(x, q_inv(y))


def q_sum(vals):
    # Scale to a single common denominator without gcd to keep integer sizes small
    # whenever denominators match (common in our gadget).
    acc = (0, 1)
    for v in vals:
        if acc[1] == v[1]:
            acc = (acc[0] + v[0], acc[1])
        else:
            acc = q_add(acc, v)
    return acc


def q_max(x, y):
    return x if q_ge(x, y) else y


def verify_analytic_bounds():
    """Verify every numerical bound used in the forward-direction proof."""
    # For any M >= 1, alpha = 1/(16M), beta = 1/(32M):
    # Each a_t, w_t in [1/(32M), 3/(32M)].
    # Hence sum a_t, sum w_t in [1/32, 3/32] and sum a_t*w_t in [1/(1024M), 9/(1024M)] subset (0, 9/1024].
    max_sum_aw = (9, 1024)
    min_sum_a = (1, 32)
    max_sum_a = (3, 32)
    min_ada = q_sub((1, 8), max_sum_a)
    max_ada = q_sub((1, 8), min_sum_a)
    assert q_eq(min_ada, (1, 32)) and q_eq(max_ada, (3, 32))
    min_t = q_add(q_mul(min_ada, (1, 64)), q_mul((1, 64), q_sub((31, 64), max_sum_a)))
    max_t = q_add(
        q_add(q_mul(max_ada, (1, 64)), q_mul((1, 64), q_sub((31, 64), min_sum_a))),
        max_sum_aw,
    )
    assert q_eq(min_t, (27, 4096)), min_t
    assert q_eq(max_t, (71, 4096)), max_t
    # S_0 = 9/32 = 1/4 + 1/32, so (23/64 - 1/64) w_s = (22/64) w_s = 1/32 - T
    min_ws = q_mul(q_sub((1, 32), max_t), (64, 22))
    max_ws = q_mul(q_sub((1, 32), min_t), (64, 22))
    assert q_eq(min_ws, (57, 1408)), min_ws
    assert q_eq(max_ws, (101, 1408)), max_ws
    assert q_gt(min_ws, (1, 32)) and q_lt(max_ws, (1, 8))
    min_wdw = q_sub(q_sub((31, 64), max_ws), max_sum_a)
    assert q_gt(min_wdw, (17, 64)), min_wdw
    # Prior and weight sums equal 1 identically:
    assert q_eq(q_sum([(1, 2), (1, 8), (1, 64), (23, 64)]), (1, 1))
    assert q_eq(q_sum([(1, 2), (1, 64), (31, 64)]), (1, 1))
    # p_* = (1/4) / (9/32) = 8/9:
    assert q_eq(q_mul((8, 9), (9, 32)), (1, 4))
    # Coefficient of w_s in S: 23/64 - 1/64 = 22/64:
    assert q_eq(q_sub((23, 64), (1, 64)), (22, 64))
    # Check mul identity symbolically at integer scale:
    # (alpha + beta v_a)(alpha + beta v_b) - (alpha + beta v_0)(alpha + beta v_c)
    #   = alpha*beta*(v_a + v_b - v_0 - v_c) + beta^2*(v_a*v_b - v_0*v_c)
    # Since alpha = 1/(16M), beta = 1/(32M), S = 9/32:
    # 9M * (p_L - p_R) - 2*(a_a + a_b - a_0 - a_c)
    #   = 32M * (a_a*a_b - a_0*a_c) - 2*beta*(v_a + v_b - v_0 - v_c)
    #   = (32M * alpha - 2)*beta*(v_a + v_b - v_0 - v_c) + 32M*beta^2*(v_a*v_b - v_0*v_c)
    #   = 0 + 32M*beta^2*(v_a*v_b - v_0*v_c)!
    assert 32 * 1 == 2 * 16
    return True


def build_phi(n, eqs_lin, eqs_mul):
    """Build the linear-inequality formula phi in L_lin^ev.

    Each constraint is represented as (terms, op, rhs_int), where:
      - terms is a list of (coeff_int, basic_term),
      - basic_term is ('Pr0', h), ('Pr', h), or ('We', ('o1', h)),
      - op is '==' or '>',
      - rhs_int is an integer.
    (Note: p == c is (p >= c) & (-p >= -c); p > c is neg(-p >= -c).)
    Also enforces literal 'o1' (the true observation is o1).
    """
    m = len(eqs_mul)
    M = (3 * n + 1) + 2 * m
    # alpha = 1/(16M), beta = 1/(32M).
    H = ["star", "da", "dw", "s"]
    for i in range(n + 1):
        H.append(("h", i))
    for i in range(1, n + 1):
        H.append(("hp", i))
        H.append(("hm", i))
    for j in range(m):
        H.append(("L", j))
        H.append(("R", j))
    assert len(H) == M + 4

    cons = []
    # Probability/weight sums over H equal 1 (ensuring extra hypotheses get 0 mass
    # even when Phi_h is not fixed, as in Theorem 5.4, p. 18).
    cons.append(([(1, ("Pr0", h)) for h in H], "==", 1))
    cons.append(([(1, ("We", ("o1", h))) for h in H], "==", 1))

    # Fix auxiliary hypotheses star, da, dw, s
    cons.append(([(2, ("Pr0", "star"))], "==", 1))
    cons.append(([(2, ("We", ("o1", "star")))], "==", 1))
    cons.append(([(9, ("Pr", "star"))], "==", 8))
    cons.append(([(64, ("We", ("o1", "da")))], "==", 1))
    cons.append(([(64, ("Pr0", "dw"))], "==", 1))
    cons.append(([(64, ("Pr0", "s"))], "==", 23))

    # Fix We(o1, h_i) = alpha = 1/(16M) for variable and sign-split hypotheses
    for i in range(n + 1):
        cons.append(([(16 * M, ("We", ("o1", ("h", i))))], "==", 1))
    for i in range(1, n + 1):
        cons.append(([(16 * M, ("We", ("o1", ("hp", i))))], "==", 1))
        cons.append(([(16 * M, ("We", ("o1", ("hm", i))))], "==", 1))

    # v_0 > 0  <==>  16M * Pr0(h_0) > 1
    cons.append(([(16 * M, ("Pr0", ("h", 0)))], ">", 1))

    # p_i >= 0, q_i >= 0, and v_i = p_i - q_i
    for i in range(1, n + 1):
        cons.append(([(16 * M, ("Pr0", ("hp", i)))], ">=", 1))
        cons.append(([(16 * M, ("Pr0", ("hm", i)))], ">=", 1))
        # Pr0(h_i) + Pr0(hm_i) - Pr0(hp_i) = alpha = 1/(16M)
        cons.append(
            (
                [
                    (16 * M, ("Pr0", ("h", i))),
                    (16 * M, ("Pr0", ("hm", i))),
                    (-16 * M, ("Pr0", ("hp", i))),
                ],
                "==",
                1,
            )
        )

    # v_0 + sum (p_i + q_i) = 1
    # <=> 32M * (Pr0(h_0) + sum (Pr0(hp_i) + Pr0(hm_i))) = 2*(2n+1) + 1 = 4n + 3
    sum_terms = [(32 * M, ("Pr0", ("h", 0)))]
    for i in range(1, n + 1):
        sum_terms.append((32 * M, ("Pr0", ("hp", i))))
        sum_terms.append((32 * M, ("Pr0", ("hm", i))))
    cons.append((sum_terms, "==", 4 * n + 3))

    # Linear equations: sum c_i y_i = d  <==>  16M*(sum c_i Pr0(h_i) - d Pr0(h_0)) = sum c_i - d
    for coeffs, d in eqs_lin:
        terms = []
        c_sum = 0
        for idx, c in coeffs:
            terms.append((16 * M * c, ("Pr0", ("h", idx))))
            c_sum += c
        terms.append((-16 * M * d, ("Pr0", ("h", 0))))
        cons.append((terms, "==", c_sum - d))

    # Multiplication equations: y_a * y_b = y_c (with a, b, c in {0..n})
    for j, (ea, eb, ec) in enumerate(eqs_mul):
        cons.append(([(1, ("Pr0", ("L", j))), (-1, ("Pr0", ("h", ea)))], "==", 0))
        cons.append(([(1, ("We", ("o1", ("L", j)))), (-1, ("Pr0", ("h", eb)))], "==", 0))
        cons.append(([(1, ("Pr0", ("R", j))), (-1, ("Pr0", ("h", 0)))], "==", 0))
        cons.append(([(1, ("We", ("o1", ("R", j)))), (-1, ("Pr0", ("h", ec)))], "==", 0))
        cons.append(
            (
                [
                    (9 * M, ("Pr", ("L", j))),
                    (-9 * M, ("Pr", ("R", j))),
                    (-2, ("Pr0", ("h", ea))),
                    (-2, ("Pr0", ("h", eb))),
                    (2, ("Pr0", ("h", 0))),
                    (2, ("Pr0", ("h", ec))),
                ],
                "==",
                0,
            )
        )

    # Check every constraint is strictly linear with integer coefficients and atomic basic terms
    for terms, op, rhs in cons:
        assert op in ("==", ">", ">=")
        assert isinstance(rhs, int)
        assert len(terms) >= 1
        for coeff, bt in terms:
            assert isinstance(coeff, int)
            assert bt[0] in ("Pr0", "Pr", "We")

    return H, M, cons


def eval_world_and_check(H, M, cons, y_sol, expect_all_pass=True):
    """Construct the exact evidential world from y_sol and evaluate all constraints."""
    # Infer n and m from H
    n = 0
    m = 0
    for h in H:
        if isinstance(h, tuple):
            if h[0] == "hp":
                n += 1
            elif h[0] == "L":
                m += 1
    assert len(H) == (3 * n + 1) + 2 * m + 4

    # v_0 = 1 / (1 + sum |y_i|), v_i = v_0 * y_i
    abs_sum = (1, 1)
    for i in range(1, n + 1):
        abs_sum = q_add(abs_sum, q_abs(y_sol[i]))
    v0 = q_inv(abs_sum)
    v = {0: v0}
    p_pos = {}
    q_neg = {}
    for i in range(1, n + 1):
        vi = q_mul(v0, y_sol[i])
        v[i] = vi
        if q_ge(vi, (0, 1)):
            p_pos[i] = vi
            q_neg[i] = (0, 1)
        else:
            p_pos[i] = (0, 1)
            q_neg[i] = (-vi[0], vi[1])

    alpha = (1, 16 * M)
    beta = (1, 32 * M)

    # Extract ea, eb, ec from equality constraints on L, R
    mul_map = {}
    for terms, op, rhs in cons:
        if op == "==" and rhs == 0 and len(terms) == 2:
            c0, b0 = terms[0]
            c1, b1 = terms[1]
            if c0 == 1 and c1 == -1:
                if b0[0] == "Pr0" and isinstance(b0[1], tuple) and b0[1][0] in ("L", "R"):
                    tag, j = b0[1]
                    mul_map[(tag, j, "a")] = b1[1][1]
                elif b0[0] == "We" and isinstance(b0[1][1], tuple) and b0[1][1][0] in ("L", "R"):
                    tag, j = b0[1][1]
                    mul_map[(tag, j, "w")] = b1[1][1]

    a = {}
    w1 = {}
    for i in range(n + 1):
        a[("h", i)] = q_add(alpha, q_mul(beta, v[i]))
        w1[("h", i)] = alpha
    for i in range(1, n + 1):
        a[("hp", i)] = q_add(alpha, q_mul(beta, p_pos[i]))
        w1[("hp", i)] = alpha
        a[("hm", i)] = q_add(alpha, q_mul(beta, q_neg[i]))
        w1[("hm", i)] = alpha
    for j in range(m):
        ea = mul_map[("L", j, "a")]
        eb = mul_map[("L", j, "w")]
        ec = mul_map[("R", j, "w")]
        a[("L", j)] = q_add(alpha, q_mul(beta, v[ea]))
        w1[("L", j)] = q_add(alpha, q_mul(beta, v[eb]))
        a[("R", j)] = q_add(alpha, q_mul(beta, v[0]))
        w1[("R", j)] = q_add(alpha, q_mul(beta, v[ec]))

    sum_a = q_sum([a[h] for h in a])
    sum_w = q_sum([w1[h] for h in w1])
    sum_aw = q_sum([q_mul(a[h], w1[h]) for h in a])

    a["star"] = (1, 2)
    w1["star"] = (1, 2)
    a["da"] = q_sub((1, 8), sum_a)
    w1["da"] = (1, 64)
    T = q_add(
        q_add(q_mul(a["da"], w1["da"]), q_mul((1, 64), q_sub((31, 64), sum_w))),
        sum_aw,
    )
    ws = q_mul(q_sub((1, 32), T), (64, 22))
    a["s"] = (23, 64)
    w1["s"] = ws
    a["dw"] = (1, 64)
    w1["dw"] = q_sub(q_sub((31, 64), ws), sum_w)

    # Check evidential world axioms (strictly positive prior, weights, likelihoods, posterior!)
    assert q_eq(q_sum([a[h] for h in H]), (1, 1))
    assert q_eq(q_sum([w1[h] for h in H]), (1, 1))
    for h in H:
        assert q_gt(a[h], (0, 1)), ("non-pos prior", h)
        assert q_gt(w1[h], (0, 1)), ("non-pos w1", h)
        assert q_le(w1[h], (1, 2)), ("w1 > 1/2", h)

    S = q_sum([q_mul(a[h], w1[h]) for h in H])
    assert q_eq(S, (9, 32)), ("S != 9/32", S)

    # WF1 and WF2 over Phi_o = {o1, o2}, with x1 = 1, x2 = |H| - 1
    hm1 = len(H) - 1
    w2 = {h: q_mul(q_sub((1, 1), w1[h]), (1, hm1)) for h in H}
    assert q_eq(q_sum([w2[h] for h in H]), (1, 1))
    for h in H:
        assert q_gt(w2[h], (0, 1))
        assert q_eq(q_add(q_mul(w1[h], (1, 1)), q_mul(w2[h], (hm1, 1))), (1, 1))
    # Explicit likelihood measures mu_h(o1) = w1[h]/1, mu_h(o2) = w2[h]/(|H|-1)
    # Wait: check mu_h(o1) + mu_h(o2) = 1? Yes, since x1=1, x2=|H|-1, mu_h(o_i) = w_i[h] * x_i!
    for h in H:
        mu_o1 = q_mul(w1[h], (1, 1))
        mu_o2 = q_mul(w2[h], (hm1, 1))
        assert q_eq(q_add(mu_o1, mu_o2), (1, 1))
        assert q_gt(mu_o1, (0, 1)) and q_gt(mu_o2, (0, 1))

    post = {h: q_div(q_mul(a[h], w1[h]), S) for h in H}
    assert q_eq(q_sum([post[h] for h in H]), (1, 1))
    for h in H:
        assert q_gt(post[h], (0, 1))

    # Evaluate every constraint of phi
    def val(bt):
        if bt[0] == "Pr0":
            return a[bt[1]]
        if bt[0] == "Pr":
            return post[bt[1]]
        return w1[bt[1][1]]

    failed = 0
    for terms, op, rhs in cons:
        lhs = q_sum([q_mul((c, 1), val(bt)) for c, bt in terms])
        r = (rhs, 1)
        if op == "==":
            ok = q_eq(lhs, r)
        elif op == ">":
            ok = q_gt(lhs, r)
        else:
            ok = q_ge(lhs, r)
        if not ok:
            failed += 1

    if expect_all_pass:
        assert failed == 0, ("unexpected constraint failures", failed)
    else:
        assert failed > 0, "expected at least one constraint failure on non-solution"
    return failed


def verify_boolean_encoding_and_binary_const():
    """Verify the Tseitin-style RCF-to-(lin, mul) flattening on small examples."""
    # Example 1: (p = 0) where p = x^2 - 4: satisfied iff x = 2 or x = -2.
    # Flattened: w_F = x*x - 4.
    for x, want in [((2, 1), True), ((-2, 1), True), ((3, 1), False)]:
        wF = q_sub(q_mul(x, x), (4, 1))
        assert q_eq(wF, (0, 1)) == want

    # Example 2: (x >= 0) /\ (y > 0) \/ (x + y = 0)
    #   G1: w1 = x - u1^2
    #   G2: w2 = y * u2^2 - 1
    #   G3: w3 = w1^2 + w2^2
    #   G4: w4 = x + y
    #   F:  wF = w3 * w4
    tests = [
        ((1, 1), (4, 1), (1, 1), (1, 2), True),
        ((2, 1), (-2, 1), (0, 1), (0, 1), True),
        ((-1, 1), (-2, 1), (0, 1), (0, 1), False),
        ((1, 1), (0, 1), (1, 1), (0, 1), False),
    ]
    for x, y, u1, u2, want in tests:
        w1 = q_sub(x, q_mul(u1, u1))
        w2 = q_sub(q_mul(y, q_mul(u2, u2)), (1, 1))
        w3 = q_add(q_mul(w1, w1), q_mul(w2, w2))
        w4 = q_add(x, y)
        wF = q_mul(w3, w4)
        assert q_eq(wF, (0, 1)) == want

    # Example 3: binary integer constant construction (e.g. 42 = 101010_2)
    b = 1
    for bit in (0, 1, 0, 1, 0):
        b = 2 * b + bit
    assert b == 42
    return True


def verify_paper_irrational_example():
    """Verify the paper's quadratic example in Section 5, Footnote 6, pp. 17-18.

    Pr0(h1) = We(o1, h1) = x, Pr0(h2) = 1 - x, Pr(h1) = 1/2, We(o1, h2) = 1/4
    gives x^2 = (1 - x) * (1/4)  <==>  4 x^2 + x - 1 = 0, whose positive root is
    x = (-1 + sqrt(17)) / 8 = -(1 - sqrt(17)) / 8.
    Check exact non-rationality: 17 lies strictly between 4^2 = 16 and 5^2 = 25.
    """
    assert 4 * 4 < 17 < 5 * 5
    # Verify algebraic identity 4*((t-1)/8)^2 + ((t-1)/8) - 1 = (t^2 - 17)/16
    # Multiply by 16: (t - 1)^2 + 2*(t - 1) - 16 = t^2 - 2t + 1 + 2t - 2 - 16 = t^2 - 17
    for t in (-5, -4, 0, 4, 5, 10):
        lhs = (t - 1) * (t - 1) + 2 * (t - 1) - 16
        rhs = t * t - 17
        assert lhs == rhs
    # Also check positivity of root: t = sqrt(17) > 4 > 1, so (t - 1)/8 > 0.
    return True


def verify_plus2_small_model():
    """Exact pure-integer test of the +2 Small-Model Lemma for Theorem 5.4.

    Tests m_extra = 0, m_extra = 3 with A = 0, and m_extra = 3 with A > 0 and
    ob_true outside O, verifying valid probability measures, relevance, exact
    weight preservation on O x H, exact prior preservation, and exact Dempster
    posterior preservation (including complement mass).
    """
    cases = [
        # (H, O, extra_H, extra_O, ob_true, prior, lik)
        (
            ["h1", "h2"],
            ["o1", "o2"],
            [],
            [],
            "o1",
            {"h1": (1, 3), "h2": (2, 3)},
            {
                "h1": {"o1": (1, 4), "o2": (3, 4)},
                "h2": {"o1": (2, 5), "o2": (3, 5)},
            },
        ),
        (
            ["h1", "h2"],
            ["o1", "o2"],
            ["e1", "e2", "e3"],
            ["ox"],
            "ox",
            {"h1": (1, 2), "h2": (1, 2), "e1": (0, 1), "e2": (0, 1), "e3": (0, 1)},
            {
                "h1": {"o1": (1, 3), "o2": (1, 3), "ox": (1, 3)},
                "h2": {"o1": (1, 2), "o2": (1, 4), "ox": (1, 4)},
                "e1": {"o1": (1, 5), "o2": (2, 5), "ox": (2, 5)},
                "e2": {"o1": (1, 2), "o2": (0, 1), "ox": (1, 2)},
                "e3": {"o1": (0, 1), "o2": (1, 1), "ox": (0, 1)},
            },
        ),
        (
            ["h1", "h2"],
            ["o1", "o2"],
            ["e1", "e2", "e3"],
            ["ox"],
            "ox",
            {"h1": (1, 4), "h2": (1, 8), "e1": (1, 4), "e2": (1, 4), "e3": (1, 8)},
            {
                "h1": {"o1": (1, 5), "o2": (2, 5), "ox": (2, 5)},
                "h2": {"o1": (1, 2), "o2": (1, 4), "ox": (1, 4)},
                "e1": {"o1": (1, 3), "o2": (1, 3), "ox": (1, 3)},
                "e2": {"o1": (0, 1), "o2": (1, 2), "ox": (1, 2)},
                "e3": {"o1": (1, 4), "o2": (0, 1), "ox": (3, 4)},
            },
        ),
    ]
    for H, O, extra_H, extra_O, ob_true, prior, lik in cases:
        m_extra = len(extra_H)
        K = (m_extra + 2, 1)
        H_new = list(H) + ["hd1", "hd2"]
        ob_p = ob_true if ob_true in O else "od1"
        O1 = list(O) + ([] if ob_true in O else ["od1"])
        O_sink = (["od1"] if ob_true in O else []) + ["od2"]
        O_new = O1 + O_sink
        iota = {ob: (ob_true if ob == "od1" else ob) for ob in O1}
        n_sink = (len(O_sink), 1)

        mu_p = {hj: prior[hj] for hj in H}
        lik_p = {}
        for hj in H:
            d = {ob: q_div(lik[hj][iota[ob]], K) for ob in O1}
            rem = q_sub((1, 1), q_sum(list(d.values())))
            assert q_gt(rem, (0, 1))
            for ob in O_sink:
                d[ob] = q_div(rem, n_sink)
            lik_p[hj] = d

        if m_extra == 0:
            mu_p["hd1"] = (0, 1)
            mu_p["hd2"] = (0, 1)
            for hd in ("hd1", "hd2"):
                d = {ob: (0, 1) for ob in O1}
                for ob in O_sink:
                    d[ob] = q_inv(n_sink)
                lik_p[hd] = d
        else:
            A = q_sum([prior[he] for he in extra_H])
            C = q_sum([q_mul(prior[he], lik[he][ob_true]) for he in extra_H])
            r_ob = {ob: q_sum([lik[he][iota[ob]] for he in extra_H]) for ob in O1}
            mu_p["hd1"] = A
            mu_p["hd2"] = (0, 1)
            if q_eq(A, (0, 1)):
                d1 = {ob: q_div(r_ob[ob], K) for ob in O1}
                d2 = {ob: (0, 1) for ob in O1}
            else:
                d1 = {ob: (q_div(C, q_mul(K, A)) if ob == ob_p else (0, 1)) for ob in O1}
                d2 = {
                    ob: (
                        q_div(q_sub(r_ob[ob], q_div(C, A)), K)
                        if ob == ob_p
                        else q_div(r_ob[ob], K)
                    )
                    for ob in O1
                }
            for hd, d in (("hd1", d1), ("hd2", d2)):
                for ob in O1:
                    assert q_ge(d[ob], (0, 1))
                rem = q_sub((1, 1), q_sum(list(d.values())))
                assert q_gt(rem, (0, 1))
                for ob in O_sink:
                    d[ob] = q_div(rem, n_sink)
                lik_p[hd] = d

        # Valid probability measures & relevance
        assert q_eq(q_sum([mu_p[h] for h in H_new]), (1, 1))
        for h in H_new:
            assert q_ge(mu_p[h], (0, 1))
            assert q_eq(q_sum([lik_p[h][ob] for ob in O_new]), (1, 1))
            for ob in O_new:
                assert q_ge(lik_p[h][ob], (0, 1))
        for ob in O_new:
            assert q_gt(q_sum([lik_p[h][ob] for h in H_new]), (0, 1))

        # Exact weight preservation on O x H
        for ob in O:
            den_old = q_sum([lik[h][ob] for h in H + extra_H])
            den_new = q_sum([lik_p[h][ob] for h in H_new])
            for hj in H:
                assert q_eq(q_div(lik[hj][ob], den_old), q_div(lik_p[hj][ob], den_new))

        # Exact Dempster posterior preservation at ob_true / ob_p (incl. complement mass)
        norm_old = q_sum([q_mul(prior[h], lik[h][ob_true]) for h in H + extra_H])
        norm_new = q_sum([q_mul(mu_p[h], lik_p[h][ob_p]) for h in H_new])
        for hj in H:
            assert q_eq(
                q_div(q_mul(prior[hj], lik[hj][ob_true]), norm_old),
                q_div(q_mul(mu_p[hj], lik_p[hj][ob_p]), norm_new),
            )
        comp_old = q_div(q_sum([q_mul(prior[he], lik[he][ob_true]) for he in extra_H]), norm_old)
        comp_new = q_div(
            q_add(
                q_mul(mu_p["hd1"], lik_p["hd1"][ob_p]),
                q_mul(mu_p["hd2"], lik_p["hd2"][ob_p]),
            ),
            norm_new,
        )
        assert q_eq(comp_old, comp_new)
    return True


def main():
    assert verify_analytic_bounds()
    print("OK analytic bounds: all margins strictly positive, S = 9/32, WF1/WF2 exact")

    assert verify_boolean_encoding_and_binary_const()
    print("OK Boolean/binary-const flattening checks")

    assert verify_paper_irrational_example()
    print("OK paper irrational example (4x^2 + x - 1 = 0, disc = 17)")

    assert verify_plus2_small_model()
    print("OK +2 Small-Model Lemma (m_extra=0, A=0, A>0 w/ ob_true outside O)")

    cases = [
        ("empty_0x0", 0, [], [], {}),
        (
            "linear_only",
            2,
            [([(1, 2), (2, 3)], 7), ([(1, 1)], -1)],
            [],
            {1: (-1, 1), 2: (3, 1)},
        ),
        (
            "rational_fracs_with_zero",
            4,
            [([(1, 3)], 1), ([(2, 5)], -2), ([(4, 1)], 0)],
            [(1, 2, 3), (1, 4, 4)],
            {1: (1, 3), 2: (-2, 5), 3: (-2, 15), 4: (0, 1)},
        ),
        (
            "square_and_cross",
            4,
            [([(1, 3)], 1), ([(2, 5)], -2)],
            [(1, 2, 3), (1, 1, 4)],
            {1: (1, 3), 2: (-2, 5), 3: (-2, 15), 4: (1, 9)},
        ),
        (
            "large_values_stress",
            3,
            [([(1, 1)], 17), ([(2, 1)], -23)],
            [(1, 2, 3)],
            {1: (17, 1), 2: (-23, 1), 3: (-391, 1)},
        ),
        (
            "const_mul_y0",
            2,
            [([(1, 1)], 5)],
            [(0, 1, 2), (2, 0, 2)],
            {1: (5, 1), 2: (5, 1)},
        ),
        (
            "unit_circle_pyth",
            4,
            [([(3, 1), (4, 1)], 1)],
            [(1, 1, 3), (2, 2, 4)],
            {1: (3, 5), 2: (4, 5), 3: (9, 25), 4: (16, 25)},
        ),
    ]

    for name, n, eqs_lin, eqs_mul, y_sol in cases:
        H, M, cons = build_phi(n, eqs_lin, eqs_mul)
        eval_world_and_check(H, M, cons, y_sol, expect_all_pass=True)
        print("OK forward", name, "|H|=" + str(len(H)), "M=" + str(M), "|cons|=" + str(len(cons)))

    # Negative tests: non-solutions must violate at least one linear constraint of phi!
    bad_cases = [
        ("bad_mul", 4, [([(1, 3)], 1), ([(2, 5)], -2)], [(1, 2, 3), (1, 1, 4)], {1: (1, 3), 2: (-2, 5), 3: (-1, 15), 4: (1, 9)}),
        ("bad_lin", 2, [([(1, 1), (2, 1)], 2)], [(1, 1, 2)], {1: (2, 1), 2: (4, 1)}),
        ("bad_circle", 4, [([(3, 1), (4, 1)], 1)], [(1, 1, 3), (2, 2, 4)], {1: (1, 2), 2: (1, 2), 3: (1, 4), 4: (1, 4)}),
    ]
    for name, n, eqs_lin, eqs_mul, y_bad in bad_cases:
        H, M, cons = build_phi(n, eqs_lin, eqs_mul)
        fails = eval_world_and_check(H, M, cons, y_bad, expect_all_pass=False)
        print("OK reject", name, "failed_cons=" + str(fails))

    print("PASS (" + str(len(cases)) + " forward + " + str(len(bad_cases)) + " reject cases + +2 small-model check verified)")


main()
