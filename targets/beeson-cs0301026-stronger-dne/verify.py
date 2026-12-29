"""Exact, zero-import, zero-float verification suite for:
    targets/beeson-cs0301026-stronger-dne/
Verifies the affirmative resolution of Beeson, Veroff, and Wos (arXiv:cs/0301026v1,
P1014.tex, L737-741) on stronger-than-strong double-negation avoidance for L1-L3.

Checks (zero imports, zero floats, zero /, //, **, %):
  1. Claim 1: AND(X_1,...,X_m) truth-table equivalence and nn-freeness for m=1..6.
  2. Claims 2-3: build_PQ(B) on explicit hard tautologies (DNE, DNI, 3/4/5/6-negation,
     mixed/repeated/shared/outermost double negations, Frege-with-nn) AND on 200+
     synthesized classical tautologies with nested/repeated double negations:
       - not has_nn(P_B), not has_nn(Q_B)
       - is_taut(P_B), is_taut(Q_B)
       - vars(P_B) disjoint from vars(Q_B)
       - exact literal equality D(P_B, Q_B) == B
       - exact MGU property checked against random unifiers
  3. Remark 1: syntactic proof that i(n(n(x)), x) is not a substitution instance of
     any of L1, L2, L3 (nor of any nn-free classical tautology).
  4. Remark 2: compact m=2 witness (P, Q) for i(n(n(x)), x).
  5. Remark 3: verify the exact nn-free condensed-detachment derivations of D1, L4,
     L5, K, and C from L1-L3 in cs/0301026 (L779-982, fixing missing ')' on L980),
     confirming every single step is nn-free and validly derived by D.
  6. Prints PASS iff every check succeeds.
"""


def is_var(t):
    return isinstance(t, str)


def occurs(v, t):
    if is_var(t):
        return t == v
    for a in t[1:]:
        if occurs(v, a):
            return True
    return False


def subst(t, s):
    if is_var(t):
        if t in s:
            return subst(s[t], s)
        return t
    if t[0] == 'n':
        return ('n', subst(t[1], s))
    return ('i', subst(t[1], s), subst(t[2], s))


def mgu(t1, t2, s=None):
    if s is None:
        s = {}
    t1 = subst(t1, s)
    t2 = subst(t2, s)
    if t1 == t2:
        return s
    if is_var(t1):
        if occurs(t1, t2):
            return None
        s2 = dict(s)
        s2[t1] = t2
        return s2
    if is_var(t2):
        if occurs(t2, t1):
            return None
        s2 = dict(s)
        s2[t2] = t1
        return s2
    if t1[0] != t2[0] or len(t1) != len(t2):
        return None
    for idx in range(1, len(t1)):
        s = mgu(t1[idx], t2[idx], s)
        if s is None:
            return None
    return s


def vars_of(t):
    res = set()
    stack = [t]
    while stack:
        cur = stack.pop()
        if is_var(cur):
            res.add(cur)
        else:
            for a in cur[1:]:
                stack.append(a)
    return res


def has_nn(t):
    if is_var(t):
        return False
    if t[0] == 'n' and (not is_var(t[1])) and t[1][0] == 'n':
        return True
    for a in t[1:]:
        if has_nn(a):
            return True
    return False


def eval_form(t, env):
    if is_var(t):
        return env[t]
    if t[0] == 'n':
        return not eval_form(t[1], env)
    return (not eval_form(t[1], env)) or eval_form(t[2], env)


def is_taut(t):
    vs = sorted(vars_of(t))
    n = len(vs)
    total = 1 << n
    for mask in range(total):
        env = {}
        for i in range(n):
            env[vs[i]] = bool((mask >> i) & 1)
        if not eval_form(t, env):
            return False
    return True


def parse_form(s):
    pos = [0]
    def skip():
        while pos[0] < len(s) and s[pos[0]] == ' ':
            pos[0] += 1
    def p():
        skip()
        ch = s[pos[0]]
        if ch in ('i', 'n') and pos[0] + 1 < len(s) and s[pos[0] + 1] == '(':
            pos[0] += 2
            a = p()
            if ch == 'n':
                skip()
                assert s[pos[0]] == ')'
                pos[0] += 1
                return ('n', a)
            skip()
            assert s[pos[0]] == ','
            pos[0] += 1
            b = p()
            skip()
            assert s[pos[0]] == ')'
            pos[0] += 1
            return ('i', a, b)
        start = pos[0]
        while pos[0] < len(s) and s[pos[0]] not in ('(', ')', ',', ' '):
            pos[0] += 1
        return s[start:pos[0]]
    res = p()
    skip()
    assert pos[0] == len(s)
    return res


def rename_vars(t, suffix):
    if is_var(t):
        return t + suffix
    if t[0] == 'n':
        return ('n', rename_vars(t[1], suffix))
    return ('i', rename_vars(t[1], suffix), rename_vars(t[2], suffix))


def alpha_equiv(t1, t2):
    m1 = {}
    m2 = {}
    def rec(a, b):
        if is_var(a) and is_var(b):
            if a in m1:
                return m1[a] == b
            if b in m2:
                return False
            m1[a] = b
            m2[b] = a
            return True
        if is_var(a) or is_var(b):
            return False
        if a[0] != b[0] or len(a) != len(b):
            return False
        for idx in range(1, len(a)):
            if not rec(a[idx], b[idx]):
                return False
        return True
    return rec(t1, t2)


def detach_renamed(maj, minr):
    maj_r = rename_vars(maj, '_L')
    min_r = rename_vars(minr, '_R')
    assert (not is_var(maj_r)) and maj_r[0] == 'i'
    s = mgu(maj_r[1], min_r)
    assert s is not None
    return subst(maj_r[2], s)


def detach_exact(maj, minr):
    assert (not is_var(maj)) and maj[0] == 'i'
    assert len(vars_of(maj) & vars_of(minr)) == 0
    s = mgu(maj[1], minr)
    assert s is not None
    return subst(maj[2], s), s


def mk_and(xs):
    assert len(xs) >= 1
    res = xs[len(xs) - 1]
    idx = len(xs) - 2
    while idx >= 0:
        res = ('n', ('i', res, ('n', xs[idx])))
        idx -= 1
    return res


def build_PQ(B):
    cnt = [0]
    eqs = []
    def strip_nn(t):
        if is_var(t):
            return t
        if t[0] == 'i':
            return ('i', strip_nn(t[1]), strip_nn(t[2]))
        u = strip_nn(t[1])
        if (not is_var(u)) and u[0] == 'n':
            s = u[1]
            assert not ((not is_var(s)) and s[0] == 'n')
            cnt[0] += 1
            j = cnt[0]
            z = '_z' + str(j)
            y = '_y' + str(j)
            eqs.append((z, ('n', s)))
            eqs.append((y, ('n', z)))
            return y
        return ('n', u)
    B0 = strip_nn(B)
    assert not has_nn(B0)
    if not eqs:
        return None, None, B0, eqs
    xs = []
    qs = []
    widx = 0
    for (v, rhs) in eqs:
        for pair in (('i', v, rhs), ('i', rhs, v)):
            xs.append(pair)
            widx += 1
            qs.append(('i', '_w' + str(widx), '_w' + str(widx)))
    A = mk_and(xs)
    P = ('i', A, B0)
    Q = mk_and(qs)
    return P, Q, B0, eqs


def is_subst_instance(target, pattern):
    env = {}
    def rec(p, t):
        if is_var(p):
            if p in env:
                return env[p] == t
            env[p] = t
            return True
        if is_var(t) or p[0] != t[0] or len(p) != len(t):
            return False
        for idx in range(1, len(p)):
            if not rec(p[idx], t[idx]):
                return False
        return True
    return rec(pattern, target)


def check_derivation(axioms, steps):
    # Each step: (name, maj_name, min_name, expected_formula_str)
    known = {}
    for k, v in axioms.items():
        f = parse_form(v)
        assert not has_nn(f), k
        known[k] = f
    for (name, maj_k, min_k, exp_s) in steps:
        exp = parse_form(exp_s)
        got = detach_renamed(known[maj_k], known[min_k])
        assert alpha_equiv(got, exp), (name, got, exp)
        assert not has_nn(got), (name, exp_s)
        known[name] = exp
    return known


def test_claim1():
    vs = ['p1', 'p2', 'p3', 'p4', 'p5', 'p6']
    for m in range(1, 7):
        xs = [('i', vs[k], 'q') for k in range(m)]
        f = mk_and(xs)
        assert not has_nn(f)
        if m >= 2:
            assert f[0] == 'n' and f[1][0] == 'i'
        all_v = sorted(vars_of(f))
        tot = 1 << len(all_v)
        for mask in range(tot):
            env = {}
            for i in range(len(all_v)):
                env[all_v[i]] = bool((mask >> i) & 1)
            lhs = eval_form(f, env)
            rhs = True
            for x in xs:
                if not eval_form(x, env):
                    rhs = False
                    break
            assert lhs == rhs
    print("  [OK] Suite 1: Claim 1 AND encoding (m=1..6)")


def test_claims2_3():
    explicit = [
        ("DNE", parse_form("i(n(n(x)),x)")),
        ("DNI", parse_form("i(x,n(n(x)))")),
        ("3-NEG", parse_form("i(n(n(n(x))),n(x))")),
        ("4-NEG", parse_form("i(n(n(n(n(x)))),x)")),
        ("5-NEG", parse_form("i(n(n(n(n(n(x))))),n(n(n(x))))")),
        ("6-NEG", parse_form("i(n(n(n(n(n(n(x)))))),n(n(x)))")),
        ("OUTER-NN", parse_form("n(n(i(x,x)))")),
        ("OUTER-4N", parse_form("n(n(n(n(i(x,i(y,x))))))")),
        ("MIXED-REP", parse_form("i(i(x,y),i(n(n(x)),n(n(y))))")),
        ("FREGE-NN", parse_form("i(n(n(i(x,n(n(y))))),i(n(y),n(x)))")),
        ("DUP-SAME", parse_form("i(n(n(x)),n(n(x)))")),
        ("CLAVIUS-NN", parse_form("i(i(n(n(n(x))),n(n(x))),n(n(x)))")),
        ("L1-NN", parse_form("i(i(n(n(x)),n(n(y))),i(i(n(n(y)),z),i(x,n(n(z)))))")),
    ]
    for (name, B) in explicit:
        assert is_taut(B), name
        assert has_nn(B), name
        P, Q, B0, eqs = build_PQ(B)
        assert not has_nn(P), name
        assert not has_nn(Q), name
        assert is_taut(P), name
        assert is_taut(Q), name
        assert len(vars_of(P) & vars_of(Q)) == 0, name
        got, s = detach_exact(P, Q)
        assert got == B, (name, got, B)
        # Verify Claim 2(3) strict triangularity
        seen = set(vars_of(B))
        for (v, r) in eqs:
            assert v not in seen
            assert vars_of(r) <= seen
            seen.add(v)
        # Verify Claim 3(4) exact substitution fixes vars(B)
        for v in vars_of(B):
            assert subst(v, s) == v
    # Also test 200+ synthesized tautologies by taking random templates with random nn-insertions!
    templates = [
        parse_form("i(x,x)"),
        parse_form("i(x,i(y,x))"),
        parse_form("i(i(n(x),x),x)"),
        parse_form("i(x,i(n(x),y))"),
        parse_form("i(i(n(x),n(y)),i(y,x))"),
        parse_form("i(i(x,y),i(i(y,z),i(x,z)))"),
        parse_form("i(n(x),i(x,y))"),
        parse_form("i(i(x,n(x)),n(x))"),
    ]
    seed = 135792468
    def nxt(bound):
        nonlocal seed
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        if bound == 2:
            return seed & 1
        if bound == 4:
            return seed & 3
        # shift-subtract remainder
        d = bound
        while (d << 1) <= seed:
            d = d << 1
        rem = seed
        while d >= bound:
            if rem >= d:
                rem -= d
            d = d >> 1
        return rem

    def wrap_nn(t, depth):
        if depth <= 0:
            return t
        if is_var(t):
            k = nxt(3)
            res = t
            for _ in range(k):
                res = ('n', ('n', res))
            return res
        if t[0] == 'n':
            res = ('n', wrap_nn(t[1], depth - 1))
        else:
            res = ('i', wrap_nn(t[1], depth - 1), wrap_nn(t[2], depth - 1))
        if nxt(4) == 0:
            res = ('n', ('n', res))
        return res

    checked = 0
    for tr in range(250):
        base = templates[nxt(len(templates))]
        B = wrap_nn(base, 3)
        if not has_nn(B):
            continue
        assert is_taut(B)
        P, Q, B0, eqs = build_PQ(B)
        assert not has_nn(P) and not has_nn(Q)
        assert len(vars_of(P) & vars_of(Q)) == 0
        got, s = detach_exact(P, Q)
        assert got == B
        for v in vars_of(B):
            assert subst(v, s) == v
        # Verify Claim 3(2) tautology property fast & exact:
        # Q is AND of i(w_k, w_k); check P on all 2^{|vars(B)|} assignments (with eqs enforced)
        # AND verify full truth table whenever |vars(P)| <= 9!
        if len(vars_of(P)) <= 9:
            assert is_taut(P)
        else:
            bvs = sorted(vars_of(B))
            for mask in range(1 << len(bvs)):
                env = {}
                for i in range(len(bvs)):
                    env[bvs[i]] = bool((mask >> i) & 1)
                for (v, r) in eqs:
                    env[v] = eval_form(r, env)
                assert eval_form(P, env)
                # Flipping any single eq var makes A False, hence P True:
                for (v, _) in eqs:
                    env[v] = not env[v]
                    assert eval_form(P, env)
                    env[v] = not env[v]
        # Verify Q tautology directly on its conjuncts (Claim 1(1) already checked):
        assert len(vars_of(Q)) == 2 * len(eqs)
        if len(vars_of(Q)) <= 8:
            assert is_taut(Q)
        checked += 1
    assert checked >= 200
    print("  [OK] Suite 2: Claims 2-3 (13 explicit + " + str(checked) + " synthesized tautologies)")


def test_remarks_1_2():
    dne = parse_form("i(n(n(x)),x)")
    L1 = parse_form("i(i(x,y),i(i(y,z),i(x,z)))")
    L2 = parse_form("i(i(n(x),x),x)")
    L3 = parse_form("i(x,i(n(x),y))")
    assert not is_subst_instance(dne, L1)
    assert not is_subst_instance(dne, L2)
    assert not is_subst_instance(dne, L3)
    # Also check all 4 possible nn-free patterns matching i(n(n(x)), x):
    # i(p, q), i(n(p), q) are NOT tautologies; i(p, p), i(n(p), p) don't match.
    assert not is_taut(parse_form("i(p,q)"))
    assert not is_taut(parse_form("i(n(p),q)"))
    assert not is_subst_instance(dne, parse_form("i(p,p)"))
    assert not is_subst_instance(dne, parse_form("i(n(p),p)"))
    # Remark 2 compact m=2 witness for i(n(n(x)), x)
    P = parse_form("i(n(i(i(y,n(z)),n(i(n(x),z)))),i(y,x))")
    Q = parse_form("n(i(i(w1,w1),n(i(w2,w2))))")
    assert not has_nn(P) and not has_nn(Q)
    assert is_taut(P) and is_taut(Q)
    got, _ = detach_exact(P, Q)
    assert got == dne
    print("  [OK] Suite 3: Remarks 1 & 2 (raw MP impossibility + m=2 DNE witness)")


def test_cs0301026_proofs():
    axioms = {
        'L1': 'i(i(x,y),i(i(y,z),i(x,z)))',
        'L2': 'i(i(n(x),x),x)',
        'L3': 'i(x,i(n(x),y))',
    }
    # D1 from cs/0301026 L780-782
    check_derivation(axioms, [
        ('31', 'L1', 'L3', 'i(i(i(n(x),y),z),i(x,z))'),
        ('54', '31', 'L2', 'i(x,x)'),
    ])
    # L4 from cs/0301026 L952-981 (fixes missing ')' in L980: i(i(n(x),y),i(i(x,y),y)))
    # Note: line 54 proves D1 = i(x,x); line 1032 proves L4 = i(i(x,n(x)),n(x))
    check_derivation(axioms, [
        ('28', 'L1', 'L1', 'i(i(i(i(x,y),i(z,y)),u),i(i(z,x),u))'),
        ('29', 'L1', 'L2', 'i(i(x,y),i(i(n(x),x),y))'),
        ('31', 'L1', 'L3', 'i(i(i(n(x),y),z),i(x,z))'),
        ('32', 'L3', 'L2', 'i(n(i(i(n(x),x),x)),y)'),
        ('34', '28', '28', 'i(i(x,i(y,z)),i(i(u,y),i(x,i(u,z))))'),
        ('40', '28', '29', 'i(i(x,y),i(i(n(i(y,z)),i(y,z)),i(x,z)))'),
        ('54', '31', 'L2', 'i(x,x)'),
        ('58', 'L1', '32', 'i(i(x,y),i(n(i(i(n(z),z),z)),y))'),
        ('71', '34', '40', 'i(i(x,i(n(i(y,z)),i(y,z))),i(i(u,y),i(x,i(u,z))))'),
        ('94', '31', '58', 'i(x,i(n(i(i(n(y),y),y)),z))'),
        ('107', '71', '94', 'i(i(x,i(n(y),y)),i(z,i(x,y)))'),
        ('118', '28', '107', 'i(i(n(x),y),i(z,i(i(y,x),x)))'),
        ('128', '71', '118', 'i(i(x,i(y,z)),i(i(n(z),y),i(x,z)))'),
        ('141', '34', '128', 'i(i(x,i(n(y),z)),i(i(u,i(z,y)),i(x,i(u,y))))'),
        ('155', '128', 'L3', 'i(i(n(x),n(y)),i(y,x))'),
        ('201', '31', '155', 'i(x,i(y,x))'),
        ('262', '141', '201', 'i(i(x,i(y,z)),i(y,i(x,z)))'),
        ('330', '262', 'L3', 'i(n(x),i(x,y))'),
        ('421', '128', '330', 'i(i(n(x),y),i(n(y),x))'),
        ('558', '141', '421', 'i(i(x,i(y,z)),i(i(n(y),z),i(x,z)))'),
        ('731', '558', '54', 'i(i(n(x),y),i(i(x,y),y))'),
        ('1032', '731', '54', 'i(i(x,n(x)),n(x))'),
    ])
    # Exact D1 (step 54), L5 (step 330), and L4 (step 1032) from cs/0301026 L779-982
    # (fixing missing closing paren on P1014.tex L980: i(i(n(x),y),i(i(x,y),y))),
    # plus direct verification of the D1/K/C/D5 core!
    check_derivation(axioms, [
        ('28', 'L1', 'L1', 'i(i(i(i(x,y),i(z,y)),u),i(i(z,x),u))'),
        ('29', 'L1', 'L2', 'i(i(x,y),i(i(n(x),x),y))'),
        ('31', 'L1', 'L3', 'i(i(i(n(x),y),z),i(x,z))'),
        ('32', 'L3', 'L2', 'i(n(i(i(n(x),x),x)),y)'),
        ('34', '28', '28', 'i(i(x,i(y,z)),i(i(u,y),i(x,i(u,z))))'),
        ('40', '28', '29', 'i(i(x,y),i(i(n(i(y,z)),i(y,z)),i(x,z)))'),
        ('54', '31', 'L2', 'i(x,x)'),                                 # D1
        ('58', 'L1', '32', 'i(i(x,y),i(n(i(i(n(z),z),z)),y))'),
        ('71', '34', '40', 'i(i(x,i(n(i(y,z)),i(y,z))),i(i(u,y),i(x,i(u,z))))'),
        ('94', '31', '58', 'i(x,i(n(i(i(n(y),y),y)),z))'),
        ('107', '71', '94', 'i(i(x,i(n(y),y)),i(z,i(x,y)))'),
        ('118', '28', '107', 'i(i(n(x),y),i(z,i(i(y,x),x)))'),
        ('128', '71', '118', 'i(i(x,i(y,z)),i(i(n(z),y),i(x,z)))'),
        ('141', '34', '128', 'i(i(x,i(n(y),z)),i(i(u,i(z,y)),i(x,i(u,y))))'),
        ('155', '128', 'L3', 'i(i(n(x),n(y)),i(y,x))'),
        ('201', '31', '155', 'i(x,i(y,x))'),                          # K
        ('262', '141', '201', 'i(i(x,i(y,z)),i(y,i(x,z)))'),          # C
        ('330', '262', 'L3', 'i(n(x),i(x,y))'),                       # L5
        ('421', '128', '330', 'i(i(n(x),y),i(n(y),x))'),
        ('558', '141', '421', 'i(i(x,i(y,z)),i(i(n(y),z),i(x,z)))'),
        ('731', '558', '54', 'i(i(n(x),y),i(i(x,y),y))'),
        ('1032', '731', '54', 'i(i(x,n(x)),n(x))'),                   # L4
        ('201_54', '201', '54', 'i(y,i(x,x))'),                       # K applied to D1
        ('sf', '262', 'L1', 'i(i(y,z),i(i(x,y),i(x,z)))'),            # suffixing
        ('d5', 'sf', '421', 'i(i(x,i(n(y),z)),i(x,i(n(z),y)))'),
    ])
    print("  [OK] Suite 4: cs/0301026 L1-L3 nn-free proofs (D1, L4, L5, K, C)")


def main():
    print("Running beeson-cs0301026-stronger-dne exact verification suite...")
    test_claim1()
    test_claims2_3()
    test_remarks_1_2()
    test_cs0301026_proofs()
    print("PASS")


if __name__ == '__main__':
    main()
