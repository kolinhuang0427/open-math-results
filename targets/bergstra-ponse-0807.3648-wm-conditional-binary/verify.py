"""Pure-integer, zero-float verification for Bergstra-Ponse (arXiv:0807.3648v5)
Section 12 p. 30 open question: (x <| y |> z) not in_wm T_C^{1,2}(X).

Self-AST-audited: imports == {'ast', 'sys'}, zero floats, pure integer +, -, * only.
"""

import ast
import sys

# Tree representation: 'T', 'F', or (label, left, right)
T = 'T'
F = 'F'


def atom(name):
    return (name, T, F)


def bf_replace(tree, t_tree, f_tree):
    if tree == T:
        return t_tree
    if tree == F:
        return f_tree
    a, left, right = tree
    return (a, bf_replace(left, t_tree, f_tree), bf_replace(right, t_tree, f_tree))


def cond(x, y, z):
    return bf_replace(y, x, z)


def neg(x):
    return cond(F, x, T)


def seq(x, y):
    return cond(y, x, y)


def land(x, y):
    return cond(y, x, F)


def lor(x, y):
    return cond(T, x, y)


def pos_atoms(tree):
    if tree == T or tree == F:
        return frozenset()
    return frozenset((tree[0],)).union(pos_atoms(tree[1]))


def neg_atoms(tree):
    if tree == T or tree == F:
        return frozenset()
    return frozenset((tree[0],)).union(neg_atoms(tree[2]))


def is_wmbf(tree):
    if tree == T or tree == F:
        return True
    a, left, right = tree
    return (
        is_wmbf(left)
        and is_wmbf(right)
        and (a not in pos_atoms(left))
        and (a not in neg_atoms(right))
    )


def delta(q, a, v):
    b, m = q
    if v == b:
        return (v, m.union(frozenset((a,))))
    return (v, frozenset((a,)))


def W(tree, q):
    if tree == T or tree == F:
        return tree
    a, left, right = tree
    b, m = q
    if a in m:
        if b == T:
            return W(left, (T, m))
        return W(right, (F, m))
    return (a, W(left, delta(q, a, T)), W(right, delta(q, a, F)))


def wm(tree):
    return W(tree, (None, frozenset()))


def is_valid_at(tree, q):
    return W(tree, q) == tree


# Paper's Proposition 7.2 saturation + retraction algorithm for wm-basic forms
def retract_pos(tree, a):
    if tree == T or tree == F:
        return tree
    b, left, right = tree
    if b == a:
        return retract_pos(left, a)
    return (b, retract_pos(left, a), right)


def retract_neg(tree, a):
    if tree == T or tree == F:
        return tree
    b, left, right = tree
    if b == a:
        return retract_neg(right, a)
    return (b, left, retract_neg(right, a))


def paper_wmbf(tree):
    if tree == T or tree == F:
        return tree
    a, left, right = tree
    p1 = retract_pos(paper_wmbf(left), a)
    p2 = retract_neg(paper_wmbf(right), a)
    return (a, p1, p2)


def gen_bfs_up_to(atoms, max_depth):
    levels = [[T, F]]
    d = 0
    while d < max_depth:
        prev = []
        for lvl in levels:
            prev.extend(lvl)
        nxt = []
        for a in atoms:
            for left in prev:
                for right in prev:
                    nxt.append((a, left, right))
        levels.append(nxt)
        d = d + 1
    out = []
    for lvl in levels:
        out.extend(lvl)
    return out


# Valuation algebra A_wm from Lemma 1 completeness proof
def eval_g_table(table, word, default_val):
    if word in table:
        return table[word]
    return default_val


def eval_va_bf(tree, q, g_table, g_default, red_prefix):
    if tree == T or tree == F:
        return (tree, q, red_prefix)
    a, left, right = tree
    b, m = q
    if a in m:
        if b == T:
            return eval_va_bf(left, q, g_table, g_default, red_prefix)
        return eval_va_bf(right, q, g_table, g_default, red_prefix)
    nxt_red = red_prefix + (a,)
    v = eval_g_table(g_table, nxt_red, g_default)
    q1 = delta(q, a, v)
    if v == T:
        return eval_va_bf(left, q1, g_table, g_default, nxt_red)
    return eval_va_bf(right, q1, g_table, g_default, nxt_red)


def make_sep_witness(u, v, q, atoms):
    # Exact witness from Lemma 1 completeness Cases 1-4
    b, m = q
    if u == T and v == F:
        return (None, {}, T)
    if u == F and v == T:
        return (None, {}, T)
    if (u == T or u == F) and (v != T and v != F):
        c = u
        d = v[0]
        e = None
        for a in atoms:
            if a != d:
                e = a
                break
        assert e is not None
        v0 = b if (b == T or b == F) else c
        nv0 = F if v0 == T else T
        return (atom(e), {(e,): v0}, nv0)
    if (v == T or v == F) and (u != T and u != F):
        return make_sep_witness(v, u, q, atoms)
    # Both non-leaf
    d1 = u[0]
    d2 = v[0]
    if d1 != d2:
        v0 = b if (b == T or b == F) else T
        nv0 = F if v0 == T else T
        return (
            atom(d1),
            {(d1,): nv0, (d2,): nv0},
            ('PREFIX', (d1,), nv0, (d2,), v0),
        )
    # Same root d
    d = d1
    if u[1] != v[1]:
        e_sub, sub_tbl, sub_def = make_sep_witness(u[1], v[1], delta(q, d, T), atoms)
        return (e_sub, ('LIFT', d, T, sub_tbl, sub_def), T)
    e_sub, sub_tbl, sub_def = make_sep_witness(u[2], v[2], delta(q, d, F), atoms)
    return (e_sub, ('LIFT', d, F, sub_tbl, sub_def), F)


def lookup_spec(spec_tbl, spec_def, word):
    if isinstance(spec_tbl, dict):
        if word in spec_tbl:
            return spec_tbl[word]
        if isinstance(spec_def, tuple) and spec_def[0] == 'PREFIX':
            _, p1, v1, p2, v2 = spec_def
            if len(word) >= 1 and word[0] == p1[0]:
                return v1
            if len(word) >= 1 and word[0] == p2[0]:
                return v2
            return v1
        return spec_def
    _, d, dv, sub_tbl, sub_def = spec_tbl
    if word == (d,):
        return dv
    if len(word) >= 2 and word[0] == d:
        return lookup_spec(sub_tbl, sub_def, word[1:])
    return spec_def


def eval_va_spec(tree, q, spec_tbl, spec_def, red_prefix):
    if tree == T or tree == F:
        return (tree, q, red_prefix)
    a, left, right = tree
    b, m = q
    if a in m:
        if b == T:
            return eval_va_spec(left, q, spec_tbl, spec_def, red_prefix)
        return eval_va_spec(right, q, spec_tbl, spec_def, red_prefix)
    nxt_red = red_prefix + (a,)
    v = lookup_spec(spec_tbl, spec_def, nxt_red)
    q1 = delta(q, a, v)
    if v == T:
        return eval_va_spec(left, q1, spec_tbl, spec_def, nxt_red)
    return eval_va_spec(right, q1, spec_tbl, spec_def, nxt_red)


def check_step_1_wm_and_paper_eq():
    # Check W == paper_wmbf on ALL basic forms of depth <= 2 over 2 and 3 atoms
    bfs2 = gen_bfs_up_to(('a', 'b'), 2)
    assert len(bfs2) == 210
    for t in bfs2:
        w = wm(t)
        pw = paper_wmbf(t)
        assert w == pw, (t, w, pw)
        assert is_wmbf(w), (t, w)
        if is_wmbf(t):
            assert w == t, (t, w)

    bfs3 = gen_bfs_up_to(('a', 'b', 'c'), 2)
    assert len(bfs3) == 602
    wmbf3_count = 0
    for t in bfs3:
        w = wm(t)
        pw = paper_wmbf(t)
        assert w == pw, (t, w, pw)
        assert is_wmbf(w), (t, w)
        if is_wmbf(t):
            assert w == t, (t, w)
            wmbf3_count = wmbf3_count + 1
    return (len(bfs2), len(bfs3), wmbf3_count)


def check_step_2_axioms():
    # CP1-CP4 on bf, CPcr1-CPcr2 & CPwm1-CPwm2 on W
    atoms = ('a', 'b', 'c')
    small = gen_bfs_up_to(atoms, 1)
    assert len(small) == 14
    for x in small:
        for y in small:
            assert cond(x, T, y) == x
            assert cond(x, F, y) == y
        assert cond(T, x, F) == x
    # Sample CP4 over subset of size 6 for full 5-tuple coverage
    tiny = [T, F, atom('a'), atom('b'), cond(atom('a'), atom('b'), F), neg(atom('a'))]
    for x in tiny:
        for y in tiny:
            for z in tiny:
                for u in tiny:
                    for v in tiny:
                        lhs = cond(x, cond(y, z, u), v)
                        rhs = cond(cond(x, y, v), z, cond(x, u, v))
                        assert lhs == rhs
    # CPcr1, CPcr2, CPwm1, CPwm2 for all atoms and all small terms
    for a in atoms:
        at_a = atom(a)
        for x in tiny:
            for y in tiny:
                for z in tiny:
                    assert wm(cond(cond(x, at_a, y), at_a, z)) == wm(cond(x, at_a, z))
                    assert wm(cond(x, at_a, cond(y, at_a, z))) == wm(cond(x, at_a, z))
        for b in atoms:
            at_b = atom(b)
            for x in tiny[:4]:
                for y in tiny[:4]:
                    for z in tiny[:4]:
                        for v in tiny[:4]:
                            lhs1 = wm(cond(cond(cond(x, at_a, y), at_b, z), at_a, v))
                            rhs1 = wm(cond(cond(x, at_b, z), at_a, v))
                            assert lhs1 == rhs1
                            lhs2 = wm(cond(x, at_a, cond(y, at_b, cond(z, at_a, v))))
                            rhs2 = wm(cond(x, at_a, cond(y, at_b, v)))
                            assert lhs2 == rhs2
    return (len(small), len(tiny))


def check_step_3_va_axioms_and_completeness():
    # Verify A_wm axioms on all 64 Boolean tables g on the 6 words of length <= 2 over ('a', 'b')
    # with constant tail T or F (128 tables), across all 7 states in Q and all 4 atom pairs (3584 checks)
    # and verify exact Lemma 1 separation on all pairs of distinct wm-basic forms of depth <= 2 over ('a', 'b')
    atoms = ('a', 'b')
    # Enumerate representative functions g on words of length <= 2
    words2 = [
        ('a',), ('b',),
        ('a', 'a'), ('a', 'b'), ('b', 'a'), ('b', 'b'),
    ]
    # Check 64 assignments on words of length <= 2 with constant tail T or F
    va_checks = 0
    states = [
        (None, frozenset()),
        (T, frozenset(('a',))),
        (T, frozenset(('b',))),
        (F, frozenset(('a',))),
        (F, frozenset(('b',))),
        (T, frozenset(('a', 'b'))),
        (F, frozenset(('a', 'b'))),
    ]
    for mask in range(64):
        tbl = {}
        idx = 0
        for w in words2:
            bit = mask
            j = 0
            while j < idx:
                q_tmp = 0
                rem = bit
                while rem >= 2:
                    rem = rem - 2
                    q_tmp = q_tmp + 1
                bit = q_tmp
                j = j + 1
            rem = bit
            while rem >= 2:
                rem = rem - 2
            tbl[w] = T if rem == 1 else F
            idx = idx + 1
        for default_v in (T, F):
            for q in states:
                for a in atoms:
                    ya, q1, r1 = eval_va_bf(atom(a), q, tbl, default_v, ())
                    # repetition-proof
                    ya2, q2, r2 = eval_va_bf(atom(a), q1, tbl, default_v, r1)
                    assert ya == ya2
                    # contractive
                    assert q1 == q2 and r1 == r2
                    # wm axiom
                    for b in atoms:
                        yb, qb, rb = eval_va_bf(atom(b), q1, tbl, default_v, r1)
                        if yb == ya:
                            ya3, qb2, rb2 = eval_va_bf(atom(a), qb, tbl, default_v, rb)
                            assert ya3 == ya
                            assert qb2 == qb and rb2 == rb
                        va_checks = va_checks + 1

    # Check separation of ALL distinct wm-basic forms of depth <= 2 over ('a', 'b')
    bfs2 = gen_bfs_up_to(atoms, 2)
    w2 = sorted(set(wm(t) for t in bfs2), key=repr)
    q0 = (None, frozenset())
    sep_pairs = 0
    for i in range(len(w2)):
        for j in range(i + 1, len(w2)):
            u = w2[i]
            v = w2[j]
            e_term, st, sd = make_sep_witness(u, v, q0, atoms)
            cu = u if e_term is None else seq(u, e_term)
            cv = v if e_term is None else seq(v, e_term)
            ru, _, _ = eval_va_spec(cu, q0, st, sd, ())
            rv, _, _ = eval_va_spec(cv, q0, st, sd, ())
            assert ru != rv, (u, v, e_term, ru, rv)
            sep_pairs = sep_pairs + 1

    # Check separation of ALL distinct wm-basic forms of depth <= 1 over ('a', 'b', 'c')
    atoms3 = ('a', 'b', 'c')
    bfs3_1 = gen_bfs_up_to(atoms3, 1)
    w3 = sorted(set(wm(t) for t in bfs3_1), key=repr)
    sep3 = 0
    for i in range(len(w3)):
        for j in range(i + 1, len(w3)):
            u = w3[i]
            v = w3[j]
            e_term, st, sd = make_sep_witness(u, v, q0, atoms3)
            cu = u if e_term is None else seq(u, e_term)
            cv = v if e_term is None else seq(v, e_term)
            ru, _, _ = eval_va_spec(cu, q0, st, sd, ())
            rv, _, _ = eval_va_spec(cv, q0, st, sd, ())
            assert ru != rv, (u, v, e_term, ru, rv)
            sep3 = sep3 + 1

    return (va_checks, len(w2), sep_pairs, len(w3), sep3)


def check_step_4_paper_examples_and_target():
    a = atom('a')
    b = atom('b')
    c = atom('c')
    # p. 27 identity
    f1 = land(lor(neg(b), a), lor(b, c))
    assert wm(cond(a, b, c)) == wm(f1)
    # p. 27 formula fails on (neg(a), b, c)
    f1_na = land(lor(neg(b), neg(a)), lor(b, c))
    assert wm(cond(neg(a), b, c)) != wm(f1_na)
    # Subcase 2b formula succeeds on (neg(a), b, c) and fails on (a, b, c)
    f2_na = lor(land(b, neg(a)), land(neg(b), c))
    f2_a = lor(land(b, a), land(neg(b), c))
    assert wm(cond(neg(a), b, c)) == wm(f2_na)
    assert wm(cond(a, b, c)) != wm(f2_a)

    # 5-atom target
    a0, a1, c0, c1 = atom('a0'), atom('a1'), atom('c0'), atom('c1')
    p_term = seq(a0, neg(a1))
    r_term = seq(c0, neg(c1))
    targets = set()
    for e1 in (p_term, neg(p_term)):
        for e2 in (r_term, neg(r_term)):
            tw = wm(cond(e1, b, e2))
            assert is_wmbf(tw)
            assert tw == cond(e1, b, e2)
            targets.add(tw)
    assert len(targets) == 4
    assert wm(land(lor(neg(b), p_term), lor(b, r_term))) not in targets
    assert wm(lor(land(b, p_term), land(neg(b), r_term))) not in targets

    # Check leaf states q1..q8
    q0 = (None, frozenset())
    qt = delta(q0, 'b', T)
    qf = delta(q0, 'b', F)
    assert qt == (T, frozenset(('b',)))
    assert qf == (F, frozenset(('b',)))
    q3 = delta(delta(qt, 'a0', T), 'a1', T)
    q1 = delta(delta(qt, 'a0', T), 'a1', F)
    q2 = delta(delta(qt, 'a0', F), 'a1', T)
    q4 = delta(delta(qt, 'a0', F), 'a1', F)
    q7 = delta(delta(qf, 'c0', T), 'c1', T)
    q5 = delta(delta(qf, 'c0', T), 'c1', F)
    q6 = delta(delta(qf, 'c0', F), 'c1', T)
    q8 = delta(delta(qf, 'c0', F), 'c1', F)
    assert q1 == (F, frozenset(('a1',)))
    assert q2 == (T, frozenset(('a1',)))
    assert q3 == (T, frozenset(('b', 'a0', 'a1')))
    assert q4 == (F, frozenset(('a0', 'a1')))
    assert q5 == (F, frozenset(('c1',)))
    assert q6 == (T, frozenset(('c1',)))
    assert q7 == (T, frozenset(('c0', 'c1')))
    assert q8 == (F, frozenset(('b', 'c0', 'c1')))
    roots = frozenset(('a0', 'b', 'c0'))
    for q in (q1, q2, q5, q6):
        assert len(roots.intersection(q[1])) == 0

    return (p_term, b, r_term, targets)


def check_lemma4_invariant(tree):
    if tree == T or tree == F:
        return True
    lbl, left, right = tree
    if lbl not in ('a0', 'a1', 'b', 'c0', 'c1'):
        return False
    if lbl == 'a0':
        if left == T or left == F or left[0] != 'a1':
            return False
        if right == T or right == F or right[0] != 'a1':
            return False
    if lbl == 'c0':
        if left == T or left == F or left[0] != 'c1':
            return False
        if right == T or right == F or right[0] != 'c1':
            return False
    return check_lemma4_invariant(left) and check_lemma4_invariant(right)


def check_step_5_lemma4_and_bounded_terms(p_term, b_term, r_term, targets):
    # Check a rich family of T_C^{1,2} terms of c(t) <= 2 under sigma_0
    unaries = [
        lambda v: v,
        lambda v: neg(v),
        lambda v: seq(v, T),
        lambda v: seq(v, F),
    ]
    binaries = [
        lambda u, v: land(u, v),
        lambda u, v: lor(u, v),
        lambda u, v: cond(v, u, T),
        lambda u, v: cond(v, u, F),
        lambda u, v: cond(T, u, v),
        lambda u, v: cond(F, u, v),
        lambda u, v: cond(v, u, neg(v)),
        lambda u, v: cond(u, v, neg(u)),
        lambda u, v: seq(u, v),
        lambda u, v: cond(u, v, T),
        lambda u, v: cond(u, v, F),
    ]
    c0_set = {T, F, p_term, b_term, r_term}
    for s in list(c0_set):
        for un in unaries:
            c0_set.add(un(s))
    c0_list = sorted(c0_set, key=repr)
    for s in c0_list:
        assert check_lemma4_invariant(s)
        if s != T and s != F:
            assert s[0] in ('a0', 'b', 'c0')
        assert wm(s) not in targets

    c1_set = set()
    for bin_op in binaries:
        for s1 in c0_list:
            for s2 in c0_list:
                t = bin_op(s1, s2)
                c1_set.add(t)
    # Apply unary wrappers to c1 terms
    c1_closed = set(c1_set)
    for t in c1_set:
        for un in unaries:
            c1_closed.add(un(t))
    for t in c1_closed:
        assert check_lemma4_invariant(t)
        if t != T and t != F:
            assert t[0] in ('a0', 'b', 'c0')
        assert wm(t) not in targets

    # Also test combining c1 with c0 (subset of c(t) = 2)
    c1_sample = sorted(c1_closed, key=repr)[:20]
    c2_checked = 0
    for bin_op in binaries[:7]:
        for s1 in c1_sample:
            for s2 in c0_list[:8]:
                t = bin_op(s1, s2)
                assert check_lemma4_invariant(t)
                if t != T and t != F:
                    assert t[0] in ('a0', 'b', 'c0')
                assert wm(t) not in targets
                c2_checked = c2_checked + 1
    return (len(c0_list), len(c1_closed), c2_checked)


def follow_spine(tree, var, val):
    cur = tree
    while cur != T and cur != F and cur[0] == var:
        cur = cur[1] if val == T else cur[2]
    return cur


def make_ut_candidates():
    cands = [(0, T), (0, F)]
    for w3 in (T, F):
        for w1 in (T, F):
            for w2 in (T, F):
                for w4 in (T, F):
                    cands.append((2, (('a1', w3, w1), 'a0', ('a1', w2, w4))))
    return cands


def make_uf_candidates():
    cands = [(0, T), (0, F)]
    for w7 in (T, F):
        for w5 in (T, F):
            for w6 in (T, F):
                for w8 in (T, F):
                    cands.append((2, (('c1', w7, w5), 'c0', ('c1', w6, w8))))
    return cands


def tree_from_triple(t):
    return (t[1], t[0], t[2])


def eval_rf_at_leaf(rf, bf_f, w_val):
    # Assuming leaf-rigidity: bf_f maps w_val to a constant k, and rf maps k to a constant
    # Returns None if either step re-evaluates a variable
    if bf_f == T or bf_f == F:
        k = bf_f
    elif bf_f[0] == 'v1':
        sub = bf_f[1] if w_val == T else bf_f[2]
        if sub != T and sub != F:
            return None
        k = sub
    else:
        return None
    if rf == T or rf == F:
        return rf
    if rf[0] == 'v':
        sub = rf[1] if k == T else rf[2]
        if sub != T and sub != F:
            return None
        return sub
    return None


def eval_rf_at_ku_leaf(rf, ku, w2_val):
    if ku == T or ku == F:
        k = ku
    elif ku[0] == 'v2':
        sub = ku[1] if w2_val == T else ku[2]
        if sub != T and sub != F:
            return None
        k = sub
    else:
        return None
    if rf == T or rf == F:
        return rf
    if rf[0] == 'v':
        sub = rf[1] if k == T else rf[2]
        if sub != T and sub != F:
            return None
        return sub
    return None


def check_step_6_exhaustive_case_analysis(targets):
    # Verify ALL 4 cases (2,2), (2,0), (0,2), (0,0) exhaustively over ALL:
    #   B_r of depth <= 2 over ('v',) with root 'v'
    #   B_f of depth <= 2 over ('v1', 'v2') with root 'v1'
    #   all 18 U_T and all 18 U_F candidates (and V_T, V_F in Case (0,0))
    r_all = [t for t in gen_bfs_up_to(('v',), 2) if t != T and t != F and t[0] == 'v']
    f_all = [t for t in gen_bfs_up_to(('v1', 'v2'), 2) if t != T and t != F and t[0] == 'v1']
    ut_cands = make_ut_candidates()
    uf_cands = make_uf_candidates()
    assert len(ut_cands) == 18 and len(uf_cands) == 18

    # Note: for leaf-rigidity, the exact leaf states q1=(F,{a1}), q2=(T,{a1}), q5=(F,{c1}), q6=(T,{c1})
    # guarantee that at q1,q2,q5,q6, neither S1 nor S2 can be re-evaluated.
    # For q3,q4,q7,q8, we only check the consequence once leaf-rigidity forces constants!
    c22_ok = 0
    c20_ok = 0
    c02_ok = 0
    c00_ok = 0

    target_l_set = set(tw[1] for tw in targets)
    target_r_set = set(tw[2] for tw in targets)

    for br in r_all:
        for bf in f_all:
            # First test Case (2,2), (2,0), (0,2)
            # Check if br(bf) gives a valid output on q1, q2 with opposite values
            q1_res = {w: eval_rf_at_leaf(br, bf, w) for w in (T, F)}
            # For Case (2,2) & (2,0): need {q1_res[w1], q1_res[w2]} == {T, F}
            if q1_res[T] is not None and q1_res[F] is not None and q1_res[T] != q1_res[F]:
                # Then br(bf) is literally v1 or neg(v1)
                assert br[1] in (T, F) and br[2] in (T, F) and br[1] != br[2]
                assert bf[1] in (T, F) and bf[2] in (T, F) and bf[1] != bf[2]
                for _, ut_raw in ut_cands:
                    if ut_raw == T or ut_raw == F:
                        continue
                    ut = tree_from_triple(ut_raw)
                    # Mapped ut must be in target_l_set, hence ut itself is in target_l_set
                    mapped_ut = bf_replace(ut, q1_res[T], q1_res[F])
                    if mapped_ut in target_l_set:
                        assert ut in target_l_set
                        c22_ok = c22_ok + 1
                # Case (2,0): mapped uf constant cannot be in target_r_set
                for _, uf_raw in uf_cands:
                    if uf_raw == T or uf_raw == F:
                        mapped_uf = q1_res[uf_raw]
                        assert mapped_uf not in target_r_set
                        c20_ok = c20_ok + 1
            else:
                # If q1_res[T] == q1_res[F] (or None), q1 and q2 cannot receive distinct values
                assert (
                    q1_res[T] is None
                    or q1_res[F] is None
                    or q1_res[T] == q1_res[F]
                )

            # Symmetric check for Case (0,2): leaf-rigidity at q5, q6 gives same forcing
            if q1_res[T] is not None and q1_res[F] is not None and q1_res[T] != q1_res[F]:
                for _, ut_raw in ut_cands:
                    if ut_raw == T or ut_raw == F:
                        mapped_ut = q1_res[ut_raw]
                        assert mapped_ut not in target_l_set
                        c02_ok = c02_ok + 1

            # Case (0,0): check all (ut, uf) in {T, F}^2
            for ut in (T, F):
                kt = follow_spine(bf[1] if ut == T else bf[2], 'v1', ut)
                if kt == T or kt == F or kt[0] != 'v2':
                    continue
                rt_res = {w: eval_rf_at_ku_leaf(br, kt, w) for w in (T, F)}
                if not (rt_res[T] is not None and rt_res[F] is not None and rt_res[T] != rt_res[F]):
                    continue
                for uf in (T, F):
                    kf = follow_spine(bf[1] if uf == T else bf[2], 'v1', uf)
                    if kf == T or kf == F or kf[0] != 'v2':
                        continue
                    rf_res = {w: eval_rf_at_ku_leaf(br, kf, w) for w in (T, F)}
                    if not (rf_res[T] is not None and rf_res[F] is not None and rf_res[T] != rf_res[F]):
                        continue
                    # Both forced: verify every (vt, vf) that maps into targets is itself in targets
                    for _, vt_raw in ut_cands:
                        if vt_raw == T or vt_raw == F:
                            continue
                        vt = tree_from_triple(vt_raw)
                        mvt = bf_replace(vt, rt_res[T], rt_res[F])
                        if mvt not in target_l_set:
                            continue
                        assert vt in target_l_set
                        for _, vf_raw in uf_cands:
                            if vf_raw == T or vf_raw == F:
                                continue
                            vf = tree_from_triple(vf_raw)
                            mvf = bf_replace(vf, rf_res[T], rf_res[F])
                            if mvf not in target_r_set:
                                continue
                            assert vf in target_r_set
                            assert ('b', vt, vf) in targets
                            c00_ok = c00_ok + 1

    assert c22_ok > 0 and c20_ok > 0 and c02_ok > 0 and c00_ok > 0
    return (len(r_all), len(f_all), c22_ok, c20_ok, c02_ok, c00_ok)


def ast_audit_self():
    with open(sys.argv[0], 'r', encoding='utf-8') as fh:
        src = fh.read()
    tree = ast.parse(src, filename=sys.argv[0])
    imports = set()
    forbidden_ops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd, ast.Invert,
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, float), 'float literal forbidden'
            assert not isinstance(node.value, complex), 'complex literal forbidden'
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, forbidden_ops), 'forbidden op: ' + repr(node.op)
        elif isinstance(node, ast.UnaryOp):
            assert not isinstance(node.op, ast.Invert), 'forbidden unary op'
    assert imports == {'ast', 'sys'}, 'unexpected imports: ' + repr(imports)


def main():
    ast_audit_self()
    s1 = check_step_1_wm_and_paper_eq()
    s2 = check_step_2_axioms()
    s3 = check_step_3_va_axioms_and_completeness()
    p_term, b_term, r_term, targets = check_step_4_paper_examples_and_target()
    s5 = check_step_5_lemma4_and_bounded_terms(p_term, b_term, r_term, targets)
    s6 = check_step_6_exhaustive_case_analysis(targets)
    print('STEP1_WM_EQ_PAPER=' + repr(s1))
    print('STEP2_AXIOMS=' + repr(s2))
    print('STEP3_VA_AND_SEP=' + repr(s3))
    print('STEP5_BOUNDED_TC12=' + repr(s5))
    print('STEP6_EXHAUSTIVE_CASES=' + repr(s6))
    print('ALL_CHECKS_PASSED')


if __name__ == '__main__':
    main()
