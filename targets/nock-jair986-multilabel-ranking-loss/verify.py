"""Self-contained pure-integer verifier for nock-jair986-multilabel-ranking-loss.

Refutes Richard Nock (JAIR 17:137-170, 2002, doi:10.1613/jair.986), Section 5.2.2 p. 148:
"One can wonder if the optimality is preserved in the unrestricted multilabel framework."

Purely in Z (zero floats, zero complex, zero div/mod/pow/shifts/bitwise/USub):
1. Sharpness at c = 2 (every nontrivial example has |S| = 1, so Z' == Z).
2. Taylor-series certificate 16487/10000 < e^(1/2) < 16488/10000.
3. Counterexample 1 (c = 3, W = {{2}:1, {0,2}:1, {1,2}:1}): direct failure of
   v_alg in argmin Z' against v* = (-1,-1,1) under BOTH eq. (3) and eqs. (30)-(31).
4. c = 4 dummy-class padding check (direct failure persists under BOTH variants),
   plus explicit confirmation that naive W_S = 0 padding fails at c = 5.
5. Counterexample 2 (c = 3, eq. (3), W = {{1}:1, {0,2}:1, {1,2}:2}): unique global
   minimizer (-1,0,1) beats all 10 W~+-monotone vectors; unique best_mono = (-1,1,1).
6. Counterexample 3 (c = 3, eqs. (30)-(31), W = {{1}:6, {2}:4, {0,1}:9}): unique global
   minimizer (-1,1,0) beats all 10 W~+-monotone vectors; unique best_mono = (-1,0,-1).
7. Free-alpha eq. (2) robustness on Counterexample 2 via exact integer AM-GM bounds
   covering ALL alpha in R (x = e^(alpha/2) > 0).
"""

import ast
import itertools


ALLOWED_IMPORTS = {"ast", "itertools"}
FORBIDDEN_OPS = (
    ast.USub,
    ast.UAdd,
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitXor,
    ast.BitAnd,
)
FORBIDDEN_CALLS = {
    "float",
    "round",
    "complex",
    "eval",
    "exec",
    "pow",
    "divmod",
    "__import__",
    "getattr",
    "setattr",
    "delattr",
    "compile",
}


def ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    open_calls = 0
    imports = set()
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in ALLOWED_IMPORTS, "Forbidden import: " + alias.name
                imports.add(alias.name)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, FORBIDDEN_OPS):
            raise AssertionError("Forbidden op: " + type(node).__name__)
        if isinstance(node, ast.Attribute) and node.attr == "open":
            raise AssertionError("Attribute .open forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls = open_calls + 1
            if node.func.id in FORBIDDEN_CALLS:
                raise AssertionError("Forbidden call: " + node.func.id)
    assert open_calls == 1, "Expected single open(__file__) call"
    return sorted(imports), open_calls, nodes


def pow_int(base, exp):
    res = 1
    for _i in range(exp):
        res = res * base
    return res


def div_exact(a, b):
    assert a >= 0 and b > 0
    q = 0
    rem = a
    while rem >= b:
        rem = rem - b
        q = q + 1
    assert rem == 0, "Non-exact division"
    return q


def certify_t_bounds():
    # Prove 16487/10000 < sqrt(e) < 16488/10000 from e = sum_{m>=0} 1/m!.
    # Tail R_12 = sum_{m>=13} 1/m! < (1/12!) * sum_{r>=1} 1/13^r = 1/(12 * 12!) < 1/12!.
    fact = [1]
    for m in range(1, 13):
        fact.append(fact[m - 1] * m)
    denom = fact[12]
    s_num = 0
    for m in range(0, 13):
        term = 1
        for j in range(m + 1, 13):
            term = term * j
        s_num = s_num + term
    t_lo = 16487
    t_hi = 16488
    scale = 10000
    assert t_lo * t_lo * denom < s_num * scale * scale
    assert (s_num + 1) * scale * scale < t_hi * t_hi * denom
    return t_lo, t_hi, scale


def poly_interval_lt(c_a, c_b, t_lo, t_hi, scale):
    # Certify sum_{d=0}^4 c_a[d]*(t_hi/scale)^d < sum_{d=0}^4 c_b[d]*(t_lo/scale)^d.
    lhs = 0
    rhs = 0
    for d in range(5):
        lhs = lhs + c_a[d] * pow_int(t_hi, d) * pow_int(scale, 4 - d)
        rhs = rhs + c_b[d] * pow_int(t_lo, d) * pow_int(scale, 4 - d)
    return lhs < rhs


def z_poly(items, v, c, common_den, use_eq3):
    # Length-5 tuple for common_den * e * Z(v) in powers of t = e^(1/2).
    coeffs = [0, 0, 0, 0, 0]
    for s_tup, w in items:
        s_set = set(s_tup)
        sz = len(s_set)
        pair_den = sz * (c - sz) if use_eq3 else sz
        wt = div_exact(common_den * w, pair_den)
        for j in s_tup:
            for k in range(c):
                if k not in s_set:
                    deg = 2 + v[k] - v[j]
                    assert 0 <= deg <= 4
                    coeffs[deg] = coeffs[deg] + wt
    return tuple(coeffs)


def z_trans_poly(items, v, c, common_den, use_eq3):
    wt_plus = [0] * c
    for s_tup, w in items:
        sz = len(s_tup)
        for j in s_tup:
            wt_plus[j] = wt_plus[j] + div_exact(common_den * w, sz)
    pair_div = (c - 1) if use_eq3 else 1
    coeffs = [0, 0, 0, 0, 0]
    for j in range(c):
        wj = div_exact(wt_plus[j], pair_div)
        for k in range(c):
            if j != k:
                deg = 2 + v[k] - v[j]
                coeffs[deg] = coeffs[deg] + wj
    return tuple(wt_plus), tuple(coeffs)


def find_min_class(all_vs, poly_map, t_lo, t_hi, scale):
    rep = None
    for v in all_vs:
        ok = True
        for u in all_vs:
            if poly_map[u] == poly_map[v]:
                continue
            if not poly_interval_lt(poly_map[v], poly_map[u], t_lo, t_hi, scale):
                ok = False
                break
        if ok:
            if rep is None:
                rep = v
            else:
                assert poly_map[v] == poly_map[rep]
    assert rep is not None, "No certified minimum equivalence class"
    return [v for v in all_vs if poly_map[v] == poly_map[rep]]


def find_unique_min(all_vs, poly_map, t_lo, t_hi, scale):
    cls = find_min_class(all_vs, poly_map, t_lo, t_hi, scale)
    assert len(cls) == 1, "Expected unique minimizer, got " + str(cls)
    return cls[0]


def all_vectors(c):
    neg1 = 0 - 1
    return list(itertools.product([neg1, 0, 1], repeat=c))


def check_c2_sharpness():
    # At c = 2, every proper nonempty subset has |S| = 1, so Z == Z' for all (W_{0}, W_{1}).
    all_vs = all_vectors(2)
    for w0, w1 in ((1, 1), (1, 5), (7, 2)):
        items = [((0,), w0), ((1,), w1)]
        for use_eq3 in (True, False):
            for v in all_vs:
                zp = z_poly(items, v, 2, 1, use_eq3)
                _wp, ztp = z_trans_poly(items, v, 2, 1, use_eq3)
                assert zp == ztp


def check_counterexample_1_c3(t_lo, t_hi, scale):
    c = 3
    all_vs = all_vectors(c)
    items = [((2,), 1), ((0, 2), 1), ((1, 2), 1)]
    neg1 = 0 - 1
    for use_eq3 in (True, False):
        common_den = 4
        z_map = {}
        zt_map = {}
        wt_plus = None
        for v in all_vs:
            z_map[v] = z_poly(items, v, c, common_den, use_eq3)
            wt_plus, zt_map[v] = z_trans_poly(items, v, c, common_den, use_eq3)
        assert wt_plus == (2, 2, 8)
        alg_cls = find_min_class(all_vs, zt_map, t_lo, t_hi, scale)
        assert set(alg_cls) == set([(neg1, neg1, 0), (0, 0, 1)])
        opt_v = find_unique_min(all_vs, z_map, t_lo, t_hi, scale)
        assert opt_v == (neg1, neg1, 1)
        for alg_v in alg_cls:
            assert poly_interval_lt(z_map[opt_v], z_map[alg_v], t_lo, t_hi, scale)
    return (neg1, neg1, 1), [(neg1, neg1, 0), (0, 0, 1)]


def check_c4_and_c5_padding(t_lo, t_hi, scale):
    # c = 4 dummy-class padding preserves direct failure under both eq. (3) and eqs. (30)-(31).
    items = [((2,), 1), ((0, 2), 1), ((1, 2), 1)]
    neg1 = 0 - 1
    all_v4 = all_vectors(4)
    for use_eq3 in (True, False):
        common_den = 12
        z_map = {}
        zt_map = {}
        wt_plus = None
        for v in all_v4:
            z_map[v] = z_poly(items, v, 4, common_den, use_eq3)
            wt_plus, zt_map[v] = z_trans_poly(items, v, 4, common_den, use_eq3)
        assert wt_plus == (6, 6, 24, 0)
        alg_v = find_unique_min(all_v4, zt_map, t_lo, t_hi, scale)
        opt_v = find_unique_min(all_v4, z_map, t_lo, t_hi, scale)
        assert alg_v == (0, 0, 1, neg1)
        assert opt_v == (neg1, neg1, 1, neg1)
        assert poly_interval_lt(z_map[opt_v], z_map[alg_v], t_lo, t_hi, scale)
    # c = 5 naive padding check: Z_eq3(0, 0, 1, -1, -1) < Z_eq3(-1, -1, 1, -1, -1).
    p_cheat = z_poly(items, (0, 0, 1, neg1, neg1), 5, 24, True)
    p_pad = z_poly(items, (neg1, neg1, 1, neg1, neg1), 5, 24, True)
    assert poly_interval_lt(p_cheat, p_pad, t_lo, t_hi, scale)


def check_counterexample_2_eq3(t_lo, t_hi, scale):
    c = 3
    all_vs = all_vectors(c)
    items = [((1,), 1), ((0, 2), 1), ((1, 2), 2)]
    common_den = 4
    z_map = {}
    wt_plus = None
    for v in all_vs:
        z_map[v] = z_poly(items, v, c, common_den, True)
        wt_plus, _zt = z_trans_poly(items, v, c, common_den, True)
    # wt_plus = (2, 8, 6) -> W~+ = (1/2, 2, 3/2), ordering 0 < 2 < 1.
    assert wt_plus == (2, 8, 6)
    opt_v = find_unique_min(all_vs, z_map, t_lo, t_hi, scale)
    neg1 = 0 - 1
    assert opt_v == (neg1, 0, 1)
    assert opt_v[2] > opt_v[1]
    mono_vs = [v for v in all_vs if v[0] <= v[2] and v[2] <= v[1]]
    assert len(mono_vs) == 10
    best_mono = find_unique_min(mono_vs, z_map, t_lo, t_hi, scale)
    assert best_mono == (neg1, 1, 1)
    assert poly_interval_lt(z_map[opt_v], z_map[best_mono], t_lo, t_hi, scale)
    return opt_v, best_mono


def check_counterexample_3_unnorm(t_lo, t_hi, scale):
    c = 3
    all_vs = all_vectors(c)
    items = [((1,), 6), ((2,), 4), ((0, 1), 9)]
    common_den = 2
    z_map = {}
    wt_plus = None
    for v in all_vs:
        z_map[v] = z_poly(items, v, c, common_den, False)
        wt_plus, _zt = z_trans_poly(items, v, c, common_den, False)
    # wt_plus = (9, 21, 8) -> W~+ = (9/2, 21/2, 4), ordering 2 < 0 < 1.
    assert wt_plus == (9, 21, 8)
    opt_v = find_unique_min(all_vs, z_map, t_lo, t_hi, scale)
    neg1 = 0 - 1
    assert opt_v == (neg1, 1, 0)
    assert opt_v[2] > opt_v[0]
    mono_vs = [v for v in all_vs if v[2] <= v[0] and v[0] <= v[1]]
    assert len(mono_vs) == 10
    best_mono_cls = find_min_class(mono_vs, z_map, t_lo, t_hi, scale)
    assert set(best_mono_cls) == set([(neg1, 0, neg1), (0, 1, 0)])
    for bm in best_mono_cls:
        assert poly_interval_lt(z_map[opt_v], z_map[bm], t_lo, t_hi, scale)
    return opt_v, best_mono_cls


def check_free_alpha_eq2():
    # On Counterexample 2, g_v(x) = 4 * Z_eq2(alpha, v) with x = e^(alpha/2) > 0.
    # Polynomial coefficients (c[-2], c[-1], c[0], c[1], c[2]) for x^(-2)..x^2.
    items = [((1,), 1), ((0, 2), 1), ((1, 2), 2)]
    all_vs = all_vectors(3)
    neg1 = 0 - 1

    def g_coeffs(v):
        coeffs = [0, 0, 0, 0, 0]
        for s_tup, w in items:
            s_set = set(s_tup)
            wt = div_exact(4 * w, len(s_set) * (3 - len(s_set)))
            for j in s_tup:
                for k in range(3):
                    if k not in s_set:
                        deg = 2 + v[k] - v[j]
                        coeffs[deg] = coeffs[deg] + wt
        return tuple(coeffs)

    opt_c = g_coeffs((neg1, 0, 1))
    assert opt_c == (4, 8, 0, 4, 0)
    # Evaluate g_opt(7/4) = 4*(16/49) + 8*(4/7) + 4*(7/4) = 631/49 (alpha = 2*ln(7/4) > 0).
    u_num = 4 * 16 + 8 * 4 * 7 + 7 * 49
    u_den = 49
    assert u_num == 631

    # Verify AM-GM lower bounds strictly exceed 631/49 for all 10 W~+-monotone vectors and all x > 0.
    mono_vs = [v for v in all_vs if v[0] <= v[2] and v[2] <= v[1]]
    assert len(mono_vs) == 10
    for u in mono_vs:
        cu = g_coeffs(u)
        if cu == (0, 0, 16, 0, 0):
            # Constant 16 > 631/49
            assert u_num < 16 * u_den
        elif cu == (0, 8, 4, 4, 0) or cu == (8, 0, 4, 0, 4):
            # >= 4 + 2*sqrt(32) = 4 + 8*sqrt(2); check (u_num - 4*u_den)^2 < 128*u_den^2
            diff = u_num - 4 * u_den
            assert diff * diff < 128 * u_den * u_den
        elif cu == (0, 10, 4, 2, 0) or cu == (10, 0, 4, 0, 2):
            # >= 4 + 2*sqrt(20) = 4 + 4*sqrt(5); check (u_num - 4*u_den)^2 < 80*u_den^2
            diff = u_num - 4 * u_den
            assert diff * diff < 80 * u_den * u_den
        elif cu == (6, 6, 0, 2, 2):
            # >= 2*sqrt(12) + 2*sqrt(12) = 8*sqrt(3); check u_num^2 < 192*u_den^2
            assert u_num * u_num < 192 * u_den * u_den
        else:
            raise AssertionError("Unexpected monotone coeff tuple: " + str(cu))
    return u_num, u_den


def main():
    imports, open_calls, nodes = ast_audit()
    check_c2_sharpness()
    t_lo, t_hi, scale = certify_t_bounds()
    ce1_opt, ce1_algs = check_counterexample_1_c3(t_lo, t_hi, scale)
    check_c4_and_c5_padding(t_lo, t_hi, scale)
    ce2_opt, ce2_mono = check_counterexample_2_eq3(t_lo, t_hi, scale)
    ce3_opt, ce3_mono = check_counterexample_3_unnorm(t_lo, t_hi, scale)
    u_num, u_den = check_free_alpha_eq2()
    print(
        "AST_SELF_AUDIT=PASS imports=" + str(imports)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
        + " | JA986_OK c2_sharp=OK"
        + " t=(" + str(t_lo) + "," + str(t_hi) + ")/" + str(scale)
        + " | ce1_c3_opt=" + str(ce1_opt) + ",algs=" + str(ce1_algs)
        + " | c4_pad=REFUTED,c5_naive_fails=OK"
        + " | ce2_eq3_opt=" + str(ce2_opt) + ",best_mono=" + str(ce2_mono)
        + " | ce3_unnorm_opt=" + str(ce3_opt) + ",best_mono=" + str(ce3_mono)
        + " | free_alpha_ub=" + str(u_num) + "/" + str(u_den) + "<all_10_mono"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
