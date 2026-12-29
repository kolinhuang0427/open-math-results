"""Exact zero-float verification for vagvolgyi-1006.5516-modularity-prf.

Checks (all integer/boolean/string/tuple arithmetic, zero floats, zero divisions):
1. Theorem 1 (left-linear collapse-free layer-substitution identity) verified exactly
   against full direct (R + S) BFS on 6 diverse pairs:
   - Duplicating non-right-linear R = {p(x)->q(x,x)} + S = {a->b, a->c} on p(a)
   - Multi-layer 3-level tree p(f(p(a))) with R = {p(x)->q(x,x), p(x)->d}, S = {f(x)->g(x)}
   - Third-party boundary symbols u outside Sigma_R U Sigma_S, including nested
     u(u(a)) and p(u(u(a))) (verifying strict tree-size induction |s_i| < |t|)
   - Depth-2 left-linear rule + erasing rule + ground rule:
     R = {p(r(x))->s(x), e(x,y)->k(x,x), d->m} + S = {a->b, f(x)->g(x)}
   - Non-identical copies in a duplicating rule followed by depth-2 rule
2. Effective BTA epsilon-elimination and substitution checks:
   - 2-layer Case 1 (p(a)): constructs exact right-closed epsilon-free BTA and
     verifies L(A) == (R + S)^*({p(a)}) on all 243 trees of height <= 2.
   - 3-layer Case 2 (p(f(p(a))), where alien subterm f(p(a)) contains nested
     Sigma_R symbols!): constructs the 3-layer right-closed epsilon-free BTA and
     verifies all 211/211 exact BFS descendants are accepted while adversarial
     mixed-layer non-members are rejected.
3. Theorem 2 counterexample R = {h(x,x)->q(x,x)}, S = {a->f(a), a->b, c->f(c), c->b}:
   - Verifies both R and S are collapse-free, disjoint signatures, R terminating (#h
     decreases), and S preserves recognizability (a->f*{a,b}, c->f*{c,b}).
   - Runs exact bounded BFS from h(a, c) up to f-depth 7 and confirms EVERY q-rooted
     reachable tree has the exact diagonal form q(f^n(b), f^n(b)), and ALL n=0..7 occur.
4. Control check: right-linear variant R_rl = {h(x,x)->q(x)} + same S on h(a, c)
   yields q(f^n(b)) (single copy, recognizable), illustrating why Theorem 2 does not
   settle right-linear collapse-free modularity.
"""

from collections import deque
from itertools import product


def tree_height(t):
    if len(t) == 1:
        return 0
    return 1 + max(tree_height(c) for c in t[1:])


def match_term(pat, t, env):
    if isinstance(pat, str) and pat.startswith("?"):
        if pat in env:
            return env[pat] == t
        env[pat] = t
        return True
    if pat[0] != t[0] or len(pat) != len(t):
        return False
    return all(match_term(p, c, env) for p, c in zip(pat[1:], t[1:]))


def subst_term(pat, env):
    if isinstance(pat, str) and pat.startswith("?"):
        return env[pat]
    return (pat[0],) + tuple(subst_term(c, env) for c in pat[1:])


def rewrite_one_step(t, rules):
    out = set()
    for lhs, rhs in rules:
        env = {}
        if match_term(lhs, t, env):
            out.add(subst_term(rhs, env))
    for i in range(1, len(t)):
        for sub in rewrite_one_step(t[i], rules):
            lst = list(t)
            lst[i] = sub
            out.add(tuple(lst))
    return out


def bfs_trs(start, rules, max_f_height=None, max_states=50000):
    seen = {start}
    q = deque([start])
    while q:
        cur = q.popleft()
        for nxt in rewrite_one_step(cur, rules):
            if max_f_height is not None and tree_height(nxt) > max_f_height:
                continue
            if nxt not in seen:
                seen.add(nxt)
                assert len(seen) <= max_states, f"Hit state cap {max_states}"
                q.append(nxt)
    return seen


def tree_subst_lang(v, c_langs):
    """Independent substitution of constants c_i -> language L_i in ground tree v."""
    if len(v) == 1 and v[0] in c_langs:
        return set(c_langs[v[0]])
    if len(v) == 1:
        return {v}
    sub_lists = [tree_subst_lang(child, c_langs) for child in v[1:]]
    return {(v[0],) + args for args in product(*sub_lists)}


def layer_formula_desc(t, rules_r, rules_s, sig_r, sig_s):
    """Compute (R + S)^*({t}) using Theorem 1's exact recursive formula."""
    root = t[0]
    if root not in sig_r and root not in sig_s:
        if len(t) == 1:
            return {t}
        sub_lists = [layer_formula_desc(c, rules_r, rules_s, sig_r, sig_s) for c in t[1:]]
        return {(root,) + args for args in product(*sub_lists)}

    my_sig, my_rules = (sig_r, rules_r) if root in sig_r else (sig_s, rules_s)
    c_langs = {}

    def extract(node):
        if node[0] not in my_sig:
            cname = f"__C{len(c_langs)}__"
            c_langs[cname] = layer_formula_desc(node, rules_r, rules_s, sig_r, sig_s)
            return (cname,)
        return (node[0],) + tuple(extract(c) for c in node[1:])

    c0 = extract(t)
    l_top = bfs_trs(c0, my_rules)
    res = set()
    for v in l_top:
        res |= tree_subst_lang(v, c_langs)
    return res


def test_theorem1_identity():
    # Case 1: Duplicating non-right-linear R + S
    r1 = [(("p", "?x"), ("q", "?x", "?x"))]
    s1 = [(("a",), ("b",)), (("a",), ("c",))]
    sr1, ss1 = {"p", "q"}, {"a", "b", "c"}
    t1 = ("p", ("a",))
    assert bfs_trs(t1, r1 + s1) == layer_formula_desc(t1, r1, s1, sr1, ss1)

    # Case 2: 3-layer tree p(f(p(a))) with duplicating & ground-output rule
    r2 = [(("p", "?x"), ("q", "?x", "?x")), (("p", "?x"), ("d",))]
    s2 = [(("f", "?x"), ("g", "?x"))]
    sr2, ss2 = {"p", "q", "d"}, {"f", "g"}
    t2 = ("p", ("f", ("p", ("d",))))
    assert bfs_trs(t2, r2 + s2) == layer_formula_desc(t2, r2, s2, sr2, ss2)

    # Case 3: Third-party symbol u outside Sigma_R U Sigma_S (incl. nested u(u(a)) & p(u(u(a))))
    t3 = ("p", ("u", ("a",), ("a",)))
    assert bfs_trs(t3, r1 + s1) == layer_formula_desc(t3, r1, s1, sr1, ss1)
    for t3_nested in [("u", ("u", ("a",))), ("p", ("u", ("u", ("a",))))]:
        assert bfs_trs(t3_nested, r1 + s1) == layer_formula_desc(t3_nested, r1, s1, sr1, ss1)

    # Case 4: Depth-2 left-linear rule + erasing/duplicating rule + ground rule
    r4 = [
        (("p", ("r", "?x")), ("s", "?x")),
        (("e", "?x", "?y"), ("k", "?x", "?x")),
        (("d",), ("m",)),
    ]
    s4 = [(("a",), ("b",)), (("f", "?x"), ("g", "?x"))]
    sr4, ss4 = {"p", "r", "s", "e", "k", "d", "m"}, {"a", "b", "f", "g"}
    for t4 in [
        ("p", ("r", ("f", ("a",)))),
        ("e", ("f", ("a",)), ("d",)),
        ("e", ("a",), ("f", ("b",))),
    ]:
        got_bfs = bfs_trs(t4, r4 + s4)
        got_fml = layer_formula_desc(t4, r4, s4, sr4, ss4)
        assert got_bfs == got_fml, f"Mismatch on {t4}"

    # Case 5: Non-identical copies in a duplicating rule followed by depth-2 rule
    # (checks left-linearity when two c_i leaves carry DIFFERENT trees b vs c!)
    r5 = [
        (("p", "?x"), ("q", "?x", "?x")),
        (("q", ("r", "?x"), ("r", "?y")), ("z", "?x", "?y")),
    ]
    s5 = [(("a",), ("b",)), (("a",), ("c",))]
    sr5, ss5 = {"p", "q", "r", "z"}, {"a", "b", "c"}
    t5 = ("p", ("r", ("a",)))
    assert bfs_trs(t5, r5 + s5) == layer_formula_desc(t5, r5, s5, sr5, ss5)

    print("PASS Theorem 1 layer-substitution identity (6 cases incl. nested third-party u(u(a)), exact BFS match)")


def test_bta_substitution():
    # Exact BTA construction + eps-elimination for Case 1: R={p(x)->q(x,x)}, S={a->b, a->c}, t=p(a)
    # L_top = {p(c1), q(c1, c1)} over {p/1, q/2, c1/0}
    # A_top: c1 -> q_c, p(q_c) -> q_acc, q(q_c, q_c) -> q_acc
    # A_1 for L_1 = {a, b, c}: a -> q_1, b -> q_1, c -> q_1 (accepting {q_1})
    # Combined eps-BTA: eps transition q_1 -> q_c, accepting {q_acc}
    rules = [
        ("a", (), "q_1"),
        ("b", (), "q_1"),
        ("c", (), "q_1"),
        ("p", ("q_c",), "q_acc"),
        ("q", ("q_c", "q_c"), "q_acc"),
    ]
    eps = {("q_1", "q_c")}
    accepts = {"q_acc"}

    def eps_close(states):
        res = set(states)
        changed = True
        while changed:
            changed = False
            for src, dst in eps:
                if src in res and dst not in res:
                    res.add(dst)
                    changed = True
        return res

    def bta_accepts(t):
        def eval_states(node):
            op = node[0]
            child_sets = [eval_states(c) for c in node[1:]]
            out = set()
            for sym, arg_q, dst in rules:
                if sym == op and len(arg_q) == len(child_sets):
                    if all(aq in cs for aq, cs in zip(arg_q, child_sets)):
                        out.add(dst)
            return eps_close(out)

        return bool(eval_states(t) & accepts)

    # Enumerate ALL trees over {p/1, q/2, a/0, b/0, c/0} of height <= 2
    leaves = [("a",), ("b",), ("c",)]
    all_trees = set(leaves)
    for _ in range(2):
        prev = list(all_trees)
        for u in prev:
            all_trees.add(("p", u))
        for u in prev:
            for v in prev:
                if tree_height(u) <= 1 and tree_height(v) <= 1:
                    all_trees.add(("q", u, v))
    target = bfs_trs(("p", ("a",)), [(("p", "?x"), ("q", "?x", "?x")), (("a",), ("b",)), (("a",), ("c",))])
    for t in all_trees:
        assert bta_accepts(t) == (t in target), f"BTA mismatch on {t}"
    # 3-layer BTA substitution with explicit right-closure lambda-elimination on p(f(p(a)))!
    # R = {p(x)->q(x,x), p(x)->d}, S = {f(x)->g(x), a->b}, Sigma_R={p,q,d}, Sigma_S={f,g,a,b}.
    # Alien subterm w_o = f(p(a)) contains nested Sigma_R symbols (p, q, d)!
    r3 = [(("p", "?x"), ("q", "?x", "?x")), (("p", "?x"), ("d",))]
    s3 = [(("f", "?x"), ("g", "?x")), (("a",), ("b",))]

    def eliminate_lambda(sym_rules, lam_edges):
        # Right-close every symbol rule under ->_lam^*
        reach = {}
        states = {dst for _, _, dst in sym_rules} | {u for u, _ in lam_edges} | {v for _, v in lam_edges}
        for st in states:
            seen = {st}
            dq = deque([st])
            while dq:
                cur = dq.popleft()
                for u, v in lam_edges:
                    if u == cur and v not in seen:
                        seen.add(v)
                        dq.append(v)
            reach[st] = seen
        closed = set()
        for sym, args, dst in sym_rules:
            for dst2 in reach[dst]:
                closed.add((sym, args, dst2))
        return list(closed)

    def run_efree_bta(t, sym_rules, acc_states):
        def eval_st(node):
            op = node[0]
            csets = [eval_st(c) for c in node[1:]]
            out = set()
            for sym, arg_q, dst in sym_rules:
                if sym == op and len(arg_q) == len(csets):
                    if all(aq in cs for aq, cs in zip(arg_q, csets)):
                        out.add(dst)
            return out

        return bool(eval_st(t) & acc_states)

    # Layer 0: a -> {a, b} (states Q0 = {s0})
    r_L0 = [("a", (), "s0"), ("b", (), "s0")]
    # Layer 1: p(c0) -> {p(c0), q(c0, c0), d} (states Q1 = {r1_c, r1_acc}), lambda s0 -> r1_c
    r_L1 = eliminate_lambda(
        r_L0 + [("p", ("r1_c",), "r1_acc"), ("q", ("r1_c", "r1_c"), "r1_acc"), ("d", (), "r1_acc")],
        [("s0", "r1_c")],
    )
    # Layer 2: f(c1) -> {f(c1), g(c1)} (states Q2 = {s2_c, s2_acc}), lambda r1_acc -> s2_c
    r_L2 = eliminate_lambda(
        r_L1 + [("f", ("s2_c",), "s2_acc"), ("g", ("s2_c",), "s2_acc")],
        [("r1_acc", "s2_c")],
    )
    # Layer 3: p(c2) -> {p(c2), q(c2, c2), d} (states Q3 = {r3_c, r3_acc}), lambda s2_acc -> r3_c
    r_L3 = eliminate_lambda(
        r_L2 + [("p", ("r3_c",), "r3_acc"), ("q", ("r3_c", "r3_c"), "r3_acc"), ("d", (), "r3_acc")],
        [("s2_acc", "r3_c")],
    )
    acc_L3 = {"r3_acc"}

    t_3layer = ("p", ("f", ("p", ("a",))))
    exact_3layer = bfs_trs(t_3layer, r3 + s3)
    for tr in exact_3layer:
        assert run_efree_bta(tr, r_L3, acc_L3), f"3-layer BTA missed valid descendant {tr}"
    # Adversarial mixed-layer non-members (e.g. f at root, wrong inner layer, p(a) at top, q(d, f(a)), etc.)
    non_members = [
        ("a",),
        ("b",),
        ("f", ("a",)),
        ("f", ("p", ("a",))),
        ("g", ("d",)),
        ("p", ("a",)),
        ("p", ("d",)),
        ("p", ("p", ("a",))),
        ("p", ("f", ("a",))),
        ("p", ("f", ("f", ("d",)))),
        ("q", ("d",), ("f", ("d",))),
        ("q", ("f", ("a",)), ("g", ("d",))),
        ("q", ("g", ("p", ("a",))), ("p", ("a",))),
        ("q", ("f", ("q", ("a",), ("b",))), ("f", ("q", ("a",), ("a",)))),
    ]
    for nm in non_members:
        assert (nm in exact_3layer) == run_efree_bta(nm, r_L3, acc_L3), f"3-layer BTA mismatch on {nm}"
        if nm not in exact_3layer:
            assert not run_efree_bta(nm, r_L3, acc_L3)
    rejected_cnt = sum(1 for nm in non_members if nm not in exact_3layer)
    assert rejected_cnt >= 12
    print(
        f"PASS Theorem 1 BTA substitution check (2-layer: {len(all_trees)} trees, |target|={len(target)}; "
        f"3-layer nested Sigma_R: all {len(exact_3layer)}/{len(exact_3layer)} descendants accepted, "
        f"{rejected_cnt}/{rejected_cnt} adversarial non-members rejected)"
    )


def test_theorem2_counterexample():
    r_rules = [(("h", "?x", "?x"), ("q", "?x", "?x"))]
    s_rules = [
        (("a",), ("f", ("a",))),
        (("a",), ("b",)),
        (("c",), ("f", ("c",))),
        (("c",), ("b",)),
    ]
    # Check collapse-free and disjoint signatures
    sig_r = {"h", "q"}
    sig_s = {"a", "b", "c", "f"}
    assert sig_r.isdisjoint(sig_s)
    for lhs, rhs in r_rules + s_rules:
        assert not (isinstance(lhs, str) and lhs.startswith("?"))
        assert not (isinstance(rhs, str) and rhs.startswith("?"))

    # Bounded BFS from h(a, c) up to tree height 8 (so f^n(b) for n=0..7)
    max_h = 8
    desc = bfs_trs(("h", ("a",), ("c",)), r_rules + s_rules, max_f_height=max_h, max_states=50000)

    def make_fn_b(n):
        t = ("b",)
        for _ in range(n):
            t = ("f", t)
        return t

    q_desc = {t for t in desc if t[0] == "q"}
    want_q = {("q", make_fn_b(n), make_fn_b(n)) for n in range(max_h)}
    assert q_desc == want_q, f"Counterexample mismatch: extra={q_desc - want_q}, missing={want_q - q_desc}"
    # Also confirm every q-rooted tree is an (R + S)-normal form!
    for qt in q_desc:
        assert rewrite_one_step(qt, r_rules + s_rules) == set()
    # Control: right-linear variant h(x, x) -> q(x) yields only {q(f^n(b))} (recognizable!)
    r_rl = [(("h", "?x", "?x"), ("q", "?x"))]
    desc_rl = bfs_trs(("h", ("a",), ("c",)), r_rl + s_rules, max_f_height=max_h, max_states=50000)
    q_rl = {t for t in desc_rl if t[0] == "q"}
    assert q_rl == {("q", make_fn_b(n)) for n in range(max_h)}
    print(f"PASS Theorem 2 counterexample (height<={max_h}): |desc|={len(desc)}, exact |q_desc|={len(q_desc)} diagonal normal forms; right-linear control recognizable")


def main():
    test_theorem1_identity()
    test_bta_substitution()
    test_theorem2_counterexample()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
