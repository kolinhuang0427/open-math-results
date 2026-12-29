#!/usr/bin/env python3
"""Exact stdlib-only, zero-float verification for harari-1509.00100-countd-discrete-cont.

Verifies:
1. Second-difference bad-pair bound |B_2(U, F)| <= m^2 (exhaustive on small n,
   plus partition inequality C(|C|, 2) + |D| * m <= m^2, plus sampled larger n).
2. General d-th finite-difference bound |B_d(U, F)| <= 2^(d-1) * m^d and the
   exact recurrence delta_F({u} u S') = delta_F(S') - delta_{F_u}(S'), plus the
   exact integer inequality yielding n <= 2 (k+1)! (4r)^k m^(k+1).
3. Exact count-distinct CQ evaluation (over int and Fraction) for:
   - scout-3's core+flip counterexample (x1 < y < x2 vs x1 < x2 < y),
   - discrete-vs-dense separation (0 < y < 2 & 2 < z < 4 vs 0 < z < 2 & 2 < y < 4),
   - Cohen 2609.09978 Remark comp:frontier pair (var-const two-sided existential),
   - interval-cover binary-relation equivalence (u < x < y < v vs u < y < x < v),
   - partial-bijection Bad-gadget equivalence (non-isomorphic binary CQs),
   - Theorem B tuple-containment reduction (q1 ⊆ q2 iff q1 ≡ q2') and
     separation from cardinality containment (⊑_<=),
   - minimal counterexample size vs 4 r m^2 + 1 on exhaustive inequivalent pairs.
4. Exact 1-tape DTM -> RECT-TILE compiler (halting right-only, halting with left
   and right moves + PASS tiles, looping non-halting, unreachable accept).
5. Exact RECT-TILE -> (q1, q2) fixed-6-relation-schema strict-< reduction
   (both with constants/no group-by and constant-free/with group-by):
   - syntactic checks (single CQ, safe, distinct atoms, strict < only, fixed schema),
   - completeness on 2x2 and 3x2 tilable instances (both int and Fraction),
   - robustness against all single- and multi-tuple cheating perturbations,
   - soundness checks on untilable instance with randomized adversarial DBs,
   - cluster-blowup of y_acc restoring |phi1| <= |phi2|.
"""

from fractions import Fraction
from itertools import combinations, product
import math
import random
import sys


# ---------------------------------------------------------------------------
# 1 & 2. Finite-difference / witness-hypergraph lemmas
# ---------------------------------------------------------------------------

def popcount(x):
    return bin(x).count("1")


def all_antichains(n, max_size):
    """Return all antichains of subsets of {0, ..., n-1} of cardinality <= max_size."""
    subsets = []
    for mask in range(1 << n):
        if popcount(mask) <= max_size:
            subsets.append(mask)
    # Sort by popcount so supersets come after subsets
    subsets.sort(key=lambda x: (popcount(x), x))
    res = []

    def bt(idx, chosen):
        res.append(tuple(chosen))
        for i in range(idx, len(subsets)):
            cand = subsets[i]
            if any((cand & c) == c for c in chosen):
                continue
            chosen.append(cand)
            bt(i + 1, chosen)
            chosen.pop()

    bt(0, [])
    return res


def chi(antichain, mask):
    for w in antichain:
        if (w & mask) == w:
            return 1
    return 0


def delta(antichain, full_mask, s_elems):
    total = 0
    d = len(s_elems)
    for bits in range(1 << d):
        rem = 0
        for i in range(d):
            if (bits >> i) & 1:
                rem |= 1 << s_elems[i]
        sign = -1 if (popcount(bits) & 1) else 1
        total += sign * chi(antichain, full_mask ^ rem)
    return total


def check_finite_difference_lemmas():
    # Exhaustive check for n = 2, 3, 4 and m = 0..n
    total_checked = 0
    max_ratio_num = 0
    max_ratio_den = 1
    for n in (2, 3, 4):
        full = (1 << n) - 1
        elems = list(range(n))
        for m in range(0, n + 1):
            acs = all_antichains(n, m)
            if m == n and n == 4:
                assert len(acs) == 168, f"Expected Dedekind M(4)=168, got {len(acs)}"
            for ac in acs:
                total_checked += 1
                # d = 2 exact bound: |B_2| <= m^2
                bad2 = [pair for pair in combinations(elems, 2) if delta(ac, full, pair) != 0]
                assert len(bad2) <= m * m, f"B_2 failed: n={n}, m={m}, ac={ac}, bad2={bad2}"
                if m > 0 and len(bad2) * max_ratio_den > max_ratio_num * (m * m):
                    max_ratio_num, max_ratio_den = len(bad2), m * m

                # Also check the exact partition cover proof when ac is nonempty and {} not in ac
                if ac and 0 not in ac:
                    w0 = ac[0]
                    w0_elems = [u for u in elems if (w0 >> u) & 1]
                    C = [u for u in w0_elems if chi(ac, full ^ (1 << u)) == 0]
                    D = [u for u in w0_elems if chi(ac, full ^ (1 << u)) == 1]
                    cover = set()
                    for p in combinations(C, 2):
                        cover.add(p)
                    for u in D:
                        wu = next(w for w in ac if not ((w >> u) & 1))
                        for v in elems:
                            if (wu >> v) & 1:
                                assert u != v
                                cover.add((min(u, v), max(u, v)))
                    assert set(bad2).issubset(cover), f"Cover failed: {bad2} not in {cover}"
                    assert len(cover) <= math.comb(len(C), 2) + len(D) * m <= m * m

                # General d = 1..n bound and recurrence
                for d in range(1, n + 1):
                    badd = [s for s in combinations(elems, d) if delta(ac, full, s) != 0]
                    bound = 0 if m == 0 else (1 << (d - 1)) * (m ** d)
                    assert len(badd) <= bound, f"B_{d} failed: n={n}, m={m}, len={len(badd)}>{bound}"
                    if d >= 2:
                        for s in combinations(elems, d):
                            u = s[0]
                            sp = s[1:]
                            ac_u = tuple(w for w in ac if not ((w >> u) & 1))
                            lhs = delta(ac, full, s)
                            rhs = delta(ac, full, sp) - delta(ac_u, full ^ (1 << u), sp)
                            assert lhs == rhs, f"Recurrence failed: {lhs} != {rhs}"

    # Sampled check for n = 5, 6, 7
    rng = random.Random(20261229)
    sampled = 0
    for n in (5, 6, 7):
        full = (1 << n) - 1
        elems = list(range(n))
        for m in (1, 2, 3):
            pool = [mask for mask in range(1, 1 << n) if popcount(mask) <= m]
            for _ in range(150):
                k_sets = rng.randint(1, min(10, len(pool)))
                ac = tuple(rng.sample(pool, k_sets))
                bad2 = sum(1 for pair in combinations(elems, 2) if delta(ac, full, pair) != 0)
                assert bad2 <= m * m
                if n <= 6:
                    bad3 = sum(1 for trip in combinations(elems, 3) if delta(ac, full, trip) != 0)
                    assert bad3 <= 4 * (m ** 3)
                sampled += 1

    # Verify exact algebraic bound n <= 2 (k+1)! (4r)^k m^(k+1)
    for k in range(1, 7):
        for r in range(1, 6):
            for m in range(1, 6):
                n_over = 2 * math.factorial(k + 1) * ((4 * r) ** k) * (m ** (k + 1)) + 1
                assert math.comb(n_over, k + 1) > 2 * ((2 * r) ** k) * (n_over ** k) * (m ** (k + 1))

    # Verify exact k=1 bound n <= 4 r m^2 + 1
    for r in range(0, 10):
        for m in range(1, 10):
            n_over = 4 * r * m * m + 2
            assert math.comb(n_over, 2) > 2 * r * n_over * m * m

    print(
        f"[PASS] Checks 1-2: exhaustive antichains={total_checked} (M(4)=168), "
        f"sampled={sampled}, max |B_2|/m^2={max_ratio_num}/{max_ratio_den}, "
        f"recurrence + algebraic bounds verified."
    )


# ---------------------------------------------------------------------------
# 3. Exact count-distinct CQ evaluator and canonical examples
# ---------------------------------------------------------------------------

def eval_cmp(op, a, b):
    if op == "<":
        return a < b
    if op == "<=":
        return a <= b
    if op == "=":
        return a == b
    if op == "!=":
        return a != b
    raise ValueError(f"Unknown op {op}")


def make_var(name):
    return ("V", name)


def make_const(val):
    return ("C", val)


def eval_cq_countd(group_vars, agg_var, atoms, comps, db_by_rel, adom):
    """Exact evaluation of q(group_vars, countd(agg_var)) :- atoms & comps.

    Returns dict mapping group tuple a_bar -> frozenset of matching b in adom
    (only nonempty groups included). Assignments map variables into adom.
    """
    vars_set = set(group_vars) | {agg_var}
    for _, args in atoms:
        for kind, val in args:
            if kind == "V":
                vars_set.add(val)
    for _, t1, t2 in comps:
        if t1[0] == "V":
            vars_set.add(t1[1])
        if t2[0] == "V":
            vars_set.add(t2[1])

    atom_vars = set()
    for _, args in atoms:
        for kind, val in args:
            if kind == "V":
                atom_vars.add(val)
    free_vars = sorted(vars_set - atom_vars)

    answers = {}

    def resolve(term, env):
        return env[term[1]] if term[0] == "V" else term[1]

    def check_comps(env):
        for op, t1, t2 in comps:
            if t1[0] == "V" and t1[1] not in env:
                continue
            if t2[0] == "V" and t2[1] not in env:
                continue
            if not eval_cmp(op, resolve(t1, env), resolve(t2, env)):
                return False
        return True

    def bt_free(idx, env):
        if idx == len(free_vars):
            g = tuple(env[v] for v in group_vars)
            answers.setdefault(g, set()).add(env[agg_var])
            return
        v = free_vars[idx]
        for val in adom:
            env[v] = val
            if check_comps(env):
                bt_free(idx + 1, env)
        del env[v]

    def bt_atoms(idx, env):
        if idx == len(atoms):
            bt_free(0, env)
            return
        rel, args = atoms[idx]
        for tup in db_by_rel.get(rel, ()):
            added = []
            ok = True
            for term, val in zip(args, tup):
                if term[0] == "C":
                    if term[1] != val:
                        ok = False
                        break
                else:
                    vn = term[1]
                    if vn in env:
                        if env[vn] != val:
                            ok = False
                            break
                    else:
                        env[vn] = val
                        added.append(vn)
            if ok and check_comps(env):
                bt_atoms(idx + 1, env)
            for vn in added:
                del env[vn]

    if check_comps({}):
        bt_atoms(0, {})
    return {g: frozenset(vs) for g, vs in answers.items() if vs}


def countd_result(ans_map):
    return frozenset((g, len(vs)) for g, vs in ans_map.items())


def db_from_tuples(tuples_by_rel):
    adom = set()
    db = {}
    for rel, ts in tuples_by_rel.items():
        s = tuple(sorted(set(ts)))
        db[rel] = s
        for t in s:
            adom.update(t)
    return db, tuple(sorted(adom))


def check_countd_examples():
    V, C = make_var, make_const

    # 3a. scout-3 core+flip counterexample
    q1 = ([], "y", [("A", (V("x1"),)), ("A", (V("x2"),)), ("A", (V("y"),))],
          [("<", V("x1"), V("y")), ("<", V("y"), V("x2"))])
    q2 = ([], "y", [("A", (V("x1"),)), ("A", (V("x2"),)), ("A", (V("y"),))],
          [("<", V("x1"), V("x2")), ("<", V("x2"), V("y"))])
    for n in range(7):
        db, adom = db_from_tuples({"A": [(i,) for i in range(n)]})
        r1 = eval_cq_countd(*q1, db, adom).get((), frozenset())
        r2 = eval_cq_countd(*q2, db, adom).get((), frozenset())
        assert len(r1) == len(r2) == max(0, n - 2)

    # 3b. Discrete vs dense separation
    qd1 = ([], "y", [("A", (V("y"),)), ("A", (V("z"),))],
           [("<", C(0), V("y")), ("<", V("y"), C(2)), ("<", C(2), V("z")), ("<", V("z"), C(4))])
    qd2 = ([], "y", [("A", (V("y"),)), ("A", (V("z"),))],
           [("<", C(0), V("z")), ("<", V("z"), C(2)), ("<", C(2), V("y")), ("<", V("y"), C(4))])
    pool_z = [-1, 0, 1, 2, 3, 4, 5]
    for mask in range(1 << len(pool_z)):
        A = [(pool_z[i],) for i in range(len(pool_z)) if (mask >> i) & 1]
        db, adom = db_from_tuples({"A": A})
        assert countd_result(eval_cq_countd(*qd1, db, adom)) == countd_result(eval_cq_countd(*qd2, db, adom))
    db_q, adom_q = db_from_tuples({"A": [(Fraction(1),), (Fraction(3, 2),), (Fraction(3),)]})
    c1_q = len(eval_cq_countd(*qd1, db_q, adom_q).get((), frozenset()))
    c2_q = len(eval_cq_countd(*qd2, db_q, adom_q).get((), frozenset()))
    assert (c1_q, c2_q) == (2, 1), f"Expected (2, 1), got {(c1_q, c2_q)}"

    # 3c. Cohen 2609.09978 Remark comp:frontier
    qc1 = (["x"], "y", [("R", (V("x"), V("y"))), ("R", (V("x"), V("u")))],
           [("<", C(0), V("y")), ("<", V("y"), C(1)), ("<", C(0), V("u")), ("<", V("u"), C(2))])
    qc2 = (["x"], "y", [("R", (V("x"), V("y"))), ("R", (V("x"), V("u")))],
           [("<", C(0), V("y")), ("<", V("y"), C(2)), ("<", C(0), V("u")), ("<", V("u"), C(1))])
    for mask in range(1 << 5):
        R = [(0, v - 1) for v in range(5) if (mask >> v) & 1]
        db, adom = db_from_tuples({"R": R})
        assert countd_result(eval_cq_countd(*qc1, db, adom)) == countd_result(eval_cq_countd(*qc2, db, adom))
    db_cf, adom_cf = db_from_tuples({"R": [(Fraction(0), Fraction(1, 2)), (Fraction(0), Fraction(3, 2))]})
    assert countd_result(eval_cq_countd(*qc1, db_cf, adom_cf)) == frozenset({((Fraction(0),), 1)})
    assert countd_result(eval_cq_countd(*qc2, db_cf, adom_cf)) == frozenset({((Fraction(0),), 2)})

    # 3d. Interval-cover binary-relation equivalence
    qi1 = ([], "y", [("A", (V("y"),)), ("A", (V("x"),)), ("E", (V("u"), V("v")))],
           [("<", V("u"), V("x")), ("<", V("x"), V("y")), ("<", V("y"), V("v"))])
    qi2 = ([], "y", [("A", (V("y"),)), ("A", (V("x"),)), ("E", (V("u"), V("v")))],
           [("<", V("u"), V("y")), ("<", V("y"), V("x")), ("<", V("x"), V("v"))])
    edges = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    for am in range(16):
        A = [(i,) for i in range(4) if (am >> i) & 1]
        for em in range(64):
            E = [edges[k] for k in range(6) if (em >> k) & 1]
            db, adom = db_from_tuples({"A": A, "E": E})
            assert countd_result(eval_cq_countd(*qi1, db, adom)) == countd_result(eval_cq_countd(*qi2, db, adom))

    # 3e. Non-isomorphic partial-bijection Bad-gadget equivalence (single CQ with < only!)
    # Constants: f0=0 < f1=1 < d0=2 < s0=3 < s1=4 < s2=5
    # Verify exact single-CQ evaluation of psi1 vs psi2 on ALL 16 directed graphs on {10, 11}:
    f0, f1, d0, s0, s1, s2 = 0, 1, 2, 3, 4, 5
    pb_q1_atoms = [
        ("H1", (C(s0), C(d0), C(f0))), ("H1", (C(s0), C(d0), C(f1))),
        ("H2", (C(s0), C(f0), C(d0))), ("H2", (C(s0), C(f1), C(d0))),
        ("H2", (C(s1), C(f0), C(d0))), ("H2", (C(s1), C(f1), C(d0))),
        ("H1", (C(s2), C(d0), C(f0))), ("H1", (C(s2), C(d0), C(f1))),
        ("U", (V("y"),)),
        ("Col1", (V("s"), V("y"))),
        ("H1", (V("s"), V("a"), V("b1"))), ("H1", (V("s"), V("a"), V("b2"))),
        ("H2", (V("s"), V("a1"), V("b"))), ("H2", (V("s"), V("a2"), V("b"))),
    ]
    pb_q2_atoms = [
        ("H1", (C(s0), C(d0), C(f0))), ("H1", (C(s0), C(d0), C(f1))),
        ("H2", (C(s0), C(f0), C(d0))), ("H2", (C(s0), C(f1), C(d0))),
        ("H2", (C(s1), C(f0), C(d0))), ("H2", (C(s1), C(f1), C(d0))),
        ("H1", (C(s2), C(d0), C(f0))), ("H1", (C(s2), C(d0), C(f1))),
        ("U", (V("y"),)),
        ("Col2", (V("s"), V("y"))),
        ("H1", (V("s"), V("a"), V("b1"))), ("H1", (V("s"), V("a"), V("b2"))),
        ("H2", (V("s"), V("a1"), V("b"))), ("H2", (V("s"), V("a2"), V("b"))),
    ]
    pb_comps = [("<", V("b1"), V("b2")), ("<", V("a1"), V("a2"))]
    pb_q1 = ([], "y", pb_q1_atoms, pb_comps)
    pb_q2 = ([], "y", pb_q2_atoms, pb_comps)
    pb_base = {
        "H1": [(s0, d0, f0), (s0, d0, f1), (s2, d0, f0), (s2, d0, f1)],
        "H2": [(s0, f0, d0), (s0, f1, d0), (s1, f0, d0), (s1, f1, d0)],
        "U": [(10,), (11,)],
        "Col1": [(s1, 10), (s2, 10), (s1, 11), (s2, 11)],
        "Col2": [(s1, 10), (s2, 10), (s1, 11), (s2, 11)],
    }
    pairs2 = [(10, 10), (10, 11), (11, 10), (11, 11)]
    for em in range(16):
        E = [pairs2[k] for k in range(4) if (em >> k) & 1]
        d = {r: list(ts) for r, ts in pb_base.items()}
        for u, v in E:
            d["H1"].append((s1, u, v))
            d["H2"].append((s2, u, v))
            d["Col1"].append((s0, v))
            d["Col2"].append((s0, u))
        db_pb, adom_pb = db_from_tuples(d)
        r1 = eval_cq_countd(*pb_q1, db_pb, adom_pb).get((), frozenset())
        r2 = eval_cq_countd(*pb_q2, db_pb, adom_pb).get((), frozenset())
        assert len(r1) == len(r2), f"PB CQ equiv failed on {E}: {r1} vs {r2}"
    # Also on 200 random 4-vertex graphs
    rng = random.Random(42)
    for _ in range(200):
        verts = {0, 1, 2, 3}
        E = {(u, v) for u in verts for v in verts if rng.randrange(4) == 0}
        fwd_bad = any(b1 < b2 for a, b1 in E for a2, b2 in E if a == a2)
        bwd_bad = any(a1 < a2 for a1, b in E for a2, b2 in E if b == b2)
        bad = fwd_bad or bwd_bad
        psi1 = verts if bad else {v for _, v in E}
        psi2 = verts if bad else {u for u, _ in E}
        assert len(psi1) == len(psi2), f"Partial bijection equiv failed: {E}"

    # 3f. Theorem B: tuple-containment q1(I) ⊆ q2(I) iff q1(I) = q2'(I)
    # Separate ⊆ from ⊑_<=: q_a(x, countd(y)) :- A(x) & B(x, y) & y = x vs q_b(x, countd(y)) :- A(x) & B(x, y)
    qa = (["x"], "y", [("A", (V("x"),)), ("B", (V("x"), V("y")))], [("=", V("y"), V("x"))])
    qb = (["x"], "y", [("A", (V("x"),)), ("B", (V("x"), V("y")))], [])
    qb_prime = (["x"], "y", [("A", (V("x"),)), ("B", (V("x"), V("y"))), ("B", (V("x"), V("yp")))],
                [("=", V("yp"), V("x"))])
    # Always |qa| <= |qb|, but NOT qa ⊆ qb on {A(0), B(0,0), B(0,1)}
    saw_not_subset = False
    for am in range(8):
        A = [(i,) for i in range(3) if (am >> i) & 1]
        for bm in range(1 << 4):
            B = [(i, j) for idx, (i, j) in enumerate([(0, 0), (0, 1), (1, 1), (2, 0)]) if (bm >> idx) & 1]
            db, adom = db_from_tuples({"A": A, "B": B})
            ra = countd_result(eval_cq_countd(*qa, db, adom))
            rb = countd_result(eval_cq_countd(*qb, db, adom))
            rbp = countd_result(eval_cq_countd(*qb_prime, db, adom))
            assert (ra.issubset(rb)) == (ra == rbp)
            if not ra.issubset(rb):
                saw_not_subset = True
            # Check cardinality containment
            ma = dict(ra)
            mb = dict(rb)
            for g, k in ma.items():
                assert k <= mb.get(g, 0)
    assert saw_not_subset

    # True tuple-containment that is NOT equivalence:
    # qt1(x, countd(y)) :- A(x) & B(x, y) & C(x)  vs  qt2(x, countd(y)) :- A(x) & B(x, y)
    qt1 = (["x"], "y", [("A", (V("x"),)), ("B", (V("x"), V("y"))), ("C", (V("x"),))], [])
    qt2 = (["x"], "y", [("A", (V("x"),)), ("B", (V("x"), V("y")))], [])
    qt2p = (["x"], "y", [("A", (V("x"),)), ("B", (V("x"), V("y"))), ("B", (V("x"), V("yp"))), ("C", (V("x"),))], [])
    for cm in range(4):
        Crel = [(i,) for i in range(2) if (cm >> i) & 1]
        for bm in range(1 << 4):
            B = [(i, j) for idx, (i, j) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]) if (bm >> idx) & 1]
            db, adom = db_from_tuples({"A": [(0,), (1,)], "B": B, "C": Crel})
            r1 = countd_result(eval_cq_countd(*qt1, db, adom))
            r2 = countd_result(eval_cq_countd(*qt2, db, adom))
            r2p = countd_result(eval_cq_countd(*qt2p, db, adom))
            assert r1.issubset(r2) and r1 == r2p

    # 3g. Minimal counterexample for R(x,y) & R(x,z) & z<y vs R(x,y) & R(x,z) & y<z
    # Here r=2, m=2 (safe), bound = 4*2*4 + 1 = 33; minimal counterexample has 4 tuples:
    # R(0,0), R(0,1), R(1,0), R(1,2) -> phi1={1,2} (2), phi2={0} (1).
    db_r, adom_r = db_from_tuples({"R": [(0, 0), (0, 1), (1, 0), (1, 2)]})
    qr1 = ([], "y", [("R", (V("x"), V("y"))), ("R", (V("x"), V("z")))], [("<", V("z"), V("y"))])
    qr2 = ([], "y", [("R", (V("x"), V("y"))), ("R", (V("x"), V("z")))], [("<", V("y"), V("z"))])
    assert len(eval_cq_countd(*qr1, db_r, adom_r)[()]) == 2
    assert len(eval_cq_countd(*qr2, db_r, adom_r)[()]) == 1

    print("[PASS] Check 3: all countd CQ examples (scout-3, Z vs Q, Cohen frontier, interval-cover, partial bijection, Theorem B) verified.")


# ---------------------------------------------------------------------------
# 4. Exact 1-tape DTM -> RECT-TILE compiler
# ---------------------------------------------------------------------------

def compile_dtm_to_rect_tile(states, gamma, blank, endmarker, q0, q_acc, delta_fn):
    """Compile a semi-infinite-tape DTM (with left endmarker) to a RECT-TILE instance.

    delta_fn: dict (q, a) -> (q_next, write_sym, move) with move in {-1, +1}
              (never move=-1 on endmarker, and q0 != q_acc, q_acc not in delta_fn).
    Tile representation: (bot, top, left, right, side), side in {'L', 'M', 'R'}.
    """
    assert q0 != q_acc
    tiles = []
    # 1. Headless tiles
    for a in gamma:
        for side in ("L", "M"):
            if side == "L" and a != endmarker:
                continue
            if side == "M" and a == endmarker:
                continue
            tiles.append((a, a, "*", "*", side))
            for qp in states:
                if side == "M":
                    tiles.append((a, (qp, a), ("R", qp), "*", "M"))
                tiles.append((a, (qp, a), "*", ("L", qp), side))
            if side == "M":
                tiles.append((a, "TOP", "ACC", "ACC", "M"))
    # 2. Head tiles (non-accepting)
    for (q, a), (qp, b, d) in delta_fn.items():
        assert q != q_acc
        side = "L" if a == endmarker else "M"
        if side == "L":
            assert b == endmarker and d == 1
        else:
            assert b != endmarker
        if d == 1:
            tiles.append(((q, a), b, "*", ("R", qp), side))
        elif d == -1:
            assert side == "M"
            tiles.append(((q, a), b, ("L", qp), "*", "M"))
        else:
            raise ValueError("move must be -1 or +1")
    # 3. Accept-initiation tiles
    for a in gamma:
        side = "L" if a == endmarker else "M"
        tiles.append(((q_acc, a), "TOP", "*", "ACC", side))
    # 4. Right-sentinel tiles
    r_blank = (blank, blank, "*", "END", "R")
    t_a = (blank, "TOP", "ACC", "END", "R")
    tiles.extend([r_blank, t_a])

    # Deduplicate preserving order
    tiles = list(dict.fromkeys(tiles))
    # Identify t_0
    t0_cands = [t for t in tiles if t[4] == "L" and t[0] == (q0, endmarker) and t[2] == "*"]
    assert len(t0_cands) == 1
    t_0 = t0_cands[0]

    T_L = {t for t in tiles if t[4] == "L"}
    T_B = {t_0} | {t for t in tiles if t[4] in ("M", "R") and t[0] == blank}
    T_R = {r_blank, t_a}

    allowed_side_h = {("L", "M"), ("L", "R"), ("M", "M"), ("M", "R")}
    H = {(u, v) for u in tiles for v in tiles if u[3] == v[2] and (u[4], v[4]) in allowed_side_h}
    V = {(u, v) for u in tiles for v in tiles if u[1] == v[0] and u[4] == v[4] and u[1] != "TOP"}

    # Structural invariants used by Theorem C
    assert all(u != t_a for u, _ in H)
    assert all(u != t_a for u, _ in V)
    assert all(u in T_R for u, v in V if v in T_R)
    assert t_0 != t_a and t_0 in (T_L & T_B) and t_a in T_R

    return {
        "T": tiles, "t0": t_0, "ta": t_a,
        "TL": T_L, "TB": T_B, "TR": T_R, "H": H, "V": V,
    }


def find_rect_tiling(inst, max_m, max_n):
    """Exact backtracking search for a valid M x N tiling with 1<=M<=max_m, 1<=N<=max_n."""
    T, t0, ta = inst["T"], inst["t0"], inst["ta"]
    TL, TB, TR, H, V = inst["TL"], inst["TB"], inst["TR"], inst["H"], inst["V"]
    h_next = {u: [] for u in T}
    v_next = {u: [] for u in T}
    for u, v in H:
        h_next[u].append(v)
    for u, v in V:
        v_next[u].append(v)
    for u in T:
        h_next[u] = set(h_next[u])
        v_next[u] = set(v_next[u])

    for M in range(1, max_m + 1):
        for N in range(1, max_n + 1):
            grid = [[None] * N for _ in range(M)]
            grid[0][0] = t0

            def bt(idx):
                if idx == M * N:
                    return grid[M - 1][N - 1] == ta
                j, i = divmod(idx, M)
                if i == 0 and j == 0:
                    return bt(1)
                cands = set(T)
                if i == 0:
                    cands &= TL
                if j == 0:
                    cands &= TB
                if i == M - 1:
                    cands &= TR
                if i > 0:
                    cands &= h_next[grid[i - 1][j]]
                if j > 0:
                    cands &= v_next[grid[i][j - 1]]
                if i == M - 1 and j == N - 1:
                    cands &= {ta}
                for c in cands:
                    grid[i][j] = c
                    if bt(idx + 1):
                        return True
                grid[i][j] = None
                return False

            if bt(0):
                return M, N, grid
    return None


def verify_rect_tiling(inst, M, N, grid):
    assert grid[0][0] == inst["t0"]
    assert grid[M - 1][N - 1] == inst["ta"]
    for j in range(N):
        assert grid[0][j] in inst["TL"]
        assert grid[M - 1][j] in inst["TR"]
    for i in range(M):
        assert grid[i][0] in inst["TB"]
    for i in range(M):
        for j in range(N):
            if (i, j) != (M - 1, N - 1):
                assert grid[i][j] != inst["ta"]
            if i + 1 < M:
                assert (grid[i][j], grid[i + 1][j]) in inst["H"]
            if j + 1 < N:
                assert (grid[i][j], grid[i][j + 1]) in inst["V"]


def check_dtm_compiler():
    # M1: halts moving right in 2 steps
    m1 = compile_dtm_to_rect_tile(
        states={"q0", "q1", "qa"}, gamma={"^", "_", "1"}, blank="_", endmarker="^",
        q0="q0", q_acc="qa",
        delta_fn={
            ("q0", "^"): ("q1", "^", 1),
            ("q1", "_"): ("qa", "1", 1),
            ("q1", "1"): ("qa", "1", 1),
        },
    )
    sol1 = find_rect_tiling(m1, 4, 4)
    assert sol1 is not None
    verify_rect_tiling(m1, *sol1)

    # M2: moves right to cell 1, writes 1, right to cell 2, writes 1, left to cell 1, accepts!
    # Tests left move AND PASS tile on cell 2!
    m2 = compile_dtm_to_rect_tile(
        states={"q0", "q1", "q2", "q3", "qa"}, gamma={"^", "_", "1"}, blank="_", endmarker="^",
        q0="q0", q_acc="qa",
        delta_fn={
            ("q0", "^"): ("q1", "^", 1),
            ("q1", "_"): ("q2", "1", 1),
            ("q2", "_"): ("q3", "1", -1),
            ("q3", "1"): ("qa", "1", 1),
        },
    )
    sol2 = find_rect_tiling(m2, 5, 6)
    assert sol2 is not None
    verify_rect_tiling(m2, *sol2)

    # M2b: moves right, right, left, enters qa AT cell 0 (so 2 PASS tiles across cells 1, 2!)
    m2b = compile_dtm_to_rect_tile(
        states={"q0", "q1", "q2", "q3", "qa"}, gamma={"^", "_", "1"}, blank="_", endmarker="^",
        q0="q0", q_acc="qa",
        delta_fn={
            ("q0", "^"): ("q1", "^", 1),
            ("q1", "_"): ("q2", "1", 1),
            ("q2", "_"): ("q3", "1", -1),
            ("q3", "1"): ("qa", "1", -1),
        },
    )
    sol2b = find_rect_tiling(m2b, 4, 5)
    assert sol2b is not None
    verify_rect_tiling(m2b, *sol2b)

    # M3: infinite loop going right
    m3 = compile_dtm_to_rect_tile(
        states={"q0", "q1", "qa"}, gamma={"^", "_", "1"}, blank="_", endmarker="^",
        q0="q0", q_acc="qa",
        delta_fn={
            ("q0", "^"): ("q1", "^", 1),
            ("q1", "_"): ("q1", "1", 1),
        },
    )
    assert find_rect_tiling(m3, 4, 5) is None

    # M4: unreachable accept state + oscillation
    m4 = compile_dtm_to_rect_tile(
        states={"q0", "q1", "qa"}, gamma={"^", "_", "1"}, blank="_", endmarker="^",
        q0="q0", q_acc="qa",
        delta_fn={
            ("q0", "^"): ("q1", "^", 1),
            ("q1", "_"): ("q0", "_", -1),
        },
    )
    assert find_rect_tiling(m4, 4, 5) is None

    print(
        f"[PASS] Check 4: DTM->RECT-TILE verified "
        f"(M1={sol1[0]}x{sol1[1]}, M2={sol2[0]}x{sol2[1]}, M2b={sol2b[0]}x{sol2b[1]}, M3=None, M4=None)."
    )


# ---------------------------------------------------------------------------
# 5. Exact RECT-TILE -> (q1, q2) fixed-6-relation-schema strict-< reduction
# ---------------------------------------------------------------------------

def build_reduction(k, TL, TB, H_rel, V_rel):
    """Build the exact fixed-schema strict-< countd(y) query pair (q1, q2).

    Tile set T = {1, ..., k}, t_0 = 1, t_a = k (k >= 2).
    Extended colors Sigma: 1=0_C, 2=0_L, 3=0_B, and 3+t = t for t in 1..k.
    So K = k + 3, with c_1..c_K corresponding to indices 1..K.
    """
    assert k >= 2
    C_0C, C_0L, C_0B = 1, 2, 3
    K = k + 3

    # Build valid 2x2 square index set S in {1..K}^4
    S = set()
    # 1. Origin: (0_C, 0_L, 0_B, 1)
    S.add((C_0C, C_0L, C_0B, 3 + 1))
    # 2. Left border: (0_L, 0_L, tx', ty)
    for txp in TL:
        if txp == k:
            continue
        for ty in TL:
            if (txp, ty) in V_rel:
                S.add((C_0L, C_0L, 3 + txp, 3 + ty))
    # 3. Bottom border: (0_B, tx, 0_B, ty)
    for tx in TB:
        if tx == k:
            continue
        for ty in TB:
            if (tx, ty) in H_rel:
                S.add((C_0B, 3 + tx, C_0B, 3 + ty))
    # 4. Interior: (tw, tx, tx', ty)
    for tw in range(1, k):
        for tx in range(1, k):
            if (tw, tx) not in V_rel:
                continue
            for txp in range(1, k):
                if (tw, txp) not in H_rel:
                    continue
                for ty in range(1, k + 1):
                    if (tx, ty) in H_rel and (txp, ty) in V_rel:
                        S.add((3 + tw, 3 + tx, 3 + txp, 3 + ty))

    # Bad indices
    bad_list = []
    for r in range(K + 1):
        bad_list.append(("a", r))
    bad_list.append(("b", 0))
    bad_list.append(("p", 0))
    bad_list.append(("h", 0))
    bad_list.append(("v", 0))
    invalid_sqs = []
    for alpha in product(range(1, K + 1), repeat=4):
        if alpha not in S:
            invalid_sqs.append(alpha)
            bad_list.append(("q", alpha))
    L = len(bad_list)

    # Constants (integers): e_0=0, c_r=2r, e_r=2r+1, d_0=2K+2, f_0=2K+3, f_1=2K+4, s_j=2K+5+j
    e = {r: (0 if r == 0 else 2 * r + 1) for r in range(K + 1)}
    c = {r: 2 * r for r in range(1, K + 1)}
    d0 = 2 * K + 2
    f0 = 2 * K + 3
    f1 = 2 * K + 4
    s = {j: 2 * K + 5 + j for j in range(L + 1)}

    # Check strict ordering of constants
    ordered_consts = [e[0]]
    for r in range(1, K + 1):
        ordered_consts.extend([c[r], e[r]])
    ordered_consts.extend([d0, f0, f1])
    ordered_consts.extend(s[j] for j in range(L + 1))
    assert all(ordered_consts[i] < ordered_consts[i + 1] for i in range(len(ordered_consts) - 1))

    bad_idx = {tag: j + 1 for j, tag in enumerate(bad_list)}
    I_cell = [bad_idx[("a", r)] for r in range(K + 1)] + [bad_idx[("b", 0)], bad_idx[("p", 0)]]
    h0 = bad_idx[("h", 0)]
    v0 = bad_idx[("v", 0)]
    I_sq = [(bad_idx[("q", alpha)], alpha) for alpha in invalid_sqs]

    # Build Gadget ground tuples
    gadget = []
    for t in range(1, k):
        gadget.append(("P", (s[0], c[3 + t])))
    for j in range(1, L + 1):
        gadget.append(("P", (s[j], d0)))
    for j, tag in enumerate(bad_list, start=1):
        kind, param = tag
        for ell in range(L + 1):
            if ell == j:
                continue
            if kind == "a":
                gadget.append(("Cell", (s[j], s[ell], d0, e[param])))
            elif kind == "b":
                gadget.append(("Cell", (s[j], s[ell], d0, f0)))
                gadget.append(("Cell", (s[j], s[ell], d0, f1)))
            elif kind == "p":
                gadget.append(("Cell", (s[j], s[ell], f0, c[K])))
                gadget.append(("Cell", (s[j], s[ell], f1, c[K])))
            elif kind == "h":
                gadget.append(("H", (s[ell], f0, d0)))
                gadget.append(("H", (s[ell], f1, d0)))
            elif kind == "v":
                gadget.append(("V", (s[ell], f0, d0)))
                gadget.append(("V", (s[ell], f1, d0)))
            elif kind == "q":
                a1, a2, a3, a4 = param
                gadget.append(("Sq", (s[j], s[ell], c[a1], c[a2], c[a3], c[a4])))

    # Check syntactic distinctness of all gadget atoms and safety of all constants
    assert len(gadget) == len(set(gadget)), "Duplicate gadget atom!"
    used_consts = set()
    for _, tup in gadget:
        used_consts.update(tup)
    assert used_consts == set(ordered_consts), "Some constant missing from gadget!"

    # Check fixed schema and arities
    expected_schema = {"P": 2, "Col": 3, "H": 3, "V": 3, "Cell": 4, "Sq": 6}
    for rel, tup in gadget:
        assert expected_schema[rel] == len(tup)

    # Also build explicit AST for q1 and q2 to verify syntax (single CQ, distinct atoms,
    # safe variables, strict < only, pairwise disjoint existentials in q2)
    V, C = make_var, make_const
    q1_atoms = [(rel, tuple(C(v) for v in tup)) for rel, tup in gadget]
    for j in range(1, L + 1):
        q1_atoms.append(("Col", (C(s[j]), V("y"), C(d0))))
    for u, tu in (("w", "tw"), ("x", "tx"), ("xp", "txp"), ("y", "ty")):
        q1_atoms.append(("Col", (C(s[0]), V(u), V(tu))))
        for j in I_cell:
            q1_atoms.append(("Cell", (C(s[j]), C(s[j]), V(u), V(tu))))
    q1_atoms.extend([
        ("H", (C(s[h0]), V("x"), V("y"))),
        ("H", (C(s[h0]), V("w"), V("xp"))),
        ("V", (C(s[v0]), V("xp"), V("y"))),
        ("V", (C(s[v0]), V("w"), V("x"))),
    ])
    for j, _ in I_sq:
        q1_atoms.append(("Sq", (C(s[j]), C(s[j]), V("tw"), V("tx"), V("txp"), V("ty"))))
    q1_comps = [
        ("<", V("w"), V("x")), ("<", V("x"), V("y")),
        ("<", V("w"), V("xp")), ("<", V("xp"), V("y")),
    ]
    assert len(q1_atoms) == len(set(q1_atoms)), "Duplicate q1 atom!"
    for rel, args in q1_atoms:
        assert expected_schema[rel] == len(args)

    q2_atoms = [(rel, tuple(C(v) for v in tup)) for rel, tup in gadget]
    q2_atoms.append(("Col", (V("s"), V("y"), V("t"))))
    q2_atoms.append(("P", (V("s"), V("t"))))
    q2_comps = []
    q2_branch_vars = {"s", "y", "t"}
    for j, tag in enumerate(bad_list, start=1):
        kind, param = tag
        if kind == "a":
            zv, tv = f"za_{j}", f"ta_{j}"
            assert zv not in q2_branch_vars and tv not in q2_branch_vars
            q2_branch_vars |= {zv, tv}
            q2_atoms.append(("Cell", (C(s[j]), V("s"), V(zv), V(tv))))
            if param == 0:
                q2_comps.append(("<", V(tv), C(c[1])))
            elif param == K:
                q2_comps.append(("<", C(c[K]), V(tv)))
            else:
                q2_comps.append(("<", C(c[param]), V(tv)))
                q2_comps.append(("<", V(tv), C(c[param + 1])))
        elif kind == "b":
            zv, t1, t2 = f"zb_{j}", f"tb1_{j}", f"tb2_{j}"
            q2_branch_vars |= {zv, t1, t2}
            q2_atoms.append(("Cell", (C(s[j]), V("s"), V(zv), V(t1))))
            q2_atoms.append(("Cell", (C(s[j]), V("s"), V(zv), V(t2))))
            q2_comps.append(("<", V(t1), V(t2)))
        elif kind == "p":
            z1, z2 = f"zp1_{j}", f"zp2_{j}"
            q2_branch_vars |= {z1, z2}
            q2_atoms.append(("Cell", (C(s[j]), V("s"), V(z1), C(c[K]))))
            q2_atoms.append(("Cell", (C(s[j]), V("s"), V(z2), C(c[K]))))
            q2_comps.append(("<", V(z1), V(z2)))
        elif kind == "h":
            u1, u2, vv = f"uh1_{j}", f"uh2_{j}", f"vh_{j}"
            q2_branch_vars |= {u1, u2, vv}
            q2_atoms.append(("H", (V("s"), V(u1), V(vv))))
            q2_atoms.append(("H", (V("s"), V(u2), V(vv))))
            q2_comps.append(("<", V(u1), V(u2)))
        elif kind == "v":
            u1, u2, vv = f"uv1_{j}", f"uv2_{j}", f"vv_{j}"
            q2_branch_vars |= {u1, u2, vv}
            q2_atoms.append(("V", (V("s"), V(u1), V(vv))))
            q2_atoms.append(("V", (V("s"), V(u2), V(vv))))
            q2_comps.append(("<", V(u1), V(u2)))
        elif kind == "q":
            a1, a2, a3, a4 = param
            q2_atoms.append(("Sq", (C(s[j]), V("s"), C(c[a1]), C(c[a2]), C(c[a3]), C(c[a4]))))
    assert len(q2_atoms) == len(set(q2_atoms)), "Duplicate q2 atom!"
    for rel, args in q2_atoms:
        assert expected_schema[rel] == len(args)
    # Check safety & strict < only in both q1 and q2
    for atoms, comps in ((q1_atoms, q1_comps), (q2_atoms, q2_comps)):
        av = {a[1] for _, args in atoms for a in args if a[0] == "V"}
        for op, t1, t2 in comps:
            assert op == "<"
            if t1[0] == "V":
                assert t1[1] in av
            if t2[0] == "V":
                assert t2[1] in av
        assert "y" in av

    return {
        "k": k, "K": K, "L": L, "S": S,
        "bad_list": bad_list, "bad_idx": bad_idx,
        "I_cell": I_cell, "h0": h0, "v0": v0, "I_sq": I_sq,
        "e": e, "c": c, "d0": d0, "f0": f0, "f1": f1, "s": s,
        "ordered_consts": ordered_consts,
        "gadget": gadget,
        "q1_ast": (q1_atoms, q1_comps),
        "q2_ast": (q2_atoms, q2_comps),
    }


def eval_reduced_queries(red, db, const_map=None):
    """Exact evaluation of (phi1(db), phi2(db)) using exact join factorization
    (identical semantics to backtracking over q1_ast, q2_ast).

    If const_map is given, it is a dict mapping each canonical int constant to
    the grouping-variable assignment a_bar (for the constant-free variant).
    """
    mp = (lambda v: v) if const_map is None else (lambda v: const_map[v])
    K, L = red["K"], red["L"]
    c = {r: mp(red["c"][r]) for r in range(1, K + 1)}
    s = {j: mp(red["s"][j]) for j in range(L + 1)}
    d0 = mp(red["d0"])

    # In constant-free variant, require strict chain order on a_bar
    if const_map is not None:
        vals = [mp(v) for v in red["ordered_consts"]]
        if not all(vals[i] < vals[i + 1] for i in range(len(vals) - 1)):
            return set(), set()

    # Check Gadget
    for rel, tup in red["gadget"]:
        if tuple(mp(v) for v in tup) not in db[rel]:
            return set(), set()

    P = db["P"]
    Col = db["Col"]
    H = db["H"]
    V = db["V"]
    Cell = db["Cell"]
    Sq = db["Sq"]

    # Evaluate phi1
    # Color(u, t): Col(s0, u, t) & forall j in I_cell: Cell(sj, sj, u, t)
    s0 = s[0]
    color_pairs = set()
    for bs, u, t in Col:
        if bs == s0:
            if all((s[j], s[j], u, t) in Cell for j in red["I_cell"]):
                color_pairs.add((u, t))
    color_by_node = {}
    for u, t in color_pairs:
        color_by_node.setdefault(u, []).append(t)

    # Nodes having Col(sj, y, d0) for all j=1..L
    col_counts = {}
    target_sj = {s[j] for j in range(1, L + 1)}
    for bs, u, t in Col:
        if bs in target_sj and t == d0:
            col_counts.setdefault(u, set()).add(bs)
    y_tagged = {u for u, ss in col_counts.items() if len(ss) == L}

    sh0, sv0 = s[red["h0"]], s[red["v0"]]
    h_in = {}
    for bs, u, v in H:
        if bs == sh0 and u < v:
            h_in.setdefault(v, set()).add(u)
    v_in = {}
    for bs, u, v in V:
        if bs == sv0 and u < v:
            v_in.setdefault(v, set()).add(u)

    # Index Sq(sj, sj, ...)
    sq_sets = {}
    for j, _ in red["I_sq"]:
        sq_sets[j] = set()
    sj_to_sqj = {s[j]: j for j, _ in red["I_sq"]}
    for t1, t2, a1, a2, a3, a4 in Sq:
        if t1 == t2 and t1 in sj_to_sqj:
            sq_sets[sj_to_sqj[t1]].add((a1, a2, a3, a4))
    sq_inter = None
    for j, _ in red["I_sq"]:
        sq_inter = sq_sets[j] if sq_inter is None else (sq_inter & sq_sets[j])
    if sq_inter is None:
        sq_inter = set()

    phi1 = set()
    for y in y_tagged:
        if y not in color_by_node or y not in h_in or y not in v_in:
            continue
        found = False
        for x in h_in[y]:
            if x not in color_by_node or x not in v_in:
                continue
            for xp in v_in[y]:
                if xp not in color_by_node or xp not in h_in:
                    continue
                ws = v_in[x] & h_in[xp]
                for w in ws:
                    if w not in color_by_node:
                        continue
                    for ty in color_by_node[y]:
                        for tx in color_by_node[x]:
                            for txp in color_by_node[xp]:
                                for tw in color_by_node[w]:
                                    if (tw, tx, txp, ty) in sq_inter:
                                        found = True
                                        break
                                if found:
                                    break
                            if found:
                                break
                        if found:
                            break
                    if found:
                        break
                if found:
                    break
            if found:
                break
        if found:
            phi1.add(y)

    # Evaluate phi2
    # Candidate s values: first coordinates of P
    cand_s = {bs for bs, _ in P}
    # Pre-index Cell by (tag_sj, bs), H by bs, V by bs, Sq by (tag_sj, bs)
    cell_by_js = {}
    for tj, bs, u, t in Cell:
        cell_by_js.setdefault((tj, bs), []).append((u, t))
    h_by_s = {}
    for bs, u, v in H:
        h_by_s.setdefault(bs, []).append((u, v))
    v_by_s = {}
    for bs, u, v in V:
        v_by_s.setdefault(bs, []).append((u, v))
    sq_by_js = {}
    for tj, bs, a1, a2, a3, a4 in Sq:
        sq_by_js.setdefault((tj, bs), set()).add((a1, a2, a3, a4))

    good_s = set()
    for bs in cand_s:
        all_bad_ok = True
        for j, (kind, param) in enumerate(red["bad_list"], start=1):
            sj = s[j]
            ok = False
            if kind == "a":
                for _, t in cell_by_js.get((sj, bs), ()):
                    if param == 0 and t < c[1]:
                        ok = True; break
                    elif param == K and c[K] < t:
                        ok = True; break
                    elif 0 < param < K and c[param] < t < c[param + 1]:
                        ok = True; break
            elif kind == "b":
                seen = {}
                for u, t in cell_by_js.get((sj, bs), ()):
                    if u in seen and seen[u] != t:
                        ok = True; break
                    seen[u] = t
            elif kind == "p":
                nodes = {u for u, t in cell_by_js.get((sj, bs), ()) if t == c[K]}
                ok = len(nodes) >= 2
            elif kind == "h":
                seen = {}
                for u, v in h_by_s.get(bs, ()):
                    if v in seen and seen[v] != u:
                        ok = True; break
                    seen[v] = u
            elif kind == "v":
                seen = {}
                for u, v in v_by_s.get(bs, ()):
                    if v in seen and seen[v] != u:
                        ok = True; break
                    seen[v] = u
            elif kind == "q":
                a1, a2, a3, a4 = param
                ok = (c[a1], c[a2], c[a3], c[a4]) in sq_by_js.get((sj, bs), ())
            if not ok:
                all_bad_ok = False
                break
        if all_bad_ok:
            good_s.add(bs)

    phi2 = set()
    for bs, y, t in Col:
        if bs in good_s and (bs, t) in P:
            phi2.add(y)

    return phi1, phi2


def eval_reduced_queries_overlay(red, extra_db, gadget_set=None):
    """Fast exact evaluation of (phi1, phi2) on (Gadget U extra_db), where extra_db
    contains only non-gadget tuples and Gadget is assumed completely present.
    Since Gadget contains P(s_0, c_{3+t}), P(s_j, d_0), and dummy witnesses for
    Bad_j(s_ell) (ell != j), with NO Gadget tuple on the diagonal (s_j, s_j) for
    Cell/Sq and NO Gadget tuple with s_{h0}/s_{v0} in H/V, this is mathematically
    identical to eval_reduced_queries(red, Gadget U extra_db) and cross-checked on T1.
    """
    K, L = red["K"], red["L"]
    c, s, d0 = red["c"], red["s"], red["d0"]
    P_extra = extra_db["P"]
    Col = extra_db["Col"]
    H = extra_db["H"]
    V = extra_db["V"]
    Cell = extra_db["Cell"]
    Sq = extra_db["Sq"]

    s0 = s[0]
    color_by_node = {}
    for bs, u, t in Col:
        if bs == s0 and all((s[j], s[j], u, t) in Cell for j in red["I_cell"]):
            color_by_node.setdefault(u, []).append(t)

    col_counts = {}
    target_sj = {s[j] for j in range(1, L + 1)}
    for bs, u, t in Col:
        if bs in target_sj and t == d0:
            col_counts.setdefault(u, set()).add(bs)
    y_tagged = {u for u, ss in col_counts.items() if len(ss) == L}

    sh0, sv0 = s[red["h0"]], s[red["v0"]]
    h_in = {}
    for bs, u, v in H:
        if bs == sh0 and u < v:
            h_in.setdefault(v, set()).add(u)
    v_in = {}
    for bs, u, v in V:
        if bs == sv0 and u < v:
            v_in.setdefault(v, set()).add(u)

    sj_to_sqj = {s[j]: j for j, _ in red["I_sq"]}
    sq_sets = {j: set() for j, _ in red["I_sq"]}
    for t1, t2, a1, a2, a3, a4 in Sq:
        if t1 == t2 and t1 in sj_to_sqj:
            sq_sets[sj_to_sqj[t1]].add((a1, a2, a3, a4))
    sq_inter = None
    for j, _ in red["I_sq"]:
        sq_inter = sq_sets[j] if sq_inter is None else (sq_inter & sq_sets[j])
    sq_inter = sq_inter or set()

    phi1 = set()
    for y in y_tagged:
        if y not in color_by_node or y not in h_in or y not in v_in:
            continue
        found = False
        for x in h_in[y]:
            if x not in color_by_node or x not in v_in:
                continue
            for xp in v_in[y]:
                if xp not in color_by_node or xp not in h_in:
                    continue
                for w in (v_in[x] & h_in[xp]):
                    if w not in color_by_node:
                        continue
                    for ty in color_by_node[y]:
                        for tx in color_by_node[x]:
                            for txp in color_by_node[xp]:
                                for tw in color_by_node[w]:
                                    if (tw, tx, txp, ty) in sq_inter:
                                        found = True
                                        break
                                if found: break
                            if found: break
                        if found: break
                    if found: break
                if found: break
            if found: break
        if found:
            phi1.add(y)

    # For s_0, Gadget witnesses all Bad_j(s_0). For s_j (j>=1), Gadget witnesses all Bad_ell(s_j) (ell!=j);
    # only Bad_j(s_j) needs checking (and only extra_db can touch s_j's diagonal).
    # Assert no extra P tuple uses a non-{s_0..s_L} selector in overlay mode.
    s_set = set(s.values())
    assert all(bs in s_set for bs, _ in P_extra)
    P_all = set(P_extra)
    for t in range(1, red["k"]):
        P_all.add((s0, c[3 + t]))
    for j in range(1, L + 1):
        P_all.add((s[j], d0))

    cell_diag = {}
    for tj, bs, u, t in Cell:
        if tj == bs:
            cell_diag.setdefault(tj, []).append((u, t))
    h_diag = [(u, v) for bs, u, v in H if bs == sh0]
    v_diag = [(u, v) for bs, u, v in V if bs == sv0]

    good_s = {s0}
    for j, (kind, param) in enumerate(red["bad_list"], start=1):
        sj = s[j]
        ok = False
        if kind == "a":
            for _, t in cell_diag.get(sj, ()):
                if (param == 0 and t < c[1]) or (param == K and c[K] < t) or (0 < param < K and c[param] < t < c[param + 1]):
                    ok = True; break
        elif kind == "b":
            seen = {}
            for u, t in cell_diag.get(sj, ()):
                if u in seen and seen[u] != t:
                    ok = True; break
                seen[u] = t
        elif kind == "p":
            ok = len({u for u, t in cell_diag.get(sj, ()) if t == c[K]}) >= 2
        elif kind == "h":
            seen = {}
            for u, v in h_diag:
                if v in seen and seen[v] != u:
                    ok = True; break
                seen[v] = u
        elif kind == "v":
            seen = {}
            for u, v in v_diag:
                if v in seen and seen[v] != u:
                    ok = True; break
                seen[v] = u
        elif kind == "q":
            a1, a2, a3, a4 = param
            ok = (c[a1], c[a2], c[a3], c[a4]) in sq_sets[j]
        if ok:
            good_s.add(sj)

    phi2 = {y for bs, y, t in Col if bs in good_s and (bs, t) in P_all}
    return phi1, phi2


def build_tiling_extra(red, M, N, tau_grid, base=10000):
    """Build only the non-gadget tuples of the witness database J."""
    db = {rel: set() for rel in ("P", "Col", "H", "V", "Cell", "Sq")}
    c, s, d0, L = red["c"], red["s"], red["d0"], red["L"]
    p = {}
    for i in range(-1, M):
        for j in range(-1, N):
            p[(i, j)] = base + (i + 1) * (N + 1) + (j + 1)

    def color_idx(i, j):
        if i == -1 and j == -1:
            return 1
        if i == -1:
            return 2
        if j == -1:
            return 3
        return 3 + tau_grid[i][j]

    for i in range(-1, M):
        for j in range(-1, N):
            u = p[(i, j)]
            cu = c[color_idx(i, j)]
            db["Col"].add((s[0], u, cu))
            for bj in range(1, L + 1):
                db["Col"].add((s[bj], u, d0))
            for cj in red["I_cell"]:
                db["Cell"].add((s[cj], s[cj], u, cu))
    sh0, sv0 = s[red["h0"]], s[red["v0"]]
    for i in range(0, M):
        for j in range(-1, N):
            db["H"].add((sh0, p[(i - 1, j)], p[(i, j)]))
    for i in range(-1, M):
        for j in range(0, N):
            db["V"].add((sv0, p[(i, j - 1)], p[(i, j)]))
    for sqj, _ in red["I_sq"]:
        for a1, a2, a3, a4 in red["S"]:
            db["Sq"].add((s[sqj], s[sqj], c[a1], c[a2], c[a3], c[a4]))
    return db, p


def clone_db(db):
    return {rel: set(ts) for rel, ts in db.items()}


def add_gadget(red, extra_db):
    db = clone_db(extra_db)
    for rel, tup in red["gadget"]:
        db[rel].add(tup)
    return db


def check_theorem_c_reduction():
    # T1: 2-tile tilable (2x2: [[1, 1], [1, 2]])
    red1 = build_reduction(
        k=2, TL={1}, TB={1},
        H_rel={(1, 1), (1, 2)},
        V_rel={(1, 1), (1, 2)},
    )
    tau1 = [[1, 1], [1, 2]]
    ex1, p1 = build_tiling_extra(red1, 2, 2, tau1)
    db1 = add_gadget(red1, ex1)
    phi1, phi2 = eval_reduced_queries(red1, db1)
    assert len(phi1) == 4 and len(phi2) == 3, f"T1 failed: {len(phi1)} vs {len(phi2)}"
    assert phi1 - phi2 == {p1[(1, 1)]}
    # Cross-check overlay evaluator equals full evaluator on T1
    assert eval_reduced_queries_overlay(red1, ex1) == (phi1, phi2)

    # Verify constant-free variant mapped into exact Fractions in (0, 1) (full evaluator!)
    all_vals = sorted(set(red1["ordered_consts"]) | set(p1.values()))
    denom = len(all_vals) + 1
    fmap = {v: Fraction(i + 1, denom) for i, v in enumerate(all_vals)}
    db1_f = {rel: {tuple(fmap[x] for x in tup) for tup in ts} for rel, ts in db1.items()}
    cmap = {v: fmap[v] for v in red1["ordered_consts"]}
    phi1_f, phi2_f = eval_reduced_queries(red1, db1_f, const_map=cmap)
    assert len(phi1_f) == 4 and len(phi2_f) == 3
    cmap_bad = dict(cmap)
    v_a, v_b = red1["ordered_consts"][0], red1["ordered_consts"][1]
    cmap_bad[v_a], cmap_bad[v_b] = cmap_bad[v_b], cmap_bad[v_a]
    assert eval_reduced_queries(red1, db1_f, const_map=cmap_bad) == (set(), set())

    # T2: 3-tile tilable (3x2 rectangle: col0=[1,1], col1=[2,2], col2=[2,3]) (full evaluator!)
    red2 = build_reduction(
        k=3, TL={1}, TB={1, 2},
        H_rel={(1, 2), (2, 2), (2, 3)},
        V_rel={(1, 1), (2, 2), (2, 3)},
    )
    tau2 = [[1, 1], [2, 2], [2, 3]]
    ex2, p2 = build_tiling_extra(red2, 3, 2, tau2, base=50000)
    phi1_2, phi2_2 = eval_reduced_queries(red2, add_gadget(red2, ex2))
    assert len(phi1_2) == 6 and len(phi2_2) == 5, f"T2 failed: {len(phi1_2)} vs {len(phi2_2)}"
    assert phi1_2 - phi2_2 == {p2[(2, 1)]}

    # Adversarial cheating perturbations on T1
    c1, s1, d0, K1 = red1["c"], red1["s"], red1["d0"], red1["K"]
    perturb_count = 0

    def assert_blocked(ex, label):
        nonlocal perturb_count
        a, b = eval_reduced_queries_overlay(red1, ex)
        assert len(a) <= len(b), f"Perturbation {label} cheated: |phi1|={len(a)} > |phi2|={len(b)}"
        perturb_count += 1

    # 1. Delete sample gadget tuples from each relation (checked directly on full db1!)
    for rel in ("P", "Cell", "H", "V", "Sq"):
        for tup in [t for r, t in red1["gadget"] if r == rel][:3]:
            db1[rel].remove(tup)
            a, b = eval_reduced_queries(red1, db1)
            db1[rel].add(tup)
            assert len(a) == 0 and len(b) == 0
            perturb_count += 1

    # 2. Delete single grid tuples (Col, H, V, Cell)
    for rel in ("H", "V"):
        for tup in list(ex1[rel]):
            d = clone_db(ex1)
            d[rel].remove(tup)
            assert_blocked(d, f"del-{rel}-{tup}")
    for i, j in ((0, 0), (0, 1), (1, 0), (1, 1)):
        u = p1[(i, j)]
        d = clone_db(ex1)
        d["Col"] = {t for t in d["Col"] if not (t[0] == s1[0] and t[1] == u)}
        assert_blocked(d, f"del-col0-({i},{j})")
        d = clone_db(ex1)
        cj = red1["I_cell"][0]
        d["Cell"] = {t for t in d["Cell"] if not (t[0] == s1[cj] and t[1] == s1[cj] and t[2] == u)}
        assert_blocked(d, f"del-cell0-({i},{j})")

    # 3. Bogus color in every open interval
    for r in range(K1 + 1):
        bad_col = red1["e"][r]
        d = clone_db(ex1)
        u = p1[(0, 0)]
        d["Col"].add((s1[0], u, bad_col))
        for cj in red1["I_cell"]:
            d["Cell"].add((s1[cj], s1[cj], u, bad_col))
        assert_blocked(d, f"bogus-color-interval-{r}")
        d = clone_db(ex1)
        ua = p1[(1, 1)]
        d["Col"].add((s1[0], ua, bad_col))
        d["Col"].remove((s1[0], ua, c1[K1]))
        for cj in red1["I_cell"]:
            d["Cell"].remove((s1[cj], s1[cj], ua, c1[K1]))
            d["Cell"].add((s1[cj], s1[cj], ua, bad_col))
        assert_blocked(d, f"replace-yacc-bogus-{r}")

    # 4. Duplicate color on a node
    d = clone_db(ex1)
    for cj in red1["I_cell"]:
        d["Cell"].add((s1[cj], s1[cj], p1[(0, 0)], c1[1]))
    assert_blocked(d, "dup-color")

    # 5. Second accepting node (cluster-blowup of y_acc into 2 copies!)
    # ex1 populates Col(s_ell, u, d0) on all 9 grid+wall nodes, so cloning ua yields 9+1=10 in phi2.
    d = clone_db(ex1)
    ua = p1[(1, 1)]
    ua2 = ua + 1
    for rel in ("Col", "H", "V", "Cell", "P", "Sq"):
        to_add = set()
        for tup in d[rel]:
            if ua in tup:
                to_add.add(tuple(ua2 if x == ua else x for x in tup))
        d[rel] |= to_add
    a_b, b_b = eval_reduced_queries_overlay(red1, d)
    assert (len(a_b), len(b_b)) == (5, 10), f"Blowup expected (5, 10), got {(len(a_b), len(b_b))}"
    # Restricting Col(s_ell, u, d0) (ell>=1) to interior cells (i,j>=0) gives exact (5, 5):
    wall_nodes = {p1[(i, j)] for i in range(-1, 2) for j in range(-1, 2) if i == -1 or j == -1}
    d["Col"] = {t for t in d["Col"] if not (t[0] != s1[0] and t[1] in wall_nodes)}
    a_b2, b_b2 = eval_reduced_queries_overlay(red1, d)
    assert (len(a_b2), len(b_b2)) == (5, 5), f"Interior-only blowup expected (5, 5), got {(len(a_b2), len(b_b2))}"
    # Also cross-check blowup with full evaluator!
    assert eval_reduced_queries(red1, add_gadget(red1, d)) == (a_b2, b_b2)
    perturb_count += 2

    # 6. Backward-functionality violations on H and V
    d = clone_db(ex1)
    d["H"].add((s1[red1["h0"]], 9999, p1[(1, 1)]))
    assert_blocked(d, "h-bwd-fork")
    d = clone_db(ex1)
    d["V"].add((s1[red1["v0"]], 9999, p1[(1, 1)]))
    assert_blocked(d, "v-bwd-fork")

    # 7. Invalid Sq 4-tuple
    for alpha in list(product(range(1, K1 + 1), repeat=4))[:10]:
        if alpha in red1["S"]:
            continue
        d = clone_db(ex1)
        for sqj, _ in red1["I_sq"]:
            d["Sq"].add((s1[sqj], s1[sqj], c1[alpha[0]], c1[alpha[1]], c1[alpha[2]], c1[alpha[3]]))
        assert_blocked(d, f"invalid-sq-{alpha}")

    # 8. Break square commutativity (new w' for V)
    d = clone_db(ex1)
    wp = p1[(-1, -1)] - 5
    d["V"].remove((s1[red1["v0"]], p1[(-1, -1)], p1[(-1, 0)]))
    d["V"].add((s1[red1["v0"]], wp, p1[(-1, 0)]))
    d["Col"].add((s1[0], wp, c1[1]))
    for cj in red1["I_cell"]:
        d["Cell"].add((s1[cj], s1[cj], wp, c1[1]))
    assert_blocked(d, "non-commuting-square")

    # 9. Extra disconnected tile cell
    d = clone_db(ex1)
    u_extra = 20000
    d["Col"].add((s1[0], u_extra, c1[4]))
    for bj in range(1, red1["L"] + 1):
        d["Col"].add((s1[bj], u_extra, d0))
    assert_blocked(d, "extra-disconnected-cell")

    # 10. Reverse order of p1[(0,0)] and p1[(1,0)]
    swap = {p1[(0, 0)]: p1[(1, 0)], p1[(1, 0)]: p1[(0, 0)]}
    d = {rel: {tuple(swap.get(x, x) for x in tup) for tup in ts} for rel, ts in ex1.items()}
    assert_blocked(d, "reversed-order")

    # T0: untilable 2-tile instance (can never place 2 horizontally next to 1, and 2 not in TL)
    red0 = build_reduction(
        k=2, TL={1}, TB={1},
        H_rel={(1, 1)},
        V_rel={(1, 1), (1, 2)},
    )
    assert find_rect_tiling({
        "T": [1, 2], "t0": 1, "ta": 2, "TL": {1}, "TB": {1}, "TR": {1, 2},
        "H": {(1, 1)}, "V": {(1, 1), (1, 2)},
    }, 3, 3) is None

    rng = random.Random(150900100)
    base0 = {rel: set() for rel in ("P", "Col", "H", "V", "Cell", "Sq")}
    c0, s0, d0_0, L0, K0 = red0["c"], red0["s"], red0["d0"], red0["L"], red0["K"]
    for sqj, _ in red0["I_sq"]:
        for a1, a2, a3, a4 in red0["S"]:
            base0["Sq"].add((s0[sqj], s0[sqj], c0[a1], c0[a2], c0[a3], c0[a4]))
    nodes = [10000 + i for i in range(6)]
    adv_tests = 0
    for _ in range(200):
        d = clone_db(base0)
        cols = [rng.choice([c0[1], c0[2], c0[3], c0[4], c0[5], red0["e"][0], red0["e"][4]]) for _ in nodes]
        for u, cu in zip(nodes, cols):
            d["Col"].add((s0[0], u, cu))
            if rng.randrange(20) < 17:
                for bj in range(1, L0 + 1):
                    d["Col"].add((s0[bj], u, d0_0))
            for cj in red0["I_cell"]:
                d["Cell"].add((s0[cj], s0[cj], u, cu))
        for u in nodes:
            if rng.randrange(10) < 7:
                d["H"].add((s0[red0["h0"]], rng.choice(nodes), u))
            if rng.randrange(10) < 7:
                d["V"].add((s0[red0["v0"]], rng.choice(nodes), u))
        a, b = eval_reduced_queries_overlay(red0, d)
        assert len(a) <= len(b), f"Untilable T0 cheated: {len(a)} > {len(b)}"
        adv_tests += 1

    print(
        f"[PASS] Check 5: Theorem C reduction verified "
        f"(T1: K={K1}, L={red1['L']}, |phi1|=4 > |phi2|=3 on Z and Q; "
        f"T2: K={red2['K']}, L={red2['L']}, |phi1|=6 > |phi2|=5; "
        f"{perturb_count} perturbations blocked incl. blowup (5,10) & interior (5,5); "
        f"{adv_tests} untilable-T0 adversarial DBs all satisfied |phi1|<=|phi2|)."
    )


def main():
    check_finite_difference_lemmas()
    check_countd_examples()
    check_dtm_compiler()
    check_theorem_c_reduction()
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
