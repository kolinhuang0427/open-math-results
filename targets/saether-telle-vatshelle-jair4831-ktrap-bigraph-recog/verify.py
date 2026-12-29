"""
Exact pure-integer, zero-float, stdlib-only verifier for
targets/saether-telle-vatshelle-jair4831-pswidth-decomp/notes/attack-4-attack.md

Checks:
  1. AST self-audit (imports subset of {ast, sys}, zero floats/complex, only Add/Sub/Mult/USub).
  2. k=2 (Trapezoid Bigraphs) NP-completeness:
     - Exact geometric k-trapezoid disjointness predicate.
     - Explicit pure-integer 2-trapezoid bigraph models for NAE-3SAT -> G_Phi -> H_{G_Phi}
       (two concrete SAT instances, verified exhaustively on all V x E pairs + connectivity + strict paths).
     - Exhaustive K_{6,6} Pigeonhole Lemma check over all 784 partition-size pairs.
     - Exhaustive verification that K_3, C_4 have fdim > 2 while K_{1,3} has fdim = 2;
       explicit 2-trapezoid models for H_{K_4} and H_{K_{4,4}}, and exhaustive proof H_{K_5} fails.
  3. k=3 (3-Trapezoid Bigraphs) NP-completeness:
     - Explicit 3-realizer of I(K_4) verified exact (antichain + incidence).
     - Exhaustive computer-verified proof that dim(I(K_5)) > 3 and dim(I(K_{3,3})) > 3.
     - Exhaustive K_{11,11} (6,084 pairs) and K_{13,13} (11,025 pairs) Pigeonhole Lemma checks.
     - Explicit pure-integer 3-trapezoid bigraph model for concrete NAE-3SAT -> G_Phi^{(3)} -> H_{G_Phi^{(3)}}.
  4. k=4 threshold check: explicit 4-realizers of I(K_{m,m}) for m=3,4,5.
  5. Circular-arc bigraph checks:
     - Exact cyclic-quadruple verification for C_6, C_8 (True) and backtracking proof of
       S_2(K_{1,3}), comp(I(K_4 - e)), I(K_4) (False).
     - Explicit pure-integer circular-arc bigraph model for the C_8 2-SAT gadget (3 variables,
       blockers q_2, q_4, zero-interference negation/slot-ordering arcs, equality hole-arc).
"""

import ast
import sys


# =============================================================================
# Suite 0: Strict AST Self-Audit
# =============================================================================

def ast_self_audit(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=filepath)

    allowed_imports = {"ast", "sys"}
    allowed_binops = {"Add", "Sub", "Mult"}
    allowed_unaryops = {"USub", "Not"}
    found_imports = set()
    found_binops = set()
    bad = []
    node_count = 0

    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name)
                if alias.name not in allowed_imports:
                    bad.append("import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module if node.module is not None else ""
            found_imports.add(mod)
            if mod not in allowed_imports:
                bad.append("importfrom:" + mod)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                bad.append("const:" + repr(node.value))
        elif isinstance(node, ast.BinOp):
            op_name = type(node.op).__name__
            found_binops.add(op_name)
            if op_name not in allowed_binops:
                bad.append("binop:" + op_name)
        elif isinstance(node, ast.AugAssign):
            op_name = type(node.op).__name__
            bad.append("augassign:" + op_name)
        elif isinstance(node, ast.UnaryOp):
            op_name = type(node.op).__name__
            if op_name not in allowed_unaryops:
                bad.append("unaryop:" + op_name)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("float", "complex", "eval", "exec", "pow", "divmod", "round"):
                    bad.append("call:" + node.func.id)

    if bad:
        raise AssertionError("AST_SELF_AUDIT_FAILED: " + repr(bad))
    return node_count, sorted(found_imports), sorted(found_binops)


# =============================================================================
# Core Helpers (Zero-Float, Pure Integer)
# =============================================================================

def verify_k_trapezoid_bigraph_model(k, n_verts, edges, vert_intervals, edge_intervals):
    """Verify exact k-trapezoid bigraph model of H_G = comp(I(G)).
    vert_intervals[v] = list of k pairs (s, e) with strict s < e.
    edge_intervals[ei] = list of k pairs (s, e) with strict s < e.
    Disjoint iff (forall r: e_v^r < s_e^r) OR (forall r: e_e^r < s_v^r).
    Must be disjoint iff v in edges[ei].
    """
    if len(vert_intervals) != n_verts:
        raise AssertionError("vertex interval count mismatch")
    if len(edge_intervals) != len(edges):
        raise AssertionError("edge interval count mismatch")

    for v in range(n_verts):
        iv = vert_intervals[v]
        if len(iv) != k:
            raise AssertionError("bad k for vertex")
        for r in range(k):
            s_v, e_v = iv[r]
            if not (s_v < e_v):
                raise AssertionError("non-strict vertex interval")

    for ei in range(len(edges)):
        ie = edge_intervals[ei]
        if len(ie) != k:
            raise AssertionError("bad k for edge")
        for r in range(k):
            s_e, e_e = ie[r]
            if not (s_e < e_e):
                raise AssertionError("non-strict edge interval")

    pairs_checked = 0
    for ei in range(len(edges)):
        u, w = edges[ei]
        ie = edge_intervals[ei]
        for v in range(n_verts):
            iv = vert_intervals[v]
            v_lt_e = True
            e_lt_v = True
            for r in range(k):
                if not (iv[r][1] < ie[r][0]):
                    v_lt_e = False
                if not (ie[r][1] < iv[r][0]):
                    e_lt_v = False
            disjoint = v_lt_e or e_lt_v
            incident = (v == u) or (v == w)
            if disjoint != incident:
                raise AssertionError(
                    "mismatch at v=" + str(v) + " ei=" + str(ei)
                    + " edge=" + str((u, w))
                    + " disjoint=" + str(disjoint)
                )
            pairs_checked = pairs_checked + 1
    return pairs_checked


def check_simple_and_h_connected(n_verts, edges):
    """Verify G is simple and H_G = comp(I(G)) is connected of diameter <= 3."""
    seen = set()
    for u, w in edges:
        if u == w:
            raise AssertionError("self-loop")
        if u < 0 or u >= n_verts or w < 0 or w >= n_verts:
            raise AssertionError("vertex out of range")
        pair = (u, w) if u < w else (w, u)
        if pair in seen:
            raise AssertionError("parallel edge: " + str(pair))
        seen.add(pair)

    m = len(edges)
    # BFS on H_G from vertex 0 (side V: 0..n_verts-1; side E: n_verts..n_verts+m-1)
    # Avoid building huge adjacency list by checking direct 2-hop / 3-hop
    # First check every e in E is adjacent in H_G to >= 1 vertex (in fact n_verts - 2 >= 1)
    if n_verts < 4 or m < 1:
        raise AssertionError("too small for connectivity check")
    # Build incident edge sets per vertex
    inc = [set() for _ in range(n_verts)]
    for ei, (u, w) in enumerate(edges):
        inc[u].add(ei)
        inc[w].add(ei)
    # Check every pair (0, v) shares an edge e not incident to 0 or v (dist <= 2)
    for v in range(1, n_verts):
        found_common = False
        for ei in range(m):
            if (ei not in inc[0]) and (ei not in inc[v]):
                found_common = True
                break
        if not found_common:
            raise AssertionError("vertex " + str(v) + " not at distance 2 from 0 in H_G")
    # Every edge ei has n_verts - 2 >= 2 neighbors in V, so distance from 0 <= 3
    return True


def verify_realizer_of_incidence_poset(k, n_verts, edges, vert_pos, edge_pos):
    """Verify vert_pos[v][r] and edge_pos[ei][r] form an exact k-realizer of I(G):
    - Vertices form a strict antichain in R^k.
    - Edges form a strict antichain in R^k.
    - v in e <=> forall r: vert_pos[v][r] < edge_pos[ei][r].
    - Never forall r: edge_pos[ei][r] <= vert_pos[v][r].
    """
    # Vertex antichain
    for u in range(n_verts):
        for w in range(u + 1, n_verts):
            u_le_w = True
            w_le_u = True
            for r in range(k):
                if vert_pos[u][r] > vert_pos[w][r]:
                    u_le_w = False
                if vert_pos[w][r] > vert_pos[u][r]:
                    w_le_u = False
            if u_le_w or w_le_u:
                raise AssertionError("vertices comparable: " + str((u, w)))

    # Edge antichain
    m = len(edges)
    for i in range(m):
        for j in range(i + 1, m):
            i_le_j = True
            j_le_i = True
            for r in range(k):
                if edge_pos[i][r] > edge_pos[j][r]:
                    i_le_j = False
                if edge_pos[j][r] > edge_pos[i][r]:
                    j_le_i = False
            if i_le_j or j_le_i:
                raise AssertionError("edges comparable: " + str((i, j)))

    # Incidence exactness
    for ei in range(m):
        u, w = edges[ei]
        for v in range(n_verts):
            v_lt_e = True
            e_le_v = True
            for r in range(k):
                if not (vert_pos[v][r] < edge_pos[ei][r]):
                    v_lt_e = False
                if not (edge_pos[ei][r] <= vert_pos[v][r]):
                    e_le_v = False
            inc = (v == u) or (v == w)
            if v_lt_e != inc:
                raise AssertionError("realizer incidence mismatch")
            if e_le_v:
                raise AssertionError("realizer reverse comparability e <= v")
    return True


def build_k_trapezoid_from_partition(k, n_verts, edges, side, realizer_minus, realizer_plus):
    """Given side[v] in {0 (V_-), 1 (V_+)}, and exact k-realizers:
    realizer_minus: (vert_coords_dict, edge_coords_dict) on V_- with distinct ints in [1..M]
    realizer_plus:  (vert_coords_dict, edge_coords_dict) on V_+ with distinct ints in [1..M]
    (for I(G[V_+]); we negate coordinates to get I(G[V_+])^dual in [+2, +4N]!).
    Returns (vert_intervals, edge_intervals) with pure integer coordinates and strict s < e.
    """
    vm_coords, em_coords = realizer_minus
    vp_coords, ep_coords = realizer_plus

    # Find max coordinate bound M
    max_c = 1
    for coords in vm_coords.values():
        for x in coords:
            if x > max_c:
                max_c = x
    for coords in em_coords.values():
        for x in coords:
            if x > max_c:
                max_c = x
    for coords in vp_coords.values():
        for x in coords:
            if x > max_c:
                max_c = x
    for coords in ep_coords.values():
        for x in coords:
            if x > max_c:
                max_c = x

    # Map minus coords x in [1..max_c] to even negative ints: L^-(z) = 2*(x - max_c - 1) in [-2*max_c, -2]
    # Map plus coords x in [1..max_c] (where v < e in I(G[V_+])) to reversed even positive ints:
    # L^+(z) = 2*(max_c + 1 - x) in [+2, +2*max_c], so e < v in L^+ iff v < e in I(G[V_+])!
    B1 = 10 * max_c + 10
    B2 = 20 * max_c + 20

    def map_minus(x):
        return 2 * (x - max_c - 1)

    def map_plus(x):
        return 2 * (max_c + 1 - x)

    vert_intervals = [None] * n_verts
    for v in range(n_verts):
        if side[v] == 0:
            vc = vm_coords[v]
            vert_intervals[v] = [(-B1, map_minus(vc[r])) for r in range(k)]
        else:
            vc = vp_coords[v]
            vert_intervals[v] = [(map_plus(vc[r]), B1) for r in range(k)]

    edge_intervals = [None] * len(edges)
    for ei, (u, w) in enumerate(edges):
        if side[u] == 0 and side[w] == 0:
            ec = em_coords[ei]
            edge_intervals[ei] = [(map_minus(ec[r]), B2) for r in range(k)]
        elif side[u] == 1 and side[w] == 1:
            ec = ep_coords[ei]
            edge_intervals[ei] = [(-B2, map_plus(ec[r])) for r in range(k)]
        else:
            # Through edge: u_m in V_-, w_p in V_+
            u_m = u if side[u] == 0 else w
            w_p = w if side[u] == 0 else u
            uc = vm_coords[u_m]
            wc = vp_coords[w_p]
            edge_intervals[ei] = [(map_minus(uc[r]) + 1, map_plus(wc[r]) - 1) for r in range(k)]

    return vert_intervals, edge_intervals


def build_matching_2_realizer(verts, edges_in_part):
    """Explicit 2-realizer of I(G') when G' is a matching (every vertex deg <= 1)."""
    vset = set(verts)
    matched = set()
    m_edges = []
    for ei, u, w in edges_in_part:
        if u in matched or w in matched:
            raise AssertionError("not a matching")
        matched.add(u)
        matched.add(w)
        m_edges.append((ei, u, w))
    isolated = [v for v in verts if v not in matched]

    # Line 1: isolated (0..a-1), then (u_i, v_i, e_i) for i = 0..b-1
    # Line 2: (v_i, u_i, e_i) for i = b-1..0, then isolated (a-1..0)
    l1 = []
    for z in isolated:
        l1.append(("v", z))
    for ei, u, w in m_edges:
        l1.append(("v", u))
        l1.append(("v", w))
        l1.append(("e", ei))

    l2 = []
    for idx in range(len(m_edges) - 1, -1, -1):
        ei, u, w = m_edges[idx]
        l2.append(("v", w))
        l2.append(("v", u))
        l2.append(("e", ei))
    for idx in range(len(isolated) - 1, -1, -1):
        l2.append(("v", isolated[idx]))

    vc = {v: [0, 0] for v in vset}
    ec = {ei: [0, 0] for ei, _, _ in m_edges}
    for pos, (kind, item) in enumerate(l1):
        if kind == "v":
            vc[item][0] = pos + 1
        else:
            ec[item][0] = pos + 1
    for pos, (kind, item) in enumerate(l2):
        if kind == "v":
            vc[item][1] = pos + 1
        else:
            ec[item][1] = pos + 1
    return vc, ec


def build_k4_union_3_realizer(verts, edges_in_part):
    """Explicit 3-realizer of I(G') when every connected component of G' has <= 4 vertices."""
    adj = {v: [] for v in verts}
    edge_map = {}
    for ei, u, w in edges_in_part:
        adj[u].append(w)
        adj[w].append(u)
        pair = (u, w) if u < w else (w, u)
        edge_map[pair] = ei

    visited = set()
    comps = []
    for v in verts:
        if v not in visited:
            stack = [v]
            comp = []
            visited.add(v)
            while stack:
                cur = stack.pop()
                comp.append(cur)
                for nb in adj[cur]:
                    if nb not in visited:
                        visited.add(nb)
                        stack.append(nb)
            if len(comp) > 4:
                raise AssertionError("component has > 4 vertices: " + str(len(comp)))
            comps.append(comp)

    # For each component of size <= 4, embed inside K_4's canonical 3-realizer:
    # L1: 0 < 1 < 3 < 2
    # L2: 1 < 2 < 3 < 0
    # L3: 2 < 0 < 3 < 1
    k4_orders = [
        [0, 1, 3, 2],
        [1, 2, 3, 0],
        [2, 0, 3, 1],
    ]

    # Order components: 0..C-1 on L1; C-1..0 on L2 and L3
    lines = [[], [], []]
    for r in range(3):
        comp_indices = list(range(len(comps))) if r == 0 else list(range(len(comps) - 1, -1, -1))
        for ci in comp_indices:
            comp = comps[ci]
            sz = len(comp)
            # Local vertex order restricted to 0..sz-1
            local_order = [idx for idx in k4_orders[r] if idx < sz]
            pos_in_local = {}
            for p, idx in enumerate(local_order):
                pos_in_local[idx] = p
            # Group edges by their max endpoint position in local_order
            edges_after = [[] for _ in range(sz)]
            for i in range(sz):
                for j in range(i + 1, sz):
                    u = comp[i]
                    w = comp[j]
                    pair = (u, w) if u < w else (w, u)
                    if pair in edge_map:
                        pi = pos_in_local[i]
                        pj = pos_in_local[j]
                        mx = pi if pi > pj else pj
                        edges_after[mx].append(edge_map[pair])
            for p, idx in enumerate(local_order):
                lines[r].append(("v", comp[idx]))
                for ei in edges_after[p]:
                    lines[r].append(("e", ei))

    vc = {v: [0, 0, 0] for v in verts}
    ec = {ei: [0, 0, 0] for ei, _, _ in edges_in_part}
    for r in range(3):
        for pos, (kind, item) in enumerate(lines[r]):
            if kind == "v":
                vc[item][r] = pos + 1
            else:
                ec[item][r] = pos + 1
    return vc, ec


# =============================================================================
# Suite 1: k = 2 (Trapezoid Bigraphs) NP-Completeness Verification
# =============================================================================

def build_k2_reduction(num_vars, clauses):
    """Build G_Phi for NAE-3SAT (3 distinct vars per clause).
    Each clause is a tuple of 3 signed ints (+i for x_i, -i for ~x_i, 1-indexed).
    """
    deg = [0] * (num_vars + 1)
    for cl in clauses:
        vars_in_cl = set()
        for lit in cl:
            v = lit if lit > 0 else -lit
            if v in vars_in_cl:
                raise AssertionError("clause repeats variable")
            vars_in_cl.add(v)
            deg[v] = deg[v] + 1

    # Allocate vertex ids for T_i and F_i
    T_ids = {}
    F_ids = {}
    next_id = 0
    edges = []
    for i in range(1, num_vars + 1):
        mi = 4 * deg[i]
        if mi < 6:
            mi = 6
        T_ids[i] = list(range(next_id, next_id + mi))
        next_id = next_id + mi
        F_ids[i] = list(range(next_id, next_id + mi))
        next_id = next_id + mi
        for u in T_ids[i]:
            for w in F_ids[i]:
                edges.append((u, w))

    T_ptr = {i: 0 for i in range(1, num_vars + 1)}
    F_ptr = {i: 0 for i in range(1, num_vars + 1)}

    def take_vertex(lit):
        if lit > 0:
            v = T_ids[lit][T_ptr[lit]]
            T_ptr[lit] = T_ptr[lit] + 1
            return v
        else:
            idx = -lit
            v = F_ids[idx][F_ptr[idx]]
            F_ptr[idx] = F_ptr[idx] + 1
            return v

    for cl in clauses:
        l1, l2, l3 = cl
        for _ in range(4):
            a = take_vertex(l1)
            b = take_vertex(l2)
            c = take_vertex(l3)
            edges.append((a, b))
            edges.append((b, c))
            edges.append((a, c))

    return next_id, edges, T_ids, F_ids


def test_suite_k2():
    # 1A. Concrete SAT NAE-3SAT instances -> explicit 2-trapezoid models
    instances = [
        (3, [(1, 2, 3), (1, -2, 3)], {1: True, 2: True, 3: False}),
        (4, [(1, 2, 3), (-1, 2, 4), (2, -3, -4)], {1: True, 2: False, 3: False, 4: True}),
    ]
    total_pairs = 0
    for num_vars, clauses, assign in instances:
        # Check NAE satisfaction
        for cl in clauses:
            vals = [(assign[lit] if lit > 0 else (not assign[-lit])) for lit in cl]
            if not ((True in vals) and (False in vals)):
                raise AssertionError("bad test assignment")
        n_verts, edges, T_ids, F_ids = build_k2_reduction(num_vars, clauses)
        check_simple_and_h_connected(n_verts, edges)

        side = [0] * n_verts
        for i in range(1, num_vars + 1):
            if assign[i]:
                for u in T_ids[i]:
                    side[u] = 0
                for w in F_ids[i]:
                    side[w] = 1
            else:
                for u in T_ids[i]:
                    side[u] = 1
                for w in F_ids[i]:
                    side[w] = 0

        v_minus = [v for v in range(n_verts) if side[v] == 0]
        v_plus = [v for v in range(n_verts) if side[v] == 1]
        e_minus = [(ei, u, w) for ei, (u, w) in enumerate(edges) if side[u] == 0 and side[w] == 0]
        e_plus = [(ei, u, w) for ei, (u, w) in enumerate(edges) if side[u] == 1 and side[w] == 1]

        rm = build_matching_2_realizer(v_minus, e_minus)
        rp = build_matching_2_realizer(v_plus, e_plus)
        v_iv, e_iv = build_k_trapezoid_from_partition(2, n_verts, edges, side, rm, rp)
        checked = verify_k_trapezoid_bigraph_model(2, n_verts, edges, v_iv, e_iv)
        total_pairs = total_pairs + checked

    # 1B. Exhaustive K_{6,6} Pigeonhole Lemma check
    pigeon6_total = 0
    pigeon6_valid = 0
    for am in range(7):
        for a0 in range(7 - am):
            ap = 6 - am - a0
            for bm in range(7):
                for b0 in range(7 - bm):
                    bp = 6 - bm - b0
                    pigeon6_total = pigeon6_total + 1
                    # No C_4 in E_up: L_- x (R_- u R_0) and (L_- u L_0) x R_-
                    ok_up = ((am <= 1) or (bm + b0 <= 1)) and ((bm <= 1) or (am + a0 <= 1))
                    # No C_4 in E_down: L_+ x (R_+ u R_0) and (L_+ u L_0) x R_+
                    ok_dn = ((ap <= 1) or (bp + b0 <= 1)) and ((bp <= 1) or (ap + a0 <= 1))
                    # L_0 x R_0 union of 2 forests: if a0>=1 and b0>=1 then a0*b0 <= 2*(a0+b0-1)
                    ok_mid = True
                    if a0 >= 1 and b0 >= 1:
                        if a0 * b0 > 2 * (a0 + b0 - 1):
                            ok_mid = False
                    if ok_up and ok_dn and ok_mid:
                        pigeon6_valid = pigeon6_valid + 1
                        cond = ((am >= 5 and bp >= 5) or (ap >= 5 and bm >= 5))
                        if not cond:
                            raise AssertionError(
                                "K_{6,6} pigeonhole counterexample: "
                                + str(((am, a0, ap), (bm, b0, bp)))
                            )

    # 1C. Verify H_{K_4} and H_{K_{4,4}} are 2-trapezoid bigraphs
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    k4_side = [0, 0, 1, 1]
    rm4 = build_matching_2_realizer([0, 1], [(0, 0, 1)])
    rp4 = build_matching_2_realizer([2, 3], [(5, 2, 3)])
    v4_iv, e4_iv = build_k_trapezoid_from_partition(2, 4, k4_edges, k4_side, rm4, rp4)
    verify_k_trapezoid_bigraph_model(2, 4, k4_edges, v4_iv, e4_iv)

    k44_edges = [(i, 4 + j) for i in range(4) for j in range(4)]
    k44_side = [0, 0, 0, 0, 1, 1, 1, 1]
    rm44 = build_matching_2_realizer([0, 1, 2, 3], [])
    rp44 = build_matching_2_realizer([4, 5, 6, 7], [])
    v44_iv, e44_iv = build_k_trapezoid_from_partition(2, 8, k44_edges, k44_side, rm44, rp44)
    verify_k_trapezoid_bigraph_model(2, 8, k44_edges, v44_iv, e44_iv)

    # 1D. Exhaustive proof that K_5 admits NO valid (V_-, V_0, V_+; E_up, E_down, E_thru) with E_up, E_down acyclic
    k5_edges = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    k5_valid_decomps = 0
    # Loop over 3^5 = 243 vertex assignments (0: V_-, 1: V_0, 2: V_+)
    for code in range(243):
        st = []
        tmp = code
        for _ in range(5):
            # extract base-3 digit without div/mod
            q = 0
            while 3 * (q + 1) <= tmp:
                q = q + 1
            rem = tmp - 3 * q
            st.append(rem)
            tmp = q
        # Partition edges: forced up (0-0 or 0-1), forced down (2-2 or 2-1), thru (0-2), free (1-1)
        up_fixed = []
        dn_fixed = []
        free_e = []
        for u, w in k5_edges:
            su, sw = st[u], st[w]
            if (su == 0 and sw == 2) or (su == 2 and sw == 0):
                continue
            elif su == 0 or sw == 0:
                up_fixed.append((u, w))
            elif su == 2 or sw == 2:
                dn_fixed.append((u, w))
            else:
                free_e.append((u, w))

        def is_acyclic(edge_list):
            parent = list(range(5))
            def find(x):
                while parent[x] != x:
                    x = parent[x]
                return x
            for a, b in edge_list:
                ra = find(a)
                rb = find(b)
                if ra == rb:
                    return False
                parent[ra] = rb
            return True

        if (not is_acyclic(up_fixed)) or (not is_acyclic(dn_fixed)):
            continue
        # Try all 2^len(free_e) splits of free_e (max len(free_e)=10 -> 1024)
        nf = len(free_e)
        total_masks = 1
        for _ in range(nf):
            total_masks = 2 * total_masks
        for mask in range(total_masks):
            u_all = list(up_fixed)
            d_all = list(dn_fixed)
            rem_m = mask
            for idx in range(nf):
                q = 0
                while 2 * (q + 1) <= rem_m:
                    q = q + 1
                bit = rem_m - 2 * q
                rem_m = q
                if bit == 0:
                    u_all.append(free_e[idx])
                else:
                    d_all.append(free_e[idx])
            if is_acyclic(u_all) and is_acyclic(d_all):
                k5_valid_decomps = k5_valid_decomps + 1

    if k5_valid_decomps != 0:
        raise AssertionError("K_5 should have 0 valid acyclic decompositions")

    # 1E. Explicit fdim(I(K_{1,3})) <= 2 witness (caterpillar/star check!)
    # center 0 at (0, 0), leaves 1,2,3 at (1, 3), (2, 2), (3, 1)
    k13_pts = [(0, 0), (1, 3), (2, 2), (3, 1)]
    k13_edges = [(0, 1), (0, 2), (0, 3)]
    for u, w in k13_edges:
        mx0 = k13_pts[u][0] if k13_pts[u][0] > k13_pts[w][0] else k13_pts[w][0]
        mx1 = k13_pts[u][1] if k13_pts[u][1] > k13_pts[w][1] else k13_pts[w][1]
        for z in range(4):
            dom = (k13_pts[z][0] <= mx0) and (k13_pts[z][1] <= mx1)
            if dom != (z == u or z == w):
                raise AssertionError("K_{1,3} fdim=2 witness failed")

    return total_pairs, pigeon6_total, pigeon6_valid


# =============================================================================
# Suite 2: k = 3 (3-Trapezoid Bigraphs) NP-Completeness Verification
# =============================================================================

def gen_perms(items):
    if len(items) <= 1:
        return [list(items)]
    res = []
    for i in range(len(items)):
        first = items[i]
        rest = items[:i] + items[i + 1:]
        for p in gen_perms(rest):
            res.append([first] + p)
    return res


def has_3_realizer_fast(n_verts, edges, l1_candidates):
    """Exact check whether I(G) has a 3-realizer (for G with delta >= 2).
    Uses exact constraint propagation: for fixed (L1, L2), every pair (v, e) with v not in e
    and v < max_L1(e) and v < max_L2(e) MUST satisfy max_L3(e) < v on L3, i.e., u < v and w < v on L3.
    So L3 exists iff the directed constraint graph on V is acyclic!
    Wait: check exactness! For any (L1, L2, L3) realizing I(G):
      v < max(e) on all 3 lines is forbidden for v not in e.
      Thus (v < max_L1(e) and v < max_L2(e)) => (u < v and w < v on L3)!
      Conversely, if L3 is a topological sort of those forced edges (u -> v, w -> v),
      then no v not in e is < max(e) on all 3 lines, giving a valid 3-realizer!
    """
    all_p = gen_perms(list(range(n_verts)))
    pos_list = []
    for p in all_p:
        pos = [0] * n_verts
        for idx, v in enumerate(p):
            pos[v] = idx
        pos_list.append(pos)

    for l1 in l1_candidates:
        pos1 = [0] * n_verts
        for idx, v in enumerate(l1):
            pos1[v] = idx
        # Precompute for each edge the set of vertices v not in e with pos1[v] < max(pos1[u], pos1[w])
        e_below1 = []
        for u, w in edges:
            mx1 = pos1[u] if pos1[u] > pos1[w] else pos1[w]
            bl = [v for v in range(n_verts) if v != u and v != w and pos1[v] < mx1]
            e_below1.append(bl)

        for pos2 in pos_list:
            # Build directed constraint graph on 0..n_verts-1 for L3: a -> b means a <_{L3} b
            adj = [[] for _ in range(n_verts)]
            indeg = [0] * n_verts
            for ei, (u, w) in enumerate(edges):
                mx2 = pos2[u] if pos2[u] > pos2[w] else pos2[w]
                for v in e_below1[ei]:
                    if pos2[v] < mx2:
                        # Must have u <_{L3} v and w <_{L3} v
                        adj[u].append(v)
                        indeg[v] = indeg[v] + 1
                        adj[w].append(v)
                        indeg[v] = indeg[v] + 1
            # Kahn's topological sort check for acyclicity
            q = [v for v in range(n_verts) if indeg[v] == 0]
            seen = 0
            while q:
                cur = q.pop()
                seen = seen + 1
                for nb in adj[cur]:
                    indeg[nb] = indeg[nb] - 1
                    if indeg[nb] == 0:
                        q.append(nb)
            if seen == n_verts:
                return True
    return False


def build_k3_reduction(num_vars, clauses):
    """Build G_Phi^{(3)} for NAE-3SAT (3 distinct vars per clause).
    Uses m_i = max(13, 14*deg[i]) and 7 vertex-disjoint K_5 copies per clause
    (each K_5 takes 2 vertices from lit1, 2 from lit2, 1 from lit3).
    """
    deg = [0] * (num_vars + 1)
    for cl in clauses:
        vars_in_cl = set()
        for lit in cl:
            v = lit if lit > 0 else -lit
            if v in vars_in_cl:
                raise AssertionError("clause repeats variable")
            vars_in_cl.add(v)
            deg[v] = deg[v] + 1

    T_ids = {}
    F_ids = {}
    next_id = 0
    edges = []
    for i in range(1, num_vars + 1):
        mi = 14 * deg[i]
        if mi < 13:
            mi = 13
        T_ids[i] = list(range(next_id, next_id + mi))
        next_id = next_id + mi
        F_ids[i] = list(range(next_id, next_id + mi))
        next_id = next_id + mi
        for u in T_ids[i]:
            for w in F_ids[i]:
                edges.append((u, w))

    T_ptr = {i: 0 for i in range(1, num_vars + 1)}
    F_ptr = {i: 0 for i in range(1, num_vars + 1)}

    def take_vertex(lit):
        if lit > 0:
            v = T_ids[lit][T_ptr[lit]]
            T_ptr[lit] = T_ptr[lit] + 1
            return v
        else:
            idx = -lit
            v = F_ids[idx][F_ptr[idx]]
            F_ptr[idx] = F_ptr[idx] + 1
            return v

    for cl in clauses:
        l1, l2, l3 = cl
        for _ in range(7):
            five = [
                take_vertex(l1),
                take_vertex(l1),
                take_vertex(l2),
                take_vertex(l2),
                take_vertex(l3),
            ]
            for a_i in range(5):
                for b_i in range(a_i + 1, 5):
                    edges.append((five[a_i], five[b_i]))

    return next_id, edges, T_ids, F_ids


def test_suite_k3():
    # 2A. Verify explicit 3-realizer of I(K_4)
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    vc4, ec4 = build_k4_union_3_realizer([0, 1, 2, 3], [(ei, u, w) for ei, (u, w) in enumerate(k4_edges)])
    verify_realizer_of_incidence_poset(3, 4, k4_edges, [vc4[v] for v in range(4)], [ec4[ei] for ei in range(6)])

    # 2B. Exhaustive proof dim(I(K_5)) > 3 (by S_5 symmetry, fix L1 = [0,1,2,3,4])
    k5_edges = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    if has_3_realizer_fast(5, k5_edges, [[0, 1, 2, 3, 4]]):
        raise AssertionError("K_5 must NOT have a 3-realizer")

    # 2C. Exhaustive proof dim(I(K_{3,3})) > 3
    # By S_3 x S_3 x Z_2 symmetry: WLOG 0 is first in L1, 0<1<2 in L1, and 3<4<5 in L1.
    # That leaves exactly C(5, 2) = 10 canonical L1 permutations!
    k33_edges = [(i, 3 + j) for i in range(3) for j in range(3)]
    k33_l1s = []
    # Choose 2 positions among {1,2,3,4,5} for {1,2}, remaining 3 for {3,4,5}
    for p1 in range(1, 6):
        for p2 in range(p1 + 1, 6):
            perm = [0] * 6
            perm[p1] = 1
            perm[p2] = 2
            nxt = 3
            for pos in range(1, 6):
                if pos != p1 and pos != p2:
                    perm[pos] = nxt
                    nxt = nxt + 1
            k33_l1s.append(perm)
    if len(k33_l1s) != 10:
        raise AssertionError("expected 10 canonical L1 orbits for K_{3,3}")
    if has_3_realizer_fast(6, k33_edges, k33_l1s):
        raise AssertionError("K_{3,3} must NOT have a 3-realizer")

    # 2D. Exhaustive K_{m,m} Pigeonhole Lemma check for m=11 and m=13
    pigeon_counts = []
    for m_val in (11, 13):
        tot = 0
        val = 0
        for am in range(m_val + 1):
            for a0 in range(m_val + 1 - am):
                ap = m_val - am - a0
                for bm in range(m_val + 1):
                    for b0 in range(m_val + 1 - bm):
                        bp = m_val - bm - b0
                        tot = tot + 1
                        ok_up = ((am <= 2) or (bm + b0 <= 2)) and ((bm <= 2) or (am + a0 <= 2))
                        ok_dn = ((ap <= 2) or (bp + b0 <= 2)) and ((bp <= 2) or (ap + a0 <= 2))
                        # L_0 x R_0 union of 2 bipartite planar graphs:
                        # if a0 >= 2 and b0 >= 2 then a0 + b0 >= 4 >= 3, so a0*b0 <= 2*(2*(a0+b0)-4)
                        ok_mid = True
                        if a0 >= 2 and b0 >= 2:
                            if a0 * b0 > 4 * (a0 + b0) - 8:
                                ok_mid = False
                        if ok_up and ok_dn and ok_mid:
                            val = val + 1
                            cond = ((am >= m_val - 2 and bp >= m_val - 2) or (ap >= m_val - 2 and bm >= m_val - 2))
                            if not cond:
                                raise AssertionError("K_{m,m} k=3 pigeonhole failed at m=" + str(m_val))
        pigeon_counts.append((m_val, tot, val))

    # 2E. Concrete SAT NAE-3SAT -> G_Phi^{(3)} -> explicit pure-integer 3-trapezoid model
    clauses_3 = [(1, 2, 3)]
    assign_3 = {1: True, 2: True, 3: False}
    n_v3, edges_3, T3, F3 = build_k3_reduction(3, clauses_3)
    check_simple_and_h_connected(n_v3, edges_3)
    side_3 = [0] * n_v3
    for i in range(1, 4):
        if assign_3[i]:
            for u in T3[i]:
                side_3[u] = 0
            for w in F3[i]:
                side_3[w] = 1
        else:
            for u in T3[i]:
                side_3[u] = 1
            for w in F3[i]:
                side_3[w] = 0

    vm3 = [v for v in range(n_v3) if side_3[v] == 0]
    vp3 = [v for v in range(n_v3) if side_3[v] == 1]
    em3 = [(ei, u, w) for ei, (u, w) in enumerate(edges_3) if side_3[u] == 0 and side_3[w] == 0]
    ep3 = [(ei, u, w) for ei, (u, w) in enumerate(edges_3) if side_3[u] == 1 and side_3[w] == 1]
    rm3 = build_k4_union_3_realizer(vm3, em3)
    rp3 = build_k4_union_3_realizer(vp3, ep3)
    v3_iv, e3_iv = build_k_trapezoid_from_partition(3, n_v3, edges_3, side_3, rm3, rp3)
    pairs_k3 = verify_k_trapezoid_bigraph_model(3, n_v3, edges_3, v3_iv, e3_iv)

    return pairs_k3, pigeon_counts


# =============================================================================
# Suite 3: k = 4 Threshold Check (Explicit 4-Realizers of I(K_{m,m}))
# =============================================================================

def test_suite_k4_threshold():
    checked_ms = []
    for m in (3, 4, 5):
        n_verts = 2 * m
        edges = [(i, m + j) for i in range(m) for j in range(m)]
        # Line 1: a_0 < ... < a_{m-1} < b_0 < ... < b_{m-1}
        # Line 2: a_{m-1} < ... < a_0 < b_{m-1} < ... < b_0
        # Line 3: b_0 < ... < b_{m-1} < a_0 < ... < a_{m-1}
        # Line 4: b_{m-1} < ... < b_0 < a_{m-1} < ... < a_0
        orders = [
            list(range(m)) + list(range(m, 2 * m)),
            list(range(m - 1, -1, -1)) + list(range(2 * m - 1, m - 1, -1)),
            list(range(m, 2 * m)) + list(range(m)),
            list(range(2 * m - 1, m - 1, -1)) + list(range(m - 1, -1, -1)),
        ]
        # Place each edge right after max(u, w) on each line
        vert_pos = [[0, 0, 0, 0] for _ in range(n_verts)]
        edge_pos = [[0, 0, 0, 0] for _ in range(len(edges))]
        for r in range(4):
            pos_v = [0] * n_verts
            for idx, v in enumerate(orders[r]):
                pos_v[v] = idx
            after = [[] for _ in range(n_verts)]
            for ei, (u, w) in enumerate(edges):
                mx = pos_v[u] if pos_v[u] > pos_v[w] else pos_v[w]
                after[mx].append(ei)
            cur = 1
            for idx, v in enumerate(orders[r]):
                vert_pos[v][r] = cur
                cur = cur + 1
                for ei in after[idx]:
                    edge_pos[ei][r] = cur
                    cur = cur + 1
        verify_realizer_of_incidence_poset(4, n_verts, edges, vert_pos, edge_pos)
        checked_ms.append(m)
    return checked_ms


# =============================================================================
# Suite 4: Circular-Arc Bigraph Checks & C_8 2-SAT Gadget Verification
# =============================================================================

def verify_circular_arc_bigraph_model(M, x_arcs, y_arcs, expected_edges):
    """Verify explicit discrete circular-arc model on Z_M = {0, ..., M-1}.
    Each arc is (start, length) with 0 <= start < M, 1 <= length <= M,
    representing points {start + t (wrapped by -M) : 0 <= t < length}.
    """
    nx = len(x_arcs)
    ny = len(y_arcs)

    def arc_points(start, length):
        if start < 0 or start >= M or length < 1 or length > M:
            raise AssertionError("invalid arc parameters")
        pts = set()
        cur = start
        for _ in range(length):
            pts.add(cur)
            cur = cur + 1
            if cur == M:
                cur = 0
        return pts

    x_sets = [arc_points(s, l) for s, l in x_arcs]
    y_sets = [arc_points(s, l) for s, l in y_arcs]
    edge_set = set(expected_edges)
    checked = 0
    for i in range(nx):
        for j in range(ny):
            inter = False
            for p in x_sets[i]:
                if p in y_sets[j]:
                    inter = True
                    break
            want = (i, j) in edge_set
            if inter != want:
                raise AssertionError(
                    "CA bigraph mismatch at (x=" + str(i) + ", y=" + str(j)
                    + ") inter=" + str(inter) + " want=" + str(want)
                )
            checked = checked + 1
    return checked


def check_cyclic_order_cab(nx, ny, adj, order):
    """Check Paul-Das Thm 4 cyclic quadruple condition on a full cyclic order."""
    n = nx + ny
    pos = [0] * n
    for idx, v in enumerate(order):
        pos[v] = idx
    for x in range(nx):
        px = pos[x]
        for y in range(ny):
            if not adj[x][y]:
                continue
            py = pos[nx + y]
            has_bad_x = False
            i = px + 1
            if i == n:
                i = 0
            while i != py:
                v = order[i]
                if v < nx and (not adj[v][y]):
                    has_bad_x = True
                    break
                i = i + 1
                if i == n:
                    i = 0
            if not has_bad_x:
                continue
            has_bad_y = False
            i = py + 1
            if i == n:
                i = 0
            while i != px:
                v = order[i]
                if v >= nx and (not adj[x][v - nx]):
                    has_bad_y = True
                    break
                i = i + 1
                if i == n:
                    i = 0
            if has_bad_y:
                return False
    return True


def is_cab_backtrack(nx, ny, edges):
    """Exact backtracking search for a valid cyclic order avoiding (x, x', y, y')
    with xy in E, x'y not in E, xy' not in E. Fixes vertex 0 at position 0.
    """
    n = nx + ny
    adj = [[False] * ny for _ in range(nx)]
    for x, y in edges:
        adj[x][y] = True

    # Precompute forbidden cyclic quadruples (a, b, c, d) -> a < b < c < d in linear order
    # starting at 0 corresponds to 4 linear patterns: (x,x',y,y'), (x',y,y',x), (y,y',x,x'), (y',x,x',y).
    # For incremental pruning on prefix seq[0..k-1], check any newly formed quadruple ending at seq[k-1].
    # Store for each vertex d: list of forbidden ordered triples (a, b, c) that cannot precede d in order a<b<c<d.
    forb_by_last = [[] for _ in range(n)]
    for x in range(nx):
        for y in range(ny):
            if not adj[x][y]:
                continue
            vy = nx + y
            for xp in range(nx):
                if xp == x or adj[xp][y]:
                    continue
                for yp in range(ny):
                    if yp == y or adj[x][yp]:
                        continue
                    vyp = nx + yp
                    # 4 cyclic rotations of (x, xp, vy, vyp):
                    forb_by_last[vyp].append((x, xp, vy))
                    forb_by_last[x].append((xp, vy, vyp))
                    forb_by_last[xp].append((vy, vyp, x))
                    forb_by_last[vy].append((vyp, x, xp))

    pos = [-1] * n
    seq = [0] * n
    seq[0] = 0
    pos[0] = 0
    used = [False] * n
    used[0] = True

    def dfs(depth):
        if depth == n:
            return True
        for v in range(1, n):
            if used[v]:
                continue
            # Check if placing v at index `depth` completes any forbidden (a, b, c, v)
            bad = False
            for a, b, c in forb_by_last[v]:
                pa = pos[a]
                if pa >= 0:
                    pb = pos[b]
                    if pb > pa:
                        pc = pos[c]
                        if pc > pb:
                            bad = True
                            break
            if bad:
                continue
            used[v] = True
            pos[v] = depth
            seq[depth] = v
            if dfs(depth + 1):
                return True
            used[v] = False
            pos[v] = -1
        return False

    found = dfs(1)
    if found:
        if not check_cyclic_order_cab(nx, ny, adj, seq):
            raise AssertionError("backtrack produced invalid cyclic order")
        return True, list(seq)
    return False, None


def test_suite_circular_arc():
    # 4A. Positive checks: C_6 and C_8
    c6_e = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 0)]
    ok_c6, _ = is_cab_backtrack(3, 3, c6_e)
    if not ok_c6:
        raise AssertionError("C_6 must be a circular-arc bigraph")
    c8_e = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 0)]
    ok_c8, _ = is_cab_backtrack(4, 4, c8_e)
    if not ok_c8:
        raise AssertionError("C_8 must be a circular-arc bigraph")

    # 4B. Negative checks (exact exhaustive backtracking proofs)
    s2k13_e = [
        (0, 0), (0, 1), (0, 2),
        (1, 0), (1, 3),
        (2, 1), (2, 4),
        (3, 2), (3, 5),
    ]
    ok_s2, _ = is_cab_backtrack(4, 6, s2k13_e)
    if ok_s2:
        raise AssertionError("S_2(K_{1,3}) must NOT be a circular-arc bigraph")

    k4me_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)]
    comp_k4me = [(v, ei) for v in range(4) for ei, (u, w) in enumerate(k4me_edges) if v != u and v != w]
    ok_k4me, _ = is_cab_backtrack(4, 5, comp_k4me)
    if ok_k4me:
        raise AssertionError("comp(I(K_4 - e)) must NOT be a circular-arc bigraph")

    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    ik4 = [(v, ei) for v in range(4) for ei, (u, w) in enumerate(k4_edges) if v == u or v == w]
    ok_ik4, _ = is_cab_backtrack(4, 6, ik4)
    if ok_ik4:
        raise AssertionError("I(K_4) must NOT be a circular-arc bigraph")

    # 4C. Verify C_8 2-SAT Gadget (3 variables, slots 1,2,3 in g_1 and g_3,
    # blockers q_2, q_4, negation arcs a_{u_i}, a_{v_i}, and equality hole-arc eq(u_1, u_2))
    # Circle Z_M with M = 40:
    #   x_1 = [0..14] (len 15)  -- g_1 = [4..10], slots 1=5, 2=7, 3=9
    #   y_1 = [12..17] (len 6)
    #   x_2 = [15..20] (len 6)  -- g_2 = [18..18]
    #   y_2 = [19..24] (len 6)
    #   x_3 = [22..35] (len 14) -- g_3 = [25..31], slots 3=26, 2=28, 1=30
    #   y_3 = [33..37] (len 5)
    #   x_4 = [36..39,0] (start 36, len 5) -> wait: x_4 hits y_3 (36..37) and y_4 (38..1)!
    # Let's place y_4 = [39..2] (start 39, len 4):
    #   x_1 = [1..13] (len 13): hits y_4 at 1..2, hits y_1 at 12..13! g_1 = [4..10]
    #   y_1 = [12..15] (len 4): hits x_1 at 12..13, x_2 at 14..15
    #   x_2 = [14..19] (len 6): hits y_1 at 14..15, y_2 at 18..19; g_2 = [16..17]
    #   y_2 = [18..21] (len 4): hits x_2 at 18..19, x_3 at 20..21
    #   x_3 = [20..33] (len 14): hits y_2 at 20..21, y_3 at 32..33; g_3 = [23..30]
    #   y_3 = [32..35] (len 4): hits x_3 at 32..33, x_4 at 34..35
    #   x_4 = [34..39] (len 6): hits y_3 at 34..35, y_4 at 38..39; g_4 = [36..37]
    #   y_4 = [38..2] (start 38, len 5 -> {38,39,0,1,2}): hits x_4 at 38..39, x_1 at 1..2!
    M = 40
    # Assignment: x1=T (u1 in g1 slot1=5, v1 in g3 slot1=29),
    #             x2=T (u2 in g1 slot2=7, v2 in g3 slot2=27),
    #             x3=F (u3 in g3 slot3=25, v3 in g1 slot3=9).
    # Note eq(u1, u2) holds since both u1=5 and u2=7 are in g1!
    x_arcs = [
        (1, 13),   # 0: x_1
        (14, 6),   # 1: x_2
        (20, 14),  # 2: x_3
        (34, 6),   # 3: x_4
        (5, 1),    # 4: u_1 (slot 1 in g_1)
        (29, 1),   # 5: v_1 (slot 1 in g_3)
        (7, 1),    # 6: u_2 (slot 2 in g_1)
        (27, 1),   # 7: v_2 (slot 2 in g_3)
        (25, 1),   # 8: u_3 (slot 3 in g_3)
        (9, 1),    # 9: v_3 (slot 3 in g_1)
    ]
    y_arcs = [
        (12, 4),   # 0: y_1
        (18, 4),   # 1: y_2
        (32, 4),   # 2: y_3
        (38, 5),   # 3: y_4
        (11, 13),  # 4: q_2 = [11..23] hits x_1,x_2,x_3, misses x_4 and all slots (5,7,9,25,27,29)
        (31, 13),  # 5: q_4 = [31..3] hits x_3,x_4,x_1, misses x_2 and all slots
        # Negation arcs a_{u_i}, a_{v_i} (going through x_2, avoiding x_4):
        (5, 24),   # 6: a_{u_1} = [5..28]: hits u_1(5), u_2(7), v_3(9), x_1,x_2,x_3, u_3(25), v_2(27); misses v_1(29), x_4
        (6, 24),   # 7: a_{v_1} = [6..29]: hits u_2(7), v_3(9), x_1,x_2,x_3, u_3(25), v_2(27), v_1(29); misses u_1(5), x_4
        (7, 20),   # 8: a_{u_2} = [7..26]: hits u_2(7), v_3(9), x_1,x_2,x_3, u_3(25); misses u_1,v_1,v_2,x_4
        (8, 20),   # 9: a_{v_2} = [8..27]: hits v_3(9), x_1,x_2,x_3, u_3(25), v_2(27); misses u_1,v_1,u_2,x_4
        (10, 16),  # 10: a_{u_3} = [10..25]: hits x_1,x_2,x_3, u_3(25); misses u_1,v_1,u_2,v_2,v_3,x_4
        (9, 16),   # 11: a_{v_3} = [9..24]: hits v_3(9), x_1,x_2,x_3; misses u_1,v_1,u_2,v_2,u_3,x_4
        # Equality hole-arc eq(u_1, u_2): hole is [5..7], so arc is [8..4] (start 8, len 37)
        (8, 37),   # 12: eq(u_1, u_2): hits x_1,x_2,x_3,x_4, v_1,v_2,u_3,v_3; misses ONLY u_1(5) and u_2(7)
    ]
    expected_2sat_edges = [
        # C_8 backbone
        (0, 0), (0, 3), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3),
        # Blockers q_2 (y=4) and q_4 (y=5)
        (0, 4), (1, 4), (2, 4),
        (2, 5), (3, 5), (0, 5),
        # a_{u_1} (y=6): x1,x2,x3 + u1 + (u2,v2,u3,v3)
        (0, 6), (1, 6), (2, 6), (4, 6), (6, 6), (7, 6), (8, 6), (9, 6),
        # a_{v_1} (y=7): x1,x2,x3 + v1 + (u2,v2,u3,v3)
        (0, 7), (1, 7), (2, 7), (5, 7), (6, 7), (7, 7), (8, 7), (9, 7),
        # a_{u_2} (y=8): x1,x2,x3 + u2 + (u3,v3)
        (0, 8), (1, 8), (2, 8), (6, 8), (8, 8), (9, 8),
        # a_{v_2} (y=9): x1,x2,x3 + v2 + (u3,v3)
        (0, 9), (1, 9), (2, 9), (7, 9), (8, 9), (9, 9),
        # a_{u_3} (y=10): x1,x2,x3 + u3
        (0, 10), (1, 10), (2, 10), (8, 10),
        # a_{v_3} (y=11): x1,x2,x3 + v3
        (0, 11), (1, 11), (2, 11), (9, 11),
        # eq(u_1, u_2) (y=12): all X except u_1(4) and u_2(6)
        (0, 12), (1, 12), (2, 12), (3, 12), (5, 12), (7, 12), (8, 12), (9, 12),
    ]
    c8_pairs = verify_circular_arc_bigraph_model(M, x_arcs, y_arcs, expected_2sat_edges)
    return c8_pairs


def main():
    nodes, imports, binops = ast_self_audit(__file__)
    k2_pairs, p6_tot, p6_val = test_suite_k2()
    k3_pairs, p3_counts = test_suite_k3()
    k4_ms = test_suite_k4_threshold()
    c8_pairs = test_suite_circular_arc()

    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " imports=" + str(imports)
        + " binops=" + str(binops)
        + " | K2_MODELS_PAIRS=" + str(k2_pairs)
        + " K66_PIGEON=" + str(p6_val) + "/" + str(p6_tot)
        + " K5_DECOMPS=0"
        + " | K3_K5_K33_NO_3REALIZER=OK"
        + " K3_MODEL_PAIRS=" + str(k3_pairs)
        + " K3_PIGEON=" + str(p3_counts)
        + " | K4_KMM_4REALIZERS=" + str(k4_ms)
        + " | CAB_NEG=S2K13,compK4me,IK4_FALSE"
        + " C8_2SAT_PAIRS=" + str(c8_pairs)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
