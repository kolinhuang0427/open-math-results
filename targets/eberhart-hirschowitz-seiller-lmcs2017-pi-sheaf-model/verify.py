"""Pure-integer finite-state verification for Eberhart-Hirschowitz-Seiller
(LMCS 13(4:9), 2017), Section 7.4 Example 7.41 & Definition 7.42.

Models the exact Figure 1 reduction rules on a finite fragment of rational
coinductive terms in Pi (empty sum 0, guarded sums, parallel composition |,
tau, tick, input, output, nu, and rational recursion rec X. P).

Checks:
  Suite 1 (Theorem 1, full Conf): P_inf ~_f tick.0 yet P_inf !~_bot tick.0
    via [], and tick.0 ~_bot 0 yet tick.0 !~_f 0 via [] (12 closed tests).
  Suite 2 (Theorem 2, tick-free C, arbitrary D): exact equivalence of
    exotic pole(C @ D) == fair pole(C @ phi(D)) and
    fair pole(C @ D) == exotic pole(C @ psi(D)) on 234 (C, D) pairs.
  Suite 3 (Pairwise separation transfer): 78 pairs of tick-free processes.
  Suite 4 (Negative controls): failure of phi/psi equivalence when C contains
    tick, and emptiness of the exotic pole on finite-depth tick-free C with
    finite-depth tests D.
"""
import ast
import signal

signal.alarm(30)


def ast_self_audit():
    with open(__file__, 'r', encoding='utf-8') as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = set()
    open_calls = 0
    banned_calls = {'pow', 'eval', 'exec', 'input', 'compile', 'float', 'complex', '__import__', 'getattr', 'setattr', 'delattr'}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal forbidden: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError(f"forbidden operator: {type(node).__name__}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in banned_calls:
                    raise AssertionError(f"forbidden call: {node.func.id}")
                if node.func.id == 'open':
                    open_calls += 1
                    assert (
                        len(node.args) >= 1
                        and isinstance(node.args[0], ast.Name)
                        and node.args[0].id == '__file__'
                    ), "open() allowed only for __file__ self-audit"
    assert imports == {'ast', 'signal'}, f"unexpected imports: {imports}"
    assert open_calls == 1, f"expected 1 self-audit open(), got {open_calls}"
    return len(src.splitlines()), sum(1 for _ in ast.walk(tree))


ZERO = ('sum', ())
P_INF = ('rec', 'X', ('sum', (('tick', ('var', 'X')),)))
TICK0 = ('sum', (('tick', ZERO),))
TAU0 = ('sum', (('tau', ZERO),))


def gsum(*guards):
    return ('sum', tuple(guards))


def par(p, q):
    return ('par', p, q)


def subst_var(term, x, val):
    tag = term[0]
    if tag == 'var':
        return val if term[1] == x else term
    if tag == 'rec':
        return term if term[1] == x else ('rec', term[1], subst_var(term[2], x, val))
    if tag == 'sum':
        return ('sum', tuple(subst_var_g(g, x, val) for g in term[1]))
    if tag == 'par':
        return ('par', subst_var(term[1], x, val), subst_var(term[2], x, val))
    raise ValueError(f"bad term {term}")


def subst_var_g(g, x, val):
    tag = g[0]
    if tag in ('tau', 'tick'):
        return (tag, subst_var(g[1], x, val))
    if tag == 'nu':
        return ('nu', g[1], subst_var(g[2], x, val))
    if tag in ('in', 'out'):
        return (tag, g[1], g[2], subst_var(g[3], x, val))
    raise ValueError(f"bad guard {g}")


def unfold(term):
    seen = 0
    while term[0] == 'rec':
        term = subst_var(term[2], term[1], term)
        seen += 1
        assert seen < 20, "unguarded recursion"
    return term


def _free_ch(term, rec_seen):
    tag = term[0]
    if tag == 'var':
        return set()
    if tag == 'rec':
        if term in rec_seen:
            return set()
        return _free_ch(term[2], rec_seen | {term})
    if tag == 'sum':
        res = set()
        for g in term[1]:
            if g[0] in ('tau', 'tick'):
                res |= _free_ch(g[1], rec_seen)
            elif g[0] == 'nu':
                res |= _free_ch(g[2], rec_seen) - {g[1]}
            elif g[0] == 'in':
                res |= {g[1]} | (_free_ch(g[3], rec_seen) - {g[2]})
            elif g[0] == 'out':
                res |= {g[1], g[2]} | _free_ch(g[3], rec_seen)
        return res
    if tag == 'par':
        return _free_ch(term[1], rec_seen) | _free_ch(term[2], rec_seen)
    raise ValueError(tag)


def free_ch(term):
    return _free_ch(term, set())


def fresh_name(avoid, base):
    if base not in avoid:
        return base
    i = 0
    while f"{base}_{i}" in avoid:
        i += 1
    return f"{base}_{i}"


def subst_ch(term, old, new):
    if old == new:
        return term
    tag = term[0]
    if tag == 'var':
        return term
    if tag == 'rec':
        return ('rec', term[1], subst_ch(term[2], old, new))
    if tag == 'sum':
        return ('sum', tuple(subst_ch_g(g, old, new) for g in term[1]))
    if tag == 'par':
        return ('par', subst_ch(term[1], old, new), subst_ch(term[2], old, new))
    raise ValueError(tag)


def subst_ch_g(g, old, new):
    tag = g[0]
    if tag in ('tau', 'tick'):
        return (tag, subst_ch(g[1], old, new))
    if tag == 'nu':
        b, body = g[1], g[2]
        if b == old:
            return g
        if b == new:
            nb = fresh_name(_free_ch(body, set()) | {old, new}, b)
            body = subst_ch(body, b, nb)
            b = nb
        return ('nu', b, subst_ch(body, old, new))
    if tag == 'in':
        a, b, body = g[1], g[2], g[3]
        na = new if a == old else a
        if b == old:
            return ('in', na, b, body)
        if b == new:
            nb = fresh_name(_free_ch(body, set()) | {old, new}, b)
            body = subst_ch(body, b, nb)
            b = nb
        return ('in', na, b, subst_ch(body, old, new))
    if tag == 'out':
        a, b, body = g[1], g[2], g[3]
        return ('out', new if a == old else a, new if b == old else b, subst_ch(body, old, new))
    raise ValueError(tag)


def has_tick(term, rec_seen=None):
    if rec_seen is None:
        rec_seen = set()
    tag = term[0]
    if tag == 'var':
        return False
    if tag == 'rec':
        if term in rec_seen:
            return False
        return has_tick(term[2], rec_seen | {term})
    if tag == 'sum':
        for g in term[1]:
            if g[0] == 'tick':
                return True
            if g[0] in ('tau', 'nu') and has_tick(g[1] if g[0] == 'tau' else g[2], rec_seen):
                return True
            if g[0] in ('in', 'out') and has_tick(g[3], rec_seen):
                return True
        return False
    if tag == 'par':
        return has_tick(term[1], rec_seen) or has_tick(term[2], rec_seen)
    raise ValueError(tag)


def is_finite_depth(term):
    tag = term[0]
    if tag in ('var', 'rec'):
        return False
    if tag == 'sum':
        for g in term[1]:
            sub = g[1] if g[0] in ('tau', 'tick') else (g[2] if g[0] == 'nu' else g[3])
            if not is_finite_depth(sub):
                return False
        return True
    if tag == 'par':
        return is_finite_depth(term[1]) and is_finite_depth(term[2])
    raise ValueError(tag)


def phi(term):
    tag = term[0]
    if tag == 'var':
        return term
    if tag == 'rec':
        return ('rec', term[1], phi(term[2]))
    if tag == 'par':
        return ('par', phi(term[1]), phi(term[2]))
    if tag == 'sum':
        gs = []
        for g in term[1]:
            pg = phi_g(g)
            gs.append(pg)
            if g[0] == 'tick':
                gs.append(('tau', pg[1]))
        return ('sum', tuple(gs))
    raise ValueError(tag)


def phi_g(g):
    tag = g[0]
    if tag in ('tau', 'tick'):
        return (tag, phi(g[1]))
    if tag == 'nu':
        return ('nu', g[1], phi(g[2]))
    if tag in ('in', 'out'):
        return (tag, g[1], g[2], phi(g[3]))
    raise ValueError(tag)


def psi(term):
    tag = term[0]
    if tag == 'var':
        return term
    if tag == 'rec':
        return ('rec', term[1], psi(term[2]))
    if tag == 'par':
        return ('par', psi(term[1]), psi(term[2]))
    if tag == 'sum':
        return ('sum', tuple(psi_g(g) for g in term[1]))
    raise ValueError(tag)


def psi_g(g):
    tag = g[0]
    if tag == 'tick':
        return ('tick', P_INF)
    if tag == 'tau':
        return ('tau', psi(g[1]))
    if tag == 'nu':
        return ('nu', g[1], psi(g[2]))
    if tag in ('in', 'out'):
        return (tag, g[1], g[2], psi(g[3]))
    raise ValueError(tag)


def norm_conf(gamma, procs):
    kept = [p for p in procs if p != ZERO]
    return (frozenset(gamma), tuple(sorted(kept, key=repr)))


def step_conf(conf, max_ch=6):
    gamma, procs = conf
    out = set()
    n = len(procs)
    for i in range(n):
        p = unfold(procs[i])
        rest = procs[:i] + procs[i + 1:]
        if p[0] == 'par':
            out.add(('tau', norm_conf(gamma, rest + (p[1], p[2]))))
        elif p[0] == 'sum':
            for g in p[1]:
                if g[0] == 'tau':
                    out.add(('tau', norm_conf(gamma, rest + (g[1],))))
                elif g[0] == 'tick':
                    out.add(('tick', norm_conf(gamma, rest + (g[1],))))
                elif g[0] == 'nu':
                    assert len(gamma) < max_ch, "channel cap exceeded"
                    k = 0
                    while f"n{k}" in gamma:
                        k += 1
                    nf = f"n{k}"
                    body = subst_ch(g[2], g[1], nf)
                    out.add(('tau', norm_conf(gamma | {nf}, rest + (body,))))
                elif g[0] == 'in':
                    a, b, p_cont = g[1], g[2], g[3]
                    assert a in gamma, f"unbound input channel {a}"
                    for j in range(n):
                        if j == i:
                            continue
                        q = unfold(procs[j])
                        if q[0] == 'sum':
                            rest2 = tuple(procs[m] for m in range(n) if m != i and m != j)
                            for g2 in q[1]:
                                if g2[0] == 'out' and g2[1] == a:
                                    c, q_cont = g2[2], g2[3]
                                    assert c in gamma, f"unbound output channel {c}"
                                    out.add(('tau', norm_conf(gamma, rest2 + (subst_ch(p_cont, b, c), q_cont))))
    return out


def explore(start, max_states=500, max_ch=6):
    adj = {start: None}
    q = [start]
    idx = 0
    while idx < len(q):
        cur = q[idx]
        idx += 1
        assert len(adj) <= max_states, f"state cap exceeded ({max_states})"
        edges = step_conf(cur, max_ch=max_ch)
        adj[cur] = edges
        for _, nxt in edges:
            if nxt not in adj:
                adj[nxt] = None
                q.append(nxt)
    return adj


def tau_reach(adj, start):
    seen = {start}
    stack = [start]
    while stack:
        cur = stack.pop()
        for lab, nxt in adj[cur]:
            if lab == 'tau' and nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def can_weak_tick(adj, node):
    for mid in tau_reach(adj, node):
        for lab, _ in adj[mid]:
            if lab == 'tick':
                return True
    return False


def in_pole_fair(adj, start):
    return all(can_weak_tick(adj, u) for u in tau_reach(adj, start))


def in_pole_exotic(adj, start):
    return all(can_weak_tick(adj, u) for u in adj.keys())


def out_c(ch, cont):
    return gsum(('out', ch, ch, cont))


def in_c(ch, cont):
    return gsum(('in', ch, 'x', cont))


def main():
    lines, nodes = ast_self_audit()
    assert lines > 0 and nodes > 0

    # Suite 1: Theorem 1 on full Conf (allowing tick in tested C)
    gamma0 = frozenset()
    tests_empty = [
        (),
        (ZERO,),
        (TAU0,),
        (TICK0,),
        (P_INF,),
        (gsum(('tau', ZERO), ('tick', ZERO)),),
        (gsum(('tick', TAU0)),),
        (gsum(('nu', 'a', par(gsum(('in', 'a', 'b', TICK0)), gsum(('out', 'a', 'a', ZERO))))),),
        (gsum(('nu', 'a', par(gsum(('in', 'a', 'b', P_INF)), gsum(('out', 'a', 'a', ZERO))))),),
        (gsum(('tau', P_INF), ('tick', ZERO)),),
        (gsum(('tau', TICK0), ('tick', ZERO)),),
        (('rec', 'Y', gsum(('tau', ('var', 'Y')), ('tick', ZERO))),),
    ]
    for t in tests_empty:
        assert all(not (free_ch(p) - gamma0) for p in t)

    for d in tests_empty:
        s_inf = norm_conf(gamma0, (P_INF,) + d)
        s_t1 = norm_conf(gamma0, (TICK0,) + d)
        s_z0 = norm_conf(gamma0, (ZERO,) + d)
        a_inf, a_t1, a_z0 = explore(s_inf), explore(s_t1), explore(s_z0)
        assert in_pole_fair(a_inf, s_inf) is True
        assert in_pole_fair(a_t1, s_t1) is True
        assert in_pole_exotic(a_t1, s_t1) == in_pole_exotic(a_z0, s_z0)

    c_inf = norm_conf(gamma0, (P_INF,))
    c_t1 = norm_conf(gamma0, (TICK0,))
    c_z0 = norm_conf(gamma0, (ZERO,))
    assert in_pole_exotic(explore(c_inf), c_inf) is True
    assert in_pole_exotic(explore(c_t1), c_t1) is False
    assert in_pole_fair(explore(c_t1), c_t1) is True
    assert in_pole_fair(explore(c_z0), c_z0) is False
    print(f"SUITE1_PASS tests={len(tests_empty)} thm1_both_separations=True")

    # Suite 2: Theorem 2 on tick-free C, arbitrary D
    gamma_abc = frozenset({'a', 'b', 'c'})
    c_bank = [
        ZERO,
        TAU0,
        in_c('a', ZERO),
        in_c('a', in_c('b', ZERO)),
        in_c('a', gsum(('tau', in_c('b', ZERO)), ('tau', ZERO))),
        gsum(('in', 'a', 'x', ZERO), ('in', 'a', 'x', in_c('b', ZERO))),
        par(in_c('a', ZERO), in_c('b', ZERO)),
        par(in_c('a', ZERO), TAU0),
        ('rec', 'Z', gsum(('tau', ('var', 'Z')), ('in', 'a', 'x', ZERO))),
        ('rec', 'Z', in_c('a', ('var', 'Z'))),
        gsum(('nu', 'y', gsum(('out', 'a', 'y', gsum(('in', 'y', 'z', ZERO))))),),
        ('rec', 'Z', gsum(('tau', ('var', 'Z')))),
        in_c('a', gsum(('in', 'b', 'x', in_c('c', ZERO)),)),
    ]
    d_bank = [
        ZERO,
        TAU0,
        TICK0,
        P_INF,
        out_c('a', TICK0),
        out_c('a', gsum(('tick', out_c('b', TICK0)))),
        out_c('a', gsum(('tick', out_c('b', P_INF)))),
        par(out_c('a', ZERO), gsum(('tick', out_c('b', P_INF)))),
        gsum(('tick', ZERO), ('out', 'b', 'b', ZERO)),
        gsum(('tick', P_INF), ('out', 'b', 'b', ZERO)),
        gsum(('tick', out_c('b', ZERO))),
        par(TICK0, out_c('b', ZERO)),
        out_c('a', gsum(('tick', out_c('b', P_INF)), ('out', 'b', 'b', ZERO))),
        ('rec', 'W', gsum(('tau', ('var', 'W')), ('tick', ZERO))),
        ('rec', 'W', gsum(('out', 'a', 'a', gsum(('tick', ('var', 'W')))))),
        gsum(('in', 'a', 'y', gsum(('tick', gsum(('out', 'y', 'y', P_INF)))))),
        gsum(('nu', 'y', gsum(('out', 'a', 'y', gsum(('tick', gsum(('in', 'y', 'z', P_INF)))))))),
        par(out_c('a', gsum(('tick', out_c('c', ZERO)))), out_c('b', P_INF)),
    ]
    for c in c_bank:
        assert not has_tick(c)
        assert not (free_ch(c) - gamma_abc)
    for d in d_bank:
        assert not (free_ch(d) - gamma_abc)

    fair_tbl = {}
    exotic_tbl = {}
    checked = 0
    for ci, c in enumerate(c_bank):
        for di, d in enumerate(d_bank):
            s_cd = norm_conf(gamma_abc, (c, d))
            s_phi = norm_conf(gamma_abc, (c, phi(d)))
            s_psi = norm_conf(gamma_abc, (c, psi(d)))
            a_cd = explore(s_cd)
            a_phi = explore(s_phi)
            a_psi = explore(s_psi)
            ex_cd = in_pole_exotic(a_cd, s_cd)
            fa_cd = in_pole_fair(a_cd, s_cd)
            fa_phi = in_pole_fair(a_phi, s_phi)
            ex_psi = in_pole_exotic(a_psi, s_psi)
            assert ex_cd == fa_phi, (ci, di, ex_cd, fa_phi)
            assert fa_cd == ex_psi, (ci, di, fa_cd, ex_psi)
            fair_tbl[(ci, di)] = (fa_cd, fa_phi)
            exotic_tbl[(ci, di)] = (ex_cd, ex_psi)
            checked += 1
    print(f"SUITE2_PASS phi_psi_matches={checked} total={len(c_bank) * len(d_bank)}")

    # Suite 3: Pairwise separation transfer across all pairs of tick-free processes
    pairs = 0
    for i in range(len(c_bank)):
        for j in range(i + 1, len(c_bank)):
            sep_f = any(fair_tbl[(i, di)][0] != fair_tbl[(j, di)][0] for di in range(len(d_bank)))
            sep_e = any(exotic_tbl[(i, di)][0] != exotic_tbl[(j, di)][0] for di in range(len(d_bank)))
            if sep_e and not sep_f:
                assert any(fair_tbl[(i, di)][1] != fair_tbl[(j, di)][1] for di in range(len(d_bank)))
            if sep_f and not sep_e:
                assert any(exotic_tbl[(i, di)][1] != exotic_tbl[(j, di)][1] for di in range(len(d_bank)))
            pairs += 1
    print(f"SUITE3_PASS pairs={pairs} transfers=True")

    # Suite 4: Negative controls
    assert has_tick(P_INF) is True
    assert has_tick(TICK0) is True
    # Both phi and psi fail when C contains tick (e.g., C = TICK0, D = 0)
    s_nc_e = norm_conf(gamma0, (TICK0, ZERO))
    s_nc_f = norm_conf(gamma0, (TICK0, phi(ZERO)))
    s_nc_p = norm_conf(gamma0, (TICK0, psi(ZERO)))
    assert in_pole_exotic(explore(s_nc_e), s_nc_e) is False
    assert in_pole_fair(explore(s_nc_f), s_nc_f) is True
    assert in_pole_fair(explore(s_nc_e), s_nc_e) is True
    assert in_pole_exotic(explore(s_nc_p), s_nc_p) is False
    # Finite-depth bank has exotic pole uniformly False
    fin_c = [p for p in c_bank if is_finite_depth(p)]
    fin_d = [p for p in d_bank if is_finite_depth(p)]
    fin_checked = 0
    for c in fin_c:
        for d in fin_d:
            s_fd = norm_conf(gamma_abc, (c, d))
            assert in_pole_exotic(explore(s_fd), s_fd) is False
            fin_checked += 1
    print(f"SUITE4_PASS neg_ctrl_phi_psi_fail_on_tick=True finite_depth_empty={fin_checked}")
    print(f"VERIFY_OK lines={lines} ast_nodes={nodes}")


main()
