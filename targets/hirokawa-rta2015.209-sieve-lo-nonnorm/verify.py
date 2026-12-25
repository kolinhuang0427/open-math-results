"""Exact zero-float verifier for hirokawa-rta2015.209-sieve-lo-nonnorm.

Verifies:
1. Exact orthogonality of the 8-rule sieve-of-Eratosthenes TRS (RTA 2015, p. 209).
2. Left-normality classification under Definition 3 (only filter_s and take_s fail).
3. 4-step reduction of t_0 = take(s(0), take(s(from(0)), from(0))) to normal form 0 : nil.
4. Leftmost-outermost divergence of t_0 for k = 0..30 under exact <lo (Definition 1).
5. Same verification for t'_0 = take(s(0), filter(s(from(0)), from(0), 0)).
6. Positive sanity checks: primes(s(0)) and primes(s(s(0))) normalize under lo.
7. Exhaustive bounded search confirming 0 ground counterexamples of size <= 4 (plus 2 size-8 boundary checks).

Runs with zero floats, zero complex numbers, zero division operators.
"""

from collections import deque

# Term representation:
#   Variable: ("V", name)
#   Function: ("F", sym, (arg1, arg2, ...))

def V(name):
    return ("V", name)

def F(sym, *args):
    return ("F", sym, args)

def is_var(t):
    return t[0] == "V"

def size(t):
    if is_var(t):
        return 1
    total = 1
    for a in t[2]:
        total += size(a)
    return total

def vars_list(t):
    if is_var(t):
        return [t[1]]
    out = []
    for a in t[2]:
        out.extend(vars_list(a))
    return out

def prefix_tokens(t):
    if is_var(t):
        return [("V", t[1])]
    out = [("F", t[1])]
    for a in t[2]:
        out.extend(prefix_tokens(a))
    return out

def is_left_normal(t):
    seen_var = False
    for kind, _ in prefix_tokens(t):
        if kind == "V":
            seen_var = True
        elif seen_var:
            return False
    return True

def subterm(t, pos):
    cur = t
    for i in pos:
        if is_var(cur) or i < 1 or i > len(cur[2]):
            raise IndexError("bad position")
        cur = cur[2][i - 1]
    return cur

def replace(t, pos, repl):
    if not pos:
        return repl
    sym = t[1]
    idx = pos[0] - 1
    args = list(t[2])
    args[idx] = replace(args[idx], pos[1:], repl)
    return ("F", sym, tuple(args))

def all_positions(t):
    res = [()]
    if not is_var(t):
        for i, a in enumerate(t[2], 1):
            for p in all_positions(a):
                res.append((i,) + p)
    return res

def fun_positions(t):
    if is_var(t):
        return []
    res = [()]
    for i, a in enumerate(t[2], 1):
        for p in fun_positions(a):
            res.append((i,) + p)
    return res

def match(pat, t, subst=None):
    if subst is None:
        subst = {}
    if is_var(pat):
        name = pat[1]
        if name in subst:
            return subst if subst[name] == t else None
        out = dict(subst)
        out[name] = t
        return out
    if is_var(t) or pat[1] != t[1] or len(pat[2]) != len(t[2]):
        return None
    cur = subst
    for pa, ta in zip(pat[2], t[2]):
        cur = match(pa, ta, cur)
        if cur is None:
            return None
    return cur

def apply_subst(t, subst):
    if is_var(t):
        return subst.get(t[1], t)
    return ("F", t[1], tuple(apply_subst(a, subst) for a in t[2]))

def rename_vars(t, tag):
    if is_var(t):
        return V(t[1] + "_" + tag)
    return ("F", t[1], tuple(rename_vars(a, tag) for a in t[2]))

def occurs(vname, t):
    if is_var(t):
        return t[1] == vname
    return any(occurs(vname, a) for a in t[2])

def unify(s, t):
    eqs = [(s, t)]
    subst = {}
    while eqs:
        a, b = eqs.pop()
        a = apply_subst(a, subst)
        b = apply_subst(b, subst)
        if a == b:
            continue
        if is_var(a):
            if occurs(a[1], b):
                return None
            new_sub = {a[1]: b}
            subst = {k: apply_subst(val, new_sub) for k, val in subst.items()}
            subst[a[1]] = b
        elif is_var(b):
            if occurs(b[1], a):
                return None
            new_sub = {b[1]: a}
            subst = {k: apply_subst(val, new_sub) for k, val in subst.items()}
            subst[b[1]] = a
        else:
            if a[1] != b[1] or len(a[2]) != len(b[2]):
                return None
            for xa, xb in zip(a[2], b[2]):
                eqs.append((xa, xb))
    return subst

# Definition 1: <l and <lo on positions (tuples of positive ints)
def lt_l(p, q):
    if not p or not q:
        return False
    if p[0] < q[0]:
        return True
    if p[0] == q[0]:
        return lt_l(p[1:], q[1:])
    return False

def is_strict_prefix(p, q):
    return len(p) < len(q) and q[:len(p)] == p

def lt_lo(p, q):
    return lt_l(p, q) or is_strict_prefix(p, q)

# Shorthands for the sieve TRS (RTA 2015, p. 209)
ZERO = F("0")
NIL = F("nil")
def S(x): return F("s", x)
def CONS(x, y): return F(":", x, y)
def PRIMES(n): return F("primes", n)
def SIEVE(x): return F("sieve", x)
def FROM(x): return F("from", x)
def FILTER(a, b, c): return F("filter", a, b, c)
def TAKE(a, b): return F("take", a, b)

RULES = [
    ("r1_primes",   PRIMES(V("n")),                         TAKE(V("n"), SIEVE(FROM(S(S(ZERO)))))),
    ("r2_sieve0",   SIEVE(CONS(ZERO, V("y"))),              SIEVE(V("y"))),
    ("r3_sieves",   SIEVE(CONS(S(V("x")), V("y"))),         CONS(S(V("x")), SIEVE(FILTER(V("x"), V("y"), V("x"))))),
    ("r4_from",     FROM(V("x")),                           CONS(V("x"), FROM(S(V("x"))))),
    ("r5_filter0",  FILTER(ZERO, CONS(V("y"), V("z")), V("w")),    CONS(ZERO, FILTER(V("w"), V("z"), V("w")))),
    ("r6_filters",  FILTER(S(V("x")), CONS(V("y"), V("z")), V("w")), CONS(V("y"), FILTER(V("x"), V("z"), V("w")))),
    ("r7_take0",    TAKE(ZERO, V("y")),                     NIL),
    ("r8_takes",    TAKE(S(V("n")), CONS(V("x"), V("y"))),  CONS(V("x"), TAKE(V("n"), V("y")))),
]

def redexes(t):
    out = []
    for p in fun_positions(t):
        sub = subterm(t, p)
        for rname, lhs, rhs in RULES:
            s = match(lhs, sub)
            if s is not None:
                out.append((p, rname, lhs, rhs, s))
    return out

def lo_redex(t):
    rs = redexes(t)
    if not rs:
        return None
    best = rs[0]
    for cand in rs[1:]:
        if lt_lo(cand[0], best[0]):
            best = cand
    # Confirm <lo totality vs all other redexes
    for cand in rs:
        if cand[0] != best[0]:
            assert lt_lo(best[0], cand[0]) and not lt_lo(cand[0], best[0])
    return best

def contract(t, pos, rhs, subst):
    return replace(t, pos, apply_subst(rhs, subst))

def step_lo(t):
    r = lo_redex(t)
    if r is None:
        return None
    pos, rname, _, rhs, subst = r
    return (pos, rname, contract(t, pos, rhs, subst))

def numeral(k):
    res = ZERO
    for _ in range(k):
        res = S(res)
    return res

def build_uk(k):
    res = FROM(numeral(k))
    j = k - 1
    while j >= 0:
        res = CONS(numeral(j), res)
        j -= 1
    return res

def check_orthogonality_and_left_normality():
    non_ln = []
    for rname, lhs, rhs in RULES:
        vs = vars_list(lhs)
        assert len(vs) == len(set(vs)), "not left-linear: " + rname
        for v in vars_list(rhs):
            assert v in vs, "extra var in rhs: " + rname
        if not is_left_normal(lhs):
            non_ln.append(rname)
    assert non_ln == ["r6_filters", "r8_takes"], "unexpected non-LN: " + str(non_ln)

    overlaps = 0
    for i, (n1, l1, _) in enumerate(RULES):
        l1r = rename_vars(l1, "1")
        for j, (n2, l2, _) in enumerate(RULES):
            l2r = rename_vars(l2, "2")
            for p in fun_positions(l2r):
                if i == j and p == ():
                    continue
                u = unify(l1r, subterm(l2r, p))
                if u is not None:
                    overlaps += 1
                    raise AssertionError("overlap: %s @ %s inside %s" % (n1, p, n2))
    assert overlaps == 0

def check_main_counterexample():
    t0 = TAKE(S(ZERO), TAKE(S(FROM(ZERO)), FROM(ZERO)))
    assert size(t0) == 9, size(t0)

    # 1. Exact 4-step normalizing sequence to 0 : nil
    seq = [
        ((2, 2), "r4_from"),
        ((2,),   "r8_takes"),
        ((),     "r8_takes"),
        ((2,),   "r7_take0"),
    ]
    cur = t0
    for pos, expected_rule in seq:
        sub = subterm(cur, pos)
        matched = False
        for rname, lhs, rhs in RULES:
            if rname == expected_rule:
                st = match(lhs, sub)
                assert st is not None, (expected_rule, cur, pos)
                cur = contract(cur, pos, rhs, st)
                matched = True
                break
        assert matched
    assert cur == CONS(ZERO, NIL)
    assert redexes(cur) == []

    # 2. Exact LO divergence for k = 0..30
    cur = t0
    for k in range(31):
        expected_tk = TAKE(S(ZERO), TAKE(S(build_uk(k)), FROM(ZERO)))
        assert cur == expected_tk, (k, cur)
        rs = redexes(cur)
        positions = sorted(r[0] for r in rs)
        expected_p1 = (2, 1, 1) + (2,) * k
        expected_p2 = (2, 2)
        assert positions == sorted([expected_p1, expected_p2]), (k, positions)
        assert lt_lo(expected_p1, expected_p2) and not lt_lo(expected_p2, expected_p1)
        pos, rname, nxt = step_lo(cur)
        assert pos == expected_p1 and rname == "r4_from"
        cur = nxt

def check_filter_variant():
    t0 = TAKE(S(ZERO), FILTER(S(FROM(ZERO)), FROM(ZERO), ZERO))
    assert size(t0) == 10
    seq = [
        ((2, 2), "r4_from"),
        ((2,),   "r6_filters"),
        ((),     "r8_takes"),
        ((2,),   "r7_take0"),
    ]
    cur = t0
    for pos, expected_rule in seq:
        sub = subterm(cur, pos)
        for rname, lhs, rhs in RULES:
            if rname == expected_rule:
                st = match(lhs, sub)
                assert st is not None
                cur = contract(cur, pos, rhs, st)
                break
    assert cur == CONS(ZERO, NIL)
    assert redexes(cur) == []

    cur = t0
    for k in range(31):
        expected_tk = TAKE(S(ZERO), FILTER(S(build_uk(k)), FROM(ZERO), ZERO))
        assert cur == expected_tk
        positions = sorted(r[0] for r in redexes(cur))
        expected_p1 = (2, 1, 1) + (2,) * k
        assert positions == sorted([expected_p1, (2, 2)])
        pos, rname, nxt = step_lo(cur)
        assert pos == expected_p1 and rname == "r4_from"
        cur = nxt

def check_positive_primes():
    # primes(s(0)) ->* s(s(0)) : nil under lo
    for m, expected_list in [(0, []), (1, [2]), (2, [2, 3]), (3, [2, 3, 5])]:
        cur = PRIMES(numeral(m))
        steps = 0
        while steps < 400:
            res = step_lo(cur)
            if res is None:
                break
            cur = res[2]
            steps += 1
        assert redexes(cur) == [], (m, steps, cur)
        exp = NIL
        for p in reversed(expected_list):
            exp = CONS(numeral(p), exp)
        assert cur == exp, (m, cur, exp)

def check_bounded_minimality_ground():
    # Exhaustive check over all ground terms of size <= 4 (plus 2 size-8 boundary terms).
    nullary = [ZERO, NIL]
    unary = ["s", "from", "sieve", "primes"]
    binary = [":", "take"]
    ternary = ["filter"]

    by_size = {1: list(nullary)}
    for sz in range(2, 5):
        cur_list = []
        for sym in unary:
            for a in by_size[sz - 1]:
                cur_list.append(F(sym, a))
        for sym in binary:
            for s1 in range(1, sz - 1):
                s2 = sz - 1 - s1
                for a in by_size[s1]:
                    for b in by_size[s2]:
                        cur_list.append(F(sym, a, b))
        for sym in ternary:
            for s1 in range(1, sz - 2):
                for s2 in range(1, sz - 1 - s1):
                    s3 = sz - 1 - s1 - s2
                    for a in by_size[s1]:
                        for b in by_size[s2]:
                            for c in by_size[s3]:
                                cur_list.append(F(sym, a, b, c))
        by_size[sz] = cur_list

    lo_cache = {}
    def lo_normalizes(t, budget=80):
        cur = t
        trail = []
        for _ in range(budget):
            if cur in lo_cache:
                ans = lo_cache[cur]
                for u in trail:
                    lo_cache[u] = ans
                return ans
            trail.append(cur)
            res = step_lo(cur)
            if res is None:
                for u in trail:
                    lo_cache[u] = True
                return True
            cur = res[2]
        return False

    def has_nf_bfs(t, max_nodes=60):
        seen = {t}
        q = deque([t])
        while q and len(seen) <= max_nodes:
            u = q.popleft()
            rs = redexes(u)
            if not rs:
                return True
            for pos, _, _, rhs, subst in rs:
                v = contract(u, pos, rhs, subst)
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        return False

    checked = 0
    lo_div = 0
    for sz in range(1, 5):
        for t in by_size[sz]:
            checked += 1
            if not lo_normalizes(t, budget=40):
                lo_div += 1
                assert not has_nf_bfs(t, max_nodes=30), "counterexample at size %d: %s" % (sz, t)

    # Also verify exact non-counterexample behavior on key size-8 boundary terms:
    boundary_norm = [
        TAKE(S(ZERO), SIEVE(CONS(ZERO, FROM(ZERO)))),
        FILTER(ZERO, TAKE(S(ZERO), FROM(ZERO)), ZERO),
    ]
    for bt in boundary_norm:
        assert size(bt) == 8
        assert lo_normalizes(bt, budget=80), bt
    return checked, lo_div

def main():
    check_orthogonality_and_left_normality()
    check_main_counterexample()
    check_filter_variant()
    check_positive_primes()
    checked, lo_div = check_bounded_minimality_ground()
    print(
        "OK: R_sieve orthogonal (64 rule pairs, 0 overlaps), non-LN={r6_filters, r8_takes}; "
        "t_0 (size 9) ->* 0:nil (4 steps) & LO diverges (k=0..30 exact); "
        "t'_0 (size 10) verified (k=0..30); primes(0..3) LO-normalize; "
        "0 counterexamples in %d ground terms of size <= 4 (lo_div=%d) + 2 size-8 boundary checks."
        % (checked, lo_div)
    )

if __name__ == "__main__":
    main()
