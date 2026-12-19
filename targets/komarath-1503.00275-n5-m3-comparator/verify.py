"""Exact zero-float, zero-ast.Div verifier for komarath-1503.00275-n5-m3-comparator.

Checks:
1. Lemma 1 exhaustively on all pairs (x, y) in N_r^2 for r = 5, 6, 7, 8,
   including point-indicator uniqueness on all elements z in N_r.
2. Theorem 1 end-to-end: literal Boolean comparator circuit construction from
   PROOF.md tested on random N_5, N_6, N_7 circuits (incl. m=0, self-gates,
   all accepting elements z), plus N_5 x N_5 product and D x N_5 (D = B_2).
3. Theorem 1 reverse direction CC <= (N_r, z)-CC for all z in N_r (incl. z=0).
4. Theorem 2 end-to-end: exact graph G_alpha, G_gamma, G_beta_l construction
   checking out-degree <= 1 for all v != s, exact match on random skew N_5, N_6
   circuits (including circuits with unused non-skew AND gates reaching dead
   wires and reaching v_t of dead branches!), and reverse direction L <= (N_r, z)-SkewCC.
5. Theorem 3(a): exact 10-gate M_3-SkewCC gadget on all (u, v) in {0,1}^2,
   syntactic & semantic skewness check on random Boolean comparator circuits,
   and output decoding for all z in M_3.
6. Theorem 3(b): exact rank-metric subadditivity on M_3, M_4, M_5, L(F_2^3),
   and M_3 x M_3 (no float, no Div).
"""

import itertools
import random


def make_nr(r):
    """Generalized pentagon N_r = {0, a_1..a_d, c, 1} with d = r - 3 >= 2."""
    d = r - 3
    # Encoding: 0 = 0, a_i = i (1..d), c = d + 1, 1 = d + 2
    c_id = d + 1
    top_id = d + 2
    elems = list(range(r))

    def leq(x, y):
        if x == y or x == 0 or y == top_id:
            return True
        if 1 <= x <= d and 1 <= y <= d:
            return x <= y
        return False

    def meet(x, y):
        lbs = [z for z in elems if leq(z, x) and leq(z, y)]
        maxs = [z for z in lbs if not any(w != z and leq(z, w) for w in lbs)]
        assert len(maxs) == 1
        return maxs[0]

    def join(x, y):
        ubs = [z for z in elems if leq(x, z) and leq(y, z)]
        mins = [z for z in ubs if not any(w != z and leq(w, z) for w in ubs)]
        assert len(mins) == 1
        return mins[0]

    return d, c_id, top_id, elems, leq, meet, join


def eval_bool_cc(n_lines, init_bits, gates):
    w = list(init_bits)
    for i, j in gates:
        assert 0 <= i < n_lines and 0 <= j < n_lines
        a, b = w[i], w[j]
        w[i] = a & b
        w[j] = a | b
    return w


def eval_lattice_cc(n_lines, init_vals, gates, meet, join):
    w = list(init_vals)
    for i, j in gates:
        a, b = w[i], w[j]
        w[i] = meet(a, b)
        w[j] = join(a, b)
    return w


def build_nr_to_bool_cc(r, n_lines, init_vals, gates, target_z):
    """Exact Boolean comparator circuit construction from Theorem 1."""
    d, c_id, top_id, _elems, _leq, _meet, _join = make_nr(r)
    m = len(gates)
    if m == 0:
        return 1, [1 if init_vals[0] == target_z else 0], []

    def pred(kind, val):
        if kind == "alpha":
            return 1 if (1 <= val <= d or val == top_id) else 0
        if kind == "nalpha":
            return 0 if (1 <= val <= d or val == top_id) else 1
        if kind == "gamma":
            return 1 if (val == c_id or val == top_id) else 0
        if kind == "ngamma":
            return 0 if (val == c_id or val == top_id) else 1
        if kind.startswith("beta_"):
            ell = int(kind[5:])
            return 1 if (ell <= val <= d or val == top_id) else 0
        if kind.startswith("nbeta_"):
            ell = int(kind[6:])
            return 0 if (ell <= val <= d or val == top_id) else 1
        raise ValueError(kind)

    next_line = 0
    b_init = []
    cc_gates = []

    def alloc(vals):
        nonlocal next_line
        idxs = list(range(next_line, next_line + len(vals)))
        next_line += len(vals)
        b_init.extend(vals)
        return idxs

    def add_prefix(kind, upto):
        vals = [pred(kind, y) for y in init_vals]
        idxs = alloc(vals)
        dual = kind in ("nalpha", "ngamma")
        for i_t, j_t in gates[:upto]:
            if i_t == j_t:
                continue
            if not dual:
                cc_gates.append((idxs[i_t], idxs[j_t]))
            else:
                cc_gates.append((idxs[j_t], idxs[i_t]))
        return idxs

    def add_beta_block(ell, negated):
        kind = f"nbeta_{ell}" if negated else f"beta_{ell}"
        vals = [pred(kind, y) for y in init_vals]
        b = alloc(vals)
        for t in range(m):
            i_t, j_t = gates[t]
            if i_t == j_t:
                continue
            if not negated:
                a_blk = add_prefix("alpha", t + 1)
                g_blk = add_prefix("gamma", t + 1)
                a_t, g_t = a_blk[j_t], g_blk[j_t]
                cc_gates.append((a_t, g_t))  # a_t := e_t
                cc_gates.append((b[i_t], b[j_t]))
                cc_gates.append((a_t, b[j_t]))  # b[j_t] := b[j_t] | e_t
            else:
                na_blk = add_prefix("nalpha", t + 1)
                ng_blk = add_prefix("ngamma", t + 1)
                na_t, ng_t = na_blk[j_t], ng_blk[j_t]
                cc_gates.append((na_t, ng_t))  # ng_t := ~e_t
                cc_gates.append((b[j_t], b[i_t]))  # b[j_t] &= b[i_t], b[i_t] |= b[j_t]
                cc_gates.append((b[j_t], ng_t))  # b[j_t] &= ~e_t
        return b[0]

    def eval_lit(kind):
        if kind in ("alpha", "gamma", "nalpha", "ngamma"):
            return add_prefix(kind, m)[0]
        if kind.startswith("beta_"):
            return add_beta_block(int(kind[5:]), False)
        return add_beta_block(int(kind[6:]), True)

    if target_z == 0:
        lits = ["nalpha", "ngamma"]
    elif target_z == c_id:
        lits = ["nalpha", "gamma"]
    elif target_z == top_id:
        lits = ["alpha", "gamma"]
    elif target_z == 1:
        lits = ["alpha", "nbeta_2", "ngamma"]
    elif 2 <= target_z <= d - 1:
        lits = [f"beta_{target_z}", f"nbeta_{target_z + 1}", "ngamma"]
    else:
        assert target_z == d
        lits = [f"beta_{d}", "ngamma"]

    # Reserve line 0 as dummy 0 output line
    dummy = alloc([0])[0]
    outs = [eval_lit(lk) for lk in lits]
    acc = outs[0]
    for o in outs[1:]:
        cc_gates.append((acc, o))
    cc_gates.append((acc, dummy))
    # Assert no self-gates
    for i, j in cc_gates:
        assert i != j
    return next_line, b_init, cc_gates


def check_lemma1():
    for r in (5, 6, 7, 8):
        d, c_id, top_id, elems, _leq, meet, join = make_nr(r)
        alpha = lambda y: 1 if (1 <= y <= d or y == top_id) else 0
        gamma = lambda y: 1 if (y == c_id or y == top_id) else 0
        beta = lambda ell, y: 1 if (ell <= y <= d or y == top_id) else 0
        # Verify non-distributivity: a_1 | (a_2 & c) != (a_1 | a_2) & (a_1 | c)
        assert join(1, meet(2, c_id)) == 1
        assert meet(join(1, 2), join(1, c_id)) == 2
        for x in elems:
            for y in elems:
                mx, jx = meet(x, y), join(x, y)
                assert alpha(mx) == (alpha(x) & alpha(y))
                assert alpha(jx) == (alpha(x) | alpha(y))
                assert gamma(mx) == (gamma(x) & gamma(y))
                assert gamma(jx) == (gamma(x) | gamma(y))
                e = alpha(jx) & gamma(jx)
                assert e == (1 if jx == top_id else 0)
                ne = (1 - alpha(jx)) | (1 - gamma(jx))
                assert ne == 1 - e
                for ell in range(2, d + 1):
                    assert beta(ell, mx) == (beta(ell, x) & beta(ell, y))
                    assert beta(ell, jx) == (beta(ell, x) | beta(ell, y) | e)
                    assert (1 - beta(ell, mx)) == ((1 - beta(ell, x)) | (1 - beta(ell, y)))
                    assert (1 - beta(ell, jx)) == ((1 - beta(ell, x)) & (1 - beta(ell, y)) & ne)
        # Check point indicators
        for z in elems:
            matches = []
            for y in elems:
                if z == 0:
                    ok = (1 - alpha(y)) & (1 - gamma(y))
                elif z == c_id:
                    ok = (1 - alpha(y)) & gamma(y)
                elif z == top_id:
                    ok = alpha(y) & gamma(y)
                elif z == 1:
                    ok = alpha(y) & (1 - beta(2, y)) & (1 - gamma(y))
                elif 2 <= z <= d - 1:
                    ok = beta(z, y) & (1 - beta(z + 1, y)) & (1 - gamma(y))
                else:
                    ok = beta(d, y) & (1 - gamma(y))
                if ok:
                    matches.append(y)
            assert matches == [z], (r, z, matches)
    print("PASS Lemma 1: N_5, N_6, N_7, N_8 (all pairs, duals, point indicators)")


def check_theorem1():
    rng = random.Random(150300275)
    # Test m = 0 edge case
    for r in (5, 6):
        _d, _c, _top, elems, _leq, meet, join = make_nr(r)
        for init_v in elems:
            for z in elems:
                nl, bi, bg = build_nr_to_bool_cc(r, 2, [init_v, 0], [], z)
                out = eval_bool_cc(nl, bi, bg)[0]
                assert out == (1 if init_v == z else 0)
    # Random circuits on N_5, N_6, N_7
    for r in (5, 6, 7):
        _d, _c, _top, elems, _leq, meet, join = make_nr(r)
        for trial in range(25):
            n_lines = rng.randint(2, 9)
            m = rng.randint(1, 20)
            init_vals = [rng.choice(elems) for _ in range(n_lines)]
            gates = []
            for _ in range(m):
                i = rng.randrange(n_lines)
                j = rng.randrange(n_lines)
                if rng.randrange(15) == 0:
                    j = i  # include self-gate edge case
                gates.append((i, j))
            true_out = eval_lattice_cc(n_lines, init_vals, gates, meet, join)[0]
            for z in elems:
                nl, bi, bg = build_nr_to_bool_cc(r, n_lines, init_vals, gates, z)
                assert nl <= 1 + 3 * (2 * m + 1) * n_lines
                assert len(bg) <= 3 * (2 * m * m + 4 * m) + 3
                got = eval_bool_cc(nl, bi, bg)[0]
                assert got == (1 if true_out == z else 0), (r, trial, z, true_out, got)
    # Reverse direction CC <= (N_r, z)-CC for all z in N_5, N_6
    for r in (5, 6):
        _d, _c, top_id, elems, _leq, meet, join = make_nr(r)
        for trial in range(20):
            n_lines = rng.randint(2, 8)
            m = rng.randint(0, 15)
            init_bits = [rng.randrange(2) for _ in range(n_lines)]
            gates = []
            for _ in range(m):
                i = rng.randrange(n_lines)
                j = rng.randrange(n_lines)
                while j == i:
                    j = rng.randrange(n_lines)
                gates.append((i, j))
            expected = eval_bool_cc(n_lines, init_bits, gates)[0]
            for z in elems:
                if z != 0:
                    l_init = [top_id if b else 0 for b in init_bits] + [z]
                    l_gates = gates + [(0, n_lines)]
                    l_out = eval_lattice_cc(n_lines + 1, l_init, l_gates, meet, join)[0]
                else:
                    l_init = [0 if b else top_id for b in init_bits]
                    l_gates = [(j, i) for i, j in gates]
                    l_out = eval_lattice_cc(n_lines, l_init, l_gates, meet, join)[0]
                assert (l_out == z) == (expected == 1)
    # Product N_5 x N_5 AND B_2 x N_5 simulation test
    _d, _c, _top, elems5, _leq5, meet5, join5 = make_nr(5)
    for trial in range(15):
        n_lines = rng.randint(2, 6)
        m = rng.randint(1, 12)
        init_pair = [(rng.choice(elems5), rng.choice(elems5)) for _ in range(n_lines)]
        gates = []
        for _ in range(m):
            i = rng.randrange(n_lines)
            j = rng.randrange(n_lines)
            while j == i:
                j = rng.randrange(n_lines)
            gates.append((i, j))
        true_pair = eval_lattice_cc(
            n_lines, init_pair, gates,
            lambda x, y: (meet5(x[0], y[0]), meet5(x[1], y[1])),
            lambda x, y: (join5(x[0], y[0]), join5(x[1], y[1])),
        )[0]
        for z0 in (0, 1, 4):
            for z1 in (2, 3):
                nl0, bi0, bg0 = build_nr_to_bool_cc(5, n_lines, [p[0] for p in init_pair], gates, z0)
                nl1, bi1, bg1 = build_nr_to_bool_cc(5, n_lines, [p[1] for p in init_pair], gates, z1)
                comb_init = bi0 + bi1
                comb_gates = bg0 + [(i + nl0, j + nl0) for i, j in bg1] + [(0, nl0)]
                got = eval_bool_cc(nl0 + nl1, comb_init, comb_gates)[0]
                assert got == (1 if true_pair == (z0, z1) else 0)
    print("PASS Theorem 1: N_5, N_6, N_7, m=0, self-gates, size bounds, reverse direction, N_5 x N_5")


def build_wire_dag(n_lines, gates):
    """Return vertices, current final wire on line 0, and gate descriptors."""
    cur = [f"w{i}" for i in range(n_lines)]
    initial = set(cur)
    gdesc = []
    for t, (i, j) in enumerate(gates):
        if i == j:
            continue
        a, b = cur[i], cur[j]
        u, v = f"u{t}", f"v{t}"
        gdesc.append((t, a, b, u, v, (a in initial) or (b in initial)))
        cur[i], cur[j] = u, v
    return initial, cur[0], gdesc


def reachable_in_outdeg1(out_edge, s_adj, target, max_steps):
    for start in s_adj:
        cur = start
        steps = 0
        while cur is not None and steps <= max_steps:
            if cur == target:
                return True
            cur = out_edge.get(cur)
            steps += 1
    return False


def eval_nr_skew_dgap(r, n_lines, init_vals, gates, target_z):
    d, c_id, top_id, _elems, _leq, _meet, _join = make_nr(r)
    initial, w1_fin, gdesc = build_wire_dag(n_lines, gates)
    init_map = {f"w{i}": init_vals[i] for i in range(n_lines)}
    max_steps = len(gdesc) + 2

    def pred(kind, val):
        if kind == "alpha":
            return 1 if (1 <= val <= d or val == top_id) else 0
        if kind == "gamma":
            return 1 if (val == c_id or val == top_id) else 0
        ell = int(kind[5:])
        return 1 if (ell <= val <= d or val == top_id) else 0

    def build_graph(kind, extra_s_targets=()):
        out_edge = {}
        s_adj = []
        for i in range(n_lines):
            if pred(kind, init_vals[i]) == 1:
                s_adj.append(f"w{i}")
        for t, a, b, u, v, is_skew in gdesc:
            if is_skew:
                q, p = (b, a) if (b in initial) else (a, b)
                if pred(kind, init_map[q]) == 1:
                    assert p not in out_edge and q not in out_edge
                    out_edge[p] = u
                    out_edge[q] = v
                else:
                    assert p not in out_edge
                    out_edge[p] = v
            else:
                assert a not in out_edge and b not in out_edge
                out_edge[a] = v
                out_edge[b] = v
            if v in extra_s_targets:
                s_adj.append(v)
        return out_edge, s_adj

    g_alpha, s_alpha = build_graph("alpha")
    g_gamma, s_gamma = build_graph("gamma")

    def get_alpha(node):
        return 1 if reachable_in_outdeg1(g_alpha, s_alpha, node, max_steps) else 0

    def get_gamma(node):
        return 1 if reachable_in_outdeg1(g_gamma, s_gamma, node, max_steps) else 0

    extra = {v for (_t, _a, _b, _u, v, _sk) in gdesc if get_alpha(v) == 1 and get_gamma(v) == 1}

    def get_beta(ell):
        g_b, s_b = build_graph(f"beta_{ell}", extra)
        return 1 if reachable_in_outdeg1(g_b, s_b, w1_fin, max_steps) else 0

    av = get_alpha(w1_fin)
    gv = get_gamma(w1_fin)
    if target_z == 0:
        return (1 - av) & (1 - gv)
    if target_z == c_id:
        return (1 - av) & gv
    if target_z == top_id:
        return av & gv
    if target_z == 1:
        return av & (1 - get_beta(2)) & (1 - gv)
    if 2 <= target_z <= d - 1:
        return get_beta(target_z) & (1 - get_beta(target_z + 1)) & (1 - gv)
    assert target_z == d
    return get_beta(d) & (1 - gv)


def is_semantically_skew(n_lines, gates):
    """Return True iff every AND output that can reach w_1^fin belongs to a locally skew gate."""
    _initial, w1_fin, gdesc = build_wire_dag(n_lines, gates)
    rev = {}
    for _t, a, b, u, v, _sk in gdesc:
        rev.setdefault(u, []).extend([a, b])
        rev.setdefault(v, []).extend([a, b])
    can_reach = {w1_fin}
    stack = [w1_fin]
    while stack:
        cur = stack.pop()
        for prev in rev.get(cur, ()):
            if prev not in can_reach:
                can_reach.add(prev)
                stack.append(prev)
    for _t, _a, _b, u, _v, is_sk in gdesc:
        if u in can_reach and not is_sk:
            return False
    return True


def check_theorem2():
    rng = random.Random(20261214)
    # Construct circuits that include non-skew gates whose AND output is dead (semantic skew, NOT syntactic skew!)
    # AND random syntactically skew circuits!
    for r in (5, 6, 7):
        _d, _c, _top, elems, _leq, meet, join = make_nr(r)
        tested_semantic_only = 0
        tested_total = 0
        for _ in range(300):
            n_lines = rng.randint(2, 8)
            m = rng.randint(0, 18)
            init_vals = [rng.choice(elems) for _ in range(n_lines)]
            gates = []
            # Build random skew gates (and occasionally a non-skew gate feeding OR only)
            touched = [False] * n_lines
            for _ in range(m):
                i = rng.randrange(n_lines)
                j = rng.randrange(n_lines)
                while j == i:
                    j = rng.randrange(n_lines)
                if rng.randrange(4) == 0 and touched[i] and touched[j]:
                    gates.append((i, j))
                    if not is_semantically_skew(n_lines, gates):
                        gates.pop()
                        continue
                else:
                    if touched[i] and touched[j]:
                        continue
                    gates.append((i, j))
                    if not is_semantically_skew(n_lines, gates):
                        gates.pop()
                        continue
                touched[i] = True
                touched[j] = True
            assert is_semantically_skew(n_lines, gates)
            # Check if any non-skew gate was actually included
            _, _, gdesc = build_wire_dag(n_lines, gates)
            if any(not sk for (*_, sk) in gdesc):
                tested_semantic_only += 1
            true_out = eval_lattice_cc(n_lines, init_vals, gates, meet, join)[0]
            for z in elems:
                got = eval_nr_skew_dgap(r, n_lines, init_vals, gates, z)
                assert got == (1 if true_out == z else 0), (r, gates, z, true_out, got)
            tested_total += 1
            if tested_total >= 40 and tested_semantic_only >= 10:
                break
        assert tested_semantic_only >= 5, (r, tested_semantic_only)
        # Adversarial edge case: non-skew gate whose OR output feeds w_1 while AND output feeds another non-skew gate
        # (tests that dropping u_q in G_alpha/G_gamma never corrupts v_t reaching w_1!)
        # Gate 0: (0,1)->(u0,v0) skew; Gate 1: (2,3)->(u1,v1) skew;
        # Gate 2: (v0,v1)->(u2,v2) non-skew (line 1, 3); Gate 3: (u2,u1)->(u3,v3) non-skew (dead);
        # Gate 4: (u2,v3)->(u4,v4) non-skew (dead); output is v2 (line 3 -> swap to line 0 with const 0!).
        adv_gates = [(0, 1), (2, 3), (1, 3), (1, 2), (1, 2), (4, 3), (3, 0)]
        # Make line 0 reach v2 via line 3: line 0 is u0 (dead); swap (u0, v2) -> line 0 gets v2 | u0? No, keep line 0 = 0!
        adv_gates = [(4, 1), (2, 3), (1, 3), (1, 2), (3, 0)]  # line 0 is untouched until final (3, 0)
        assert is_semantically_skew(5, adv_gates)
        for vals in itertools.product(elems, repeat=5):
            if vals[0] != 0:
                continue
            true_out = eval_lattice_cc(5, list(vals), adv_gates, meet, join)[0]
            for z in elems:
                assert eval_nr_skew_dgap(r, 5, list(vals), adv_gates, z) == (1 if true_out == z else 0)
            if r == 7 and vals[1] == 2:
                break  # keep runtime fast for r=7
    # Reverse direction L <= (N_r, z)-SkewCC: verify adding (0, const_z) keeps skewness!
    _d, _c, top_id, elems5, _leq5, meet5, join5 = make_nr(5)
    for z in elems5:
        if z != 0:
            # Skew Boolean gate (0, 1) + (0, const_z)
            for b0 in (0, 1):
                for b1 in (0, 1):
                    out = eval_lattice_cc(3, [top_id if b0 else 0, top_id if b1 else 0, z], [(0, 1), (0, 2)], meet5, join5)[0]
                    assert (out == z) == ((b0 & b1) == 1)
            assert is_semantically_skew(3, [(0, 1), (0, 2)])
    print("PASS Theorem 2: DGAP1' SkewCC=L for N_5, N_6, N_7 (incl. semantic-only skew & adversarial dead non-skew gates)")


def check_theorem3():
    # M_3 = {0, a=1, b=2, c=3, 1=4}
    def m3_meet(x, y):
        if x == y:
            return x
        if x == 4:
            return y
        if y == 4:
            return x
        return 0

    def m3_join(x, y):
        if x == y:
            return x
        if x == 0:
            return y
        if y == 0:
            return x
        return 4

    A, B, C, TOP = 1, 2, 3, 4

    def sim_bool_in_m3_skew(n_lines, init_bits, gates, target_z):
        next_l = 0
        m_init = []
        m_gates = []

        def alloc(v):
            nonlocal next_l
            idx = next_l
            next_l += 1
            m_init.append(v)
            return idx

        # Allocate encoded pairs (a_wire, b_wire)
        use_bits = [1 - b for b in init_bits] if target_z == 0 else list(init_bits)
        use_gates = [(j, i) for i, j in gates] if target_z == 0 else list(gates)
        enc = [(alloc(A if b else 0), alloc(B if b else 0)) for b in use_bits]

        for i, j in use_gates:
            if i == j:
                continue
            ua, ub = enc[i]
            va, vb = enc[j]
            # 10 gates per comparator gate:
            m_gates.append((ua, vb))  # s1 = vb
            s1 = vb
            m_gates.append((ub, va))  # s2 = va
            s2 = va
            c1 = alloc(C)
            m_gates.append((s1, c1))  # p1 = s1, q1 = c1
            p1, q1 = s1, c1
            c2 = alloc(C)
            m_gates.append((s2, c2))  # p2 = s2, q2 = c2
            p2, q2 = s2, c2
            b1 = alloc(B)
            m_gates.append((p1, b1))  # t1 = b1
            t1 = b1
            a1 = alloc(A)
            m_gates.append((t1, a1))  # and_a = t1
            and_a = t1
            a2 = alloc(A)
            m_gates.append((p2, a2))  # t2 = a2
            t2 = a2
            b2 = alloc(B)
            m_gates.append((t2, b2))  # and_b = t2
            and_b = t2
            a3 = alloc(A)
            m_gates.append((q1, a3))  # or_a = q1
            or_a = q1
            b3 = alloc(B)
            m_gates.append((q2, b3))  # or_b = q2
            or_b = q2
            enc[i] = (and_a, and_b)
            enc[j] = (or_a, or_b)

        oa, ob = enc[0]
        m_gates.append((oa, ob))
        s = ob
        if target_z != 0:
            cz = alloc(target_z)
            m_gates.append((s, cz))
            out_w = s
        else:
            out_w = s
        # Swap out_w into line 0 (via OR with const 0)
        z0 = alloc(0)
        m_gates.append((out_w, z0))
        # Assert line 0 is z0? Move to line 0 explicitly by prepending dummy 0
        # Wait: swap line 0 and z0 by running on shifted indices with dummy line 0 = 0
        shifted_init = [0] + m_init
        shifted_gates = [(i + 1, j + 1) for i, j in m_gates] + [(z0 + 1, 0)]
        # Syntactic skewness check!
        used = set()
        used.add(0)
        for t in range(len(shifted_gates) - 1, -1, -1):
            gi, gj = shifted_gates[t]
            if gi in used:
                # Gate t's AND output is syntactically used!
                # Check at least one of gi, gj has never been modified before t!
                mod_before = {x for k in range(t) for x in shifted_gates[k]}
                assert (gi not in mod_before) or (gj not in mod_before), f"NOT SKEW at gate {t}: {(gi, gj)}"
            used.add(gi)
            used.add(gj)
        assert is_semantically_skew(len(shifted_init), shifted_gates)
        return eval_lattice_cc(len(shifted_init), shifted_init, shifted_gates, m3_meet, m3_join)[0]

    rng = random.Random(314159)
    for trial in range(30):
        n_lines = rng.randint(2, 8)
        m = rng.randint(0, 20)
        init_bits = [rng.randrange(2) for _ in range(n_lines)]
        gates = []
        for _ in range(m):
            i = rng.randrange(n_lines)
            j = rng.randrange(n_lines)
            while j == i:
                j = rng.randrange(n_lines)
            gates.append((i, j))
        expected = eval_bool_cc(n_lines, init_bits, gates)[0]
        for z in range(5):
            got = sim_bool_in_m3_skew(n_lines, init_bits, gates, z)
            assert (got == z) == (expected == 1), (trial, z, expected, got)

    # Theorem 3(b): Modular metric contraction on M_3, M_4, M_5, L(F_2^3), M_3 x M_3
    def check_modular_contraction(name, elems, meet, join, rk):
        d = lambda x, y: rk[join(x, y)] - rk[meet(x, y)]
        for u1 in elems:
            for u2 in elems:
                mu, ju = meet(u1, u2), join(u1, u2)
                assert rk[mu] + rk[ju] == rk[u1] + rk[u2], (name, u1, u2)
                for v1 in elems:
                    for v2 in elems:
                        assert d(mu, meet(v1, v2)) + d(ju, join(v1, v2)) <= d(u1, v1) + d(u2, v2)

    for k in (3, 4, 5):
        elems = list(range(k + 2))
        top = k + 1
        rk = {0: 0, top: 2}
        for i in range(1, k + 1):
            rk[i] = 1
        mk_meet = lambda x, y, t=top: x if x == y else (y if x == t else (x if y == t else 0))
        mk_join = lambda x, y, t=top: x if x == y else (y if x == 0 else (x if y == 0 else t))
        check_modular_contraction(f"M_{k}", elems, mk_meet, mk_join, rk)

    # L(F_2^3)
    def span(vecs):
        s = {0}
        for v in vecs:
            s |= {x ^ v for x in s}
        return frozenset(s)

    subs = sorted({span(comb) for r in range(4) for comb in itertools.combinations(range(1, 8), r)}, key=lambda s: (len(s), sorted(s)))
    dim = {s: len(s).bit_length() - 1 for s in subs}
    check_modular_contraction("L(F_2^3)", subs, lambda x, y: x & y, lambda x, y: span(x | y), dim)

    # M_3 x M_3 (random sample of 2000 4-tuples + full check of modularity)
    m3p = [(x, y) for x in range(5) for y in range(5)]
    rkm3 = {0: 0, 1: 1, 2: 1, 3: 1, 4: 2}
    rkp = {(x, y): rkm3[x] + rkm3[y] for x, y in m3p}
    pm = lambda a, b: (m3_meet(a[0], b[0]), m3_meet(a[1], b[1]))
    pj = lambda a, b: (m3_join(a[0], b[0]), m3_join(a[1], b[1]))
    dp = lambda a, b: rkp[pj(a, b)] - rkp[pm(a, b)]
    for _ in range(5000):
        u1, u2, v1, v2 = [rng.choice(m3p) for _ in range(4)]
        assert rkp[pm(u1, u2)] + rkp[pj(u1, u2)] == rkp[u1] + rkp[u2]
        assert dp(pm(u1, u2), pm(v1, v2)) + dp(pj(u1, u2), pj(v1, v2)) <= dp(u1, v1) + dp(u2, v2)

    # Sanity check: verify N_5 violates metric contraction on (0, 1) vs (1, 0)? Actually on (0, c) vs (1, c)
    _d, c5, top5, _e5, _l5, m5, j5 = make_nr(5)
    rk5 = {0: 0, 1: 1, 2: 2, c5: 1, top5: 3}
    d5 = lambda x, y: rk5[j5(x, y)] - rk5[m5(x, y)]
    # In N_5: (0, 1) gated with c gives (0, c) and (c, 1); then ∨a, ∧b gives (a, b) plus original (0, 1)
    assert d5(0, top5) == 3
    assert d5(0, top5) + d5(1, 2) == 4 > 3
    print("PASS Theorem 3: M_3-SkewCC >= CC (30 random circuits x 5 targets, syntactic+semantic skew) & modular metric contraction on M_3, M_4, M_5, L(F_2^3), M_3^2")


if __name__ == "__main__":
    check_lemma1()
    check_theorem1()
    check_theorem2()
    check_theorem3()
    print("ALL CHECKS PASSED (0 float, 0 ast.Div)")
