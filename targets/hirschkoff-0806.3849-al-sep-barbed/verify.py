"""Zero-float executable verifier for hirschkoff-0806.3849-al-sep-barbed.

Checks:
1. Canonical (Rep, Lin) decomposition for MA structural congruence (all 7 axioms).
2. The 3-value (H, T) congruence algebra over {(0,0), (1,0), (1,1)}:
   - T <= H invariant;
   - congruence under 0, msg, cap, amb, abs, par, rep;
   - invariance under all 7 axioms of ==, eta law, axioms (1)-(3),
     and finite capability/input distribution laws for k = 1..4.
3. Separation of P = in n. !in n. 0 and Q = !in n. 0:
   - (H(P), T(P)) = (1, 0) != (1, 1) = (H(Q), T(Q));
   - P satisfies 1comp (single), Q fails 1comp (splits into in n. 0 | !in n. 0).
4. Exact strong barbed bisimulation (with exact barbs and single-step transition
   matching) between C[P] and C[Q] across closing test contexts using
   ambients, in, out, open, messages, abstractions, and replication.
"""

from collections import deque

# AST constructors (immutable tuples):
# ('zero',)
# ('msg', name)
# ('cap', kind, name, body)   kind in {'in', 'out', 'open'}
# ('amb', name, body)
# ('abs', var, body)
# ('par', left, right)
# ('rep', body)

ZERO = ('zero',)


def msg(eta):
    return ('msg', eta)


def cap(kind, eta, body):
    return ('cap', kind, eta, body)


def amb(eta, body):
    return ('amb', eta, body)


def inp(var, body):
    return ('abs', var, body)


def par(a, b):
    return ('par', a, b)


def rep(a):
    return ('rep', a)


def par_list(items):
    out = ZERO
    for it in items:
        out = it if out == ZERO else par(out, it)
    return out


# ---------------- Substitution (capture-avoiding for name->var) ----------------

def fv(t):
    tag = t[0]
    if tag == 'zero':
        return frozenset()
    if tag == 'msg':
        return frozenset([t[1]]) if t[1].startswith('?') else frozenset()
    if tag == 'cap':
        s = fv(t[3])
        return s | frozenset([t[2]]) if t[2].startswith('?') else s
    if tag == 'amb':
        s = fv(t[2])
        return s | frozenset([t[1]]) if t[1].startswith('?') else s
    if tag == 'abs':
        return fv(t[2]) - frozenset([t[1]])
    if tag == 'par':
        return fv(t[1]) | fv(t[2])
    if tag == 'rep':
        return fv(t[1])
    raise ValueError(tag)


def subst_var(t, var, val):
    """Replace free variable var with name val (names have no '?')."""
    tag = t[0]
    if tag == 'zero':
        return ZERO
    if tag == 'msg':
        return msg(val if t[1] == var else t[1])
    if tag == 'cap':
        eta = val if t[2] == var else t[2]
        return cap(t[1], eta, subst_var(t[3], var, val))
    if tag == 'amb':
        eta = val if t[1] == var else t[1]
        return amb(eta, subst_var(t[2], var, val))
    if tag == 'abs':
        if t[1] == var:
            return t
        return inp(t[1], subst_var(t[2], var, val))
    if tag == 'par':
        return par(subst_var(t[1], var, val), subst_var(t[2], var, val))
    if tag == 'rep':
        return rep(subst_var(t[1], var, val))
    raise ValueError(tag)


def alpha_canon(t, env=None, depth=0):
    """Canonicalize bound variables to de Bruijn-style '?b<d>' for equality."""
    if env is None:
        env = {}
    tag = t[0]
    if tag == 'zero':
        return ZERO
    if tag == 'msg':
        return msg(env.get(t[1], t[1]))
    if tag == 'cap':
        return cap(t[1], env.get(t[2], t[2]), alpha_canon(t[3], env, depth))
    if tag == 'amb':
        return amb(env.get(t[1], t[1]), alpha_canon(t[2], env, depth))
    if tag == 'abs':
        new_v = f'?b{depth}'
        new_env = dict(env)
        new_env[t[1]] = new_v
        return inp(new_v, alpha_canon(t[2], new_env, depth + 1))
    if tag == 'par':
        return par(alpha_canon(t[1], env, depth), alpha_canon(t[2], env, depth))
    if tag == 'rep':
        return rep(alpha_canon(t[1], env, depth))
    raise ValueError(tag)


# ---------------- Canonical (Rep, Lin) decomposition for == ----------------

def canon_decomp(t):
    """Return (rep_frozenset, lin_sorted_tuple) of canonical prime terms."""
    tag = t[0]
    if tag == 'zero':
        return (frozenset(), ())
    if tag == 'msg':
        return (frozenset(), (t,))
    if tag == 'cap':
        p = cap(t[1], t[2], canon_term(t[3]))
        return (frozenset(), (p,))
    if tag == 'amb':
        p = amb(t[1], canon_term(t[2]))
        return (frozenset(), (p,))
    if tag == 'abs':
        p = alpha_canon(inp(t[1], canon_term(t[2])))
        return (frozenset(), (p,))
    if tag == 'par':
        r1, l1 = canon_decomp(t[1])
        r2, l2 = canon_decomp(t[2])
        r = r1 | r2
        l = tuple(sorted(x for x in (l1 + l2) if x not in r))
        return (r, l)
    if tag == 'rep':
        r1, l1 = canon_decomp(t[1])
        return (r1 | frozenset(l1), ())
    raise ValueError(tag)


def canon_term(t):
    r, l = canon_decomp(t)
    parts = [rep(x) for x in sorted(r)] + list(l)
    return par_list(parts)


def td(t):
    tag = t[0]
    if tag in ('zero', 'msg'):
        return 0
    if tag in ('cap', 'amb', 'abs'):
        return 1 + td(t[-1])
    if tag == 'par':
        return max(td(t[1]), td(t[2]))
    if tag == 'rep':
        return td(t[1])
    raise ValueError(tag)


# ---------------- (H, T) invariant ----------------

def HT(t):
    tag = t[0]
    if tag in ('zero', 'msg'):
        return (0, 0)
    if tag in ('cap', 'amb'):
        return (1, 0)
    if tag == 'abs':
        h, _ = HT(t[2])
        return (h, 0)
    if tag == 'par':
        h1, t1 = HT(t[1])
        h2, t2 = HT(t[2])
        return (max(h1, h2), max(t1, t2))
    if tag == 'rep':
        h, _ = HT(t[1])
        return (h, h)
    raise ValueError(tag)


def ht_algebra_check():
    """Verify (H, T) is a well-defined quotient algebra on {(0,0),(1,0),(1,1)}."""
    vals = [(0, 0), (1, 0), (1, 1)]
    reps = {
        (0, 0): ZERO,
        (1, 0): cap('in', 'n', ZERO),
        (1, 1): rep(cap('in', 'n', ZERO)),
    }
    for v in vals:
        assert HT(reps[v]) == v
    # Check every constructor maps equal (H,T) pairs to equal (H,T)
    checks = 0
    for a in vals:
        ta = reps[a]
        for op_name, fn in [
            ('in', lambda x: cap('in', 'n', x)),
            ('out', lambda x: cap('out', 'n', x)),
            ('open', lambda x: cap('open', 'n', x)),
            ('amb', lambda x: amb('m', x)),
            ('abs', lambda x: inp('?x', x)),
            ('rep', lambda x: rep(x)),
        ]:
            assert HT(fn(ta))[1] <= HT(fn(ta))[0]
            checks += 1
        for b in vals:
            tb = reps[b]
            assert HT(par(ta, tb))[1] <= HT(par(ta, tb))[0]
            # Verify structural congruence axioms on representatives
            assert HT(par(ta, tb)) == HT(par(tb, ta))
            assert HT(rep(par(ta, tb))) == HT(par(rep(ta), rep(tb)))
            assert HT(par(ta, ZERO)) == HT(ta)
            assert HT(par(rep(ta), ta)) == HT(rep(ta))
            assert HT(rep(rep(ta))) == HT(rep(ta))
            checks += 5
            for c in vals:
                tc = reps[c]
                assert HT(par(par(ta, tb), tc)) == HT(par(ta, par(tb, tc)))
                checks += 1
    assert HT(rep(ZERO)) == HT(ZERO)
    # Check eta law, (1)-(3), and finite distribution laws for k=1..4
    law_checks = 0
    sample_R = [ZERO, msg('a'), cap('in', 'n', ZERO), rep(cap('in', 'n', ZERO)),
                amb('m', ZERO), inp('?y', msg('?y')), inp('?y', cap('out', 'n', ZERO))]
    for r in sample_R:
        # eta law: (x)((x)R | {x}) = (x)R
        assert HT(inp('?x', par(inp('?x', r), msg('?x')))) == HT(inp('?x', r))
        law_checks += 1
        for k in range(1, 5):
            for kind in ('in', 'out', 'open'):
                mr = cap(kind, 'n', r)
                lhs = cap(kind, 'n', par_list([r] + [mr] * k))
                rhs = par_list([mr] * (k + 1))
                assert HT(lhs) == HT(rhs)
                law_checks += 1
            xr = inp('?x', r)
            lhs = inp('?x', par_list([r] + [xr] * k))
            rhs = par_list([xr] * (k + 1))
            assert HT(lhs) == HT(rhs)
            law_checks += 1
    # Axioms (1), (2), (3) explicitly
    assert HT(cap('in', 'n', cap('in', 'n', ZERO))) == HT(par(cap('in', 'n', ZERO), cap('in', 'n', ZERO)))
    assert HT(inp('?x', inp('?y', ZERO))) == HT(par(inp('?x', ZERO), inp('?y', ZERO)))
    assert HT(inp('?x', msg('?x'))) == HT(ZERO)
    # Verify exact quotient table on all 3 values for all constructors
    # (already guaranteed by formula definition; cross-check against alternate terms)
    alts = {
        (0, 0): [ZERO, msg('a'), inp('?x', ZERO), inp('?x', msg('?x')), rep(msg('a'))],
        (1, 0): [cap('in', 'n', ZERO), cap('out', 'n', ZERO), amb('m', ZERO),
                 inp('?x', cap('in', 'n', ZERO)), cap('in', 'n', rep(cap('in', 'n', ZERO)))],
        (1, 1): [rep(cap('in', 'n', ZERO)), rep(amb('m', ZERO)),
                 par(msg('a'), rep(cap('open', 'k', ZERO))),
                 rep(inp('?x', cap('in', 'n', ZERO)))],
    }
    for v, lst in alts.items():
        for t in lst:
            assert HT(t) == v
            assert HT(rep(t)) == HT(rep(reps[v]))
            assert HT(inp('?x', t)) == HT(inp('?x', reps[v]))
            assert HT(amb('m', t)) == HT(amb('m', reps[v]))
            assert HT(cap('in', 'n', t)) == HT(cap('in', 'n', reps[v]))
            for w, lst2 in alts.items():
                assert HT(par(t, lst2[0])) == HT(par(reps[v], reps[w]))
                law_checks += 1
    return checks, law_checks


# ---------------- Operational semantics (MA Table 1) ----------------

def extract_one(rep_set, lin_tup):
    """Yield (prime, rem_rep, rem_lin) for each distinct prime extractable from (R, L)."""
    seen = set()
    for p in rep_set:
        if p not in seen:
            seen.add(p)
            yield (p, rep_set, lin_tup)
    for i, p in enumerate(lin_tup):
        if p not in seen:
            seen.add(p)
            yield (p, rep_set, lin_tup[:i] + lin_tup[i + 1:])


def make_term(rep_set, lin_tup):
    parts = [rep(x) for x in sorted(rep_set)] + list(lin_tup)
    return par_list(parts)


def barbs(t):
    r, l = canon_decomp(t)
    out = set()
    for p in list(r) + list(l):
        if p[0] == 'amb':
            out.add(p[1])
    return frozenset(out)


def step(t):
    """Return sorted tuple of distinct canonical 1-step reducts of closed MA process t."""
    r, l = canon_decomp(t)
    reducts = set()

    # Single-component reductions: Red-Amb, Red-Out
    for p, rr, ll in extract_one(r, l):
        if p[0] == 'amb':
            m, body = p[1], p[2]
            # Red-Amb
            for b2 in step(body):
                reducts.add(canon_term(par(amb(m, b2), make_term(rr, ll))))
            # Red-Out: m[ k[ out m. P1 | P2 ] | Q ] -> k[ P1 | P2 ] | m[ Q ]
            br, bl = canon_decomp(body)
            for q, br2, bl2 in extract_one(br, bl):
                if q[0] == 'amb':
                    k, kbody = q[1], q[2]
                    kr, kl = canon_decomp(kbody)
                    for c, kr2, kl2 in extract_one(kr, kl):
                        if c[0] == 'cap' and c[1] == 'out' and c[2] == m:
                            p12 = par(c[3], make_term(kr2, kl2))
                            mq = amb(m, make_term(br2, bl2))
                            reducts.add(canon_term(par_list([amb(k, p12), mq, make_term(rr, ll)])))

    # Two-component reductions: Red-Open, Red-In, Red-Com
    for p1, r1, l1 in extract_one(r, l):
        for p2, r2, l2 in extract_one(r1, l1):
            rest = make_term(r2, l2)
            # Red-Open: open m. P1 | m[ Q ] -> P1 | Q
            if p1[0] == 'cap' and p1[1] == 'open' and p2[0] == 'amb' and p2[1] == p1[2]:
                reducts.add(canon_term(par_list([p1[3], p2[2], rest])))
            # Red-In: k[ in m. P1 | P2 ] | m[ Q ] -> m[ k[ P1 | P2 ] | Q ]
            if p1[0] == 'amb' and p2[0] == 'amb':
                k, kbody = p1[1], p1[2]
                m, mbody = p2[1], p2[2]
                kr, kl = canon_decomp(kbody)
                for c, kr2, kl2 in extract_one(kr, kl):
                    if c[0] == 'cap' and c[1] == 'in' and c[2] == m:
                        moved = amb(k, par(c[3], make_term(kr2, kl2)))
                        reducts.add(canon_term(par(amb(m, par(moved, mbody)), rest)))
            # Red-Com: {a} | (x) P -> P{a/x}
            if p1[0] == 'msg' and p2[0] == 'abs':
                a = p1[1]
                x, body = p2[1], p2[2]
                reducts.add(canon_term(par(subst_var(body, x, a), rest)))

    return tuple(sorted(reducts))


def reachable(t, limit=400):
    t0 = canon_term(t)
    graph = {}
    q = deque([t0])
    seen = {t0}
    while q:
        u = q.popleft()
        assert len(seen) <= limit, f'state space exceeded {limit}'
        nxt = step(u)
        graph[u] = nxt
        for v in nxt:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return t0, graph


def strong_bisimilar(a, b, limit=400):
    """Exact greatest-fixpoint strong barbed bisimulation on finite state spaces."""
    a0, ga = reachable(a, limit)
    b0, gb = reachable(b, limit)
    sa = list(ga.keys())
    sb = list(gb.keys())
    ba = {u: barbs(u) for u in sa}
    bb = {v: barbs(v) for v in sb}
    rel = {(u, v) for u in sa for v in sb if ba[u] == bb[v]}
    changed = True
    while changed:
        changed = False
        new_rel = set()
        for u, v in rel:
            ok = True
            for u2 in ga[u]:
                if not any((u2, v2) in rel for v2 in gb[v]):
                    ok = False
                    break
            if ok:
                for v2 in gb[v]:
                    if not any((u2, v2) in rel for u2 in ga[u]):
                        ok = False
                        break
            if ok:
                new_rel.add((u, v))
            else:
                changed = True
        rel = new_rel
    return (a0, b0) in rel, len(sa), len(sb), len(rel)


def check_struct_axioms():
    a = amb('m', ZERO)
    b = cap('in', 'n', ZERO)
    c = msg('a')
    pairs = [
        (par(a, ZERO), a),
        (par(a, b), par(b, a)),
        (par(par(a, b), c), par(a, par(b, c))),
        (rep(a), par(rep(a), a)),
        (rep(ZERO), ZERO),
        (rep(par(a, b)), par(rep(a), rep(b))),
        (rep(rep(a)), rep(a)),
    ]
    for x, y in pairs:
        assert canon_decomp(x) == canon_decomp(y)
        assert td(x) == td(y)
        assert HT(x) == HT(y)
    # Alpha equivalence
    assert canon_decomp(inp('?x', msg('?x'))) == canon_decomp(inp('?y', msg('?y')))
    assert canon_decomp(inp('?x', msg('?x'))) != canon_decomp(inp('?x', msg('a')))
    return len(pairs)


def main():
    ax_count = check_struct_axioms()
    ht_checks, law_checks = ht_algebra_check()

    # Counterexample pair
    P = cap('in', 'n', rep(cap('in', 'n', ZERO)))
    Q = rep(cap('in', 'n', ZERO))

    # 1. Exact separation by (H, T)
    hp, tp = HT(P)
    hq, tq = HT(Q)
    assert (hp, tp) == (1, 0)
    assert (hq, tq) == (1, 1)
    assert (hp, tp) != (hq, tq)

    # 2. P |= 1comp (single), Q |= not 1comp (splits into two non-zero parts)
    rp, lp = canon_decomp(P)
    assert rp == frozenset() and len(lp) == 1
    assert canon_decomp(P) != (frozenset(), ())
    q1 = cap('in', 'n', ZERO)
    q2 = Q
    assert canon_decomp(Q) == canon_decomp(par(q1, q2))
    assert canon_decomp(q1) != (frozenset(), ())
    assert canon_decomp(q2) != (frozenset(), ())

    # 3. Also check out n. !out n. 0 vs !out n. 0 and open n. !open n. 0 vs !open n. 0
    for kind in ('in', 'out', 'open'):
        pk = cap(kind, 'n', rep(cap(kind, 'n', ZERO)))
        qk = rep(cap(kind, 'n', ZERO))
        assert HT(pk) == (1, 0) and HT(qk) == (1, 1)

    # 4. Exact strong barbed bisimulation across closing test contexts
    contexts = [
        lambda h: h,
        lambda h: par(amb('m', h), amb('n', ZERO)),
        lambda h: par(amb('m', par(h, amb('k', ZERO))), amb('n', cap('open', 'm', amb('w', ZERO)))),
        lambda h: par(amb('m', par(h, cap('out', 'n', ZERO))), amb('n', cap('open', 'n', ZERO))),
        lambda h: par(amb('m', par(h, h)), amb('n', amb('n', ZERO))),
        lambda h: par(amb('m', rep(h)), amb('n', ZERO)),
        lambda h: par(amb('m', par(cap('open', 'a', h), amb('a', ZERO))), amb('n', ZERO)),
        lambda h: par(amb('n', amb('m', par(h, cap('out', 'n', ZERO)))), amb('n', ZERO)),
        lambda h: par(msg('n'), inp('?x', amb('m', par(h, amb('?x', ZERO))))),
        lambda h: par(amb('m', par(inp('?x', cap('in', '?x', h)), msg('n'))), amb('n', ZERO)),
        lambda h: par(amb('m', par(h, cap('in', 'n', amb('z', ZERO)))), amb('n', cap('open', 'm', ZERO))),
    ]
    total_states_p = 0
    total_states_q = 0
    total_pairs = 0
    for idx, ctx in enumerate(contexts):
        ok, sp, sq, rp_sz = strong_bisimilar(ctx(P), ctx(Q))
        assert ok, f'bisimulation failed on context {idx}'
        total_states_p += sp
        total_states_q += sq
        total_pairs += rp_sz

    # Sanity check: verify our bisimulation checker distinguishes non-congruent pairs
    ok_bad, _, _, _ = strong_bisimilar(
        par(amb('m', Q), amb('n', ZERO)),
        par(amb('m', ZERO), amb('n', ZERO)),
    )
    assert not ok_bad
    # Also confirm in n. 0 != !in n. 0 under a two-step entry context
    ok_bad2, _, _, _ = strong_bisimilar(
        par(amb('m', cap('in', 'n', ZERO)), amb('n', amb('n', ZERO))),
        par(amb('m', Q), amb('n', amb('n', ZERO))),
    )
    assert not ok_bad2

    print(
        f'OK: struct_axioms={ax_count} ht_checks={ht_checks} law_checks={law_checks} '
        f'HT(P)={(hp, tp)} HT(Q)={(hq, tq)} contexts={len(contexts)} '
        f'states_P={total_states_p} states_Q={total_states_q} bisim_pairs={total_pairs}'
    )


if __name__ == '__main__':
    main()
