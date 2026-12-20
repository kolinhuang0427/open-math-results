"""Exact zero-float verification for Berstel-Boasson-Fagnot (arXiv:1102.0947v1,
Problem 2) and Bonizzoni-De Felice-Zizza (arXiv:1510.01574v1, Problem P2):
Decidability of Membership in Finite Flat and Circular Splicing Languages.

Pure Python stdlib, exact integer arithmetic only (no float, no /, no **).
"""

from collections import deque


# =========================================================================
# 0. Exact Integer Helpers (Zero Float, Zero Div, Zero Pow)
# =========================================================================

def ifact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def imultinomial(parts):
    num = ifact(sum(parts))
    den = 1
    for p in parts:
        den *= ifact(p)
    assert num % den == 0
    return num // den


# =========================================================================
# 1. DFA, NFA, and Syntactic Monoid Infrastructure
# =========================================================================

class DFA:
    def __init__(self, alphabet, states, start, accepts, trans):
        self.alphabet = tuple(alphabet)
        self.states = tuple(states)
        self.start = start
        self.accepts = frozenset(accepts)
        self.trans = dict(trans)

    def accepts_word(self, w):
        s = self.start
        for ch in w:
            s = self.trans[(s, ch)]
        return s in self.accepts

    def minimize(self):
        reach = {self.start}
        q = deque([self.start])
        while q:
            s = q.popleft()
            for a in self.alphabet:
                ns = self.trans[(s, a)]
                if ns not in reach:
                    reach.add(ns)
                    q.append(ns)
        states = sorted(reach)
        part = [
            frozenset(s for s in states if s in self.accepts),
            frozenset(s for s in states if s not in self.accepts),
        ]
        part = [p for p in part if p]
        while True:
            s_to_b = {s: i for i, b in enumerate(part) for s in b}
            new_part = []
            for b in part:
                groups = {}
                for s in b:
                    sig = tuple(s_to_b[self.trans[(s, a)]] for a in self.alphabet)
                    groups.setdefault(sig, []).append(s)
                for g in groups.values():
                    new_part.append(frozenset(g))
            if len(new_part) == len(part):
                break
            part = new_part
        part = sorted(part, key=lambda b: min(b))
        s_to_b = {s: i for i, b in enumerate(part) for s in b}
        n = len(part)
        m_start = s_to_b[self.start]
        m_acc = frozenset(s_to_b[s] for s in self.accepts if s in s_to_b)
        m_trans = {}
        for i, b in enumerate(part):
            rep = next(iter(b))
            for a in self.alphabet:
                m_trans[(i, a)] = s_to_b[self.trans[(rep, a)]]
        return DFA(self.alphabet, range(n), m_start, m_acc, m_trans)

    def syntactic_monoid(self):
        md = self.minimize()
        n = len(md.states)
        id_elem = tuple(range(n))
        gen = {a: tuple(md.trans[(q, a)] for q in range(n)) for a in md.alphabet}

        def compose(f, g):
            return tuple(g[f[q]] for q in range(n))

        elems = {id_elem: 0}
        elem_list = [id_elem]
        rep_word = {0: ""}
        queue = deque([0])
        while queue:
            idx = queue.popleft()
            f = elem_list[idx]
            for a in md.alphabet:
                h = compose(f, gen[a])
                if h not in elems:
                    nid = len(elem_list)
                    elems[h] = nid
                    elem_list.append(h)
                    rep_word[nid] = rep_word[idx] + a
                    queue.append(nid)
        m = len(elem_list)
        mult = [
            [elems[compose(elem_list[i], elem_list[j])] for j in range(m)]
            for i in range(m)
        ]
        P = frozenset(i for i in range(m) if elem_list[i][md.start] in md.accepts)
        lid = {a: elems[gen[a]] for a in md.alphabet}
        return m, mult, P, lid, rep_word, md


def phi(w, mult, lid):
    x = 0
    for ch in w:
        x = mult[x][lid[ch]]
    return x


class NFA:
    def __init__(self, alphabet, n, starts, accepts, trans, eps=None):
        self.alphabet = tuple(alphabet)
        self.n = n
        self.starts = frozenset(starts)
        self.accepts = frozenset(accepts)
        self.trans = {k: frozenset(v) for k, v in trans.items() if v}
        self.eps = {k: frozenset(v) for k, v in (eps or {}).items() if v}

    def eps_closure(self, states):
        res = set(states)
        stack = list(states)
        while stack:
            s = stack.pop()
            for ns in self.eps.get(s, ()):
                if ns not in res:
                    res.add(ns)
                    stack.append(ns)
        return frozenset(res)

    def to_dfa(self):
        start = self.eps_closure(self.starts)
        idx = {start: 0}
        slist = [start]
        trans = {}
        queue = deque([0])
        while queue:
            i = queue.popleft()
            S = slist[i]
            for a in self.alphabet:
                nxt = set()
                for s in S:
                    nxt.update(self.trans.get((s, a), ()))
                nxt_cl = self.eps_closure(nxt)
                if nxt_cl not in idx:
                    idx[nxt_cl] = len(slist)
                    slist.append(nxt_cl)
                    queue.append(idx[nxt_cl])
                trans[(i, a)] = idx[nxt_cl]
        acc = {i for i, S in enumerate(slist) if S & self.accepts}
        return DFA(self.alphabet, range(len(slist)), 0, acc, trans)


def dfa_difference(d1, d2):
    assert d1.alphabet == d2.alphabet
    alpha = d1.alphabet
    start = (d1.start, d2.start)
    idx = {start: 0}
    slist = [start]
    trans = {}
    q = deque([0])
    while q:
        i = q.popleft()
        s1, s2 = slist[i]
        for a in alpha:
            ns = (d1.trans[(s1, a)], d2.trans[(s2, a)])
            if ns not in idx:
                idx[ns] = len(slist)
                slist.append(ns)
                q.append(idx[ns])
            trans[(i, a)] = idx[ns]
    acc = {
        i for i, (s1, s2) in enumerate(slist)
        if s1 in d1.accepts and s2 not in d2.accepts
    }
    return DFA(alpha, range(len(slist)), 0, acc, trans)


def dfa_is_finite(d):
    md = d.minimize()
    n = len(md.states)
    rev = {s: [] for s in range(n)}
    for s in range(n):
        for a in md.alphabet:
            rev[md.trans[(s, a)]].append(s)
    co_reach = set(md.accepts)
    q = deque(md.accepts)
    while q:
        s = q.popleft()
        for p in rev[s]:
            if p not in co_reach:
                co_reach.add(p)
                q.append(p)
    color = {s: 0 for s in co_reach}
    for s in sorted(co_reach):
        if color[s] != 0:
            continue
        stack = [(s, 0)]
        color[s] = 1
        while stack:
            u, idx = stack[-1]
            if idx < len(md.alphabet):
                stack[-1] = (u, idx + 1)
                v = md.trans[(u, md.alphabet[idx])]
                if v in co_reach:
                    if color[v] == 1:
                        return False
                    if color[v] == 0:
                        color[v] = 1
                        stack.append((v, 0))
            else:
                color[u] = 2
                stack.pop()
    return True


def nfa_concat(n1, n2):
    assert n1.alphabet == n2.alphabet
    off = n1.n
    trans = {k: set(v) for k, v in n1.trans.items()}
    for (s, a), vs in n2.trans.items():
        trans[(s + off, a)] = {v + off for v in vs}
    eps = {k: set(v) for k, v in n1.eps.items()}
    for s, vs in n2.eps.items():
        eps[s + off] = {v + off for v in vs}
    for f in n1.accepts:
        eps.setdefault(f, set()).update(s + off for s in n2.starts)
    return NFA(n1.alphabet, n1.n + n2.n, n1.starts, {f + off for f in n2.accepts}, trans, eps)


def nfa_union(nfas, alphabet):
    if not nfas:
        return NFA(alphabet, 1, set(), set(), {})
    trans = {}
    eps = {}
    starts = set()
    accepts = set()
    off = 0
    for nf in nfas:
        for (s, a), vs in nf.trans.items():
            trans[(s + off, a)] = {v + off for v in vs}
        for s, vs in nf.eps.items():
            eps[s + off] = {v + off for v in vs}
        starts.update(s + off for s in nf.starts)
        accepts.update(f + off for f in nf.accepts)
        off += nf.n
    return NFA(alphabet, off, starts, accepts, trans, eps)


def dfa_to_nfa(d, starts=None, accepts=None):
    st = d.accepts if accepts is None else accepts
    sr = {d.start} if starts is None else starts
    trans = {(s, a): {d.trans[(s, a)]} for s in d.states for a in d.alphabet}
    return NFA(d.alphabet, len(d.states), sr, st, trans)


def dfa_prefix_suffix_filter(md, pref, suff):
    alpha = md.alphabet
    pL, sL = len(pref), len(suff)
    m_n = len(md.states)
    tot = pL + sL + 1

    def sid(q, k):
        return q * tot + k

    trans = {}
    for q in range(m_n):
        for k in range(tot):
            for a in alpha:
                nq = md.trans[(q, a)]
                nxts = set()
                if k < pL:
                    if a == pref[k]:
                        nxts.add(sid(nq, k + 1))
                elif k == pL:
                    nxts.add(sid(nq, pL))
                    if sL > 0 and a == suff[0]:
                        nxts.add(sid(nq, pL + 1))
                elif k < pL + sL:
                    if a == suff[k - pL]:
                        nxts.add(sid(nq, k + 1))
                if nxts:
                    trans[(sid(q, k), a)] = nxts
    return NFA(alpha, m_n * tot, {sid(md.start, 0)}, {sid(q, pL + sL) for q in md.accepts}, trans)


def dfa_ends_with(md, q_target, suff):
    alpha = md.alphabet
    sL = len(suff)
    m_n = len(md.states)
    tot = sL + 1

    def sid(q, k):
        return q * tot + k

    trans = {}
    for q in range(m_n):
        for k in range(tot):
            for a in alpha:
                nq = md.trans[(q, a)]
                nxts = set()
                if k == 0:
                    nxts.add(sid(nq, 0))
                    if sL > 0 and a == suff[0]:
                        nxts.add(sid(nq, 1))
                elif k < sL:
                    if a == suff[k]:
                        nxts.add(sid(nq, k + 1))
                if nxts:
                    trans[(sid(q, k), a)] = nxts
    return NFA(alpha, m_n * tot, {sid(md.start, 0)}, {sid(q_target, sL)}, trans)


def dfa_starts_with(md, q_start, pref):
    alpha = md.alphabet
    pL = len(pref)
    m_n = len(md.states)
    tot = pL + 1

    def sid(q, k):
        return q * tot + k

    trans = {}
    for q in range(m_n):
        for k in range(tot):
            for a in alpha:
                nq = md.trans[(q, a)]
                nxts = set()
                if k < pL:
                    if a == pref[k]:
                        nxts.add(sid(nq, k + 1))
                else:
                    nxts.add(sid(nq, pL))
                if nxts:
                    trans[(sid(q, k), a)] = nxts
    return NFA(alpha, m_n * tot, {sid(q_start, 0)}, {sid(q, pL) for q in md.accepts}, trans)


def flat_rule_nfa(md, r):
    a, b, g, d = r
    donor = dfa_prefix_suffix_filter(md, g, d)
    pieces = []
    for q in md.states:
        left = dfa_ends_with(md, q, a)
        right = dfa_starts_with(md, q, b)
        pieces.append(nfa_concat(nfa_concat(left, donor), right))
    return nfa_union(pieces, md.alphabet)


def nfa_conjugacy(nf):
    d = nf.to_dfa().minimize()
    pieces = []
    for q in d.states:
        p1 = dfa_to_nfa(d, starts={q}, accepts=d.accepts)
        p2 = dfa_to_nfa(d, starts={d.start}, accepts={q})
        pieces.append(nfa_concat(p1, p2))
    return nfa_union(pieces, d.alphabet)


def circular_rule_nfa(md, r):
    a, b, g, d = r
    u_nfa = dfa_prefix_suffix_filter(md, b, a)
    v_nfa = dfa_prefix_suffix_filter(md, g, d)
    return nfa_conjugacy(nfa_concat(u_nfa, v_nfa))


def respects_flat(t, m, mult, P):
    a, b, g, d = t
    ab = mult[a][b]
    ag = mult[a][g]
    db = mult[d][b]
    valid_u = [
        (p1, p2) for p1 in range(m) for p2 in range(m)
        if mult[mult[p1][ab]][p2] in P
    ]
    valid_v = [p3 for p3 in range(m) if mult[mult[g][p3]][d] in P]
    for p1, p2 in valid_u:
        p1ag = mult[p1][ag]
        dbp2 = mult[db][p2]
        for p3 in valid_v:
            if mult[mult[p1ag][p3]][dbp2] not in P:
                return False
    return True


def respects_circular(t, m, mult, P):
    a, b, g, d = t
    ag = mult[a][g]
    valid_u = [p1 for p1 in range(m) if mult[mult[b][p1]][a] in P]
    valid_v = [p2 for p2 in range(m) if mult[mult[g][p2]][d] in P]
    for p1 in valid_u:
        bp1ag = mult[mult[b][p1]][ag]
        for p2 in valid_v:
            if mult[mult[bp1ag][p2]][d] not in P:
                return False
    return True


# =========================================================================
# Check 1: Lemma 2 Exact Monoid Criterion vs Brute-Force Word Splicing
# =========================================================================

def verify_lemma2_bruteforce():
    # Flat test: K = ab+c U {b}
    d_flat = DFA(('a', 'b', 'c'), [0, 1, 2, 3, 4, 5], 0, {3, 4}, {
        (0, 'a'): 1, (0, 'b'): 4, (0, 'c'): 5,
        (1, 'a'): 5, (1, 'b'): 2, (1, 'c'): 5,
        (2, 'a'): 5, (2, 'b'): 2, (2, 'c'): 3,
        (3, 'a'): 5, (3, 'b'): 5, (3, 'c'): 5,
        (4, 'a'): 5, (4, 'b'): 5, (4, 'c'): 5,
        (5, 'a'): 5, (5, 'b'): 5, (5, 'c'): 5,
    })
    m, mult, P, lid, _, md = d_flat.syntactic_monoid()
    # Enumerate words in K up to length 6
    K_words = []
    cur = [""]
    for _ in range(6):
        nxt = [w + ch for w in cur for ch in md.alphabet]
        for w in nxt:
            if md.accepts_word(w):
                K_words.append(w)
        cur = nxt

    handles = ["", "a", "b", "c", "ab", "bc"]
    checked_flat = 0
    for a in handles:
        for b in handles:
            for g in handles:
                for d in handles:
                    mon_ok = respects_flat(
                        (phi(a, mult, lid), phi(b, mult, lid), phi(g, mult, lid), phi(d, mult, lid)),
                        m, mult, P,
                    )
                    # Brute force check on K_words
                    bf_ok = True
                    ab = a + b
                    for u in K_words:
                        for idx in range(len(u) - len(ab) + 1):
                            if u[idx:idx + len(ab)] == ab:
                                x = u[:idx]
                                y = u[idx + len(ab):]
                                for v in K_words:
                                    if len(v) >= len(g) + len(d) and v.startswith(g) and v.endswith(d):
                                        w = x + a + v + b + y
                                        if not md.accepts_word(w):
                                            bf_ok = False
                                            break
                            if not bf_ok:
                                break
                        if not bf_ok:
                            break
                    assert mon_ok == bf_ok, f"Mismatch on flat rule {(a, b, g, d)}: {mon_ok} vs {bf_ok}"
                    checked_flat += 1

    # Circular test: K = {w in {a, b}^+ : |w|_a even, |w|_b even}
    d_circ = DFA(('a', 'b'), [0, 1, 2, 3, 4], 0, {4}, {
        (0, 'a'): 1, (0, 'b'): 2,
        (1, 'a'): 4, (1, 'b'): 3,
        (2, 'a'): 3, (2, 'b'): 4,
        (3, 'a'): 2, (3, 'b'): 1,
        (4, 'a'): 1, (4, 'b'): 2,
    })
    mc, multc, Pc, lidc, _, mdc = d_circ.syntactic_monoid()
    Kc_words = []
    cur = [""]
    for _ in range(6):
        nxt = [w + ch for w in cur for ch in mdc.alphabet]
        for w in nxt:
            if mdc.accepts_word(w):
                Kc_words.append(w)
        cur = nxt

    ch_handles = ["", "a", "b", "aa", "ab"]
    checked_circ = 0
    for a in ch_handles:
        for b in ch_handles:
            for g in ch_handles:
                for d in ch_handles:
                    mon_ok = respects_circular(
                        (phi(a, multc, lidc), phi(b, multc, lidc), phi(g, multc, lidc), phi(d, multc, lidc)),
                        mc, multc, Pc,
                    )
                    bf_ok = True
                    for u in Kc_words:
                        if len(u) >= len(b) + len(a) and u.startswith(b) and u.endswith(a):
                            for v in Kc_words:
                                if len(v) >= len(g) + len(d) and v.startswith(g) and v.endswith(d):
                                    if not mdc.accepts_word(u + v):
                                        bf_ok = False
                                        break
                        if not bf_ok:
                            break
                    assert mon_ok == bf_ok
                    checked_circ += 1
    print(f"[PASS] Check 1 (Lemma 2 exact criterion): {checked_flat} flat + {checked_circ} circular rules matched brute force.")


# =========================================================================
# Check 2: Lemma 3 One-Step Decision Procedures + Separating Example K19'
# =========================================================================

def decide_flat_at_bound(dfa, max_B):
    m, mult, P, lid, _, md = dfa.syntactic_monoid()
    assert 0 not in P
    words = [""]
    for L in range(1, max_B + 1):
        words.extend([w + ch for w in words if len(w) == L - 1 for ch in md.alphabet])
    by_phi = {}
    for w in words:
        by_phi.setdefault(phi(w, mult, lid), []).append(w)
    nonvac = []
    for a in by_phi:
        for b in by_phi:
            ab = mult[a][b]
            if not any(mult[mult[p1][ab]][p2] in P for p1 in range(m) for p2 in range(m)):
                continue
            for g in by_phi:
                for d in by_phi:
                    if not any(mult[mult[g][p3]][d] in P for p3 in range(m)):
                        continue
                    if respects_flat((a, b, g, d), m, mult, P):
                        nonvac.append((a, b, g, d))
    uncov = md
    for (a, b, g, d) in nonvac:
        for wa in by_phi[a]:
            for wb in by_phi[b]:
                for wg in by_phi[g]:
                    for wd in by_phi[d]:
                        rdfa = flat_rule_nfa(md, (wa, wb, wg, wd)).to_dfa().minimize()
                        uncov = dfa_difference(uncov, rdfa).minimize()
    return dfa_is_finite(uncov)


def decide_circ_at_bound(dfa, max_B):
    m, mult, P, lid, _, md = dfa.syntactic_monoid()
    assert 0 not in P
    for x in range(m):
        for y in range(m):
            assert (mult[x][y] in P) == (mult[y][x] in P)
    words = [""]
    for L in range(1, max_B + 1):
        words.extend([w + ch for w in words if len(w) == L - 1 for ch in md.alphabet])
    by_phi = {}
    for w in words:
        by_phi.setdefault(phi(w, mult, lid), []).append(w)
    nonvac = []
    for a in by_phi:
        for b in by_phi:
            if not any(mult[mult[b][p1]][a] in P for p1 in range(m)):
                continue
            for g in by_phi:
                for d in by_phi:
                    if not any(mult[mult[g][p2]][d] in P for p2 in range(m)):
                        continue
                    if respects_circular((a, b, g, d), m, mult, P):
                        nonvac.append((a, b, g, d))
    uncov = md
    for (a, b, g, d) in nonvac:
        for wa in by_phi[a]:
            for wb in by_phi[b]:
                for wg in by_phi[g]:
                    for wd in by_phi[d]:
                        rdfa = circular_rule_nfa(md, (wa, wb, wg, wd)).to_dfa().minimize()
                        uncov = dfa_difference(uncov, rdfa).minimize()
    return dfa_is_finite(uncov)


def verify_lemma3_and_examples():
    # Flat examples
    d_ac = DFA(('a', 'c'), [0, 1, 2], 0, {1}, {
        (0, 'a'): 0, (0, 'c'): 1, (1, 'a'): 2, (1, 'c'): 2, (2, 'a'): 2, (2, 'c'): 2,
    })
    assert not decide_flat_at_bound(d_ac, 2)

    d_abpc = DFA(('a', 'b', 'c'), [0, 1, 2, 3, 4, 5], 0, {3, 4}, {
        (0, 'a'): 1, (0, 'b'): 4, (0, 'c'): 5,
        (1, 'a'): 5, (1, 'b'): 2, (1, 'c'): 5,
        (2, 'a'): 5, (2, 'b'): 2, (2, 'c'): 3,
        (3, 'a'): 5, (3, 'b'): 5, (3, 'c'): 5,
        (4, 'a'): 5, (4, 'b'): 5, (4, 'c'): 5,
        (5, 'a'): 5, (5, 'b'): 5, (5, 'c'): 5,
    })
    assert decide_flat_at_bound(d_abpc, 1)

    d_aa = DFA(('a',), [0, 1, 2], 0, {2}, {(0, 'a'): 1, (1, 'a'): 2, (2, 'a'): 1})
    assert decide_flat_at_bound(d_aa, 0)

    d_odd = DFA(('a',), [0, 1], 0, {1}, {(0, 'a'): 1, (1, 'a'): 0})
    assert not decide_flat_at_bound(d_odd, 3)

    # Circular examples (including 1510.01574 L666 and L807)
    assert not decide_circ_at_bound(d_odd, 3)

    d_23 = DFA(('a',), list(range(7)), 0, {2, 3, 4, 6}, {
        (0, 'a'): 1, (1, 'a'): 2, (2, 'a'): 3, (3, 'a'): 4, (4, 'a'): 5, (5, 'a'): 6, (6, 'a'): 1,
    })
    assert not decide_circ_at_bound(d_23, 3)

    d_ev = DFA(('a', 'b'), [0, 1, 2, 3, 4], 0, {4}, {
        (0, 'a'): 1, (0, 'b'): 2, (1, 'a'): 4, (1, 'b'): 3,
        (2, 'a'): 3, (2, 'b'): 4, (3, 'a'): 2, (3, 'b'): 1,
        (4, 'a'): 1, (4, 'b'): 2,
    })
    assert decide_circ_at_bound(d_ev, 0)

    # Separating example K19' = s d^2+ a (bb)+ c U s d a b+ c U {d, b}
    alpha19 = ('s', 'd', 'a', 'b', 'c')
    trans19 = {(q, ch): 12 for q in range(13) for ch in alpha19}
    trans19[(0, 's')] = 1
    trans19[(0, 'd')] = 11
    trans19[(0, 'b')] = 11
    trans19[(1, 'd')] = 2
    trans19[(2, 'd')] = 3
    trans19[(2, 'a')] = 4
    trans19[(3, 'd')] = 3
    trans19[(3, 'a')] = 7
    trans19[(4, 'b')] = 5
    trans19[(5, 'b')] = 5
    trans19[(5, 'c')] = 6
    trans19[(7, 'b')] = 8
    trans19[(8, 'b')] = 9
    trans19[(9, 'b')] = 8
    trans19[(9, 'c')] = 10
    d_k19 = DFA(alpha19, range(13), 0, {6, 10, 11}, trans19)
    m19, mult19, P19, lid19, _, _ = d_k19.syntactic_monoid()
    # (sda, eps; b, eps) respects K19'; (d, a b^(2k) c; d, eps) respects K19'; (d, a b^(2k); d, eps) fails!
    assert respects_flat(tuple(phi(w, mult19, lid19) for w in ("sda", "", "b", "")), m19, mult19, P19)
    for k in range(1, 5):
        r_ok = tuple(phi(w, mult19, lid19) for w in ("d", "a" + "b" * (2 * k) + "c", "d", ""))
        r_no = tuple(phi(w, mult19, lid19) for w in ("d", "a" + "b" * (2 * k), "d", ""))
        assert respects_flat(r_ok, m19, mult19, P19)
        assert not respects_flat(r_no, m19, mult19, P19)
    print("[PASS] Check 2 (Lemma 3 & K19' separating example): 8 classic/adversarial languages verified.")


# =========================================================================
# Check 3: Lemma 4 Two-Level Syntactic Profile Monoid Homomorphisms
# =========================================================================

def make_psi_funcs(mult, lid, max_r):
    def psi1(w):
        n = len(w)
        ph = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            x = 0
            ph[i][i] = x
            for j in range(i, n):
                x = mult[x][lid[w[j]]]
                ph[i][j + 1] = x
        prev = [{(ph[0][j],)} for j in range(n + 1)]
        res = [frozenset(prev[n])]
        for _ in range(1, max_r + 1):
            curr = [set() for _ in range(n + 1)]
            for j in range(n + 1):
                for k in range(j + 1):
                    tail = ph[k][j]
                    for tup in prev[k]:
                        curr[j].add(tup + (tail,))
            prev = curr
            res.append(frozenset(prev[n]))
        return tuple(res)

    def psi1_mul(A, B):
        out = []
        for r in range(max_r + 1):
            s = set()
            for k in range(r + 1):
                for ta in A[k]:
                    for tb in B[r - k]:
                        s.add(ta[:-1] + (mult[ta[-1]][tb[0]],) + tb[1:])
            out.append(frozenset(s))
        return tuple(out)

    def psi2(w):
        p1 = psi1(w)
        pairs = frozenset((psi1(w[:k]), psi1(w[k:])) for k in range(len(w) + 1))
        return (p1, pairs)

    def psi2_mul(X, Y):
        p1x, pairsx = X
        p1y, pairsy = Y
        p1 = psi1_mul(p1x, p1y)
        pairs = set()
        for a, b in pairsx:
            pairs.add((a, psi1_mul(b, p1y)))
        for c, d in pairsy:
            pairs.add((psi1_mul(p1x, c), d))
        return (p1, frozenset(pairs))

    return psi1, psi1_mul, psi2, psi2_mul


def verify_lemma4_homomorphisms():
    # Non-commutative m=3 monoid ({a,b}* b)
    d3 = DFA(('a', 'b'), [0, 1], 0, {1}, {(0, 'a'): 0, (0, 'b'): 1, (1, 'a'): 0, (1, 'b'): 1})
    m3, mult3, _, lid3, _, _ = d3.syntactic_monoid()
    assert m3 == 3
    psi1, psi1_mul, psi2, psi2_mul = make_psi_funcs(mult3, lid3, 6)
    words3 = ["", "a", "b", "aa", "ab", "ba", "bb", "aba", "bab", "abba", "baab"]
    for u in words3:
        for v in words3:
            assert psi1(u + v) == psi1_mul(psi1(u), psi1(v))
            assert psi2(u + v) == psi2_mul(psi2(u), psi2(v))

    # 9-element monoid (ab+c U {b}) with max_r=3
    d9 = DFA(('a', 'b', 'c'), [0, 1, 2, 3, 4, 5], 0, {3, 4}, {
        (0, 'a'): 1, (0, 'b'): 4, (0, 'c'): 5,
        (1, 'a'): 5, (1, 'b'): 2, (1, 'c'): 5,
        (2, 'a'): 5, (2, 'b'): 2, (2, 'c'): 3,
        (3, 'a'): 5, (3, 'b'): 5, (3, 'c'): 5,
        (4, 'a'): 5, (4, 'b'): 5, (4, 'c'): 5,
        (5, 'a'): 5, (5, 'b'): 5, (5, 'c'): 5,
    })
    m9, mult9, _, lid9, _, _ = d9.syntactic_monoid()
    assert m9 == 9
    p1_9, p1m_9, p2_9, p2m_9 = make_psi_funcs(mult9, lid9, 2)
    words9 = ["", "a", "b", "c", "ab", "bc", "abc", "abb", "abbc", "bac", "cba"]
    for u in words9:
        for v in words9:
            assert p1_9(u + v) == p1m_9(p1_9(u), p1_9(v))
            assert p2_9(u + v) == p2m_9(p2_9(u), p2_9(v))
    print("[PASS] Check 3 (Lemma 4 Psi_1 & Psi_2 homomorphisms): 242 non-commutative word pairs verified.")


# =========================================================================
# Check 4: Lemma 5 Elementary Multicolor Ramsey Recurrence & Bound
# =========================================================================

def verify_lemma5_ramsey():
    # Verify multinomial Pascal identity & strict pigeonhole bound for c=2,3,4
    for c in (2, 3, 4):
        # Verify at k = (6, ..., 6)
        ks = [6] * c
        n = imultinomial([k - 1 for k in ks])
        assert n <= ipow(c, 5 * c)
        # Verify Pascal recurrence at sample tuples with all k_i >= 2
        for k_tup in ([2] * c, [3] * c, [2, 3] + [2] * (c - 2), [4, 5] + [3] * (c - 2)):
            S = sum(k - 1 for k in k_tup)
            n_val = imultinomial([k - 1 for k in k_tup])
            n_sub = []
            for i in range(c):
                sub = [k_tup[j] - 1 - (1 if j == i else 0) for j in range(c)]
                n_sub.append(imultinomial(sub))
            assert sum(n_sub) == n_val
            assert n_val - 1 > sum(x - 1 for x in n_sub)
    # Check sum_{r=0}^6 m^(r+1) <= 7 m^7 for m = 1..20
    for m in range(1, 21):
        s_val = sum(ipow(m, r + 1) for r in range(7))
        assert s_val <= 7 * ipow(m, 7)
    print("[PASS] Check 4 (Lemma 5 multicolor Ramsey & multinomial bounds): exact integer identities verified.")


# =========================================================================
# Check 5: Lemma 6 Linear and Circular Pumping Algorithms
# =========================================================================

def linear_pumping_algorithm(w, p, q, s, j):
    E = p + q + s
    ell = len(E)
    half_j = j // 2
    pq_half = p + q * half_j
    qs_half = q * half_j + s
    z = w
    steps = []
    while True:
        found = -1
        for k in range(len(z) - ell + 1):
            if z[k:k + ell] == E:
                cond_a = k + len(pq_half) <= len(z) and z[k:k + len(pq_half)] == pq_half
                cond_b = k + ell - len(qs_half) >= 0 and z[k + ell - len(qs_half):k + ell] == qs_half
                if not cond_a and not cond_b:
                    found = k
                    break
        if found == -1:
            break
        nz = z[:found] + p + q * j + s + z[found + ell:]
        steps.append((found, z, nz))
        z = nz
    for k in range(len(z) - ell + 1):
        if z[k:k + ell] == E:
            cond_a = k + len(pq_half) <= len(z) and z[k:k + len(pq_half)] == pq_half
            cond_b = k + ell - len(qs_half) >= 0 and z[k + ell - len(qs_half):k + ell] == qs_half
            assert cond_a or cond_b
    return z, steps


def circ_slice(z, start, length):
    n = len(z)
    start %= n
    if start + length <= n:
        return z[start:start + length]
    return z[start:] + z[:start + length - n]


def circular_pumping_algorithm(w, p, q, s, j):
    E = p + q + s
    ell = len(E)
    half_j = j // 2
    pq_half = p + q * half_j
    qs_half = q * half_j + s
    z = w
    steps = []
    while True:
        n = len(z)
        found = -1
        for k in range(n):
            if circ_slice(z, k, ell) == E:
                cond_a = len(pq_half) <= n and circ_slice(z, k, len(pq_half)) == pq_half
                cond_b = len(qs_half) <= n and circ_slice(z, k + ell - len(qs_half), len(qs_half)) == qs_half
                if not cond_a and not cond_b:
                    found = k
                    break
        if found == -1:
            break
        rot = circ_slice(z, found, n)
        assert rot[:ell] == E
        nz = p + q * j + s + rot[ell:]
        steps.append((found, z, nz))
        z = nz
    n = len(z)
    for k in range(n):
        if circ_slice(z, k, ell) == E:
            cond_a = len(pq_half) <= n and circ_slice(z, k, len(pq_half)) == pq_half
            cond_b = len(qs_half) <= n and circ_slice(z, k + ell - len(qs_half), len(qs_half)) == qs_half
            assert cond_a or cond_b
    return z, steps


def verify_lemma6_pumping():
    cases = [
        ("ababa", "a", "b", "a"),
        ("ababababab", "ab", "ab", "ab"),
        ("aabbabaababa", "a", "ab", "a"),
        ("bbbbb", "b", "b", "b"),
        ("abcabcabc", "a", "bc", "a"),
        ("cababababac", "ab", "ba", "ab"),
        ("aaabaaaabaaa", "aa", "ab", "aa"),
        ("xyzabababxyzab", "a", "ba", "b"),
        ("abababababab", "ab", "abab", "ab"),
        ("baababaabaab", "ba", "ab", "aa"),
        ("cccabcccabcc", "cc", "cab", "cc"),
        ("ababacababac", "a", "baba", "c"),
    ]
    for w, p, q, s in cases:
        j = 2 * len(w) + 2 * len(p + q + s) + 22
        if j % 2 == 1:
            j += 1
        linear_pumping_algorithm(w, p, q, s, j)
        circular_pumping_algorithm(w, p, q, s, j)
    print(f"[PASS] Check 5 (Lemma 6 linear & circular pumping): {len(cases)} adversarial periodic/overlapping cases verified.")


# =========================================================================
# Check 6: Lemma 7 Handle-Elimination (Flat & Circular, ALL Subcases)
# =========================================================================

def verify_lemma7_elimination():
    d_flat = DFA(('a', 'b'), [0, 1], 0, {1}, {(0, 'a'): 0, (0, 'b'): 1, (1, 'a'): 0, (1, 'b'): 1})
    m, mult, P, lid, _, md = d_flat.syntactic_monoid()

    # Flat Case 1(B) & Case 3(B)
    d1_B, p_B, q_B, s_B, d2_B = "b", "ab", "ab", "bb", "a"
    assert phi(p_B, mult, lid) == phi(p_B + q_B, mult, lid)
    assert phi(s_B, mult, lid) == phi(q_B + s_B, mult, lid)
    mu_B = d1_B + p_B + q_B + s_B + d2_B
    j_B = 20 * (len(mu_B) + len(p_B + q_B + s_B) + 5)
    if j_B % 2 == 1:
        j_B += 1
    d1pq = d1_B + p_B + q_B
    ell = len(d1pq) // len(q_B)
    r_rem = len(d1pq) % len(q_B)
    q2 = q_B[len(q_B) - r_rem:] if r_rem > 0 else ""
    q1 = q_B[:len(q_B) - r_rem]
    assert q1 + q2 == q_B and q2 + q_B * ell == d1pq and ell >= 1
    prefix_needed = (q_B * (j_B // 2))[:-len(d1pq)]

    # Flat Case 1(B): alpha = mu_B
    x, beta, gamma, delta, z, y = "b" + prefix_needed, "b", "a", "b", "ab", "b"
    u, v = x + mu_B + beta + y, gamma + z + delta
    tw = x + mu_B + v + beta + y
    assert md.accepts_word(u) and md.accepts_word(v)
    alpha_p = q2 + s_B + d2_B
    x_p = x + q2 + q_B * (ell - 1) + q1
    assert len(alpha_p) < len(mu_B) and phi(alpha_p, mult, lid) == phi(mu_B, mult, lid)
    assert x_p + alpha_p + v + beta + y == tw

    # Flat Case 3(B): gamma = mu_B
    x2, alpha2 = "b" + prefix_needed[:-2], prefix_needed[-2:]
    u2, v2 = x2 + alpha2 + beta + y, mu_B + z + delta
    tw2 = x2 + alpha2 + v2 + beta + y
    M2 = (j_B // 2) - ell - 1
    xa = x2 + alpha2
    assert xa.endswith(q_B * M2 + q1)
    x_pp = xa[:-len(q_B * M2 + q1)]
    gamma2_p = q2 + q_B * (ell - 1) + s_B + d2_B
    v2_p = gamma2_p + z + delta
    xa_p = x_pp + q_B * (M2 + 1) + q1
    u2_p = xa_p + beta + y
    assert len(gamma2_p) < len(mu_B) and phi(gamma2_p, mult, lid) == phi(mu_B, mult, lid)
    assert md.accepts_word(u2_p) and md.accepts_word(v2_p) and xa_p.endswith(alpha2)
    assert xa_p + v2_p + beta + y == tw2

    # Flat Case 1(A1), Case 1(A2), and Case 3(A)
    d1_A, p_A, q_A, s_A, d2_A = "a", "bb", "ab", "ab", "a"
    assert phi(p_A, mult, lid) == phi(p_A + q_A, mult, lid)
    assert phi(s_A, mult, lid) == phi(q_A + s_A, mult, lid)
    mu_A = d1_A + p_A + q_A + s_A + d2_A
    E_A = p_A + q_A + s_A
    j_A = 20 * (len(mu_A) + len(E_A) + 5)
    if j_A % 2 == 1:
        j_A += 1
    qsd2 = q_A + s_A + d2_A
    ell1 = len(qsd2) // len(q_A)
    r1 = len(qsd2) % len(q_A)
    q1_A, q2_A = q_A[:r1], q_A[r1:]
    tail_q = (q_A * (j_A // 2))[len(qsd2):]
    alpha_A_p = d1_A + p_A + q_A * (ell1 - 1) + q1_A
    assert len(alpha_A_p) < len(mu_A) and phi(alpha_A_p, mult, lid) == phi(mu_A, mult, lid)

    # Case 3(A): gamma = mu_A
    z_3a = tail_q + "b"
    v_3a = mu_A + z_3a + "b"
    assert alpha_A_p + (q2_A + q1_A + z_3a) + "b" == v_3a

    # Case 1(A1): large v
    v_big = tail_q + "b"
    M0 = len(E_A) + len(mu_A) + 2
    assert len(v_big) >= len(q2_A) + M0 * len(q_A)
    u_A = "a" + mu_A + "b" + "b"
    tw_A1 = "a" + mu_A + v_big + "b" + "b"
    u_A_p = "a" + alpha_A_p + "b" + "b"
    v_A_p = q2_A + q1_A + v_big
    assert md.accepts_word(u_A_p) and md.accepts_word(v_A_p)
    assert v_A_p.startswith(v_big[:3]) and v_A_p.endswith(v_big[-2:])
    assert "a" + alpha_A_p + v_A_p + "b" + "b" == tw_A1

    # Case 1(A2): small v (both even and odd phase-mismatched lengths)
    for v_len in (1, 2, 3, 5):
        v_sm = tail_q[:v_len]
        if not v_sm.endswith('b'):
            continue
        rem_tail = tail_q[v_len:] + "b"
        beta_sm, y_sm = rem_tail[:4], rem_tail[4:]
        u_sm = "a" + mu_A + beta_sm + y_sm
        tw_A2 = "a" + mu_A + v_sm + beta_sm + y_sm
        qsd2v = qsd2 + v_sm
        ell1p = len(qsd2v) // len(q_A)
        r1p = len(qsd2v) % len(q_A)
        q1p, q2p = q_A[:r1p], q_A[r1p:]
        M_sm = (j_A // 2) - ell1p - 1
        by = beta_sm + y_sm
        assert by.startswith(q2p + q_A * M_sm)
        by_p = q2p + q_A * (M_sm + 1) + by[len(q2p + q_A * M_sm):]
        u_sm_p = "a" + alpha_A_p + by_p
        assert md.accepts_word(u_sm_p) and by_p.startswith(beta_sm)
        assert "a" + alpha_A_p + v_sm + by_p == tw_A2

    # Circular Case (A2°) with wrap-around conjugacy!
    d_circ = DFA(('a', 'b'), [0, 1, 2], 0, {2}, {
        (0, 'a'): 1, (0, 'b'): 2, (1, 'a'): 2, (1, 'b'): 1, (2, 'a'): 1, (2, 'b'): 2,
    })
    mc, multc, Pc, lidc, _, mdc = d_circ.syntactic_monoid()
    d1c, pc, qc, sc, d2c = "b", "aab", "aab", "aab", "a"
    muc = d1c + pc + qc + sc + d2c
    Ec = pc + qc + sc
    jc = 20 * (len(muc) + len(Ec) + 5)
    if jc % 2 == 1:
        jc += 1
    qsd2c = qc + sc + d2c
    ell1c = len(qsd2c) // len(qc)
    r1c = len(qsd2c) % len(qc)
    q1c, q2c = qc[:r1c], qc[r1c:]
    tail_qc = (qc * (jc // 2))[len(qsd2c):]
    v_c = tail_qc[:3]
    assert v_c == "aba" and mdc.accepts_word(v_c)
    bx = tail_qc[3:] + "bb"
    u_c = bx + muc
    beta_c = bx[:4]
    qsd2vc = qsd2c + v_c
    r1pc = len(qsd2vc) % len(qc)
    q2pc = qc[r1pc:]
    Mc = len(Ec) + len(muc) + 2
    assert bx.startswith(q2pc + qc * Mc) and len(q2pc + qc * Mc) < len(bx)
    bx_p = q2pc + qc * (Mc + 1) + bx[len(q2pc + qc * Mc):]
    alpha_c_p = d1c + pc + qc * (ell1c - 1) + q1c
    u_c_p = bx_p + alpha_c_p
    assert len(alpha_c_p) < len(muc) and phi(alpha_c_p, multc, lidc) == phi(muc, multc, lidc)
    assert mdc.accepts_word(u_c_p) and bx_p.startswith(beta_c)
    assert (u_c_p + v_c) in ((u_c + v_c) + (u_c + v_c))
    print("[PASS] Check 6 (Lemma 7 handle elimination): all Flat & Circular (B, A1, A2, 3A, 3B, A2°) cases verified.")


# =========================================================================
# Check 7: Lemma 8 Level-2 Pump-Down (Flat 12 Cases & Circular 8 Cases)
# =========================================================================

def find_factorization(s, target, mult, lid):
    r = len(target) - 1
    n = len(s)
    ph = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        x = 0
        ph[i][i] = x
        for j in range(i, n):
            x = mult[x][lid[s[j]]]
            ph[i][j + 1] = x
    memo = {}

    def dp(pos, idx):
        if idx == r:
            return (s[pos:],) if ph[pos][n] == target[idx] else None
        key = (pos, idx)
        if key in memo:
            return memo[key]
        for nxt in range(pos, n + 1):
            if ph[pos][nxt] == target[idx]:
                rest = dp(nxt, idx + 1)
                if rest is not None:
                    res = (s[pos:nxt],) + rest
                    memo[key] = res
                    return res
        memo[key] = None
        return None

    res = dp(0, 0)
    assert res is not None
    return res


def verify_lemma8_pumpdown():
    # Non-commutative m=3 monoid ({a, b}* b)
    d = DFA(('a', 'b'), [0, 1], 0, {1}, {(0, 'a'): 0, (0, 'b'): 1, (1, 'a'): 0, (1, 'b'): 1})
    m, mult, P, lid, _, _ = d.syntactic_monoid()
    assert m == 3
    psi1, _, psi2, _ = make_psi_funcs(mult, lid, 6)

    base = "ab" * 14  # verified Level-2 idempotent (len=28)
    p2_id = psi2(base)
    assert psi2(base + base) == p2_id
    e1 = base
    e2 = base + "a" + base
    e3 = base + "b" + base
    e4 = base + "ba" + base
    e5 = base + "aa" + base
    for ei in (e1, e2, e3, e4, e5):
        assert psi2(ei) == p2_id

    E = e1 + e2 + e3 + e4 + e5
    mu_len = len(E) + 2
    j = 5
    F = e1 + e2 + e3 * j + e4 + e5
    e12 = len(e1) + len(e2)
    e45 = len(e4) + len(e5)
    e2_splits = {(psi1(e2[:k]), psi1(e2[k:])): (e2[:k], e2[k:]) for k in range(len(e2) + 1)}
    e4_splits = {(psi1(e4[:k]), psi1(e4[k:])): (e4[:k], e4[k:]) for k in range(len(e4) + 1)}

    def transform_LR(L_end, R_start):
        if len(L_end) <= e12:
            tL_end, L_mid = L_end, (e1 + e2)[len(L_end):]
        else:
            r1 = (len(L_end) - e12) % len(e3)
            u1, u2 = e2_splits[(psi1(e3[:r1]), psi1(e3[r1:]))]
            tL_end, L_mid = e1 + u1, u2
            assert len(tL_end) < len(L_end)
        if len(R_start) <= e45:
            tR_start, R_mid = R_start, (e4 + e5)[:e45 - len(R_start)]
        else:
            r2 = (len(R_start) - e45) % len(e3)
            w1, w2 = e4_splits[(psi1(e3[:len(e3) - r2]), psi1(e3[len(e3) - r2:]))]
            tR_start, R_mid = w2 + e5, w1
            assert len(tR_start) < len(R_start)
        tM_mid = L_mid + e3 + R_mid
        assert tL_end + tM_mid + tR_start == E
        return tL_end, tM_mid, tR_start

    # --- Part A: Flat Pump-Down (12 adversarial 6-cut configurations) ---
    A_str, B_str = "baab", "abba"
    w_t = A_str + F + B_str
    w_prev = A_str + E + B_str
    a_F, b_F = len(A_str), len(A_str) + len(F)
    H = {1, 2, 4, 5}
    flat_cut_sets = [
        [a_F + 2, a_F + 5, a_F + 10, a_F + 20, a_F + 25, a_F + 30],
        [a_F, a_F, a_F, a_F + 15, a_F + 15, a_F + 25],
        [a_F - 2, a_F + 5, a_F + 10, b_F - 15, b_F - 10, b_F + 2],
        [a_F - 2, a_F + e12 + 5, a_F + e12 + 12, b_F - e45 - 12, b_F - e45 - 5, b_F + 2],
        [a_F - 2, a_F + e12 + len(e3), a_F + e12 + len(e3) + 3, b_F - e45 - len(e3) - 3, b_F - e45 - len(e3), b_F + 2],
        [0, a_F - 3, a_F + e12 + 7, b_F - 6, b_F + 2, len(w_t)],
        [a_F - 2, a_F + 4, a_F + 4, b_F - e45 - 6, b_F - e45 - 6, b_F + 2],
        [a_F + 10, a_F + 15, a_F + 20, a_F + 30, a_F + 35, a_F + 40],
        [0, 1, 2, len(w_t) - 2, len(w_t) - 1, len(w_t)],
        [a_F - 3, a_F, a_F + 5, b_F - 5, b_F, b_F + 3],
        [a_F - 1, a_F + e12 + len(e3), a_F + e12 + len(e3), a_F + e12 + len(e3) + 5, a_F + e12 + len(e3) + 5, a_F + e12 + len(e3) + 8],
        [a_F - 2, a_F + e12 + 9, a_F + e12 + 12, b_F - 8, b_F + 1, b_F + 3],
    ]
    for cuts in flat_cut_sets:
        ps = [0] + cuts + [len(w_t)]
        Bs = [w_t[ps[k]:ps[k + 1]] for k in range(7)]
        for k in H:
            assert len(Bs[k]) < mu_len
        k_L = next((k for k in H if ps[k] < a_F < ps[k + 1]), None)
        k_R = next((k for k in H if ps[k] < b_F < ps[k + 1]), None)
        L_end, a_mid = (w_t[a_F:ps[k_L + 1]], ps[k_L + 1]) if k_L is not None else ("", a_F)
        R_start, b_mid = (w_t[ps[k_R]:b_F], ps[k_R]) if k_R is not None else ("", b_F)
        tL_end, tM_mid, tR_start = transform_LR(L_end, R_start)
        k_min = min(k for k in range(7) if ps[k + 1] > a_mid)
        k_max = max(k for k in range(7) if ps[k] < b_mid)
        qs = [min(max(ps[s], a_mid), b_mid) for s in range(8)]
        cs = [w_t[qs[k]:qs[k + 1]] for k in range(7)]
        target = tuple(phi(cs[k], mult, lid) for k in range(k_min, k_max + 1))
        new_cs = find_factorization(tM_mid, target, mult, lid)
        new_Bs = []
        for k in range(7):
            if k < k_min:
                new_Bs.append((w_t[ps[k]:a_F] + tL_end) if k == k_L else Bs[k])
            elif k > k_max:
                new_Bs.append((tR_start + w_t[b_F:ps[k + 1]]) if k == k_R else Bs[k])
            else:
                B_left = w_t[min(ps[k], a_mid):min(ps[k + 1], a_mid)]
                B_right = w_t[max(ps[k], b_mid):max(ps[k + 1], b_mid)]
                if k in H:
                    assert B_left == "" and B_right == ""
                new_Bs.append(B_left + new_cs[k - k_min] + B_right)
        assert "".join(new_Bs) == w_prev
        for k in range(7):
            assert phi(new_Bs[k], mult, lid) == phi(Bs[k], mult, lid)
        for k in H:
            assert len(new_Bs[k]) < mu_len

    # --- Part B: Circular Pump-Down (8 adversarial cyclic configurations) ---
    # W_t = F + G with |G| > mu_len!
    G_str = ("ab" * (mu_len // 2 + 5))
    assert len(G_str) > mu_len
    W_t = F + G_str
    W_prev = E + G_str
    nW = len(W_t)
    bF = len(F)
    # 6 cyclic blocks: C_0=beta, C_1=x, C_2=alpha, C_3=gamma, C_4=y, C_5=delta; handles = {0, 2, 3, 5}
    H_circ = {0, 2, 3, 5}

    # Test 4 Zero-in-Handle configurations (C_0=beta straddles 0 with L1/L2 x R1/R2)
    zih_cases = [
        # (a_suf_len, L_end_len, x_len, alpha_len, gamma_len, y_end_pos_in_Wt, delta_len)
        # Note: C_0 wraps [nW - a_suf_len : nW] + [0 : L_end_len]; C_1..C_5 partition [L_end_len : nW - a_suf_len]
        (5, 8, 12, 6, 4, bF - 10, 15),                          # L1, R1 (delta straddles bF)
        (4, e12 + 7, 15, 5, 5, bF - e45 - 8, e45 + 12),         # L2, R2 (delta straddles bF into e3^j)
        (6, e12 + len(e3), 10, 4, 0, bF - 5, 2),                # L2 (q1=""), No-Straddle-R (delta inside F)
        (3, 6, 8, 5, 5, bF - e45 - len(e3), e45 + len(e3) + 4), # L1, R2 (q2'="")
    ]
    for a_suf_len, L_end_len, x_len, a_len, g_len, d_start, d_len in zih_cases:
        a_suf = W_t[nW - a_suf_len:]
        L_end = W_t[:L_end_len]
        C0 = a_suf + L_end
        # Partition [L_end_len : nW - a_suf_len] into 5 blocks: C1=x, C2=alpha, C3=gamma, C4=y, C5=delta...
        # Here let's place C1, C2, C3, C4, C5 in order:
        p0 = L_end_len
        p1 = p0 + x_len
        p2 = p1 + a_len
        p3 = p2 + g_len
        p4 = d_start
        p5 = nW - a_suf_len
        # Wait: ensure C5 = delta has length d_len < mu_len (so put extra tail into C4=y or C5=delta ending at p5?
        # Wait: in cyclic order (C0=beta, C1=x, C2=alpha, C3=gamma, C4=y, C5=delta), C5 ends at p5 = nW - a_suf_len!
        # To make C5 straddle bF with |C5| < mu_len, we need C5 to be adjacent to C0? Wait: C5 is followed by C0, so
        # if C5 straddles bF and ends at nW - a_suf_len, C5 would span all of G_rem (too long!).
        # Instead, let C2=alpha or C3=gamma straddle bF, and let C4=y cover G_rem!!
        # Let's place C1=x, C2=alpha, C3=gamma, C4=y (covers G_rem!), C5=delta (in G, right before C0)!
        p1 = d_start               # C1=x ends at d_start (inside F!)
        p2 = d_start + d_len       # C2=alpha straddles bF (length d_len < mu_len!)
        p3 = p2 + 4                # C3=gamma (in G)
        p4 = p5 - 5                # C4=y (covers rest of G!)
        # C5=delta = [p4:p5] (len 5)
        ps5 = [p0, p1, p2, p3, p4, p5]
        assert ps5 == sorted(ps5)
        Cs = [C0] + [W_t[ps5[i]:ps5[i + 1]] for i in range(5)]
        for idx in H_circ:
            assert len(Cs[idx]) < mu_len
        # Handle indices in the 5 linear blocks (idx 0..4 correspond to C1..C5): handles are {1, 2, 4} (C2, C3, C5)
        H5 = {1, 2, 4}
        k_R = next((k for k in H5 if ps5[k] < bF < ps5[k + 1]), None)
        R_start, b_mid = (W_t[ps5[k_R]:bF], ps5[k_R]) if k_R is not None else ("", bF)
        a_mid = L_end_len
        tL_end, tM_mid, tR_start = transform_LR(L_end, R_start)
        k_min = min(k for k in range(5) if ps5[k + 1] > a_mid)
        k_max = max(k for k in range(5) if ps5[k] < b_mid)
        qs5 = [min(max(ps5[s], a_mid), b_mid) for s in range(6)]
        cs5 = [W_t[qs5[k]:qs5[k + 1]] for k in range(5)]
        target = tuple(phi(cs5[k], mult, lid) for k in range(k_min, k_max + 1))
        new_cs = find_factorization(tM_mid, target, mult, lid)
        new_C_rest = []
        for k in range(5):
            if k < k_min:
                new_C_rest.append(Cs[k + 1])
            elif k > k_max:
                new_C_rest.append((tR_start + W_t[bF:ps5[k + 1]]) if k == k_R else Cs[k + 1])
            else:
                Bl = W_t[min(ps5[k], a_mid):min(ps5[k + 1], a_mid)]
                Br = W_t[max(ps5[k], b_mid):max(ps5[k + 1], b_mid)]
                if k in H5:
                    assert Bl == "" and Br == ""
                new_C_rest.append(Bl + new_cs[k - k_min] + Br)
        new_Cs = [a_suf + tL_end] + new_C_rest
        for idx in range(6):
            assert phi(new_Cs[idx], mult, lid) == phi(Cs[idx], mult, lid)
        for idx in H_circ:
            assert len(new_Cs[idx]) < mu_len
        cyc_word = "".join(new_Cs)
        assert len(cyc_word) == len(W_prev) and cyc_word in (W_prev + W_prev)

    # Test 4 Zero-Not-in-Handle configurations (split non-handle x = B_6 + B_0 across 0!)
    # 7 linear blocks of W_t: B0=x_head, B1=alpha, B2=gamma, B3=y, B4=delta, B5=beta, B6=x_tail
    znih_cases = [
        [10, 15, 22, bF - 10, bF + 3, bF + 8],                         # R1 on delta
        [0, 5, 10, bF - e45 - 9, bF + 2, bF + 10],                     # R2 on delta, empty x_head
        [12, 18, 25, bF - 20, bF - 15, bF - 5],                        # No-Straddle-R (x_tail straddles bF!)
        [8, 8, 14, bF - e45 - len(e3), bF - e45 - len(e3), bF + 5],    # R2 (q2'="") on beta, empty alpha & delta
    ]
    for cuts in znih_cases:
        ps = [0] + cuts + [nW]
        Bs = [W_t[ps[k]:ps[k + 1]] for k in range(7)]
        for k in H:
            assert len(Bs[k]) < mu_len
        k_R = next((k for k in H if ps[k] < bF < ps[k + 1]), None)
        R_start, b_mid = (W_t[ps[k_R]:bF], ps[k_R]) if k_R is not None else ("", bF)
        tL_end, tM_mid, tR_start = transform_LR("", R_start)
        assert tL_end == ""
        a_mid = 0
        k_min = min(k for k in range(7) if ps[k + 1] > a_mid)
        k_max = max(k for k in range(7) if ps[k] < b_mid)
        qs = [min(max(ps[s], a_mid), b_mid) for s in range(8)]
        cs = [W_t[qs[k]:qs[k + 1]] for k in range(7)]
        target = tuple(phi(cs[k], mult, lid) for k in range(k_min, k_max + 1))
        new_cs = find_factorization(tM_mid, target, mult, lid)
        new_Bs = []
        for k in range(7):
            if k < k_min:
                new_Bs.append(Bs[k])
            elif k > k_max:
                new_Bs.append((tR_start + W_t[bF:ps[k + 1]]) if k == k_R else Bs[k])
            else:
                Bl = W_t[min(ps[k], a_mid):min(ps[k + 1], a_mid)]
                Br = W_t[max(ps[k], b_mid):max(ps[k + 1], b_mid)]
                if k in H:
                    assert Bl == "" and Br == ""
                new_Bs.append(Bl + new_cs[k - k_min] + Br)
        assert "".join(new_Bs) == W_prev
        for k in range(7):
            assert phi(new_Bs[k], mult, lid) == phi(Bs[k], mult, lid)
        # Reassembled non-handle x = B6 + B0 preserves phi(x)!
        assert phi(new_Bs[6] + new_Bs[0], mult, lid) == phi(Bs[6] + Bs[0], mult, lid)
        for k in H:
            assert len(new_Bs[k]) < mu_len

    print(
        f"[PASS] Check 7 (Lemma 8 Level-2 pump-down): {len(flat_cut_sets)} flat + "
        f"{len(zih_cases) + len(znih_cases)} circular adversarial configurations verified."
    )


if __name__ == "__main__":
    verify_lemma2_bruteforce()
    verify_lemma3_and_examples()
    verify_lemma4_homomorphisms()
    verify_lemma5_ramsey()
    verify_lemma6_pumping()
    verify_lemma7_elimination()
    verify_lemma8_pumpdown()
    print("ALL CHECKS PASSED (100% exact, zero floats, pure stdlib).")
