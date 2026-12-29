"""Exact zero-float stdlib verifier for targets/koch-1306.2978-general-oor/.

Verifies:
1. Lemma 1 (I_3 K_4-node bijection) and pinned inner-chordal block admissibility
   on canonical positive/negative blocks (K_4, K_4+K_3, K_5-e, K_4+2K_3, K_4+3K_3,
   W_5, K_{3,3}, K_5, K_{2,2,2}, diamond, 3-tris on one edge) and 80 random blocks.
2. Exact 8-state block DP (distinguishing K_3-nodes and K_4-nodes per actual
   inner faces of B!) vs brute-force orientation enumeration on 250 random
   maximal-outerplanar + K_4 blocks (with random forbid sets and track_v),
   plus Fig. 2(b) of 1306.2978 (False) and single degree-3 K_4-node (directed 3-cycle).
3. Exact block-cut tree DP vs brute-force joint outside-obstacle orientation
   enumeration on 120 random connected multi-block trees (bridges, K_3, K_4,
   diamonds, K_4-forcing blocks, multi-way cut vertices).
4. Exact Fraction (zero-float) geometric witnesses for:
   - Lemma 2 Case A (deg^- = 1, both nodes K_4)
   - Lemma 2 Case B (deg^- = 2, central K_3, both wings K_4)
   - Lemma 2 Case C (deg^- = 0, K_3 + K_4 in narrow sector)
   - A glued multi-block graph B_1 - v_1 - B_2 - v_2 - B_3 plus pendant K_2 at v_1
     (with deg^-_{B_1}(v_1)=2, deg^-_{B_2}(v_1)=deg^-_{B_2}(v_2)=0, deg^-_{B_3}(v_2)=2)
   checking general position, zero edge crossings, condition (*) on actual inner
   faces, strict sector bounds, and explicit rational escape rays certifying every
   non-edge intersects the unbounded outer face.
5. Negative witnesses separating Conditions 1, 2, and 3 (K_4 with 4 pendants;
   two degree-3-K_4-chain blocks that force in-degree >= 1 at a shared cut vertex;
   plus K_4-node non-inner-face overlap counterexample showing why K_4-nodes cannot
   have two incoming chords at one vertex).
"""

from fractions import Fraction
from itertools import combinations, product


class LCG:
    def __init__(self, seed):
        self.state = seed

    def next_int(self):
        self.state = (1103515245 * self.state + 12345) & 0x7FFFFFFF
        return self.state

    def randrange(self, k):
        return self.next_int() % k

    def chance(self, num, den):
        return self.randrange(den) < num


# --- Part 1: Lemma 1 (I_3 decomposition) & Block Admissibility ---
def build_block_graph(nodes):
    verts = set()
    edges = set()
    for _, vs in nodes:
        verts.update(vs)
        for a, b in combinations(vs, 2):
            edges.add((a, b) if a < b else (b, a))
    return sorted(verts), sorted(edges)


def check_i3_decomposition(verts, edges, pinned):
    n = len(verts)
    m = len(edges)
    if n == 3 and m == 3:
        return True, "K3"
    if n == 4 and m == 6:
        return (len(set(verts) - set(pinned)) >= 1), "K4"
    adj = {v: set() for v in verts}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    i3 = set()
    for v in verts:
        if len(adj[v]) == 3:
            a, b, c = sorted(adj[v])
            if (b in adj[a]) and (c in adj[a]) and (c in adj[b]):
                i3.add(v)
    seen = set()
    comps = []
    for v in sorted(i3):
        if v not in seen:
            stack = [v]
            comp = set()
            seen.add(v)
            while stack:
                cur = stack.pop()
                comp.add(cur)
                for nb in adj[cur]:
                    if nb in i3 and nb not in seen:
                        seen.add(nb)
                        stack.append(nb)
            comps.append(comp)
    deleted = set()
    recorded_tris = []
    for comp in comps:
        if len(comp) > 2:
            return False, "comp_gt_2"
        free = sorted(comp - set(pinned))
        if not free:
            return False, "all_pinned_in_comp"
        x = free[0]
        deleted.add(x)
        recorded_tris.append(tuple(sorted(adj[x])))
    if len(recorded_tris) != len(set(recorded_tris)):
        return False, "duplicate_triangle"
    rem_v = sorted(set(verts) - deleted)
    rem_e = [(u, v) for (u, v) in edges if u not in deleted and v not in deleted]
    n_p = len(rem_v)
    m_p = len(rem_e)
    if n_p < 4 or m_p != 2 * n_p - 3:
        return False, "edge_count_mismatch"
    radj = {v: set() for v in rem_v}
    tri_cnt = {e: 0 for e in rem_e}
    for u, v in rem_e:
        radj[u].add(v)
        radj[v].add(u)
    alive = set(rem_v)
    peeled_tris = set()
    while len(alive) > 3:
        cand = None
        for v in sorted(alive):
            nbs = [x for x in radj[v] if x in alive]
            if len(nbs) == 2:
                a, b = sorted(nbs)
                if b in radj[a]:
                    cand = (v, a, b)
                    break
        if cand is None:
            return False, "no_ear"
        v, a, b = cand
        tri = tuple(sorted((v, a, b)))
        peeled_tris.add(tri)
        for p, q in combinations(tri, 2):
            tri_cnt[(p, q)] += 1
            if tri_cnt[(p, q)] > 2:
                return False, "edge_in_3_tris"
        alive.remove(v)
    last_tri = tuple(sorted(alive))
    peeled_tris.add(last_tri)
    for p, q in combinations(last_tri, 2):
        tri_cnt[(p, q)] += 1
        if tri_cnt[(p, q)] > 2:
            return False, "edge_in_3_tris"
    for rt in recorded_tris:
        if rt not in peeled_tris:
            return False, "missing_marked_tri"
    return True, (rem_v, peeled_tris, set(recorded_tris))


def make_rand_block(rng, n_nodes, k4_num=2, k4_den=5):
    next_v = 3
    if rng.chance(k4_num, k4_den):
        nodes = [("K4", (0, 1, 2, next_v))]
        next_v += 1
    else:
        nodes = [("K3", (0, 1, 2))]
    outer_edges = [((0, 1), 0), ((1, 2), 0), ((2, 0), 0)]
    chords = []
    for idx in range(1, n_nodes):
        k = rng.randrange(len(outer_edges))
        (u, v), par = outer_edges.pop(k)
        w = next_v
        next_v += 1
        if rng.chance(k4_num, k4_den):
            x = next_v
            next_v += 1
            nodes.append(("K4", (u, v, w, x)))
        else:
            nodes.append(("K3", (u, v, w)))
        a, b = (u, v) if u < v else (v, u)
        chords.append((par, idx, (a, b)))
        outer_edges.append(((u, w), idx))
        outer_edges.append(((w, v), idx))
    return next_v, nodes, chords


def suite_1_i3_and_admissibility():
    # B3 regression: K_3 handled explicitly alongside K_4 (all 3 vertices outer, even if all pinned)
    k3_e = [(0, 1), (1, 2), (0, 2)]
    assert check_i3_decomposition([0, 1, 2], k3_e, set()) == (True, "K3")
    assert check_i3_decomposition([0, 1, 2], k3_e, {0, 1, 2}) == (True, "K3")
    k4_e = list(combinations([0, 1, 2, 3], 2))
    assert check_i3_decomposition([0, 1, 2, 3], k4_e, set())[0]
    assert check_i3_decomposition([0, 1, 2, 3], k4_e, {0, 1, 2})[0]
    assert not check_i3_decomposition([0, 1, 2, 3], k4_e, {0, 1, 2, 3})[0]

    e2 = sorted(set(k4_e + [(0, 4), (1, 4)]))
    assert check_i3_decomposition([0, 1, 2, 3, 4], e2, {0, 1, 2, 4})[0]
    assert not check_i3_decomposition([0, 1, 2, 3, 4], e2, {2, 3})[0]

    e3 = sorted(set(list(combinations([0, 1, 2], 2)) + [(0, 3), (1, 3), (2, 3), (0, 4), (1, 4), (2, 4)]))
    assert not check_i3_decomposition([0, 1, 2, 3, 4], e3, set())[0]

    e4 = sorted(set(k4_e + [(0, 4), (1, 4), (0, 5), (2, 5)]))
    assert check_i3_decomposition([0, 1, 2, 3, 4, 5], e4, {0, 1, 2, 4, 5})[0]
    assert not check_i3_decomposition([0, 1, 2, 3, 4, 5], e4, {3})[0]

    e5 = sorted(set(k4_e + [(0, 4), (1, 4), (1, 5), (2, 5), (0, 6), (2, 6)]))
    assert check_i3_decomposition([0, 1, 2, 3, 4, 5, 6], e5, {0, 1, 2, 4, 5, 6})[0]
    assert not check_i3_decomposition([0, 1, 2, 3, 4, 5, 6], e5, {3})[0]

    w5_e = sorted([(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)])
    assert not check_i3_decomposition([0, 1, 2, 3, 4], w5_e, set())[0]
    k33_e = sorted([(i, j) for i in (0, 1, 2) for j in (3, 4, 5)])
    assert not check_i3_decomposition([0, 1, 2, 3, 4, 5], k33_e, set())[0]
    assert not check_i3_decomposition([0, 1, 2, 3, 4], list(combinations(range(5), 2)), set())[0]
    oct_e = sorted([(i, j) for i in range(6) for j in range(i + 1, 6) if i // 2 != j // 2])
    assert not check_i3_decomposition(list(range(6)), oct_e, set())[0]
    tri3_e = sorted([(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4)])
    assert not check_i3_decomposition([0, 1, 2, 3, 4], tri3_e, set())[0]
    dia_e = sorted([(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)])
    assert check_i3_decomposition([0, 1, 2, 3], dia_e, {0, 1, 2, 3})[0]

    rng = LCG(13062978)
    for _ in range(80):
        n_nodes = 1 + rng.randrange(8)
        _, nodes, chords = make_rand_block(rng, n_nodes)
        verts, edges = build_block_graph(nodes)
        inner_set = {vs[3] for kind, vs in nodes if kind == "K4"}
        ok, _ = check_i3_decomposition(verts, edges, set(verts) - inner_set)
        assert ok
        if len(nodes) >= 2:
            deg = [0] * len(nodes)
            for i, j, _ in chords:
                deg[i] += 1
                deg[j] += 1
            for idx, (kind, vs) in enumerate(nodes):
                if kind == "K4" and deg[idx] >= 2:
                    assert not check_i3_decomposition(verts, edges, {vs[3]})[0]
                elif kind == "K4" and deg[idx] == 1:
                    assert check_i3_decomposition(verts, edges, {vs[3]})[0]
                    chord_vs = set()
                    for i, j, e in chords:
                        if i == idx or j == idx:
                            chord_vs.update(e)
                    other = [x for x in vs[:3] if x not in chord_vs][0]
                    assert not check_i3_decomposition(verts, edges, {vs[3], other})[0]
    print("SUITE 1 PASS (Lemma 1 I_3 bijection + block admissibility, 80 random blocks)")


# --- Part 2: Exact 8-state Block DP (K_3 vs K_4 actual inner faces!) vs Brute Force ---
def brute_block_orient(nodes, chords, forbid, track_v=None):
    m = len(chords)
    # Two chords c1, c2 share an actual inner face of B iff they share a K_3-node!
    k3_node_chords = [set() for _ in range(len(nodes))]
    for ci, (i, j, _) in enumerate(chords):
        if nodes[i][0] == "K3":
            k3_node_chords[i].add(ci)
        if nodes[j][0] == "K3":
            k3_node_chords[j].add(ci)
    can_any = False
    can_free = False
    can_own = False
    for bits in range(1 << m):
        indeg = {}
        ok = True
        for ci, (_, _, (u, v)) in enumerate(chords):
            tgt = v if ((bits >> ci) & 1) else u
            if tgt in forbid:
                ok = False
                break
            lst = indeg.get(tgt)
            if lst is None:
                indeg[tgt] = [ci]
            else:
                if len(lst) == 2:
                    ok = False
                    break
                lst.append(ci)
        if not ok:
            continue
        for _, lst in indeg.items():
            if len(lst) == 2:
                c1, c2 = lst
                n1, n2, _ = chords[c1]
                if not (c2 in k3_node_chords[n1] or c2 in k3_node_chords[n2]):
                    ok = False
                    break
        if not ok:
            continue
        can_any = True
        if track_v is not None:
            if len(indeg.get(track_v, ())) == 0:
                can_free = True
            else:
                can_own = True
        if track_v is None or (can_free and can_own):
            break
    return (can_any, can_free, can_own)


def pair_ok(is_k4, in1, d1, in2, d2):
    if is_k4:
        return not ((in1 or d1) and (in2 or d2))
    return not ((in1 and d2) or (in2 and d1) or (d1 and d2))


def dp_block_orient(nodes, chords, forbid, track_v=None):
    if not chords:
        return (True, track_v is not None, False)
    adj = [[] for _ in range(len(nodes))]
    for i, j, e in chords:
        adj[i].append((j, e))
        adj[j].append((i, e))
    root = 0
    if track_v is not None:
        for i, (_, vs) in enumerate(nodes):
            if track_v in vs[:3]:
                root = i
                break

    def solve(node, par, par_edge):
        children = []
        for nb, e in adj[node]:
            if nb != par:
                children.append((e, solve(nb, node, e)))
        kind, full_vs = nodes[node]
        is_k4 = (kind == "K4")
        vs = full_vs[:3]
        if par_edge is None:
            opts = [[(e, k) for k, val in tab.items() if val] for e, tab in children]
            can_any = False
            can_free = False
            can_own = False
            for combo in product(*opts):
                ok = True
                for x in vs:
                    inc = []
                    for e, (di, d0, d1) in combo:
                        if x == e[0]:
                            inc.append((di == 1, d0))
                        elif x == e[1]:
                            inc.append((di == 0, d1))
                    if x in forbid and any(ei or dx for ei, dx in inc):
                        ok = False
                        break
                    if len(inc) == 2:
                        (in1, d1), (in2, d2) = inc
                        if not pair_ok(is_k4, in1, d1, in2, d2):
                            ok = False
                            break
                if ok:
                    can_any = True
                    if track_v is not None:
                        has_in = False
                        for e, (di, d0, d1) in combo:
                            if track_v == e[0] and (di == 1 or d0):
                                has_in = True
                            elif track_v == e[1] and (di == 0 or d1):
                                has_in = True
                        if has_in:
                            can_own = True
                        else:
                            can_free = True
            return (can_any, can_free, can_own)
        u, v = par_edge
        w = [x for x in vs if x != u and x != v][0]
        c_uw = None
        c_vw = None
        for e, tab in children:
            if set(e) == {u, w}:
                c_uw = (e, tab)
            else:
                c_vw = (e, tab)
        uw_opts = [(None, None)] if c_uw is None else [(c_uw[0], k) for k, val in c_uw[1].items() if val]
        vw_opts = [(None, None)] if c_vw is None else [(c_vw[0], k) for k, val in c_vw[1].items() if val]
        res = {(di, du, dv): False for di in (0, 1) for du in (0, 1) for dv in (0, 1)}
        for e1, k1 in uw_opts:
            if e1 is None:
                in1_u, d1_u, in1_w, d1_w = False, 0, False, 0
            else:
                di1, d1a, d1b = k1
                if e1[0] == u:
                    in1_u, d1_u, in1_w, d1_w = (di1 == 1), d1a, (di1 == 0), d1b
                else:
                    in1_w, d1_w, in1_u, d1_u = (di1 == 1), d1a, (di1 == 0), d1b
            for e2, k2 in vw_opts:
                if e2 is None:
                    in2_v, d2_v, in2_w, d2_w = False, 0, False, 0
                else:
                    di2, d2a, d2b = k2
                    if e2[0] == v:
                        in2_v, d2_v, in2_w, d2_w = (di2 == 1), d2a, (di2 == 0), d2b
                    else:
                        in2_w, d2_w, in2_v, d2_v = (di2 == 1), d2a, (di2 == 0), d2b
                if w in forbid and (in1_w or d1_w or in2_w or d2_w):
                    continue
                if not pair_ok(is_k4, in1_w, d1_w, in2_w, d2_w):
                    continue
                for di in (0, 1):
                    in_e_u = (di == 1)
                    in_e_v = (di == 0)
                    if u in forbid and (in_e_u or in1_u or d1_u):
                        continue
                    if not pair_ok(is_k4, in_e_u, 0, in1_u, d1_u):
                        continue
                    if v in forbid and (in_e_v or in2_v or d2_v):
                        continue
                    if not pair_ok(is_k4, in_e_v, 0, in2_v, d2_v):
                        continue
                    du = 1 if (in1_u or d1_u) else 0
                    dv = 1 if (in2_v or d2_v) else 0
                    res[(di, du, dv)] = True
        return res

    return solve(root, -1, None)


def make_deg3_k4_forcing_block(offset):
    a, b, c, x = offset, offset + 1, offset + 2, offset + 3
    nodes = [
        ("K4", (a, b, c, x)),
        ("K3", (a, b, offset + 4)),
        ("K3", (b, c, offset + 5)),
        ("K3", (a, c, offset + 6)),
    ]
    chords = [
        (0, 1, (a, b)),
        (0, 2, (b, c)),
        (0, 3, (a, c)),
    ]
    return nodes, chords


def suite_2_block_dp():
    # Fig 2(b) of 1306.2978: central K_4 with 3 degree-3 K_4 neighbors -> UNORIENTABLE
    nodes_2b = [
        ("K4", (0, 1, 2, 3)),
        ("K4", (0, 1, 4, 5)),
        ("K4", (1, 2, 6, 7)),
        ("K4", (0, 2, 8, 9)),
        ("K3", (0, 4, 10)),
        ("K3", (1, 4, 11)),
        ("K3", (1, 6, 12)),
        ("K3", (2, 6, 13)),
        ("K3", (0, 8, 14)),
        ("K3", (2, 8, 15)),
    ]
    chords_2b = [
        (0, 1, (0, 1)), (0, 2, (1, 2)), (0, 3, (0, 2)),
        (1, 4, (0, 4)), (1, 5, (1, 4)),
        (2, 6, (1, 6)), (2, 7, (2, 6)),
        (3, 8, (0, 8)), (3, 9, (2, 8)),
    ]
    assert not dp_block_orient(nodes_2b, chords_2b, set())[0]
    assert not brute_block_orient(nodes_2b, chords_2b, set())[0]

    # Single deg-3 K_4-node: MUST be a directed 3-cycle, so vertex 0 has indeg == 1!
    nf, cf = make_deg3_k4_forcing_block(0)
    assert dp_block_orient(nf, cf, set(), track_v=0) == (True, False, True)
    assert brute_block_orient(nf, cf, set(), track_v=0) == (True, False, True)

    # 250 random blocks (K_3 and K_4 mixed)
    rng = LCG(20261222)
    for _ in range(250):
        n_nodes = 1 + rng.randrange(9)
        nv, nodes, chords = make_rand_block(rng, n_nodes)
        outer_vs = sorted({x for _, vs in nodes for x in vs[:3]})
        forbid = {v for v in outer_vs if rng.chance(1, 4)}
        tv = outer_vs[rng.randrange(len(outer_vs))] if rng.chance(3, 4) else None
        b = brute_block_orient(nodes, chords, forbid, tv)
        d = dp_block_orient(nodes, chords, forbid, tv)
        assert b == d, (b, d, nodes, chords, forbid, tv)
    print("SUITE 2 PASS (8-state block DP == brute force on 250 random K_3/K_4 blocks + Fig 2(b))")


# --- Part 3: Block-Cut Tree DP vs Brute Force Joint Orientation ---
def make_rand_bctree(rng, n_blocks):
    # Returns list of blocks: each block is (verts_set, nodes, chords)
    blocks = []
    all_verts = []
    next_id = 0

    def new_block(attach_v):
        nonlocal next_id
        kind = rng.randrange(5)
        if kind == 0:  # K_2
            v0 = next_id if attach_v is None else attach_v
            if attach_v is None:
                next_id += 1
            v1 = next_id
            next_id += 1
            bvs = {v0, v1}
            all_verts.extend([v1] if attach_v is not None else [v0, v1])
            return (bvs, [], [])
        elif kind == 1:  # deg-3 K_4 forcing block (7 verts)
            nodes, chords = make_deg3_k4_forcing_block(next_id)
            next_id += 7
            # map vertex 0..6 -> optionally replace outer vertex with attach_v
            vs_map = {}
            old_outer = [x for x in nodes[0][1][:3]]
            if attach_v is not None:
                vs_map[old_outer[0]] = attach_v
            bvs = set()
            nn = []
            for kd, vs in nodes:
                mvs = tuple(vs_map.get(x, x) for x in vs)
                bvs.update(mvs)
                nn.append((kd, mvs))
            cc = [(i, j, tuple(sorted((vs_map.get(a, a), vs_map.get(b, b))))) for i, j, (a, b) in chords]
            for x in sorted(bvs):
                if x != attach_v:
                    all_verts.append(x)
            return (bvs, nn, cc)
        else:  # random small block (2..5 faces)
            n_faces = 1 + rng.randrange(5)
            _, nodes, chords = make_rand_block(rng, n_faces)
            off = next_id
            local_outer = sorted({x for _, vs in nodes for x in vs[:3]})
            max_v = max(x for _, vs in nodes for x in vs)
            next_id += max_v + 1
            vs_map = {}
            if attach_v is not None:
                vs_map[local_outer[rng.randrange(len(local_outer))]] = attach_v
            bvs = set()
            nn = []
            for kd, vs in nodes:
                mvs = tuple(vs_map.get(x, x + off) for x in vs)
                bvs.update(mvs)
                nn.append((kd, mvs))
            cc = [(i, j, tuple(sorted((vs_map.get(a, a + off), vs_map.get(b, b + off))))) for i, j, (a, b) in chords]
            for x in sorted(bvs):
                if x != attach_v:
                    all_verts.append(x)
            return (bvs, nn, cc)

    blocks.append(new_block(None))
    for _ in range(1, n_blocks):
        # Pick an existing OUTER vertex (not inner vertex of a K_4!)
        outer_pool = []
        for bvs, nn, _ in blocks:
            if not nn:
                outer_pool.extend(bvs)
            else:
                outer_pool.extend({x for _, vs in nn for x in vs[:3]})
        av = outer_pool[rng.randrange(len(outer_pool))]
        blocks.append(new_block(av))
    return blocks


def dp_general_orient(blocks):
    # Compute cut vertices P
    cnt = {}
    for bvs, _, _ in blocks:
        for v in bvs:
            cnt[v] = cnt.get(v, 0) + 1
    pinned = {v for v, c in cnt.items() if c >= 2}
    # Check Condition 2 on each block (already constructed with outer_pool, check anyway)
    for bvs, nn, _ in blocks:
        if nn:
            inner = {vs[3] for kd, vs in nn if kd == "K4"}
            if inner & pinned:
                return False
    # Build block-cut tree
    v_to_blocks = {v: [] for v in pinned}
    for bi, (bvs, _, _) in enumerate(blocks):
        for v in bvs:
            if v in pinned:
                v_to_blocks[v].append(bi)
    # Root at block 0
    def solve_block(bi, par_v):
        bvs, nn, cc = blocks[bi]
        forbid = set()
        for w in bvs:
            if w in pinned and w != par_v:
                # Child cut vertex w
                child_bs = [bj for bj in v_to_blocks[w] if bj != bi]
                cf_list = []
                co_list = []
                for bj in child_bs:
                    res = solve_block(bj, w)
                    if res is None:
                        return None
                    cf_list.append(res[0])
                    co_list.append(res[1])
                sub_ok = all(cf_list)
                false_idxs = [idx for idx, val in enumerate(cf_list) if not val]
                if len(false_idxs) >= 2:
                    sub_need0 = False
                elif len(false_idxs) == 1:
                    sub_need0 = co_list[false_idxs[0]]
                else:
                    sub_need0 = any(co_list)
                if (not sub_ok) and (not sub_need0):
                    return None
                if not sub_ok:
                    forbid.add(w)
        can_any, can_free, can_own = dp_block_orient(nn, cc, forbid, track_v=par_v)
        if not can_any:
            return None
        return (can_free, can_own)

    return solve_block(0, None) is not None


def brute_general_orient(blocks):
    # Enumerate ALL orientations of ALL chords across ALL blocks!
    all_chords = []  # (bi, ci, i, j, u, v)
    k3_maps = []
    for bi, (_, nn, cc) in enumerate(blocks):
        k3m = [set() for _ in range(len(nn))]
        for ci, (i, j, (u, v)) in enumerate(cc):
            if nn[i][0] == "K3":
                k3m[i].add(ci)
            if nn[j][0] == "K3":
                k3m[j].add(ci)
            all_chords.append((bi, ci, i, j, u, v))
        k3_maps.append(k3m)
    m = len(all_chords)
    if m > 16:
        return None  # skip too large
    for bits in range(1 << m):
        indeg = {}
        ok = True
        for idx, (bi, ci, i, j, u, v) in enumerate(all_chords):
            tgt = v if ((bits >> idx) & 1) else u
            lst = indeg.get(tgt)
            if lst is None:
                indeg[tgt] = [(bi, ci, i, j)]
            else:
                if len(lst) == 2:
                    ok = False
                    break
                lst.append((bi, ci, i, j))
        if not ok:
            continue
        for _, lst in indeg.items():
            if len(lst) == 2:
                b1, c1, i1, j1 = lst[0]
                b2, c2, _, _ = lst[1]
                if b1 != b2:
                    ok = False
                    break
                if not (c2 in k3_maps[b1][i1] or c2 in k3_maps[b1][j1]):
                    ok = False
                    break
        if ok:
            return True
    return False


def suite_3_bctree_dp():
    rng = LCG(9991306)
    tested = 0
    yes_cnt = 0
    no_cnt = 0
    while tested < 120:
        nb = 2 + rng.randrange(5)
        blocks = make_rand_bctree(rng, nb)
        total_chords = sum(len(cc) for _, _, cc in blocks)
        if total_chords > 15:
            continue
        b = brute_general_orient(blocks)
        d = dp_general_orient(blocks)
        assert b == d, (b, d, blocks)
        tested += 1
        if d:
            yes_cnt += 1
        else:
            no_cnt += 1
    assert yes_cnt > 0 and no_cnt > 0, (yes_cnt, no_cnt)
    print(f"SUITE 3 PASS (block-cut tree DP == brute force on {tested} trees: yes={yes_cnt}, no={no_cnt})")


# --- Part 4: Exact Fraction Geometry Verification ---
def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def on_segment(p, q, r):
    return (min(p[0], r[0]) <= q[0] <= max(p[0], r[0])
            and min(p[1], r[1]) <= q[1] <= max(p[1], r[1]))


def segments_intersect(p1, p2, q1, q2, proper_only=False):
    c1 = cross(p1, p2, q1)
    c2 = cross(p1, p2, q2)
    c3 = cross(q1, q2, p1)
    c4 = cross(q1, q2, p2)
    if proper_only:
        return (c1 * c2 < 0) and (c3 * c4 < 0)
    if c1 * c2 < 0 and c3 * c4 < 0:
        return True
    if c1 == 0 and on_segment(p1, q1, p2):
        return True
    if c2 == 0 and on_segment(p1, q2, p2):
        return True
    if c3 == 0 and on_segment(q1, p1, q2):
        return True
    if c4 == 0 and on_segment(q1, p2, q2):
        return True
    return False


def in_region_R(pts, u, v, tip, q):
    # Check q in R_D(u) where D = (u, v, tip):
    # same side of line(u, v) as NOT tip; same side of line(u, tip) as NOT v
    s1_tip = cross(pts[u], pts[v], pts[tip])
    s1_q = cross(pts[u], pts[v], pts[q])
    s2_v = cross(pts[u], pts[tip], pts[v])
    s2_q = cross(pts[u], pts[tip], pts[q])
    return (s1_tip * s1_q < 0) and (s2_v * s2_q < 0)


def check_general_position_and_planarity(pts, edges):
    vs = sorted(pts.keys())
    for a, b, c in combinations(vs, 3):
        assert cross(pts[a], pts[b], pts[c]) != 0, ("collinear", a, b, c)
    for (a, b), (c, d) in combinations(edges, 2):
        if len({a, b, c, d}) == 4:
            assert not segments_intersect(pts[a], pts[b], pts[c], pts[d]), ("cross", (a, b), (c, d))
        else:
            # Shared endpoint: checked via general position (cannot overlap!)
            pass


def ray_hits_outer(pts, edges, p, dx, dy):
    # Exact check that closed ray {p + t*(dx,dy) : t >= 0} misses ALL edges of graph!
    # Pick a huge bounding coordinate far beyond all vertices.
    M = max(max(abs(c[0]), abs(c[1])) for c in pts.values()) + 100
    far = (p[0] + dx * M, p[1] + dy * M)
    for a, b in edges:
        if segments_intersect(p, far, pts[a], pts[b], proper_only=False):
            return False
    return True


def check_all_nonedges_escape(pts, edges, witnesses):
    # witnesses maps (u,v) [u<v] -> list of candidate points p = (1-t)*pts[u] + t*pts[v] (0<t<1)
    # and ray directions (dx, dy) avoiding all edges.
    eset = {tuple(sorted(e)) for e in edges}
    vs = sorted(pts.keys())
    rays = [(Fraction(1), Fraction(0)), (Fraction(-1), Fraction(0)),
            (Fraction(0), Fraction(1)), (Fraction(0), Fraction(-1)),
            (Fraction(1), Fraction(1)), (Fraction(-1), Fraction(1)),
            (Fraction(1), Fraction(-1)), (Fraction(-1), Fraction(-1)),
            (Fraction(2), Fraction(1)), (Fraction(-2), Fraction(1)),
            (Fraction(2), Fraction(-1)), (Fraction(-2), Fraction(-1)),
            (Fraction(1), Fraction(2)), (Fraction(-1), Fraction(2)),
            (Fraction(1), Fraction(-2)), (Fraction(-1), Fraction(-2)),
            (Fraction(5), Fraction(1)), (Fraction(-5), Fraction(1)),
            (Fraction(5), Fraction(-1)), (Fraction(-5), Fraction(-1)),
            (Fraction(1), Fraction(5)), (Fraction(-1), Fraction(5)),
            (Fraction(1), Fraction(-5)), (Fraction(-1), Fraction(-5)),
            (Fraction(20), Fraction(1)), (Fraction(20), Fraction(-1)),
            (Fraction(-20), Fraction(1)), (Fraction(-20), Fraction(-1)),
            (Fraction(1), Fraction(20)), (Fraction(1), Fraction(-20)),
            (Fraction(-1), Fraction(20)), (Fraction(-1), Fraction(-20))]
    ts = [Fraction(k, 20) for k in range(1, 20)] + [Fraction(1, 100), Fraction(99, 100), Fraction(1, 500), Fraction(499, 500)]
    for u, v in combinations(vs, 2):
        if (u, v) in eset:
            continue
        ok = False
        custom = witnesses.get((u, v), [])
        for p, (dx, dy) in custom:
            if ray_hits_outer(pts, edges, p, dx, dy):
                ok = True
                break
        if not ok:
            pu, pv = pts[u], pts[v]
            for t in ts:
                p = (pu[0] + t * (pv[0] - pu[0]), pu[1] + t * (pv[1] - pu[1]))
                for dx, dy in rays:
                    if ray_hits_outer(pts, edges, p, dx, dy):
                        ok = True
                        break
                if ok:
                    break
        assert ok, f"non-edge {(u, v)} did not hit outer face via tested rays"


def frac_pt(x, y):
    return (Fraction(x), Fraction(y))


def suite_4_exact_geometry():
    # --- 4a: Case A (deg^- = 1, BOTH nodes K_4!) ---
    # v* = 0, u = 1, w1 = 2 (inner x1 = 3), w2 = 4 (inner x2 = 5)
    # eta/4 ~ 1/10 (slope 1/10); alpha1 ~ slope 1/15 for x1; w2 in R_{0,1,3}(0)
    pts_a = {
        0: (Fraction(0), Fraction(0)),
        1: (Fraction(1, 2), Fraction(0)),
        2: (Fraction(1, 2), Fraction(1, 20)),
        3: (Fraction(1, 3), Fraction(1, 45)),     # inside (0,1,2): slope 1/15
        4: (Fraction(-1, 10), Fraction(-1, 300)), # slope +1/30 < 1/15, x < 0 -> in R_{0,1,3}(0)
    }
    # Place inner vertex 5 strictly inside triangle (0, 1, 4) near vertex 4
    p0, p1, p4 = pts_a[0], pts_a[1], pts_a[4]
    pts_a[5] = (
        Fraction(1, 20) * p0[0] + Fraction(1, 20) * p1[0] + Fraction(9, 10) * p4[0],
        Fraction(1, 20) * p0[1] + Fraction(1, 20) * p1[1] + Fraction(9, 10) * p4[1],
    )
    # Verify 3 strictly inside (0, 1, 2)
    assert cross(pts_a[0], pts_a[1], pts_a[3]) > 0
    assert cross(pts_a[1], pts_a[2], pts_a[3]) > 0
    assert cross(pts_a[2], pts_a[0], pts_a[3]) > 0
    edges_a = sorted(set(list(combinations([0, 1, 2, 3], 2)) + list(combinations([0, 1, 4, 5], 2))))
    check_general_position_and_planarity(pts_a, edges_a)
    # B1 regression on Case A: verify centroid of Delta_2 lies OUTSIDE R_{D1}(0) and breaks OOR
    # (non-edge (3, 5_bad) crosses chord (0, 1) internally), while our x2 in int(Delta_2) cap R_{D1}(0)
    # satisfies BOTH W2 <= R_{D1}(0) AND symmetric W1 <= R_{D2}(0)!
    pts_a_bad = dict(pts_a)
    pts_a_bad[5] = (
        (p0[0] + p1[0] + p4[0]) * Fraction(1, 3),
        (p0[1] + p1[1] + p4[1]) * Fraction(1, 3),
    )
    assert not in_region_R(pts_a_bad, 0, 1, 3, 5)
    assert segments_intersect(pts_a_bad[3], pts_a_bad[5], pts_a_bad[0], pts_a_bad[1], proper_only=True)
    # Check condition (*) on ACTUAL inner faces (0,1,3) and (0,1,5) oriented toward 0!
    assert in_region_R(pts_a, 0, 1, 3, 4) and in_region_R(pts_a, 0, 1, 3, 5)
    assert in_region_R(pts_a, 0, 1, 5, 2) and in_region_R(pts_a, 0, 1, 5, 3)
    # Check inner angle at u = 1 is strictly < pi (ccw from u->w1 to u->w2 is < pi)
    assert cross(pts_a[4], pts_a[1], pts_a[2]) > 0
    assert cross((Fraction(0), Fraction(0)),
                 (pts_a[2][0] - pts_a[1][0], pts_a[2][1] - pts_a[1][1]),
                 (pts_a[4][0] - pts_a[1][0], pts_a[4][1] - pts_a[1][1])) > 0
    # Check all vertices in open unit disk
    for k, (px, py) in pts_a.items():
        assert px * px + py * py < 1
    check_all_nonedges_escape(pts_a, edges_a, {})

    # --- 4b: Case B (deg^- = 2, central K_3, both wings K_4!) ---
    # v* = 0, u1 = 1, u2 = 2 (D_0 = {0,1,2}), w1 = 3 (inner x1 = 4), w2 = 5 (inner x2 = 6)
    pts_b = {
        0: (Fraction(0), Fraction(0)),
        1: (Fraction(1, 2), Fraction(1, 20)),     # slope +1/10 in Q1
        2: (Fraction(-1, 2), Fraction(1, 20)),    # slope -1/10 in Q2
        3: (Fraction(1, 10), Fraction(-1, 70)),   # slope -1/7 in Q4 (|slope| 1/7 > 1/10 -> in R_{D0}(0)!)
        5: (Fraction(-1, 10), Fraction(-1, 75)),  # slope +1/7.5 in Q3 (|slope| 2/15 > 1/10 -> in R_{D0}(0)!)
    }
    pts_b[4] = (
        Fraction(1, 100) * pts_b[0][0] + Fraction(1, 100) * pts_b[1][0] + Fraction(98, 100) * pts_b[3][0],
        Fraction(1, 100) * pts_b[0][1] + Fraction(1, 100) * pts_b[1][1] + Fraction(98, 100) * pts_b[3][1],
    )
    pts_b[6] = (
        Fraction(1, 100) * pts_b[0][0] + Fraction(1, 100) * pts_b[2][0] + Fraction(98, 100) * pts_b[5][0],
        Fraction(1, 100) * pts_b[0][1] + Fraction(1, 100) * pts_b[2][1] + Fraction(98, 100) * pts_b[5][1],
    )
    edges_b = sorted(set(
        list(combinations([0, 1, 2], 2))
        + list(combinations([0, 1, 3, 4], 2))
        + list(combinations([0, 2, 5, 6], 2))
    ))
    check_general_position_and_planarity(pts_b, edges_b)
    # B1 regression on Case B: centroid of Delta_1 lies OUTSIDE R_{D0}(0) and non-edge (2, 4_bad) crosses (0, 1)!
    pts_b_bad = dict(pts_b)
    pts_b_bad[4] = (
        (pts_b[0][0] + pts_b[1][0] + pts_b[3][0]) * Fraction(1, 3),
        (pts_b[0][1] + pts_b[1][1] + pts_b[3][1]) * Fraction(1, 3),
    )
    assert not in_region_R(pts_b_bad, 0, 1, 2, 4)
    assert segments_intersect(pts_b_bad[2], pts_b_bad[4], pts_b_bad[0], pts_b_bad[1], proper_only=True)
    # Check condition (*) on e1=(0,1) and e2=(0,2) using ACTUAL inner faces (0,1,2) and (0,1,4)/(0,2,6)
    assert in_region_R(pts_b, 0, 1, 2, 3) and in_region_R(pts_b, 0, 1, 2, 4)
    assert in_region_R(pts_b, 0, 1, 4, 2)
    assert in_region_R(pts_b, 0, 2, 1, 5) and in_region_R(pts_b, 0, 2, 1, 6)
    assert in_region_R(pts_b, 0, 2, 6, 1)
    # Check inner angles at u1 and u2 strictly < pi!
    # At u1: ray u1->u2 = (-1, 0), ray u1->w1 = (-2/5, -9/140); ccw from u1->w1 to u1->u2 has cross > 0!
    assert cross(pts_b[1], pts_b[2], pts_b[3]) > 0
    # At u2: ccw from u2->w2 to u2->u1 has cross > 0!
    assert cross(pts_b[2], pts_b[5], pts_b[1]) > 0
    # Check sector bound: all vertices in B(0, 1) and strictly above slope -1/6 (outer sector > pi - 2*atan(1/6))
    for k, (px, py) in pts_b.items():
        assert px * px + py * py < 1
        if k != 0:
            assert py > -Fraction(1, 6) * abs(px)
    check_all_nonedges_escape(pts_b, edges_b, {})

    # --- 4c: Case C (deg^- = 0, K_3 + K_4 inside narrow wedge |y| < x/5) ---
    pts_c = {
        0: (Fraction(0), Fraction(0)),
        1: (Fraction(1, 2), Fraction(1, 20)),
        2: (Fraction(1, 2), Fraction(-1, 25)),
        3: (Fraction(3, 5), Fraction(7, 100)),  # attached across (1, 2) directed toward 1!
    }
    pts_c[4] = (
        Fraction(1, 100) * pts_c[1][0] + Fraction(1, 100) * pts_c[2][0] + Fraction(98, 100) * pts_c[3][0],
        Fraction(1, 100) * pts_c[1][1] + Fraction(1, 100) * pts_c[2][1] + Fraction(98, 100) * pts_c[3][1],
    )
    edges_c = sorted(set([(0, 1), (0, 2), (1, 2)] + list(combinations([1, 2, 3, 4], 2))))
    check_general_position_and_planarity(pts_c, edges_c)
    assert in_region_R(pts_c, 1, 2, 0, 3) and in_region_R(pts_c, 1, 2, 0, 4)
    for k, (px, py) in pts_c.items():
        assert px * px + py * py < 1
        if k != 0:
            assert px > 0 and abs(py) * 5 < px
    check_all_nonedges_escape(pts_c, edges_c, {})

    # --- 4d: Exact glued multi-block graph B_1 - v_1 - B_2 - v_2 - B_3 + pendant K_2 at v_1 ---
    # B_2 (root): diamond {v1=100, v2=101, a=102, b=103} (chord a-b, so deg^-(v1)=deg^-(v2)=0!)
    # B_1 (Case B, deg^-=2 at v1=100): attached pointing LEFT inside B_2's huge outer sector at v1!
    # P   (K_2 pendant at v1=100): pointing straight LEFT-UP inside B_2's outer sector at v1!
    # B_3 (Case B, deg^-=2 at v2=101): attached pointing RIGHT inside B_2's huge outer sector at v2!
    pts_g = {
        100: (Fraction(-1), Fraction(0)),
        101: (Fraction(1), Fraction(0)),
        102: (Fraction(0), Fraction(1, 2)),
        103: (Fraction(0), Fraction(1, 10)),
    }
    edges_g = [(100, 102), (100, 103), (101, 102), (101, 103), (102, 103)]
    # Place Case B rotated +90 deg (upper half-plane y>0 maps to left x<0) at v1=(-1,0) and -90 deg at v2=(1,0)
    def place_b(base_v, offset_id, rot_sign, scale):
        # rot_sign = +1: (x, y) -> (-y, x) [faces LEFT]; -1: (x, y) -> (y, -x) [faces RIGHT]
        bx, by = pts_g[base_v]
        vmap = {0: base_v}
        for k in (1, 2, 3, 4, 5, 6):
            nk = offset_id + k
            vmap[k] = nk
            px, py = pts_b[k]
            rx, ry = (-rot_sign * py, rot_sign * px)
            pts_g[nk] = (bx + scale * rx, by + scale * ry)
        for a, b in edges_b:
            e = (vmap[a], vmap[b])
            edges_g.append((e[0], e[1]) if e[0] < e[1] else (e[1], e[0]))
        # Check actual inner-face condition (*) preserved under similarity
        assert in_region_R(pts_g, vmap[0], vmap[1], vmap[2], vmap[3])
        assert in_region_R(pts_g, vmap[0], vmap[1], vmap[2], vmap[4])
        assert in_region_R(pts_g, vmap[0], vmap[2], vmap[1], vmap[5])
        assert in_region_R(pts_g, vmap[0], vmap[2], vmap[1], vmap[6])

    place_b(100, 200, +1, Fraction(1, 10))
    place_b(101, 300, -1, Fraction(1, 11))  # slightly different scale avoids accidental collinearity
    # Pendant K_2 at v1=100 in the large empty outer sector at v1 (B_1 occupies the left half-plane)
    pts_g[400] = (Fraction(-1) + Fraction(1, 37), Fraction(1, 13))
    edges_g.append((100, 400))
    edges_g = sorted(set(edges_g))
    check_general_position_and_planarity(pts_g, edges_g)
    # B2 regression: at cut vertex v1=100, verify pendant 400 (sibling block C_2 after C_1=B_1)
    # avoids ALL lines line(v1, a) (incl. opposite rays) and ALL lines line(a, b) through earlier
    # vertices (incl. sibling block B_1's vertices {201..206})!
    v_prev_at_v1 = [101, 102, 103, 201, 202, 203, 204, 205, 206]
    for a in v_prev_at_v1:
        assert cross(pts_g[100], pts_g[a], pts_g[400]) != 0
    for a, b in combinations(v_prev_at_v1, 2):
        assert cross(pts_g[a], pts_g[b], pts_g[400]) != 0
    # Also check chord (102, 103) of B_2 satisfies (*) oriented toward reflex vertex 103!
    assert in_region_R(pts_g, 103, 102, 100, 101)
    # Certify EVERY non-edge among all 17 vertices (136 pairs - 26 edges = 110 non-edges) hits outer face!
    check_all_nonedges_escape(pts_g, edges_g, {})
    print(f"SUITE 4 PASS (exact Fraction geometry: Cases A, B, C + B1/B2 regressions + glued {len(pts_g)}-vertex 4-block graph, 0 crossings, 0 collinear, all non-edges escape)")


# --- Part 5: Negative Witnesses Separating Conditions 1, 2, 3 + K_4 Inner-Face Proof ---
def suite_5_negative_witnesses():
    # 5a: K_4 with 4 pendant K_2 edges (passes Cond 1 & 3, FAILS Cond 2)
    b_k4_4p = [
        ({0, 1, 2, 3}, [("K4", (0, 1, 2, 3))], []),
        ({0, 4}, [], []),
        ({1, 5}, [], []),
        ({2, 6}, [], []),
        ({3, 7}, [], []),
    ]
    assert not dp_general_orient(b_k4_4p)

    # 5b: Two degree-3 K_4-forcing blocks sharing vertex 0!
    # Passes Cond 1 (each block inner-chordal), Cond 2 (0 is outer in both),
    # each block individually admits an OOO, YET FAILS Cond 3 (both force deg^-(0) >= 1)!
    n1, c1 = make_deg3_k4_forcing_block(0)
    n2, c2 = make_deg3_k4_forcing_block(10)
    # Identify vertex 10 with 0
    n2m = [(kd, tuple(0 if x == 10 else x for x in vs)) for kd, vs in n2]
    c2m = [(i, j, tuple(sorted((0 if u == 10 else u, 0 if v == 10 else v)))) for i, j, (u, v) in c2]
    assert dp_block_orient(n1, c1, set(), track_v=0) == (True, False, True)
    assert dp_block_orient(n2m, c2m, set(), track_v=0) == (True, False, True)
    b_two = [
        ({x for _, vs in n1 for x in vs}, n1, c1),
        ({x for _, vs in n2m for x in vs}, n2m, c2m),
    ]
    assert not dp_general_orient(b_two)
    assert not brute_general_orient(b_two)

    # 5c: Exact Fraction witness that for a K_4-node {a,b,c,x} with x inside (a,b,c),
    # trying to place w1 in R_{abx}(a) and w3 in R_{acx}(a) causes triangles (a,b,w1) and (a,c,w3) to overlap!
    # Equilateral-like K_4: a=(0,0), b=(1,-1), c=(1,1), x=(1/2, 0).
    # R_{abx}(a): angle in (3pi/4, pi). R_{acx}(a): angle in (pi, 5pi/4).
    # Any w1 in R_{abx}(a) has y(w1) > 0, x(w1) < 0, and -x(w1) > y(w1) -> lies in D_3?
    # Specifically, test w1=(-10, 1) and w3=(-10, -1): verify both lie in R_{abx}(a) / R_{acx}(a),
    # AND verify segment (w1, b) crosses segment (w3, c)!
    p = {
        "a": (Fraction(0), Fraction(0)),
        "b": (Fraction(1), Fraction(-1)),
        "c": (Fraction(1), Fraction(1)),
        "x": (Fraction(1, 2), Fraction(0)),
        "w1": (Fraction(-10), Fraction(1)),
        "w3": (Fraction(-10), Fraction(-1)),
    }
    assert in_region_R(p, "a", "b", "x", "w1")
    assert in_region_R(p, "a", "c", "x", "w3")
    assert segments_intersect(p["w1"], p["b"], p["w3"], p["c"], proper_only=True)
    # Also check the paper's outer-triangle shortcut fails: w1=(-2,-1) in R_{abc}(a) makes segment (w1, x) cross chord (a, b)!
    p["w1_bad"] = (Fraction(-2), Fraction(-1))
    assert in_region_R(p, "a", "b", "c", "w1_bad")
    assert not in_region_R(p, "a", "b", "x", "w1_bad")
    assert segments_intersect(p["w1_bad"], p["x"], p["a"], p["b"], proper_only=True)
    print("SUITE 5 PASS (Conditions 2 & 3 separation + K_4 inner-face non-overlap exact witness)")


def main():
    suite_1_i3_and_admissibility()
    suite_2_block_dp()
    suite_3_bctree_dp()
    suite_4_exact_geometry()
    suite_5_negative_witnesses()
    print("PASS")


if __name__ == "__main__":
    main()

