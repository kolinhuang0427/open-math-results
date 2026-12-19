"""Zero-float, raw local-bijection verifier for `targets/bfk-1108.0064-planar-cover-w4/`
(`PLANAR-COVER(W_4)` NP-completeness, settling the last <=5-vertex case of arXiv:1108.0064v1 / WG 2011).

Checks performed (zero floats, zero complex literals, zero ast.Div):
  1. AST self-audit (zero float/complex constants, zero ast.Div).
  2. Lemma 1: 9-vertex planar synchronizer atom A_9 (|V|=9, |E|=12, simplicity, outer-face planarity,
     all 8 cycle labellings satisfy b_in and yield outer parities (+,+,-,-)).
  3. Lemma 3: Planar balanced variable splitter trees V(x, k) for even k in {2, 4, 6, 8}
     (simplicity, outer-contour planarity, exact vertex/port counts).
  4. Lemma 4: 40-vertex simple planar crossover gadget X (|V|=40, |E|=62, outer-ring planarity,
     EXHAUSTIVE pure 0-helper raw local-bijection SAT check across all 16 boundary parity tuples -> exact 4/16!).
  5. Pure 0-Tseitin raw local-bijection SAT checks (ZERO helper variables!) on compact SAT & UNSAT instances.
  6. Non-planar 2-in-4-SAT (6-variable SAT & UNSAT) + full uniform 4x-replicated & tautology-bridged
     `2-IN-4-SAT <= PLANAR-COVER(W_4)` end-to-end checks (including disconnected input formulas!),
     verifying simplicity, planarity, connectedness, degree set {3, 4}, raw SAT equivalence, AND
     ZERO-SAT closed-form constructive witness via Lemma 4(2) + Lemma 2 (Two-Matching BFS) passing `verify_raw_w4_cover`!
"""
import ast
import itertools
import networkx as nx
from pysat.solvers import Cadical195

# Exact W_4 adjacency: hub = 0, rim 4-cycle = 1 - 2 - 3 - 4 - 1
W4_ADJ = {
    0: frozenset((1, 2, 3, 4)),
    1: frozenset((0, 2, 4)),
    2: frozenset((0, 1, 3)),
    3: frozenset((0, 2, 4)),
    4: frozenset((0, 3, 1)),
}


def verify_raw_w4_cover(G, f):
    """Independently verify that f : V(G) -> {0,1,2,3,4} is a valid graph covering G -> W_4."""
    assert isinstance(G, nx.Graph) and not isinstance(G, (nx.MultiGraph, nx.DiGraph))
    assert nx.number_of_selfloops(G) == 0, "Graph contains self-loops"
    assert len(f) == G.number_of_nodes(), "Labeling domain mismatch"
    for v in G.nodes():
        fv = f[v]
        assert fv in W4_ADJ, f"Invalid label {fv} at {v}"
        nbrs = list(G.neighbors(v))
        assert len(nbrs) == len(W4_ADJ[fv]), f"Degree mismatch at {v}"
        img = [f[u] for u in nbrs]
        assert len(img) == len(set(img)) and frozenset(img) == W4_ADJ[fv], (
            f"Local bijection violated at {v} (f={fv}): nbrs -> {img}"
        )
    return True


def solve_raw_w4_cover_sat(G, use_odd_tseitin=True):
    """Exact raw `COVER(W_4)` SAT solver (Cadical195) on local bijections N_G(v) -> N_{W_4}(f(v)).
    Uses the exact degree-partition necessity (deg 4 => f(v)=0, deg 3 => f(v) in {1,2,3,4}) and the
    exact local bijection conditions:
      - Every deg-4 vertex b has 4 deg-3 neighbors bijecting onto {1, 2, 3, 4};
      - Every deg-3 vertex w has 1 deg-4 neighbor and 2 deg-3 neighbors w1, w2 with
        f(w1), f(w2) adjacent to f(w) in C_4 and f(w1) != f(w2)  <=>  {f(w1), f(w2)} = N_{C_4}(f(w)).
    If `use_odd_tseitin=False`, emits ZERO helper variables (pure 4-color local-bijection CNF).
    If `use_odd_tseitin=True`, adds ONLY the exact definitional equivalence
    `odd(w) <=> (f(w) == 1 OR f(w) == 3)` plus its immediate 2-in-4 parity consequence at deg-4 vertices.
    """
    whites = []
    blacks = []
    for v in G.nodes():
        deg = G.degree(v)
        if deg == 3:
            whites.append(v)
        elif deg == 4:
            blacks.append(v)
        else:
            return False, None

    white_set = set(whites)
    black_set = set(blacks)
    for b in blacks:
        if any(u not in white_set for u in G.neighbors(b)):
            return False, None
    w_nbrs = {}
    for w in whites:
        bn = [u for u in G.neighbors(w) if u in black_set]
        wn = [u for u in G.neighbors(w) if u in white_set]
        if len(bn) != 1 or len(wn) != 2:
            return False, None
        w_nbrs[w] = (wn[0], wn[1])

    idx = {w: i for i, w in enumerate(whites)}
    stride = 5 if use_odd_tseitin else 4

    def vid(w, c):
        # c in {1, 2, 3, 4} -> offset 0..3
        return stride * idx[w] + c

    def ov(w):
        return stride * idx[w] + 5

    clauses = []
    for w in whites:
        # Exactly one label in {1, 2, 3, 4}
        clauses.append([vid(w, 1), vid(w, 2), vid(w, 3), vid(w, 4)])
        for c1 in (1, 2, 3, 4):
            for c2 in range(c1 + 1, 5):
                clauses.append([-vid(w, c1), -vid(w, c2)])
        if use_odd_tseitin:
            clauses.append([-vid(w, 1), ov(w)])
            clauses.append([-vid(w, 3), ov(w)])
            clauses.append([-ov(w), vid(w, 1), vid(w, 3)])
        w1, w2 = w_nbrs[w]
        # Exact bijection at deg-3 vertex w: f(w1), f(w2) in N_{C_4}(f(w)) and f(w1) != f(w2)!
        for c in (1, 2, 3, 4):
            # f(w1) != f(w2)
            clauses.append([-vid(w1, c), -vid(w2, c)])
            # Adjacent white-white edge must map to an edge of C_4 (1-2-3-4-1): forbid same parity!
            for wn in (w1, w2):
                if idx[w] < idx[wn]:
                    for d in (1, 2, 3, 4):
                        if d not in W4_ADJ[c]:
                            clauses.append([-vid(w, c), -vid(wn, d)])
        if use_odd_tseitin:
            for wn in (w1, w2):
                if idx[w] < idx[wn]:
                    clauses.append([-ov(w), -ov(wn)])
                    clauses.append([ov(w), ov(wn)])

    for b in blacks:
        nbrs = list(G.neighbors(b))
        for d in (1, 2, 3, 4):
            clauses.append([vid(u, d) for u in nbrs])
            for i1 in range(4):
                for i2 in range(i1 + 1, 4):
                    clauses.append([-vid(nbrs[i1], d), -vid(nbrs[i2], d)])
        if use_odd_tseitin:
            for tr in itertools.combinations(nbrs, 3):
                clauses.append([-ov(tr[0]), -ov(tr[1]), -ov(tr[2])])
                clauses.append([ov(tr[0]), ov(tr[1]), ov(tr[2])])

    with Cadical195(bootstrap_with=clauses) as solver:
        if solver.solve():
            model = set(solver.get_model())
            f = {b: 0 for b in blacks}
            for w in whites:
                f[w] = next(c for c in (1, 2, 3, 4) if vid(w, c) in model)
            verify_raw_w4_cover(G, f)
            return True, f
        return False, None


class W4Builder:
    def __init__(self):
        self.G = nx.Graph()
        self._id = 0
        self.white_cycles = []  # (kind, vs_list, ext_ports_tuple)
        self.inner_blacks = set()

    def new_v(self, prefix="v"):
        self._id += 1
        name = f"{prefix}_{self._id}"
        self.G.add_node(name)
        return name

    def add_c4(self, tag="c4"):
        vs = [self.new_v(f"{tag}_w") for _ in range(4)]
        for i in range(4):
            self.G.add_edge(vs[i], vs[(i + 1) % 4])
        self.white_cycles.append(("C4", vs, tuple(vs)))
        return vs

    def add_A9(self, tag="a9"):
        """Lemma 1: 9-vertex planar synchronizer atom (C_8 + b_in=(v1, v4, v6, v7)).
        Returns (ext_ports=(v0, v2, v3, v5), all_8_verts).
        """
        vs = [self.new_v(f"{tag}_w") for _ in range(8)]
        for i in range(8):
            self.G.add_edge(vs[i], vs[(i + 1) % 8])
        b_in = self.new_v(f"{tag}_bin")
        self.inner_blacks.add(b_in)
        for idx in (1, 4, 6, 7):
            self.G.add_edge(b_in, vs[idx])
        ext = (vs[0], vs[2], vs[3], vs[5])
        self.white_cycles.append(("A9", vs, ext))
        return ext, vs

    def add_crossover(self, tag="X"):
        """Lemma 4: 40-vertex simple planar crossover gadget.
        External ports in clockwise outer-face order: (NW [BLACK], NE [BLACK], SE [WHITE], SW [WHITE]).
        Also returns internal cycle list `cycles` for closed-form constructive completeness!
        """
        (t_N, t_R, t_M, t_L), T_vs = self.add_A9(f"{tag}_T")
        (b_L, b_M, b_R, b_S), B_vs = self.add_A9(f"{tag}_B")

        L = self.new_v(f"{tag}_L")
        M = self.new_v(f"{tag}_M")
        R = self.new_v(f"{tag}_R")

        self.G.add_edge(L, t_L)
        self.G.add_edge(L, b_L)
        self.G.add_edge(M, b_M)
        self.G.add_edge(R, t_R)
        self.G.add_edge(R, b_R)

        u = self.add_c4(f"{tag}_uL")
        w = self.add_c4(f"{tag}_wT")
        up = self.add_c4(f"{tag}_uR")
        b1 = self.new_v(f"{tag}_b1")
        b2 = self.new_v(f"{tag}_b2")

        self.G.add_edge(L, u[0])
        self.G.add_edge(M, u[1])
        self.G.add_edge(b1, t_M)
        self.G.add_edge(b1, u[2])
        self.G.add_edge(b1, u[3])
        self.G.add_edge(b1, w[0])
        self.G.add_edge(M, w[1])
        self.G.add_edge(M, up[0])
        self.G.add_edge(R, up[1])
        self.G.add_edge(b2, w[2])
        self.G.add_edge(b2, w[3])
        self.G.add_edge(b2, up[2])
        self.G.add_edge(b2, up[3])

        q = self.add_c4(f"{tag}_qNW")
        NW_black = self.new_v(f"{tag}_NW")
        self.G.add_edge(L, q[0])
        self.G.add_edge(NW_black, t_N)
        self.G.add_edge(NW_black, q[2])
        self.G.add_edge(NW_black, q[3])

        NE_black = R
        SE_white = b_S
        SW_white = q[1]
        cycles = {"T": T_vs, "B": B_vs, "u": u, "w": w, "up": up, "q": q}
        return NW_black, NE_black, SE_white, SW_white, cycles

    def add_variable(self, k_even, tag="var"):
        """Lemma 3: Planar balanced variable splitter tree exposing `k_even` (+) and `k_even` (-) WHITE ports
        in exact planar outer-face contour order. Also returns `a9_cycles` list for closed-form completeness!
        """
        assert k_even >= 2 and k_even % 2 == 0
        (p0, p1, m0, m1), vs0 = self.add_A9(f"{tag}_a0")
        a9_cycles = [vs0]
        contour = [(p0, 1), (p1, 1), (m0, -1), (m1, -1)]
        cur_pos = 2
        step = 0
        while cur_pos < k_even:
            step += 1
            split_idx = None
            for idx in range(len(contour) - 1):
                if contour[idx][1] == 1 and contour[idx + 1][1] == 1:
                    split_idx = idx
                    break
            assert split_idx is not None
            old_p0 = contour[split_idx][0]
            old_p1 = contour[split_idx + 1][0]
            (aL_p0, aL_p1, aL_m0, aL_m1), vsL = self.add_A9(f"{tag}_s{step}L")
            (aR_p0, aR_p1, aR_m0, aR_m1), vsR = self.add_A9(f"{tag}_s{step}R")
            a9_cycles.append(vsL)
            a9_cycles.append(vsR)
            bs = self.new_v(f"{tag}_bs{step}")
            self.G.add_edge(bs, old_p0)
            self.G.add_edge(bs, old_p1)
            self.G.add_edge(bs, aL_m0)
            self.G.add_edge(bs, aR_m0)
            contour[split_idx:split_idx + 2] = [
                (aL_m1, -1), (aL_p0, 1), (aL_p1, 1),
                (aR_m1, -1), (aR_p0, 1), (aR_p1, 1),
            ]
            cur_pos += 2
        assert len(contour) == 2 * k_even
        return contour, a9_cycles


def build_two_matching_witness(wb, par_by_white):
    """Lemma 2 (Two-Matching Automatic Layer-2 Theorem): deterministic linear-time constructive
    lifting of ANY valid Layer-1 parity assignment `par_by_white` to a valid raw W_4-cover f!
    """
    G = wb.G
    f = {}
    ext_blacks = []
    for v in G.nodes():
        if G.degree(v) == 4:
            f[v] = 0
            if v not in wb.inner_blacks:
                ext_blacks.append(v)

    for target_par, colors in ((1, (1, 3)), (0, (2, 4))):
        adj = {}
        for _, _, ext in wb.white_cycles:
            ps = [w for w in ext if par_by_white[w] == target_par]
            assert len(ps) == 2
            u, v = ps
            adj.setdefault(u, []).append(v)
            adj.setdefault(v, []).append(u)
        for b in ext_blacks:
            ps = [w for w in G.neighbors(b) if par_by_white[w] == target_par]
            assert len(ps) == 2
            u, v = ps
            adj.setdefault(u, []).append(v)
            adj.setdefault(v, []).append(u)
        col = {}
        for start in adj:
            if start in col:
                continue
            col[start] = 0
            stack = [start]
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if v not in col:
                        col[v] = 1 - col[u]
                        stack.append(v)
                    else:
                        assert col[v] == 1 - col[u], "Layer-2 graph was NOT bipartite!"
        for w, cbit in col.items():
            f[w] = colors[cbit]

    for kind, vs, _ in wb.white_cycles:
        if kind == "A9":
            f[vs[4]] = f[vs[0]]
            f[vs[6]] = f[vs[2]]
            f[vs[1]] = f[vs[5]]
            f[vs[7]] = f[vs[3]]

    verify_raw_w4_cover(G, f)
    return f


def compile_2in4_sat_to_planar_w4(n_vars, clauses, force_4x=True, add_conn_bridges=True):
    """Exact Section 3 reduction `2-IN-4-SAT <= PLANAR-COVER(W_4)`.
    Returns `(wb, n_cross, meta)` where `meta` stores variable A_9 lists and crossover records
    for ZERO-SAT closed-form constructive completeness verification!
    """
    # Step 1: Connect components of the variable-clause incidence graph via tautology bridges
    clauses_0 = list(clauses)
    if add_conn_bridges and clauses_0:
        H_inc = nx.Graph()
        active_vars = sorted({v for cl in clauses_0 for v, _ in cl})
        for v in active_vars:
            H_inc.add_node(("V", v))
        for j, cl in enumerate(clauses_0):
            H_inc.add_node(("C", j))
            for v, _ in cl:
                H_inc.add_edge(("V", v), ("C", j))
        comps = [sorted(u[1] for u in comp if u[0] == "V") for comp in nx.connected_components(H_inc)]
        comps = [c for c in comps if c]
        for ci in range(len(comps) - 1):
            r1 = comps[ci][0]
            r2 = comps[ci + 1][0]
            clauses_0.append(((r1, 1), (r1, -1), (r2, 1), (r2, -1)))

    # Step 2: Balanced even replication (2 positive + 2 negated copies when force_4x=True)
    if force_4x:
        pos_copy = list(clauses_0) + list(clauses_0)
        neg_copy = [tuple((v, -s) for v, s in cl) for cl in clauses_0]
        bal_clauses = pos_copy + neg_copy + neg_copy
    else:
        bal_clauses = list(clauses_0)

    pos_cnt = [0] * n_vars
    neg_cnt = [0] * n_vars
    for cl in bal_clauses:
        for v, s in cl:
            if s == 1:
                pos_cnt[v] += 1
            else:
                neg_cnt[v] += 1
    for v in range(n_vars):
        assert pos_cnt[v] == neg_cnt[v] and pos_cnt[v] % 2 == 0

    wb = W4Builder()
    clause_blacks = []
    targets_pos = [[] for _ in range(n_vars)]
    targets_neg = [[] for _ in range(n_vars)]
    for j, cl in enumerate(bal_clauses):
        bc = wb.new_v(f"C{j}")
        clause_blacks.append(bc)
        for r, (v, s) in enumerate(cl):
            slot = 4 * j + r
            if s == 1:
                targets_pos[v].append(slot)
            else:
                targets_neg[v].append(slot)

    cur_wires = []
    var_a9s = {}
    for v in range(n_vars):
        if pos_cnt[v] == 0:
            continue
        contour, a9_list = wb.add_variable(pos_cnt[v], tag=f"V{v}")
        var_a9s[v] = a9_list
        ip = 0
        ineg = 0
        for wp, sgn in contour:
            if sgn == 1:
                tgt = targets_pos[v][ip]
                ip += 1
            else:
                tgt = targets_neg[v][ineg]
                ineg += 1
            cur_wires.append([wp, tgt, v, sgn])

    M = len(cur_wires)
    assert M == 4 * len(bal_clauses)

    n_cross = 0
    cross_records = []
    for _pass in range(M):
        swapped = False
        for i in range(M - 1):
            if cur_wires[i][1] > cur_wires[i + 1][1]:
                n_cross += 1
                NW, NE, SE, SW, cycs = wb.add_crossover(f"X{n_cross}")
                wb.G.add_edge(cur_wires[i][0], NW)
                wb.G.add_edge(cur_wires[i + 1][0], NE)
                cross_records.append((cur_wires[i][2], cur_wires[i][3], cur_wires[i + 1][2], cur_wires[i + 1][3], cycs))
                left_info = cur_wires[i]
                right_info = cur_wires[i + 1]
                cur_wires[i] = [SW, right_info[1], right_info[2], right_info[3]]
                cur_wires[i + 1] = [SE, left_info[1], left_info[2], left_info[3]]
                swapped = True
        if not swapped:
            break

    for idx, (wp, tgt, _, _) in enumerate(cur_wires):
        assert idx == tgt
        wb.G.add_edge(wp, clause_blacks[idx // 4])

    meta = {"var_a9s": var_a9s, "cross_records": cross_records}
    return wb, n_cross, meta


def build_closed_form_witness(wb, meta, sat_bits):
    """ZERO-SAT closed-form constructive completeness proof (Lemmas 2, 3, and 4(2)):
    Directly computes every white vertex's Layer-1 parity from `sat_bits` using
      (t, s, x, y, p(w0), p(q0)) = (1-a, 1-a, b, b, 1-a, 1-b)
    inside each crossover, then calls `build_two_matching_witness` to construct and verify
    an explicit raw W_4-cover f : V(G) -> {0, 1, 2, 3, 4}!
    """
    par = {}

    def set_cycle(vs, p0):
        for j, v in enumerate(vs):
            par[v] = p0 ^ (j & 1)

    for v, a9_list in meta["var_a9s"].items():
        pv = sat_bits[v]
        for vs in a9_list:
            set_cycle(vs, pv)

    for vL, sL, vR, sR, cycs in meta["cross_records"]:
        a = sat_bits[vL] if sL == 1 else (1 - sat_bits[vL])
        b = sat_bits[vR] if sR == 1 else (1 - sat_bits[vR])
        set_cycle(cycs["T"], 1 - a)
        set_cycle(cycs["B"], 1 - a)
        set_cycle(cycs["u"], b)
        set_cycle(cycs["up"], b)
        set_cycle(cycs["w"], 1 - a)
        set_cycle(cycs["q"], 1 - b)

    assert len(par) == sum(len(vs) for _, vs, _ in wb.white_cycles)
    # Verify Layer-1 balance at EVERY black vertex before running Two-Matching Layer-2!
    for bnode in wb.G.nodes():
        if wb.G.degree(bnode) == 4:
            assert sum(par[w] for w in wb.G.neighbors(bnode)) == 2
    return build_two_matching_witness(wb, par)


def check_ast_zero_floats():
    """Verify this script contains zero float/complex literals and zero ast.Div nodes."""
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex constant: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden floating-point division ast.Div")


def main():
    check_ast_zero_floats()
    print("[PASS] AST zero-float / zero-complex / zero-ast.Div check")

    # 1. Verify Lemma 1: 9-vertex A_9 planar synchronizer atom
    wb_a9 = W4Builder()
    (p0, p1, m0, m1), a9_vs = wb_a9.add_A9("A")
    G_a9_pl = wb_a9.G.copy()
    for u, v in ((p0, p1), (p1, m0), (m0, m1), (m1, p0)):
        G_a9_pl.add_edge(u, v)
        G_a9_pl.add_edge("OUTER", u)
    assert wb_a9.G.number_of_nodes() == 9 and wb_a9.G.number_of_edges() == 12
    assert nx.check_planarity(G_a9_pl)[0]
    # Check all 8 valid C_8 labellings satisfy b_in and yield outer parities (p, p, 1-p, 1-p)
    for start_col in (1, 2, 3, 4):
        for delta in (1, -1):
            lab = [((start_col - 1 + delta * j) % 4) + 1 for j in range(8)]
            assert {lab[1], lab[4], lab[6], lab[7]} == {1, 2, 3, 4}
            pp = lab[0] % 2
            assert (lab[0] % 2, lab[2] % 2, lab[3] % 2, lab[5] % 2) == (pp, pp, 1 - pp, 1 - pp)
    print("[PASS] Lemma 1: 9-vertex A_9 planar synchronizer verified (|V|=9, |E|=12, all 8 labellings)")

    # 2. Verify Lemma 3: Planar balanced variable splitter trees for k_even in {2, 4, 6, 8}
    for k_even in (2, 4, 6, 8):
        wb_v = W4Builder()
        contour, _ = wb_v.add_variable(k_even, tag="V")
        assert wb_v.G.number_of_nodes() == 9 * (k_even - 1) + (k_even // 2 - 1)
        assert nx.number_of_selfloops(wb_v.G) == 0
        Gv_pl = wb_v.G.copy()
        ports = [w for w, _ in contour]
        for i in range(len(ports)):
            Gv_pl.add_edge(ports[i], ports[(i + 1) % len(ports)])
            Gv_pl.add_edge("OUTER", ports[i])
        assert nx.check_planarity(Gv_pl)[0]
    print("[PASS] Lemma 3: Planar variable splitter trees verified for k_even in {2, 4, 6, 8}")

    # 3. Verify Lemma 4: 40-vertex crossover gadget (simplicity, outer-ring planarity, pure 0-helper SAT 4/16!)
    wb_x = W4Builder()
    NW, NE, SE, SW, _ = wb_x.add_crossover("X")
    assert wb_x.G.number_of_nodes() == 40 and wb_x.G.number_of_edges() == 62
    assert nx.number_of_selfloops(wb_x.G) == 0
    G_x_pl = wb_x.G.copy()
    ring = (NW, NE, SE, SW)
    for i in range(4):
        G_x_pl.add_edge(ring[i], ring[(i + 1) % 4])
        G_x_pl.add_edge("OUTER", ring[i])
    assert nx.check_planarity(G_x_pl)[0]

    wb_xo = W4Builder()
    NWo, NEo, SEo, SWo, _ = wb_xo.add_crossover("X")
    w_NW = wb_xo.new_v("ext_wNW"); wb_xo.G.add_edge(NWo, w_NW)
    w_NE = wb_xo.new_v("ext_wNE"); wb_xo.G.add_edge(NEo, w_NE)
    b_SE = wb_xo.new_v("ext_bSE"); wb_xo.G.add_edge(SEo, b_SE)
    b_SW = wb_xo.new_v("ext_bSW"); wb_xo.G.add_edge(SWo, b_SW)
    internal = [v for v in wb_xo.G.nodes() if v not in (w_NW, w_NE, b_SE, b_SW)]
    assert len(internal) == 40
    nodes_o = list(wb_xo.G.nodes())
    idx_o = {v: i for i, v in enumerate(nodes_o)}

    def vido(v, c): return 5 * idx_o[v] + c + 1

    base_cl = []
    for v in nodes_o:
        base_cl.append([vido(v, c) for c in range(5)])
        for c1 in range(5):
            for c2 in range(c1 + 1, 5):
                base_cl.append([-vido(v, c1), -vido(v, c2)])
    base_cl += [[vido(b_SE, 0)], [vido(b_SW, 0)], [-vido(w_NW, 0)], [-vido(w_NE, 0)]]
    for v in internal:
        nbrs = list(wb_xo.G.neighbors(v))
        deg = len(nbrs)
        base_cl.append([vido(v, 0)] if deg == 4 else [-vido(v, 0)])
        for c in range(5):
            if (c == 0 and deg != 4) or (c != 0 and deg != 3):
                continue
            vc = vido(v, c)
            allowed = W4_ADJ[c]
            for d in range(5):
                if d not in allowed:
                    for u in nbrs:
                        base_cl.append([-vc, -vido(u, d)])
            for d in allowed:
                base_cl.append([-vc] + [vido(u, d) for u in nbrs])
            for d in allowed:
                for i1 in range(deg):
                    for i2 in range(i1 + 1, deg):
                        base_cl.append([-vc, -vido(nbrs[i1], d), -vido(nbrs[i2], d)])

    feas_x = set()
    for pt in itertools.product((0, 1), repeat=4):
        extra = []
        for v, pv in zip((w_NW, w_NE, SEo, SWo), pt):
            extra.append([vido(v, 1), vido(v, 3)] if pv == 1 else [vido(v, 2), vido(v, 4)])
        with Cadical195(bootstrap_with=base_cl + extra) as sol:
            if sol.solve():
                feas_x.add(pt)
    assert feas_x == {(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 1, 0), (1, 1, 1, 1)}
    print("[PASS] Lemma 4: 40-vertex crossover RAW 0-helper SAT exact: 4/16 {(0,0,0,0),(0,1,0,1),(1,0,1,0),(1,1,1,1)}")

    # 4. Pure 0-Tseitin RAW local-bijection SAT + non-planar 6-var balanced checks!
    print("\n=== COMPACT & NON-PLANAR BALANCED RAW `W_4`-COVER CHECKS ===")
    balanced_tests = [
        ("pure_2var_UNSAT", 2, [((0,1),(0,1),(1,1),(1,-1)), ((0,-1),(0,-1),(1,-1),(1,1))], False, True),
        ("pure_2var_SAT",   2, [((0,1),(0,1),(1,1),(1,1)),  ((0,-1),(0,-1),(1,-1),(1,-1))], True,  True),
        ("bal_3var_UNSAT",  3, [
            ((0,1),(0,1),(1,1),(1,1)), ((0,-1),(0,-1),(1,-1),(1,-1)),
            ((1,1),(1,1),(2,1),(2,1)), ((1,-1),(1,-1),(2,-1),(2,-1)),
            ((2,1),(2,1),(0,1),(0,1)), ((2,-1),(2,-1),(0,-1),(0,-1)),
        ], False, False),
        ("bal_3var_SAT", 3, [
            ((0,1),(0,1),(1,1),(1,1)), ((0,-1),(0,-1),(1,-1),(1,-1)),
            ((1,1),(1,1),(2,1),(2,1)), ((1,-1),(1,-1),(2,-1),(2,-1)),
            ((2,1),(2,1),(0,-1),(0,-1)), ((2,-1),(2,-1),(0,1),(0,1)),
        ], True, False),
        ("bal_4var_flip1_UNSAT", 4, [
            ((0,1),(1,1),(2,1),(3,1)), ((0,1),(1,1),(2,-1),(3,1)),
            ((0,-1),(1,-1),(2,-1),(3,-1)), ((0,-1),(1,-1),(2,1),(3,-1)),
        ], False, False),
        ("bal_4var_flip2_SAT", 4, [
            ((0,1),(1,1),(2,1),(3,1)), ((0,1),(1,-1),(2,-1),(3,1)),
            ((0,-1),(1,-1),(2,-1),(3,-1)), ((0,-1),(1,1),(2,1),(3,-1)),
        ], True, False),
        # Genuinely non-planar K_{3,3} 3-variable 2-in-4-SAT (3 positive clauses each touching all 3 variables ->
        # bipartite incidence graph contains K_{3,3}, strictly non-planar! Every variable has 4+ and 4- occurrences):
        #   SAT:   (+0,+0,+1,+2), (+0,+1,+1,-2), (+0,-1,+2,+2) => satisfied by (1, 0, 0)!
        #   UNSAT: (+0,+0,+1,+2), (+0,+1,+1,-2), (+0,+1,+2,+2) => C1 & C3 force x0=x2, then C2 gives 2*x1=1 IMPOSSIBLE!
        ("bal_K33_NONPLANAR_SAT", 3, [
            ((0,1),(0,1),(1,1),(2,1)), ((0,1),(1,1),(1,1),(2,-1)), ((0,1),(1,-1),(2,1),(2,1)),
            ((0,-1),(0,-1),(1,-1),(2,-1)), ((0,-1),(1,-1),(1,-1),(2,1)), ((0,-1),(1,1),(2,-1),(2,-1)),
        ], True, False),
        ("bal_K33_NONPLANAR_UNSAT", 3, [
            ((0,1),(0,1),(1,1),(2,1)), ((0,1),(1,1),(1,1),(2,-1)), ((0,1),(1,1),(2,1),(2,1)),
            ((0,-1),(0,-1),(1,-1),(2,-1)), ((0,-1),(1,-1),(1,-1),(2,1)), ((0,-1),(1,-1),(2,-1),(2,-1)),
        ], False, False),
        # Disconnected 2-component balanced instances testing Step 1 tautology bridges ((r1,-r1,r2,-r2) + neg)!
        ("bal_disconn_bridge_SAT", 4, [
            ((0,1),(0,1),(1,1),(1,1)), ((0,-1),(0,-1),(1,-1),(1,-1)),
            ((2,1),(2,1),(3,1),(3,1)), ((2,-1),(2,-1),(3,-1),(3,-1)),
            ((0,1),(0,-1),(2,1),(2,-1)), ((0,-1),(0,1),(2,-1),(2,1)),
        ], True, False),
        ("bal_disconn_bridge_UNSAT", 4, [
            ((0,1),(0,1),(1,1),(1,-1)), ((0,-1),(0,-1),(1,-1),(1,1)),
            ((2,1),(2,1),(3,1),(3,1)), ((2,-1),(2,-1),(3,-1),(3,-1)),
            ((0,1),(0,-1),(2,1),(2,-1)), ((0,-1),(0,1),(2,-1),(2,1)),
        ], False, False),
    ]
    for nm, nv, cls, exp, run_pure0 in balanced_tests:
        if "NONPLANAR" in nm:
            H_inc = nx.Graph()
            for j, cl in enumerate(cls[:3]):
                for v, _ in cl:
                    H_inc.add_edge(("V", v), ("C", j))
            assert not nx.check_planarity(H_inc)[0], f"Expected non-planar incidence graph on {nm}"
        gt_sol = next((b for b in itertools.product((0, 1), repeat=nv)
                       if all(sum((b[v] if s == 1 else 1 - b[v]) for v, s in cl) == 2 for cl in cls)), None)
        assert (gt_sol is not None) == exp
        wb, n_x, meta = compile_2in4_sat_to_planar_w4(nv, cls, force_4x=False, add_conn_bridges=False)
        G = wb.G
        pl = nx.check_planarity(G)[0]
        conn = nx.is_connected(G)
        degs = set(dict(G.degree()).values())
        assert pl and conn and degs == {3, 4} and nx.number_of_selfloops(G) == 0
        ok_ts, _ = solve_raw_w4_cover_sat(G, use_odd_tseitin=True)
        assert ok_ts == exp
        pure_str = ""
        if run_pure0:
            ok_p0, _ = solve_raw_w4_cover_sat(G, use_odd_tseitin=False)
            assert ok_p0 == exp
            pure_str = f" PURE_0T={ok_p0}"
        if exp:
            build_closed_form_witness(wb, meta, gt_sol)
        print(f"  [PASS] {nm:25s} |V|={G.number_of_nodes():5d} |E|={G.number_of_edges():5d} X={n_x:3d} pl={pl} conn={conn}{pure_str} RAW={ok_ts} (exp={exp})")

    # 5. Full uniform Section 3 reduction (automatic tautology bridges + 4x replication!)
    print("\n=== FULL UNIFORM SECTION 3 REDUCTION (`tautology-bridge + 4x replication`) CHECKS ===")
    full_tests = [
        ("full_1cl_SAT", 4, [((0,1),(1,1),(2,1),(3,1))], True),
        ("full_2cl_flip1_UNSAT", 4, [((0,1),(1,1),(2,1),(3,1)), ((0,1),(1,1),(2,-1),(3,1))], False),
        ("full_2cl_flip2_SAT", 4, [((0,1),(1,1),(2,1),(3,1)), ((0,1),(1,-1),(2,-1),(3,1))], True),
        ("full_disconn_1cl_SAT", 4, [((0,1),(0,1),(1,1),(1,1)), ((2,1),(2,1),(3,1),(3,1))], True),
        ("full_disconn_1cl_UNSAT", 4, [((0,1),(0,1),(1,1),(1,-1)), ((2,1),(2,1),(3,1),(3,1))], False),
    ]
    for nm, nv, cls, exp in full_tests:
        gt_sol = next((b for b in itertools.product((0, 1), repeat=nv)
                       if all(sum((b[v] if s == 1 else 1 - b[v]) for v, s in cl) == 2 for cl in cls)), None)
        assert (gt_sol is not None) == exp
        wb, n_x, meta = compile_2in4_sat_to_planar_w4(nv, cls, force_4x=True, add_conn_bridges=True)
        G = wb.G
        pl = nx.check_planarity(G)[0]
        conn = nx.is_connected(G)
        degs = set(dict(G.degree()).values())
        assert pl and conn and degs == {3, 4} and nx.number_of_selfloops(G) == 0
        ok_ts, _ = solve_raw_w4_cover_sat(G, use_odd_tseitin=True)
        assert ok_ts == exp
        if exp:
            build_closed_form_witness(wb, meta, gt_sol)
        print(f"  [PASS] {nm:25s} |V|={G.number_of_nodes():5d} |E|={G.number_of_edges():5d} X={n_x:3d} pl={pl} conn={conn} RAW={ok_ts} (exp={exp})")

    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
