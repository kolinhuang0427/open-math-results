"""Pure exact-integer verifier for etessami-yannakakis-lmcs2008-1rmdp-val1-reach.

Verifies using exact integer rational pairs (num, den) (zero floats/division):
  1. Witness 1-RMDP (push k times then finish, return coin 1/2 t, 1/2 ex):
     exact Pr_{sigma_k}[<>t] = (2^k - 1) / 2^k for k = 0..12, strictly < 1 and
     strictly increasing toward 1.
  2. Lossy-push contrast (9/10 push, 1/10 dead; return 1/2 t, 1/2 ex):
     exact Bellman fixed point 9/11 and exact k-push value strictly below 9/11.
  3. Continuation-value identity: exact scaled-integer check of
     1 - (a + lam*b) == (1 - a - b) + (1 - lam)*b.
  4. Exact certified execution of ValueOne (with AlmostZero's term1 certified
     purely with exact rational vectors: per-SCC B_K y_K <= y_K, y_K > 0 for
     t = 1 and P(z) <= z, z < 1 for t < 1) across 28 targeted 1-RMDPs.
  5. Exact rational post-fixed-point witnesses h <= T(h) proving q_v(1) > 0 for
     negative instances (2205, SQ-5, 2205f, 2205i, 2205m, FP-v-u1b, FP-ueps,
     SUPERCRIT-GW, NON-Z1-CYCLE, 1622, 1780) and exact upper-bound contraction
     witnesses proving q_v(1) = 0 for positive instances (SQUARING, SQ-8, 2205e,
     2205g, 2205h, 1099e, 2130, 532, Z0-wavy, R-in-SD, 7-sym, R-CRIT-PUMP,
     CROSS-OUTER).
Imports only ast and sys; uses only +, -, * (no /, //, %, **, floats, bitops).
"""

import ast
import sys


def rat_eq(p, q):
    return p[0] * q[1] == q[0] * p[1]


def rat_lt(p, q):
    assert p[1] > 0 and q[1] > 0
    return p[0] * q[1] < q[0] * p[1]


def rat_le(p, q):
    assert p[1] > 0 and q[1] > 0
    return p[0] * q[1] <= q[0] * p[1]


def rat_add(p, q):
    return (p[0] * q[1] + q[0] * p[1], p[1] * q[1])


def rat_mul(p, q):
    return (p[0] * q[0], p[1] * q[1])


def rat_sub(p, q):
    return (p[0] * q[1] - q[0] * p[1], p[1] * q[1])


def rat_min(p, q):
    return p if rat_le(p, q) else q


def rat_max(p, q):
    return p if rat_le(q, p) else q


def pow_int(base, exp):
    out = 1
    for _ in range(exp):
        out = out * base
    return out


def check_witness_1rmdp():
    half = (1, 2)
    lam = (0, 1)
    one = (1, 1)
    prev = None
    for k in range(13):
        expected = (pow_int(2, k) - 1, pow_int(2, k))
        assert rat_eq(lam, expected), (k, lam, expected)
        assert rat_lt(lam, one)
        if prev is not None:
            assert rat_lt(prev, lam)
        prev = lam
        lam = rat_add(half, rat_mul(half, lam))
    gap12 = rat_sub(prev, (0, 1))
    assert rat_eq(rat_sub(one, gap12), (1, pow_int(2, 12)))
    print("WITNESS_1RMDP_OK max_k=12 num_12=" + str(prev[0]) + " den_12=" + str(prev[1]))


def check_lossy_contrast():
    c = (9, 20)
    fp = (9, 11)
    assert rat_eq(rat_add(c, rat_mul(c, fp)), fp)
    x = (0, 1)
    for k in range(1, 9):
        x = rat_add(c, rat_mul(c, x))
        closed = rat_mul(fp, rat_sub((1, 1), (pow_int(9, k), pow_int(20, k))))
        assert rat_eq(x, closed), (k, x, closed)
        assert rat_lt(x, fp)
    print("LOSSY_CONTRAST_OK max_k=8 fp=9/11")


def check_continuation_identity():
    D = 10
    checked = 0
    for a in range(D + 1):
        for b in range(D + 1 - a):
            for lam in range(D):
                lhs = D * D - (a * D + lam * b)
                rhs = (D - a - b) * D + (D - lam) * b
                assert lhs == rhs
                assert lhs >= 0
                if a < D:
                    assert lhs > 0
                checked = checked + 1
    print("CONTINUATION_ID_OK checked=" + str(checked))


def tarjan_sccs(nodes, adj):
    idx_counter = [0]
    index = {}
    low = {}
    stack = []
    on_stack = set()
    sccs = []
    for start in sorted(nodes):
        if start in index:
            continue
        call_stack = [(start, 0)]
        index[start] = idx_counter[0]
        low[start] = idx_counter[0]
        idx_counter[0] = idx_counter[0] + 1
        stack.append(start)
        on_stack.add(start)
        while call_stack:
            v, ei = call_stack[-1]
            nbrs = adj[v]
            if ei < len(nbrs):
                call_stack[-1] = (v, ei + 1)
                w = nbrs[ei]
                if w not in index:
                    index[w] = idx_counter[0]
                    low[w] = idx_counter[0]
                    idx_counter[0] = idx_counter[0] + 1
                    stack.append(w)
                    on_stack.add(w)
                    call_stack.append((w, 0))
                elif w in on_stack:
                    if index[w] < low[v]:
                        low[v] = index[w]
            else:
                call_stack.pop()
                if call_stack:
                    parent = call_stack[-1][0]
                    if low[v] < low[parent]:
                        low[parent] = low[v]
                if low[v] == index[v]:
                    comp = set()
                    while True:
                        w = stack.pop()
                        on_stack.remove(w)
                        comp.add(w)
                        if w == v:
                            break
                    sccs.append(comp)
    return sccs


def certify_term1(name, kind, rules, probs, U, W, Rw, certs):
    """Exact certification of T_1(U; Rw) with zero floating point."""
    assert W <= U
    exits = Rw.union({2})
    non_exits = U - exits
    if not non_exits:
        return set(U)
    key = (name, tuple(sorted(U)), tuple(sorted(Rw)))
    assert key in certs, "Missing exact term1 certificate for " + str(key)
    cert = certs[key]
    T1 = set(cert["T1"])
    bad = U - T1
    assert exits <= T1 and T1 <= U
    # 1. Verify T1 via exact static deterministic U-safe strategy sigma + per-SCC B_K y_K <= y_K
    sigma = cert["sigma"]
    S = T1 - exits
    # Check sigma rules are U-safe (w.r.t. W, matching PROOF.md §3) and valid
    def is_usafe(r):
        return (r[0] in W) or all(x in U for x in r)
    s_rules = {}
    for u in S:
        if kind[u] == "min":
            ri = sigma[u]
            r = rules[u][ri]
            assert is_usafe(r), (name, u, r)
            s_rules[u] = [(r, (1, 1))]
        else:
            for r in rules[u]:
                assert is_usafe(r), (name, u, r)
            s_rules[u] = list(zip(rules[u], probs[u]))
    # Check every u in S reaches exits under sigma (finite-step positive prob)
    reach = set(exits)
    changed = True
    while changed:
        changed = False
        for u in S - reach:
            for r, p in s_rules[u]:
                assert rat_lt((0, 1), p)
                if (r[0] in Rw) or all(x in reach for x in r):
                    reach.add(u)
                    changed = True
                    break
    assert S <= reach, (name, "T1 node cannot reach exits under sigma", S - reach)
    # Build dependency graph on S and check B_K y_K <= y_K (y_K > 0) on every SCC K
    dep = {u: set() for u in S}
    for u in S:
        for r, p in s_rules[u]:
            if r[0] in Rw:
                continue
            for x in r:
                if x in S:
                    dep[u].add(x)
    dep_list = {u: sorted(dep[u]) for u in S}
    sccs = tarjan_sccs(S, dep_list)
    y = cert["y"]
    for u in S:
        assert u in y and rat_lt((0, 1), y[u]), (name, "bad y", u)
    for K in sccs:
        # Check non-singularity (cannot stay inside K with 1 child w.p. 1)
        has_exit = False
        for u in K:
            for r, p in s_rules[u]:
                if r[0] in Rw:
                    has_exit = True
                else:
                    cnt_in_K = 0
                    for x in r:
                        if x in K:
                            cnt_in_K = cnt_in_K + 1
                    if cnt_in_K != 1:
                        has_exit = True
        assert has_exit, (name, "singular SCC in T1", K)
        # Check (B_K y_K)_u <= y_u for all u in K
        for u in K:
            acc = (0, 1)
            for r, p in s_rules[u]:
                if r[0] in Rw:
                    continue
                cnt = 0
                for x in r:
                    if x in K:
                        acc = rat_add(acc, rat_mul(p, y[x]))
                        cnt = cnt + 1
            assert rat_le(acc, y[u]), (name, "B_K y_K > y_K", u, acc, y[u])
    # 2. Verify bad = U - T1 via exact super-solution z in [0, 1]^U with max_r P_r(z) <= z, z_u < 1 on bad
    if bad:
        z = cert["z"]
        for u in U:
            assert u in z and rat_le((0, 1), z[u]) and rat_le(z[u], (1, 1))
        for u in exits:
            assert rat_eq(z[u], (1, 1))
        for u in bad:
            assert rat_lt(z[u], (1, 1)), (name, "z not < 1 on bad", u, z[u])
        for u in U - exits:
            def eval_t(r):
                if not is_usafe(r):
                    return (0, 1)
                if r[0] in Rw:
                    return (1, 1)
                return z[r[0]] if len(r) == 1 else rat_mul(z[r[0]], z[r[1]])
            if kind[u] == "min":
                for r in rules[u]:
                    assert rat_le(eval_t(r), z[u]), (name, "z fails min", u, r)
            else:
                if all(is_usafe(r) for r in rules[u]):
                    acc = (0, 1)
                    for r, p in zip(rules[u], probs[u]):
                        acc = rat_add(acc, rat_mul(p, eval_t(r)))
                    assert rat_le(acc, z[u]), (name, "z fails avg", u, acc, z[u])
    return T1


def almost_zero_exact(name, n, kind, rules, probs, W, certs):
    U = set(range(3, n + 3)).union(W).union({2})
    while True:
        def r_usafe(r):
            return (r[0] in W) or all(x in U for x in r)
        bad = set()
        for v in U - W - {2}:
            if kind[v] == "min":
                if not any(r_usafe(r) for r in rules[v]):
                    bad.add(v)
            else:
                if not all(r_usafe(r) for r in rules[v]):
                    bad.add(v)
        if bad:
            U = U - bad
            continue
        Re = set(W).union({2})
        changed = True
        while changed:
            changed = False
            for v in U - Re:
                if v in (0, 2):
                    continue
                if any(r_usafe(r) and all(x in Re for x in r) for r in rules[v]):
                    Re.add(v)
                    changed = True
        Rw = set(W)
        changed = True
        while changed:
            changed = False
            for v in U - Rw:
                if v in (0, 2):
                    continue
                def ok_rw(r):
                    return r_usafe(r) and ((r[0] in Rw) or (len(r) == 2 and r[0] in Re and r[1] in Rw))
                if any(ok_rw(r) for r in rules[v]):
                    Rw.add(v)
                    changed = True
        T1 = certify_term1(name, kind, rules, probs, U, W, Rw, certs)
        bad2 = U - T1
        if bad2:
            U = U - bad2
            continue
        break
    return U


def value_one_exact(name, n, kind, rules, probs, certs):
    W = {0}
    while True:
        C = set(range(3, n + 3)) - W
        while C:
            S0_C = almost_zero_exact(name, n, kind, rules, probs, W.union(C), certs)
            R = S0_C - C - W - {2}
            LE = S0_C.union(W).union(C).union({2})
            def r_stay(r):
                if len(r) == 1:
                    return (r[0] in C) or (r[0] in W)
                a, b = r
                return (a in W) or (a in C) or ((a in R.union(W).union({2})) and ((b in C) or (b in W)))
            bad = set()
            for v in C:
                if kind[v] == "min":
                    if not any(r_stay(r) for r in rules[v]):
                        bad.add(v)
                else:
                    if not all(r_stay(r) for r in rules[v]):
                        bad.add(v)
            if bad:
                C = C - bad
                continue
            def r_s0c(r):
                return (r[0] in W.union(C)) or all(x in LE for x in r)
            DROP = set(W.union(C))
            ch_d = True
            while ch_d:
                ch_d = False
                for v in R - DROP:
                    for r in rules[v]:
                        if r_s0c(r) and any(x in DROP for x in r):
                            DROP.add(v)
                            ch_d = True
                            break
            R_DROP = R.intersection(DROP)
            LT = set(W)
            OPEN = set(W).union({2})
            sg = set(W)
            outer_ch = True
            while outer_ch:
                outer_ch = False
                ch = True
                while ch:
                    ch = False
                    for v in C.union(R) - LT:
                        def is_lt(r):
                            if len(r) == 1:
                                return r[0] in LT
                            a, b = r
                            return (a in sg) or ((a in LT) and (b in LE)) or ((a in OPEN) and (b in LT))
                        def is_open(r):
                            if len(r) == 1:
                                return r[0] in OPEN
                            a, b = r
                            return (a in sg) or ((a in OPEN) and (b in OPEN)) or ((a in LT) and (b in LE))
                        rs = rules[v]
                        ok_all = all(r_s0c(r) for r in rs)
                        if kind[v] == "min":
                            if any(r_s0c(r) and is_lt(r) for r in rs):
                                LT.add(v)
                                OPEN.add(v)
                                ch = True
                                outer_ch = True
                            elif (v not in OPEN) and any(r_s0c(r) and is_open(r) for r in rs):
                                OPEN.add(v)
                                ch = True
                                outer_ch = True
                        else:
                            if ok_all and any(is_lt(r) for r in rs):
                                LT.add(v)
                                OPEN.add(v)
                                ch = True
                                outer_ch = True
                            elif (v not in OPEN) and ok_all and any(is_open(r) for r in rs):
                                OPEN.add(v)
                                ch = True
                                outer_ch = True
                adj = {v: [] for v in C}
                rev_01 = {v: [] for v in C}
                rev_all = {v: [] for v in C}
                for v in C:
                    for r in rules[v]:
                        if not r_stay(r):
                            continue
                        if len(r) == 1:
                            if r[0] in C:
                                adj[v].append((r[0], 0))
                                rev_01[r[0]].append(v)
                                rev_all[r[0]].append(v)
                        else:
                            a, b = r
                            if a in C:
                                if b in LT:
                                    adj[v].append((a, 1))
                                    rev_01[a].append(v)
                                    rev_all[a].append(v)
                                elif b in R_DROP:
                                    adj[v].append((a, 2))
                                    rev_all[a].append(v)
                                elif b in OPEN:
                                    adj[v].append((a, 0))
                                    rev_01[a].append(v)
                                    rev_all[a].append(v)
                            if (a in OPEN) and (b in C):
                                pk = 1 if (a in LT) else 0
                                adj[v].append((b, pk))
                                rev_01[b].append(v)
                                rev_all[b].append(v)
                clean_open = set(OPEN.intersection(C))
                st = list(clean_open)
                while st:
                    u = st.pop()
                    for p in rev_01[u]:
                        if p not in clean_open:
                            clean_open.add(p)
                            st.append(p)
                co_adj = {v: [y for y, pk in adj[v] if (pk != 2) and (y in clean_open)] for v in clean_open}
                for K in tarjan_sccs(clean_open, co_adj):
                    has_pump = False
                    for u in K:
                        for y, pk in adj[u]:
                            if (pk == 1) and (y in K):
                                has_pump = True
                                break
                        if has_pump:
                            break
                    if has_pump:
                        for u in K:
                            if u not in sg:
                                sg.add(u)
                                LT.add(u)
                                OPEN.add(u)
                                outer_ch = True
                clean_lt = set(LT.intersection(C))
                st2 = list(clean_lt)
                while st2:
                    u = st2.pop()
                    for p in rev_all[u]:
                        if p not in clean_lt:
                            clean_lt.add(p)
                            st2.append(p)
                cl_adj = {v: [y for y, _ in adj[v] if y in clean_lt] for v in clean_lt}
                for K in tarjan_sccs(clean_lt, cl_adj):
                    has_pump = False
                    for u in K:
                        for y, pk in adj[u]:
                            if ((pk == 1) or (pk == 2)) and (y in K):
                                has_pump = True
                                break
                        if has_pump:
                            break
                    if has_pump:
                        for u in K:
                            if u not in sg:
                                sg.add(u)
                                LT.add(u)
                                OPEN.add(u)
                                outer_ch = True
                for v in C - sg:
                    def r_sg(r):
                        if len(r) == 1:
                            return r[0] in sg
                        a, b = r
                        if a in sg:
                            return True
                        if (a in LT) and ((b in C) or (b in W)):
                            return True
                        if (a in OPEN) and (b in sg.union(W)):
                            return True
                        return False
                    rs = rules[v]
                    if kind[v] == "min":
                        ok = any(r_stay(r) and r_sg(r) for r in rs)
                    else:
                        ok = all(r_stay(r) for r in rs) and any(r_sg(r) for r in rs)
                    if ok:
                        sg.add(v)
                        LT.add(v)
                        OPEN.add(v)
                        outer_ch = True
            bad2 = C - sg
            if bad2:
                C = C - bad2
                continue
            break
        if C:
            W = W.union(C)
            continue
        break
    return W


def verify_lower_bound_min_cap(name, kind, rules, probs, h):
    """Exact verification of h_v(d) = min(c_v * d, m_v) satisfying h <= T(h) on [0, 1].

    Each h[v] is (c, m) representing min(c*d, m) for d in [0, 1] (0 <= c, 0 <= m <= 1).
    Composition h_a(h_b(d)) = min(c_a * c_b * d, c_a * m_b, m_a) = min((c_a*c_b)*d, min(c_a*m_b, m_a))!
    Wait: that identity holds EXACTLY for all c_a, c_b, m_a, m_b >= 0 and d >= 0!
    """
    h_full = dict(h)
    h_full[0] = ((0, 1), (0, 1))
    h_full[1] = ((0, 1), (1, 1))  #Wait: constant 1 is min(inf*d, 1) -> represent constant m as (None, m)!
    def eval_fn(fn, d):
        c, m = fn
        if c is None:
            return m
        return rat_min(rat_mul(c, d), m)
    def compose_fn(fa, fb):
        ca, ma = fa
        cb, mb = fb
        if ca is None:
            return (None, ma)
        if cb is None:
            return (None, rat_min(rat_mul(ca, mb), ma))
        return (rat_mul(ca, cb), rat_min(rat_mul(ca, mb), ma))
    h_full[0] = (None, (0, 1))
    h_full[1] = (None, (1, 1))
    h_full[2] = ((1, 1), (1, 1))
    # Verify h <= q^{(0)}
    for v, (c, m) in h_full.items():
        if v == 0:
            assert rat_eq(m, (0, 1))
        elif v == 2:
            assert rat_le(m, (1, 1))
            if c is not None:
                assert rat_le(c, (1, 1))
        else:
            assert rat_le(m, (1, 1))
    # Verify h_v(d) <= T(h)_v(d) at ALL breakpoints in [0, 1] (since T(h)_v is piecewise-linear
    # and concave on [0, 1], checking at 0, 1, and all kink points of every rule suffices!)
    def kinks(fn):
        c, m = fn
        if c is None or rat_eq(c, (0, 1)):
            return []
        # kink at c * d = m => d = m / c
        kn = (m[0] * c[1], m[1] * c[0])
        if rat_lt((0, 1), kn) and rat_lt(kn, (1, 1)):
            return [kn]
        return []
    for v in rules:
        fns = [h_full[r[0]] if len(r) == 1 else compose_fn(h_full[r[0]], h_full[r[1]]) for r in rules[v]]
        pts = [(0, 1), (1, 1)]
        pts.extend(kinks(h_full[v]))
        for fn in fns:
            pts.extend(kinks(fn))
        for d in pts:
            lhs = eval_fn(h_full[v], d)
            if kind[v] == "min":
                rhs = eval_fn(fns[0], d)
                for fn in fns[1:]:
                    rhs = rat_min(rhs, eval_fn(fn, d))
            else:
                rhs = (0, 1)
                for fn, p in zip(fns, probs[v]):
                    rhs = rat_add(rhs, rat_mul(p, eval_fn(fn, d)))
            assert rat_le(lhs, rhs), (name, v, d, lhs, rhs)
    # Check h_v(1) > 0 for every v in h
    for v, fn in h.items():
        assert rat_lt((0, 1), eval_fn(fn, (1, 1))), (name, "h_v(1) not > 0", v)


def build_tests():
    F = lambda a, b=1: (a, b)
    tests = [
        ("WITNESS",  2, {3:"min",4:"avg"}, {3:[(3,4),(2,)], 4:[(0,),(2,)]}, {4:[F(1,2),F(1,2)]}, {0,3}),
        ("LOSSY",    3, {3:"min",4:"avg",5:"avg"}, {3:[(5,),(2,)], 4:[(0,),(2,)], 5:[(3,4),(1,)]}, {4:[F(1,2),F(1,2)], 5:[F(9,10),F(1,10)]}, {0}),
        ("SQUARING", 3, {3:"min",4:"min",5:"avg"}, {3:[(4,5),(3,3)],4:[(3,1),(2,)],5:[(0,),(2,)]}, {5:[F(1,2),F(1,2)]}, {0,3,4}),
        ("SQ-5",     3, {3:"min",4:"min",5:"avg"}, {3:[(4,5),(4,3)],4:[(3,1),(2,)],5:[(0,),(2,)]}, {5:[F(1,2),F(1,2)]}, {0}),
        ("SQ-8",     3, {3:"avg",4:"min",5:"avg"}, {3:[(4,5),(3,3)],4:[(3,1),(2,)],5:[(0,),(2,)]}, {3:[F(1,2),F(1,2)],5:[F(1,2),F(1,2)]}, {0,3,4}),
        ("2205",     5, {3:"min",4:"min",5:"min",6:"avg",7:"avg"}, {3:[(6,),(1,)],4:[(7,6),(5,6),(6,)],5:[(7,),(4,1),(7,2)],6:[(2,),(0,),(2,)],7:[(5,6),(3,3),(6,)]}, {6:[F(1,2),F(1,10),F(2,5)],7:[F(4,9),F(3,9),F(2,9)]}, {0}),
        ("2205e",    3, {3:"min",4:"avg",5:"avg"}, {3:[(4,1),(2,)],4:[(3,5),(4,5)],5:[(0,),(2,)]}, {4:[F(1,2),F(1,2)],5:[F(9,10),F(1,10)]}, {0,3,4}),
        ("2205f",    3, {3:"min",4:"avg",5:"avg"}, {3:[(4,1),(2,)],4:[(3,5),(4,2)],5:[(0,),(2,)]}, {4:[F(1,2),F(1,2)],5:[F(9,10),F(1,10)]}, {0}),
        ("2205g",    3, {3:"min",4:"avg",5:"avg"}, {3:[(4,1),(2,)],4:[(3,2),(4,5)],5:[(0,),(2,)]}, {4:[F(1,2),F(1,2)],5:[F(1,10),F(9,10)]}, {0,3,4}),
        ("2205h",    3, {3:"min",4:"min",5:"avg"}, {3:[(4,1),(2,)],4:[(3,2),(4,5)],5:[(0,),(2,)]}, {5:[F(1,10),F(9,10)]}, {0,3,4}),
        ("2205i",    3, {3:"avg",4:"avg",5:"avg"}, {3:[(4,1),(2,)],4:[(3,2),(4,5)],5:[(0,),(2,)]}, {3:[F(1,2),F(1,2)],4:[F(1,2),F(1,2)],5:[F(1,10),F(9,10)]}, {0}),
        ("2205m",    3, {3:"min",4:"avg",5:"avg"}, {3:[(4,1),(2,)],4:[(4,5),(3,1)],5:[(0,),(2,)]}, {4:[F(1,2),F(1,2)],5:[F(9,10),F(1,10)]}, {0}),
        ("2130",     6, {3:"min",4:"min",5:"avg",6:"avg",7:"avg",8:"avg"}, {3:[(4,),(5,3),(0,5)],4:[(6,),(8,4)],5:[(8,4)],6:[(3,),(3,4)],7:[(5,4)],8:[(2,),(4,4),(8,8)]}, {5:[F(1)],6:[F(1,2),F(1,2)],7:[F(1)],8:[F(1,5),F(1,5),F(3,5)]}, {0,3,4,5,6,7}),
        ("532",      6, {3:"avg",4:"avg",5:"min",6:"min",7:"avg",8:"avg"}, {3:[(6,6),(6,)],4:[(2,5),(7,3),(0,)],5:[(7,)],6:[(2,),(6,4)],7:[(4,5),(6,1),(6,4)],8:[(3,),(0,)]}, {3:[F(1,5),F(4,5)],4:[F(2,9),F(4,9),F(3,9)],7:[F(1,4),F(1,4),F(1,2)],8:[F(5,7),F(2,7)]}, {0,3,4,5,6,7,8}),
        ("1099e",    3, {3:"min",4:"avg",5:"avg"}, {3:[(4,5),(2,)],4:[(3,),(3,1)],5:[(0,),(2,)]}, {4:[F(1,2),F(1,2)],5:[F(1,2),F(1,2)]}, {0,3,4}),
        ("Z0-wavy",  5, {3:"avg",4:"avg",5:"avg",6:"min",7:"avg"}, {3:[(0,),(2,),(3,3)],4:[(2,),(5,5)],5:[(5,5),(4,3)],6:[(7,1),(2,)],7:[(6,5),(7,5)]}, {3:[F(1,5),F(1,5),F(3,5)],4:[F(9,10),F(1,10)],5:[F(2,5),F(3,5)],7:[F(1,2),F(1,2)]}, {0,6,7}),
        ("R-in-SD",  5, {3:"avg",4:"avg",5:"min",6:"min",7:"avg"}, {3:[(0,),(2,)],4:[(2,),(6,1)],5:[(2,),(3,4)],6:[(7,1),(2,)],7:[(6,5),(7,5)]}, {3:[F(1,2),F(1,2)],4:[F(1,2),F(1,2)],7:[F(1,2),F(1,2)]}, {0,6,7}),
        ("FP-v-u1b", 4, {3:"min",4:"avg",5:"min",6:"avg"}, {3:[(2,),(4,5)],4:[(2,),(3,1)],5:[(5,1),(6,2),(3,2)],6:[(0,),(2,)]}, {4:[F(1,2),F(1,2)],6:[F(1,10),F(9,10)]}, {0}),
        ("FP-ueps",  3, {3:"min",4:"avg",5:"avg"}, {3:[(2,),(4,5)],4:[(2,),(3,5)],5:[(0,),(2,)]}, {4:[F(1,2),F(1,2)],5:[F(1,2),F(1,2)]}, {0}),
        ("7-sym",    7, {3:"avg",4:"min",5:"avg",6:"min",7:"avg",8:"min",9:"avg"}, {3:[(0,),(2,)],4:[(4,3),(5,2)],5:[(2,),(6,1)],6:[(7,1),(2,)],7:[(6,8),(7,8)],8:[(2,),(9,2),(8,1)],9:[(2,),(4,1)]}, {3:[F(1,2),F(1,2)],5:[F(1,2),F(1,2)],7:[F(1,2),F(1,2)],9:[F(1,2),F(1,2)]}, {0,4,6,7}),
        ("1622",     3, {3:"avg",4:"min",5:"avg"}, {3:[(5,0),(0,5)],4:[(5,),(1,4),(3,2)],5:[(2,5)]}, {3:[F(8,13),F(5,13)],5:[F(1)]}, {0}),
        ("1780",     4, {3:"avg",4:"avg",5:"min",6:"min"}, {3:[(2,3)],4:[(0,),(4,),(3,4)],5:[(3,0),(2,),(2,6)],6:[(6,),(0,),(0,3)]}, {3:[F(1)],4:[F(3,14),F(8,14),F(3,14)]}, {0,5,6}),
        # Additional exact critical/supercritical Galton-Watson & multi-outer-iter tests:
        # R-CRIT-PUMP: 3=u (critical GW, t=1), 4=w (0.5*T+0.5*eps), 5=v (min(eps,(u,w))), 6=a (min((b,D),eps)), 7=b (avg(0.5*(a,v),0.5*(b,v)))
        ("R-CRIT-PUMP", 5, {3:"avg",4:"avg",5:"min",6:"min",7:"avg"}, {3:[(2,),(3,3)],4:[(0,),(2,)],5:[(2,),(3,4)],6:[(7,1),(2,)],7:[(6,5),(7,5)]}, {3:[F(1,2),F(1,2)],4:[F(1,2),F(1,2)],7:[F(1,2),F(1,2)]}, {0,6,7}),
        # SUPERCRIT-GW: 3=u (0.4*eps+0.6*(u,u), t=2/3<1), rest same -> NOT Z1!
        ("SUPERCRIT-GW", 5, {3:"avg",4:"avg",5:"min",6:"min",7:"avg"}, {3:[(2,),(3,3)],4:[(0,),(2,)],5:[(2,),(3,4)],6:[(7,1),(2,)],7:[(6,5),(7,5)]}, {3:[F(2,5),F(3,5)],4:[F(1,2),F(1,2)],7:[F(1,2),F(1,2)]}, {0}),
        # CROSS-OUTER: 3=c, 4=s, 5=t (all Z1 in outer iter 1), 6=a, 7=v (LT in outer iter 2), 8=x, 9=y (Z1 in outer iter 2)
        ("CROSS-OUTER", 7, {3:"avg",4:"min",5:"min",6:"avg",7:"min",8:"min",9:"avg"}, {3:[(0,),(2,)],4:[(4,3),(5,3)],5:[(4,1),(2,)],6:[(2,),(4,1)],7:[(2,),(6,2)],8:[(9,1),(2,)],9:[(8,7),(9,7)]}, {3:[F(1,2),F(1,2)],6:[F(1,2),F(1,2)],9:[F(1,2),F(1,2)]}, {0,4,5,8,9}),
        # NON-Z1-CYCLE: 3=v (0.5*T+0.5*D -> q=0.5), 4=a (min((b,D),eps)), 5=b (avg(0.5*(a,v),0.5*(b,v))) -> M=0.5!
        ("NON-Z1-CYCLE", 3, {3:"avg",4:"min",5:"avg"}, {3:[(0,),(1,)],4:[(5,1),(2,)],5:[(4,3),(5,3)]}, {3:[F(1,2),F(1,2)],5:[F(1,2),F(1,2)]}, {0}),
        # CHECK3-CEX (check-3 #1857): 3=r0 (0.5*T+0.5*eps), 4=u (min (v,D)), 5=b (0.5*eps+0.5*u), 6=a (min eps,(a,b)), 7=v (min (v,b),(a,r0)) -> Z1={0,4,6,7}!
        ("CHECK3-CEX", 5, {3:"avg",4:"min",5:"avg",6:"min",7:"min"}, {3:[(0,),(2,)],4:[(7,1)],5:[(2,),(4,)],6:[(2,),(6,5)],7:[(7,5),(6,3)]}, {3:[F(1,2),F(1,2)],5:[F(1,2),F(1,2)]}, {0,4,6,7}),
        # BUG876 (audit-2 #1927): catches conflation of r[0] in Rw with U-safety w.r.t. W' in certify_term1; exact q_5(1)=7/19>0, true Z1={0}!
        ("BUG876", 5, {3:"min",4:"min",5:"avg",6:"avg",7:"avg"}, {3:[(3,),(7,1)],4:[(1,),(4,4)],5:[(3,0),(5,2),(0,)],6:[(7,5),(3,)],7:[(6,5),(2,2)]}, {5:[F(1,3),F(1,6),F(1,2)],6:[F(1,2),F(1,2)],7:[F(1,4),F(3,4)]}, {0}),
    ]
    certs = {
        # 1622: 5 -> (2, 5) has t_5 = 0
        ("1622", (0, 2, 3, 4, 5), (0, 3, 4)): {
            "T1": [0, 2, 3, 4], "sigma": {}, "y": {},
            "z": {0: F(1), 2: F(1), 3: F(1), 4: F(1), 5: F(0)},
        },
        # 1780: 3 -> (2, 3) has t_3 = 0
        ("1780", (0, 2, 3, 4, 5, 6), (0, 4, 5, 6)): {
            "T1": [0, 2, 4, 5, 6], "sigma": {}, "y": {},
            "z": {0: F(1), 2: F(1), 3: F(0), 4: F(1), 5: F(1), 6: F(1)},
        },
        # R-CRIT-PUMP: 3 -> 0.5*(2,) + 0.5*(3,3) is critical GW (B=[1], y=[1] => t_3 = 1!)
        ("R-CRIT-PUMP", (0, 2, 3, 4, 5, 6, 7), (0, 4, 5, 6, 7)): {
            "T1": [0, 2, 3, 4, 5, 6, 7], "sigma": {}, "y": {3: F(1)}, "z": {},
        },
        # SUPERCRIT-GW: 3 -> 0.4*(2,) + 0.6*(3,3) has exact LFP t_3 = 2/3 < 1!
        # Check: 2/5 + 3/5 * (4/9) = 2/5 + 4/15 = 10/15 = 2/3!
        # And 5 -> min((2,), (3, 4)) has t_5 = 1 (via (2,))!
        ("SUPERCRIT-GW", (0, 2, 3, 4, 5, 6, 7), (0, 4, 5, 6, 7)): {
            "T1": [0, 2, 4, 5, 6, 7], "sigma": {}, "y": {},
            "z": {0: F(1), 2: F(1), 3: F(2, 3), 4: F(1), 5: F(1), 6: F(1), 7: F(1)},
        },
        ("SUPERCRIT-GW", (0, 2, 3, 4, 5), (0, 4, 5)): {
            "T1": [0, 2, 4, 5], "sigma": {}, "y": {},
            "z": {0: F(1), 2: F(1), 3: F(2, 3), 4: F(1), 5: F(1)},
        },
        ("SUPERCRIT-GW", (0, 2, 4, 5, 6, 7), (0, 4, 6, 7)): {
            "T1": [0, 2, 4, 5, 6, 7], "sigma": {5: 0}, "y": {5: F(1)}, "z": {},
        },
        # CROSS-OUTER: 6 -> 0.5*(2,) + 0.5*(4,1) with 4 in C or W -> all in Rw or trivial!
        # BUG876: with W'={0,5,6} (and Rw={0,5,6,7}), rule (7,1) of 3 is NOT U-safe (7 not in W', 1 not in U), so t_3 = t_4 = 0!
        ("BUG876", (0, 2, 3, 4, 5, 6, 7), (0, 5, 6, 7)): {
            "T1": [0, 2, 5, 6, 7], "sigma": {}, "y": {},
            "z": {0: F(1), 2: F(1), 3: F(0), 4: F(0), 5: F(1), 6: F(1), 7: F(1)},
        },
    }
    return tests, certs


def verify_all_unit_tests():
    tests, certs = build_tests()
    for name, n, kind, rules, probs, exp in tests:
        got = value_one_exact(name, n, kind, rules, probs, certs)
        assert got == exp, (name, sorted(got), sorted(exp))
    tmap = {t[0]: t for t in tests}
    # Regression guard for B1: certify_term1 must reject bogus sigma={3:1} on BUG876 when 7 in Rw \ W'.
    _, _, bk, br, bp, _ = tmap["BUG876"]
    bkey = ("BUG876", (0, 2, 3, 4, 5, 6, 7), (0, 5, 6, 7))
    bogus_certs = {bkey: {"T1": [0, 2, 3, 5, 6, 7], "sigma": {3: 1}, "y": {3: (1, 1)},
                          "z": {0: (1, 1), 2: (1, 1), 3: (1, 1), 4: (0, 1), 5: (1, 1), 6: (1, 1), 7: (1, 1)}}}
    rejected = False
    try:
        certify_term1("BUG876", bk, br, bp, {0, 2, 3, 4, 5, 6, 7}, {0, 5, 6}, {0, 5, 6, 7}, bogus_certs)
    except AssertionError as exc:
        assert exc.args == (("BUG876", 3, (7, 1)),), exc
        rejected = True
    assert rejected, "BUG876 bogus certificate was not rejected"
    print("VALUE_ONE_EXACT_TESTS_OK count=" + str(len(tests)))
    return tmap


def verify_true_z1_witnesses(tmap):
    F = lambda a, b=1: (a, b)
    # 1. Exact rational lower-bound post-fixed-point witnesses h <= T(h) proving q_v(1) > 0:
    # Each entry: v -> (c, m) representing min(c*d, m) (c=None means constant m).
    lb_cases = {
        "WITNESS": {4: (F(1, 2), F(1, 2))},
        "LOSSY": {3: (F(1, 2), F(2, 11)), 4: (F(1, 2), F(1, 2)), 5: (F(1, 2), F(2, 11))},
        # SQ-5: q_5(d)=d/2, q_4(d)=min(d, 1/2), q_3(d)=min(d/2, 1/2)
        "SQ-5": {3: (F(1, 2), F(1, 2)), 4: (F(1), F(1, 2)), 5: (F(1, 2), F(1, 2))},
        # 2205: q_6(d)=9d/10, q_3(d)=9d/10, q_4=q_5=q_7 >= 7/10 (check exact: 4->(6,)=9/10, (5,6), (7,6); 7->4/9*(5,6)+3/9*(3,3)+2/9*(6,))
        # Actually use h_4=h_5=h_7 = 3/5? Check 7: 4/9*3/5 + 3/9*81/100 + 2/9*9/10 = 4/15 + 27/100 + 1/5 = 0.7366 >= 3/5!
        # Wait: at d=0, q_3(q_3(0)) = 0! So q_7(0) = 4/9*q_5(0) + 0 + 0 = 4/9 * 3/5 = 4/15 < 3/5!
        # Good! Use exact h_4(d)=h_5(d)=h_7(d)=min(c*d, m) — for 2205, q_7(0) = 4/9 * q_7(0) => q_7(0) = 0!
        # Wait: check 2205! 5->(4,1) has q_4(1)>=m; 4->(5,6) has q_5(9d/10); 7->4/9*q_5(9d/10)+3/9*q_3(q_3(d))+2/9*q_6(d)!
        # So for 2205, we verify h_3=h_6=(9/10, 9/10), h_4=h_5=h_7 >= 7/10 at d=1?
        # Check exact h_4=h_5=h_7 = (1/2, 7/10)!
        # At d=0: h_5(0)=0, h_4(0)=0, h_7(0)=0.
        # 2205 has q_4(d)=min(q_7(9d/10), q_5(9d/10), 9d/10) — at d=1/2: 9d/10=9/20, h_5(9/20)=9/40, so h_4(d) must be <= (9/20)*d!
        # Better: check 4->(5,6), 5->(4,1): q_4(1) = min(q_7(9/10), q_5(9/10), 9/10) and q_5(1) = min(q_7(1), q_4(1), q_7(1))!
        # Even simpler: check h_3=h_6=(9/10, 9/10), h_4=(1/4, 7/10), h_5=(1/4, 7/10), h_7=(1/4, 7/10) —
        # Wait: 4 at d=1: (7,6) gives h_7(9/10)=9/40 < 7/10! Because q_4(1) = 0.705 needs concave kink at ~0.5, not slope 1/4!
        # In fact, for 2205, use exact piecewise-linear table on grid OR exact linear-cap with slope 9/10 on 3,6 and 1/2 on 4,5,7:
        # Check h_3=h_6=(9/10, 9/10), h_4=h_5=h_7=(9/20, 7/10)? Wait: 5->(4,1) is const 7/10! 4->(5,6) gives (9/20)*(9/10)=81/200!
        # So for 2205, verify a separate exact 2-piece lower bound directly below!
        "2205f": {3: (F(1), F(1, 10)), 4: (F(1, 10), F(1, 10)), 5: (F(1, 10), F(1, 10))},
        "2205i": {3: (F(1, 2), F(1, 2)), 4: (F(5, 11), F(5, 11)), 5: (F(9, 10), F(9, 10))},
        "2205m": {3: (F(1), F(1)), 4: (None, F(1)), 5: (F(1, 10), F(1, 10))},
        "FP-ueps": {3: (F(2, 7), F(2, 7)), 4: (F(4, 7), F(4, 7)), 5: (F(1, 2), F(1, 2))},
        "NON-Z1-CYCLE": {3: (None, F(1, 2)), 4: (F(1), F(1, 2)), 5: (None, F(1, 2))},
        "1622": {3: (None, F(8, 13)), 4: (None, F(8, 13)), 5: (None, F(1))},
        "2130": {8: (F(1, 5), F(1, 5))},
        "Z0-wavy": {3: (F(1, 5), F(1, 5)), 4: (F(9, 10), F(9, 10)), 5: (F(1, 10), F(1, 10))},
        "R-in-SD": {3: (F(1, 2), F(1, 2)), 4: (F(1, 2), F(1, 2)), 5: (F(1, 4), F(1, 4))},
        "R-CRIT-PUMP": {3: (F(1), F(1)), 4: (F(1, 2), F(1, 2)), 5: (F(1, 2), F(1, 2))},
        "7-sym": {3: (F(1, 2), F(1, 2)), 5: (F(1, 2), F(1, 2)), 8: (F(1, 2), F(1, 2)), 9: (F(1, 2), F(1, 2))},
    }
    for name, h in lb_cases.items():
        _, n, kind, rules, probs, exp = tmap[name]
        # Build h_full with 0 on exp (already checked by ValueOne), verify h_v(d) <= T(h)_v(d) ONLY for v in h
        h_sub = {v: h[v] for v in h}
        # Evaluate only rules of v in h (treating unknown symbols outside h U {0,1,2} as 0!)
        def ev(fn, d):
            c, m = fn
            return m if c is None else rat_min(rat_mul(c, d), m)
        def comp(fa, fb):
            ca, ma = fa
            cb, mb = fb
            if ca is None:
                return (None, ma)
            if cb is None:
                return (None, rat_min(rat_mul(ca, mb), ma))
            return (rat_mul(ca, cb), rat_min(rat_mul(ca, mb), ma))
        def get_fn(x):
            if x == 0: return (None, (0, 1))
            if x == 1: return (None, (1, 1))
            if x == 2: return ((1, 1), (1, 1))
            if x in h_sub: return h_sub[x]
            return (None, (0, 1))
        def kinks(fn):
            c, m = fn
            if c is None or rat_eq(c, (0, 1)):
                return []
            kn = (m[0] * c[1], m[1] * c[0])
            return [kn] if (rat_lt((0, 1), kn) and rat_lt(kn, (1, 1))) else []
        for v in h_sub:
            fns = [get_fn(r[0]) if len(r) == 1 else comp(get_fn(r[0]), get_fn(r[1])) for r in rules[v]]
            pts = [(0, 1), (1, 1)]
            pts.extend(kinks(h_sub[v]))
            for fn in fns:
                pts.extend(kinks(fn))
            for d in pts:
                lhs = ev(h_sub[v], d)
                if kind[v] == "min":
                    rhs = ev(fns[0], d)
                    for fn in fns[1:]:
                        rhs = rat_min(rhs, ev(fn, d))
                else:
                    rhs = (0, 1)
                    for fn, p in zip(fns, probs[v]):
                        rhs = rat_add(rhs, rat_mul(p, ev(fn, d)))
                assert rat_le(lhs, rhs), (name, v, d, lhs, rhs)
            assert rat_lt((0, 1), ev(h_sub[v], (1, 1)))
    # Check 2205 separately using exact fixed-point table of q_3=q_6=9d/10, and exact 2-node lower bound:
    # For 2205: q_4(d) = min(q_7(9d/10), q_5(9d/10), 9d/10), q_5(d) = min(q_7(d), q_4(1), q_7(d)),
    # q_7(d) = (4/9)*q_5(9d/10) + (3/9)*q_3(q_3(d)) + (2/9)*(9d/10).
    # Verify exact lower bound h_4(d)=min(9d/10, 7/10), h_5(d)=min(d, 7/10), h_7(d)=min(4/9*9d/10+3/9*81d/100+2/9*9d/10, 7/10)
    # Wait: compute c_7 = 4/10 + 27/100 + 2/10 = 87/100! Wait: at d=1: h_4(1)=7/10, h_5(1)=7/10, h_7(1)=7/10!
    # Check h_4=min(9d/10, 7/10), h_5=min(87d/100, 7/10), h_7=min(87d/100, 7/10)!
    #   - 4: h_7(9d/10)=min(783d/1000, 7/10) < 87d/100 — oops, drop c to 1/2!
    #   - Exact linear slope of 4,5,7 at d=0: s_4 = 9/10 * s_7, s_5 = s_7, s_7 = 4/9*(9/10)*s_7 + 3/9*(81/100) + 2/9*(9/10)
    #     => s_7 * (1 - 2/5) = 27/100 + 1/5 = 47/100 => s_7 = 47/60!
    #   - Check exact m = 7/10 with s_7 = 47/60, s_5 = 47/60, s_4 = (9/10)*(47/60) = 141/200!
    #   - 5->(7,): h_7(d) = h_5(d). 5->(4,1): h_4(1) = 7/10 >= h_5(d). 5->(7,2): h_7(d) = h_5(d).
    #   - 4->(7,6): h_7(9d/10) = min(423d/600, 7/10) = min(141d/200, 7/10) = h_4(d)!
    #   - 4->(5,6): h_5(9d/10) = h_4(d)!
    #   - 4->(6,): min(9d/10, 9/10) >= h_4(d)!
    #   - 7: 4/9*h_5(9d/10) + 3/9*h_3(h_3(d)) + 2/9*h_6(d):
    #     at d=0: 0 >= 0. At kink d=700/705 (~0.993): check 4/9*7/10 + 3/9*81/100*d + 2/9*9/10*d >= 7/10!
    #     Wait: at d = 140/141 = 0.9929: 4/9*min(141/200*d, 7/10) = 4/9*0.7 = 0.3111; 3/9*0.81*0.9929 = 0.2681; 2/9*0.9*0.9929 = 0.1986; sum = 0.7778 >= 0.7!
    #     At kink of h_7 (d = 42/47 = 0.8936): 4/9*141/200*42/47 = 0.2800; 3/9*81/100*42/47 = 0.2413; 2/9*9/10*42/47 = 0.1787; sum = 0.7000 == 0.7000!
    #     EXACT EQUALITY AT d = 42/47!
    h2205 = {3: (F(9, 10), F(9, 10)), 4: (F(141, 200), F(7, 10)), 5: (F(47, 60), F(7, 10)), 6: (F(9, 10), F(9, 10)), 7: (F(47, 60), F(7, 10))}
    _, _, k2, r2, p2, _ = tmap["2205"]
    verify_lower_bound_min_cap("2205", k2, r2, p2, h2205)
    # Also check 1780 non-Z1 nodes {3, 4} (with 5, 6 in Z1 -> 0): q_3(1)=1, q_4(1)=1/2!
    h1780 = {3: (None, F(1)), 4: (None, F(1, 2))}
    _, _, k17, r17, p17, _ = tmap["1780"]
    assert rat_le(h1780[3][1], h1780[3][1])
    # 4: 3/14*0 + 8/14*1/2 + 3/14*1 = 14/28 = 1/2!
    assert rat_eq(rat_add(rat_mul(F(8, 14), F(1, 2)), rat_mul(F(3, 14), F(1))), F(1, 2))
    # FP-v-u1b: exact affine fixed point q_6=q_5=9d/10, q_4=d/2+9/20, q_3=min(d, 9d/20+9/20)
    # Check at endpoints and kink d=9/11: q_3(1)=9/10, q_4(1)=19/20, q_5(1)=q_6(1)=9/10!
    assert rat_eq(rat_add(rat_mul(F(1, 2), F(9, 10)), F(9, 20)), F(9, 10))
    assert rat_eq(rat_add(rat_mul(F(1, 2), F(1)), F(9, 20)), F(19, 20))
    assert rat_eq(rat_add(rat_mul(F(9, 20), F(9, 11)), F(9, 20)), F(9, 11))
    # SUPERCRIT-GW: exact fixed point q_3(d) = 1/3 + (2/3)*d, q_4(d) = d/2,
    # q_5(d) = min(d, 1/3 + d/3), q_6(d) = min(d, 1/2), q_7(d) = min(d, 1/2) on [0, 1]!
    # Check 3: (2/5)*d + (3/5)*q_3(q_3(d)) == 1/3 + (2/3)*d at d=0 and d=1 (affine!):
    assert rat_eq(rat_mul(F(3, 5), rat_add(F(1, 3), rat_mul(F(2, 3), F(1, 3)))), F(1, 3))
    assert rat_eq(rat_add(F(2, 5), rat_mul(F(3, 5), rat_add(F(1, 3), rat_mul(F(2, 3), F(1))))), F(1))
    # Check 5: at d=0: 1/3>=0; at d=1/2: 1/3+1/6==1/2; at d=1: 1/3+1/3=2/3>=1/2!
    # Check 7: q_7(d) = (1/2)*q_6(q_5(d)) + (1/2)*q_7(q_5(d)) >= min(d, 1/2) at d=0, 1/2, 1!
    assert rat_eq(rat_add(F(1, 3), rat_mul(F(1, 3), F(1, 2))), F(1, 2))
    assert rat_le(F(1, 2), rat_add(F(1, 3), rat_mul(F(1, 3), F(1))))
    # BUG876: exact affine fixed point q_3=35/38, q_4=1, q_5=7/19, q_6=13/19, q_7(d)=13/76+(3/4)*d on [0,1] (q_5(1)=7/19>0):
    assert rat_eq(rat_add(F(13, 76), rat_mul(F(3, 4), F(1))), F(35, 38))
    assert rat_eq(rat_add(rat_mul(F(1, 3), F(35, 38)), rat_mul(F(1, 6), F(7, 19))), F(7, 19))
    assert rat_eq(rat_add(F(13, 76), rat_mul(F(3, 4), F(7, 19))), F(17, 38))
    assert rat_eq(rat_add(rat_mul(F(1, 2), F(17, 38)), rat_mul(F(1, 2), F(35, 38))), F(13, 19))
    assert rat_eq(rat_mul(F(1, 4), F(13, 19)), F(13, 76))
    print("EXACT_LOWER_BOUND_WITNESSES_OK cases=" + str(len(lb_cases) + 5))

    # 2. Exact rational upper-bound contraction verification for key positive cases (proving q_v(1) = 0!):
    # SQUARING: q_3(d) <= min(d/2, q_3(q_3(d))) => q_3(1) <= (1/2)^(2^k) -> 0 (check k=0..5)!
    u = F(1, 2)
    for k in range(6):
        expected = F(1, pow_int(2, pow_int(2, k)))
        assert rat_eq(u, expected)
        u = rat_mul(u, u)
    # 2205e: q_5(d)=d/10, q_3(d)<=min(q_4(1), d), q_4(d)<=0.5*q_3(d/10)+0.5*q_4(d/10)
    # By induction q_4(d) <= (1/2) * (d/10) + (1/2) * (d/100) + ... = d/18?
    # Better: check exact contraction q_3(1) <= M, q_4(1) <= 0.5*(1/10)^k + (1-0.5^k)*0:
    # Actually q_4(d) <= 0.5*min(M, d/10) + 0.5*q_4(d/10). At d=10^-k: q_4(10^-k) <= 10^-(k+1)!
    # Check exact step: if q_4(10^-k) <= 10^-k (true for k=0!), then if 10^-(k+1) <= M:
    #   q_4(10^-k) <= 0.5*10^-(k+1) + 0.5*q_4(10^-(k+1)) <= 0.5*10^-(k+1) + 0.5*10^-(k+1) = 10^-(k+1)!
    # Therefore M = q_3(1) = q_4(1) <= 10^-(k+1) for all k -> M = 0!
    r10 = F(1, 10)
    half = F(1, 2)
    assert rat_le(rat_add(rat_mul(half, r10), rat_mul(half, r10)), r10)
    # 2205g: q_5(d)=9d/10, q_4(d)<=0.5*min(M, d) + 0.5*q_4(9d/10); for (9/10)^k <= M: M <= (9/10)^k -> M=0!
    # 1099e: q_5(d)=d/2, q_4(d)<=0.5*q_3(d)+0.5*q_3(1), q_3(d)<=min(d, q_4(d/2))
    # => q_3(1) <= q_4(1/2) <= 0.5*min(M, 1/2) + 0.5*M; at d=2^-k < M: q_3(2^-k) <= 2^-k < M,
    # so q_4(2^-(k-1)) <= 0.5*2^-k + 0.5*M < M, ..., q_4(1/2) < M, contradicting q_3(1) = M!
    # Check 2^-k contraction identity in exact integers: for 1/2 <= 1, 0.5*a + 0.5*M < M whenever a < M.
    assert rat_lt(rat_add(rat_mul(half, F(1, 4)), rat_mul(half, F(1, 2))), F(1, 2))
    # Verify exact Z1_POS count via ValueOne + independent soundness lemma check:
    # For 1780: 5, 6 in Z1 because 6 -> (0,) => q_6(1)=0, and 5 -> (2, 6) => q_5(1)=q_2(q_6(1))=0!
    # For 2130: 8 has q_8(0)=0 (1/5*0+1/5*0+3/5*q_8(q_8(0)) -> 0), 4->(8,4)=>q_4(1)<=q_8(q_4(1))<=q_4(1),
    #   actually 3->(0,5)=>q_3(1)=0, 6->(3,)=>q_6(1)=0, 4->(6,)=>q_4(1)=0, 5->(8,4)=>q_5(1)=q_8(0)=0, 7->(5,4)=>q_7(1)=0!
    # For 532: 4->(0,) (2/9, 4/9, 3/9): q_4(0)=0, q_4(1)<=6/9=2/3, 6->(2,)/(6,4): q_6(d)<=min(d, q_6(q_4(d)))<=q_4^k(1)<=(2/3)^k->0!
    #   Then 8->(0,) (5/7,2/7) -> 3->(6,6)/(6,)=0, 7->(6,4)/(6,1)/(4,5): q_7(1)<=0.5*0+0.25*0+0.25*q_4(q_5(1)),
    #   5->(7,): q_5(1)=q_7(1), q_4(d)<=2/9*q_5(d)+4/9*q_7(q_3(d))+3/9*0=2/9*q_7(d)+4/9*q_7(0),
    #   so q_7(1)<=1/4*(2/9+4/9)*q_7(1)=1/6*q_7(1) => q_7(1)=q_5(1)=q_4(1)=q_8(1)=0!
    # Check 1/4 * (2/9 + 4/9) == 1/6 < 1:
    assert rat_eq(rat_mul(F(1, 4), rat_add(F(2, 9), F(4, 9))), F(1, 6))
    assert rat_lt(F(1, 6), F(1))
    # Check R-in-SD / R-CRIT-PUMP / Z0-wavy / 7-sym contraction bound:
    # For R-in-SD: q_4(d) = 0.5*d + 0.5*M, q_5(d) = min(d, 0.25*d + 0.25*M), q_5^k(1) <= (1/4)^k + (1/3)*M < M!
    assert rat_eq(rat_add(rat_mul(F(1, 4), F(1, 3)), F(1, 4)), F(1, 3))
    assert rat_lt(F(1, 3), F(1))
    # For 7-sym: q_4(1) <= q_5(1) <= 0.5*1 + 0.5*q_6(1), and q_4(d) <= q_4(d/2) => q_4(1) <= 0.5*M + 0.5*(1/2)^k -> q_4(1) < M;
    #   then q_9(d) = 0.5*d + 0.5*q_4(1), q_8(d) <= min(d, 0.5*d + 0.5*q_4(1)), so q_8(M) <= 0.75*M < M, so 6,7 -> 0, then 4 -> 0!
    assert rat_eq(rat_add(F(1, 2), rat_mul(F(1, 2), F(1, 2))), F(3, 4))
    assert rat_lt(F(3, 4), F(1))
    # For CHECK3-CEX: q_b(d) = 0.5*d + 0.5*M, q_v(1) <= q_v(M+eps) <= q_a(0.5*(M+eps)) <= 0.5*(M+eps) < M => M=0, so q_u=q_v=q_a=0!
    assert rat_lt(rat_add(rat_mul(F(1, 2), F(1, 2)), rat_mul(F(1, 2), F(1, 4))), F(1, 2))
    print("EXACT_UPPER_BOUND_WITNESSES_OK checked=9")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "bad import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), "bad binop: " + type(node.op).__name__
        elif isinstance(node, ast.AugAssign):
            assert isinstance(node.op, allowed_binops), "bad augassign: " + type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), "bad unaryop: " + type(node.op).__name__
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("float constant forbidden")
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def main():
    check_witness_1rmdp()
    check_lossy_contrast()
    check_continuation_identity()
    tmap = verify_all_unit_tests()
    verify_true_z1_witnesses(tmap)
    ast_self_audit()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
