"""Independent zero-float verifier for ghr95-b18-lf3edge-deg5.

Written strictly from:
  - GHR95 Appendix B Problem B.1.8 (p. 226) and Problem A.2.21 (p. 143)
    (cross-checked via yancouto/p-completeness-compendium lf3edge.md / lfedge.md)
  - targets/ghr95-b18-lf3edge-deg5/PROOF.md

Does NOT read, import, or consult verify.py, verify_reduction.py, or any
author script in notes/.
"""

import random
import networkx as nx


# ---------------------------------------------------------------------------
# Exact greedy LF3Edge solver + graph invariants (zero float)
# ---------------------------------------------------------------------------

class OrderedGraph:
    def __init__(self):
        self.next_v = 0
        self.edges = []  # ordered list of (u, v) with u < v
        self.edge_set = set()
        self.deg = {}

    def new_v(self):
        v = self.next_v
        self.next_v += 1
        self.deg[v] = 0
        return v

    def add_edge(self, u, v):
        assert u != v, f"Self-loop on {u}"
        e = (u, v) if u < v else (v, u)
        assert e not in self.edge_set, f"Duplicate edge {e}"
        self.edge_set.add(e)
        self.edges.append(e)
        self.deg[u] += 1
        self.deg[v] += 1
        return e

    def max_deg(self):
        return max(self.deg.values(), default=0)

    def neighbors(self, u):
        out = set()
        for a, b in self.edges:
            if a == u:
                out.add(b)
            elif b == u:
                out.add(a)
        return out

    def closed_pair_nbhd(self, u, v):
        return {u, v} | self.neighbors(u) | self.neighbors(v)

    def adj_map(self):
        adj = {v: set() for v in range(self.next_v)}
        for u, v in self.edges:
            adj[u].add(v)
            adj[v].add(u)
        return adj

    def closed_pair_nbhd_fast(self, adj, u, v):
        return {u, v} | adj[u] | adj[v]

    def solve_lf3edge(self, check_maximal=True):
        """Exact greedy LF3Edge: accept edge iff it forms no triangle with S."""
        adj_s = {v: set() for v in range(self.next_v)}
        selected = {}
        for u, v in self.edges:
            e = (u, v)
            if adj_s[u].isdisjoint(adj_s[v]):
                selected[e] = 1
                adj_s[u].add(v)
                adj_s[v].add(u)
            else:
                selected[e] = 0
        if check_maximal:
            for u, v in self.edges:
                e = (u, v)
                common = adj_s[u] & adj_s[v]
                if selected[e] == 1:
                    assert not common, f"Triangle created by accepted edge {e} with {common}"
                else:
                    assert common, f"Rejected edge {e} does not create a triangle!"
        return selected

    def to_nx(self):
        G = nx.Graph()
        G.add_nodes_from(range(self.next_v))
        G.add_edges_from(self.edges)
        return G


def assert_disjoint_wires(g, wires, label):
    adj = g.adj_map()
    seen = set()
    for w in wires:
        u, v = w[0], w[1]
        nb = g.closed_pair_nbhd_fast(adj, u, v)
        assert seen.isdisjoint(nb), f"{label}: overlapping N[{u},{v}]: {seen & nb}"
        seen |= nb


def check_outer_face_embedding(g, boundary_ccw, label):
    """Test that g admits a plane embedding with boundary_ccw in cyclic order on one face.

    Uses a rigid outer frame: a cycle C on fresh vertices f_0..f_{k-1} plus a hub h
    connected to every f_i (a wheel graph W_k, 3-connected for k >= 3), with each
    boundary_ccw[i] attached to f_i. Wait: to force boundary_ccw to appear in EXACT
    cyclic order around a face of g without any vertex jumping across, attach each
    boundary_ccw[i] to f_i AND f_{(i+1)%k}, forming a rigid triangulated collar!
    Wait: since boundary_ccw may share no edges or may have edges, use a fresh ring
    of k vertices f_0..f_{k-1} forming a cycle, a hub h connected to all f_i, and
    edges (f_i, boundary_ccw[i]) for i=0..k-1.
    """
    # Deduplicate consecutive? Boundary vertices must be distinct.
    assert len(boundary_ccw) == len(set(boundary_ccw)), f"{label}: duplicate in boundary {boundary_ccw}"
    k = len(boundary_ccw)
    assert k >= 3
    G = g.to_nx()
    hub = -1
    G.add_node(hub)
    frame = [-(i + 2) for i in range(k)]
    for i in range(k):
        G.add_edge(hub, frame[i])
        G.add_edge(frame[i], frame[(i + 1) % k])
        # Connect frame[i] to boundary_ccw[i] AND frame[i] to boundary_ccw[(i+1)%k]
        # Wait: connecting frame[i] only to b[i] allows reversing a cut-component,
        # whereas connecting frame[i] to b[i] AND b[(i+1)%k] strictly locks the cyclic order
        # around the face containing the collar! (Even when b[i]-b[i+1] is NOT an edge of g!)
        G.add_edge(frame[i], boundary_ccw[i])
        G.add_edge(frame[i], boundary_ccw[(i + 1) % k])
    ok, _ = nx.check_planarity(G)
    assert ok, f"{label}: outer-face cyclic embedding check FAILED for {boundary_ccw}"


def attach_dummy_deg(g, v, target_deg, val=None):
    """Attach fresh pendant edges to v to saturate its degree up to target_deg."""
    # Emit pendant edges (cannot create triangles!)
    while g.deg[v] < target_deg:
        d = g.new_v()
        g.add_edge(v, d)


# ---------------------------------------------------------------------------
# Theorem A gadgets (general graphs, Delta <= 5)
# ---------------------------------------------------------------------------

def gen_const1(g):
    p, q = g.new_v(), g.new_v()
    g.add_edge(p, q)
    return (p, q)


def gen_const0(g):
    p, q, c = g.new_v(), g.new_v(), g.new_v()
    g.add_edge(p, c)
    g.add_edge(q, c)
    g.add_edge(p, q)
    return (p, q)


def gen_copy(g, a, b, max_deg_cap=5):
    assert g.deg[a] <= max_deg_cap - 1 and g.deg[b] <= max_deg_cap - 2, (
        f"COPY preconditions violated (cap={max_deg_cap}): deg({a})={g.deg[a]}, deg({b})={g.deg[b]}"
    )
    r, s = g.new_v(), g.new_v()
    g.add_edge(a, r)
    g.add_edge(b, r)
    g.add_edge(b, s)
    g.add_edge(r, s)
    assert g.deg[r] == 3 and g.deg[s] == 2
    return (r, s)


def gen_nand(g, wx, wy):
    v0, v1 = wx
    v2, v3 = wy
    assert g.deg[v0] <= 3 and g.deg[v1] <= 2
    assert g.deg[v2] <= 3 and g.deg[v3] <= 2
    v4, v5, v6 = g.new_v(), g.new_v(), g.new_v()
    for u, v in [
        (v0, v2), (v1, v5), (v0, v5), (v2, v5), (v5, v6),
        (v3, v4), (v3, v5), (v3, v6), (v6, v4),
    ]:
        g.add_edge(u, v)
    assert g.deg[v6] == 3 and g.deg[v4] == 2
    return (v6, v4)


def gen_fanout2(g, w):
    v0, v1 = w
    assert g.deg[v0] <= 3 and g.deg[v1] <= 2
    v2, v3, v4 = g.new_v(), g.new_v(), g.new_v()
    for u, v in [
        (v0, v2), (v0, v3), (v1, v2), (v1, v4), (v1, v3), (v2, v4), (v3, v4),
    ]:
        g.add_edge(u, v)
    u1 = gen_copy(g, v4, v2)
    u2 = gen_copy(g, v4, v3)
    w1 = gen_copy(g, u1[0], u1[1])
    w2 = gen_copy(g, u2[0], u2[1])
    return w1, w2


def build_theorem_a_circuit(inputs, gates):
    """Build general Delta <= 5 LF3Edge reduction from NAND-CVP."""
    g = OrderedGraph()
    regs = []
    for x in inputs:
        regs.append(gen_const1(g) if x == 1 else gen_const0(g))
    assert_disjoint_wires(g, regs, "init")

    for i, (j, k) in enumerate(gates):
        assert 0 <= j < len(regs) and 0 <= k < len(regs)
        rj_new, cj = gen_fanout2(g, regs[j])
        regs[j] = rj_new
        assert_disjoint_wires(g, regs + [cj], f"gate {i} after fo1")

        rk_new, ck = gen_fanout2(g, regs[k])
        regs[k] = rk_new
        assert_disjoint_wires(g, regs + [cj, ck], f"gate {i} after fo2")

        ri = gen_nand(g, cj, ck)
        regs.append(ri)
        assert_disjoint_wires(g, regs, f"gate {i} after nand")

    assert g.max_deg() <= 5, f"Theorem A max_deg={g.max_deg()} > 5"
    return g, regs


def eval_nand_cvp(inputs, gates):
    vals = list(inputs)
    for j, k in gates:
        vals.append(1 - (vals[j] & vals[k]))
    return vals


# ---------------------------------------------------------------------------
# Theorem B gadgets (planar graphs, Delta <= 7)
# ---------------------------------------------------------------------------

def p_const1(g, orient="32"):
    p, q = g.new_v(), g.new_v()
    g.add_edge(p, q)
    return (p, q, orient)


def p_const0(g, orient="32"):
    p, q, c = g.new_v(), g.new_v(), g.new_v()
    g.add_edge(p, c)
    g.add_edge(q, c)
    g.add_edge(p, q)
    return (p, q, orient)


def p_copy(g, w, o_out):
    L, R, o_in = w
    if o_in == "32":
        assert g.deg[L] <= 3 and g.deg[R] <= 2
    else:
        assert o_in == "23"
        assert g.deg[L] <= 2 and g.deg[R] <= 3
    if o_out == "32":
        r, s = gen_copy(g, L, R)
        return (r, s, "32")
    assert o_out == "23"
    r, s = gen_copy(g, R, L)
    return (s, r, "23")


def p_nand(g, wx, wy):
    if wx[2] != "23":
        wx = p_copy(g, wx, "23")
    if wy[2] != "32":
        wy = p_copy(g, wy, "32")
    v1, v0, _ = wx
    v2, v3, _ = wy
    v6, v4 = gen_nand(g, (v0, v1), (v2, v3))
    return (v6, v4, "32")


def p_neg(g, w):
    c1 = p_const1(g, "32")
    return p_nand(g, w, c1)


def p_fanout2(g, w):
    if w[2] != "32":
        w = p_copy(g, w, "32")
    v0, v1, _ = w
    assert g.deg[v0] <= 3 and g.deg[v1] <= 2
    v2 = g.new_v()
    i1, i2, i3 = g.new_v(), g.new_v(), g.new_v()
    for u, v in [
        (v0, i1), (v1, i1), (i1, i2), (v1, i2), (i2, i3),
        (v1, i3), (i3, v2), (v1, v2), (v0, v2),
    ]:
        g.add_edge(u, v)
    assert g.deg[v0] <= 5 and g.deg[v1] <= 6 and g.deg[v2] == 3
    # Inner copies (Delta <= 7 allowed for planar FANOUT_2)
    uL = gen_copy(g, v0, v2, max_deg_cap=7)   # (rL, sL), orient '32'
    uR_r, uR_s = gen_copy(g, v1, v2, max_deg_cap=7)
    uR = (uR_s, uR_r, "23")
    wL = p_copy(g, (uL[0], uL[1], "32"), "32")
    wR = p_copy(g, uR, "32")
    wL_pos = p_neg(g, wL)
    return wL_pos, wR


def p_xor(g, wx, wy):
    x1, x2 = p_fanout2(g, wx)
    y1, y2 = p_fanout2(g, wy)
    t = p_nand(g, x2, y1)
    t1, t2 = p_fanout2(g, t)
    a = p_nand(g, x1, t1)
    b = p_nand(g, t2, y2)
    return p_nand(g, a, b)


def p_crossover(g, wx, wy):
    x1, x2 = p_fanout2(g, wx)
    y1, y2 = p_fanout2(g, wy)
    a = p_xor(g, x2, y1)
    a1, a2 = p_fanout2(g, a)
    out_L = p_xor(g, x1, a1)
    out_R = p_xor(g, a2, y2)
    return out_L, out_R


def build_theorem_b_circuit(inputs, gates):
    g = OrderedGraph()
    regs = [p_const1(g, "32") if x == 1 else p_const0(g, "32") for x in inputs]
    assert_disjoint_wires(g, regs, "p_init")
    for idx, (j, k) in enumerate(gates):
        i = len(regs)
        assert 0 <= j < i and 0 <= k < i
        # 1. Bubble r_j rightward to index i-1
        for pos in range(j, i - 1):
            regs[pos], regs[pos + 1] = p_crossover(g, regs[pos], regs[pos + 1])
        # 2. FANOUT_2 at index i-1 -> (r_j, c_j) at (i-1, i)
        rj, cj = p_fanout2(g, regs[i - 1])
        regs[i - 1:i] = [rj, cj]
        # 3. Bubble r_j leftward back to index j
        for pos in range(i - 2, j - 1, -1):
            regs[pos], regs[pos + 1] = p_crossover(g, regs[pos], regs[pos + 1])
        # 4. Bubble r_k rightward to index i (crossing c_j to i-1)
        for pos in range(k, i):
            regs[pos], regs[pos + 1] = p_crossover(g, regs[pos], regs[pos + 1])
        # 5. FANOUT_2 at index i -> (r_k, c_k) at (i, i+1)
        rk, ck = p_fanout2(g, regs[i])
        regs[i:i + 1] = [rk, ck]
        # 6. Bubble r_k leftward back to index k (crossing c_j back to i)
        for pos in range(i - 1, k - 1, -1):
            regs[pos], regs[pos + 1] = p_crossover(g, regs[pos], regs[pos + 1])
        # 7. NAND(c_j, c_k) at (i, i+1)
        ri = p_nand(g, regs[i], regs[i + 1])
        regs[i:i + 2] = [ri]
        assert len(regs) == i + 1
        assert_disjoint_wires(g, regs, f"p_gate {idx}")
    assert g.max_deg() <= 7, f"Theorem B max_deg={g.max_deg()} > 7"
    return g, regs


# ---------------------------------------------------------------------------
# Test suites
# ---------------------------------------------------------------------------

def test_theorem_a_gadgets():
    # CONST_1 and CONST_0
    g1 = OrderedGraph()
    w1 = gen_const1(g1)
    assert g1.solve_lf3edge()[w1 if w1[0] < w1[1] else (w1[1], w1[0])] == 1
    assert g1.max_deg() <= 5
    g0 = OrderedGraph()
    w0 = gen_const0(g0)
    assert g0.solve_lf3edge()[w0 if w0[0] < w0[1] else (w0[1], w0[0])] == 0
    assert g0.max_deg() <= 5

    # COPY with worst-case pre-existing degrees (deg(a)=4, deg(b)=3)
    for x in (0, 1):
        for da, db in [(3, 2), (4, 3)]:
            g = OrderedGraph()
            a, b = (gen_const1(g) if x else gen_const0(g))
            attach_dummy_deg(g, a, da)
            attach_dummy_deg(g, b, db)
            r, s = gen_copy(g, a, b)
            sol = g.solve_lf3edge()
            assert sol[(min(r, s), max(r, s))] == x
            assert g.max_deg() <= 5
            assert g.deg[r] == 3 and g.deg[s] == 2

    # NAND with worst-case pre-existing degrees (deg(v0)=3, deg(v1)=2, deg(v2)=3, deg(v3)=2)
    for x in (0, 1):
        for y in (0, 1):
            g = OrderedGraph()
            wx = gen_const1(g) if x else gen_const0(g)
            wy = gen_const1(g) if y else gen_const0(g)
            attach_dummy_deg(g, wx[0], 3)
            attach_dummy_deg(g, wx[1], 2)
            attach_dummy_deg(g, wy[0], 3)
            attach_dummy_deg(g, wy[1], 2)
            out = gen_nand(g, wx, wy)
            sol = g.solve_lf3edge()
            assert sol[(min(out), max(out))] == (1 - (x & y))
            assert g.max_deg() <= 5
            assert g.deg[out[0]] == 3 and g.deg[out[1]] == 2
            assert_disjoint_wires(g, [out], "nand")

    # FANOUT_2 with worst-case pre-existing degrees (deg(v0)=3, deg(v1)=2)
    for x in (0, 1):
        g = OrderedGraph()
        w = gen_const1(g) if x else gen_const0(g)
        attach_dummy_deg(g, w[0], 3)
        attach_dummy_deg(g, w[1], 2)
        w1, w2 = gen_fanout2(g, w)
        sol = g.solve_lf3edge()
        assert sol[(min(w1), max(w1))] == x
        assert sol[(min(w2), max(w2))] == x
        assert g.max_deg() <= 5
        assert g.deg[w1[0]] == 3 and g.deg[w1[1]] == 2
        assert g.deg[w2[0]] == 3 and g.deg[w2[1]] == 2
        assert_disjoint_wires(g, [w1, w2], "fanout2")


def test_theorem_a_circuits():
    rng = random.Random(20261212)
    circuits = [
        # single gate (all 4 inputs)
        ([0, 0], [(0, 1)]),
        ([0, 1], [(0, 1)]),
        ([1, 0], [(0, 1)]),
        ([1, 1], [(0, 1)]),
        # self-fanin (NOT)
        ([0], [(0, 0)]),
        ([1], [(0, 0)]),
        ([0], [(0, 0), (1, 1), (0, 2)]),
        # XOR via 4 NANDs for all 4 inputs
        *[([x, y], [(0, 1), (0, 2), (2, 1), (3, 4)]) for x in (0, 1) for y in (0, 1)],
        # Majority of 3 inputs (all 8)
        *[
            ([x, y, z], [(0, 1), (1, 2), (0, 2), (3, 3), (4, 4), (5, 5), (6, 7), (9, 9), (10, 8)])
            for x in (0, 1) for y in (0, 1) for z in (0, 1)
        ],
    ]
    # 30 random NAND-CVP DAGs up to 20 gates (including frequent self-fanins)
    for _ in range(30):
        m = rng.randint(2, 5)
        ng = rng.randint(1, 20)
        inputs = [rng.randint(0, 1) for _ in range(m)]
        gates = []
        for idx in range(ng):
            lim = m + idx
            j = rng.randint(0, lim - 1)
            k = j if rng.random() < 0.2 else rng.randint(0, lim - 1)
            gates.append((j, k))
        circuits.append((inputs, gates))

    max_v = 0
    max_e = 0
    for cidx, (inputs, gates) in enumerate(circuits):
        g, regs = build_theorem_a_circuit(inputs, gates)
        sol = g.solve_lf3edge(check_maximal=True)
        expected = eval_nand_cvp(inputs, gates)
        for t, w in enumerate(regs):
            e = (min(w), max(w))
            assert sol[e] == expected[t], f"Thm A circuit {cidx} reg {t}: got {sol[e]}, exp {expected[t]}"
        max_v = max(max_v, g.next_v)
        max_e = max(max_e, len(g.edges))
    return len(circuits), max_v, max_e


def test_theorem_b_gadgets():
    # COPY for all 4 (o_in, o_out) and both values + outer-face embedding + worst-case degrees
    for x in (0, 1):
        for o_in in ("32", "23"):
            for o_out in ("32", "23"):
                g = OrderedGraph()
                w = p_const1(g, o_in) if x else p_const0(g, o_in)
                L, R, _ = w
                attach_dummy_deg(g, L, 3 if o_in == "32" else 2)
                attach_dummy_deg(g, R, 2 if o_in == "32" else 3)
                out = p_copy(g, w, o_out)
                sol = g.solve_lf3edge()
                assert sol[(min(out[0], out[1]), max(out[0], out[1]))] == x
                assert g.max_deg() <= 5
                assert out[2] == o_out
                # Boundary ccw: [L, R, R', L'] (rebuild without dummies for frame check)
                gp = OrderedGraph()
                wp = p_const1(gp, o_in) if x else p_const0(gp, o_in)
                outp = p_copy(gp, wp, o_out)
                check_outer_face_embedding(gp, [wp[0], wp[1], outp[1], outp[0]], f"COPY_{o_in}_{o_out}")

    # Planar NAND for all 4 values and all 4 orientation pairs + outer-face check
    for x in (0, 1):
        for y in (0, 1):
            for ox in ("32", "23"):
                for oy in ("32", "23"):
                    g = OrderedGraph()
                    wx = p_const1(g, ox) if x else p_const0(g, ox)
                    wy = p_const1(g, oy) if y else p_const0(g, oy)
                    attach_dummy_deg(g, wx[0], 3 if ox == "32" else 2)
                    attach_dummy_deg(g, wx[1], 2 if ox == "32" else 3)
                    attach_dummy_deg(g, wy[0], 3 if oy == "32" else 2)
                    attach_dummy_deg(g, wy[1], 2 if oy == "32" else 3)
                    out = p_nand(g, wx, wy)
                    sol = g.solve_lf3edge()
                    assert sol[(min(out[0], out[1]), max(out[0], out[1]))] == (1 - (x & y))
                    assert g.max_deg() <= 5
                    assert out[2] == "32"
                    # Frame check without dummies
                    gp = OrderedGraph()
                    wxp = p_const1(gp, ox) if x else p_const0(gp, ox)
                    wyp = p_const1(gp, oy) if y else p_const0(gp, oy)
                    outp = p_nand(gp, wxp, wyp)
                    check_outer_face_embedding(
                        gp, [wxp[0], wxp[1], wyp[0], wyp[1], outp[1], outp[0]], f"NAND_{ox}_{oy}"
                    )

    # Planar FANOUT_2 for both x and both orientations + outer-face check
    for x in (0, 1):
        for o in ("32", "23"):
            g = OrderedGraph()
            w = p_const1(g, o) if x else p_const0(g, o)
            attach_dummy_deg(g, w[0], 3 if o == "32" else 2)
            attach_dummy_deg(g, w[1], 2 if o == "32" else 3)
            wL, wR = p_fanout2(g, w)
            sol = g.solve_lf3edge()
            assert sol[(min(wL[0], wL[1]), max(wL[0], wL[1]))] == x
            assert sol[(min(wR[0], wR[1]), max(wR[0], wR[1]))] == x
            assert g.max_deg() <= 7
            assert wL[2] == "32" and wR[2] == "32"
            assert_disjoint_wires(g, [wL, wR], "p_fanout2")
            gp = OrderedGraph()
            wp = p_const1(gp, o) if x else p_const0(gp, o)
            wLp, wRp = p_fanout2(gp, wp)
            check_outer_face_embedding(
                gp, [wp[0], wp[1], wRp[1], wRp[0], wLp[1], wLp[0]], f"FANOUT2_{o}"
            )

    # Planar XOR (all 4 inputs) + outer-face check
    for x in (0, 1):
        for y in (0, 1):
            g = OrderedGraph()
            wx = p_const1(g, "32") if x else p_const0(g, "32")
            wy = p_const1(g, "32") if y else p_const0(g, "32")
            out = p_xor(g, wx, wy)
            sol = g.solve_lf3edge()
            assert sol[(min(out[0], out[1]), max(out[0], out[1]))] == (x ^ y)
            assert g.max_deg() <= 7
            check_outer_face_embedding(
                g, [wx[0], wx[1], wy[0], wy[1], out[1], out[0]], f"XOR_{x}_{y}"
            )

    # Planar CROSSOVER (all 4 inputs) + exact V/E count + outer-face check
    xover_sizes = set()
    for x in (0, 1):
        for y in (0, 1):
            g = OrderedGraph()
            wx = p_const1(g, "32") if x else p_const0(g, "32")
            wy = p_const1(g, "32") if y else p_const0(g, "32")
            oL, oR = p_crossover(g, wx, wy)
            sol = g.solve_lf3edge()
            assert sol[(min(oL[0], oL[1]), max(oL[0], oL[1]))] == y
            assert sol[(min(oR[0], oR[1]), max(oR[0], oR[1]))] == x
            assert g.max_deg() <= 7
            assert oL[2] == "32" and oR[2] == "32"
            assert_disjoint_wires(g, [oL, oR], "p_crossover")
            check_outer_face_embedding(
                g, [wx[0], wx[1], wy[0], wy[1], oR[1], oR[0], oL[1], oL[0]], f"CROSSOVER_{x}_{y}"
            )
            # Measure gadget alone (excluding the two input wires' edges/vertices)
            # Wait: let's measure with CONST_1 inputs (4 input vertices, 2 input edges)
            if (x, y) == (1, 1):
                xover_sizes.add((g.next_v, len(g.edges)))
    return xover_sizes


def test_theorem_b_circuits():
    rng = random.Random(20261213)
    circuits = [
        ([0, 0], [(0, 1)]),
        ([0, 1], [(0, 1)]),
        ([1, 0], [(0, 1)]),
        ([1, 1], [(0, 1)]),
        ([0], [(0, 0)]),
        ([1], [(0, 0)]),
        ([1, 0, 1], [(0, 2), (1, 1), (0, 4), (3, 5)]),
        ([0, 1, 1], [(2, 0), (0, 0), (4, 1), (3, 5), (6, 2)]),
        # 4-NAND XOR
        *[([x, y], [(0, 1), (0, 2), (2, 1), (3, 4)]) for x in (0, 1) for y in (0, 1)],
    ]
    for _ in range(10):
        m = rng.randint(2, 4)
        ng = rng.randint(1, 6)
        inputs = [rng.randint(0, 1) for _ in range(m)]
        gates = []
        for idx in range(ng):
            lim = m + idx
            j = rng.randint(0, lim - 1)
            k = j if rng.random() < 0.25 else rng.randint(0, lim - 1)
            gates.append((j, k))
        circuits.append((inputs, gates))

    max_v = 0
    max_e = 0
    for cidx, (inputs, gates) in enumerate(circuits):
        g, regs = build_theorem_b_circuit(inputs, gates)
        sol = g.solve_lf3edge(check_maximal=True)
        expected = eval_nand_cvp(inputs, gates)
        for t, w in enumerate(regs):
            e = (min(w[0], w[1]), max(w[0], w[1]))
            assert sol[e] == expected[t], f"Thm B circuit {cidx} reg {t}: got {sol[e]}, exp {expected[t]}"
        G = g.to_nx()
        ok, _ = nx.check_planarity(G)
        assert ok, f"Thm B circuit {cidx}: NOT PLANAR!"
        # Also verify the final active wires lie consecutively on one outer face (if len >= 2)
        if len(regs) >= 2:
            # Build top-wire collar only (bottom inputs are inside the history, so check consecutive top)
            # We test strict cyclic ordering of top output wires via a rigid wheel on them
            top = []
            for w in reversed(regs):
                top.append(w[1])
                top.append(w[0])
            check_outer_face_embedding(g, top, f"ThmB_circuit_{cidx}_top_face")
        max_v = max(max_v, g.next_v)
        max_e = max(max_e, len(g.edges))
    return len(circuits), max_v, max_e


def main():
    print("=== [1] Theorem A (general Delta <= 5) ===")
    test_theorem_a_gadgets()
    print("  Gadgets (CONST_0/1, COPY, NAND, FANOUT_2 w/ saturated degs): PASS")
    nc, mv, me = test_theorem_a_circuits()
    print(f"  Full Phase-i circuits ({nc} circuits, max {mv}v/{me}e, Delta<=5): PASS")

    print("=== [2] Theorem B (planar Delta <= 7) ===")
    xover_sizes = test_theorem_b_gadgets()
    print(f"  Planar gadgets (COPY, NAND, FANOUT_2, XOR, CROSSOVER w/ rigid outer-face frame): PASS")
    print(f"  CROSSOVER (with 2 CONST_1 inputs): {xover_sizes}")
    nb, mv_b, me_b = test_theorem_b_circuits()
    print(f"  Full planar Phase-i circuits ({nb} circuits, max {mv_b}v/{me_b}e, Delta<=7, nx.check_planarity + top face): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
