"""Exact zero-float, zero-division verifier for beyersdorff-1310.7627-kres-ptime."""

from collections import deque
from itertools import combinations, product
import random


def resolve(c1, c2):
    pivs = [l for l in c1 if -l in c2]
    if len(pivs) != 1:
        return None
    p = pivs[0]
    return (c1 - {p}) | (c2 - {-p})


def make_leaf(cl):
    return (cl, None, None)


def make_node(left, right):
    r = resolve(left[0], right[0])
    assert r is not None, f"Invalid resolution: {left[0]} and {right[0]}"
    return (r, left, right)


def verify_tree(tree, f_set, k_limit=None):
    """Recursively verify every leaf in f_set, unique-pivot step, and whd <= k_limit."""
    cl, left, right = tree
    if left is None and right is None:
        assert cl in f_set, f"Leaf {cl} not in F"
        return cl
    assert left is not None and right is not None
    c1 = verify_tree(left, f_set, k_limit)
    c2 = verify_tree(right, f_set, k_limit)
    r = resolve(c1, c2)
    assert r is not None and r == cl, f"Bad step: {c1}, {c2} -> {cl} (expected {r})"
    if k_limit is not None:
        assert min(len(c1), len(c2)) <= k_limit, f"Width violated: {len(c1)}, {len(c2)} > {k_limit}"
    return cl


def unit_prop(clauses):
    """Return (None, None) if r_1(clauses) = {bot}, else (U_set, (rnd, reason))."""
    u = set()
    rnd = {}
    reason = {}
    step = 1
    while True:
        new_lits = {}
        for cl in clauses:
            if any(l in u for l in cl):
                continue
            rem = [l for l in cl if -l not in u]
            if not rem:
                return None, None
            if len(rem) == 1:
                l = rem[0]
                if -l in u or -l in new_lits:
                    return None, None
                if l not in u and l not in new_lits:
                    new_lits[l] = cl
        if not new_lits:
            return u, (rnd, reason)
        for l, cl in new_lits.items():
            u.add(l)
            rnd[l] = step
            reason[l] = cl
        step += 1


def unit_prop_stopping(rm):
    """Run r_1 on restricted clauses rm = [(orig, r), ...].

    If consistent, return (True, u, rnd, reason_orig).
    If {bot}, return (False, case_tag, u_prev, rnd, reason_orig, witnesses),
    where witnesses is (A_orig,) for Case A or (A1_orig, A2_orig, x) for Case B.
    """
    u = set()
    rnd = {}
    reason_orig = {}
    step = 1
    while True:
        new_lits = {}
        for orig, r in rm:
            if any(l in u for l in r):
                continue
            rem = [l for l in r if -l not in u]
            if not rem:
                return (False, "A", u, rnd, reason_orig, (orig,))
            if len(rem) == 1:
                l = rem[0]
                if -l in u:
                    return (False, "B", u, rnd, reason_orig, (reason_orig[-l], orig, -l))
                if -l in new_lits:
                    return (False, "B", u, rnd, reason_orig, (new_lits[-l], orig, -l))
                if l not in new_lits:
                    new_lits[l] = orig
        if not new_lits:
            return (True, u, rnd, reason_orig)
        for l, orig in new_lits.items():
            u.add(l)
            rnd[l] = step
            reason_orig[l] = orig
        step += 1


def restrict_map(f_set, c):
    """Return list of (orig, restricted) pairs for phi_C * f_set."""
    out = []
    for cl in f_set:
        if any(-l in cl for l in c):
            continue
        out.append((cl, cl - c))
    return out


def bfs_caterpillar(side_clauses, d, c, max_nodes=12000):
    q = deque([d])
    seen = {d}
    while q and len(seen) < max_nodes:
        cur = q.popleft()
        if cur <= c:
            return True
        for s in side_clauses:
            r = resolve(cur, s)
            if r is not None and r not in seen:
                seen.add(r)
                q.append(r)
    assert len(seen) < max_nodes, "BFS hit node limit"
    return False


def build_caterpillar_chain(d, c, f_set, u, rnd, reason_orig, k_limit=None):
    """Construct Lemma 2 (2)=>(1) strictly regular caterpillar; return (final, side_list)."""
    cur = d
    assert not any(-l in d for l in c)
    assert all(-l in u for l in (d - c))
    resolved_vars = set()
    side_list = []
    while cur - c:
        x = max(cur - c, key=lambda l: rnd[-l])
        vx = abs(x)
        assert vx not in resolved_vars, "regularity violated"
        resolved_vars.add(vx)
        e_cl = reason_orig[-x]
        assert e_cl in f_set
        if k_limit is not None:
            assert len(e_cl) <= k_limit
        nxt = resolve(cur, e_cl)
        assert nxt is not None
        if k_limit is not None:
            assert min(len(cur), len(e_cl)) <= k_limit
        side_list.append((x, e_cl))
        cur = nxt
    assert cur <= c
    return cur, side_list


def lift_caterpillar_to_tree(base_orig, base_tree, side_list, cert_trees):
    """Apply Lemma 1 subsumption lifting along a caterpillar using certified trees."""
    cur_orig = base_orig
    cur_tree = base_tree
    for piv, e_cl in side_list:
        e_tree = cert_trees[e_cl]
        nxt_orig = resolve(cur_orig, e_cl)
        assert nxt_orig is not None
        if piv not in cur_tree[0]:
            # Subcase 1: pivot absent from current subclause
            assert cur_tree[0] <= nxt_orig
        elif -piv not in e_tree[0]:
            # Subcase 2: opposite pivot absent from side subclause
            cur_tree = e_tree
            assert cur_tree[0] <= nxt_orig
        else:
            # Subcase 3: resolve the two subclauses on piv
            cur_tree = make_node(cur_tree, e_tree)
            assert cur_tree[0] <= nxt_orig
        cur_orig = nxt_orig
    return cur_orig, cur_tree


def build_lemma3_tree(c, fp, rm, cert_trees=None):
    """Construct explicit Lemma 3 Case A/B caterpillar and optionally lift to F-tree."""
    res = unit_prop_stopping(rm)
    assert res[0] is False
    _, case_tag, u_prev, rnd, reason_orig, witnesses = res
    if case_tag == "A":
        (b0,) = witnesses
        assert b0 in fp
        b0_tree = cert_trees[b0] if cert_trees is not None else make_leaf(b0)
        b0_orig = b0
    else:
        a1, a2, x = witnesses
        assert a1 in fp and a2 in fp
        assert x in a1 and -x in a2
        b0_orig = resolve(a1, a2)
        assert b0_orig is not None
        if cert_trees is not None:
            t1, t2 = cert_trees[a1], cert_trees[a2]
            if x not in t1[0]:
                b0_tree = t1
            elif -x not in t2[0]:
                b0_tree = t2
            else:
                b0_tree = make_node(t1, t2)
            assert b0_tree[0] <= b0_orig
        else:
            b0_tree = make_node(make_leaf(a1), make_leaf(a2))

    # Build raw input-resolution caterpillar over fp (from b0_orig to c_sub <= c)
    c_sub, side_list = build_caterpillar_chain(b0_orig, c, fp, u_prev, rnd, reason_orig)
    assert c_sub <= c
    if cert_trees is None:
        raw_tree = b0_tree
        for _, e_cl in side_list:
            raw_tree = make_node(raw_tree, make_leaf(e_cl))
        assert raw_tree[0] == c_sub
        return case_tag, raw_tree
    final_orig, lifted_tree = lift_caterpillar_to_tree(b0_orig, b0_tree, side_list, cert_trees)
    assert final_orig == c_sub and lifted_tree[0] <= c
    return case_tag, lifted_tree


def poly_kres_certified(f_list, k):
    """Theorem 1 algorithm returning (ans, cert_bot_tree, counts)."""
    f_set = set(f_list)
    vs = sorted({abs(l) for cl in f_list for l in cl})
    small = [
        frozenset(v * s for v, s in zip(vsub, signs))
        for r in range(k + 1)
        for vsub in combinations(vs, r)
        for signs in product([-1, 1], repeat=r)
    ]
    fp = {cl for cl in f_list if len(cl) <= k}
    f_long = [cl for cl in f_list if len(cl) > k]
    cert_trees = {cl: make_leaf(cl) for cl in fp}
    counts = {"A": 0, "B": 0, "D": 0}

    changed = True
    while changed:
        changed = False
        if frozenset() in fp:
            verify_tree(cert_trees[frozenset()], f_set, k_limit=k)
            return True, cert_trees[frozenset()], counts
        for c in small:
            if c in fp or any(e < c for e in fp):
                continue
            rm = restrict_map(fp, c)
            res = unit_prop_stopping(rm)
            if res[0] is False:
                case_tag, lifted_tree = build_lemma3_tree(c, fp, rm, cert_trees=cert_trees)
                verify_tree(lifted_tree, f_set, k_limit=k)
                assert lifted_tree[0] <= c
                fp.add(c)
                cert_trees[c] = lifted_tree
                counts[case_tag] += 1
                changed = True
                continue
            _, u, rnd, reason_orig = res
            for d in f_long:
                if any(-l in d for l in c):
                    continue
                if all(-l in u for l in (d - c)):
                    sub_c, side_list = build_caterpillar_chain(
                        d, c, fp, u, rnd, reason_orig, k_limit=k
                    )
                    assert sub_c <= c
                    _, lifted_tree = lift_caterpillar_to_tree(
                        d, make_leaf(d), side_list, cert_trees
                    )
                    verify_tree(lifted_tree, f_set, k_limit=k)
                    assert lifted_tree[0] <= c
                    fp.add(c)
                    cert_trees[c] = lifted_tree
                    counts["D"] += 1
                    changed = True
                    break
    if frozenset() in fp:
        verify_tree(cert_trees[frozenset()], f_set, k_limit=k)
        return True, cert_trees[frozenset()], counts
    return False, None, counts


def exact_kres(f_list, k, limit=5000):
    known = set(f_list)
    changed = True
    while changed:
        changed = False
        if frozenset() in known:
            return True
        klist = list(known)
        short = [cl for cl in klist if len(cl) <= k]
        for s in short:
            for cl in klist:
                r = resolve(s, cl)
                if r is not None and r not in known:
                    known.add(r)
                    changed = True
                    if not r:
                        return True
                    assert len(known) < limit, "exact_kres hit limit"
    return frozenset() in known


def make_php(pigeons, holes):
    def var(i, j):
        return i * holes + j + 1

    f_list = []
    for i in range(pigeons):
        f_list.append(frozenset(var(i, j) for j in range(holes)))
    for j in range(holes):
        for i1 in range(pigeons):
            for i2 in range(i1 + 1, pigeons):
                f_list.append(frozenset([-var(i1, j), -var(i2, j)]))
    return f_list


def rand_clause(rng, n, lo, hi):
    sz = rng.randint(lo, min(hi, n))
    vs = rng.sample(range(1, n + 1), sz)
    return frozenset(v if rng.randrange(2) == 0 else -v for v in vs)


def main():
    rng = random.Random(20261221)

    # TEST 1: Lemma 2 IRES-TOP on unit-consistent S (C = bot) + strict regularity check
    crafted = [
        ([frozenset([-1, 2]), frozenset([-1, -2])], frozenset([1]), False),  # 1310.7627v2 L2553
        ([frozenset([-1, 2]), frozenset([-2, 3]), frozenset([-3]), frozenset([-2, 1])], frozenset([1, 2]), True),
        ([frozenset([-1, 2]), frozenset([-2, 1]), frozenset([-1, -2])], frozenset([1, 2]), False),
        ([frozenset([-1, 3]), frozenset([-2, -3])], frozenset([1, 2]), False),
        ([frozenset([-1, 2]), frozenset([-2, 3]), frozenset([-3, 1]), frozenset([-1, -2]), frozenset([-2, -3]), frozenset([-3, -1])], frozenset([1, 2, 3]), False),
    ]
    for s_list, d, expected in crafted:
        u, trace = unit_prop(s_list)
        assert u is not None
        pred = all(-l in u for l in d)
        assert pred == expected
        assert bfs_caterpillar(s_list, d, frozenset()) == expected
        if pred:
            rnd, reason = trace
            build_caterpillar_chain(d, frozenset(), set(s_list), u, rnd, reason)

    # Also verify general IRES-TOP can be YES or NO when r_1(S) = {bot}:
    s_no = [frozenset([1]), frozenset([-1])]
    assert unit_prop(s_no)[0] is None and bfs_caterpillar(s_no, frozenset([2, 3]), frozenset()) is False
    s_yes = [frozenset([1]), frozenset([-1]), frozenset([-2, 1])]
    assert unit_prop(s_yes)[0] is None and bfs_caterpillar(s_yes, frozenset([2]), frozenset()) is True

    yes1 = 0
    no1 = 0
    for t in range(1500):
        n = rng.choice([4, 5, 6])
        m = rng.randint(2, 12)
        s_list = [rand_clause(rng, n, 1, 3) for _ in range(m)]
        if t % 3 == 0:
            s_list.append(frozenset([rng.choice([-1, 1]) * rng.randint(1, n)]))
            s_list.append(frozenset([rng.choice([-1, 1]) * rng.randint(1, n)]))
        u, trace = unit_prop(s_list)
        if u is None:
            continue
        d = rand_clause(rng, n, 1, 4)
        pred = all(-l in u for l in d)
        bfs = bfs_caterpillar(s_list, d, frozenset())
        assert pred == bfs
        if pred:
            rnd, reason = trace
            build_caterpillar_chain(d, frozenset(), set(s_list), u, rnd, reason)
            yes1 += 1
        else:
            no1 += 1
    assert yes1 > 50 and no1 > 200
    print(f"TEST 1 (Lemma 2 unit-consistent IRES-TOP + regularity, yes={yes1}, no={no1}): PASS")

    # TEST 2: Lemma 2 general target C (consistent) AND Lemma 3 Case A/B (inconsistent)
    yes2 = 0
    no2 = 0
    case_a2 = 0
    case_b2 = 0
    for t in range(1500):
        n = 5
        m = rng.randint(4, 12)
        fp = {rand_clause(rng, n, 1, 3) for _ in range(m)}
        if t % 2 == 0:
            fp.add(rand_clause(rng, n, 1, 2))
        c = rand_clause(rng, n, 1, 2)
        rm = restrict_map(fp, c)
        res = unit_prop_stopping(rm)
        if res[0] is False:
            case_tag, raw_tree = build_lemma3_tree(c, fp, rm, cert_trees=None)
            verify_tree(raw_tree, fp, k_limit=None)
            assert raw_tree[0] <= c
            if case_tag == "A":
                case_a2 += 1
            else:
                case_b2 += 1
            continue
        _, u, rnd, reason_orig = res
        d = rand_clause(rng, n, 2, 4)
        pred = (not any(-l in d for l in c)) and all(-l in u for l in (d - c))
        bfs = bfs_caterpillar(fp, d, c)
        assert pred == bfs, f"Mismatch t={t}: pred={pred} bfs={bfs} d={d} c={c} fp={fp}"
        if pred:
            build_caterpillar_chain(d, c, fp, u, rnd, reason_orig)
            yes2 += 1
        else:
            no2 += 1
    assert yes2 > 20 and no2 > 100 and case_a2 > 5 and case_b2 > 20
    print(f"TEST 2 (Lemma 2 general C: yes={yes2}, no={no2}; Lemma 3: caseA={case_a2}, caseB={case_b2}): PASS")

    # TEST 3: Theorem 1 with FULL recursive F-tree verification vs exact BFS k-resolution
    assert poly_kres_certified([frozenset([1]), frozenset([-1])], 0)[0] is False
    assert poly_kres_certified([frozenset(), frozenset([1])], 0)[0] is True
    assert poly_kres_certified(make_php(3, 2), 1)[0] is False
    assert poly_kres_certified(make_php(3, 2), 2)[0] is True
    assert poly_kres_certified(make_php(4, 3), 1)[0] is False
    assert poly_kres_certified(make_php(4, 3), 2)[0] is False

    configs = [
        (1, 5, 80, 5, 14),
        (2, 5, 180, 7, 16),
        (2, 6, 80, 8, 18),
        (3, 5, 120, 7, 18),
        (4, 5, 60, 8, 18),
    ]
    total_y = 0
    total_n = 0
    tot_counts = {"A": 0, "B": 0, "D": 0}
    for k, n, trials, m_lo, m_hi in configs:
        y_cnt = 0
        n_cnt = 0
        for t in range(trials):
            m = rng.randint(m_lo, m_hi)
            f_set = {rand_clause(rng, n, 2 if t % 2 == 0 else 1, min(n, k + 3)) for _ in range(m)}
            f_list = list(f_set)
            p_ans, _, cnts = poly_kres_certified(f_list, k)
            e_ans = exact_kres(f_list, k)
            assert p_ans == e_ans, f"k={k} n={n} t={t}: poly={p_ans} exact={e_ans} F={f_list}"
            for key in tot_counts:
                tot_counts[key] += cnts[key]
            if p_ans:
                y_cnt += 1
            else:
                n_cnt += 1
        assert y_cnt > 0 and n_cnt > 0
        total_y += y_cnt
        total_n += n_cnt
    assert tot_counts["A"] > 0 and tot_counts["B"] > 0 and tot_counts["D"] > 0
    print(
        f"TEST 3 (Theorem 1 full F-trees vs exact k-res, k=1..4, yes={total_y}, no={total_n}, "
        f"steps A={tot_counts['A']}, B={tot_counts['B']}, D={tot_counts['D']}): PASS"
    )
    print("PASS")


if __name__ == "__main__":
    main()
