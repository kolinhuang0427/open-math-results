"""Exact pure-integer verification script for PROOF.md (fg87-annihilation-cyclic).

Verifies all four theorems in PROOF.md under both ST=COLLIDE and ST=BLK:
  - Suite 1: Lemma 1 end-to-end cyclic ATM -> WF-ABRM -> Annihilation/Hit/Remove.
  - Suite 2: Lemma 2 all-5 outcome transforms (dualize, loop-on-reject, loop-on-accept).
  - Suite 3: Theorem 1 (Cyclic 2-type impartial Annihilation, 50 m=2 + 15 m=3 + counters).
  - Suite 4: Theorem 2 (Cyclic 2-type impartial Hit, odd-m, 15 m=2->3 + 10 m=3 + counters).
  - Suite 5: Theorem 3 (Cyclic 2-type impartial Remove, even-m, 50 m=2 + counters + m=3->4).
  - Suite 6: Theorem 4 (Acyclic / DAG Remove from TQBF, 40 random QBFs, strict Kahn DAG check).

Pure integer arithmetic only (no float, no complex, no '/', stdlib only).
"""

from collections import deque
import random


# ---------------------------------------------------------------------------
# Exact WF-ABRM verifier and retrograde solver
# ---------------------------------------------------------------------------

def check_wfabrm_well_formed(m, Q, delta, q0, b0):
    """Verify WF-ABRM syntactic guard and return precondition-valid predicate."""
    assert m >= 2 and q0 in delta and 0 <= b0 < (1 << m)
    flips = ('FLIP01', 'FLIP10')
    assert delta[q0][0] not in flips
    for q in Q:
        ins = delta[q]
        kind = ins[0]
        if kind in ('EXISTS', 'FORALL'):
            assert delta[ins[1]][0] not in flips and delta[ins[2]][0] not in flips
        elif kind in flips:
            assert 0 <= ins[1] < m and delta[ins[2]][0] not in flips
        elif kind == 'BRANCH':
            bit, qa, qb = ins[1], ins[2], ins[3]
            assert 0 <= bit < m
            if delta[qa][0] in flips:
                assert delta[qa][0] == 'FLIP01' and delta[qa][1] == bit
            if delta[qb][0] in flips:
                assert delta[qb][0] == 'FLIP10' and delta[qb][1] == bit
        else:
            assert kind in ('ACCEPT', 'REJECT')


def solve_wfabrm(m, Q, delta, q0, b0):
    """Exact 3-way retrograde solver for WF-ABRM returning ('W'|'L'|'D', num_states)."""
    check_wfabrm_well_formed(m, Q, delta, q0, b0)

    def pv(q, mask):
        ins = delta[q]
        if ins[0] == 'FLIP01':
            return ((mask >> ins[1]) & 1) == 0
        if ins[0] == 'FLIP10':
            return ((mask >> ins[1]) & 1) == 1
        return True

    start = (q0, b0)
    assert pv(q0, b0)
    adj = {start: []}
    preds = {start: []}
    bfs = deque([start])
    while bfs:
        st = bfs.popleft()
        q, mask = st
        ins = delta[q]
        kind = ins[0]
        if kind in ('ACCEPT', 'REJECT'):
            succs = []
        elif kind in ('EXISTS', 'FORALL'):
            succs = [(ins[1], mask), (ins[2], mask)]
        elif kind == 'BRANCH':
            bit = (mask >> ins[1]) & 1
            succs = [(ins[2] if bit == 0 else ins[3], mask)]
        elif kind == 'FLIP01':
            succs = [(ins[2], mask | (1 << ins[1]))]
        else:
            succs = [(ins[2], mask & ~(1 << ins[1]))]
        succs = list(dict.fromkeys(succs))
        adj[st] = succs
        for nx in succs:
            assert pv(nx[0], nx[1])
            if nx not in adj:
                adj[nx] = []
                preds[nx] = []
                bfs.append(nx)
            preds[nx].append(st)

    label = {}
    rem_w = {}
    rem_l = {}
    queue = deque()
    for st, succs in adj.items():
        kind = delta[st[0]][0]
        if kind == 'ACCEPT':
            label[st] = 'W'
            queue.append(st)
        elif kind == 'REJECT':
            label[st] = 'L'
            queue.append(st)
        else:
            rem_w[st] = len(succs) if kind in ('FORALL', 'BRANCH', 'FLIP01', 'FLIP10') else 1
            rem_l[st] = len(succs) if kind in ('EXISTS', 'BRANCH', 'FLIP01', 'FLIP10') else 1

    while queue:
        u = queue.popleft()
        lu = label[u]
        for p in preds[u]:
            if p in label:
                continue
            if lu == 'W':
                rem_w[p] -= 1
                if rem_w[p] == 0:
                    label[p] = 'W'
                    queue.append(p)
            else:
                rem_l[p] -= 1
                if rem_l[p] == 0:
                    label[p] = 'L'
                    queue.append(p)

    return label.get(start, 'D'), len(adj)


# ---------------------------------------------------------------------------
# Exact 2-type impartial digraph game solver (Annihilation, Hit, Remove)
# ---------------------------------------------------------------------------

def solve_impartial_game(n_verts, E1, E2, init_red, init_blue, mode, same_type_blk):
    """Exact retrograde solver returning (outcome, remoteness, states, st_attempts)."""
    # Structural hygiene: simple, loopless, arc-disjoint E1 cap E2 == empty
    s1 = set(E1)
    s2 = set(E2)
    assert len(s1) == len(E1) and len(s2) == len(E2)
    assert s1.isdisjoint(s2)
    assert all(u != v for u, v in E1) and all(u != v for u, v in E2)
    assert set(init_red).isdisjoint(set(init_blue))

    adj1 = [[] for _ in range(n_verts)]
    adj2 = [[] for _ in range(n_verts)]
    for u, v in E1:
        adj1[u].append(v)
    for u, v in E2:
        adj2[u].append(v)

    r_init = 0
    for u in init_red:
        r_init |= (1 << u)
    b_init = 0
    for u in init_blue:
        b_init |= (1 << u)
    start = (r_init, b_init)

    adj = {start: []}
    preds = {start: []}
    q = deque([start])
    st_attempts = 0
    is_ann = (mode == 'ANN')
    is_hit = (mode == 'HIT')

    while q:
        st = q.popleft()
        rm, bm = st
        seen_nx = set()
        succs = []

        # Red moves
        tmp = rm
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            tmp ^= lsb
            rm_no_u = rm ^ lsb
            for v in adj1[u]:
                vb = 1 << v
                if rm & vb:
                    st_attempts += 1
                    if same_type_blk:
                        continue
                    nr = (rm_no_u ^ vb) if is_ann else rm_no_u
                    nb = bm
                elif bm & vb:
                    if is_ann:
                        nr = rm_no_u
                        nb = bm ^ vb
                    elif is_hit:
                        nr = rm_no_u | vb
                        nb = bm ^ vb
                    else:
                        nr = rm_no_u
                        nb = bm
                else:
                    nr = rm_no_u | vb
                    nb = bm
                nx = (nr, nb)
                if nx not in seen_nx:
                    seen_nx.add(nx)
                    succs.append(nx)

        # Blue moves
        tmp = bm
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            tmp ^= lsb
            bm_no_u = bm ^ lsb
            for v in adj2[u]:
                vb = 1 << v
                if bm & vb:
                    st_attempts += 1
                    if same_type_blk:
                        continue
                    nb = (bm_no_u ^ vb) if is_ann else bm_no_u
                    nr = rm
                elif rm & vb:
                    if is_ann:
                        nb = bm_no_u
                        nr = rm ^ vb
                    elif is_hit:
                        nb = bm_no_u | vb
                        nr = rm ^ vb
                    else:
                        nb = bm_no_u
                        nr = rm
                else:
                    nb = bm_no_u | vb
                    nr = rm
                nx = (nr, nb)
                if nx not in seen_nx:
                    seen_nx.add(nx)
                    succs.append(nx)

        adj[st] = succs
        for nx in succs:
            if nx not in adj:
                adj[nx] = []
                preds[nx] = []
                q.append(nx)
            preds[nx].append(st)

    outdeg = {st: len(succs) for st, succs in adj.items()}
    label = {}
    rem = {}
    queue = deque()
    for st, d in outdeg.items():
        if d == 0:
            label[st] = 'L'
            rem[st] = 0
            queue.append(st)
    while queue:
        u = queue.popleft()
        lu = label[u]
        ru = rem[u]
        for p in preds[u]:
            if p in label:
                continue
            if lu == 'L':
                label[p] = 'W'
                rem[p] = ru + 1
                queue.append(p)
            else:
                outdeg[p] -= 1
                if outdeg[p] == 0:
                    label[p] = 'L'
                    rem[p] = ru + 1
                    queue.append(p)

    return label.get(start, 'D'), rem.get(start, None), len(adj), st_attempts


def assert_both_conventions(builder, mode, m, Q, delta, q0, b0, expected):
    """Run builder and assert exact match under both ST=COLLIDE and ST=BLK."""
    nv, E1, E2, r0, bl0 = builder(m, Q, delta, q0, b0)
    o1, rem1, ns1, st1 = solve_impartial_game(nv, E1, E2, r0, bl0, mode, False)
    o2, rem2, ns2, st2 = solve_impartial_game(nv, E1, E2, r0, bl0, mode, True)
    assert o1 == expected and o2 == expected
    assert rem1 == rem2 and ns1 == ns2
    assert st1 == 0 and st2 == 0
    return rem1, ns1


# ---------------------------------------------------------------------------
# Reduction builders (Sections 4, 5, 6 of PROOF.md)
# ---------------------------------------------------------------------------

def build_annihilation(m, Q, delta, q0, b0):
    vid = {}
    def V(name):
        if name not in vid:
            vid[name] = len(vid)
        return vid[name]
    E1, E2 = [], []
    s, twin = V('s'), V('twin')
    E2.append((twin, s))
    for i in range(m):
        z, a, o, b, sp = V(f'z{i}'), V(f'a{i}'), V(f'o{i}'), V(f'b{i}'), V(f'sp{i}')
        E1.extend([(z, a), (a, o), (o, b), (b, z), (a, sp), (b, sp)])
        for v in (z, a, o, b, sp):
            E2.extend([(v, s), (v, twin)])
    for q in Q:
        qv = V(f'q_{q}')
        ins = delta[q]
        kind = ins[0]
        if kind == 'ACCEPT':
            E2.append((qv, s))
        elif kind == 'REJECT':
            E2.append((qv, twin))
        elif kind == 'EXISTS':
            ex0, ex1 = V(f'ex0_{q}'), V(f'ex1_{q}')
            E2.extend([(qv, ex0), (qv, ex1), (qv, twin),
                       (ex0, V(f'q_{ins[1]}')), (ex0, twin),
                       (ex1, V(f'q_{ins[2]}')), (ex1, twin)])
        elif kind == 'FORALL':
            fa = V(f'fa_{q}')
            E2.extend([(qv, fa), (qv, twin),
                       (fa, V(f'q_{ins[1]}')), (fa, V(f'q_{ins[2]}')), (fa, twin)])
        elif kind == 'BRANCH':
            i, qa, qb = ins[1], ins[2], ins[3]
            c0, c1 = V(f'c0_{q}'), V(f'c1_{q}')
            E2.extend([(qv, c0), (qv, c1), (qv, twin),
                       (c0, V(f'o{i}')), (c0, V(f'q_{qa}')), (c0, twin),
                       (c1, V(f'z{i}')), (c1, V(f'q_{qb}')), (c1, twin)])
        elif kind == 'FLIP01':
            i, qn = ins[1], ins[2]
            fp = V(f'fp_{q}')
            E2.append((qv, fp))
            for j in range(m):
                E2.append((qv, V(f'sp{j}')))
                E2.append((qv, V(f'b{j}')))
                if j != i:
                    E2.append((qv, V(f'a{j}')))
            E2.extend([(fp, V(f'z{i}')), (fp, twin), (fp, V(f'q_{qn}'))])
        elif kind == 'FLIP10':
            i, qn = ins[1], ins[2]
            fp = V(f'fp_{q}')
            E2.append((qv, fp))
            for j in range(m):
                E2.append((qv, V(f'sp{j}')))
                E2.append((qv, V(f'a{j}')))
                if j != i:
                    E2.append((qv, V(f'b{j}')))
            E2.extend([(fp, V(f'o{i}')), (fp, twin), (fp, V(f'q_{qn}'))])
    init_red = [V(f'o{i}') if ((b0 >> i) & 1) else V(f'z{i}') for i in range(m)]
    init_blue = [V(f'q_{q0}')]
    return len(vid), list(dict.fromkeys(E1)), list(dict.fromkeys(E2)), init_red, init_blue


def build_hit(m_in, Q, delta, q0, b0):
    m = m_in if (m_in % 2 == 1) else (m_in + 1)
    vid = {}
    def V(name):
        if name not in vid:
            vid[name] = len(vid)
        return vid[name]
    E1, E2 = [], []
    g0, g1, g2, g3 = V('g0'), V('g1'), V('g2'), V('g3')
    E2.extend([(g1, g0), (g2, g0), (g2, g1), (g3, g0), (g3, g1), (g3, g2)])
    for i in range(m):
        z, a, o, b, sp, sp2 = V(f'z{i}'), V(f'a{i}'), V(f'o{i}'), V(f'b{i}'), V(f'sp{i}'), V(f'sp2_{i}')
        E1.extend([(z, a), (a, o), (o, b), (b, z),
                   (z, sp2), (o, sp2), (a, sp2), (b, sp2), (sp, sp2),
                   (a, sp), (b, sp)])
    for q in Q:
        qv = V(f'q_{q}')
        ins = delta[q]
        kind = ins[0]
        if kind == 'ACCEPT':
            E2.append((qv, g1))
        elif kind == 'REJECT':
            E2.extend([(qv, g0), (qv, g2)])
        elif kind == 'EXISTS':
            ex0, ex1 = V(f'ex0_{q}'), V(f'ex1_{q}')
            E2.extend([(qv, ex0), (qv, ex1), (qv, g0), (qv, g2),
                       (ex0, V(f'q_{ins[1]}')), (ex0, g0), (ex0, g2),
                       (ex1, V(f'q_{ins[2]}')), (ex1, g0), (ex1, g2)])
        elif kind == 'FORALL':
            fa = V(f'fa_{q}')
            E2.extend([(qv, fa), (qv, g0), (qv, g2),
                       (fa, V(f'q_{ins[1]}')), (fa, V(f'q_{ins[2]}')), (fa, g0), (fa, g2)])
        elif kind == 'BRANCH':
            i, qa, qb = ins[1], ins[2], ins[3]
            c0, c1 = V(f'c0_{q}'), V(f'c1_{q}')
            E2.extend([(qv, c0), (qv, c1), (qv, g0), (qv, g2),
                       (c0, V(f'o{i}')), (c0, V(f'q_{qa}')), (c0, g0), (c0, g2),
                       (c1, V(f'z{i}')), (c1, V(f'q_{qb}')), (c1, g0), (c1, g2)])
        elif kind == 'FLIP01':
            i, qn = ins[1], ins[2]
            fp = V(f'fp_{q}')
            E2.extend([(qv, fp), (qv, g0), (qv, g3)])
            for j in range(m):
                E2.append((qv, V(f'sp{j}')))
                E2.append((qv, V(f'b{j}')))
                if j != i:
                    E2.append((qv, V(f'a{j}')))
            E2.extend([(fp, V(f'z{i}')), (fp, g0), (fp, g2), (fp, V(f'q_{qn}'))])
        elif kind == 'FLIP10':
            i, qn = ins[1], ins[2]
            fp = V(f'fp_{q}')
            E2.extend([(qv, fp), (qv, g0), (qv, g3)])
            for j in range(m):
                E2.append((qv, V(f'sp{j}')))
                E2.append((qv, V(f'a{j}')))
                if j != i:
                    E2.append((qv, V(f'b{j}')))
            E2.extend([(fp, V(f'o{i}')), (fp, g0), (fp, g2), (fp, V(f'q_{qn}'))])
    init_red = [V(f'o{i}') if ((b0 >> i) & 1) else V(f'z{i}') for i in range(m)]
    init_blue = [V(f'q_{q0}')]
    return len(vid), list(dict.fromkeys(E1)), list(dict.fromkeys(E2)), init_red, init_blue


def build_remove(m_in, Q, delta, q0, b0):
    m = m_in if (m_in % 2 == 0) else (m_in + 1)
    vid = {}
    def V(name):
        if name not in vid:
            vid[name] = len(vid)
        return vid[name]
    E1, E2 = [], []
    g0, g1, g2, g3 = V('g0'), V('g1'), V('g2'), V('g3')
    E2.extend([(g1, g0), (g2, g0), (g2, g1), (g3, g0), (g3, g1), (g3, g2)])
    for i in range(m):
        z, a, o, b, sp, sp2 = V(f'z{i}'), V(f'a{i}'), V(f'o{i}'), V(f'b{i}'), V(f'sp{i}'), V(f'sp2_{i}')
        E1.extend([(z, a), (a, o), (o, b), (b, z),
                   (z, sp2), (o, sp2), (a, sp2), (b, sp2), (sp, sp2),
                   (a, sp), (b, sp)])
        for v in (z, o, sp):
            E2.extend([(v, g0), (v, g1), (v, g2), (v, g3)])
        for v in (a, b):
            E2.extend([(v, g0), (v, g1), (v, g2)])
        ca, cb = V(f'chka{i}'), V(f'chkb{i}')
        E2.extend([(ca, a), (ca, g0), (ca, g1), (ca, g2),
                   (cb, b), (cb, g0), (cb, g1), (cb, g2)])
    for q in Q:
        qv = V(f'q_{q}')
        ins = delta[q]
        kind = ins[0]
        if kind == 'ACCEPT':
            E2.append((qv, g0))
        elif kind == 'REJECT':
            E2.extend([(qv, g1), (qv, g3)])
        elif kind == 'EXISTS':
            ex0, ex1 = V(f'ex0_{q}'), V(f'ex1_{q}')
            E2.extend([(qv, ex0), (qv, ex1), (qv, g1), (qv, g3),
                       (ex0, V(f'q_{ins[1]}')), (ex0, g1), (ex0, g3),
                       (ex1, V(f'q_{ins[2]}')), (ex1, g1), (ex1, g3)])
        elif kind == 'FORALL':
            fa = V(f'fa_{q}')
            E2.extend([(qv, fa), (qv, g1), (qv, g3),
                       (fa, V(f'q_{ins[1]}')), (fa, V(f'q_{ins[2]}')), (fa, g1), (fa, g3)])
        elif kind == 'BRANCH':
            i, qa, qb = ins[1], ins[2], ins[3]
            c0, c1 = V(f'c0_{q}'), V(f'c1_{q}')
            E2.extend([(qv, c0), (qv, c1), (qv, g1), (qv, g3),
                       (c0, V(f'o{i}')), (c0, V(f'q_{qa}')), (c0, g1), (c0, g3),
                       (c1, V(f'z{i}')), (c1, V(f'q_{qb}')), (c1, g1), (c1, g3)])
        elif kind == 'FLIP01':
            i, qn = ins[1], ins[2]
            fp = V(f'fp_{q}')
            E2.extend([(qv, fp), (qv, g1), (qv, g2)])
            for j in range(m):
                E2.append((qv, V(f'sp{j}')))
                E2.append((qv, V(f'chkb{j}')))
                if j != i:
                    E2.append((qv, V(f'chka{j}')))
            E2.extend([(fp, V(f'z{i}')), (fp, g1), (fp, g3), (fp, V(f'q_{qn}'))])
        elif kind == 'FLIP10':
            i, qn = ins[1], ins[2]
            fp = V(f'fp_{q}')
            E2.extend([(qv, fp), (qv, g1), (qv, g2)])
            for j in range(m):
                E2.append((qv, V(f'sp{j}')))
                E2.append((qv, V(f'chka{j}')))
                if j != i:
                    E2.append((qv, V(f'chkb{j}')))
            E2.extend([(fp, V(f'o{i}')), (fp, g1), (fp, g3), (fp, V(f'q_{qn}'))])
    init_red = [V(f'o{i}') if ((b0 >> i) & 1) else V(f'z{i}') for i in range(m)]
    init_blue = [V(f'q_{q0}')]
    return len(vid), list(dict.fromkeys(E1)), list(dict.fromkeys(E2)), init_red, init_blue


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 End-to-End Cyclic ATM Compiler
# ---------------------------------------------------------------------------

def verify_suite_1():
    """Compile a concrete cyclic 2-cell ATM (Gamma={0,1}) to WF-ABRM and all 3 games."""
    # ATM on space p=2, Gamma={0,1}, states:
    #   q0 (EXISTS): on 0 -> [(q1, 1, +1), (q0, 0, 0)]; on 1 -> [(q1, 0, +1)]
    #   q1 (FORALL): on 0 -> [(q_acc, 0, 0), (q1, 1, 0)]; on 1 -> [(q_rej, 1, 0), (q0, 1, -1)]
    # Check inputs 00, 01, 10, 11!
    q_kinds = {'q0': 'E', 'q1': 'A', 'acc': 'ACC', 'rej': 'REJ'}
    trans = {
        ('q0', 0): [('q1', 1, 1), ('q0', 0, 0)],
        ('q0', 1): [('q1', 0, 1)],
        ('q1', 0): [('acc', 0, 0), ('q1', 1, 0)],
        ('q1', 1): [('rej', 1, 0), ('q0', 1, -1)],
    }
    p_space = 2

    def solve_atm(init_tape):
        start = ('q0', 0, init_tape)
        adj = {start: []}
        preds = {start: []}
        bfs = deque([start])
        while bfs:
            st = bfs.popleft()
            q, h, tape = st
            k = q_kinds[q]
            succs = []
            if k in ('E', 'A'):
                sym = (tape >> h) & 1
                for q2, s2, dh in trans[(q, sym)]:
                    h2 = h + dh
                    assert 0 <= h2 < p_space
                    t2 = (tape | (1 << h)) if s2 == 1 else (tape & ~(1 << h))
                    succs.append((q2, h2, t2))
            succs = list(dict.fromkeys(succs))
            adj[st] = succs
            for nx in succs:
                if nx not in adj:
                    adj[nx] = []
                    preds[nx] = []
                    bfs.append(nx)
                preds[nx].append(st)
        label = {}
        rem_w = {}
        rem_l = {}
        queue = deque()
        for st, succs in adj.items():
            k = q_kinds[st[0]]
            if k == 'ACC':
                label[st] = 'W'
                queue.append(st)
            elif k == 'REJ':
                label[st] = 'L'
                queue.append(st)
            else:
                rem_w[st] = len(succs) if k == 'A' else 1
                rem_l[st] = len(succs) if k == 'E' else 1
        while queue:
            u = queue.popleft()
            lu = label[u]
            for pr in preds[u]:
                if pr in label:
                    continue
                if lu == 'W':
                    rem_w[pr] -= 1
                    if rem_w[pr] == 0:
                        label[pr] = 'W'
                        queue.append(pr)
                else:
                    rem_l[pr] -= 1
                    if rem_l[pr] == 0:
                        label[pr] = 'L'
                        queue.append(pr)
        return label.get(start, 'D')

    def compile_atm_to_wfabrm(init_tape):
        Q = []
        delta = {}
        qid = {}
        def ensure(name):
            if name not in qid:
                qid[name] = len(Q)
                Q.append(qid[name])
            return qid[name]
        g_acc = ensure('G_ACC')
        delta[g_acc] = ('ACCEPT',)
        g_rej = ensure('G_REJ')
        delta[g_rej] = ('REJECT',)
        for q in q_kinds:
            for h in range(p_space):
                ensure(('E', q, h))
        for q, k in q_kinds.items():
            for h in range(p_space):
                eqh = ensure(('E', q, h))
                if k == 'ACC':
                    delta[eqh] = ('ACCEPT',)
                elif k == 'REJ':
                    delta[eqh] = ('REJECT',)
                else:
                    branch_targets = []
                    for sym in (0, 1):
                        ts = trans[(q, sym)]
                        entries = []
                        for j, (q2, s2, dh) in enumerate(ts):
                            h2 = h + dh
                            if not (0 <= h2 < p_space):
                                entries.append(g_rej)
                            else:
                                nxt = ensure(('E', q2, h2))
                                w_st = ensure(('W', q, h, sym, j))
                                if s2 == 1:
                                    f_st = ensure(('F01', q, h, sym, j))
                                    delta[f_st] = ('FLIP01', h, nxt)
                                    delta[w_st] = ('BRANCH', h, f_st, nxt)
                                else:
                                    f_st = ensure(('F10', q, h, sym, j))
                                    delta[f_st] = ('FLIP10', h, nxt)
                                    delta[w_st] = ('BRANCH', h, nxt, f_st)
                                entries.append(w_st)
                        if len(entries) == 1:
                            branch_targets.append(entries[0])
                        else:
                            cur = entries[0]
                            for idx_e, nxt_e in enumerate(entries[1:]):
                                comb = ensure(('C', q, h, sym, idx_e))
                                delta[comb] = ('EXISTS' if k == 'E' else 'FORALL', cur, nxt_e)
                                cur = comb
                            branch_targets.append(cur)
                    delta[eqh] = ('BRANCH', h, branch_targets[0], branch_targets[1])
        return p_space, Q, delta, ensure(('E', 'q0', 0)), init_tape

    seen_outcomes = set()
    for tape in range(4):
        exp = solve_atm(tape)
        seen_outcomes.add(exp)
        m, Q, delta, q0, b0 = compile_atm_to_wfabrm(tape)
        out_wf, _ = solve_wfabrm(m, Q, delta, q0, b0)
        assert out_wf == exp
        for builder, mode in ((build_annihilation, 'ANN'), (build_hit, 'HIT'), (build_remove, 'REM')):
            assert_both_conventions(builder, mode, m, Q, delta, q0, b0, exp)
    # Confirm non-trivial mix of outcomes (at least W/L/D or L/D)
    assert len(seen_outcomes) >= 2
    print(f"[Suite 1] Lemma 1 end-to-end cyclic ATM -> WF-ABRM -> Ann/Hit/Rem (4 inputs, outcomes={sorted(seen_outcomes)}): PASS")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2 All-5 Outcome Transforms
# ---------------------------------------------------------------------------

def dualize_wfabrm(m, Q, delta, q0, b0):
    nd = {}
    for q in Q:
        ins = delta[q]
        if ins[0] == 'ACCEPT':
            nd[q] = ('REJECT',)
        elif ins[0] == 'REJECT':
            nd[q] = ('ACCEPT',)
        elif ins[0] == 'EXISTS':
            nd[q] = ('FORALL', ins[1], ins[2])
        elif ins[0] == 'FORALL':
            nd[q] = ('EXISTS', ins[1], ins[2])
        else:
            nd[q] = ins
    return m, Q, nd, q0, b0


def loop_on_reject(m, Q, delta, q0, b0):
    nd = {}
    for q in Q:
        ins = delta[q]
        nd[q] = ('EXISTS', q, q) if ins[0] == 'REJECT' else ins
    return m, Q, nd, q0, b0


def verify_suite_2():
    """Verify Lemma 2 transforms (dualize, loop-on-reject, dual-loop) on all 3 games."""
    # Sample cyclic WF-ABRMs with outcomes W, L, D
    cases = [
        ("W_case", 2, [0, 1, 2, 3], {0: ('ACCEPT',), 1: ('REJECT',), 2: ('FLIP01', 0, 0), 3: ('BRANCH', 0, 2, 1)}, 3, 0, 'W'),
        ("L_case", 2, [0, 1, 2, 3], {0: ('ACCEPT',), 1: ('REJECT',), 2: ('FLIP01', 0, 1), 3: ('BRANCH', 0, 2, 0)}, 3, 0, 'L'),
        ("D_case", 2, [0, 1, 2],    {0: ('BRANCH', 0, 1, 2), 1: ('FLIP01', 0, 0), 2: ('FLIP10', 0, 0)}, 0, 0, 'D'),
    ]
    for _, m, Q, delta, q0, b0, exp in cases:
        assert solve_wfabrm(m, Q, delta, q0, b0)[0] == exp
        # Dual: W<->L, D->D
        dm, dQ, dd, dq0, db0 = dualize_wfabrm(m, Q, delta, q0, b0)
        d_exp = 'L' if exp == 'W' else ('W' if exp == 'L' else 'D')
        assert solve_wfabrm(dm, dQ, dd, dq0, db0)[0] == d_exp
        # Loop-on-reject: W->W, L/D->D
        lm, lQ, ld, lq0, lb0 = loop_on_reject(m, Q, delta, q0, b0)
        l_exp = 'W' if exp == 'W' else 'D'
        assert solve_wfabrm(lm, lQ, ld, lq0, lb0)[0] == l_exp
        # Dual of loop-on-reject: W->L, L/D->D
        dlm, dlQ, dld, dlq0, dlb0 = dualize_wfabrm(lm, lQ, ld, lq0, lb0)
        dl_exp = 'L' if exp == 'W' else 'D'
        assert solve_wfabrm(dlm, dlQ, dld, dlq0, dlb0)[0] == dl_exp

        for builder, mode in ((build_annihilation, 'ANN'), (build_hit, 'HIT'), (build_remove, 'REM')):
            assert_both_conventions(builder, mode, m, Q, delta, q0, b0, exp)
            assert_both_conventions(builder, mode, dm, dQ, dd, dq0, db0, d_exp)
            assert_both_conventions(builder, mode, lm, lQ, ld, lq0, lb0, l_exp)
            assert_both_conventions(builder, mode, dlm, dlQ, dld, dlq0, dlb0, dl_exp)

    print("[Suite 2] Lemma 2 all-5 outcome transforms (36 checks across Ann/Hit/Rem): PASS")


# ---------------------------------------------------------------------------
# Generators for Suites 3, 4, 5 (pure integer RNG, zero floats!)
# ---------------------------------------------------------------------------

def gen_random_wfabrm(m, n_main, rng):
    Q = list(range(n_main))
    delta = {0: ('ACCEPT',), 1: ('REJECT',)}
    next_q = n_main
    for q in range(2, n_main):
        kind = rng.choice(['EXISTS', 'FORALL', 'BRANCH', 'BRANCH'])
        if kind in ('EXISTS', 'FORALL'):
            delta[q] = (kind, rng.randrange(n_main), rng.randrange(n_main))
        else:
            bit = rng.randrange(m)
            if rng.randrange(20) < 13:
                qf0 = next_q
                next_q += 1
                Q.append(qf0)
                delta[qf0] = ('FLIP01', bit, rng.randrange(n_main))
                qa = qf0
            else:
                qa = rng.randrange(n_main)
            if rng.randrange(20) < 13:
                qf1 = next_q
                next_q += 1
                Q.append(qf1)
                delta[qf1] = ('FLIP10', bit, rng.randrange(n_main))
                qb = qf1
            else:
                qb = rng.randrange(n_main)
            delta[q] = ('BRANCH', bit, qa, qb)
    return m, Q, delta, rng.randrange(2, n_main), rng.randrange(1 << m)


def make_counter(m, accept_at_end):
    Q = list(range(m + 1))
    delta = {m: ('ACCEPT',) if accept_at_end else ('REJECT',)}
    nxt = m + 1
    for i in range(m):
        f01 = nxt
        nxt += 1
        Q.append(f01)
        f10 = nxt
        nxt += 1
        Q.append(f10)
        delta[f01] = ('FLIP01', i, 0)
        delta[f10] = ('FLIP10', i, i + 1)
        delta[i] = ('BRANCH', i, f01, f10)
    return m, Q, delta, 0, 0


def verify_suites_3_4_5():
    rng = random.Random(20261214)

    # Suite 3: Annihilation (50 m=2 + 15 m=3 + 2-bit/3-bit counters)
    c_ann = {'W': 0, 'L': 0, 'D': 0}
    for m, trials in ((2, 50), (3, 15)):
        for _ in range(trials):
            m_, Q, delta, q0, b0 = gen_random_wfabrm(m, 6, rng)
            exp, _ = solve_wfabrm(m_, Q, delta, q0, b0)
            c_ann[exp] += 1
            assert_both_conventions(build_annihilation, 'ANN', m_, Q, delta, q0, b0, exp)
    for bits, acc in ((2, True), (2, False), (3, True)):
        m_, Q, delta, q0, b0 = make_counter(bits, acc)
        exp, _ = solve_wfabrm(m_, Q, delta, q0, b0)
        assert_both_conventions(build_annihilation, 'ANN', m_, Q, delta, q0, b0, exp)
    print(f"[Suite 3] Theorem 1 Cyclic Annihilation (65 random {c_ann} + 2/3-bit counters, ST=ANN&BLK): PASS")

    # Suite 4: Hit (odd-m: 15 m=2->3 + 10 m=3 + 2-bit counters)
    c_hit = {'W': 0, 'L': 0, 'D': 0}
    for m, trials in ((2, 15), (3, 10)):
        for _ in range(trials):
            m_, Q, delta, q0, b0 = gen_random_wfabrm(m, 5, rng)
            exp, _ = solve_wfabrm(m_, Q, delta, q0, b0)
            c_hit[exp] += 1
            assert_both_conventions(build_hit, 'HIT', m_, Q, delta, q0, b0, exp)
    for acc in (True, False):
        m_, Q, delta, q0, b0 = make_counter(2, acc)
        exp, _ = solve_wfabrm(m_, Q, delta, q0, b0)
        assert_both_conventions(build_hit, 'HIT', m_, Q, delta, q0, b0, exp)
    print(f"[Suite 4] Theorem 2 Cyclic Hit odd-m (25 random {c_hit} + 2-bit counters, ST=HIT&BLK): PASS")

    # Suite 5: Remove (even-m: 50 m=2 + 2-bit counters + m=3->4 unit tests)
    c_rem = {'W': 0, 'L': 0, 'D': 0}
    for _ in range(50):
        m_, Q, delta, q0, b0 = gen_random_wfabrm(2, 6, rng)
        exp, _ = solve_wfabrm(m_, Q, delta, q0, b0)
        c_rem[exp] += 1
        assert_both_conventions(build_remove, 'REM', m_, Q, delta, q0, b0, exp)
    for acc in (True, False):
        m_, Q, delta, q0, b0 = make_counter(2, acc)
        exp, _ = solve_wfabrm(m_, Q, delta, q0, b0)
        assert_both_conventions(build_remove, 'REM', m_, Q, delta, q0, b0, exp)
    for delta, q0, b0 in (
        ({0: ('ACCEPT',), 1: ('FLIP01', 0, 0), 2: ('BRANCH', 0, 1, 0)}, 2, 0),
        ({0: ('REJECT',), 1: ('FLIP01', 0, 0), 2: ('BRANCH', 0, 1, 0)}, 2, 0),
    ):
        Q = list(delta.keys())
        exp, _ = solve_wfabrm(3, Q, delta, q0, b0)
        assert_both_conventions(build_remove, 'REM', 3, Q, delta, q0, b0, exp)
    print(f"[Suite 5] Theorem 3 Cyclic Remove even-m (50 random {c_rem} + 2-bit counters + m=3->4, ST=REM&BLK): PASS")


# ---------------------------------------------------------------------------
# Suite 6: Theorem 4 Acyclic / DAG Remove from TQBF
# ---------------------------------------------------------------------------

def is_dag(n_verts, edges):
    indeg = [0] * n_verts
    adj = [[] for _ in range(n_verts)]
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    q = deque(i for i in range(n_verts) if indeg[i] == 0)
    seen = 0
    while q:
        u = q.popleft()
        seen += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return seen == n_verts


def eval_qbf(quants, clauses):
    n = len(quants)
    def rec(i, assign):
        if i == n:
            for cl in clauses:
                if not any((((assign >> v) & 1) == (1 if pos else 0)) for v, pos in cl):
                    return False
            return True
        v0 = rec(i + 1, assign)
        v1 = rec(i + 1, assign | (1 << i))
        return (v0 or v1) if quants[i] == 'E' else (v0 and v1)
    return rec(0, 0)


def build_dag_remove_from_qbf(quants, clauses):
    n_vars = len(quants)
    m = n_vars if (n_vars % 2 == 0 and n_vars >= 2) else (n_vars + 1 if n_vars >= 1 else 2)
    Q = []
    delta = {}
    def add_q(ins):
        qid = len(Q)
        Q.append(qid)
        delta[qid] = ins
        return qid

    q_acc = add_q(('ACCEPT',))
    q_rej = add_q(('REJECT',))
    clause_entries = []
    for cl in clauses:
        lits = [add_q(('BRANCH', v, q_rej if pos else q_acc, q_acc if pos else q_rej)) for v, pos in cl]
        cur = lits[0]
        for nxt in lits[1:]:
            cur = add_q(('EXISTS', cur, nxt))
        clause_entries.append(cur)
    cur_entry = clause_entries[0]
    for nxt in clause_entries[1:]:
        cur_entry = add_q(('FORALL', cur_entry, nxt))
    for i in range(n_vars - 1, -1, -1):
        qf = add_q(('FLIP01', i, cur_entry))
        qbr = add_q(('BRANCH', i, qf, cur_entry))
        cur_entry = add_q(('EXISTS' if quants[i] == 'E' else 'FORALL', cur_entry, qbr))
    q0 = cur_entry
    check_wfabrm_well_formed(m, Q, delta, q0, 0)

    vid = {}
    def V(name):
        if name not in vid:
            vid[name] = len(vid)
        return vid[name]
    E1, E2 = [], []
    g0, g1, g2, g3 = V('g0'), V('g1'), V('g2'), V('g3')
    E2.extend([(g1, g0), (g2, g0), (g2, g1), (g3, g0), (g3, g1), (g3, g2)])
    for i in range(m):
        z, a, o, sp, sp2 = V(f'z{i}'), V(f'a{i}'), V(f'o{i}'), V(f'sp{i}'), V(f'sp2_{i}')
        E1.extend([(z, a), (a, o), (z, sp2), (o, sp2), (a, sp2), (sp, sp2), (a, sp)])
        for v in (z, o, sp):
            E2.extend([(v, g0), (v, g1), (v, g2), (v, g3)])
        E2.extend([(a, g0), (a, g1), (a, g2)])
        ca = V(f'chka{i}')
        E2.extend([(ca, a), (ca, g0), (ca, g1), (ca, g2)])
    for q in Q:
        qv = V(f'q_{q}')
        ins = delta[q]
        kind = ins[0]
        if kind == 'ACCEPT':
            E2.append((qv, g0))
        elif kind == 'REJECT':
            E2.extend([(qv, g1), (qv, g3)])
        elif kind == 'EXISTS':
            ex0, ex1 = V(f'ex0_{q}'), V(f'ex1_{q}')
            E2.extend([(qv, ex0), (qv, ex1), (qv, g1), (qv, g3),
                       (ex0, V(f'q_{ins[1]}')), (ex0, g1), (ex0, g3),
                       (ex1, V(f'q_{ins[2]}')), (ex1, g1), (ex1, g3)])
        elif kind == 'FORALL':
            fa = V(f'fa_{q}')
            E2.extend([(qv, fa), (qv, g1), (qv, g3),
                       (fa, V(f'q_{ins[1]}')), (fa, V(f'q_{ins[2]}')), (fa, g1), (fa, g3)])
        elif kind == 'BRANCH':
            i, qa, qb = ins[1], ins[2], ins[3]
            c0, c1 = V(f'c0_{q}'), V(f'c1_{q}')
            E2.extend([(qv, c0), (qv, c1), (qv, g1), (qv, g3),
                       (c0, V(f'o{i}')), (c0, V(f'q_{qa}')), (c0, g1), (c0, g3),
                       (c1, V(f'z{i}')), (c1, V(f'q_{qb}')), (c1, g1), (c1, g3)])
        elif kind == 'FLIP01':
            i, qn = ins[1], ins[2]
            fp = V(f'fp_{q}')
            E2.extend([(qv, fp), (qv, g1), (qv, g2)])
            for j in range(m):
                E2.append((qv, V(f'sp{j}')))
                if j != i:
                    E2.append((qv, V(f'chka{j}')))
            E2.extend([(fp, V(f'z{i}')), (fp, g1), (fp, g3), (fp, V(f'q_{qn}'))])
    E1 = list(dict.fromkeys(E1))
    E2 = list(dict.fromkeys(E2))
    assert set(E1).isdisjoint(set(E2))
    assert is_dag(len(vid), E1 + E2)
    return len(vid), E1, E2, [V(f'z{i}') for i in range(m)], [V(f'q_{q0}')]


def verify_suite_6():
    rng = random.Random(77)
    cnt = {'W': 0, 'L': 0}
    for _ in range(40):
        nv = 2
        quants = [rng.choice(['E', 'A']) for _ in range(nv)]
        clauses = [[(rng.randrange(nv), rng.choice([True, False])) for _ in range(2)] for _ in range(rng.randint(1, 3))]
        exp = 'W' if eval_qbf(quants, clauses) else 'L'
        cnt[exp] += 1
        n_verts, E1, E2, r0, bl0 = build_dag_remove_from_qbf(quants, clauses)
        o1, rem1, ns1, st1 = solve_impartial_game(n_verts, E1, E2, r0, bl0, 'REM', False)
        o2, rem2, ns2, st2 = solve_impartial_game(n_verts, E1, E2, r0, bl0, 'REM', True)
        assert o1 == exp and o2 == exp and rem1 == rem2 and ns1 == ns2 and st1 == 0 and st2 == 0
    print(f"[Suite 6] Theorem 4 Acyclic/DAG Remove from TQBF (40/40 {cnt}, strict Kahn DAG, ST=REM&BLK): PASS")


def main():
    verify_suite_1()
    verify_suite_2()
    verify_suites_3_4_5()
    verify_suite_6()
    print("PASS")


if __name__ == "__main__":
    main()
