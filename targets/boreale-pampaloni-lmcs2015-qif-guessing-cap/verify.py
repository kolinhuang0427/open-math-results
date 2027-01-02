"""Independent standalone pure-integer exact-rational verifier for:
targets/boreale-pampaloni-lmcs2015-qif-guessing-cap/COUNTEREXAMPLE.md

Strictly stdlib ast, signal, sys only (zero floats, zero '/', zero '**',
zero pow builtin, exact reduced (num, den) integer rationals with den > 0).
Verifies:
  (a) Minimal n=3, K=2 witness (tie-free p=(4/9,3/9,2/9) & uniform u=(1/3,1/3,1/3))
      under both G_std and G_lit.
  (b) Balanced tie-free S_{2,2} (n=4, K=2, p=(4/10,3/10,2/10,1/10)) + mult ratio.
  (c) S_{K,m} family for K in {2,3,4,5,7}, m in {1,2,3,5,10,20} under both
      uniform and tie-free p_eps priors (exact closed forms, Eq. (2), I_lit-I_std,
      explicit values at (2,2,1/32) and (2,10,1/800), unbounded growth in m).
  (d) General partition I(u) = (n^2 - sum m_j^2)/(2n) identity & injective m=1 case.
  (e) Source Example 3.1 (exDBdet): n=10, K=8, I_std = I_lit = 43/10 > 7/2.
  (f) G_lit non-concavity at n=2 and multiplicative ratio (Km+1)/(m+1) > (K-1)/2.
  (g) Negative controls (injective m=1 equality, point-mass prior I=0, G_std
      concavity at n=2, and invalid large eps breaking positivity of p_eps).
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "float",
        "complex",
        "round",
        "pow",
        "eval",
        "exec",
        "input",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
    }
    found_imports = set()
    open_calls = 0
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden floating-point division '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden power operator '**'")
        elif isinstance(node, ast.Attribute):
            assert node.attr != "argv", "sys.argv forbidden"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in forbidden_names, node.func.id
            if node.func.id == "open":
                open_calls += 1
                assert (
                    len(node.args) >= 1
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ), "open() allowed only for __file__ self-audit"
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, node.id
    assert found_imports == allowed_imports, sorted(found_imports)
    assert open_calls == 1, open_calls
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(found_imports))
        + " nodes="
        + str(node_count)
    )


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def q(num, den=1):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (num // g, den // g)


def q_add(a, b):
    return q(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    if a[0] == 0 or b[0] == 0:
        return (0, 1)
    g1 = igcd(a[0], b[1])
    g2 = igcd(b[0], a[1])
    return ((a[0] // g1) * (b[0] // g2), (a[1] // g2) * (b[1] // g1))


def q_div(a, b):
    assert b[0] != 0
    return q_mul(a, (b[1], b[0]))


def q_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_sum(items):
    acc = (0, 1)
    for x in items:
        acc = q_add(acc, x)
    return acc


def sort_desc_q(probs):
    # Deterministic insertion sort in descending rational order
    arr = list(probs)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and q_lt(arr[j], key):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def g_std(probs):
    sd = sort_desc_q(probs)
    acc = (0, 1)
    for i, pv in enumerate(sd):
        acc = q_add(acc, q_mul(q(i + 1), pv))
    return acc


def g_lit(probs):
    # Example 2.3 literal formula: sum_{i=1}^{n-1} i * p_{(i)} (0 on singleton)
    sd = sort_desc_q(probs)
    acc = (0, 1)
    for i in range(len(sd) - 1):
        acc = q_add(acc, q_mul(q(i + 1), sd[i]))
    return acc


def check_prior(probs):
    assert q_sum(probs) == q(1)
    for pv in probs:
        assert pv[0] >= 0


def leakage_det(probs, classes, u_fn):
    # Exact I(X; [X]) = U(p) - sum_{c : p(c)>0} p(c) * U(p(. | c))
    check_prior(probs)
    prior_u = u_fn(probs)
    cond_u = (0, 1)
    covered = set()
    for cls in classes:
        for idx in cls:
            assert idx not in covered
            covered.add(idx)
        pc = q_sum([probs[idx] for idx in cls])
        if pc[0] > 0:
            cond_dist = [q_div(probs[idx], pc) for idx in cls]
            cond_u = q_add(cond_u, q_mul(pc, u_fn(cond_dist)))
    assert covered == set(range(len(probs)))
    return prior_u, cond_u, q_sub(prior_u, cond_u)


def make_skm_classes(K, m):
    # 0-indexed version of c_r = {r + K(j-1) : j=1..m}
    return [[r + K * j for j in range(m)] for r in range(K)]


def verify_a_minimal_n3_k2():
    # Tie-free p = (4/9, 3/9, 2/9), c1={0}, c2={1,2}
    p = [q(4, 9), q(3, 9), q(2, 9)]
    assert q_gt(p[0], p[1]) and q_gt(p[1], p[2]) and q_gt(p[2], q(0))
    cls = [[0], [1, 2]]
    gs_x, gs_c, istd = leakage_det(p, cls, g_std)
    gl_x, gl_c, ilit = leakage_det(p, cls, g_lit)
    assert gs_x == q(16, 9) and gs_c == q(11, 9) and istd == q(5, 9)
    assert q_gt(istd, q(1, 2))
    assert gl_x == q(10, 9) and gl_c == q(1, 3) and ilit == q(7, 9)
    assert q_gt(ilit, q(1, 2))
    # Uniform u = (1/3, 1/3, 1/3), c1={0,1}, c2={2}
    u = [q(1, 3), q(1, 3), q(1, 3)]
    cls_u = [[0, 1], [2]]
    gs_ux, gs_uc, istdu = leakage_det(u, cls_u, g_std)
    gl_ux, gl_uc, ilitu = leakage_det(u, cls_u, g_lit)
    assert gs_ux == q(2) and gs_uc == q(4, 3) and istdu == q(2, 3) and q_gt(istdu, q(1, 2))
    assert gl_ux == q(1) and gl_uc == q(1, 3) and ilitu == q(2, 3) and q_gt(ilitu, q(1, 2))
    print("CHECK_A_MINIMAL_N3_K2=PASS istd=5/9 ilit=7/9 unif=2/3")


def verify_b_s22():
    p = [q(4, 10), q(3, 10), q(2, 10), q(1, 10)]
    cls = make_skm_classes(2, 2)
    assert cls == [[0, 2], [1, 3]]
    gs_x, gs_c, istd = leakage_det(p, cls, g_std)
    gl_x, gl_c, ilit = leakage_det(p, cls, g_lit)
    assert gs_x == q(2) and gs_c == q(13, 10) and istd == q(7, 10) and q_gt(istd, q(1, 2))
    assert gl_x == q(8, 5) and gl_c == q(7, 10) and ilit == q(9, 10) and q_gt(ilit, q(1, 2))
    assert q_div(gs_x, gs_c) == q(20, 13) and q_gt(q(20, 13), q(1, 2))
    assert q_div(gl_x, gl_c) == q(16, 7) and q_gt(q(16, 7), q(1, 2))
    print("CHECK_B_S22=PASS istd=7/10 ilit=9/10 ratios=20/13,16/7")


def verify_c_skm_family():
    ks = (2, 3, 4, 5, 7)
    ms = (1, 2, 3, 5, 10, 20)
    checked = 0
    for K in ks:
        cap = q(K - 1, 2)
        prev_u = q(-1)
        prev_pe = q(-1)
        for m in ms:
            n = K * m
            cls = make_skm_classes(K, m)
            # Uniform prior
            u = [q(1, n)] * n
            gs_x, gs_c, istd = leakage_det(u, cls, g_std)
            gl_x, gl_c, ilit = leakage_det(u, cls, g_lit)
            assert gs_x == q(n + 1, 2) and gs_c == q(m + 1, 2)
            assert gl_x == q(n - 1, 2) and gl_c == q(m - 1, 2)
            assert istd == q((K - 1) * m, 2) and ilit == istd
            assert q_gt(istd, prev_u)
            prev_u = istd
            if m >= 2:
                assert q_gt(istd, cap)
            else:
                assert istd == cap

            # Tie-free p_eps prior at eps = 1 / (2 * K^2 * m^2)
            if m >= 2:
                eps = q(1, 2 * K * K * m * m)
                pe = [
                    q_add(q(1, n), q_mul(eps, q(n + 1 - 2 * x)))
                    for x in range(1, n + 1)
                ]
                check_prior(pe)
                # Strictly decreasing with step 2*eps and p_eps(n) > 1/n^2 > 0
                for idx in range(n - 1):
                    assert q_sub(pe[idx], pe[idx + 1]) == q_mul(q(2), eps)
                assert q_gt(pe[n - 1], q(1, n * n))

                gs_px, gs_pc, istd_p = leakage_det(pe, cls, g_std)
                _, _, ilit_p = leakage_det(pe, cls, g_lit)
                # Exact closed forms from Section 2.4
                exp_gx = q_sub(
                    q(n + 1, 2), q_mul(eps, q(n * (n * n - 1), 6))
                )
                exp_gc = q_sub(
                    q(m + 1, 2), q_mul(eps, q(K * K * m * (m * m - 1), 6))
                )
                exp_i = q_sub(
                    q((K - 1) * m, 2),
                    q_mul(eps, q(K * m * (K - 1) * (K * m * m + 1), 6)),
                )
                assert gs_px == exp_gx and gs_pc == exp_gc and istd_p == exp_i
                assert q_gt(istd_p, q((K - 1) * m, 3))
                assert q_gt(istd_p, cap)
                # Exact I_lit - I_std formula
                diff_ls = q_mul(
                    q(m),
                    q_sum(
                        [
                            q_sub(pe[r + K * (m - 1)], pe[n - 1])
                            for r in range(K)
                        ]
                    ),
                )
                assert q_sub(ilit_p, istd_p) == diff_ls and q_gt(diff_ls, q(0))
                assert q_gt(ilit_p, cap)
                assert q_gt(istd_p, prev_pe)
                prev_pe = istd_p
                if (K, m) == (2, 2):
                    assert istd_p == q(13, 16)
                if (K, m) == (2, 10):
                    assert istd_p == q(333, 80)
            checked += 1
    assert checked == 30
    print("CHECK_C_SKM_FAMILY=PASS pairs=" + str(checked) + " eps_examples=13/16,333/80")


def verify_d_general_partition():
    # Eq. (3): I(u) = (n^2 - sum m_j^2) / (2*n)
    parts = [
        (1,),
        (1, 1),
        (1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1),
        (2, 1),
        (2, 2),
        (3, 1, 1),
        (4, 3, 2, 1),
        (2, 2, 1, 1, 1, 1, 1, 1),
    ]
    for sizes in parts:
        n = sum(sizes)
        cls = []
        cur = 0
        for sz in sizes:
            cls.append(list(range(cur, cur + sz)))
            cur += sz
        u = [q(1, n)] * n
        _, _, istd = leakage_det(u, cls, g_std)
        _, _, ilit = leakage_det(u, cls, g_lit)
        sum_sq = sum(sz * sz for sz in sizes)
        expected = q(n * n - sum_sq, 2 * n)
        assert istd == expected and ilit == expected
        if all(sz == 1 for sz in sizes):
            assert expected == q(len(sizes) - 1, 2)
    print("CHECK_D_GENERAL_PARTITION=PASS partitions=" + str(len(parts)))


def verify_e_exdbdet():
    # Example 3.1: n=10, K=8, classes {1,2}, {4,5}, {3}, {6}, {7}, {8}, {9}, {10}
    cls = [[0, 1], [3, 4], [2], [5], [6], [7], [8], [9]]
    assert len(cls) == 8
    u = [q(1, 10)] * 10
    _, _, istd = leakage_det(u, cls, g_std)
    _, _, ilit = leakage_det(u, cls, g_lit)
    assert istd == q(43, 10) and ilit == q(43, 10)
    assert q_gt(istd, q(7, 2))
    print("CHECK_E_EXDBDET=PASS I=43/10>7/2")


def verify_f_glit_and_mult():
    # G_lit non-concavity at n=2
    p = [q(1), q(0)]
    q_d = [q(0), q(1)]
    mid = [q(1, 2), q(1, 2)]
    avg_glit = q_mul(q(1, 2), q_add(g_lit(p), g_lit(q_d)))
    assert avg_glit == q(1) and g_lit(mid) == q(1, 2) and q_gt(avg_glit, g_lit(mid))
    # Multiplicative ratio (Km+1)/(m+1) > (K-1)/2 for all K=2..10, m=1..20
    checked = 0
    for K in range(2, 11):
        for m in range(1, 21):
            assert q_gt(q(K * m + 1, m + 1), q(K - 1, 2))
            assert 2 * K * m + 2 > K * m + K - m - 1
            assert (K + 1) * m + 3 > K
            checked += 1
    print("CHECK_F_GLIT_NONCONCAVE_AND_MULT=PASS mult_pairs=" + str(checked))


def verify_g_negative_controls():
    # 1. Injective m=1 (S_{K,1}): equality I = (K-1)/2 holds for K=2..6
    for K in range(2, 7):
        u = [q(1, K)] * K
        cls = make_skm_classes(K, 1)
        _, _, istd = leakage_det(u, cls, g_std)
        _, _, ilit = leakage_det(u, cls, g_lit)
        assert istd == q(K - 1, 2) and ilit == q(K - 1, 2)
    # 2. Point-mass prior on S_{2,2}: I_std = I_lit = 0 <= 1/2
    pm = [q(1), q(0), q(0), q(0)]
    _, _, istd_pm = leakage_det(pm, make_skm_classes(2, 2), g_std)
    _, _, ilit_pm = leakage_det(pm, make_skm_classes(2, 2), g_lit)
    assert istd_pm == q(0) and ilit_pm == q(0)
    # 3. G_std IS concave at n=2 (contrasting with G_lit)
    avg_gstd = q_mul(q(1, 2), q_add(g_std([q(1), q(0)]), g_std([q(0), q(1)])))
    assert avg_gstd == q(1) and g_std([q(1, 2), q(1, 2)]) == q(3, 2)
    assert q_lt(avg_gstd, g_std([q(1, 2), q(1, 2)]))
    # 4. Too-large eps = 1/(K*m) breaks positivity of p_eps at x = n
    K, m = 2, 3
    n = K * m
    eps_bad = q(1, n)
    p_last_bad = q_sub(q(1, n), q_mul(eps_bad, q(n - 1)))
    assert p_last_bad[0] < 0
    print("CHECK_G_NEG_CONTROLS=PASS controls=4")


def main():
    ast_self_audit()
    verify_a_minimal_n3_k2()
    verify_b_s22()
    verify_c_skm_family()
    verify_d_general_partition()
    verify_e_exdbdet()
    verify_f_glit_and_mult()
    verify_g_negative_controls()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
