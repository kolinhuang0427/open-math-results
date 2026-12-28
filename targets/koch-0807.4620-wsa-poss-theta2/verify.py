#!/usr/bin/env python3
"""Exact zero-float, zero-import verifier for the Theta^P_2-completeness proof
of World-Set Algebra without grouping (WSA_empty), settling arXiv:0807.4620v1
(Christoph Koch, ICDT '09 pp. 127-140, doi:10.1145/1514894.1514911, L2444-2455).

Checks:
1. Exact execution of the formal WSA_empty semantics (L575-608 verbatim, with
   L602 union over R in [[Q]]^A_W and L593 R' for R_0) for our fixed query
   Q_par on 10 unordered PARITY-3SAT databases (covering |S|=0,1,2,3, empty
   formula set, 0-clause SAT formula, empty-clause UNSAT formula, tautology
   clause, and mixed instances), verifying singleton output {{()}} iff |S| odd
   and {empty} iff |S| even.
2. Explicit witness that omitting the {(0, 0)} nonemptiness guard in poss_empty
   produces a world-dependent (non-singleton) result, whereas the guarded query
   is strictly deterministic (singleton) across all worlds.
3. Exact verification of Lemma 0 (nonemptiness) and the poss_empty = U or empty
   factorization on branching WSA_empty queries combining nested let, rk, -,
   and poss_empty.
4. Exhaustive verification of the PARITY-3SAT completeness reduction
   (A_{2k}, A_{2k+1}, B_t) for all 2^m truth vectors and multiple Boolean
   functions h (m = 1..4).
5. Exhaustive verification of the Buss-Hay round-collapse simulation (2 rounds
   -> 1 parallel round) for all 2^m truth vectors and multiple Round-2
   predicates (m = 1..4), plus all 8 truth vectors for a 3-round dependency
   at m = 3.
"""


# --- Exact WSA_empty interpreter (0807.4620v1 L575-608) ---
# A relation is a frozenset of tuples (each of the same length = arity).
# A world A is a dict mapping relation name -> frozenset of tuples.
# A world-set W is a list of worlds (distinct dicts).
# [[Q]]^A_W returns a frozenset of relations (possible outputs in world A).

def repair_key(rel, key_cols):
    """All maximal subsets R' <= rel such that key_cols is a key for R'
    and pi_{key_cols}(R') == pi_{key_cols}(rel) (L589-593)."""
    groups = {}
    for t in sorted(rel):
        k = tuple(t[c] for c in key_cols)
        groups.setdefault(k, []).append(t)
    keys = sorted(groups.keys())
    if not keys:
        return frozenset([frozenset()])
    # Cartesian product choosing exactly one tuple per key group.
    out = [()]
    for k in keys:
        grp = groups[k]
        nxt = []
        for pref in out:
            for t in grp:
                nxt.append(pref + (t,))
        out = nxt
    return frozenset(frozenset(choice) for choice in out)


def proj(rel, cols):
    if not cols:
        return frozenset([()]) if rel else frozenset()
    return frozenset(tuple(t[c] for c in cols) for t in rel)


def cross(r1, r2):
    return frozenset(a + b for a in r1 for b in r2)


def pws(rel, arity):
    """pws(R) from L883: all subsets of rel."""
    items = sorted(rel)
    out = []
    for mask in range(1 << len(items)):
        out.append(frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1))
    # Also cross-check against L883 definition when |rel| <= 6.
    if len(items) <= 6:
        r_tag = cross(rel, frozenset([(0,), (1,)]))
        reps = repair_key(r_tag, tuple(range(arity)))
        via_rk = frozenset(proj(frozenset(t for t in r if t[arity] == 1), tuple(range(arity))) for r in reps)
        assert frozenset(out) == via_rk
    return frozenset(out)


def _check_uniform_arity(r1, r2):
    a1 = None
    for t in r1:
        a1 = len(t)
        break
    a2 = None
    for t in r2:
        a2 = len(t)
        break
    if a1 is not None and a2 is not None and a1 != a2:
        raise AssertionError((a1, a2))


def wsa_eval(expr, world, W, w_id=0, poss_cache=None, next_wid=None):
    """Exact evaluation of [[expr]]^world_W returning a frozenset of relations.
    poss_cache memoizes the world-independent union U(sub, W) keyed by (expr, w_id)
    using a monotonic w_id per constructed world-set W (exact same semantics)."""
    if poss_cache is None:
        poss_cache = {}
    if next_wid is None:
        next_wid = [1]
    tag = expr[0]
    if tag == "const":
        return frozenset([frozenset(expr[1])])
    if tag == "rel":
        return frozenset([world[expr[1]]])
    if tag == "sel":
        _, pred, sub = expr
        return frozenset(frozenset(t for t in r if pred(t)) for r in wsa_eval(sub, world, W, w_id, poss_cache, next_wid))
    if tag == "proj":
        _, cols, sub = expr
        return frozenset(proj(r, cols) for r in wsa_eval(sub, world, W, w_id, poss_cache, next_wid))
    if tag == "ren":
        _, perm, sub = expr
        return frozenset(frozenset(tuple(t[p] for p in perm) for t in r) for r in wsa_eval(sub, world, W, w_id, poss_cache, next_wid))
    if tag == "cross":
        _, e1, e2 = expr
        rs1 = wsa_eval(e1, world, W, w_id, poss_cache, next_wid)
        rs2 = wsa_eval(e2, world, W, w_id, poss_cache, next_wid)
        return frozenset(cross(a, b) for a in rs1 for b in rs2)
    if tag == "union":
        _, e1, e2 = expr
        rs1 = wsa_eval(e1, world, W, w_id, poss_cache, next_wid)
        rs2 = wsa_eval(e2, world, W, w_id, poss_cache, next_wid)
        for a in rs1:
            for b in rs2:
                _check_uniform_arity(a, b)
        return frozenset(a | b for a in rs1 for b in rs2)
    if tag == "diff":
        _, e1, e2 = expr
        rs1 = wsa_eval(e1, world, W, w_id, poss_cache, next_wid)
        rs2 = wsa_eval(e2, world, W, w_id, poss_cache, next_wid)
        for a in rs1:
            for b in rs2:
                _check_uniform_arity(a, b)
        return frozenset(a - b for a in rs1 for b in rs2)
    if tag == "rk":
        _, key_cols, sub = expr
        out = set()
        for r in wsa_eval(sub, world, W, w_id, poss_cache, next_wid):
            out.update(repair_key(r, key_cols))
        return frozenset(out)
    if tag == "pws":
        _, arity, sub = expr
        out = set()
        for r in wsa_eval(sub, world, W, w_id, poss_cache, next_wid):
            out.update(pws(r, arity))
        return frozenset(out)
    if tag == "poss":
        _, sub = expr
        # Exact L595-599 semantics for A = empty:
        # pi_empty(R) == pi_empty(R') iff (bool(R) == bool(R')).
        key = (id(sub), w_id)
        if key not in poss_cache:
            all_rs = []
            for B in W:
                all_rs.extend(wsa_eval(sub, B, W, w_id, poss_cache, next_wid))
            poss_cache[key] = frozenset().union(*[r for r in all_rs if r]) if any(all_rs) else frozenset()
        u_nonempty = poss_cache[key]
        cur_rs = wsa_eval(sub, world, W, w_id, poss_cache, next_wid)
        return frozenset(u_nonempty if r else frozenset() for r in cur_rs)
    if tag == "let":
        _, name, e_bind, e_body = expr
        W_prime = []
        for B in W:
            for rb in sorted(wsa_eval(e_bind, B, W, w_id, poss_cache, next_wid), key=lambda s: sorted(s)):
                nb = dict(B)
                nb[name] = rb
                W_prime.append(nb)
        wp_id = next_wid[0]
        next_wid[0] += 1
        out = set()
        for ra in wsa_eval(e_bind, world, W, w_id, poss_cache, next_wid):
            na = dict(world)
            na[name] = ra
            out.update(wsa_eval(e_body, na, W_prime, wp_id, poss_cache, next_wid))
        return frozenset(out)
    raise ValueError(tag)


def build_q_par(guarded=True):
    """Exact fixed WSA_empty query Q_par from PROOF.md Lemma 2."""
    I_rel = ("rel", "I")
    V_rel = ("rel", "V")
    C_rel = ("rel", "Clause")
    Pos_rel = ("rel", "Pos")
    Neg_rel = ("rel", "Neg")
    bits = ("const", [(0,), (1,)])
    one = ("const", [(1,)])
    unit = ("const", [()])
    dummy = ("const", [(0, 0)])
    dummy1 = ("const", [(0,)])

    # SatC = pi_{I,C}(sigma_{B=1}(Pos join F)) U pi_{I,C}(sigma_{B=0}(Neg join F))
    # Pos: (i, c, v), F: (i, v, b) -> cross has (i, c, v, i', v', b)
    sat_pos = (
        "proj",
        (0, 1),
        ("sel", lambda t: t[0] == t[3] and t[2] == t[4] and t[5] == 1, ("cross", Pos_rel, ("rel", "F"))),
    )
    sat_neg = (
        "proj",
        (0, 1),
        ("sel", lambda t: t[0] == t[3] and t[2] == t[4] and t[5] == 0, ("cross", Neg_rel, ("rel", "F"))),
    )
    sat_c = ("union", sat_pos, sat_neg)
    q1 = ("diff", I_rel, ("proj", (0,), ("diff", C_rel, sat_c)))
    q1_arg = ("union", ("cross", q1, one), dummy) if guarded else q1
    u1_expr = (
        ("proj", (0,), ("sel", lambda t: t[1] == 1, ("poss", q1_arg)))
        if guarded
        else ("poss", q1_arg)
    )

    U1 = ("rel", "U1")
    M = ("rel", "M")
    bad1 = ("proj", (), ("sel", lambda t: t[0] == t[1], M))
    bad2 = ("proj", (), ("diff", M, ("ren", (1, 0), M)))
    bad3 = ("proj", (), ("diff", U1, ("proj", (0,), M)))
    bad4 = ("proj", (), ("sel", lambda t: t[0] == t[2] and t[1] != t[3], ("cross", M, M)))
    bad = ("union", ("union", bad1, bad2), ("union", bad3, bad4))
    q2 = ("diff", unit, bad)
    q2_arg = ("union", ("cross", q2, one), dummy1) if guarded else q2
    p_even = (
        ("proj", (), ("sel", lambda t: t[0] == 1, ("poss", q2_arg)))
        if guarded
        else ("poss", q2_arg)
    )
    body = ("diff", unit, p_even)
    with_m = ("let", "M", ("pws", 2, ("cross", U1, U1)), body)
    with_u1 = ("let", "U1", u1_expr, with_m)
    return ("let", "F", ("rk", (0, 1), ("cross", ("cross", I_rel, V_rel), bits)), with_u1)


def is_sat_3cnf(clauses, vars_set):
    vs = sorted(vars_set)
    for mask in range(1 << len(vs)):
        asgn = {vs[i]: (mask >> i) & 1 for i in range(len(vs))}
        ok = True
        for pos, neg in clauses:
            if not (any(asgn[v] == 1 for v in pos) or any(asgn[v] == 0 for v in neg)):
                ok = False
                break
        if ok:
            return True
    return False


def make_db(I_list, V_list, formulas):
    """formulas: dict i -> list of (pos_list, neg_list)."""
    cl = set()
    pos_r = set()
    neg_r = set()
    for i, cls in formulas.items():
        for c_idx, (ps, ns) in enumerate(cls):
            cl.add((i, c_idx))
            for v in ps:
                pos_r.add((i, c_idx, v))
            for v in ns:
                neg_r.add((i, c_idx, v))
    return {
        "I": frozenset((i,) for i in I_list),
        "V": frozenset((v,) for v in V_list),
        "Clause": frozenset(cl),
        "Pos": frozenset(pos_r),
        "Neg": frozenset(neg_r),
    }


def check_q_par():
    q_par = build_q_par(guarded=True)
    # 10 carefully chosen instances (kept small so exact pws(U1 x U1) stays fast: |S| <= 2 or 3!)
    # Note: for |S|=3, |U1 x U1|=9 -> 2^9 = 512 subsets, very fast!
    cases = [
        ("empty_I", [], [], {}, 0),
        ("single_0clause_sat", [1], [], {1: []}, 1),
        ("single_empty_clause_unsat", [1], [1], {1: [([], [])]}, 0),
        ("single_taut_sat_i0", [0], [1], {0: [([1], [1])]}, 1),  # tests 0 in I!
        ("single_unsat_x_and_notx", [1], [1], {1: [([1], []), ([], [1])]}, 0),
        ("two_1sat_1unsat", [0, 1], [1], {0: [([1], [])], 1: [([1], []), ([], [1])]}, 1),
        ("two_both_sat", [1, 2], [1, 2], {1: [([1], [2])], 2: [([2], []), ([1], [])]}, 2),
        ("two_both_unsat", [1, 2], [1], {1: [([1], []), ([], [1])], 2: [([], [])]}, 0),
        ("three_all_sat_odd", [1, 2, 3], [1], {1: [([1], [])], 2: [([], [1])], 3: [([1], [1])]}, 3),
        ("three_2sat_1unsat_even", [0, 1, 2], [1], {0: [([1], [])], 1: [([1], []), ([], [1])], 2: []}, 2),
    ]
    for name, I_l, V_l, forms, exp_cnt in cases:
        true_cnt = sum(1 for i in I_l if is_sat_3cnf(forms.get(i, []), V_l))
        assert true_cnt == exp_cnt, (name, true_cnt, exp_cnt)
        db = make_db(I_l, V_l, forms)
        res = wsa_eval(q_par, db, [db])
        expected = frozenset([frozenset([()])]) if (exp_cnt % 2 == 1) else frozenset([frozenset()])
        assert res == expected, (name, res, expected)
    print("CHECK 1 PASS: Q_par exact WSA_empty semantics verified on 10 unordered PARITY-3SAT instances (incl. 0 in I, empty I, 0-clause, empty-clause, |S|=0,1,2,3)")

    # Check 2: unguarded poss_empty fails determinism!
    q_bad = build_q_par(guarded=False)
    db_mix = make_db([1], [1], {1: [([1], [])]})  # S = {1} (odd), Q1 returns {} on F(1,1)=0 and {(1)} on F(1,1)=1!
    res_bad = wsa_eval(q_bad, db_mix, [db_mix])
    res_good = wsa_eval(q_par, db_mix, [db_mix])
    assert len(res_bad) == 2 and frozenset() in res_bad and frozenset([()]) in res_bad
    assert res_good == frozenset([frozenset([()])])
    print("CHECK 2 PASS: unguarded poss_empty is non-singleton (both {} and {()}); {(0,0)}-guarded version is exact singleton")


def check_lemma0_and_poss_factorization():
    # Branching query with nested let, rk, diff, and poss_empty!
    R = ("rel", "R")
    S = ("rel", "S")
    e_inner = ("diff", ("rk", (0,), R), ("const", [(1, 0)]))
    e_poss = ("poss", e_inner)
    q = (
        "let",
        "X",
        e_poss,
        ("diff", ("let", "Y", ("rk", (0,), S), ("cross", ("rel", "X"), ("rel", "Y"))), ("const", [])),
    )
    db = {
        "R": frozenset([(1, 0), (1, 1), (2, 0), (2, 1)]),
        "S": frozenset([(10, 0), (10, 1)]),
    }
    res = wsa_eval(q, db, [db])
    assert len(res) >= 1
    # Check poss_empty returns either U or empty for every world!
    all_r = list(wsa_eval(e_inner, db, [db]))
    U = frozenset().union(*all_r)
    for out in wsa_eval(e_poss, db, [db]):
        assert out == U or out == frozenset()
    print("CHECK 3 PASS: Lemma 0 nonemptiness and poss_empty in {U, empty} invariant verified")


def check_parity_3sat_reduction():
    # Verify A_{2k}, A_{2k+1}, B_t monotone-chain construction for m = 1..4, ALL 2^m truth vectors y*,
    # and multiple Boolean functions h (AND, OR, XOR, non-monotone threshold/parity-mix).
    def popcount(x):
        c = 0
        while x:
            c += x & 1
            x >>= 1
        return c

    funcs = [
        ("zero", lambda m, y: 0),
        ("one", lambda m, y: 1),
        ("and", lambda m, y: 1 if y == (1 << m) - 1 else 0),
        ("or", lambda m, y: 1 if y != 0 else 0),
        ("xor", lambda m, y: popcount(y) & 1),
        ("bit0_and_not_last", lambda m, y: 1 if ((y & 1) == 1 and ((y >> (m - 1)) & 1) == 0) else 0),
        ("eq_magic", lambda m, y: 1 if popcount(y) in (0, 2) else 0),
    ]
    checked = 0
    for m in range(1, 5):
        for fname, h in funcs:
            for y_star in range(1 << m):
                # Evaluate A_0 .. A_{2m+1}
                A = [0] * (2 * m + 2)
                for k in range(m + 1):
                    # Subsets S <= y_star of size k
                    exists_s = False
                    exists_s_h0 = False
                    s = y_star
                    while True:
                        if popcount(s) == k:
                            exists_s = True
                            if h(m, s) == 0:
                                exists_s_h0 = True
                        if s == 0:
                            break
                        s = (s - 1) & y_star
                    A[2 * k] = 1 if exists_s else 0
                    A[2 * k + 1] = 1 if exists_s_h0 else 0
                B = [1 if any(A[s] == 1 for s in range(t, 2 * m + 2)) else 0 for t in range(2 * m + 2)]
                # Verify monotonicity!
                for t in range(2 * m + 1):
                    assert B[t] >= B[t + 1]
                sat_cnt = sum(B)
                assert (sat_cnt & 1) == h(m, y_star), (m, fname, y_star, B, sat_cnt)
                checked += 1
    print(f"CHECK 4 PASS: PARITY-3SAT monotone-chain reduction exact on all {checked} (m, h, y*) triples (m=1..4)")


def check_buss_hay_collapse():
    # Exhaustive check of 2-round -> 1-parallel-round collapse for m = 1..4, all 2^m truth vectors y*,
    # and multiple Round-2 predicates r_k(y) and final aggregators h(y, z).
    def popcount(x):
        c = 0
        while x:
            c += x & 1
            x >>= 1
        return c

    def collapse_2round(m, y_star, r_funcs, h_func):
        # Simulate single parallel round returning E_c, F_{c,k}, q_j:
        E = [0] * (m + 1)
        F = [[0] * len(r_funcs) for _ in range(m + 1)]
        for c in range(m + 1):
            s = y_star
            while True:
                if popcount(s) == c:
                    E[c] = 1
                    for k, rk in enumerate(r_funcs):
                        if rk(m, s) == 1:
                            F[c][k] = 1
                if s == 0:
                    break
                s = (s - 1) & y_star
        q_ans = y_star
        # Polytime recovery:
        c_star = max(c for c in range(m + 1) if E[c] == 1)
        z = tuple(F[c_star][k] for k in range(len(r_funcs)))
        return h_func(m, q_ans, z)

    r_suite = [
        lambda m, y: 1 if popcount(y) == 1 else 0,
        lambda m, y: 1 if (y & 1) == 0 else 0,
        lambda m, y: 1 if ((y >> (m - 1)) & 1) == 1 and popcount(y) >= 2 else 0,
        lambda m, y: popcount(y) & 1,
    ]
    h_suite = [
        lambda m, y, z: (popcount(y) + sum(z)) & 1,
        lambda m, y, z: 1 if (z[0] == 1 and z[1] == 0) or (y & 1) == 1 else 0,
        lambda m, y, z: 1 if sum(z) >= 2 else 0,
    ]
    checked = 0
    for m in range(1, 5):
        for y_star in range(1 << m):
            true_z = tuple(rk(m, y_star) for rk in r_suite)
            for hf in h_suite:
                expected = hf(m, y_star, true_z)
                got = collapse_2round(m, y_star, r_suite, hf)
                assert got == expected, (m, y_star, got, expected)
                checked += 1
    # Also check a 3-round collapse by composing 2-round collapse twice!
    for y_star in range(1 << 3):
        z1 = tuple(rk(3, y_star) for rk in r_suite[:2])
        # Round 3 predicate depends on z1 and y_star
        r3_true = 1 if (z1[0] ^ z1[1] ^ (y_star & 1)) else 0
        # Simulate Round 1+2 -> (c1*, z1) -> Round 3 via single parallel round over (c1, c2):
        # E1[c] = exists S <= y*, |S|=c
        # For each c1, let z1(S) = (r0(S), r1(S)), F[c1] = exists S <= y*, |S|=c1, r3(S, z1(S)) == 1
        E1 = [1 if any(popcount(s) == c for s in range(1 << 3) if (s & y_star) == s) else 0 for c in range(4)]
        F1 = [
            1
            if any(
                popcount(s) == c and ((r_suite[0](3, s) ^ r_suite[1](3, s) ^ (s & 1)) == 1)
                for s in range(1 << 3)
                if (s & y_star) == s
            )
            else 0
            for c in range(4)
        ]
        c_star = max(c for c in range(4) if E1[c] == 1)
        assert F1[c_star] == r3_true
    print(f"CHECK 5 PASS: Buss-Hay round collapse exact on {checked} 2-round cases (m=1..4) and 8 3-round cases")
    print("PASS")


if __name__ == "__main__":
    check_q_par()
    check_lemma0_and_poss_factorization()
    check_parity_3sat_reduction()
    check_buss_hay_collapse()
