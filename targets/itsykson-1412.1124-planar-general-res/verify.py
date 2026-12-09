"""Exact pure-stdlib verifier for PROOF.md (General DAG-like Resolution Complexity of ARROWS psi_n).

Zero floats, zero complex numbers, zero ast.Div (/), zero negative ast.Pow.
Run with: .venv/bin/python -B -W error -u targets/itsykson-1412.1124-planar-general-res/verify.py
"""
import ast
import collections
from fractions import Fraction
from pathlib import Path
import random
import sys


# ---------------------------------------------------------------------------
# Core exact definitions (Sections 1-3 of PROOF.md)
# ---------------------------------------------------------------------------

def clamp1(t):
    if t <= -1:
        return -1
    if t >= 1:
        return 1
    return 0


def strict_allowed(x, y, n):
    """Exact A^strict(x, y) from arXiv:1412.1124v1 §4 (parts/ppad.tex)."""
    allowed = set(range(8))
    if y == 0:
        allowed &= {1, 2, 3}
    if x == n - 1:
        allowed &= {3, 4, 5}
    if y == n - 1:
        allowed &= {5, 6, 7}
    if x == 0:
        allowed &= {7, 0, 1}
    return allowed


def weak_allowed(x, y, n):
    """Exact A^weak(x, y) from arXiv:1412.1124v1 §3.2 & Appendix A."""
    allowed = set(range(8))
    if y == 0:
        allowed &= {0, 1, 2, 3, 4}
    if x == n - 1:
        allowed &= {2, 3, 4, 5, 6}
    if y == n - 1:
        allowed &= {4, 5, 6, 7, 0}
    if x == 0:
        allowed &= {6, 7, 0, 1, 2}
    return allowed


def alive_set(x, y, n):
    """Exact A_alive^strict(x, y) from Section 6.1 of PROOF.md."""
    def side_set(base, d):
        if d >= 3:
            return set(range(8))
        return {(base + k) % 8 for k in range(-d, 3 + d)}

    res = set(range(8))
    res &= side_set(1, y)
    res &= side_set(3, n - 1 - x)
    res &= side_set(5, n - 1 - y)
    res &= side_set(7, x)
    return res


def phi_z(x, y, xz, yz):
    """Exact developed frame phi_z(x, y) in Z_8 (Section 2.1)."""
    dx = x - xz
    dy = y - yz
    if dx > 0 and dy < 0:
        return 3
    if dx > 0 and dy == 0:
        return 4
    if dx > 0 and dy > 0:
        return 5
    if dx == 0 and dy > 0:
        return 6
    if dx < 0 and dy > 0:
        return 7
    if dx < 0 and dy == 0:
        return 0
    if dx < 0 and dy < 0:
        return 1
    if dx == 0 and dy < 0:
        return 2
    raise ValueError("phi_z undefined at vortex z")


def tau_edge(u, v, xz, yz):
    """Exact cut shift tau_z(u -> v) in {-1, 0, +1} (Section 2.1)."""
    x1, y1 = u
    x2, y2 = v
    dx = x2 - x1
    dy = y2 - y1
    assert abs(dx) + abs(dy) == 1
    # East rays 1, 2
    if dx == 0 and x1 >= xz + 1:
        if (y1 == yz - 1 and y2 == yz) or (y1 == yz and y2 == yz + 1):
            return 1
        if (y1 == yz and y2 == yz - 1) or (y1 == yz + 1 and y2 == yz):
            return -1
    # North rays 3, 4
    if dy == 0 and y1 >= yz + 1:
        if (x1 == xz + 1 and x2 == xz) or (x1 == xz and x2 == xz - 1):
            return 1
        if (x1 == xz and x2 == xz + 1) or (x1 == xz - 1 and x2 == xz):
            return -1
    # West rays 5, 6
    if dx == 0 and x1 <= xz - 1:
        if (y1 == yz + 1 and y2 == yz) or (y1 == yz and y2 == yz - 1):
            return 1
        if (y1 == yz and y2 == yz + 1) or (y1 == yz - 1 and y2 == yz):
            return -1
    # South rays 7, 8
    if dy == 0 and y1 <= yz - 1:
        if (x1 == xz - 1 and x2 == xz) or (x1 == xz and x2 == xz + 1):
            return 1
        if (x1 == xz and x2 == xz - 1) or (x1 == xz + 1 and x2 == xz):
            return -1
    return 0


def boundary_window(x, y, n, xz, yz):
    """Exact W_z(x, y) = [lo_z, hi_z] in [-2, 2] (Section 3)."""
    allowed = strict_allowed(x, y, n)
    p = phi_z(x, y, xz, yz)
    vals = [a for a in range(-2, 3) if (a + p) % 8 in allowed]
    assert vals and vals == list(range(min(vals), max(vals) + 1))
    assert min(vals) <= 0 <= max(vals)
    return min(vals), max(vals)


def in_corners(x, y, n):
    """Membership in B_corners (4 disjoint 12x12 corner blocks, Section 6.1)."""
    return (
        (x <= 11 and y <= 11)
        or (x >= n - 12 and y <= 11)
        or (x >= n - 12 and y >= n - 12)
        or (x <= 11 and y >= n - 12)
    )


def canonical_rep(x, y, val, n, xz, yz):
    """Exact canonical integer representative a_c in [-5, 4] (Section 6.2)."""
    p = phi_z(x, y, xz, yz)
    if y <= 10:
        p_lift = 2 + clamp1(x - xz)
        assert p_lift % 8 == p
        lo_f = 1 - y if y <= 2 else -2
        hi_f = 3 + y if y <= 2 else 5
        cands = [f for f in range(lo_f, hi_f + 1) if f % 8 == val]
        assert len(cands) == 1
        a = cands[0] - p_lift
        assert -5 <= a <= 4
        return a
    if n - 1 - x <= 10:
        d = n - 1 - x
        p_lift = 4 + clamp1(y - yz)
        assert p_lift % 8 == p
        lo_f = 3 - d if d <= 2 else 0
        hi_f = 5 + d if d <= 2 else 7
        cands = [f for f in range(lo_f, hi_f + 1) if f % 8 == val]
        assert len(cands) == 1
        a = cands[0] - p_lift
        assert -5 <= a <= 4
        return a
    if n - 1 - y <= 10:
        d = n - 1 - y
        p_lift = 6 - clamp1(x - xz)
        assert p_lift % 8 == p
        lo_f = 5 - d if d <= 2 else 2
        hi_f = 7 + d if d <= 2 else 9
        cands = [f for f in range(lo_f, hi_f + 1) if f % 8 == val]
        assert len(cands) == 1
        a = cands[0] - p_lift
        assert -5 <= a <= 4
        return a
    if x <= 10:
        p_lift = 8 - clamp1(y - yz)
        assert p_lift % 8 == p
        lo_f = 7 - x if x <= 2 else 4
        hi_f = 9 + x if x <= 2 else 11
        cands = [f for f in range(lo_f, hi_f + 1) if f % 8 == val]
        assert len(cands) == 1
        a = cands[0] - p_lift
        assert -5 <= a <= 4
        return a
    a = (val - p) % 8
    if a > 4:
        a -= 8
    assert -3 <= a <= 4
    return a


def dial_shortest_paths(n, xz, yz, src, reverse=False):
    """Exact Dial shortest-path distances in G_n - z (0-1-2 edge weights)."""
    dist = {src: 0}
    max_d = 4 * n
    buckets = [[] for _ in range(max_d + 1)]
    buckets[0].append(src)
    for d in range(max_d + 1):
        bkt = buckets[d]
        while bkt:
            u = bkt.pop()
            if dist[u] < d:
                continue
            ux, uy = u
            for nx, ny in ((ux + 1, uy), (ux - 1, uy), (ux, uy + 1), (ux, uy - 1)):
                if 0 <= nx < n and 0 <= ny < n and (nx, ny) != (xz, yz):
                    if reverse:
                        w = 1 - tau_edge((nx, ny), u, xz, yz)
                    else:
                        w = 1 - tau_edge(u, (nx, ny), xz, yz)
                    nd = d + w
                    if nd < dist.get((nx, ny), 10**9):
                        dist[(nx, ny)] = nd
                        buckets[nd].append((nx, ny))
    return dist


# ---------------------------------------------------------------------------
# Suite 1: Frame Compatibility & Exact Distance Lemma (Lemmas 2.1, 2.2)
# ---------------------------------------------------------------------------

def suite1_frame_and_distance():
    for n in (20, 32, 44):
        vortices = [(n // 2, n // 2), (n // 3, (2 * n) // 3), (3, n - 4)]
        for xz, yz in vortices:
            for x in range(n):
                for y in range(n):
                    if (x, y) == (xz, yz):
                        continue
                    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= nx < n and 0 <= ny < n and (nx, ny) != (xz, yz):
                            t = tau_edge((x, y), (nx, ny), xz, yz)
                            assert t == -tau_edge((nx, ny), (x, y), xz, yz)
                            assert (phi_z(nx, ny, xz, yz) - phi_z(x, y, xz, yz)) % 8 == (t % 8)
                            # Verify all 4 clamped potential edge inequalities Q_{sx,sy}(e) >= 0
                            for sx in (-1, 1):
                                for sy in (-1, 1):
                                    phi_u = sx * clamp1(x - xz) + sy * clamp1(y - yz)
                                    phi_v = sx * clamp1(nx - xz) + sy * clamp1(ny - yz)
                                    q_val = (1 - t) - sx * (nx - x) - sy * (ny - y) + phi_v - phi_u
                                    assert q_val >= 0

            # Exact Dial shortest paths from representative vertices (including vortex ring)
            test_srcs = [
                (xz + 1, yz - 1),
                (xz - 1, yz + 1),
                (xz, 0),
                (0, yz),
                (n - 1, n - 1),
            ]
            tight_seen = False
            for src in test_srcs:
                if src == (xz, yz):
                    continue
                dist = dial_shortest_paths(n, xz, yz, src)
                assert len(dist) == n * n - 1
                for q, dq in dist.items():
                    l1 = abs(q[0] - src[0]) + abs(q[1] - src[1])
                    assert dq >= l1 - 4
                    if dq == l1 - 4:
                        tight_seen = True
            assert tight_seen, "Tightness d_z(p, q) = ||p - q||_1 - 4 not witnessed"
    print("Suite 1 PASS: Lemmas 2.1 & 2.2 (frame, 4 potentials, exact Dial distance & tightness)")


# ---------------------------------------------------------------------------
# Suite 2: Half-Plane Refinement on All Four Sides (Lemma 2.3)
# ---------------------------------------------------------------------------

def suite2_half_plane_refinement():
    n = 36
    xz, yz = 18, 17  # dep_side(z) in {17, 18} >= 15 on all 4 sides
    assert min(yz, n - 1 - xz, n - 1 - yz, xz) >= 15

    sides = [
        ("bot", lambda x, y: y, lambda x, y: 2 + clamp1(x - xz)),
        ("right", lambda x, y: n - 1 - x, lambda x, y: 4 + clamp1(y - yz)),
        ("top", lambda x, y: n - 1 - y, lambda x, y: 6 - clamp1(x - xz)),
        ("left", lambda x, y: x, lambda x, y: 8 - clamp1(y - yz)),
    ]
    for name, dep_fn, lift_fn in sides:
        # Pick 8 diverse vertices with dep in [0, 10], spanning both sides of the ray
        if name == "bot":
            pts = [(xz - 5, 0), (xz - 1, 2), (xz, 0), (xz, 5), (xz + 1, 1), (xz + 4, 10), (12, 3), (n - 13, 0)]
        elif name == "right":
            pts = [(n - 1, yz - 4), (n - 3, yz - 1), (n - 1, yz), (n - 6, yz), (n - 2, yz + 1), (n - 11, yz + 5), (n - 4, 12), (n - 1, n - 13)]
        elif name == "top":
            pts = [(xz - 5, n - 1), (xz - 1, n - 3), (xz, n - 1), (xz, n - 6), (xz + 1, n - 2), (xz + 4, n - 11), (12, n - 4), (n - 13, n - 1)]
        else:
            pts = [(0, yz - 4), (2, yz - 1), (0, yz), (5, yz), (1, yz + 1), (10, yz + 5), (3, 12), (0, n - 13)]
        for u1 in pts:
            assert 0 <= dep_fn(*u1) <= 10
            dist = dial_shortest_paths(n, xz, yz, u1)
            for x2 in range(n):
                for y2 in range(n):
                    if (x2, y2) == (xz, yz):
                        continue
                    if 0 <= dep_fn(x2, y2) <= 10:
                        rhs = abs(dep_fn(x2, y2) - dep_fn(*u1)) + lift_fn(*u1) - lift_fn(x2, y2)
                        assert dist[(x2, y2)] >= rhs
    print("Suite 2 PASS: Lemma 2.3 (half-plane distance refinement on all 4 sides)")


# ---------------------------------------------------------------------------
# Suite 3: Forced Boundary Sheet & Explicit Gauge Shifts (Lemmas 3.1, 4.1)
# ---------------------------------------------------------------------------

def suite3_boundary_sheet_and_gauge():
    n = 30
    xz, yz = 14, 15
    # 1. Check Lemma 3.1 edge condition |a_v - a_u + tau_z(u->v)| <= 2 on EVERY boundary edge
    bdy = [(x, y) for x in range(n) for y in range(n) if x in (0, n - 1) or y in (0, n - 1)]
    bdy_set = set(bdy)
    for u in bdy:
        lou, hiu = boundary_window(u[0], u[1], n, xz, yz)
        assert -2 <= lou <= 0 <= hiu <= 2
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            v = (u[0] + dx, u[1] + dy)
            if v in bdy_set:
                lov, hiv = boundary_window(v[0], v[1], n, xz, yz)
                t = tau_edge(u, v, xz, yz)
                for au in range(lou, hiu + 1):
                    for av in range(lov, hiv + 1):
                        assert abs(av - au + t) <= 2

    # 2. Check Lemma 4.1 for all 4 single-step directions (+e1, -e1, +e2, -e2)
    def psi_right(x, y, ax, ay):
        if x in (ax, ax + 1):
            if y >= ay + 1:
                return 1
            if y <= ay - 1:
                return -1
        return 0

    def psi_up(x, y, ax, ay):
        if y in (ay, ay + 1):
            if x >= ax + 1:
                return -1
            if x <= ax - 1:
                return 1
        return 0

    moves = [
        ((xz, yz), (xz + 1, yz), lambda x, y: psi_right(x, y, xz, yz)),
        ((xz, yz), (xz - 1, yz), lambda x, y: -psi_right(x, y, xz - 1, yz)),
        ((xz, yz), (xz, yz + 1), lambda x, y: psi_up(x, y, xz, yz)),
        ((xz, yz), (xz, yz - 1), lambda x, y: -psi_up(x, y, xz, yz - 1)),
    ]
    for z, zp, psi_fn in moves:
        for x in range(n):
            for y in range(n):
                if (x, y) in (z, zp):
                    continue
                pv = psi_fn(x, y)
                assert pv in (-1, 0, 1)
                assert (phi_z(x, y, zp[0], zp[1]) - phi_z(x, y, z[0], z[1])) % 8 == (pv % 8)
                if (x, y) in bdy_set:
                    lo1, hi1 = boundary_window(x, y, n, z[0], z[1])
                    lo2, hi2 = boundary_window(x, y, n, zp[0], zp[1])
                    assert (lo2, hi2) == (lo1 - pv, hi1 - pv)
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < n and (nx, ny) not in (z, zp):
                        t1 = tau_edge((x, y), (nx, ny), z[0], z[1])
                        t2 = tau_edge((x, y), (nx, ny), zp[0], zp[1])
                        assert t2 - t1 == psi_fn(nx, ny) - pv
    print("Suite 3 PASS: Lemmas 3.1 & 4.1 (forced boundary sheet & all 4 single-step gauge shifts)")


# ---------------------------------------------------------------------------
# Suite 4: 1-Vertex Islands, Terms, and Explicit McShane-Whitney Label States
# ---------------------------------------------------------------------------

def suite4_islands_and_mcshane():
    n = 48
    xz, yz = 24, 24
    bdy = [(x, y) for x in range(n) for y in range(n) if x in (0, n - 1) or y in (0, n - 1)]
    bdy_win = {b: boundary_window(b[0], b[1], n, xz, yz) for b in bdy}

    # Check A_alive^strict subseteq A^strict subseteq A^weak everywhere
    for x in range(n):
        for y in range(n):
            al = alive_set(x, y, n)
            st = strict_allowed(x, y, n)
            wk = weak_allowed(x, y, n)
            assert al and al <= st <= wk

    # Construct an adversarial dense island packing including boundary & ray-aligned cells
    forced = [(xz, 0), (n - 1, yz), (xz, n - 1), (0, yz)]
    islands = list(forced)
    rng = random.Random(2026)
    cands = [(x, y) for x in range(n) for y in range(n) if (x, y) != (xz, yz) and not in_corners(x, y, n)]
    # Prioritize layers 0..10 first to stress boundary-island interactions
    cands.sort(key=lambda p: (min(p[0], n - 1 - p[0], p[1], n - 1 - p[1]), rng.randrange(10**9)))
    for c in cands:
        if all(abs(c[0] - o[0]) + abs(c[1] - o[1]) >= 22 for o in islands):
            islands.append(c)

    d_from = {c: dial_shortest_paths(n, xz, yz, c, reverse=False) for c in islands}
    d_to = {c: dial_shortest_paths(n, xz, yz, c, reverse=True) for c in islands}

    for trial in range(4):
        assign = {c: rng.choice(sorted(alive_set(c[0], c[1], n))) for c in islands}
        reps = {c: canonical_rep(c[0], c[1], assign[c], n, xz, yz) for c in islands}
        # Verify Lemma 6.1(1): unpebbled boundary <-> island >= 0
        for c in islands:
            ac = reps[c]
            for b in bdy:
                lob, hib = bdy_win[b]
                assert d_from[c][b] + ac - lob >= 0
                assert d_to[c][b] + hib - ac >= 0
        # Verify Lemma 6.1(2): distinct islands tau >= 1 (and >= 14 on boundary)
        for i, c1 in enumerate(islands):
            for j, c2 in enumerate(islands):
                if i == j:
                    continue
                diff = d_from[c1][c2] + reps[c1] - reps[c2]
                assert diff // 8 >= 1
                if c1 in bdy_win and c2 in bdy_win:
                    assert diff >= 14

        # Construct explicit McShane-Whitney label state h with s_nu = 0 (Lemma 3.2 & 6.2(a))
        h = {}
        min_init = 10**9
        for b in bdy:
            hib = reps[b] if b in reps else bdy_win[b][1]
            h[b] = hib
            min_init = min(min_init, hib)
        for c in islands:
            h[c] = reps[c]
            min_init = min(min_init, reps[c])
        pq = collections.defaultdict(list)
        for u, val in h.items():
            pq[val - min_init].append(u)
        for key in range(4 * n + 1):
            bkt = pq[key]
            while bkt:
                u = bkt.pop()
                hu = key + min_init
                if h[u] < hu:
                    continue
                ux, uy = u
                for nx, ny in ((ux + 1, uy), (ux - 1, uy), (ux, uy + 1), (ux, uy - 1)):
                    if 0 <= nx < n and 0 <= ny < n and (nx, ny) != (xz, yz):
                        nh = hu + (1 - tau_edge(u, (nx, ny), xz, yz))
                        if nh < h.get((nx, ny), 10**9):
                            h[(nx, ny)] = nh
                            pq[nh - min_init].append((nx, ny))
        assert len(h) == n * n - 1
        # Verify EVERY single vertex and edge constraint of ARROWS on G_n - z!
        for x in range(n):
            for y in range(n):
                if (x, y) == (xz, yz):
                    continue
                f_xy = (h[(x, y)] + phi_z(x, y, xz, yz)) % 8
                assert f_xy in alive_set(x, y, n)
                if (x, y) in assign:
                    assert f_xy == assign[(x, y)]
                if (x, y) in bdy_win:
                    lob, hib = bdy_win[(x, y)]
                    assert lob <= h[(x, y)] <= hib
                    assert f_xy in strict_allowed(x, y, n) <= weak_allowed(x, y, n)
                for nx, ny in ((x + 1, y), (x, y + 1)):
                    if nx < n and ny < n and (nx, ny) != (xz, yz):
                        f_n = (h[(nx, ny)] + phi_z(nx, ny, xz, yz)) % 8
                        assert (f_xy - f_n) % 8 in (0, 1, 7)
    print(f"Suite 4 PASS: Lemmas 3.2, 6.1 & 6.2(a) ({len(islands)} islands incl. ray-on-boundary, 4 explicit McShane colorings)")


# ---------------------------------------------------------------------------
# Suite 5: Adversarial Single-Step Moves & Bellman-Ford Certificates
# ---------------------------------------------------------------------------

def bf_check(n, xz, yz, pebbles, islands_assign):
    bdy = [(x, y) for x in range(n) for y in range(n) if x in (0, n - 1) or y in (0, n - 1)]
    bdy_set = set(bdy)
    bdy_int = {}
    for b in bdy:
        lob, hib = boundary_window(b[0], b[1], n, xz, yz)
        if b in pebbles:
            p = phi_z(b[0], b[1], xz, yz)
            cands = [a for a in range(lob, hib + 1) if (a + p) % 8 == pebbles[b]]
            assert len(cands) == 1
            bdy_int[b] = (cands[0], cands[0])
        elif b in islands_assign:
            a = canonical_rep(b[0], b[1], islands_assign[b], n, xz, yz)
            bdy_int[b] = (a, a)
        else:
            bdy_int[b] = (lob, hib)

    int_pebs = [p for p in pebbles if p not in bdy_set]
    int_isls = [c for c in islands_assign if c not in bdy_set]
    int_all = int_pebs + int_isls
    int_rep = {}
    for p in int_pebs:
        int_rep[p] = (pebbles[p] - phi_z(p[0], p[1], xz, yz)) % 8
    for c in int_isls:
        int_rep[c] = canonical_rep(c[0], c[1], islands_assign[c], n, xz, yz)

    d_from = {u: dial_shortest_paths(n, xz, yz, u, reverse=False) for u in int_all}
    d_to = {v: dial_shortest_paths(n, xz, yz, v, reverse=True) for v in int_all}

    # Check BDY self-loops from pebbled/island boundary vertices
    special_bdy = [b for b in bdy if b in pebbles or b in islands_assign]
    for u in special_bdy:
        du = dial_shortest_paths(n, xz, yz, u, reverse=False)
        hiu = bdy_int[u][1]
        for v in bdy:
            if du[v] + hiu - bdy_int[v][0] < 0:
                return False, ("self_loop", u, v, du[v])
        rv = dial_shortest_paths(n, xz, yz, u, reverse=True)
        lou = bdy_int[u][0]
        for v in bdy:
            if rv[v] + bdy_int[v][1] - lou < 0:
                return False, ("self_loop", v, u, rv[v])

    nodes = ["BDY"] + int_all
    N = len(nodes)
    edges = []
    for j in range(1, N):
        v = nodes[j]
        av = int_rep[v]
        best = None
        for b in bdy:
            d_bv = d_to[v][b]
            w = (d_bv + bdy_int[b][1] - av) // 8
            if best is None or w < best[0]:
                best = (w, b, v, d_bv)
        edges.append((0, j, best[0], best[1], best[2], best[3]))
    for i in range(1, N):
        u = nodes[i]
        au = int_rep[u]
        best = None
        for b in bdy:
            d_ub = d_from[u][b]
            w = (d_ub + au - bdy_int[b][0]) // 8
            if best is None or w < best[0]:
                best = (w, u, b, d_ub)
        edges.append((i, 0, best[0], best[1], best[2], best[3]))
    for i in range(1, N):
        u = nodes[i]
        au = int_rep[u]
        for j in range(1, N):
            if i == j:
                continue
            v = nodes[j]
            av = int_rep[v]
            d_uv = d_from[u][v]
            edges.append((i, j, (d_uv + au - av) // 8, u, v, d_uv))

    dist_bf = [0] * N
    parent = [None] * N
    last = -1
    for _ in range(N):
        last = -1
        for (i, j, w, wu, wv, duv) in edges:
            if dist_bf[i] + w < dist_bf[j]:
                dist_bf[j] = dist_bf[i] + w
                parent[j] = (i, w, wu, wv, duv)
                last = j
        if last == -1:
            break
    if last == -1:
        return True, None
    cur = last
    for _ in range(N):
        cur = parent[cur][0]
    cyc = []
    start = cur
    while True:
        prev, w, wu, wv, duv = parent[cur]
        cyc.append((prev, cur, w, wu, wv, duv))
        cur = prev
        if cur == start:
            break
    cyc.reverse()
    return False, ("neg_cycle", nodes, cyc)


def suite5_single_step_certificates():
    n = 36
    D0 = n // 4
    rng = random.Random(777)
    cands = [(x, y) for x in range(n) for y in range(n) if not in_corners(x, y, n)]
    rng.shuffle(cands)
    islands = []
    for c in cands:
        if all(abs(c[0] - o[0]) + abs(c[1] - o[1]) >= 22 for o in islands):
            islands.append(c)
    islands_assign = {c: rng.choice(sorted(alive_set(c[0], c[1], n))) for c in islands}
    bdy = [(x, y) for x in range(n) for y in range(n) if x in (0, n - 1) or y in (0, n - 1)]

    # Test 12 adversarial vortex moves (both horizontal and vertical, both with and without islands)
    blocked = 0
    for mode in ("no_islands", "with_islands"):
        cur_islands = {} if mode == "no_islands" else islands_assign
        for trial in range(6):
            step_dir = (1, 0) if trial % 2 == 0 else (0, 1)
            while True:
                xz = rng.randint(D0, n - 2 - D0)
                yz = rng.randint(D0, n - 2 - D0)
                z = (xz, yz)
                zp = (xz + step_dir[0], yz + step_dir[1])
                if z not in cur_islands and zp not in cur_islands:
                    break
            bdy_win = {b: boundary_window(b[0], b[1], n, xz, yz) for b in bdy}
            # Construct explicit valid state h at z
            h = {}
            min_init = 10**9
            for b in bdy:
                hib = canonical_rep(b[0], b[1], cur_islands[b], n, xz, yz) if b in cur_islands else bdy_win[b][1]
                h[b] = hib
                min_init = min(min_init, hib)
            for c in cur_islands:
                r = canonical_rep(c[0], c[1], cur_islands[c], n, xz, yz)
                h[c] = r
                min_init = min(min_init, r)
            pq = collections.defaultdict(list)
            for u, val in h.items():
                pq[val - min_init].append(u)
            for key in range(4 * n + 1):
                bkt = pq[key]
                while bkt:
                    u = bkt.pop()
                    hu = key + min_init
                    if h[u] < hu:
                        continue
                    ux, uy = u
                    for nx, ny in ((ux + 1, uy), (ux - 1, uy), (ux, uy + 1), (ux, uy - 1)):
                        if 0 <= nx < n and 0 <= ny < n and (nx, ny) != z:
                            nh = hu + (1 - tau_edge(u, (nx, ny), xz, yz))
                            if nh < h.get((nx, ny), 10**9):
                                h[(nx, ny)] = nh
                                pq[nh - min_init].append((nx, ny))
            # Adversarial pebbles tightly surrounding z + 1 boundary pebble
            peb_locs = set()
            for dx, dy in ((0, 1), (0, -1), (-1, 0), (1, 1)):
                p = (xz + dx, yz + dy)
                if 0 <= p[0] < n and 0 <= p[1] < n and p not in (z, zp) and p not in cur_islands:
                    peb_locs.add(p)
            bp = (rng.randint(1, n - 2), 0)
            if bp not in cur_islands:
                peb_locs.add(bp)
            pebbles = {p: (h[p] + phi_z(p[0], p[1], xz, yz)) % 8 for p in peb_locs}
            ok_z, _ = bf_check(n, xz, yz, pebbles, cur_islands)
            assert ok_z
            ok_zp, info = bf_check(n, zp[0], zp[1], pebbles, cur_islands)
            if not ok_zp:
                blocked += 1
                assert info[0] == "neg_cycle"
                _, nodes, cyc = info
                m = len(cyc)
                b_flag = 1 if any(prev == 0 or cur == 0 for (prev, cur, *_) in cyc) else 0
                sum_d = sum(duv for (_, _, _, _, _, duv) in cyc)
                assert sum_d <= 7 * m + 4 * b_flag - 8
                real_pebs = [nodes[cur] for (_, cur, *_) in cyc if cur != 0 and nodes[cur] in pebbles]
                r_int = len(real_pebs)
                if b_flag == 0:
                    assert r_int >= 1
                    limit = 6 * r_int if mode == "no_islands" else 33 * r_int
                    for p in real_pebs:
                        assert abs(p[0] - z[0]) + abs(p[1] - z[1]) < limit
                else:
                    lim_b = 11 * r_int + 11 if mode == "no_islands" else 66 * r_int + 33
                    assert 2 * D0 <= lim_b
    assert blocked >= 1, "Expected at least one blocked adversarial vortex move"
    print(f"Suite 5 PASS: Lemmas 4.2, 5.1 & 6.2(b) (12 adversarial moves, {blocked} blocked, all certificates verified)")


# ---------------------------------------------------------------------------
# Suite 6: Exact Integer / Fraction Arithmetic & Semantic Projection Checks
# ---------------------------------------------------------------------------

def suite6_exact_arithmetic_and_projection():
    # 1. Exact L1 ball sizes in Z^2: |B_1(R)| = 1 + 2*R*(R+1)
    for R, expected in ((10, 221), (21, 925), (42, 3613)):
        pts = [(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1) if abs(x) + abs(y) <= R]
        assert len(pts) == expected == 1 + 2 * R * (R + 1)

    # 2. Corner exclusion block size: 4 * 12^2 = 576
    n_test = 30
    corners_pts = [(x, y) for x in range(n_test) for y in range(n_test) if in_corners(x, y, n_test)]
    assert len(corners_pts) == 576 == 4 * 12 * 12

    # 3. Theorem 1 (no-island width) exact inequalities for n >= 72
    assert 2 * (25 ** 2) < 36 ** 2  # 1250 < 1296 => (25w)^2 < N_Omega^2 / 2
    for n in range(72, 100):
        D0 = n // 4
        w = n // 72
        N_om = n - 2 * D0
        assert 2 * D0 > 11 * w + 11
        assert N_om > 25 * w
        assert 2 * ((25 * w) ** 2) < N_om * N_om
    # Slope check for all n >= 72: (n - 3)/2 - (11n/72 + 11) = 25(n - 36)/72 > 0
    assert Fraction(1, 2) - Fraction(11, 72) == Fraction(25, 72)
    assert Fraction(25, 72) * 72 - Fraction(25, 2) > 0

    # 4. Theorem 2 (with-island width & size) exact inequalities for n >= 600
    # 4a. Boundary exclusion 2*D0 > 66*W0 + 33
    assert Fraction(1, 2) - Fraction(66, 600) == Fraction(39, 100)
    assert Fraction(39, 100) * 600 - Fraction(69, 2) > 0
    for n in range(600, 620):
        D0 = n // 4
        W0 = n // 600
        assert 2 * D0 > 66 * W0 + 33
    # 4b. Giant free component fraction F(N) >= F(100) = 1660559/2210000 > 1/2 for all N >= 100
    # Exact algebraic form: F(N) = 70099/88400 - 924/(221*N) + 484/(221*N^2)
    assert Fraction(1, 1) - Fraction(81, 400) - Fraction(1, 221) == Fraction(70099, 88400)
    assert 4 * 221 + 40 == 924
    assert 4 * 221 - 400 == 484
    # Derivative numerator 924*N - 968 > 0 for all N >= 2 (since 924*2 = 1848 > 968), so strictly increasing!
    assert 924 * 2 > 968
    for N in (100, 300, 1000):
        ratio = (
            Fraction(1, 1)
            - Fraction(4, N)
            + Fraction(4, N * N)
            - Fraction(135, 300) ** 2
            - Fraction(N + 20, N) ** 2 * Fraction(1, 221)
        )
        exact_form = Fraction(70099, 88400) - Fraction(924, 221 * N) + Fraction(484, 221 * N * N)
        assert ratio == exact_form
        if N == 100:
            assert ratio == Fraction(1660559, 2210000)
        assert ratio > Fraction(1, 2)
    # 4c. Proposal keep probability: (1 - 1/925)^924 > 1/3 => q > 1/(8 * 3 * 925) = 1/22200
    assert 3 * (924 ** 924) > (925 ** 924)
    assert 8 * 3 * 925 == 22200
    # 4d. Exponential base conversion: (22200/22199)^15400 > 2, and 3613 * 15400 = 55640200
    assert (22200 ** 15400) > 2 * (22199 ** 15400)
    assert 3613 * 15400 == 55640200
    assert 600 * 577 == 346200

    # 5. Semantic projection check on unary & 3-bit binary encodings for a concrete edge & resolution step
    # Edge {(15, 0), (15, 1)} on n=30: A_alive((15,0)) = {1,2,3}, A_alive((15,1)) = {0,1,2,3,4}
    a0 = alive_set(15, 0, 30)
    a1 = alive_set(15, 1, 30)
    assert a0 == {1, 2, 3} and a1 == {0, 1, 2, 3, 4}
    # Check 3-bit binary projection of an arbitrary clause C1 = (b_{u,2}=1 v b_{v,0}=1) resolved with C2 = (b_{u,2}=0 v b_{w,1}=0)
    # Every valid assignment f in a0 x a1 x Z_8 satisfies soundness C1(f) and C2(f) => Res(f)
    for fu in a0:
        for fv in a1:
            for fw in range(8):
                c1 = ((fu >> 2) & 1 == 1) or ((fv >> 0) & 1 == 1)
                c2 = ((fu >> 2) & 1 == 0) or ((fw >> 1) & 1 == 0)
                res = ((fv >> 0) & 1 == 1) or ((fw >> 1) & 1 == 0)
                if c1 and c2:
                    assert res
    print("Suite 6 PASS: All exact integer/Fraction inequalities (Theorems 1 & 2) and semantic projection checks")


# ---------------------------------------------------------------------------
# Suite 7: AST Self-Audit (zero float, complex, ast.Div, negative ast.Pow)
# ---------------------------------------------------------------------------

def suite7_ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    banned = ("fl" + "oat", "comp" + "lex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in banned, f"Prohibited literal: {node.value!r}"
        if isinstance(node, ast.Name):
            assert node.id not in banned, f"Prohibited builtin reference: {node.id}"
        if isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), "Prohibited ast.Div (/)"
            if isinstance(node.op, ast.Pow):
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    raise AssertionError("Prohibited negative ast.Pow")
                if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int):
                    assert node.right.value >= 0, "Prohibited negative ast.Pow"
    print("Suite 7 PASS: AST self-audit (zero float, zero complex, zero ast.Div, zero negative ast.Pow)")


def main():
    suite1_frame_and_distance()
    suite2_half_plane_refinement()
    suite3_boundary_sheet_and_gauge()
    suite4_islands_and_mcshane()
    suite5_single_step_certificates()
    suite6_exact_arithmetic_and_projection()
    suite7_ast_self_audit()
    print("PASS")


if __name__ == "__main__":
    main()
