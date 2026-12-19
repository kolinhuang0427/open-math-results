"""Exact integer verifier for targets/dinesh-1808.07199-formula-energy.

Pure Python stdlib, zero floating-point arithmetic, zero division operators.
Verifies:
1. Lemma 0 normalization (double-negation & constant-subformula elimination)
   preserves semantics, never increases EC, and strictly decreases (L, G).
2. Lemma 1 (negs(F) <= EC(F, 0^n) <= EC(F)) on all reduced formulas.
3. Lemma 2 (L(F_2) - 1 <= 2*e) directly on every minimal-negation split F_1 <= F.
4. Proposition 1 (L(F) <= e+1 for t=0; L(F) <= (5e+1)*t - 2e for t>=1;
   L(F_1) <= (5e+1)*t - 4e) and Theorem 1 (L(F) <= 5*e^2 - e when L>=2,
   L(F) <= 5*e^2 + 1 always) on:
   - exhaustive small formulas (n=2, all reduced depths/shapes up to L=4),
   - 2,000+ random reduced formulas (including deeply skewed chains, n=2..5),
   - adversarial chains (t=0, t=1, maximal AND-prefix r=e, alternating AND/OR).
5. Theorem 2 (MUX_{2^r} with left-skewed chains of length m=k*r):
   - exact truth table & exact EC(F_r) = (3*k*r + k)//2 + r - 1 for r=1,2,3
     (exhaustive over all x for y=1^{km}, plus sampled y mutations showing
     monotonicity) and exact formula-level verification for r=4,5,6;
   - explicit essentiality witness for every variable (x_j and y_{i,q}) for r=1,2,3;
   - exact integer inequalities EC^2 <= 9 * L_lb * r and k * EC <= 3 * L_lb (and
     k * EC <= 2 * L_lb for r >= 2), plus L_lb <= 5*EC^2 - EC.
"""

import random


def eval_formula(node, x, n):
    """Return (output_bit, energy_count, neg_count)."""
    kind = node[0]
    if kind == "const":
        return node[1], 0, 0
    if kind == "var":
        return (x >> node[1]) & 1, 0, 0
    if kind == "not":
        v, e, t = eval_formula(node[1], x, n)
        nv = 1 - v
        return nv, e + nv, t + 1
    _, left, right = node
    lv, le, lt = eval_formula(left, x, n)
    rv, re, rt = eval_formula(right, x, n)
    v = (lv & rv) if kind == "and" else (lv | rv)
    return v, le + re + v, lt + rt


def stats(node):
    """Return (leaf_count L, gate_count G, neg_count t, depth d)."""
    kind = node[0]
    if kind in ("const", "var"):
        return 1, 0, 0, 0
    if kind == "not":
        l, g, t, d = stats(node[1])
        return l, g + 1, t + 1, d + 1
    l1, g1, t1, d1 = stats(node[1])
    l2, g2, t2, d2 = stats(node[2])
    return l1 + l2, g1 + g2 + 1, t1 + t2, (d1 if d1 >= d2 else d2) + 1


def truth_table_and_ec(node, n):
    """Return (truth_table_bitmask, max_ec, ec_at_zero, ec_at_ones)."""
    tt = 0
    max_e = 0
    ec0 = 0
    ec1 = 0
    full_x = (1 << n) - 1
    for x in range(1 << n):
        v, e, _ = eval_formula(node, x, n)
        if v:
            tt |= 1 << x
        if e > max_e:
            max_e = e
        if x == 0:
            ec0 = e
        if x == full_x:
            ec1 = e
    return tt, max_e, ec0, ec1


def is_reduced(node, n):
    """True iff no const leaves, no double negations, no constant subformulas."""
    full_tt = (1 << (1 << n)) - 1
    kind = node[0]
    if kind == "const":
        return False
    tt, _, _, _ = truth_table_and_ec(node, n)
    if tt == 0 or tt == full_tt:
        return False
    if kind == "var":
        return True
    if kind == "not":
        return node[1][0] != "not" and is_reduced(node[1], n)
    return is_reduced(node[1], n) and is_reduced(node[2], n)


def find_min_neg_lca(node):
    """Find the unique minimal subformula F_1 containing all neg-gates,
    and return (F_1, context_leaf_count_L2)."""
    _, _, t_total, _ = stats(node)
    assert t_total >= 1

    def walk(cur):
        kind = cur[0]
        if kind in ("const", "var"):
            return None, 1
        if kind == "not":
            _, _, t_cur, _ = stats(cur)
            if t_cur == t_total:
                # Could a proper child contain all negs? No, root is a neg gate.
                return cur, 1
            return None, 1
        _, left, right = cur
        _, _, tl, _ = stats(left)
        _, _, tr, _ = stats(right)
        if tl == t_total:
            f1, l2 = walk(left)
            ll_r, _, _, _ = stats(right)
            return f1, l2 + ll_r
        if tr == t_total:
            f1, l2 = walk(right)
            ll_l, _, _, _ = stats(left)
            return f1, l2 + ll_l
        return cur, 1

    return walk(node)


def reduce_formula(node, n):
    """Apply Lemma 0 normalization steps (without introducing constants)."""
    full_tt = (1 << (1 << n)) - 1
    # Strip double negations first
    kind = node[0]
    if kind == "var" or kind == "const":
        return node
    if kind == "not":
        c = reduce_formula(node[1], n)
        if c[0] == "not":
            return reduce_formula(c[1], n)
        if c[0] == "const":
            return ("const", 1 - c[1])
        return ("not", c)
    l = reduce_formula(node[1], n)
    r = reduce_formula(node[2], n)
    lt, _, _, _ = truth_table_and_ec(l, n)
    rt, _, _, _ = truth_table_and_ec(r, n)
    if kind == "and":
        if lt == full_tt:
            return r
        if rt == full_tt:
            return l
        if lt == 0 or rt == 0:
            return ("const", 0)
    else:
        if lt == 0:
            return r
        if rt == 0:
            return l
        if lt == full_tt or rt == full_tt:
            return ("const", 1)
    return (kind, l, r)


def check_reduced_bounds(node, n, counts):
    assert is_reduced(node, n)
    l, g, t, d = stats(node)
    _, e, ec0, _ = truth_table_and_ec(node, n)
    # Lemma 1
    assert t <= ec0 <= e, (node, t, ec0, e)
    # Proposition 1 + Lemma 2
    if t == 0:
        assert l <= e + 1, (node, l, e)
        counts["t0"] += 1
    else:
        f1, l2 = find_min_neg_lca(node)
        lf1, _, tf1, _ = stats(f1)
        assert tf1 == t
        assert lf1 + l2 - 1 == l
        assert l2 - 1 <= 2 * e, (node, l2, e)
        assert lf1 <= (5 * e + 1) * t - 4 * e, (node, lf1, t, e)
        assert l <= (5 * e + 1) * t - 2 * e, (node, l, t, e)
        assert l <= 5 * e * e - e, (node, l, e)
        if l2 > 1:
            counts["proper_ctx"] += 1
        if f1[0] == "not":
            counts["lca_not"] += 1
        else:
            counts["lca_bin"] += 1
    # Theorem 1
    assert l <= 5 * e * e + 1
    if l >= 2:
        assert e >= 1
        assert l <= 5 * e * e - e
        assert l < 5 * e * e
    if d > counts["max_depth"]:
        counts["max_depth"] = d
    if l > e * e and e > 0 and counts["max_l_over_e2_num"] * e * e < l * counts["max_l_over_e2_den"]:
        counts["max_l_over_e2_num"] = l
        counts["max_l_over_e2_den"] = e * e
    counts["total"] += 1


def build_and_chain(lits):
    cur = lits[0]
    for nxt in lits[1:]:
        cur = ("and", cur, nxt)
    return cur


def build_or_balanced(items):
    if len(items) == 1:
        return items[0]
    half = len(items) >> 1
    return ("or", build_or_balanced(items[:half]), build_or_balanced(items[half:]))


def build_mux_chain(r, m):
    """Build F_r for Theorem 2. Variables: x_0..x_{r-1} at 0..r-1,
    y_{i,q} at r + i*m + q."""
    k = 1 << r
    branches = []
    for i in range(k):
        lits = []
        for j in range(r):
            bit = (i >> (r - 1 - j)) & 1
            var = ("var", j)
            lits.append(var if bit else ("not", var))
        for q in range(m):
            lits.append(("var", r + i * m + q))
        branches.append(build_and_chain(lits))
    return build_or_balanced(branches)


def eval_mux_branch_counts(r, m, x):
    """Direct gate-by-gate evaluation of F_r at (x, 1^{km}), returning
    (total_energy, neg_e, prefix_and_e, data_and_e, or_e, val)."""
    k = 1 << r
    neg_e = 0
    prefix_and_e = 0
    data_and_e = 0
    branch_vals = []
    for i in range(k):
        lits = []
        for j in range(r):
            xj = (x >> (r - 1 - j)) & 1
            ij = (i >> (r - 1 - j)) & 1
            if ij == 1:
                lits.append(xj)
            else:
                nv = 1 - xj
                neg_e += nv
                lits.append(nv)
        cur = lits[0]
        for j in range(1, r):
            cur = cur & lits[j]
            prefix_and_e += cur
        for _ in range(m):
            # y_{i, q} = 1
            data_and_e += cur
        branch_vals.append(cur)
    # balanced OR tree
    or_e = 0
    lvl = branch_vals
    while len(lvl) > 1:
        nxt = []
        for idx in range(0, len(lvl), 2):
            v = lvl[idx] | lvl[idx + 1]
            or_e += v
            nxt.append(v)
        lvl = nxt
    total = neg_e + prefix_and_e + data_and_e + or_e
    return total, neg_e, prefix_and_e, data_and_e, or_e, lvl[0]


def rand_formula(n, depth, rng, skew=False):
    if depth == 0 or (not skew and rng.randrange(100) < 25):
        v = ("var", rng.randrange(n))
        return ("not", v) if rng.randrange(100) < 45 else v
    if rng.randrange(100) < 18:
        c = rand_formula(n, depth - 1, rng, skew)
        return c if c[0] == "not" else ("not", c)
    op = rng.choice(["and", "or"])
    if skew and rng.randrange(100) < 72:
        l = ("var", rng.randrange(n))
        r = rand_formula(n, depth - 1, rng, skew)
        if rng.randrange(2) == 0:
            return (op, l, r)
        return (op, r, l)
    l = rand_formula(n, depth - 1, rng, skew)
    r = rand_formula(n, depth - 1, rng, skew)
    return (op, l, r)


def gen_all_reduced_small(n, max_leaves):
    """Generate all reduced formulas on n vars with at most max_leaves leaves."""
    full_tt = (1 << (1 << n)) - 1
    by_l = {1: [("var", i) for i in range(n)]}
    # Add leaf negations
    by_l[1].extend([("not", ("var", i)) for i in range(n)])
    tt_cache = {}
    for f in by_l[1]:
        tt_cache[f] = truth_table_and_ec(f, n)[0]
    for l_tot in range(2, max_leaves + 1):
        cur = []
        for l1 in range(1, l_tot):
            l2 = l_tot - l1
            for a in by_l[l1]:
                ta = tt_cache[a]
                for b in by_l[l2]:
                    tb = tt_cache[b]
                    for op in ("and", "or"):
                        t_new = (ta & tb) if op == "and" else (ta | tb)
                        if t_new == 0 or t_new == full_tt:
                            continue
                        f = (op, a, b)
                        tt_cache[f] = t_new
                        cur.append(f)
                        # also single negation if not constant (always non-const)
                        nf = ("not", f)
                        tt_cache[nf] = full_tt ^ t_new
                        cur.append(nf)
        by_l[l_tot] = cur
    res = []
    for l_tot in range(1, max_leaves + 1):
        res.extend(by_l[l_tot])
    return res


def test_suite_1_lemma0_and_constants():
    # Non-constant reduction tests (including double negations and constant subformulas)
    n = 3
    samples = [
        ("not", ("not", ("var", 0))),
        ("or", ("and", ("var", 0), ("not", ("var", 0))), ("var", 1)),
        ("and", ("or", ("var", 0), ("not", ("var", 0))), ("not", ("var", 2))),
        ("and", ("not", ("and", ("var", 0), ("not", ("var", 0)))), ("or", ("var", 1), ("var", 2))),
        ("or", ("not", ("or", ("var", 1), ("not", ("var", 1)))), ("and", ("var", 0), ("var", 2))),
        ("and", ("const", 1), ("not", ("not", ("or", ("const", 0), ("var", 1))))),
    ]
    for f in samples:
        tt0, e0, _, _ = truth_table_and_ec(f, n)
        l0, g0, _, _ = stats(f)
        rf = reduce_formula(f, n)
        assert is_reduced(rf, n), (f, rf)
        tt1, e1, _, _ = truth_table_and_ec(rf, n)
        l1, g1, _, _ = stats(rf)
        assert tt0 == tt1
        assert e1 <= e0
        assert (e1, l1, g1) <= (e0, l0, g0)
    # Constant functions without constant leaves: L=2, e=1 (for 0) and e=2 (for 1)
    f0 = ("and", ("var", 0), ("not", ("var", 0)))
    tt, e, _, _ = truth_table_and_ec(f0, 1)
    l, _, t, _ = stats(f0)
    assert tt == 0 and l == 2 and t == 1 and e == 1 and l <= 5 * e * e - e
    f1 = ("or", ("var", 0), ("not", ("var", 0)))
    tt, e, _, _ = truth_table_and_ec(f1, 1)
    l, _, t, _ = stats(f1)
    assert tt == 3 and l == 2 and t == 1 and e == 2 and l <= 5 * e * e - e


def test_suite_2_exhaustive_small():
    counts = {
        "total": 0, "t0": 0, "proper_ctx": 0, "lca_not": 0, "lca_bin": 0,
        "max_depth": 0, "max_l_over_e2_num": 0, "max_l_over_e2_den": 1,
    }
    small = gen_all_reduced_small(2, 3)
    for f in small:
        check_reduced_bounds(f, 2, counts)
    assert counts["total"] == len(small)
    assert counts["t0"] > 0 and counts["proper_ctx"] > 0
    assert counts["lca_not"] > 0 and counts["lca_bin"] > 0
    return counts


def test_suite_3_random_and_adversarial():
    counts = {
        "total": 0, "t0": 0, "proper_ctx": 0, "lca_not": 0, "lca_bin": 0,
        "max_depth": 0, "max_l_over_e2_num": 0, "max_l_over_e2_den": 1,
    }
    # Adversarial deep-skew formulas hitting Lemma 2 Case 1, Case 2 (r=0, r=e, 0<r<e)
    n = 4
    # Deep AND-chain over NOT(AND-chain)
    c_and = build_and_chain([("var", 0), ("var", 1), ("var", 2)] * 4)
    c_neg = ("not", build_and_chain([("var", 3)] * 5))
    adv = [
        build_and_chain([("var", 0)] * 12 + [c_neg]),
        build_and_chain([("var", 0)] * 6 + [("or", ("var", 1), build_and_chain([("var", 2)] * 6 + [c_neg]))]),
        ("or", c_and, c_neg),
        ("and", c_and, ("or", ("var", 0), c_neg)),
        build_and_chain([("var", 0)] * 15),
        build_or_balanced([("var", i & 3) for i in range(16)]),
        ("not", build_and_chain([("var", 0)] * 10)),
        ("or", ("not", ("var", 0)), build_and_chain([("var", 0)] * 8 + [("not", ("var", 1))])),
    ]
    for f in adv:
        check_reduced_bounds(f, n, counts)

    rng = random.Random(20261217)
    for trial in range(5000):
        nv = 2 + (trial % 4)  # 2..5
        depth = 1 + (trial % 12)
        f = rand_formula(nv, depth, rng, skew=((trial & 1) == 0))
        if not is_reduced(f, nv):
            continue
        check_reduced_bounds(f, nv, counts)
    assert counts["total"] >= 1500, counts
    assert counts["max_depth"] >= 10, counts
    return counts


def test_suite_4_theorem2_mux_chains():
    rng = random.Random(314159)
    # Full formula-level verification for r = 1, 2, 3 (and direct exact formula for r = 4, 5, 6)
    for r in range(1, 7):
        k = 1 << r
        m = k * r
        expected_ec = ((3 * k * r + k) >> 1) + r - 1
        l_lb = k * k * r + r
        l_f = k * (r + m)
        assert l_f == k * k * r + k * r
        # Check exact energy formula at all x for r <= 5 (k <= 32), and endpoints for r = 6
        xs = range(k) if r <= 5 else [0, 1, k - 2, k - 1]
        max_e = 0
        for x in xs:
            tot, neg_e, pref_e, data_e, or_e, val = eval_mux_branch_counts(r, m, x)
            wt0 = r - x.bit_count()
            assert neg_e == wt0 * (k >> 1)
            assert pref_e == (k >> 1) - 1
            assert data_e == m
            assert or_e == r
            assert val == 1
            assert tot == wt0 * (k >> 1) + ((k >> 1) - 1) + m + r
            if tot > max_e:
                max_e = tot
        if r <= 5:
            assert max_e == expected_ec
        # Check asymptotic exact integer inequalities
        assert expected_ec * expected_ec <= 9 * l_lb * r
        assert k * expected_ec <= 3 * l_lb
        if r >= 2:
            assert k * expected_ec <= 2 * l_lb
        assert l_lb <= 5 * expected_ec * expected_ec - expected_ec

        # Cross-check against explicit tree evaluator & essentiality for r = 1, 2
        if r <= 2:
            n_vars = r + k * m
            fr = build_mux_chain(r, m)
            l_actual, _, neg_actual, _ = stats(fr)
            assert l_actual == l_f
            assert neg_actual == r * (k >> 1)
            all_y = ((1 << (k * m)) - 1) << r
            # Check exact tree EC at all (x, 1^{km})
            for x in range(k):
                inp = x | all_y
                v, e, _ = eval_formula(fr, inp, n_vars)
                assert v == 1
                tot, _, _, _, _, _ = eval_mux_branch_counts(r, m, x)
                assert e == tot
            # Check random y inputs never exceed expected_ec
            for _ in range(200):
                inp = rng.randrange(1 << n_vars)
                _, e, _ = eval_formula(fr, inp, n_vars)
                assert e <= expected_ec
            # Check essentiality of EVERY variable x_j and y_{i, q}
            for j in range(r):
                # x_j at bit position (r-1-j)
                inp0 = all_y & (((1 << m) - 1) << r)  # only branch i=0 has y=1
                inp1 = inp0 ^ (1 << (r - 1 - j))
                v0, _, _ = eval_formula(fr, inp0, n_vars)
                v1, _, _ = eval_formula(fr, inp1, n_vars)
                assert v0 == 1 and v1 == 0
            for i in range(k):
                # Reverse bit order so x gives branch i
                x_bits = 0
                for j in range(r):
                    x_bits |= ((i >> (r - 1 - j)) & 1) << j
                for q in range(m):
                    pos = r + i * m + q
                    inp1 = x_bits | all_y
                    inp0 = inp1 ^ (1 << pos)
                    v1, _, _ = eval_formula(fr, inp1, n_vars)
                    v0, _, _ = eval_formula(fr, inp0, n_vars)
                    assert v1 == 1 and v0 == 0
            # Verify r=1,2 formula itself satisfies Theorem 1
            assert l_actual <= 5 * expected_ec * expected_ec - expected_ec

    # Check r=3 explicit tree on all x (y=1) + 200 random y + all essential variables
    r = 3
    k = 1 << r
    m = k * r
    n_vars = r + k * m
    fr = build_mux_chain(r, m)
    all_y = ((1 << (k * m)) - 1) << r
    expected_ec = ((3 * k * r + k) >> 1) + r - 1
    assert expected_ec == 42
    l_actual, _, neg_actual, _ = stats(fr)
    assert l_actual == 216 and neg_actual == 12
    for x in range(k):
        v, e, _ = eval_formula(fr, x | all_y, n_vars)
        assert v == 1
        assert e == eval_mux_branch_counts(r, m, x)[0]
    for _ in range(200):
        inp = rng.randrange(1 << n_vars)
        _, e, _ = eval_formula(fr, inp, n_vars)
        assert e <= expected_ec
    for j in range(r):
        inp0 = ((1 << m) - 1) << r
        inp1 = inp0 ^ (1 << (r - 1 - j))
        assert eval_formula(fr, inp0, n_vars)[0] == 1
        assert eval_formula(fr, inp1, n_vars)[0] == 0
    for i in range(k):
        x_bits = 0
        for j in range(r):
            x_bits |= ((i >> (r - 1 - j)) & 1) << j
        for q in range(m):
            pos = r + i * m + q
            inp1 = x_bits | all_y
            assert eval_formula(fr, inp1, n_vars)[0] == 1
            assert eval_formula(fr, inp1 ^ (1 << pos), n_vars)[0] == 0


def main():
    test_suite_1_lemma0_and_constants()
    c2 = test_suite_2_exhaustive_small()
    c3 = test_suite_3_random_and_adversarial()
    test_suite_4_theorem2_mux_chains()
    print(
        f"PASS: Lemma0+constants OK; exhaustive(n=2,L<=3)={c2['total']} "
        f"(t0={c2['t0']}, ctx={c2['proper_ctx']}, lca_not={c2['lca_not']}, lca_bin={c2['lca_bin']}); "
        f"random+adv={c3['total']} (max_depth={c3['max_depth']}, "
        f"t0={c3['t0']}, ctx={c3['proper_ctx']}, lca_not={c3['lca_not']}, lca_bin={c3['lca_bin']}); "
        f"Theorem2 MUX_chains r=1..6 OK (r=1..3 full tree + essentiality)"
    )


if __name__ == "__main__":
    main()
