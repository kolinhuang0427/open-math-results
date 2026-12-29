#!/usr/bin/env python3
"""Exact integer verification for Slany (cs/9911004v1) Open Problem 4.

Zero floats, standard library only, internal AST self-audit.
Suites:
  1. Part I: B_{3,3} properties, full bipartite reduction on Slany's example
     and both trivial cases across GRamsey / GMisere-Ramsey / GRamsey+,
     explicit 2-coloring, K_{3,3}-rigidity, Claim I.1(2) forbidden-move matrix.
  2. Part I: Exhaustive minimax verification of Red and Green strategies for
     GRamsey, GMisere-Ramsey, and GRamsey+ (all legal multi-edge moves
     |S| >= 2), plus runtime checks of Green's Normal-Mode Invariants (1)-(4).
  3. Part II: Fixed A_{12} (140v, 192e, bipartite, Delta=4), reduction from
     max-deg-5 rank-12 G_POS-DNF, explicit 2-coloring proving G bipartite,
     Delta(G) <= 11, brute-force K_{3,3}/Q_3 enumeration (Claim II.1),
     Claim II.3 distance >= 6 > 4, explicit A_{12} embedding, negative control.
  4. Appendix A: Full binary-tree reduction from 6-uniform Maker-Breaker to
     max-deg-5 rank-12 Maker-Breaker (rank, max degree, isolated vertices,
     shifted pairing, and Breaker free_move / B_bonus / odd-|U| invariant test).
  5. AST self-audit (zero floats/complex, zero ast.Div, zero ast.Pow, stdlib only).
"""

import ast
import inspect
import sys
from collections import deque
from itertools import combinations


def add_edge(edges, u, v):
    assert u != v
    e = (u, v) if u < v else (v, u)
    assert e not in edges, f"duplicate edge {e}"
    edges.add(e)
    return e


def build_adj(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def is_connected(n, edges):
    if n == 0:
        return True
    adj = build_adj(n, edges)
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == n


def check_two_coloring(n, edges, col):
    assert len(col) == n
    for v in range(n):
        assert col[v] in (0, 1)
    for u, v in edges:
        assert col[u] != col[v], f"monochromatic edge {(u, v)} color {col[u]}"


def bfs_distances(n, adj, start, forbidden=()):
    forb = set(forbidden)
    if start in forb:
        return {}
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in forb and v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


# ---------------------------------------------------------------------------
# Part I: B_{3,3} bipartite reduction for GRamsey / GMisere-Ramsey / GRamsey+
# ---------------------------------------------------------------------------

def build_B33():
    # Two K_{3,3}s sharing vertex 0.
    edges = set()
    # Copy 1: L1={0,1,2}, R1={3,4,5}
    for u in (0, 1, 2):
        for v in (3, 4, 5):
            add_edge(edges, u, v)
    # Copy 2: L2={0,6,7}, R2={8,9,10}
    for u in (0, 6, 7):
        for v in (8, 9, 10):
            add_edge(edges, u, v)
    col = [0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 1]
    return 11, edges, col


def build_avoidance_instance(n_vars, clauses):
    """Build bipartite (G, B_{3,3}, Er, Eg) from positive CNF clauses."""
    # Deduplicate each clause
    cls = [tuple(sorted(set(c))) for c in clauses]
    col = []
    edges = set()
    Er = set()
    Eg = set()

    def new_v(c):
        v = len(col)
        col.append(c)
        return v

    def new_uncol_edge():
        a = new_v(0)
        b = new_v(1)
        return add_edge(edges, a, b)

    internals = set()
    blocks = []   # (color, hub, edge, frozenset(6 verts))
    anchors = []  # (color, hub, frozenset(6 verts))

    def add_block(color_tag, h, e):
        assert col[h] == 0
        a, b = e
        if col[a] != 0:
            a, b = b, a
        assert col[a] == 0 and col[b] == 1
        z0 = new_v(0)
        z1 = new_v(1)
        z2 = new_v(1)
        internals.update((z0, z1, z2))
        target = Er if color_tag == "r" else Eg
        for u in (h, a, z0):
            for v in (b, z1, z2):
                if (u, v) == (a, b):
                    continue
                ee = add_edge(edges, u, v)
                target.add(ee)
        blocks.append((color_tag, h, e, frozenset((h, a, b, z0, z1, z2))))

    def add_anchor(color_tag, h):
        assert col[h] == 0
        l1 = new_v(0)
        l2 = new_v(0)
        r1 = new_v(1)
        r2 = new_v(1)
        r3 = new_v(1)
        internals.update((l1, l2, r1, r2, r3))
        target = Er if color_tag == "r" else Eg
        for u in (h, l1, l2):
            for v in (r1, r2, r3):
                ee = add_edge(edges, u, v)
                target.add(ee)
        anchors.append((color_tag, h, frozenset((h, l1, l2, r1, r2, r3))))

    if not cls:
        a = new_v(0)
        b = new_v(1)
        add_edge(edges, a, b)
        return {"trivial": "I", "n": 2, "edges": edges, "Er": Er, "Eg": Eg, "col": col}
    if any(len(c) == 0 for c in cls):
        nB, eB, colB = build_B33()
        e_sorted = sorted(eB)
        e1 = e_sorted[0]
        er_b = set(e_sorted[1:])
        return {"trivial": "II", "n": nB, "edges": set(eB), "Er": er_b, "Eg": set(), "col": list(colB), "e1": e1}

    r0 = new_uncol_edge()
    r_edges = [new_uncol_edge() for _ in range(n_vars)]
    y_edges = [new_uncol_edge() for _ in range(n_vars)]
    g_edges = [new_uncol_edge() for _ in range(n_vars)]
    d_edges = [new_uncol_edge() for _ in range(len(cls))]

    u02 = new_v(0)
    add_anchor("g", u02)
    add_block("g", u02, r0)

    for j in range(len(cls)):
        uj2 = new_v(0)
        add_anchor("r", uj2)
        add_block("r", uj2, d_edges[j])

    for j in range(len(cls)):
        for p in range(j):
            wjp = new_v(0)
            add_block("g", wjp, d_edges[p])
            add_block("g", wjp, d_edges[j])

    for j, c in enumerate(cls):
        for i in c:
            fji = new_v(0)
            add_block("g", fji, d_edges[j])
            add_block("g", fji, g_edges[i])

    for i in range(n_vars):
        vi2 = new_v(0)
        add_anchor("g", vi2)
        add_block("g", vi2, r_edges[i])
        vi3 = new_v(0)
        add_block("r", vi3, r_edges[i])
        add_block("r", vi3, y_edges[i])
        vi4 = new_v(0)
        add_block("g", vi4, y_edges[i])
        add_block("g", vi4, g_edges[i])
        vi5 = new_v(0)
        add_anchor("r", vi5)
        add_block("r", vi5, g_edges[i])

    return {
        "trivial": None,
        "n": len(col),
        "edges": edges,
        "Er": Er,
        "Eg": Eg,
        "col": col,
        "internals": internals,
        "blocks": blocks,
        "anchors": anchors,
        "r0": r0,
        "r_edges": r_edges,
        "y_edges": y_edges,
        "g_edges": g_edges,
        "d_edges": d_edges,
        "clauses": cls,
        "n_vars": n_vars,
    }


def has_B33_exact(inst, color_tag, S_set):
    """Exact B_{3,3} predicate from Claim I.1(2) (verified vs graph structure)."""
    k33s = [vs for ct, _, vs in inst["anchors"] if ct == color_tag]
    k33s += [vs for ct, _, e, vs in inst["blocks"] if ct == color_tag and e in S_set]
    for a, b in combinations(k33s, 2):
        if len(a & b) == 1:
            return True
    return False


def forbidden_spec(inst, color_tag, S_set):
    r0 = inst["r0"]
    r_e = inst["r_edges"]
    y_e = inst["y_edges"]
    g_e = inst["g_edges"]
    d_e = inst["d_edges"]
    if color_tag == "r":
        if any(d in S_set for d in d_e) or any(g in S_set for g in g_e):
            return True
        return any(r_e[i] in S_set and y_e[i] in S_set for i in range(inst["n_vars"]))
    else:
        if r0 in S_set or any(r in S_set for r in r_e):
            return True
        if any(y_e[i] in S_set and g_e[i] in S_set for i in range(inst["n_vars"])):
            return True
        for j in range(len(d_e)):
            for p in range(j):
                if d_e[p] in S_set and d_e[j] in S_set:
                    return True
        for j, c in enumerate(inst["clauses"]):
            if d_e[j] in S_set and any(g_e[i] in S_set for i in c):
                return True
        return False


def suite1_part1_structure():
    nB, eB, colB = build_B33()
    assert nB == 11 and len(eB) == 18
    assert is_connected(nB, eB)
    check_two_coloring(nB, eB, colB)
    adjB = build_adj(nB, eB)
    degsB = sorted(len(adjB[v]) for v in range(nB))
    assert degsB == [3] * 10 + [6]

    # Slany's example formula: F = (x1 | x4) & (x2 | x3) & (x2 | x4)
    inst = build_avoidance_instance(4, [(0, 3), (1, 2), (1, 3)])
    n, edges, Er, Eg, col = inst["n"], inst["edges"], inst["Er"], inst["Eg"], inst["col"]
    assert Er.isdisjoint(Eg)
    assert (Er | Eg).issubset(edges)
    check_two_coloring(n, edges, col)

    uncol = edges - (Er | Eg)
    expected_u = {inst["r0"]} | set(inst["r_edges"]) | set(inst["y_edges"]) | set(inst["g_edges"]) | set(inst["d_edges"])
    assert uncol == expected_u
    assert len(uncol) == 3 * 4 + 3 + 1

    # Rigidity checks (Claim I.1(1))
    adj = build_adj(n, edges)
    for v in inst["internals"]:
        assert len(adj[v]) == 3
    # 3-core of G - internals must be empty!
    rem = set(range(n)) - inst["internals"]
    changed = True
    while changed:
        changed = False
        to_del = [v for v in rem if len(adj[v] & rem) <= 2]
        if to_del:
            rem.difference_update(to_del)
            changed = True
    assert rem == set(), f"non-empty 3-core after removing internals: {rem}"

    # Verify Claim I.1(2) exact intersection sizes for all pairs of blocks/anchors
    all_ba = [(ct, h, None, vs) for ct, h, vs in inst["anchors"]]
    all_ba += [(ct, h, e, vs) for ct, h, e, vs in inst["blocks"]]
    for (_, h1, e1, vs1), (_, h2, e2, vs2) in combinations(all_ba, 2):
        inter = len(vs1 & vs2)
        if h1 == h2:
            assert inter == 1
        elif e1 is not None and e1 == e2:
            assert inter == 2
        else:
            assert inter == 0

    # Zero initial B_{3,3}
    assert not has_B33_exact(inst, "r", set())
    assert not has_B33_exact(inst, "g", set())

    # Exact match between has_B33_exact and forbidden_spec on all 1- and 2-edge sets
    ulist = sorted(uncol)
    for ct in ("r", "g"):
        for e in ulist:
            assert has_B33_exact(inst, ct, {e}) == forbidden_spec(inst, ct, {e})
        for e1, e2 in combinations(ulist, 2):
            assert has_B33_exact(inst, ct, {e1, e2}) == forbidden_spec(inst, ct, {e1, e2})

    # Trivial cases across GRamsey, GRamsey+, and GMisere-Ramsey
    # 1. m = 0 (Player I wins): K_2 for GRamsey/GRamsey+, (B_{3,3} - e_1) U K_2 for GMisere-Ramsey
    t1 = build_avoidance_instance(2, [])
    check_two_coloring(t1["n"], t1["edges"], t1["col"])
    assert len(t1["edges"]) == 1 and len(t1["Er"]) == 0 and len(t1["Eg"]) == 0
    # GMisere-Ramsey m = 0 graph: (B_{3,3} - e_1) U K_2 with Eg = E(B_{3,3} - e_1)
    t1m_edges = set(eB)
    e1_m = sorted(eB)[0]
    t1m_Eg = t1m_edges - {e1_m}
    add_edge(t1m_edges, nB, nB + 1)
    t1m_col = list(colB) + [0, 1]
    check_two_coloring(nB + 2, t1m_edges, t1m_col)
    assert len(t1m_Eg) == 17  # initially B_{3,3}-free (< 18 edges)
    assert t1m_Eg | {e1_m} == eB  # Green forced onto e1_m completes green B_{3,3}

    # 2. Empty clause (Player II wins): B_{3,3} with 17 red edges, Eg = empty (all 3 games!)
    t2 = build_avoidance_instance(2, [(0,), ()])
    check_two_coloring(t2["n"], t2["edges"], t2["col"])
    assert t2["n"] == 11 and len(t2["edges"]) == 18
    assert len(t2["Er"]) == 17 and len(t2["Eg"]) == 0
    t2_uncol = t2["edges"] - t2["Er"] - t2["Eg"]
    assert t2_uncol == {t2["e1"]}
    # Unique nonempty subset choice {e1} for Red creates red B_{3,3} => 0 legal moves in GRamsey / GRamsey+,
    # and forced immediate Red loss in GMisere-Ramsey!
    assert t2["Er"] | {t2["e1"]} == eB

    print(f"Suite 1 PASS: B_33 (11v, 18e, bip, Delta=6) & Slany example ({n}v, {len(edges)}e, bip, K_33-rigid, exact conflicts, trivial cases)")


# ---------------------------------------------------------------------------
# Suite 2: Exhaustive strategy verification on GRamsey / GMisere / GRamsey+
# ---------------------------------------------------------------------------

def solve_gpos(n_vars, clauses):
    """Exact minimax solver for G_POS(F) (Player I starts)."""
    cls = [frozenset(c) for c in clauses]
    all_v = (1 << n_vars) - 1
    memo = {}

    def win_I(R, G, turn_I):
        if all(any((R >> x) & 1 for x in c) for c in cls):
            return True
        if any(all((G >> x) & 1 for x in c) for c in cls):
            return False
        key = (R, G, turn_I)
        if key in memo:
            return memo[key]
        rem = all_v & ~(R | G)
        if rem == 0:
            res = all(any((R >> x) & 1 for x in c) for c in cls)
        elif turn_I:
            res = any(win_I(R | (1 << i), G, False) for i in range(n_vars) if (rem >> i) & 1)
        else:
            res = all(win_I(R, G | (1 << i), True) for i in range(n_vars) if (rem >> i) & 1)
        memo[key] = res
        return res

    def pick_I(R, G):
        rem = all_v & ~(R | G)
        for i in range(n_vars):
            if (rem >> i) & 1 and win_I(R | (1 << i), G, False):
                return i
        raise AssertionError("no winning move for Player I")

    def pick_II(R, G):
        rem = all_v & ~(R | G)
        for i in range(n_vars):
            if (rem >> i) & 1 and not win_I(R, G | (1 << i), True):
                return i
        raise AssertionError("no winning move for Player II")

    return win_I(0, 0, True), win_I, pick_I, pick_II


def all_legal_subsets(avail, color_tag, cur_set, inst, allow_multi):
    """Yield nonempty legal subsets S of avail for color_tag."""
    alist = sorted(avail)
    if not allow_multi:
        for e in alist:
            if not forbidden_spec(inst, color_tag, cur_set | {e}):
                yield (e,)
        return
    # Enumerate subsets by DFS, pruning immediately when forbidden (monotone!)
    out = []

    def dfs(idx, chosen):
        if chosen:
            out.append(tuple(chosen))
        for k in range(idx, len(alist)):
            e = alist[k]
            nxt = cur_set | set(chosen) | {e}
            if not forbidden_spec(inst, color_tag, nxt):
                chosen.append(e)
                dfs(k + 1, chosen)
                chosen.pop()

    dfs(0, [])
    for t in out:
        yield t


def verify_red_avoid_strategy(n_vars, clauses, allow_multi):
    inst = build_avoidance_instance(n_vars, clauses)
    w, win_I, pick_I, _ = solve_gpos(n_vars, clauses)
    assert w is True
    cls = [frozenset(c) for c in clauses]
    uncol_all = frozenset(inst["edges"] - (inst["Er"] | inst["Eg"]))
    r0 = inst["r0"]
    r_e = inst["r_edges"]
    y_e = inst["y_edges"]
    g_e = inst["g_edges"]
    d_e = inst["d_edges"]
    r_idx = {e: i for i, e in enumerate(r_e)}
    y_idx = {e: i for i, e in enumerate(y_e)}
    g_idx = {e: i for i, e in enumerate(g_e)}
    d_set = set(d_e)
    all_v = (1 << n_vars) - 1

    def hits_all_c(Rmask):
        return all(any((Rmask >> x) & 1 for x in c) for c in cls)

    def safe_red_filler(red_s, green_s, g_mask=None):
        avail = uncol_all - red_s - green_s
        if g_mask is not None:
            for i in range(n_vars):
                if ((g_mask >> i) & 1) and r_e[i] in avail and y_e[i] not in red_s:
                    return r_e[i]
            if r0 in avail:
                return r0
            raise AssertionError("No safe r_k (k in G_sim) or r_0 available in Normal Mode!")
        for i in range(n_vars):
            if r_e[i] in avail and y_e[i] not in red_s:
                return r_e[i]
        if r0 in avail:
            return r0
        raise AssertionError("Red ran out of safe moves!")

    visited = set()
    states = [0]

    def dfs_green(red_s, green_s, R_sim, G_sim, mode_win):
        key = (red_s, green_s, R_sim, G_sim, mode_win)
        if key in visited:
            return
        visited.add(key)
        states[0] += 1
        avail = uncol_all - red_s - green_s
        moves_g = list(all_legal_subsets(avail, "g", green_s, inst, allow_multi))
        if not moves_g:
            return  # Green loses!
        for sg in moves_g:
            sg_set = frozenset(sg)
            green2 = green_s | sg_set
            assert not forbidden_spec(inst, "g", green2)
            avail2 = avail - sg_set
            if mode_win or len(sg) >= 2:
                mv = safe_red_filler(red_s, green2)
                red2 = red_s | {mv}
                assert not forbidden_spec(inst, "r", red2)
                dfs_green(red2, green2, R_sim, G_sim, True)
                continue
            if len(sg) == 1 and sg[0] in d_set:
                j = d_e.index(sg[0])
                cj = cls[j]
                if any((R_sim >> i) & 1 for i in cj):
                    mv = safe_red_filler(red_s, green2)
                else:
                    cands = [i for i in sorted(cj) if not ((R_sim >> i) & 1) and not ((G_sim >> i) & 1)]
                    assert cands, f"clause {j} covered by G_sim!"
                    mv = y_e[cands[0]]
                    assert mv in avail2
                red2 = red_s | {mv}
                assert not forbidden_spec(inst, "r", red2)
                dfs_green(red2, green2, R_sim, G_sim, True)
                continue
            # Normal mode: |sg| == 1 and sg[0] is y_i or g_i
            gmv = sg[0]
            if gmv in y_idx:
                i = y_idx[gmv]
                assert not ((R_sim >> i) & 1) and not ((G_sim >> i) & 1)
                G2 = G_sim | (1 << i)
                if hits_all_c(R_sim) or (R_sim | G2) == all_v:
                    assert hits_all_c(R_sim)
                    mv = safe_red_filler(red_s, green2, g_mask=G2)
                    red2 = red_s | {mv}
                    assert not forbidden_spec(inst, "r", red2)
                    dfs_green(red2, green2, R_sim, G2, False)
                else:
                    ip = pick_I(R_sim, G2)
                    mv = y_e[ip]
                    assert mv in avail2
                    red2 = red_s | {mv}
                    assert not forbidden_spec(inst, "r", red2)
                    dfs_green(red2, green2, R_sim | (1 << ip), G2, False)
            elif gmv in g_idx:
                i = g_idx[gmv]
                if not ((R_sim >> i) & 1) and not ((G_sim >> i) & 1):
                    mv = r_e[i]
                    assert mv in avail2
                    red2 = red_s | {mv}
                    assert not forbidden_spec(inst, "r", red2)
                    dfs_green(red2, green2, R_sim | (1 << i), G_sim, False)
                else:
                    assert (R_sim >> i) & 1
                    rem_v = all_v & ~(R_sim | G_sim)
                    if rem_v:
                        w_i = next(k for k in range(n_vars) if (rem_v >> k) & 1)
                        mv = y_e[w_i]
                        assert mv in avail2
                        red2 = red_s | {mv}
                        assert not forbidden_spec(inst, "r", red2)
                        dfs_green(red2, green2, R_sim | (1 << w_i), G_sim, False)
                    else:
                        assert hits_all_c(R_sim)
                        mv = safe_red_filler(red_s, green2, g_mask=G_sim)
                        red2 = red_s | {mv}
                        assert not forbidden_spec(inst, "r", red2)
                        dfs_green(red2, green2, R_sim, G_sim, False)
            else:
                raise AssertionError(f"unexpected green move {gmv}")

    i0 = pick_I(0, 0)
    dfs_green(frozenset((y_e[i0],)), frozenset(), 1 << i0, 0, False)
    return states[0]


def verify_green_avoid_strategy(n_vars, clauses, allow_multi):
    inst = build_avoidance_instance(n_vars, clauses)
    w, win_I, _, pick_II = solve_gpos(n_vars, clauses)
    assert w is False
    cls = [frozenset(c) for c in clauses]
    uncol_all = frozenset(inst["edges"] - (inst["Er"] | inst["Eg"]))
    r0 = inst["r0"]
    r_e = inst["r_edges"]
    y_e = inst["y_edges"]
    g_e = inst["g_edges"]
    d_e = inst["d_edges"]
    r_idx = {e: i for i, e in enumerate(r_e)}
    y_idx = {e: i for i, e in enumerate(y_e)}
    d_set = set(d_e)
    all_v = (1 << n_vars) - 1

    def winning_clause(Gmask):
        for j, c in enumerate(cls):
            if all((Gmask >> x) & 1 for x in c):
                return j
        return None

    def safe_green_filler(red_s, green_s, G_sim):
        avail = uncol_all - red_s - green_s
        if not (green_s & d_set):
            j = winning_clause(G_sim)
            if j is not None and d_e[j] in avail:
                return d_e[j]
            # Mode WIN with no d_j played yet: any untouched triple works!
            for i in range(n_vars):
                if y_e[i] in avail and g_e[i] not in green_s:
                    return y_e[i]
                if g_e[i] in avail and y_e[i] not in green_s:
                    return g_e[i]
        else:
            # d_j already played for some C_j <= G_sim
            for i in range(n_vars):
                if not ((G_sim >> i) & 1):
                    if y_e[i] in avail and g_e[i] not in green_s:
                        return y_e[i]
                    if g_e[i] in avail and y_e[i] not in green_s:
                        return g_e[i]
        raise AssertionError("Green ran out of safe moves!")

    visited = set()
    states = [0]

    def dfs_red(red_s, green_s, R_sim, G_sim, mode_win):
        key = (red_s, green_s, R_sim, G_sim, mode_win)
        if key in visited:
            return
        visited.add(key)
        states[0] += 1
        # Verify Green's Normal-Mode Invariants (1)-(4) at every reachable Normal-Mode state!
        if not mode_win:
            assert (R_sim & G_sim) == 0
            assert (winning_clause(G_sim) is not None) or (not win_I(R_sim, G_sim, True))
            for i in range(n_vars):
                if (G_sim >> i) & 1:
                    assert y_e[i] in green_s and g_e[i] not in green_s and g_e[i] not in red_s
                if y_e[i] in red_s:
                    assert (R_sim >> i) & 1
                if r_e[i] in red_s:
                    assert ((R_sim | G_sim) >> i) & 1
            for ge in green_s:
                if ge in d_set:
                    j_d = d_e.index(ge)
                    assert all((G_sim >> x) & 1 for x in cls[j_d])
                elif ge in y_idx:
                    ii = y_idx[ge]
                    assert ((G_sim >> ii) & 1) or (winning_clause(G_sim) is not None)
                else:
                    assert winning_clause(G_sim) is not None
        avail = uncol_all - red_s - green_s
        moves_r = list(all_legal_subsets(avail, "r", red_s, inst, allow_multi))
        if not moves_r:
            return  # Red loses!
        for sr in moves_r:
            sr_set = frozenset(sr)
            red2 = red_s | sr_set
            assert not forbidden_spec(inst, "r", red2)
            avail2 = avail - sr_set
            if mode_win or len(sr) >= 2:
                mv = safe_green_filler(red2, green_s, G_sim)
                green2 = green_s | {mv}
                assert not forbidden_spec(inst, "g", green2)
                dfs_red(red2, green2, R_sim, G_sim, True)
                continue
            rmv = sr[0]
            R2 = R_sim
            if rmv in y_idx and not ((R_sim >> y_idx[rmv]) & 1) and not ((G_sim >> y_idx[rmv]) & 1):
                R2 = R_sim | (1 << y_idx[rmv])
            elif rmv in r_idx and not ((R_sim >> r_idx[rmv]) & 1) and not ((G_sim >> r_idx[rmv]) & 1):
                R2 = R_sim | (1 << r_idx[rmv])
            else:
                # Case 3: r0, r_k (k in G_sim), or r_i/y_i (i in R_sim)
                if winning_clause(G_sim) is None and (R_sim | G_sim) != all_v:
                    rem_v = all_v & ~(R_sim | G_sim)
                    v_i = next(k for k in range(n_vars) if (rem_v >> k) & 1)
                    R2 = R_sim | (1 << v_i)
            if winning_clause(G_sim) is not None or (R2 | G_sim) == all_v:
                assert winning_clause(G_sim) is not None
                mv = safe_green_filler(red2, green_s, G_sim)
                green2 = green_s | {mv}
                assert not forbidden_spec(inst, "g", green2)
                dfs_red(red2, green2, R2, G_sim, False)
            else:
                w_i = pick_II(R2, G_sim)
                mv = y_e[w_i]
                assert mv in avail2
                green2 = green_s | {mv}
                assert not forbidden_spec(inst, "g", green2)
                dfs_red(red2, green2, R2, G_sim | (1 << w_i), False)

    dfs_red(frozenset(), frozenset(), 0, 0, False)
    return states[0]


def suite2_exhaustive_avoidance():
    c_r1 = verify_red_avoid_strategy(2, [(0, 1)], allow_multi=False)
    c_r1p = verify_red_avoid_strategy(2, [(0, 1)], allow_multi=True)
    c_g1 = verify_green_avoid_strategy(2, [(0,), (1,)], allow_multi=False)
    c_g1p = verify_green_avoid_strategy(2, [(0,), (1,)], allow_multi=True)
    # n=3 formula where Player I wins by taking x_1 (Wait: verify solve_gpos!)
    c_r3 = verify_red_avoid_strategy(3, [(0, 1), (1, 2)], allow_multi=False)
    c_r3p = verify_red_avoid_strategy(3, [(0, 1), (1, 2)], allow_multi=True)
    # n=4 classic early-d_j test: F = (x0 | x1) & (x2 | x3) (Player I wins!)
    c_r4 = verify_red_avoid_strategy(4, [(0, 1), (2, 3)], allow_multi=False)
    # n=3 formula where Player II wins: F = (x0) & (x1) & (x2) -> I picks x0, II picks x1 (hits C_2!), II wins!
    c_g3 = verify_green_avoid_strategy(3, [(0,), (1,), (2,)], allow_multi=False)
    # n=4 formula where Player II wins (audit-1 B4 regression: F = x0 & (x1|x2) & (x1|x3) & (x2|x3))
    c_g4 = verify_green_avoid_strategy(4, [(0,), (1, 2), (1, 3), (2, 3)], allow_multi=False)
    print(f"Suite 2 PASS: exhaustive GRamsey/GMisere/GRamsey+ (r2={c_r1}/{c_r1p}, g2={c_g1}/{c_g1p}, r3={c_r3}/{c_r3p}, r4={c_r4}, g3={c_g3}, g4={c_g4}, invariants=OK)")


# ---------------------------------------------------------------------------
# Part II: Fixed A_{12} + bipartite Delta(G)<=11 achievement reduction
# ---------------------------------------------------------------------------

def add_q3(edges, start):
    s = list(range(start, start + 8))
    for i in range(8):
        for bit in (1, 2, 4):
            j = i ^ bit
            if i < j:
                add_edge(edges, s[i], s[j])
    return s[0], s, start + 8


def add_k33(edges, q, start):
    l_part = [q, start, start + 1]
    r_part = [start + 2, start + 3, start + 4]
    for u in l_part:
        for v in r_part:
            add_edge(edges, u, v)
    return set(l_part + r_part), start + 5


def build_A12():
    edges = set()
    col = {}
    s0, q3s, nxt = add_q3(edges, 0)
    for i, v in enumerate(q3s):
        col[v] = bin(i).count("1") & 1
    spine_s = [s0]
    spine_t = []
    for _ in range(12):
        t = nxt
        s = nxt + 1
        nxt += 2
        add_edge(edges, spine_s[-1], t)
        add_edge(edges, t, s)
        col[t] = 1
        col[s] = 0
        spine_t.append(t)
        spine_s.append(s)
    legs = []
    k33_sets = []
    for k in range(1, 13):
        a1, a2, a3, qk = nxt, nxt + 1, nxt + 2, nxt + 3
        nxt += 4
        add_edge(edges, spine_s[k], a1)
        add_edge(edges, a1, a2)
        add_edge(edges, a2, a3)
        add_edge(edges, a3, qk)
        col[a1], col[a2], col[a3], col[qk] = 1, 0, 1, 0
        bset, nxt = add_k33(edges, qk, nxt)
        for v in bset:
            if v != qk:
                col[v] = 1 if v in (qk + 1, qk + 2) else 0
        # Compute exact 2-coloring of K_{3,3}
        col[qk + 1] = 0
        col[qk + 2] = 0
        col[qk + 3] = 1
        col[qk + 4] = 1
        col[qk + 5] = 1
        legs.append((a1, a2, a3, qk))
        k33_sets.append(bset)
    col_list = [col[v] for v in range(nxt)]
    return nxt, edges, col_list, q3s, spine_t, spine_s, legs, k33_sets


def build_bounded_achieve_instance(n_vars, disjuncts):
    ds = [tuple(sorted(set(d))) for d in disjuncts]
    assert all(1 <= len(d) <= 12 for d in ds)
    occ = [0] * n_vars
    for d in ds:
        for x in d:
            occ[x] += 1
    assert max(occ) <= 5

    edges = set()
    Er = set()
    col = {}
    nxt = 0

    p_v, q_v, var_edges, var_k33 = [], [], [], []
    for _ in range(n_vars):
        p, q = nxt, nxt + 1
        nxt += 2
        col[p] = 1
        col[q] = 0
        var_edges.append(add_edge(edges, p, q))
        bset, nxt = add_k33(edges, q, nxt)
        col[q + 1] = 0
        col[q + 2] = 0
        col[q + 3] = 1
        col[q + 4] = 1
        col[q + 5] = 1
        for u in (q, q + 1, q + 2):
            for v in (q + 3, q + 4, q + 5):
                e = (u, v) if u < v else (v, u)
                Er.add(e)
        p_v.append(p)
        q_v.append(q)
        var_k33.append(bset)

    q3_list, spines_s, spines_t, gadgets, pad_legs, pad_k33 = [], [], [], {}, [], []
    for j, d in enumerate(ds):
        s0, q3s, nxt = add_q3(edges, nxt)
        for idx, v in enumerate(q3s):
            col[v] = bin(idx).count("1") & 1
        for u in q3s:
            for v in q3s:
                if u < v and ((u, v) in edges):
                    Er.add((u, v))
        q3_list.append(q3s)
        ss = [s0]
        st = []
        for _ in range(12):
            t, s = nxt, nxt + 1
            nxt += 2
            col[t] = 1
            col[s] = 0
            Er.add(add_edge(edges, ss[-1], t))
            Er.add(add_edge(edges, t, s))
            st.append(t)
            ss.append(s)
        spines_s.append(ss)
        spines_t.append(st)
        rj = len(d)
        for k in range(1, 13):
            if k <= rj:
                vi = d[k - 1]
                x1, x2, y1, y2 = nxt, nxt + 1, nxt + 2, nxt + 3
                nxt += 4
                col[x1] = col[x2] = 1
                col[y1] = col[y2] = 0
                for xx in (x1, x2):
                    for yy in (y1, y2):
                        Er.add(add_edge(edges, xx, yy))
                add_edge(edges, ss[k], x1)
                add_edge(edges, ss[k], x2)
                add_edge(edges, p_v[vi], y1)
                add_edge(edges, p_v[vi], y2)
                gadgets[(j, k)] = (vi, (x1, x2, y1, y2))
            else:
                w1, w2, w3, qp = nxt, nxt + 1, nxt + 2, nxt + 3
                nxt += 4
                col[w1], col[w2], col[w3], col[qp] = 1, 0, 1, 0
                Er.add(add_edge(edges, ss[k], w1))
                Er.add(add_edge(edges, w1, w2))
                Er.add(add_edge(edges, w2, w3))
                Er.add(add_edge(edges, w3, qp))
                bset, nxt = add_k33(edges, qp, nxt)
                col[qp + 1] = 0
                col[qp + 2] = 0
                col[qp + 3] = 1
                col[qp + 4] = 1
                col[qp + 5] = 1
                for u in (qp, qp + 1, qp + 2):
                    for v in (qp + 3, qp + 4, qp + 5):
                        e = (u, v) if u < v else (v, u)
                        Er.add(e)
                pad_legs.append((j, k, (w1, w2, w3, qp)))
                pad_k33.append((j, k, qp, bset))

    col_list = [col[v] for v in range(nxt)]
    return {
        "n": nxt,
        "edges": edges,
        "Er": Er,
        "col": col_list,
        "p_v": p_v,
        "q_v": q_v,
        "var_edges": var_edges,
        "var_k33": var_k33,
        "q3_list": q3_list,
        "spines_s": spines_s,
        "spines_t": spines_t,
        "gadgets": gadgets,
        "pad_legs": pad_legs,
        "pad_k33": pad_k33,
        "disjuncts": ds,
    }


def check_embedding(nA, eA, nG, eG, phi):
    assert len(phi) == nA and len(set(phi.values())) == nA
    for v in phi.values():
        assert 0 <= v < nG
    for u, v in eA:
        a, b = phi[u], phi[v]
        e = (a, b) if a < b else (b, a)
        assert e in eG, f"missing image edge {e} for {(u, v)}"


def enumerate_k33_and_q3(n, adj, col):
    """Independent brute-force enumeration of ALL K_{3,3} and Q_3 subgraphs in bipartite G."""
    # Since G is bipartite with coloring col, any K_{3,3} has 3 color-0 vertices with >=3 common neighbors.
    # Every vertex in a K_{3,3} or Q_3 has degree >= 3.
    v0 = [v for v in range(n) if col[v] == 0 and len(adj[v]) >= 3]
    k33_found = set()
    # Two color-0 vertices in a K_{3,3} must share >= 3 neighbors, so pair via shared color-1 neighbors!
    nbr_map = {}
    for v in range(n):
        if col[v] == 1 and len(adj[v]) >= 3:
            nbrs = sorted(u for u in adj[v] if len(adj[u]) >= 3)
            for a, b, c in combinations(nbrs, 3):
                nbr_map.setdefault((a, b, c), []).append(v)
    for (a, b, c), common_r in nbr_map.items():
        if len(common_r) >= 3:
            for d, e, f in combinations(common_r, 3):
                k33_found.add(frozenset((a, b, c, d, e, f)))

    # Brute-force Q_3 enumeration: every Q_3 has a 0-colored root v0 with 3 neighbors u1, u2, u3;
    # each pair (u_a, u_b) has a unique common neighbor w_{ab} != v0 (distinct from each other);
    # and w_{12}, w_{13}, w_{23} share a unique common neighbor z != u1, u2, u3.
    q3_found = set()
    for r0 in v0:
        r0_nbrs = sorted(u for u in adj[r0] if len(adj[u]) >= 3)
        for u1, u2, u3 in combinations(r0_nbrs, 3):
            c12 = (adj[u1] & adj[u2]) - {r0}
            c13 = (adj[u1] & adj[u3]) - {r0}
            c23 = (adj[u2] & adj[u3]) - {r0}
            if not (c12 and c13 and c23):
                continue
            for w12 in c12:
                for w13 in c13:
                    if w13 == w12:
                        continue
                    for w23 in c23:
                        if w23 == w12 or w23 == w13:
                            continue
                        zs = (adj[w12] & adj[w13] & adj[w23]) - {u1, u2, u3}
                        for z in zs:
                            vs = frozenset((r0, u1, u2, u3, w12, w13, w23, z))
                            if len(vs) == 8:
                                q3_found.add(vs)
    return k33_found, q3_found


def suite3_part2_bounded_achieve():
    nA, eA, colA, q3A, spTA, spSA, legsA, k33A = build_A12()
    assert nA == 140 and len(eA) == 192
    assert is_connected(nA, eA)
    check_two_coloring(nA, eA, colA)
    adjA = build_adj(nA, eA)
    degsA = sorted(len(adjA[v]) for v in range(nA))
    assert degsA.count(2) == 49 and degsA.count(3) == 78 and degsA.count(4) == 13
    assert max(degsA) == 4

    # Instance with 1 full 12-literal disjunct + 4 more disjuncts hitting var 0 (deg=5!)
    disjuncts = [
        tuple(range(12)),
        (0, 1, 2, 3, 12),
        (0, 4, 12),
        (0, 5),
        (0, 6, 7),
    ]
    inst = build_bounded_achieve_instance(13, disjuncts)
    n, edges, Er, col = inst["n"], inst["edges"], inst["Er"], inst["col"]
    check_two_coloring(n, edges, col)
    adj = build_adj(n, edges)
    degs = [len(adj[v]) for v in range(n)]
    assert max(degs) == 11
    assert degs[inst["p_v"][0]] == 11
    assert all(degs[v] <= 4 for v in range(n) if v not in inst["p_v"])

    # Independent brute-force K_{3,3} and Q_3 enumeration (verifying Claim II.1 directly!)
    k33_bf, q3_bf = enumerate_k33_and_q3(n, adj, col)
    expected_k33 = {frozenset(b) for b in inst["var_k33"]} | {frozenset(b) for _, _, _, b in inst["pad_k33"]}
    expected_q3 = {frozenset(q) for q in inst["q3_list"]}
    assert k33_bf == expected_k33, f"K33 mismatch: {len(k33_bf)} vs {len(expected_k33)}"
    assert q3_bf == expected_q3, f"Q3 mismatch: {len(q3_bf)} vs {len(expected_q3)}"

    # Exact Claim II.3 distance bounds in G - t_{j,k} from s_{j,k} to all K_{3,3} anchors
    all_k33 = [(("var", i), bset) for i, bset in enumerate(inst["var_k33"])]
    all_k33 += [(("pad", j, k), bset) for j, k, _, bset in inst["pad_k33"]]
    for j, d in enumerate(disjuncts):
        ss = inst["spines_s"][j]
        st = inst["spines_t"][j]
        rj = len(d)
        for k in range(1, 13):
            dists = bfs_distances(n, adj, ss[k], forbidden=(st[k - 1],))
            own_tag = ("var", d[k - 1]) if k <= rj else ("pad", j, k)
            for tag, bset in all_k33:
                reach = [dists[v] for v in bset if v in dists]
                md = min(reach) if reach else 999999
                if tag == own_tag:
                    assert md == 4
                else:
                    assert md >= 6, f"expected >= 6, got {md} for j={j}, k={k}, tag={tag}"

    # Verify explicit A_{12} embedding for disjunct 0 with Red owning all e_i and 1 path per Z_{0,k}
    eR = set(Er)
    for k in range(1, 13):
        vi, (x1, x2, y1, y2) = inst["gadgets"][(0, k)]
        eR.add(inst["var_edges"][vi])
        ss = inst["spines_s"][0]
        eR.add(tuple(sorted((ss[k], x1))))
        eR.add(tuple(sorted((inst["p_v"][vi], y1))))

    phi = {}
    for u, v in zip(q3A, inst["q3_list"][0]):
        phi[u] = v
    for u, v in zip(spTA, inst["spines_t"][0]):
        phi[u] = v
    for u, v in zip(spSA, inst["spines_s"][0]):
        phi[u] = v
    for k in range(1, 13):
        a1, a2, a3, qk = legsA[k - 1]
        vi, (x1, x2, y1, y2) = inst["gadgets"][(0, k)]
        phi[a1], phi[a2], phi[a3], phi[qk] = x1, y1, inst["p_v"][vi], inst["q_v"][vi]
        src_others = sorted(k33A[k - 1] - {qk})
        dst_others = sorted(inst["var_k33"][vi] - {inst["q_v"][vi]})
        for u, v in zip(src_others, dst_others):
            phi[u] = v
    check_embedding(nA, eA, n, eR, phi)

    # Negative control: removing e_0 breaks the embedding
    bad_eR = set(eR) - {inst["var_edges"][0]}
    failed = False
    try:
        check_embedding(nA, eA, n, bad_eR, phi)
    except AssertionError:
        failed = True
    assert failed

    print(f"Suite 3 PASS: A_12 (140v, 192e, bip, Delta=4) & bounded G ({n}v, {len(edges)}e, bip, Delta=11, bf_K33={len(k33_bf)}, bf_Q3={len(q3_bf)}, dists >= 6)")


# ---------------------------------------------------------------------------
# Suite 4: Appendix A degree-reduction gadget (6-uniform -> deg<=5, rank<=12)
# ---------------------------------------------------------------------------

def build_binary_tree_leaves(leaf_items):
    """Return (root_id, nodes, edges_pc, leaf_map) with every internal deg<=2 children."""
    nodes = []
    edges_pc = []
    leaf_map = {}

    def make_node():
        nid = len(nodes)
        nodes.append(nid)
        return nid

    def rec(items):
        nid = make_node()
        if len(items) == 1:
            leaf_map[nid] = items[0]
            return nid
        mid = len(items) // 2
        c1 = rec(items[:mid])
        c2 = rec(items[mid:])
        edges_pc.append((nid, c1))
        edges_pc.append((nid, c2))
        return nid

    root = rec(leaf_items)
    return root, nodes, edges_pc, leaf_map


def suite4_appendix_a_gadget():
    # Two 6-uniform hyperedges sharing u_0 (deg(u_0) = 2, k_{0,beta} = 64), plus two isolated vertices
    # u_11, u_12 (deg_H = 0) giving odd |U| = 13 to test isolated-vertex & odd-|U| Breaker invariants!
    n_u = 13
    H_edges = [(0, 1, 2, 3, 4, 5), (0, 6, 7, 8, 9, 10)]
    v_cnt = 0

    def nv():
        nonlocal v_cnt
        v = v_cnt
        v_cnt += 1
        return v

    x_v = [nv() for _ in range(n_u)]
    leaf_lists = {(i, b): [] for i in range(n_u) for b in (1, 2)}
    hyperedges = []

    for ei, e in enumerate(H_edges):
        for mask in range(1 << 6):
            he = []
            for s, u in enumerate(e):
                b = 1 if ((mask >> s) & 1) == 0 else 2
                vv, ww = nv(), nv()
                leaf_lists[(u, b)].append((vv, ww))
                he.extend((vv, ww))
            assert len(he) == 12
            hyperedges.append(frozenset(he))

    trees = {}
    gadget_hyperedges = {i: [] for i in range(n_u)}
    gadget_nodes = {i: [] for i in range(n_u)}
    gadget_verts = {i: {x_v[i]} for i in range(n_u)}
    for i in range(n_u):
        if not leaf_lists[(i, 1)]:
            # Isolated vertex deg_H(u_i) == 0: no trees or hyperedges added!
            assert not leaf_lists[(i, 2)]
            continue
        for b in (1, 2):
            items = leaf_lists[(i, b)]
            assert items
            root, nodes, edges_pc, leaf_map = build_binary_tree_leaves(items)
            # Verify full binary tree: |V| = 2*k - 1 and every internal node has exactly 2 children!
            assert len(nodes) == 2 * len(items) - 1
            child_cnt = {nd: 0 for nd in nodes}
            for p, c in edges_pc:
                child_cnt[p] += 1
            for nd in nodes:
                if nd in leaf_map:
                    assert child_cnt[nd] == 0
                else:
                    assert child_cnt[nd] == 2
            pair = {}
            ab = {}
            for nd in nodes:
                pair[nd] = leaf_map[nd] if nd in leaf_map else (nv(), nv())
                ab[nd] = (nv(), nv())
                gadget_nodes[i].append((b, nd, pair[nd], ab[nd]))
                gadget_verts[i].update(pair[nd])
                gadget_verts[i].update(ab[nd])
            parent = {c: p for p, c in edges_pc}
            # Step 5
            rv, rw = pair[root]
            ra, rb = ab[root]
            h1 = frozenset((x_v[i], rv, ra))
            h2 = frozenset((x_v[i], rw, rb))
            hyperedges.extend((h1, h2))
            gadget_hyperedges[i].extend((h1, h2))
            # Step 4
            for p, c in edges_pc:
                pv, pw = pair[p]
                cv, cw = pair[c]
                ca, cb = ab[c]
                h3 = frozenset((pv, pw, cv, ca))
                h4 = frozenset((pv, pw, cw, cb))
                hyperedges.extend((h3, h4))
                gadget_hyperedges[i].extend((h3, h4))
            trees[(i, b)] = (root, nodes, parent, pair, ab)

    # Check rank <= 12 and max degree <= 5 (and isolated vertices have deg == 0!)
    assert max(len(he) for he in hyperedges) == 12
    deg = [0] * v_cnt
    for he in hyperedges:
        for v in he:
            deg[v] += 1
    assert max(deg) == 5, f"max degree {max(deg)}"
    assert deg[x_v[11]] == 0 and deg[x_v[12]] == 0

    # Verify Breaker's shifted pairing P_i hits EVERY step-4 and step-5 hyperedge of T_i
    # for EVERY possible first Maker move y in T_i!
    def check_pairing(i_u, y, pairs):
        used = set()
        for a, b in pairs:
            assert a != b and a != y and b != y
            assert a in gadget_verts[i_u] and b in gadget_verts[i_u]
            assert a not in used and b not in used
            used.add(a)
            used.add(b)
        pset = [frozenset(p) for p in pairs]
        for he in gadget_hyperedges[i_u]:
            assert any(p.issubset(he) for p in pset), f"unblocked hyperedge {he} for y={y}"

    def make_shifted_pairing(i_u, y):
        if not gadget_nodes[i_u]:
            return []
        p_map = {}
        node_info = {}
        for b in (1, 2):
            root, nodes, parent, pair, ab = trees[(i_u, b)]
            for nd in nodes:
                vt, wt = pair[nd]
                at, bt = ab[nd]
                p_map[("v", b, nd)] = (vt, at)
                p_map[("w", b, nd)] = (wt, bt)
                node_info[vt] = ("v", b, nd, 0)
                node_info[at] = ("v", b, nd, 1)
                node_info[wt] = ("w", b, nd, 0)
                node_info[bt] = ("w", b, nd, 1)
        if y == x_v[i_u]:
            return list(p_map.values())
        kind, b, nd, is_ab = node_info[y]
        root, nodes, parent, pair, ab = trees[(i_u, b)]
        path = [nd]
        while path[-1] != root:
            path.append(parent[path[-1]])
        path.reverse()
        for u in path:
            del p_map[(kind, b, u)]
        new_pairs = list(p_map.values())
        idx_c = 0 if kind == "v" else 1
        for l in range(len(path)):
            prev_v = x_v[i_u] if l == 0 else pair[path[l - 1]][idx_c]
            cur_u = path[l]
            if l < len(path) - 1:
                new_pairs.append((prev_v, ab[cur_u][idx_c]))
            else:
                if is_ab == 0:
                    new_pairs.append((prev_v, ab[cur_u][idx_c]))
                else:
                    new_pairs.append((prev_v, pair[cur_u][idx_c]))
        return new_pairs

    all_T0 = [x_v[0]]
    for _, _, (vt, wt), (at, bt) in gadget_nodes[0]:
        all_T0.extend((vt, wt, at, bt))
    for y in all_T0:
        check_pairing(0, y, make_shifted_pairing(0, y))

    # Adversarial simulation of Appendix A's fixed Breaker strategy (B5):
    # Maker repeatedly attacks unpaired a_t, b_t vertices in Breaker-owned T_j,
    # attacks isolated vertices, forces bonus Breaker gadgets, and finishes on odd |U|=13.
    v_to_u = {}
    for i in range(n_u):
        for v in gadget_verts[i]:
            v_to_u[v] = i
    # Winning Breaker strategy on H_edges (2 edges sharing u_0):
    # If u_0 is still free, take u_0 (immediately hits both edges!); else take any free vertex hitting remaining edge.
    def sigma_B(M_sim, B_sim):
        used = M_sim | B_sim
        if 0 not in used:
            return 0
        for e in H_edges:
            if not any(u in B_sim for u in e):
                for u in e:
                    if u not in used:
                        return u
        for u in range(n_u):
            if u not in used:
                return u
        raise AssertionError("no move in sigma_B")

    def own_pairs(i_u):
        return [pair for _, _, pair, _ in gadget_nodes[i_u]]

    M_verts, B_verts = set(), set()
    M_sim, B_sim, B_bonus = set(), set(), set()
    pairings = {}  # i_u -> dict(v -> partner)

    def install_pairs(i_u, plist):
        pm = {}
        for a, b in plist:
            pm[a] = b
            pm[b] = a
        pairings[i_u] = pm

    free_move_cnt = [0]
    odd_end_triggered = [False]

    def free_move():
        free_move_cnt[0] += 1
        # Priority 1: unclaimed vertex inside an already-assigned or bonus gadget
        for k in sorted(M_sim | B_sim | B_bonus):
            for v in sorted(gadget_verts[k]):
                if v not in M_verts and v not in B_verts:
                    B_verts.add(v)
                    return v
        # Priority 2: claim x_m of an unassigned gadget and mark it bonus Breaker-owned
        for m_u in range(n_u):
            if m_u not in (M_sim | B_sim | B_bonus):
                assert gadget_verts[m_u].isdisjoint(M_verts | B_verts)
                B_verts.add(x_v[m_u])
                install_pairs(m_u, own_pairs(m_u))
                B_bonus.add(m_u)
                return x_v[m_u]
        return None

    def breaker_reply(y):
        i_u = v_to_u[y]
        if i_u not in (M_sim | B_sim | B_bonus):
            M_sim.add(i_u)
            install_pairs(i_u, make_shifted_pairing(i_u, y))
            if len(M_sim | B_sim) == n_u:
                odd_end_triggered[0] = True
                free_move()
            else:
                j_u = sigma_B(M_sim, B_sim)
                if j_u not in B_bonus:
                    assert gadget_verts[j_u].isdisjoint(M_verts | B_verts)
                    B_verts.add(x_v[j_u])
                    install_pairs(j_u, own_pairs(j_u))
                    B_sim.add(j_u)
                else:
                    B_bonus.remove(j_u)
                    B_sim.add(j_u)
                    free_move()
        else:
            pm = pairings[i_u]
            if y in pm and pm[y] not in M_verts and pm[y] not in B_verts:
                B_verts.add(pm[y])
            else:
                free_move()

    def check_breaker_invariants():
        assert M_sim.isdisjoint(B_sim) and M_sim.isdisjoint(B_bonus) and B_sim.isdisjoint(B_bonus)
        for k in range(n_u):
            if k not in (M_sim | B_sim | B_bonus):
                assert gadget_verts[k].isdisjoint(M_verts | B_verts)
            elif k in (B_sim | B_bonus):
                assert x_v[k] in B_verts
            if k in pairings:
                for a, b in pairings[k].items():
                    if a in M_verts:
                        assert b in B_verts

    # Run adversarial full play (exhausting ALL vertices of V'!) where Maker:
    # 1) starts at u_1 (so Breaker takes u_0 = x_0, installing P_0^own);
    # 2) immediately floods ALL unpaired a_t, b_t in T_0 (forcing Breaker free moves!);
    # 3) then plays remaining vertices across all gadgets including isolated u_11, u_12 (odd |U|=13).
    maker_script = [x_v[1]]
    for _, _, _, (at, bt) in gadget_nodes[0]:
        maker_script.extend((at, bt))
    maker_script.extend((x_v[11], x_v[12]))
    for v in range(v_cnt):
        if v not in maker_script:
            maker_script.append(v)

    for y in maker_script:
        if y in M_verts or y in B_verts:
            continue
        M_verts.add(y)
        breaker_reply(y)
        check_breaker_invariants()

    assert M_verts.isdisjoint(B_verts) and len(M_verts | B_verts) == v_cnt
    assert all(not he.issubset(M_verts) for he in hyperedges), "Maker completed a hyperedge!"
    assert free_move_cnt[0] >= 100 and odd_end_triggered[0]

    print(
        f"Suite 4 PASS: Appendix A gadget ({v_cnt}v, {len(hyperedges)}he, rank=12, Delta=5, "
        f"deg0_ok=True, odd_U=13; all {len(all_T0)} T_0 shifts & full B5 Breaker sim [free={free_move_cnt[0]}] verified)"
    )


def suite5_ast_self_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    allowed_imports = {"ast", "collections", "inspect", "itertools", "sys"}
    assert_cnt = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"non-stdlib import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"non-stdlib import {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"float/complex constant {node.value}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, (ast.Div, ast.Pow)), f"disallowed op {type(node.op)}"
        elif isinstance(node, ast.Assert):
            assert_cnt += 1
    assert assert_cnt >= 50
    print(f"Suite 5 PASS: AST self-audit (0 floats/complex, 0 Div/Pow, stdlib-only, asserts={assert_cnt})")


def main():
    suite1_part1_structure()
    suite2_exhaustive_avoidance()
    suite3_part2_bounded_achieve()
    suite4_appendix_a_gadget()
    suite5_ast_self_audit()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()

