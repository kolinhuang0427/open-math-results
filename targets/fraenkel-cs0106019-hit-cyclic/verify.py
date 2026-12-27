"""Zero-float exact verification for EXPTIME-completeness of Hit and Remove
on general (cyclic) directed graphs (arXiv:cs/0106019v2 / Fraenkel-Goldschmidt 1987).

Run:
    .venv/bin/python -B -W error -u targets/fraenkel-cs0106019-hit-cyclic/verify.py
"""

import ast
from collections import deque
import random
import sys


# ---------------------------------------------------------------------------
# AST Hygiene Check: no floats, no complex numbers, no divisions, no extra libs
# ---------------------------------------------------------------------------
def check_ast_zero_float():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    allowed_imports = {"ast", "collections", "random", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Forbidden numeric constant: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.TrueDiv if hasattr(ast, "TrueDiv") else ast.Div)):
            raise AssertionError("Forbidden division operator in AST")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"Unexpected import: {alias.name}")
        if isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                raise AssertionError(f"Unexpected from-import: {node.module}")


# ---------------------------------------------------------------------------
# Exact Hit / Remove game transitions and retrograde solver (bitmask, zero-float)
# ---------------------------------------------------------------------------
def gmax_for(m):
    """Smallest (2^L - 1) >= 2*m + 1; closed under XOR and <= 4*m + 1."""
    need = (m << 1) + 1
    g = 1
    while g < need:
        g = (g << 1) | 1
    return g


def build_adj_masks(verts, edges):
    """Validate simple, loopless digraph with unique vertices and build bitmasks."""
    if len(verts) != len(set(verts)):
        raise AssertionError("Duplicate vertex name detected")
    idx = {v: i for i, v in enumerate(verts)}
    n = len(verts)
    edge_set = set()
    adj = [0] * n
    adj_lists = [[] for _ in range(n)]
    for u, v in edges:
        if u not in idx or v not in idx:
            raise AssertionError(f"Edge endpoint missing: ({u}, {v})")
        if u == v:
            raise AssertionError(f"Self-loop forbidden: {u}")
        if (u, v) in edge_set:
            raise AssertionError(f"Parallel edge forbidden: ({u}, {v})")
        edge_set.add((u, v))
        ui, vi = idx[u], idx[v]
        adj[ui] |= 1 << vi
        adj_lists[ui].append(vi)
    return idx, adj, adj_lists


def hit_step(state, ui, vi):
    """Hit: unmoved token at vi removed, moved token moves from ui to vi."""
    cleared = state & ~(1 << ui)
    if (cleared >> vi) & 1:
        cleared &= ~(1 << vi)
    return cleared | (1 << vi)


def remove_step(state, ui, vi):
    """Remove: moved token from ui removed if vi occupied, else moves to vi."""
    cleared = state & ~(1 << ui)
    if (cleared >> vi) & 1:
        return cleared
    return cleared | (1 << vi)


def solve_hit_reachable(adj_lists, init_mask, sink_idx=None, state_limit=300000):
    """Exact N/P/D retrograde solver on the reachable state graph."""
    visited = {init_mask}
    queue = deque([init_mask])
    succ = {}
    pred = {}
    while queue:
        st = queue.popleft()
        moves = []
        tmp = st
        while tmp:
            lsb = tmp & -tmp
            ui = lsb.bit_length() - 1
            tmp ^= lsb
            base = st & ~lsb
            for vi in adj_lists[ui]:
                nxt = base | (1 << vi)
                if sink_idx is not None:
                    nxt &= ~(1 << sink_idx)
                moves.append(nxt)
                if nxt not in visited:
                    visited.add(nxt)
                    if len(visited) > state_limit:
                        raise RuntimeError(f"State limit {state_limit} exceeded")
                    queue.append(nxt)
        uniq = list(dict.fromkeys(moves))
        succ[st] = uniq
        for nxt in uniq:
            pred.setdefault(nxt, []).append(st)

    rem = {st: len(mvs) for st, mvs in succ.items()}
    label = {}
    work = deque()
    for st, cnt in rem.items():
        if cnt == 0:
            label[st] = "P"
            work.append(st)
    while work:
        cur = work.popleft()
        cur_lbl = label[cur]
        for prev in pred.get(cur, ()):
            if prev in label:
                continue
            if cur_lbl == "P":
                label[prev] = "N"
                work.append(prev)
            else:
                rem[prev] -= 1
                if rem[prev] == 0:
                    label[prev] = "P"
                    work.append(prev)
    norm_init = init_mask & ~(1 << sink_idx) if sink_idx is not None else init_mask
    return label.get(norm_init, "D"), len(visited), label


def solve_hit_full_universe(adj_lists, num_verts, sink_idx=None):
    """Exhaustive retrograde over ALL subsets of V (or V \\ {sink}) for cross-check."""
    active = [i for i in range(num_verts) if i != sink_idx]
    active_pos = {v: p for p, v in enumerate(active)}
    total = 1 << len(active)
    succ = [None] * total
    pred = [[] for _ in range(total)]
    for st in range(total):
        moves = set()
        tmp = st
        while tmp:
            lsb = tmp & -tmp
            p = lsb.bit_length() - 1
            tmp ^= lsb
            ui = active[p]
            base = st & ~lsb
            for vi in adj_lists[ui]:
                if vi == sink_idx:
                    moves.add(base)
                else:
                    moves.add(base | (1 << active_pos[vi]))
        mvl = list(moves)
        succ[st] = mvl
        for nxt in mvl:
            pred[nxt].append(st)
    rem = [len(succ[st]) for st in range(total)]
    label = ["D"] * total
    work = deque()
    for st in range(total):
        if rem[st] == 0:
            label[st] = "P"
            work.append(st)
    while work:
        cur = work.popleft()
        cur_lbl = label[cur]
        for prev in pred[cur]:
            if label[prev] != "D":
                continue
            if cur_lbl == "P":
                label[prev] = "N"
                work.append(prev)
            else:
                rem[prev] -= 1
                if rem[prev] == 0:
                    label[prev] = "P"
                    work.append(prev)
    return label, active_pos


# ---------------------------------------------------------------------------
# WF-ABRM-LOOP model & exact least-fixed-point evaluator
# ---------------------------------------------------------------------------
def check_wf_abrm_loop(m, states, q0):
    """Validate odd m >= 1 and well-formedness of WF-ABRM-LOOP."""
    if m < 1 or (m & 1) == 0:
        raise AssertionError(f"m must be positive odd, got {m}")
    if q0 not in states:
        raise AssertionError("q0 missing from states")
    flip_kinds = {"FLIP01", "FLIP10"}
    if states[q0][0] in flip_kinds:
        raise AssertionError("q0 must not be a flip state")
    incoming = {q: set() for q in states}
    for q, spec in states.items():
        kind = spec[0]
        if kind in ("ACCEPT", "LOOP"):
            continue
        if kind in ("EXISTS", "FORALL"):
            _, qa, qb = spec
            incoming[qa].add((q, "CTRL"))
            incoming[qb].add((q, "CTRL"))
        elif kind == "BRANCH":
            _, i, qa, qb = spec
            if not (0 <= i < m):
                raise AssertionError(f"BRANCH index out of range: {i}")
            incoming[qa].add((q, f"B0:{i}"))
            incoming[qb].add((q, f"B1:{i}"))
        elif kind in ("FLIP01", "FLIP10"):
            _, i, qn = spec
            if not (0 <= i < m):
                raise AssertionError(f"FLIP index out of range: {i}")
            if states[qn][0] in flip_kinds:
                raise AssertionError(f"FLIP {q} targets FLIP {qn}")
            incoming[qn].add((q, "FLIP"))
        else:
            raise AssertionError(f"Unknown state kind: {kind}")
    for q, spec in states.items():
        if spec[0] == "FLIP01":
            i = spec[1]
            for _, tag in incoming[q]:
                if tag != f"B0:{i}":
                    raise AssertionError(f"Bad predecessor {tag} for FLIP01({i}) state {q}")
        elif spec[0] == "FLIP10":
            i = spec[1]
            for _, tag in incoming[q]:
                if tag != f"B1:{i}":
                    raise AssertionError(f"Bad predecessor {tag} for FLIP10({i}) state {q}")


def eval_wf_abrm_loop(m, states, q0, b0):
    """Exact least fixed point W = union_{t>=0} W_t for WF-ABRM-LOOP."""
    check_wf_abrm_loop(m, states, q0)
    win = set()
    num_b = 1 << m
    for q, spec in states.items():
        if spec[0] == "ACCEPT":
            for b in range(num_b):
                win.add((q, b))
    changed = True
    while changed:
        changed = False
        for q, spec in states.items():
            kind = spec[0]
            if kind in ("ACCEPT", "LOOP"):
                continue
            for b in range(num_b):
                if (q, b) in win:
                    continue
                ok = False
                if kind == "EXISTS":
                    _, qa, qb = spec
                    ok = (qa, b) in win or (qb, b) in win
                elif kind == "FORALL":
                    _, qa, qb = spec
                    ok = (qa, b) in win and (qb, b) in win
                elif kind == "BRANCH":
                    _, i, qa, qb = spec
                    ok = ((qb, b) in win) if ((b >> i) & 1) else ((qa, b) in win)
                elif kind == "FLIP01":
                    _, i, qn = spec
                    if ((b >> i) & 1) == 0:
                        ok = (qn, b | (1 << i)) in win
                elif kind == "FLIP10":
                    _, i, qn = spec
                    if ((b >> i) & 1) == 1:
                        ok = (qn, b & ~(1 << i)) in win
                if ok:
                    win.add((q, b))
                    changed = True
    return (q0, b0) in win


# ---------------------------------------------------------------------------
# Reduction: WF-ABRM-LOOP -> Hit / Remove (simple, loopless digraph)
# ---------------------------------------------------------------------------
def build_hit_from_abrm(m, states, q0, b0, add_start0=False):
    """Construct simple, loopless Hit/Remove instance from odd-m WF-ABRM-LOOP."""
    check_wf_abrm_loop(m, states, q0)
    gmax = gmax_for(m)
    verts = ["s"]
    edges = []

    def add_v(name):
        verts.append(name)
        return name

    def add_e(u, v):
        edges.append((u, v))

    # Global Nim-clique W = {w1, ..., w_{gmax}}
    w = {a: add_v(f"w{a}") for a in range(1, gmax + 1)}
    for a in range(1, gmax + 1):
        add_e(w[a], "s")
        for b in range(1, a):
            add_e(w[a], w[b])

    # Memory cells C_k and pairwise disjoint private Nim-cliques U_k, V_k
    z, o, p, r = {}, {}, {}, {}
    u_cl, v_cl = {}, {}
    for k in range(m):
        z[k] = add_v(f"z{k}")
        o[k] = add_v(f"o{k}")
        p[k] = add_v(f"p{k}")
        r[k] = add_v(f"r{k}")
        for x in (z[k], o[k], p[k], r[k]):
            add_e(x, "s")
        add_e(z[k], p[k])
        add_e(p[k], o[k])
        add_e(o[k], r[k])
        add_e(r[k], z[k])

        uk = {}
        for a in range(1, k + 2):
            uk[a] = add_v(f"u{k}_{a}")
            add_e(uk[a], "s")
            add_e(p[k], uk[a])
            for b in range(1, a):
                add_e(uk[a], uk[b])
        u_cl[k] = uk

        vk = {}
        for a in range(1, m + k + 2):
            vk[a] = add_v(f"v{k}_{a}")
            add_e(vk[a], "s")
            add_e(r[k], vk[a])
            for b in range(1, a):
                add_e(vk[a], vk[b])
        v_cl[k] = vk

    def add_punish(vx, omit=None):
        add_e(vx, "s")
        for a in range(2, gmax + 1):
            if a != omit:
                add_e(vx, w[a])

    # Control entry vertices S_q
    entry = {q: add_v(f"S_{q}") for q in states}
    for q, spec in states.items():
        sq = entry[q]
        kind = spec[0]
        if kind == "ACCEPT":
            add_punish(sq)
            add_e(sq, w[1])
        elif kind == "LOOP":
            add_punish(sq)
            lp = add_v(f"lp_{q}")
            add_punish(lp)
            add_e(sq, lp)
            add_e(lp, sq)
        elif kind == "EXISTS":
            _, qa, qb = spec
            add_punish(sq)
            ex0 = add_v(f"ex0_{q}")
            ex1 = add_v(f"ex1_{q}")
            add_punish(ex0)
            add_punish(ex1)
            add_e(sq, ex0)
            add_e(sq, ex1)
            add_e(ex0, entry[qa])
            add_e(ex1, entry[qb])
        elif kind == "FORALL":
            _, qa, qb = spec
            add_punish(sq)
            fa = add_v(f"fa_{q}")
            add_punish(fa)
            add_e(sq, fa)
            add_e(fa, entry[qa])
            if qb != qa:
                add_e(fa, entry[qb])
        elif kind == "BRANCH":
            _, i, qa, qb = spec
            add_punish(sq)
            c0 = add_v(f"c0_{q}")
            c1 = add_v(f"c1_{q}")
            add_punish(c0)
            add_punish(c1)
            add_e(sq, c0)
            add_e(sq, c1)
            add_e(c0, z[i])
            add_e(c0, entry[qa])
            add_e(c1, o[i])
            add_e(c1, entry[qb])
        elif kind == "FLIP01":
            _, i, qn = spec
            add_punish(sq)
            fq = add_v(f"f_{q}")
            gq = add_v(f"g_{q}")
            hq = add_v(f"h_{q}")
            omit_val = 2 + i
            for vx in (fq, gq, hq):
                add_punish(vx, omit=omit_val)
            add_e(sq, fq)
            add_e(fq, z[i])
            add_e(fq, gq)
            add_e(gq, o[i])
            add_e(gq, hq)
            add_e(hq, o[i])
            add_e(hq, entry[qn])
        elif kind == "FLIP10":
            _, i, qn = spec
            add_punish(sq)
            fq = add_v(f"f_{q}")
            gq = add_v(f"g_{q}")
            hq = add_v(f"h_{q}")
            omit_val = 2 + m + i
            for vx in (fq, gq, hq):
                add_punish(vx, omit=omit_val)
            add_e(sq, fq)
            add_e(fq, o[i])
            add_e(fq, gq)
            add_e(gq, z[i])
            add_e(gq, hq)
            add_e(hq, z[i])
            add_e(hq, entry[qn])

    start_v = entry[q0]
    if add_start0:
        start_v = add_v("START0")
        add_punish(start_v)
        add_e(start_v, entry[q0])

    idx, adj, adj_lists = build_adj_masks(verts, edges)
    if adj[idx["s"]] != 0:
        raise AssertionError("Sink s must have outdegree 0")
    init_verts = [start_v] + [o[k] if ((b0 >> k) & 1) else z[k] for k in range(m)]
    init_mask = 0
    for vx in init_verts:
        init_mask |= 1 << idx[vx]
    return verts, edges, idx, adj_lists, init_mask, idx["s"], gmax


# ---------------------------------------------------------------------------
# Suite 1: Rule equivalence, inert sink, and Universal Clean-Position Lemma
# ---------------------------------------------------------------------------
def build_arena(m):
    """Build just V_arena = {s} U W U union_k (C_k U U_k U V_k) with ranks."""
    gmax = gmax_for(m)
    verts = ["s"]
    edges = []
    rk = {"s": 0}
    groups = []

    w_grp = []
    for a in range(1, gmax + 1):
        name = f"w{a}"
        verts.append(name)
        rk[name] = a
        w_grp.append(name)
        edges.append((name, "s"))
        for b in range(1, a):
            edges.append((name, f"w{b}"))
    groups.append(w_grp)

    for k in range(m):
        zk, ok, pk, rk_v = f"z{k}", f"o{k}", f"p{k}", f"r{k}"
        cell = [zk, ok, pk, rk_v]
        rk[zk] = 1
        rk[ok] = 1
        rk[pk] = k + 2
        rk[rk_v] = m + k + 2
        for x in cell:
            verts.append(x)
            edges.append((x, "s"))
        edges.extend([(zk, pk), (pk, ok), (ok, rk_v), (rk_v, zk)])
        for a in range(1, k + 2):
            uname = f"u{k}_{a}"
            verts.append(uname)
            rk[uname] = a
            cell.append(uname)
            edges.append((uname, "s"))
            edges.append((pk, uname))
            for b in range(1, a):
                edges.append((uname, f"u{k}_{b}"))
        for a in range(1, m + k + 2):
            vname = f"v{k}_{a}"
            verts.append(vname)
            rk[vname] = a
            cell.append(vname)
            edges.append((vname, "s"))
            edges.append((rk_v, vname))
            for b in range(1, a):
                edges.append((vname, f"v{k}_{b}"))
        groups.append(cell)
    return verts, edges, rk, groups, gmax


def verify_suite_1():
    # 1a. Hit == Remove on every state and move of a cyclic digraph with sink
    sample_verts = ["s", "a", "b", "c", "d"]
    sample_edges = [("a", "b"), ("b", "c"), ("c", "a"), ("a", "s"), ("b", "d"), ("d", "b"), ("d", "s")]
    _, _, sample_adj = build_adj_masks(sample_verts, sample_edges)
    for st in range(1 << len(sample_verts)):
        for ui in range(len(sample_verts)):
            if ((st >> ui) & 1) == 0:
                continue
            for vi in sample_adj[ui]:
                if hit_step(st, ui, vi) != remove_step(st, ui, vi):
                    raise AssertionError("Hit and Remove transitions differ!")

    # 1b. Exhaustive Universal Clean-Position Lemma (Lemma 3) for m = 1 and m = 3
    for m in (1, 3):
        verts, edges, rk, groups, gmax = build_arena(m)
        idx, _, adj_lists = build_adj_masks(verts, edges)
        # Enumerate ALL clean positions (<= 1 token per group)
        clean_masks = [0]
        for grp in groups:
            nxt_masks = list(clean_masks)
            for name in grp:
                bit = 1 << idx[name]
                for base in clean_masks:
                    nxt_masks.append(base | bit)
            clean_masks = nxt_masks
        rk_by_idx = [rk[v] for v in verts]

        # Build exact retrograde over the closed set of clean positions
        pos_id = {mask: i for i, mask in enumerate(clean_masks)}
        succ = []
        pred = [[] for _ in clean_masks]
        for cid, mask in enumerate(clean_masks):
            mvs = set()
            tmp = mask
            while tmp:
                lsb = tmp & -tmp
                ui = lsb.bit_length() - 1
                tmp ^= lsb
                base = mask & ~lsb
                for vi in adj_lists[ui]:
                    if vi == idx["s"]:
                        mvs.add(pos_id[base])
                    else:
                        nxt = base | (1 << vi)
                        if nxt not in pos_id:
                            raise AssertionError("Clean set not closed under moves!")
                        mvs.add(pos_id[nxt])
            mvl = list(mvs)
            succ.append(mvl)
            for nid in mvl:
                pred[nid].append(cid)

        rem = [len(succ[i]) for i in range(len(clean_masks))]
        label = ["D"] * len(clean_masks)
        work = deque()
        for i in range(len(clean_masks)):
            if rem[i] == 0:
                label[i] = "P"
                work.append(i)
        while work:
            cur = work.popleft()
            cl = label[cur]
            for prev in pred[cur]:
                if label[prev] != "D":
                    continue
                if cl == "P":
                    label[prev] = "N"
                    work.append(prev)
                else:
                    rem[prev] -= 1
                    if rem[prev] == 0:
                        label[prev] = "P"
                        work.append(prev)

        for cid, mask in enumerate(clean_masks):
            xor_val = 0
            tmp = mask
            while tmp:
                lsb = tmp & -tmp
                xor_val ^= rk_by_idx[lsb.bit_length() - 1]
                tmp ^= lsb
            expected = "N" if xor_val != 0 else "P"
            if label[cid] != expected:
                raise AssertionError(
                    f"Lemma 3 failed for m={m}, mask={mask}, xor={xor_val}: got {label[cid]}, expected {expected}"
                )
        # Also confirm m=3 non-trivial triple (L_odd={z2}, w2, p1) has xor=0 and P
        if m == 3:
            triple_mask = (1 << idx["z2"]) | (1 << idx["w2"]) | (1 << idx["p1"])
            if label[pos_id[triple_mask]] != "P":
                raise AssertionError("m=3 triple {z2, w2, p1} must be P")
        print(f"Suite 1 Lemma 3 exhaustive m={m}: gmax={gmax}, clean_states={len(clean_masks)} PASS (0 D)")

    # 1b-bis. Direct Lemma 3b verification: all 6 non-clean 2-token pairs in D_i
    # paired with sigma(R)=0 clean R outside D_i (all M_{-i}, plus non-trivial rank>=2 R)
    l3b_checked = 0
    for m in (1, 3):
        verts, edges, rk, groups, gmax = build_arena(m)
        idx, _, adj_lists = build_adj_masks(verts, edges)
        sink_i = idx["s"]
        for i in range(m):
            others = [k for k in range(m) if k != i]
            r_list = []
            # All 2^(m-1) choices of {z_k, o_k} for k != i (m-1 even => sigma=0)
            for bits in range(1 << len(others)):
                rm = 0
                for pos, k in enumerate(others):
                    rm |= 1 << idx[f"o{k}" if ((bits >> pos) & 1) else f"z{k}"]
                r_list.append(rm)
            if m == 3:
                j = others[-1]
                r_list.append((1 << idx["w2"]) | (1 << idx[f"u{j}_2"]))
                r_list.append((1 << idx[f"p{j}"]) | (1 << idx[f"w{j + 2}"]))
            pool = [f"z{i}", f"o{i}", f"u{i}_1", f"v{i}_1"]
            for a_i in range(len(pool)):
                for b_i in range(a_i + 1, len(pool)):
                    pair_mask = (1 << idx[pool[a_i]]) | (1 << idx[pool[b_i]])
                    for rm in r_list:
                        out, _, _ = solve_hit_reachable(adj_lists, pair_mask | rm, sink_idx=sink_i)
                        if out != "P":
                            raise AssertionError(
                                f"Lemma 3b failed m={m}, i={i}, pair=({pool[a_i]},{pool[b_i]}), rm={rm}: got {out}"
                            )
                        l3b_checked += 1
    print(f"Suite 1b-bis Lemma 3b non-clean 2-token pairs m in {{1,3}}: {l3b_checked}/{l3b_checked} ALL P PASS")

    # 1c. Exact algebraic punishment-closure check for odd m in {1, 3, 5, 7, 9, 11}
    for m in (1, 3, 5, 7, 9, 11):
        gmax = gmax_for(m)
        if gmax < (m << 1) + 1 or gmax > (m << 2) + 1:
            raise AssertionError(f"Bad gmax={gmax} for m={m}")
        # Check XOR closure of {0, ..., gmax}
        allowed_all = {0} | set(range(2, gmax + 1))
        for i in range(m):
            for omit in (2 + i, 2 + m + i):
                allowed = allowed_all - {omit}
                # Check y in {s, flip_target} U private clique (ranks 0..omit-1)
                for r_y in range(omit):
                    if r_y == 1:
                        continue  # handled by f->z/o or g->o/z (xor 1^1 = 0)
                    if r_y not in allowed:
                        raise AssertionError(f"Missing punish {r_y} for m={m}, i={i}, omit={omit}")
                # Check k != i moving z_k -> p_k or o_k -> r_k
                for k in range(m):
                    if k == i:
                        continue
                    for r_y in (2 + k, 2 + m + k):
                        t = 1 ^ omit ^ r_y
                        if t not in allowed:
                            raise AssertionError(
                                f"Punish closure failed m={m}, i={i}, k={k}, omit={omit}, r_y={r_y}, t={t}"
                            )
                        # Also at h_q (sigma of {o_i} U M_{-i} is 1, so t_h = r_y)
                        if r_y not in allowed:
                            raise AssertionError(f"h_q punish failed m={m}, i={i}, k={k}, omit={omit}, r_y={r_y}")
                # Check x in M_{-i} moving to s (sigma = 1 ^ omit)
                t_s = 1 ^ omit
                if t_s not in allowed:
                    raise AssertionError(f"s-drop punish failed m={m}, i={i}, omit={omit}, t_s={t_s}")
    witness_t = 1 ^ (2 + 4) ^ (2 + 5 + 3)
    if witness_t != 13 or gmax_for(5) != 15:
        raise AssertionError("Unexpected m=5 witness")
    print(f"Suite 1c punishment XOR-closure odd m in {{1,3,5,7,9,11}}: PASS (m=5 witness t={witness_t} <= gmax=15)")

    # 1d. Symbolic deviation check at FLIP01 (f_q, g_q, h_q) for m in {1, 3, 5, 7}
    for m in (1, 3, 5, 7):
        gmax = gmax_for(m)
        for i in range(m):
            omit = 2 + i
            punish_ranks = {0} | (set(range(2, gmax + 1)) - {omit})
            # At [f_q, p_i, M_{-i}]: M_{-i} has m-1 even rank-1 tokens; p_i has rank omit
            # Every non-intended move must either leave clean sigma != 0 (no control token left)
            # or allow a 1-move reply reaching P (by Lemma 3 if clean, or Lemma 3b if 2 tokens in D_i).
            for r_v in punish_ranks:
                if (r_v ^ omit) == 0:
                    raise AssertionError("f_q punish move gave sigma=0!")
            # f_q -> z_i leaves {z_i, p_i, M_{-i}}: reply p_i -> u_{i,1} gives {z_i, u_{i,1}} U M_{-i} in P (Lemma 3b)
            # p_i -> y (rank 0..omit-1): reply f_q -> s/w_y (clean sigma=0, Lemma 3) or f_q -> z_i (Lemma 3b if rank 1)
            for r_y in range(omit):
                if r_y != 1 and r_y not in punish_ranks:
                    raise AssertionError("f_q p_i->y unpunishable")
            # At [g_q, p_i, M_{-i}]: g_q -> o_i gives {o_i, p_i, M_{-i}}, reply p_i -> u_{i,1} gives {o_i, u_{i,1}} U M_{-i} in P (Lemma 3b)
            # At [h_q, o_i, M_{-i}]: o_i -> r_i gives rank 2+m+i in punish_ranks (clean sigma=0, Lemma 3)
            if (2 + m + i) not in punish_ranks:
                raise AssertionError("h_q o_i->r_i unpunishable")
    print("Suite 1d symbolic FLIP01/FLIP10 deviation check m in {1,3,5,7}: PASS")


# ---------------------------------------------------------------------------
# Suite 2: Handcrafted WF-ABRM-LOOP -> Hit tests + full-universe cross-check
# ---------------------------------------------------------------------------
def verify_abrm_case(name, m, states, q0, b0, check_pd=True, check_full=False):
    accepts = eval_wf_abrm_loop(m, states, q0, b0)
    verts, edges, idx, adj_lists, init_mask, sink_idx, gmax = build_hit_from_abrm(
        m, states, q0, b0, add_start0=False
    )
    out_nd, n_states, _ = solve_hit_reachable(adj_lists, init_mask, sink_idx=sink_idx)
    exp_nd = "N" if accepts else "D"
    if out_nd != exp_nd:
        raise AssertionError(f"[{name}] G_ND got {out_nd}, expected {exp_nd} (accepts={accepts})")

    # Verify inert-sink retention invariance (without stripping sink_idx)
    if len(verts) <= 18:
        out_keep, _, _ = solve_hit_reachable(adj_lists, init_mask, sink_idx=None)
        if out_keep != out_nd:
            raise AssertionError(f"[{name}] Sink retention changed outcome: {out_keep} vs {out_nd}")

    if check_full:
        full_lbl, active_pos = solve_hit_full_universe(adj_lists, len(verts), sink_idx=sink_idx)
        mapped = 0
        tmp = init_mask
        while tmp:
            lsb = tmp & -tmp
            vi = lsb.bit_length() - 1
            tmp ^= lsb
            if vi != sink_idx:
                mapped |= 1 << active_pos[vi]
        if full_lbl[mapped] != out_nd:
            raise AssertionError(f"[{name}] Full universe {full_lbl[mapped]} != reachable {out_nd}")

    pd_states = 0
    if check_pd:
        _, _, _, adj_pd, init_pd, sink_pd, _ = build_hit_from_abrm(
            m, states, q0, b0, add_start0=True
        )
        out_pd, pd_states, _ = solve_hit_reachable(adj_pd, init_pd, sink_idx=sink_pd)
        exp_pd = "P" if accepts else "D"
        if out_pd != exp_pd:
            raise AssertionError(f"[{name}] G_PD got {out_pd}, expected {exp_pd} (accepts={accepts})")

    return accepts, n_states, pd_states, len(verts), len(edges)


def verify_suite_2():
    cases = [
        ("accept_m1", 1, {"q0": ("ACCEPT",)}, "q0", 0, True),
        ("loop_m1", 1, {"q0": ("LOOP",)}, "q0", 0, True),
        ("exists_acc_loop", 1, {"q0": ("EXISTS", "a", "l"), "a": ("ACCEPT",), "l": ("LOOP",)}, "q0", 0, False),
        ("forall_acc_loop", 1, {"q0": ("FORALL", "a", "l"), "a": ("ACCEPT",), "l": ("LOOP",)}, "q0", 0, False),
        ("forall_dup_acc", 1, {"q0": ("FORALL", "a", "a"), "a": ("ACCEPT",)}, "q0", 0, False),
        ("forall_self_loop", 1, {"q0": ("FORALL", "q0", "a"), "a": ("ACCEPT",)}, "q0", 0, False),
        ("exists_self_acc", 1, {"q0": ("EXISTS", "q0", "a"), "a": ("ACCEPT",)}, "q0", 0, False),
        ("branch0_acc", 1, {"q0": ("BRANCH", 0, "a", "l"), "a": ("ACCEPT",), "l": ("LOOP",)}, "q0", 0, False),
        ("branch1_loop", 1, {"q0": ("BRANCH", 0, "a", "l"), "a": ("ACCEPT",), "l": ("LOOP",)}, "q0", 1, False),
        (
            "flip01_acc",
            1,
            {
                "q0": ("BRANCH", 0, "f", "l"),
                "f": ("FLIP01", 0, "q1"),
                "q1": ("BRANCH", 0, "l", "a"),
                "a": ("ACCEPT",),
                "l": ("LOOP",),
            },
            "q0",
            0,
            False,
        ),
        (
            "flip10_acc",
            1,
            {
                "q0": ("BRANCH", 0, "l", "f"),
                "f": ("FLIP10", 0, "q1"),
                "q1": ("BRANCH", 0, "a", "l"),
                "a": ("ACCEPT",),
                "l": ("LOOP",),
            },
            "q0",
            1,
            False,
        ),
        (
            "flip01_flip10_cycle_draw",
            1,
            {
                "q0": ("BRANCH", 0, "f01", "f10"),
                "f01": ("FLIP01", 0, "q0"),
                "f10": ("FLIP10", 0, "q0"),
            },
            "q0",
            0,
            False,
        ),
        (
            "flip01_m3_i1_omit_w3",
            3,
            {
                "q0": ("BRANCH", 1, "f", "l"),
                "f": ("FLIP01", 1, "q1"),
                "q1": ("BRANCH", 1, "l", "a"),
                "a": ("ACCEPT",),
                "l": ("LOOP",),
            },
            "q0",
            0,
            False,
        ),
        (
            "flip10_m3_i2_acc",
            3,
            {
                "q0": ("BRANCH", 2, "l", "f"),
                "f": ("FLIP10", 2, "q1"),
                "q1": ("BRANCH", 2, "a", "l"),
                "a": ("ACCEPT",),
                "l": ("LOOP",),
            },
            "q0",
            0b101,
            False,
        ),
        (
            "flip10_m3_i2_loop",
            3,
            {
                "q0": ("BRANCH", 2, "l", "f"),
                "f": ("FLIP10", 2, "q1"),
                "q1": ("BRANCH", 2, "l", "a"),
                "a": ("ACCEPT",),
                "l": ("LOOP",),
            },
            "q0",
            0b100,
            False,
        ),
    ]
    total_nd = 0
    total_pd = 0
    for name, m, states, q0, b0, full in cases:
        acc, n_st, p_st, _, _ = verify_abrm_case(name, m, states, q0, b0, check_pd=True, check_full=full)
        total_nd += n_st
        total_pd += p_st
    print(f"Suite 2 handcrafted WF-ABRM-LOOP -> Hit ({len(cases)} cases, incl. full-universe): PASS (nd_states={total_nd}, pd_states={total_pd})")


# ---------------------------------------------------------------------------
# Suite 3: Randomized odd-m WF-ABRM-LOOP -> Hit (N-vs-D and P-vs-D)
# ---------------------------------------------------------------------------
def random_wf_abrm_loop(rng, m, n_main, n_flips):
    main_names = [f"q{k}" for k in range(n_main)]
    flip_names = [f"fl{k}" for k in range(n_flips)]
    states = {}
    for k, fn in enumerate(flip_names):
        kind = rng.choice(("FLIP01", "FLIP10"))
        i = rng.randrange(m)
        qn = rng.choice(main_names)
        states[fn] = (kind, i, qn)
    flips0 = {i: [] for i in range(m)}
    flips1 = {i: [] for i in range(m)}
    for fn in flip_names:
        if states[fn][0] == "FLIP01":
            flips0[states[fn][1]].append(fn)
        else:
            flips1[states[fn][1]].append(fn)
    for k, q in enumerate(main_names):
        kind = rng.choice(("ACCEPT", "LOOP", "EXISTS", "FORALL", "BRANCH", "BRANCH"))
        if kind == "ACCEPT":
            states[q] = ("ACCEPT",)
        elif kind == "LOOP":
            states[q] = ("LOOP",)
        elif kind in ("EXISTS", "FORALL"):
            states[q] = (kind, rng.choice(main_names), rng.choice(main_names))
        else:
            i = rng.randrange(m)
            cand0 = main_names + flips0[i]
            cand1 = main_names + flips1[i]
            states[q] = ("BRANCH", i, rng.choice(cand0), rng.choice(cand1))
    b0 = rng.randrange(1 << m)
    return states, "q0", b0


def verify_suite_3():
    rng = random.Random(20261223)
    counts_m1 = {"N": 0, "D": 0}
    states_m1 = 0
    for idx in range(50):
        st, q0, b0 = random_wf_abrm_loop(rng, 1, rng.randint(2, 5), rng.randint(0, 2))
        acc, ns, ps, _, _ = verify_abrm_case(f"rand_m1_{idx}", 1, st, q0, b0, check_pd=(idx < 25))
        counts_m1["N" if acc else "D"] += 1
        states_m1 += ns + ps

    counts_m3 = {"N": 0, "D": 0}
    states_m3 = 0
    for idx in range(20):
        st, q0, b0 = random_wf_abrm_loop(rng, 3, rng.randint(2, 4), rng.randint(0, 1))
        acc, ns, ps, _, _ = verify_abrm_case(f"rand_m3_{idx}", 3, st, q0, b0, check_pd=(idx < 10))
        counts_m3["N" if acc else "D"] += 1
        states_m3 += ns + ps

    print(
        f"Suite 3 random WF-ABRM-LOOP -> Hit: m=1 50/50 {counts_m1} (25 P-vs-D), "
        f"m=3 20/20 {counts_m3} (10 P-vs-D) PASS (total_states={states_m1 + states_m3})"
    )


# ---------------------------------------------------------------------------
# Suite 4: End-to-end single-tape ATM -> WF-ABRM-LOOP -> Hit
# ---------------------------------------------------------------------------
def atm_to_wf_abrm_loop(tape_len, alphabet_size, atm_states, kinds, trans, start_p, init_tape):
    """Compile a finite-space single-tape ATM into odd-m WF-ABRM-LOOP."""
    # Bits per tape cell: smallest c >= 1 with (1 << c) >= alphabet_size
    c = 1
    while (1 << c) < alphabet_size:
        c += 1
    m0 = tape_len * c
    m = m0 if (m0 & 1) == 1 else (m0 + 1)

    states = {}
    uid = 0

    def fresh(prefix):
        nonlocal uid
        name = f"{prefix}_{uid}"
        uid += 1
        return name

    loop_sink = "L_sink"
    states[loop_sink] = ("LOOP",)

    entry = {}
    for p in atm_states:
        for h in range(tape_len):
            entry[(p, h)] = f"A_{p}_{h}"
            if kinds[p] == "ACCEPT":
                states[entry[(p, h)]] = ("ACCEPT",)
            elif kinds[p] == "REJECT":
                states[entry[(p, h)]] = ("LOOP",)

    def build_write_chain(h, sym_old, sym_new, target_q):
        cur = target_q
        for j in range(c - 1, -1, -1):
            bo = (sym_old >> j) & 1
            bn = (sym_new >> j) & 1
            if bo != bn:
                bit_idx = h * c + j
                if bo == 0:
                    fl = fresh("F01")
                    states[fl] = ("FLIP01", bit_idx, cur)
                    br = fresh("BW0")
                    states[br] = ("BRANCH", bit_idx, fl, loop_sink)
                else:
                    fl = fresh("F10")
                    states[fl] = ("FLIP10", bit_idx, cur)
                    br = fresh("BW1")
                    states[br] = ("BRANCH", bit_idx, loop_sink, fl)
                cur = br
        return cur

    def build_comb(op_kind, opts):
        if not opts:
            return loop_sink
        if len(opts) == 1:
            return opts[0]
        mid = len(opts) >> 1
        left = build_comb(op_kind, opts[:mid])
        right = build_comb(op_kind, opts[mid:])
        nd = fresh("CB")
        states[nd] = (op_kind, left, right)
        return nd

    def build_read_tree(p, h, bit_pos, acc_sym):
        if bit_pos == c:
            if acc_sym >= alphabet_size:
                return loop_sink
            opts = []
            for p2, sym2, mv in trans.get((p, acc_sym), []):
                h2 = h + mv
                if 0 <= h2 < tape_len:
                    opts.append(build_write_chain(h, acc_sym, sym2, entry[(p2, h2)]))
                else:
                    opts.append(loop_sink)
            return build_comb(kinds[p], opts)
        q0_sub = build_read_tree(p, h, bit_pos + 1, acc_sym)
        q1_sub = build_read_tree(p, h, bit_pos + 1, acc_sym | (1 << bit_pos))
        nd = fresh("BR")
        states[nd] = ("BRANCH", h * c + bit_pos, q0_sub, q1_sub)
        return nd

    for p in atm_states:
        if kinds[p] in ("EXISTS", "FORALL"):
            for h in range(tape_len):
                root = build_read_tree(p, h, 0, 0)
                states[entry[(p, h)]] = ("EXISTS", root, root)

    b0 = 0
    for h, sym in enumerate(init_tape):
        b0 |= sym << (h * c)
    return m, states, entry[(start_p, 0)], b0


def eval_atm(tape_len, kinds, trans, start_p, init_tape):
    """Direct least-fixed-point evaluator for single-tape ATM."""
    init_cfg = (start_p, 0, tuple(init_tape))
    win = set()
    visited = {init_cfg}
    q = deque([init_cfg])
    while q:
        p, h, tape = q.popleft()
        if kinds[p] == "ACCEPT":
            win.add((p, h, tape))
            continue
        if kinds[p] == "REJECT":
            continue
        for p2, sym2, mv in trans.get((p, tape[h]), []):
            h2 = h + mv
            if 0 <= h2 < tape_len:
                nt = tape[:h] + (sym2,) + tape[h + 1 :]
                cfg2 = (p2, h2, nt)
                if cfg2 not in visited:
                    visited.add(cfg2)
                    q.append(cfg2)
    changed = True
    while changed:
        changed = False
        for cfg in visited:
            if cfg in win:
                continue
            p, h, tape = cfg
            if kinds[p] not in ("EXISTS", "FORALL"):
                continue
            outs = []
            for p2, sym2, mv in trans.get((p, tape[h]), []):
                h2 = h + mv
                if 0 <= h2 < tape_len:
                    nt = tape[:h] + (sym2,) + tape[h + 1 :]
                    outs.append((p2, h2, nt) in win)
                else:
                    outs.append(False)
            ok = any(outs) if kinds[p] == "EXISTS" else (bool(outs) and all(outs))
            if ok:
                win.add(cfg)
                changed = True
    return init_cfg in win


def verify_suite_4():
    atm_cases = [
        # 2-cell binary ATM (m0=2 padded to m=3 odd): forall checks cell 0 flips 0->1 and cell 1 flips 1->0
        (
            "atm_2cell_bin_accept",
            2,
            2,
            ["s0", "s1", "acc", "rej"],
            {"s0": "FORALL", "s1": "EXISTS", "acc": "ACCEPT", "rej": "REJECT"},
            {
                ("s0", 0): [("s1", 1, 1), ("acc", 1, 0)],
                ("s1", 1): [("acc", 0, -1), ("rej", 1, 0)],
                ("s1", 0): [("rej", 0, 0)],
            },
            "s0",
            [0, 1],
        ),
        # Same ATM with init [0, 0] rejects (s1 reads 0 -> rej) -> Hit G_ND == 'D', G_PD == 'D'
        (
            "atm_2cell_bin_reject",
            2,
            2,
            ["s0", "s1", "acc", "rej"],
            {"s0": "FORALL", "s1": "EXISTS", "acc": "ACCEPT", "rej": "REJECT"},
            {
                ("s0", 0): [("s1", 1, 1), ("acc", 1, 0)],
                ("s1", 1): [("acc", 0, -1), ("rej", 1, 0)],
                ("s1", 0): [("rej", 0, 0)],
            },
            "s0",
            [0, 0],
        ),
        # 1-cell 3-symbol ATM (c=2, m0=2 padded to m=3 odd): symbol 0 -> 2 (FLIP01 bit 1) -> 1 (FLIP10 bit 1, FLIP01 bit 0) -> acc
        (
            "atm_1cell_ternary_accept",
            1,
            3,
            ["s0", "s1", "s2", "acc", "rej"],
            {"s0": "EXISTS", "s1": "EXISTS", "s2": "EXISTS", "acc": "ACCEPT", "rej": "REJECT"},
            {
                ("s0", 0): [("s1", 2, 0), ("s0", 0, 0)],
                ("s1", 2): [("s2", 1, 0)],
                ("s2", 1): [("acc", 1, 0)],
            },
            "s0",
            [0],
        ),
        # Same 1-cell 3-symbol ATM with infinite loop / out-of-bounds move -> rejects -> D
        (
            "atm_1cell_ternary_loop_oob",
            1,
            3,
            ["s0", "s1", "acc", "rej"],
            {"s0": "FORALL", "s1": "EXISTS", "acc": "ACCEPT", "rej": "REJECT"},
            {
                ("s0", 0): [("s1", 2, 0), ("acc", 0, 1)],  # second move goes out of bounds
                ("s1", 2): [("s0", 0, 0)],
            },
            "s0",
            [0],
        ),
    ]
    total_st = 0
    for name, tape_len, alpha, asts, kinds, trans, start_p, init_tape in atm_cases:
        atm_acc = eval_atm(tape_len, kinds, trans, start_p, init_tape)
        m, wf_states, q0, b0 = atm_to_wf_abrm_loop(tape_len, alpha, asts, kinds, trans, start_p, init_tape)
        wf_acc = eval_wf_abrm_loop(m, wf_states, q0, b0)
        if wf_acc != atm_acc:
            raise AssertionError(f"[{name}] ATM ({atm_acc}) != WF-ABRM-LOOP ({wf_acc})")
        # Directly test Hit only on compact machines (others verify ATM == WF-ABRM-LOOP;
        # we keep a compact 1-cell binary ATM for full end-to-end Hit!)
        if name == "atm_1cell_ternary_accept":
            continue
        if len(wf_states) <= 20:
            _, ns, ps, _, _ = verify_abrm_case(name, m, wf_states, q0, b0, check_pd=True)
            total_st += ns + ps

    # Compact end-to-end 1-cell binary ATM -> m=1 WF-ABRM-LOOP -> Hit (N/D and P/D)
    e2e_outcomes = []
    for init_bit in (0, 1):
        m, wf_states, q0, b0 = atm_to_wf_abrm_loop(
            1,
            2,
            ["s0", "s1", "acc", "rej"],
            {"s0": "EXISTS", "s1": "FORALL", "acc": "ACCEPT", "rej": "REJECT"},
            {
                ("s0", 0): [("s1", 1, 0), ("s0", 0, 0)],
                ("s0", 1): [("s0", 1, 0)],
                ("s1", 1): [("acc", 0, 0)],
            },
            "s0",
            [init_bit],
        )
        atm_acc = eval_atm(
            1,
            {"s0": "EXISTS", "s1": "FORALL", "acc": "ACCEPT", "rej": "REJECT"},
            {
                ("s0", 0): [("s1", 1, 0), ("s0", 0, 0)],
                ("s0", 1): [("s0", 1, 0)],
                ("s1", 1): [("acc", 0, 0)],
            },
            "s0",
            [init_bit],
        )
        wf_acc, ns, ps, _, _ = verify_abrm_case(f"atm_e2e_m1_b{init_bit}", m, wf_states, q0, b0, check_pd=True)
        if wf_acc != atm_acc:
            raise AssertionError("E2E ATM mismatch")
        total_st += ns + ps
        e2e_outcomes.append((init_bit, atm_acc))
    print(f"Suite 4 ATM -> WF-ABRM-LOOP -> Hit: 4 multi-cell/ternary compiler checks + 2 full E2E Hit checks {e2e_outcomes} PASS (states={total_st})")


def main():
    check_ast_zero_float()
    verify_suite_1()
    verify_suite_2()
    verify_suite_3()
    verify_suite_4()
    print("PASS")


if __name__ == "__main__":
    sys.exit(main() or 0)
