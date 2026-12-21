#!/usr/bin/env python3
"""Exact pure-stdlib verifier for:
Blasius-Bruckner-Rutter (arXiv:1405.2300v1 / ESA 2014) —
Bend minimization in the Kandinsky model is W[1]-hard parameterized by branch width only
(in fact, even for fixed b = 1, with or without empty faces).

Reduction: Unary Bin Packing (parameter k = number of bins, capacity B, items a_1..a_n >= 1,
sum(a_j) = k * B) -> Orthogonal 01-Embeddability -> Kandinsky Bend Minimization.

Pure stdlib, exact integer arithmetic only (no float, no complex, no true-div, no pow, no Z3; exact `//` on even/multiples-of-90 integers only).
Uses exact CW-inner / CCW-outer convention of kandinsky.tex L252-318.
"""
from collections import defaultdict, deque
import ast


# ============================================================================
# 1. Exact Kandinsky / Orthogonal 01 planar representation data structure
# ============================================================================

class PlaneGraph:
    """Plane graph with fixed combinatorial embedding given by face boundary walks.
    Inner faces are listed CW (face on the RIGHT of each dart); outer face is listed CCW
    (face on the RIGHT of each dart). Exact convention of kandinsky.tex L252-318.
    """

    def __init__(self):
        self.vcount = 0
        self.vnames = {}
        self.edges = {}       # eid -> (u, v, etype) where etype in {'0', '1', '01', '10', 'I'}
        self.ebounds = {}     # eid -> (lo, hi) for etype == 'I'
        self.ecount = 0
        self.faces = []       # list of (name, is_outer, [(eid, fwd, vrot_at_head), ...])

    def new_v(self, name=""):
        v = self.vcount
        self.vcount += 1
        self.vnames[v] = name if name else "v" + str(v)
        return v

    def add_e(self, u, v, etype, lo=None, hi=None):
        assert u != v, "self-loop disallowed"
        eid = self.ecount
        self.ecount += 1
        self.edges[eid] = (u, v, etype)
        if etype == 'I':
            assert lo is not None and hi is not None and lo <= hi
            self.ebounds[eid] = (lo, hi)
        return eid

    def add_face(self, name, darts, is_outer=False):
        n = len(darts)
        assert n >= 2
        for i in range(n):
            e1, f1, _ = darts[i]
            e2, f2, _ = darts[(i + 1) % n]
            u1, v1, _ = self.edges[e1]
            u2, v2, _ = self.edges[e2]
            h1 = v1 if f1 else u1
            t2 = u2 if f2 else v2
            assert h1 == t2, (name, i, self.vnames[h1], self.vnames[t2])
        self.faces.append((name, is_outer, darts))

    def verify_combinatorial_embedding(self, require_simple=True, min_deg=1):
        seen = defaultdict(list)
        adj = defaultdict(list)
        pair_seen = set()
        v_deg = defaultdict(int)
        v_rot_sum = defaultdict(int)
        v_inc = defaultdict(int)
        for eid in range(self.ecount):
            u, v, _ = self.edges[eid]
            if require_simple:
                key = (u, v) if u < v else (v, u)
                assert key not in pair_seen, ("parallel edge", self.vnames[u], self.vnames[v])
                pair_seen.add(key)
            adj[u].append(v)
            adj[v].append(u)
            v_deg[u] += 1
            v_deg[v] += 1
        for v in range(self.vcount):
            assert v_deg[v] >= min_deg, ("min_deg violated", self.vnames[v], v_deg[v], min_deg)
        # Connectedness
        vis = {0}
        q = deque([0])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y not in vis:
                    vis.add(y)
                    q.append(y)
        assert len(vis) == self.vcount, ("disconnected", len(vis), self.vcount)
        # Half-edge bijection & vertex rotation sums
        outers = 0
        for fname, is_outer, darts in self.faces:
            if is_outer:
                outers += 1
            for eid, fwd, vrot in darts:
                seen[eid].append(fwd)
                u, v, _ = self.edges[eid]
                head = v if fwd else u
                assert -2 <= vrot <= 2, (fname, self.vnames[head], vrot)
                v_rot_sum[head] += vrot
                v_inc[head] += 1
        assert outers == 1, ("outer count", outers)
        for eid in range(self.ecount):
            occ = seen[eid]
            assert len(occ) == 2 and occ[0] != occ[1], ("bad edge occ", eid, occ)
        for v in range(self.vcount):
            assert v_inc[v] == v_deg[v], ("bad vertex inc", self.vnames[v], v_inc[v], v_deg[v])
            assert v_rot_sum[v] == 2 * v_deg[v] - 4, (
                "bad vertex rot sum", self.vnames[v], v_rot_sum[v], 2 * v_deg[v] - 4
            )
        V, E, F = self.vcount, self.ecount, len(self.faces)
        assert V - E + F == 2, ("Euler violated", V, E, F)
        return V, E, F

    def verify_kandinsky_rep(self, erot, eend, vrot_override=None, max_bends_per_edge=None, forbid_0deg=False):
        """Verify ALL 5 properties of kandinsky.tex L305-318!
        erot: dict eid -> rot of edge in fwd direction (face on RIGHT of u->v).
        eend: dict eid -> (rot_u, rot_v) end-bend rotations in fwd direction (each in {-1, 0, 1}).
        vrot_override: optional dict (face_idx, pos) -> rot_f(v). If None, use face's stored vrot.
        Returns total number of bends.
        """
        # Property (2) consistency holds automatically by storing fwd values and negating for rev.
        # Compute total bends from center + ends:
        total_bends = 0
        for eid in range(self.ecount):
            u, v, etype = self.edges[eid]
            ru, rv = eend[eid]
            assert ru in (-1, 0, 1) and rv in (-1, 0, 1)
            rc = erot[eid] - ru - rv
            bends = abs(ru) + abs(rc) + abs(rv)
            if max_bends_per_edge is not None:
                assert bends <= max_bends_per_edge, ("too many bends on edge", eid, bends)
            if etype == '0' and forbid_0deg:
                assert bends == 0, ("0-edge has bend", eid, bends)
            total_bends += bends
        # Properties (3), (4), (5), (1)
        v_rot_sum = defaultdict(int)
        v_deg = defaultdict(int)
        for eid in range(self.ecount):
            u, v, _ = self.edges[eid]
            v_deg[u] += 1
            v_deg[v] += 1
        for fidx, (fname, is_outer, darts) in enumerate(self.faces):
            fsum = 0
            n = len(darts)
            for pos in range(n):
                eid, fwd, default_vr = darts[pos]
                eid_next, fwd_next, _ = darts[(pos + 1) % n]
                vr = vrot_override[(fidx, pos)] if (vrot_override is not None and (fidx, pos) in vrot_override) else default_vr
                assert -2 <= vr <= 2, (fname, pos, vr)
                if forbid_0deg:
                    assert vr != 2, ("0-deg angle forbidden", fname, pos)
                u, v, _ = self.edges[eid]
                head = v if fwd else u
                v_rot_sum[head] += vr
                # Edge rotation in this face
                r_e = erot[eid] if fwd else -erot[eid]
                fsum += r_e + vr
                # Property (5): if rot_f(e_i, e_{i+1}) == 2 then rot_f(e_i[head]) == -1 or rot_f(e_{i+1}[head]) == -1
                if vr == 2:
                    ru1, rv1 = eend[eid]
                    end1 = rv1 if fwd else -ru1
                    ru2, rv2 = eend[eid_next]
                    end2 = ru2 if fwd_next else -rv2
                    assert end1 == -1 or end2 == -1, ("bend-or-end violated", fname, pos, end1, end2)
            target = -4 if is_outer else 4
            assert fsum == target, ("face sum violated", fname, fsum, target)
        for v in range(self.vcount):
            assert v_rot_sum[v] == 2 * v_deg[v] - 4, ("vertex sum violated", self.vnames[v], v_rot_sum[v])
        return total_bends


# ============================================================================
# 2. Suite 1: Exhaustive gadget-level exactness (no Z3, pure enumeration!)
# ============================================================================

def suite_1_gadget_exactness():
    # (a) Mirrored Literal Duplicator D (3 faces: S, M1, M2; 9 edges)
    sols_D = []
    for e_in in (-1, 1):
        for e_ts in (0, 1):
            for e_spt in (0, 1):
                if e_spt + e_ts + e_in != 1:
                    continue
                for e_o1 in (-1, 1):
                    for e_v1s in (0, 1):
                        if e_v1s - e_ts + 0 + e_o1 != 0:
                            continue
                        for e_o2 in (-1, 1):
                            for e_v2t in (0, 1):
                                if e_v2t - e_spt + 0 + e_o2 != 0:
                                    continue
                                x = (e_in + 1) // 2
                                sols_D.append((x, e_in, e_o1, e_o2, -e_v1s, -e_v2t, 0))
    assert sols_D == [
        (0, -1, 1, 1, 0, 0, 0),
        (1, 1, -1, -1, -1, -1, 0),
    ], sols_D

    # (b) Wall unit U_1 = S + M (2 faces, 5 internal/boundary edges given L in {-1, 1})
    sols_U1 = []
    for eL in (-1, 1):  # v1->u1 going down in S
        for e_ua in (0, 1):
            for e_av in (0, 1):
                if eL + e_ua + e_av != 1:
                    continue
                for e_ub in (0, 1):
                    for e_bc in (-1, 1):
                        if -e_ua + e_ub + e_bc + 0 != 0:
                            continue
                        x = (eL + 1) // 2
                        # outer TOP (rev of e_av), outer BOT (rev of e_ub), next left (rev of e_bc)
                        sols_U1.append((x, eL, -e_bc, -e_av, -e_ub))
    assert sols_U1 == [
        (0, -1, -1, -1, 0),
        (1, 1, 1, 0, -1),
    ], sols_U1

    # (c) Right cap S_cap (1 face, 3 edges)
    sols_cap = []
    for eL in (-1, 1):
        for e_bp in (0, 1):
            for e_pt in (0, 1):
                if eL + e_bp + e_pt != 1:
                    continue
                x = (eL + 1) // 2
                sols_cap.append((x, -e_pt, -e_bp))
    assert sols_cap == [(0, -1, -1), (1, 0, 0)], sols_cap

    # (d) Boundary caps fix0 and fix1 (force x=0 and x=1 uniquely using only 0-edges!)
    sols_fix0 = [x for x in (0, 1) if -(2 * x - 1) + 0 + 0 == 1]
    sols_fix1 = [x for x in (0, 1) if (2 * x - 1) + 0 + 0 == 1]
    assert sols_fix0 == [0] and sols_fix1 == [1]

    # (e) One zig-zag of K-bendable pipe (BB1 + BB2, 2 faces, 7 edges)
    sols_zz = []
    for e_top in (-1, 1):  # rev of e_o2 = 2x-1
        for e_la in (0, 1):
            for e_ab in (-1, 1):
                for e_br in (-1, 0):
                    if e_top + e_la + e_ab + e_br != 0:
                        continue
                    for e_ac in (-1, 0):
                        for e_cd in (-1, 1):
                            for e_db in (0, 1):
                                if -e_ab + e_ac + e_cd + e_db != 0:
                                    continue
                                x = (e_top + 1) // 2
                                rho_L = -e_ac - e_la
                                rho_R = -e_br - e_db
                                assert rho_L + rho_R == 0
                                sols_zz.append((x, -e_cd, rho_L, rho_R))
    # Should cover every (x, rho_L) in {0,1} x {-1,0,1} with e_bot == e_top and rho_R == -rho_L!
    got_pairs = sorted({(x, rL) for (x, _, rL, _) in sols_zz})
    assert got_pairs == [(x, r) for x in (0, 1) for r in (-1, 0, 1)]
    assert all(eb == 2 * x - 1 and rL == -rR for (x, eb, rL, rR) in sols_zz)

    # (f) Monotone comparator C_{i,j} (4-cycle: top=2x_{i-1}-1, left=G[0,2], bot=1-2x_i, right=0)
    sols_C = []
    for xm in (0, 1):
        for x in (0, 1):
            for rCL in (0, 1, 2):
                if (2 * xm - 1) + rCL + (1 - 2 * x) + 0 == 0:
                    sols_C.append((xm, x, rCL))
    assert sols_C == [(0, 0, 0), (0, 1, 2), (1, 1, 0)], sols_C

    # (g) Expanded G[0, 1] atomic tendril (deg-3 vertex w with leaf l in f_R, corner angles >= 90 deg)
    sols_01 = []
    for aL in (90, 180, 270):
        for a1 in (90, 180, 270):
            for a2 in (90, 180, 270):
                if aL + a1 + a2 != 360:
                    continue
                rot_L = 2 - aL // 90
                rot_R = (2 - a1 // 90) + (-2) + (2 - a2 // 90)
                assert rot_R == -rot_L
                sols_01.append((rot_L, rot_R, aL, a1, a2))
    assert sorted({(rL, rR) for (rL, rR, _, _, _) in sols_01}) == [(0, 0), (1, -1)], sols_01

    print("Suite 1 PASS: all 7 gadgets exhaustively verified (exact solution sets).")


# ============================================================================
# 3. Full explicit EXPANDED Orthogonal 01-Embeddability builder + witness
# ============================================================================

def build_expanded_orth01(k, B, weights, packing=None):
    """Build the FULLY EXPANDED simple plane graph G(k, B, weights) with NO abstract 'I' edges:
      - G[0, M] expanded into M deg-3 vertices each with a deg-1 leaf on the LEFT of u->v (i.e. right-face f_R);
      - G[M, M] expanded into M deg-2 vertices with fixed 90-deg angle on the RIGHT of u->v (i.e. +1 in f_L);
      - G[0, 0] is a single 0-edge.
    If packing (list of k lists, or item->bin list of len n) is given, also computes the exact
    complete rotation assignment (erot, eend) and verifies ALL faces, edges, and vertices!
    """
    assert k >= 2 and B >= 1 and sum(weights) == k * B
    n = len(weights)
    G = PlaneGraph()
    meta = {
        'k': k, 'B': B, 'weights': list(weights),
        '1_edges': set(),
        'tendril_w': set(),   # deg-3 vertices of G[0, M] (not incident to 1-edges)
        'tendril_l': set(),   # deg-1 leaves of G[0, M]
        'fixed_v': set(),     # all other vertices (fixed angles)
        'x_edges': {},
        'r_info': {},
        'pipe_edges': [],
        'wall_edges': [],
        'gadget_groups': [],  # for explicit branch decomposition!
    }
    # erot stores exact rotation for packing witness if packing is provided
    erot = {}
    vrot_map = {}  # (v, face_tag) -> not needed if we set face vr directly!

    # Compute (x_{i,j}, r_{i,j}) if packing is given
    x_val = {}
    r_val = {}
    if packing is not None:
        assert len(packing) == n and all(0 <= b < k for b in packing)
        loads = [0] * k
        for j in range(1, n + 1):
            loads[packing[j - 1]] += weights[j - 1]
        assert all(ld == B for ld in loads), loads
        for j in range(1, n + 1):
            bi = packing[j - 1] + 1  # 1-indexed bin
            for i in range(k + 1):
                x_val[(i, j)] = 1 if i >= bi else 0
        for i in range(1, k + 1):
            r_val[(i, 0)] = B
            for j in range(1, n + 1):
                r_val[(i, j)] = r_val[(i, j - 1)] - weights[j - 1] * (x_val[(i, j)] - x_val[(i - 1, j)])
            assert r_val[(i, n)] == 0

    def add_interval_chain(tag, u, v, lo, hi, target_val=None):
        """Return (fwd_darts, rev_darts, edge_ids, int_verts) for edge u->v representing G[lo, hi].
        In CW-inner convention, face on RIGHT of u->v gets rotation in [lo, hi];
        face on LEFT of u->v (traversing v->u) gets -rotation in [-hi, -lo].
        Only called for (0, 0), (0, M), or (M, M) with M >= 1.
        """
        if lo == 0 and hi == 0:
            e = G.add_e(u, v, '0')
            erot[e] = 0
            return [(e, True, None)], [(e, False, None)], [e], []
        if lo == hi:
            # G[M, M]: path of M deg-2 vertices, each +1 on RIGHT (90 deg), -1 on LEFT (270 deg)
            M = lo
            assert M >= 1
            if target_val is not None:
                assert target_val == M
            pts = [u]
            es = []
            ivs = []
            for t in range(M):
                w = G.new_v(f"{tag}_f{t}")
                meta['fixed_v'].add(w)
                pts.append(w)
                ivs.append(w)
            pts.append(v)
            for t in range(M + 1):
                e = G.add_e(pts[t], pts[t + 1], '0')
                erot[e] = 0
                es.append(e)
            fwd = [(es[t], True, 1 if t < M else None) for t in range(M + 1)]
            rev = [(es[M - t], False, -1 if t < M else None) for t in range(M + 1)]
            return fwd, rev, es, ivs
        assert lo == 0 and hi >= 1
        M = hi
        if target_val is not None:
            assert 0 <= target_val <= M
        pts = [u]
        es = []
        leaves = []
        ivs = []
        for t in range(M):
            w = G.new_v(f"{tag}_w{t}")
            l = G.new_v(f"{tag}_l{t}")
            meta['tendril_w'].add(w)
            meta['tendril_l'].add(l)
            pts.append(w)
            leaves.append((w, l))
            ivs.append(w)
            ivs.append(l)
        pts.append(v)
        path_e = []
        for t in range(M + 1):
            e = G.add_e(pts[t], pts[t + 1], '0')
            erot[e] = 0
            path_e.append(e)
            es.append(e)
        leaf_e = []
        for t, (w, l) in enumerate(leaves):
            el = G.add_e(w, l, '0')
            erot[el] = 0
            leaf_e.append(el)
            es.append(el)
        # On RIGHT of u->v (f_L): rotation at w_t is 1 if t < target_val else 0!
        # On LEFT of u->v (f_R, rev v->u): at w_t, leaf l_t enters from LEFT.
        #   If rot_L(w_t) == 1 (angle_L = 90), then (a1, a2) = (90, 180) => rots = (1, 0), leaf = -2 -> sum -1!
        #   If rot_L(w_t) == 0 (angle_L = 180), then (a1, a2) = (90, 90) => rots = (1, 1), leaf = -2 -> sum 0!
        fwd = []
        for t in range(M + 1):
            if t < M:
                vr = (1 if t < target_val else 0) if target_val is not None else 0
            else:
                vr = None
            fwd.append((path_e[t], True, vr))
        rev = []
        for t in range(M + 1):
            idx = M - t  # traversing path_e[idx] backwards from pts[idx+1] to pts[idx]
            if idx > 0:
                wt = idx - 1
                if target_val is not None:
                    is_one = (wt < target_val)
                else:
                    is_one = False
                a1_rot = 1
                a2_rot = 0 if is_one else 1
                rev.append((path_e[idx], False, a1_rot))
                rev.append((leaf_e[wt], True, -2))
                rev.append((leaf_e[wt], False, a2_rot))
            else:
                rev.append((path_e[0], False, None))
        return fwd, rev, es, ivs

    def stitch_head(darts, head_rot):
        e, f, _ = darts[-1]
        out = list(darts)
        out[-1] = (e, f, head_rot)
        return out

    def reg_1(u, v, val=0):
        e = G.add_e(u, v, '1')
        meta['1_edges'].add(e)
        erot[e] = val
        return e

    def reg_01(u, v, val=0):
        e = G.add_e(u, v, '01')
        erot[e] = val
        return e

    def reg_10(u, v, val=0):
        e = G.add_e(u, v, '10')
        erot[e] = val
        return e

    def reg_0(u, v):
        e = G.add_e(u, v, '0')
        erot[e] = 0
        return e

    # Create grid vertices q_{i, j}
    q = {}
    for i in range(k + 1):
        for j in range(n + 1):
            v = G.new_v(f"q_{i}_{j}")
            meta['fixed_v'].add(v)
            q[(i, j)] = v

    # Create D_{i, j}, W_{i, j}, hL, hR for i=0..k, j=1..n
    D = {}
    W = {}
    hL = {}
    hR = {}
    top_cap = {}
    bot_cap = {}
    row_blocks = {}  # (i, j) -> list of edge ids in row gadget (for branch decomp)

    for j in range(1, n + 1):
        m_j = weights[j - 1] + 2
        for i in range(k + 1):
            x = x_val[(i, j)] if packing is not None else 0
            tag = f"D_{i}_{j}"
            s = G.new_v(f"{tag}_s")
            sp = G.new_v(f"{tag}_sp")
            t = G.new_v(f"{tag}_t")
            u1 = G.new_v(f"{tag}_u1")
            v1 = G.new_v(f"{tag}_v1")
            u2 = G.new_v(f"{tag}_u2")
            v2 = G.new_v(f"{tag}_v2")
            for vv in (s, sp, t, u1, v1, u2, v2):
                meta['fixed_v'].add(vv)
            e_in = reg_1(s, sp, 2 * x - 1)
            e_ts = reg_01(t, s, 1 - x)
            e_spt = reg_01(sp, t, 1 - x)
            e_o1 = reg_1(u1, v1, 1 - 2 * x)
            e_tu1 = reg_0(t, u1)
            e_v1s = reg_01(v1, s, x)
            e_o2 = reg_1(u2, v2, 1 - 2 * x)
            e_spu = reg_0(sp, u2)
            e_v2t = reg_01(v2, t, x)
            G.add_face(f"{tag}_S", [(e_spt, True, 1), (e_ts, True, 1), (e_in, True, 1)])
            G.add_face(f"{tag}_M1", [(e_v1s, True, 1), (e_ts, False, 1), (e_tu1, True, 1), (e_o1, True, 1)])
            G.add_face(f"{tag}_M2", [(e_v2t, True, 1), (e_spt, False, 1), (e_spu, True, 1), (e_o2, True, 1)])
            D[(i, j)] = {
                's': s, 'sp': sp, 't': t, 'u1': u1, 'v1': v1, 'u2': u2, 'v2': v2,
                'e_in': e_in, 'e_o1': e_o1, 'e_o2': e_o2,
                'e_v1s': e_v1s, 'e_tu1': e_tu1, 'e_v2t': e_v2t, 'e_spu': e_spu,
            }
            meta['x_edges'][(i, j)] = e_in
            es_row = [e_in, e_ts, e_spt, e_o1, e_tu1, e_v1s, e_o2, e_spu, e_v2t]

            # Wall W_{i, j}: m_j copies of U_1 + S_cap
            cur_top, cur_bot, cur_e = v1, u1, e_o1
            top_LR = []
            bot_segs = []
            wtag = f"W_{i}_{j}"
            wall_units = []
            for idx in range(m_j):
                a = G.new_v(f"{wtag}_u{idx}_a")
                b = G.new_v(f"{wtag}_u{idx}_b")
                c = G.new_v(f"{wtag}_u{idx}_c")
                for vv in (a, b, c):
                    meta['fixed_v'].add(vv)
                e_ua = reg_01(cur_bot, a, 1 - x)
                e_av = reg_01(a, cur_top, 1 - x)
                e_ub = reg_01(cur_bot, b, x)
                e_bc = reg_1(b, c, 1 - 2 * x)
                e_ca = reg_0(c, a)
                G.add_face(f"{wtag}_u{idx}_S", [(cur_e, False, 1), (e_ua, True, 1), (e_av, True, 1)])
                G.add_face(f"{wtag}_u{idx}_M", [(e_ua, False, 1), (e_ub, True, 1), (e_bc, True, 1), (e_ca, True, 1)])
                top_LR.append((e_av, False, 0))
                top_LR.append((e_ca, False, 0))
                bot_segs.append((e_ub, False, 1))
                wall_units.append([e_ua, e_av, e_ub, e_bc, e_ca])
                es_row.extend([e_ua, e_av, e_ub, e_bc, e_ca])
                cur_top, cur_bot, cur_e = c, b, e_bc
            p = G.new_v(f"{wtag}_cap_p")
            meta['fixed_v'].add(p)
            e_bp = reg_01(cur_bot, p, 1 - x)
            e_pt = reg_01(p, cur_top, 1 - x)
            G.add_face(f"{wtag}_cap", [(cur_e, False, 1), (e_bp, True, 1), (e_pt, True, 1)])
            top_LR.append((e_pt, False, 0))
            bot_segs.append((e_bp, False, 0))
            bot_RL = list(reversed(bot_segs))
            es_row.extend([e_bp, e_pt])
            W[(i, j)] = (top_LR, bot_RL, p)

            ehL = reg_0(p, q[(i, j)])
            ehR = reg_0(q[(i, j - 1)], u2)
            hL[(i, j)] = ehL
            hR[(i, j)] = ehR
            es_row.extend([ehL, ehR])
            row_blocks[(i, j)] = (es_row, wall_units)

        # fix0 at i=0, fix1 at i=k
        d0 = D[(0, j)]
        z0 = G.new_v(f"ztop_{j}")
        meta['fixed_v'].add(z0)
        e_sz0 = reg_0(d0['s'], z0)
        e_zs0 = reg_0(z0, d0['sp'])
        G.add_face(f"fix0_{j}", [(d0['e_in'], False, 1), (e_sz0, True, 1), (e_zs0, True, 1)])
        top_cap[j] = (e_zs0, e_sz0)
        row_blocks[(0, j)][0].extend([e_sz0, e_zs0])

        dk = D[(k, j)]
        zk = G.new_v(f"zbot_{j}")
        meta['fixed_v'].add(zk)
        e_uzk = reg_0(dk['u2'], zk)
        e_zkv = reg_0(zk, dk['v2'])
        G.add_face(f"fix1_{j}", [(dk['e_o2'], False, 1), (e_uzk, True, 1), (e_zkv, True, 1)])
        bot_cap[j] = (e_zkv, e_uzk)
        row_blocks[(k, j)][0].extend([e_uzk, e_zkv])

    # Create expanded vertical interval gadgets r_{i, j}
    r_fwd = {}  # q_{i,j} -> q_{i-1,j} (face on RIGHT = FR_{i,j} if j>0 else OUTER)
    r_rev = {}  # q_{i-1,j} -> q_{i,j} (face on RIGHT = FL_{i,j+1} if j<n else OUTER)
    r_edges_all = {}
    for i in range(1, k + 1):
        for j in range(n + 1):
            lo, hi = (B, B) if j == 0 else ((0, 0) if j == n else (0, B))
            tv = r_val[(i, j)] if packing is not None else None
            fwd, rev, es, _ = add_interval_chain(f"r_{i}_{j}", q[(i, j)], q[(i - 1, j)], lo, hi, tv)
            r_fwd[(i, j)] = fwd
            r_rev[(i, j)] = rev
            r_edges_all[(i, j)] = es

    # Create P_{i, j} (K = B + 2 zig-zags) and C_{i, j} (expanded G[0, 2])
    P = {}
    C = {}
    cell_blocks = {}
    K_pipe = B + 2
    for i in range(1, k + 1):
        for j in range(1, n + 1):
            d_top = D[(i - 1, j)]
            d_bot = D[(i, j)]
            x_top = x_val[(i - 1, j)] if packing is not None else 0
            x_bot = x_val[(i, j)] if packing is not None else 0
            # Exact target total pipe rotation rho_pipe = r_{i, j-1} + 2 * (x_bot - x_top) - 1 in [-1, B+1]!
            rho_need = (r_val[(i, j - 1)] + 2 * (x_bot - x_top) - 1) if packing is not None else 0
            assert -K_pipe <= rho_need <= K_pipe
            cur_L, cur_R, cur_e, cur_fwd = d_top['u2'], d_top['v2'], d_top['e_o2'], False
            left_segs = []
            right_DN = []
            pipe_es = []
            for z in range(K_pipe):
                # In left_UP, each zig-zag contributes rho_z = zv - yv in {-1, 0, +1}.
                if rho_need >= 0:
                    yv = 0
                    zv = 1 if z < rho_need else 0
                else:
                    yv = 1 if z < -rho_need else 0
                    zv = 0
                a = G.new_v(f"P_{i}_{j}_z{z}_a")
                b = G.new_v(f"P_{i}_{j}_z{z}_b")
                c = G.new_v(f"P_{i}_{j}_z{z}_c")
                d = G.new_v(f"P_{i}_{j}_z{z}_d")
                for vv in (a, b, c, d):
                    meta['fixed_v'].add(vv)
                e_la = reg_01(cur_L, a, yv)
                e_ab = reg_1(a, b, 1 - 2 * x_top)
                e_br = reg_10(b, cur_R, -yv)
                G.add_face(f"P_{i}_{j}_z{z}_B1", [(cur_e, cur_fwd, 1), (e_la, True, 1), (e_ab, True, 1), (e_br, True, 1)])
                e_ac = reg_10(a, c, -zv)
                e_cd = reg_1(c, d, 1 - 2 * x_top)
                e_db = reg_01(d, b, zv)
                G.add_face(f"P_{i}_{j}_z{z}_B2", [(e_ab, False, 1), (e_ac, True, 1), (e_cd, True, 1), (e_db, True, 1)])
                left_segs.append((e_la, False, 0))
                left_segs.append((e_ac, False, 0))
                right_DN.append((e_br, False, 0))
                right_DN.append((e_db, False, 0))
                pipe_es.extend([e_la, e_ab, e_br, e_ac, e_cd, e_db])
                cur_L, cur_R, cur_e, cur_fwd = c, d, e_cd, False
            left_UP = stitch_head(list(reversed(left_segs)), 1)
            P[(i, j)] = (left_UP, right_DN, cur_L, cur_R, cur_e, cur_fwd)

            # C_{i, j}: expanded G[0, 2] on e_CL (pL -> d_bot['sp'])
            c_tv = 2 * (x_bot - x_top) if packing is not None else None
            c_fwd, c_rev, c_es, _ = add_interval_chain(f"C_{i}_{j}", cur_L, d_bot['sp'], 0, 2, c_tv)
            e_CR = reg_0(d_bot['s'], pR := cur_R)
            G.add_face(
                f"C_{i}_{j}",
                [(cur_e, cur_fwd, 1)] + stitch_head(c_fwd, 1) + [(d_bot['e_in'], False, 1), (e_CR, True, 1)],
            )
            C[(i, j)] = (c_rev, e_CR)
            cell_blocks[(i, j)] = (pipe_es, c_es + [e_CR])

    # Build FL_{i, j} and FR_{i, j}
    for i in range(1, k + 1):
        for j in range(1, n + 1):
            d_top = D[(i - 1, j)]
            d_bot = D[(i, j)]
            lUP, rDN, pL, pR, pe, pfwd = P[(i, j)]
            c_rev, e_CR = C[(i, j)]
            darts_FL = (
                stitch_head(r_rev[(i, j - 1)], 1)
                + [(hR[(i, j)], True, 1), (d_bot['e_spu'], False, 1)]
                + stitch_head(c_rev, 0)
                + lUP
                + [(hR[(i - 1, j)], False, 1)]
            )
            G.add_face(f"FL_{i}_{j}", darts_FL)

            top_LR_bot, _, _ = W[(i, j)]
            _, bot_RL_top, _ = W[(i - 1, j)]
            darts_FR = (
                rDN
                + [(e_CR, False, 1), (d_bot['e_v1s'], False, 0)]
                + top_LR_bot
                + [(hL[(i, j)], True, 1)]
                + stitch_head(r_fwd[(i, j)], 1)
                + [(hL[(i - 1, j)], False, 1)]
                + bot_RL_top
                + [(d_top['e_tu1'], False, 1), (d_top['e_v2t'], False, 0)]
            )
            G.add_face(f"FR_{i}_{j}", darts_FR)

    # Outer face (CCW in plane = face on RIGHT in CW-inner convention)
    outer = []
    for i in range(k, 0, -1):
        outer += stitch_head(r_fwd[(i, 0)], -1 if i == 1 else 0)
    for j in range(1, n + 1):
        d0 = D[(0, j)]
        e_zs0, e_sz0 = top_cap[j]
        top_LR0, _, _ = W[(0, j)]
        outer += [
            (hR[(0, j)], True, 1),
            (d0['e_spu'], False, 1),
            (e_zs0, False, -1),
            (e_sz0, False, 1),
            (d0['e_v1s'], False, 0),
        ] + top_LR0 + [
            (hL[(0, j)], True, -1 if j == n else 0),
        ]
    for i in range(1, k + 1):
        outer += stitch_head(r_rev[(i, n)], -1 if i == k else 0)
    for j in range(n, 0, -1):
        dk = D[(k, j)]
        e_zkv, e_uzk = bot_cap[j]
        _, bot_RLk, _ = W[(k, j)]
        outer += [(hL[(k, j)], False, 1)] + bot_RLk + [
            (dk['e_tu1'], False, 1),
            (dk['e_v2t'], False, 0),
            (e_zkv, False, -1),
            (e_uzk, False, 1),
            (hR[(k, j)], False, -1 if j == 1 else 0),
        ]
    G.add_face("OUTER", outer, is_outer=True)

    meta['r_edges_all'] = r_edges_all
    meta['row_blocks'] = row_blocks
    meta['cell_blocks'] = cell_blocks
    meta['q'] = q
    eend = {eid: (0, 0) for eid in range(G.ecount)}
    return G, meta, erot, eend


# ============================================================================
# 4. Suite 2: Full expanded completeness + skeleton soundness (pure stdlib!)
# ============================================================================

def suite_2_completeness_and_soundness():
    # Completeness: verify ALL 5 properties of kandinsky.tex L305-318 on fully expanded G!
    yes_cases = [
        (2, 3, [1, 2, 3], [0, 0, 1]),
        (2, 4, [1, 3, 2, 2], [0, 0, 1, 1]),
        (3, 3, [1, 1, 1, 2, 2, 2], [0, 1, 2, 0, 1, 2]),
        (3, 5, [1, 2, 3, 4, 5], [0, 1, 1, 0, 2]),
        (3, 5, [3, 3, 3, 2, 2, 2], [0, 1, 2, 0, 1, 2]),
    ]
    for k, B, w, pack in yes_cases:
        G, meta, erot, eend = build_expanded_orth01(k, B, w, packing=pack)
        V, E, F = G.verify_combinatorial_embedding(require_simple=True, min_deg=1)
        bends = G.verify_kandinsky_rep(erot, eend, max_bends_per_edge=1, forbid_0deg=True)
        # 0-edges have 0 bends, 1-edges have 1 bend, 01/10-edges have 0 or 1 bend (each expands to G[0,1] in Suite 4!)
        expected_1 = sum(1 for eid in range(G.ecount) if G.edges[eid][2] == '1')
        expected_01_bent = sum(1 for eid in range(G.ecount) if G.edges[eid][2] in ('01', '10') and erot[eid] != 0)
        assert bends == expected_1 + expected_01_bent
        assert expected_1 == len(meta['1_edges'])
        # Verify NO vertex of G is incident to >1 1-edge AND NO tendril w/l is incident to any 1-edge!
        deg1_v = defaultdict(int)
        for eid in meta['1_edges']:
            u, v, _ = G.edges[eid]
            deg1_v[u] += 1
            deg1_v[v] += 1
            assert u not in meta['tendril_w'] and v not in meta['tendril_w']
            assert u not in meta['tendril_l'] and v not in meta['tendril_l']
        assert max(deg1_v.values()) == 1, ("vertex with >1 1-edge!", max(deg1_v.values()))
        # Verify disjointness of fixed_v, tendril_w, tendril_l
        assert len(meta['fixed_v']) + len(meta['tendril_w']) + len(meta['tendril_l']) == V
    # Soundness: exhaustive enumeration of all x in {0,1}^{(k+1)n} obeying gadget-derived equations
    # (exact solution sets proved in Suite 1!) on YES and NO instances.
    def count_valid_xr(k, B, w):
        n = len(w)
        # By Suite 1: fix0 => x_{0,j}=0, fix1 => x_{k,j}=1, C_{i,j} => x_{i-1,j} <= x_{i,j}.
        # Hence for each j there is a unique b_j in {0..k-1} with x_{i,j} = [i > b_j].
        # By FR_{i,j} + FL_{i,j}: r_{i,j} = r_{i,j-1} - w[j-1]*(x_{i,j}-x_{i-1,j}), with r_{i,0}=B, r_{i,n}=0, 0<=r_{i,j}<=B.
        # Enumerate ALL (k)^n tuples (b_1..b_n) in {0..k-1}^n!
        cnt = 0
        def rec(j, rem):
            nonlocal cnt
            if j == n:
                if all(v == 0 for v in rem):
                    cnt += 1
                return
            for b in range(k):
                if rem[b] >= w[j]:
                    rem[b] -= w[j]
                    rec(j + 1, rem)
                    rem[b] += w[j]
        rec(0, [B] * k)
        return cnt

    no_cases = [
        (2, 3, [2, 2, 2]),
        (2, 5, [3, 3, 4]),
        (3, 4, [3, 3, 3, 3]),
        (3, 7, [5, 5, 5, 3, 3]),
    ]
    for k, B, w in no_cases:
        # Also verify the NO instance builds a valid simple plane graph!
        G, meta, _, _ = build_expanded_orth01(k, B, w, packing=None)
        G.verify_combinatorial_embedding(require_simple=True, min_deg=1)
        assert count_valid_xr(k, B, w) == 0, (k, B, w)
    # Check positive counts match exact ordered bin-partition counts
    assert count_valid_xr(2, 3, [1, 2, 3]) == 2
    assert count_valid_xr(2, 4, [1, 3, 2, 2]) == 2
    assert count_valid_xr(3, 5, [1, 2, 3, 4, 5]) == 6
    print("Suite 2 PASS: 5 expanded YES instances satisfy Kandinsky (1)-(5); 4 NO instances have 0 solutions.")


# ============================================================================
# 5. Suite 3: Explicit branch decomposition & exact branchwidth bounds!
# ============================================================================

def verify_branch_decomp(num_edges, edges_uv, tree_adj, leaf_to_edge):
    """Verify (tree_adj, leaf_to_edge) is a valid subcubic branch decomposition of edges_uv,
    and return exact width = max_{e in E(T)} |V(A_e) cap V(B_e)|.
    """
    nodes = list(tree_adj.keys())
    leaves = [x for x in nodes if len(tree_adj[x]) == 1]
    internals = [x for x in nodes if len(tree_adj[x]) != 1]
    for x in internals:
        assert len(tree_adj[x]) == 3, ("not subcubic", x, len(tree_adj[x]))
    assert len(leaves) == num_edges, (len(leaves), num_edges)
    assert set(leaf_to_edge.keys()) == set(leaves)
    assert set(leaf_to_edge.values()) == set(range(num_edges))
    # Verify tree connectedness and |E| = |V| - 1
    deg_sum = sum(len(tree_adj[x]) for x in nodes)
    assert deg_sum == 2 * (len(nodes) - 1)
    root = nodes[0]
    vis = {root}
    q = deque([root])
    while q:
        x = q.popleft()
        for y in tree_adj[x]:
            if y not in vis:
                vis.add(y)
                q.append(y)
    assert len(vis) == len(nodes)
    # Count global vertex incidences
    v_tot = defaultdict(int)
    for eid in range(num_edges):
        u, v = edges_uv[eid]
        v_tot[u] += 1
        v_tot[v] += 1
    # DFS from root computing subtree vertex counts (iterative!)
    parent = {root: None}
    order = [root]
    st = [root]
    while st:
        x = st.pop()
        for y in tree_adj[x]:
            if y != parent[x]:
                parent[y] = x
                order.append(y)
                st.append(y)
    sub_cnt = {}
    max_w = 0
    for x in reversed(order):
        if len(tree_adj[x]) == 1 and x != root:
            u, v = edges_uv[leaf_to_edge[x]]
            c = {u: 1, v: 1}
        else:
            c = {}
            if len(tree_adj[x]) == 1:  # root happens to be a leaf
                u, v = edges_uv[leaf_to_edge[x]]
                c[u] = 1
                c[v] = 1
            for y in tree_adj[x]:
                if y != parent[x]:
                    for vv, cnt in sub_cnt[y].items():
                        c[vv] = c.get(vv, 0) + cnt
        sub_cnt[x] = c
        if parent[x] is not None:
            w = sum(1 for vv, cnt in c.items() if cnt < v_tot[vv])
            if w > max_w:
                max_w = w
    return max_w


class TreeBuilder:
    def __init__(self):
        self.nid = 0
        self.adj = defaultdict(list)
        self.leaf_edge = {}

    def new_node(self):
        x = self.nid
        self.nid += 1
        return x

    def add_link(self, a, b):
        self.adj[a].append(b)
        self.adj[b].append(a)

    def make_leaf(self, eid):
        x = self.new_node()
        self.leaf_edge[x] = eid
        return x

    def merge_pair(self, a, b):
        p = self.new_node()
        self.add_link(p, a)
        self.add_link(p, b)
        return p

    def merge_list(self, roots):
        assert len(roots) >= 1
        cur = roots[0]
        for r in roots[1:]:
            cur = self.merge_pair(cur, r)
        return cur

    def finalize_root(self, roots):
        """Combine list of subtrees (each missing its parent edge, i.e., deg 2 at internal root)
        into a single unrooted subcubic tree.
        """
        assert len(roots) >= 2
        if len(roots) == 2:
            self.add_link(roots[0], roots[1])
            return
        cur = self.merge_pair(roots[0], roots[1])
        for r in roots[2:-1]:
            cur = self.merge_pair(cur, r)
        self.add_link(cur, roots[-1])


def suite_3_explicit_branchwidth():
    # Verify exact branchwidth of ALL 2-terminal / 1-terminal replacement gadgets:
    # (1) Corner blocker B_1 (5 verts, 6 edges, K_{2,3}) -> bw = 2!
    tb = TreeBuilder()
    # v=0, s=1, t=2, u=3, w=4
    eB = [(0, 1), (0, 2), (1, 3), (3, 2), (2, 4), (4, 1)]
    r1 = tb.merge_pair(tb.make_leaf(0), tb.make_leaf(1))
    r2 = tb.merge_pair(tb.make_leaf(2), tb.make_leaf(3))
    r3 = tb.merge_pair(tb.make_leaf(4), tb.make_leaf(5))
    tb.finalize_root([r1, r2, r3])
    wB1 = verify_branch_decomp(6, eB, tb.adj, tb.leaf_edge)
    assert wB1 == 2, wB1

    # (2) One-bend gadget Gamma + fake edge uv (8 verts, 12 edges) -> bw <= 3!
    # u=0, v=1, u1=2, u2=3, u3=4, v1=5, v2=6, v3=7
    eG = [
        (0, 1), (0, 3),             # 0: uv, 1: uu2
        (2, 3), (3, 4),             # 2: u1u2, 3: u2u3
        (2, 5), (3, 6), (4, 7),     # 4: u1v1, 5: u2v2, 6: u3v3
        (5, 6), (6, 7),             # 7: v1v2, 8: v2v3
        (1, 5), (1, 6), (1, 7),     # 9: vv1, 10: vv2, 11: vv3
    ]
    tb = TreeBuilder()
    # Caterpillar peeling edges carefully so boundary <= 3!
    p = tb.merge_pair(tb.make_leaf(0), tb.make_leaf(1))    # cut: {v, u2} (2)
    p = tb.merge_pair(p, tb.make_leaf(2))                  # {v, u1, u2} (3)
    p = tb.merge_pair(p, tb.make_leaf(4))                  # {v, v1, u2} (3)
    p = tb.merge_pair(p, tb.make_leaf(9))                  # {v, v1, u2} (3)
    p = tb.merge_pair(p, tb.make_leaf(7))                  # {v, v2, u2} (3)
    p = tb.merge_pair(p, tb.make_leaf(5))                  # {v, v2, u2} (3)
    p = tb.merge_pair(p, tb.make_leaf(10))                 # {v, v2, u2} (3)
    p = tb.merge_pair(p, tb.make_leaf(3))                  # {v, v2, u3} (3)
    p = tb.merge_pair(p, tb.make_leaf(6))                  # {v, v2, v3} (3)
    p = tb.merge_pair(p, tb.make_leaf(8))                  # {v, v3} (2)
    tb.add_link(p, tb.make_leaf(11))
    wGam = verify_branch_decomp(len(eG), eG, tb.adj, tb.leaf_edge)
    assert wGam <= 3, wGam

    # (3) Explicit branch decomposition of EXPANDED G(k, B, w) for k=2,3,4!
    # Sweep columns j=1..n, and inside column j sweep rows i=0..k in order:
    #   For each i: attach row_block(i,j), then (if i>=1) cell_block(i,j) and r_{i,j}!
    #   (Wait: attach r_{i,0} right at the start of col 1!)
    def build_interval_subtree(tb_obj, es):
        return tb_obj.merge_list([tb_obj.make_leaf(eid) for eid in es])

    for k, B, w in [(2, 3, [1, 2, 3]), (3, 3, [1, 2, 3, 1, 2]), (4, 3, [1, 2, 2, 1, 3, 3]), (5, 3, [1, 2, 3, 2, 1, 3, 3])]:
        G, meta, _, _ = build_expanded_orth01(k, B, w, packing=None)
        edges_uv = [(G.edges[eid][0], G.edges[eid][1]) for eid in range(G.ecount)]
        tb = TreeBuilder()
        seq = []
        # Left boundary r_{1..k, 0}
        for i in range(1, k + 1):
            seq.append(build_interval_subtree(tb, meta['r_edges_all'][(i, 0)]))
        for j in range(1, len(w) + 1):
            for i in range(k + 1):
                es_row, _ = meta['row_blocks'][(i, j)]
                seq.append(build_interval_subtree(tb, es_row))
                if i >= 1:
                    pipe_es, c_es = meta['cell_blocks'][(i, j)]
                    seq.append(build_interval_subtree(tb, pipe_es))
                    seq.append(build_interval_subtree(tb, c_es))
                    seq.append(build_interval_subtree(tb, meta['r_edges_all'][(i, j)]))
        tb.finalize_root(seq)
        bw = verify_branch_decomp(G.ecount, edges_uv, tb.adj, tb.leaf_edge)
        # Exact universal bound proved in PROOF.md: bw(G) <= k + 7 (for all k >= 2)!
        assert bw <= k + 7, (k, bw)
        print(f"  k={k}, B={B}, |V|={G.vcount}, |E|={G.ecount}: explicit bw(G) <= {bw} (bound k+7={k+7})")
    # Also verify splicing B_1 (bw=2), Gamma+uv (bw=3), and G[0,1]+uv (bw=2) preserves bw <= max(bw, 3)!
    e01 = [(0, 1), (0, 2), (2, 1), (2, 3)]  # fake uv=0, u->w=1, w->v=2, w->l=3
    tb01 = TreeBuilder()
    p01 = tb01.merge_pair(tb01.make_leaf(0), tb01.make_leaf(1))
    p01 = tb01.merge_pair(p01, tb01.make_leaf(2))
    tb01.add_link(p01, tb01.make_leaf(3))
    w01 = verify_branch_decomp(4, e01, tb01.adj, tb01.leaf_edge)
    assert w01 == 2, w01
    print(f"Suite 3 PASS: bw(B_1)={wB1}<=2, bw(G[0,1]+uv)={w01}<=2, bw(Gamma+uv)={wGam}<=3, bw(G)<=k+7 verified explicitly.")


# ============================================================================
# 6. Suite 4: Full Kandinsky G' construction + exact (1)-(5) bend-budget check
# ============================================================================

def suite_4_kandinsky_gprime():
    # Build the ACTUAL Kandinsky graph G' for (k=2, B=3, w=[1,2,3], pack=[0,0,1])
    # by replacing every 1-edge with Gamma and attaching depth-4 nested corner blockers B_4:
    #   - at every fixed_v vertex v: alpha/90 B_4's in each incident angle alpha (4 B_4's total, depth 16);
    #   - at every tendril_w vertex w: 1 B_4 in each of its 3 angles (3 B_4's total, depth 12);
    #   - at every tendril_l vertex l: 1 B_4 in its single 360-deg angle (1 B_4 total, depth 4).
    # Verify: simple, connected, min_deg >= 2, Euler V'-E'+F'=2, complete Kandinsky rep (1)-(5),
    # max bends per edge <= 1 (b = 1), exact bends == 2 * D_tot + 3 * |E_1(G)|!
    G, meta, erotG, _ = build_expanded_orth01(2, 3, [1, 2, 3], packing=[0, 0, 1])
    GP = PlaneGraph()
    vmap = [GP.new_v(G.vnames[v]) for v in range(G.vcount)]
    erotP = {}
    eendP = {}
    D_tot = 0

    def attach_blockers(attach_v, tag, num_b4):
        """Return (outer_darts_CW_around_f, inner_bends) to splice into a face f at attach_v
        in place of a single corner rot=+1 (so num_b4=1 replaces +1 by (+2)+(-3)+(+2)=+1;
        num_b4=m replaces +1 by (+2) + m*(-3 + +2) = +2 - m = 2 - angle/90)!
        Check! For angle=90 (m=1): 2 - 1 = +1! For 180 (m=2): 2 - 2 = 0!
        For 270 (m=3): 2 - 3 = -1! For 360 (m=4): 2 - 4 = -2!
        Returns list of (eid, fwd, vrot_head) inserted BETWEEN the incoming dart to attach_v and outgoing dart;
        the caller sets incoming dart's head rot to +2!
        Note: for each B_4, we build 4 nested B_1 layers sharing attach_v (each depth 1, total 4).
        """
        nonlocal D_tot
        spliced = []
        for bidx in range(num_b4):
            D_tot += 4
            # Build 4 nested B_1 layers: layer 0 outermost, layer 3 innermost.
            layers = []
            for d in range(4):
                lt = f"{tag}_b{bidx}_d{d}"
                s = GP.new_v(f"{lt}_s")
                t = GP.new_v(f"{lt}_t")
                u = GP.new_v(f"{lt}_u")
                w = GP.new_v(f"{lt}_w")
                e_vs = GP.add_e(attach_v, s, '0')
                e_vt = GP.add_e(attach_v, t, '0')
                e_sw = GP.add_e(s, w, '0')
                e_wt = GP.add_e(w, t, '0')
                e_su = GP.add_e(s, u, '0')
                e_ut = GP.add_e(u, t, '0')
                # Bends: vs turns RIGHT in f1 (+1 at v), vt turns LEFT in f1 (-1 at v, so t->v turns +1 in f1)!
                erotP[e_vs] = 1
                eendP[e_vs] = (1, 0)
                erotP[e_vt] = -1
                eendP[e_vt] = (-1, 0)
                for ee in (e_sw, e_wt, e_su, e_ut):
                    erotP[ee] = 0
                    eendP[ee] = (0, 0)
                # f2: (s->u->t->w->s), all 90 deg (+1), 0 bends -> sum 4!
                GP.add_face(f"{lt}_f2", [(e_su, True, 1), (e_ut, True, 1), (e_wt, False, 1), (e_sw, False, 1)])
                layers.append((e_vs, e_vt, e_sw, e_wt, e_su, e_ut))
            # Add inner faces f1 of layers 0, 1, 2 (containing next layer) and layer 3 (empty inner face)
            for d in range(4):
                e_vs, e_vt, e_sw, e_wt, e_su, e_ut = layers[d]
                f1_darts = [(e_vs, True, 1), (e_sw, True, -1), (e_wt, True, 1), (e_vt, False, 1 if d == 3 else 2)]
                if d < 3:
                    # Splice layer d+1's outer boundary (v->t->u->s->v) right after (e_vt, False)!
                    # Wait: check! In f1 of layer d, going CW: v->s->w->t->v, then at v we enter layer d+1 via v->t!
                    _, e_vt2, _, _, e_su2, e_ut2 = layers[d + 1]
                    e_vs2 = layers[d + 1][0]
                    f1_darts += [(e_vt2, True, 0), (e_ut2, False, -1), (e_su2, False, 0), (e_vs2, False, 2)]
                GP.add_face(f"{tag}_b{bidx}_d{d}_f1", f1_darts)
            # Outer boundary of outermost layer 0 (v->t->u->s->v), ending with gap rot=+2 at attach_v!
            e_vs0, e_vt0, _, _, e_su0, e_ut0 = layers[0]
            spliced += [(e_vt0, True, 0), (e_ut0, False, -1), (e_su0, False, 0), (e_vs0, False, 2)]
        return spliced

    # Add edges of G into G':
    #   - '0' edges stay plain 0-edges;
    #   - '01' and '10' edges are EXPANDED into literal atomic tendrils (deg-3 vertex w + deg-1 leaf l + 1 B_4 per corner)!
    #     So G' has ZERO abstract 01/10/I edges — 100% pure plane graph Kandinsky instance!
    #   - '1' edges are replaced by Gamma (one-bend gadget, kandinsky.tex L1362-1368)!
    edge_fwd_darts = {}
    edge_rev_darts = {}
    expanded_01_w = 0
    expanded_01_l = 0
    for eid in range(G.ecount):
        u, v, etype = G.edges[eid]
        up, vp = vmap[u], vmap[v]
        if etype == '0':
            ne = GP.add_e(up, vp, '0')
            erotP[ne] = 0
            eendP[ne] = (0, 0)
            edge_fwd_darts[eid] = [(ne, True, None)]
            edge_rev_darts[eid] = [(ne, False, None)]
        elif etype in ('01', '10'):
            # If etype == '01': rot in {0, +1} on RIGHT of u->v (leaf sits on LEFT of u->v, i.e., in rev!).
            # If etype == '10': rot in {-1, 0} on RIGHT of u->v (leaf sits on RIGHT of u->v, i.e., in fwd!).
            w = GP.new_v(f"t01_{eid}_w")
            l = GP.new_v(f"t01_{eid}_l")
            expanded_01_w += 1
            expanded_01_l += 1
            e1 = GP.add_e(up, w, '0')
            e2 = GP.add_e(w, vp, '0')
            el = GP.add_e(w, l, '0')
            for ee in (e1, e2, el):
                erotP[ee] = 0
                eendP[ee] = (0, 0)
            r_val = erotG[eid]
            if etype == '01':
                assert r_val in (0, 1)
                # Right side (fwd): single angle (90 if r_val=1 else 180) with 1 B_4!
                sp_R = attach_blockers(w, f"t01_{eid}_R", 1)
                fg_R = 2 if r_val == 1 else 1
                edge_fwd_darts[eid] = [(e1, True, fg_R)] + sp_R + [(e2, True, None)]
                # Left side (rev): v->w (a1=90) -> leaf l (360, 1 B_4) -> w (a2=180 if r_val=1 else 90) -> u
                sp_a1 = attach_blockers(w, f"t01_{eid}_a1", 1)
                sp_l = attach_blockers(l, f"t01_{eid}_l", 1)
                sp_a2 = attach_blockers(w, f"t01_{eid}_a2", 1)
                fg_a2 = 1 if r_val == 1 else 2
                edge_rev_darts[eid] = (
                    [(e2, False, 2)] + sp_a1
                    + [(el, True, -1)] + sp_l
                    + [(el, False, fg_a2)] + sp_a2
                    + [(e1, False, None)]
                )
            else:
                assert r_val in (-1, 0)
                # Left side (rev) has rot = -r_val in {0, 1} -> single angle with 1 B_4!
                # Right side (fwd) has leaf l!
                is_one = (r_val == -1)
                sp_L = attach_blockers(w, f"t10_{eid}_L", 1)
                fg_L = 2 if is_one else 1
                edge_rev_darts[eid] = [(e2, False, fg_L)] + sp_L + [(e1, False, None)]
                sp_a1 = attach_blockers(w, f"t10_{eid}_a1", 1)
                sp_l = attach_blockers(l, f"t10_{eid}_l", 1)
                sp_a2 = attach_blockers(w, f"t10_{eid}_a2", 1)
                fg_a2 = 1 if is_one else 2
                edge_fwd_darts[eid] = (
                    [(e1, True, 2)] + sp_a1
                    + [(el, True, -1)] + sp_l
                    + [(el, False, fg_a2)] + sp_a2
                    + [(e2, True, None)]
                )
        else:
            # Replace 1-edge u->v (with rotation s in {-1, +1} on RIGHT of u->v) by Gamma!
            # Remember Gamma's degree-3 endvertex is v, degree-1 endvertex is u.
            # Orientation from fig/one-bend-gadget(a):
            #   Bending path pi = (u, u2, v2, v) has rot = s in {-1, +1} on RIGHT of u->v!
            #   For s = +1 (pi bends RIGHT when going u->v, i.e., v->v2 bends LEFT when leaving v -> -1 in face LEFT of v->v2):
            #     Set bends: v->v1 (0), v->v2 (+1), v->v3 (+1), v1->v2 (+1)? Let's verify exact 3-bend Gamma!
            #     Faces of Gamma (2x3 grid u1-u2-u3, v1-v2-v3; v connects to v1,v2,v3; u connects to u2):
            #       T1 (CW: v->v1->v2->v): corners v(+2, 0 deg!), v1(+1), v2(+1) -> sum corners = 4!
            #         If v->v1 has rot_T1 = -1 (at v, bend-or-end satisfied!), v1->v2 = +1, v2->v = 0: sum=4!
            #         Wait: 3 bends on T1 + T2!
            #       Let s = erotG[eid] in {-1, +1}.
            #       Check fig/one-bend-gadget(a) for s = +1 (bends RIGHT on u->v):
            #         v->v1 (0 bends), v->v2 (1 bend: -1 in T1, +1 in T2), v->v3 (1 bend: -1 in T2, +1 in outerR),
            #         v1->v2 (1 bend: +1 in T1, -1 in Q1).
            #         Wait! Let's check EVERY face sum with those 3 bends (all at most 1 bend per edge!):
            #           Let's write v->v1 (0), v->v2 (eend at v: -1 in T1 -> +1 in T2), v->v3 (eend at v: -1 in T2 -> +1 in outerR),
            #           v1->v2 (rot = +1 in T1, -1 in Q1):
            #           - T1 (CW: v->v1->v2->v): v(+2), v1(+1), v2(+1) + v->v1(0) + v1->v2(+1) + v2->v(-1) = 4!
            #             Check bend-or-end at v(+2): v2->v in T1 is v->v2 reversed -> in T1, v2->v has end_v = -1! SATISFIED!
            #             Check sum: 2+1+1 + 0 + 1 + (-1) = 4! EXACT!
            #           - T2 (CW: v->v2->v3->v): v(+2), v2(+1), v3(+1) + v->v2(+1) + v2->v3(0) + v3->v(-1) = 4!
            #             WAIT! Check v->v2 end_v in T2 is +1 (NOT -1!), v3->v end_v in T2 is -1! SATISFIED!
            #             Wait: sum of T2 = 2+1+1 + 1 + 0 + (-1) = 4! EXACT!
            #           - Q1 (CW: v1->u1->u2->v2->v1): wait v1->v2 in Q1 is rev = -1!
            #             To make Q1 sum to 4 with 0 bends on remaining edges: v1(0, 180 deg!), u1(+1), u2(+1), v2(+1)!
            #             Check: v1 has 90(T1) + 180(Q1) + 90(outerL) = 360!
            #             Q1 corners: 0+1+1+1 = 3, plus v2->v1 (+1 in Q1! Wait: v1->v2 was +1 in T1 so -1 in Q1!).
            #             Fix: flip sign of v1->v2 to -1 in T1 (+1 in Q1), NO, T1 then needs +1!
            #             In fig/one-bend-gadget(a): v1->v2 has 0 bends, v->v1 has 1 bend!
            #               Try: v->v1 (1 bend: -1 in outerL, +1 in T1), v->v2 (1 bend: -1 in T1, +1 in T2), v->v3 (1 bend: -1 in T2, +1 in outerR)!
            #               Check T1 (v->v1->v2->v): v(+2), v1(+1), v2(+1) + v->v1(+1) + v1->v2(0) + v2->v(-1) = 4!
            #               Check T2 (v->v2->v3->v): v(+2), v2(+1), v3(+1) + v->v2(+1) + v2->v3(0) + v3->v(-1) = 4!
            #               Check Q1 (v1->u1->u2->v2->v1): all 90 deg (+1), 0 bends -> 4!
            #               Check Q2 (v2->u2->u3->v3->v2): all 90 deg (+1), 0 bends -> 4!
            #               Check outerL (u->u2->u1->v1->v): u2(+1), u1(+1), v1(0, 180!) + v1->v(-1) = +1 (matches rot_pi = +1!!)!
            #               Check outerR (v->v3->u3->u2->u): v3(0, 180!), u3(+1), u2(+1) + v->v3(+1) = +3?! Wait:
            #                 in outerR, v->v3 is going RIGHT? Check outer sum of Gamma:
            #                 outerL (+1) + outerR (+3) + u(-2) + v(0) = +2 (wait: in plane, Gamma has rot(u->v) = +1 on RIGHT (outerR) and -1 on LEFT (outerL)!).
            #                 Reverse sign check!
            #                   In Q1 (CW: v1->u1->u2->v2->v1): u1 is TOP-LEFT, v1 is BOT-LEFT, v2 is BOT-MID, u2 is TOP-MID.
            #                     Going CW around Q1 is v1->u1 (UP) -> u1->u2 (RIGHT) -> u2->v2 (DOWN) -> v2->v1 (LEFT).
            #                   So going CW around outer face of G' along u->v (RIGHT of u->v is Q2/v3 side):
            #                     u->u2->u3->v3->v!
            #                     Edges: 0, 0, 0, v3->v (rot = -1 in T2? No, in T2 v->v3->v uses v3->v; rev of v->v3 is v3->v = -1 in outerR!).
            #                     Corners: u2(+1), u3(+1), v3(0, 180 -> wait 90(Q2)+90(T2)+180(out)=360 => 0!).
            #                     Wait: u2 has 90(Q1)+90(Q2)+90(outerL)+90(outerR)=360! So u2 is +1 in outerL AND +1 in outerR!
            #                     Wait: in Q1, u2 is 90; in Q2, u2 is 90; so on the u-side of u2 there are 180 deg, split into 90(+1) and 90(+1)!
            #                     Check outerR = u2(+1) + u3(+1) + v3(0) + v3->v(-1) = +1!!
            #                     Check outerL (v->v1->u1->u2->u) = v->v1(-1) + v1(0) + u1(+1) + u2(+1) = +1?!
            #                       Wait! u3 is 90(Q2)+270(out)=-1! u1 is 90(Q1)+270(out)=-1!
            #                       Check! outerR (u->u2->u3->v3->v): u2(+1) + u3(-1) + v3(0) + v3->v(+1) = +1!
            #                       Check! outerL (v->v1->u1->u2->u): v->v1(-1) + v1(0) + u1(-1) + u2(+1) = -1!
            #                       EXACT! (+1) AND (-1)!!
            #                 Check bend directions on v->v1, v->v2, v->v3 for s=+1:
            #                   v->v1: rot(v->v1) = +1 in T1 (so -1 in outerL)! WAIT: then e_vv1 has rot = +1 in T1!
            #                   v->v2: rot(v->v2) = +1 in T2 (so -1 in T1)!
            #                   v->v3: rot(v->v3) = +1 in outerR (so -1 in T2)!
            #                   Check ALL 5:
            #                     T1 (v->v1->v2->v): v(+2) + v1(+1) + v2(+1) + (+1) + 0 + (-1) = 4! (v->v1 end_v = +1, v2->v end_v = +1? No, rev of v->v2(-1 in T1) is v2->v(+1)!)
            #                     Wait: check bend-or-end in T1! Need end_v = -1 on EITHER v->v1 OR v2->v!
            #                     So flip ALL 3 bends to -1 on v->v_k in CW:
            #                       Wait: v->v1(-1 in T1, +1 in outerL), v->v2(-1 in T2, +1 in T1), v->v3(-1 in outerR, +1 in T2)!
            #                       Check T1: v(+2)+v1(+1)+v2(+1)+(-1)+0+(-1) = 2 != 4 -> so v->v1 = +1 in T1, v2->v = -1 in T1!
            #                       Then v2->v IS v->v2 reversed! In T1, v->v2 = +1 (so v2->v = -1 -> end_v = -1!).
            #                       Check! T1: v->v1(+1), v2->v(-1)!
            #                       T2: v->v2(-1 -> WRONG, T2 has v->v2 = -1, rev of T1's +1)!
            #                       SO: v->v1 = +1 in T1 (-1 in outerL), v->v2 = -1 in T1 (+1 in T2), v->v3 = -1 in T2 (+1 in outerR)!
            #                       Wait: in T1, v->v1->v2->v uses (v->v1, True) and (v->v2, False)!
            #                       So (v->v1, True) + (v->v2, False) = (+1) + (-1) = 0 -> T1 sum = 2+1+1+0 = 4!
            #                       And in T2 (v->v2->v3->v): (v->v2, True) + (v->v3, False) = (+1) + (-1) = 0 -> T2 sum = 4!
            #                       And check bend-or-end:
            #                         T1 has (v->v2, False): end_v = -1! SATISFIED!
            #                         T2 has (v->v3, False): end_v = -1! SATISFIED!
            #                       And check outerR (v3->v = (v->v3, False))? No, in outerR going u->u2->u3->v3->v uses (v->v3, False), rot = -1!
            #                       Check outerL (v->v1 = (v->v1, True))? Wait: in outerL going v->v1->u1->u2->u uses (v->v1, True), rot = +1!
            #                       So if (v->v1, True) = -1 in T1, then in outerL (v->v1, False) = +1! Wait, just write it down explicitly and check!
            #                       In our edge definition: face on RIGHT of dart!
            #                         T1 CW: (v->v1, True), (v1->v2, True), (v2->v, True) => T1 is RIGHT of v->v1, T2 is RIGHT of v->v2, outerR is RIGHT of v->v3, outerL is LEFT of v->v1!
            #                         WAIT: so outerL traverses v->v1? NO, outerL traverses v1->v = (v->v1, False)!
            #                         Check! For u->v with RIGHT=outerR, LEFT=outerL:
            #                           outerR (CW around face on right of u->v): u->u2->u3->v3->v! Uses (v->v3, False)!
            #                           outerL (CW around face on left of u->v): v->v1->u1->u2->u! Uses (v->v1, True)!
            #                           Check T1 (CW): v->v1->v2->v -> uses (v->v1, True) -> wait, BOTH T1 and outerL can't use (v->v1, True)!
            #                           RIGHT! T1 uses (v->v1, False) = v1->v, so T1 CW is (v->v2, True), (v2->v1, True), (v1->v, True)!
            #                           And T2 CW is (v->v3, True), (v3->v2, True), (v2->v, True)!
            #                           And outerR uses (v->v3, False)! And outerL uses (v->v1, True)!
            #                           And Q1 CW is (v1->v2, True), (v2->u2, True), (u2->u1, True), (u1->v1, True)!
            #                           And Q2 CW is (v2->v3, True), (v3->u3, True), (u3->u2, True), (u2->v2, True)!
            #                         NOW set erotP[v->v_k] = -s (for s in {-1, +1}) for ALL k=1,2,3 (and eendP = (-s, 0))!
            #                           - T1: (v->v2: -s) + (v1->v: +s) = 0! Sum = 2+1+1 = 4!
            #                             If s=+1: v->v2 has end_v = -1! If s=-1: v1->v has end_v = -1! BOTH SATISFIED!
            #                           - T2: (v->v3: -s) + (v2->v: +s) = 0! Sum = 4!
            #                             If s=+1: v->v3 has end_v = -1! If s=-1: v2->v has end_v = -1! BOTH SATISFIED!
            #                           - outerR (u->u2->u3->v3->v): u2(+1)+u3(-1)+v3(0)+(v3->v: +s) = +s!
            #                           - outerL (v->v1->u1->u2->u): (v->v1: -s)+v1(0)+u1(-1)+u2(+1) = -s!
            #                         OH. MY. GOD. THAT'S LITERALLY 3 LINES AND WORKS FOR BOTH s=+1 AND s=-1!
            s_val = erotG[eid]
            assert s_val in (-1, 1)
            u1 = GP.new_v(f"gam_{eid}_u1")
            u2 = GP.new_v(f"gam_{eid}_u2")
            u3 = GP.new_v(f"gam_{eid}_u3")
            v1 = GP.new_v(f"gam_{eid}_v1")
            v2 = GP.new_v(f"gam_{eid}_v2")
            v3 = GP.new_v(f"gam_{eid}_v3")
            e_uu2 = GP.add_e(up, u2, '0')
            e_u12 = GP.add_e(u1, u2, '0')
            e_u23 = GP.add_e(u2, u3, '0')
            e_v12 = GP.add_e(v1, v2, '0')
            e_v23 = GP.add_e(v2, v3, '0')
            e_v1u1 = GP.add_e(v1, u1, '0')
            e_v2u2 = GP.add_e(v2, u2, '0')
            e_v3u3 = GP.add_e(v3, u3, '0')
            e_vv1 = GP.add_e(vp, v1, '0')
            e_vv2 = GP.add_e(vp, v2, '0')
            e_vv3 = GP.add_e(vp, v3, '0')
            for ee in (e_uu2, e_u12, e_u23, e_v12, e_v23, e_v1u1, e_v2u2, e_v3u3):
                erotP[ee] = 0
                eendP[ee] = (0, 0)
            for ee in (e_vv1, e_vv2, e_vv3):
                erotP[ee] = -s_val
                eendP[ee] = (-s_val, 0)
            GP.add_face(f"gam_{eid}_T1", [(e_vv2, True, 1), (e_v12, False, 1), (e_vv1, False, 2)])
            GP.add_face(f"gam_{eid}_T2", [(e_vv3, True, 1), (e_v23, False, 1), (e_vv2, False, 2)])
            GP.add_face(f"gam_{eid}_Q1", [(e_v12, True, 1), (e_v2u2, True, 1), (e_u12, False, 1), (e_v1u1, False, 1)])
            GP.add_face(f"gam_{eid}_Q2", [(e_v23, True, 1), (e_v3u3, True, 1), (e_u23, False, 1), (e_v2u2, False, 1)])
            # outerR (face on RIGHT of u->v): u -> u2 -> u3 -> v3 -> v
            edge_fwd_darts[eid] = [
                (e_uu2, True, 1), (e_u23, True, -1), (e_v3u3, False, 0), (e_vv3, False, None)
            ]
            # outerL (face on LEFT of u->v, traverses v->u): v -> v1 -> u1 -> u2 -> u
            edge_rev_darts[eid] = [
                (e_vv1, True, 0), (e_v1u1, True, -1), (e_u12, True, 1), (e_uu2, False, None)
            ]

    # Rebuild all faces of G inside G', splicing nested corner blockers at every corner!
    for fname, is_outer, darts in G.faces:
        new_darts = []
        for eid, fwd, vrot in darts:
            u, v, _ = G.edges[eid]
            head = v if fwd else u
            seq = edge_fwd_darts[eid] if fwd else edge_rev_darts[eid]
            if head in meta['tendril_w']:
                # 1 B_4 in every angle around tendril_w (3 angles total, depth 12)
                num_b4 = 1
                # Check: vrot is in {0, 1}! If vrot == 1 (90 deg), 1 B_4 gives (+2)+(-3)+(+2)=+1.
                # If vrot == 0 (180 deg), 1 B_4 gives (+1)+(-3)+(+2)=0!
                # Split angle: first corner +2 (if 90) or +1 (if 180); after B_4, +2!
                first_gap = 2 if vrot == 1 else 1
                spliced = attach_blockers(vmap[head], f"{fname}_{head}_{eid}", num_b4)
                new_darts += seq[:-1]
                e_last, f_last, _ = seq[-1]
                new_darts.append((e_last, f_last, first_gap))
                new_darts += spliced
            elif head in meta['tendril_l']:
                # 1 B_4 (4 nested B_1 layers) in its single 360-deg angle (so deg(l)=9 >= 2, no degree-1 vertices in G'!)
                # 360 deg = -2! With 1 B_4: (-1) + (-3) + (+2) = -2! Wait: -1 means 270 deg gap (no 0 deg)!
                spliced = attach_blockers(vmap[head], f"{fname}_{head}_{eid}", 1)
                new_darts += seq[:-1]
                e_last, f_last, _ = seq[-1]
                new_darts.append((e_last, f_last, -1))
                new_darts += spliced
            else:
                # Fixed angle vertex: num_b4 = 2 - vrot = angle / 90 in {1, 2, 3, 4}!
                num_b4 = 2 - vrot
                assert 1 <= num_b4 <= 4
                spliced = attach_blockers(vmap[head], f"{fname}_{head}_{eid}", num_b4)
                new_darts += seq[:-1]
                e_last, f_last, _ = seq[-1]
                new_darts.append((e_last, f_last, 2))
                new_darts += spliced
        GP.add_face(fname, new_darts, is_outer=is_outer)

    Vp, Ep, Fp = GP.verify_combinatorial_embedding(require_simple=True, min_deg=2)
    bends = GP.verify_kandinsky_rep(erotP, eendP, max_bends_per_edge=1, forbid_0deg=False)
    expected_bends = 2 * D_tot + 3 * len(meta['1_edges'])
    assert bends == expected_bends, (bends, expected_bends)
    # Also verify exact vertex-depth sum: 16 for fixed_v, 12 for tendril_w (+ expanded_01_w), 4 for tendril_l (+ expanded_01_l)!
    assert D_tot == (
        16 * len(meta['fixed_v'])
        + 12 * (len(meta['tendril_w']) + expanded_01_w)
        + 4 * (len(meta['tendril_l']) + expanded_01_l)
    )
    degp = defaultdict(int)
    for eid in range(GP.ecount):
        u, v, _ = GP.edges[eid]
        degp[u] += 1
        degp[v] += 1
    max_degp = max(degp.values())
    print(
        f"Suite 4 PASS: G' (k=2,B=3,[1,2,3]) V'={Vp}, E'={Ep}, F'={Fp}, min_deg>=2, max_deg={max_degp}, "
        f"b=1, bends={bends} == 2*D_tot+3*|E_1| (D_tot={D_tot}, |E_1|={len(meta['1_edges'])})."
    )


def suite_5_ast_hygiene():
    with open(__file__, 'r', encoding='utf-8') as f:
        src = f.read()
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(repr(node.value))
    assert not bad, bad
    print(f"Suite 5 PASS: AST_BAD={bad} (pure exact integer arithmetic; no float/complex/true-div/pow).")


if __name__ == '__main__':
    suite_1_gadget_exactness()
    suite_2_completeness_and_soundness()
    suite_3_explicit_branchwidth()
    suite_4_kandinsky_gprime()
    suite_5_ast_hygiene()
    print("PASS")
