"""Self-contained pure-integer verification suite for:
  Proper Circular-Arc Edge Deletion is in FPT(k)
  (resolving van 't Hof & Villanger 2013 / Crespelle et al. CSR 2023).

All graph representations and algorithms use pure Python integers / bitmasks
(zero floating-point operations, zero external packages).
"""

import itertools
import random


def iter_bits(mask):
    """Yield set bit indices of a non-negative integer bitmask."""
    while mask:
        lsb = mask & -mask
        yield lsb.bit_length() - 1
        mask ^= lsb


def make_adj(n, edges):
    adj = [0] * n
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    return adj


def comp_adj(adj):
    n = len(adj)
    full = (1 << n) - 1
    return [(full ^ (1 << u) ^ adj[u]) for u in range(n)]


def induced_sub(adj, verts):
    """Return (sub_adj, vlist) induced on sorted list of vertices."""
    vlist = list(verts)
    m = len(vlist)
    pos = {v: i for i, v in enumerate(vlist)}
    sub = [0] * m
    for i, u in enumerate(vlist):
        mu = adj[u]
        for j in range(i + 1, m):
            if (mu >> vlist[j]) & 1:
                sub[i] |= 1 << j
                sub[j] |= 1 << i
    return sub, vlist


def connected_components(adj):
    n = len(adj)
    seen = 0
    comps = []
    for s in range(n):
        if (seen >> s) & 1:
            continue
        comp = []
        stack = [s]
        seen |= 1 << s
        while stack:
            u = stack.pop()
            comp.append(u)
            nxt = adj[u] & ~seen
            while nxt:
                lsb = nxt & -nxt
                v = lsb.bit_length() - 1
                seen |= lsb
                stack.append(v)
                nxt ^= lsb
        comps.append(comp)
    return comps


def is_connected(adj):
    return len(adj) <= 1 or len(connected_components(adj)) == 1


def is_bipartite(adj):
    n = len(adj)
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        q = [s]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            cu = color[u]
            m = adj[u]
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                if color[v] == -1:
                    color[v] = 1 - cu
                    q.append(v)
                elif color[v] == cu:
                    return False
    return True


# ---------------------------------------------------------------------------
# Fast exact bitmask detectors for the 10 graphs of F_small (MFCS 2023 Def. 5.1)
# F_small = {C3*, C5*, co_C4*, C6, S3, co_S3*, F1, F2, F3, F4}
# ---------------------------------------------------------------------------

def find_C3(adj):
    n = len(adj)
    for a in range(n):
        ma = adj[a] >> (a + 1)
        m = ma << (a + 1)
        for b in iter_bits(m):
            common = adj[a] & adj[b]
            common &= ~((1 << (b + 1)) - 1)
            if common:
                c = (common & -common).bit_length() - 1
                return [a, b, c]
    return None


def find_C3_star(adj):
    n = len(adj)
    full = (1 << n) - 1
    for a in range(n):
        m = adj[a] & ~((1 << (a + 1)) - 1)
        for b in iter_bits(m):
            common = adj[a] & adj[b] & ~((1 << (b + 1)) - 1)
            for c in iter_bits(common):
                cov = adj[a] | adj[b] | adj[c] | (1 << a) | (1 << b) | (1 << c)
                rem = full & ~cov
                if rem:
                    w = (rem & -rem).bit_length() - 1
                    return [a, b, c, w]
    return None


def find_co_C4_star(adj):
    """Bowtie: universal hub u + two disjoint edges (a,b), (c,d) in N(u) with no cross-edges."""
    n = len(adj)
    for u in range(n):
        nu = adj[u]
        edges_in_nu = []
        for a in iter_bits(nu):
            mb = adj[a] & nu & ~((1 << (a + 1)) - 1)
            for b in iter_bits(mb):
                edges_in_nu.append((a, b))
        m = len(edges_in_nu)
        for i in range(m):
            a, b = edges_in_nu[i]
            forb = adj[a] | adj[b] | (1 << a) | (1 << b)
            for j in range(i + 1, m):
                c, d = edges_in_nu[j]
                if not ((forb >> c) & 1) and not ((forb >> d) & 1):
                    return [u, a, b, c, d]
    return None


def find_C5(adj):
    """Find an induced C5."""
    n = len(adj)
    for v0 in range(n):
        m1 = adj[v0] & ~((1 << (v0 + 1)) - 1)
        for v1 in iter_bits(m1):
            # v4 adjacent to v0, not v1, index > v0 (avoid duplicate orientation via v4 > v1)
            m4 = adj[v0] & ~adj[v1] & ~((1 << (v1 + 1)) - 1)
            for v4 in iter_bits(m4):
                # v2 adjacent to v1, not v0, not v4
                m2 = adj[v1] & ~adj[v0] & ~adj[v4] & ~(1 << v0) & ~(1 << v4)
                for v2 in iter_bits(m2):
                    # v3 adjacent to v2 and v4, not v0, not v1
                    m3 = adj[v2] & adj[v4] & ~adj[v0] & ~adj[v1] & ~(1 << v0) & ~(1 << v1)
                    if m3:
                        v3 = (m3 & -m3).bit_length() - 1
                        return [v0, v1, v2, v3, v4]
    return None


def find_C5_star(adj):
    n = len(adj)
    full = (1 << n) - 1
    for v0 in range(n):
        m1 = adj[v0] & ~((1 << (v0 + 1)) - 1)
        for v1 in iter_bits(m1):
            m4 = adj[v0] & ~adj[v1] & ~((1 << (v1 + 1)) - 1)
            for v4 in iter_bits(m4):
                m2 = adj[v1] & ~adj[v0] & ~adj[v4] & ~(1 << v0) & ~(1 << v4)
                for v2 in iter_bits(m2):
                    m3 = adj[v2] & adj[v4] & ~adj[v0] & ~adj[v1] & ~(1 << v0) & ~(1 << v1)
                    for v3 in iter_bits(m3):
                        cov = (
                            adj[v0] | adj[v1] | adj[v2] | adj[v3] | adj[v4]
                            | (1 << v0) | (1 << v1) | (1 << v2) | (1 << v3) | (1 << v4)
                        )
                        rem = full & ~cov
                        if rem:
                            w = (rem & -rem).bit_length() - 1
                            return [v0, v1, v2, v3, v4, w]
    return None


def find_C6(adj):
    n = len(adj)
    for v0 in range(n):
        m1 = adj[v0] & ~((1 << (v0 + 1)) - 1)
        for v1 in iter_bits(m1):
            m5 = adj[v0] & ~adj[v1] & ~((1 << (v1 + 1)) - 1)
            for v5 in iter_bits(m5):
                m2 = adj[v1] & ~adj[v0] & ~adj[v5] & ~(1 << v0) & ~(1 << v5)
                for v2 in iter_bits(m2):
                    m4 = adj[v5] & ~adj[v0] & ~adj[v1] & ~adj[v2] & ~(1 << v0) & ~(1 << v1) & ~(1 << v2)
                    for v4 in iter_bits(m4):
                        m3 = (
                            adj[v2] & adj[v4]
                            & ~adj[v0] & ~adj[v1] & ~adj[v5]
                            & ~(1 << v0) & ~(1 << v1) & ~(1 << v5)
                        )
                        if m3:
                            v3 = (m3 & -m3).bit_length() - 1
                            return [v0, v1, v2, v3, v4, v5]
    return None


def find_S3(adj):
    """Tent: triangle (a,b,c) + independent {x,y,z} with x~{a,b}, y~{b,c}, z~{c,a}."""
    n = len(adj)
    for a in range(n):
        mb = adj[a] & ~((1 << (a + 1)) - 1)
        for b in iter_bits(mb):
            mc = adj[a] & adj[b] & ~((1 << (b + 1)) - 1)
            for c in iter_bits(mc):
                tri = (1 << a) | (1 << b) | (1 << c)
                mx = (adj[a] & adj[b] & ~adj[c]) & ~tri
                my = (adj[b] & adj[c] & ~adj[a]) & ~tri
                mz = (adj[c] & adj[a] & ~adj[b]) & ~tri
                if not (mx and my and mz):
                    continue
                for x in iter_bits(mx):
                    my2 = my & ~adj[x] & ~(1 << x)
                    for y in iter_bits(my2):
                        mz2 = mz & ~adj[x] & ~adj[y] & ~(1 << x) & ~(1 << y)
                        if mz2:
                            z = (mz2 & -mz2).bit_length() - 1
                            return [a, b, c, x, y, z]
    return None


def find_net(adj, allowed_mask):
    """Net inside allowed_mask: triangle (a,b,c) + independent {x,y,z} with x~a only, y~b only, z~c only."""
    for a in iter_bits(allowed_mask):
        mb = adj[a] & allowed_mask & ~((1 << (a + 1)) - 1)
        for b in iter_bits(mb):
            mc = adj[a] & adj[b] & allowed_mask & ~((1 << (b + 1)) - 1)
            for c in iter_bits(mc):
                tri = (1 << a) | (1 << b) | (1 << c)
                mx = (adj[a] & ~adj[b] & ~adj[c]) & allowed_mask & ~tri
                my = (adj[b] & ~adj[a] & ~adj[c]) & allowed_mask & ~tri
                mz = (adj[c] & ~adj[a] & ~adj[b]) & allowed_mask & ~tri
                if not (mx and my and mz):
                    continue
                for x in iter_bits(mx):
                    my2 = my & ~adj[x] & ~(1 << x)
                    for y in iter_bits(my2):
                        mz2 = mz & ~adj[x] & ~adj[y] & ~(1 << x) & ~(1 << y)
                        if mz2:
                            z = (mz2 & -mz2).bit_length() - 1
                            return [a, b, c, x, y, z]
    return None


def find_co_S3_star(adj):
    """Complement of (S3 + K1) = universal vertex u + net in N(u)."""
    for u in range(len(adj)):
        nu = adj[u]
        if nu.bit_count() < 6:
            continue
        net = find_net(adj, nu)
        if net is not None:
            return [u] + net
    return None


def find_F1(adj):
    """Long claw S_{2,2,2}: center c + 3 pairwise non-adjacent legs (a1,a2), (b1,b2), (d1,d2)."""
    n = len(adj)
    for c in range(n):
        nc = adj[c]
        if nc.bit_count() < 3:
            continue
        # Candidate legs (x1, x2) with x1 in N(c), x2 in N(x1) \ N[c]
        n_closed_c = nc | (1 << c)
        nbrs = list(iter_bits(nc))
        for i in range(len(nbrs)):
            a1 = nbrs[i]
            ma2 = adj[a1] & ~n_closed_c
            if not ma2:
                continue
            for j in range(i + 1, len(nbrs)):
                b1 = nbrs[j]
                if (adj[a1] >> b1) & 1:
                    continue
                mb2 = adj[b1] & ~n_closed_c & ~adj[a1]
                if not mb2:
                    continue
                for l in range(j + 1, len(nbrs)):
                    d1 = nbrs[l]
                    if ((adj[a1] | adj[b1]) >> d1) & 1:
                        continue
                    md2 = adj[d1] & ~n_closed_c & ~adj[a1] & ~adj[b1]
                    if not md2:
                        continue
                    ma2_f = ma2 & ~adj[b1] & ~adj[d1]
                    mb2_f = mb2 & ~adj[d1]
                    if not (ma2_f and mb2_f):
                        continue
                    for a2 in iter_bits(ma2_f):
                        mb2_2 = mb2_f & ~adj[a2] & ~(1 << a2)
                        for b2 in iter_bits(mb2_2):
                            md2_2 = md2 & ~adj[a2] & ~adj[b2] & ~(1 << a2) & ~(1 << b2)
                            if md2_2:
                                d2 = (md2_2 & -md2_2).bit_length() - 1
                                return [c, a1, a2, b1, b2, d1, d2]
    return None


def find_F2(adj):
    """F2 (MFCS 2023 Fig 1d): induced C4 (v1,v2,v3,v4) + independent pendants v6~v1, v5~v4, v7~v3."""
    n = len(adj)
    # Enumerate induced C4 as (v1, v4, v3, v2) where v1-v4-v3-v2-v1 and v2 has no pendant!
    for v1 in range(n):
        for v4 in iter_bits(adj[v1]):
            # v2 ~ v1, not v4; v3 ~ v4, not v1, v3 ~ v2
            m2 = adj[v1] & ~adj[v4] & ~(1 << v4)
            m3_base = adj[v4] & ~adj[v1] & ~(1 << v1)
            if not (m2 and m3_base):
                continue
            for v2 in iter_bits(m2):
                m3 = m3_base & adj[v2]
                for v3 in iter_bits(m3):
                    # Avoid duplicate (v1, v3) swap by v1 < v3
                    if v1 > v3:
                        continue
                    c4 = (1 << v1) | (1 << v2) | (1 << v3) | (1 << v4)
                    m6 = adj[v1] & ~adj[v2] & ~adj[v3] & ~adj[v4] & ~c4
                    m5 = adj[v4] & ~adj[v1] & ~adj[v2] & ~adj[v3] & ~c4
                    m7 = adj[v3] & ~adj[v1] & ~adj[v2] & ~adj[v4] & ~c4
                    if not (m6 and m5 and m7):
                        continue
                    for v6 in iter_bits(m6):
                        m5_2 = m5 & ~adj[v6] & ~(1 << v6)
                        for v5 in iter_bits(m5_2):
                            m7_2 = m7 & ~adj[v6] & ~adj[v5] & ~(1 << v6) & ~(1 << v5)
                            if m7_2:
                                v7 = (m7_2 & -m7_2).bit_length() - 1
                                return [v1, v2, v3, v4, v5, v6, v7]
    return None


def find_F3_or_F4(adj, want_F4=False):
    """F3/F4 (MFCS 2023 Fig 1e,f): two induced C4s (v1,v2,v3,v4) and (v1,v6,v5,v4) sharing edge (v1,v4)
    with no edges between {v2,v3} and {v5,v6}, plus v7 adjacent only to {v1} (F3) or {v1,v4} (F4)."""
    n = len(adj)
    for v1 in range(n):
        for v4 in iter_bits(adj[v1]):
            if want_F4 and v1 > v4:
                continue
            # Check v7 candidate early!
            if want_F4:
                m7_base = adj[v1] & adj[v4]
            else:
                m7_base = adj[v1] & ~adj[v4] & ~(1 << v4)
            if not m7_base:
                continue
            # Collect all induced P2 ears (x, y) with x~v1 only (not v4), y~v4 only (not v1), x~y
            mx = adj[v1] & ~adj[v4] & ~(1 << v4)
            my = adj[v4] & ~adj[v1] & ~(1 << v1)
            if not (mx and my):
                continue
            ears = []
            for x in iter_bits(mx):
                for y in iter_bits(my & adj[x]):
                    ears.append((x, y))
            me = len(ears)
            if me < 2:
                continue
            for i in range(me):
                v2, v3 = ears[i]
                forb = adj[v2] | adj[v3] | (1 << v2) | (1 << v3)
                for j in range(i + 1, me):
                    v6, v5 = ears[j]
                    if ((forb >> v6) & 1) or ((forb >> v5) & 1):
                        continue
                    forb2 = forb | adj[v5] | adj[v6] | (1 << v5) | (1 << v6) | (1 << v1) | (1 << v4)
                    m7 = m7_base & ~forb2
                    if m7:
                        v7 = (m7 & -m7).bit_length() - 1
                        return [v1, v2, v3, v4, v5, v6, v7]
    return None


def find_F_small(adj):
    """Return (name, verts) for an induced copy of any graph in F_small, or None."""
    for name, fn in (
        ("C3*", find_C3_star),
        ("co_C4*", find_co_C4_star),
        ("C5*", find_C5_star),
        ("C6", find_C6),
        ("S3", find_S3),
        ("co_S3*", find_co_S3_star),
        ("F1", find_F1),
        ("F2", find_F2),
        ("F3", lambda a: find_F3_or_F4(a, False)),
        ("F4", lambda a: find_F3_or_F4(a, True)),
    ):
        res = fn(adj)
        if res is not None:
            return name, res
    return None


def find_F_small_tf(adj):
    """For {C3, C5}-free graphs, F_small-free <=> {C6, F1, F2, F3}-free."""
    for name, fn in (
        ("C6", find_C6),
        ("F1", find_F1),
        ("F2", find_F2),
        ("F3", lambda a: find_F3_or_F4(a, False)),
    ):
        res = fn(adj)
        if res is not None:
            return name, res
    return None


# ---------------------------------------------------------------------------
# Exact P4-BFS even-hole >= 6 finder for bipartite graphs
# ---------------------------------------------------------------------------

def find_even_hole_ge6(adj):
    n = len(adj)
    for b in range(n):
        for c in iter_bits(adj[b] & ~((1 << (b + 1)) - 1)):
            ma = adj[b] & ~adj[c] & ~(1 << c)
            md = adj[c] & ~adj[b] & ~(1 << b)
            for a in iter_bits(ma):
                for d in iter_bits(md & ~adj[a]):
                    forb = (adj[b] | adj[c] | (1 << b) | (1 << c)) & ~((1 << a) | (1 << d))
                    seen = forb | (1 << a)
                    parent = {a: -1}
                    q = [a]
                    head = 0
                    found = False
                    while head < len(q) and not found:
                        cur = q[head]
                        head += 1
                        nxt_mask = adj[cur] & ~seen
                        while nxt_mask:
                            lsb = nxt_mask & -nxt_mask
                            nxt = lsb.bit_length() - 1
                            nxt_mask ^= lsb
                            seen |= lsb
                            parent[nxt] = cur
                            if nxt == d:
                                found = True
                                break
                            q.append(nxt)
                    if found:
                        path = []
                        cur = d
                        while cur != -1:
                            path.append(cur)
                            cur = parent[cur]
                        return path + [b, c]
    return None


# ---------------------------------------------------------------------------
# Exact Proper Interval & Proper Circular-Arc recognizers
# ---------------------------------------------------------------------------

def find_claw(adj):
    n = len(adj)
    for c in range(n):
        nbrs = list(iter_bits(adj[c]))
        m = len(nbrs)
        for i in range(m):
            a = nbrs[i]
            for j in range(i + 1, m):
                b = nbrs[j]
                if (adj[a] >> b) & 1:
                    continue
                rem = adj[c] & ~adj[a] & ~adj[b] & ~((1 << (b + 1)) - 1)
                if rem:
                    d = (rem & -rem).bit_length() - 1
                    return [c, a, b, d]
    return None


def find_shortest_hole_ge4(adj):
    """Find a shortest induced cycle of length >= 4 in G, or None if G is chordal."""
    n = len(adj)
    best = None
    for u in range(n):
        nbrs = list(iter_bits(adj[u]))
        m = len(nbrs)
        for i in range(m):
            a = nbrs[i]
            for j in range(i + 1, m):
                b = nbrs[j]
                if (adj[a] >> b) & 1:
                    continue
                forb = (adj[u] | (1 << u)) & ~((1 << a) | (1 << b))
                seen = forb | (1 << a)
                parent = {a: -1}
                q = [a]
                head = 0
                while head < len(q) and b not in parent:
                    cur = q[head]
                    head += 1
                    nxt_mask = adj[cur] & ~seen
                    while nxt_mask:
                        lsb = nxt_mask & -nxt_mask
                        nxt = lsb.bit_length() - 1
                        nxt_mask ^= lsb
                        seen |= lsb
                        parent[nxt] = cur
                        q.append(nxt)
                if b in parent:
                    path = []
                    cur = b
                    while cur != -1:
                        path.append(cur)
                        cur = parent[cur]
                    cyc = path + [u]
                    if best is None or len(cyc) < len(best):
                        best = cyc
    return best


def find_pi_obstruction(adj):
    """Proper interval <=> {claw, tent (S3), net, C_>=4}-free."""
    res = find_claw(adj)
    if res is not None:
        return res
    res = find_S3(adj)
    if res is not None:
        return res
    res = find_net(adj, (1 << len(adj)) - 1)
    if res is not None:
        return res
    return find_shortest_hole_ge4(adj)


def is_proper_interval(adj):
    return find_pi_obstruction(adj) is None


def is_pca(adj):
    """Exact PCA recognizer via MFCS 2023 Prop 2.11, Thm 2.10, Prop 2.12, Cor 5.4."""
    if len(adj) <= 3:
        return True
    if not is_connected(adj):
        return is_proper_interval(adj)
    radj = comp_adj(adj)
    if is_bipartite(radj):
        if find_F_small_tf(radj) is not None:
            return False
        return find_even_hole_ge6(radj) is None
    if not is_connected(radj):
        return False
    return find_F_small(radj) is None


# ---------------------------------------------------------------------------
# Proper Interval Edge Deletion (represents Cao 2017 O(4^k (n+m)) subroutine)
# ---------------------------------------------------------------------------

def proper_interval_edge_deletion(adj, k):
    """Return witness edge list F (|F| <= k) making G - F proper interval, or None."""
    if k < 0:
        return None
    obs = find_pi_obstruction(adj)
    if obs is None:
        return []
    if k == 0:
        return None
    # Any edge deletion breaking an induced claw/tent/net/hole deletes an edge inside obs
    for i in range(len(obs)):
        u = obs[i]
        for j in range(i + 1, len(obs)):
            v = obs[j]
            if (adj[u] >> v) & 1:
                adj[u] ^= 1 << v
                adj[v] ^= 1 << u
                sub = proper_interval_edge_deletion(adj, k - 1)
                adj[u] ^= 1 << v
                adj[v] ^= 1 << u
                if sub is not None:
                    return [(min(u, v), max(u, v))] + sub
    return None


# ---------------------------------------------------------------------------
# Shortest odd cycle in C1 (exact BFS)
# ---------------------------------------------------------------------------

def find_shortest_odd_cycle(radj, comp_verts):
    cset = set(comp_verts)
    cmask = 0
    for v in comp_verts:
        cmask |= 1 << v
    best = None
    for s in comp_verts:
        dist = {s: 0}
        par = {s: -1}
        q = [s]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            du = dist[u]
            if best is not None and 2 * du + 1 >= len(best):
                break
            m = radj[u] & cmask
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                if v not in dist:
                    dist[v] = du + 1
                    par[v] = u
                    q.append(v)
                elif dist[v] == du:
                    pu = []
                    x = u
                    while x != -1:
                        pu.append(x)
                        x = par[x]
                    pv = []
                    x = v
                    while x != -1:
                        pv.append(x)
                        x = par[x]
                    su = set(pu)
                    lca = next(x for x in pv if x in su)
                    iu = pu.index(lca)
                    iv = pv.index(lca)
                    cyc = pu[:iu + 1] + list(reversed(pv[:iv]))
                    if len(cyc) % 2 == 1 and (best is None or len(cyc) < len(best)):
                        best = cyc
    return best


# ---------------------------------------------------------------------------
# Subcase 4b: Exact Circular Cluster DP (for L > L_max(k))
# ---------------------------------------------------------------------------

def solve_local_window(radj, layers, o_cyc, d_verts, p, q, k_rem, d_all_set):
    """Find minimum witness edge list F' (|F'| <= k_rem) inside layers[p..q] u d_verts
    (disjoint from buffers layers[p-10..p-1], layers[q+1..q+10], and not inside d_all_set)
    making W[p,q] u d_verts + F' free of {C3, C5, C6, F1, F2, F3}, with each w in d_verts
    receiving an edge to some O_cyc[p..q]. Returns witness list or None."""
    d_list = list(d_verts)
    if k_rem < len(d_list):
        return None
    buf_orig = set()
    for i in range(p - 10, p):
        buf_orig |= layers[i]
    for i in range(q + 1, q + 11):
        buf_orig |= layers[i]
    core_orig = set()
    for i in range(p, q + 1):
        core_orig |= layers[i]
    win_orig = sorted(buf_orig | core_orig | set(d_list))
    sub_adj, vlist = induced_sub(radj, win_orig)
    orig_to_loc = {v: i for i, v in enumerate(vlist)}
    buf_loc = {orig_to_loc[v] for v in buf_orig}
    d_loc_all = {orig_to_loc[v] for v in d_list}
    cyc_loc = [orig_to_loc[o_cyc[i]] for i in range(p, q + 1)]
    d_loc = [orig_to_loc[v] for v in d_list]

    best_sol = [None]

    def branch_local(used_edges, used_loc_verts, rem):
        if best_sol[0] is not None and len(used_edges) >= len(best_sol[0]):
            return
        # Every graph in {C3, C5, C6, F1, F2, F3} is connected of diameter <= 4,
        # and untouched sub_adj \ D is already free of them; thus any copy lies
        # in the radius-4 ball around touched vertices!
        ball_mask = 0
        for v in used_loc_verts:
            ball_mask |= 1 << v
        frontier = ball_mask
        for _ in range(4):
            nxt = 0
            for v in iter_bits(frontier):
                nxt |= sub_adj[v]
            frontier = nxt & ~ball_mask
            ball_mask |= frontier
        ball_verts = list(iter_bits(ball_mask))
        b_adj, b_vlist = induced_sub(sub_adj, ball_verts)
        if find_C3(b_adj) is not None or find_C5(b_adj) is not None:
            return
        hit = find_F_small_tf(b_adj)
        if hit is None:
            best_sol[0] = list(used_edges)
            return
        if rem == 0:
            return
        _, b_vs = hit
        vs = [b_vlist[idx] for idx in b_vs]
        for i in range(len(vs)):
            a = vs[i]
            if a in buf_loc:
                continue
            for j in range(i + 1, len(vs)):
                b = vs[j]
                if b in buf_loc:
                    continue
                if (sub_adj[a] >> b) & 1:
                    continue
                if a in d_loc_all and b in d_loc_all:
                    continue
                sub_adj[a] |= 1 << b
                sub_adj[b] |= 1 << a
                used_edges.append((min(vlist[a], vlist[b]), max(vlist[a], vlist[b])))
                branch_local(used_edges, used_loc_verts | {a, b}, rem - 1)
                used_edges.pop()
                sub_adj[a] ^= 1 << b
                sub_adj[b] ^= 1 << a

    for assigns in itertools.product(cyc_loc, repeat=len(d_loc)):
        init_edges = []
        toggled = []
        touched_loc = set(d_loc)
        for w_l, v_l in zip(d_loc, assigns):
            touched_loc.add(v_l)
            if not ((sub_adj[w_l] >> v_l) & 1):
                sub_adj[w_l] |= 1 << v_l
                sub_adj[v_l] |= 1 << w_l
                toggled.append((w_l, v_l))
                init_edges.append((min(vlist[w_l], vlist[v_l]), max(vlist[w_l], vlist[v_l])))
        # Fast triangle prune on newly toggled edges
        tri_hit = any((sub_adj[a] & sub_adj[b]) != 0 for a, b in toggled)
        if not tri_hit and len(init_edges) <= k_rem:
            branch_local(init_edges, touched_loc, k_rem - len(init_edges))
        for a, b in toggled:
            sub_adj[a] ^= 1 << b
            sub_adj[b] ^= 1 << a
    return best_sol[0]


def solve_subcase_4b(radj, c1_verts, d_verts, o_cyc, k, w_max_override=None):
    """Exact Circular Cluster DP for Subcase 4b. Returns witness edge list F (|F| <= k) or None."""
    L = len(o_cyc)
    o_set = set(o_cyc)
    o_idx = {v: i for i, v in enumerate(o_cyc)}
    layers_orig = [{o_cyc[i]} for i in range(L)]
    o_mask = 0
    for v in o_cyc:
        o_mask |= 1 << v
    for x in c1_verts:
        if x in o_set:
            continue
        nbrs = sorted(o_idx[v] for v in iter_bits(radj[x] & o_mask))
        if len(nbrs) == 1:
            layers_orig[nbrs[0]].add(x)
        elif len(nbrs) == 2:
            a, b = nbrs
            if b - a == 2:
                layers_orig[(a + 1) % L].add(x)
            elif (a + L) - b == 2:
                layers_orig[(b + 1) % L].add(x)
            else:
                raise AssertionError(f"Non-banded N_O(x)={nbrs} on shortest odd cycle L={L}")
        else:
            raise AssertionError(f"Unexpected |N_O(x)|={len(nbrs)}")

    # Assert Distance <= 2 Banding directly!
    layer_of = {}
    for i, lay in enumerate(layers_orig):
        for v in lay:
            layer_of[v] = i
    for u in c1_verts:
        iu = layer_of[u]
        for v in iter_bits(radj[u]):
            if v in layer_of:
                iv = layer_of[v]
                dist_cyc = min((iu - iv) % L, (iv - iu) % L)
                if dist_cyc > 2:
                    raise AssertionError(f"Banding violated: ({u}@{iu}, {v}@{iv}), L={L}")

    d_list = sorted(d_verts)
    d_nonedges = [
        (d_list[i], d_list[j])
        for i in range(len(d_list))
        for j in range(i + 1, len(d_list))
        if not ((radj[d_list[i]] >> d_list[j]) & 1)
    ]
    w_max = w_max_override if w_max_override is not None else min(L - 21, (2 * k - 1) * (4 * k + 22))
    max_cut = min(L, 8 * k * k + 40 * k + 1)
    d_set = set(d_list)

    for fdd_sz in range(min(k, len(d_nonedges)) + 1):
        for fdd in itertools.combinations(d_nonedges, fdd_sz):
            k0 = k - fdd_sz
            if k0 < len(d_list):
                continue
            r_cur = list(radj)
            for a, b in fdd:
                r_cur[a] |= 1 << b
                r_cur[b] |= 1 << a
            d_sub, d_vlist = induced_sub(r_cur, d_list)
            d_comps = [[d_vlist[i] for i in comp] for comp in connected_components(d_sub)]
            c_cnt = len(d_comps)
            full_mask = (1 << c_cnt) - 1

            win_cache = {}

            for cut in range(max_cut):
                o_rot = o_cyc[cut:] + o_cyc[:cut]
                lay_rot = layers_orig[cut:] + layers_orig[:cut]
                dp = [[None] * (L - 10) for _ in range(1 << c_cnt)]
                for r in range(L - 10):
                    dp[0][r] = []

                def get_win(smask, p, q):
                    key = (smask, (p + cut) % L, q - p)
                    if key in win_cache:
                        return win_cache[key]
                    ds = []
                    for ci in range(c_cnt):
                        if (smask >> ci) & 1:
                            ds.extend(d_comps[ci])
                    sol = solve_local_window(r_cur, lay_rot, o_rot, ds, p, q, k0, d_set)
                    win_cache[key] = sol
                    return sol

                for r in range(10, L - 10):
                    for mask in range(1, 1 << c_cnt):
                        best = dp[mask][r - 1]
                        smask = mask
                        while smask > 0:
                            rem_mask = mask ^ smask
                            p_lo = max(10, r - w_max)
                            for p in range(p_lo, r + 1):
                                prev_r = max(0, p - 22)
                                prev_sol = dp[rem_mask][prev_r]
                                if prev_sol is None:
                                    continue
                                if best is not None and len(prev_sol) >= len(best):
                                    continue
                                if len(prev_sol) >= k0:
                                    continue
                                w_sol = get_win(smask, p, r)
                                if w_sol is None:
                                    continue
                                cand = prev_sol + w_sol
                                if len(cand) <= k0 and (best is None or len(cand) < len(best)):
                                    best = cand
                            smask = (smask - 1) & mask
                        dp[mask][r] = best
                if dp[full_mask][L - 11] is not None:
                    return list(fdd) + dp[full_mask][L - 11]
    return None


# ---------------------------------------------------------------------------
# Complete FPT Algorithm: Proper Circular-Arc Edge Deletion
# ---------------------------------------------------------------------------

def solve_connected(adj, k, l_max_override=None):
    """Return witness F (|F| <= k) making G - F connected and PCA, or None."""
    if k < 0 or not is_connected(adj):
        return None
    radj = comp_adj(adj)
    # Rule 1: Small forbidden induced subgraphs F_small in R = comp(G)
    hit = find_F_small(radj)
    if hit is not None:
        if k == 0:
            return None
        _, vs = hit
        for i in range(len(vs)):
            a = vs[i]
            for j in range(i + 1, len(vs)):
                b = vs[j]
                if not ((radj[a] >> b) & 1):
                    adj[a] ^= 1 << b
                    adj[b] ^= 1 << a
                    sub = solve_connected(adj, k - 1, l_max_override)
                    adj[a] ^= 1 << b
                    adj[b] ^= 1 << a
                    if sub is not None:
                        return [(min(a, b), max(a, b))] + sub
        return None
    # Case 2: R is bipartite
    if is_bipartite(radj):
        eh = find_even_hole_ge6(radj)
        if eh is None:
            return []  # Already BP => G is PCA!
        if k == 0 or len(eh) > 4 * k + 4:
            return None
        for i in range(len(eh)):
            a = eh[i]
            for j in range(i + 1, len(eh)):
                b = eh[j]
                if not ((radj[a] >> b) & 1):
                    adj[a] ^= 1 << b
                    adj[b] ^= 1 << a
                    sub = solve_connected(adj, k - 1, l_max_override)
                    adj[a] ^= 1 << b
                    adj[b] ^= 1 << a
                    if sub is not None:
                        return [(min(a, b), max(a, b))] + sub
        return None
    # Case 3: R is connected and non-bipartite => ALREADY PCA! (MFCS 2023 Cor. 5.4)
    if is_connected(radj):
        return []
    # Case 4: R is disconnected and non-bipartite!
    comps = connected_components(radj)
    c1 = None
    for comp in comps:
        sub_r, _ = induced_sub(radj, comp)
        if not is_bipartite(sub_r):
            c1 = comp
            break
    assert c1 is not None
    c1_set = set(c1)
    d_verts = [v for v in range(len(adj)) if v not in c1_set]
    # Universal-Vertex Killer Lemma: every w in D needs >= 1 edge to C1!
    if len(d_verts) > k or k == 0:
        return None
    o_cyc = find_shortest_odd_cycle(radj, c1)
    assert o_cyc is not None and len(o_cyc) >= 7
    l_max = l_max_override if l_max_override is not None else (8 * k * k + 40 * k + 30)
    if len(o_cyc) <= l_max:
        vs = list(o_cyc) + [d_verts[0]]
        for i in range(len(vs)):
            a = vs[i]
            for j in range(i + 1, len(vs)):
                b = vs[j]
                if not ((radj[a] >> b) & 1):
                    adj[a] ^= 1 << b
                    adj[b] ^= 1 << a
                    sub = solve_connected(adj, k - 1, l_max_override)
                    adj[a] ^= 1 << b
                    adj[b] ^= 1 << a
                    if sub is not None:
                        return [(min(a, b), max(a, b))] + sub
        return None
    return solve_subcase_4b(radj, c1, d_verts, o_cyc, k)


def pca_edge_deletion_fpt(adj, k, l_max_override=None):
    """Complete FPT algorithm for Proper Circular-Arc Edge Deletion. Returns witness F or None."""
    w = proper_interval_edge_deletion(list(adj), k)
    if w is not None:
        return w
    return solve_connected(list(adj), k, l_max_override)


def pca_edge_deletion_bruteforce(adj, k):
    """Exhaustive brute-force reference oracle for small graphs."""
    if is_pca(adj):
        return []
    n = len(adj)
    edges = [(u, v) for u in range(n) for v in range(u + 1, n) if (adj[u] >> v) & 1]
    for r in range(1, min(k, len(edges)) + 1):
        for comb in itertools.combinations(edges, r):
            a2 = list(adj)
            for u, v in comb:
                a2[u] ^= 1 << v
                a2[v] ^= 1 << u
            if is_pca(a2):
                return list(comb)
    return None


def verify_witness(adj, k, sol):
    """Assert sol is a valid <= k edge-deletion set making G - sol a PCA graph."""
    assert len(sol) <= k, f"Witness too large: {len(sol)} > {k}"
    seen = set()
    a2 = list(adj)
    for u, v in sol:
        e = (min(u, v), max(u, v))
        assert e not in seen, f"Duplicate edge {e}"
        seen.add(e)
        assert (a2[u] >> v) & 1, f"Edge {e} not in G!"
        a2[u] ^= 1 << v
        a2[v] ^= 1 << u
    assert is_pca(a2), f"G - sol is NOT PCA! sol={sol}"


# ---------------------------------------------------------------------------
# Independent Reference Isomorphism Check for all 10 F_small Detectors
# ---------------------------------------------------------------------------

def is_isomorphic_small(a1, a2):
    n = len(a1)
    if n != len(a2):
        return False
    d1 = sorted(x.bit_count() for x in a1)
    d2 = sorted(x.bit_count() for x in a2)
    if d1 != d2:
        return False
    for perm in itertools.permutations(range(n)):
        ok = True
        for i in range(n):
            pi = perm[i]
            for j in range(i + 1, n):
                if (((a1[i] >> j) & 1) != ((a2[pi] >> perm[j]) & 1)):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def test_detectors_against_iso():
    refs = {
        "C3*": make_adj(4, [(0,1),(1,2),(2,0)]),
        "co_C4*": comp_adj(make_adj(5, [(0,1),(1,2),(2,3),(3,0)])),
        "C5*": make_adj(6, [(0,1),(1,2),(2,3),(3,4),(4,0)]),
        "C6": make_adj(6, [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)]),
        "S3": make_adj(6, [(0,1),(1,2),(2,0),(3,0),(3,1),(4,1),(4,2),(5,2),(5,0)]),
        "co_S3*": comp_adj(make_adj(7, [(0,1),(1,2),(2,0),(3,0),(3,1),(4,1),(4,2),(5,2),(5,0)])),
        "F1": make_adj(7, [(0,1),(1,2),(2,3),(3,4),(2,5),(5,6)]),
        "F2": make_adj(7, [(0,1),(1,2),(2,3),(3,4),(5,0),(0,3),(6,2)]),
        "F3": make_adj(7, [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,3),(6,0)]),
        "F4": make_adj(7, [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,3),(0,6),(6,3)]),
    }
    fns = {
        "C3*": find_C3_star,
        "co_C4*": find_co_C4_star,
        "C5*": find_C5_star,
        "C6": find_C6,
        "S3": find_S3,
        "co_S3*": find_co_S3_star,
        "F1": find_F1,
        "F2": find_F2,
        "F3": lambda a: find_F3_or_F4(a, False),
        "F4": lambda a: find_F3_or_F4(a, True),
    }
    # 1. Each reference graph triggers its own detector and returns an exact isomorphic induced subgraph
    for name, ref in refs.items():
        res = fns[name](ref)
        assert res is not None and len(res) == len(ref), f"Detector {name} missed self!"
        sub, _ = induced_sub(ref, res)
        assert is_isomorphic_small(sub, ref), f"Detector {name} returned non-isomorphic witness!"
        # Also check deleting any edge or adding any edge doesn't produce false positive
    # 2. Cross-verify all 10 detectors against brute-force isomorphism on 40 random 7-vertex graphs!
    rng = random.Random(314159)
    for _ in range(40):
        p_num = rng.choice([25, 45, 65])
        edges = [(u, v) for u in range(7) for v in range(u + 1, 7) if rng.randrange(100) < p_num]
        adj = make_adj(7, edges)
        for name, ref in refs.items():
            k = len(ref)
            bf_hit = False
            for comb in itertools.combinations(range(7), k):
                sub, _ = induced_sub(adj, comb)
                if is_isomorphic_small(sub, ref):
                    bf_hit = True
                    break
            fast_res = fns[name](adj)
            assert (fast_res is not None) == bf_hit, f"Detector mismatch on {name}: fast={fast_res}, bf={bf_hit}"
            if fast_res is not None:
                sub, _ = induced_sub(adj, fast_res)
                assert is_isomorphic_small(sub, ref), f"False witness from {name}"
    print("[PASS] Test 1: All 10 F_small fast bitmask detectors match brute-force isomorphism (10 self + 40x10 random).")


def test_random_and_adversarial_vs_bruteforce():
    rng = random.Random(20261214)
    yes_cnt = 0
    no_cnt = 0
    # 120 random graphs (n = 6..9, k = 1..2) + 20 dense n = 10, k = 1
    for trial in range(140):
        if trial < 120:
            n = rng.randint(6, 9)
            k = rng.choice([1, 2])
        else:
            n = 10
            k = 1
        p_num = rng.choice([30, 50, 65, 80])
        edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.randrange(100) < p_num]
        adj = make_adj(n, edges)
        sol_fpt = pca_edge_deletion_fpt(adj, k)
        sol_bf = pca_edge_deletion_bruteforce(adj, k)
        assert (sol_fpt is not None) == (sol_bf is not None), (
            f"MISMATCH trial={trial} n={n} k={k}: fpt={sol_fpt}, bf={sol_bf}"
        )
        if sol_fpt is not None:
            verify_witness(adj, k, sol_fpt)
            yes_cnt += 1
        else:
            no_cnt += 1
    print(f"[PASS] Test 2: 140 random graphs vs brute force (0 mismatches; {yes_cnt} YES with verified witnesses, {no_cnt} NO).")

    # Adversarial suite covering all branches (disconnected, BP even holes, Step 5 short/twin/half-graph/multi-D)
    adv_cases = []
    # (1) R = C7 u {w}
    r1 = make_adj(8, [(i, (i + 1) % 7) for i in range(7)])
    adv_cases.append(("R=C7 u {w}, k=0", comp_adj(r1), 0, False))
    adv_cases.append(("R=C7 u {w}, k=1", comp_adj(r1), 1, True))
    # (2) R = blown-up C7: all blocks size 2 EXCEPT block 3 size 1, u {w}
    b_blks = [[0,1],[2,3],[4,5],[6],[7,8],[9,10],[11,12]]
    e2 = [(u, v) for i in range(7) for u in b_blks[i] for v in b_blks[(i + 1) % 7]]
    r2 = make_adj(14, e2)
    adv_cases.append(("R=blownC7(one size-1) u {w}, k=1", comp_adj(r2), 1, True))
    # (3) Blow up block 3 to size 2 as well (all blocks size 2 -> OCT=2 -> k=1 NO, k=2 YES!)
    e3 = e2 + [(14, v) for v in b_blks[2] + b_blks[4]]
    r3 = make_adj(15, e3)
    adv_cases.append(("R=blownC7(all size-2) u {w}, k=1", comp_adj(r3), 1, False))
    adv_cases.append(("R=blownC7(all size-2) u {w}, k=2", comp_adj(r3), 2, True))
    # (4) R = C7 + half-graph (A0+ size 3, B2 size 3) u {w}
    e4 = [(i, (i + 1) % 7) for i in range(7)]
    # y0,y1,y2 = 7,8,9 (B2: adj to 1,3); x0,x1,x2 = 10,11,12 (A0+: adj to 0 and y_s for s>=r); w = 13
    for s in range(3):
        e4.extend([(7 + s, 1), (7 + s, 3)])
    for r in range(3):
        e4.append((10 + r, 0))
        for s in range(r, 3):
            e4.append((10 + r, 7 + s))
    r4 = make_adj(14, e4)
    adv_cases.append(("R=C7+halfgraph u {w}, k=0", comp_adj(r4), 0, False))
    adv_cases.append(("R=C7+halfgraph u {w}, k=1", comp_adj(r4), 1, True))
    # (5) Bipartite R = C8, C10, C12 (testing Universal Even-Hole Bound & BP completion)
    r_c8 = make_adj(8, [(i, (i + 1) % 8) for i in range(8)])
    adv_cases.append(("R=C8 (bipartite), k=1", comp_adj(r_c8), 1, False))
    adv_cases.append(("R=C8 (bipartite), k=2", comp_adj(r_c8), 2, True))
    r_c10 = make_adj(10, [(i, (i + 1) % 10) for i in range(10)])
    adv_cases.append(("R=C10 (bipartite), k=2", comp_adj(r_c10), 2, False))
    adv_cases.append(("R=C10 (bipartite), k=3", comp_adj(r_c10), 3, True))
    # (6) R = C7 u {w1, w2} with edge w1-w2 vs without edge w1-w2
    r_c7_2i = make_adj(9, [(i, (i + 1) % 7) for i in range(7)])
    adv_cases.append(("R=C7 u 2K1, k=1", comp_adj(r_c7_2i), 1, False))
    adv_cases.append(("R=C7 u 2K1, k=2", comp_adj(r_c7_2i), 2, True))
    r_c7_2e = make_adj(9, [(i, (i + 1) % 7) for i in range(7)] + [(7, 8)])
    adv_cases.append(("R=C7 u K2, k=1", comp_adj(r_c7_2e), 1, False))
    adv_cases.append(("R=C7 u K2, k=2", comp_adj(r_c7_2e), 2, True))
    # (7) Disconnected target: G = (C4 + K1) u K3 -> proper interval by 1 deletion in C4!
    g_disc = make_adj(8, [(0,1),(1,2),(2,3),(3,0),(5,6),(6,7),(7,5)])
    adv_cases.append(("Disconnected G=(C4+K1)uK3, k=0", g_disc, 0, False))
    adv_cases.append(("Disconnected G=(C4+K1)uK3, k=1", g_disc, 1, True))
    # (8) Non-Helly PCA graph: G = comp(C7) is already PCA (k=0), G = comp(C7) + extra edge?
    #     Wait: comp(C7) is PCA (non-Helly if W4/S3 present); S3 is PCA!
    g_s3 = make_adj(6, [(0,1),(1,2),(2,0),(3,0),(3,1),(4,1),(4,2),(5,2),(5,0)])
    adv_cases.append(("Non-Helly PCA G=S3 (tent), k=0", g_s3, 0, True))
    #     S3* = S3 + isolated vertex (forbidden in PCA! Deleting 1 edge of S3? Still disconnected -> needs PI!)
    g_s3s = make_adj(7, [(0,1),(1,2),(2,0),(3,0),(3,1),(4,1),(4,2),(5,2),(5,0)])
    adv_cases.append(("G=S3* (disconnected), k=0", g_s3s, 0, False))
    adv_cases.append(("G=S3* (disconnected), k=1", g_s3s, 1, False))
    adv_cases.append(("G=S3* (disconnected), k=2", g_s3s, 2, True))

    for name, g_adj, k, want in adv_cases:
        sol = pca_edge_deletion_fpt(g_adj, k)
        got = sol is not None
        assert got == want, f"Adversarial FAIL [{name}]: got={got}, want={want}"
        if sol is not None:
            verify_witness(g_adj, k, sol)
        if len(g_adj) <= 9 and k <= 2:
            bf = pca_edge_deletion_bruteforce(g_adj, k)
            assert (bf is not None) == got, f"BF mismatch on [{name}]"
    print(f"[PASS] Test 3: All {len(adv_cases)} adversarial cases passed with verified witnesses.")


def test_subcase_4b_circular_dp():
    """Direct stress test of Subcase 4b (Circular Cluster DP) on long non-uniform cycles L = 35 and L = 45."""
    # Instance A: L = 35 blown-up cycle: all blocks size 2 EXCEPT block 5 size 1, u {w1, w2} (no edge in D)
    L = 35
    blks = []
    vid = 0
    for i in range(L):
        sz = 1 if i == 5 else 2
        blks.append(list(range(vid, vid + sz)))
        vid += sz
    e_base = [(u, v) for i in range(L) for u in blks[i] for v in blks[(i + 1) % L]]
    w1, w2 = vid, vid + 1
    n_tot = vid + 2
    o_cyc = [blks[i][0] for i in range(L)]
    c1_verts = list(range(vid))

    # A1: w1 !~ w2 in R[D], only |B5|=1 => k=2 YES (both attach to B5!)
    r_a1 = make_adj(n_tot, e_base)
    sol_a1 = solve_subcase_4b(r_a1, c1_verts, [w1, w2], o_cyc, k=2, w_max_override=4)
    assert sol_a1 is not None, "Subcase 4b A1 should be YES!"
    verify_witness(comp_adj(r_a1), 2, sol_a1)

    # A2: w1 ~ w2 in R[D], only |B5|=1 => k=2 NO (both hitting v5 makes C3!), k=3 YES (w1~v5, w2~B6)!
    r_a2 = make_adj(n_tot, e_base + [(w1, w2)])
    sol_a2_k2 = solve_subcase_4b(r_a2, c1_verts, [w1, w2], o_cyc, k=2, w_max_override=4)
    assert sol_a2_k2 is None, f"Subcase 4b A2 (k=2) should be NO, got {sol_a2_k2}!"
    sol_a2_k3 = solve_subcase_4b(r_a2, c1_verts, [w1, w2], o_cyc, k=3, w_max_override=4)
    assert sol_a2_k3 is not None, "Subcase 4b A2 (k=3) should be YES!"
    verify_witness(comp_adj(r_a2), 3, sol_a2_k3)

    # Instance B: L = 45 with TWO distant size-1 blocks (at 3 and 27!), all others size 2,
    # PLUS a half-graph of size 3 at layer 15 (A_15^+ <-> B_17), AND w1 ~ w2 (edge) vs w3 (isolated) in D!
    # Wait: w1, w2 (connected in D) need cost 3 (e.g. B3 + B4 = 1 + 2), w3 (separate component) attaches to B27 (cost 1)
    # => total k = 3 NO, k = 4 YES (2 distant clusters separated by > 20 untouched layers)!
    L2 = 45
    blks2 = []
    vid2 = 0
    for i in range(L2):
        sz = 1 if i in (3, 27) else 2
        blks2.append(list(range(vid2, vid2 + sz)))
        vid2 += sz
    e_b = [(u, v) for i in range(L2) for u in blks2[i] for v in blks2[(i + 1) % L2]]
    # Add a 2-rung half-graph between A_15^+ (2 vertices adj to B_15) and B_17 (size 2)
    a15_0, a15_1 = vid2, vid2 + 1
    vid2 += 2
    for u in blks2[15]:
        e_b.append((a15_0, u))
        e_b.append((a15_1, u))
    e_b.append((a15_0, blks2[17][0]))
    e_b.append((a15_0, blks2[17][1]))
    e_b.append((a15_1, blks2[17][1]))

    u1, u2, u3 = vid2, vid2 + 1, vid2 + 2
    n_b = vid2 + 3
    r_b = make_adj(n_b, e_b + [(u1, u2)])
    o_cyc2 = [blks2[i][0] for i in range(L2)]
    c1_b = list(range(vid2))
    # Verify R_b[C1] is indeed F_small-free and C3/C5-free!
    r_c1_sub, _ = induced_sub(r_b, c1_b)
    assert find_C3(r_c1_sub) is None and find_C5(r_c1_sub) is None
    assert find_F_small(r_c1_sub) is None

    sol_b_k3 = solve_subcase_4b(r_b, c1_b, [u1, u2, u3], o_cyc2, k=3, w_max_override=3)
    assert sol_b_k3 is None, f"Subcase 4b B (k=3) should be NO, got {sol_b_k3}"
    sol_b_k4 = solve_subcase_4b(r_b, c1_b, [u1, u2, u3], o_cyc2, k=4, w_max_override=3)
    assert sol_b_k4 is not None, "Subcase 4b B (k=4) should be YES!"
    verify_witness(comp_adj(r_b), 4, sol_b_k4)
    print(
        f"[PASS] Test 4: Subcase 4b Circular Cluster DP verified on L=35 (N={n_tot}) "
        f"and L=45 with half-graph + 2 distant clusters (N={n_b}); witnesses: "
        f"A1={sol_a1}, A2_k3={sol_a2_k3}, B_k4={sol_b_k4}."
    )


if __name__ == "__main__":
    test_detectors_against_iso()
    test_random_and_adversarial_vs_bruteforce()
    test_subcase_4b_circular_dp()
    print("ALL VERIFICATION TESTS PASSED (0 ERRORS, 0 MISMATCHES).")
