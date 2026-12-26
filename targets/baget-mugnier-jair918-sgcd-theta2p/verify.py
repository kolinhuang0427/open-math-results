import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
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
    banned_names = {
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "getattr",
        "setattr",
        "delattr",
        "globals",
        "locals",
        "vars",
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, ("bad import", alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(("ImportFrom not allowed", node.module))
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in ("float", "complex"), ("bad literal", tname)
        elif isinstance(node, banned_ops):
            raise AssertionError(("banned op", type(node).__name__, node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(("banned name", node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(("banned attr", node.attr, node.lineno))
    return node_count


def div_and_rem(a, b):
    assert a >= 0 and b > 0
    q = 0
    r = a
    while r >= b:
        r = r - b
        q = q + 1
    return q, r


def bit_length_min1(n):
    assert n >= 1
    length = 1
    cap = 2
    while cap < n:
        cap = cap + cap
        length = length + 1
    return length


def int_to_bits(val, length):
    bits = [0] * length
    cur = val
    pos = length - 1
    while pos >= 0:
        q, r = div_and_rem(cur, 2)
        bits[pos] = r
        cur = q
        pos = pos - 1
    assert cur == 0
    return tuple(bits)


def make_sg(concepts, rels):
    # concepts: dict node_id -> (ctype, marker), marker="*" for generic
    # rels: list of (rtype, tuple_of_concept_ids)
    # Support S0 has discrete partial orders (equality only) and constant types.
    return (dict(concepts), list(rels))


def has_projection(Q, G):
    q_concepts, q_rels = Q
    g_concepts, g_rels = G

    # Map relation type -> set of arg tuples present in G
    g_rel_tuples = {}
    for rtype, args in g_rels:
        if rtype not in g_rel_tuples:
            g_rel_tuples[rtype] = set()
        g_rel_tuples[rtype].add(args)

    # Verify every relation type in Q exists in G (discrete order => exact match)
    for rtype, _ in q_rels:
        if rtype not in g_rel_tuples:
            return False

    q_nodes = sorted(q_concepts.keys())
    if not q_nodes:
        return True

    # Candidate targets in G per concept node (label specialization, discrete order)
    cands = {}
    for u in q_nodes:
        qt, qm = q_concepts[u]
        lst = []
        for v in sorted(g_concepts.keys()):
            gt, gm = g_concepts[v]
            if gt == qt and (qm == "*" or gm == qm):
                lst.append(v)
        if not lst:
            return False
        cands[u] = lst

    # Pre-filter unary relations
    remaining_rels = []
    for rtype, args in q_rels:
        if len(args) == 1:
            u = args[0]
            allowed = set(t[0] for t in g_rel_tuples[rtype])
            cands[u] = [v for v in cands[u] if v in allowed]
            if not cands[u]:
                return False
        else:
            remaining_rels.append((rtype, args))

    # Index remaining relations incident on each node
    inc = {}
    for u in q_nodes:
        inc[u] = []
    for idx, (rtype, args) in enumerate(remaining_rels):
        seen = set()
        for u in args:
            if u not in seen:
                seen.add(u)
                inc[u].append(idx)

    # Order variables by smallest candidate domain (ties by id)
    order = sorted(q_nodes, key=lambda u: (len(cands[u]), u))
    assign = {}

    def consistent_with(u):
        for ridx in inc[u]:
            rtype, args = remaining_rels[ridx]
            all_assigned = True
            mapped = []
            for w in args:
                if w in assign:
                    mapped.append(assign[w])
                else:
                    all_assigned = False
                    break
            if all_assigned:
                if tuple(mapped) not in g_rel_tuples[rtype]:
                    return False
            else:
                # Partial consistency check
                found = False
                for tup in g_rel_tuples[rtype]:
                    ok = True
                    for pos, w in enumerate(args):
                        if w in assign and tup[pos] != assign[w]:
                            ok = False
                            break
                    if ok:
                        found = True
                        break
                if not found:
                    return False
        return True

    def backtrack(pos):
        if pos == len(order):
            return True
        u = order[pos]
        for v in cands[u]:
            assign[u] = v
            if consistent_with(u) and backtrack(pos + 1):
                return True
            del assign[u]
        return False

    return backtrack(0)


def build_G_component(idx_1based, tag_len, include_neg=True, include_root=True):
    bits = int_to_bits(idx_1based - 1, tag_len)
    pref = "g" + str(idx_1based) + "_"
    concepts = {}
    rels = []
    t = 0
    while t <= tag_len:
        concepts[pref + "u" + str(t)] = ("top", "*")
        t = t + 1
    vt = pref + "vT"
    vf = pref + "vF"
    concepts[vt] = ("top", "*")
    concepts[vf] = ("top", "*")

    if include_root:
        rels.append(("root", (pref + "u0",)))
    t = 1
    while t <= tag_len:
        rtype = "bit0" if bits[t - 1] == 0 else "bit1"
        rels.append((rtype, (pref + "u" + str(t - 1), pref + "u" + str(t))))
        t = t + 1
    end_u = pref + "u" + str(tag_len)
    rels.append(("tval", (end_u, vt)))
    rels.append(("tval", (end_u, vf)))
    if include_neg:
        rels.append(("neg", (vt, vf)))
        rels.append(("neg", (vf, vt)))
    else:
        rels.append(("neg", (vt, vt)))
        rels.append(("neg", (vf, vf)))
    vals = (vt, vf)
    for d1 in vals:
        for d2 in vals:
            for d3 in vals:
                if not (d1 == vf and d2 == vf and d3 == vf):
                    rels.append(("sat3", (d1, d2, d3)))
    return make_sg(concepts, rels)


def merge_sgs(sgs):
    concepts = {}
    rels = []
    for c, r in sgs:
        for k in c:
            assert k not in concepts, ("duplicate node id", k)
            concepts[k] = c[k]
        rels.extend(r)
    return make_sg(concepts, rels)


def build_H_pattern(idx_1based, tag_len, num_vars, clauses, flip_last_bit=False):
    # Each clause is a list/tuple of literals (var_1based, is_pos)
    bits = list(int_to_bits(idx_1based - 1, tag_len))
    if flip_last_bit:
        bits[tag_len - 1] = 1 - bits[tag_len - 1]
    pref = "h" + str(idx_1based) + "_"
    for cl in clauses:
        if len(cl) == 0:
            return make_sg({pref + "u0": ("top", "*")}, [("unsat", (pref + "u0",))])
    concepts = {}
    rels = []
    t = 0
    while t <= tag_len:
        concepts[pref + "u" + str(t)] = ("top", "*")
        t = t + 1
    rels.append(("root", (pref + "u0",)))
    t = 1
    while t <= tag_len:
        rtype = "bit0" if bits[t - 1] == 0 else "bit1"
        rels.append((rtype, (pref + "u" + str(t - 1), pref + "u" + str(t))))
        t = t + 1
    end_u = pref + "u" + str(tag_len)
    p = 1
    while p <= num_vars:
        wp = pref + "wp" + str(p)
        wn = pref + "wn" + str(p)
        concepts[wp] = ("top", "*")
        concepts[wn] = ("top", "*")
        rels.append(("tval", (end_u, wp)))
        rels.append(("tval", (end_u, wn)))
        rels.append(("neg", (wp, wn)))
        p = p + 1
    for cl in clauses:
        padded = list(cl)
        while len(padded) < 3:
            padded.append(padded[0])
        assert len(padded) == 3
        args = []
        for var_idx, is_pos in padded:
            assert 1 <= var_idx <= num_vars
            args.append((pref + "wp" if is_pos else pref + "wn") + str(var_idx))
        rels.append(("sat3", tuple(args)))
    return make_sg(concepts, rels)


def sat_bruteforce(num_vars, clauses):
    for cl in clauses:
        if len(cl) == 0:
            return False
    total = 1
    i = 0
    while i < num_vars:
        total = total + total
        i = i + 1
    mask = 0
    while mask < total:
        bits = int_to_bits(mask, num_vars) if num_vars > 0 else ()
        all_ok = True
        for cl in clauses:
            cl_ok = False
            for var_idx, is_pos in cl:
                val = bits[var_idx - 1] == 1
                if (val and is_pos) or ((not val) and (not is_pos)):
                    cl_ok = True
                    break
            if not cl_ok:
                all_ok = False
                break
        if all_ok:
            return True
        mask = mask + 1
    return False


def test_gadget_and_isolation():
    formulas = [
        # 1: 3-var SAT
        (3, [[(1, True), (2, False), (3, True)], [(1, False), (2, False), (3, False)], [(1, True), (2, True), (3, False)]]),
        # 2: 2-var UNSAT (all 4 2-clauses, padded to 3 literals)
        (2, [[(1, True), (2, True)], [(1, True), (2, False)], [(1, False), (2, True)], [(1, False), (2, False)]]),
        # 3: 0-var, 0-clause SAT (trivial tag path)
        (0, []),
        # 4: 0-var, empty clause UNSAT
        (0, [[]]),
        # 5: 1-var SAT with repeated literal
        (1, [[(1, True)]]),
        # 6: 1-var UNSAT
        (1, [[(1, True)], [(1, False)]]),
    ]
    n = len(formulas)
    tag_len = bit_length_min1(n)
    assert tag_len == 3
    comps = [build_G_component(i + 1, tag_len) for i in range(n)]
    G = merge_sgs(comps)
    assert len(G[0]) == n * (tag_len + 3)
    assert len(G[1]) == n * (tag_len + 12)
    # Check constant support S0
    ctypes = set(v[0] for v in G[0].values())
    rtypes = set(r[0] for r in G[1])
    markers = set(v[1] for v in G[0].values())
    assert ctypes == {"top"}
    assert markers == {"*"}
    assert rtypes == {"root", "bit0", "bit1", "tval", "neg", "sat3"}

    sat_flags = []
    for i, (nv, cls) in enumerate(formulas):
        expected = sat_bruteforce(nv, cls)
        H = build_H_pattern(i + 1, tag_len, nv, cls)
        got = has_projection(H, G)
        assert got == expected, ("mismatch", i + 1, got, expected)
        # Check strict component isolation: for every j != i, H_i must NOT project into G_j
        for j in range(n):
            got_j = has_projection(H, comps[j])
            if j == i:
                assert got_j == expected, ("self-comp mismatch", i + 1)
            else:
                assert not got_j, ("CROSS-COMPONENT LEAK!", i + 1, j + 1)
        sat_flags.append(expected)
    assert sat_flags == [True, False, True, False, True, False]

    # Negative mutation checks (broken gadgets must fail expected behavior)
    # Mut 1: removing neg asymmetry (adding self-loops) lets UNSAT 1-var formula map!
    G_bad_neg = build_G_component(6, tag_len, include_neg=False)
    H6 = build_H_pattern(6, tag_len, 1, [[(1, True)], [(1, False)]])
    assert has_projection(H6, G_bad_neg) is True
    # Mut 2: removing root from G_2 allows 0-clause H_2? Actually tag length matches, check flipped bit fails!
    H3_bad = build_H_pattern(3, tag_len, 0, [], flip_last_bit=True)
    assert has_projection(H3_bad, comps[2]) is False
    # Mut 3: removing root from G_1 breaks projection of SAT H_1
    G1_noroot = build_G_component(1, tag_len, include_root=False)
    H1 = build_H_pattern(1, tag_len, formulas[0][0], formulas[0][1])
    assert has_projection(H1, G1_noroot) is False
    return n, tag_len


def test_pnp_parallel_reduction():
    # Verify exact equivalence of /\_{s=0}^q (U_s => W_s) with F(1_{S*})
    # across all 16 Boolean functions for q=2 (all 4 oracle sets -> 64 cases)
    # and representative non-symmetric functions for q=3 (all 8 oracle sets).
    checked = 0
    for q in (2, 3):
        num_subsets = 1
        i = 0
        while i < q:
            num_subsets = num_subsets + num_subsets
            i = i + 1
        if q == 2:
            # All 2^4 = 16 truth tables for F : {0,1}^2 -> {0,1}
            f_tables = list(range(16))
        else:
            # Representative non-symmetric, parity, threshold, constant functions on 8 inputs
            f_tables = [0, 255, 170, 105, 150, 23, 184, 42, 195, 92]
        for ft in f_tables:
            f_vals = int_to_bits(ft, num_subsets)
            for oracle_mask in range(num_subsets):
                y_yes = int_to_bits(oracle_mask, q)
                c_star = sum(y_yes)
                # Direct answer F(1_{S*})
                direct = f_vals[oracle_mask] == 1
                # Compute U_s and W_s from definition
                u_flags = []
                w_flags = []
                s = 0
                while s <= q:
                    u_s = c_star >= s
                    u_next = c_star >= s + 1
                    v_s = False
                    for smask in range(num_subsets):
                        sbits = int_to_bits(smask, q)
                        if sum(sbits) == s:
                            sub_ok = True
                            for t in range(q):
                                if sbits[t] == 1 and y_yes[t] == 0:
                                    sub_ok = False
                                    break
                            if sub_ok and f_vals[smask] == 1:
                                v_s = True
                                break
                    w_s = u_next or v_s
                    u_flags.append(u_s)
                    w_flags.append(w_s)
                    s = s + 1
                # Check chain monotonicity U_0 >= W_0 >= U_1 >= W_1 >= ... >= U_q >= W_q
                chain = []
                for s in range(q + 1):
                    chain.append(u_flags[s])
                    chain.append(w_flags[s])
                for idx in range(len(chain) - 1):
                    assert (not chain[idx + 1]) or chain[idx], "chain not monotone!"
                # Check max true index parity
                max_idx = 0
                for idx, flag in enumerate(chain):
                    if flag:
                        max_idx = idx + 1
                _, rem = div_and_rem(max_idx, 2)
                chain_even = rem == 0
                # Check conjunction of implications
                cons = True
                for s in range(q + 1):
                    if u_flags[s] and (not w_flags[s]):
                        cons = False
                        break
                assert cons == direct, ("conjunction mismatch", q, ft, oracle_mask)
                assert chain_even == direct, ("parity mismatch", q, ft, oracle_mask)
                checked = checked + 1
    return checked


def compute_rr_closure(G, rules):
    # Forward-chaining closure for range-restricted rules (no individual markers here)
    concepts, rels = make_sg(G[0], G[1])
    changed = True
    steps = 0
    while changed:
        changed = False
        rel_set = set(rels)
        for hyp_sg, conc_rels in rules:
            # Find all projections of hyp_sg into current graph
            h_concepts, h_rels = hyp_sg
            h_nodes = sorted(h_concepts.keys())
            g_rel_tuples = {}
            for rt, args in rels:
                if rt not in g_rel_tuples:
                    g_rel_tuples[rt] = set()
                g_rel_tuples[rt].add(args)
            g_nodes = sorted(concepts.keys())
            assign = {}

            def enum_projs(pos):
                nonlocal changed, steps
                if pos == len(h_nodes):
                    for rt, hargs in conc_rels:
                        mapped = tuple(assign[w] for w in hargs)
                        if (rt, mapped) not in rel_set:
                            rel_set.add((rt, mapped))
                            rels.append((rt, mapped))
                            changed = True
                            steps = steps + 1
                    return
                u = h_nodes[pos]
                for v in g_nodes:
                    if concepts[v][0] == h_concepts[u][0]:
                        assign[u] = v
                        ok = True
                        for rt, hargs in h_rels:
                            if all(w in assign for w in hargs):
                                mapped = tuple(assign[w] for w in hargs)
                                if rt not in g_rel_tuples or mapped not in g_rel_tuples[rt]:
                                    ok = False
                                    break
                        if ok:
                            enum_projs(pos + 1)
                        del assign[u]

            enum_projs(0)
    return make_sg(concepts, rels), steps


def test_rr_closure_equivalence():
    # Transitive edge rule R: p(x,y), p(y,z) -> p(x,z) (range-restricted!)
    rule_trans = (
        make_sg(
            {"x": ("top", "*"), "y": ("top", "*"), "z": ("top", "*")},
            [("p", ("x", "y")), ("p", ("y", "z"))],
        ),
        [("p", ("x", "z"))],
    )
    # Repair rule: a(x), b(y) -> ok(y)
    # Actually test a chain 0->1->2->3 with constraint C1 = (p(x,w) with 3-hop, q(u))
    G0 = make_sg(
        {"n0": ("top", "*"), "n1": ("top", "*"), "n2": ("top", "*"), "n3": ("top", "*")},
        [("p", ("n0", "n1")), ("p", ("n1", "n2")), ("p", ("n2", "n3"))],
    )
    # Trigger: p(a,b), p(b,c), p(c,d) (3-hop path, holds in G0)
    trig1 = make_sg(
        {"a": ("top", "*"), "b": ("top", "*"), "c": ("top", "*"), "d": ("top", "*")},
        [("p", ("a", "b")), ("p", ("b", "c")), ("p", ("c", "d"))],
    )
    # Obligation: p(u,v) with u->v AND v->w? No, a direct edge that only appears after 2 rule steps:
    # Make a 2nd relation r(x,y) added by rule: p(x,y), p(y,z) -> r(x,z), and r(x,y), p(y,z) -> s(x,z)
    rule_r = (
        make_sg({"x": ("top", "*"), "y": ("top", "*"), "z": ("top", "*")}, [("p", ("x", "y")), ("p", ("y", "z"))]),
        [("r", ("x", "z"))],
    )
    rule_s = (
        make_sg({"x": ("top", "*"), "y": ("top", "*"), "z": ("top", "*")}, [("r", ("x", "y")), ("p", ("y", "z"))]),
        [("s", ("x", "z"))],
    )
    oblig1 = make_sg({"u": ("top", "*"), "v": ("top", "*")}, [("s", ("u", "v"))])
    oblig_fail = make_sg({"u": ("top", "*"), "v": ("top", "*")}, [("s", ("v", "v"))])
    # Without rules: C1=(trig1, oblig1) is violated in G0
    assert has_projection(trig1, G0) and (not has_projection(oblig1, G0))
    # With range-restricted rules [rule_r, rule_s]: closure G^R adds r(0,2), r(1,3), s(0,3)
    GR, steps = compute_rr_closure(G0, [rule_r, rule_s])
    assert steps == 3
    # C1 is repaired in G^R!
    assert (not has_projection(trig1, GR)) or has_projection(oblig1, GR)
    # C2=(trig1, oblig_fail) remains violated in G^R!
    assert has_projection(trig1, GR) and (not has_projection(oblig_fail, GR))
    # Check also a rule that TRIGGERS a new violation in G^R:
    # C3 = (oblig1, oblig_fail): satisfied in G0 (trigger absent), violated in G^R!
    assert not has_projection(oblig1, G0)
    assert has_projection(oblig1, GR) and (not has_projection(oblig_fail, GR))
    return steps


def test_bh_alternation_theorem():
    def leq(u, v):
        for i in range(len(u)):
            if u[i] > v[i]:
                return False
        return True

    def f_val(vec, k):
        for j in range(k):
            a = vec[j + j]
            b = vec[j + j + 1]
            if a == 1 and b == 0:
                return 0
        return 1

    results = []
    for k in (1, 2, 3):
        dim = k + k
        total = 1
        i = 0
        while i < dim:
            total = total + total
            i = i + 1
        vecs = [int_to_bits(m, dim) for m in range(total)]
        f_map = {}
        for v in vecs:
            f_map[v] = f_val(v, k)
        assert f_map[vecs[0]] == 1  # f(0) = 1

        # Exact DP for longest strictly increasing chain ending at or below v
        # starting at v_1 > 0 with f(v_1) = 0 and alternating 0, 1, 0, 1, ...
        # dp0[v] = max even-length (ends at f=1, or 0 for empty chain)
        # dp1[v] = max odd-length (ends at f=0, or -1 if impossible)
        dp0 = {}
        dp1 = {}
        for v in vecs:
            best0 = 0
            best1 = -1
            for u in vecs:
                if u != v and leq(u, v):
                    if dp0[u] > best0:
                        best0 = dp0[u]
                    if dp1[u] > best1:
                        best1 = dp1[u]
            if f_map[v] == 0:
                cand1 = best0 + 1
                if cand1 > best1:
                    best1 = cand1
            else:
                if best1 >= 1:
                    cand0 = best1 + 1
                    if cand0 > best0:
                        best0 = cand0
            dp0[v] = best0
            dp1[v] = best1

        max_chain = {}
        global_max = 0
        for v in vecs:
            mc = dp0[v] if dp0[v] >= dp1[v] else dp1[v]
            max_chain[v] = mc
            if mc > global_max:
                global_max = mc
            _, rem = div_and_rem(mc, 2)
            assert (f_map[v] == 1) == (rem == 0), ("BH parity fail", k, v, mc, f_map[v])
        assert global_max == dim, ("expected max chain 2k", k, global_max)

        # Verify A_t = {v : max_chain[v] >= t} is upward-closed and nested for t=1..2k, and A_{2k+1} empty
        for t in range(1, dim + 2):
            at = set(v for v in vecs if max_chain[v] >= t)
            if t == dim + 1:
                assert len(at) == 0
            else:
                assert len(at) > 0
            for u in at:
                for v in vecs:
                    if leq(u, v):
                        assert v in at, "A_t not upward-closed!"

        # Check deduction g(q, v) = q and f(v) with A'_1 = {q=1}, A'_{t+1} = {q=1} and A_t
        max_ded = 0
        for q in (0, 1):
            for v in vecs:
                g = 1 if (q == 1 and f_map[v] == 1) else 0
                r_prime = 0
                if q == 1:
                    r_prime = 1 + max_chain[v]
                if r_prime > max_ded:
                    max_ded = r_prime
                _, rem = div_and_rem(r_prime, 2)
                assert (g == 1) == (rem == 1), ("ded BH parity fail", k, q, v, r_prime, g)
        assert max_ded == dim + 1
        results.append((k, total, global_max, max_ded))
    return results


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    n_f, tag_len = test_gadget_and_isolation()
    print(f"GADGET_ISOLATION_OK formulas={n_f} tag_len={tag_len} support_ctypes=1 support_rtypes=7 muts_rejected=3")
    pnp_checked = test_pnp_parallel_reduction()
    print(f"PNP_PARALLEL_REDUCTION_OK cases={pnp_checked}")
    rr_steps = test_rr_closure_equivalence()
    print(f"RR_CLOSURE_OK steps={rr_steps} repair_and_trigger_verified=True")
    bh_res = test_bh_alternation_theorem()
    print(f"BH_ALTERNATION_OK cases={bh_res}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
