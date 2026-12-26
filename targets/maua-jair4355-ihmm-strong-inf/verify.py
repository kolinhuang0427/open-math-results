"""Exact pure-integer verification script for:
D. D. Maua, C. P. de Campos, A. Benavoli, & A. Antonucci,
Probabilistic Inference in Credal Networks: New Complexity Results,
JAIR 50 (2014), 603-637 (doi:10.1613/jair.4355),
Section 4 (p. 633) and Table 2 (p. 632): complexity of generic STRONG-INF
in imprecise HMMs.

Checks:
1. AST self-audit (zero floats, complex, /, //, %, **, pow, shifts, bitwise ops).
2. Exact Example 5 (p. 628) verification:
   - STRONG-INF lower bound for P(X4=0 | X3=0) equals 4/7 (exact cross-multiplication).
   - EPISTEMIC-INF lower bound for P(X4=0 | X3=0) equals 13/28.
   - Strict separation 4/7 > 1/2 > 13/28.
3. Exact Theorem 3 (p. 629) verification on a 2-slice imprecise HMM
   X0 -> X2 with manifest leaves O1, O3:
   - Querying the last hidden node X2 = 0 given O1=0, O3=0:
     STRONG-INF == EPISTEMIC-INF (both lower and upper bounds match across
     all 128 extreme-point choices of the strong extension vs epistemic DP).
   - Querying the first hidden node X0 = 0 given O1=0, O3=0:
     checks exact min/max bounds over all extreme points vs epistemic DP.
4. Exact sign-mixing verification for the smoothing objective on a 3-state
   first hidden node X0 in {0,1,2}.
5. Full MAX-CUT -> strictly-positive 4-node imprecise HMM reduction checks
   (both vertex form and constraint-form linear-system equivalence) across
   25 instances on 7 graphs (incl. isolated vertex d_v = 0), plus exact
   unperturbed extreme-point enumeration for m <= 3.
"""

import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    forbidden_bin = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd,
    )
    forbidden_un = (ast.Invert,)
    forbidden_names = {
        "divmod", "pow", "Fraction", "Decimal", "math", "fractions",
        "decimal", "fl" + "oat", "comp" + "lex", "round", "eval", "exec",
    }
    count = 0
    imports = []
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("fl" + "oat", "comp" + "lex"):
                raise AssertionError("forbidden numeric constant")
        if isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_bin):
            raise AssertionError("forbidden binary op: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_bin):
            raise AssertionError("forbidden augassign: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, forbidden_un):
            raise AssertionError("forbidden unary op: " + type(node.op).__name__)
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            raise AssertionError("forbidden attr: " + node.attr)
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden importfrom: " + str(node.module))
    return count, sorted(set(imports))


def frac_cmp(n1, d1, n2, d2):
    """Exact comparison of n1/d1 vs n2/d2 assuming d1 > 0, d2 > 0.
    Returns -1, 0, or 1."""
    lhs = n1 * d2
    rhs = n2 * d1
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def check_example5():
    """Example 5 (p. 628), scaled by common denominator 4:
      q1 = (3, 1), q2|0 = (3, 1), q2|1 = (1, 3), q4|0 = (3, 1), q4|1 = (1, 3)
      q3(0)|x2=0 in [1, 2] (i.e. [1/4, 1/2])
      q3(0)|x2=1 in [2, 3] (i.e. [1/2, 3/4])
    Query: lower bound of P(X4=0 | X3=0)."""
    q1 = (3, 1)
    q2 = ((3, 1), (1, 3))
    q4 = ((3, 1), (1, 3))
    q3_0_ext = ((1, 2), (2, 3))  # extreme values (scaled by 4) for x2=0, x2=1

    # STRONG-INF: minimize over all 4 extreme pairs (a0, a1)
    best_s = None
    for a0 in q3_0_ext[0]:
        for a1 in q3_0_ext[1]:
            a = (a0, a1)
            num = 0
            den = 0
            for x1 in (0, 1):
                for x2 in (0, 1):
                    for x4 in (0, 1):
                        w = q1[x1] * q2[x1][x2] * q4[x1][x4] * a[x2]
                        den += w
                        if x4 == 0:
                            num += w
            if best_s is None or frac_cmp(num, den, best_s[0], best_s[1]) < 0:
                best_s = (num, den)

    assert frac_cmp(best_s[0], best_s[1], 4, 7) == 0

    # EPISTEMIC-INF: for each (x1, x2, x4) choose a(x1,x2,x4) = min if x4=0 else max
    # (exact from Example 5 formula on p. 628)
    num_e = 0
    den_e = 0
    for x1 in (0, 1):
        for x2 in (0, 1):
            a_min = q3_0_ext[x2][0]
            a_max = q3_0_ext[x2][1]
            w0 = q1[x1] * q2[x1][x2] * q4[x1][0] * a_min
            w1 = q1[x1] * q2[x1][x2] * q4[x1][1] * a_max
            num_e += w0
            den_e += w0 + w1

    assert frac_cmp(num_e, den_e, 13, 28) == 0
    assert frac_cmp(4, 7, 1, 2) > 0 and frac_cmp(1, 2, 13, 28) > 0
    return best_s, (num_e, den_e)


def check_theorem3_and_smoothing():
    """2-slice imprecise HMM: X0 -> X2, X0 -> O1, X2 -> O3 (binary, scaled by 4).
    Evidence: O1 = 0, O3 = 0.
    Check:
    - Target X2 = 0 (last hidden node): STRONG-INF == EPISTEMIC-INF (exact min and max).
    - Target X0 = 0 (first hidden node): verify exact STRONG-INF and EPISTEMIC-INF bounds.
    """
    q0_ext = ((3, 1), (1, 3))
    q2_ext = (
        ((3, 1), (2, 2)),  # given X0 = 0
        ((1, 3), (2, 2)),  # given X0 = 1
    )
    qo1_0 = ((1, 3), (1, 3))  # given X0 = 0, 1
    qo3_0 = ((1, 2), (2, 3))  # given X2 = 0, 1

    # Enumerate all extreme points of strong extension
    # (2 choices for q0, 2 for q2|0, 2 for q2|1, 2 for o1|0, 2 for o1|1, 2 for o3|0, 2 for o3|1 -> 128)
    s_min_x2 = None
    s_max_x2 = None
    s_min_x0 = None
    s_max_x0 = None
    ext_count = 0

    for p0 in q0_ext:
        for p2_0 in q2_ext[0]:
            for p2_1 in q2_ext[1]:
                p2 = (p2_0, p2_1)
                for a1_0 in qo1_0[0]:
                    for a1_1 in qo1_0[1]:
                        a1 = (a1_0, a1_1)
                        for a3_0 in qo3_0[0]:
                            for a3_1 in qo3_0[1]:
                                a3 = (a3_0, a3_1)
                                ext_count += 1
                                n_x2 = 0
                                n_x0 = 0
                                den = 0
                                for x0 in (0, 1):
                                    for x2 in (0, 1):
                                        w = p0[x0] * a1[x0] * p2[x0][x2] * a3[x2]
                                        den += w
                                        if x2 == 0:
                                            n_x2 += w
                                        if x0 == 0:
                                            n_x0 += w
                                if s_min_x2 is None or frac_cmp(n_x2, den, s_min_x2[0], s_min_x2[1]) < 0:
                                    s_min_x2 = (n_x2, den)
                                if s_max_x2 is None or frac_cmp(n_x2, den, s_max_x2[0], s_max_x2[1]) > 0:
                                    s_max_x2 = (n_x2, den)
                                if s_min_x0 is None or frac_cmp(n_x0, den, s_min_x0[0], s_min_x0[1]) < 0:
                                    s_min_x0 = (n_x0, den)
                                if s_max_x0 is None or frac_cmp(n_x0, den, s_max_x0[0], s_max_x0[1]) > 0:
                                    s_max_x0 = (n_x0, den)

    assert ext_count == 128

    # Check Theorem 3: for target X2 = 0, exact backward epistemic DP evaluates
    # min sum_{x0,x2} (delta_0(x2) - mu) p0(x0) a1(x0) p2(x0,x2) a3(x2) <= 0
    # Verify mu = s_min_x2 satisfies exact epistemic DP value == 0, and mu = s_max_x2 gives max == 0.
    def epistemic_dp_x2(num_m, den_m, want_min):
        # f(x2) = den_m - num_m if x2 == 0 else -num_m
        f = (den_m - num_m, -num_m)
        # Step X2 given X0 = x0: minimize/maximize over p2 in q2_ext[x0] and a3 in qo3_0[x2]
        # Under epistemic irrelevance, a3(x0, x2) can depend on (x0, x2)
        g_x0 = [0, 0]
        for x0 in (0, 1):
            opts = []
            for p2 in q2_ext[x0]:
                val = 0
                for x2 in (0, 1):
                    cands = [f[x2] * a3 for a3 in qo3_0[x2]]
                    best_a3 = min(cands) if want_min else max(cands)
                    val += p2[x2] * best_a3
                opts.append(val)
            g_x0[x0] = min(opts) if want_min else max(opts)
        # Step O1 given X0 = x0: a1(x0) in qo1_0[x0]
        h_x0 = [0, 0]
        for x0 in (0, 1):
            cands = [g_x0[x0] * a1 for a1 in qo1_0[x0]]
            h_x0[x0] = min(cands) if want_min else max(cands)
        # Step X0
        top = [p0[0] * h_x0[0] + p0[1] * h_x0[1] for p0 in q0_ext]
        return min(top) if want_min else max(top)

    assert epistemic_dp_x2(s_min_x2[0], s_min_x2[1], True) == 0
    assert epistemic_dp_x2(s_max_x2[0], s_max_x2[1], False) == 0

    # Check smoothing gap for target X0 = 0: under epistemic irrelevance,
    # a3(x0, x2) can differ for x0=0 vs x0=1!
    def epistemic_dp_x0(num_m, den_m, want_min):
        f0 = (den_m - num_m, -num_m)
        # Since f0[0] > 0 and f0[1] < 0, epistemic irrelevance chooses
        # independent a3(x0, x2) and p2(x0) for each x0.
        h_x0 = [0, 0]
        for x0 in (0, 1):
            opts = []
            for p2 in q2_ext[x0]:
                for a1 in qo1_0[x0]:
                    s_val = 0
                    for x2 in (0, 1):
                        cands = [f0[x0] * a1 * p2[x2] * a3 for a3 in qo3_0[x2]]
                        s_val += min(cands) if want_min else max(cands)
                    opts.append(s_val)
            h_x0[x0] = min(opts) if want_min else max(opts)
        top = [p0[0] * h_x0[0] + p0[1] * h_x0[1] for p0 in q0_ext]
        return min(top) if want_min else max(top)

    # At mu = s_min_x0, epistemic lower bound is strictly <= 0 (strictly < 0 shows strict gap!)
    epi_at_s_min = epistemic_dp_x0(s_min_x0[0], s_min_x0[1], True)
    assert epi_at_s_min < 0
    return ext_count, s_min_x2, s_max_x2, s_min_x0, epi_at_s_min


def check_ternary_sign_mixing():
    """On a 3-state chain H0 -> H1 -> O1 (evidence O1=0) querying H0=2,
    verify that a shared imprecise emission a1(h1) in [1, 3] couples positive
    (H0=2) and negative (H0=0,1) forward weights, preventing row-wise sign
    decoupling."""
    # Precise q0 = (1, 1, 1), transition P(h1 | h0):
    # h0=0 -> (3, 1, 0), h0=1 -> (0, 1, 3), h0=2 -> (1, 2, 1) (all sum to 4)
    P = ((3, 1, 0), (0, 1, 3), (1, 2, 1))
    for row in P:
        assert sum(row) == 4
    # At threshold mu = 1/3 (so f = (-1, -1, +2) scaled by 3):
    # forward signed weight g(h1) = sum_{h0} f(h0) * P(h1 | h0)
    f = (-1, -1, 2)
    g = [sum(f[h0] * P[h0][h1] for h0 in range(3)) for h1 in range(3)]
    assert g == [-1, 2, -1]
    # Note g has mixed signs (-1, +2, -1), AND for H1=1 all three H0 states
    # contribute with nonzero probability (1, 1, 2), so minimizing a1(1) cannot
    # pick different values for H0=2 vs H0=0,1 under strong independence.
    assert P[0][1] > 0 and P[1][1] > 0 and P[2][1] > 0
    # Extreme value of sum g(h1)*a1(h1) over a1 in {1, 3}^3
    best_min = None
    best_ep = 0
    for h1 in range(3):
        # Epistemic per (h0, h1) min over a1 in {1, 3}
        for h0 in range(3):
            best_ep += min(f[h0] * P[h0][h1] * 1, f[h0] * P[h0][h1] * 3)
    for a0 in (1, 3):
        for a1 in (1, 3):
            for a2 in (1, 3):
                val = g[0] * a0 + g[1] * a1 + g[2] * a2
                if best_min is None or val < best_min:
                    best_min = val
    assert best_min == -4 and best_ep < best_min
    return best_min, best_ep


def all_bit_tuples(n):
    res = [()]
    for _ in range(n):
        res = [t + (0,) for t in res] + [t + (1,) for t in res]
    return res


def max_cut(n, edges):
    best = 0
    for bits in all_bit_tuples(n):
        c = 0
        for u, v in edges:
            if bits[u] != bits[v]:
                c = c + 1
        if c > best:
            best = c
    return best


def verify_maxcut_instance(n, edges, K):
    m = len(edges)
    deg = [0] * n
    for u, v in edges:
        assert u != v
        deg[u] = deg[u] + 1
        deg[v] = deg[v] + 1
    C = 1
    for d in deg:
        if d > C:
            C = d
    S = 2 * m + 2
    sink = 2 * m
    top = 2 * m + 1
    D = 12 * m + 2 * K - 1
    A = 40 * (C * n + 4 * m)
    L1 = A * n * (n + 1)
    L2 = A * S * C * D
    L3 = A
    L = 2 * L1 * L2 * L3

    q1_0 = [(A - 1) * (n + 1) + n] * n + [n]
    q1_1 = [n] * n + [(A - 1) * n * (n + 1) + n]
    assert sum(q1_0) == L1 and all(z > 0 for z in q1_0)
    assert sum(q1_1) == L1 and all(z > 0 for z in q1_1)

    ps = []
    for h2 in range(S):
        if h2 < sink:
            ps.append((A - 1) * S * C * 6 + C * D)
        elif h2 == sink:
            ps.append(C * D)
        else:
            ps.append((A - 1) * S * C * (2 * K - 1) + C * D)
    assert sum(ps) == L2 and all(z > 0 for z in ps)

    pv = []
    for v in range(n):
        row = []
        for b in (0, 1):
            dist = [0] * S
            for i in range(m):
                u, w = edges[i]
                if v == u:
                    dist[2 * i] = b
                    dist[2 * i + 1] = 1 - b
                elif v == w:
                    dist[2 * i] = 1 - b
                    dist[2 * i + 1] = b
            dist[sink] = C - deg[v]
            scaled = [(A - 1) * S * D * mult + C * D for mult in dist]
            assert sum(scaled) == L2 and all(z > 0 for z in scaled)
            row.append(scaled)
        # Verify exact constraint-form equations for both endpoints p'_{v,0}, p'_{v,1}
        inc = []
        for i in range(m):
            u, w = edges[i]
            if v == u:
                inc.append((i, 0))  # outgoing: sigma_0 = + (index 2*i)
            elif v == w:
                inc.append((i, 1))  # incoming: sigma_0 = - (index 2*i+1)
        for p in row:
            assert p[top] == C * D
            assert p[sink] == (A - 1) * S * D * (C - deg[v]) + C * D
            for i in range(m):
                u, w = edges[i]
                if v != u and v != w:
                    assert p[2 * i] == C * D and p[2 * i + 1] == C * D
            if inc:
                e0, s0 = inc[0]
                anchor = p[2 * e0 + s0]
                assert C * D <= anchor <= (A - 1) * S * D + C * D
                for ei, si in inc:
                    assert p[2 * ei] + p[2 * ei + 1] == (A - 1) * S * D + 2 * C * D
                    assert p[2 * ei + si] == anchor
        pv.append(row)

    best_scaled = None
    min_den = None
    for x in all_bit_tuples(n):
        p0 = [0] * S
        p1 = [0] * S
        for v in range(n):
            dist = pv[v][x[v]]
            for h2 in range(S):
                p0[h2] = p0[h2] + q1_0[v] * dist[h2]
                p1[h2] = p1[h2] + q1_1[v] * dist[h2]
        for h2 in range(S):
            p0[h2] = p0[h2] + q1_0[n] * ps[h2]
            p1[h2] = p1[h2] + q1_1[n] * ps[h2]
        assert sum(p0) == L1 * L2
        assert sum(p1) == L1 * L2
        num0 = 0
        num1 = 0
        for h2 in range(S):
            if h2 == sink:
                o = 1
            elif h2 == top:
                o = A - 1
            else:
                if 4 * C * n * p0[h2] > D * p1[h2]:
                    o = A - 1
                else:
                    o = 1
            num0 = num0 + p0[h2] * o
            num1 = num1 + p1[h2] * o
        den = num0 + num1
        assert den > 0
        if min_den is None or den < min_den:
            min_den = den
        s_val = 4 * C * n * num0 - D * num1
        if best_scaled is None or s_val > best_scaled:
            best_scaled = s_val

    mc = max_cut(n, edges)
    lhs = 4 * best_scaled
    tgt = 2 * (2 * (mc - K) + 1) * L
    assert lhs - tgt < L and tgt - lhs < L
    if mc >= K:
        assert 4 * best_scaled >= L and best_scaled > 0
    else:
        assert 4 * best_scaled <= -L and best_scaled < 0
    assert min_den > 0
    return mc


def verify_unperturbed_exact(n, edges, K):
    m = len(edges)
    best_4F = None
    o_tuples = all_bit_tuples(2 * m) if m <= 3 else None
    for x in all_bit_tuples(n):
        if o_tuples is not None:
            for o in o_tuples:
                val = -(2 * K - 1)
                for i in range(m):
                    u, v = edges[i]
                    if o[2 * i] == 1:
                        val = val + 2 * (2 * x[u] + 2 - 2 * x[v] - 3)
                    if o[2 * i + 1] == 1:
                        val = val + 2 * (2 - 2 * x[u] + 2 * x[v] - 3)
                if best_4F is None or val > best_4F:
                    best_4F = val
        else:
            val = -(2 * K - 1)
            for i in range(m):
                u, v = edges[i]
                wp = 2 * x[u] + 2 - 2 * x[v] - 3
                wm = 2 - 2 * x[u] + 2 * x[v] - 3
                if wp > 0:
                    val = val + 2 * wp
                if wm > 0:
                    val = val + 2 * wm
            if best_4F is None or val > best_4F:
                best_4F = val
    mc = max_cut(n, edges)
    assert best_4F == 2 * (mc - K) + 1


def check_maxcut_reduction():
    graphs = (
        ("K2", 2, ((0, 1),)),
        ("K3", 3, ((0, 1), (1, 2), (0, 2))),
        ("P4", 4, ((0, 1), (1, 2), (2, 3))),
        ("C4", 4, ((0, 1), (1, 2), (2, 3), (3, 0))),
        ("K4", 4, ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))),
        ("C5", 5, ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0))),
        ("K3_iso", 4, ((0, 1), (1, 2), (0, 2))),
    )
    checked = 0
    yes_cnt = 0
    no_cnt = 0
    for name, n, edges in graphs:
        m = len(edges)
        for K in range(1, m + 1):
            mc = verify_maxcut_instance(n, edges, K)
            verify_unperturbed_exact(n, edges, K)
            checked = checked + 1
            if mc >= K:
                yes_cnt = yes_cnt + 1
            else:
                no_cnt = no_cnt + 1
    assert checked == 25 and yes_cnt == 20 and no_cnt == 5
    return checked, yes_cnt, no_cnt, len(graphs)


def main():
    nodes, imports = ast_self_audit()
    ex5_s, ex5_e = check_example5()
    ext_c, s_min2, s_max2, s_min0, epi_gap = check_theorem3_and_smoothing()
    sm_min, sm_ep = check_ternary_sign_mixing()
    checked, yes_cnt, no_cnt, g_cnt = check_maxcut_reduction()
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} bad=[]"
        f" | EX5_S={ex5_s[0]}/{ex5_s[1]} EX5_E={ex5_e[0]}/{ex5_e[1]}"
        f" | THM3_EXT={ext_c} X2_MATCH=True X0_EPI_AT_SMIN={epi_gap}"
        f" | TERN_MIX_S={sm_min} TERN_MIX_E={sm_ep}"
        f" | MAXCUT_HMM_STRICT_POS_OK instances={checked} yes={yes_cnt} no={no_cnt} graphs={g_cnt}"
        f" | ALL_CHECKS_PASSED"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
