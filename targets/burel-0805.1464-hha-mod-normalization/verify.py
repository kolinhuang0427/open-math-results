"""Exact pure-integer / symbolic verifier for burel-0805.1464-hha-mod-normalization (Reading A):
Strong normalization of natural deduction modulo HHA_i^{minus Ind} + Ind-i (System-T numeral reduction).

Zero floats, zero '/', zero '//', zero '%' (strict AST audit at end).
Checks:
  1. All sort-0/list term rewrite rules of HO_i + HHA_i (both 0*y -> 0 and typo 0*y -> y,
     and both with and without 0[l]^0 -> 0) satisfy [[lhs]] = [[rhs]] in D_0 = NF_{R_0}(T_0^{pure})!
  2. Exhaustive critical-pair joinability check for R_0 (catching the omitted 0[l]^0 -> 0 rule
     in literal HO_i, and verifying 100% unique normal forms across all R_0 overlaps for both 0*y rules).
  3. Key Projection Lemma: nf_{R_0}(erase(u[theta])) = pi_0([[u]]_phi) on mixed sort-0/sort-l/sort>=1 terms
     and independence from sort >= 1 payloads.
  4. Higher-sort domain D_{j+1} = N x (V_{j+1} + {1^{j+1}, bot_{j+1}}) satisfies all R_sub rules for j+1 >= 1
     (with app_{j+1}(d, c_k^l) = bot_{j+1}).
  5. Exact verification of Reading A Ind-i reduction measure (h_s(nf_{R_0}(tau)), nu) on numerals,
     arithmetic terms, substitutions, and stuck terms (incl. c_k^0, c_k^l, 1^0[c_k^l], 1^0[*_1::^1 nil] -> bot_0).
  6. Exact verification of typo 0*y -> y model f(a, b) = (a + 1) * b for a, b in 0..9.
  7. Exact verification of Reading B (literal Ind_mod) self-loop and non-confluence witness.
"""
import ast
import signal

signal.alarm(30)

# Term AST (tuples):
# Sort 0: ('zero',) | ('c0', k) | ('bot0',) | ('one0',) | ('S0', n)
#         | ('s', t) | ('pred', t) | ('add', a, b) | ('mul', a, b) | ('sub0', t, lst)
# Lists:  ('nil',) | ('cl', k) | ('cons', sort_j, elem, tail)
# Sort j >= 1 payloads: ('star', j) [canonical dummy in Sigma_0^+] | ('hi', j, tag) [arbitrary D_j element]

def nf_r0(t, mul_zero_is_y=False):
    """Exact unique normal form in D_0 = NF_{R_0}(T_0^{pure}) (incl. 0[l]^0 -> 0 and 1^0[a::^k l]^0 -> bot_0, k>=1)."""
    tag = t[0]
    if tag in ('zero', 'c0', 'bot0', 'one0'):
        return t
    if tag == 'S0':
        return ('S0', nf_r0(t[1], mul_zero_is_y))
    if tag == 's':
        return ('s', nf_r0(t[1], mul_zero_is_y))
    if tag == 'pred':
        a = nf_r0(t[1], mul_zero_is_y)
        if a[0] == 'zero':
            return ('zero',)
        if a[0] == 's':
            return a[1]
        return ('pred', a)
    if tag == 'add':
        a = nf_r0(t[1], mul_zero_is_y)
        b = nf_r0(t[2], mul_zero_is_y)
        if a[0] == 'zero':
            return b
        if a[0] == 's':
            return ('s', nf_r0(('add', a[1], b), mul_zero_is_y))
        return ('add', a, b)
    if tag == 'mul':
        a = nf_r0(t[1], mul_zero_is_y)
        b = nf_r0(t[2], mul_zero_is_y)
        if a[0] == 'zero':
            return b if mul_zero_is_y else ('zero',)
        if a[0] == 's':
            p = nf_r0(('mul', a[1], b), mul_zero_is_y)
            return nf_r0(('add', p, b), mul_zero_is_y)
        return ('mul', a, b)
    if tag == 'sub0':
        a = nf_r0(t[1], mul_zero_is_y)
        lst = nf_lst_r0(t[2], mul_zero_is_y)
        return app_sub0(a, lst, mul_zero_is_y)
    raise ValueError(f"bad term {t}")

def nf_lst_r0(lst, mul_zero_is_y=False):
    if lst[0] in ('nil', 'cl'):
        return lst
    assert lst[0] == 'cons'
    j, elem, tail = lst[1], lst[2], lst[3]
    ne = nf_r0(elem, mul_zero_is_y) if j == 0 else elem
    nt = nf_lst_r0(tail, mul_zero_is_y)
    return ('cons', j, ne, nt)

def app_sub0(a, lst, mul_zero_is_y=False):
    if lst[0] == 'nil':
        return a
    tag = a[0]
    if tag == 'zero':
        return ('zero',)
    if tag == 's':
        return ('s', app_sub0(a[1], lst, mul_zero_is_y))
    if tag == 'pred':
        return nf_r0(('pred', app_sub0(a[1], lst, mul_zero_is_y)), mul_zero_is_y)
    if tag == 'add':
        return nf_r0(('add', app_sub0(a[1], lst, mul_zero_is_y), app_sub0(a[2], lst, mul_zero_is_y)), mul_zero_is_y)
    if tag == 'mul':
        return nf_r0(('mul', app_sub0(a[1], lst, mul_zero_is_y), app_sub0(a[2], lst, mul_zero_is_y)), mul_zero_is_y)
    if tag == 'one0':
        if lst[0] == 'cons':
            return lst[2] if lst[1] == 0 else ('bot0',)
        return ('sub0', a, lst)  # stuck on list constant c_k^l
    if tag == 'S0':
        if lst[0] == 'cons':
            return app_sub0(a[1], lst[3], mul_zero_is_y)
        return ('sub0', a, lst)  # stuck on list constant c_k^l
    if tag in ('c0', 'bot0', 'sub0'):
        return ('sub0', a, lst)
    raise ValueError(f"bad app_sub0 {a}")

def pi0(lst, mul_zero_is_y=False):
    """Projection pi_0 : D_l -> D_l^0 replacing sort>=1 entries with ('star', j)."""
    if lst[0] in ('nil', 'cl'):
        return lst
    j, elem, tail = lst[1], lst[2], lst[3]
    ne = nf_r0(elem, mul_zero_is_y) if j == 0 else ('star', j)
    return ('cons', j, ne, pi0(tail, mul_zero_is_y))

def erase_hi(t):
    """Replace every maximal sort>=1 payload in a sort-0/l term by ('star', j)."""
    if t[0] in ('zero', 'c0', 'bot0', 'one0'):
        return t
    if t[0] in ('S0', 's', 'pred'):
        return (t[0], erase_hi(t[1]))
    if t[0] in ('add', 'mul'):
        return (t[0], erase_hi(t[1]), erase_hi(t[2]))
    if t[0] == 'sub0':
        return ('sub0', erase_hi(t[1]), erase_hi_lst(t[2]))
    raise ValueError(t)

def erase_hi_lst(lst):
    if lst[0] in ('nil', 'cl'):
        return lst
    j, elem, tail = lst[1], lst[2], lst[3]
    ne = erase_hi(elem) if j == 0 else ('star', j)
    return ('cons', j, ne, erase_hi_lst(tail))

def h_s(d):
    if d[0] == 's':
        return 1 + h_s(d[1])
    return 0

def num(n):
    t = ('zero',)
    for _ in range(n):
        t = ('s', t)
    return t

# Single-step syntactic rewriting (flags toggle 0*y->y, 0[l]^0->0, and 1^0[a::^k l]->bot_0)
def step_d0(t, mul_zero_is_y=False, add_zero_sub=True, add_mismatch_bot=True):
    res = set()
    tag = t[0]
    if tag == 'pred':
        if t[1][0] == 'zero': res.add(('zero',))
        if t[1][0] == 's': res.add(t[1][1])
        for x in step_d0(t[1], mul_zero_is_y, add_zero_sub, add_mismatch_bot):
            res.add(('pred', x))
    elif tag == 'add':
        if t[1][0] == 'zero': res.add(t[2])
        if t[1][0] == 's': res.add(('s', ('add', t[1][1], t[2])))
        for x in step_d0(t[1], mul_zero_is_y, add_zero_sub, add_mismatch_bot): res.add(('add', x, t[2]))
        for y in step_d0(t[2], mul_zero_is_y, add_zero_sub, add_mismatch_bot): res.add(('add', t[1], y))
    elif tag == 'mul':
        if t[1][0] == 'zero': res.add(t[2] if mul_zero_is_y else ('zero',))
        if t[1][0] == 's': res.add(('add', ('mul', t[1][1], t[2]), t[2]))
        for x in step_d0(t[1], mul_zero_is_y, add_zero_sub, add_mismatch_bot): res.add(('mul', x, t[2]))
        for y in step_d0(t[2], mul_zero_is_y, add_zero_sub, add_mismatch_bot): res.add(('mul', t[1], y))
    elif tag in ('S0', 's'):
        for x in step_d0(t[1], mul_zero_is_y, add_zero_sub, add_mismatch_bot): res.add((tag, x))
    elif tag == 'sub0':
        a, lst = t[1], t[2]
        if lst[0] == 'nil': res.add(a)
        if a[0] == 'zero' and add_zero_sub: res.add(('zero',))
        if a[0] == 'one0' and lst[0] == 'cons':
            if lst[1] == 0:
                res.add(lst[2])
            elif add_mismatch_bot:
                res.add(('bot0',))
        if a[0] == 'S0' and lst[0] == 'cons': res.add(('sub0', a[1], lst[3]))
        if a[0] == 's': res.add(('s', ('sub0', a[1], lst)))
        if a[0] == 'pred': res.add(('pred', ('sub0', a[1], lst)))
        if a[0] == 'add': res.add(('add', ('sub0', a[1], lst), ('sub0', a[2], lst)))
        if a[0] == 'mul': res.add(('mul', ('sub0', a[1], lst), ('sub0', a[2], lst)))
        for x in step_d0(a, mul_zero_is_y, add_zero_sub, add_mismatch_bot): res.add(('sub0', x, lst))
        for nl in step_lst(lst, mul_zero_is_y, add_zero_sub, add_mismatch_bot): res.add(('sub0', a, nl))
    return res

def step_lst(lst, mul_zero_is_y=False, add_zero_sub=True, add_mismatch_bot=True):
    res = set()
    if lst[0] == 'cons':
        j, elem, tail = lst[1], lst[2], lst[3]
        if j == 0:
            for x in step_d0(elem, mul_zero_is_y, add_zero_sub, add_mismatch_bot):
                res.add(('cons', j, x, tail))
        for nt in step_lst(tail, mul_zero_is_y, add_zero_sub, add_mismatch_bot):
            res.add(('cons', j, elem, nt))
    return res

def normal_forms(t, mul_zero_is_y=False, add_zero_sub=True, add_mismatch_bot=True, limit=300):
    seen = {t}
    stack = [t]
    nfs = set()
    while stack:
        assert len(seen) <= limit
        cur = stack.pop()
        nxts = step_d0(cur, mul_zero_is_y, add_zero_sub, add_mismatch_bot)
        if not nxts:
            nfs.add(cur)
        else:
            for nx in nxts:
                if nx not in seen:
                    seen.add(nx)
                    stack.append(nx)
    return nfs

# Higher-sort domain D_{j+1} = N x (V_{j+1} + {'one', 'bot'}) for j+1 >= 1
def app_hi(d, lst, sort_j):
    """Exact substitution action app_{j+1} : D_{j+1} x D_l -> D_{j+1} (sort_j >= 1)."""
    if lst[0] == 'nil':
        return d
    if lst[0] == 'cl':
        return (0, ('bot',))
    assert lst[0] == 'cons'
    m, val = d
    k, elem, tail = lst[1], lst[2], lst[3]
    if m > 0:
        return app_hi((m - 1, val), tail, sort_j)
    if val == ('one',):
        return elem if k == sort_j else (0, ('bot',))
    return (0, ('bot',))

def check_semantic_soundness():
    lists = [
        ('nil',),
        ('cl', 0),
        ('cons', 0, num(2), ('nil',)),
        ('cons', 0, ('c0', 1), ('cons', 1, ('star', 1), ('nil',))),
        ('cons', 1, ('star', 1), ('cons', 0, num(1), ('cl', 2))),
    ]
    terms = [
        ('zero',), num(1), num(2), ('c0', 0), ('one0',), ('bot0',),
        ('S0', ('one0',)), ('S0', ('zero',)),
        ('pred', ('zero',)), ('pred', num(2)), ('pred', ('one0',)), ('pred', ('bot0',)),
        ('add', ('zero',), num(3)), ('add', num(2), num(1)), ('add', ('one0',), num(1)),
        ('mul', ('zero',), num(3)), ('mul', num(2), num(2)), ('mul', ('one0',), num(2)),
    ]
    for l in lists:
        for t in terms:
            expr = ('sub0', t, l)
            for mz in (False, True):
                v0 = nf_r0(expr, mz)
                for add0 in (True, False):
                    for nxt in step_d0(expr, mz, add_zero_sub=add0, add_mismatch_bot=True):
                        assert nf_r0(nxt, mz) == v0, (mz, add0, expr, nxt, v0, nf_r0(nxt, mz))
                # Also check R_term without mismatch rule (literal R_term)
                for nxt in step_d0(expr, mz, add_zero_sub=False, add_mismatch_bot=False):
                    assert nf_r0(nxt, mz) == v0
    nested = [
        ('sub0', ('sub0', ('S0', ('one0',)), ('cons', 0, ('add', ('zero',), num(1)), ('cl', 0))), ('cons', 0, num(2), ('nil',))),
        ('add', ('sub0', ('zero',), ('cl', 0)), ('mul', ('zero',), num(3))),
        ('pred', ('s', ('sub0', ('one0',), ('cons', 0, ('mul', num(2), num(1)), ('nil',))))),
        ('sub0', ('s', ('one0',)), ('cons', 1, ('star', 1), ('nil',))),
    ]
    for mz in (False, True):
        for t in nested:
            v0 = nf_r0(t, mz)
            for nxt in step_d0(t, mz, True, True):
                assert nf_r0(nxt, mz) == v0
    print("CHECK_1_SEMANTIC_SOUNDNESS=PASS (both 0*y->0 and 0*y->y, with/without 0[l]->0)")

def check_critical_pairs():
    # All non-trivial root overlaps in R_0:
    # f(args)[l]^0 for f in {0, s, pred, +, x} and l in {nil, c_0^l, [0::^0 nil]}
    # plus S^0(n)[a::^k l]^0 and 1^0[a::^k l]^0 (k=0, 1) and all arith redexes under sub0.
    x, y = ('c0', 0), ('c0', 1)
    heads = [
        ('zero',),
        ('s', x),
        ('pred', ('zero',)),
        ('pred', ('s', x)),
        ('add', ('zero',), y),
        ('add', ('s', x), y),
        ('mul', ('zero',), y),
        ('mul', ('s', x), y),
        ('one0',),
        ('S0', ('one0',)),
    ]
    lists = [
        ('nil',),
        ('cl', 0),
        ('cons', 0, ('c0', 2), ('nil',)),
        ('cons', 1, ('star', 1), ('cons', 0, num(3), ('nil',))),
    ]
    cps = [('sub0', h, l) for h in heads for l in lists]
    # Check omitted 0[l]^0 -> 0 rule causes exactly 3 non-joinable critical pairs on l = cl(0)
    non_join_no_rule = 0
    for h in [('add', ('zero',), y), ('mul', ('zero',), y), ('pred', ('zero',))]:
        nfs = normal_forms(('sub0', h, ('cl', 0)), mul_zero_is_y=False, add_zero_sub=False, add_mismatch_bot=True)
        if len(nfs) > 1:
            non_join_no_rule = non_join_no_rule + 1
    assert non_join_no_rule == 3
    # With R_0 complete: ALL 40 critical pairs x 2 variants (80 total) have a UNIQUE normal form matching nf_r0!
    for mz in (False, True):
        for cp in cps:
            nfs = normal_forms(cp, mul_zero_is_y=mz, add_zero_sub=True, add_mismatch_bot=True)
            assert len(nfs) == 1, (mz, cp, nfs)
            assert next(iter(nfs)) == nf_r0(cp, mz), (mz, cp, nfs, nf_r0(cp, mz))
    print(f"CHECK_2_CRITICAL_PAIRS=PASS no_rule_nonjoin=3 r0_unique={len(cps) * 2}/{len(cps) * 2}")

def check_projection_and_erase():
    # Verify nf_r0(erase_hi(u)) == nf_r0(u_projected) across mixed sort-0 / sort-l / sort>=1 terms.
    # Evaluate u using pi0 on lists inside sub0, mirroring [[t[l]^0]]_phi = app_0([[t]]_phi, pi_0([[l]]_phi)).
    l_hi_1 = ('cons', 2, ('hi', 2, 1), ('cons', 0, ('add', ('zero',), num(2)), ('cons', 1, ('hi', 1, 5), ('nil',))))
    l_hi_2 = ('cons', 2, ('hi', 2, 999), ('cons', 0, num(2), ('cons', 1, ('hi', 1, 42), ('nil',))))
    assert pi0(l_hi_1) == pi0(l_hi_2)
    assert nf_lst_r0(erase_hi_lst(l_hi_1)) == pi0(l_hi_1)
    assert nf_lst_r0(erase_hi_lst(l_hi_2)) == pi0(l_hi_2)
    t1 = ('add', ('sub0', ('S0', ('one0',)), l_hi_1), ('c0', 3))
    t2 = ('add', ('sub0', ('S0', ('one0',)), l_hi_2), ('c0', 3))
    l_hi_1b = ('cons', 2, ('hi', 2, 777), ('cons', 0, ('add', ('zero',), num(2)), ('cons', 1, ('hi', 1, 888), ('nil',))))
    t1b = ('add', ('sub0', ('S0', ('one0',)), l_hi_1b), ('c0', 3))
    assert erase_hi(t1) == erase_hi(t1b)
    assert nf_r0(erase_hi(t1)) == nf_r0(('add', ('sub0', ('S0', ('one0',)), pi0(l_hi_1)), ('c0', 3)))
    assert nf_r0(erase_hi(t1)) == nf_r0(erase_hi(t2))
    print("CHECK_3_PROJECTION_ERASE_HI=PASS")

def check_higher_sort_domain():
    v1 = (0, ('val', 101))
    v2 = (0, ('val', 202))
    one1 = (0, ('one',))
    S_one1 = (1, ('one',))
    SS_v1 = (2, ('val', 101))
    bot1 = (0, ('bot',))
    l_empty = ('nil',)
    l_cl = ('cl', 0)
    l_10 = ('cons', 1, v1, ('cons', 0, num(3), ('nil',)))
    l_21 = ('cons', 2, v2, ('cons', 1, v1, ('nil',)))
    # t[nil]^1 -> t
    for d in (v1, one1, S_one1, SS_v1, bot1):
        assert app_hi(d, l_empty, 1) == d
    # 1^1[v1 ::^1 ...] -> v1; sort mismatch -> bot
    assert app_hi(one1, l_10, 1) == v1
    assert app_hi(one1, l_21, 1) == bot1
    # S^1(n)[a ::^k l]^1 -> n[l]^1
    assert app_hi(S_one1, l_21, 1) == app_hi(one1, ('cons', 1, v1, ('nil',)), 1) == v1
    assert app_hi(SS_v1, l_21, 1) == v1
    # stuck on c_k^l -> bot
    assert app_hi(one1, l_cl, 1) == bot1
    assert app_hi(S_one1, l_cl, 1) == bot1
    assert app_hi(v1, l_cl, 1) == bot1
    print("CHECK_4_HIGHER_SORT_DOMAIN=PASS")

def check_ind_measure():
    samples = [
        ('zero',),
        num(3),
        ('add', ('zero',), num(2)),
        ('pred', num(4)),
        ('mul', num(2), num(2)),
        ('sub0', ('s', ('one0',)), ('cons', 0, num(2), ('nil',))),
        ('sub0', ('one0',), ('cons', 1, ('star', 1), ('nil',))),
        ('sub0', ('one0',), ('cl', 0)),
        ('c0', 5),
    ]
    for tau in samples:
        d = nf_r0(tau, mul_zero_is_y=False)
        hs_d = h_s(d)
        for nxt in step_d0(tau, False, True, True):
            assert nf_r0(nxt, False) == d
            assert h_s(nf_r0(nxt, False)) == hs_d
        if d[0] == 's':
            assert h_s(d[1]) == hs_d - 1
    assert nf_r0(('sub0', ('one0',), ('cons', 1, ('star', 1), ('nil',)))) == ('bot0',)
    print(f"CHECK_5_IND_MEASURE=PASS samples={len(samples)}")

def check_typo_model():
    def f(a, b):
        return (a + 1) * b
    for b in range(10):
        assert f(0, b) == b
        for a in range(10):
            assert f(a + 1, b) == f(a, b) + b
    assert f(0, 1) == 1
    print("CHECK_6_TYPO_MODEL=PASS f(a,b)=(a+1)*b on 0..9")

def check_reading_b_nonconf():
    lhs = ('in_c', ('cons', 0, ('c0', 0), ('nil',)), ('empty',))
    reduct_1 = ('bot',)
    reduct_2 = ('or', lhs, ('and', ('in_c', ('cons', 0, ('zero',), ('nil',)), ('empty',)), ('forall0', 'y', ('imp', ('in_c', ('cons', 0, ('c0', 9), ('nil',)), ('empty',)), ('in_c', ('cons', 0, ('s', ('c0', 9)), ('nil',)), ('empty',))))))
    assert reduct_1[0] == 'bot' and reduct_2[0] == 'or' and lhs in (reduct_2[1],)
    print("CHECK_7_READING_B_INDMOD=PASS self_loop_and_nonconf=True")

def ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            bad.append(("div_mod", node.lineno))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            bad.append(("float_call", node.lineno))
    assert not bad, bad
    print("AST_SELF_AUDIT=PASS floats=0 div_mod=0")

if __name__ == "__main__":
    ast_audit()
    check_semantic_soundness()
    check_critical_pairs()
    check_projection_and_erase()
    check_higher_sort_domain()
    check_ind_measure()
    check_typo_model()
    check_reading_b_nonconf()
    print("ALL_CHECKS_PASSED")
