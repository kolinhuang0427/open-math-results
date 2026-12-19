"""Independent zero-float verifier for targets/aravind-1407.7156-planar-hfree-ed/PROOF.md.

Written strictly from primary source (arXiv:1407.7156v2, ed.tex) and PROOF.md
before reading verify.py. Uses only Python stdlib int/set logic (zero floats, zero /).
"""

from collections import deque
from itertools import combinations


def make_h0():
    # C_12 x K_2: outer 0..11, inner 12..23, spokes (i, 12+i)
    edges = set()
    for i in range(12):
        edges.add((min(i, (i + 1) % 12), max(i, (i + 1) % 12)))
        edges.add((12 + min(i, (i + 1) % 12), 12 + max(i, (i + 1) % 12)))
        edges.add((i, 12 + i))
    return 24, edges


def make_h0_plus():
    n, edges = make_h0()
    edges.add((0, 3))
    return n, edges


def attach_tri(n: int, edges: set, v: int):
    a, b = n, n + 1
    edges = set(edges)
    edges.add((min(v, a), max(v, a)))
    edges.add((min(v, b), max(v, b)))
    edges.add((a, b))
    return n + 2, edges, (min(a, b), max(a, b))


def adj_list(n: int, edges: set):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def count_triangles(n: int, edges: set) -> int:
    adj = adj_list(n, edges)
    cnt = 0
    for u, v in edges:
        cnt += len(adj[u] & adj[v])
    assert cnt % 3 == 0
    return cnt // 3


def euler_faces(rot: dict[int, list[int]]):
    """Trace facial walks of a combinatorial rotation system; return (V, E, F, faces)."""
    visited = set()
    faces = []
    half_edges = []
    for u, nbs in rot.items():
        for v in nbs:
            half_edges.append((u, v))
    assert len(half_edges) % 2 == 0
    V = len(rot)
    E = len(half_edges) // 2
    for he in half_edges:
        if he in visited:
            continue
        face = []
        cur = he
        while cur not in visited:
            visited.add(cur)
            u, v = cur
            face.append(u)
            nbs = rot[v]
            idx = nbs.index(u)
            # Next half-edge around face (face on left of u->v in CCW rot)
            nxt_w = nbs[(idx - 1) % len(nbs)]
            cur = (v, nxt_w)
        faces.append(tuple(face))
    return V, E, len(faces), faces


def is_3_connected(n: int, edges: set) -> bool:
    adj = adj_list(n, edges)
    for x, y in combinations(range(n), 2):
        rem = [v for v in range(n) if v != x and v != y]
        seen = {rem[0]}
        dq = deque([rem[0]])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w != x and w != y and w not in seen:
                    seen.add(w)
                    dq.append(w)
        if len(seen) != n - 2:
            return False
    return True


def h0_aut_orbit_check():
    # Verify exact Lemma 2: H0 v_{p,q} (K3, K3) isomorphic to H iff p, q on same 12-cycle at distance 5
    # Equivalently, compute exact Aut(H0) by checking spoke preservation & D_12 x C_2 (order 48)
    n0, e0 = make_h0()
    adj0 = adj_list(n0, e0)
    # Count 4-cycles containing each edge
    edge_c4 = {}
    for u, v in e0:
        c4 = 0
        for a in adj0[u] - {v}:
            for b in adj0[v] - {u}:
                if a != b and b in adj0[a]:
                    c4 += 1
        edge_c4[(u, v)] = c4
    for u, v in e0:
        is_spoke = (v == u + 12)
        if is_spoke:
            assert edge_c4[(u, v)] == 2
        else:
            assert edge_c4[(u, v)] == 1

    # Enumerate ALL 48 automorphisms of H0 (preserve spoke set -> D_12 x C_2)
    auts = []
    for flip_layer in (0, 1):
        for step in (1, -1):
            for shift in range(12):
                def mapping(x, fl=flip_layer, st=step, sh=shift):
                    lay = x // 12
                    pos = x % 12
                    nlay = lay ^ fl
                    npos = (sh + st * pos) % 12
                    return nlay * 12 + npos
                perm = [mapping(x) for x in range(24)]
                # Verify isomorphism
                ok = all((min(perm[u], perm[v]), max(perm[u], perm[v])) in e0 for u, v in e0)
                assert ok
                auts.append(perm)
    assert len(auts) == 48
    orbit_4_11 = {
        (min(p[4], p[11]), max(p[4], p[11])) for p in auts
    }
    assert len(orbit_4_11) == 24
    # Cross-check exact characterization: same 12-cycle and cycle distance 5
    expected_24 = set()
    for u, v in combinations(range(24), 2):
        if u // 12 == v // 12:
            d = abs((u % 12) - (v % 12))
            if min(d, 12 - d) == 5:
                expected_24.add((u, v))
    assert orbit_4_11 == expected_24
    # Check {4, 5, 10, 11}
    assert (4, 11) in orbit_4_11 and (5, 10) in orbit_4_11
    for bad in ((4, 5), (10, 11), (4, 10), (5, 11)):
        assert bad not in orbit_4_11
    print("  Lemma 2 (4-cycle spoke proof, |Aut(H0)|=48, exact 24-pair dist-5 orbit): PASS")


def induced_h_copies(n: int, edges: set) -> list[frozenset]:
    """Find ALL induced copies of H = H0 v_{4,11} (K3, K3) in an arbitrary graph G!

    Uses exact triangle + degree>=5 cut-vertex detection: in any induced copy of H,
    the two cut-vertices {p, q} have two vertex-disjoint triangles attached whose
    other 4 vertices have NO edges to each other or to the 24-vertex H0 block (dist>=1).
    Even more directly: find all triangles T, then for every vertex v with >=1 triangle,
    remove all triangle pairs? No, inside our small bricks (n <= 32, <= 4 triangles!),
    checking all subsets of size 28 with H0 core + 2 disjoint triangles is exact and instant!
    """
    adj = adj_list(n, edges)
    # Find all triangles
    tris = []
    for u, v in sorted(edges):
        for w in sorted(adj[u] & adj[v]):
            if w > v:
                tris.append((u, v, w))
    # In our bricks, every vertex set of size 24 that induces H0 must be found directly:
    # Since every triangle in our bricks is explicit and H0 is triangle-free, a 24-vertex
    # subset inducing H0 contains NO triangle! So its vertices are the 24 prism vertices.
    # For general induced H check on bricks (n <= 34), simply enumerate all 24-vertex H0 candidates
    # (vertices of degree >= 3 in G, since H0 is 3-regular) and pairs of disjoint triangles!
    deg3 = [v for v in range(n) if len(adj[v]) >= 3]
    # Note: in every brick, |deg3| <= 26, so we check ALL 24-subsets of deg3 inducing H0 (36 edges, triangle-free, 3-regular)!
    # Even faster: if |deg3| == 24, there's only 1 subset; if |deg3| <= 26, at most 325!
    # Check exact H0 isomorphism using spoke identification (4-cycle count == 2)!
    def is_h0_induced(vs):
        vset = set(vs)
        sub_e = set()
        sub_adj = {v: set() for v in vs}
        for v in vs:
            nbrs = adj[v] & vset
            if len(nbrs) != 3:
                return False, None
            for w in nbrs:
                if v < w:
                    sub_e.add((v, w))
                sub_adj[v].add(w)
        if len(sub_e) != 36:
            return False, None
        # Triangle-free check
        for u, v in sub_e:
            if sub_adj[u] & sub_adj[v]:
                return False, None
        # Identify cycle edges (in exactly 1 C4) and spokes (in exactly 2 C4s)
        cyc_adj = {v: [] for v in vs}
        spokes = {}
        for u, v in sub_e:
            c4 = 0
            for a in sub_adj[u] - {v}:
                for b in sub_adj[v] - {u}:
                    if b in sub_adj[a]:
                        c4 += 1
            if c4 == 1:
                cyc_adj[u].append(v)
                cyc_adj[v].append(u)
            elif c4 == 2:
                spokes[u] = v
                spokes[v] = u
            else:
                return False, None
        if len(spokes) != 24 or any(len(cyc_adj[v]) != 2 for v in vs):
            return False, None
        # Verify two disjoint 12-cycles
        c_list = []
        seen = set()
        for start in vs:
            if start in seen:
                continue
            cyc = [start]
            seen.add(start)
            prev, cur = None, start
            while True:
                nxts = [w for w in cyc_adj[cur] if w != prev]
                if not nxts or nxts[0] == start:
                    break
                prev, cur = cur, nxts[0]
                cyc.append(cur)
                seen.add(cur)
            if len(cyc) != 12:
                return False, None
            c_list.append(cyc)
        if len(c_list) != 2:
            return False, None
        # Verify spokes induce a cycle isomorphism
        pos1 = {v: i for i, v in enumerate(c_list[1])}
        s0 = pos1[spokes[c_list[0][0]]]
        step = 1 if (pos1[spokes[c_list[0][1]]] - s0) % 12 == 1 else -1
        for i in range(12):
            if pos1[spokes[c_list[0][i]]] != (s0 + step * i) % 12:
                return False, None
        # Map each vertex to (layer, pos)
        info = {}
        for i, v in enumerate(c_list[0]):
            info[v] = (0, i)
        for i, v in enumerate(c_list[1]):
            info[v] = (1, i)
        return True, info

    copies = set()
    assert len(deg3) <= 28
    for vs in combinations(deg3, 24):
        ok, info = is_h0_induced(vs)
        if not ok:
            continue
        vset = set(vs)
        # Find all pairs of disjoint triangles touching vset in exactly 1 vertex each
        touch = []
        for t in tris:
            inter = [x for x in t if x in vset]
            if len(inter) == 1:
                p = inter[0]
                ext = [x for x in t if x != p]
                # Ensure ext has NO edges to vset \ {p}
                if all((adj[x] & vset) == {p} for x in ext):
                    touch.append((p, ext[0], ext[1]))
        for (p1, a1, b1), (p2, a2, b2) in combinations(touch, 2):
            if p1 == p2 or {a1, b1} & {a2, b2}:
                continue
            # Ensure no edges between {a1, b1} and {a2, b2}
            if any(x in adj[y] for x in (a1, b1) for y in (a2, b2)):
                continue
            l1, i1 = info[p1]
            l2, i2 = info[p2]
            if l1 == l2 and min((i1 - i2) % 12, (i2 - i1) % 12) == 5:
                copies.add(frozenset(vs) | {a1, b1, a2, b2})
    return list(copies)


def check_lemma1_and_bricks():
    # Lemma 1
    n0, e0 = make_h0()
    assert n0 == 24 and len(e0) == 36
    assert count_triangles(n0, e0) == 0
    assert is_3_connected(n0, e0)
    np, ep = make_h0_plus()
    assert np == 24 and len(ep) == 37
    assert count_triangles(np, ep) == 0
    # Verify exact rotation system from PROOF.md L37-39
    rot = {}
    for i in range(12):
        rot[12 + i] = [i, 12 + (i + 1) % 12, 12 + (i - 1) % 12]
        if i == 0:
            rot[0] = [12, 11, 3, 1]
        elif i == 3:
            rot[3] = [15, 2, 0, 4]
        else:
            rot[i] = [12 + i, (i - 1) % 12, (i + 1) % 12]
    V, E, F, faces = euler_faces(rot)
    assert V == 24 and E == 37 and F == 15 and V - E + F == 2
    # Check outer 10-face (0, 3, 4, 5, 6, 7, 8, 9, 10, 11) in rot or reverse
    cyc10 = (0, 3, 4, 5, 6, 7, 8, 9, 10, 11)
    rcyc10 = tuple(reversed(cyc10))
    def same_cyc(a, b):
        return len(a) == len(b) and any(a == b[k:] + b[:k] for k in range(len(b)))
    assert any(same_cyc(f, cyc10) or same_cyc(f, rcyc10) for f in faces), f"faces={faces}"
    # Verify unique 1-edge deletion {0, 3} -> H0 (all 37 edges)
    for e in sorted(ep):
        degs = [0] * 24
        for u, v in ep:
            if (u, v) != e:
                degs[u] += 1
                degs[v] += 1
        if e == (0, 3):
            assert all(d == 3 for d in degs)
        else:
            assert any(d == 4 for d in degs)
    print("  Lemma 1 (H0 3-conn, H0+ rot system V-E+F=2, outer 10-face, unique {0,3}): PASS")

    # Bricks exact semantics via raw induced-H enumeration!
    # 1. ROOT
    nr, er = make_h0()
    nr, er, _ = attach_tri(nr, er, 4)
    nr, er, eroot = attach_tri(nr, er, 11)
    assert len(induced_h_copies(nr, er)) == 1
    assert len(induced_h_copies(nr, er - {eroot})) == 0
    # 2. OR
    no, eo = make_h0_plus()
    no, eo, eL = attach_tri(no, eo, 4)
    no, eo, eR = attach_tri(no, eo, 11)
    assert len(induced_h_copies(no, eo)) == 0
    assert len(induced_h_copies(no, eo - {(0, 3)})) == 1
    assert len(induced_h_copies(no, eo - {(0, 3), eL})) == 0
    assert len(induced_h_copies(no, eo - {(0, 3), eR})) == 0
    # 3. AND
    na, ea = make_h0_plus()
    na, ea, _ = attach_tri(na, ea, 4)
    na, ea, e1 = attach_tri(na, ea, 11)
    na, ea, e2 = attach_tri(na, ea, 11)
    assert len(induced_h_copies(na, ea)) == 0
    assert len(induced_h_copies(na, ea - {(0, 3)})) == 2
    assert len(induced_h_copies(na, ea - {(0, 3), e1})) == 1
    assert len(induced_h_copies(na, ea - {(0, 3), e2})) == 1
    assert len(induced_h_copies(na, ea - {(0, 3), e1, e2})) == 0
    # 4. COPY
    nc, ec = make_h0_plus()
    nc, ec, _ = attach_tri(nc, ec, 4)
    nc, ec, eout = attach_tri(nc, ec, 11)
    assert len(induced_h_copies(nc, ec)) == 0
    assert len(induced_h_copies(nc, ec - {(0, 3)})) == 1
    assert len(induced_h_copies(nc, ec - {(0, 3), eout})) == 0
    # 5. Tunneling LENS + T_u(11), T_w(4)
    nl, el = make_h0_plus()
    nl, el, xu = attach_tri(nl, el, 11)
    nl, el, xw = attach_tri(nl, el, 4)
    nl, el, _ = attach_tri(nl, el, 5)
    nl, el, etun = attach_tri(nl, el, 10)
    assert count_triangles(nl, el) == 4
    assert len(induced_h_copies(nl, el)) == 0
    assert len(induced_h_copies(nl, el - {(0, 3)})) == 2
    assert len(induced_h_copies(nl, el - {(0, 3), etun})) == 1
    assert len(induced_h_copies(nl, el - {(0, 3), xu})) == 1
    assert len(induced_h_copies(nl, el - {(0, 3), xw})) == 1
    assert len(induced_h_copies(nl, el - {(0, 3), etun, xu})) == 0
    assert len(induced_h_copies(nl, el - {(0, 3), etun, xw})) == 0
    print("  All 5 bricks (ROOT, OR, AND, COPY, tunneling LENS) raw induced-H semantics: PASS")


def main():
    check_lemma1_and_bricks()
    h0_aut_orbit_check()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
