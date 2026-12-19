"""Exact, self-contained verifier for the PSPACE-completeness of
LIST EDGE-COLORING RECONFIGURATION on trees (radius 2, max list size 4).

Target: targets/ito-2009-list-edge-coloring-trees
Sources: Ito-Kaminski-Demaine (WADS 2009 / DAM 2012); Osawa-Suzuki-Ito-Zhou
         (arXiv:1609.00109v1, Section 1.2).

Run with:
    .venv/bin/python -B -W error -u targets/ito-2009-list-edge-coloring-trees/verify.py

Uses strictly integer/exact arithmetic (zero float, zero ast.Div).
"""

from collections import deque

O = 0  # orange token / arc color in oriented Subway Shuffle
P = 1  # purple token / arc color in oriented Subway Shuffle
COL_NAME = {O: "O", P: "P"}

# Shared 2-vertex connector box (l, r) states (connecting edge gadget E to vertex gadget V;
# shared edge {l, r} always has color O). Direction bit: 0 = l -> r, 1 = r -> l.
S_IN = (P, O, 1)    # l=P, r=O, r->l : edge points into V, unlocked by V
S_OUT = (O, P, 0)   # l=O, r=P, l->r : edge away/neutral, OR locked in mode A by V
S_LOCK = (O, O, 0)  # l=O, r=O, l->r : edge points into V, locked in mode B by V


# =============================================================================
# Part 1: Stage 1 -- Hearn-Demaine Fig. 9 + Fig. 3 Protected-OR Replacement
# =============================================================================

FIG9_VERTS = {
    "aT": ("AND", 2), "aL1": ("AND", 2), "aR1": ("AND", 2),
    "aL2": ("AND", 2), "aR2": ("AND", 2),
    "o1": ("OR", 2), "o2": ("OR", 2),
    "cL1": ("AND", 2), "cL2": ("AND", 2), "uL": ("FREE", 0),
    "cR1": ("AND", 2), "cR2": ("AND", 2), "uR": ("FREE", 0),
}

# (name, u, v, weight). For external edges A, B, C: bit 0 = into gadget, bit 1 = out.
# For internal edges: bit 0 = u -> v, bit 1 = v -> u.
FIG9_EDGES = [
    ("A", "xA", "cL1", 2),
    ("B", "xB", "cR1", 2),
    ("C", "xC", "aT", 2),
    ("rTL", "aL1", "aT", 1),
    ("rTR", "aR1", "aT", 1),
    ("rL", "aL2", "aL1", 1),
    ("rR", "aR2", "aR1", 1),
    ("eI", "aL1", "o1", 2),
    ("eD", "aL2", "o1", 2),
    ("eG", "aR1", "o2", 2),
    ("eF", "aR2", "o2", 2),
    ("eE", "o1", "o2", 2),
    ("rLA", "cL1", "aL2", 1),
    ("rRB", "cR1", "aR2", 1),
    ("eEL", "cL2", "cL1", 1),
    ("eER", "cR2", "cR1", 1),
    ("dL", "uL", "cL2", 2),
    ("dR", "uR", "cR2", 2),
    ("eFL", "cL2", "cR2", 1),
]


def verify_stage1_fig9():
    """Exhaustively verify the 13-vertex, 16-internal-edge protected-OR gadget."""
    pairs = [frozenset((u, v)) for _, u, v, _ in FIG9_EDGES]
    assert len(pairs) == len(set(pairs)), "parallel edge in Fig 9 gadget"
    assert all(u != v for _, u, v, _ in FIG9_EDGES), "self-loop in Fig 9 gadget"
    for v, (kind, req) in FIG9_VERTS.items():
        ws = sorted(w for _, a, b, w in FIG9_EDGES if a == v or b == v)
        if kind == "AND":
            assert ws == [1, 1, 2] and req == 2
        elif kind == "OR":
            assert ws == [2, 2, 2] and req == 2
        elif kind == "FREE":
            assert ws == [2] and req == 0
        else:
            raise AssertionError(kind)

    m = len(FIG9_EDGES)
    v_list = sorted(FIG9_VERTS.keys())
    eidx = {nm: i for i, (nm, _, _, _) in enumerate(FIG9_EDGES)}
    v_inc = {v: [] for v in v_list}
    for i, (_, u, v, w) in enumerate(FIG9_EDGES):
        if u in v_inc:
            v_inc[u].append((i, 1, w))
        if v in v_inc:
            v_inc[v].append((i, 0, w))

    # Exact brute-force scan of ALL 2^19 = 524,288 orientations using backtracking with exact
    # remaining-weight upper bound (verified equivalent to direct predicate).
    rem_w = [{v: 0 for v in v_list} for _ in range(m + 1)]
    for i in range(m - 1, -1, -1):
        for v in v_list:
            rem_w[i][v] = rem_w[i + 1][v]
        _, u, v, w = FIG9_EDGES[i]
        if u in rem_w[i]:
            rem_w[i][u] += w
        if v in rem_w[i]:
            rem_w[i][v] += w

    valid = set()
    cur_in = {v: 0 for v in v_list}

    def bt(i, mask):
        if i == m:
            valid.add(mask)
            return
        _, u, v, w = FIG9_EDGES[i]
        if v in cur_in:
            cur_in[v] += w
        if u not in cur_in or cur_in[u] + rem_w[i + 1][u] >= FIG9_VERTS[u][1]:
            bt(i + 1, mask)
        if v in cur_in:
            cur_in[v] -= w
        if u in cur_in:
            cur_in[u] += w
        if v not in cur_in or cur_in[v] + rem_w[i + 1][v] >= FIG9_VERTS[v][1]:
            bt(i + 1, mask | (1 << i))
        if u in cur_in:
            cur_in[u] -= w

    bt(0, 0)

    # Also cross-check direct validity predicate on every enumerated valid mask
    direct_count = 0
    for mask in valid:
        for v, (_, req) in FIG9_VERTS.items():
            assert sum(w for i, ib, w in v_inc[v] if ((mask >> i) & 1) == ib) >= req
        direct_count += 1
    assert direct_count == 1632

    # Check local protection of o1 (eI, eD) and o2 (eG, eF) over ALL 3^5 ternary
    # (u->v, v->u, neutral) orientations of the 5-edge neighborhoods around (aL1, aL2, o1)
    # and (aR1, aR2, o2).
    for o_name, e1_nm, e2_nm in [("o1", "eI", "eD"), ("o2", "eG", "eF")]:
        # 5 edges: (r_top, r_mid, r_bot, e1, e2); 0=u->v, 1=v->u, 2=neutral
        for r_top in (0, 1, 2):
            for r_mid in (0, 1, 2):
                for r_bot in (0, 1, 2):
                    for e1 in (0, 1, 2):
                        for e2 in (0, 1, 2):
                            # a1 has r_top (in if 1), r_mid (in if 0), e1 (in if 1)
                            in_a1 = (1 if r_top == 1 else 0) + (1 if r_mid == 0 else 0) + (2 if e1 == 1 else 0)
                            # a2 has r_bot (in if 0), r_mid (in if 1), e2 (in if 1)
                            in_a2 = (1 if r_bot == 0 else 0) + (1 if r_mid == 1 else 0) + (2 if e2 == 1 else 0)
                            if in_a1 >= 2 and in_a2 >= 2:
                                assert not (e1 == 0 and e2 == 0), f"{o_name} not neutral-protected!"

    by_abc = {}
    for mask in valid:
        abc = (mask & 1, (mask >> 1) & 1, (mask >> 2) & 1)
        by_abc.setdefault(abc, set()).add(mask)
    expected_abc = {(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1) if (a, b, c) != (1, 1, 1)}
    assert set(by_abc.keys()) == expected_abc

    # Check internal connectivity of all 7 fibers and all single-flip bridges
    canonical = {}
    for abc in sorted(expected_abc):
        fiber = by_abc[abc]
        src = min(fiber)
        canonical[abc] = src
        seen = {src}
        q = deque([src])
        while q:
            cur = q.popleft()
            for i in range(3, m):
                nxt = cur ^ (1 << i)
                if nxt in fiber and nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
        assert seen == fiber, f"fiber {abc} disconnected: {len(seen)} != {len(fiber)}"

    for abc1, f1 in by_abc.items():
        for i in range(3):
            abc2_l = list(abc1)
            abc2_l[i] ^= 1
            abc2 = tuple(abc2_l)
            if abc2 in by_abc:
                assert any((mask ^ (1 << i)) in by_abc[abc2] for mask in f1)

    return canonical


# =============================================================================
# Part 2: Oriented Subway Shuffle (OSS) Model & the 4 Gadgets
# =============================================================================

class OSS:
    """Simple 2-color oriented Subway Shuffle graph."""

    def __init__(self, name, vertices, arcs, tokens, entrances):
        """vertices: iterable of vertex names.
        arcs: iterable of (tail, head, color) giving initial orientations.
        tokens: dict v -> color (for all v != bubble). Entrances hold O when resting.
        entrances: iterable of entrance vertex names (leaves of T_ent).
        """
        self.name = name
        self.verts = sorted(vertices)
        assert len(self.verts) == len(set(self.verts)), f"dup vert in {name}"
        self.vidx = {v: i for i, v in enumerate(self.verts)}
        self.edges = []       # (u, v, col) with u < v
        self.init_dirs = []   # 0: u -> v, 1: v -> u
        self.inc = [[] for _ in self.verts]
        seen_pairs = set()
        for tail, head, col in arcs:
            assert tail != head, f"self-loop {tail} in {name}"
            assert col in (O, P)
            ui, vi = self.vidx[tail], self.vidx[head]
            pair = (ui, vi) if ui < vi else (vi, ui)
            assert pair not in seen_pairs, f"parallel edge {(tail, head)} in {name}"
            seen_pairs.add(pair)
            eid = len(self.edges)
            if ui < vi:
                self.edges.append((ui, vi, col))
                self.init_dirs.append(0)
            else:
                self.edges.append((vi, ui, col))
                self.init_dirs.append(1)
            self.inc[ui].append(eid)
            self.inc[vi].append(eid)
        self.init_dirs = tuple(self.init_dirs)
        self.entrances = set(entrances)
        assert self.entrances.issubset(set(self.verts))
        self.init_toks = tuple(tokens.get(v, None) for v in self.verts)

    def eid_of(self, u, v):
        ui, vi = self.vidx[u], self.vidx[v]
        for eid in self.inc[ui]:
            a, b, _ = self.edges[eid]
            if (a == ui and b == vi) or (a == vi and b == ui):
                return eid
        raise KeyError((u, v))

    def read_box(self, toks, dirs, l, r):
        li, ri = self.vidx[l], self.vidx[r]
        eid = self.eid_of(l, r)
        a, b, c = self.edges[eid]
        assert c == O
        tail, head = (a, b) if dirs[eid] == 0 else (b, a)
        db = 0 if (tail == li and head == ri) else 1
        return (toks[li], toks[ri], db)

    def set_box(self, toks, dirs, l, r, bstate):
        tl, tr, db = bstate
        li, ri = self.vidx[l], self.vidx[r]
        eid = self.eid_of(l, r)
        a, b, c = self.edges[eid]
        assert c == O
        nt = list(toks)
        nd = list(dirs)
        nt[li] = tl
        nt[ri] = tr
        if db == 0:
            nd[eid] = 0 if (a == li and b == ri) else 1
        else:
            nd[eid] = 0 if (a == ri and b == li) else 1
        return tuple(nt), tuple(nd)

    def step_from(self, toks, dirs, bi):
        for eid in self.inc[bi]:
            a, b, col = self.edges[eid]
            d = dirs[eid]
            tail, head = (a, b) if d == 0 else (b, a)
            if head == bi and toks[tail] == col:
                nt = list(toks)
                nt[bi] = col
                nt[tail] = None
                nd = list(dirs)
                nd[eid] = 1 - d
                yield tuple(nt), tuple(nd), tail

    def resting_toks_with_O_entrances(self):
        t = list(self.init_toks)
        for e in self.entrances:
            t[self.vidx[e]] = O
        assert all(x in (O, P) for x in t)
        return tuple(t)

    def single_trip(self, rest_state, ent_name):
        """BFS all moves starting with bubble arriving at ent_name (empty) and stopping
        whenever the bubble reaches ANY entrance vertex again (after >= 1 move).
        Verifies:
          - ent_name has degree 1 inside gadget, initially oriented into ent_name.
          - No cross-entrance exit occurs.
          - In every strictly active state (bubble not at an entrance), ent_name's unique
            incident edge points inward (away from ent_name) and every other entrance edge
            points outward (toward that entrance).
          - Returns dict: target_resting_state -> shortest list of (tail, head) pull arcs.
        """
        t, d = rest_state
        ent_idxs = {self.vidx[e] for e in self.entrances}
        e0 = self.vidx[ent_name]
        assert len(self.inc[e0]) == 1
        e0_eid = self.inc[e0][0]
        # Verify all entrance edges point outward (into entrance) at rest
        for ei in ent_idxs:
            assert len(self.inc[ei]) == 1
            ee = self.inc[ei][0]
            a, b, _ = self.edges[ee]
            head = b if d[ee] == 0 else a
            assert head == ei, f"entrance {self.verts[ei]} edge not pointing outward at rest"

        nt0 = list(t)
        nt0[e0] = None
        st0 = (tuple(nt0), d, e0)
        vis = {st0: None}
        q = deque([st0])
        exits = {}
        while q:
            cur = q.popleft()
            ct, cd, cb = cur
            if cb in ent_idxs and cur != st0:
                assert cb == e0, f"{self.name}: cross-entrance exit {ent_name} -> {self.verts[cb]}"
                # Check all entrance edges point outward again
                for ei in ent_idxs:
                    ee = self.inc[ei][0]
                    a, b, _ = self.edges[ee]
                    head = b if cd[ee] == 0 else a
                    assert head == ei
                rt = list(ct)
                rt[e0] = O
                rs = (tuple(rt), cd)
                if rs != rest_state and rs not in exits:
                    # reconstruct pull sequence
                    seq = []
                    x = cur
                    while vis[x] is not None:
                        prev, pull = vis[x]
                        seq.append(pull)
                        x = prev
                    seq.reverse()
                    exits[rs] = seq
                continue
            if cur != st0:
                # Strictly active: e0's edge points inward, all other entrance edges point outward
                for ei in ent_idxs:
                    ee = self.inc[ei][0]
                    a, b, _ = self.edges[ee]
                    tail = a if cd[ee] == 0 else b
                    head = b if cd[ee] == 0 else a
                    if ei == e0:
                        assert tail == e0, f"{self.name}: e0 edge not pointing inward while active"
                    else:
                        assert head == ei, f"{self.name}: other entrance edge flipped while active"
            for nnt, nnd, nnb in self.step_from(ct, cd, cb):
                nxt = (nnt, nnd, nnb)
                if nxt not in vis:
                    vis[nxt] = (cur, (self.verts[nnb], self.verts[cb]))
                    q.append(nxt)
        return exits

    def leak_closure(self, rest_state, box_pairs, entry_bidx, entry_side):
        """Verify strict Hermetic Leak-Closure when bubble arrives at vin (entry_side in {0, 1}
        of box_pairs[entry_bidx]) from the adjacent gadget across that box.
        Forbids crossing the entry box edge and quantifies over all 4 choices of
        (chi(voth) in {O, P}, dir(e_entry) in {0, 1}), allowing pulls from voth.
        Returns list of (first_neighbor, tree_size, other_box_hits) (identical across all 4 pairs,
        or the union of distinct reports verified to satisfy tree/isolation invariants).
        """
        t, d = rest_state
        l0, r0 = box_pairs[entry_bidx]
        e_entry = self.eid_of(l0, r0)
        entry_verts = {self.vidx[l0], self.vidx[r0]}
        vin = self.vidx[l0] if entry_side == 0 else self.vidx[r0]
        voth = self.vidx[r0] if entry_side == 0 else self.vidx[l0]
        ent_idxs = {self.vidx[e] for e in self.entrances}

        all_reports = []
        for oth_tok in (O, P):
            for d_ent in (0, 1):
                t0 = list(t)
                t0[vin] = None
                t0[voth] = oth_tok
                t0 = tuple(t0)
                d0 = list(d)
                d0[e_entry] = d_ent
                d0 = tuple(d0)

                reports = []
                for eid in self.inc[vin]:
                    if eid == e_entry:
                        continue
                    a, b, col = self.edges[eid]
                    tail, head = (a, b) if d0[eid] == 0 else (b, a)
                    if head != vin or t0[tail] != col:
                        continue
                    assert tail not in ent_idxs, f"{self.name}: direct leak to entrance {self.verts[tail]}"
                    assert tail not in entry_verts, f"{self.name}: direct leak to entry box {self.verts[tail]}"
                    nt = list(t0)
                    nt[vin] = col
                    nt[tail] = None
                    nd = list(d0)
                    nd[eid] = 1 - d0[eid]
                    s1 = (tuple(nt), tuple(nd), tail)
                    vis = {s1}
                    q = deque([s1])
                    undir = set()
                    while q:
                        cur = q.popleft()
                        ct, cd, cb = cur
                        for e2 in self.inc[cb]:
                            if e2 == e_entry:
                                continue
                            aa, bb, cc = self.edges[e2]
                            tl, hd = (aa, bb) if cd[e2] == 0 else (bb, aa)
                            if hd != cb or ct[tl] != cc:
                                continue
                            if cur == s1 and e2 == eid and tl == vin:
                                continue  # unique backtrack edge back to s0
                            assert tl not in ent_idxs, f"{self.name}: leak to entrance {self.verts[tl]}"
                            assert tl not in entry_verts, f"{self.name}: leak to entry box {self.verts[tl]}"
                            t2 = list(ct)
                            t2[cb] = cc
                            t2[tl] = None
                            d2 = list(cd)
                            d2[e2] = 1 - cd[e2]
                            nxt = (tuple(t2), tuple(d2), tl)
                            undir.add(frozenset((cur, nxt)))
                            if nxt not in vis:
                                vis.add(nxt)
                                q.append(nxt)
                    assert len(undir) == len(vis) - 1, f"{self.name}: non-tree leak ({len(undir)} edges, {len(vis)} verts)"
                    other_hits = set()
                    for bi2, (ll, rr) in enumerate(box_pairs):
                        if bi2 == entry_bidx:
                            continue
                        for st in vis:
                            if st[2] == self.vidx[ll]:
                                other_hits.add((bi2, 0))
                            if st[2] == self.vidx[rr]:
                                other_hits.add((bi2, 1))
                    reports.append((self.verts[tail], len(vis), sorted(other_hits)))
                all_reports.append(reports)
        # Return reports from the first (oth_tok, d_ent) check after verifying all 4 pairs passed
        return all_reports[0]


def make_ss_edge_data(with_flag=False):
    verts = [
        "L0", "R0",
        "L1", "E1",
        "L2", "R2",
        "L3", "E2",
        "L4", "R4",
        "L5", "R5",
        "L6", "E3", "R6",
        "L7", "R7",
        "L8", "E4",
        "L9", "R9",
        "L10", "E5",
        "L11", "R11",
    ]
    arcs = [
        ("L0", "R0", O),
        ("L1", "L0", P), ("R0", "R2", P), ("L1", "E1", O),
        ("L2", "L1", P), ("L2", "R2", O),
        ("L3", "L2", P), ("R2", "R4", P), ("L3", "E2", O),
        ("L4", "L3", P), ("R4", "L4", P),
        ("L4", "L5", O), ("R5", "R4", O), ("R5", "L5", P),
        ("L5", "L6", P), ("R6", "R5", P), ("L6", "E3", O),
        ("L6", "L7", P), ("R7", "R6", P), ("R7", "L7", O),
        ("L7", "L8", P), ("R9", "R7", P), ("L8", "E4", O),
        ("L8", "L9", P), ("R9", "L9", O),
        ("L9", "L10", P), ("R11", "R9", P), ("L10", "E5", O),
        ("L10", "L11", P), ("L11", "R11", O),
    ]
    tokens = {
        "L0": O, "R0": P, "L1": O, "L2": O, "R2": P, "L3": O,
        "L4": O, "R4": P, "L5": P, "R5": O, "L6": O, "R6": P,
        "L7": P, "R7": O, "L8": O, "L9": P, "R9": O, "L10": O,
        "L11": O, "R11": P,
    }
    ents = {"E1", "E2", "E3", "E4", "E5"}
    if with_flag:
        verts += ["FA", "FB", "FD", "FEB"]
        arcs += [
            ("L9", "FD", O),
            ("FA", "L9", O),
            ("FB", "FA", P),
            ("FD", "FB", O),
            ("FD", "FEB", P),
        ]
        tokens.update({"FA": O, "FB": P, "FD": P})
        ents.add("FEB")
    # Oriented connector boxes: (box0_top, box1_bot)
    boxes = [("L0", "R0"), ("R11", "L11")]
    return verts, arcs, tokens, ents, boxes


def make_ss_and_data():
    verts = ["LT", "LB", "M", "RT", "RB", "BL", "BR", "EA"]
    arcs = [
        ("LT", "LB", O), ("M", "LT", P), ("RT", "M", P), ("RB", "RT", O),
        ("BL", "BR", O), ("LB", "BL", P), ("BR", "RB", O), ("M", "EA", O),
    ]
    tokens = {"LT": O, "LB": P, "M": O, "RT": P, "RB": O, "BL": O, "BR": O}
    ents = {"EA"}
    # (box0=L_red, box1=R_red, box2=B_blue)
    boxes = [("LB", "LT"), ("RT", "RB"), ("BL", "BR")]
    return verts, arcs, tokens, ents, boxes


def make_ss_or_data():
    verts = [
        "TL", "TR", "U1", "ET", "ML", "MR",
        "L0", "L1", "A", "B", "C", "D", "R0", "R1",
        "BL0", "EL", "BL1", "BR1", "BR0", "ER",
    ]
    arcs = [
        ("TL", "TR", O), ("U1", "TL", O), ("TR", "MR", P), ("U1", "ET", P),
        ("ML", "U1", O), ("MR", "ML", P), ("B", "ML", P), ("MR", "C", O),
        ("L1", "L0", O), ("A", "L1", P), ("B", "A", O), ("C", "B", O),
        ("D", "C", P), ("D", "R0", O), ("R1", "R0", O),
        ("L0", "BL0", P), ("BL1", "A", P), ("BR1", "D", O), ("R1", "BR0", P),
        ("BL0", "EL", O), ("BL0", "BL1", P), ("BL1", "BR1", O),
        ("BR0", "BR1", P), ("BR0", "ER", O),
    ]
    tokens = {
        "TL": O, "TR": P, "U1": P, "ML": O, "MR": O,
        "L0": P, "L1": O, "A": P, "B": P, "C": O, "D": P,
        "R0": P, "R1": O, "BL0": O, "BL1": O, "BR1": O, "BR0": O,
    }
    ents = {"ET", "EL", "ER"}
    # (box0=L [protected], box1=T [unprotected], box2=R [protected])
    boxes = [("L1", "L0"), ("TR", "TL"), ("R1", "R0")]
    return verts, arcs, tokens, ents, boxes


def verify_stage2_gadgets():
    """Verify exact transition tables, entrance safety, per-color degrees, box disjointness,
    and Hermetic Leak-Closure for ss_edge, ss_edge_win, ss_and, and ss_or.
    Returns canonical internal state libraries and single-trip pull sequences for assembly.
    """
    # --- Check disjoint boxes & per-color degrees ---
    for name, fn, max_deg in [
        ("ss_edge", lambda: make_ss_edge_data(False), {}),
        ("ss_edge_win", lambda: make_ss_edge_data(True), {("L9", O): 3}),
        ("ss_and", make_ss_and_data, {}),
        ("ss_or", make_ss_or_data, {}),
    ]:
        verts, arcs, toks, ents, boxes = fn()
        g = OSS(name, verts, arcs, toks, ents)
        flat_b = [u for p in boxes for u in p]
        assert len(flat_b) == len(set(flat_b)), f"overlapping boxes in {name}"
        assert set(flat_b).isdisjoint(ents)
        for v in g.verts:
            if v in ents:
                assert len(g.inc[g.vidx[v]]) == 1
                continue
            for col in (O, P):
                cnt = sum(1 for eid in g.inc[g.vidx[v]] if g.edges[eid][2] == col)
                cap = max_deg.get((v, col), 2)
                assert cnt <= cap, f"{name} {v} col {col}: deg {cnt} > {cap}"
        # Check combined box-vertex degrees when edge gadget shares box with vertex gadget:
        # at box vertices, edge gadget contributes 1 P-edge + shared O-edge; vertex gadget contributes
        # at most 1 P-edge + at most 1 O-edge (or 0 P-edge + 1 O-edge) + shared O-edge -> total <= 2 per color!
        for l, r in boxes:
            for u in (l, r):
                cnt_o = sum(1 for eid in g.inc[g.vidx[u]] if g.edges[eid][2] == O)
                cnt_p = sum(1 for eid in g.inc[g.vidx[u]] if g.edges[eid][2] == P)
                assert cnt_o == 1 and cnt_p == 1 or (name != "ss_edge" and name != "ss_edge_win"), (name, u, cnt_o, cnt_p)
                if name in ("ss_and", "ss_or"):
                    assert cnt_o <= 2 and cnt_p <= 1, (name, u, cnt_o, cnt_p)

    # --- 1. ss_edge ---
    verts, arcs, toks, ents, e_boxes = make_ss_edge_data(False)
    eg = OSS("ss_edge", verts, arcs, toks, ents)
    p0 = (eg.resting_toks_with_O_entrances(), eg.init_dirs)
    assert eg.read_box(*p0, *e_boxes[0]) == S_OUT
    assert eg.read_box(*p0, *e_boxes[1]) == S_IN

    # Discover all resting states reachable from p0 by single trips
    vis_e = {p0}
    q = deque([p0])
    trips_e = {}
    while q:
        s = q.popleft()
        trips_e[s] = {}
        for en in sorted(ents):
            ex = eg.single_trip(s, en)
            trips_e[s][en] = ex
            for ns in ex:
                if ns not in vis_e:
                    vis_e.add(ns)
                    q.append(ns)
    assert len(vis_e) == 6
    # Order along path P0 -E5- P1 -E4- P2 -E3- P3 -E2- P4 -E1- P5
    e_path = [p0]
    e_ent_order = ["E5", "E4", "E3", "E2", "E1"]
    for en in e_ent_order:
        cur = e_path[-1]
        ex = trips_e[cur][en]
        assert len(ex) == 1
        nxt = next(iter(ex.keys()))
        assert nxt not in e_path
        e_path.append(nxt)
    e_id = {s: i for i, s in enumerate(e_path)}
    for i, s in enumerate(e_path):
        tb = eg.read_box(*s, *e_boxes[0])
        bb = eg.read_box(*s, *e_boxes[1])
        assert tb == (S_IN if i == 5 else S_OUT)
        assert bb == (S_IN if i == 0 else S_OUT)
        exp_adj = {}
        if i < 5:
            exp_adj[e_ent_order[i]] = {i + 1}
        if i > 0:
            exp_adj[e_ent_order[i - 1]] = {i - 1}
        got_adj = {en: {e_id[ns] for ns in trips_e[s][en]} for en in ents if trips_e[s][en]}
        assert got_adj == exp_adj, f"ss_edge P{i}: {got_adj} != {exp_adj}"

    # Verify locked variants are completely frozen (0 outgoing single trips) and leak-closed
    e_all_states = list(e_path)
    for lb in (S_OUT, S_LOCK):
        s_dl = eg.set_box(*e_path[0], *e_boxes[1], lb)
        s_ul = eg.set_box(*e_path[5], *e_boxes[0], lb)
        for sl in (s_dl, s_ul):
            for en in ents:
                assert eg.single_trip(sl, en) == {}
            e_all_states.append(sl)
    assert len(e_all_states) == 10
    for s in e_all_states:
        for bi in (0, 1):
            for side in (0, 1):
                reps = eg.leak_closure(s, e_boxes, bi, side)
                for _, _, other_hits in reps:
                    assert other_hits == [], f"ss_edge leak hit other box: {other_hits}"

    # --- 2. ss_edge_win ---
    verts, arcs, toks, ents, e_boxes = make_ss_edge_data(True)
    wg = OSS("ss_edge_win", verts, arcs, toks, ents)
    w0 = (wg.resting_toks_with_O_entrances(), wg.init_dirs)
    vis_w = {w0}
    q = deque([w0])
    trips_w = {}
    while q:
        s = q.popleft()
        trips_w[s] = {}
        for en in sorted(ents):
            ex = wg.single_trip(s, en)
            trips_w[s][en] = ex
            for ns in ex:
                if ns not in vis_w:
                    vis_w.add(ns)
                    q.append(ns)
    assert len(vis_w) == 12

    def base_key_eg(s):
        t, d = s
        return (tuple(t[eg.vidx[v]] for v in eg.verts if v not in eg.entrances), d)

    def base_key_wg(s):
        t, d = s
        bt = tuple(t[wg.vidx[v]] for v in eg.verts if v not in eg.entrances)
        bd = []
        for u, v, _ in eg.edges:
            un, vn = eg.verts[u], eg.verts[v]
            ui, vi = wg.vidx[un], wg.vidx[vn]
            eid = wg.eid_of(un, vn)
            wtail = wg.edges[eid][0] if d[eid] == 0 else wg.edges[eid][1]
            bd.append(0 if wtail == ui else 1)
        return (bt, tuple(bd))

    ep_map = {base_key_eg(s): i for i, s in enumerate(e_path)}
    w_states = {}
    w_id = {}
    for s in vis_w:
        bi = ep_map[base_key_wg(s)]
        fa_tok = s[0][wg.vidx["FA"]]
        fl = 0 if fa_tok == O else 1
        assert (bi, fl) not in w_states
        w_states[(bi, fl)] = s
        w_id[s] = (bi, fl)
    assert len(w_states) == 12

    for bi in range(6):
        for fl in (0, 1):
            s = w_states[(bi, fl)]
            exp_adj = {}
            if bi < 5:
                exp_adj[e_ent_order[bi]] = {(bi + 1, fl)}
            if bi > 0:
                exp_adj[e_ent_order[bi - 1]] = {(bi - 1, fl)}
            if bi == 1:
                exp_adj["FEB"] = {(1, 1 - fl)}
            got_adj = {en: {w_id[ns] for ns in trips_w[s][en]} for en in ents if trips_w[s][en]}
            assert got_adj == exp_adj, f"ss_edge_win {(bi, fl)}: {got_adj} != {exp_adj}"

    # Verify (0, 0) and (0, 1) agree everywhere outside {FA, FB, FD} and the 4 flag-cycle edges
    t00, d00 = w_states[(0, 0)]
    t01, d01 = w_states[(0, 1)]
    flag_verts = {"FA", "FB", "FD"}
    flag_edges = {
        wg.eid_of("L9", "FD"), wg.eid_of("FA", "L9"),
        wg.eid_of("FB", "FA"), wg.eid_of("FD", "FB"),
    }
    for i, v in enumerate(wg.verts):
        if v not in flag_verts:
            assert t00[i] == t01[i]
    for eid in range(len(wg.edges)):
        if eid not in flag_edges:
            assert d00[eid] == d01[eid]
    assert t01[wg.vidx["FA"]] == P and t01[wg.vidx["FB"]] == O and t01[wg.vidx["FD"]] == P
    for eid in flag_edges:
        assert d00[eid] != d01[eid]

    # Verify all 8 locked variants of ss_edge_win are frozen & all 20 states are leak-closed
    w_all = list(vis_w)
    for fl in (0, 1):
        for lb in (S_OUT, S_LOCK):
            for sl in (wg.set_box(*w_states[(0, fl)], *e_boxes[1], lb),
                       wg.set_box(*w_states[(5, fl)], *e_boxes[0], lb)):
                for en in ents:
                    assert wg.single_trip(sl, en) == {}
                w_all.append(sl)
    assert len(w_all) == 20
    for s in w_all:
        for bi in (0, 1):
            for side in (0, 1):
                reps = wg.leak_closure(s, e_boxes, bi, side)
                for _, _, other_hits in reps:
                    assert other_hits == []

    # --- 3. ss_and ---
    verts, arcs, toks, ents, a_boxes = make_ss_and_data()
    ag = OSS("ss_and", verts, arcs, toks, ents)
    a_lockB = (ag.resting_toks_with_O_entrances(), ag.init_dirs)
    assert [ag.read_box(*a_lockB, *p) for p in a_boxes] == [S_IN, S_IN, S_LOCK]
    ex_a = ag.single_trip(a_lockB, "EA")
    assert len(ex_a) == 1
    a_lockLR = next(iter(ex_a.keys()))
    assert [ag.read_box(*a_lockLR, *p) for p in a_boxes] == [S_OUT, S_LOCK, S_IN]
    ex_a_back = ag.single_trip(a_lockLR, "EA")
    assert set(ex_a_back.keys()) == {a_lockB}

    and_pull_B_to_LR = ex_a[a_lockLR]
    and_pull_LR_to_B = ex_a_back[a_lockB]

    # Check all 6 valid configurations & leak closure
    for l_st in (S_IN, S_OUT):
        for r_st in (S_IN, S_OUT):
            s = ag.set_box(*ag.set_box(*a_lockB, *a_boxes[0], l_st), *a_boxes[1], r_st)
            ex = ag.single_trip(s, "EA")
            if l_st == S_IN and r_st == S_IN:
                assert set(ex.keys()) == {a_lockLR}
            else:
                assert ex == {}
            for bi in (0, 1, 2):
                for side in (0, 1):
                    ag.leak_closure(s, a_boxes, bi, side)
    for b_st in (S_IN, S_OUT):
        s = ag.set_box(*a_lockLR, *a_boxes[2], b_st)
        ex = ag.single_trip(s, "EA")
        if b_st == S_IN:
            assert set(ex.keys()) == {a_lockB}
        else:
            assert ex == {}
        for bi in (0, 1, 2):
            for side in (0, 1):
                ag.leak_closure(s, a_boxes, bi, side)

    # --- 4. ss_or ---
    verts, arcs, toks, ents, o_boxes = make_ss_or_data()
    og = OSS("ss_or", verts, arcs, toks, ents)
    o_s1 = (og.resting_toks_with_O_entrances(), og.init_dirs)
    assert [og.read_box(*o_s1, *p) for p in o_boxes] == [S_OUT, S_IN, S_OUT]
    ex12 = og.single_trip(o_s1, "ET")
    assert len(ex12) == 1
    o_s2 = next(iter(ex12.keys()))
    ex23 = og.single_trip(o_s2, "EL")
    assert len(ex23) == 1
    o_s3_L = next(iter(ex23.keys()))
    o_s3_R = og.set_box(*og.set_box(*o_s3_L, *o_boxes[0], S_OUT), *o_boxes[2], S_IN)
    ex34 = og.single_trip(o_s3_R, "ER")
    assert len(ex34) == 1
    o_s4 = next(iter(ex34.keys()))
    ex45 = og.single_trip(o_s4, "ET")
    assert len(ex45) == 1
    o_s5 = next(iter(ex45.keys()))

    o_box_verts = {og.vidx[u] for p in o_boxes for u in p}
    o_box_eids = {og.eid_of(*p) for p in o_boxes}

    def o_int_sig(s):
        t, d = s
        return (
            tuple(t[i] for i in range(len(og.verts)) if i not in o_box_verts and og.verts[i] not in og.entrances),
            tuple(d[e] for e in range(len(og.edges)) if e not in o_box_eids),
        )

    o_bases = {1: o_s1, 2: o_s2, 3: o_s3_L, 4: o_s4, 5: o_s5}
    o_sig_map = {o_int_sig(s): k for k, s in o_bases.items()}
    assert len(o_sig_map) == 5
    o_locked_boxes = {
        1: {0: S_OUT},
        2: {0: S_OUT, 1: S_LOCK},
        3: {1: S_LOCK},
        4: {1: S_LOCK, 2: S_LOCK},
        5: {2: S_LOCK},
    }
    or_pulls = {}
    or_cfg_count = 0
    for k in range(1, 6):
        base = o_bases[k]
        locked = o_locked_boxes[k]
        for bi, bs in locked.items():
            assert og.read_box(*base, *o_boxes[bi]) == bs
        unlocked = [i for i in range(3) if i not in locked]
        for mask in range(1 << len(unlocked)):
            s = base
            is_in = [i in locked for i in range(3)]
            for j, bi in enumerate(unlocked):
                bs = S_IN if ((mask >> j) & 1) else S_OUT
                is_in[bi] = (bs == S_IN)
                s = og.set_box(*s, *o_boxes[bi], bs)
            if is_in[0] and is_in[2]:
                continue  # protected OR: L and R never both IN
            or_cfg_count += 1
            exp_adj = {}
            if k == 1 and is_in[1]:
                exp_adj["ET"] = 2
            if k == 2:
                exp_adj["ET"] = 1
                exp_adj["EL"] = 3
            if k == 3 and is_in[0]:
                exp_adj["EL"] = 2
            if k == 3 and is_in[2]:
                exp_adj["ER"] = 4
            if k == 4:
                exp_adj["ER"] = 3
                exp_adj["ET"] = 5
            if k == 5 and is_in[1]:
                exp_adj["ET"] = 4
            for en in sorted(ents):
                ex = og.single_trip(s, en)
                if en in exp_adj:
                    assert len(ex) == 1
                    ns, seq = next(iter(ex.items()))
                    nk = o_sig_map[o_int_sig(ns)]
                    assert nk == exp_adj[en]
                    # Verify every box of ns matches the exact locked/unlocked state of nk with same is_in!
                    for bi in range(3):
                        if bi in o_locked_boxes[nk]:
                            assert og.read_box(*ns, *o_boxes[bi]) == o_locked_boxes[nk][bi]
                        else:
                            assert og.read_box(*ns, *o_boxes[bi]) == (S_IN if is_in[bi] else S_OUT)
                    or_pulls[(k, nk)] = (en, seq)
                else:
                    assert ex == {}, f"OR S{k} in={is_in} unexpected trip on {en}"
            for bi in (0, 1, 2):
                for side in (0, 1):
                    og.leak_closure(s, o_boxes, bi, side)

    assert or_cfg_count == 9  # S1:2, S2:1, S3:3, S4:1, S5:2

    edge_pulls = {}
    for i in range(5):
        en = e_ent_order[i]
        edge_pulls[(i, i + 1)] = (en, trips_e[e_path[i]][en][e_path[i + 1]])
        edge_pulls[(i + 1, i)] = (en, trips_e[e_path[i + 1]][en][e_path[i]])
    flag_pull = trips_w[w_states[(1, 0)]]["FEB"][w_states[(1, 1)]]

    return {
        "eg": eg, "wg": wg, "ag": ag, "og": og,
        "e_path": e_path, "w_states": w_states,
        "a_states": {"lockB": a_lockB, "lockLR": a_lockLR},
        "o_states": o_bases, "o_locked_boxes": o_locked_boxes,
        "edge_pulls": edge_pulls, "flag_pull": flag_pull,
        "and_pulls": {("lockB", "lockLR"): and_pull_B_to_LR, ("lockLR", "lockB"): and_pull_LR_to_B},
        "or_pulls": or_pulls,
        "or_cfg_count": or_cfg_count,
    }


# =============================================================================
# Part 3: Stage 3 -- OSS -> Depth-2 Tree LECR Compiler & Exact Verifier
# =============================================================================

class LECRTree:
    """Radius-2 tree LECR instance compiled from a simple 2-color OSS graph with 1 bubble."""

    def __init__(self, oss_verts, oss_arcs, oss_toks, bubble_v):
        """oss_arcs: list of (ename, tail, head, color)."""
        self.oss_verts = sorted(oss_verts)
        assert len(self.oss_verts) == len(set(self.oss_verts))
        self.oss_arcs = list(oss_arcs)
        self.bubble_v = bubble_v
        assert bubble_v in set(self.oss_verts)
        assert set(oss_toks.keys()) == set(self.oss_verts) - {bubble_v}

        # Check simplicity of D
        seen = set()
        for ename, u, v, c in self.oss_arcs:
            assert u != v and c in (O, P)
            pr = frozenset((u, v))
            assert pr not in seen, f"parallel arc in D: {(u, v)}"
            seen.add(pr)

        self.colors = set()
        for v in self.oss_verts:
            self.colors.add(("c", v))
        self.port = {}
        for ename, u, v, c in self.oss_arcs:
            a, b = ("a", ename), ("b", ename)
            self.colors.add(a)
            self.colors.add(b)
            self.port[(ename, u)] = a
            self.port[(ename, v)] = b

        self.P = {}
        for v in self.oss_verts:
            for k in (O, P):
                self.P[(v, k)] = sorted(
                    self.port[(en, v)] for en, u, w, c in self.oss_arcs if (u == v or w == v) and c == k
                )

        self.root = "r"
        self.verts = [self.root]
        self.edges = {}
        self.lists = {}
        self.f0 = {}
        self.root_edges = []
        self.leaves_of = {}
        self.track_of = {}

        def add_star(tag, v, kappa, init_pos):
            w = f"w_{tag}"
            re = f"re_{tag}"
            self.verts.append(w)
            self.edges[re] = (self.root, w)
            ps = self.P[(v, kappa)]
            self.lists[re] = frozenset([("c", v)] + ps)
            self.f0[re] = init_pos
            self.root_edges.append(re)
            self.track_of[re] = ("star", v, kappa)
            lvs = []
            if len(ps) >= 2:
                avail = [p for p in ps if p != init_pos][:len(ps) - 1]
                for j, col in enumerate(avail):
                    z = f"z_{tag}_{j}"
                    le = f"le_{tag}_{j}"
                    self.verts.append(z)
                    self.edges[le] = (w, z)
                    self.lists[le] = frozenset(ps)
                    self.f0[le] = col
                    lvs.append(le)
            self.leaves_of[re] = lvs

        def add_gate(ename):
            tag = f"g_{ename}"
            w = f"w_{tag}"
            re = f"re_{tag}"
            a, b = ("a", ename), ("b", ename)
            self.verts.append(w)
            self.edges[re] = (self.root, w)
            self.lists[re] = frozenset([a, b])
            self.f0[re] = a
            self.root_edges.append(re)
            self.track_of[re] = ("gate", ename, a, b)
            self.leaves_of[re] = []

        for v in self.oss_verts:
            if v != bubble_v:
                add_star(f"tau_{v}", v, oss_toks[v], ("c", v))
        for ename, u, v, c in self.oss_arcs:
            add_gate(ename)
            add_star(f"beta_{ename}", v, c, ("b", ename))

        assert len(self.root_edges) == len(self.colors) - 1
        self.check_tree_properties()
        self.check_proper_coloring(self.f0)

    def check_tree_properties(self):
        n = len(self.verts)
        m = len(self.edges)
        assert n == len(set(self.verts))
        assert m == n - 1
        adj = {v: set() for v in self.verts}
        for eid, (u, v) in self.edges.items():
            assert u != v and v not in adj[u]
            adj[u].add(v)
            adj[v].add(u)
        dist = {self.root: 0}
        q = deque([self.root])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert len(dist) == n
        assert max(dist.values()) <= 2
        for v in self.verts:
            if v != self.root:
                assert len(adj[v]) <= 3, f"non-root vertex {v} has degree {len(adj[v])} > 3"
        for eid, lst in self.lists.items():
            assert 1 <= len(lst) <= 4, f"edge {eid} has list size {len(lst)} > 4"
            assert lst.issubset(self.colors)

    def check_proper_coloring(self, f):
        assert set(f.keys()) == set(self.edges.keys())
        used = {v: set() for v in self.verts}
        for eid, col in f.items():
            assert col in self.lists[eid]
            u, v = self.edges[eid]
            assert col not in used[u] and col not in used[v]
            used[u].add(col)
            used[v].add(col)

    def hole(self, f):
        occ = {f[re] for re in self.root_edges}
        assert len(occ) == len(self.colors) - 1
        return next(iter(self.colors - occ))

    def classify_and_project(self, f):
        """Verify the Type 0 / Type 1 / Type 2 invariant on f and return (type, payload)."""
        occ_map = {f[re]: re for re in self.root_edges}
        assert len(occ_map) == len(self.colors) - 1
        h = next(iter(self.colors - set(occ_map.keys())))
        arc_by_name = {en: (u, v, c) for en, u, v, c in self.oss_arcs}
        if h[0] == "c":
            bub = h[1]
            toks = {}
            for v in self.oss_verts:
                if v == bub:
                    continue
                tr = self.track_of[occ_map[("c", v)]]
                assert tr[0] == "star" and tr[1] == v
                toks[v] = tr[2]
            dirs = {}
            for en, u, v, c in self.oss_arcs:
                gc = f[f"re_g_{en}"]
                if gc == ("a", en):
                    assert self.track_of[occ_map[("b", en)]] == ("star", v, c)
                    dirs[en] = (u, v)
                else:
                    assert gc == ("b", en)
                    assert self.track_of[occ_map[("a", en)]] == ("star", u, c)
                    dirs[en] = (v, u)
            return (0, (bub, tuple(sorted(toks.items())), tuple(sorted(dirs.items()))))
        else:
            side, en_h = h
            u0, v0, c0 = arc_by_name[en_h]
            a_end = u0 if side == "a" else v0
            b_end = v0 if side == "a" else u0
            assert f[f"re_g_{en_h}"] == self.port[(en_h, b_end)]
            # Type 1 on b_end -> a_end iff c_{a_end} has color c0;
            # Type 2 on a_end -> b_end iff c_{b_end} has color c0.
            t1 = self.track_of[occ_map[("c", a_end)]] == ("star", a_end, c0)
            t2 = self.track_of[occ_map[("c", b_end)]] == ("star", b_end, c0)
            assert t1 or t2, f"neither endpoint holds {c0} during transition on {en_h}"
            tp = 1 if t1 else 2
            x, y = (b_end, a_end) if t1 else (a_end, b_end)
            for v in self.oss_verts:
                tr = self.track_of[occ_map[("c", v)]]
                assert tr[0] == "star" and tr[1] == v
            for en, u, v, c in self.oss_arcs:
                if en == en_h:
                    continue
                g2 = f[f"re_g_{en}"]
                if g2 == ("a", en):
                    assert self.track_of[occ_map[("b", en)]] == ("star", v, c)
                else:
                    assert g2 == ("b", en)
                    assert self.track_of[occ_map[("a", en)]] == ("star", u, c)
            return (tp, (en_h, x, y))

    def _rearrange_leaves(self, f, re, target_order, steps):
        lvs = self.leaves_of[re]
        ps = self.P[self.track_of[re][1:]]
        assert len(target_order) == len(lvs)
        while [f[le] for le in lvs] != list(target_order):
            free_c = next(iter(set(ps) - {f[le] for le in lvs}))
            jm = [j for j, tc in enumerate(target_order) if tc == free_c]
            if jm:
                j = jm[0]
            else:
                j = next(j for j, tc in enumerate(target_order) if f[lvs[j]] != tc)
            f[lvs[j]] = free_c
            steps.append((lvs[j], free_c))

    def pull_oss_arc(self, f, ename, from_v, to_v, steps, target_leaf_order=None):
        p_to = self.port[(ename, to_v)]
        p_from = self.port[(ename, from_v)]
        r1 = next(re for re in self.root_edges if f[re] == p_to)
        f[r1] = ("c", to_v)
        steps.append((r1, ("c", to_v)))
        rg = f"re_g_{ename}"
        assert f[rg] == p_from
        f[rg] = p_to
        steps.append((rg, p_to))
        r3 = next(re for re in self.root_edges if f[re] == ("c", from_v))
        lvs = self.leaves_of[r3]
        if lvs:
            ps = self.P[self.track_of[r3][1:]]
            if target_leaf_order is not None:
                self._rearrange_leaves(f, r3, target_leaf_order, steps)
            else:
                free_c = next(iter(set(ps) - {f[le] for le in lvs}))
                if free_c != p_from:
                    for le in lvs:
                        if f[le] == p_from:
                            f[le] = free_c
                            steps.append((le, free_c))
                            break
        f[r3] = p_from
        steps.append((r3, p_from))


def verify_lecr_steps(tree, f_start, steps, f_expected=None):
    f = dict(f_start)
    tree.check_proper_coloring(f)
    used = {v: set() for v in tree.verts}
    for eid, col in f.items():
        u, v = tree.edges[eid]
        used[u].add(col)
        used[v].add(col)
    for eid, nc in steps:
        assert eid in f and nc in tree.lists[eid]
        oc = f[eid]
        assert oc != nc
        u, v = tree.edges[eid]
        assert nc not in used[u] and nc not in used[v]
        used[u].remove(oc)
        used[v].remove(oc)
        used[u].add(nc)
        used[v].add(nc)
        f[eid] = nc
    tree.check_proper_coloring(f)
    if f_expected is not None:
        assert f == f_expected
    return f


def invert_lecr_steps(f_before, steps):
    tmp = dict(f_before)
    hist = []
    for eid, nc in steps:
        hist.append((eid, tmp[eid]))
        tmp[eid] = nc
    return list(reversed(hist))


def verify_stage3_exact_bfs():
    """Exhaustively compare LECR reconfiguration graph with OSS on 4 small graphs
    (covering s in {0, 1, 2, 3}, mixed O/P colors, rotatable cycles, and blocked moves)."""
    cases = [
        ("c1_mixed_s3", ["v0", "v1", "v2", "v3"],
         [("e1", "v1", "v0", O), ("e2", "v2", "v1", P), ("e3", "v0", "v2", O), ("e4", "v3", "v0", O)],
         {"v1": P, "v2": O, "v3": O}, "v0"),
        ("c2_rot_tri_s3", ["v0", "v1", "v2", "v3"],
         [("e1", "v1", "v0", O), ("e2", "v2", "v1", O), ("e3", "v0", "v2", O), ("e4", "v3", "v0", O)],
         {"v1": O, "v2": O, "v3": P}, "v0"),
        ("c3_rot_tri_branch", ["v0", "v1", "v2", "v3"],
         [("e1", "v1", "v0", O), ("e2", "v2", "v1", O), ("e3", "v0", "v2", O), ("e4", "v3", "v1", P)],
         {"v1": O, "v2": O, "v3": P}, "v0"),
        ("c4_p3_blocked_jump", ["v0", "v1", "v2", "v3"],
         [("e1", "v1", "v0", O), ("e2", "v2", "v1", O), ("e3", "v3", "v1", O)],
         {"v1": P, "v2": O, "v3": O}, "v0"),
    ]
    summary = []
    for cname, verts, arcs, toks, bub in cases:
        T = LECRTree(verts, arcs, toks, bub)
        eids = sorted(T.edges.keys())
        adj = [[] for _ in eids]
        for i, e1 in enumerate(eids):
            u1, v1 = T.edges[e1]
            for j in range(i + 1, len(eids)):
                u2, v2 = T.edges[eids[j]]
                if u1 in (u2, v2) or v1 in (u2, v2):
                    adj[i].append(j)
                    adj[j].append(i)
        lists = [sorted(T.lists[e]) for e in eids]
        start = tuple(T.f0[e] for e in eids)
        vis = {start}
        q = deque([start])
        proj_set = set()
        proj_adj = {}
        while q:
            st = q.popleft()
            fd = {eids[i]: st[i] for i in range(len(eids))}
            tp, pay = T.classify_and_project(fd)
            if tp == 0:
                proj_set.add(pay)
            for i in range(len(eids)):
                used = {st[nb] for nb in adj[i]}
                for c in lists[i]:
                    if c != st[i] and c not in used:
                        nxt = st[:i] + (c,) + st[i + 1:]
                        if nxt not in vis:
                            vis.add(nxt)
                            q.append(nxt)
        # Direct OSS BFS
        og = OSS(cname, verts, [(u, v, c) for _, u, v, c in arcs], toks, set())
        s0 = (og.init_toks, og.init_dirs, og.vidx[bub])
        ov = {s0}
        oq = deque([s0])
        oss_set = set()
        while oq:
            ct, cd, cb = oq.popleft()
            bn = og.verts[cb]
            tt = tuple(sorted((v, ct[og.vidx[v]]) for v in verts if v != bn))
            dd = {}
            for en, u, v, _ in arcs:
                eid = og.eid_of(u, v)
                a, b, _ = og.edges[eid]
                tl, hd = (a, b) if cd[eid] == 0 else (b, a)
                dd[en] = (og.verts[tl], og.verts[hd])
            oss_set.add((bn, tt, tuple(sorted(dd.items()))))
            for nt, nd, nb in og.step_from(ct, cd, cb):
                ns = (nt, nd, nb)
                if ns not in ov:
                    ov.add(ns)
                    oq.append(ns)
        assert proj_set == oss_set, f"{cname}: {len(proj_set)} != {len(oss_set)}"
        summary.append((cname, len(vis), len(oss_set)))
    return summary


# =============================================================================
# Part 4: Full End-to-End NCL -> OSS -> LECRTree Reduction & Tests
# =============================================================================

def compile_ncl_to_oss_and_lecr(ncl_verts, ncl_arcs, target_edge, gadget_lib, or_protected_pairs=None, fig9_canon=None):
    """Compile a loop-free NCL instance into (OSS, LECRTree, ft, meta).
    ncl_verts: dict v -> kind in {'AND', 'OR', 'POR', 'FREE', 'LOCKED'}.
               (If 'OR', applies Stage 1b Fig 9 + Fig 3 first!)
               For 'AND': incident edges must be labeled in ncl_arcs or ordered; here
               we pass ncl_verts[v] = ('AND', eL, eR, eB) or ('POR', eL, eT, eR) or
               ('OR', eA, eB, eC) or ('FREE',) or ('LOCKED',).
    ncl_arcs: list of (ename, tail, head, weight) with initial orientation tail -> head.
    target_edge: ename of e*.
    """
    verts = dict(ncl_verts)
    arcs = list(ncl_arcs)

    # Stage 1b: expand any raw 'OR' vertex using Fig. 9 + Fig. 3
    if any(spec[0] == "OR" for spec in verts.values()):
        assert fig9_canon is not None
        for v in sorted(list(verts.keys())):
            spec = verts[v]
            if spec[0] != "OR":
                continue
            _, eA, eB, eC = spec
            del verts[v]
            arc_map = {en: (u, w, wt) for en, u, w, wt in arcs}
            # bit 0 = into v, bit 1 = out of v
            bits = []
            for en, attach in [(eA, f"{v}_cL1"), (eB, f"{v}_cR1"), (eC, f"{v}_aT")]:
                u, w, wt = arc_map[en]
                assert wt == 2
                if w == v:
                    bits.append(0)
                    arc_map[en] = (u, attach, wt)
                else:
                    assert u == v
                    bits.append(1)
                    arc_map[en] = (attach, w, wt)
            abc = tuple(bits)
            assert abc in fig9_canon
            mask = fig9_canon[abc]
            arcs = [(en, *arc_map[en]) for en, _, _, _ in arcs]
            # Add 13 vertices
            verts[f"{v}_aT"] = ("AND", f"{v}_rTL", f"{v}_rTR", eC)
            verts[f"{v}_aL1"] = ("AND", f"{v}_rTL", f"{v}_rL", f"{v}_eI")
            verts[f"{v}_aR1"] = ("AND", f"{v}_rTR", f"{v}_rR", f"{v}_eG")
            verts[f"{v}_aL2"] = ("AND", f"{v}_rL", f"{v}_rLA", f"{v}_eD")
            verts[f"{v}_aR2"] = ("AND", f"{v}_rR", f"{v}_rRB", f"{v}_eF")
            verts[f"{v}_o1"] = ("POR", f"{v}_eI", f"{v}_eE", f"{v}_eD")
            verts[f"{v}_o2"] = ("POR", f"{v}_eG", f"{v}_eE", f"{v}_eF")
            verts[f"{v}_cL1"] = ("AND", f"{v}_rLA", f"{v}_eEL", eA)
            verts[f"{v}_cL2"] = ("AND", f"{v}_eEL", f"{v}_eFL", f"{v}_dL")
            verts[f"{v}_uL"] = ("FREE",)
            verts[f"{v}_cR1"] = ("AND", f"{v}_rRB", f"{v}_eER", eB)
            verts[f"{v}_cR2"] = ("AND", f"{v}_eER", f"{v}_eFL", f"{v}_dR")
            verts[f"{v}_uR"] = ("FREE",)
            for i in range(3, len(FIG9_EDGES)):
                nm, uu, ww, wt = FIG9_EDGES[i]
                if ((mask >> i) & 1) == 0:
                    arcs.append((f"{v}_{nm}", f"{v}_{uu}", f"{v}_{ww}", wt))
                else:
                    arcs.append((f"{v}_{nm}", f"{v}_{ww}", f"{v}_{uu}", wt))

    # Validate loop-free and NCL validity of initial orientation
    in_w = {v: 0 for v in verts}
    for en, u, v, wt in arcs:
        assert u != v
        in_w[v] += wt
    for v, spec in verts.items():
        if spec[0] in ("AND", "POR", "LOCKED"):
            assert in_w[v] >= 2, f"vertex {v} violates inflow"

    # Build OSS graph D by gluing edge gadgets and vertex gadgets along shared connector boxes.
    # For each edge en = (u -> v): box0 = (en_L0, en_R0) at u, box1 = (en_R11, en_L11) at v.
    d_verts = set()
    d_arcs = {}  # frozenset((x, y)) -> (arc_name, tail, head, col)
    d_toks = {}
    entrances = []

    def put_arc(aname, tail, head, col):
        key = frozenset((tail, head))
        if key in d_arcs:
            prev = d_arcs[key]
            assert prev[3] == col
            d_arcs[key] = (prev[0], tail, head, col)
        else:
            d_arcs[key] = (aname, tail, head, col)

    edge_box_at = {}  # (en, end_idx 0 or 1) -> (l_vert, r_vert)
    edge_endpoints = {}
    for en, u, v, wt in arcs:
        edge_endpoints[en] = (u, v, wt)
        is_tgt = (en == target_edge)
        ev, ea, et, eents, _ = make_ss_edge_data(with_flag=is_tgt)
        for x in ev:
            d_verts.add(f"E_{en}_{x}")
        for x, c in et.items():
            d_toks[f"E_{en}_{x}"] = c
        for x in sorted(eents):
            entrances.append(f"E_{en}_{x}")
            d_toks[f"E_{en}_{x}"] = O
        for tl, hd, c in ea:
            put_arc(f"E_{en}_{tl}_{hd}", f"E_{en}_{tl}", f"E_{en}_{hd}", c)
        edge_box_at[(en, 0)] = (f"E_{en}_L0", f"E_{en}_R0")
        edge_box_at[(en, 1)] = (f"E_{en}_R11", f"E_{en}_L11")

    def box_of(en, v):
        u, w, _ = edge_endpoints[en]
        if u == v:
            return edge_box_at[(en, 0)], False  # edge leaves v initially
        assert w == v
        return edge_box_at[(en, 1)], True  # edge enters v initially

    def write_box(l, r, bstate):
        tl, tr, db = bstate
        d_toks[l] = tl
        d_toks[r] = tr
        if db == 0:
            put_arc(f"box_{l}_{r}", l, r, O)
        else:
            put_arc(f"box_{l}_{r}", r, l, O)

    def load_gadget_state(g, state, prefix, rename):
        t, d = state
        for i, x in enumerate(g.verts):
            gx = rename.get(x, f"{prefix}_{x}")
            d_verts.add(gx)
            if x not in g.entrances:
                d_toks[gx] = t[i]
            else:
                d_toks[gx] = O
                entrances.append(gx)
        for eid, (a, b, c) in enumerate(g.edges):
            tl, hd = (a, b) if d[eid] == 0 else (b, a)
            gtl = rename.get(g.verts[tl], f"{prefix}_{g.verts[tl]}")
            ghd = rename.get(g.verts[hd], f"{prefix}_{g.verts[hd]}")
            put_arc(f"{prefix}_{g.verts[tl]}_{g.verts[hd]}", gtl, ghd, c)

    v_init_mode = {}
    for v, spec in sorted(verts.items()):
        kind = spec[0]
        if kind == "FREE":
            continue
        if kind == "LOCKED":
            en = next(en for en, u, w, _ in arcs if u == v or w == v)
            (l, r), is_in = box_of(en, v)
            assert is_in
            write_box(l, r, S_LOCK)
            continue
        if kind == "AND":
            _, eL, eR, eB = spec
            (lL, rL), inL = box_of(eL, v)
            (lR, rR), inR = box_of(eR, v)
            (lB, rB), inB = box_of(eB, v)
            rename = {"LB": lL, "LT": rL, "RT": lR, "RB": rR, "BL": lB, "BR": rB}
            ag = gadget_lib["ag"]
            if inB:
                mode = "lockB"
                st = gadget_lib["a_states"]["lockB"]
                st = ag.set_box(*st, "LB", "LT", S_IN if inL else S_OUT)
                st = ag.set_box(*st, "RT", "RB", S_IN if inR else S_OUT)
            else:
                assert inL and inR
                mode = "lockLR"
                st = gadget_lib["a_states"]["lockLR"]
                st = ag.set_box(*st, "BL", "BR", S_OUT)
            v_init_mode[v] = mode
            load_gadget_state(ag, st, f"V_{v}", rename)
        elif kind == "POR":
            _, eL, eT, eR = spec
            (lL, rL), inL = box_of(eL, v)
            (lT, rT), inT = box_of(eT, v)
            (lR, rR), inR = box_of(eR, v)
            assert not (inL and inR)
            rename = {"L1": lL, "L0": rL, "TR": lT, "TL": rT, "R1": lR, "R0": rR}
            og = gadget_lib["og"]
            if inT:
                mode = 3
                st = gadget_lib["o_states"][3]
                st = og.set_box(*st, "L1", "L0", S_IN if inL else S_OUT)
                st = og.set_box(*st, "R1", "R0", S_IN if inR else S_OUT)
            elif inL:
                mode = 1
                st = gadget_lib["o_states"][1]
                st = og.set_box(*st, "TR", "TL", S_OUT)
                st = og.set_box(*st, "R1", "R0", S_OUT)
            else:
                assert inR
                mode = 5
                st = gadget_lib["o_states"][5]
                st = og.set_box(*st, "L1", "L0", S_OUT)
                st = og.set_box(*st, "TR", "TL", S_OUT)
            v_init_mode[v] = mode
            load_gadget_state(og, st, f"V_{v}", rename)

    # Build full binary entrance tree T_ent with leaves = entrances, all edges O toward root v0
    entrances = sorted(entrances)
    assert len(entrances) >= 2
    layer = list(entrances)
    parent_of = {}
    int_id = 0
    while len(layer) > 1:
        nxt = []
        i = 0
        while i < len(layer):
            if i + 1 < len(layer):
                p = f"T_{int_id}"
                int_id += 1
                d_verts.add(p)
                d_toks[p] = O
                put_arc(f"tree_{layer[i]}_{p}", layer[i], p, O)
                put_arc(f"tree_{layer[i + 1]}_{p}", layer[i + 1], p, O)
                parent_of[layer[i]] = p
                parent_of[layer[i + 1]] = p
                nxt.append(p)
                i += 2
            else:
                nxt.append(layer[i])
                i += 1
        layer = nxt
    v0 = layer[0]
    del d_toks[v0]

    # Compile to LECRTree
    arc_list = sorted(d_arcs.values())
    T = LECRTree(sorted(d_verts), arc_list, d_toks, v0)

    # Construct explicit target coloring f_t differing from f_0 on the exact 15 flag-cycle edges!
    ft = dict(T.f0)
    pre = f"E_{target_edge}"
    e_r9_l9 = d_arcs[frozenset((f"{pre}_R9", f"{pre}_L9"))][0]
    e_l9_fd = d_arcs[frozenset((f"{pre}_L9", f"{pre}_FD"))][0]
    e_fa_l9 = d_arcs[frozenset((f"{pre}_FA", f"{pre}_L9"))][0]
    e_fb_fa = d_arcs[frozenset((f"{pre}_FB", f"{pre}_FA"))][0]
    e_fd_fb = d_arcs[frozenset((f"{pre}_FD", f"{pre}_FB"))][0]
    l9_o_ps = T.P[(f"{pre}_L9", O)]
    assert len(l9_o_ps) == 3

    def set_star_canon(re, dst):
        ft[re] = dst
        lvs = T.leaves_of[re]
        if lvs:
            ps = T.P[T.track_of[re][1:]]
            avail = [p for p in ps if p != dst][:len(lvs)]
            for le, col in zip(lvs, avail):
                ft[le] = col

    # Swap beta_{R9,L9} -> a_{L9,FD} and beta_{FA,L9} -> b_{R9,L9}; rotate flag cycle!
    set_star_canon(f"re_beta_{e_r9_l9}", ("a", e_l9_fd))
    set_star_canon(f"re_beta_{e_fa_l9}", ("b", e_r9_l9))
    set_star_canon(f"re_beta_{e_l9_fd}", ("a", e_fd_fb))
    set_star_canon(f"re_beta_{e_fd_fb}", ("c", f"{pre}_FB"))
    set_star_canon(f"re_beta_{e_fb_fa}", ("c", f"{pre}_FA"))
    set_star_canon(f"re_tau_{pre}_FA", ("a", e_fa_l9))
    set_star_canon(f"re_tau_{pre}_FB", ("a", e_fb_fa))
    for eg_nm in (e_l9_fd, e_fa_l9, e_fb_fa, e_fd_fb):
        ft[f"re_g_{eg_nm}"] = ("b", eg_nm)

    T.check_proper_coloring(ft)
    # Check exact diff set: 15 edges (11 root + 4 leaf), and exact same set of 11 root-edge colors!
    diffs = {eid for eid in T.f0 if T.f0[eid] != ft[eid]}
    diff_roots = [eid for eid in diffs if eid in set(T.root_edges)]
    diff_leaves = [eid for eid in diffs if eid not in set(T.root_edges)]
    assert len(diff_roots) == 11, len(diff_roots)
    assert len(diffs) == 15, (len(diffs), sorted(diffs))
    assert {T.f0[re] for re in diff_roots} == {ft[re] for re in diff_roots}

    oss = OSS("full", sorted(d_verts), [(tl, hd, c) for _, tl, hd, c in arc_list], d_toks, set())
    meta = {
        "verts": verts, "edge_endpoints": edge_endpoints, "v_init_mode": v_init_mode,
        "parent_of": parent_of, "v0": v0, "d_arcs": d_arcs, "target_edge": target_edge,
        "box_of": box_of, "e_names_flag": (e_r9_l9, e_l9_fd, e_fa_l9, e_fb_fa, e_fd_fb),
        "diff_set": diffs,
    }
    return oss, T, ft, meta


def execute_ncl_yes_witness(T, ft, meta, gadget_lib, ncl_flips):
    """Given a valid NCL flip sequence [e_1, ..., e_{t-1}] (all != e*) ending in a state
    where e* can flip, construct and verify a complete single-edge LECR sequence f_0 -> f_t!
    """
    verts = meta["verts"]
    edge_endpoints = meta["edge_endpoints"]
    v_mode = dict(meta["v_init_mode"])
    e_pos = {en: 0 for en in edge_endpoints}  # 0 = DOWN (u->v), 5 = UP (v->u)
    parent_of = meta["parent_of"]
    d_arcs = meta["d_arcs"]
    tgt = meta["target_edge"]
    assert tgt not in ncl_flips

    def path_in_tree(src, dst):
        def anc(x):
            res = [x]
            while x in parent_of:
                x = parent_of[x]
                res.append(x)
            return res
        a1 = anc(src)
        s1 = set(a1)
        a2 = anc(dst)
        lca = next(x for x in a2 if x in s1)
        up = a1[:a1.index(lca) + 1]
        dn = list(reversed(a2[:a2.index(lca) + 1]))
        full = up + dn[1:]
        # Moving bubble along full[i] -> full[i+1] pulls token from full[i+1] into full[i]
        return [(full[i + 1], full[i]) for i in range(len(full) - 1)]

    oss_pulls = []
    cur_bub = [meta["v0"]]

    def move_bub(dst):
        if cur_bub[0] != dst:
            oss_pulls.extend(path_in_tree(cur_bub[0], dst))
            cur_bub[0] = dst

    def do_local_pulls(rename, pulls):
        for tl, hd in pulls:
            gtl = rename(tl)
            ghd = rename(hd)
            assert ghd == cur_bub[0], f"expected bubble {ghd}, got {cur_bub[0]}"
            oss_pulls.append((gtl, ghd))
            cur_bub[0] = gtl

    def edge_points_into(en, v):
        u, w, _ = edge_endpoints[en]
        return (w == v and e_pos[en] == 0) or (u == v and e_pos[en] == 5)

    def unlock_at(en, v):
        spec = verts[v]
        kind = spec[0]
        if kind == "FREE":
            return
        if kind == "AND":
            _, eL, eR, eB = spec
            m = v_mode[v]
            need = None
            if en == eB and m == "lockB":
                need = "lockLR"
            elif en in (eL, eR) and m == "lockLR":
                need = "lockB"
            if need is None:
                return
            (lL, rL), _ = meta["box_of"](eL, v)
            (lR, rR), _ = meta["box_of"](eR, v)
            (lB, rB), _ = meta["box_of"](eB, v)
            rmap = {"LB": lL, "LT": rL, "RT": lR, "RB": rR, "BL": lB, "BR": rB}
            move_bub(f"V_{v}_EA")
            do_local_pulls(lambda x: rmap.get(x, f"V_{v}_{x}"), gadget_lib["and_pulls"][(m, need)])
            v_mode[v] = need
        elif kind == "POR":
            _, eL, eT, eR = spec
            m = v_mode[v]
            seq_modes = None
            if en == eL and m == 1:
                seq_modes = [2, 3]
            elif en == eR and m == 5:
                seq_modes = [4, 3]
            elif en == eT and m == 3:
                seq_modes = [2, 1] if edge_points_into(eL, v) else [4, 5]
            if seq_modes is None:
                return
            (lL, rL), _ = meta["box_of"](eL, v)
            (lT, rT), _ = meta["box_of"](eT, v)
            (lR, rR), _ = meta["box_of"](eR, v)
            rmap = {"L1": lL, "L0": rL, "TR": lT, "TL": rT, "R1": lR, "R0": rR}
            for nm in seq_modes:
                ent_nm, pulls = gadget_lib["or_pulls"][(m, nm)]
                move_bub(f"V_{v}_{ent_nm}")
                do_local_pulls(lambda x: rmap.get(x, f"V_{v}_{x}"), pulls)
                m = nm
            v_mode[v] = m

    for en in ncl_flips:
        u, w, _ = edge_endpoints[en]
        head = w if e_pos[en] == 0 else u
        unlock_at(en, head)
        seq_p = [1, 2, 3, 4, 5] if e_pos[en] == 0 else [4, 3, 2, 1, 0]
        cur_p = e_pos[en]
        for np in seq_p:
            ent_nm, pulls = gadget_lib["edge_pulls"][(cur_p, np)]
            move_bub(f"E_{en}_{ent_nm}")
            do_local_pulls(lambda x: f"E_{en}_{x}", pulls)
            cur_p = np
        e_pos[en] = cur_p

    # Unlock e* at its initial head v* and walk to E5(e*)
    _, v_star, _ = edge_endpoints[tgt]
    unlock_at(tgt, v_star)
    pre = f"E_{tgt}"
    move_bub(f"{pre}_E5")

    # Lift sigma to LECR single-edge steps
    f = dict(T.f0)
    sigma = []
    for tl, hd in oss_pulls:
        an = d_arcs[frozenset((tl, hd))][0]
        T.pull_oss_arc(f, an, tl, hd, sigma)
    f1 = dict(f)

    # tau_1: rot_E5 (P0 -> P1)
    _, rot_e5_pulls = gadget_lib["edge_pulls"][(0, 1)]
    tau1 = []
    for tl, hd in rot_e5_pulls:
        gtl, ghd = f"{pre}_{tl}", f"{pre}_{hd}"
        T.pull_oss_arc(f, d_arcs[frozenset((gtl, ghd))][0], gtl, ghd, tau1)

    # rho: E5 -> FEB
    f_after_tau1 = dict(f)
    rho = []
    for tl, hd in path_in_tree(f"{pre}_E5", f"{pre}_FEB"):
        T.pull_oss_arc(f, d_arcs[frozenset((tl, hd))][0], tl, hd, rho)

    # tau_2: rot_FEB (with canonical leaf order for beta_{R9,L9} when moving L9 -> FD)
    e_r9_l9, e_l9_fd, e_fa_l9, e_fb_fa, e_fd_fb = meta["e_names_flag"]
    l9_o_ps = T.P[(f"{pre}_L9", O)]
    tlo_b1 = [p for p in l9_o_ps if p != ("a", e_l9_fd)]
    tlo_b2 = [p for p in l9_o_ps if p != ("b", e_r9_l9)]
    tau2 = []
    for tl, hd in gadget_lib["flag_pull"]:
        gtl, ghd = f"{pre}_{tl}", f"{pre}_{hd}"
        tlo = tlo_b1 if (tl == "L9" and hd == "FD") else None
        T.pull_oss_arc(f, d_arcs[frozenset((gtl, ghd))][0], gtl, ghd, tau2, target_leaf_order=tlo)

    # rho^{-1}: literal reverse of rho
    rho_inv = invert_lecr_steps(f_after_tau1, rho)
    for eid, nc in rho_inv:
        f[eid] = nc

    # tilde_tau_1: literal reverse of tau_1 with re_beta_{R9,L9} replaced by re_beta_{FA,L9}
    re_b1 = f"re_beta_{e_r9_l9}"
    re_b2 = f"re_beta_{e_fa_l9}"
    tau1_inv_raw = invert_lecr_steps(f1, tau1)
    tau1_tilde = []
    for eid, oc in tau1_inv_raw:
        if eid == re_b1:
            T._rearrange_leaves(f, re_b2, tlo_b2, tau1_tilde)
            f[re_b2] = oc
            tau1_tilde.append((re_b2, oc))
        else:
            assert not eid.startswith(f"le_beta_{e_r9_l9}")
            f[eid] = oc
            tau1_tilde.append((eid, oc))

    # sigma^{-1}: literal reverse of sigma
    sigma_inv = invert_lecr_steps(T.f0, sigma)
    all_steps = sigma + tau1 + rho + tau2 + rho_inv + tau1_tilde + sigma_inv
    verify_lecr_steps(T, T.f0, all_steps, f_expected=ft)
    return len(all_steps)


def check_oss_unreachable_full_bfs(oss, target_edge, cap=200000):
    """Run FULL unrestricted BFS of the entire assembled OSS graph D (including all possible
    cross-box leakage and arbitrary T_ent moves!) and assert that FA(e*) never reaches P
    while the bubble is at v0 (in fact FA(e*) never reaches P in ANY resting state with
    FD->FEB pointing outward and e* at P0; we check the exact projected target state!).
    """
    pre = f"E_{target_edge}"
    fa_i = oss.vidx[f"{pre}_FA"]
    fb_i = oss.vidx[f"{pre}_FB"]
    e_fa_l9 = oss.eid_of(f"{pre}_FA", f"{pre}_L9")
    init_dir_fa_l9 = oss.init_dirs[e_fa_l9]
    v0_i = oss.init_toks.index(None)
    s0 = (oss.init_toks, oss.init_dirs, v0_i)
    vis = {s0}
    q = deque([s0])
    while q:
        ct, cd, cb = q.popleft()
        assert len(vis) < cap, "BFS cap exceeded"
        # Check target flag flip at resting bubble v0 (and in fact edge FA->L9 never flips!)
        assert not (cb == v0_i and ct[fa_i] == P and ct[fb_i] == O and cd[e_fa_l9] != init_dir_fa_l9)
        for nt, nd, nb in oss.step_from(ct, cd, cb):
            ns = (nt, nd, nb)
            if ns not in vis:
                vis.add(ns)
                q.append(ns)
    return len(vis)


def verify_stage4_end_to_end(gadget_lib, fig9_canon):
    # YES 1: two ANDs (v1, v2) sharing parallel red edges r1, r2; free blue u1->v1; e*: u2->v2.
    v_y1 = {
        "u1": ("FREE",), "u2": ("FREE",),
        "v1": ("AND", "r1", "r2", "b1"),
        "v2": ("AND", "r1", "r2", "es"),
    }
    a_y1 = [("b1", "u1", "v1", 2), ("r1", "v1", "v2", 1), ("r2", "v1", "v2", 1), ("es", "u2", "v2", 2)]
    # Initially v2 gets es (2) + r1 (1) + r2 (1) = 4, v2 starts in lockB (locking es!).
    # Note: v1 and v2 also have parallel edges r1, r2 -- confirms parallel edges work!
    _, T1, ft1, m1 = compile_ncl_to_oss_and_lecr(v_y1, a_y1, "es", gadget_lib)
    s1 = execute_ncl_yes_witness(T1, ft1, m1, gadget_lib, [])

    # YES 2: same as YES 1 except initially r1 points v2->v1 (so v2 cannot unlock es until r1 flips v1->v2!)
    a_y2 = [("b1", "u1", "v1", 2), ("r1", "v2", "v1", 1), ("r2", "v1", "v2", 1), ("es", "u2", "v2", 2)]
    _, T2, ft2, m2 = compile_ncl_to_oss_and_lecr(v_y1, a_y2, "es", gadget_lib)
    s2 = execute_ncl_yes_witness(T2, ft2, m2, gadget_lib, ["r1"])

    # YES 3: Protected OR vertex: es=L (IN), bT=T (OUT, fed by FREE uT), bR=R (OUT, fed by FREE uR).
    # Flip bT IN first, then POR moves S1 -> S2 -> S3 unlocking es, flip flag, reverse!
    v_y3 = {
        "vO": ("POR", "es", "bT", "bR"),
        "uL": ("FREE",), "uT": ("FREE",), "uR": ("FREE",),
    }
    a_y3 = [("es", "uL", "vO", 2), ("bT", "vO", "uT", 2), ("bR", "vO", "uR", 2)]
    _, T3, ft3, m3 = compile_ncl_to_oss_and_lecr(v_y3, a_y3, "es", gadget_lib)
    s3 = execute_ncl_yes_witness(T3, ft3, m3, gadget_lib, ["bT"])

    # YES 4: Raw OR vertex expanded via Stage 1b Fig 9 + Fig 3!
    # Initially A=es (IN to vO), B=bB (IN to vO), C=bC (IN to vO), all connected to FREE vertices.
    # Find shortest flip sequence in Fig 9 (not flipping es) that lets es flip out!
    v_y4 = {"vO": ("OR", "es", "bB", "bC"), "uA": ("FREE",), "uB": ("FREE",), "uC": ("FREE",)}
    a_y4 = [("es", "uA", "vO", 2), ("bB", "uB", "vO", 2), ("bC", "uC", "vO", 2)]
    _, T4, ft4, m4 = compile_ncl_to_oss_and_lecr(v_y4, a_y4, "es", gadget_lib, fig9_canon=fig9_canon)
    # In Fig 9 fiber (0, 0, 0), find shortest path of internal flips to a state where flipping A (es) is valid
    src_mask = fig9_canon[(0, 0, 0)]
    q = deque([(src_mask, [])])
    seen = {src_mask}
    v_list = sorted(FIG9_VERTS.keys())
    v_inc = {v: [] for v in v_list}
    for i, (_, u, w, wt) in enumerate(FIG9_EDGES):
        if u in v_inc:
            v_inc[u].append((i, 1, wt))
        if w in v_inc:
            v_inc[w].append((i, 0, wt))

    def f9_ok(mk):
        return all(sum(wt for i, ib, wt in v_inc[v] if ((mk >> i) & 1) == ib) >= FIG9_VERTS[v][1] for v in v_list)

    flips4 = None
    while q:
        mk, fl = q.popleft()
        if f9_ok(mk ^ 1):
            flips4 = [f"vO_{FIG9_EDGES[i][0]}" for i in fl]
            break
        for i in range(3, len(FIG9_EDGES)):
            nm = mk ^ (1 << i)
            if nm not in seen and f9_ok(nm):
                seen.add(nm)
                q.append((nm, fl + [i]))
    assert flips4 is not None
    s4 = execute_ncl_yes_witness(T4, ft4, m4, gadget_lib, flips4)

    # NO 1: AND vertex v2 with es locked IN, r2 permanently locked OUT (into LOCKED-fed v1),
    # r1 initially IN from v1, v1's blue edge b1 permanently locked INTO u1 (LOCKED)!
    v_n1 = {
        "u1": ("LOCKED",), "u2": ("FREE",),
        "v1": ("AND", "r1", "r2", "b1"),
        "v2": ("AND", "r1", "r2", "es"),
    }
    a_n1 = [("b1", "v1", "u1", 2), ("r1", "v2", "v1", 1), ("r2", "v2", "v1", 1), ("es", "u2", "v2", 2)]
    oss_n1, Tn1, ftn1, _ = compile_ncl_to_oss_and_lecr(v_n1, a_n1, "es", gadget_lib)
    vis_n1 = check_oss_unreachable_full_bfs(oss_n1, "es")

    # NO 2: Protected OR vertex vO with es=L locked IN, bT locked into uT (LOCKED), bR locked into uR (LOCKED)!
    v_n2 = {
        "vO": ("POR", "es", "bT", "bR"),
        "uL": ("FREE",), "uT": ("LOCKED",), "uR": ("LOCKED",),
    }
    a_n2 = [("es", "uL", "vO", 2), ("bT", "vO", "uT", 2), ("bR", "vO", "uR", 2)]
    oss_n2, Tn2, ftn2, _ = compile_ncl_to_oss_and_lecr(v_n2, a_n2, "es", gadget_lib)
    vis_n2 = check_oss_unreachable_full_bfs(oss_n2, "es")

    # NO 3: Single edge es pointing into a LOCKED vertex (and check trivial 2-edge NO gadget K_{1,2})
    v_n3 = {"u1": ("FREE",), "u2": ("LOCKED",)}
    a_n3 = [("es", "u1", "u2", 2)]
    oss_n3, Tn3, ftn3, _ = compile_ncl_to_oss_and_lecr(v_n3, a_n3, "es", gadget_lib)
    vis_n3 = check_oss_unreachable_full_bfs(oss_n3, "es")

    # YES 5: Protected OR vertex: es=R (IN), bT=T (OUT), bL=L (OUT). Flip bT IN, unlock R via S5->S4->S3.
    v_y5 = {"vO": ("POR", "bL", "bT", "es"), "uL": ("FREE",), "uT": ("FREE",), "uR": ("FREE",)}
    a_y5 = [("bL", "vO", "uL", 2), ("bT", "vO", "uT", 2), ("es", "uR", "vO", 2)]
    _, T5, ft5, m5 = compile_ncl_to_oss_and_lecr(v_y5, a_y5, "es", gadget_lib)
    s5 = execute_ncl_yes_witness(T5, ft5, m5, gadget_lib, ["bT"])

    # YES 6: Protected OR vertex: es=T (IN), bL=L (OUT), bR=R (OUT). Flip bL IN, unlock T via S3->S2->S1.
    v_y6 = {"vO": ("POR", "bL", "es", "bR"), "uL": ("FREE",), "uT": ("FREE",), "uR": ("FREE",)}
    a_y6 = [("bL", "vO", "uL", 2), ("es", "uT", "vO", 2), ("bR", "vO", "uR", 2)]
    _, T6, ft6, m6 = compile_ncl_to_oss_and_lecr(v_y6, a_y6, "es", gadget_lib)
    s6 = execute_ncl_yes_witness(T6, ft6, m6, gadget_lib, ["bL"])

    # YES 7: AND vertex with red target edge es=r1 initially locked IN (v2 in lockLR, b2 OUT),
    # flip b2 IN first, unlock es via lockLR -> lockB, flip flag, reverse.
    v_y7 = {
        "u1": ("FREE",), "u2": ("FREE",),
        "v1": ("AND", "es", "r2", "b1"),
        "v2": ("AND", "es", "r2", "b2"),
    }
    a_y7 = [("b1", "u1", "v1", 2), ("es", "v1", "v2", 1), ("r2", "v1", "v2", 1), ("b2", "v2", "u2", 2)]
    _, T7, ft7, m7 = compile_ncl_to_oss_and_lecr(v_y7, a_y7, "es", gadget_lib)
    s7 = execute_ncl_yes_witness(T7, ft7, m7, gadget_lib, ["b2"])

    # NO 4: Protected OR vertex with es=L locked IN, bT & bR locked OUT, plus independent flippable edge bX.
    v_n4 = {
        "vO": ("POR", "es", "bT", "bR"),
        "uL": ("FREE",), "uT": ("LOCKED",), "uR": ("LOCKED",),
        "uX1": ("FREE",), "uX2": ("FREE",),
    }
    a_n4 = [("es", "uL", "vO", 2), ("bT", "vO", "uT", 2), ("bR", "vO", "uR", 2), ("bX", "uX1", "uX2", 2)]
    oss_n4, Tn4, ftn4, _ = compile_ncl_to_oss_and_lecr(v_n4, a_n4, "es", gadget_lib)
    vis_n4 = check_oss_unreachable_full_bfs(oss_n4, "es")

    # NO 5: AND vertex v2 with es locked IN, r2 permanently locked into v3 (b3 LOCKED),
    # while r1 flips freely between v1 (b1 FREE->v1) and v2 (via auxiliary red r3 between v1 and v3).
    v_n5 = {
        "u1": ("FREE",), "u2": ("FREE",), "u3": ("LOCKED",),
        "v1": ("AND", "r1", "r3", "b1"),
        "v2": ("AND", "r1", "r2", "es"),
        "v3": ("AND", "r2", "r3", "b3"),
    }
    a_n5 = [
        ("b1", "u1", "v1", 2), ("r1", "v2", "v1", 1), ("r3", "v1", "v3", 1),
        ("r2", "v2", "v3", 1), ("b3", "v3", "u3", 2), ("es", "u2", "v2", 2),
    ]
    oss_n5, Tn5, ftn5, _ = compile_ncl_to_oss_and_lecr(v_n5, a_n5, "es", gadget_lib)
    vis_n5 = check_oss_unreachable_full_bfs(oss_n5, "es")

    return {
        "YES1_steps": (len(T1.edges), s1),
        "YES2_steps": (len(T2.edges), s2),
        "YES3_steps": (len(T3.edges), s3),
        "YES4_fig9_steps": (len(T4.edges), len(flips4), s4),
        "YES5_porR_steps": (len(T5.edges), s5),
        "YES6_porT_steps": (len(T6.edges), s6),
        "YES7_andRed_steps": (len(T7.edges), s7),
        "NO1_vis": vis_n1,
        "NO2_vis": vis_n2,
        "NO3_vis": vis_n3,
        "NO4_vis": vis_n4,
        "NO5_vis": vis_n5,
    }


def main():
    print("[1/4] Verifying Stage 1 (Fig. 9 + Fig. 3 protected-OR replacement)...")
    fig9_canon = verify_stage1_fig9()
    print("      OK: 1632 valid orientations, 7 connected fibers, all bridges, neutral-protected o1/o2.")

    print("[2/4] Verifying Stage 2 (ss_edge, ss_edge_win, ss_and, ss_or + Hermetic Leak-Closure)...")
    glib = verify_stage2_gadgets()
    print(f"      OK: ss_edge (10 states), ss_edge_win (20 states), ss_and (6 configs), ss_or ({glib['or_cfg_count']} configs); 0 leak failures.")

    print("[3/4] Verifying Stage 3 (exact LECR BFS vs OSS on 4 small instances)...")
    s3_res = verify_stage3_exact_bfs()
    for cname, lvis, ovis in s3_res:
        print(f"      OK: {cname}: |LECR|={lvis}, |OSS_proj|==|OSS|={ovis}")

    print("[4/4] Verifying Stage 4 (end-to-end NCL -> OSS -> LECRTree YES/NO instances)...")
    s4_res = verify_stage4_end_to_end(glib, fig9_canon)
    for k, v in s4_res.items():
        print(f"      OK: {k} = {v}")

    print("PASS")


if __name__ == "__main__":
    main()
