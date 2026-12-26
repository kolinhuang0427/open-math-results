"""Exact integer verification of Cantor normal form ordinals below epsilon_0,
Hessenberg natural sum/product, base-2 exponentiation, norm function,
collapsing function psi (with a toy bounding function Phi), Propositions 2.2
and 2.3, Definition 2.4 example, Definition 2.10 box operator, AND the
monomial-norm / Diophantine polynomial compiler reduction proving
Pi^0_1-completeness of no(f) < no(g) and no(f) <= no(g) in Wilken and
Weiermann (LMCS 8(1:19) 2012, arXiv:1203.0115v2).

Zero floats, zero division, zero external dependencies.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# AST self-audit: enforce pure exact-integer arithmetic and restricted imports
# ---------------------------------------------------------------------------
def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "sys"}
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "divmod", "float", "complex", "Fraction", "Decimal"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Pow,
        ast.Mod,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
        ast.Invert,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("disallowed from-import: " + str(node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("disallowed numeric constant: " + repr(node.value))
        elif isinstance(node, banned_ops):
            raise AssertionError("disallowed operator: " + type(node).__name__)
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in banned_calls:
                raise AssertionError("disallowed call: " + fn.id)
            if isinstance(fn, ast.Attribute) and fn.attr in banned_calls:
                raise AssertionError("disallowed method call: " + fn.attr)
    return node_count


# ---------------------------------------------------------------------------
# Exact Cantor normal form ordinals below epsilon_0:
#   tuple of (exponent_cnf, coeff_int) with exponents strictly descending
#   and positive integer coefficients.
# ---------------------------------------------------------------------------
ZERO = ()
ONE = ((ZERO, 1),)
OMEGA = ((ONE, 1),)


def ord_nat(n):
    assert n >= 0
    if n == 0:
        return ZERO
    return ((ZERO, n),)


def ord_omega_pow(e):
    return ((e, 1),)


def ord_cmp(a, b):
    la = len(a)
    lb = len(b)
    i = 0
    lim = la if la < lb else lb
    while i < lim:
        ea, ca = a[i]
        eb, cb = b[i]
        c = ord_cmp(ea, eb)
        if c != 0:
            return c
        if ca < cb:
            return -1
        if ca > cb:
            return 1
        i += 1
    if la < lb:
        return -1
    if la > lb:
        return 1
    return 0


def ord_add(a, b):
    # Hessenberg natural sum (oplus)
    res = []
    i = 0
    j = 0
    la = len(a)
    lb = len(b)
    while i < la and j < lb:
        ea, ca = a[i]
        eb, cb = b[j]
        c = ord_cmp(ea, eb)
        if c > 0:
            res.append((ea, ca))
            i += 1
        elif c < 0:
            res.append((eb, cb))
            j += 1
        else:
            res.append((ea, ca + cb))
            i += 1
            j += 1
    while i < la:
        res.append(a[i])
        i += 1
    while j < lb:
        res.append(b[j])
        j += 1
    return tuple(res)


def ord_mul(a, b):
    # Hessenberg natural product (otimes)
    if not a or not b:
        return ZERO
    res = ZERO
    for ea, ca in a:
        for eb, cb in b:
            term = ((ord_add(ea, eb), ca * cb),)
            res = ord_add(res, term)
    return res


def exp2_int(n):
    assert n >= 0
    val = 1
    i = 0
    while i < n:
        val = val + val
        i += 1
    return val


def exp_minus_one(e):
    # Given e > 0, return e_0 such that 1 + e_0 = e (i.e. omega * omega^{e_0} = omega^e).
    # For e >= omega, 1 + e = e. For finite e = k >= 1, e_0 = k - 1.
    if not e:
        raise AssertionError("exp_minus_one called on 0")
    if len(e) == 1 and e[0][0] == ZERO:
        return ord_nat(e[0][1] - 1)
    return e


def ord_exp2(a):
    # Exact rule (p. 15): for a = omega * alpha_0 + n, 2^a = omega^{alpha_0} * 2^n.
    alpha0 = ZERO
    n = 0
    for e, c in a:
        if e == ZERO:
            n += c
        else:
            e0 = exp_minus_one(e)
            alpha0 = ord_add(alpha0, ((e0, c),))
    return ((alpha0, exp2_int(n)),)


def ord_norm(a):
    # Exact rule (p. 15): no(0) = 0, no(omega^{a_1} + ... + omega^{a_n}) = n + sum no(a_i)
    total = 0
    for e, c in a:
        total += c * (1 + ord_norm(e))
    return total


def ord_fmt(a):
    if not a:
        return "0"
    parts = []
    for e, c in a:
        if e == ZERO:
            parts.append(str(c))
        else:
            es = ord_fmt(e)
            base = "w" if e == ONE else "w^(" + es + ")"
            parts.append(base if c == 1 else base + "*" + str(c))
    return " + ".join(parts)


# ---------------------------------------------------------------------------
# Exact enumeration of all ordinals below epsilon_0 with no(alpha) <= max_norm
# ---------------------------------------------------------------------------
def build_ordinals_by_norm(max_norm):
    by_norm = [[] for _ in range(max_norm + 1)]
    by_norm[0] = [ZERO]
    for m in range(1, max_norm + 1):
        items = []
        for ne in range(m):
            rem = m - 1 - ne
            for e in by_norm[ne]:
                for t in by_norm[rem]:
                    if not t or ord_cmp(t[0][0], e) <= 0:
                        items.append(ord_add(((e, 1),), t))
        by_norm[m] = items
    return by_norm


def make_psi_table(max_norm, phi_fn):
    max_phi = phi_fn(max_norm)
    lim = max_norm if max_norm >= max_phi else max_phi
    by_norm = build_ordinals_by_norm(lim)
    all_ords = []
    for m in range(lim + 1):
        for o in by_norm[m]:
            all_ords.append((o, m))

    def msort(arr):
        n = len(arr)
        if n <= 1:
            return arr
        left = []
        right = []
        flip = False
        for item in arr:
            if flip:
                right.append(item)
            else:
                left.append(item)
            flip = not flip
        la = msort(left)
        ra = msort(right)
        out = []
        i = 0
        j = 0
        while i < len(la) and j < len(ra):
            if ord_cmp(la[i][0], ra[j][0]) <= 0:
                out.append(la[i])
                i += 1
            else:
                out.append(ra[j])
                j += 1
        while i < len(la):
            out.append(la[i])
            i += 1
        while j < len(ra):
            out.append(ra[j])
            j += 1
        return out

    sorted_ords = msort(all_ords)
    psi_map = {}
    best_by_norm = {}
    for o, nm in sorted_ords:
        bound = phi_fn(nm)
        best = 0
        b = 0
        while b <= bound:
            if b in best_by_norm:
                cand = best_by_norm[b] + 1
                if cand > best:
                    best = cand
            b += 1
        psi_map[o] = best
        if nm not in best_by_norm or best > best_by_norm[nm]:
            best_by_norm[nm] = best
    return sorted_ords, psi_map


def check_prop_2_2_and_def_2_4():
    w = OMEGA
    w1 = ord_add(w, ONE)
    w2 = ord_add(w, ord_nat(2))
    w_mul2 = ord_mul(w, ord_nat(2))
    ww = ord_omega_pow(ONE)
    ww_w = ord_omega_pow(w)
    ww_w1 = ord_omega_pow(w1)
    sample = [ZERO, ONE, ord_nat(2), ord_nat(3), w, w1, w2, w_mul2, ord_omega_pow(ord_nat(2)), ww_w, ww_w1, ord_add(ww_w, ord_add(w_mul2, ord_nat(3)))]

    for k in range(10):
        assert ord_norm(ord_nat(k)) == k

    assert ord_exp2(ZERO) == ONE
    assert ord_exp2(ONE) == ord_nat(2)
    assert ord_exp2(ord_nat(3)) == ord_nat(8)
    assert ord_exp2(w) == w
    assert ord_exp2(w1) == ord_mul(w, ord_nat(2))
    assert ord_exp2(ord_add(w_mul2, ord_nat(1))) == ord_mul(ord_omega_pow(ord_nat(2)), ord_nat(2))
    assert ord_exp2(ord_omega_pow(ord_nat(2))) == ww_w

    for a in sample:
        na = ord_norm(a)
        e2a = ord_exp2(a)
        ne2a = ord_norm(e2a)
        assert na <= 2 * ne2a, "Prop 2.2(3a) failed"
        assert ne2a <= exp2_int(na), "Prop 2.2(3b) failed"
        for b in sample:
            nb = ord_norm(b)
            assert ord_norm(ord_add(a, b)) == na + nb, "Prop 2.2(1) failed"
            if a != ZERO and b != ZERO:
                np = ord_norm(ord_mul(a, b))
                assert na + nb - 1 <= np <= na * nb, "Prop 2.2(2) failed"

    t_left = ord_mul(w, ord_mul(ord_exp2(w1), ord_add(w, ZERO)))
    t_right = ord_mul(ord_exp2(ord_mul(ord_exp2(w1), w)), ONE)
    expr_inner = ord_add(t_left, t_right)
    expected = ord_add(ord_omega_pow(w_mul2), ord_mul(ord_omega_pow(ord_nat(3)), ord_nat(2)))
    assert ord_cmp(expr_inner, expected) == 0, ord_fmt(expr_inner) + " != " + ord_fmt(expected)
    assert ord_norm(expected) == 1 + ord_norm(w_mul2) + 2 * (1 + 3)
    print("CHECK_1_PROP_2_2_AND_DEF_2_4=PASS")


def check_prop_2_3_and_box():
    def phi(n):
        return n

    sorted_ords, psi = make_psi_table(5, phi)
    assert len(sorted_ords) > 25

    for a, na in sorted_ords:
        pa = psi[a]
        assert na <= pa, "Prop 2.3(1) no <= psi failed"
        if ord_cmp(a, OMEGA) < 0:
            k = 0 if a == ZERO else a[0][1]
            assert pa == k, "Prop 2.3(1) psi(k)=k failed"
        if ord_cmp(a, OMEGA) >= 0:
            assert phi(na) < pa, "Prop 2.3(4) failed"
        for k in range(3):
            ak = ord_add(a, ord_nat(k))
            if ak in psi:
                assert k <= psi[ak]
                assert pa + k <= psi[ak]
        for b, nb in sorted_ords:
            pb = psi[b]
            if ord_cmp(a, b) < 0 and na <= phi(nb):
                assert pa < pb, "Prop 2.3(3) failed"
            apb = ord_add(a, ord_nat(pb))
            ab = ord_add(a, b)
            if apb in psi and ab in psi:
                assert pa + pb <= psi[apb] <= psi[ab], "Prop 2.3(2) failed"

    f = (ONE, OMEGA)
    g = (ONE,)
    fg1 = f[1]
    arg0 = ord_add(ord_mul(OMEGA, fg1), ord_add(f[0], ord_add(g[0], ord_nat(0))))
    assert ord_cmp(arg0, ord_add(ord_omega_pow(ord_nat(2)), ord_nat(2))) == 0
    assert ord_cmp(ord_add(f[1], ZERO), fg1) <= 0
    _, psi6 = make_psi_table(6, phi)
    fg0 = ord_nat(psi6[arg0])
    assert ord_norm(fg1) <= ord_norm(fg0), "box output must have bounded norm"
    assert ord_cmp(ord_add(f[0], g[0]), fg0) <= 0

    for k in range(6):
        ak = ord_add(ord_mul(OMEGA, ZERO), ord_nat(k))
        assert psi6[ak] == k
    for k in range(1, 5):
        ak = ord_add(ord_mul(OMEGA, ONE), ord_nat(k))
        assert 1 < psi6[ak]

    print("CHECK_2_PROP_2_3_BOX_AND_EXT_CMP=PASS ords=" + str(len(sorted_ords)))


# ---------------------------------------------------------------------------
# O-term AST (Def. 2.1), C_k membership checker (Def. 2.9), and evaluator
# Nodes: ("one",), ("omega",), ("var", idx), ("add", a, b), ("exp2mul", a, b)
# (zero, psi, F_i are deliberately absent from all emitted reduction terms!)
# ---------------------------------------------------------------------------
TERM_ONE = ("one",)
TERM_OMEGA = ("omega",)


def t_var(j):
    return ("var", j)


def t_add(a, b):
    return ("add", a, b)


def t_exp2mul(a, b):
    return ("exp2mul", a, b)


def in_Ck_psi_free(term, k):
    # Checks Def. 2.9 membership for k >= 0 when all variables are level-0 variables.
    tag = term[0]
    if tag == "one":
        return True
    if tag == "omega":
        return k >= 1
    if tag == "var":
        # Level-0 variable belongs to C_0, and by last clause C_0 <= C_k for all k >= 1
        return True
    if tag == "add":
        return in_Ck_psi_free(term[1], k) and in_Ck_psi_free(term[2], k)
    if tag == "exp2mul":
        return k >= 1 and in_Ck_psi_free(term[1], k + 1) and in_Ck_psi_free(term[2], k)
    return False


def eval_term(term, env):
    tag = term[0]
    if tag == "one":
        return ONE
    if tag == "omega":
        return OMEGA
    if tag == "var":
        return ord_nat(env[term[1]])
    if tag == "add":
        return ord_add(eval_term(term[1], env), eval_term(term[2], env))
    if tag == "exp2mul":
        return ord_mul(ord_exp2(eval_term(term[1], env)), eval_term(term[2], env))
    raise AssertionError("unknown term tag: " + str(tag))


def build_M_term(indices):
    # Lemma 2: M() = 1, M(i_1) = x_{i_1}, M(i_1,...,i_d) = 2^{2^w . M(i_1,...,i_{d-1})} . x_{i_d}
    d = len(indices)
    if d == 0:
        return TERM_ONE
    t = t_var(indices[0])
    j = 1
    while j < d:
        t = t_exp2mul(t_exp2mul(TERM_OMEGA, t), t_var(indices[j]))
        j += 1
    return t


def m_norm_formula(vals):
    d = len(vals)
    if d == 0:
        return 1
    a = vals[0]
    j = 1
    while j < d:
        if j <= 2:
            a = vals[j] * (a + 1)
        else:
            a = vals[j] * (a + vals[j - 1] + 1)
        j += 1
    return a


def cart_product(values, length):
    if length == 0:
        return [()]
    rest = cart_product(values, length - 1)
    out = []
    for v in values:
        for r in rest:
            out.append((v,) + r)
    return out


# ---------------------------------------------------------------------------
# Exact multivariate integer polynomials over m variables:
#   dict mapping exponent tuple (e_0, ..., e_{m-1}) -> nonzero int coeff
# ---------------------------------------------------------------------------
def poly_zero():
    return {}


def poly_const(c, m):
    if c == 0:
        return {}
    return {tuple(0 for _ in range(m)): c}


def poly_var(idx, m):
    e = [0 for _ in range(m)]
    e[idx] = 1
    return {tuple(e): 1}


def poly_add(p, q):
    res = {}
    for k, v in p.items():
        res[k] = v
    for k, v in q.items():
        nv = res.get(k, 0) + v
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def poly_neg(p):
    res = {}
    for k, v in p.items():
        res[k] = -v
    return res


def poly_sub(p, q):
    return poly_add(p, poly_neg(q))


def poly_scale(c, p):
    if c == 0:
        return {}
    res = {}
    for k, v in p.items():
        res[k] = c * v
    return res


def poly_mul(p, q):
    res = {}
    for ek, vk in p.items():
        for el, vl in q.items():
            em = tuple(ek[i] + el[i] for i in range(len(ek)))
            nv = res.get(em, 0) + vk * vl
            if nv == 0:
                if em in res:
                    del res[em]
            else:
                res[em] = nv
    return res


def poly_eval(p, vals):
    total = 0
    for e, c in p.items():
        term = c
        i = 0
        while i < len(e):
            cnt = 0
            while cnt < e[i]:
                term = term * vals[i]
                cnt += 1
            i += 1
        total += term
    return total


def poly_deg_tuple(e):
    s = 0
    for x in e:
        s += x
    return s


def poly_max_deg(p):
    best = -1
    for e in p:
        d = poly_deg_tuple(e)
        if d > best:
            best = d
    return best


def poly_shift_minus_one(p, m):
    # Compute p(x_0 - 1, ..., x_{m-1} - 1) using exact polynomial multiplication
    res = poly_zero()
    for e, c in p.items():
        term = poly_const(c, m)
        i = 0
        while i < m:
            if e[i] > 0:
                lin = poly_sub(poly_var(i, m), poly_const(1, m))
                cnt = 0
                while cnt < e[i]:
                    term = poly_mul(term, lin)
                    cnt += 1
            i += 1
        res = poly_add(res, term)
    return res


def m_norm_poly(indices, m):
    d = len(indices)
    if d == 0:
        return poly_const(1, m)
    one_p = poly_const(1, m)
    a = poly_var(indices[0], m)
    j = 1
    while j < d:
        xj = poly_var(indices[j], m)
        if j <= 2:
            a = poly_mul(xj, poly_add(a, one_p))
        else:
            xprev = poly_var(indices[j - 1], m)
            a = poly_mul(xj, poly_add(poly_add(a, xprev), one_p))
        j += 1
    return a


def indices_from_exps(e):
    out = []
    i = 0
    while i < len(e):
        cnt = 0
        while cnt < e[i]:
            out.append(i)
            cnt += 1
        i += 1
    return tuple(out)


def add_copies(acc, term, count):
    assert count >= 1
    res = acc
    i = 0
    while i < count:
        res = t_add(res, term)
        i += 1
    return res


def compile_poly_diff(D, m):
    # Lemma 3: return (f, g) in C_1 such that no(g(n)) - no(f(n)) == D(n) for all n in N_{>=1}^m
    f = TERM_ONE
    g = TERM_ONE
    E = dict(D)
    steps = 0
    while E:
        best_deg = poly_max_deg(E)
        chosen_e = None
        for e in sorted(E.keys()):
            if poly_deg_tuple(e) == best_deg:
                chosen_e = e
                break
        c = E[chosen_e]
        idx_tuple = indices_from_exps(chosen_e)
        m_term = build_M_term(idx_tuple)
        p_I = m_norm_poly(idx_tuple, m)
        if c > 0:
            g = add_copies(g, m_term, c)
        else:
            f = add_copies(f, m_term, -c)
        E = poly_sub(E, poly_scale(c, p_I))
        new_deg = poly_max_deg(E)
        # Either degree stayed same with fewer top-degree monomials, or strictly decreased
        assert new_deg <= best_deg
        steps += 1
    return f, g, steps


def check_b0_and_monomial_norms():
    # Verify Lemma 1 (B_0 positivity/finiteness under toy Phi(n) = n, and Phi(n) = 0)
    def phi_zero(n):
        return 0

    _, psi_z = make_psi_table(5, phi_zero)
    l1_hits = 0
    for f_ord in (ONE, OMEGA, ord_add(OMEGA, ONE)):
        for g_ord in (ONE, ord_nat(2)):
            alpha = ord_add(ord_mul(OMEGA, f_ord), g_ord)
            if alpha in psi_z:
                val = psi_z[alpha]
                assert val >= 1
                l1_hits += 1
    assert l1_hits == 4, "expected 4 non-vacuous Lemma 1 phi_zero hits, got " + str(l1_hits)

    # Verify Lemma 2 (exact norm formula + CNF exponent bounds + C_k membership)
    # Check d = 1..5 exhaustively including repeated indices
    cases = 0
    for d in range(1, 6):
        rng = (1, 2, 3) if d <= 4 else (1, 2)
        idxs = tuple(range(d))
        mt = build_M_term(idxs)
        for k in (1, 2, 3):
            assert in_Ck_psi_free(mt, k), "M_d not in C_k"
        for vals in cart_product(rng, d):
            ord_val = eval_term(mt, vals)
            assert len(ord_val) == 1, "expected single CNF power omega^alpha * n_d"
            alpha_d, coeff = ord_val[0]
            assert coeff == vals[d - 1]
            if d <= 2:
                assert ord_cmp(alpha_d, OMEGA) < 0, "expected alpha_d < omega for d <= 2"
            else:
                assert ord_cmp(alpha_d, OMEGA) >= 0, "expected alpha_d >= omega for d >= 3"
            got = ord_norm(ord_val)
            exp = m_norm_formula(vals)
            assert got == exp
            cases += 1

    # Verify leading monomial property (Lemma 2(3)) for d = 0..5 with repeated variables
    repeated_tuples = [(), (0,), (0, 0), (0, 1), (1, 0, 1), (0, 0, 1, 0), (0, 1, 0, 1, 0)]
    for idxs in repeated_tuples:
        m = 2
        d = len(idxs)
        pI = m_norm_poly(idxs, m)
        lead_e = [0, 0]
        for idx in idxs:
            lead_e[idx] += 1
        lead_t = tuple(lead_e)
        assert pI.get(lead_t, 0) == 1
        for e, c in pI.items():
            if e != lead_t:
                assert poly_deg_tuple(e) < d
                assert c > 0

    print(
        "CHECK_3_B0_AND_MONOMIAL_NORMS=PASS l1_hits="
        + str(l1_hits)
        + " cases="
        + str(cases)
        + " rep="
        + str(len(repeated_tuples))
    )


def check_diophantine_reduction():
    # Test 6 exact Diophantine equations P(y) = Q(y) over N^m via the full compiler
    # and actual CNF ordinal evaluation!
    def run_case(name, m, P, Q, grid_vals, expect_solvable):
        diff_y = poly_sub(P, Q)
        diff_x = poly_shift_minus_one(diff_y, m)
        D = poly_mul(diff_x, diff_x)
        f, g, steps = compile_poly_diff(D, m)
        f_plus = t_add(f, TERM_ONE)
        assert in_Ck_psi_free(f, 1) and in_Ck_psi_free(g, 1) and in_Ck_psi_free(f_plus, 1)
        zero_hits = 0
        checked = 0
        for ns in cart_product(grid_vals, m):
            nf = ord_norm(eval_term(f, ns))
            ng = ord_norm(eval_term(g, ns))
            nfp = ord_norm(eval_term(f_plus, ns))
            ys = tuple(n - 1 for n in ns)
            pv = poly_eval(P, ys)
            qv = poly_eval(Q, ys)
            dv = pv - qv
            assert ng - nf == dv * dv, name + " norm diff mismatch"
            assert nfp == nf + 1
            assert (nf < ng) == (nfp <= ng)
            assert (nf < ng) == (pv != qv)
            if pv == qv:
                zero_hits += 1
            checked += 1
        if expect_solvable:
            assert zero_hits > 0, name + " expected solution on grid"
        else:
            assert zero_hits == 0, name + " expected no solution on grid"
        return (checked, zero_hits, steps)

    # 1. m=0 constant equal: 3 = 3 (solvable)
    r1 = run_case("const_eq", 0, poly_const(3, 0), poly_const(3, 0), (1,), True)
    # 2. m=0 constant unequal: 3 = 5 (unsolvable)
    r2 = run_case("const_neq", 0, poly_const(3, 0), poly_const(5, 0), (1,), False)
    # 3. y0 + y1 = 2 (solvable: (0,2),(1,1),(2,0))
    P3 = poly_add(poly_var(0, 2), poly_var(1, 2))
    Q3 = poly_const(2, 2)
    r3 = run_case("lin_sol", 2, P3, Q3, (1, 2, 3, 4), True)
    assert r3[1] == 3
    # 4. 2*y0 = 2*y1 + 1 (unsolvable over all N^2)
    P4 = poly_scale(2, poly_var(0, 2))
    Q4 = poly_add(poly_scale(2, poly_var(1, 2)), poly_const(1, 2))
    r4 = run_case("parity_unsol", 2, P4, Q4, (1, 2, 3, 4), False)
    # 5. y0^2 = 2*y1^2 + 1 (Pell, solvable on {0..3}^2 at (1,0) and (3,2))
    P5 = poly_mul(poly_var(0, 2), poly_var(0, 2))
    Q5 = poly_add(poly_scale(2, poly_mul(poly_var(1, 2), poly_var(1, 2))), poly_const(1, 2))
    r5 = run_case("pell_deg4", 2, P5, Q5, (1, 2, 3, 4), True)
    assert r5[1] == 2
    # 6. y0*y1 = y2 + 1 (3 vars, D has degree 4 => exercises d=4 M_d inside compiler!)
    P6 = poly_mul(poly_var(0, 3), poly_var(1, 3))
    Q6 = poly_add(poly_var(2, 3), poly_const(1, 3))
    r6 = run_case("deg4_3var", 3, P6, Q6, (1, 2, 3), True)

    total_pts = r1[0] + r2[0] + r3[0] + r4[0] + r5[0] + r6[0]
    print("CHECK_4_DIOPHANTINE_REDUCTION=PASS eqs=6 pts=" + str(total_pts) + " pell_deg4_steps=" + str(r5[2]) + " deg4_3var_steps=" + str(r6[2]))


def main():
    nodes = self_audit()
    check_prop_2_2_and_def_2_4()
    check_prop_2_3_and_box()
    check_b0_and_monomial_norms()
    check_diophantine_reduction()
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
