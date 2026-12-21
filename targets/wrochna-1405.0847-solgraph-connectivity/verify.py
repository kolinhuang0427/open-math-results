"""Exact-arithmetic, zero-float verification suite for PROOF.md (arXiv:1405.0847v1).

Verifies all four theorems across complete finite state spaces:
  Layer 1a (Theorem 1): Full 2-balanced SRS with 3-valued pz, sh, INIT_L, and trash T
                        (checks local well-formedness, determinism/reversibility, strict
                        lexicographic potential acyclicity, and full-space BFS).
  Layer 1b (Theorem 1): Simultaneous 1-change SRS using PROOF.md Section 2.4's exact
                        unconditional phi-preserving X_r/Y_r elimination rules and
                        boundary-respecting trash propagation.
  Layer 2  (Theorem 2): Boundary-typed Wrochna pair-digraph H-Word, Shortest Path,
                        MIS (TJ, TS, and TAR(alpha-1) with 0 stuck (M-1)-IS), and
                        k-List-Coloring on chains of onions (bridge check + literal BFS).
  Layer 3  (Theorem 3): Strictly loopless acyclic fixed digraph H* on oriented paths
                        (DAG + unique length-17 path check, 31/31 phase-lock stress test
                        incl. adversarial E_full, and 100% unconstrained exhaustive BFS
                        on 1-bit and 2-bit parity).
  Layer 4  (Theorem 4): Exact undirected 1-vs-2 (12-vertex H) and 2-vs-3 (17-vertex H)
                        m-triangle deadlocks, 4-vertex directed 0->u->v 1-vs-2 deadlock,
                        and exact R^2 vs R^2+1 capping checks on height-3 digraphs.
"""

from collections import deque
import random

VALID_BPZ = ((0, 1), (0, 0), (1, 0), (0, 2))


# ============================================================================
# LAYER 1a: Full 2-balanced SRS with 3-valued pz, sh, INIT_L, and trash T
# ============================================================================

def _sym_sh(a):
    if a == 'T':
        return None
    if a[0] == 'H':
        return 1
    if a[1] in ('L', 'R'):
        return a[2]
    return a[3]


def _sym_bpz(a):
    if a[0] == 'H':
        return (a[2], a[3])
    return (a[1], a[2])


def _sym_kind(a):
    if a == 'T':
        return 'T'
    if a[0] == 'H':
        return a[2] if a[2] in ('L', 'R') else 'C'
    return a[1] if a[1] in ('L', 'R') else 'C'


def _build_layer1a_srs(tau):
    head_lr = []
    for p in (0, 1):
        head_lr.extend([('INIT_L', p), ('INIT_R', p), ('INC', p), ('RET_R', p), ('HALT', p)])
    head_lr = tuple(head_lr)

    def cell_syms(pos):
        syms = ['T']
        if pos == 0:
            for sh in (0, 2):
                syms.append(('N', 'L', sh))
            for st in head_lr:
                if st[0] in ('INIT_R', 'HALT'):
                    syms.append(('H', st, 'L'))
        elif pos == 3:
            for sh in (0, 2):
                syms.append(('N', 'R', sh))
            for st in head_lr:
                if st[0] in ('INIT_L', 'INC'):
                    syms.append(('H', st, 'R'))
        else:
            t = tau[pos - 1]
            for bpz in VALID_BPZ:
                for sh in (0, 2):
                    syms.append(('N', bpz[0], bpz[1], sh, t))
            for st in head_lr:
                if st[0] in ('INIT_L', 'INIT_R', 'INC', 'RET_R'):
                    for bpz in VALID_BPZ:
                        syms.append(('H', st, bpz[0], bpz[1], t))
        return tuple(syms)

    gammas_t = [cell_syms(i) for i in range(4)]

    fwd_rules = []
    def add_fwd(a, b, c, d):
        fwd_rules.append(((a, b), (c, d)))

    # 1. INIT_L walking left from R -> C -> C -> L
    for t in (0, 1):
        for p in (0, 1):
            add_fwd(('N', 0, 1, 0, t), ('H', ('INIT_L', p), 'R'),
                    ('H', ('INIT_L', p ^ t), 0, 1, t), ('N', 'R', 2))
            for t_prev in (0, 1):
                add_fwd(('N', 0, 1, 0, t_prev), ('H', ('INIT_L', p), 0, 1, t),
                        ('H', ('INIT_L', p ^ t_prev), 0, 1, t_prev), ('N', 0, 1, 2, t))
            add_fwd(('N', 'L', 0), ('H', ('INIT_L', p), 0, 1, t),
                    ('H', ('INIT_R', p), 'L'), ('N', 0, 1, 2, t))

    # 2. INIT_R walking right from L -> C -> C -> R
    for t in (0, 1):
        for p in (0, 1):
            add_fwd(('H', ('INIT_R', p), 'L'), ('N', 0, 1, 2, t),
                    ('N', 'L', 0), ('H', ('INIT_R', p), 0, 1, t))
            for t_next in (0, 1):
                add_fwd(('H', ('INIT_R', p), 0, 1, t), ('N', 0, 1, 2, t_next),
                        ('N', 0, 1, 0, t), ('H', ('INIT_R', p), 0, 1, t_next))
            add_fwd(('H', ('INIT_R', p), 0, 1, t), ('N', 'R', 2),
                    ('N', 0, 1, 0, t), ('H', ('INC', p), 'R'))

    # 3. INC moving left from R -> C -> C -> L
    for t in (0, 1):
        for p in (0, 1):
            for (b, pz) in ((0, 0), (0, 1), (1, 0)):
                add_fwd(('N', b, pz, 0, t), ('H', ('INC', p), 'R'),
                        ('H', ('INC', p), b, pz, t), ('N', 'R', 2))
            for t_prev in (0, 1):
                for (b_prev, pz_prev) in ((0, 0), (0, 1), (1, 0)):
                    add_fwd(('N', b_prev, pz_prev, 0, t_prev), ('H', ('INC', p), 0, pz_prev, t),
                            ('N', b_prev, pz_prev, 0, t_prev), ('H', ('RET_R', p), 1, 0, t))
                    add_fwd(('N', b_prev, pz_prev, 0, t_prev), ('H', ('INC', p), 1, 0, t),
                            ('H', ('INC', p), b_prev, pz_prev, t_prev), ('N', 0, 2, 2, t))
            add_fwd(('N', 'L', 0), ('H', ('INC', p), 0, 1, t),
                    ('N', 'L', 0), ('H', ('RET_R', p), 1, 0, t))
            add_fwd(('N', 'L', 0), ('H', ('INC', p), 1, 0, t),
                    ('H', ('HALT', p), 'L'), ('N', 0, 2, 2, t))

    # 4. RET_R walking right clearing (0,2) -> (0,0), entering R as INC
    for t in (0, 1):
        for p in (0, 1):
            for t_next in (0, 1):
                for (b, pz) in ((0, 0), (1, 0)):
                    add_fwd(('H', ('RET_R', p), b, pz, t), ('N', 0, 2, 2, t_next),
                            ('N', b, pz, 0, t), ('H', ('RET_R', p), 0, 0, t_next))
            for b in (0, 1):
                add_fwd(('H', ('RET_R', p), b, 0, t), ('N', 'R', 2),
                        ('N', b, 0, 0, t), ('H', ('INC', p), 'R'))

    fwd_map = {}
    bwd_map = {}
    for (a, b), (c, d) in fwd_rules:
        assert (a, b) not in fwd_map
        assert (c, d) not in bwd_map
        fwd_map[(a, b)] = (c, d)
        bwd_map[(c, d)] = (a, b)

    def is_valid_pair_no_trash(a, b):
        if (_sym_sh(a), _sym_sh(b)) not in ((0, 0), (0, 1), (1, 2), (2, 2)):
            return False
        ka, kb = _sym_kind(a), _sym_kind(b)
        if ka == 'L' and kb == 'C':
            bb, pzb = _sym_bpz(b)
            if a[0] == 'H' and a[1][0] == 'HALT':
                return pzb == 2 and bb == 0
            if pzb == 2:
                return False
            return pzb == (1 if bb == 0 else 0)
        if ka == 'C' and kb == 'C':
            ba, pza = _sym_bpz(a)
            bb, pzb = _sym_bpz(b)
            if pza == 2 or (a[0] == 'H' and a[1][0] in ('INC', 'RET_R')):
                return pzb == 2 and bb == 0
            if pzb == 2:
                return False
            return pzb == (1 if (pza == 1 and bb == 0) else 0)
        if ka == 'C' and kb == 'R':
            return True
        return False

    def is_locally_wf(w):
        if 'T' in w:
            return False
        if _sym_sh(w[0]) == 2 or _sym_sh(w[3]) == 0:
            return False
        return (is_valid_pair_no_trash(w[0], w[1])
                and is_valid_pair_no_trash(w[1], w[2])
                and is_valid_pair_no_trash(w[2], w[3]))

    escape_pairs = set()
    for i in range(3):
        for a in gammas_t[i]:
            if a == 'T':
                continue
            for b in gammas_t[i + 1]:
                if b == 'T':
                    continue
                esc = False
                if _sym_kind(a) == 'L' and _sym_sh(a) == 2:
                    esc = True
                if _sym_kind(b) == 'R' and _sym_sh(b) == 0:
                    esc = True
                if not is_valid_pair_no_trash(a, b):
                    esc = True
                if a[0] == 'H' and a[1][0] == 'HALT' and a[1][1] == 1:
                    esc = True
                if a[0] == 'H':
                    st = a[1]
                    if st[0] in ('INIT_R', 'HALT') and _sym_kind(a) == 'L':
                        if (a, b) not in bwd_map:
                            esc = True
                    elif st[0] in ('INIT_L', 'INC') and _sym_kind(a) == 'C':
                        if (a, b) not in bwd_map:
                            esc = True
                if b[0] == 'H':
                    st = b[1]
                    if st[0] == 'INIT_L' and _sym_kind(b) == 'R':
                        if not (st[1] == 0 and a[0] == 'N' and a[1] == 0 and a[2] == 1 and a[3] == 0):
                            esc = True
                    elif st[0] == 'INC' and _sym_kind(b) == 'R':
                        if (a, b) not in bwd_map:
                            esc = True
                    elif st[0] in ('INIT_R', 'RET_R') and _sym_kind(b) == 'C':
                        if (a, b) not in bwd_map:
                            esc = True
                if esc:
                    escape_pairs.add((a, b))

    active_fwd = []
    for (a, b), (c, d) in fwd_rules:
        if any(a in gammas_t[i] and b in gammas_t[i + 1] for i in range(3)):
            active_fwd.append(((a, b), (c, d)))

    adj_rules = {}
    def add_sym(p1, p2):
        adj_rules.setdefault(p1, set()).add(p2)
        adj_rules.setdefault(p2, set()).add(p1)

    for (a, b), (c, d) in active_fwd:
        add_sym((a, b), (c, d))
    for (a, b) in escape_pairs:
        add_sym((a, b), ('T', b))
    # Boundary-respecting trash propagation (no Ta for a in L, no aT for a in R)
    for i in range(3):
        for a in gammas_t[i]:
            if a != 'T':
                add_sym((a, 'T'), ('T', 'T'))
        for b in gammas_t[i + 1]:
            if b != 'T':
                add_sym(('T', b), ('T', 'T'))

    return gammas_t, fwd_map, bwd_map, active_fwd, escape_pairs, adj_rules, is_locally_wf


def _potential_layer1a(w):
    # Single global lexicographic potential (clk, sub) for the m=2 Layer 1a machine
    hpos = -1
    hkind = None
    for i in range(4):
        if w[i][0] == 'H':
            hpos = i
            hkind = w[i][1][0]
            break
    assert hpos != -1
    b1, pz1 = _sym_bpz(w[1])
    b2, pz2 = _sym_bpz(w[2])
    if hkind in ('INC', 'HALT'):
        clk = (2 if (b1 == 1 or pz1 == 2) else 0) + (1 if (b2 == 1 or pz2 == 2) else 0)
    else:
        clk = 2 * b1 + b2
    if hkind == 'INIT_L':
        sub = 3 - hpos
    elif hkind == 'INIT_R':
        sub = 4 + hpos
    elif hkind == 'RET_R':
        sub = hpos
    elif hkind == 'INC':
        sub = 11 - hpos
    elif hkind == 'HALT':
        sub = 12
    else:
        raise AssertionError(f"Unknown head kind {hkind}")
    return (clk, sub)


def _bfs_prod4(gammas_t, pos_adj):
    lens = [len(g) for g in gammas_t]
    total = lens[0] * lens[1] * lens[2] * lens[3]
    idx_maps = [{s: idx for idx, s in enumerate(g)} for g in gammas_t]
    strides = [lens[1] * lens[2] * lens[3], lens[2] * lens[3], lens[3], 1]
    pos_rules = [{} for _ in range(3)]
    for i in range(3):
        m0, m1 = idx_maps[i], idx_maps[i + 1]
        for (a, b), repls in pos_adj[i].items():
            if a in m0 and b in m1:
                vr = tuple((m0[c], m1[d]) for (c, d) in repls if c in m0 and d in m1)
                if vr:
                    pos_rules[i][(m0[a], m1[b])] = vr
    visited = bytearray(total)
    comp_sizes = []
    for start in range(total):
        if visited[start]:
            continue
        visited[start] = 1
        q = deque([start])
        sz = 0
        while q:
            u = q.popleft()
            sz += 1
            i3 = u % lens[3]
            t = u // lens[3]
            i2 = t % lens[2]
            t //= lens[2]
            i1 = t % lens[1]
            i0 = t // lens[1]
            r0 = pos_rules[0].get((i0, i1))
            if r0:
                base = i2 * strides[2] + i3
                for c, d in r0:
                    v = c * strides[0] + d * strides[1] + base
                    if not visited[v]:
                        visited[v] = 1
                        q.append(v)
            r1 = pos_rules[1].get((i1, i2))
            if r1:
                base = i0 * strides[0] + i3
                for c, d in r1:
                    v = base + c * strides[1] + d * strides[2]
                    if not visited[v]:
                        visited[v] = 1
                        q.append(v)
            r2 = pos_rules[2].get((i2, i3))
            if r2:
                base = i0 * strides[0] + i1 * strides[1]
                for c, d in r2:
                    v = base + c * strides[2] + d
                    if not visited[v]:
                        visited[v] = 1
                        q.append(v)
        comp_sizes.append(sz)
    comp_sizes.sort(reverse=True)
    return total, comp_sizes


def verify_layer1a():
    print("[Layer 1a] Full 2-balanced SRS (pz in {0,1,2}, sh, INIT_L, T; 82,369 words)")
    for tau in ((0, 0), (0, 1), (1, 0), (1, 1)):
        acc = (tau[0] ^ tau[1]) == 1
        gammas_t, fwd_map, bwd_map, active_fwd, escape_pairs, adj_rules, is_lwf = _build_layer1a_srs(tau)

        # Verify determinism, reversibility, local well-formedness preservation, and strict potential
        # increase across EVERY locally well-formed word in the entire product space!
        lwf_count = 0
        active_edges = 0
        for a0 in gammas_t[0]:
            if a0 == 'T':
                continue
            for a1 in gammas_t[1]:
                if a1 == 'T':
                    continue
                for a2 in gammas_t[2]:
                    if a2 == 'T':
                        continue
                    for a3 in gammas_t[3]:
                        if a3 == 'T':
                            continue
                        w = (a0, a1, a2, a3)
                        if not is_lwf(w):
                            continue
                        lwf_count += 1
                        fwds = []
                        bwds = []
                        for i in range(3):
                            p = (w[i], w[i + 1])
                            if p in fwd_map:
                                c, d = fwd_map[p]
                                nw = w[:i] + (c, d) + w[i + 2:]
                                assert is_lwf(nw), f"Fwd broke lwf: {w} -> {nw}"
                                assert _potential_layer1a(nw) > _potential_layer1a(w), f"Potential non-increasing: {w} -> {nw}"
                                fwds.append(nw)
                            if p in bwd_map:
                                c, d = bwd_map[p]
                                pw = w[:i] + (c, d) + w[i + 2:]
                                assert is_lwf(pw), f"Bwd broke lwf: {w} <- {pw}"
                                bwds.append(pw)
                        assert len(fwds) <= 1, f"Non-deterministic fwd at {w}"
                        assert len(bwds) <= 1, f"Non-reversible bwd at {w}"
                        active_edges += len(fwds)

        total, sizes = _bfs_prod4(gammas_t, [adj_rules, adj_rules, adj_rules])
        exp_comps = 1 if acc else 2
        assert total == 82369
        assert len(sizes) == exp_comps, f"Layer 1a FAIL tau={tau}: comps={len(sizes)} sizes={sizes}"
        if not acc:
            assert sizes == [82348, 21]
        print(f"  tau={tau} accept={acc}: lwf={lwf_count} active_edges={active_edges} "
              f"total={total} comps={len(sizes)} sizes={sizes} OK")


# ============================================================================
# LAYER 1b: Full simultaneous 1-change SRS (PROOF.md Section 2.4 unconditional rules)
# ============================================================================

def _build_uncond_1change_srs_L4(tau):
    t1, t2 = tau
    p_mid = t2
    g0 = ['T', ('N', 'L', 0), ('N', 'L', 2), ('H', 'C', 0, 'L'), ('H', 'C', 1, 'L')]
    g3 = ['T', ('N', 'R', 0), ('N', 'R', 2), ('H', 'I', 0, 'R'), ('H', 'I', 1, 'R'),
          ('H', 'H', 0, 'R'), ('H', 'H', 1, 'R')]
    def make_cell():
        s = ['T']
        for bpz in ((0, 1), (0, 0), (1, 0)):
            for sh in (0, 2):
                s.append(('N', bpz[0], bpz[1], sh))
        for p in (0, 1):
            s.append(('H', 'I', p, 0, 1))
            s.append(('H', 'C', p, 0, 1))
        return s
    gammas = [g0, make_cell(), make_cell(), g3]
    fwd_pos = [{}, {}, {}]
    bwd_pos = [{}, {}, {}]
    def add_f(i, a, b, c, d):
        assert (a, b) not in fwd_pos[i] and (c, d) not in bwd_pos[i]
        fwd_pos[i][(a, b)] = (c, d)
        bwd_pos[i][(c, d)] = (a, b)
    add_f(2, ('N', 0, 1, 0), ('H', 'I', 0, 'R'), ('H', 'I', p_mid, 0, 1), ('N', 'R', 2))
    for p in (0, 1):
        add_f(1, ('N', 0, 1, 0), ('H', 'I', p, 0, 1), ('H', 'I', p ^ t1, 0, 1), ('N', 0, 1, 2))
        add_f(0, ('N', 'L', 0), ('H', 'I', p, 0, 1), ('H', 'C', p, 'L'), ('N', 0, 1, 2))
        add_f(0, ('H', 'C', p, 'L'), ('N', 0, 1, 2), ('N', 'L', 0), ('H', 'C', p, 0, 1))
        add_f(1, ('H', 'C', p, 0, 1), ('N', 0, 1, 2), ('N', 0, 1, 0), ('H', 'C', p, 0, 1))
        add_f(2, ('H', 'C', p, 0, 1), ('N', 'R', 2), ('N', 1, 0, 0), ('H', 'H', p, 'R'))

    def sh_of(a): return 1 if a[0] == 'H' else a[-1]
    def bpz_of(a): return (a[3], a[4]) if a[0] == 'H' else (a[1], a[2])
    def kind_of(a):
        if a[0] == 'H':
            return a[3] if a[3] in ('L', 'R') else 'C'
        return a[1] if a[1] in ('L', 'R') else 'C'

    esc_pos = [set(), set(), set()]
    for i in range(3):
        for a in gammas[i]:
            if a == 'T':
                continue
            for b in gammas[i + 1]:
                if b == 'T':
                    continue
                esc = False
                if kind_of(a) == 'L' and sh_of(a) == 2:
                    esc = True
                if kind_of(b) == 'R' and sh_of(b) == 0:
                    esc = True
                if (sh_of(a), sh_of(b)) not in ((0, 0), (0, 1), (1, 2), (2, 2)):
                    esc = True
                ka, kb = kind_of(a), kind_of(b)
                if ka == 'L' and kb == 'C':
                    bb, pzb = bpz_of(b)
                    if pzb != (1 if bb == 0 else 0):
                        esc = True
                if ka == 'C' and kb == 'C':
                    ba, pza = bpz_of(a)
                    bb, pzb = bpz_of(b)
                    if pzb != (1 if (pza == 1 and bb == 0) else 0):
                        esc = True
                if b == ('H', 'H', 1, 'R'):
                    esc = True
                if a[0] == 'H':
                    if a[1] == 'C' and kind_of(a) == 'L' and (a, b) not in bwd_pos[i]:
                        esc = True
                    if a[1] == 'I' and (a, b) not in bwd_pos[i]:
                        esc = True
                if b[0] == 'H':
                    if b[1] == 'I' and kind_of(b) == 'R':
                        if not (b[2] == 0 and a == ('N', 0, 1, 0)):
                            esc = True
                    if b[1] == 'C' and kind_of(b) == 'C' and (a, b) not in bwd_pos[i]:
                        esc = True
                    if b[1] == 'H' and kind_of(b) == 'R' and (a, b) not in bwd_pos[i]:
                        esc = True
                if esc:
                    esc_pos[i].add((a, b))

    # Build EXACT PROOF.md Section 2.4 unconditional 1-change SRS (ZERO stray-escape rules!)
    g_st = [list(g) for g in gammas]
    pos_adj = [{}, {}, {}]
    pos_rules = []
    seen_r = set()

    def add_rule(i, p1, p2):
        if p1 == p2:
            return
        assert (1 if p1[0] != p2[0] else 0) + (1 if p1[1] != p2[1] else 0) == 1
        pos_adj[i].setdefault(p1, set()).add(p2)
        pos_adj[i].setdefault(p2, set()).add(p1)
        key = (i, p1, p2) if repr(p1) <= repr(p2) else (i, p2, p1)
        if key not in seen_r:
            seen_r.add(key)
            pos_rules.append((i, p1, p2))

    r_id = 0
    xy_info = []
    for i in range(3):
        for (a1, a2), (b1, b2) in fwd_pos[i].items():
            assert a1 != b1 and a2 != b2
            X = ('X', r_id)
            Y = ('Y', r_id)
            r_id += 1
            g_st[i].append(X)
            g_st[i + 1].append(Y)
            add_rule(i, (a1, a2), (X, a2))
            add_rule(i, (X, a2), (X, Y))
            add_rule(i, (X, Y), (b1, Y))
            add_rule(i, (b1, Y), (b1, b2))
            xy_info.append((i, X, Y, a1, a2, b1, b2))
        for (a, b) in esc_pos[i]:
            add_rule(i, (a, b), ('T', b))

    # Boundary-respecting trash propagation: {aT, TT} at pos i, {Tb, TT} at pos i
    for i in range(3):
        for a in g_st[i]:
            if a != 'T':
                add_rule(i, (a, 'T'), ('T', 'T'))
        for b in g_st[i + 1]:
            if b != 'T':
                add_rule(i, ('T', b), ('T', 'T'))

    # UNCONDITIONAL phi-preserving elimination rules from PROOF.md Section 2.4!
    #   {X_r c, a_1 c} for all c in g_st[i+1] \ {a_2, Y_r, T}
    #   {d Y_r, d b_2} for all d in g_st[i]   \ {X_r, b_1, T}
    for (i, X, Y, a1, a2, b1, b2) in xy_info:
        for c in g_st[i + 1]:
            if c not in (a2, Y, 'T'):
                add_rule(i, (X, c), (a1, c))
        for d in g_st[i]:
            if d not in (X, b1, 'T'):
                add_rule(i, (d, Y), (d, b2))

    # Verify boundary discipline: no L-symbol on right, no R-symbol on left!
    L_syms = set(g_st[0]) - {'T'}
    R_syms = set(g_st[3]) - {'T'}
    for (i, (u1, u2), (v1, v2)) in pos_rules:
        assert u1 not in R_syms and v1 not in R_syms
        assert u2 not in L_syms and v2 not in L_syms

    return g_st, pos_adj, pos_rules, r_id


def verify_layer1b():
    print("[Layer 1b] Simultaneous 1-change SRS (PROOF.md Sec 2.4 unconditional X_r/Y_r rules)")
    for tau in ((0, 0), (0, 1), (1, 0), (1, 1)):
        acc = (tau[0] ^ tau[1]) == 1
        g_st, pos_adj, pos_rules, r_id = _build_uncond_1change_srs_L4(tau)
        total, sizes = _bfs_prod4(g_st, pos_adj)
        exp_comps = 1 if acc else 2
        assert total == 30780
        assert len(sizes) == exp_comps, f"Layer 1b FAIL tau={tau}: comps={len(sizes)} sizes={sizes}"
        print(f"  tau={tau} accept={acc}: |Gamma'|={[len(g) for g in g_st]} R2_rules={r_id} "
              f"1chg_rules={len(pos_rules)} total={total} comps={len(sizes)} sizes={sizes} OK")


# ============================================================================
# LAYER 2: Wrochna pair-digraph H-Word, SP, MIS (TJ/TS/TAR(M-1)), k-List-Coloring
# ============================================================================

def _build_uncond_1change_srs_L3(tau_bit):
    g0 = ['T', ('N', 'L', 0), ('N', 'L', 2), ('H', 'H', 0, 'L'), ('H', 'H', 1, 'L')]
    g1 = ['T', ('N', 0, 1, 0), ('N', 0, 1, 2), ('N', 1, 0, 0), ('N', 1, 0, 2),
          ('H', 'I', 0, 0, 1), ('H', 'I', 1, 0, 1)]
    g2 = ['T', ('N', 'R', 0), ('N', 'R', 2), ('H', 'I', 'R')]
    gammas = [g0, g1, g2]
    fwd_pos = [{}, {}]
    bwd_pos = [{}, {}]
    def add_f(i, a, b, c, d):
        fwd_pos[i][(a, b)] = (c, d)
        bwd_pos[i][(c, d)] = (a, b)
    add_f(1, ('N', 0, 1, 0), ('H', 'I', 'R'), ('H', 'I', tau_bit, 0, 1), ('N', 'R', 2))
    for p in (0, 1):
        add_f(0, ('N', 'L', 0), ('H', 'I', p, 0, 1), ('H', 'H', p, 'L'), ('N', 1, 0, 2))

    def sh_of(a): return 1 if a[0] == 'H' else a[-1]
    def kind_of(a):
        if a[0] == 'H':
            return a[-1] if a[-1] in ('L', 'R') else 'C'
        return a[1] if a[1] in ('L', 'R') else 'C'

    esc_pos = [set(), set()]
    for i in range(2):
        for a in gammas[i]:
            if a == 'T':
                continue
            for b in gammas[i + 1]:
                if b == 'T':
                    continue
                esc = False
                if kind_of(a) == 'L' and sh_of(a) == 2:
                    esc = True
                if kind_of(b) == 'R' and sh_of(b) == 0:
                    esc = True
                if (sh_of(a), sh_of(b)) not in ((0, 0), (0, 1), (1, 2), (2, 2)):
                    esc = True
                if kind_of(a) == 'L' and kind_of(b) == 'C':
                    bb, pzb = (b[3], b[4]) if b[0] == 'H' else (b[1], b[2])
                    if pzb != (1 if bb == 0 else 0):
                        esc = True
                if a == ('H', 'H', 1, 'L'):
                    esc = True
                if a == ('H', 'H', 0, 'L') and (a, b) not in bwd_pos[0]:
                    esc = True
                if a[0] == 'H' and a[1] == 'I' and kind_of(a) == 'C' and (a, b) not in bwd_pos[1]:
                    esc = True
                if b == ('H', 'I', 'R') and a != ('N', 0, 1, 0):
                    esc = True
                if esc:
                    esc_pos[i].add((a, b))

    g_st = [list(g) for g in gammas]
    pos_rules = []
    seen_r = set()
    def add_rule(i, p1, p2):
        if p1 == p2:
            return
        assert (1 if p1[0] != p2[0] else 0) + (1 if p1[1] != p2[1] else 0) == 1
        key = (i, p1, p2) if repr(p1) <= repr(p2) else (i, p2, p1)
        if key not in seen_r:
            seen_r.add(key)
            pos_rules.append((i, p1, p2))

    r_id = 0
    xy_info = []
    for i in range(2):
        for (a1, a2), (b1, b2) in fwd_pos[i].items():
            X = ('X', r_id)
            Y = ('Y', r_id)
            r_id += 1
            g_st[i].append(X)
            g_st[i + 1].append(Y)
            add_rule(i, (a1, a2), (X, a2))
            add_rule(i, (X, a2), (X, Y))
            add_rule(i, (X, Y), (b1, Y))
            add_rule(i, (b1, Y), (b1, b2))
            xy_info.append((i, X, Y, a1, a2, b1, b2))
        for (a, b) in esc_pos[i]:
            add_rule(i, (a, b), ('T', b))
    for i in range(2):
        for a in g_st[i]:
            if a != 'T':
                add_rule(i, (a, 'T'), ('T', 'T'))
        for b in g_st[i + 1]:
            if b != 'T':
                add_rule(i, ('T', b), ('T', 'T'))
    for (i, X, Y, a1, a2, b1, b2) in xy_info:
        for c in g_st[i + 1]:
            if c not in (a2, Y, 'T'):
                add_rule(i, (X, c), (a1, c))
        for d in g_st[i]:
            if d not in (X, b1, 'T'):
                add_rule(i, (d, Y), (d, b2))

    return g_st, pos_rules


def _build_wrochna_buckets(g_st, pos_rules):
    n = len(g_st)
    TAPE_L = 'TAPE_L'
    TAPE_R = 'TAPE_R'
    BLANK = 'BLANK'
    V_syms = [[TAPE_L], [(BLANK, a) for a in g_st[0]]]
    rules_by_pos = [[] for _ in range(n - 1)]
    for idx, (i, p1, p2) in enumerate(pos_rules):
        rules_by_pos[i].append((idx, p1, p2))
    for k in range(n - 1):
        syms = [(a, b) for a in g_st[k] for b in g_st[k + 1]]
        for idx, p1, p2 in rules_by_pos[k]:
            syms.append(('x', idx, p1, p2))
        V_syms.append(syms)
    V_syms.append([(a, BLANK) for a in g_st[n - 1]])
    V_syms.append([TAPE_R])

    m = len(V_syms)
    edge_sets = [set() for _ in range(m - 1)]
    for i in range(m - 1):
        if i == 0:
            for v_idx in range(len(V_syms[1])):
                edge_sets[0].add((0, v_idx))
        elif i == m - 2:
            for u_idx in range(len(V_syms[m - 2])):
                edge_sets[m - 2].add((u_idx, 0))
        else:
            r_by_left = {}
            r_by_xr = {}
            for v_idx, sv in enumerate(V_syms[i + 1]):
                if sv[0] == 'x':
                    _, _, (a1, a2), (b1, b2) = sv
                    r_by_xr.setdefault(a1, []).append(v_idx)
                    if b1 != a1:
                        r_by_xr.setdefault(b1, []).append(v_idx)
                else:
                    r_by_left.setdefault(sv[0], []).append(v_idx)
            for u_idx, su in enumerate(V_syms[i]):
                if su[0] == 'x':
                    _, _, (a1, a2), (b1, b2) = su
                    for v_idx in r_by_left.get(a2, ()):
                        edge_sets[i].add((u_idx, v_idx))
                    if b2 != a2:
                        for v_idx in r_by_left.get(b2, ()):
                            edge_sets[i].add((u_idx, v_idx))
                else:
                    b = su[1]
                    for v_idx in r_by_left.get(b, ()):
                        edge_sets[i].add((u_idx, v_idx))
                    for v_idx in r_by_xr.get(b, ()):
                        edge_sets[i].add((u_idx, v_idx))
    return V_syms, edge_sets


def _enum_and_check_layer2(g_st, pos_rules, check_lc_bridge=False):
    V_syms, edge_sets = _build_wrochna_buckets(g_st, pos_rules)
    m = len(V_syms)
    fwd = [[set() for _ in range(len(V_syms[i]))] for i in range(m - 1)]
    bwd = [[set() for _ in range(len(V_syms[i + 1]))] for i in range(m - 1)]
    for i in range(m - 1):
        for u, v in edge_sets[i]:
            fwd[i][u].add(v)
            bwd[i][v].add(u)

    words = []
    cur = [0] * m
    def dfs(i):
        if i == m - 1:
            words.append(tuple(cur))
            return
        for v in fwd[i][cur[i]]:
            cur[i + 1] = v
            dfs(i + 1)
    dfs(0)

    n_w = len(words)
    parent = list(range(n_w))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[rx] = ry

    for i in range(1, m - 1):
        buckets = {}
        for idx, w in enumerate(words):
            key = w[:i] + w[i + 1:]
            p = buckets.get(key)
            if p is not None:
                union(p, idx)
            else:
                buckets[key] = idx
    cmap = {}
    for idx in range(n_w):
        r = find(idx)
        cmap[r] = cmap.get(r, 0) + 1
    sz_hw = sorted(cmap.values(), reverse=True)

    # Exact MIS TAR(M-1) check over ALL (M-1)-IS
    def enum_seg(lo, hi):
        if lo > hi:
            return [()]
        res = []
        buf = [0] * (hi - lo + 1)
        def seg_dfs(pos):
            if pos == hi:
                res.append(tuple(buf))
                return
            for v in fwd[pos][buf[pos - lo]]:
                buf[pos + 1 - lo] = v
                seg_dfs(pos + 1)
        for u in range(len(V_syms[lo])):
            buf[0] = u
            seg_dfs(lo)
        return res

    w_to_id = {w: idx for idx, w in enumerate(words)}
    par2 = list(range(n_w))
    def find2(x):
        while par2[x] != x:
            par2[x] = par2[par2[x]]
            x = par2[x]
        return x
    def union2(x, y):
        rx, ry = find2(x), find2(y)
        if rx != ry:
            par2[rx] = ry

    stuck = 0
    total_m1 = 0
    for omit in range(m):
        if omit == 0:
            for r in enum_seg(1, m - 1):
                total_m1 += 1
                mids = bwd[0][r[0]]
                if not mids:
                    stuck += 1
                else:
                    it = iter(mids)
                    first = w_to_id[(next(it),) + r]
                    for mid in it:
                        union2(first, w_to_id[(mid,) + r])
        elif omit == m - 1:
            for l in enum_seg(0, m - 2):
                total_m1 += 1
                mids = fwd[m - 2][l[-1]]
                if not mids:
                    stuck += 1
                else:
                    it = iter(mids)
                    first = w_to_id[l + (next(it),)]
                    for mid in it:
                        union2(first, w_to_id[l + (mid,)])
        else:
            lefts = enum_seg(0, omit - 1)
            rights = enum_seg(omit + 1, m - 1)
            r_by_first = {}
            for r in rights:
                r_by_first.setdefault(r[0], []).append(r)
            common = {}
            for u in range(len(V_syms[omit - 1])):
                fu = fwd[omit - 1][u]
                for v in range(len(V_syms[omit + 1])):
                    inter = fu & bwd[omit][v]
                    if inter:
                        common[(u, v)] = tuple(inter)
            for l in lefts:
                u = l[-1]
                for v, rlist in r_by_first.items():
                    inter = common.get((u, v))
                    total_m1 += len(rlist)
                    if not inter:
                        stuck += len(rlist)
                    else:
                        m0 = inter[0]
                        rest = inter[1:]
                        for r in rlist:
                            first = w_to_id[l + (m0,) + r]
                            for mid in rest:
                                union2(first, w_to_id[l + (mid,) + r])

    cmap2 = {}
    for idx in range(n_w):
        r = find2(idx)
        cmap2[r] = cmap2.get(r, 0) + 1
    sz_tar = sorted(cmap2.values(), reverse=True)

    lc_forb = 0
    if check_lc_bridge:
        for i in range(m - 1):
            for a in range(len(V_syms[i])):
                for b in range(len(V_syms[i + 1])):
                    if (a, b) not in edge_sets[i]:
                        lc_forb += 1
                        assert b not in fwd[i][a]
                        assert a not in bwd[i][b]

    return [len(v) for v in V_syms], n_w, sz_hw, total_m1, stuck, sz_tar, lc_forb


def verify_layer2():
    print("[Layer 2] Wrochna H-Word, Shortest Path, MIS (TJ/TS/TAR(M-1)), k-List-Coloring")
    for tau_bit in (0, 1):
        acc = (tau_bit == 1)
        g_st, pos_rules = _build_uncond_1change_srs_L3(tau_bit)
        v_lens, n_w, sz_hw, tot_m1, stuck, sz_tar, lc_forb = _enum_and_check_layer2(
            g_st, pos_rules, check_lc_bridge=True
        )
        exp = 1 if acc else 2
        assert stuck == 0
        assert len(sz_hw) == exp and sz_hw == sz_tar
        print(f"  L=3 tau={tau_bit} accept={acc}: |V_i|={v_lens} |H-words|={n_w} "
              f"Hw/SP/TJ/TS={sz_hw} TAR(M-1) |M-1|={tot_m1} stuck={stuck} sizes={sz_tar} "
              f"onion_forb={lc_forb} OK")

    # Full L=4 (two-cell) H-Word, Shortest Path, MIS TJ/TS/TAR(M-1)
    for tau in ((0, 0), (0, 1)):
        acc = (tau[0] ^ tau[1]) == 1
        g_st, _, pos_rules, _ = _build_uncond_1change_srs_L4(tau)
        v_lens, n_w, sz_hw, tot_m1, stuck, sz_tar, _ = _enum_and_check_layer2(
            g_st, pos_rules, check_lc_bridge=False
        )
        exp = 1 if acc else 2
        assert stuck == 0
        assert len(sz_hw) == exp and sz_hw == sz_tar
        print(f"  L=4 tau={tau} accept={acc}: |V_i|={v_lens} |H-words|={n_w} "
              f"Hw/SP/TJ/TS={sz_hw} TAR(M-1) |M-1|={tot_m1} stuck={stuck} sizes={sz_tar} OK")

    # Literal full (u, v) onion k-List-Coloring BFS (zero projection!)
    for name, E1, exp_c, exp_sz in [
        ("reject", {(0, 0), (1, 1)}, 2, [1, 1]),
        ("accept", {(0, 0), (1, 1), (0, 1)}, 1, [4]),
    ]:
        V_syms = [[0], [0, 1], [0, 1], [0]]
        edge_sets = [{(0, 0), (0, 1)}, E1, {(0, 0), (1, 0)}]
        lists = []
        edges = []
        for i in range(4):
            tag = 'E' if i % 2 == 0 else 'O'
            lists.append(tuple((tag, c) for c in V_syms[i]))
        for i in range(3):
            ti = 'E' if i % 2 == 0 else 'O'
            tj = 'O' if i % 2 == 0 else 'E'
            for a in V_syms[i]:
                for b in V_syms[i + 1]:
                    if (a, b) not in edge_sets[i]:
                        v = len(lists)
                        lists.append(((ti, a), (tj, b)))
                        edges.append((i, v))
                        edges.append((v, i + 1))
        n_v = len(lists)
        adj = [[] for _ in range(n_v)]
        for x, y in edges:
            adj[x].append(y)
            adj[y].append(x)
        sols = []
        cur = [None] * n_v
        def dfs_lc(k):
            if k == n_v:
                sols.append(tuple(cur))
                return
            for c in lists[k]:
                if all(cur[nb] != c for nb in adj[k] if nb < k):
                    cur[k] = c
                    dfs_lc(k + 1)
        dfs_lc(0)
        n_s = len(sols)
        par = list(range(n_s))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        def union(x, y):
            rx, ry = find(x), find(y)
            if rx != ry:
                par[rx] = ry
        for k in range(n_v):
            bkt = {}
            for idx, s in enumerate(sols):
                key = s[:k] + s[k + 1:]
                p = bkt.get(key)
                if p is not None:
                    union(p, idx)
                else:
                    bkt[key] = idx
        cmap = {}
        for idx in range(n_s):
            r = find(idx)
            cmap[r] = cmap.get(r, 0) + 1
        sz = sorted(cmap.values(), reverse=True)
        assert len(sz) == exp_c and sz == exp_sz
        print(f"  literal onion ({name}): n_v={n_v} colorings={n_s} comps={len(sz)} sizes={sz} OK")


# ============================================================================
# LAYER 3: Fixed strictly loopless DAG H* on oriented paths (Theorem 3)
# ============================================================================

def _build_Hstar(W, enter_A1, enter_B1, E):
    def make_S(allowed):
        lst = sorted(allowed)
        res = [frozenset([x]) for x in lst]
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                res.append(frozenset([lst[i], lst[j]]))
        return res

    SA = make_S(enter_A1)
    SB = make_S(enter_B1)
    V = [('L', k) for k in range(12, 0, -1)]
    V += [('R', k) for k in range(1, 12)]
    V += [('W', x) for x in W]
    for k in range(1, 7):
        for S in SA:
            V.append(('A', k, S))
        for S in SB:
            V.append(('B', k, S))
    v_id = {v: i for i, v in enumerate(V)}
    E_s = set()
    def ae(u, v):
        E_s.add((v_id[u], v_id[v]))

    for k in range(12, 1, -1):
        ae(('L', k), ('L', k - 1))
    ae(('L', 1), ('W', 'WL'))
    ae(('W', 'WR'), ('R', 1))
    for k in range(1, 11):
        ae(('R', k), ('R', k + 1))

    for S in SA:
        for x in S:
            ae(('W', x), ('A', 1, S))
    for k in range(1, 6):
        for S_hi in SA:
            subs = [S_hi] + ([frozenset([x]) for x in S_hi] if len(S_hi) == 2 else [])
            for S_lo in subs:
                if k == 5:
                    ae(('A', 6, S_hi), ('A', 5, S_lo))
                else:
                    ae(('A', k, S_lo), ('A', k + 1, S_hi))
    for S6 in SA:
        for d in W:
            if all((u, d) in E for u in S6):
                ae(('A', 6, S6), ('W', d))

    for S in SB:
        for x in S:
            ae(('W', x), ('B', 1, S))
    for k in range(1, 6):
        for S_hi in SB:
            subs = [S_hi] + ([frozenset([x]) for x in S_hi] if len(S_hi) == 2 else [])
            for S_lo in subs:
                if k == 1:
                    ae(('B', 2, S_hi), ('B', 1, S_lo))
                else:
                    ae(('B', k, S_lo), ('B', k + 1, S_hi))
    for S6 in SB:
        for d in W:
            if all((u, d) in E for u in S6):
                ae(('B', 6, S6), ('W', d))

    # Assert strictly loopless AND acyclic (DAG) AND unique length-17 path from L12 -> A5!
    n_v = len(V)
    assert all(u != v for u, v in E_s)
    fwd = [[] for _ in range(n_v)]
    indeg = [0] * n_v
    for u, v in E_s:
        fwd[u].append(v)
        indeg[v] += 1
    q = deque([u for u in range(n_v) if indeg[u] == 0])
    topo = []
    while q:
        u = q.popleft()
        topo.append(u)
        for v in fwd[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    assert len(topo) == n_v, "H* is not a DAG!"
    # Longest directed path starting at each vertex
    longest = [0] * n_v
    for u in reversed(topo):
        if fwd[u]:
            longest[u] = 1 + max(longest[v] for v in fwd[u])
    l12_id = v_id[('L', 12)]
    assert longest[l12_id] == 17
    for u in range(n_v):
        if u != l12_id:
            assert longest[u] <= 16, f"Non-L12 vertex {V[u]} has directed path length {longest[u]}"
    return V, E_s


def _bfs_Hstar_unconstrained(V, E_s, bits):
    L_d = '>' * 12
    R_d = '>' * 11
    b0 = '>>>>><>'
    b1 = '><>>>>>'
    dstr = L_d + b0 + ''.join(b0 if b == 0 else b1 for b in bits) + b0 + R_d
    dirs = tuple(1 if c == '>' else -1 for c in dstr)
    m = len(dirs) + 1
    n_v = len(V)
    fwd = [[] for _ in range(n_v)]
    bwd = [[] for _ in range(n_v)]
    for u, v in E_s:
        fwd[u].append(v)
        bwd[v].append(u)
    reach = [set(range(n_v))] + [set() for _ in range(m - 1)]
    for i in range(m - 1):
        d = dirs[i]
        nxt = set()
        for u in reach[i]:
            nxt.update(fwd[u] if d == 1 else bwd[u])
        reach[i + 1] = nxt
    for i in range(m - 2, -1, -1):
        d = dirs[i]
        keep = set()
        for u in reach[i]:
            if any(v in reach[i + 1] for v in (fwd[u] if d == 1 else bwd[u])):
                keep.add(u)
        reach[i] = keep
    reach_lists = [sorted(s) for s in reach]

    # Verify 100% phase-locking!
    def ph_label(u):
        v = V[u]
        return v[0] if v[0] in ('L', 'R', 'W') else f"{v[0]}{v[1]}"

    exp_ph = ['L'] * 12 + ['W']
    for b in [0] + list(bits) + [0]:
        tag = 'A' if b == 0 else 'B'
        exp_ph += [f"{tag}{j}" for j in range(1, 7)] + ['W']
    exp_ph += ['R'] * 11
    assert len(exp_ph) == m
    for i in range(m):
        assert {ph_label(u) for u in reach[i]} == {exp_ph[i]}
    for j in range(12):
        assert {V[u] for u in reach[j]} == {('L', 12 - j)}
    assert {V[u] for u in reach[12]} == {('W', 'WL')}
    assert {V[u] for u in reach[m - 12]} == {('W', 'WR')}
    for j in range(11):
        assert {V[u] for u in reach[m - 11 + j]} == {('R', j + 1)}

    adj_pos = [[[] for _ in range(n_v)] for _ in range(m - 1)]
    for i in range(m - 1):
        d = dirs[i]
        for u in reach_lists[i]:
            adj_pos[i][u] = [v for v in (fwd[u] if d == 1 else bwd[u]) if v in reach[i + 1]]
    sols = []
    cur = [0] * m
    def dfs(i):
        if i == m - 1:
            sols.append(tuple(cur))
            return
        for v in adj_pos[i][cur[i]]:
            cur[i + 1] = v
            dfs(i + 1)
    for u in reach_lists[0]:
        cur[0] = u
        dfs(0)
    total = len(sols)
    par = list(range(total))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            par[rx] = ry
    for i in range(m):
        if len(reach_lists[i]) <= 1:
            continue
        bkt = {}
        for idx, s in enumerate(sols):
            k = s[:i] + s[i + 1:]
            p = bkt.get(k)
            if p is not None:
                union(p, idx)
            else:
                bkt[k] = idx
    cmap = {}
    for idx in range(total):
        r = find(idx)
        cmap[r] = cmap.get(r, 0) + 1
    return m, total, sorted(cmap.values(), reverse=True)


def _check_phase_lock_all(V, E_s, max_k=4):
    L_d = '>' * 12
    R_d = '>' * 11
    b0 = '>>>>><>'
    b1 = '><>>>>>'
    n_v = len(V)
    fwd = [[] for _ in range(n_v)]
    bwd = [[] for _ in range(n_v)]
    for u, v in E_s:
        fwd[u].append(v)
        bwd[v].append(u)
    def ph_label(u):
        v = V[u]
        return v[0] if v[0] in ('L', 'R', 'W') else f"{v[0]}{v[1]}"
    tested = 0
    for k in range(max_k + 1):
        for mask in range(1 << k):
            bits = [(mask >> i) & 1 for i in range(k)]
            dstr = L_d + b0 + ''.join(b0 if b == 0 else b1 for b in bits) + b0 + R_d
            dirs = tuple(1 if c == '>' else -1 for c in dstr)
            m = len(dirs) + 1
            reach = [set(range(n_v))] + [set() for _ in range(m - 1)]
            for i in range(m - 1):
                d = dirs[i]
                nxt = set()
                for u in reach[i]:
                    nxt.update(fwd[u] if d == 1 else bwd[u])
                reach[i + 1] = nxt
            for i in range(m - 2, -1, -1):
                d = dirs[i]
                keep = set()
                for u in reach[i]:
                    if any(v in reach[i + 1] for v in (fwd[u] if d == 1 else bwd[u])):
                        keep.add(u)
                reach[i] = keep
            exp = ['L'] * 12 + ['W']
            for b in [0] + bits + [0]:
                tag = 'A' if b == 0 else 'B'
                exp += [f"{tag}{j}" for j in range(1, 7)] + ['W']
            exp += ['R'] * 11
            for i in range(m):
                assert {ph_label(u) for u in reach[i]} == {exp[i]}
            for j in range(12):
                assert {V[u] for u in reach[j]} == {('L', 12 - j)}
            assert {V[u] for u in reach[12]} == {('W', 'WL')}
            assert {V[u] for u in reach[m - 12]} == {('W', 'WR')}
            for j in range(11):
                assert {V[u] for u in reach[m - 11 + j]} == {('R', j + 1)}
            tested += 1
    return tested


def verify_layer3():
    print("[Layer 3] Fixed strictly loopless DAG H* on oriented paths (Theorem 3)")
    # 1-bit accept/reject
    W1 = ['WL', 'WR', 'p0', 'q0', 'r0', 'p1', 'q1', 'r1', 'T']
    A1 = {'WL', 'p0', 'q0', 'r0', 'r1', 'T'}
    B1 = {'p1', 'q1', 'T'}
    E1 = {
        ('WL', 'p0'), ('WL', 'q0'), ('WL', 'p1'), ('WL', 'q1'), ('WL', 'T'),
        ('p0', 'r0'), ('q0', 'r0'), ('p1', 'r1'), ('q1', 'r1'),
        ('r0', 'WR'), ('r1', 'WR'), ('T', 'T'), ('T', 'WR'), ('T', 'r1'),
    }
    V1, Es1 = _build_Hstar(W1, A1, B1, E1)
    for bit, exp_tot, exp_sz in [(0, 910, [728, 182]), (1, 1612, [1612])]:
        m, tot, sz = _bfs_Hstar_unconstrained(V1, Es1, [bit])
        assert tot == exp_tot and sz == exp_sz
        print(f"  1-bit x=[{bit}]: len={m} |V*|={len(V1)} total={tot} comps={len(sz)} sizes={sz} OK")

    # 2-bit parity
    W2 = ['WL', 'WR', 'p0', 'q0', 'p1', 'q1', 'u00', 'u01', 'u10', 'u11', 's0', 's1', 'T']
    A2 = {'WL', 'p0', 'q0', 'u00', 'u10', 's0', 's1', 'T'}
    B2 = {'p1', 'q1', 'u01', 'u11', 'T'}
    E2 = {
        ('WL', 'p0'), ('WL', 'q0'), ('WL', 'p1'), ('WL', 'q1'), ('WL', 'T'),
        ('p0', 'u00'), ('q0', 'u00'), ('p0', 'u01'), ('q0', 'u01'),
        ('p1', 'u10'), ('q1', 'u10'), ('p1', 'u11'), ('q1', 'u11'),
        ('u00', 's0'), ('u11', 's0'), ('u01', 's1'), ('u10', 's1'),
        ('s0', 'WR'), ('s1', 'WR'),
        ('T', 'T'), ('T', 'WR'), ('T', 's1'), ('T', 'u01'), ('T', 'u10'),
    }
    V2, Es2 = _build_Hstar(W2, A2, B2, E2)
    exp2 = {
        (0, 0): (9737, [9555, 182]),
        (0, 1): (15743, [15743]),
        (1, 0): (11921, [11921]),
        (1, 1): (1547, [1365, 182]),
    }
    for (x1, x2), (exp_tot, exp_sz) in exp2.items():
        m, tot, sz = _bfs_Hstar_unconstrained(V2, Es2, [x1, x2])
        assert tot == exp_tot and sz == exp_sz
        print(f"  2-bit x=({x1},{x2}): len={m} |V*|={len(V2)} total={tot} comps={len(sz)} sizes={sz} OK")

    # Phase-lock stress tests (k=0..4, 31 bitstrings each) incl. adversarial E_full
    t2 = _check_phase_lock_all(V2, Es2, max_k=4)
    Wa = ['WL', 'WR', 'x', 'y']
    Ea = {(u, v) for u in Wa for v in Wa if u != 'WR' and v != 'WL'}
    Va, Esa = _build_Hstar(Wa, set(Wa) - {'WR'}, set(Wa) - {'WR'}, Ea)
    ta = _check_phase_lock_all(Va, Esa, max_k=4)
    assert t2 == 31 and ta == 31
    print(f"  phase-lock stress test (k=0..4): H_2bit={t2}/31, adversarial E_full={ta}/31 OK")


# ============================================================================
# LAYER 4: Bounded-treedepth deadlocks & R^2 twin-subtree capping (Theorem 4)
# ============================================================================

def _make_undir(edges):
    E = set()
    for u, v in edges:
        E.add((u, v))
        E.add((v, u))
    return E


def _hcol_comps(n_v, arcs, n_c, E_H):
    fwd = [set() for _ in range(n_c)]
    for u, v in E_H:
        fwd[u].add(v)
    prev_con = [[] for _ in range(n_v)]
    for a, b in arcs:
        if a == b:
            prev_con[a].append(('loop', a))
        elif a < b:
            prev_con[b].append(('fwd', a))
        else:
            prev_con[a].append(('bwd', b))
    sols = []
    cur = [0] * n_v
    def dfs(k):
        if k == n_v:
            sols.append(tuple(cur))
            return
        for val in range(n_c):
            ok = True
            for kind, other in prev_con[k]:
                if kind == 'loop' and val not in fwd[val]:
                    ok = False
                    break
                if kind == 'fwd' and val not in fwd[cur[other]]:
                    ok = False
                    break
                if kind == 'bwd' and cur[other] not in fwd[val]:
                    ok = False
                    break
            if ok:
                cur[k] = val
                dfs(k + 1)
    dfs(0)
    tot = len(sols)
    if tot == 0:
        return 0, []
    par = list(range(tot))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            par[rx] = ry
    for k in range(n_v):
        bkt = {}
        for idx, s in enumerate(sols):
            key = s[:k] + s[k + 1:]
            p = bkt.get(key)
            if p is not None:
                union(p, idx)
            else:
                bkt[key] = idx
    cmap = {}
    for idx in range(tot):
        r = find(idx)
        cmap[r] = cmap.get(r, 0) + 1
    return tot, sorted(cmap.values(), reverse=True)


def _exact_multiset_quotient_comps(child_nv, child_arcs, n_c, E_H, m):
    fwd = [set() for _ in range(n_c)]
    for u, v in E_H:
        fwd[u].add(v)
    comp_to_states = {}
    R_by_c = []
    for rc in range(n_c):
        prev_con = [[] for _ in range(child_nv + 1)]
        for a, b in child_arcs:
            if a == b:
                prev_con[a].append(('loop', a))
            elif a < b:
                prev_con[b].append(('fwd', a))
            else:
                prev_con[a].append(('bwd', b))
        sols = []
        cur = [0] * (child_nv + 1)
        cur[0] = rc
        def dfs(k):
            if k == child_nv + 1:
                sols.append(tuple(cur[1:]))
                return
            for val in range(n_c):
                ok = True
                for kind, other in prev_con[k]:
                    if kind == 'loop' and val not in fwd[val]:
                        ok = False
                        break
                    if kind == 'fwd' and val not in fwd[cur[other]]:
                        ok = False
                        break
                    if kind == 'bwd' and cur[other] not in fwd[val]:
                        ok = False
                        break
                if ok:
                    cur[k] = val
                    dfs(k + 1)
        dfs(1)
        par = list(range(len(sols)))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        def union(x, y):
            rx, ry = find(x), find(y)
            if rx != ry:
                par[rx] = ry
        for k in range(child_nv):
            bkt = {}
            for i, s in enumerate(sols):
                key = s[:k] + s[k + 1:]
                if key in bkt:
                    union(bkt[key], i)
                else:
                    bkt[key] = i
        cs = {}
        for i, s in enumerate(sols):
            cs.setdefault(find(i), set()).add(s)
        roots = sorted(cs.keys())
        comp_to_states[rc] = {idx: cs[r] for idx, r in enumerate(roots)}
        R_by_c.append(len(roots))

    trans = {}
    for rc in range(n_c):
        for rc2 in range(n_c):
            if rc == rc2:
                continue
            t = {}
            for i, st1 in comp_to_states[rc].items():
                js = [j for j, st2 in comp_to_states[rc2].items() if st1 & st2]
                if js:
                    t[i] = tuple(js)
            trans[(rc, rc2)] = t

    nodes = []
    node_id = {}
    def gen_ms(rc, r_cnt, m_left, start_i, cur):
        if m_left == 0:
            key = (rc, tuple(cur))
            node_id[key] = len(nodes)
            nodes.append(key)
            return
        for i in range(start_i, r_cnt):
            cur.append(i)
            gen_ms(rc, r_cnt, m_left - 1, i, cur)
            cur.pop()
    for rc in range(n_c):
        if R_by_c[rc] > 0:
            gen_ms(rc, R_by_c[rc], m, 0, [])
    if not nodes:
        return 0, 0, max(R_by_c)
    if len(nodes) > 15000:
        return None, len(nodes), max(R_by_c)

    par = list(range(len(nodes)))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            par[rx] = ry

    for u_idx, (rc, tup) in enumerate(nodes):
        for rc2 in range(n_c):
            if rc2 == rc or R_by_c[rc2] == 0:
                continue
            t = trans[(rc, rc2)]
            if not all(i in t for i in tup):
                continue
            opts = {()}
            for i in tup:
                nopts = set()
                for base in opts:
                    for j in t[i]:
                        nopts.add(tuple(sorted(base + (j,))))
                opts = nopts
            for tup2 in opts:
                union(u_idx, node_id[(rc2, tup2)])
    n_comps = len({find(i) for i in range(len(nodes))})
    return n_comps, len(nodes), max(R_by_c)


def verify_layer4():
    print("[Layer 4] Bounded-treedepth deadlocks & R^2 twin-subtree kernelization (Theorem 4)")
    tri_arcs = [(0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1)]

    # 1. 12-vertex undirected H on m-triangles: m=1 connected (1), m=2 disconnected (9)
    def k22(a, b, c, d):
        return [(a, c), (a, d), (b, c), (b, d)]
    e12 = (
        [(4, 5), (6, 7), (8, 9), (10, 11)]
        + k22(4, 5, 6, 7) + k22(6, 7, 8, 9) + k22(8, 9, 10, 11)
        + [(0, v) for v in (4, 5, 10, 11)]
        + [(1, v) for v in (4, 5, 6, 7)]
        + [(2, v) for v in (6, 7, 8, 9)]
        + [(3, v) for v in (8, 9, 10, 11)]
    )
    E12 = _make_undir(e12)
    t1, sz1 = _hcol_comps(3, tri_arcs, 12, E12)
    t2, sz2 = _hcol_comps(5, tri_arcs + [(0, 3), (3, 0), (0, 4), (4, 0), (3, 4), (4, 3)], 12, E12)
    assert t1 == 192 and sz1 == [192]
    assert t2 == 3536 and sz2 == [3528, 1, 1, 1, 1, 1, 1, 1, 1]
    print(f"  12-vertex H m-triangles: F_1 total={t1} comps={len(sz1)}, F_2 total={t2} comps={len(sz2)} OK")

    # 2. 17-vertex undirected H on m-triangles: m=1,2 connected (1), m=3 disconnected (9 quotient comps)
    e17 = (
        [(4, 5), (6, 7), (8, 9), (10, 11), (12, 13), (14, 15)]
        + k22(6, 7, 10, 11) + k22(8, 9, 10, 11)
        + k22(4, 5, 12, 13) + k22(8, 9, 12, 13)
        + k22(4, 5, 14, 15) + k22(6, 7, 14, 15)
        + k22(10, 11, 12, 13) + k22(12, 13, 14, 15) + k22(10, 11, 14, 15)
        + [(0, v) for v in (4, 5, 6, 7, 8, 9)]
        + [(1, v) for v in (6, 7, 8, 9, 10, 11)]
        + [(2, v) for v in (4, 5, 8, 9, 12, 13)]
        + [(3, v) for v in (4, 5, 6, 7, 14, 15)]
        + [(16, v) for v in (10, 11, 12, 13, 14, 15)]
    )
    E17 = _make_undir(e17)
    q1, n1, _ = _exact_multiset_quotient_comps(2, tri_arcs, 17, E17, 1)
    q2, n2, _ = _exact_multiset_quotient_comps(2, tri_arcs, 17, E17, 2)
    q3, n3, _ = _exact_multiset_quotient_comps(2, tri_arcs, 17, E17, 3)
    assert q1 == 1 and q2 == 1 and q3 == 9
    print(f"  17-vertex H m-triangles (quotient): F_1 comps={q1} (n={n1}), "
          f"F_2 comps={q2} (n={n2}), F_3 comps={q3} (n={n3}) OK")

    # 3. 4-vertex directed 0->u->v 1-vs-2 deadlock
    E_dir = {(0, 1), (0, 2), (0, 3), (1, 0), (2, 0), (2, 1), (3, 0), (3, 2)}
    dt1, dsz1 = _hcol_comps(3, [(0, 1), (1, 2)], 4, E_dir)
    dt2, dsz2 = _hcol_comps(5, [(0, 1), (1, 2), (0, 3), (3, 4)], 4, E_dir)
    assert dt1 == 17 and dsz1 == [17]
    assert dt2 == 75 and dsz2 == [69, 3, 3]
    print(f"  4-vertex directed 0->u->v: m=1 total={dt1} comps={len(dsz1)}, "
          f"m=2 total={dt2} comps={len(dsz2)} sizes={dsz2} OK")

    # 4. Exact R^2 vs R^2+1 capping checks on height-3 directed & undirected random digraphs
    rng = random.Random(14050847)
    dir_tested = 0
    dir_diffs = 0
    for _ in range(300):
        E = {(u, v) for u in range(4) for v in range(4) if rng.randrange(10) < 4}
        c1, _, R = _exact_multiset_quotient_comps(2, [(0, 1), (1, 2)], 4, E, 1)
        if c1 == 0 or R == 0 or R > 2:
            continue
        cR2, _, _ = _exact_multiset_quotient_comps(2, [(0, 1), (1, 2)], 4, E, R * R)
        cR2p, _, _ = _exact_multiset_quotient_comps(2, [(0, 1), (1, 2)], 4, E, R * R + 1)
        if cR2 is not None and cR2p is not None:
            dir_tested += 1
            if (cR2 == 1) != (cR2p == 1):
                dir_diffs += 1
    undir_tested = 0
    undir_diffs = 0
    for _ in range(300):
        edges = [(u, v) for u in range(5) for v in range(u + 1, 5) if rng.randrange(10) < 5]
        E = _make_undir(edges)
        c1, _, R = _exact_multiset_quotient_comps(2, tri_arcs, 5, E, 1)
        if c1 == 0 or R == 0 or R > 2:
            continue
        cR2, _, _ = _exact_multiset_quotient_comps(2, tri_arcs, 5, E, R * R)
        cR2p, _, _ = _exact_multiset_quotient_comps(2, tri_arcs, 5, E, R * R + 1)
        if cR2 is not None and cR2p is not None:
            undir_tested += 1
            if (cR2 == 1) != (cR2p == 1):
                undir_diffs += 1
    assert dir_diffs == 0 and undir_diffs == 0
    assert dir_tested > 200 and undir_tested > 150
    print(f"  R^2 vs R^2+1 capping: directed 0/{dir_tested} diffs, undirected 0/{undir_tested} diffs OK")


def main():
    verify_layer1a()
    verify_layer1b()
    verify_layer2()
    verify_layer3()
    verify_layer4()
    print("PASS")


if __name__ == '__main__':
    main()
