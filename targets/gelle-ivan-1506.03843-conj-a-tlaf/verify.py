"""Exact zero-float verifier for targets/gelle-ivan-1506.03843-conj-a-tlaf."""

from itertools import product

# Automaton V = ({0, 1, 2, 3}, {a, b}, +, 3, .)
STATES = (0, 1, 2, 3)
TOP = 3
CORE = (0, 1, 2)
LETTERS = ("a", "b")

ADD = (
    (0, 0, 0, 0),
    (0, 1, 0, 1),
    (0, 0, 2, 2),
    (0, 1, 2, 3),
)

ACT = {
    "a": (1, 1, 2, 1),
    "b": (2, 1, 2, 2),
}


def le(x, y):
    return ADD[x][y] == x


def check_v_axioms():
    # Nontrivial
    assert len(STATES) == 4
    # Commutative, idempotent, associative monoid with identity TOP = 3
    for x in STATES:
        assert ADD[x][x] == x
        assert ADD[x][TOP] == x
        assert ADD[TOP][x] == x
        for y in STATES:
            assert ADD[x][y] == ADD[y][x]
            for z in STATES:
                assert ADD[ADD[x][y]][z] == ADD[x][ADD[y][z]]
    # Exact order: 0 < 1 < 3, 0 < 2 < 3, 1 || 2
    expected_le = {
        (0, 0), (0, 1), (0, 2), (0, 3),
        (1, 1), (1, 3),
        (2, 2), (2, 3),
        (3, 3),
    }
    actual_le = {(x, y) for x in STATES for y in STATES if le(x, y)}
    assert actual_le == expected_le
    # Connected from TOP
    reached = {TOP}
    changed = True
    while changed:
        changed = False
        cur = list(reached)
        for x in cur:
            for c in LETTERS:
                y = ACT[c][x]
                if y not in reached:
                    reached.add(y)
                    changed = True
            for z in cur:
                y = ADD[x][z]
                if y not in reached:
                    reached.add(y)
                    changed = True
    assert reached == set(STATES)
    # Positive: x+y == TOP <=> x==y==TOP, and ACT[c][x] != TOP
    for x in STATES:
        for y in STATES:
            assert (ADD[x][y] == TOP) == (x == TOP and y == TOP)
        for c in LETTERS:
            assert ACT[c][x] != TOP
    # Letter idempotent
    for c in LETTERS:
        for x in STATES:
            assert ACT[c][ACT[c][x]] == ACT[c][x]
    # Core: x <= cx and (x <= y <= cx => cy == cx)
    for c in LETTERS:
        for x in CORE:
            assert le(x, ACT[c][x])
            for y in CORE:
                if le(x, y) and le(y, ACT[c][x]):
                    assert ACT[c][y] == ACT[c][x]
    # Extra Prop L1103: c * TOP == c * bot
    bot = STATES[0]
    for x in STATES:
        bot = ADD[bot][x]
    assert bot == 0
    for c in LETTERS:
        assert ACT[c][TOP] == ACT[c][bot]
    # Minimality for L(V, {1}) and subdirect irreducibility / non-ladder least congruence
    for i in range(4):
        for j in range(i + 1, 4):
            cong = close_congruence(i, j)
            # If saturates {1}, class of 1 must be singleton
            if cong[1] not in (cong[0], cong[2], cong[3]):
                raise AssertionError("Non-trivial congruence saturates {1}")
            # Least nontrivial congruence check
            if i in CORE and j in CORE:
                assert cong == (0, 0, 0, 3), (i, j, cong)
            else:
                assert cong == (0, 0, 0, 0), (i, j, cong)
    print("PASS: V axioms, extra Prop L1103, minimality, and unique minimal congruence")


def close_congruence(i, j):
    parent = list(STATES)

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        if rx > ry:
            rx, ry = ry, rx
        parent[ry] = rx
        return True

    union(i, j)
    changed = True
    while changed:
        changed = False
        for x in STATES:
            rx = find(x)
            for y in STATES:
                ry = find(y)
                if union(ADD[x][y], ADD[rx][ry]):
                    changed = True
            for c in LETTERS:
                if union(ACT[c][x], ACT[c][rx]):
                    changed = True
    return tuple(find(x) for x in STATES)


def tree(lbl, *children):
    return (lbl, tuple(children))


def eval_tree_v(t):
    lbl, ch = t
    return ACT[lbl][eval_forest_v(ch)]


def eval_forest_v(f):
    res = TOP
    for t in f:
        res = ADD[res][eval_tree_v(t)]
    return res


def build_sequence(max_k):
    # Returns list of (k, s_k, t_k, u_k, v_k) for k = 1..max_k
    u = tree("a")
    v = tree("b")
    assert eval_tree_v(u) == 1
    assert eval_tree_v(v) == 2
    out = []
    for k in range(1, max_k + 1):
        s = (u, tree("a", v))
        t = (u, tree("a", v, u))
        u = tree("b", *t)
        v = tree("b", *s)
        assert eval_forest_v(s) == 0
        assert eval_forest_v(t) == 1
        assert eval_tree_v(u) == 1
        assert eval_tree_v(v) == 2
        out.append((k, s, t, u, v))
    return out


def min_antichain(sets):
    uniq = sorted(set(sets), key=len)
    res = []
    for s in uniq:
        if not any(t.issubset(s) for t in res):
            res.append(s)
    return frozenset(res)


def make_type_evaluator():
    memo_t = {}
    memo_f = {}

    def type_tree(t, d):
        key = (t, d)
        if key in memo_t:
            return memo_t[key]
        lbl, ch = t
        res = lbl if d == 0 else (lbl, type_forest((t,), d))
        memo_t[key] = res
        return res

    def raw_paths(f, d):
        out = set()
        for t in f:
            rt = type_tree(t, d)
            _, ch = t
            if not ch:
                out.add(frozenset((rt,)))
            else:
                for p in raw_paths(ch, d):
                    out.add(p | frozenset((rt,)))
        return out

    def type_forest(f, d):
        key = (f, d)
        if key in memo_f:
            return memo_f[key]
        if not f:
            res = None
        elif d == 0:
            res = "NE"
        else:
            res = min_antichain(raw_paths(f, d - 1))
        memo_f[key] = res
        return res

    return type_tree, type_forest


def subtrees_of_tree(t):
    out = {t}
    for c in t[1]:
        out |= subtrees_of_tree(c)
    return out


def subtrees_of_forest(f):
    out = set()
    for t in f:
        out |= subtrees_of_tree(t)
    return out


def check_exact_boolean_closure(k, s, t, u, v):
    # Enumerate ALL inequivalent TL[AF] formulas up to depth k on the finite universe of subtrees
    u_trees = sorted(
        subtrees_of_forest(s)
        | subtrees_of_forest(t)
        | subtrees_of_tree(u)
        | subtrees_of_tree(v)
    )
    u_forests = list({(x,) for x in u_trees} | {s, t})
    idx_t = {x: i for i, x in enumerate(u_trees)}
    idx_f = {x: i for i, x in enumerate(u_forests)}

    def bool_close(masks, length):
        full = (1 << length) - 1
        cur = set(masks) | {0, full}
        changed = True
        while changed:
            changed = False
            lst = list(cur)
            new = set()
            for m1 in lst:
                nm = full ^ m1
                if nm not in cur:
                    new.add(nm)
                for m2 in lst:
                    om = m1 | m2
                    if om not in cur:
                        new.add(om)
            if new:
                cur |= new
                changed = True
        return cur

    def eval_af_tree(x, psi_mask):
        if (psi_mask >> idx_t[x]) & 1:
            return True
        ch = x[1]
        if not ch:
            return False
        return all(eval_af_tree(c, psi_mask) for c in ch)

    def eval_af_forest(f, psi_mask):
        return bool(f) and all(eval_af_tree(c, psi_mask) for c in f)

    ma = 0
    mb = 0
    for i, x in enumerate(u_trees):
        if x[0] == "a":
            ma |= 1 << i
        else:
            mb |= 1 << i
    f_masks = {0, (1 << len(u_forests)) - 1}
    t_masks = bool_close({ma, mb}, len(u_trees))

    si, ti = idx_f[s], idx_f[t]
    ui, vi = idx_t[u], idx_t[v]
    for d in range(1, k + 1):
        new_f = set(f_masks)
        for psi in t_masks:
            fm = 0
            for j, f in enumerate(u_forests):
                if eval_af_forest(f, psi):
                    fm |= 1 << j
            new_f.add(fm)
        f_masks = bool_close(new_f, len(u_forests))
        assert all(((fm >> si) & 1) == ((fm >> ti) & 1) for fm in f_masks)
        lift = set(t_masks)
        for fm in f_masks:
            tm = 0
            for i, x in enumerate(u_trees):
                if (fm >> idx_f[(x,)]) & 1:
                    tm |= 1 << i
            lift.add(tm)
        t_masks = bool_close(lift, len(u_trees))
        assert all(((tm >> ui) & 1) == ((tm >> vi) & 1) for tm in t_masks)
    print(f"PASS: exact Boolean-closure TL[AF] check k={k} (|U_t|={len(u_trees)}, |f_types|={len(f_masks)}, |t_types|={len(t_masks)})")


def check_moore_base_and_product_sanity():
    # Sanity-check Lemma 1 base AF formula and a sample Moore product AF x_alpha AF
    af_add = ((0, 0, 0), (0, 1, 1), (0, 1, 2))
    af_act = {0: (0, 1, 0), 1: (1, 1, 1)}

    def eval_af_auto(f):
        res = 2
        for t in f:
            res = af_add[res][eval_af_tree_auto(t)]
        return res

    def eval_af_tree_auto(t):
        return af_act[t[0]][eval_af_auto(t[1])]

    def form_af1(f):
        return bool(f) and all(form_af1_t(t) for t in f)

    def form_af1_t(t):
        return (t[0] == 1) or form_af1(t[1])

    def form_af_top(f):
        return bool(f)

    # All trees of height <= 2 over {0,1} (small sample)
    leaves = ((0, ()), (1, ()))
    f_small = [(), (leaves[0],), (leaves[1],), (leaves[0], leaves[1])]
    trees_h1 = list(leaves)
    for lbl in (0, 1):
        for f in f_small:
            if f:
                trees_h1.append((lbl, f))
    for t in trees_h1:
        f = (t,)
        st = eval_af_auto(f)
        assert (st == 2) == (not form_af_top(f))
        assert (st == 1) == form_af1(f)
        assert (st == 0) == (form_af_top(f) and not form_af1(f))
    for t1, t2 in product(trees_h1[:6], repeat=2):
        f = (t1, t2)
        st = eval_af_auto(f)
        assert (st == 2) == (not form_af_top(f))
        assert (st == 1) == form_af1(f)
        assert (st == 0) == (form_af_top(f) and not form_af1(f))
    # Sanity-check Moore product relabeling identity on AF x_alpha AF
    alpha = {(0, 0): 0, (0, 1): 1, (0, 2): 0, (1, 0): 1, (1, 1): 0, (1, 2): 1}

    def eval_mp_f(f):
        p, q = 2, 2
        for t in f:
            pt, qt = eval_mp_t(t)
            p = af_add[p][pt]
            q = af_add[q][qt]
        return (p, q)

    def eval_mp_t(t):
        lbl, ch = t
        p, q = eval_mp_f(ch)
        np = af_act[lbl][p]
        b = alpha[(lbl, np)]
        return (np, af_act[b][q])

    def relabel_f(f):
        return tuple(relabel_t(t) for t in f)

    def relabel_t(t):
        lbl, ch = t
        np = af_act[lbl][eval_af_auto(ch)]
        return (alpha[(lbl, np)], relabel_f(ch))

    for t1 in trees_h1[:8]:
        f = (t1,)
        assert eval_mp_f(f) == (eval_af_auto(f), eval_af_auto(relabel_f(f)))
    for t1, t2 in product(trees_h1[:5], repeat=2):
        f = (t1, t2)
        assert eval_mp_f(f) == (eval_af_auto(f), eval_af_auto(relabel_f(f)))
    print("PASS: Lemma 1 base AF and Moore-product relabeling sanity checks")


def main():
    check_v_axioms()
    check_moore_base_and_product_sanity()
    seq = build_sequence(4)
    type_tree, type_forest = make_type_evaluator()
    for k, s, t, u, v in seq:
        assert type_forest(s, k) == type_forest(t, k)
        assert type_tree(u, k) == type_tree(v, k)
        print(f"PASS: path-antichain exact equivalence k={k}: V(s)={eval_forest_v(s)}, V(t)={eval_forest_v(t)}, V(u)={eval_tree_v(u)}, V(v)={eval_tree_v(v)}")
    for k, s, t, u, v in seq[:2]:
        check_exact_boolean_closure(k, s, t, u, v)
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
