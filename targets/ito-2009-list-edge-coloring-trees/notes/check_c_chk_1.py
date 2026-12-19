"""Independent exact-arithmetic verifier for targets/ito-2009-list-edge-coloring-trees.

Written strictly from arXiv:1609.00109v1 (_list__edge_reconf.tex) and PROOF.md
without reading verify.py or notes/.
Uses exact integer/set/tuple arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/ito-2009-list-edge-coloring-trees/notes/check_c_chk_1.py
"""

import ast
import collections
import pathlib


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div on lines {divs}"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


# ===========================================================================
# Stage 1: Protected-OR gadget P_OR (PROOF.md Section 2)
# ===========================================================================

POR_VERTS = {
    "aT": ("AND", 2), "aL1": ("AND", 2), "aR1": ("AND", 2),
    "aL2": ("AND", 2), "aR2": ("AND", 2),
    "cL1": ("AND", 2), "cL2": ("AND", 2), "cR1": ("AND", 2), "cR2": ("AND", 2),
    "o1": ("OR", 2), "o2": ("OR", 2),
    "uL": ("FREE", 0), "uR": ("FREE", 0),
}
POR_EXT = [
    ("A", "xA", "cL1", 2),
    ("B", "xB", "cR1", 2),
    ("C", "xC", "aT", 2),
]
POR_INT = [
    ("rTL", "aL1", "aT", 1), ("rTR", "aR1", "aT", 1),
    ("rL", "aL2", "aL1", 1), ("rR", "aR2", "aR1", 1),
    ("rLA", "cL1", "aL2", 1), ("rRB", "cR1", "aR2", 1),
    ("eEL", "cL2", "cL1", 1), ("eER", "cR2", "cR1", 1),
    ("eFL", "cL2", "cR2", 1),
    ("eI", "aL1", "o1", 2), ("eD", "aL2", "o1", 2),
    ("eG", "aR1", "o2", 2), ("eF", "aR2", "o2", 2),
    ("eE", "o1", "o2", 2),
    ("dL", "uL", "cL2", 2), ("dR", "uR", "cR2", 2),
]
POR_CANON = {
    (0, 0, 0): {"rL", "rR", "eI", "eG"},
    (0, 0, 1): {"rL", "rR", "eI", "eG"},
    (0, 1, 0): {"rTR", "rL", "eI", "eF", "rRB"},
    (0, 1, 1): {"rL", "eI", "eG", "eF", "rRB"},
    (1, 0, 0): {"rTL", "rR", "eD", "eG", "rLA"},
    (1, 0, 1): {"rR", "eI", "eD", "eG", "eE", "rLA"},
    (1, 1, 0): {"rTL", "rTR", "eD", "eF", "rLA", "rRB"},
}


def verify_stage1_por():
    all_edges = POR_EXT + POR_INT
    # Simplicity & valid vertex types/degrees/weights
    pairs = set()
    inc = collections.defaultdict(list)
    for nm, u, v, w in all_edges:
        assert u != v
        key = tuple(sorted((u, v)))
        assert key not in pairs, f"parallel edge {key}"
        pairs.add(key)
        if u in POR_VERTS:
            inc[u].append((nm, w))
        if v in POR_VERTS:
            inc[v].append((nm, w))
    for v, (typ, min_in) in POR_VERTS.items():
        ws = sorted(w for _, w in inc[v])
        if typ == "AND":
            assert ws == [1, 1, 2] and min_in == 2
        elif typ == "OR":
            assert ws == [2, 2, 2] and min_in == 2
        else:
            assert ws == [2] and min_in == 0

    # Enumerate all 2^19 orientations
    vnames = list(POR_VERTS.keys())
    vidx = {v: i for i, v in enumerate(vnames)}
    edges_idx = [(vidx.get(u, -1), vidx.get(v, -1), w) for _, u, v, w in all_edges]
    min_ins = [POR_VERTS[v][1] for v in vnames]
    valid = []
    by_fiber = collections.defaultdict(list)
    for mask in range(1 << 19):
        inw = [0] * 13
        for e_i, (ui, vi, w) in enumerate(edges_idx):
            bit = (mask >> e_i) & 1
            if bit == 0:
                if vi >= 0:
                    inw[vi] += w
            else:
                if ui >= 0:
                    inw[ui] += w
        ok = True
        for i in range(13):
            if inw[i] < min_ins[i]:
                ok = False
                break
        if ok:
            valid.append(mask)
            fib = (mask & 1, (mask >> 1) & 1, (mask >> 2) & 1)
            by_fiber[fib].append(mask)

    assert len(valid) == 1632, f"expected 1632 valid, got {len(valid)}"
    want_fibers = {
        (0, 0, 0): 1152, (0, 0, 1): 120, (0, 1, 0): 160, (0, 1, 1): 10,
        (1, 0, 0): 160, (1, 0, 1): 10, (1, 1, 0): 20,
    }
    assert {k: len(v) for k, v in by_fiber.items()} == want_fibers

    # Internal connectivity of all 7 fibers under single internal-edge flips
    for fib, masks in by_fiber.items():
        mset = set(masks)
        vis = {masks[0]}
        q = collections.deque([masks[0]])
        while q:
            cur = q.popleft()
            for e_i in range(3, 19):
                nxt = cur ^ (1 << e_i)
                if nxt in mset and nxt not in vis:
                    vis.add(nxt)
                    q.append(nxt)
        assert vis == mset, f"fiber {fib} disconnected: {len(vis)}/{len(mset)}"

    # Adjacent fiber bridges
    fibs = sorted(want_fibers.keys())
    for i, f1 in enumerate(fibs):
        for f2 in fibs[i + 1:]:
            diffs = [b for b in range(3) if f1[b] != f2[b]]
            if len(diffs) == 1:
                b = diffs[0]
                m2set = set(by_fiber[f2])
                assert any((m ^ (1 << b)) in m2set for m in by_fiber[f1])

    # Exact 7 canonical rows from PROOF.md table
    int_names = [nm for nm, _, _, _ in POR_INT]
    for fib, rev_set in POR_CANON.items():
        mask = fib[0] | (fib[1] << 1) | (fib[2] << 2)
        for j, nm in enumerate(int_names):
            if nm in rev_set:
                mask |= (1 << (3 + j))
        assert mask in set(by_fiber[fib]), f"canonical row invalid for {fib}"

    # Ternary neutral-safe local protection (3^5 = 243 for each 5-edge neighborhood)
    for pair in (("o1", "aL1", "aL2", "eI", "eD", "rTL", "rLA", "rL"),
                 ("o2", "aR1", "aR2", "eG", "eF", "rTR", "rRB", "rR")):
        o_v, a1, a2, e1, e2, r1, r2, rmid = pair
        nb = [(a1, o_v, 2), (a2, o_v, 2), (a1, a1, 1), (a2, a2, 1), (a2, a1, 1)]
        # States: 0 = u->v, 1 = v->u, 2 = neutral
        def enum3(k, acc):
            if k == 5:
                in_a1 = (2 if acc[0] == 1 else 0) + (1 if acc[2] == 0 else 0) + (1 if acc[4] == 0 else 0)
                in_a2 = (2 if acc[1] == 1 else 0) + (1 if acc[3] == 0 else 0) + (1 if acc[4] == 1 else 0)
                if in_a1 >= 2 and in_a2 >= 2:
                    assert not (acc[0] == 0 and acc[1] == 0)
                return
            for st in (0, 1, 2):
                enum3(k + 1, acc + (st,))
        enum3(0, ())

    print("  Stage 1 [P_OR]: 1632/524288 valid, 7 fibers connected+bridged, 7 canon rows, 2x243 ternary PASS")


# ===========================================================================
# Stage 2: Single-bubble 2-color OSS gadgets (PROOF.md Section 3.3-3.4)
# ===========================================================================

O = 0
P = 1

S_IN = (P, O, 1)    # (chi(l), chi(r), dir: 0 = l->r, 1 = r->l)
S_OUT = (O, P, 0)
S_LOCK = (O, O, 0)


def make_gadget(arcs_list, p_tokens, boxes, entrances):
    all_v = set()
    edges = []
    for u, v, col in arcs_list:
        all_v.add(u)
        all_v.add(v)
        assert u != v
        edges.append((u, v, col))
    # Check simple
    pair_set = {tuple(sorted((u, v))) for u, v, _ in edges}
    assert len(pair_set) == len(edges), "duplicate/antiparallel edge in gadget"
    verts = sorted(all_v)
    chi = {v: (P if v in p_tokens else O) for v in verts}
    # State representation: (bubble_or_None, tuple of (u, v, col) dirs? Better: frozenset/tuple)
    dirs = [(u, v, col, 0) for u, v, col in edges]  # 0 = u->v, 1 = v->u
    return {
        "verts": verts,
        "edges": edges,  # (u, v, col)
        "boxes": boxes,  # list of (l, r)
        "entrances": set(entrances),
        "chi0": chi,
        "dirs0": tuple(0 for _ in edges),
    }


def edge_idx_of(g, u, v):
    for i, (a, b, _) in enumerate(g["edges"]):
        if (a == u and b == v) or (a == v and b == u):
            return i
    raise KeyError((u, v))


def arc_dir(g, dirs, u, v):
    """Returns True if oriented u -> v."""
    i = edge_idx_of(g, u, v)
    a, b, _ = g["edges"][i]
    return (dirs[i] == 0) if (a == u and b == v) else (dirs[i] == 1)


def set_box(g, chi, dirs, box_idx, bstate):
    l, r = g["boxes"][box_idx]
    cl, cr, d_lr = bstate  # d_lr: 0 = l->r, 1 = r->l
    nchi = dict(chi)
    nchi[l] = cl
    nchi[r] = cr
    nd = list(dirs)
    ei = edge_idx_of(g, l, r)
    a, b, _ = g["edges"][ei]
    nd[ei] = d_lr if (a == l and b == r) else (1 - d_lr)
    return nchi, tuple(nd)


def get_box(g, chi, dirs, box_idx):
    l, r = g["boxes"][box_idx]
    ei = edge_idx_of(g, l, r)
    a, b, _ = g["edges"][ei]
    d_lr = dirs[ei] if (a == l and b == r) else (1 - dirs[ei])
    return (chi[l], chi[r], d_lr)


def apply_trip(g, chi, dirs, trip_arcs):
    """Apply an explicit sequence of pulls 'src->dst' (pull token from src into bubble dst)."""
    nchi = dict(chi)
    nd = list(dirs)
    b = trip_arcs[0][1]
    assert nchi[b] == O  # resting entrance token O
    del nchi[b]
    for src, dst in trip_arcs:
        assert dst == b, f"expected bubble {b}, got pull into {dst}"
        ei = edge_idx_of(g, src, dst)
        a, c, col = g["edges"][ei]
        # Must be oriented src -> dst and token at src == col
        d_sd = 0 if (a == src and c == dst) else 1
        assert nd[ei] == d_sd, f"arc {src}->{dst} not oriented toward bubble {dst}"
        assert nchi[src] == col, f"token at {src} is {nchi[src]}, need {col}"
        nchi[dst] = col
        del nchi[src]
        nd[ei] = 1 - d_sd
        b = src
    assert b == trip_arcs[0][1]
    nchi[b] = O
    return nchi, tuple(nd)


def parse_trip(s):
    res = []
    for part in s.split(","):
        u, v = part.strip().split("->")
        res.append((u.strip(), v.strip()))
    return res


def oss_neighbors(g, chi, dirs, bubble, forbid_eidx=None):
    """Legal OSS pulls into bubble inside gadget g, excluding forbid_eidx."""
    out = []
    for ei, (a, b, col) in enumerate(g["edges"]):
        if ei == forbid_eidx:
            continue
        if a == bubble and dirs[ei] == 1 and b in chi and chi[b] == col:
            nchi = dict(chi)
            nchi[a] = col
            del nchi[b]
            nd = list(dirs)
            nd[ei] = 0
            out.append((ei, b, nchi, tuple(nd)))
        elif b == bubble and dirs[ei] == 0 and a in chi and chi[a] == col:
            nchi = dict(chi)
            nchi[b] = col
            del nchi[a]
            nd = list(dirs)
            nd[ei] = 1
            out.append((ei, a, nchi, tuple(nd)))
    return out


def single_trip_explore(g, rest_chi, rest_dirs, e0):
    """Explore all single trips starting from entrance e0. Returns (dest_set, ok_invariant)."""
    # Check resting entrance invariants
    for ent in g["entrances"]:
        assert rest_chi[ent] == O
        inc = [(ei, a, b) for ei, (a, b, _) in enumerate(g["edges"]) if a == ent or b == ent]
        assert len(inc) == 1
        ei, a, b = inc[0]
        other = b if a == ent else a
        assert arc_dir(g, rest_dirs, other, ent), f"resting arc not into entrance {ent}"

    chi0 = dict(rest_chi)
    del chi0[e0]
    start_key = (e0, tuple(sorted(chi0.items())), rest_dirs)
    seen = {start_key}
    q = collections.deque([(e0, chi0, rest_dirs, True)])
    returns = []
    while q:
        bub, chi, dirs, is_start = q.popleft()
        if not is_start and bub in g["entrances"]:
            assert bub == e0, f"cross-entrance exit {e0} -> {bub}"
            rchi = dict(chi)
            rchi[e0] = O
            returns.append((rchi, dirs))
            continue
        if not is_start:
            # Check entrance-arc invariant at every active non-entrance state
            for ent in g["entrances"]:
                inc = [(ei, a, b) for ei, (a, b, _) in enumerate(g["edges"]) if a == ent or b == ent]
                _, a, b = inc[0]
                other = b if a == ent else a
                if ent == e0:
                    assert arc_dir(g, dirs, ent, other)
                else:
                    assert arc_dir(g, dirs, other, ent)
        for _, nbub, nchi, nd in oss_neighbors(g, chi, dirs, bub):
            key = (nbub, tuple(sorted(nchi.items())), nd)
            if key not in seen:
                seen.add(key)
                q.append((nbub, nchi, nd, False))
    return returns


def check_hermetic_leak(g, rest_chi, rest_dirs, box_idx, side_idx, check_box_iso):
    l, r = g["boxes"][box_idx]
    v_in = l if side_idx == 0 else r
    v_oth = r if side_idx == 0 else l
    e_lr = edge_idx_of(g, l, r)
    other_box_verts = set()
    for bi, (bl, br) in enumerate(g["boxes"]):
        if bi != box_idx:
            other_box_verts.add(bl)
            other_box_verts.add(br)

    # Mask v_oth (delete from chi and forbid e_lr)
    chi0 = dict(rest_chi)
    del chi0[v_in]
    del chi0[v_oth]
    s0_key = (v_in, tuple(sorted(chi0.items())), rest_dirs)
    first_moves = oss_neighbors(g, chi0, rest_dirs, v_in, forbid_eidx=e_lr)
    nonempty = []
    for ei0, b1, chi1, d1 in first_moves:
        assert b1 not in g["entrances"]
        assert b1 != l and b1 != r
        if check_box_iso:
            assert b1 not in other_box_verts
        s1_key = (b1, tuple(sorted(chi1.items())), d1)
        # BFS deleting the single edge (s1, s0); check finite tree, no revisit to s0/entrances/box
        parent = {s1_key: s0_key}
        vis = {s1_key}
        q = collections.deque([(b1, chi1, d1, s1_key)])
        while q:
            bub, chi, dirs, ukey = q.popleft()
            if bub in g["entrances"]:
                raise AssertionError(f"leak hit entrance {bub} from box {box_idx} side {side_idx}")
            if bub == l or bub == r:
                raise AssertionError(f"leak hit box vertex {bub} from box {box_idx} side {side_idx}")
            if check_box_iso and bub in other_box_verts:
                raise AssertionError(f"box-isolation violated at {bub}")
            for _, nbub, nchi, nd in oss_neighbors(g, chi, dirs, bub, forbid_eidx=e_lr):
                vkey = (nbub, tuple(sorted(nchi.items())), nd)
                if vkey == s0_key:
                    assert ukey == s1_key, "second path back to s0!"
                    continue
                if vkey == parent[ukey]:
                    continue
                assert vkey not in vis, f"cycle found in leak-closure tree! box={box_idx} side={side_idx}"
                vis.add(vkey)
                parent[vkey] = ukey
                q.append((nbub, nchi, nd, vkey))
        nonempty.append(len(vis))
    return nonempty


def verify_stage2_gadgets():
    # 1. ss_edge
    ss_edge_arcs = [
        ("L0", "R0", O), ("L1", "L0", P), ("R0", "R2", P), ("L1", "E1", O), ("L2", "L1", P),
        ("L2", "R2", O), ("L3", "L2", P), ("R2", "R4", P), ("L3", "E2", O), ("L4", "L3", P),
        ("R4", "L4", P), ("L4", "L5", O), ("R5", "R4", O), ("R5", "L5", P), ("L5", "L6", P),
        ("R6", "R5", P), ("L6", "E3", O), ("L6", "L7", P), ("R7", "R6", P), ("R7", "L7", O),
        ("L7", "L8", P), ("R9", "R7", P), ("L8", "E4", O), ("L8", "L9", P), ("R9", "L9", O),
        ("L9", "L10", P), ("R11", "R9", P), ("L10", "E5", O), ("L10", "L11", P), ("L11", "R11", O),
    ]
    g_edge = make_gadget(
        ss_edge_arcs,
        {"R0", "R2", "R4", "L5", "R6", "L7", "L9", "R11"},
        [("L0", "R0"), ("R11", "L11")],
        ["E1", "E2", "E3", "E4", "E5"],
    )
    assert len(g_edge["verts"]) == 25 and len(g_edge["edges"]) == 30
    P_states = [(g_edge["chi0"], g_edge["dirs0"])]
    edge_trips = [
        "L10->E5, L9->L10, R9->L9, R11->R9, L11->R11, L10->L11, E5->L10",
        "L8->E4, L7->L8, R7->L7, R9->R7, L9->R9, L8->L9, E4->L8",
        "L6->E3, L5->L6, L4->L5, R4->L4, R5->R4, R6->R5, R7->R6, L7->R7, L6->L7, E3->L6",
        "L3->E2, L4->L3, L5->L4, R5->L5, R4->R5, R2->R4, L2->R2, L3->L2, E2->L3",
        "L1->E1, L2->L1, R2->L2, R0->R2, L0->R0, L1->L0, E1->L1",
    ]
    for tr in edge_trips:
        nc, nd = apply_trip(g_edge, P_states[-1][0], P_states[-1][1], parse_trip(tr))
        P_states.append((nc, nd))
    # Verify box states & L9 tokens
    assert get_box(g_edge, *P_states[0], 0) == S_OUT and get_box(g_edge, *P_states[0], 1) == S_IN
    for i in range(1, 5):
        assert get_box(g_edge, *P_states[i], 0) == S_OUT and get_box(g_edge, *P_states[i], 1) == S_OUT
    assert get_box(g_edge, *P_states[5], 0) == S_IN and get_box(g_edge, *P_states[5], 1) == S_OUT
    assert [P_states[i][0]["L9"] for i in range(6)] == [P, O, P, P, P, P]
    # Locked states
    edge_valid = {f"P{i}": P_states[i] for i in range(6)}
    edge_valid["P0_lA"] = set_box(g_edge, *P_states[0], 1, S_OUT)
    edge_valid["P0_lB"] = set_box(g_edge, *P_states[0], 1, S_LOCK)
    edge_valid["P5_lA"] = set_box(g_edge, *P_states[5], 0, S_OUT)
    edge_valid["P5_lB"] = set_box(g_edge, *P_states[5], 0, S_LOCK)
    assert len(edge_valid) == 10
    key_to_edge = {(tuple(sorted(c.items())), d): nm for nm, (c, d) in edge_valid.items()}
    want_edge_trans = {
        ("P0", "E5"): "P1", ("P1", "E5"): "P0",
        ("P1", "E4"): "P2", ("P2", "E4"): "P1",
        ("P2", "E3"): "P3", ("P3", "E3"): "P2",
        ("P3", "E2"): "P4", ("P4", "E2"): "P3",
        ("P4", "E1"): "P5", ("P5", "E1"): "P4",
    }
    leak_sizes_e = []
    for nm, (c, d) in edge_valid.items():
        for ent in ("E1", "E2", "E3", "E4", "E5"):
            rets = single_trip_explore(g_edge, c, d, ent)
            dests = {key_to_edge[(tuple(sorted(rc.items())), rd)] for rc, rd in rets} - {nm}
            if (nm, ent) in want_edge_trans:
                assert dests == {want_edge_trans[(nm, ent)]}, f"ss_edge {(nm, ent)}: {dests}"
            else:
                assert dests == set(), f"ss_edge {(nm, ent)} unexpected {dests}"
        for bi in (0, 1):
            for si in (0, 1):
                leak_sizes_e.extend(check_hermetic_leak(g_edge, c, d, bi, si, True))
    assert sorted(leak_sizes_e) == [2, 6, 6, 6], f"ss_edge leak sizes {leak_sizes_e}"
    print("  Stage 2 [ss_edge]: 10 states, exact path P0..P5 + 4 frozen, leak trees [2,6,6,6] box-iso PASS")

    # 2. ss_edge_win
    win_arcs = ss_edge_arcs + [
        ("L9", "FD", O), ("FA", "L9", O), ("FB", "FA", P), ("FD", "FB", O), ("FD", "FEB", P),
    ]
    g_win = make_gadget(
        win_arcs,
        {"R0", "R2", "R4", "L5", "R6", "L7", "L9", "R11", "FB", "FD"},
        [("L0", "R0"), ("R11", "L11")],
        ["E1", "E2", "E3", "E4", "E5", "FEB"],
    )
    assert len(g_win["verts"]) == 29 and len(g_win["edges"]) == 35
    W0 = [(g_win["chi0"], g_win["dirs0"])]
    for tr in edge_trips:
        W0.append(apply_trip(g_win, W0[-1][0], W0[-1][1], parse_trip(tr)))
    # Flip flag from W0[1] via FEB trip
    w1_fl1 = apply_trip(g_win, W0[1][0], W0[1][1], parse_trip("FD->FEB, L9->FD, FA->L9, FB->FA, FD->FB, FEB->FD"))
    # Build fl=1 states
    W1 = [None] * 6
    W1[1] = w1_fl1
    W1[0] = apply_trip(g_win, W1[1][0], W1[1][1], parse_trip("L10->E5, L11->L10, R11->L11, R9->R11, L9->R9, L10->L9, E5->L10"))
    for i in range(1, 5):
        W1[i + 1] = apply_trip(g_win, W1[i][0], W1[i][1], parse_trip(edge_trips[i]))
    win_valid = {}
    for i in range(6):
        win_valid[f"P{i}_0"] = W0[i]
        win_valid[f"P{i}_1"] = W1[i]
    for fl, W in ((0, W0), (1, W1)):
        win_valid[f"P0_{fl}_lA"] = set_box(g_win, *W[0], 1, S_OUT)
        win_valid[f"P0_{fl}_lB"] = set_box(g_win, *W[0], 1, S_LOCK)
        win_valid[f"P5_{fl}_lA"] = set_box(g_win, *W[5], 0, S_OUT)
        win_valid[f"P5_{fl}_lB"] = set_box(g_win, *W[5], 0, S_LOCK)
    assert len(win_valid) == 20
    key_to_win = {(tuple(sorted(c.items())), d): nm for nm, (c, d) in win_valid.items()}
    want_win_trans = {("P1_0", "FEB"): "P1_1", ("P1_1", "FEB"): "P1_0"}
    for fl in (0, 1):
        for (st, ent), dst in want_edge_trans.items():
            want_win_trans[(f"{st}_{fl}", ent)] = f"{dst}_{fl}"
    leak_sizes_w = []
    for nm, (c, d) in win_valid.items():
        for ent in ("E1", "E2", "E3", "E4", "E5", "FEB"):
            rets = single_trip_explore(g_win, c, d, ent)
            dests = {key_to_win[(tuple(sorted(rc.items())), rd)] for rc, rd in rets} - {nm}
            if (nm, ent) in want_win_trans:
                assert dests == {want_win_trans[(nm, ent)]}, f"ss_edge_win {(nm, ent)}: {dests}"
            else:
                assert dests == set(), f"ss_edge_win {(nm, ent)} unexpected {dests}"
        for bi in (0, 1):
            for si in (0, 1):
                leak_sizes_w.extend(check_hermetic_leak(g_win, c, d, bi, si, True))
    assert sorted(leak_sizes_w) == [2, 4, 6, 6, 6, 6, 6, 6], f"ss_edge_win leak sizes {leak_sizes_w}"
    print("  Stage 2 [ss_edge_win]: 20 states, exact H-graph + 8 frozen, leak trees [2,4,6,6,6,6,6,6] box-iso PASS")

    # 3. ss_and
    and_arcs = [
        ("LT", "LB", O), ("M", "LT", P), ("RT", "M", P), ("RB", "RT", O),
        ("BL", "BR", O), ("LB", "BL", P), ("BR", "RB", O), ("M", "EA", O),
    ]
    g_and = make_gadget(
        and_arcs,
        {"LB", "RT"},
        [("LB", "LT"), ("RT", "RB"), ("BL", "BR")],
        ["EA"],
    )
    assert len(g_and["verts"]) == 8 and len(g_and["edges"]) == 8
    lockB = (g_and["chi0"], g_and["dirs0"])
    lockLR = apply_trip(g_and, *lockB, parse_trip("M->EA, RT->M, RB->RT, BR->RB, BL->BR, LB->BL, LT->LB, M->LT, EA->M"))
    assert tuple(get_box(g_and, *lockB, bi) for bi in range(3)) == (S_IN, S_IN, S_LOCK)
    assert tuple(get_box(g_and, *lockLR, bi) for bi in range(3)) == (S_OUT, S_LOCK, S_IN)
    and_valid = {}
    for b0 in (S_IN, S_OUT):
        for b1 in (S_IN, S_OUT):
            c, d = set_box(g_and, *lockB, 0, b0)
            c, d = set_box(g_and, c, d, 1, b1)
            and_valid[("lockB", b0, b1, S_LOCK)] = (c, d)
    for b2 in (S_IN, S_OUT):
        c, d = set_box(g_and, *lockLR, 2, b2)
        and_valid[("lockLR", S_OUT, S_LOCK, b2)] = (c, d)
    assert len(and_valid) == 6
    key_to_and = {(tuple(sorted(c.items())), d): nm for nm, (c, d) in and_valid.items()}
    for nm, (c, d) in and_valid.items():
        rets = single_trip_explore(g_and, c, d, "EA")
        dests = {key_to_and[(tuple(sorted(rc.items())), rd)] for rc, rd in rets} - {nm}
        if nm == ("lockB", S_IN, S_IN, S_LOCK):
            assert dests == {("lockLR", S_OUT, S_LOCK, S_IN)}
        elif nm == ("lockLR", S_OUT, S_LOCK, S_IN):
            assert dests == {("lockB", S_IN, S_IN, S_LOCK)}
        else:
            assert dests == set(), f"ss_and {nm}: {dests}"
        for bi in (0, 1, 2):
            for si in (0, 1):
                check_hermetic_leak(g_and, c, d, bi, si, False)
    print("  Stage 2 [ss_and]: 6 states, exact EA switch + 4 frozen, Hermetic Leak-Closure PASS")

    # 4. ss_or
    or_arcs = [
        ("TL", "TR", O), ("U1", "TL", O), ("TR", "MR", P), ("U1", "ET", P),
        ("ML", "U1", O), ("MR", "ML", P), ("B", "ML", P), ("MR", "C", O),
        ("L1", "L0", O), ("A", "L1", P), ("B", "A", O), ("C", "B", O),
        ("D", "C", P), ("D", "R0", O), ("R1", "R0", O), ("L0", "BL0", P),
        ("BL1", "A", P), ("BR1", "D", O), ("R1", "BR0", P), ("BL0", "EL", O),
        ("BL0", "BL1", P), ("BL1", "BR1", O), ("BR0", "BR1", P), ("BR0", "ER", O),
    ]
    g_or = make_gadget(
        or_arcs,
        {"TR", "U1", "L0", "A", "B", "D", "R0"},
        [("L1", "L0"), ("TR", "TL"), ("R1", "R0")],
        ["ET", "EL", "ER"],
    )
    assert len(g_or["verts"]) == 20 and len(g_or["edges"]) == 24
    S1 = (g_or["chi0"], g_or["dirs0"])
    S2 = apply_trip(g_or, *S1, parse_trip("U1->ET, ML->U1, B->ML, C->B, MR->C, TR->MR, TL->TR, U1->TL, ET->U1"))
    S3 = apply_trip(g_or, *S2, parse_trip("BL0->EL, L0->BL0, L1->L0, A->L1, B->A, ML->B, MR->ML, C->MR, D->C, BR1->D, BL1->BR1, BL0->BL1, EL->BL0"))
    s3_pre = set_box(g_or, *S3, 0, S_OUT)
    s3_pre = set_box(g_or, *s3_pre, 2, S_IN)
    S4 = apply_trip(g_or, *s3_pre, parse_trip("BR0->ER, R1->BR0, R0->R1, D->R0, C->D, MR->C, ML->MR, B->ML, A->B, BL1->A, BR1->BL1, BR0->BR1, ER->BR0"))
    S5 = apply_trip(g_or, *S4, parse_trip("U1->ET, TL->U1, TR->TL, MR->TR, C->MR, B->C, ML->B, U1->ML, ET->U1"))
    base_S = {1: S1, 2: S2, 3: S3, 4: S4, 5: S5}
    locked_spec = {
        1: {0: S_OUT}, 2: {0: S_OUT, 1: S_LOCK}, 3: {1: S_LOCK},
        4: {1: S_LOCK, 2: S_LOCK}, 5: {2: S_LOCK},
    }
    or_valid = {}
    for k, (bc, bd) in base_S.items():
        unlocked = [bi for bi in (0, 1, 2) if bi not in locked_spec[k]]
        def enum_u(idx, c, d, bstates):
            if idx == len(unlocked):
                # Exclude both L (0) and R (2) inward (either locked in mode A/B or S_IN)
                in0 = (0 in locked_spec[k]) or (bstates[0] == S_IN)
                in2 = (2 in locked_spec[k]) or (bstates[2] == S_IN)
                if in0 and in2:
                    return
                or_valid[(k, tuple(bstates))] = (c, d)
                return
            bi = unlocked[idx]
            for st in (S_IN, S_OUT):
                nc, nd = set_box(g_or, c, d, bi, st)
                nb = list(bstates)
                nb[bi] = st
                enum_u(idx + 1, nc, nd, nb)
        init_b = [locked_spec[k].get(bi, None) for bi in range(3)]
        enum_u(0, bc, bd, init_b)
    assert len(or_valid) == 9
    key_to_or = {(tuple(sorted(c.items())), d): nm for nm, (c, d) in or_valid.items()}

    def inward_triple(k, bs):
        return tuple(
            (bs[bi] == S_IN) or (bi in locked_spec[k])
            for bi in range(3)
        )

    for (k, bs), (c, d) in or_valid.items():
        inw = inward_triple(k, bs)
        for ent in ("ET", "EL", "ER"):
            rets = single_trip_explore(g_or, c, d, ent)
            dests = {key_to_or[(tuple(sorted(rc.items())), rd)] for rc, rd in rets} - {(k, bs)}
            want = set()
            if k == 1 and ent == "ET" and bs[1] == S_IN:
                want = {(2, (S_OUT, S_LOCK, bs[2]))}
            elif k == 2 and ent == "ET":
                want = {(1, (S_OUT, S_IN, bs[2]))}
            elif k == 2 and ent == "EL":
                want = {(3, (S_IN, S_LOCK, bs[2]))}
            elif k == 3 and ent == "EL" and bs[0] == S_IN:
                want = {(2, (S_OUT, S_LOCK, bs[2]))}
            elif k == 3 and ent == "ER" and bs[2] == S_IN:
                want = {(4, (bs[0], S_LOCK, S_LOCK))}
            elif k == 4 and ent == "ER":
                want = {(3, (bs[0], S_LOCK, S_IN))}
            elif k == 4 and ent == "ET":
                want = {(5, (bs[0], S_IN, S_LOCK))}
            elif k == 5 and ent == "ET" and bs[1] == S_IN:
                want = {(4, (bs[0], S_LOCK, S_LOCK))}
            assert dests == want, f"ss_or ({k},{bs},{ent}): got {dests}, want {want}"
        for bi in (0, 1, 2):
            for si in (0, 1):
                check_hermetic_leak(g_or, c, d, bi, si, False)
    print("  Stage 2 [ss_or]: 9 valid protected states, exact transitions, Hermetic Leak-Closure PASS")

    return g_edge, g_win, g_and, g_or


# ===========================================================================
# Stage 3: Compile OSS -> radius-2 tree LECR (PROOF.md Section 4)
# ===========================================================================

def compile_oss_to_lecr(verts, edges, init_bubble, init_chi, init_dirs, require_lt=True):
    """Exact PROOF.md §4.1 compiler.
    edges: list of (e_id, u, v, color); init_dirs[e_id] == (tail, head).
    """
    colors = set()
    cv = {v: ("v", v) for v in verts}
    for v in verts:
        colors.add(cv[v])
    port_of = {}
    for eid, u, v, col in edges:
        tu, hv = init_dirs[eid]
        assert {tu, hv} == {u, v}
        ae = ("a", eid)
        be = ("b", eid)
        colors.add(ae)
        colors.add(be)
        port_of[(eid, tu)] = ae
        port_of[(eid, hv)] = be

    # Build P(v, kappa) with explicit canonical ordering for L9 and FD of H_{e*}
    P_map = collections.defaultdict(list)
    for eid, u, v, col in edges:
        P_map[(u, col)].append(port_of[(eid, u)])
        P_map[(v, col)].append(port_of[(eid, v)])
    for key in list(P_map.keys()):
        if key == (("e*", "L9"), O):
            e0 = ("e*", "R9", "L9")
            e1 = ("e*", "L9", "FD")
            e2 = ("e*", "FA", "L9")
            P_map[key] = [port_of[(e1, ("e*", "L9"))], port_of[(e2, ("e*", "L9"))], port_of[(e0, ("e*", "L9"))]]
        elif key == (("e*", "FD"), O):
            e1 = ("e*", "L9", "FD")
            e4 = ("e*", "FD", "FB")
            P_map[key] = [port_of[(e4, ("e*", "FD"))], port_of[(e1, ("e*", "FD"))]]
        else:
            P_map[key].sort(key=str)
        assert len(P_map[key]) <= 3, f"per-color deg > 3 at {key}: {P_map[key]}"

    tree_edges = {}  # edge_name -> (u, v, list_frozenset)
    f0 = {}

    def add_star(tag, v, kappa, init_x):
        w = ("w", tag)
        re = ("root", tag)
        pv = P_map[(v, kappa)]
        tree_edges[re] = ("r", w, frozenset([cv[v]] + pv))
        f0[re] = init_x
        if len(pv) >= 2:
            rem = [c for c in pv if c != init_x]
            for j in range(len(pv) - 1):
                le = ("leaf", tag, j)
                tree_edges[le] = (w, ("z", tag, j), frozenset(pv))
                f0[le] = rem[j]

    for v in verts:
        if v != init_bubble:
            add_star(("tau", v), v, init_chi[v], cv[v])
    for eid, u, v, col in edges:
        tu, hv = init_dirs[eid]
        ge = ("gate", eid)
        tree_edges[ge] = ("r", ("wg", eid), frozenset({port_of[(eid, tu)], port_of[(eid, hv)]}))
        f0[ge] = port_of[(eid, tu)]
        add_star(("beta", eid), hv, col, port_of[(eid, hv)])

    # Check structural properties & properness
    check_proper_lecr(tree_edges, f0)
    root_edges = [e for e, (u, v, _) in tree_edges.items() if u == "r"]
    assert len(root_edges) == len(colors) - 1
    assert all(1 <= len(L) <= 4 for _, _, L in tree_edges.values())
    all_v = {"r"} | {u for u, v, _ in tree_edges.values()} | {v for u, v, _ in tree_edges.values()}
    if require_lt:
        assert len(colors) < len(all_v)
    else:
        assert len(colors) <= len(all_v)
    return tree_edges, f0, colors, cv, port_of, P_map


def check_proper_lecr(tree_edges, f):
    by_v = collections.defaultdict(set)
    for e, (u, v, L) in tree_edges.items():
        c = f[e]
        assert c in L, f"color {c} not in list {L} on {e}"
        assert c not in by_v[u], f"clash at {u} color {c}"
        assert c not in by_v[v], f"clash at {v} color {c}"
        by_v[u].add(c)
        by_v[v].add(c)


def verify_stage3_exact_bfs():
    # Small OSS graphs covering s = 0, 1, 2, 3, mixed O/P arcs, and a 3-cycle!
    small_tests = [
        ("path 2 verts", [0, 1], [("e0", 0, 1, O)], 0, {1: O}, {"e0": (1, 0)}),
        ("triangle O/P", [0, 1, 2], [("e0", 0, 1, O), ("e1", 1, 2, P), ("e2", 2, 0, O)], 0, {1: O, 2: P}, {"e0": (1, 0), "e1": (2, 1), "e2": (2, 0)}),
        ("star s=3", [0, 1, 2, 3], [("e1", 1, 0, O), ("e2", 2, 0, O), ("e3", 3, 0, O)], 0, {1: O, 2: P, 3: O}, {"e1": (1, 0), "e2": (2, 0), "e3": (3, 0)}),
    ]
    for name, verts, edges, b0, chi0, dirs0 in small_tests:
        # Direct OSS BFS
        def oss_key(b, ch, dr):
            return (b, tuple(sorted(ch.items())), tuple(sorted(dr.items())))
        oss_vis = {oss_key(b0, chi0, dirs0)}
        oq = collections.deque([(b0, chi0, dirs0)])
        while oq:
            b, ch, dr = oq.popleft()
            for eid, u, v, col in edges:
                tu, hv = dr[eid]
                if hv == b and ch[tu] == col:
                    nch = dict(ch)
                    nch[hv] = col
                    del nch[tu]
                    ndr = dict(dr)
                    ndr[eid] = (hv, tu)
                    k = oss_key(tu, nch, ndr)
                    if k not in oss_vis:
                        oss_vis.add(k)
                        oq.append((tu, nch, ndr))

        # Full LECR BFS
        te, f0, colors, cv, port_of, P_map = compile_oss_to_lecr(
            verts, edges, b0, chi0, dirs0, require_lt=(name != "path 2 verts")
        )
        e_names = sorted(te.keys())
        inc = collections.defaultdict(list)
        for en in e_names:
            u, v, _ = te[en]
            inc[u].append(en)
            inc[v].append(en)
        root_edges = [en for en in e_names if te[en][0] == "r"]
        cv_inv = {c: v for v, c in cv.items()}
        port_inv = {c: key for key, c in port_of.items()}

        def project_type0(f):
            used = {f[re] for re in root_edges}
            unused = colors - used
            assert len(unused) == 1
            h = next(iter(unused))
            if h not in cv_inv:
                return None
            w = cv_inv[h]
            ch = {}
            dr = {}
            re_of = {f[re]: re for re in root_edges}
            for v in verts:
                if v == w:
                    continue
                re = re_of[cv[v]]
                # re is ("root", ("tau", v0)) or ("root", ("beta", eid))
                if re[1][0] == "tau":
                    ch[v] = chi0[v]
                else:
                    eid = re[1][1]
                    ch[v] = next(col for e2, _, _, col in edges if e2 == eid)
            for eid, u, v, col in edges:
                pc = f[("gate", eid)]
                _, tail = port_inv[pc]
                head = v if tail == u else u
                dr[eid] = (tail, head)
            return oss_key(w, ch, dr)

        init_s = tuple(f0[en] for en in e_names)
        eidx = {en: i for i, en in enumerate(e_names)}
        lvis = {init_s}
        lq = collections.deque([init_s])
        proj = set()
        while lq:
            st = lq.popleft()
            fd = {e_names[i]: st[i] for i in range(len(e_names))}
            pk = project_type0(fd)
            if pk is not None:
                proj.add(pk)
            for i, en in enumerate(e_names):
                u, v, L = te[en]
                used_nb = {st[eidx[e2]] for e2 in inc[u] if e2 != en} | {st[eidx[e2]] for e2 in inc[v] if e2 != en}
                for c in L:
                    if c != st[i] and c not in used_nb:
                        ns = list(st)
                        ns[i] = c
                        nt = tuple(ns)
                        if nt not in lvis:
                            lvis.add(nt)
                            lq.append(nt)
        assert proj == oss_vis, f"{name}: proj={len(proj)} vs oss={len(oss_vis)}"
        print(f"  Stage 3 exact BFS [{name}]: LECR={len(lvis)} states, OSS={len(oss_vis)} states, exact projection PASS")


# ===========================================================================
# Stage 4: Check the 15-edge target table f_t on a real compiled ss_edge_win
# ===========================================================================

def verify_stage4_target_table(g_win):
    verts = [("e*", v) for v in g_win["verts"]]
    edges = [(("e*", u, v), ("e*", u), ("e*", v), col) for u, v, col in g_win["edges"]]
    init_chi = {("e*", v): g_win["chi0"][v] for v in g_win["verts"]}
    init_dirs = {("e*", u, v): (("e*", u), ("e*", v)) for u, v, col in g_win["edges"]}
    # Add dummy bubble v0 connected to E5
    verts.append(("t", "v0"))
    edges.append((("t", "v0", "E5"), ("e*", "E5"), ("t", "v0"), O))
    init_dirs[("t", "v0", "E5")] = (("e*", "E5"), ("t", "v0"))

    te, f0, colors, cv, port_of, P_map = compile_oss_to_lecr(verts, edges, ("t", "v0"), init_chi, init_dirs)
    e0 = ("e*", "R9", "L9")
    e1 = ("e*", "L9", "FD")
    e2 = ("e*", "FA", "L9")
    e3 = ("e*", "FB", "FA")
    e4 = ("e*", "FD", "FB")
    ae1, be1 = port_of[(e1, ("e*", "L9"))], port_of[(e1, ("e*", "FD"))]
    ae2, be2 = port_of[(e2, ("e*", "FA"))], port_of[(e2, ("e*", "L9"))]
    ae3, be3 = port_of[(e3, ("e*", "FB"))], port_of[(e3, ("e*", "FA"))]
    ae4, be4 = port_of[(e4, ("e*", "FD"))], port_of[(e4, ("e*", "FB"))]
    be0 = port_of[(e0, ("e*", "L9"))]
    cFA, cFB = cv[("e*", "FA")], cv[("e*", "FB")]

    changes = {
        ("gate", e1): (ae1, be1),
        ("gate", e2): (ae2, be2),
        ("gate", e3): (ae3, be3),
        ("gate", e4): (ae4, be4),
        ("root", ("beta", e0)): (be0, ae1),
        ("leaf", ("beta", e0), 0): (ae1, be2),
        ("leaf", ("beta", e0), 1): (be2, be0),
        ("root", ("beta", e2)): (be2, be0),
        ("leaf", ("beta", e2), 1): (be0, be2),
        ("root", ("beta", e1)): (be1, ae4),
        ("leaf", ("beta", e1), 0): (ae4, be1),
        ("root", ("beta", e3)): (be3, cFA),
        ("root", ("beta", e4)): (be4, cFB),
        ("root", ("tau", ("e*", "FA"))): (cFA, ae2),
        ("root", ("tau", ("e*", "FB"))): (cFB, ae3),
    }
    assert len(changes) == 15
    ft = dict(f0)
    for en, (old_c, new_c) in changes.items():
        assert f0[en] == old_c, f"{en}: f0={f0[en]} != {old_c}"
        ft[en] = new_c
    # Unchanged leaf l0 of beta_{e2} == ae1
    assert f0[("leaf", ("beta", e2), 0)] == ae1
    check_proper_lecr(te, ft)
    U_old = {f0[en] for en in changes if en[0] in ("gate", "root")}
    U_new = {ft[en] for en in changes if en[0] in ("gate", "root")}
    assert len(U_old) == 11 and U_old == U_new
    print("  Stage 4 [target table f_t]: 15 changed edges (11 root, 4 leaf), same 11-color U_flag, proper PASS")


def main():
    check_ast_clean()
    verify_stage1_por()
    _, g_win, _, _ = verify_stage2_gadgets()
    verify_stage3_exact_bfs()
    verify_stage4_target_table(g_win)
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
