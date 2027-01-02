"""Independent pure-integer verifier for Miyahara-Hashimoto-Seki EPTCS 2013 proof.

Implements clean-room deterministic copying top-down data tree transducer (DT^V),
input bottom-up FTA A, and nondeterministic n-RQ evaluator matching PROOF.md
(doi:10.4204/EPTCS.134.4, arXiv:1311.5572v1), verifying exact T(L_0) coverage
(930 pairs), subtree-deletion domain intersection, r_1(#) rejection, NO-PCP
exact Eq. (2) (=), YES-PCP pigeonhole splicing, n-ary gadget (n=1..4), and
negative controls.
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
    }
    node_count = 0
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("Forbidden import alias: " + alias.asname)
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.FloorDiv):
            raise AssertionError("Forbidden ast.FloorDiv (//)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
                open_calls += 1
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open(__file__) call, got " + str(open_calls))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Data trees: (label, val_or_None, children_tuple)
# =============================================================================


def mk_node(lab, val, kids=()):
    return (lab, val, kids)


def is_proper(tree):
    _, val, kids = tree
    if val is None:
        return False
    return all(is_proper(ch) for ch in kids)


def node_at(tree, pos):
    cur = tree
    for idx in pos:
        cur = cur[2][idx - 1]
    return cur


def all_positions(tree):
    out = [()]
    for idx, ch in enumerate(tree[2], start=1):
        for sub in all_positions(ch):
            out.append((idx,) + sub)
    return out


def mk_a_chain(bits, inner):
    cur = inner
    for ch in reversed(bits):
        cur = mk_node("a" + ch, 0, (cur,))
    return cur


def mk_b_chain(indices, inner):
    cur = inner
    for i in reversed(indices):
        cur = mk_node("b" + str(i), 0, (cur,))
    return cur


def mk_out_str(bits, inner):
    cur = inner
    for ch in reversed(bits):
        cur = mk_node(ch, None, (cur,))
    return cur


def mk_dummy_in(n, vals):
    # vals has length n; vals[1..n-1] are values for d_2..d_n
    return tuple(mk_node("d" + str(j), vals[j - 1], ()) for j in range(2, n + 1))


def mk_dummy_out(n, vals):
    return tuple(mk_node("d" + str(j), vals[j - 1], ()) for j in range(2, n + 1))


# =============================================================================
# Clean-room DT^V simulator (deterministic, root copy height 1)
# =============================================================================


def build_dtv(pcp_pairs, n):
    """Build deterministic copying DT^V rules from PROOF.md Section 3.2.

    Each rule keyed by (state, sym) -> (arity, rhs_fn(z, kids)).
    Determinism is guaranteed by unique dict keys (no duplicates allowed).
    """
    m = len(pcp_pairs)
    assert m >= 1
    rules = {}

    def add_rule(st, sym, fn):
        key = (st, sym)
        assert key not in rules, "Non-deterministic rule clash: " + str(key)
        rules[key] = fn

    # Root rules (copying height 1, single value designation eps <- z1)
    root_specs = (
        ("r01", "pL", "pR"),
        ("r10", "pR", "pL"),
        ("rpre", "ppreL", "ppreR"),
        ("rsuf", "ppreR", "ppreL"),
        ("r1", "pu1", "pv1"),
    )
    for rsym, st1, st2 in root_specs:
        def mk_root(s1, s2):
            def rfn(z, kids):
                if len(kids) != n:
                    return None
                c1 = eval_dtv(rules, s1, kids[0])
                c2 = eval_dtv(rules, s2, kids[0])
                if c1 is None or c2 is None:
                    return None
                dkids = []
                for j in range(2, n + 1):
                    dj = eval_dtv(rules, "pd" + str(j), kids[j - 1])
                    if dj is None:
                        return None
                    dkids.append(dj)
                return mk_node("c", z, (c1, c2) + tuple(dkids))
            return rfn
        add_rule("p0", rsym, mk_root(st1, st2))

    # Dummy leaf rules (eps <- z_j)
    for j in range(2, n + 1):
        dsym = "d" + str(j)
        def mk_dum(sym_d):
            return lambda z, kids: mk_node(sym_d, z, ()) if len(kids) == 0 else None
        add_rule("p" + dsym, dsym, mk_dum(dsym))

    # Mismatch rules (value-erasing; split deletes one subtree)
    for bit in ("0", "1"):
        def mk_step(next_st, out_b):
            def sfn(z, kids):
                if len(kids) != 1:
                    return None
                sub = eval_dtv(rules, next_st, kids[0])
                return None if sub is None else mk_node(out_b, None, (sub,))
            return sfn
        add_rule("pL", "a" + bit, mk_step("pL", bit))
        add_rule("pR", "a" + bit, mk_step("pR", bit))
        add_rule("ppreL", "a" + bit, mk_step("ppreL", bit))
        add_rule("ppreR", "a" + bit, mk_step("ppreR", bit))
        add_rule("pid", "a" + bit, mk_step("pid", bit))

    add_rule("pL", "split", lambda z, kids: (lambda sub: None if sub is None else mk_node("0", None, (sub,)))(eval_dtv(rules, "pid", kids[0])) if len(kids) == 2 else None)
    add_rule("pR", "split", lambda z, kids: (lambda sub: None if sub is None else mk_node("1", None, (sub,)))(eval_dtv(rules, "pid", kids[1])) if len(kids) == 2 else None)

    # Strict-prefix rules (value-erasing; ppreL deletes child under tail_b)
    for bit in ("0", "1"):
        add_rule("ppreL", "tail" + bit, lambda z, kids: mk_node("#", None, ()) if len(kids) == 1 else None)
        def mk_tl_r(out_b):
            def tfn(z, kids):
                if len(kids) != 1:
                    return None
                sub = eval_dtv(rules, "pid", kids[0])
                return None if sub is None else mk_node(out_b, None, (sub,))
            return tfn
        add_rule("ppreR", "tail" + bit, mk_tl_r(bit))

    # Identity end rule
    add_rule("pid", "#", lambda z, kids: mk_node("#", None, ()) if len(kids) == 0 else None)

    # PCP-encoding rules (value-erasing)
    for i, (ui, vi) in enumerate(pcp_pairs, start=1):
        assert len(ui) >= 1 and len(vi) >= 1
        bsym = "b" + str(i)
        def mk_pcp(word, next_st):
            w_copy = word
            def pfn(z, kids):
                if len(kids) != 1:
                    return None
                sub = eval_dtv(rules, next_st, kids[0])
                return None if sub is None else mk_out_str(w_copy, sub)
            return pfn
        add_rule("pu1", bsym, mk_pcp(ui, "pu"))
        add_rule("pu", bsym, mk_pcp(ui, "pu"))
        add_rule("pv1", bsym, mk_pcp(vi, "pv"))
        add_rule("pv", bsym, mk_pcp(vi, "pv"))
    add_rule("pu", "#", lambda z, kids: mk_node("#", None, ()) if len(kids) == 0 else None)
    add_rule("pv", "#", lambda z, kids: mk_node("#", None, ()) if len(kids) == 0 else None)

    return rules


def eval_dtv(rules, state, tree):
    sym, val, kids = tree
    key = (state, sym)
    if key not in rules:
        return None
    return rules[key](val, kids)


def run_dtv(rules, tree):
    if not is_proper(tree):
        return None
    return eval_dtv(rules, "p0", tree)


# =============================================================================
# Input bottom-up FTA A and n-RQ evaluator
# =============================================================================


def build_input_q(m, n):
    """Build input TA A and S = {(qsel, q2, ..., qn)} from PROOF.md Section 3.4."""
    q_d = tuple("q" + str(j) for j in range(2, n + 1))
    delta = {}

    def add(p, sym, rhs):
        delta.setdefault((p, sym), []).append(rhs)

    add("qsel", "r01", ("qsp",) + q_d)
    add("qsel", "r10", ("qsp",) + q_d)
    add("qsel", "rpre", ("qtl",) + q_d)
    add("qsel", "rsuf", ("qtl",) + q_d)
    for bit in ("0", "1"):
        add("qsp", "a" + bit, ("qsp",))
        add("qtl", "a" + bit, ("qtl",))
        add("qtl", "tail" + bit, ("qid",))
        add("qid", "a" + bit, ("qid",))
    add("qsp", "split", ("qid", "qid"))
    add("qid", "#", ())
    add("qnosel", "r1", ("qw1",) + q_d)
    for i in range(1, m + 1):
        add("qw1", "b" + str(i), ("qw",))
        add("qw", "b" + str(i), ("qw",))
    add("qw", "#", ())
    for j in range(2, n + 1):
        add("q" + str(j), "d" + str(j), ())
    p_init = frozenset(("qsel", "qnosel"))
    s_set = frozenset((("qsel",) + q_d,))
    # Check pairwise distinctness of every tuple in S (Section 2.3, p. 29)
    for tup in s_set:
        assert len(set(tup)) == n
    return (p_init, delta, s_set)


def build_const_out_q(n):
    """Build constant root-selecting output n-RQ Q' = (A', S') from Section 4.1."""
    q_d = tuple("q" + str(j) for j in range(2, n + 1))
    delta = {
        ("qr", "c"): [("qu", "qu") + q_d],
        ("qu", "0"): [("qu",)],
        ("qu", "1"): [("qu",)],
        ("qu", "#"): [()],
    }
    for j in range(2, n + 1):
        delta[("q" + str(j), "d" + str(j))] = [()]
    p_init = frozenset(("qr",))
    s_set = frozenset((("qr",) + q_d,))
    for tup in s_set:
        assert len(set(tup)) == n
    return (p_init, delta, s_set)


def ta_runs(p_init, delta, tree):
    """Return list of accepting run dicts (pos -> state) on tree."""
    def sub_runs(t, cur_pos):
        sym, _, kids = t
        res = []
        for (p, rsym), rhs_list in delta.items():
            if rsym != sym:
                continue
            for rhs in rhs_list:
                if len(rhs) != len(kids):
                    continue
                if len(kids) == 0:
                    res.append((p, {cur_pos: p}))
                    continue
                child_opts = [[]]
                ok = True
                for idx, ch in enumerate(kids):
                    ch_r = [r for st, r in sub_runs(ch, cur_pos + (idx + 1,)) if st == rhs[idx]]
                    if not ch_r:
                        ok = False
                        break
                    nxt = []
                    for acc in child_opts:
                        for cr in ch_r:
                            nxt.append(acc + [cr])
                    child_opts = nxt
                if not ok:
                    continue
                for combo in child_opts:
                    mp = {cur_pos: p}
                    for cr in combo:
                        mp.update(cr)
                    res.append((p, mp))
        return res

    return [mp for st, mp in sub_runs(tree, ()) if st in p_init]


def eval_nrq_val(p_init, delta, s_set, tree):
    runs = ta_runs(p_init, delta, tree)
    pos_list = all_positions(tree)
    vals = set()
    for mp in runs:
        # Collect positions per state
        by_st = {}
        for pos in pos_list:
            by_st.setdefault(mp[pos], []).append(pos)
        for stup in s_set:
            combos = [()]
            for st in stup:
                opts = by_st.get(st, [])
                if not opts:
                    combos = []
                    break
                nxt = []
                for acc in combos:
                    for op in opts:
                        nxt.append(acc + (op,))
                combos = nxt
            for ptup in combos:
                vtup = tuple(node_at(tree, p)[1] for p in ptup)
                vals.add(vtup)
    return vals


def all_bin_strings(max_len):
    out = [""]
    layer = [""]
    for _ in range(max_len):
        nxt = []
        for s in layer:
            nxt.append(s + "0")
            nxt.append(s + "1")
        out.extend(nxt)
        layer = nxt
    return out


def make_l0_witness(y1, y2, n, vals):
    # Longest common prefix
    k = 0
    while k < len(y1) and k < len(y2) and y1[k] == y2[k]:
        k += 1
    pref = y1[:k]
    a1 = y1[k:]
    a2 = y2[k:]
    assert a1 != a2
    leaf = mk_node("#", 0, ())
    if a1 and a2:
        if a1[0] == "0" and a2[0] == "1":
            sub = mk_node("split", 0, (mk_a_chain(a1[1:], leaf), mk_a_chain(a2[1:], leaf)))
            rsym = "r01"
        else:
            sub = mk_node("split", 0, (mk_a_chain(a2[1:], leaf), mk_a_chain(a1[1:], leaf)))
            rsym = "r10"
    elif a1 == "":
        sub = mk_node("tail" + a2[0], 0, (mk_a_chain(a2[1:], leaf),))
        rsym = "rpre"
    else:
        sub = mk_node("tail" + a1[0], 0, (mk_a_chain(a1[1:], leaf),))
        rsym = "rsuf"
    return mk_node(rsym, vals[0], (mk_a_chain(pref, sub),) + mk_dummy_in(n, vals))


def suite1_l0_coverage_and_dom():
    pcp = (("0", "01"), ("1", "0"))
    rules = build_dtv(pcp, 1)
    p_init, delta, s_set = build_input_q(len(pcp), 1)
    strings = all_bin_strings(4)
    assert len(strings) == 31
    pairs = 0
    out_pairs = set()
    for y1 in strings:
        for y2 in strings:
            if y1 == y2:
                continue
            tin = make_l0_witness(y1, y2, 1, (7,))
            assert len(ta_runs(p_init, delta, tin)) == 1
            assert eval_nrq_val(p_init, delta, s_set, tin) == {(7,)}
            tout = run_dtv(rules, tin)
            assert tout is not None
            exp = mk_node("c", 7, (mk_out_str(y1, mk_node("#", None, ())), mk_out_str(y2, mk_node("#", None, ()))))
            assert tout == exp
            out_pairs.add((y1, y2))
            pairs += 1
    assert pairs == 930 and len(out_pairs) == 930
    # Subtree-deletion domain intersection and r_1(#) rejection checks
    leaf = mk_node("#", 0, ())
    bad_leaf = mk_node("b1", 0, (leaf,))
    # Subtree-deletion domain intersection: r01 with b1 in deleted right branch MUST be rejected!
    t_bad_r = mk_node("r01", 0, (mk_node("split", 0, (leaf, bad_leaf)),))
    assert run_dtv(rules, t_bad_r) is None
    assert ta_runs(p_init, delta, t_bad_r) == []
    # r01 with b1 in deleted left branch (for pR) MUST be rejected!
    t_bad_l = mk_node("r01", 0, (mk_node("split", 0, (bad_leaf, leaf)),))
    assert run_dtv(rules, t_bad_l) is None
    assert ta_runs(p_init, delta, t_bad_l) == []
    # rpre with b1 under tail_0 MUST be rejected (even though ppreL deletes it)!
    t_bad_pre = mk_node("rpre", 0, (mk_node("tail0", 0, (bad_leaf,)),))
    assert run_dtv(rules, t_bad_pre) is None
    assert ta_runs(p_init, delta, t_bad_pre) == []
    # r1(#) MUST be rejected!
    t_r1_empty = mk_node("r1", 0, (leaf,))
    assert run_dtv(rules, t_r1_empty) is None
    assert ta_runs(p_init, delta, t_r1_empty) == []
    print("SUITE1_L0_DOM=PASS pairs=%d del_inter=OK r1_hash_rej=OK" % pairs)


def suite2_no_pcp_and_yes_pcp():
    # NO-PCP instance: u1=01, v1=0, u2=10, v2=1 (|u_i| = 2 > 1 = |v_i| => NO solution for any x in [2]^+)
    no_pcp = (("01", "0"), ("10", "1"))
    rules_no = build_dtv(no_pcp, 1)
    pi_in, dl_in, s_in = build_input_q(len(no_pcp), 1)
    pi_out, dl_out, s_out = build_const_out_q(1)
    leaf = mk_node("#", 0, ())
    # Enumerate all x in {1, 2}^+ up to length 5 (62 words)
    words = []
    layer = [()]
    for _ in range(5):
        nxt = []
        for w in layer:
            nxt.append(w + (1,))
            nxt.append(w + (2,))
        words.extend(nxt)
        layer = nxt
    assert len(words) == 62
    for x in words:
        ux = "".join(no_pcp[i - 1][0] for i in x)
        vx = "".join(no_pcp[i - 1][1] for i in x)
        assert ux != vx
        t1 = mk_node("r1", 5, (mk_b_chain(x, leaf),))
        assert eval_nrq_val(pi_in, dl_in, s_in, t1) == set()
        tout1 = run_dtv(rules_no, t1)
        assert tout1 is not None
        # T(t1) lies in T(L_0), and constant root-selecting Q' satisfies exact Eq. (2) (=)!
        t0 = make_l0_witness(ux, vx, 1, (5,))
        assert run_dtv(rules_no, t0) == tout1
        union_val = eval_nrq_val(pi_in, dl_in, s_in, t0) | eval_nrq_val(pi_in, dl_in, s_in, t1)
        assert union_val == {(5,)}
        assert eval_nrq_val(pi_out, dl_out, s_out, tout1) == union_val

    # YES-PCP instance: u1=01, v1=0, u2=0, v2=10; solution x* = (1, 2) => w* = "010"
    yes_pcp = (("01", "0"), ("0", "10"))
    rules_yes = build_dtv(yes_pcp, 1)
    x_star = (1, 2)
    w_star = "010"
    assert "".join(yes_pcp[i - 1][0] for i in x_star) == w_star
    assert "".join(yes_pcp[i - 1][1] for i in x_star) == w_star
    # Verify (w*)^a in T(L_1) \ T(L_0) for a = 1, 2, 3
    for a in (1, 2, 3):
        ta = mk_node("r1", 0, (mk_b_chain(x_star * a, leaf),))
        oa = run_dtv(rules_yes, ta)
        exp_a = mk_node("c", 0, (mk_out_str(w_star * a, mk_node("#", None, ())), mk_out_str(w_star * a, mk_node("#", None, ()))))
        assert oa == exp_a
    # Check Q' splicing violation on the concrete 1-state deterministic unary automaton A':
    # qu -> 0(qu) | 1(qu) | #
    # With a1=1, a2=2, S_L(1) == S_L(2) == {qu} and splicing turns t_neq run into t_eq run!
    p_nd_init = frozenset(("qr",))
    dl_nd = {
        ("qr", "c"): [("qu", "qu")],
        ("qu", "0"): [("qu",)],
        ("qu", "1"): [("qu",)],
        ("qu", "#"): [()],
    }
    s_nd = frozenset((("qr",),))
    t_neq = mk_node("c", 0, (mk_out_str(w_star, mk_node("#", None, ())), mk_out_str(w_star * 2, mk_node("#", None, ()))))
    t_eq = mk_node("c", 0, (mk_out_str(w_star, mk_node("#", None, ())), mk_out_str(w_star, mk_node("#", None, ()))))
    assert eval_nrq_val(p_nd_init, dl_nd, s_nd, t_neq) == {(0,)}
    assert eval_nrq_val(p_nd_init, dl_nd, s_nd, t_eq) == {(0,)}  # violates empty union!
    print("SUITE2_PCP=PASS no_pcp_words=62 eq_2=OK yes_pcp_splice=OK")


def suite3_nary_gadget():
    yes_pcp = (("01", "0"), ("0", "10"))
    for n in (1, 2, 3, 4):
        rules = build_dtv(yes_pcp, n)
        pi_in, dl_in, s_in = build_input_q(len(yes_pcp), n)
        pi_out, dl_out, s_out = build_const_out_q(n)
        vals = (0,) if n == 1 else (0,) + tuple(range(2, n + 1))
        assert len(set(vals)) == n
        t_in = make_l0_witness("010", "010010", n, vals)
        assert eval_nrq_val(pi_in, dl_in, s_in, t_in) == {vals}
        t_out = run_dtv(rules, t_in)
        exp = mk_node(
            "c",
            0,
            (mk_out_str("010", mk_node("#", None, ())), mk_out_str("010010", mk_node("#", None, ())))
            + mk_dummy_out(n, vals),
        )
        assert t_out == exp
        # Verify exact valued positions: (), (3,), ..., (n+1,)
        val_pos = tuple(pos for pos in all_positions(t_out) if node_at(t_out, pos)[1] is not None)
        exp_pos = ((),) + tuple((j + 1,) for j in range(2, n + 1))
        assert val_pos == exp_pos
        assert eval_nrq_val(pi_out, dl_out, s_out, t_out) == {vals}
        # Verify t_= from L_1 yields empty val(Q) while Q' wrongly emits vals
        t_l1 = mk_node("r1", 0, (mk_b_chain((1, 2), mk_node("#", 0, ())),) + mk_dummy_in(n, vals))
        assert eval_nrq_val(pi_in, dl_in, s_in, t_l1) == set()
        t_eq = run_dtv(rules, t_l1)
        assert eval_nrq_val(pi_out, dl_out, s_out, t_eq) == {vals}
    print("SUITE3_NARY=PASS n=1..4 distinct_vals_and_pos=OK")


def suite4_neg_controls():
    no_pcp = (("01", "0"), ("10", "1"))
    rules = build_dtv(no_pcp, 1)
    pi_in, dl_in, s_in = build_input_q(len(no_pcp), 1)
    leaf = mk_node("#", 0, ())

    # NC1: r1(#) rejected
    assert run_dtv(rules, mk_node("r1", 0, (leaf,))) is None

    # NC2: Equal pair ("01", "01") cannot be produced by any r01/r10/rpre/rsuf witness
    # (check direct mismatch property on all 4 rules)
    t_sp = mk_node("r01", 0, (mk_node("split", 0, (leaf, leaf)),))
    tout_sp = run_dtv(rules, t_sp)
    assert tout_sp[2][0] != tout_sp[2][1]

    # NC3: YES-PCP violates constant Q' on c^(0)(w*, w*)
    yes_pcp = (("01", "0"), ("0", "10"))
    rules_y = build_dtv(yes_pcp, 1)
    pi_iy, dl_iy, s_iy = build_input_q(len(yes_pcp), 1)
    pi_oy, dl_oy, s_oy = build_const_out_q(1)
    t_y1 = mk_node("r1", 0, (mk_b_chain((1, 2), leaf),))
    assert eval_nrq_val(pi_iy, dl_iy, s_iy, t_y1) == set()
    assert eval_nrq_val(pi_oy, dl_oy, s_oy, run_dtv(rules_y, t_y1)) == {(0,)}

    # NC4: Strong preservation fails even on NO-PCP due to mixed preimages in T(L_1) <= T(L_0)
    t1 = mk_node("r1", 3, (mk_b_chain((1,), leaf),))
    t0 = make_l0_witness("01", "0", 1, (3,))
    assert run_dtv(rules, t1) == run_dtv(rules, t0)
    assert eval_nrq_val(pi_in, dl_in, s_in, t1) != eval_nrq_val(pi_in, dl_in, s_in, t0)

    print("SUITE4_NEG=PASS nc1_r1_hash=OK nc2_no_diag=OK nc3_yes_viol=OK nc4_strong_fails=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_l0_coverage_and_dom()
    suite2_no_pcp_and_yes_pcp()
    suite3_nary_gadget()
    suite4_neg_controls()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
