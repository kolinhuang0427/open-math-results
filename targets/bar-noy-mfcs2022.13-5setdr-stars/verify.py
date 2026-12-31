"""Exact zero-float verifier for the 5-Set-DR weighted star NP-hardness proof."""

import itertools
import random


def build_profile(n_vars, clauses):
    """Build the exact 5-Set-DR matrix D from a 3-SAT instance with distinct vars/clause."""
    m = len(clauses)
    verts = (
        ["r", "d1", "d2"]
        + [("x", i) for i in range(n_vars)]
        + [("nx", i) for i in range(n_vars)]
        + [("v", j) for j in range(m)]
        + [("y", j) for j in range(m)]
    )
    idx = {u: k for k, u in enumerate(verts)}
    lit_verts = [("x", i) for i in range(n_vars)] + [("nx", i) for i in range(n_vars)]
    D = {}

    def put(a, b, S):
        assert a != b
        key = (a, b) if idx[a] < idx[b] else (b, a)
        assert key not in D, f"Duplicate pair {key}"
        fs = frozenset(S)
        assert 1 <= len(fs) <= 5, f"Size {len(fs)} out of [1, 5] for {key}: {fs}"
        assert all(isinstance(t, int) and 1 <= t <= 6 for t in fs), f"Bad values {fs}"
        D[key] = fs

    # 1. Center and anchor distances
    put("r", "d1", {1})
    put("r", "d2", {1})
    put("d1", "d2", {2})

    r_dist = {"d1": {1}, "d2": {1}}
    for i in range(n_vars):
        r_dist[("x", i)] = {1, 2}
        r_dist[("nx", i)] = {1, 2}
        put("r", ("x", i), {1, 2})
        put("r", ("nx", i), {1, 2})
    for j in range(m):
        r_dist[("v", j)] = {1, 2, 3}
        r_dist[("y", j)] = {1, 3}
        put("r", ("v", j), {1, 2, 3})
        put("r", ("y", j), {1, 3})

    for b in ("d1", "d2"):
        for a in verts:
            if a in ("r", "d1", "d2"):
                continue
            put(b, a, {w + 1 for w in r_dist[a]})

    # 2. Variable consistency and literal-literal pairs
    for i in range(n_vars):
        put(("x", i), ("nx", i), {3})
    for p in range(len(lit_verts)):
        for q in range(p + 1, len(lit_verts)):
            a, b = lit_verts[p], lit_verts[q]
            if a[1] != b[1]:
                put(a, b, {2, 3, 4})

    # 3. Clause-gadget constraints
    for j, ((i1, s1), (i2, s2), (i3, s3)) in enumerate(clauses):
        assert len({i1, i2, i3}) == 3, "Each clause must use 3 distinct variables"
        u1 = ("x", i1) if s1 else ("nx", i1)
        nu2 = ("nx", i2) if s2 else ("x", i2)
        u3 = ("x", i3) if s3 else ("nx", i3)
        put(u1, ("v", j), {3, 4, 5})
        put(nu2, ("v", j), {2, 3, 4})
        put(("v", j), ("y", j), {2, 4, 5, 6})
        put(u3, ("y", j), {2, 3, 5})

    # 4. Remaining literal-clause and clause-clause pairs
    for j in range(m):
        for a in lit_verts:
            for cnode in (("v", j), ("y", j)):
                key = (a, cnode) if idx[a] < idx[cnode] else (cnode, a)
                if key not in D:
                    put(a, cnode, {2, 3, 4, 5})

    for j1 in range(m):
        for j2 in range(j1 + 1, m):
            put(("v", j1), ("v", j2), {2, 3, 4, 5, 6})
            put(("v", j1), ("y", j2), {2, 3, 4, 5, 6})
            put(("y", j1), ("v", j2), {2, 3, 4, 5, 6})
            put(("y", j1), ("y", j2), {2, 4, 6})

    expected_pairs = len(verts) * (len(verts) - 1) // 2
    assert len(D) == expected_pairs, f"Missing pairs: {len(D)} != {expected_pairs}"
    return verts, idx, D


def getD(D, idx, a, b):
    if a == b:
        return frozenset({0})
    return D[(a, b)] if idx[a] < idx[b] else D[(b, a)]


def check_non_r_centers_impossible(verts, idx, D):
    """Prove via exact integer bounds that no c != 'r' can center any realizing star."""
    for c in verts:
        if c == "r":
            continue
        if c == "d1":
            # d(r, d2) = d(d1, r) + d(d1, d2)
            sums = {a + b for a in getD(D, idx, c, "r") for b in getD(D, idx, c, "d2")}
            assert sums.isdisjoint(getD(D, idx, "r", "d2"))
        elif c == "d2":
            sums = {a + b for a in getD(D, idx, c, "r") for b in getD(D, idx, c, "d1")}
            assert sums.isdisjoint(getD(D, idx, "r", "d1"))
        else:
            sums = {a + b for a in getD(D, idx, c, "d1") for b in getD(D, idx, c, "d2")}
            assert sums.isdisjoint(getD(D, idx, "d1", "d2"))


def realize_from_assignment(verts, idx, D, n_vars, clauses, alpha):
    """Construct the completeness witness star for a satisfying assignment alpha."""
    w = {"d1": 1, "d2": 1}
    for i in range(n_vars):
        w[("x", i)] = 2 if alpha[i] else 1
        w[("nx", i)] = 3 - w[("x", i)]
    for j, ((i1, s1), (i2, s2), (i3, s3)) in enumerate(clauses):
        if alpha[i1] == s1:
            w[("v", j)], w[("y", j)] = 1, 1
        elif alpha[i2] == s2:
            w[("v", j)], w[("y", j)] = 3, 1
        else:
            assert alpha[i3] == s3
            w[("v", j)], w[("y", j)] = 2, 3
    leaves = [u for u in verts if u != "r"]
    for u in leaves:
        assert w[u] in getD(D, idx, "r", u), f"bad r-{u}: {w[u]}"
    for a in range(len(leaves)):
        for b in range(a + 1, len(leaves)):
            u, v = leaves[a], leaves[b]
            assert w[u] + w[v] in getD(D, idx, u, v), f"bad {u}-{v}: {w[u]+w[v]}"
    return w


def all_realizations_center(verts, idx, D, center):
    """Exact backtracking enumeration of all weighted star realizations centered at `center`."""
    others = [u for u in verts if u != center]
    doms = [sorted(getD(D, idx, center, u)) for u in others]
    sols = []
    assign = {}

    def bt(pos):
        if pos == len(others):
            sols.append(dict(assign))
            return
        u = others[pos]
        for val in doms[pos]:
            ok = True
            for prev in others[:pos]:
                if assign[prev] + val not in getD(D, idx, prev, u):
                    ok = False
                    break
            if ok:
                assign[u] = val
                bt(pos + 1)
                del assign[u]

    bt(0)
    return sols


def sat_models(n_vars, clauses):
    return {
        bits
        for bits in itertools.product([False, True], repeat=n_vars)
        if all(any(bits[i] == s for i, s in cl) for cl in clauses)
    }


def has_realization_for_fixed_alpha(idx, D, clauses, alpha):
    """Given fixed alpha, check whether ANY (v_j, y_j) assignments realize D."""
    m = len(clauses)
    var_w = {}
    for i, val in enumerate(alpha):
        var_w[("x", i)] = 2 if val else 1
        var_w[("nx", i)] = 1 if val else 2
    # Check each clause independently (since inter-clause pairs allow full sums)
    valid_cl = []
    for j in range(m):
        opts = []
        for wv in (1, 2, 3):
            for wy in (1, 3):
                if wv + wy not in getD(D, idx, ("v", j), ("y", j)):
                    continue
                ok = True
                for a, wa in var_w.items():
                    if wa + wv not in getD(D, idx, a, ("v", j)):
                        ok = False
                        break
                    if wa + wy not in getD(D, idx, a, ("y", j)):
                        ok = False
                        break
                if ok:
                    opts.append((wv, wy))
        valid_cl.append(opts)
    if any(not o for o in valid_cl):
        return False
    # Double-check all clause-clause pairs allow the full Cartesian product of options
    for j1 in range(m):
        for j2 in range(j1 + 1, m):
            for wv1, wy1 in valid_cl[j1]:
                for wv2, wy2 in valid_cl[j2]:
                    assert wv1 + wv2 in getD(D, idx, ("v", j1), ("v", j2))
                    assert wv1 + wy2 in getD(D, idx, ("v", j1), ("y", j2))
                    assert wy1 + wv2 in getD(D, idx, ("y", j1), ("v", j2))
                    assert wy1 + wy2 in getD(D, idx, ("y", j1), ("y", j2))
    return True


def main():
    # 0. Edge case: m = 0, n = 0 and n = 2
    for n0 in (0, 2):
        verts, idx, D = build_profile(n0, [])
        check_non_r_centers_impossible(verts, idx, D)
        for c in verts:
            sols = all_realizations_center(verts, idx, D, c)
            if c == "r":
                assert len(sols) == 2**n0
            else:
                assert len(sols) == 0
    print("PASS 0: m=0 edge cases (n=0, n=2), exhaustive over all centers")

    # 1. All 8 polarity combos of a single 3-SAT clause, exhaustive over ALL centers
    for pol in itertools.product([False, True], repeat=3):
        cl = [((0, pol[0]), (1, pol[1]), (2, pol[2]))]
        verts, idx, D = build_profile(3, cl)
        check_non_r_centers_impossible(verts, idx, D)
        for c in verts:
            sols = all_realizations_center(verts, idx, D, c)
            if c != "r":
                assert sols == []
            else:
                got = {tuple(s[("x", i)] == 2 for i in range(3)) for s in sols}
                exp = sat_models(3, cl)
                assert got == exp, f"{pol}: {got} != {exp}"
                for alpha in exp:
                    realize_from_assignment(verts, idx, D, 3, cl, alpha)
    print("PASS 1: all 8 single-clause polarities, exhaustive over all centers")

    # 2. Multi-clause SAT instances, exhaustive over ALL centers
    multi_cases = [
        (3, [((0, True), (1, True), (2, True)), ((0, False), (1, False), (2, False))]),
        (
            3,
            [
                ((0, True), (1, True), (2, True)),
                ((0, False), (1, True), (2, True)),
                ((0, True), (1, False), (2, True)),
            ],
        ),
    ]
    for k, (nv, cl) in enumerate(multi_cases):
        verts, idx, D = build_profile(nv, cl)
        check_non_r_centers_impossible(verts, idx, D)
        for c in verts:
            sols = all_realizations_center(verts, idx, D, c)
            if c != "r":
                assert sols == []
            else:
                got = {tuple(s[("x", i)] == 2 for i in range(nv)) for s in sols}
                exp = sat_models(nv, cl)
                assert got == exp
                for alpha in exp:
                    realize_from_assignment(verts, idx, D, nv, cl, alpha)
        print(f"PASS 2.{k}: {len(exp)} SAT models, {len(all_realizations_center(verts, idx, D, 'r'))} realizations, unique center r")

    # 3. Full 8-clause UNSAT formula on 3 variables
    unsat3 = [((0, s0), (1, s1), (2, s2)) for s0, s1, s2 in itertools.product([False, True], repeat=3)]
    verts, idx, D = build_profile(3, unsat3)
    check_non_r_centers_impossible(verts, idx, D)
    assert sat_models(3, unsat3) == set()
    for bits in itertools.product([False, True], repeat=3):
        assert not has_realization_for_fixed_alpha(idx, D, unsat3, bits)
    print("PASS 3: 3-var 8-clause UNSAT verified (no valid realization for any assignment or center)")

    # 4. 50 random 3-SAT formulas (n=3..5, m=1..10), incl. SAT and UNSAT
    rng = random.Random(20261230)
    sat_cnt = 0
    unsat_cnt = 0
    for _ in range(50):
        nv = rng.randint(3, 5)
        m = rng.randint(1, 10)
        cl = []
        for _ in range(m):
            vs = rng.sample(range(nv), 3)
            cl.append(tuple((v, rng.choice([False, True])) for v in vs))
        verts, idx, D = build_profile(nv, cl)
        check_non_r_centers_impossible(verts, idx, D)
        exp = sat_models(nv, cl)
        if exp:
            sat_cnt += 1
        else:
            unsat_cnt += 1
        got = set()
        for bits in itertools.product([False, True], repeat=nv):
            if has_realization_for_fixed_alpha(idx, D, cl, bits):
                got.add(bits)
                realize_from_assignment(verts, idx, D, nv, cl, bits)
        assert got == exp
    print(f"PASS 4: 50 random 3-SAT formulas verified ({sat_cnt} SAT, {unsat_cnt} UNSAT)")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
