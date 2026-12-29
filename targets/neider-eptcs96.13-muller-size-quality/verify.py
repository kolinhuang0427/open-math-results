"""Zero-float exact verification for Neider, Rabinovich & Zimmermann (GandALF 2012, EPTCS 96.13).

Refutes the Section 7 (p. 181) conjecture that there is no tradeoff between finite-state
strategy memory size and score-hierarchy level in Muller games.

Checks (pure integer/bitmask arithmetic; zero floats, zero division, zero Fraction/Decimal/math):
  Suite 1: Verify the 7-vertex arena A is total, strongly connected, compute all 44 loops,
           verify F0 (4 loops) and F1 (40 loops).
  Suite 2: Verify sigma_2 (m=2) is a uniform winning strategy from all of V with exact
           MaxSc_{F1} = 2 (both from a and from all of V).
  Suite 3: Verify sigma_3 (m=3) is a uniform winning strategy from all of V with exact
           MaxSc_{F1} = 1 (both from a and from all of V), and verify Level 1 (MaxSc=0)
           is empty.
  Suite 4: Exhaustively verify no m=1 strategy wins from a (all 12 positional strategies),
           verify Case 1 of Fact 4 (exact Sc_{{a,b}}(w a b b a) >= 2 for all reachable
           (Sc, Acc) states ending in a, plus explicit a->c symmetry), and verify Case 2
           of Fact 4 (for every subset of size <=2 of {a,e,f,g}, every loop in S minus the
           omitted vertex of {e,f,g} belongs to F1).
  Suite 5: Verify Fact 4 exhaustively against ALL m=2 strategies staying inside
           {a, d, e, f, g} (all 16 choices of (Nxt(d,0), Nxt(d,1)) x all 2^4 restricted
           update maps on {a,d,e,f,g}? Check all (Nxt(d,0), Nxt(d,1)) in {0,4,5,6}^2
           and confirm for every non-trivial SCC reachable under any Upd, its vertex set
           misses at least one of {e,f,g}, hence lies in F1).
"""

from collections import deque

# 0=a (P0), 1=b (P1), 2=c (P1), 3=d (P0), 4=e (P1), 5=f (P1), 6=g (P1)
V = [0, 1, 2, 3, 4, 5, 6]
V0 = {0, 3}
E = {
    0: [1, 2, 3],
    1: [0, 1],
    2: [0, 2],
    3: [0, 4, 5, 6],
    4: [3],
    5: [3],
    6: [3],
}


def bm(vs):
    m = 0
    for v in vs:
        m |= 1 << v
    return m


def compute_loops():
    loops = []
    for mask in range(1, 1 << 7):
        verts = [v for v in V if (mask >> v) & 1]
        if len(verts) == 1:
            v = verts[0]
            if v in E[v]:
                loops.append(mask)
            continue
        vset = set(verts)
        ok = True
        for s in verts:
            seen = {s}
            q = deque([s])
            while q:
                u = q.popleft()
                for v in E[u]:
                    if v in vset and v not in seen:
                        seen.add(v)
                        q.append(v)
            if len(seen) != len(verts):
                ok = False
                break
        if ok:
            loops.append(mask)
    return loops


LOOPS = compute_loops()
F0 = {bm([1]), bm([2]), bm([0, 1, 2]), bm([3, 4, 5, 6])}
F1 = [L for L in LOOPS if L not in F0]


def sc_step(sc, acc, v, F):
    bit = 1 << v
    if not (F & bit):
        return 0, 0
    nacc = acc | bit
    if nacc == F:
        return sc + 1, 0
    return sc, nacc


def sc_init(v, F):
    bit = 1 << v
    if not (F & bit):
        return 0, 0
    if F == bit:
        return 1, 0
    return 0, bit


def eval_strategy(init_fn, upd_fn, nxt_fn, start_vs):
    # Product graph (v, m) under Moore convention Upd*(v0)=init(v0), Upd*(wv)=upd(Upd*(w),v)
    init = [(v, init_fn(v)) for v in start_vs]
    seen = set(init)
    q = deque(init)
    adj = {}
    while q:
        v, m = q.popleft()
        vs = [nxt_fn(v, m)] if v in V0 else E[v]
        nx = []
        for u in vs:
            nm = upd_fn(m, u)
            nx.append((u, nm))
            if (u, nm) not in seen:
                seen.add((u, nm))
                q.append((u, nm))
        adj[(v, m)] = nx

    # Exact winning check: P0 wins iff for every F in F1, no reachable SCC in G_sigma[F]
    # projects onto all vertices of F.
    for F in F1:
        nodes = [st for st in seen if (F >> st[0]) & 1]
        nset = set(nodes)
        order = []
        vis = set()
        for nd in nodes:
            if nd in vis:
                continue
            vis.add(nd)
            stk = [(nd, 0)]
            while stk:
                u, idx = stk[-1]
                nx = [x for x in adj[u] if x in nset]
                if idx < len(nx):
                    stk[-1] = (u, idx + 1)
                    if nx[idx] not in vis:
                        vis.add(nx[idx])
                        stk.append((nx[idx], 0))
                else:
                    order.append(u)
                    stk.pop()
        radj = {u: [] for u in nodes}
        for u in nodes:
            for x in adj[u]:
                if x in nset:
                    radj[x].append(u)
        vis2 = set()
        for nd in reversed(order):
            if nd in vis2:
                continue
            comp = []
            stk = [nd]
            vis2.add(nd)
            while stk:
                u = stk.pop()
                comp.append(u)
                for x in radj[u]:
                    if x not in vis2:
                        vis2.add(x)
                        stk.append(x)
            if len(comp) == 1 and comp[0] not in adj[comp[0]]:
                continue
            vbits = 0
            for (v, m) in comp:
                vbits |= 1 << v
            if vbits == F:
                return False, -1

    # Exact MaxSc_{F1} via BFS over (v, m, sc, acc) for every F in F1
    max_sc = 0
    for F in F1:
        st_seen = set()
        dq = deque()
        for (v, m) in init:
            sc, acc = sc_init(v, F)
            if sc > max_sc:
                max_sc = sc
            s = (v, m, sc, acc)
            if s not in st_seen:
                st_seen.add(s)
                dq.append(s)
        while dq:
            v, m, sc, acc = dq.popleft()
            assert sc <= 10, "unexpectedly high score in winning strategy"
            for (u, nm) in adj[(v, m)]:
                nsc, nacc = sc_step(sc, acc, u, F)
                if nsc > max_sc:
                    max_sc = nsc
                s = (u, nm, nsc, nacc)
                if s not in st_seen:
                    st_seen.add(s)
                    dq.append(s)
    return True, max_sc


def suite_1_arena():
    # Total and strongly connected
    for s in V:
        assert len(E[s]) >= 1
        seen = {s}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in E[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        assert len(seen) == 7
    assert len(LOOPS) == 44
    assert F0.issubset(set(LOOPS))
    assert len(F0) == 4 and len(F1) == 40
    # Verify all 2-vertex loops in A are in F1
    for pair in ([0, 1], [0, 2], [0, 3], [3, 4], [3, 5], [3, 6]):
        assert bm(pair) in F1
    print("Suite 1 PASS: 7-vertex arena total & strongly connected; 44 loops (|F0|=4, |F1|=40)")


def suite_2_sigma2():
    def init2(v):
        return 0

    def upd2(m, v):
        if v == 1:
            return 1
        if v == 2:
            return 0
        return m

    def nxt2(v, m):
        if v == 0:
            return 1 if m == 0 else 2
        return 0

    win_all, sc_all = eval_strategy(init2, upd2, nxt2, V)
    win_a, sc_a = eval_strategy(init2, upd2, nxt2, [0])
    assert win_all and sc_all == 2
    assert win_a and sc_a == 2
    # Direct trace check on prefix a -> b -> b -> a for F = {a, b}
    F_ab = bm([0, 1])
    sc, acc = sc_init(0, F_ab)
    for v in (1, 1, 0):
        sc, acc = sc_step(sc, acc, v, F_ab)
    assert sc == 2 and acc == 0
    print("Suite 2 PASS: sigma_2 (m=2) wins uniformly from all V (W0=V) with MaxSc_{F1}=2")


def suite_3_sigma3_and_level1():
    def init3(v):
        if v == 4:
            return 1
        if v == 5:
            return 2
        return 0

    def upd3(m, v):
        if v == 4:
            return 1
        if v == 5:
            return 2
        if v == 6:
            return 0
        return m

    def nxt3(v, m):
        if v == 0:
            return 3
        if m == 0:
            return 4
        if m == 1:
            return 5
        return 6

    win_all, sc_all = eval_strategy(init3, upd3, nxt3, V)
    win_a, sc_a = eval_strategy(init3, upd3, nxt3, [0])
    assert win_all and sc_all == 1
    assert win_a and sc_a == 1

    # Level 1 (MaxSc=0) empty from a: check all first moves at a
    for move in E[0]:
        if move == 1:
            seq = [0, 1]
            F = bm([0, 1])
        elif move == 2:
            seq = [0, 2]
            F = bm([0, 2])
        else:
            seq = [0, 3]
            F = bm([0, 3])
        assert F in F1
        sc, acc = sc_init(seq[0], F)
        sc, acc = sc_step(sc, acc, seq[1], F)
        assert sc == 1
    print("Suite 3 PASS: sigma_3 (m=3) wins uniformly from all V with MaxSc_{F1}=1; Level 1 empty")


def suite_4_fact4_cases():
    # No positional (m=1) strategy wins from a
    cnt_pos = 0
    for a_to in E[0]:
        for d_to in E[3]:
            cnt_pos += 1
            win, _ = eval_strategy(
                lambda v: 0,
                lambda m, v: 0,
                lambda v, m, a_to=a_to, d_to=d_to: a_to if v == 0 else d_to,
                [0],
            )
            assert not win
    assert cnt_pos == 12

    # Case 1 of Fact 4: verify ALL valid (Sc, Acc) states ending in a (or c) yield Sc >= 2 on b,b,a (resp. c,c,a)
    for (p_v, F_pair) in ((1, bm([0, 1])), (2, bm([0, 2]))):
        assert F_pair in F1
        # Reachable (sc_cap, acc) after a play ending at vertex 0 (a):
        # Verify by BFS over all prefixes in V* ending at 0
        seen = set()
        q = deque()
        for v0 in V:
            sc, acc = sc_init(v0, F_pair)
            st = (v0, min(sc, 2), acc)
            if st not in seen:
                seen.add(st)
                q.append(st)
        while q:
            u, sc, acc = q.popleft()
            for v in E[u]:
                nsc, nacc = sc_step(sc, acc, v, F_pair)
                st = (v, min(nsc, 2), nacc)
                if st not in seen:
                    seen.add(st)
                    q.append(st)
        end_at_a = {(sc, acc) for (u, sc, acc) in seen if u == 0}
        assert end_at_a == {
            (0, bm([0])),
            (1, 0),
            (1, bm([0])),
            (2, 0),
            (2, bm([0])),
        }
        for (sc0, acc0) in end_at_a:
            assert acc0 != bm([p_v])
            sc, acc = sc0, acc0
            for v in (p_v, p_v, 0):
                sc, acc = sc_step(sc, acc, v, F_pair)
            assert sc >= 2, (p_v, sc0, acc0, sc)

    # Case 2 of Fact 4: every loop contained in S \ {x} for any x in {e,f,g} lies in F1
    S = bm([0, 3, 4, 5, 6])
    for x in (4, 5, 6):
        allowed = S & ~(1 << x)
        for L in LOOPS:
            if (L & allowed) == L:
                assert L in F1
    print("Suite 4 PASS: 12 positional strategies lose; Fact 4 Cases 1 & 2 exhaustively verified")


def suite_5_case2_m2_exhaustive():
    # Double-check Case 2 against every subset D of {a,e,f,g} with |D| <= 2 as {Nxt(d,0), Nxt(d,1)},
    # verifying that NO set in F0 is reachable in any strongly connected subgraph.
    # For each pair (d0, d1) in E[3]^2 and any graph on {0,3,4,5,6} x {0,1} where edges from (3,m)
    # go only to {d0, d1} (ignoring upd details by taking union of both m=0,1!), no loop in F0 fits.
    S = {0, 3, 4, 5, 6}
    for d0 in E[3]:
        for d1 in E[3]:
            reachable_verts = set()
            q = deque([0])
            reachable_verts.add(0)
            while q:
                u = q.popleft()
                if u == 0:
                    nx = [3]
                elif u == 3:
                    nx = [d0, d1]
                else:
                    nx = E[u]
                for v in nx:
                    assert v in S
                    if v not in reachable_verts:
                        reachable_verts.add(v)
                        q.append(v)
            rmask = bm(reachable_verts)
            for win_loop in F0:
                assert (win_loop & rmask) != win_loop
    print("Suite 5 PASS: all 16 m=2 Case-2 move pairs on {a,d,e,f,g} exclude every F0 loop")


if __name__ == "__main__":
    suite_1_arena()
    suite_2_sigma2()
    suite_3_sigma3_and_level1()
    suite_4_fact4_cases()
    suite_5_case2_m2_exhaustive()
    print("ALL SUITES PASSED: PASS")
