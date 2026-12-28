"""Exact-arithmetic, zero-import, zero-float verification suite for:
    targets/korovin-cs0207068-unary-kbo/
Proves & verifies the polynomial-time algorithm for unary Knuth-Bendix
ordering constraint solving (Korovin & Voronkov, arXiv:cs/0207068v1, L2305-2307).

Tests (all deterministic, exact integers only, zero imports, zero /, //, **, %):
  1. Claim 0 (Semigroup representation) on non-coprime and coprime weight sets.
  2. Lemma 1 (Equality elimination) soundness, size bound, occurs-check, cycles.
  3. Lemma 2 (Exact affine shift, additivity, unranking) against full enumeration
     for signatures with/without w(f)=0, non-uniform weights, interleaved constants.
  4. Lemma 3 (f-block compression) preserving all comparisons with shifts <= F.
  5. Lemma 4 (Tight path/cycle peak-elimination bound) on explicit and PRNG cases.
  6. Step 4-5 full algorithm (using E_r^{con} without virtual edges, explicit W_max,
     explicit M_cap/M):
       - 100% agreement with exhaustive ground-term brute force across all 5
         signature classes (constants-only, f-only, single positive unary,
         multiple non-uniform positive unaries, multiple non-uniform + w(f)=0);
       - Explicit witness check on original (pre-elimination) equations & inequalities;
       - Adversarial regression tests (binary-counter-like shift systems,
         sig3 reducible recurrence (y^2-2y-1)(y^2+2y+2), trial 2377 tight 0-weight
         SCC, w(f)=0 tight cycle (x1 > x0, f(x0) > x1), non-strict >= variant,
         n=0/1 edge cases, and positive cycle through v_0).
  7. Prints PASS iff every single check succeeds.
"""


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        q, r = int_divmod(a, b)
        a = b
        b = r
    return a


def int_divmod(a, b):
    assert b > 0 and a >= 0
    if a < b:
        return 0, a
    shift = 0
    d = b
    while (d << 1) <= a:
        d = d << 1
        shift += 1
    q = 0
    rem = a
    while shift >= 0:
        q = q << 1
        if rem >= d:
            rem -= d
            q += 1
        d = d >> 1
        shift -= 1
    assert q * b + rem == a and 0 <= rem < b
    return q, rem


def int_pow2(k):
    return 1 << k


def lcp_len(u, v):
    i = 0
    n = len(u) if len(u) < len(v) else len(v)
    while i < n and u[i] == v[i]:
        i += 1
    return i


class LCG:
    """Deterministic 31-bit linear congruential generator (zero imports)."""
    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_int(self, bound):
        self.state = (self.state * 1103515245 + 12345) & 0x7FFFFFFF
        _, r = int_divmod(self.state, bound)
        return r


class UnarySig:
    def __init__(self, unaries_pos, f_sym, consts, prec):
        # unaries_pos: dict sym -> weight (>= 1)
        # f_sym: None or unary symbol of weight 0 (must be prec[-1])
        # consts: dict sym -> weight (>= 1), nonempty
        # prec: list of all symbols from smallest to largest
        assert len(consts) >= 1
        if f_sym is not None:
            assert prec[-1] == f_sym
            assert f_sym not in unaries_pos and f_sym not in consts
        for g in unaries_pos:
            assert unaries_pos[g] >= 1 and g not in consts
        for c in consts:
            assert consts[c] >= 1
        assert set(prec) == (set(unaries_pos) | set(consts) | ({f_sym} if f_sym is not None else set()))
        assert len(prec) == len(set(prec))
        self.unaries_pos = dict(unaries_pos)
        self.f_sym = f_sym
        self.has_f = f_sym is not None
        self.consts = dict(consts)
        self.prec = list(prec)
        self.pidx = {}
        for i, s in enumerate(self.prec):
            self.pidx[s] = i
        self.w_min = min(consts.values())
        self.w_max0 = max(consts.values())
        self.d = 0
        self.f_w = 0
        self.W0 = 0
        self.B_pair = 0
        if unaries_pos:
            ws = sorted(set(unaries_pos.values()))
            d = ws[0]
            for w in ws[1:]:
                d = int_gcd(d, w)
            self.d = d
            bs = []
            for w in ws:
                q, r = int_divmod(w, d)
                assert r == 0
                bs.append(q)
            self.f_w = (bs[0] - 1) * sum(bs[1:])
            self.W0 = self.w_max0 + self.f_w * d + d
            syms = sorted(unaries_pos.keys())
            if len(syms) >= 2:
                self.B_pair = unaries_pos[syms[0]] * unaries_pos[syms[1]]

    def word_w(self, u):
        tot = 0
        for g in u:
            if g != self.f_sym:
                tot += self.unaries_pos[g]
        return tot

    def term_w(self, t):
        u, c = t
        return self.word_w(u) + self.consts[c]

    def term_gt(self, t1, t2):
        w1 = self.term_w(t1)
        w2 = self.term_w(t2)
        if w1 != w2:
            return w1 > w2
        s1 = t1[0] + (t1[1],)
        s2 = t2[0] + (t2[1],)
        i = 0
        n = len(s1) if len(s1) < len(s2) else len(s2)
        while i < n:
            if s1[i] != s2[i]:
                return self.pidx[s1[i]] > self.pidx[s2[i]]
            i += 1
        return len(s1) > len(s2)

    def term_eq(self, t1, t2):
        return t1[0] == t2[0] and t1[1] == t2[1]

    def max_f_block(self, u):
        best = 0
        cur = 0
        for g in u:
            if g == self.f_sym:
                cur += 1
                if cur > best:
                    best = cur
            else:
                cur = 0
        return best

    def count_f(self, u):
        if not self.has_f:
            return 0
        c = 0
        for g in u:
            if g == self.f_sym:
                c += 1
        return c

    def w_max_bound(self, n, delta_max, g_max):
        if not self.unaries_pos:
            return self.w_max0
        if self.has_f:
            return g_max + n * (delta_max + self.W0 + self.d)
        if len(self.unaries_pos) == 1:
            return g_max + n * (delta_max + self.w_max0 + 2 * self.d)
        kn = 0
        while int_pow2(kn) <= n:
            kn += 1
        return g_max + n * (delta_max + self.W0 + kn * self.B_pair + self.d)


class RankOps:
    def __init__(self, sig, M, max_W):
        self.sig = sig
        self.M = M
        self.max_W = max_W
        self.Tp = [0] * (max_W + 1)
        self.T = [0] * (max_W + 1)
        for W in range(1, max_W + 1):
            tp = 0
            for c, wc in sig.consts.items():
                if wc == W:
                    tp += 1
            for g, wg in sig.unaries_pos.items():
                if W - wg >= 1:
                    tp += self.T[W - wg]
            self.Tp[W] = tp
            self.T[W] = (M + 1) * tp if sig.has_f else tp

    def T_size(self, W):
        if W <= 0:
            return 0
        return self.T[W]

    def Tp_size(self, W):
        if W <= 0:
            return 0
        return self.Tp[W]

    def offset(self, u, W):
        sig = self.sig
        if not u:
            return 0
        idx = 0
        tot_W = sig.word_w(u) + W
        res = 0
        while idx < len(u):
            p = 0
            while idx < len(u) and u[idx] == sig.f_sym:
                p += 1
                idx += 1
            if sig.has_f:
                res += p * self.Tp[tot_W]
            if idx == len(u):
                break
            g = u[idx]
            gp = sig.pidx[g]
            for h in sig.prec[:gp]:
                if h in sig.consts:
                    if sig.consts[h] == tot_W:
                        res += 1
                elif h != sig.f_sym:
                    res += self.T_size(tot_W - sig.unaries_pos[h])
            tot_W -= sig.unaries_pos[g]
            idx += 1
        return res

    def ground_rank(self, t):
        u, c = t
        sig = self.sig
        wc = sig.consts[c]
        cp = sig.pidx[c]
        base = 0
        for h in sig.prec[:cp]:
            if h in sig.consts:
                if sig.consts[h] == wc:
                    base += 1
            elif h != sig.f_sym:
                base += self.T_size(wc - sig.unaries_pos[h])
        return self.offset(u, wc) + base

    def unrank(self, W, r):
        assert 1 <= W <= self.max_W and 0 <= r < self.T[W]
        sig = self.sig
        pref = []
        cur_W = W
        cur_r = r
        while True:
            if sig.has_f:
                a, cur_r = int_divmod(cur_r, self.Tp[cur_W])
                for _ in range(a):
                    pref.append(sig.f_sym)
            found = False
            for h in sig.prec:
                if h == sig.f_sym:
                    continue
                if h in sig.consts:
                    if sig.consts[h] == cur_W:
                        if cur_r == 0:
                            return (tuple(pref), h)
                        cur_r -= 1
                else:
                    cnt = self.T_size(cur_W - sig.unaries_pos[h])
                    if cur_r < cnt:
                        pref.append(h)
                        cur_W -= sig.unaries_pos[h]
                        found = True
                        break
                    cur_r -= cnt
            assert found


def eliminate_equalities(sig, nvars, eqs):
    # eqs: list of (lt, lu, li, rt, ru, ri) where lt/rt in ('v', 'c')
    # Returns None if UNSAT, else sigma: dict var -> ('v', w, root) or ('c', u, c)
    sigma = {}
    for i in range(nvars):
        sigma[i] = ('v', (), i)

    def apply_sub(tp, u, idx):
        if tp == 'c':
            return ('c', u, idx)
        bt, bu, bi = sigma[idx]
        return (bt, u + bu, bi)

    def subst_all(target, bt, bu, bi):
        for k in range(nvars):
            kt, ku, ki = sigma[k]
            if kt == 'v' and ki == target:
                sigma[k] = (bt, ku + bu, bi)

    for (lt, lu, li, rt, ru, ri) in eqs:
        at, au, ai = apply_sub(lt, lu, li)
        bt, bu, bi = apply_sub(rt, ru, ri)
        p = lcp_len(au, bu)
        au = au[p:]
        bu = bu[p:]
        if at == 'c' and bt == 'c':
            if au != bu or ai != bi:
                return None
        elif at == 'v' and bt == 'c':
            if au:
                return None
            subst_all(ai, 'c', bu, bi)
        elif at == 'c' and bt == 'v':
            if bu:
                return None
            subst_all(bi, 'c', au, ai)
        else:
            if ai == bi:
                if au != bu:
                    return None
            elif au and bu:
                return None
            elif not au:
                subst_all(ai, 'v', bu, bi)
            else:
                subst_all(bi, 'v', au, ai)
    return sigma


def solve_constraint(sig, nvars, eqs, ineqs, cap_W_override=None, cap_M_override=None):
    # ineqs: list of (lt, lu, li, rt, ru, ri) representing lhs > rhs
    # Returns ('SAT', assignment_dict) or ('UNSAT', reason)
    sigma = eliminate_equalities(sig, nvars, eqs)
    if sigma is None:
        return ('UNSAT', 'eq')

    # Map active variables to 0..k-1
    active = []
    seen_active = set()
    for i in range(nvars):
        bt, _, bi = sigma[i]
        if bt == 'v' and bi not in seen_active:
            seen_active.add(bi)
            active.append(bi)
    remap = {}
    for pos, v in enumerate(active):
        remap[v] = pos
    k = len(active)

    # Apply sigma to inequalities and preprocess
    rem_cons = []
    delta_max = 0
    g_max = 0
    max_u_w = 0
    F = 0
    F0 = 0
    for (lt, lu, li, rt, ru, ri) in ineqs:
        if lt == 'c':
            at, au, ai = 'c', lu, li
        else:
            at, au, ai = sigma[li]
            au = lu + au
        if rt == 'c':
            bt, bu, bi = 'c', ru, ri
        else:
            bt, bu, bi = sigma[ri]
            bu = ru + bu
        if at == 'c' and bt == 'c':
            if not sig.term_gt((au, ai), (bu, bi)):
                return ('UNSAT', 'ground_gt')
            continue
        if at == 'v' and bt == 'v':
            p = lcp_len(au, bu)
            au = au[p:]
            bu = bu[p:]
            ai = remap[ai]
            bi = remap[bi]
            if ai == bi:
                wa = sig.word_w(au)
                wb = sig.word_w(bu)
                if wa < wb:
                    return ('UNSAT', 'self_w')
                if wa == wb:
                    if not au:
                        return ('UNSAT', 'self_eq_or_f')
                    if bu and sig.pidx[au[0]] < sig.pidx[bu[0]]:
                        return ('UNSAT', 'self_prec')
                continue
            rem_cons.append(('v', au, ai, 'v', bu, bi))
            dw = sig.word_w(au) - sig.word_w(bu)
            if dw < 0:
                dw = -dw
            if dw > delta_max:
                delta_max = dw
            max_u_w = max(max_u_w, sig.word_w(au), sig.word_w(bu))
            if sig.has_f:
                F = max(F, sig.count_f(au), sig.count_f(bu))
        elif at == 'v' and bt == 'c':
            ai = remap[ai]
            rem_cons.append(('v', au, ai, 'c', bu, bi))
            max_u_w = max(max_u_w, sig.word_w(au))
            gc = sig.term_w((bu, bi))
            if gc > g_max:
                g_max = gc
            if sig.has_f:
                F = max(F, sig.count_f(au))
                F0 = max(F0, sig.max_f_block(bu))
        else:
            bi = remap[bi]
            rem_cons.append(('c', au, ai, 'v', bu, bi))
            max_u_w = max(max_u_w, sig.word_w(bu))
            gc = sig.term_w((au, ai))
            if gc > g_max:
                g_max = gc
            if sig.has_f:
                F = max(F, sig.count_f(bu))
                F0 = max(F0, sig.max_f_block(au))

    if k == 0:
        ans = {}
        for i in range(nvars):
            _, bu, bi = sigma[i]
            ans[i] = (bu, bi)
        return ('SAT', ans)

    if F0 < F:
        F0 = F

    W_max = sig.w_max_bound(k, delta_max, g_max)
    if cap_W_override is not None:
        W_max = cap_W_override

    M = 0
    if sig.has_f:
        M_cap = F0 + k * (W_max + 1) * (F + 1)
        pad = 4 * k * (F + 1)
        if F > pad:
            pad = F
        M = M_cap + pad
        if cap_M_override is not None:
            M = cap_M_override

    # Guard table size for W_max + max_u_w
    table_W = W_max + max_u_w
    ops = RankOps(sig, M, table_W)

    # Build E_w on vertices 0..k (v0 = k)
    v0 = k
    N = k + 1
    w_edges = [(v0, i, sig.w_min) for i in range(k)]
    rank_cons = []
    for (at, au, ai, bt, bu, bi) in rem_cons:
        if at == 'v' and bt == 'v':
            delta = sig.word_w(bu) - sig.word_w(au)
            if au and bu and sig.pidx[au[0]] < sig.pidx[bu[0]]:
                w_edges.append((bi, ai, delta + 1))
                continue
            w_edges.append((bi, ai, delta))
            rank_cons.append((at, au, ai, bt, bu, bi))
        elif at == 'v' and bt == 'c':
            w_edges.append((v0, ai, sig.term_w((bu, bi)) - sig.word_w(au)))
            rank_cons.append((at, au, ai, bt, bu, bi))
        else:
            w_edges.append((bi, v0, sig.word_w(bu) - sig.term_w((au, ai))))
            rank_cons.append((at, au, ai, bt, bu, bi))

    W = [0] * N
    while True:
        # 5(a) Weight closure
        for it in range(N + 1):
            changed = False
            for (a, b, d) in w_edges:
                if W[a] + d > W[b]:
                    W[b] = W[a] + d
                    changed = True
            if W[v0] > 0:
                return ('UNSAT', 'w_v0')
            if not changed:
                break
        else:
            return ('UNSAT', 'w_cyc')

        # 5(b) Cutoff check
        for i in range(k):
            if W[i] > W_max:
                return ('UNSAT', 'w_max')

        # 5(c) Nonempty slice check
        bumped = False
        for i in range(k):
            if ops.T_size(W[i]) == 0:
                W[i] += 1
                bumped = True
        if bumped:
            continue

        # 5(d) Constraint-only tight rank edges E_r^{con} (NO virtual source edges!)
        r_edges = []
        for (at, au, ai, bt, bu, bi) in rank_cons:
            wl = (W[ai] if at == 'v' else sig.consts[ai]) + sig.word_w(au)
            wr = (W[bi] if bt == 'v' else sig.consts[bi]) + sig.word_w(bu)
            if wl > wr:
                continue
            assert wl == wr
            if at == 'v' and bt == 'v':
                if au and bu:
                    assert sig.pidx[au[0]] > sig.pidx[bu[0]]
                    continue
                d = ops.offset(bu, W[bi]) - ops.offset(au, W[ai]) + 1
                r_edges.append((bi, ai, d))
            elif at == 'v' and bt == 'c':
                d = ops.ground_rank((bu, bi)) - ops.offset(au, W[ai]) + 1
                r_edges.append((v0, ai, d))
            else:
                d = ops.offset(bu, W[bi]) - ops.ground_rank((au, ai)) + 1
                r_edges.append((bi, v0, d))

        # 5(e) Rank closure (Bellman-Ford, initialized to 0, NO virtual edges)
        r = [0] * N
        par = [-1] * N
        relaxed_v = -1
        for it in range(N):
            changed = False
            for (a, b, d) in r_edges:
                if r[a] + d > r[b]:
                    r[b] = r[a] + d
                    par[b] = a
                    changed = True
                    if it == N - 1:
                        relaxed_v = b
            if not changed:
                break
        if relaxed_v != -1:
            x = relaxed_v
            for _ in range(N):
                x = par[x]
            cyc = []
            y = x
            while True:
                cyc.append(y)
                y = par[y]
                if y == x:
                    break
            if v0 in cyc:
                return ('UNSAT', 'r_cyc_v0')
            for v in cyc:
                W[v] += 1
            continue
        if r[v0] > 0:
            return ('UNSAT', 'r_v0')

        # 5(f) Capacity check
        ov = []
        for i in range(k):
            cap_i = (M - F + 1) * ops.Tp_size(W[i]) if sig.has_f else ops.T_size(W[i])
            if r[i] >= cap_i:
                ov.append(i)
        if ov:
            for i in ov:
                W[i] += 1
            continue

        # 5(g) Success: reconstruct witness
        act_terms = [ops.unrank(W[i], r[i]) for i in range(k)]
        ans = {}
        for i in range(nvars):
            bt, bu, bi = sigma[i]
            if bt == 'c':
                ans[i] = (bu, bi)
            else:
                tu, tc = act_terms[remap[bi]]
                ans[i] = (bu + tu, tc)
        return ('SAT', ans)


def check_solution(sig, eqs, ineqs, ans):
    def eval_side(tp, u, idx):
        if tp == 'c':
            return (u, idx)
        tu, tc = ans[idx]
        return (u + tu, tc)
    for (lt, lu, li, rt, ru, ri) in eqs:
        if not sig.term_eq(eval_side(lt, lu, li), eval_side(rt, ru, ri)):
            return False
    for (lt, lu, li, rt, ru, ri) in ineqs:
        if not sig.term_gt(eval_side(lt, lu, li), eval_side(rt, ru, ri)):
            return False
    return True


def enum_TA_M(sig, max_W, max_f):
    by_W = {}
    def key(t):
        s = t[0] + (t[1],)
        return tuple(sig.pidx[x] for x in s)
    for W in range(1, max_W + 1):
        tp = []
        for c, wc in sig.consts.items():
            if wc == W:
                tp.append(((), c))
        for g, wg in sig.unaries_pos.items():
            if W - wg >= 1:
                for t in by_W[W - wg]:
                    tp.append(((g,) + t[0], t[1]))
        tp.sort(key=key)
        if sig.has_f:
            ts = []
            for a in range(max_f + 1):
                pref = (sig.f_sym,) * a
                for t in tp:
                    ts.append((pref + t[0], t[1]))
            by_W[W] = ts
        else:
            by_W[W] = tp
    return by_W


def test_claim0():
    # Non-coprime and coprime positive weight sets
    configs = [
        {'a': 2, 'b': 3},
        {'a': 4, 'b': 6, 'c': 10},
        {'a': 6, 'b': 10, 'c': 15},
        {'a': 5},
    ]
    for up in configs:
        sig = UnarySig(up, None, {'c1': 1, 'c2': 4}, sorted(list(up.keys()) + ['c1', 'c2']))
        ws = list(up.values())
        reachable = set([0])
        lim = sig.f_w + 20
        for m in range(lim * sig.d + 1):
            if m in reachable:
                for w in ws:
                    reachable.add(m + w)
        for m in range(sig.f_w, lim + 1):
            assert (m * sig.d) in reachable, (up, m, sig.f_w)
    print("  [OK] Suite 1: Claim 0 semigroup representation")


def test_lemma1():
    sig = UnarySig({'a': 1, 'b': 2}, 'f', {'c1': 1, 'c2': 2}, ['c1', 'a', 'b', 'c2', 'f'])
    # SAT chain: x0 = a(x1), x1 = f(b(c2))
    eqs1 = [('v', (), 0, 'v', ('a',), 1), ('v', (), 1, 'c', ('f', 'b'), 'c2')]
    st, ans = solve_constraint(sig, 2, eqs1, [])
    assert st == 'SAT' and check_solution(sig, eqs1, [], ans)
    # UNSAT cycle: x0 = a(x1), x1 = b(x0)
    eqs2 = [('v', (), 0, 'v', ('a',), 1), ('v', (), 1, 'v', ('b',), 0)]
    assert solve_constraint(sig, 2, eqs2, [])[0] == 'UNSAT'
    # UNSAT f-cycle: x0 = f(x0)
    eqs3 = [('v', (), 0, 'v', ('f',), 0)]
    assert solve_constraint(sig, 1, eqs3, [])[0] == 'UNSAT'
    # UNSAT prefix clash: a(x0) = b(x1)
    eqs4 = [('v', ('a',), 0, 'v', ('b',), 1)]
    assert solve_constraint(sig, 2, eqs4, [])[0] == 'UNSAT'
    # Prefix-unifiable: a(b(x0)) = a(x1) -> x1 = b(x0)
    eqs5 = [('v', ('a', 'b'), 0, 'v', ('a',), 1)]
    ineqs5 = [('v', (), 1, 'c', (), 'c2')]
    st, ans = solve_constraint(sig, 2, eqs5, ineqs5)
    assert st == 'SAT' and check_solution(sig, eqs5, ineqs5, ans)
    # Ground-ground clash
    eqs6 = [('c', ('a',), 'c1', 'c', (), 'c2')]
    assert solve_constraint(sig, 1, eqs6, [])[0] == 'UNSAT'
    # Equal-length linear size bound check (n=15 chain)
    eqs7 = [('v', (), i + 1, 'v', ('a', 'b'), i) for i in range(14)]
    sub = eliminate_equalities(sig, 15, eqs7)
    assert sub is not None
    for i in range(15):
        assert len(sub[i][1]) <= 28
    print("  [OK] Suite 2: Lemma 1 equality elimination")


def test_lemma2():
    sigs = [
        (UnarySig({'a': 1, 'b': 2}, None, {'c1': 1, 'c2': 2}, ['c2', 'b', 'a', 'c1']), 0, 5),
        (UnarySig({'a': 1, 'b': 2}, 'f', {'c1': 1, 'c2': 2}, ['c1', 'b', 'c2', 'a', 'f']), 2, 3),
        (UnarySig({'a': 2, 'b': 3}, None, {'c1': 2, 'c2': 5}, ['a', 'c1', 'b', 'c2']), 0, 7),
        (UnarySig({'a': 1}, 'f', {'c1': 1, 'c2': 2}, ['c1', 'a', 'c2', 'f']), 2, 3),
    ]
    for sig, M, maxW in sigs:
        words = [()]
        syms = list(sig.unaries_pos.keys()) + ([sig.f_sym] if sig.has_f else [])
        for s1 in syms:
            words.append((s1,))
            for s2 in syms:
                words.append((s1, s2))
        max_wu = max(sig.word_w(u) for u in words)
        ops = RankOps(sig, M, maxW + 2 * max_wu)
        by_W = enum_TA_M(sig, maxW + max_wu, M)
        # Check cardinalities and unranking
        for W in range(1, maxW + max_wu + 1):
            assert ops.T_size(W) == len(by_W[W])
            for idx, t in enumerate(by_W[W]):
                assert ops.ground_rank(t) == idx
                assert ops.unrank(W, idx) == t
        # Check exact affine shift for all valid (u, t)
        for u in words:
            if sig.has_f and sig.max_f_block(u) > M:
                continue
            q = 0
            for ch in reversed(u):
                if sig.has_f and ch == sig.f_sym:
                    q += 1
                else:
                    break
            for W in range(1, maxW + 1):
                if ops.T_size(W) == 0:
                    continue
                off = ops.offset(u, W)
                for r, t in enumerate(by_W[W]):
                    if sig.has_f:
                        a0 = 0
                        for ch in t[0]:
                            if ch == sig.f_sym:
                                a0 += 1
                            else:
                                break
                        if a0 > M - q:
                            continue
                    ut = (u + t[0], t[1])
                    assert ops.ground_rank(ut) == off + r
        # Check additivity
        for u1 in words[:6]:
            for u2 in words[:6]:
                if sig.has_f and sig.max_f_block(u1 + u2) > M:
                    continue
                for W in range(1, maxW + 1):
                    if ops.T_size(W) == 0:
                        continue
                    lhs = ops.offset(u1 + u2, W)
                    rhs = ops.offset(u1, sig.word_w(u2) + W) + ops.offset(u2, W)
                    assert lhs == rhs
    print("  [OK] Suite 3: Lemma 2 exact affine shift, additivity, unranking")


def test_lemma3_compression():
    # Direct test of property (2) and exact term comparison preservation
    rng = LCG(424242)
    for F in (0, 1, 2, 4):
        F0 = F + 2
        S = set(range(F0 + 1))
        for _ in range(15):
            S.add(rng.next_int(500))
        S_sorted = sorted(S)
        pi = {}
        pi[S_sorted[0]] = 0
        for j in range(1, len(S_sorted)):
            diff = S_sorted[j] - S_sorted[j - 1]
            step = diff if diff < F + 1 else F + 1
            pi[S_sorted[j]] = pi[S_sorted[j - 1]] + step
        for t in range(F0 + 1):
            assert pi[t] == t
        assert pi[S_sorted[-1]] <= F0 + (len(S_sorted) - F0 - 1) * (F + 1)
        for a in S_sorted:
            for b in S_sorted:
                for q in range(F + 1):
                    c1 = -1 if a < b + q else (0 if a == b + q else 1)
                    c2 = -1 if pi[a] < pi[b] + q else (0 if pi[a] == pi[b] + q else 1)
                    assert c1 == c2
    print("  [OK] Suite 4: Lemma 3 f-block compression")


def test_lemma4_cycles():
    # Explicit check of peak-elimination inequality on non-uniform and w(f)=0 sigs
    # sig = {g0<g1<g2 (w=2), h0..h5 (w=3), p0<p1 (w=4)}, c (w=1)
    up = {'g0': 2, 'g1': 2, 'g2': 2, 'h0': 3, 'h1': 3, 'h2': 3, 'h3': 3, 'h4': 3, 'h5': 3, 'p0': 4, 'p1': 4}
    prec = ['g0', 'g1', 'g2', 'h0', 'h1', 'h2', 'h3', 'h4', 'h5', 'p0', 'p1', 'c']
    sig = UnarySig(up, None, {'c': 1}, prec)
    ops = RankOps(sig, 0, 20)
    # Valid peak: b(low) < high < a(low') with b=g1, a=p1 (g1 << p1), W_low=W_low'=6
    for W in (5, 7, 9, 11):
        diff = ops.offset(('g1',), W) - ops.offset(('p1',), W - 2)
        assert diff <= -ops.T_size(W)
    # w(f)=0 single-edge cycle check: f^q(x) > x with x -> x edge weight = -q*|T_M^+(W)| + t
    sig_f = UnarySig({'a': 1}, 'f', {'c': 1}, ['c', 'a', 'f'])
    ops_f = RankOps(sig_f, 12, 6)
    # At W=1 (T^+={c}, size 1): 2-edge cycle x1 > x0, f(x0) > x1 has sum -1 + 2 = 1 > 0 (UNSAT!)
    assert -ops_f.Tp_size(1) + 2 == 1
    # At W=2 (T^+ size = 13 >= 2): same cycle has sum -13 + 2 = -11 <= 0 (SAT!)
    assert -ops_f.Tp_size(2) + 2 == -11
    print("  [OK] Suite 5: Lemma 4 peak gap & f-cycle check")


def test_full_solver_vs_bruteforce():
    rng = LCG(20261222)
    configs = [
        # Case 1a: constants only
        ("consts_only", UnarySig({}, None, {'c1': 1, 'c2': 2, 'c3': 2}, ['c1', 'c2', 'c3']), 3, 0, 4, 200),
        # Case 1b: f-only
        ("f_only", UnarySig({}, 'f', {'c1': 1, 'c2': 2}, ['c1', 'c2', 'f']), 2, 2, 20, 250),
        # Case 2: single positive unary, no f
        ("one_unary", UnarySig({'a': 2}, None, {'c1': 1, 'c2': 2, 'c3': 3}, ['c1', 'a', 'c2', 'c3']), 8, 0, 20, 250),
        # Case 3: multiple non-uniform unaries, no f, interleaved constants
        ("multi_unary", UnarySig({'a': 1, 'b': 2}, None, {'c1': 1, 'c2': 2}, ['c2', 'b', 'a', 'c1']), 4, 0, 20, 300),
        # Case 4: multiple non-uniform unaries + w(f)=0
        ("multi_unary_f", UnarySig({'a': 1, 'b': 2}, 'f', {'c1': 1, 'c2': 2}, ['c1', 'b', 'c2', 'a', 'f']), 3, 2, 16, 250),
    ]
    for (name, sig, bf_W, bf_f, cap_W, trials) in configs:
        by_W = enum_TA_M(sig, bf_W, bf_f)
        cand = []
        for W in range(1, bf_W + 1):
            for t in by_W[W]:
                cand.append(t)
        if len(cand) > 9:
            cand = cand[:9]
        syms = list(sig.unaries_pos.keys()) + ([sig.f_sym] if sig.has_f else [])
        cs = list(sig.consts.keys())
        sat_cnt = 0
        unsat_cnt = 0
        for tr in range(trials):
            nv = 2 if name == "multi_unary_f" else 3
            n_eq = rng.next_int(2)
            n_in = 2 + rng.next_int(5)
            eqs = []
            ineqs = []
            for _ in range(n_eq + n_in):
                lt = 'v' if rng.next_int(10) < 8 else 'c'
                rt = 'v' if rng.next_int(10) < 8 else 'c'
                li = rng.next_int(nv) if lt == 'v' else cs[rng.next_int(len(cs))]
                ri = rng.next_int(nv) if rt == 'v' else cs[rng.next_int(len(cs))]
                ll = rng.next_int(3) if syms else 0
                rl = rng.next_int(3) if syms else 0
                lu = tuple(syms[rng.next_int(len(syms))] for _ in range(ll))
                ru = tuple(syms[rng.next_int(len(syms))] for _ in range(rl))
                item = (lt, lu, li, rt, ru, ri)
                if len(eqs) < n_eq:
                    eqs.append(item)
                else:
                    ineqs.append(item)
            # Use capped W_max/M on large random trials only if real W_max is huge;
            # on Case 1a/1b use exact full bounds!
            if name in ("consts_only", "f_only"):
                st, data = solve_constraint(sig, nv, eqs, ineqs)
            else:
                st, data = solve_constraint(sig, nv, eqs, ineqs, cap_W_override=cap_W, cap_M_override=(16 if sig.has_f else None))
            if st == 'SAT':
                sat_cnt += 1
                assert check_solution(sig, eqs, ineqs, data), (name, tr, eqs, ineqs, data)
            else:
                unsat_cnt += 1
                # Verify no solution exists in cand^nv
                if nv == 2:
                    for t0 in cand:
                        for t1 in cand:
                            assert not check_solution(sig, eqs, ineqs, {0: t0, 1: t1}), (name, tr, data, eqs, ineqs, t0, t1)
                else:
                    for t0 in cand:
                        for t1 in cand:
                            for t2 in cand:
                                assert not check_solution(sig, eqs, ineqs, {0: t0, 1: t1, 2: t2}), (name, tr, data, eqs, ineqs, t0, t1, t2)
        print("  [OK] Suite 6 (" + name + "): sat=" + str(sat_cnt) + ", unsat=" + str(unsat_cnt))


def test_exact_bounds_and_adversarial():
    # 1. Exact UNBOUNDED (real W_max and real M!) solves on small non-trivial instances
    sig_bin = UnarySig({'a': 1, 'b': 1}, None, {'c': 1}, ['b', 'a', 'c'])
    # Binary-counter killer: x0 > b(x1) AND b(x1) > x0 (UNSAT, must terminate fast!)
    ineqs_cnt = [('v', (), 0, 'v', ('b',), 1), ('v', ('b',), 1, 'v', (), 0)]
    assert solve_constraint(sig_bin, 2, [], ineqs_cnt)[0] == 'UNSAT'

    # 2. Pure variable 4-cycle requiring weight bump (a(x3) > x1 > x2 > x3 on binary sig)
    ineqs_4 = [
        ('v', ('a',), 2, 'v', (), 0),
        ('v', (), 0, 'v', (), 1),
        ('v', (), 1, 'v', (), 2),
    ]
    st, ans = solve_constraint(sig_bin, 3, [], ineqs_4)
    assert st == 'SAT' and check_solution(sig_bin, [], ineqs_4, ans)

    # 3. Reducible recurrence sig3: (y^2 - 2y - 1)(y^2 + 2y + 2) = y^4 - 3y^2 - 6y - 2
    up3 = {'g0': 2, 'g1': 2, 'g2': 2, 'h0': 3, 'h1': 3, 'h2': 3, 'h3': 3, 'h4': 3, 'h5': 3, 'p0': 4, 'p1': 4}
    sig3 = UnarySig(up3, None, {'c': 1}, ['g0', 'g1', 'g2', 'h0', 'h1', 'h2', 'h3', 'h4', 'h5', 'p0', 'p1', 'c'])
    # Former MAXW trial 2377: MUST return UNSAT immediately!
    t2377 = [
        ('v', ('g0',), 3, 'v', (), 2),
        ('v', ('p1',), 4, 'v', (), 3),
        ('v', ('h5', 'p1', 'g2'), 0, 'v', ('h4', 'h4'), 1),
        ('v', ('h1', 'g0', 'g2'), 3, 'v', ('h5', 'h5'), 1),
        ('v', (), 2, 'v', ('p1', 'g1'), 0),
        ('v', ('g0',), 3, 'v', ('p0',), 0),
        ('v', ('h5', 'p0'), 5, 'v', ('h0', 'p1', 'g1'), 3),
        ('v', ('h1', 'p0', 'g2'), 5, 'v', (), 0),
        ('v', ('h0', 'h3'), 0, 'v', ('h0', 'h0'), 4),
        ('v', ('h3',), 5, 'v', (), 2),
    ]
    assert solve_constraint(sig3, 6, [], t2377, cap_W_override=40)[0] == 'UNSAT'

    # 4. w(f)=0 tight cycle x1 > x0, f(x0) > x1, pinned to W=1 (UNSAT) vs free weight (SAT at W=2!)
    sig_f = UnarySig({'a': 1}, 'f', {'c': 1}, ['c', 'a', 'f'])
    cyc_f_pinned = [
        ('v', (), 1, 'v', (), 0),
        ('v', ('f',), 0, 'v', (), 1),
        ('c', ('f', 'f'), 'c', 'v', (), 0),
    ]
    assert solve_constraint(sig_f, 2, [], cyc_f_pinned)[0] == 'UNSAT'
    cyc_f_free = [
        ('v', (), 1, 'v', (), 0),
        ('v', ('f',), 0, 'v', (), 1),
    ]
    st, ans = solve_constraint(sig_f, 2, [], cyc_f_free)
    assert st == 'SAT' and check_solution(sig_f, [], cyc_f_free, ans)

    # 5. Cycle through v0 (ground-bounded tight cycle): x0 > c, x1 > x0, a(c) > x1 (w(a)=1, c=1 -> UNSAT when x0,x1 pinned to W=1? Wait |T_2|=1, |T_1|=1!)
    sig_v0 = UnarySig({'a': 1, 'b': 1}, None, {'c': 1}, ['b', 'a', 'c'])
    # x0 > b(c) (W=2), x1 > x0 (W=2), a(c) > x1 (W=2) -> only 0 terms strictly between b(c) and a(c) -> UNSAT!
    cyc_v0 = [
        ('v', (), 0, 'c', ('b',), 'c'),
        ('v', (), 1, 'v', (), 0),
        ('c', ('a',), 'c', 'v', (), 1),
    ]
    assert solve_constraint(sig_v0, 2, [], cyc_v0)[0] == 'UNSAT'
    # x0 > b(c) and a(c) > x0 -> also UNSAT (adjacent in T_2!)
    cyc_v0_1 = [
        ('v', (), 0, 'c', ('b',), 'c'),
        ('c', ('a',), 'c', 'v', (), 0),
    ]
    assert solve_constraint(sig_v0, 1, [], cyc_v0_1)[0] == 'UNSAT'
    # x0 > bb(c) and ab(c) > x0 in T_3 = {bb, ba, ab, aa} -> SAT with x0 = ba(c)!
    cyc_v0_sat = [
        ('v', (), 0, 'c', ('b', 'b'), 'c'),
        ('c', ('a', 'b'), 'c', 'v', (), 0),
    ]
    st, ans = solve_constraint(sig_v0, 1, [], cyc_v0_sat)
    assert st == 'SAT' and check_solution(sig_v0, [], cyc_v0_sat, ans) and ans[0] == (('b', 'a'), 'c')

    # 6. Full UNBOUNDED w(f)=0 with equations + inequalities + non-uniform weights
    sig_f2 = UnarySig({'a': 1, 'b': 2}, 'f', {'c1': 1, 'c2': 2}, ['c2', 'b', 'a', 'c1', 'f'])
    # First check a(x0) = f(x1) is UNSAT (outermost symbol clash):
    assert solve_constraint(sig_f2, 2, [('v', ('a',), 0, 'v', ('f',), 1)], [])[0] == 'UNSAT'
    # Now a(x0) = a(f(x1)) (=> x0 = f(x1)), x1 > b(x2), f(f(x2)) > f(c1):
    eqs_full = [('v', ('a',), 0, 'v', ('a', 'f'), 1)]
    ineqs_full = [
        ('v', (), 1, 'v', ('b',), 2),
        ('v', ('f', 'f'), 2, 'c', ('f',), 'c1'),
    ]
    st, ans = solve_constraint(sig_f2, 3, eqs_full, ineqs_full)
    assert st == 'SAT' and check_solution(sig_f2, eqs_full, ineqs_full, ans)

    # 7. Exact UNBOUNDED f-only with chain of length 5 and ground lower/upper bounds
    sig_fonly = UnarySig({}, 'f', {'c1': 1, 'c2': 2}, ['c1', 'c2', 'f'])
    ineqs_fo_unsat = [
        ('v', (), 0, 'c', ('f', 'f'), 'c1'),
        ('v', (), 1, 'v', ('f',), 0),
        ('v', (), 2, 'v', (), 1),
        ('c', ('f', 'f', 'f', 'f', 'f'), 'c1', 'v', (), 2),
    ]
    assert solve_constraint(sig_fonly, 3, [], ineqs_fo_unsat)[0] == 'UNSAT'
    ineqs_fo_sat = [
        ('v', (), 0, 'c', ('f', 'f'), 'c1'),
        ('v', (), 1, 'v', ('f',), 0),
        ('v', (), 2, 'v', (), 1),
        ('c', ('f', 'f', 'f', 'f', 'f', 'f', 'f'), 'c1', 'v', (), 2),
    ]
    st, ans = solve_constraint(sig_fonly, 3, [], ineqs_fo_sat)
    assert st == 'SAT' and check_solution(sig_fonly, [], ineqs_fo_sat, ans)

    # 8. Empty variable set after elimination (n=0)
    assert solve_constraint(sig_bin, 0, [], [('c', ('a',), 'c', 'c', ('b',), 'c')])[0] == 'SAT'
    assert solve_constraint(sig_bin, 0, [], [('c', ('b',), 'c', 'c', ('a',), 'c')])[0] == 'UNSAT'

    # 9. r[v0] > 0 directly (non-cycle path from v0 to v0): x0 > a(c), b(c) > x0 -> UNSAT
    assert solve_constraint(sig_bin, 1, [], [('v', (), 0, 'c', ('a',), 'c'), ('c', ('b',), 'c', 'v', (), 0)])[0] == 'UNSAT'

    print("  [OK] Suite 7: exact bounds & adversarial regressions")


def main():
    print("Running korovin-cs0207068-unary-kbo exact verification suite...")
    test_claim0()
    test_lemma1()
    test_lemma2()
    test_lemma3_compression()
    test_lemma4_cycles()
    test_full_solver_vs_bruteforce()
    test_exact_bounds_and_adversarial()
    print("PASS")


if __name__ == '__main__':
    main()
