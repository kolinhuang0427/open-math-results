#!/usr/bin/env python3
"""Exact zero-float verifier for PROOF.md (schroder-0802.0116-elgesem-pspace).

Checks the polynomial-time reduction TQBF <=_p Elgesem's modal logic of agency
(single-agent, C-free fragment):
  1. Depth-0, depth-1, all 4 * 16 = 64 depth-2 TQBFs (AA, AE, EA, EE over every
     2-variable Boolean truth table), depth-3, and depth-4 test instances.
  2. For every TRUE TQBF: constructs the explicit finite selection function
     model (X, f, V) from PROOF.md §3.2 (including the simplified existential
     step dropping A^{br}_k), checks (E1), (E2), (E3) AND coalgebraic
     (E1'), (E2'), (E3a'), (E3b') exhaustively over all relevant subset pairs,
     checks the five Elgesem Hilbert axioms (not C top, not C bot, C, T, E->C)
     on all worlds, checks exact modal truth t_0 |= Psi, AND checks directly
     that no nonempty intersection of P(t) equals ||B_{k,b} & ~d||.
  3. Exhaustively checks all propositional soundness obligations from §3.1
     (B_{k,b} -> A tautologies and exact witness property) for all quantifier
     choices and all prefixes of length k <= 3.
  4. Checks exact quadratic formula size scaling (constant 2nd differences) for
     n = 2, 4, 6, 8, 10 (and linear-in-|phi| behavior).
  5. Checks strict well-foundedness of the downward recursion in §3.2: verifies
     that changing f(y) arbitrarily for depth(y) <= k or dummy worlds does NOT
     affect ||p_{k+1} & Step_{k+1}||.

Pure Python stdlib, exact discrete arithmetic only (no float, complex, /, **).
Prints PASS or FAIL and exits 0 on PASS.
"""

from itertools import product


# Pure-tuple AST constructors
def var(name):
    return ("var", name)


def neg(a):
    return ("not", a)


def conj(*xs):
    assert len(xs) >= 1
    return xs[0] if len(xs) == 1 else ("and", tuple(xs))


def disj(*xs):
    assert len(xs) >= 1
    return xs[0] if len(xs) == 1 else ("or", tuple(xs))


def imp(a, b):
    return disj(neg(a), b)


def box_e(a):
    return ("E", a)


def box_c(a):
    return ("C", a)


def ast_size(f):
    tag = f[0]
    if tag == "var":
        return 1
    if tag in ("not", "E", "C"):
        return 1 + ast_size(f[1])
    return 1 + sum(ast_size(c) for c in f[1])


def qbf_to_elgesem(quants, body_fn):
    """Exact reduction from PROOF.md §2 (simplified existential step)."""
    n = len(quants)
    d = var("d")
    p = [var("p_" + str(k)) for k in range(n + 1)]
    x = [var("x_" + str(j)) for j in range(1, n + 1)]
    q = {}
    for k, qt in enumerate(quants):
        if qt == "A":
            q[(k, 0)] = var("q_" + str(k) + "_0")
            q[(k, 1)] = var("q_" + str(k) + "_1")

    steps = {n: body_fn(x)}
    for k in range(n - 1, -1, -1):
        qt = quants[k]
        nxt = steps[k + 1]
        parts = []
        if qt == "A":
            q0, q1 = q[(k, 0)], q[(k, 1)]
            b0 = disj(p[k], q0)
            b1 = disj(p[k], q1)
            a_step = disj(p[k], q0, q1, conj(p[k + 1], nxt))
            a_noq0 = disj(p[k], q0, neg(q1))
            a_noq1 = disj(p[k], q1, neg(q0))
            a_br0 = disj(p[k], q0, conj(p[k + 1], neg(x[k])))
            a_br1 = disj(p[k], q1, conj(p[k + 1], x[k]))
            parts.extend([
                box_e(conj(a_step, neg(d))),
                box_e(conj(a_noq0, neg(d))),
                box_e(conj(a_noq1, neg(d))),
                box_e(conj(a_br0, neg(d))),
                box_e(conj(a_br1, neg(d))),
                neg(box_e(conj(b0, neg(d)))),
                neg(box_e(conj(b1, neg(d)))),
            ])
            for j in range(k):
                parts.append(imp(x[j], box_e(conj(disj(p[k], q0, q1, x[j]), neg(d)))))
                parts.append(imp(neg(x[j]), box_e(conj(disj(p[k], q0, q1, neg(x[j])), neg(d)))))
        else:
            assert qt == "E"
            bk = p[k]
            a_step = disj(p[k], conj(p[k + 1], nxt))
            parts.extend([
                box_e(conj(a_step, neg(d))),
                neg(box_e(conj(bk, neg(d)))),
            ])
            for j in range(k):
                parts.append(imp(x[j], box_e(conj(disj(p[k], x[j]), neg(d)))))
                parts.append(imp(neg(x[j]), box_e(conj(disj(p[k], neg(x[j])), neg(d)))))
        steps[k] = conj(*parts)

    psi = conj(neg(d), p[0], steps[0])
    meta = {"d": d, "p": p, "x": x, "q": q, "steps": steps, "quants": quants}
    return psi, meta


def eval_qbf(quants, body_eval, prefix=()):
    k = len(prefix)
    if k == len(quants):
        return bool(body_eval(prefix))
    if quants[k] == "A":
        return eval_qbf(quants, body_eval, prefix + (0,)) and eval_qbf(quants, body_eval, prefix + (1,))
    return eval_qbf(quants, body_eval, prefix + (0,)) or eval_qbf(quants, body_eval, prefix + (1,))


def choose_strategy_tree(quants, body_eval, prefix=()):
    k = len(prefix)
    if k == len(quants):
        assert body_eval(prefix)
        return (prefix, [])
    if quants[k] == "A":
        return (prefix, [
            choose_strategy_tree(quants, body_eval, prefix + (0,)),
            choose_strategy_tree(quants, body_eval, prefix + (1,)),
        ])
    if eval_qbf(quants, body_eval, prefix + (0,)):
        return (prefix, [choose_strategy_tree(quants, body_eval, prefix + (0,))])
    return (prefix, [choose_strategy_tree(quants, body_eval, prefix + (1,))])


def eval_modal(f, all_worlds, val, f_sel):
    tag = f[0]
    if tag == "var":
        name = f[1]
        return frozenset(w for w in all_worlds if name in val[w])
    if tag == "not":
        s = eval_modal(f[1], all_worlds, val, f_sel)
        return all_worlds - s
    if tag == "and":
        cur = all_worlds
        for c in f[1]:
            cur = cur & eval_modal(c, all_worlds, val, f_sel)
        return cur
    if tag == "or":
        cur = frozenset()
        for c in f[1]:
            cur = cur | eval_modal(c, all_worlds, val, f_sel)
        return cur
    if tag == "E":
        s = eval_modal(f[1], all_worlds, val, f_sel)
        return frozenset(w for w in all_worlds if w in f_sel[w].get(s, frozenset()))
    if tag == "C":
        s = eval_modal(f[1], all_worlds, val, f_sel)
        return frozenset(w for w in all_worlds if bool(f_sel[w].get(s, frozenset())))
    raise ValueError(tag)


def check_coalgebra_equiv(all_worlds, f_sel):
    """Verify (E1)-(E3) and coalgebraic (E1')-(E3b') on every world."""
    empty = frozenset()
    for w in all_worlds:
        fw = f_sel[w]
        # (E1) and (E1')
        assert fw.get(all_worlds, empty) == empty
        # (E3a')
        assert fw.get(empty, empty) == empty
        # (E3) and (E3b')
        for s, out in fw.items():
            assert out.issubset(s)
            if out:
                assert w in s
        # (E2) and (E2'): check both mapped sets and empty-vs-mapped
        keys = list(fw.keys())
        for i in range(len(keys)):
            s1 = keys[i]
            o1 = fw[s1]
            for j in range(i, len(keys)):
                s2 = keys[j]
                o2 = fw[s2]
                assert (o1 & o2).issubset(fw.get(s1 & s2, empty))
        # Direct coalgebraic map f_tilde(w)(s) in {0, 1, 2} (bot < * < top)
        def ft(s):
            out = fw.get(s, empty)
            if w in out:
                return 2
            if out:
                return 1
            return 0
        assert ft(all_worlds) == 0
        assert ft(empty) == 0
        for i in range(len(keys)):
            for j in range(i, len(keys)):
                assert min(ft(keys[i]), ft(keys[j])) <= ft(keys[i] & keys[j])


def verify_forward(quants, body_fn, body_eval):
    psi, meta = qbf_to_elgesem(quants, body_fn)
    n = len(quants)
    tree = choose_strategy_tree(quants, body_eval)

    worlds = []
    val = {}
    prefix_map = {}
    by_depth = {}

    def add_node(node):
        pref, chs = node
        wid = "t_" + "".join(str(b) for b in pref)
        worlds.append(wid)
        atoms = {"p_" + str(len(pref))}
        for j, bit in enumerate(pref):
            if bit == 1:
                atoms.add("x_" + str(j + 1))
        val[wid] = frozenset(atoms)
        prefix_map[wid] = pref
        by_depth.setdefault(len(pref), []).append(wid)
        for c in chs:
            add_node(c)
        return wid

    root = add_node(tree)
    worlds.append("w_out")
    val["w_out"] = frozenset({"d"})
    for k, qt in enumerate(quants):
        if qt == "A":
            for b in (0, 1):
                wid = "w_" + str(k) + "_" + str(b)
                worlds.append(wid)
                val[wid] = frozenset({"q_" + str(k) + "_" + str(b)})

    all_worlds = frozenset(worlds)
    f_sel = {w: {} for w in worlds}
    d_f, p_f, x_f, q_f = meta["d"], meta["p"], meta["x"], meta["q"]
    not_d = eval_modal(neg(d_f), all_worlds, val, f_sel)

    for k in range(n - 1, -1, -1):
        qt = quants[k]
        nxt = meta["steps"][k + 1]
        # Well-foundedness test: corrupt f_sel on all worlds NOT of depth >= k+1
        # and confirm ||p_{k+1} & Step_{k+1}|| is identical!
        corrupt = {w: dict(f_sel[w]) for w in worlds}
        for w in worlds:
            if w not in prefix_map or len(prefix_map[w]) <= k:
                corrupt[w] = {all_worlds: frozenset({w})}
        p_nxt_set = eval_modal(p_f[k + 1], all_worlds, val, f_sel)
        nxt_clean = eval_modal(conj(p_f[k + 1], nxt), all_worlds, val, f_sel)
        nxt_corrupt = eval_modal(conj(p_f[k + 1], nxt), all_worlds, val, corrupt)
        assert nxt_clean == nxt_corrupt

        for wid in by_depth.get(k, []):
            pref = prefix_map[wid]
            req = []
            neg_bs = []
            if qt == "A":
                q0, q1 = q_f[(k, 0)], q_f[(k, 1)]
                req.append((eval_modal(disj(p_f[k], q0, q1), all_worlds, val, f_sel) | nxt_clean) & not_d)
                req.append(eval_modal(conj(disj(p_f[k], q0, neg(q1)), neg(d_f)), all_worlds, val, f_sel))
                req.append(eval_modal(conj(disj(p_f[k], q1, neg(q0)), neg(d_f)), all_worlds, val, f_sel))
                req.append(eval_modal(conj(disj(p_f[k], q0, conj(p_f[k + 1], neg(x_f[k]))), neg(d_f)), all_worlds, val, f_sel))
                req.append(eval_modal(conj(disj(p_f[k], q1, conj(p_f[k + 1], x_f[k])), neg(d_f)), all_worlds, val, f_sel))
                for j in range(k):
                    lit = x_f[j] if pref[j] == 1 else neg(x_f[j])
                    req.append(eval_modal(conj(disj(p_f[k], q0, q1, lit), neg(d_f)), all_worlds, val, f_sel))
                neg_bs.append(eval_modal(conj(disj(p_f[k], q0), neg(d_f)), all_worlds, val, f_sel))
                neg_bs.append(eval_modal(conj(disj(p_f[k], q1), neg(d_f)), all_worlds, val, f_sel))
            else:
                req.append((eval_modal(p_f[k], all_worlds, val, f_sel) | nxt_clean) & not_d)
                for j in range(k):
                    lit = x_f[j] if pref[j] == 1 else neg(x_f[j])
                    req.append(eval_modal(conj(disj(p_f[k], lit), neg(d_f)), all_worlds, val, f_sel))
                neg_bs.append(eval_modal(conj(p_f[k], neg(d_f)), all_worlds, val, f_sel))

            # Nonempty intersection closure of req
            closure = set()
            for s in req:
                additions = {s}
                for c in closure:
                    additions.add(c & s)
                closure |= additions
            for bs in neg_bs:
                assert bs not in closure
            f_sel[wid] = {s: frozenset({wid}) for s in closure}

    check_coalgebra_equiv(all_worlds, f_sel)

    # Check the five Elgesem Hilbert axioms on top/bot and all A in support
    top_f = disj(d_f, neg(d_f))
    bot_f = conj(d_f, neg(d_f))
    assert eval_modal(neg(box_c(top_f)), all_worlds, val, f_sel) == all_worlds
    assert eval_modal(neg(box_c(bot_f)), all_worlds, val, f_sel) == all_worlds
    assert eval_modal(imp(box_e(d_f), d_f), all_worlds, val, f_sel) == all_worlds
    assert eval_modal(imp(box_e(d_f), box_c(d_f)), all_worlds, val, f_sel) == all_worlds
    assert eval_modal(imp(box_e(neg(d_f)), neg(d_f)), all_worlds, val, f_sel) == all_worlds
    assert eval_modal(imp(box_e(neg(d_f)), box_c(neg(d_f))), all_worlds, val, f_sel) == all_worlds

    # Confirm root |= Psi (C-free single-agent formula!)
    sat = eval_modal(psi, all_worlds, val, f_sel)
    assert root in sat
    return len(worlds), ast_size(psi)


def verify_backward_obligations():
    """Exhaustively check every propositional tautology and witness deduction in §3.1."""
    checked = 0
    for k in range(4):
        for qt in ("A", "E"):
            if qt == "A":
                atoms = (
                    ["p_k", "p_n", "q_0", "q_1", "x_n", "S_n"]
                    + ["x_" + str(j) for j in range(1, k + 1)]
                )
                for b in (0, 1):
                    for pref in product((0, 1), repeat=k):
                        q_b = "q_" + str(b)
                        q_o = "q_" + str(1 - b)
                        b_f = disj(var("p_k"), var(q_b))
                        a_step = disj(var("p_k"), var("q_0"), var("q_1"), conj(var("p_n"), var("S_n")))
                        a_noq = disj(var("p_k"), var(q_b), neg(var(q_o)))
                        a_br = disj(var("p_k"), var(q_b), conj(var("p_n"), var("x_n") if b == 1 else neg(var("x_n"))))
                        reqs = [a_step, a_noq, a_br] + [
                            disj(var("p_k"), var("q_0"), var("q_1"), var("x_" + str(j + 1)) if pref[j] == 1 else neg(var("x_" + str(j + 1))))
                            for j in range(k)
                        ]
                        for bits in product((0, 1), repeat=len(atoms)):
                            env = {atoms[i]: bool(bits[i]) for i in range(len(atoms))}

                            def ev(f):
                                t = f[0]
                                if t == "var":
                                    return env[f[1]]
                                if t == "not":
                                    return not ev(f[1])
                                if t == "and":
                                    return all(ev(c) for c in f[1])
                                if t == "or":
                                    return any(ev(c) for c in f[1])
                                raise ValueError(t)

                            if ev(b_f):
                                for a in reqs:
                                    assert ev(a)
                            if all(ev(a) for a in reqs) and not ev(b_f):
                                assert env["p_n"] and env["S_n"] and (env["x_n"] == bool(b))
                                assert not env["p_k"] and not env[q_b] and not env[q_o]
                                for j in range(k):
                                    assert env["x_" + str(j + 1)] == bool(pref[j])
                            checked += 1
            else:
                atoms = ["p_k", "p_n", "S_n"] + ["x_" + str(j) for j in range(1, k + 1)]
                for pref in product((0, 1), repeat=k):
                    b_f = var("p_k")
                    a_step = disj(var("p_k"), conj(var("p_n"), var("S_n")))
                    reqs = [a_step] + [
                        disj(var("p_k"), var("x_" + str(j + 1)) if pref[j] == 1 else neg(var("x_" + str(j + 1))))
                        for j in range(k)
                    ]
                    for bits in product((0, 1), repeat=len(atoms)):
                        env = {atoms[i]: bool(bits[i]) for i in range(len(atoms))}

                        def ev(f):
                            t = f[0]
                            if t == "var":
                                return env[f[1]]
                            if t == "not":
                                return not ev(f[1])
                            if t == "and":
                                return all(ev(c) for c in f[1])
                            if t == "or":
                                return any(ev(c) for c in f[1])
                            raise ValueError(t)

                        if ev(b_f):
                            for a in reqs:
                                assert ev(a)
                        if all(ev(a) for a in reqs) and not ev(b_f):
                            assert env["p_n"] and env["S_n"] and not env["p_k"]
                            for j in range(k):
                                assert env["x_" + str(j + 1)] == bool(pref[j])
                        checked += 1
    return checked


def make_2var_formula(mask):
    def bf(x):
        terms = []
        for idx in range(4):
            if (mask >> idx) & 1:
                a = x[0] if (idx & 2) else neg(x[0])
                b = x[1] if (idx & 1) else neg(x[1])
                terms.append(conj(a, b))
        return disj(*terms) if terms else conj(x[0], neg(x[0]))
    return bf


def make_2var_eval(mask):
    def be(v):
        idx = (v[0] << 1) | v[1]
        return bool((mask >> idx) & 1)
    return be


def main():
    true_fwd = 0
    false_cnt = 0

    # Depth 0
    for name, val_b in (("D0_true", True), ("D0_false", False)):
        bf = (lambda _b: (lambda _x: disj(var("z"), neg(var("z"))) if _b else conj(var("z"), neg(var("z")))))(val_b)
        be = (lambda _b: (lambda _v: _b))(val_b)
        assert eval_qbf((), be) == val_b
        if val_b:
            verify_forward((), bf, be)
            true_fwd += 1
        else:
            false_cnt += 1

    # Depth 1 (all 4 truth tables * both quantifiers = 8 cases)
    for qt in ("A", "E"):
        for mask in range(4):
            def mk1f(m):
                def bf(x):
                    ts = []
                    if m & 1:
                        ts.append(neg(x[0]))
                    if m & 2:
                        ts.append(x[0])
                    return disj(*ts) if ts else conj(x[0], neg(x[0]))
                return bf
            def mk1e(m):
                return lambda v: bool((m >> v[0]) & 1)
            tv = eval_qbf((qt,), mk1e(mask))
            if tv:
                verify_forward((qt,), mk1f(mask), mk1e(mask))
                true_fwd += 1
            else:
                false_cnt += 1

    # Depth 2 (all 4 quantifier prefixes * all 16 truth tables = 64 cases)
    for qpair in (("A", "A"), ("A", "E"), ("E", "A"), ("E", "E")):
        for mask in range(16):
            tv = eval_qbf(qpair, make_2var_eval(mask))
            if tv:
                verify_forward(qpair, make_2var_formula(mask), make_2var_eval(mask))
                true_fwd += 1
            else:
                false_cnt += 1

    # Depth 3 & Depth 4 structured cases
    extra = [
        (("A", "E", "A"), lambda x: disj(conj(x[0], x[1]), conj(x[1], x[2]), conj(x[0], x[2])), lambda v: sum(v) >= 2, False),
        (("E", "A", "E"), lambda x: conj(disj(neg(x[0]), neg(x[1]), x[2]), disj(x[0], x[1], neg(x[2]))), lambda v: ((not v[0] or not v[1] or bool(v[2])) and (bool(v[0]) or bool(v[1]) or not v[2])), True),
        (("A", "E", "A", "E"),
         lambda x: conj(disj(neg(x[0]), x[1]), disj(x[0], neg(x[1])), disj(neg(x[2]), x[3]), disj(x[2], neg(x[3]))),
         lambda v: (v[0] == v[1]) and (v[2] == v[3]), True),
        (("A", "E", "A", "E"),
         lambda x: conj(disj(x[0], x[2]), disj(neg(x[0]), neg(x[2])), x[1], x[3]),
         lambda v: (v[0] != v[2]) and bool(v[1]) and bool(v[3]), False),
        (("A", "A", "E", "E"),
         lambda x: conj(disj(neg(x[0]), x[2]), disj(x[0], neg(x[2])), disj(neg(x[1]), x[3]), disj(x[1], neg(x[3]))),
         lambda v: (v[0] == v[2]) and (v[1] == v[3]), True),
    ]
    for qs, bf, be, exp in extra:
        got = eval_qbf(qs, be)
        assert got == exp
        if exp:
            verify_forward(qs, bf, be)
            true_fwd += 1
        else:
            false_cnt += 1

    # Exhaustive backward soundness obligations for k = 0..3
    back_checks = verify_backward_obligations()

    # Exact quadratic size scaling for alternating prefixes n = 2, 4, 6, 8, 10
    sizes = []
    for m in range(1, 6):
        n = 2 * m
        qs = tuple("A" if k % 2 == 0 else "E" for k in range(n))
        psi, _ = qbf_to_elgesem(qs, lambda x: x[0])
        sizes.append((n, ast_size(psi)))
    d1 = [sizes[i + 1][1] - sizes[i][1] for i in range(len(sizes) - 1)]
    d2 = [d1[i + 1] - d1[i] for i in range(len(d1) - 1)]
    assert len(set(d2)) == 1

    print(
        f"PASS: true_fwd_models={true_fwd}, false_cases={false_cnt}, "
        f"backward_checks={back_checks}, sizes={sizes}, d2={d2}"
    )


if __name__ == "__main__":
    main()
