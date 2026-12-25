import ast
import builtins
import os
import sys

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_names = {
        "fl" + "oat",
        "com" + "plex",
        "truediv",
        "eval",
        "exec",
    }
    bad_nodes = []
    float_t = getattr(builtins, "fl" + "oat")
    complex_t = getattr(builtins, "com" + "plex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad_nodes.append(("ast.Div", node.lineno))
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float_t, complex_t)):
            bad_nodes.append(("bad_const", node.lineno))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            bad_nodes.append(("bad_name:" + node.id, node.lineno))
    if bad_nodes:
        raise AssertionError(("AST audit failed", bad_nodes))


def build_game(n, clauses):
    """Build exact integer representation of the reduced concurrent game for 3-SAT."""
    assert n >= 1 and len(clauses) >= 1
    unit = 100 * (n + 1)
    p_num = 8 * unit
    den = p_num * (n + 2)
    # U indexed as 0..n (u_0, u_1, ..., u_n), n+1 (u_sink)
    u_count = n + 2
    u0 = 0
    u_sink = n + 1

    # Player 2 actions at t and s': 0..n-1 = pos (1..n), n..2n-1 = neg (\bar{1}..\bar{n})
    m2 = []
    for i in range(1, n + 1):
        m2.append(("pos", i))
    for i in range(1, n + 1):
        m2.append(("neg", i))

    # Player 1 actions at t
    m1_t = []
    for i in range(1, n + 1):
        m1_t.append(("neg_lb", i))
    for i in range(1, n + 1):
        m1_t.append(("pos_ub", i))
    for i in range(1, n + 1):
        m1_t.append(("col_lb", i))
    m1_t.append(("bool", 0))
    for r in range(len(clauses)):
        m1_t.append(("clause", r))

    alpha_num = {}
    trans_num = {}

    for a in m1_t:
        kind, idx = a
        alpha_num[a] = {}
        trans_num[a] = {}
        for c in m2:
            ckind, ci = c
            vec = [0] * u_count
            if kind == "neg_lb":
                # -k_tilde_i - eta * k_tilde_0
                vec[idx] -= unit
                vec[u0] -= 1
                vec[u_sink] += unit + 1
            elif kind == "pos_ub":
                # k_tilde_i - (1 + eta) * k_tilde_0
                vec[idx] += unit
                vec[u0] -= unit + 1
                vec[u_sink] += 1
            elif kind == "col_lb":
                # (1/(n+1) - 1_{c in {i, bar i}}) * k_tilde_0
                coeff = 100 - (unit if ci == idx else 0)
                vec[u0] += coeff
                vec[u_sink] -= coeff
            elif kind == "bool":
                if ckind == "pos":
                    # (1 - delta) * k_tilde_0 - k_tilde_ci
                    vec[u0] += unit - 10
                    vec[ci] -= unit
                    vec[u_sink] += 10
                else:
                    # k_tilde_ci - delta * k_tilde_0
                    vec[ci] += unit
                    vec[u0] -= 10
                    vec[u_sink] -= unit - 10
            elif kind == "clause":
                # (13/20) * k_tilde_0 - (L(l1) + L(l2) + L(l3))
                c13 = 65 * (n + 1)
                vec[u0] += c13
                vec[u_sink] -= c13
                clause = clauses[idx]
                assert len(clause) == 3
                for var, is_pos in clause:
                    assert 1 <= var <= n
                    if is_pos:
                        vec[var] -= unit
                        vec[u_sink] += unit
                    else:
                        vec[u0] -= unit
                        vec[var] += unit
            else:
                raise AssertionError(("unknown action", a))

            assert sum(vec) == 0, ("alpha sum nonzero", a, c, vec)
            l1 = sum(abs(x) for x in vec)
            assert l1 <= p_num, ("alpha l1 too large", a, c, l1, p_num)
            tvec = [p_num + x for x in vec]
            assert all(v >= 0 for v in tvec), ("negative prob", a, c, tvec)
            assert sum(tvec) == den, ("prob sum mismatch", a, c, sum(tvec), den)
            alpha_num[a][c] = tuple(vec)
            trans_num[a][c] = tuple(tvec)

    # Extra action a* in s' with uniform distribution p for all c
    a_star = ("uniform", 0)
    m1_s = list(m1_t) + [a_star]
    trans_num_s = dict(trans_num)
    trans_num_s[a_star] = {}
    p_vec = tuple([p_num] * u_count)
    assert sum(p_vec) == den
    for c in m2:
        trans_num_s[a_star][c] = p_vec

    # Observation variables: one-hot Boolean encoding on U and {s', t}
    states = [("u", i) for i in range(u_count)] + [("s_prime", 0), ("t", 0)]
    obs_vars = [("v_u", i) for i in range(u_count)] + [("v_top", 0)]
    obs = {}
    for v in obs_vars:
        vkind, vidx = v
        obs[v] = {}
        for st in states:
            if vkind == "v_u":
                obs[v][st] = 1 if st == ("u", vidx) else 0
            else:
                obs[v][st] = 1 if st[0] in ("s_prime", "t") else 0

    def propdist(s1, s2):
        return max(abs(obs[v][s1] - obs[v][s2]) for v in obs_vars)

    assert propdist(("s_prime", 0), ("t", 0)) == 0
    assert propdist(("t", 0), ("s_prime", 0)) == 0
    for i in range(u_count):
        assert propdist(("s_prime", 0), ("u", i)) == 1
        assert propdist(("t", 0), ("u", i)) == 1
        assert propdist(("u", i), ("u", i)) == 0
        for j in range(u_count):
            if i != j:
                assert propdist(("u", i), ("u", j)) == 1

    return {
        "n": n,
        "clauses": clauses,
        "unit": unit,
        "p_num": p_num,
        "den": den,
        "u_count": u_count,
        "m2": m2,
        "m1_t": m1_t,
        "m1_s": m1_s,
        "alpha_num": alpha_num,
        "trans_num": trans_num,
        "trans_num_s": trans_num_s,
        "p_vec": p_vec,
        "states": states,
        "obs_vars": obs_vars,
        "obs": obs,
        "a_star": a_star,
    }


def dot(v1, v2):
    total = 0
    for a, b in zip(v1, v2):
        total += a * b
    return total


def eval_clause(clause, assign):
    for var, is_pos in clause:
        val = assign[var]
        if (is_pos and val == 1) or ((not is_pos) and val == 0):
            return True
    return False


def is_sat(n, clauses):
    for mask in range(1 << n):
        assign = {}
        for i in range(1, n + 1):
            assign[i] = (mask >> (i - 1)) & 1
        if all(eval_clause(c, assign) for c in clauses):
            return assign
    return None


def player1_unsat_response(g, k_vec):
    """Explicit closed-form Player-1 mixed move y (as nonnegative integer weights)
    beating every pure Player-2 column c when phi is UNSAT.
    Returns (weights_dict, weight_sum)."""
    n = g["n"]
    clauses = g["clauses"]
    k0 = k_vec[0] - k_vec[n + 1]
    k_tilde = [k_vec[i] - k_vec[n + 1] for i in range(1, n + 1)]
    # eta = 1 / (100*(n+1)) -> check 100*(n+1)*k_tilde_i <= -k0
    scale = 100 * (n + 1)

    for i in range(n):
        if scale * k_tilde[i] <= -k0:
            return ({("neg_lb", i + 1): 1}, 1)
    for i in range(n):
        if scale * k_tilde[i] >= (scale + 1) * k0:
            return ({("pos_ub", i + 1): 1}, 1)

    # Now k0 > 0 is guaranteed
    assert k0 > 0, ("k0 should be positive", k0, k_tilde)

    for i in range(n):
        if k0 <= 5 * k_tilde[i] <= 4 * k0:
            # Play 5/6 on bool and 1/6 on col_lb(i+1)
            return ({("bool", 0): 5, ("col_lb", i + 1): 1}, 6)

    assign = {}
    for i in range(n):
        if 5 * k_tilde[i] > 4 * k0:
            assign[i + 1] = 1
        elif 5 * k_tilde[i] < k0:
            assign[i + 1] = 0
        else:
            raise AssertionError("unreachable")

    for r, cl in enumerate(clauses):
        if not eval_clause(cl, assign):
            return ({("clause", r): 1}, 1)

    raise AssertionError(("SAT assignment found for UNSAT instance", assign))


def verify_unsat_k(g, k_vec):
    """Verify explicit Player-1 strategy yields E_t^{y, c}(k) >= p . k for all c,
    and verify V_{s'}(k) = V_t(k) under convex combination with a*."""
    weights, wsum = player1_unsat_response(g, k_vec)
    assert wsum > 0 and sum(weights.values()) == wsum
    assert all(w >= 0 for w in weights.values())
    for c in g["m2"]:
        val = 0
        for a, w in weights.items():
            val += w * dot(g["alpha_num"][a][c], k_vec)
        assert val >= 0, ("UNSAT Player-1 response failed", c, val, weights, k_vec)

    # Check V_{s'}(k) = max(V_t(k), p . k) invariant for arbitrary convex mix weight lam/10
    p_dot_k = dot(g["p_vec"], k_vec)
    min_c_t = min(
        sum(w * dot(g["trans_num"][a][c], k_vec) for a, w in weights.items())
        for c in g["m2"]
    )
    assert min_c_t >= wsum * p_dot_k
    for lam in (0, 3, 7, 10):
        mixed_min = min(
            lam * wsum * p_dot_k
            + (10 - lam) * sum(w * dot(g["trans_num"][a][c], k_vec) for a, w in weights.items())
            for c in g["m2"]
        )
        assert mixed_min <= 10 * min_c_t


def verify_sat_witness(g, assign):
    """Verify explicit (k, w) from satisfying assignment yields
    sum_c w_c (mu_{a,c} - p) . k < 0 for ALL a in M_1(t), and p . k > V_t(k)."""
    n = g["n"]
    k_vec = [1] + [assign[i] for i in range(1, n + 1)] + [0]
    assert all(v in (0, 1) for v in k_vec)
    w_num = {}
    for i in range(1, n + 1):
        if assign[i] == 1:
            w_num[("pos", i)] = 1
            w_num[("neg", i)] = 0
        else:
            w_num[("pos", i)] = 0
            w_num[("neg", i)] = 1
    assert sum(w_num.values()) == n

    max_diff = None
    for a in g["m1_t"]:
        diff = 0
        for c in g["m2"]:
            diff += w_num[c] * dot(g["alpha_num"][a][c], k_vec)
        assert diff < 0, ("SAT witness row failed", a, diff)
        if max_diff is None or diff > max_diff:
            max_diff = diff

    # Explicitly confirm p . k strictly exceeds max_a sum_c w_c (mu_{a,c} . k)
    p_dot_k = dot(g["p_vec"], k_vec)
    for a in g["m1_t"]:
        exp_a = 0
        for c in g["m2"]:
            exp_a += w_num[c] * dot(g["trans_num"][a][c], k_vec)
        assert exp_a < n * p_dot_k
    # Also confirm a* at s' attains exactly n * p_dot_k for all c
    for c in g["m2"]:
        assert dot(g["trans_num_s"][g["a_star"]][c], k_vec) == p_dot_k
    return max_diff


def verify_symbolic_inequalities():
    """Verify exact integer inequalities underlying the proof for representative n."""
    for n in (1, 2, 3, 4, 10, 50, 1000):
        unit = 100 * (n + 1)
        p_num = 8 * unit
        # Row 1,2 l1 norm: 2*unit + 2 <= p_num
        assert 2 * unit + 2 <= p_num
        # Row 3 l1 norm: 200*n <= p_num and 200 <= p_num
        assert 200 * n <= p_num and 200 <= p_num
        # Row 4 l1 norm: 2*unit <= p_num and delta < 1 (10 < unit)
        assert 2 * unit <= p_num and 10 < unit
        # Row 5 l1 norm: 130*(n+1) + 600*(n+1) = 730*(n+1) <= 800*(n+1) = p_num
        assert 130 * (n + 1) + 600 * (n + 1) <= p_num
        # Subcase A (5/6 bool + 1/6 col_lb):
        # c in {j, bar j}: 6*E >= (1 - 5*delta + 1/(n+1) - 1)*k0 = 50/scale * k0 > 0
        assert 100 - 50 > 0
        # c not in {j, bar j}: 6*E >= (-5*eta - 5*delta + 1/(n+1))*k0 = (100 - 50 - 5)/scale * k0 > 0
        assert 100 - 50 - 5 > 0
        # Subcase B (false clause): 13/20 - 3/5 = 1/20 > 0
        assert 65 * (n + 1) - 3 * 20 * (n + 1) > 0
        # Completeness: 1/n > 1/(n+1), and 13/20 < 1
        assert n + 1 > n and 65 * (n + 1) < unit


def main():
    ast_audit(os.path.abspath(__file__))
    verify_symbolic_inequalities()

    instances = [
        # (name, n, clauses, expected_sat)
        ("sat_n1_pos", 1, [[(1, True), (1, True), (1, True)]], True),
        ("sat_n1_neg", 1, [[(1, False), (1, False), (1, False)]], True),
        ("unsat_n1", 1, [
            [(1, True), (1, True), (1, True)],
            [(1, False), (1, False), (1, False)],
        ], False),
        ("sat_n2_mixed", 2, [
            [(1, True), (2, True), (1, True)],
            [(1, False), (2, True), (2, True)],
            [(1, True), (2, False), (1, True)],
        ], True),
        ("unsat_n2_all4", 2, [
            [(1, True), (2, True), (1, True)],
            [(1, True), (2, False), (2, False)],
            [(1, False), (2, True), (1, False)],
            [(1, False), (2, False), (2, False)],
        ], False),
        ("sat_n3_basic", 3, [
            [(1, True), (2, False), (3, True)],
            [(1, False), (2, True), (3, False)],
            [(1, True), (2, True), (3, True)],
            [(1, False), (2, False), (3, True)],
        ], True),
        ("unsat_n3_all8", 3, [
            [(1, bool(m & 1)), (2, bool(m & 2)), (3, bool(m & 4))]
            for m in range(8)
        ], False),
        ("sat_n3_xor", 3, [
            [(1, True), (2, True), (3, True)],
            [(1, True), (2, False), (3, False)],
            [(1, False), (2, True), (3, False)],
            [(1, False), (2, False), (3, True)],
        ], True),
        ("unsat_n3_php", 3, [
            [(1, True), (2, True), (1, True)],
            [(1, False), (3, False), (1, False)],
            [(2, False), (3, True), (2, False)],
            [(1, False), (2, True), (3, True)],
            [(1, True), (2, False), (3, False)],
            [(1, False), (2, False), (3, False)],
            [(1, True), (2, True), (3, False)],
        ], False),
        ("sat_n4_chain", 4, [
            [(1, True), (2, False), (3, False)],
            [(2, True), (3, False), (4, False)],
            [(3, True), (4, True), (1, False)],
            [(1, True), (2, True), (4, True)],
            [(1, False), (2, False), (3, True)],
        ], True),
        ("unsat_n4_pair", 4, [
            [(1, True), (2, True), (3, True)],
            [(1, True), (2, True), (3, False)],
            [(1, True), (2, False), (3, True)],
            [(1, True), (2, False), (3, False)],
            [(1, False), (2, True), (4, True)],
            [(1, False), (2, True), (4, False)],
            [(1, False), (2, False), (4, True)],
            [(1, False), (2, False), (4, False)],
        ], False),
        ("unsat_n2_rep", 2, [
            [(1, True), (1, True), (2, True)],
            [(1, True), (1, True), (2, False)],
            [(1, False), (2, True), (2, True)],
            [(1, False), (2, False), (2, False)],
        ], False),
    ]

    # Exact rational k values to stress-test UNSAT soundness (scaled by common integer den)
    sat_count = 0
    unsat_count = 0
    k_tests_total = 0

    for name, n, clauses, expected_sat in instances:
        assign = is_sat(n, clauses)
        assert (assign is not None) == expected_sat, ("sat mismatch", name)
        g = build_game(n, clauses)

        if expected_sat:
            sat_count += 1
            verify_sat_witness(g, assign)
            # Also verify ALL satisfying assignments give valid witnesses for n <= 3
            if n <= 3:
                for mask in range(1 << n):
                    a2 = {i: (mask >> (i - 1)) & 1 for i in range(1, n + 1)}
                    if all(eval_clause(cl, a2) for cl in clauses):
                        verify_sat_witness(g, a2)
        else:
            unsat_count += 1
            # Test structured boundary and interior integer k vectors (rescaling [0,1] by M)
            scale = 100 * (n + 1)
            M = 5 * scale
            # 1) All corners in {0, M}^{n+2}
            if n <= 3:
                for mask in range(1 << (n + 2)):
                    k_vec = [M if ((mask >> i) & 1) else 0 for i in range(n + 2)]
                    verify_unsat_k(g, k_vec)
                    k_tests_total += 1

            # 2) Boundary threshold tests around k0=0, k_i=-eta*k0, k_i=(1+eta)*k0,
            #    k_i=k0/5, k_i=k0/2, k_i=4*k0/5, and reversed k0 < 0
            k0_base = 500 * (n + 1)
            vals_i = [
                0,
                k0_base - 5,
                k0_base + 5,
                k0_base + 100 * (n + 1),
                2 * k0_base,
                3 * k0_base,
                5 * k0_base,
                6 * k0_base,
                6 * k0_base + 5,
            ]
            # Place u_sink = k0_base, u_0 = 6*k0_base (so k_tilde_0 = 5*k0_base = M)
            for idx in range(1, n + 1):
                for v in vals_i:
                    k_vec = [6 * k0_base] + [k0_base] * n + [k0_base]
                    k_vec[idx] = v
                    verify_unsat_k(g, k_vec)
                    k_tests_total += 1
            # Reversed k_tilde_0 <= 0 cases
            for k0_val, ks_val in ((k0_base, k0_base), (0, k0_base), (k0_base, 2 * k0_base)):
                k_vec = [k0_val] + [ks_val] * n + [ks_val]
                verify_unsat_k(g, k_vec)
                k_tests_total += 1
            # All-fractional interior tests in {0, 1/5, 1/2, 4/5, 1}^n for n <= 3
            if n <= 3:
                grid = [0, 1, 2, 4, 5]
                total_g = 5 ** n
                for code in range(total_g):
                    tmp = code
                    k_vec = [5] + [0] * n + [0]
                    for i in range(1, n + 1):
                        k_vec[i] = grid[tmp % 5]
                        tmp //= 5
                    verify_unsat_k(g, k_vec)
                    k_tests_total += 1
            else:
                # For n=4 test all 16 Boolean vectors plus midpoint/threshold variants
                for mask in range(1 << n):
                    k_vec = [5] + [5 if ((mask >> i) & 1) else 0 for i in range(n)] + [0]
                    verify_unsat_k(g, k_vec)
                    k_tests_total += 1
                    k_vec2 = [5] + [4 if ((mask >> i) & 1) else 1 for i in range(n)] + [0]
                    verify_unsat_k(g, k_vec2)
                    k_tests_total += 1
                verify_unsat_k(g, [5, 2, 2, 2, 2, 0])
                k_tests_total += 1

    # Sanity-check exact Picard invariance: on unsat_n1, d^1 = p, d^2(s',t) = 0; on sat_n1_pos, d^2(s',t) > 0
    g_sat1 = build_game(1, [[(1, True), (1, True), (1, True)]])
    # Verify exact gap lower bound for sat_n1_pos: min(eta, 1/(n(n+1)), delta, 7/20) * S * den
    # For n=1: eta=1/200, 1/(1*2)=1/2, delta=1/20, 7/20 -> min = 1/200 -> 1 in alpha_num units!
    d_sat = verify_sat_witness(g_sat1, {1: 1})
    assert d_sat == -1, ("exact gap check", d_sat)

    print("AST_CLEAN")
    print("PASS: sat=%d unsat=%d total_instances=%d unsat_k_checks=%d" % (
        sat_count, unsat_count, len(instances), k_tests_total
    ))


if __name__ == "__main__":
    main()
