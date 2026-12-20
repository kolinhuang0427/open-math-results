#!/usr/bin/env python3
"""
Exact zero-float verifier for cicalese-1412.2559-veccon-r3:
Polynomial-time algorithm for VecCon (and FreeVecCon) with max requirement <= 3.

Verifies (zero floating point anywhere):
[1] Mixed Cut Theorem (deleting p vertices + q edges with p+q <= 2 leaves every
    3-connected graph connected) on K4, K5, K33, prism, W4, W5.
[2] Exactness of 2-pole transition identities (ser_in, par_in) vs direct BFS.
[3] Full SPQR-decomposed weighted-option FreeVecCon (r <= 3) on arbitrary
    2-connected graphs (incl. K4, K5, K33, prism, W4 with subdivisions/diamonds
    and 120 random 2-connected graphs) vs brute force, including runtime assertions
    of Pole-Irrelevance and ok=2 == ok=3 for k_in >= 1.
[4] Full end-to-end general-graph FreeVecCon/VecCon (r <= 3) via the completely
    self-contained Block-Cut Tree DP + Weighted SPQR DP on random disconnected,
    multi-block, bridge-containing, cut-vertex-rich graphs (both unrestricted
    r(v) <= 3 and Boros et al. r(v) <= min(3, d_G(v))), vs brute force.
[5] 5-cycle of K4-e diamonds (n=15, non-trivial C5 circular-arc forced sets, opt=3).

Prints PASS or FAIL.
"""

import random
from itertools import combinations

INF_COST = 10**9


# =====================================================================
# 1. Exact Menger / Cut Feasibility Checkers (zero float)
# =====================================================================

def connected_components(verts, adj, banned=()):
    banned_set = set(banned)
    seen = set(banned_set)
    comps = []
    for v in verts:
        if v not in seen:
            seen.add(v)
            q = [v]
            idx = 0
            while idx < len(q):
                u = q[idx]
                idx += 1
                for w in adj[u]:
                    if w in verts and w not in seen:
                        seen.add(w)
                        q.append(w)
            comps.append(frozenset(q))
    return comps


def is_2connected(verts, adj):
    if len(verts) < 3:
        return False
    if len(connected_components(verts, adj)) != 1:
        return False
    return all(len(connected_components(verts, adj, (v,))) == 1 for v in verts)


def is_3connected(verts, adj):
    if len(verts) < 4 or not is_2connected(verts, adj):
        return False
    return all(len(connected_components(verts, adj, (a, b))) == 1 for a, b in combinations(verts, 2))


def kappa_star(verts, adj, v, W):
    """Exact max size of a v-W fan of paths of length >= 1 (disjoint outside v)."""
    targets = {u for u in W if u != v and u in verts}
    if not targets:
        return 0
    INF = len(verts) + 5
    SRC = ("SRC", 0)
    SNK = ("SNK", 0)
    cap = {}

    def add_edge(a, b, c):
        cap.setdefault(a, {})
        cap.setdefault(b, {})
        cap[a][b] = cap[a].get(b, 0) + c
        cap[b].setdefault(a, 0)

    for x in verts:
        if x == v:
            add_edge(SRC, (x, 1), INF)
        else:
            add_edge((x, 0), (x, 1), 1)
        if x in targets:
            add_edge((x, 1), SNK, INF)
        for y in adj[x]:
            if y in verts and y != v:
                add_edge((x, 1), (y, 0), INF)

    flow = 0
    while True:
        parent = {SRC: None}
        q = [SRC]
        idx = 0
        while idx < len(q) and SNK not in parent:
            u = q[idx]
            idx += 1
            for w, c in cap[u].items():
                if c > 0 and w not in parent:
                    parent[w] = u
                    q.append(w)
        if SNK not in parent:
            break
        bn = INF
        cur = SNK
        while cur != SRC:
            p = parent[cur]
            if cap[p][cur] < bn:
                bn = cap[p][cur]
            cur = p
        cur = SNK
        while cur != SRC:
            p = parent[cur]
            cap[p][cur] -= bn
            cap[cur][p] += bn
            cur = p
        flow += bn
    return flow


def kappa_v_to_set(verts, adj, v, U):
    return (1 if v in U else 0) + kappa_star(verts, adj, v, U)


def is_free_veccon_feasible(verts, adj, F, r, S):
    """Exact check: every v in V minus S has kappa_G(v, S u F) >= r(v)."""
    T = set(S) | set(F)
    return all(kappa_v_to_set(verts, adj, v, T) >= r[v] for v in verts if v not in S)


def is_feasible_2conn_cut(verts, adj, r, T):
    Tset = set(T)
    vlist = list(verts)
    for v in vlist:
        if r[v] > 0 and v in Tset and len(Tset) < r[v]:
            return False
    for sz in (0, 1, 2):
        for C in combinations(vlist, sz):
            for c in connected_components(verts, adj, C):
                if max(r[v] for v in c) > sz and not (c & Tset):
                    return False
    return True


def brute_free_veccon(verts, adj, F, r):
    # Note: S subset V (in FreeVecCon, a vertex in F may optionally be placed in S
    # at cost 1 to waive its own requirement r(v), though for |V|>=3 and r<=3 this is
    # only ever relevant when |S u F| <= 2 or on a K_2 block).
    vlist = sorted(verts)
    for k in range(len(vlist) + 1):
        for S in combinations(vlist, k):
            if is_free_veccon_feasible(verts, adj, F, r, set(S)):
                return k, set(S)
    raise AssertionError("No feasible set found")


# =====================================================================
# 2. Direct 2-Pole Signature Definition
# =====================================================================

Q_INFO = (0, 1, 1, 0, 0, 0)
INF_ALL = [
    (k, sa, sb, ca, cb, pab)
    for k in (0, 1, 2, 3)
    for sa in (0, 1)
    for sb in (0, 1)
    for ca in (0, 1)
    for cb in (0, 1)
    for pab in (0, 1)
    if (not (k == 0 and (sa == 0 or sb == 0)))
    and (not (ca and not sa))
    and (not (cb and not sb))
    and (not (pab and k < 3))
]
assert len(INF_ALL) == 40


def info_2pole_direct(verts, adj_sub, a, b, T_in):
    I = verts - {a, b}
    k = min(3, len(T_in))
    cut_a = cut_b = sep_a = sep_b = pab = 0
    for y in I:
        target = T_in - {y}
        seen = {a}
        q = [a]
        idx = 0
        while idx < len(q):
            x = q[idx]; idx += 1
            for w in adj_sub[x]:
                if w != y and w not in seen:
                    seen.add(w); q.append(w)
        if b not in seen and not (target & seen):
            cut_a = 1
        seen = {b}
        q = [b]
        idx = 0
        while idx < len(q):
            x = q[idx]; idx += 1
            for w in adj_sub[x]:
                if w != y and w not in seen:
                    seen.add(w); q.append(w)
        if a not in seen and not (target & seen):
            cut_b = 1
        seen = {a}
        q = [a]
        idx = 0
        while idx < len(q):
            x = q[idx]; idx += 1
            for w in adj_sub[x]:
                if w != y and w != b and w not in seen:
                    seen.add(w); q.append(w)
        if not (target & seen):
            sep_a = 1
        seen = {b}
        q = [b]
        idx = 0
        while idx < len(q):
            x = q[idx]; idx += 1
            for w in adj_sub[x]:
                if w != y and w != a and w not in seen:
                    seen.add(w); q.append(w)
        if not (target & seen):
            sep_b = 1
    if k == 0:
        sep_a = sep_b = 1
    if k == 3:
        for y1, y2 in combinations(sorted(I), 2):
            target = T_in - {y1, y2}
            seen = {a}
            q = [a]
            idx = 0
            hit = False
            while idx < len(q):
                x = q[idx]; idx += 1
                if x in target:
                    hit = True; break
                for w in adj_sub[x]:
                    if w != y1 and w != y2 and w not in seen:
                        seen.add(w); q.append(w)
            if hit:
                continue
            if b not in seen:
                seen_b = {b}
                qb = [b]
                idx = 0
                while idx < len(qb):
                    x = qb[idx]; idx += 1
                    if x in target:
                        hit = True; break
                    for w in adj_sub[x]:
                        if w != y1 and w != y2 and w not in seen_b:
                            seen_b.add(w); qb.append(w)
                if hit:
                    continue
            pab = 1
            break
    return (k, sep_a, sep_b, cut_a, cut_b, pab)


# =====================================================================
# 3. Elementary Polynomial-Time SPQR Decomposition (2-connected simple)
# =====================================================================

def _skeleton_adj(vset, elist):
    a = {v: set() for v in vset}
    for x, y, _ in elist:
        a[x].add(y)
        a[y].add(x)
    return a


def _build_split_tree(verts, edges):
    nodes = {}
    vid_counter = [1]
    nid_counter = [0]

    def new_nid():
        x = nid_counter[0]; nid_counter[0] += 1; return x

    def new_vid():
        x = vid_counter[0]; vid_counter[0] += 1; return x

    def decompose(vset, elist):
        by_pair = {}
        for u, v, vid in elist:
            by_pair.setdefault((min(u, v), max(u, v)), []).append((u, v, vid))
        if len(by_pair) == 1 and len(elist) >= 3:
            nodes[new_nid()] = ("P", set(vset), list(elist))
            return
        if len(elist) == 3 and len(vset) == 3 and len(by_pair) == 3:
            nodes[new_nid()] = ("S", set(vset), list(elist))
            return
        for (a, b), plist in by_pair.items():
            if len(plist) >= 2 and len(elist) - len(plist) >= 1:
                vid = new_vid()
                nodes[new_nid()] = ("P", {a, b}, list(plist) + [(a, b, vid)])
                rem = [e for e in elist if (min(e[0], e[1]), max(e[0], e[1])) != (a, b)] + [(a, b, vid)]
                decompose({x for e in rem for x in e[:2]}, rem)
                return
        adj = _skeleton_adj(vset, elist)
        for a, b in combinations(sorted(vset), 2):
            comps = connected_components(vset, adj, (a, b))
            if len(comps) == 1:
                continue
            v_to_grp = {x: gi for gi, c in enumerate(comps) for x in c}
            groups = [[] for _ in comps]
            ab_edges = []
            for e in elist:
                x, y, _ = e
                if (x == a and y == b) or (x == b and y == a):
                    ab_edges.append(e)
                elif x in v_to_grp:
                    groups[v_to_grp[x]].append(e)
                else:
                    groups[v_to_grp[y]].append(e)
            nonempty = [g for g in groups if g]
            if len(nonempty) >= 2:
                if len(nonempty) == 2 and not ab_edges:
                    g1, g2 = nonempty
                    if len(g1) >= 2 and len(g2) >= 2:
                        vid = new_vid()
                        g1 = g1 + [(a, b, vid)]
                        g2 = g2 + [(a, b, vid)]
                        decompose({x for e in g1 for x in e[:2]}, g1)
                        decompose({x for e in g2 for x in e[:2]}, g2)
                        return
                else:
                    g1 = nonempty[0]
                    rest = [e for g in nonempty[1:] for e in g] + ab_edges
                    vid = new_vid()
                    g1 = g1 + [(a, b, vid)]
                    rest = rest + [(a, b, vid)]
                    decompose({x for e in g1 for x in e[:2]}, g1)
                    decompose({x for e in rest for x in e[:2]}, rest)
                    return
        assert len(vset) >= 4
        nodes[new_nid()] = ("R", set(vset), list(elist))

    decompose(set(verts), [(x, y, None) for x, y in edges])

    while True:
        vid_map = {}
        for nid, (_, _, elist) in nodes.items():
            for e in elist:
                if e[2] is not None:
                    vid_map.setdefault(e[2], []).append(nid)
        merged = False
        for vid, nids in vid_map.items():
            if len(nids) != 2:
                continue
            n1, n2 = nids
            k1, v1, e1 = nodes[n1]
            k2, v2, e2 = nodes[n2]
            if k1 == k2 and k1 in ("S", "P"):
                nodes[n1] = (k1, v1 | v2, [e for e in e1 if e[2] != vid] + [e for e in e2 if e[2] != vid])
                del nodes[n2]
                merged = True
                break
        if not merged:
            break
    return nodes


def build_spqr_rooted(verts, adj, forced_pole=None):
    """Build rooted SPQR tree ("P", ra, rb, [body, ("Q", ra, rb)]).
    If forced_pole is given, chooses a root edge (ra, rb) with ra == forced_pole!
    """
    edges = [(u, v) for u in sorted(verts) for v in sorted(adj[u]) if u < v and v in verts]
    nodes = _build_split_tree(verts, edges)
    vid_map = {}
    root_nid = root_edge = None
    for nid, (_, _, elist) in nodes.items():
        for idx, (x, y, vid) in enumerate(elist):
            if vid is not None:
                vid_map.setdefault(vid, []).append((nid, x, y))
            elif root_nid is None and (forced_pole is None or x == forced_pole or y == forced_pole):
                root_nid = nid
                if forced_pole is not None and y == forced_pole:
                    root_edge = (y, x, idx)
                else:
                    root_edge = (x, y, idx)
    assert root_nid is not None and root_edge is not None
    ra, rb, ridx = root_edge

    def reorient(node, a, b):
        if node[0] == "Q":
            return ("Q", a, b)
        if node[0] == "P":
            if node[1] == a and node[2] == b:
                return node
            return ("P", a, b, [reorient(c, a, b) for c in node[3]])
        if node[0] == "S":
            if node[1][0] == a and node[1][-1] == b:
                return node
            vs = list(reversed(node[1]))
            chs = [reorient(c, vs[j], vs[j + 1]) for j, c in enumerate(reversed(node[2]))]
            return ("S", vs, chs)
        if node[0] == "R":
            if node[1] == a and node[2] == b:
                return node
            return ("R", a, b, node[3], node[4])
        raise ValueError(node[0])

    def orient(nid, pa, pb, pvid, peidx=None):
        kind, vset, elist = nodes[nid]
        children = []
        for idx, (x, y, vid) in enumerate(elist):
            if (peidx is not None and idx == peidx) or (pvid is not None and vid == pvid):
                continue
            if vid is None:
                children.append(((x, y), ("Q", x, y)))
            else:
                onid = [t[0] for t in vid_map[vid] if t[0] != nid][0]
                children.append(((x, y), orient(onid, x, y, vid, None)))
        if kind == "P":
            return ("P", pa, pb, [c for _, c in children])
        if kind == "S":
            adj_c = {}
            for ci, ((x, y), _) in enumerate(children):
                adj_c.setdefault(x, []).append((y, ci))
                adj_c.setdefault(y, []).append((x, ci))
            vs = [pa]
            ordered = []
            used = set()
            cur = pa
            while cur != pb:
                y, ci = [(y, ci) for y, ci in adj_c[cur] if ci not in used][0]
                used.add(ci)
                _, c = children[ci]
                vs.append(y)
                ordered.append(reorient(c, cur, y))
                cur = y
            return ("S", vs, ordered)
        assert is_3connected(vset, _skeleton_adj(vset, elist))
        return ("R", pa, pb, sorted(vset), children)

    return ("P", ra, rb, [orient(root_nid, ra, rb, None, ridx), ("Q", ra, rb)])


# =====================================================================
# 4. Weighted-Option SPQR DP (for arbitrary vertex costs w0, w1, r_eff)
# =====================================================================

def ser_in(inf1, in_m, inf2):
    k1, sa1, sb1, ca1, cb1, p1 = inf1
    k2, sa2, sb2, ca2, cb2, p2 = inf2
    k = min(3, k1 + in_m + k2)
    ca = 1 if (k1 == 0 or ca1) else 0
    cb = 1 if (k2 == 0 or cb2) else 0
    sa = 1 if (k1 == 0 or ca1 or (k1 == 1 and in_m == 0 and k2 == 0)) else 0
    sb = 1 if (k2 == 0 or cb2 or (k2 == 1 and in_m == 0 and k1 == 0)) else 0
    pab = 0
    if k == 3:
        if (p1 and in_m == 0 and k2 == 0) or \
           (p2 and in_m == 0 and k1 == 0) or \
           (sa1 and k2 == 0) or \
           (sb2 and k1 == 0) or \
           (ca1 and cb2):
            pab = 1
    return (k, sa, sb, ca, cb, pab)


def par_in(inf1, inf2):
    k1, sa1, sb1, ca1, cb1, p1 = inf1
    k2, sa2, sb2, ca2, cb2, p2 = inf2
    k = min(3, k1 + k2)
    sa = 1 if ((sa1 and k2 == 0) or (sa2 and k1 == 0)) else 0
    sb = 1 if ((sb1 and k2 == 0) or (sb2 and k1 == 0)) else 0
    pab = 1 if (k == 3 and ((p1 and k2 == 0) or (p2 and k1 == 0))) else 0
    return (k, sa, sb, 0, 0, pab)


def flip(inf):
    k, sa, sb, ca, cb, pab = inf
    return (k, sb, sa, cb, ca, pab)


def ser_out_1(in_a, in_m, in_b, inf1, inf2, out_inf):
    return ser_in(out_inf, in_b, flip(inf2))


def ser_out_2(in_a, in_m, in_b, inf1, inf2, out_inf):
    return ser_in(flip(inf1), in_a, out_inf)


def m_ok(req3_m, in_m, in_a, in_b, inf1, inf2, out_inf):
    """Exact feasibility of middle vertex m in series composition (assuming |T| >= 3)."""
    if in_m or not req3_m:
        return True
    k1, _, sb1, _, cb1, p1 = inf1
    k2, sa2, _, ca2, _, p2 = inf2
    ok, _, _, oca, ocb, _ = out_inf
    if k1 == 0 and k2 == 0:
        return False
    if k2 == 0 and cb1:
        return False
    if k1 == 0 and ca2:
        return False
    if cb1 and ca2:
        return False
    if k2 == 0 and in_b == 0 and cb1 and ocb:
        return False
    if k1 == 0 and in_a == 0 and ca2 and oca:
        return False
    if k2 == 0 and in_b == 0 and ok == 0 and sb1:
        return False
    if k1 == 0 and in_a == 0 and ok == 0 and sa2:
        return False
    if k2 == 0 and in_a == 0 and in_b == 0 and ok == 0 and p1:
        return False
    if k1 == 0 and in_a == 0 and in_b == 0 and ok == 0 and p2:
        return False
    return True


def tverts(node):
    if node[0] == "Q":
        return {node[1], node[2]}
    if node[0] == "S":
        return set(node[1]).union(*(tverts(c) for c in node[2]))
    if node[0] == "P":
        return {node[1], node[2]}.union(*(tverts(c) for c in node[3]))
    return set(node[3]).union(*(tverts(c) for _, c in node[4]))


def r_node_sig(root_edge, other_edges, nz_v, active_sigs):
    """Exact 6-tuple signature for a 3-connected skeleton rooted at root_edge=(a,b).
    other_edges: list of (u_i, w_i) for all other skeleton edges (incl. parent edge if re-rooted).
    nz_v: collection of vertices in V_skel \\ {a, b} belonging to T.
    active_sigs: list of (edge_idx, sig6) for edges with k_i > 0.
    """
    a, b = root_edge
    nz_v_list = [x for x in nz_v if x != a and x != b]
    k = min(3, len(nz_v_list) + sum(s[0] for _, s in active_sigs))
    sa = sb = pab = 0
    if k <= 1:
        sa = sb = 1
    elif len(nz_v_list) <= 1 and len(active_sigs) <= 1:
        for idx, s in active_sigs:
            u, w = other_edges[idx]
            if b in (u, w):
                z = w if u == b else u
                if not nz_v_list or nz_v_list[0] == z:
                    sa = 1
            if a in (u, w):
                z = w if u == a else u
                if not nz_v_list or nz_v_list[0] == z:
                    sb = 1
    if k == 3 and len(active_sigs) <= 1 and len(nz_v_list) <= 2:
        for idx, s in active_sigs:
            u, w = other_edges[idx]
            if any(x != u and x != w for x in nz_v_list):
                continue
            u_in = 1 if (u not in (a, b) and u in nz_v_list) else 0
            w_in = 1 if (w not in (a, b) and w in nz_v_list) else 0
            _, sai, sbi, _, _, pi = s
            if u not in (a, b) and w not in (a, b):
                pab = 1; break
            if u not in (a, b) and w_in == 0 and sbi:
                pab = 1; break
            if w not in (a, b) and u_in == 0 and sai:
                pab = 1; break
            if u_in == 0 and w_in == 0 and pi:
                pab = 1; break
    return (k, sa, sb, 0, 0, pab)


def solve_dp_weighted(node, w0, w1, req3):
    """Exact SPQR DP for 2-connected graph assuming |T| >= 3.
    Each internal vertex x chooses:
      - x not in T: cost w0[x] (must be < INF_COST), requires 3-link if req3[x] is True.
      - x in T:     cost w1[x] (must be < INF_COST).
    Returns dict[(ia, ib, in_info, out_info)] -> min sum of costs over internal vertices.
    """
    if node[0] == "Q":
        return {(ia, ib, Q_INFO, oinf): 0 for ia in (0, 1) for ib in (0, 1) for oinf in INF_ALL}

    if node[0] == "P":
        dps = [solve_dp_weighted(c, w0, w1, req3) for c in node[3]]
        cur = dps[0]
        for nxt in dps[1:]:
            ndp = {}
            by1 = {(a, b): set() for a in (0, 1) for b in (0, 1)}
            by2 = {(a, b): set() for a in (0, 1) for b in (0, 1)}
            for (a, b, i1, _) in cur:
                by1[(a, b)].add(i1)
            for (a, b, i2, _) in nxt:
                by2[(a, b)].add(i2)
            for ia in (0, 1):
                for ib in (0, 1):
                    for oall in INF_ALL:
                        for i1 in by1[(ia, ib)]:
                            o2 = par_in(i1, oall)
                            for i2 in by2[(ia, ib)]:
                                o1 = par_in(i2, oall)
                                k1 = (ia, ib, i1, o1)
                                k2 = (ia, ib, i2, o2)
                                if k1 in cur and k2 in nxt:
                                    ni = par_in(i1, i2)
                                    val = cur[k1] + nxt[k2]
                                    nk = (ia, ib, ni, oall)
                                    if nk not in ndp or val < ndp[nk]:
                                        ndp[nk] = val
            cur = ndp
        return cur

    if node[0] == "S":
        vs, ch = node[1], node[2]
        dps = [solve_dp_weighted(c, w0, w1, req3) for c in ch]
        cur = dps[0]
        for idx in range(1, len(dps)):
            m = vs[idx]
            nxt = dps[idx]
            ndp = {}
            by1 = {(a, b): set() for a in (0, 1) for b in (0, 1)}
            by2 = {(a, b): set() for a in (0, 1) for b in (0, 1)}
            for (a, b, i1, _) in cur:
                by1[(a, b)].add(i1)
            for (a, b, i2, _) in nxt:
                by2[(a, b)].add(i2)
            for ia in (0, 1):
                for ib in (0, 1):
                    for im in (0, 1):
                        cm = w1[m] if im else w0[m]
                        if cm >= INF_COST:
                            continue
                        for oall in INF_ALL:
                            for i1 in by1[(ia, im)]:
                                for i2 in by2[(im, ib)]:
                                    if not m_ok(req3[m], im, ia, ib, i1, i2, oall):
                                        continue
                                    o1 = ser_out_1(ia, im, ib, i1, i2, oall)
                                    o2 = ser_out_2(ia, im, ib, i1, i2, oall)
                                    k1 = (ia, im, i1, o1)
                                    k2 = (im, ib, i2, o2)
                                    if k1 in cur and k2 in nxt:
                                        ni = ser_in(i1, im, i2)
                                        val = cur[k1] + nxt[k2] + cm
                                        nk = (ia, ib, ni, oall)
                                        if nk not in ndp or val < ndp[nk]:
                                            ndp[nk] = val
            cur = ndp
        return cur

    # R-node
    u, v, vh, edges_ch = node[1], node[2], node[3], node[4]
    es = [e for e, _ in edges_ch]
    chs = [c for _, c in edges_ch]
    m = len(es)
    dps = [solve_dp_weighted(c, w0, w1, req3) for c in chs]
    vh_int = [w for w in vh if w != u and w != v]

    # Classify vh_int:
    # - Forced IN (w0 >= INF_COST or w1 <= w0): always choose in T (cost w1[w])
    # - Free (w0 < INF_COST and w1 > w0): base cost w0[w], optional flip cost d[w] = w1[w] - w0[w]
    # Note: if some vertex has w0 >= INF_COST and w1 >= INF_COST, node is infeasible.
    for w in vh_int:
        if w0[w] >= INF_COST and w1[w] >= INF_COST:
            return {}
    F_vh = {w for w in vh_int if w0[w] >= INF_COST or w1[w] <= w0[w]}
    M_free = [w for w in vh_int if w not in F_vh]
    # For child i, child is forced (k_i >= 1) if any internal vertex has req3 or is in F_vh-equivalent (w0>=INF)
    # Wait: if w1[x] < w0[x] for x in I_i, x is NOT forced to be in T unless w0[x] >= INF!
    # Wait: a child is forced to have k_i >= 1 iff some internal x has req3[x] or w0[x] >= INF_COST!
    forced = [
        i for i in range(m)
        if any((req3[x] or w0[x] >= INF_COST) for x in (tverts(chs[i]) - set(es[i])))
    ]
    forced_set = set(forced)

    # Child zero-cost (k_i == 0): min cost over internal vertices of chs[i] choosing w0 (if feasible)
    zero_cost = []
    for i in range(m):
        if i in forced_set:
            zero_cost.append(None)
        else:
            I_i = tverts(chs[i]) - set(es[i])
            if all(w0[x] < INF_COST for x in I_i):
                zero_cost.append(sum(w0[x] for x in I_i))
            else:
                zero_cost.append(None)

    # Assert Pole-Irrelevance & ok=2 == ok=3 for k_i >= 1!
    for i in range(m):
        b2_00, b2_any, b3_00 = {}, {}, {}
        for (iu, iw, ii, oi), c in dps[i].items():
            if ii[0] >= 1 and oi == (2, 0, 0, 0, 0, 0):
                if iu == 0 and iw == 0 and (ii not in b2_00 or c < b2_00[ii]):
                    b2_00[ii] = c
                if ii not in b2_any or c < b2_any[ii]:
                    b2_any[ii] = c
            if ii[0] >= 1 and oi == (3, 0, 0, 0, 0, 0) and iu == 0 and iw == 0:
                if ii not in b3_00 or c < b3_00[ii]:
                    b3_00[ii] = c
        assert b2_00 == b2_any, f"Pole-irrelevance violated at {es[i]}"
        assert b2_00 == b3_00, f"ok=2 vs ok=3 violated at {es[i]}"

    B = [None] * m
    best_k = [{} for _ in range(m)]
    best_sig = [{} for _ in range(m)]
    for i in range(m):
        for (iu, iw, ii, oi), c in dps[i].items():
            if ii[0] >= 1:
                if iu == 0 and iw == 0 and oi == (2, 0, 0, 0, 0, 0):
                    if B[i] is None or c < B[i]:
                        B[i] = c
                key = (iu, iw, oi, ii[0])
                if key not in best_k[i] or c < best_k[i][key]:
                    best_k[i][key] = c
                skey = (iu, iw, oi)
                sd = best_sig[i].setdefault(skey, {})
                if ii not in sd or c < sd[ii]:
                    sd[ii] = c

    # Base cost of all vh_int (choosing w1 on F_vh, w0 on M_free)
    vh_base = sum(w1[w] if w in F_vh else w0[w] for w in vh_int)
    # Extra cost for adding w in M_free into T:
    delta = {w: w1[w] - w0[w] for w in M_free if w1[w] < INF_COST}
    # Helper: min extra cost to add exactly add_o vertices from a subset of M_free
    def min_add_costs(pool, max_add=3):
        ds = sorted(delta[w] for w in pool if w in delta)
        out = [0]
        s = 0
        for d in ds[:max_add]:
            s += d
            out.append(s)
        return out  # out[t] = min extra cost for choosing t vertices (for 0 <= t < len(out))

    # Delta gain of switching child i from zero_cost[i] to B[i]:
    ndp = {}

    def upd(ia, ib, inf, oinf, cost):
        nk = (ia, ib, inf, oinf)
        if nk not in ndp or cost < ndp[nk]:
            ndp[nk] = cost

    def child_zero_sum(exclude_set):
        tot = 0
        for j in range(m):
            if j not in exclude_set:
                if zero_cost[j] is None:
                    return None
                tot += zero_cost[j]
        return tot

    # Precompute Case 3 best child cost (including zero_cost for unchosen children!)
    # Wait: for unchosen children j, we pay zero_cost[j] (unless we switch j to B[j] because B[j] < zero_cost[j]!).
    case3_cost = None
    if all(B[i] is not None for i in forced):
        # Start with all forced taking B[i]; unforced take min(B[i], zero_cost[i]) while keeping c_nz >= 3!
        base_c3 = sum(B[i] for i in forced)
        unforced_opts = []
        ok_c3 = True
        cnt_nz = len(forced)
        for i in range(m):
            if i in forced_set:
                continue
            bi, zi = B[i], zero_cost[i]
            if bi is None and zi is None:
                ok_c3 = False
                break
            if zi is None:
                base_c3 += bi
                cnt_nz += 1
            elif bi is None:
                base_c3 += zi
            elif bi <= zi:
                base_c3 += bi
                cnt_nz += 1
            else:
                base_c3 += zi
                unforced_opts.append(bi - zi)
        if ok_c3:
            if cnt_nz < 3:
                need = 3 - cnt_nz
                unforced_opts.sort()
                if len(unforced_opts) >= need:
                    case3_cost = base_c3 + sum(unforced_opts[:need])
            else:
                case3_cost = base_c3

    for ia in (0, 1):
        for ib in (0, 1):
            for oinf in INF_ALL:
                ok = oinf[0]

                # Case 0: 0 children with k_i > 0
                if not forced:
                    zc = child_zero_sum(set())
                    if zc is not None:
                        adds = min_add_costs(M_free, 3)
                        for add_x, add_c in enumerate(adds):
                            k_tot = min(3, len(F_vh) + add_x)
                            if k_tot + ia + ib + ok < 3:
                                continue
                            if k_tot == 0 and any(req3[w] for w in M_free):
                                continue
                            inf = (k_tot, 1 if k_tot <= 1 else 0, 1 if k_tot <= 1 else 0, 0, 0, 0)
                            upd(ia, ib, inf, oinf, vh_base + zc + add_c)

                # Case 1: 1 child with k_i > 0
                if len(forced) <= 1:
                    cands = forced if forced else list(range(m))
                    for i1 in cands:
                        zc = child_zero_sum({i1})
                        if zc is None:
                            continue
                        u1, w1v = es[i1]
                        other_free = [w for w in M_free if w != u1 and w != w1v]
                        other_F = [w for w in F_vh if w != u1 and w != w1v]
                        other_has_r3 = any(req3[w] for w in other_free)
                        adds = min_add_costs(other_free, 3)
                        for iu1 in (0, 1):
                            if (u1 == u and iu1 != ia) or (u1 == v and iu1 != ib):
                                continue
                            if u1 in F_vh and iu1 == 0:
                                continue
                            if u1 in M_free and iu1 == 1 and u1 not in delta:
                                continue
                            for iw1 in (0, 1):
                                if (w1v == u and iw1 != ia) or (w1v == v and iw1 != ib):
                                    continue
                                if w1v in F_vh and iw1 == 0:
                                    continue
                                if w1v in M_free and iw1 == 1 and w1v not in delta:
                                    continue
                                on_cost = (delta[u1] if (u1 in M_free and iu1) else 0) + \
                                          (delta[w1v] if (w1v in M_free and iw1) else 0)
                                on_nz = [w for w, bval in ((u1, iu1), (w1v, iw1)) if bval and w not in (u, v)]
                                on_nz_full = [w for w, bval in ((u, ia), (v, ib)) if bval and w not in (u1, w1v)]
                                for add_o, add_c in enumerate(adds):
                                    t_o = len(other_F) + add_o
                                    if t_o + ok + len(on_nz_full) == 0 and other_has_r3:
                                        continue
                                    if t_o <= 1:
                                        if add_o == 0:
                                            o_choices = [(list(other_F), 0)]
                                        else:
                                            o_choices = [([z], delta[z]) for z in other_free if z in delta]
                                        for extra_nz, extra_c in o_choices:
                                            nz_in = on_nz + extra_nz
                                            nz_out = on_nz_full + extra_nz
                                            out1 = r_node_sig(
                                                es[i1], [(u, v)], nz_out,
                                                [(0, oinf)] if ok > 0 else []
                                            )
                                            skey1 = (iu1, iw1, out1)
                                            if skey1 not in best_sig[i1]:
                                                continue
                                            for s1, c1 in best_sig[i1][skey1].items():
                                                k_tot = min(3, s1[0] + len(nz_in))
                                                if k_tot + ia + ib + ok < 3:
                                                    continue
                                                # If T subset V(G_{e_{i1}}), check internal skeleton endpoints u1, w1v!
                                                if t_o + ok + len(on_nz_full) == 0:
                                                    if u1 not in (u, v) and iu1 == 0 and req3[u1]:
                                                        if s1[1] or (iw1 == 0 and s1[5]):
                                                            continue
                                                    if w1v not in (u, v) and iw1 == 0 and req3[w1v]:
                                                        if s1[2] or (iu1 == 0 and s1[5]):
                                                            continue
                                                inf = r_node_sig((u, v), [es[i1]], nz_in, [(0, s1)])
                                                upd(ia, ib, inf, oinf, vh_base + zc + c1 + on_cost + extra_c)
                                    else:
                                        t_out_1 = min(3, t_o + ok + len(on_nz_full))
                                        out1 = (t_out_1, 0, 0, 0, 0, 0)
                                        for k1 in (1, 2, 3):
                                            key1 = (iu1, iw1, out1, k1)
                                            if key1 not in best_k[i1]:
                                                continue
                                            k_tot = min(3, k1 + len(on_nz) + t_o)
                                            if k_tot + ia + ib + ok < 3:
                                                continue
                                            upd(ia, ib, (k_tot, 0, 0, 0, 0, 0), oinf,
                                                vh_base + zc + best_k[i1][key1] + on_cost + add_c)

                # Case 2: 2 children with k_i > 0
                if len(forced) <= 2:
                    if len(forced) == 2:
                        pairs = [(forced[0], forced[1])]
                    elif len(forced) == 1:
                        pairs = [(forced[0], j) for j in range(m) if j != forced[0]]
                    else:
                        pairs = list(combinations(range(m), 2))
                    for i1, i2 in pairs:
                        zc = child_zero_sum({i1, i2})
                        if zc is None:
                            continue
                        e1, e2 = es[i1], es[i2]
                        on_set = (set(e1) | set(e2)) - {u, v}
                        on_list = sorted(on_set)
                        other_free = [w for w in M_free if w not in on_set]
                        other_F = [w for w in F_vh if w not in on_set]
                        adds = min_add_costs(other_free, 3)
                        for mask in range(1 << len(on_list)):
                            val_map = {u: ia, v: ib}
                            ok_m = True
                            on_cost = 0
                            on_tot = 0
                            for bi, w in enumerate(on_list):
                                bit = (mask >> bi) & 1
                                if w in F_vh and bit == 0:
                                    ok_m = False; break
                                if w in M_free and bit == 1 and w not in delta:
                                    ok_m = False; break
                                val_map[w] = bit
                                on_tot += bit
                                if bit and w in M_free:
                                    on_cost += delta[w]
                            if not ok_m:
                                continue
                            iu1, iw1 = val_map[e1[0]], val_map[e1[1]]
                            iu2, iw2 = val_map[e2[0]], val_map[e2[1]]
                            nz_base = [w for w, bval in val_map.items() if bval]
                            for add_o, add_c in enumerate(adds):
                                t_o_all = len(other_F) + add_o
                                nz_o1 = [w for w in nz_base if w not in e1]
                                nz_o2 = [w for w in nz_base if w not in e2]
                                if ok == 0 and t_o_all == 0:
                                    # Exact coupling via e2's sig for out1 and e1's sig for out2!
                                    # Pre-aggregate best cost per reduced sig (k, sa, sb, pab)
                                    # for each possible out_sig (note: out1 only depends on s2_red).
                                    # Actually collect feasible (out1, s1_red, c1) and (out2, s2_red, c2).
                                    def _red_map(ci, iui, iwi):
                                        res = {}
                                        for (xu, xw, xo), sd in best_sig[ci].items():
                                            if xu != iui or xw != iwi:
                                                continue
                                            rdict = {}
                                            for ss, cc in sd.items():
                                                rk = (ss[0], ss[1], ss[2], 0, 0, ss[5])
                                                if rk not in rdict or cc < rdict[rk]:
                                                    rdict[rk] = cc
                                            res[xo] = rdict
                                        return res
                                    rm1 = _red_map(i1, iu1, iw1)
                                    rm2 = _red_map(i2, iu2, iw2)
                                    # Collect all reachable reduced sigs from i1 and i2
                                    # For each s2_red, compute out1; for each s1_red, compute out2.
                                    all_s1 = {}
                                    for xo, rd in rm1.items():
                                        for sr, cc in rd.items():
                                            all_s1.setdefault(sr, []).append((xo, cc))
                                    all_s2 = {}
                                    for xo, rd in rm2.items():
                                        for sr, cc in rd.items():
                                            all_s2.setdefault(sr, []).append((xo, cc))
                                    out1_of = {sr2: r_node_sig(e1, [e2], nz_o1, [(0, sr2)]) for sr2 in all_s2}
                                    out2_of = {sr1: r_node_sig(e2, [e1], nz_o2, [(0, sr1)]) for sr1 in all_s1}
                                    for sr1, l1 in all_s1.items():
                                        o2_need = out2_of[sr1]
                                        if o2_need not in rm2:
                                            continue
                                        d1 = dict(l1)
                                        for sr2, c2 in rm2[o2_need].items():
                                            o1_need = out1_of[sr2]
                                            if o1_need not in d1:
                                                continue
                                            k_tot = min(3, sr1[0] + sr2[0] + on_tot)
                                            if k_tot + ia + ib < 3:
                                                continue
                                            upd(ia, ib, (k_tot, 0, 0, 0, 0, 0), oinf,
                                                vh_base + zc + d1[o1_need] + c2 + on_cost + add_c)
                                else:
                                    # Either ok > 0 (2 active edges for out1/out2) or t_o_all > 0 (extra vertex outside e1, e2):
                                    # Wait: in either case, T_out cannot lie in a single child edge, so sa=sb=ca=cb=pab=0!
                                    for k1 in (1, 2, 3):
                                        for k2 in (1, 2, 3):
                                            k_tot = min(3, k1 + k2 + on_tot + t_o_all)
                                            if k_tot + ia + ib + ok < 3:
                                                continue
                                            out1 = (min(3, ok + k2 + len(nz_o1) + t_o_all), 0, 0, 0, 0, 0)
                                            out2 = (min(3, ok + k1 + len(nz_o2) + t_o_all), 0, 0, 0, 0, 0)
                                            key1 = (iu1, iw1, out1, k1)
                                            key2 = (iu2, iw2, out2, k2)
                                            if key1 in best_k[i1] and key2 in best_k[i2]:
                                                upd(ia, ib, (k_tot, 0, 0, 0, 0, 0), oinf,
                                                    vh_base + zc + best_k[i1][key1] + best_k[i2][key2] + on_cost + add_c)

                # Case 3: >= 3 children with k_i > 0
                if case3_cost is not None:
                    upd(ia, ib, (3, 0, 0, 0, 0, 0), oinf, vh_base + case3_cost)

    return ndp


def solve_biconnected_weighted_ge3(verts, adj, w0, w1, req3, forced_pole=None, forced_pole_in=None, min_k_excl_pole=0):
    """Min sum_{x in V} (w1[x] if x in T else w0[x]) over T subset V with |T| >= 3
    such that every x not in T with req3[x] is 3-linked to T.
    If forced_pole p is given, optionally fixes [p in T] = forced_pole_in and requires
    |T minus {p}| >= min_k_excl_pole.
    """
    root = build_spqr_rooted(verts, adj, forced_pole=forced_pole)
    u, v, ch = root[1], root[2], root[3]
    dp1 = solve_dp_weighted(ch[0], w0, w1, req3)
    dp2 = solve_dp_weighted(ch[1], w0, w1, req3)
    best = INF_COST
    for (ia, ib, i1, o1), c1 in dp1.items():
        if forced_pole is not None and forced_pole_in is not None:
            if u == forced_pole and ia != forced_pole_in:
                continue
        cu = w1[u] if ia else w0[u]
        cv = w1[v] if ib else w0[v]
        if cu >= INF_COST or cv >= INF_COST:
            continue
        k2 = (ia, ib, o1, i1)
        if k2 not in dp2:
            continue
        c2 = dp2[k2]
        i2 = o1
        k1, sa1, sb1, ca1, cb1, p1 = i1
        kk2, sa2, sb2, ca2, cb2, p2 = i2
        if k1 + kk2 + ia + ib < 3:
            continue
        if forced_pole is not None and u == forced_pole:
            if k1 + kk2 + ib < min_k_excl_pole:
                continue
        if ia == 0 and req3[u]:
            if (sa1 and kk2 == 0) or (sa2 and k1 == 0):
                continue
            if ca1 and ca2:
                continue
            if (p1 and kk2 == 0 and ib == 0) or (p2 and k1 == 0 and ib == 0):
                continue
        if ib == 0 and req3[v]:
            if (sb1 and kk2 == 0) or (sb2 and k1 == 0):
                continue
            if cb1 and cb2:
                continue
            if (p1 and kk2 == 0 and ia == 0) or (p2 and k1 == 0 and ia == 0):
                continue
        tot = c1 + c2 + cu + cv
        if tot < best:
            best = tot
    return best


def solve_biconnected_r3_opt(verts, adj, F, r):
    """Exact minimum size of FreeVecCon(G, F, r) (with S subset V, r <= 3) on biconnected G."""
    verts = set(verts)
    F = set(F) & verts
    if len(verts) <= 2:
        k, _ = brute_free_veccon(verts, adj, F, r)
        return k
    best = INF_COST
    # 1. Brute-force all T = S u F with |T| <= 2 (actually all S with |S| <= 2):
    vlist = sorted(verts)
    for sz in (0, 1, 2):
        for S in combinations(vlist, sz):
            if is_free_veccon_feasible(verts, adj, F, r, set(S)):
                return sz
    # 2. |S u F| >= 3: since |T| >= 3 and r <= 3 on 2-connected G, every x in F is
    #    automatically satisfied (needs <= 2 paths to T minus {x}), so w0[x]=INF, w1[x]=0!
    w0 = {x: (INF_COST if x in F else 0) for x in verts}
    w1 = {x: (0 if x in F else 1) for x in verts}
    req3 = {x: (r[x] == 3 and x not in F) for x in verts}
    ans = solve_biconnected_weighted_ge3(verts, adj, w0, w1, req3)
    return min(best, ans)


# =====================================================================
# 5. Self-Contained Block-Cut Tree DP for General Graphs (r <= 3)
# =====================================================================

def _get_blocks(verts, adj):
    vlist = sorted(verts)
    if len(vlist) == 1:
        return [set(vlist)]
    disc, low, parent, time, estack, blocks = {}, {}, {}, [0], [], []

    def dfs(u):
        disc[u] = low[u] = time[0]
        time[0] += 1
        for w in sorted(adj[u]):
            if w not in verts:
                continue
            if w not in disc:
                parent[w] = u
                estack.append((u, w))
                dfs(w)
                low[u] = min(low[u], low[w])
                if low[w] >= disc[u]:
                    b = set()
                    while True:
                        e = estack.pop()
                        b.add(e[0]); b.add(e[1])
                        if e == (u, w):
                            break
                    blocks.append(b)
            elif w != parent.get(u) and disc[w] < disc[u]:
                estack.append((u, w))
                low[u] = min(low[u], disc[w])

    dfs(vlist[0])
    return blocks


def solve_connected_free_veccon_dp(verts, adj, F, r):
    """Exact polynomial-time FreeVecCon(G, F, r) (S subset V, r <= 3) for any connected graph G.
    Uses a completely self-contained Block-Cut Tree DP calling solve_biconnected_weighted_ge3!
    Returns exact optimal |S|.
    """
    verts = set(verts)
    F = set(F) & verts
    blocks = _get_blocks(verts, adj)
    if len(blocks) == 1:
        return solve_biconnected_r3_opt(verts, adj, F, r)

    # Build bipartite block-cut tree rooted at block 0!
    v_to_blocks = {v: [] for v in verts}
    for bi, b in enumerate(blocks):
        for v in b:
            v_to_blocks[v].append(bi)
    cut_verts = {v for v, bs in v_to_blocks.items() if len(bs) >= 2}

    # Orient tree from block 0
    b_parent = {0: None}
    b_children = {bi: [] for bi in range(len(blocks))}  # list of cut verts
    v_parent = {}
    v_children = {v: [] for v in cut_verts}
    q = [("B", 0)]
    seen_b = {0}
    seen_v = set()
    order = []
    idx = 0
    while idx < len(q):
        typ, node = q[idx]
        idx += 1
        order.append((typ, node))
        if typ == "B":
            for v in sorted(blocks[node]):
                if v in cut_verts and v not in seen_v:
                    seen_v.add(v)
                    v_parent[v] = node
                    b_children[node].append(v)
                    q.append(("V", v))
        else:
            for bi in v_to_blocks[node]:
                if bi not in seen_b:
                    seen_b.add(bi)
                    b_parent[bi] = node
                    v_children[node].append(bi)
                    q.append(("B", bi))

    # Subtree vertex sets (for K_2 / |T_B| <= 2 exact checks)
    # States:
    #   dp_B[bi][(in_p, has_out, k_in)] = min |S n (V(subtree(bi)) minus {p})|
    #     where p = b_parent[bi], in_p in {0, 1} ([p in S]),
    #     has_out in {0, 1} ([(S u F) outside subtree(bi) excluding p is nonempty]),
    #     k_in in {0, 1, 2, 3} (exact min(3, kappa^*_{subtree(bi)}(p, (S u F) n (subtree(bi) minus {p})))).
    #     (Wait: p's own requirement r(p) is checked at p's node, NOT inside bi!
    #      Inside bi, we only require every u in subtree(bi) minus {p} not in S to satisfy r(u).)
    #   dp_V[v][(in_v, has_out, k_sum)] = min |S n (V(subtree(v)) minus {v})|
    #     where k_sum in {0, 1, 2, 3} = min(3, sum_{bi in v_children[v]} k_in(bi)).
    #     NOTE: for v, if in_v == 0, v's requirement is checked at b_parent[v] (where v gets
    #     k_sum paths from its child blocks plus its paths inside b_parent[v]!).
    #     WAIT: inside dp_V[v], for each child block bi of v, its has_out_bi is:
    #       1 if (has_out == 1) OR (sum_{bj != bi} k_in(bj) >= 1), else 0!
    dp_B = {}
    dp_V = {}

    def solve_block(bi, p):
        """Return dict[(in_p, has_out, k_in)] -> min cost on subtree(bi) excluding p."""
        B = blocks[bi]
        child_cuts = b_children[bi]
        non_cuts = [x for x in B if x != p and x not in cut_verts]

        # For each child cut c, dp_V[c][(in_c, has_out_c, k_c)] gives min cost on subtree(c) minus {c}.
        # Helper: given whether there is ANY vertex of (S u F) in B u (other subtrees) excluding c
        # (call this ho_c in {0, 1}), what are the 3 options for vertex c inside B?
        #   - c not in T_B (only if c not in F, in_c=0, k_c=0): cost = dp_V[c][(0, ho_c, 0)], req = r[c]
        #   - c in T_B, not in S (in_c=0, either c in F or k_c >= 1):
        #       if c in F: cost = min_{k_c} dp_V[c][(0, ho_c, k_c)], req = max(0, r[c] - 1 - k_c)
        #       if c not in F: cost = min_{k_c >= 1} dp_V[c][(0, ho_c, k_c)], req = max(0, r[c] - k_c)
        #   - c in S (in_c=1): cost = 1 + min_{k_c} dp_V[c][(1, ho_c, k_c)], req = 0  (even if c in F!)
        # NOTE: For ANY non-cut x != p:
        #   - x not in T_B (if x not in F): cost 0, req = r[x]
        #   - x in T_B: if x not in F -> (cost 1, req 0); if x in F -> (cost 0, req max(0, r[x]-1)) or (cost 1, req 0)
        def vertex_opts(x, ho_x):
            """Returns list of (in_TB, cost, req_in_B_excl_x) for vertex x != p."""
            if x not in cut_verts:
                opts = []
                if x not in F:
                    opts.append((0, 0, r[x]))
                    opts.append((1, 1, 0))
                else:
                    opts.append((1, 0, max(0, r[x] - 1)))
                    opts.append((1, 1, 0))
                return opts
            tbl = dp_V[x]
            opts = []
            # Option A: x not in S, x not in F, k_x = 0 => x not in T_B
            if x not in F and (0, ho_x, 0) in tbl:
                opts.append((0, tbl[(0, ho_x, 0)], r[x]))
            # Option B: x not in S, x in T_B
            for k_x in range(0 if x in F else 1, 4):
                if (0, ho_x, k_x) in tbl:
                    need = max(0, r[x] - (1 if x in F else 0) - k_x)
                    opts.append((1, tbl[(0, ho_x, k_x)], need))
            # Option C: x in S (always costs 1, even if x in F!)
            c_self = 1
            for k_x in range(4):
                if (1, ho_x, k_x) in tbl:
                    opts.append((1, c_self + tbl[(1, ho_x, k_x)], 0))
            # Compress: keep min cost per (in_TB, need_bucket) where need_bucket is 0,1,2,3
            best = {}
            for itb, cst, nd in opts:
                key = (itb, nd)
                if key not in best or cst < best[key]:
                    best[key] = cst
            return [(itb, cst, nd) for (itb, nd), cst in best.items()]

        out = {}

        def upd_out(in_p, has_out, k_in, cost):
            key = (in_p, has_out, k_in)
            if key not in out or cost < out[key]:
                out[key] = cost

        # Special case: B = K_2 = {p, q} (only 1 vertex q != p!)
        if len(B) == 2:
            q = [x for x in B if x != p][0]
            for in_p in (0, 1):
                for has_out in (0, 1):
                    p_in_TB = 1 if (in_p or (p in F) or has_out) else 0
                    # For q, ho_q = 1 iff p in T_B (in_p or p in F or has_out)!
                    ho_q = p_in_TB
                    for q_in_TB, q_cost, q_req in vertex_opts(q, ho_q):
                        # q gets at most p_in_TB path from p inside K_2!
                        if q_req > p_in_TB:
                            continue
                        k_in = 1 if q_in_TB else 0
                        upd_out(in_p, has_out, k_in, q_cost)
            return out

        # General 2-connected block B (|B| >= 3):
        other_verts = sorted(B - {p})
        for in_p in (0, 1):
            for has_out in (0, 1):
                p_in_TB = 1 if (in_p or (p in F) or has_out) else 0

                # Subcase 1: |T_B minus {p}| <= 2 (brute-force O(|B|^2) sets S_sub of size 0, 1, 2!)
                # Here T_B is the set of vertices x in B with x in T_B.
                for sz in (0, 1, 2):
                    if sz > len(other_verts):
                        continue
                    for T_sub in combinations(other_verts, sz):
                        T_sub_set = set(T_sub)
                        T_B = T_sub_set | ({p} if p_in_TB else set())
                        # For each x in other_verts, ho_x = 1 iff (T_B minus {x}) is nonempty!
                        tot_cost = 0
                        ok_flag = True
                        for x in other_verts:
                            ho_x = 1 if (len(T_B - {x}) > 0) else 0
                            want_in = 1 if x in T_sub_set else 0
                            # Wait: max paths from x to T_B minus {x} in B:
                            # Since B is 2-connected, kappa_B^*(x, T_B minus {x}) == min(2, |T_B minus {x}|)!
                            cap_x = kappa_star(B, adj, x, T_B - {x})
                            best_x = INF_COST
                            for itb, cst, nd in vertex_opts(x, ho_x):
                                if itb == want_in and nd <= cap_x and cst < best_x:
                                    best_x = cst
                            if best_x >= INF_COST:
                                ok_flag = False
                                break
                            tot_cost += best_x
                        if not ok_flag:
                            continue
                        k_in = min(2, sz)  # since B is 2-connected and sz <= 2!
                        upd_out(in_p, has_out, k_in, tot_cost)

                # Subcase 2: |T_B minus {p}| >= 3 (so |T_B| >= 3, and for EVERY x != p, ho_x == 1!!)
                # Note: for x in B minus {p}, since |T_B| >= 3 and B is 2-connected,
                # any req_in_B <= 2 is AUTOMATICALLY satisfied! Only req_in_B == 3 matters (and only when x not in T_B)!
                w0 = {}
                w1 = {}
                req3 = {}
                for x in other_verts:
                    opts = vertex_opts(x, 1)
                    # Best cost if x not in T_B:
                    best0 = INF_COST
                    best0_r3 = False
                    best1 = INF_COST
                    for itb, cst, nd in opts:
                        if itb == 0:
                            if cst < best0:
                                best0 = cst
                                best0_r3 = (nd == 3)
                            elif cst == best0 and nd < 3:
                                best0_r3 = False
                        else:
                            if cst < best1:
                                best1 = cst
                    w0[x] = best0
                    w1[x] = best1
                    req3[x] = best0_r3
                # Wait: what if x != p has w0[x] == best0 with nd==3 AND another option with nd<=2 slightly more expensive?
                # (Never happens for vertex_opts since nd==3 only occurs for Option A, which has a UNIQUE cost!)
                w0[p] = 0 if p_in_TB == 0 else INF_COST
                w1[p] = 0 if p_in_TB == 1 else INF_COST

                # k_in in {2, 3}:
                # k_in = 2 (no requirement on p):
                req3[p] = False
                c_k2 = solve_biconnected_weighted_ge3(
                    B, adj, w0, w1, req3,
                    forced_pole=p, forced_pole_in=p_in_TB, min_k_excl_pole=3
                )
                if c_k2 < INF_COST:
                    upd_out(in_p, has_out, 2, c_k2)

                # k_in = 3 is only needed when p_in_TB == 0 (when p_in_TB == 1, p already has
                # either p in S, p in F, or >= 1 path outside B, so k_in = 2 already achieves total >= 3).
                if p_in_TB == 0:
                    w0_p3 = dict(w0); w0_p3[p] = 0
                    w1_p3 = dict(w1); w1_p3[p] = INF_COST
                    req3_p3 = dict(req3); req3_p3[p] = True
                    c_k3 = solve_biconnected_weighted_ge3(
                        B, adj, w0_p3, w1_p3, req3_p3,
                        forced_pole=p, forced_pole_in=0, min_k_excl_pole=3
                    )
                    if c_k3 < INF_COST:
                        upd_out(in_p, has_out, 3, c_k3)
        return out

    def solve_cut(v):
        """Return dict[(in_v, has_out, k_sum)] -> min cost on subtree(v) minus {v}."""
        chs = v_children[v]
        out = {}
        for in_v in (0, 1):
            for has_out in (0, 1):
                # Merge children sequentially tracking (sum_k_cap3 in 0..3, any_nz_outside_i?)
                # Even simpler: branch on whether total sum_k == 0, == 1 (which child?), or >= 2!
                # Wait: if sum_k >= 2, then for EVERY child bi, either some other child bj has k_j >= 1,
                # OR ALL of sum_k comes from ONE child bi (so ho_bi = has_out while ho_bj = 1 for j != i)!
                # So just distinguish:
                #   (a) All children have k_i == 0 (sum_k = 0; each child sees ho_i = has_out)
                #   (b) Exactly ONE child i0 has k_i0 >= 1 (i0 sees ho = has_out; others see ho = 1!)
                #   (c) At least TWO children have k_i >= 1 (EVERY child sees ho = 1!)
                # That's 3 tiny cases in O(|chs|) time!
                def upd(k_s, cst):
                    key = (in_v, has_out, min(3, k_s))
                    if key not in out or cst < out[key]:
                        out[key] = cst

                # (a) all k_i == 0:
                c0 = 0
                ok0 = True
                for bi in chs:
                    val = dp_B[bi].get((in_v, has_out, 0))
                    if val is None:
                        ok0 = False; break
                    c0 += val
                if ok0:
                    upd(0, c0)

                # (b) exactly one child i0 has k_i0 >= 1:
                # For each j, cost with k_j = 0 and ho = 1:
                z1 = [dp_B[bi].get((in_v, 1, 0)) for bi in chs]
                for i0, bi0 in enumerate(chs):
                    others = sum(z1[j] for j in range(len(chs)) if j != i0 and z1[j] is not None)
                    if any(z1[j] is None for j in range(len(chs)) if j != i0):
                        continue
                    for k0 in (1, 2, 3):
                        v0 = dp_B[bi0].get((in_v, has_out, k0))
                        if v0 is not None:
                            upd(k0, others + v0)

                # (c) at least two children have k_i >= 1 (every child sees ho = 1!):
                # Linear DP over chs tracking (cnt_nz in {0, 1, 2}, sum_k in {0, 1, 2, 3}):
                cur = {(0, 0): 0}
                for bi in chs:
                    nxt = {}
                    tbl = dp_B[bi]
                    for (cnz, sk), base_c in cur.items():
                        for kb in (0, 1, 2, 3):
                            vb = tbl.get((in_v, 1, kb))
                            if vb is None:
                                continue
                            nc = min(2, cnz + (1 if kb >= 1 else 0))
                            nk = min(3, sk + kb)
                            if (nc, nk) not in nxt or base_c + vb < nxt[(nc, nk)]:
                                nxt[(nc, nk)] = base_c + vb
                    cur = nxt
                for (cnz, sk), cst in cur.items():
                    if cnz >= 2:
                        upd(sk, cst)
        return out

    # Bottom-up pass over all non-root nodes!
    for typ, node in reversed(order):
        if typ == "V":
            dp_V[node] = solve_cut(node)
        elif node != 0:
            dp_B[node] = solve_block(node, b_parent[node])

    # Finally solve root block 0 (no parent; p = None, all vertices in B0 treated identically)!
    B0 = blocks[0]
    def root_opts(x, ho_x):
        if x not in cut_verts:
            if x not in F:
                return [(0, 0, r[x]), (1, 1, 0)]
            return [(1, 0, max(0, r[x] - 1)), (1, 1, 0)]
        tbl = dp_V[x]
        best = {}
        if x not in F and (0, ho_x, 0) in tbl:
            best[(0, r[x])] = tbl[(0, ho_x, 0)]
        for k_x in range(0 if x in F else 1, 4):
            if (0, ho_x, k_x) in tbl:
                key = (1, max(0, r[x] - (1 if x in F else 0) - k_x))
                if key not in best or tbl[(0, ho_x, k_x)] < best[key]:
                    best[key] = tbl[(0, ho_x, k_x)]
        cs = 1
        for k_x in range(4):
            if (1, ho_x, k_x) in tbl:
                key = (1, 0)
                if key not in best or cs + tbl[(1, ho_x, k_x)] < best[key]:
                    best[key] = cs + tbl[(1, ho_x, k_x)]
        return [(itb, cst, nd) for (itb, nd), cst in best.items()]

    ans = INF_COST
    v0_list = sorted(B0)
    if len(B0) == 2:
        a, b = v0_list
        for a_in in (0, 1):
            for b_in in (0, 1):
                for ia, ca, na in root_opts(a, b_in):
                    if ia != a_in or na > b_in:
                        continue
                    for ib, cb, nb in root_opts(b, a_in):
                        if ib != b_in or nb > a_in:
                            continue
                        if ca + cb < ans:
                            ans = ca + cb
        return ans

    # |B0| >= 3:
    # 1. |T_B0| <= 2
    for sz in (0, 1, 2):
        for T_sub in combinations(v0_list, sz):
            T_sub_set = set(T_sub)
            tot = 0
            ok_f = True
            for x in v0_list:
                ho_x = 1 if len(T_sub_set - {x}) > 0 else 0
                cap_x = kappa_star(B0, adj, x, T_sub_set - {x})
                want = 1 if x in T_sub_set else 0
                bx = INF_COST
                for itb, cst, nd in root_opts(x, ho_x):
                    if itb == want and nd <= cap_x and cst < bx:
                        bx = cst
                if bx >= INF_COST:
                    ok_f = False; break
                tot += bx
            if ok_f and tot < ans:
                ans = tot
    # 2. |T_B0| >= 3
    w0, w1, req3 = {}, {}, {}
    for x in v0_list:
        b0 = INF_COST; r3 = False; b1 = INF_COST
        for itb, cst, nd in root_opts(x, 1):
            if itb == 0:
                if cst < b0:
                    b0 = cst; r3 = (nd == 3)
                elif cst == b0 and nd < 3:
                    r3 = False
            elif cst < b1:
                b1 = cst
        w0[x] = b0; w1[x] = b1; req3[x] = r3
    c_ge3 = solve_biconnected_weighted_ge3(B0, adj, w0, w1, req3)
    if c_ge3 < ans:
        ans = c_ge3
    return ans


def solve_veccon_r3_opt(n, adj, r):
    return sum(
        solve_connected_free_veccon_dp(comp, adj, set(), r)
        for comp in connected_components(set(range(n)), adj)
    )


# =====================================================================
# 6. Verification Suite
# =====================================================================

def test_mixed_cut_theorem():
    skeletons = {
        "K4": (4, list(combinations(range(4), 2))),
        "K5": (5, list(combinations(range(5), 2))),
        "K33": (6, [(i, j) for i in range(3) for j in range(3, 6)]),
        "prism": (6, [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]),
        "W4": (5, [(0,i) for i in range(1,5)] + [(1,2),(2,3),(3,4),(4,1)]),
        "W5": (6, [(0,i) for i in range(1,6)] + [(1,2),(2,3),(3,4),(4,5),(5,1)]),
    }
    checks = 0
    for name, (n, edges) in skeletons.items():
        verts = set(range(n))
        adj = {v: set() for v in verts}
        for u, v in edges:
            adj[u].add(v); adj[v].add(u)
        assert is_3connected(verts, adj), name
        for p in (0, 1, 2):
            for V0 in combinations(range(n), p):
                rem_v = verts - set(V0)
                rem_e = [e for e in edges if e[0] not in V0 and e[1] not in V0]
                for E0 in combinations(rem_e, 2 - p):
                    banned_e = set(E0)
                    a2 = {v: {w for w in adj[v] if w in rem_v and (min(v,w),max(v,w)) not in banned_e} for v in rem_v}
                    assert len(connected_components(rem_v, a2)) == 1, (name, V0, E0)
                    checks += 1
    print(f"[1] Mixed Cut Theorem (p+q<=2) on 6 3-connected skeletons: {checks}/{checks} PASS")


def test_2pole_identities():
    rng = random.Random(101)
    def bc(u, v, d, nv):
        if d <= 0 or rng.randrange(100) < 35:
            return ("Q", u, v)
        if rng.randrange(100) < 60:
            vs = [u] + [nv() for _ in range(rng.randint(1, 2))] + [v]
            return ("S", vs, [bc(vs[i], vs[i+1], d-1, nv) for i in range(len(vs)-1)])
        return ("P", u, v, [bc(u, v, d-1, nv) for _ in range(rng.randint(2, 3))])

    def tadj(nd):
        vs = tverts(nd)
        a = {x: set() for x in vs}
        def add(x):
            if x[0] == "Q": a[x[1]].add(x[2]); a[x[2]].add(x[1])
            elif x[0] == "S":
                for c in x[2]: add(c)
            elif x[0] == "P":
                for c in x[3]: add(c)
        add(nd); return vs, a

    checks = 0
    for _ in range(80):
        cur = [0]
        def nv():
            x = cur[0]; cur[0] += 1; return x
        u, v = nv(), nv()
        root = ("P", u, v, [bc(u, v, 2, nv), bc(u, v, 2, nv)])
        if cur[0] > 14: continue
        def walk(nd):
            nonlocal checks
            if nd[0] == "P":
                u, v, ch = nd[1], nd[2], nd[3]
                for c in ch: walk(c)
                v1, a1 = tadj(ch[0])
                v2 = set().union(*(tverts(c) for c in ch[1:]))
                a2 = {x: set() for x in v2}
                for c in ch[1:]:
                    _, ac = tadj(c)
                    for x, ns in ac.items(): a2[x] |= ns
                va, aa = tadj(nd)
                I1, I2 = list(v1 - {u, v}), list(v2 - {u, v})
                for _ in range(10):
                    T1 = {x for x in I1 if rng.randrange(100) < 35}
                    T2 = {x for x in I2 if rng.randrange(100) < 35}
                    assert info_2pole_direct(va, aa, u, v, T1 | T2) == par_in(
                        info_2pole_direct(v1, a1, u, v, T1),
                        info_2pole_direct(v2, a2, u, v, T2),
                    )
                    checks += 1
            elif nd[0] == "S":
                vs_, ch = nd[1], nd[2]
                for c in ch: walk(c)
                u, m, v = vs_[0], vs_[1], vs_[-1]
                v1, a1 = tadj(ch[0])
                v2 = set().union(*(tverts(c) for c in ch[1:]))
                a2 = {x: set() for x in v2}
                for c in ch[1:]:
                    _, ac = tadj(c)
                    for x, ns in ac.items(): a2[x] |= ns
                va, aa = tadj(nd)
                I1, I2 = list(v1 - {u, m}), list(v2 - {m, v})
                for _ in range(10):
                    T1 = {x for x in I1 if rng.randrange(100) < 35}
                    T2 = {x for x in I2 if rng.randrange(100) < 35}
                    im = 1 if rng.randrange(100) < 40 else 0
                    Tm = {m} if im else set()
                    assert info_2pole_direct(va, aa, u, v, T1 | Tm | T2) == ser_in(
                        info_2pole_direct(v1, a1, u, m, T1), im,
                        info_2pole_direct(v2, a2, m, v, T2),
                    )
                    checks += 1
        walk(root)
    print(f"[2] 2-pole ser_in / par_in identities vs direct BFS: {checks}/{checks} PASS")


def _make_random_2conn(rng, n_range=(3, 10)):
    n = rng.randint(*n_range)
    verts = set(range(n))
    edges = {(0, 1), (1, 2), (0, 2)}
    cur = 3
    while cur < n:
        op = rng.choice(["ear", "subdiv", "chord"])
        if op == "ear":
            u, v = rng.sample(range(cur), 2)
            L = rng.randint(1, min(2, n - cur))
            prev = u
            for _ in range(L):
                edges.add((min(prev, cur), max(prev, cur)))
                prev = cur; cur += 1
            edges.add((min(prev, v), max(prev, v)))
        elif op == "subdiv":
            e = rng.choice(list(edges))
            edges.remove(e)
            edges.add((min(e[0], cur), max(e[0], cur)))
            edges.add((min(e[1], cur), max(e[1], cur)))
            cur += 1
        else:
            u, v = rng.sample(range(cur), 2)
            edges.add((min(u, v), max(u, v)))
    adj = {v: set() for v in verts}
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    assert is_2connected(verts, adj)
    return verts, adj


def test_biconnected_solver():
    rng = random.Random(2026)
    tested = 0
    # Named 3-connected skeletons + random subdivisions/diamonds
    named = [
        (4, list(combinations(range(4), 2))),
        (5, list(combinations(range(5), 2))),
        (6, [(i, j) for i in range(3) for j in range(3, 6)]),
        (6, [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]),
        (5, [(0,i) for i in range(1,5)] + [(1,2),(2,3),(3,4),(4,1)]),
    ]
    for base_n, base_e in named:
        for _ in range(6):
            edges = set(base_e)
            cur = base_n
            for _ in range(rng.randint(1, 2)):
                e = rng.choice(list(edges))
                edges.remove(e)
                edges.add((min(e[0], cur), max(e[0], cur)))
                edges.add((min(e[1], cur), max(e[1], cur)))
                cur += 1
            if rng.randrange(100) < 70:
                e = rng.choice(list(edges))
                a, b = cur, cur + 1; cur += 2
                for x, y in [(e[0], a), (a, b), (b, e[1]), (e[0], b)]:
                    edges.add((min(x, y), max(x, y)))
            verts = set(range(cur))
            adj = {v: set() for v in verts}
            for x, y in edges:
                adj[x].add(y); adj[y].add(x)
            if not is_2connected(verts, adj): continue
            F = {v for v in verts if rng.randrange(100) < 25}
            r = {v: rng.choice([0, 1, 2, 3]) for v in verts}
            b_opt, _ = brute_free_veccon(verts, adj, F, r)
            d_opt = solve_biconnected_r3_opt(verts, adj, F, r)
            assert d_opt == b_opt, (verts, edges, F, r, b_opt, d_opt)
            tested += 1

    # Explicit regression test for ser_in sa/sb bug on 9-vertex graph
    v9 = set(range(9))
    a9 = {0:{1,2,3,4,5}, 1:{0,2,3}, 2:{0,1}, 3:{0,1,7}, 4:{0,6,7}, 5:{8,0}, 6:{8,4}, 7:{3,4}, 8:{5,6}}
    r9 = {0:3, 1:3, 2:3, 3:0, 4:3, 5:1, 6:3, 7:0, 8:3}
    assert solve_biconnected_r3_opt(v9, a9, set(), r9) == 3
    tested += 1

    # Explicit regression tests for check-2's counterexamples (Bugs 1, 2, 3, 4a, 4b)!
    # Bug 1: K4 on {0,1,2,3}, e0=(0,1), e1=(0,2) replaced by 4,5,6,7
    v8 = set(range(8))
    a8 = {0:{1,3,4}, 1:{0,2,3}, 2:{1,3,5,6,7}, 3:{0,1,2}, 4:{0,5,6,7}, 5:{2,4}, 6:{2,4}, 7:{2,4}}
    F8 = {5, 6, 7}
    r8 = {v: (3 if v == 0 else 0) for v in v8}
    assert solve_biconnected_r3_opt(v8, a8, F8, r8) == 1
    assert brute_free_veccon(v8, a8, F8, r8)[0] == 1
    w0_8 = {x: (INF_COST if x in F8 else 0) for x in v8}
    w1_8 = {x: (0 if x in F8 else 1) for x in v8}
    req3_8 = {x: (r8[x] == 3 and x not in F8) for x in v8}
    assert solve_biconnected_weighted_ge3(v8, a8, w0_8, w1_8, req3_8, forced_pole=0) == 1
    tested += 1

    # Bug 2: 9-vertex connected FreeVecCon (Bug 1 + bridge (0, 8))
    v9b = set(range(9))
    a9b = {v: set(ns) for v, ns in a8.items()}
    a9b[0].add(8); a9b[8] = {0}
    r9b = {v: (3 if v == 0 else 0) for v in v9b}
    assert solve_connected_free_veccon_dp(v9b, a9b, F8, r9b) == 1
    assert brute_free_veccon(v9b, a9b, F8, r9b)[0] == 1
    tested += 1

    # Bug 3: 15-vertex pure VecCon (F = empty, r(v) <= d_G(v))
    v15 = {"0","1","2","3","4","5","6","7","00","z0a","z0b","z1a","z1b","z2a","z2b"}
    e15 = [
        ("1","2"),("1","3"),("1","4"),("2","3"),("2","0"),("3","0"),
        ("4","0"),("4","5"),("4","6"),("4","7"),("0","5"),("0","6"),("0","7"),
        ("1","00"),
        ("5","z0a"),("5","z0b"),("z0a","z0b"),
        ("6","z1a"),("6","z1b"),("z1a","z1b"),
        ("7","z2a"),("7","z2b"),("z2a","z2b"),
    ]
    a15 = {v: set() for v in v15}
    for x, y in e15:
        a15[x].add(y); a15[y].add(x)
    r15 = {v: 0 for v in v15}
    r15["1"] = 3; r15["z0b"] = 2; r15["z1b"] = 2; r15["z2b"] = 2
    assert all(r15[v] <= len(a15[v]) for v in v15)
    assert solve_connected_free_veccon_dp(v15, a15, set(), r15) == 4
    tested += 1

    # Bug 4a & 4b: m_ok exact checks
    assert m_ok(True, 0, 0, 0, (3, 0, 1, 0, 0, 0), Q_INFO, Q_INFO) is False
    assert m_ok(True, 0, 0, 0, (3, 1, 0, 0, 0, 1), Q_INFO, Q_INFO) is False

    # Bug 5 (check-2 Round 2): R-node c_nz = 1 checking req3[u1] / req3[w1v] when T subset V(G_{e_{i1}})!
    # Bug A: s_{u1,1} = 1, iw1 = 1
    v_b5a = set(range(8))
    a_b5a = {0:{1,2,3,4}, 1:{0,2,3}, 2:{0,1,3,5,6,7}, 3:{0,1,2}, 4:{0,5,6,7}, 5:{2,4}, 6:{2,4}, 7:{2,4}}
    F_b5a = {2, 5, 6, 7}
    r_b5a = {v: (3 if v == 0 else 0) for v in v_b5a}
    w0_a = {x: (INF_COST if x in F_b5a else 0) for x in v_b5a}
    w1_a = {x: (0 if x in F_b5a else 1) for x in v_b5a}
    req3_a = {x: (r_b5a[x] == 3 and x not in F_b5a) for x in v_b5a}
    assert solve_biconnected_weighted_ge3(v_b5a, a_b5a, w0_a, w1_a, req3_a, forced_pole=2) == 1
    assert brute_free_veccon(v_b5a, a_b5a, F_b5a, r_b5a)[0] == 1
    tested += 1

    # Bug B: p_{ab,1} = 1, iw1 = 0
    v_b5b = set(range(9))
    a_b5b = {
        0:{1,2,3,4}, 1:{0,2,3}, 2:{0,1,3,5}, 3:{0,1,2},
        4:{0,5,6,7,8}, 5:{2,4,6,7,8}, 6:{4,5}, 7:{4,5}, 8:{4,5},
    }
    F_b5b = {6, 7, 8}
    r_b5b = {v: (3 if v == 0 else 0) for v in v_b5b}
    w0_b = {x: (INF_COST if x in F_b5b else 0) for x in v_b5b}
    w1_b = {x: (0 if x in F_b5b else 1) for x in v_b5b}
    req3_b = {x: (r_b5b[x] == 3 and x not in F_b5b) for x in v_b5b}
    assert solve_biconnected_weighted_ge3(v_b5b, a_b5b, w0_b, w1_b, req3_b, forced_pole=2) == 1
    assert brute_free_veccon(v_b5b, a_b5b, F_b5b, r_b5b)[0] == 1
    tested += 1

    # Bug 5 trial=29 end-to-end Block-Cut Tree DP (Bug B + bridge (0, 9))
    v_t29 = set(range(10))
    a_t29 = {v: set(ns) for v, ns in a_b5b.items()}
    a_t29[0].add(9); a_t29[9] = {0}
    r_t29 = {0:0, 1:0, 2:3, 3:0, 4:2, 5:0, 6:2, 7:1, 8:2, 9:2}
    assert solve_connected_free_veccon_dp(v_t29, a_t29, {6, 7, 8}, r_t29) == 2
    assert brute_free_veccon(v_t29, a_t29, {6, 7, 8}, r_t29)[0] == 2
    tested += 1
    # Also test R-node with prism skeleton + 2-cut + 3 active children / 1 active child / 2 active children!
    for _ in range(120):
        verts, adj = _make_random_2conn(rng, (3, 10))
        F = {v for v in verts if rng.randrange(100) < 25}
        r = {v: rng.choice([0, 1, 2, 3]) for v in verts}
        b_opt, _ = brute_free_veccon(verts, adj, F, r)
        d_opt = solve_biconnected_r3_opt(verts, adj, F, r)
        assert d_opt == b_opt, (verts, adj, F, r, b_opt, d_opt)
        tested += 1

    # Test Bug 1-style R-node + 2-cut gadget across 40 random variants (incl. forced_pole on every vertex!)
    for _ in range(40):
        # K4 or W4 or prism skeleton, pick 1 or 2 edges to replace with K_{2,3}-like 2-cut gadget
        sk_kind = rng.choice(["K4", "prism", "W4"])
        if sk_kind == "K4":
            sn, se = 4, list(combinations(range(4), 2))
        elif sk_kind == "W4":
            sn, se = 5, [(0,i) for i in range(1,5)] + [(1,2),(2,3),(3,4),(4,1)]
        else:
            sn, se = 6, [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]
        cur = sn
        edges = set(se)
        chosen = rng.sample(se, rng.choice([1, 2]))
        F = set()
        for (x, y) in chosen:
            edges.remove((x, y))
            z = cur; cur += 1
            t1, t2, t3 = cur, cur + 1, cur + 2; cur += 3
            for a, b in [(x, z), (z, t1), (z, t2), (z, t3), (t1, y), (t2, y), (t3, y)]:
                edges.add((min(a, b), max(a, b)))
            if rng.randrange(100) < 70:
                F.update([t1, t2, t3])
            else:
                F.update(rng.sample([t1, t2, t3], 2))
        if cur > 14:
            continue
        verts = set(range(cur))
        adj = {v: set() for v in verts}
        for a, b in edges:
            adj[a].add(b); adj[b].add(a)
        # Keep only a few vertices with r=3 so brute force stays fast? Check opt via DP on ALL forced_pole choices == base DP!
        r = {v: (3 if (v < sn and rng.randrange(100) < 50) else rng.choice([0, 3])) for v in verts}
        # Only brute force when |V \ F| <= 10; otherwise verify all forced_pole choices agree with each other and with opt!
        base = solve_biconnected_r3_opt(verts, adj, F, r)
        if len(verts - F) <= 9:
            b_opt, _ = brute_free_veccon(verts, adj, F, r)
            assert base == b_opt, (sk_kind, chosen, F, r, b_opt, base)
        if base >= 0 and len(F) >= 3:
            w0 = {x: (INF_COST if x in F else 0) for x in verts}
            w1 = {x: (0 if x in F else 1) for x in verts}
            req3 = {x: (r[x] == 3 and x not in F) for x in verts}
            ref = solve_biconnected_weighted_ge3(verts, adj, w0, w1, req3)
            for p in range(sn):
                got_p = solve_biconnected_weighted_ge3(verts, adj, w0, w1, req3, forced_pole=p)
                assert got_p == ref, (sk_kind, chosen, p, F, r, ref, got_p)
        tested += 1

    print(f"[3] Full SPQR-decomposed FreeVecCon (r<=3) vs brute-force: {tested}/{tested} PASS")


def test_general_veccon():
    rng = random.Random(314159)
    tested = 0
    for trial in range(120):
        cur = 0
        edges = set()
        for _ in range(rng.randint(1, 4)):
            btype = rng.choice(["K2", "C4", "K4", "diamond", "2conn"])
            attach = rng.randrange(cur) if (cur > 0 and rng.randrange(100) < 85) else None
            if btype == "K2":
                v_new = cur; cur += 1
                if attach is not None:
                    edges.add((min(attach, v_new), max(attach, v_new)))
                else:
                    v2 = cur; cur += 1
                    edges.add((v_new, v2))
            elif btype == "C4":
                vs = [attach] if attach is not None else []
                while len(vs) < 4: vs.append(cur); cur += 1
                for i in range(4):
                    a, b = vs[i], vs[(i + 1) % 4]
                    edges.add((min(a, b), max(a, b)))
            elif btype == "K4":
                vs = [attach] if attach is not None else []
                while len(vs) < 4: vs.append(cur); cur += 1
                for a, b in combinations(vs, 2):
                    edges.add((min(a, b), max(a, b)))
            elif btype == "diamond":
                vs = [attach] if attach is not None else []
                while len(vs) < 4: vs.append(cur); cur += 1
                for i, j in [(0,1),(1,2),(2,3),(3,0),(0,2)]:
                    a, b = vs[i], vs[j]
                    edges.add((min(a, b), max(a, b)))
            else:
                k = rng.randint(3, 5)
                vs = [attach] if attach is not None else []
                while len(vs) < k: vs.append(cur); cur += 1
                for i in range(k):
                    a, b = vs[i], vs[(i + 1) % k]
                    edges.add((min(a, b), max(a, b)))
                if k >= 4:
                    a, b = vs[0], vs[2]
                    edges.add((min(a, b), max(a, b)))
        if cur > 10 or cur == 0:
            continue
        verts = set(range(cur))
        adj = {v: set() for v in verts}
        for u, v in edges:
            adj[u].add(v); adj[v].add(u)
        for mode in (0, 1):
            r = {v: rng.choice([0, 1, 2, 3]) for v in verts} if mode == 0 else \
                {v: rng.randint(0, min(3, len(adj[v]))) for v in verts}
            F = set() if rng.randrange(100) < 60 else {v for v in verts if rng.randrange(100) < 25}
            b_opt, _ = brute_free_veccon(verts, adj, F, r)
            d_opt = sum(solve_connected_free_veccon_dp(c, adj, F & c, r) for c in connected_components(verts, adj))
            assert d_opt == b_opt, (trial, mode, cur, sorted(edges), F, r, b_opt, d_opt)
            tested += 1

    # Also test the K2 + Subcase B-2 edge case explicitly!
    # R = {0, 1} (K2), B = {1, 2} (K2), F = {2}, r = {0: 2, 1: 3, 2: 0}
    v_edge = {0, 1, 2}
    a_edge = {0: {1}, 1: {0, 2}, 2: {1}}
    r_edge = {0: 2, 1: 3, 2: 0}
    F_edge = {2}
    assert solve_connected_free_veccon_dp(v_edge, a_edge, F_edge, r_edge) == 2
    assert brute_free_veccon(v_edge, a_edge, F_edge, r_edge)[0] == 2
    tested += 1

    # AUDIT.md Defect 1 regressions: cut vertex x in F placed in S still costs 1!
    # (a) P3: F = {1}, r = {0: 0, 1: 3, 2: 0} -> opt = 1
    v_p3 = {0, 1, 2}
    a_p3 = {0: {1}, 1: {0, 2}, 2: {1}}
    r_p3 = {0: 0, 1: 3, 2: 0}
    assert solve_connected_free_veccon_dp(v_p3, a_p3, {1}, r_p3) == 1
    assert brute_free_veccon(v_p3, a_p3, {1}, r_p3)[0] == 1
    tested += 1

    # (b) 5-vertex Boros-variant (r(v) <= d_G(v)): F = {1, 2}, r = {0: 2, 1: 3, 2: 2, 3: 0, 4: 1} -> opt = 1
    v_b5 = {0, 1, 2, 3, 4}
    a_b5 = {0: {1, 3}, 1: {0, 2, 4}, 2: {1, 3}, 3: {0, 2}, 4: {1}}
    r_b5 = {0: 2, 1: 3, 2: 2, 3: 0, 4: 1}
    assert all(r_b5[v] <= len(a_b5[v]) for v in v_b5)
    assert solve_connected_free_veccon_dp(v_b5, a_b5, {1, 2}, r_b5) == 1
    assert brute_free_veccon(v_b5, a_b5, {1, 2}, r_b5)[0] == 1
    tested += 1

    # Biased cut-vertex-in-F fuzzing (60 multi-block graphs with F hitting cut vertices heavily!)
    for trial in range(60):
        cur = 0
        edges = set()
        for _ in range(rng.randint(2, 4)):
            btype = rng.choice(["K2", "C4", "K4", "diamond"])
            attach = rng.randrange(cur) if cur > 0 else None
            if btype == "K2":
                v_new = cur; cur += 1
                if attach is not None:
                    edges.add((min(attach, v_new), max(attach, v_new)))
                else:
                    v2 = cur; cur += 1
                    edges.add((v_new, v2))
            elif btype == "C4":
                vs = [attach] if attach is not None else []
                while len(vs) < 4: vs.append(cur); cur += 1
                for i in range(4):
                    a, b = vs[i], vs[(i + 1) % 4]
                    edges.add((min(a, b), max(a, b)))
            elif btype == "K4":
                vs = [attach] if attach is not None else []
                while len(vs) < 4: vs.append(cur); cur += 1
                for a, b in combinations(vs, 2):
                    edges.add((min(a, b), max(a, b)))
            else:
                vs = [attach] if attach is not None else []
                while len(vs) < 4: vs.append(cur); cur += 1
                for i, j in [(0,1),(1,2),(2,3),(3,0),(0,2)]:
                    a, b = vs[i], vs[j]
                    edges.add((min(a, b), max(a, b)))
        if cur > 10:
            continue
        verts = set(range(cur))
        adj = {v: set() for v in verts}
        for u, v in edges:
            adj[u].add(v); adj[v].add(u)
        F = {v for v in verts if rng.randrange(100) < 55}
        r = {v: rng.choice([0, 1, 2, 3]) for v in verts}
        b_opt, _ = brute_free_veccon(verts, adj, F, r)
        d_opt = sum(solve_connected_free_veccon_dp(c, adj, F & c, r) for c in connected_components(verts, adj))
        assert d_opt == b_opt, (trial, cur, sorted(edges), F, r, b_opt, d_opt)
        tested += 1

    print(f"[4] End-to-end Block-Cut Tree DP + Weighted SPQR DP vs brute-force: {tested}/{tested} PASS")


def test_5cycle_of_diamonds():
    edges = set()
    cur = 5
    for i in range(5):
        j = (i + 1) % 5
        a, b = cur, cur + 1; cur += 2
        for x, y in [(i, a), (i, b), (a, b), (a, j), (b, j)]:
            edges.add((min(x, y), max(x, y)))
    verts = set(range(cur))
    adj = {v: set() for v in verts}
    for x, y in edges:
        adj[x].add(y); adj[y].add(x)
    r = {v: (3 if v < 5 else 0) for v in verts}
    opt = solve_veccon_r3_opt(cur, adj, r)
    assert opt == 3, f"Expected 3, got {opt}"
    for S in combinations(range(cur), 2):
        assert not is_feasible_2conn_cut(verts, adj, r, S)
    # Check an explicit size-3 witness works! (e.g. {0, 7, 11}: vertex 0, one in diamond (1,2), one in diamond (3,4))
    assert is_feasible_2conn_cut(verts, adj, r, {0, 7, 11})
    print(f"[5] 5-cycle of K4-e diamonds (n=15, forced C5 arcs, opt=3): PASS")


def main():
    test_mixed_cut_theorem()
    test_2pole_identities()
    test_biconnected_solver()
    test_general_veccon()
    test_5cycle_of_diamonds()
    print("PASS")


if __name__ == "__main__":
    main()
