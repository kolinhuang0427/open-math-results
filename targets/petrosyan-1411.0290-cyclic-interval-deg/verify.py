"""Exact-arithmetic verifier for targets/petrosyan-1411.0290-cyclic-interval-deg/.

Verifies:
  1. Graph properties of K_5^{*7}: finite, simple, undirected, connected, |V|=13, |E|=18,
     degree sequence [8, 5, 4, 4, 4, 4, 1, 1, 1, 1, 1, 1, 1], Delta = 8 in [4, 11].
  2. Every algebraic step of PROOF.md (linear F_2[x], cyclic t=8, t=9, t=10, t=11).
  3. Independent exhaustive edge-coloring search confirming H = K_5 + v_1 u admits no
     linear interval t'-coloring (5 <= t' <= 11) and no cyclic interval t-coloring (8 <= t <= 11).
  4. Independent interval-tuple + parity-of-coverage search confirming 0 valid tuples for
     cyclic t in 8..12.
  5. Sharpness witness: explicit cyclic interval 7-coloring of K_5^{*6} (Delta = 7).

Exact integers and bitmasks only; no floating point, no division operators.
"""

from collections import deque


def fail(msg):
    print("FAIL:", msg)
    raise SystemExit(1)


def build_k5_star(m):
    # 0..4 = K_5 (v_1 = 0), 5 = u, 6..5+m = w_1..w_m
    n = 6 + m
    edges = []
    for i in range(5):
        for j in range(i + 1, 5):
            edges.append((i, j))
    edges.append((0, 5))
    for k in range(m):
        edges.append((5, 6 + k))
    return n, edges


def is_cyclic_interval(mask, d, t):
    if mask.bit_count() != d:
        return False
    full = (1 << t) - 1
    for s in range(t):
        arc = 0
        for off in range(d):
            arc |= 1 << ((s + off) % t)
        if (mask & full) == arc:
            return True
    return False


def verify_graph_k5_star_7():
    n, edges = build_k5_star(7)
    if n != 13 or len(edges) != 18:
        fail("Unexpected size for K_5^{*7}")
    seen = set()
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u == v or u < 0 or v < 0 or u >= n or v >= n:
            fail("Invalid edge in K_5^{*7}")
        e = (u, v) if u < v else (v, u)
        if e in seen:
            fail("Duplicate edge in K_5^{*7}")
        seen.add(e)
        adj[u].add(v)
        adj[v].add(u)
    degs = sorted((len(a) for a in adj), reverse=True)
    if degs != [8, 5, 4, 4, 4, 4, 1, 1, 1, 1, 1, 1, 1]:
        fail("Unexpected degree sequence: " + str(degs))
    if not (4 <= degs[0] <= 11):
        fail("Delta out of [4, 11]")
    # BFS connectivity
    vis = {0}
    q = deque([0])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in vis:
                vis.add(y)
                q.append(y)
    if len(vis) != n:
        fail("K_5^{*7} is not connected")
    print("TEST 1 PASS: K_5^{*7} simple, connected, |V|=13, |E|=18, Delta=8 in [4,11]")


def poly_mul_mod(a, b, t):
    r = 0
    for i in range(t):
        if (a >> i) & 1:
            for j in range(t):
                if (b >> j) & 1:
                    r ^= 1 << ((i + j) % t)
    return r


def verify_proof_algebra():
    # Case 1: linear F_2[x] divisibility of L_{c*}(x) = 1 + x^5 + x^{c*}(1+x) by 1 + x^4
    expected_rem = {0: 0, 1: 1 | (1 << 2), 2: 1 | (1 << 1) | (1 << 2) | (1 << 3), 3: (1 << 1) | (1 << 3), 4: 0}
    expected_quot = {0: 1 << 1, 4: 1}
    for cs in range(5):
        lhs = (1 | (1 << 5)) ^ (1 << cs) ^ (1 << (cs + 1))
        rem = lhs
        quot = 0
        for d in range(5, 3, -1):
            if (rem >> d) & 1:
                quot ^= 1 << (d - 4)
                rem ^= (1 | (1 << 4)) << (d - 4)
        if rem != expected_rem[cs]:
            fail("Linear remainder mismatch at c*=" + str(cs))
        if cs in expected_quot and quot != expected_quot[cs]:
            fail("Linear quotient mismatch at c*=" + str(cs))
        if rem == 0 and (quot.bit_count() & 1) != 1:
            fail("Expected odd P(1) in divisible linear case")

    # Subcase t = 8: antipodal pairs in Z_8
    for s in range(8):
        iv = frozenset((s + k) % 8 for k in range(4))
        for c in range(4):
            if ((c in iv) + ((c + 4) in iv)) != 1:
                fail("Length-4 arc in Z_8 failed antipodal property")
    s1_8 = frozenset(range(5))
    odd_26 = (2 in s1_8) + (6 in s1_8) + 4
    odd_37 = (3 in s1_8) + (7 in s1_8) + 4
    if (odd_26 & 1) != 1 or (odd_37 & 1) != 1:
        fail("t=8 parity check failed")

    # Subcase t = 9: F_2[z]/(z^9 - 1) kernel and Q_{c*} weights
    all_ones = (1 << 9) - 1
    ker = [f for f in range(1 << 9) if poly_mul_mod(1 | (1 << 1), f, 9) == 0]
    if ker != [0, all_ones]:
        fail("Unexpected kernel of (1+z) in F_2[z]/(z^9-1)")
    for cs in range(5):
        lhs_x = (1 | (1 << 5)) ^ (1 << cs) ^ (1 << (cs + 1))
        q_z = (1 << 8) ^ (1 << ((7 * cs + 7) % 9)) ^ (1 << ((7 * cs + 8) % 9))
        # Check (1+z)*q_z == (1+z^8) + z^{7*cs}*(1+z^7) mod z^9-1
        rhs_z = (1 | (1 << 8)) ^ (1 << ((7 * cs) % 9)) ^ (1 << ((7 * cs + 7) % 9))
        if poly_mul_mod(1 | (1 << 1), q_z, 9) != rhs_z:
            fail("t=9 identity failed at c*=" + str(cs))
        w1 = q_z.bit_count()
        w2 = (q_z ^ all_ones).bit_count()
        if w1 in (0, 2, 4) or w2 in (0, 2, 4):
            fail("t=9 weight fell in {0,2,4}")
        # Also verify directly in x-variable that no weight in {0,2,4} solves (1+x^4)P = lhs_x
        for p in range(1 << 9):
            wp = p.bit_count()
            if wp in (0, 2, 4) and poly_mul_mod(1 | (1 << 4), p, 9) == lhs_x:
                fail("t=9 unexpectedly solved in x-variable")

    # Subcase t = 10: uniqueness claims for length-4 arcs touching S_1={0,1,2,3,4}
    s1_10 = frozenset(range(5))
    r_10 = frozenset(range(5, 10))
    touching_10 = [frozenset((s + k) % 10 for k in range(4)) for s in range(10) if frozenset((s + k) % 10 for k in range(4)) & s1_10]
    arc_a = frozenset([4, 5, 6, 7])
    arc_b = frozenset([7, 8, 9, 0])
    if [iv for iv in touching_10 if len(iv & r_10) >= 3] != [arc_a, arc_b]:
        fail("t=10 max-overlap claim failed")
    if [iv for iv in touching_10 if 7 in iv] != [arc_a, arc_b]:
        fail("t=10 color-7 uniqueness failed")
    avoid7 = [iv for iv in touching_10 if 7 not in iv]
    if [iv for iv in avoid7 if 8 in iv and 9 in iv] != [frozenset([8, 9, 0, 1])]:
        fail("t=10 {8,9} uniqueness failed")
    if [iv for iv in avoid7 if 6 in iv] != [frozenset([3, 4, 5, 6])]:
        fail("t=10 color-6 uniqueness failed")
    if [iv for iv in avoid7 if 8 in iv] != [frozenset([8, 9, 0, 1])]:
        fail("t=10 color-8 uniqueness failed")

    # Subcase t = 11: uniqueness of length-4 arcs meeting S_1={0,1,2,3,4} in exactly 1 element
    s1_11 = frozenset(range(5))
    exact1_11 = [frozenset((s + k) % 11 for k in range(4)) for s in range(11) if len(frozenset((s + k) % 11 for k in range(4)) & s1_11) == 1]
    if exact1_11 != [frozenset([4, 5, 6, 7]), frozenset([8, 9, 10, 0])]:
        fail("t=11 exact-1 intersection claim failed")
    print("TEST 2 PASS: All algebraic steps of PROOF.md (linear, t=8,9,10,11) verified")


def check_h_edge_coloring(t, cyclic):
    edges = [(i, j) for i in range(5) for j in range(i + 1, 5)] + [(0, 5)]
    deg = [5, 4, 4, 4, 4, 1]
    m = len(edges)
    col = [-1] * m
    used = [0] * 6
    arcs_by_deg = {}
    if cyclic:
        for d in (1, 4, 5):
            arcs = []
            for s in range(t):
                arc = 0
                for off in range(d):
                    arc |= 1 << ((s + off) % t)
                arcs.append(arc)
            arcs_by_deg[d] = arcs

    def ok_partial(v):
        mask = used[v]
        if mask == 0:
            return True
        d = deg[v]
        if not cyclic:
            lo = (mask & -mask).bit_length() - 1
            hi = mask.bit_length() - 1
            return (hi - lo) <= d - 1
        for arc in arcs_by_deg[d]:
            if (mask & ~arc) == 0:
                return True
        return False

    def bt(done):
        if done == m:
            # Verify all t colors are used (exact t-coloring)
            union = 0
            for v in range(6):
                union |= used[v]
            return union == ((1 << t) - 1)
        best = -1
        best_av = None
        for i in range(m):
            if col[i] != -1:
                continue
            u, v = edges[i]
            av = []
            for c in range(t):
                bit = 1 << c
                if (used[u] & bit) or (used[v] & bit):
                    continue
                used[u] |= bit
                used[v] |= bit
                if ok_partial(u) and ok_partial(v):
                    av.append(c)
                used[u] ^= bit
                used[v] ^= bit
            if not av:
                return False
            if best_av is None or len(av) < len(best_av):
                best = i
                best_av = av
                if len(av) == 1:
                    break
        u, v = edges[best]
        for c in best_av:
            if cyclic and done == 0 and c > 0:
                continue
            bit = 1 << c
            col[best] = c
            used[u] |= bit
            used[v] |= bit
            if bt(done + 1):
                return True
            col[best] = -1
            used[u] ^= bit
            used[v] ^= bit
        return False

    return bt(0)


def verify_exhaustive_h():
    for t in range(5, 12):
        if check_h_edge_coloring(t, False):
            fail("Unexpected linear interval coloring of H at t=" + str(t))
    for t in range(8, 12):
        if check_h_edge_coloring(t, True):
            fail("Unexpected cyclic interval coloring of H at t=" + str(t))
    print("TEST 3 PASS: Exhaustive edge-coloring confirms H uncolorable (linear t=5..11, cyclic t=8..11)")


def verify_interval_tuple_parity():
    for t in range(8, 13):
        i0 = frozenset(range(5))
        for s1 in range(t):
            i1 = frozenset((s1 + k) % t for k in range(4))
            if not (i0 & i1):
                continue
            for s2 in range(s1, t):
                i2 = frozenset((s2 + k) % t for k in range(4))
                if not (i0 & i2) or not (i1 & i2):
                    continue
                for s3 in range(s2, t):
                    i3 = frozenset((s3 + k) % t for k in range(4))
                    if not (i0 & i3) or not (i1 & i3) or not (i2 & i3):
                        continue
                    for s4 in range(s3, t):
                        i4 = frozenset((s4 + k) % t for k in range(4))
                        if not (i0 & i4) or not (i1 & i4) or not (i2 & i4) or not (i3 & i4):
                            continue
                        sets = (i0, i1, i2, i3, i4)
                        if len(i0 | i1 | i2 | i3 | i4) != t:
                            continue
                        odd = [c for c in range(t) if sum(c in s for s in sets) & 1]
                        if len(odd) == 1 and odd[0] in i0:
                            fail("Found unexpected parity-valid tuple at t=" + str(t))
    print("TEST 4 PASS: Interval-tuple + parity-of-coverage gives 0 solutions for t=8..12")


def verify_k5_star_6_sharpness():
    # Find an explicit cyclic interval 7-coloring of H and extend to K_5^{*6}
    n, edges = build_k5_star(6)
    h_edges = [(i, j) for i in range(5) for j in range(i + 1, 5)] + [(0, 5)]
    deg_h = [5, 4, 4, 4, 4, 1]
    t = 7
    arcs_by_deg = {}
    for d in (1, 4, 5):
        arcs = []
        for s in range(t):
            arc = 0
            for off in range(d):
                arc |= 1 << ((s + off) % t)
            arcs.append(arc)
        arcs_by_deg[d] = arcs
    col_h = [-1] * len(h_edges)
    used_h = [0] * 6

    def ok_p(v):
        mask = used_h[v]
        if mask == 0:
            return True
        return any((mask & ~arc) == 0 for arc in arcs_by_deg[deg_h[v]])

    def solve(done):
        if done == len(h_edges):
            return True
        u, v = h_edges[done]
        for c in range(t):
            bit = 1 << c
            if (used_h[u] & bit) or (used_h[v] & bit):
                continue
            used_h[u] |= bit
            used_h[v] |= bit
            col_h[done] = c
            if ok_p(u) and ok_p(v) and solve(done + 1):
                return True
            used_h[u] ^= bit
            used_h[v] ^= bit
            col_h[done] = -1
        return False

    if not solve(0):
        fail("Could not find cyclic interval 7-coloring of K_5^{*6}")
    coloring = {}
    for idx, e in enumerate(h_edges):
        coloring[e] = col_h[idx]
    rem_colors = [c for c in range(t) if c != coloring[(0, 5)]]
    for k in range(6):
        coloring[(5, 6 + k)] = rem_colors[k]
    # Full independent verification on K_5^{*6}
    if set(coloring.keys()) != set(edges):
        fail("Coloring edge set mismatch for K_5^{*6}")
    used = [0] * n
    degs = [0] * n
    all_used = 0
    for u, v in edges:
        c = coloring[(u, v)]
        if not (0 <= c < t):
            fail("Color out of range")
        bit = 1 << c
        if (used[u] & bit) or (used[v] & bit):
            fail("Improper edge coloring on K_5^{*6}")
        used[u] |= bit
        used[v] |= bit
        degs[u] += 1
        degs[v] += 1
        all_used |= bit
    if all_used != ((1 << t) - 1):
        fail("Not all 7 colors used on K_5^{*6}")
    for v in range(n):
        if not is_cyclic_interval(used[v], degs[v], t):
            fail("Vertex " + str(v) + " not a cyclic interval in K_5^{*6}")
    print("TEST 5 PASS: Sharpness verified — explicit cyclic interval 7-coloring of K_5^{*6} (Delta=7)")


def main():
    verify_graph_k5_star_7()
    verify_proof_algebra()
    verify_exhaustive_h()
    verify_interval_tuple_parity()
    verify_k5_star_6_sharpness()
    print("PASS")


if __name__ == "__main__":
    main()
