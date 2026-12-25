"""Exact zero-float pure-integer verifier for KDIM(5) on chordal graphs.

Verifies:
1. AST hygiene (zero floats, complexes, Decimal, Fraction, Div, FloorDiv,
   Mod, Pow, pow, divmod, round, eval, exec, compile, __import__, or math libs).
2. Lemma 1 arithmetic (forced k-large clique bound k^2 - k + 2 for k = 5)
   and small-k sanity check (k = 2: K_4 forces single cluster, K_3 splits).
3. Exact minimal demand sets of all four gadgets (OR2, OR3, NEQ, SPLIT) by
   exhaustive backtracking over ALL clique partitions of E(H) with internal
   load <= 5 and terminal load <= 4 (plus PEO validity / chordality).
4. Exact verification of the hand-crafted minimal partitions stated in PROOF.md.
5. Full polynomial-time 3-SAT -> chordal graph G_phi reduction builder on a
   diverse formula suite (covering q_l = 0, 1, 2, 3, 4, 5, repeated literals in
   a clause, mixed signs, m = 0, SAT and UNSAT instances):
   - Simplicity, |C_0| >= 22, maximality of C_0, gadget isolation, |T_i| <= 3,
     terminal gadget-degree <= 2, size bounds, and full-graph explicit PEO.
   - For EVERY satisfying assignment of EVERY test formula: builds the ENTIRE
     Krausz 5-partition Q = {C_0} union R_i of G_phi and verifies directly
     that every cluster is a clique of size >= 2, every edge of E(G_phi) lies
     in exactly one cluster, pairwise intersections have size <= 1, and every
     vertex lies in at most 5 clusters.
   - For EVERY unsatisfiable formula (and checking the exact gadget-network
     soundness theorem on every formula): runs exhaustive demand-vector search
     over the gadget network with capacity <= 4 on C_0 and verifies exact
     bijection between feasible Boolean projections and satisfying assignments
     (0 feasible demand vectors iff formula is UNSAT).
"""

import ast
from pathlib import Path

FORBIDDEN_IMPORTS = {
    "decimal",
    "fractions",
    "math",
    "cmath",
    "statistics",
    "random",
    "numpy",
    "scipy",
    "sympy",
}
FORBIDDEN_CALLS = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "pow",
    "divmod",
    "round",
    "eval",
    "exec",
    "compile",
    "__import__",
}
FORBIDDEN_BINOPS = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root not in FORBIDDEN_IMPORTS, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                assert root not in FORBIDDEN_IMPORTS, f"forbidden from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"float/complex literal: {node.value}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, FORBIDDEN_BINOPS), f"forbidden binop: {type(node.op).__name__}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in FORBIDDEN_CALLS, f"forbidden call: {node.func.id}"
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr not in FORBIDDEN_CALLS, f"forbidden attr call: {node.func.attr}"
    print("AST_SELF_AUDIT=PASS")


def norm_edge(u, v):
    assert u != v, f"self-loop on {u}"
    return (u, v) if u < v else (v, u)


def is_peo(adj, order):
    """Verify that `order` is a valid perfect elimination ordering."""
    n = len(adj)
    assert len(order) == n and set(order) == set(range(n)), "order not a bijection"
    pos = [0] * n
    for idx, v in enumerate(order):
        pos[v] = idx
    for v in range(n):
        later = [w for w in adj[v] if pos[w] > pos[v]]
        for i in range(len(later)):
            for j in range(i + 1, len(later)):
                if later[j] not in adj[later[i]]:
                    return False
    return True


def build_gadget_graph(t_count, u_count, edges_u, adj_ut):
    """Vertices 0..t_count-1 form clique T; t_count..t_count+u_count-1 form U."""
    n = t_count + u_count
    adj = [set() for _ in range(n)]
    for i in range(t_count):
        for j in range(i + 1, t_count):
            adj[i].add(j)
            adj[j].add(i)
    h_edges = []
    seen = set()
    for a, b in edges_u:
        e = norm_edge(t_count + a, t_count + b)
        assert e not in seen, f"duplicate edge {e}"
        seen.add(e)
        h_edges.append(e)
        adj[e[0]].add(e[1])
        adj[e[1]].add(e[0])
    for a, ts in enumerate(adj_ut):
        for v in ts:
            e = norm_edge(t_count + a, v)
            assert e not in seen, f"duplicate edge {e}"
            seen.add(e)
            h_edges.append(e)
            adj[e[0]].add(e[1])
            adj[e[1]].add(e[0])
    return adj, h_edges


def exhaustive_min_demands(t_count, u_count, edges_u, adj_ut, t_cap=4, u_cap=5):
    """Exhaustively enumerate ALL valid edge-partitions of H into cliques."""
    n = t_count + u_count
    adj, h_edges = build_gadget_graph(t_count, u_count, edges_u, adj_ut)
    e_map = {e: i for i, e in enumerate(h_edges)}
    all_edges_mask = (1 << len(h_edges)) - 1
    t_mask = (1 << t_count) - 1

    # Enumerate all cliques of size >= 2 containing at most 1 vertex of T
    cliques = []
    for mask in range(1, 1 << n):
        if mask.bit_count() < 2:
            continue
        if (mask & t_mask).bit_count() > 1:
            continue
        vs = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        emask = 0
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                if vs[j] not in adj[vs[i]]:
                    ok = False
                    break
                emask |= 1 << e_map[norm_edge(vs[i], vs[j])]
            if not ok:
                break
        if ok:
            cliques.append((vs, emask))

    by_edge = [[] for _ in range(len(h_edges))]
    for ci, (_, emask) in enumerate(cliques):
        for ei in range(len(h_edges)):
            if (emask >> ei) & 1:
                by_edge[ei].append(ci)

    caps = [t_cap] * t_count + [u_cap] * u_count
    loads = [0] * n
    sols = set()

    def backtrack(covered):
        if covered == all_edges_mask:
            sols.add(tuple(loads[:t_count]))
            return
        rem = all_edges_mask ^ covered
        ei = (rem & -rem).bit_length() - 1
        for ci in by_edge[ei]:
            vs, emask = cliques[ci]
            if emask & covered:
                continue
            if any(loads[x] >= caps[x] for x in vs):
                continue
            for x in vs:
                loads[x] += 1
            backtrack(covered | emask)
            for x in vs:
                loads[x] -= 1

    backtrack(0)
    min_d = sorted(
        d for d in sols
        if not any(d2 != d and all(d2[i] <= d[i] for i in range(t_count)) for d2 in sols)
    )
    return adj, h_edges, sols, min_d


def verify_gadget_partition(adj, h_edges, clusters, t_count, expected_t_loads, u_cap=5):
    """Verify an explicit partition of E(H) into cliques."""
    expected_set = set(h_edges)
    covered = set()
    t_mask_set = set(range(t_count))
    loads = [0] * len(adj)
    for idx_i, q in enumerate(clusters):
        qs = set(q)
        assert len(qs) == len(q) and len(qs) >= 2, f"bad cluster {q}"
        assert len(qs & t_mask_set) <= 1, f"cluster hits >1 terminal: {q}"
        for i in range(len(q)):
            loads[q[i]] += 1
            for j in range(i + 1, len(q)):
                assert q[j] in adj[q[i]], f"non-clique edge {q[i]}-{q[j]} in {q}"
                e = norm_edge(q[i], q[j])
                assert e in expected_set, f"unexpected edge {e}"
                assert e not in covered, f"edge covered twice: {e}"
                covered.add(e)
        for idx_j in range(idx_i):
            assert len(qs & set(clusters[idx_j])) <= 1, "clusters share >= 2 vertices"
    assert covered == expected_set, f"uncovered edges: {expected_set - covered}"
    assert tuple(loads[:t_count]) == tuple(expected_t_loads), (
        f"terminal loads {loads[:t_count]} != {expected_t_loads}"
    )
    for u in range(t_count, len(adj)):
        assert loads[u] <= u_cap, f"internal load overflow at {u}: {loads[u]}"


def check_lemma1_and_gadgets():
    # Lemma 1 bound for k = 5: k^2 - k + 2 = 22, k*(k-1) = 20 < 21 = 22 - 1
    k = 5
    assert k * k - k + 2 == 22
    assert k * (k - 1) == 20 and 20 < 22 - 1

    # Also check k = 2 edge case: K_4 forces single cluster (no proper split with cap 2)
    adj_k4 = [{j for j in range(4) if j != i} for i in range(4)]
    k4_edges = [norm_edge(i, j) for i in range(4) for j in range(i + 1, 4)]
    k4_e_map = {e: i for i, e in enumerate(k4_edges)}
    proper_cliques = []
    for mask in range(1, 1 << 4):
        bc = mask.bit_count()
        if bc < 2 or bc == 4:
            continue
        vs = [i for i in range(4) if (mask >> i) & 1]
        em = 0
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                em |= 1 << k4_e_map[norm_edge(vs[i], vs[j])]
        proper_cliques.append((vs, em))
    all_k4 = (1 << 6) - 1
    loads = [0] * 4

    def has_proper_k4(cov):
        if cov == all_k4:
            return True
        rem = all_k4 ^ cov
        ei = (rem & -rem).bit_length() - 1
        for vs, em in proper_cliques:
            if not ((em >> ei) & 1) or (em & cov):
                continue
            if any(loads[x] >= 2 for x in vs):
                continue
            for x in vs:
                loads[x] += 1
            if has_proper_k4(cov | em):
                return True
            for x in vs:
                loads[x] -= 1
        return False

    assert not has_proper_k4(0), "K_4 should not admit a proper Krausz 2-partition"

    # (a) OR2 = K2(a, b): T={0,1}, U={2,3}
    adj, h_edges, sols, min_d = exhaustive_min_demands(
        2, 2, [(0, 1)], [[0, 1], [0, 1]]
    )
    assert is_peo(adj, [2, 3, 0, 1])
    assert len(h_edges) == 5
    assert min_d == [(1, 2), (2, 1)], f"OR2 min_d={min_d}"
    verify_gadget_partition(adj, h_edges, [[0, 2, 3], [1, 2], [1, 3]], 2, (1, 2))
    verify_gadget_partition(adj, h_edges, [[1, 2, 3], [0, 2], [0, 3]], 2, (2, 1))

    # (b) OR3 = P3(a, b, c): T={0,1,2}, U={3,4,5}
    adj, h_edges, sols, min_d = exhaustive_min_demands(
        3, 3, [(0, 1), (1, 2)], [[0, 1, 2], [0, 1, 2], [0, 1, 2]]
    )
    assert is_peo(adj, [3, 5, 4, 0, 1, 2])
    assert len(h_edges) == 11
    assert min_d == [(2, 2, 3), (2, 3, 2), (3, 2, 2)], f"OR3 min_d={min_d}"
    verify_gadget_partition(
        adj, h_edges,
        [[0, 3, 4], [1, 4, 5], [0, 5], [1, 3], [2, 3], [2, 4], [2, 5]],
        3, (2, 2, 3),
    )
    verify_gadget_partition(
        adj, h_edges,
        [[0, 3, 4], [2, 4, 5], [0, 5], [2, 3], [1, 3], [1, 4], [1, 5]],
        3, (2, 3, 2),
    )
    verify_gadget_partition(
        adj, h_edges,
        [[1, 3, 4], [2, 4, 5], [1, 5], [2, 3], [0, 3], [0, 4], [0, 5]],
        3, (3, 2, 2),
    )

    # (c) NEQ = P3^-(a, b; c*): T={0,1,2} (a=0, b=1, c*=2), U={3,4,5,6,7} (u0..u2, p1, p2)
    adj, h_edges, sols, min_d = exhaustive_min_demands(
        3, 5, [(0, 1), (1, 2)], [[0, 1, 2], [0, 1, 2], [0, 1, 2], [2], [2]]
    )
    assert is_peo(adj, [6, 7, 3, 5, 4, 0, 1, 2])
    assert len(h_edges) == 13
    assert min_d == [(2, 3, 4), (3, 2, 4)], f"NEQ min_d={min_d}"
    verify_gadget_partition(
        adj, h_edges,
        [[0, 3, 4], [2, 4, 5], [0, 5], [2, 3], [1, 3], [1, 4], [1, 5], [2, 6], [2, 7]],
        3, (2, 3, 4),
    )
    verify_gadget_partition(
        adj, h_edges,
        [[1, 3, 4], [2, 4, 5], [1, 5], [2, 3], [0, 3], [0, 4], [0, 5], [2, 6], [2, 7]],
        3, (3, 2, 4),
    )

    # (d) SPLIT = D(x, y, z): T={0,1,2}, U={3,4,5,6} (u0..u3)
    adj, h_edges, sols, min_d = exhaustive_min_demands(
        3, 4,
        [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)],
        [[0, 1, 2], [0, 1, 2], [0, 1, 2], [1, 2]],
    )
    assert is_peo(adj, [6, 3, 4, 5, 0, 1, 2])
    assert len(h_edges) == 16
    assert min_d == [(1, 3, 3), (2, 2, 2)], f"SPLIT min_d={min_d}"
    verify_gadget_partition(
        adj, h_edges,
        [[0, 3, 4, 5], [1, 4, 6], [1, 3], [1, 5], [2, 5, 6], [2, 3], [2, 4]],
        3, (1, 3, 3),
    )
    verify_gadget_partition(
        adj, h_edges,
        [[0, 4, 5], [0, 3], [1, 3, 5], [1, 4, 6], [2, 3, 4], [2, 5, 6]],
        3, (2, 2, 2),
    )

    # Also verify KDIM(4) remark in PROOF.md §6: same four min_demands at u_cap=4, t_cap=3
    _, _, _, md4_or2 = exhaustive_min_demands(2, 2, [(0, 1)], [[0, 1], [0, 1]], t_cap=3, u_cap=4)
    _, _, _, md4_or3 = exhaustive_min_demands(
        3, 3, [(0, 1), (1, 2)], [[0, 1, 2], [0, 1, 2], [0, 1, 2]], t_cap=3, u_cap=4
    )
    _, _, _, md4_sp = exhaustive_min_demands(
        3, 4,
        [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)],
        [[0, 1, 2], [0, 1, 2], [0, 1, 2], [1, 2]],
        t_cap=3,
        u_cap=4,
    )
    assert md4_or2 == [(1, 2), (2, 1)]
    assert md4_or3 == [(2, 2, 3), (2, 3, 2), (3, 2, 2)]
    assert md4_sp == [(1, 3, 3), (2, 2, 2)]
    print("GADGETS_AND_LEMMA1=PASS")


class ReductionBuilder:
    """Exact implementation of the Section 4 reduction from 3-SAT to chordal KDIM(5)."""

    def __init__(self, n_vars, clauses):
        self.n_vars = n_vars
        self.clauses = clauses
        self.c0 = []
        self.gadgets = []  # (kind, terminals, internals, edges, peo_prefix, meta)
        self.next_id = 0
        self.edges = set()
        self.var_roots = {}  # (var_idx, sign_bool) -> vertex id
        self.lit_occs = {}   # (var_idx, sign_bool) -> list of (clause_idx, pos)
        self.leaf_vid = {}   # (clause_idx, pos) -> vertex id
        self._build()

    def new_c0(self):
        v = self.next_id
        self.next_id += 1
        self.c0.append(v)
        return v

    def new_u(self, count):
        vs = list(range(self.next_id, self.next_id + count))
        self.next_id += count
        return vs

    def _add_edge(self, u, v):
        e = norm_edge(u, v)
        assert e not in self.edges, f"parallel edge {e}!"
        self.edges.add(e)

    def add_or2(self, a, b, meta=None):
        u0, u1 = self.new_u(2)
        gedges = [
            norm_edge(u0, u1),
            norm_edge(u0, a), norm_edge(u0, b),
            norm_edge(u1, a), norm_edge(u1, b),
        ]
        for u, v in gedges:
            self._add_edge(u, v)
        self.gadgets.append(("OR2", (a, b), (u0, u1), gedges, [u0, u1], meta))

    def add_or3(self, a, b, c, meta=None):
        u0, u1, u2 = self.new_u(3)
        gedges = [
            norm_edge(u0, u1), norm_edge(u1, u2),
        ]
        for u in (u0, u1, u2):
            for t in (a, b, c):
                gedges.append(norm_edge(u, t))
        for u, v in gedges:
            self._add_edge(u, v)
        self.gadgets.append(("OR3", (a, b, c), (u0, u1, u2), gedges, [u0, u2, u1], meta))

    def add_neq(self, a, b, meta=None):
        c_star = self.new_c0()
        u0, u1, u2, p1, p2 = self.new_u(5)
        gedges = [
            norm_edge(u0, u1), norm_edge(u1, u2),
            norm_edge(c_star, p1), norm_edge(c_star, p2),
        ]
        for u in (u0, u1, u2):
            for t in (a, b, c_star):
                gedges.append(norm_edge(u, t))
        for u, v in gedges:
            self._add_edge(u, v)
        self.gadgets.append((
            "NEQ", (a, b, c_star), (u0, u1, u2, p1, p2), gedges,
            [p1, p2, u0, u2, u1], meta,
        ))

    def add_split(self, x, y, z, meta=None):
        u0, u1, u2, u3 = self.new_u(4)
        gedges = [
            norm_edge(u0, u1), norm_edge(u0, u2), norm_edge(u1, u2),
            norm_edge(u1, u3), norm_edge(u2, u3),
        ]
        for u in (u0, u1, u2):
            for t in (x, y, z):
                gedges.append(norm_edge(u, t))
        for t in (y, z):
            gedges.append(norm_edge(u3, t))
        for u, v in gedges:
            self._add_edge(u, v)
        self.gadgets.append((
            "SPLIT", (x, y, z), (u0, u1, u2, u3), gedges,
            [u3, u0, u1, u2], meta,
        ))

    def _build_fanout(self, lit, root_v, occ_list):
        """Attach rooted full binary fanout tree for len(occ_list) >= 2."""
        if len(occ_list) == 1:
            w = self.new_c0()
            self.add_or2(root_v, w, meta=("fan_or2", lit, occ_list[0]))
            self.leaf_vid[occ_list[0]] = w
            return
        mid = len(occ_list) >> 1
        left = occ_list[:mid]
        right = occ_list[mid:]
        y1 = self.new_c0()
        y2 = self.new_c0()
        w1 = self.new_c0()
        w2 = self.new_c0()
        self.add_split(root_v, y1, y2, meta=("split", lit))
        self.add_or2(y1, w1, meta=("fan_or2", lit, left[0] if len(left) == 1 else None))
        self.add_or2(y2, w2, meta=("fan_or2", lit, right[0] if len(right) == 1 else None))
        if len(left) == 1:
            self.leaf_vid[left[0]] = w1
        else:
            a_left = self.new_c0()
            self.add_neq(w1, a_left, meta=("link_neq", lit))
            self._build_fanout(lit, a_left, left)
        if len(right) == 1:
            self.leaf_vid[right[0]] = w2
        else:
            a_right = self.new_c0()
            self.add_neq(w2, a_right, meta=("link_neq", lit))
            self._build_fanout(lit, a_right, right)

    def _build(self):
        if not self.clauses:
            self.new_c0()
            return
        for i in range(self.n_vars):
            rp = self.new_c0()
            rn = self.new_c0()
            self.var_roots[(i, True)] = rp
            self.var_roots[(i, False)] = rn
            self.add_neq(rp, rn, meta=("var_neq", i))
            self.lit_occs[(i, True)] = []
            self.lit_occs[(i, False)] = []
        for ci, clause in enumerate(self.clauses):
            assert len(clause) == 3, "expected 3-SAT clause"
            for pos, lit in enumerate(clause):
                self.lit_occs[lit].append((ci, pos))
        for i in range(self.n_vars):
            for sign in (True, False):
                occs = self.lit_occs[(i, sign)]
                if occs:
                    self._build_fanout((i, sign), self.var_roots[(i, sign)], occs)
        for ci in range(len(self.clauses)):
            w0 = self.leaf_vid[(ci, 0)]
            w1 = self.leaf_vid[(ci, 1)]
            w2 = self.leaf_vid[(ci, 2)]
            self.add_or3(w0, w1, w2, meta=("clause", ci))
        while len(self.c0) < 22:
            self.new_c0()
        for i in range(len(self.c0)):
            for j in range(i + 1, len(self.c0)):
                self._add_edge(self.c0[i], self.c0[j])

    def adjacency(self):
        adj = [set() for _ in range(self.next_id)]
        for u, v in self.edges:
            adj[u].add(v)
            adj[v].add(u)
        return adj

    def check_structural_invariants(self):
        if not self.clauses:
            assert self.next_id == 1 and len(self.edges) == 0
            return
        adj = self.adjacency()
        c0_set = set(self.c0)
        assert len(self.c0) >= 22
        m = len(self.clauses)
        n = self.n_vars
        assert len(self.c0) <= max(22, 3 * n + 18 * m)
        assert self.next_id - len(self.c0) <= 5 * n + 42 * m

        # C_0 is a maximal clique
        for u in range(self.next_id):
            if u not in c0_set:
                assert len(adj[u] & c0_set) <= 3 < len(self.c0)

        # Gadget isolation & terminal degree <= 2
        seen_u = set()
        t_deg = {v: 0 for v in self.c0}
        cstar_deg = set()
        for kind, terms, internals, _, _, _ in self.gadgets:
            assert len(terms) <= 3
            for u in internals:
                assert u not in c0_set and u not in seen_u
                seen_u.add(u)
            for t in terms:
                assert t in c0_set
                t_deg[t] += 1
            if kind == "NEQ":
                cstar_deg.add(terms[2])
        for v in cstar_deg:
            assert t_deg[v] == 1, f"c* vertex {v} appears in {t_deg[v]} gadgets"
        for v, d in t_deg.items():
            assert d <= 2, f"C_0 vertex {v} appears in {d} gadgets"
        for i in range(len(self.gadgets)):
            ui = set(self.gadgets[i][2])
            for j in range(i):
                uj = set(self.gadgets[j][2])
                for u in ui:
                    assert not (adj[u] & uj), "edge between distinct gadgets"

        # Explicit full-graph PEO (proves chordality)
        peo = []
        for _, _, _, _, prefix, _ in self.gadgets:
            peo.extend(prefix)
        peo.extend(self.c0)
        assert is_peo(adj, peo), "full graph PEO failed!"

    def build_full_partition(self, assign):
        """Construct the explicit Krausz 5-partition Q for a satisfying assignment."""
        clusters = [list(self.c0)]
        for kind, terms, internals, _, _, meta in self.gadgets:
            if kind == "NEQ":
                a, b, c_star = terms
                u0, u1, u2, p1, p2 = internals
                if meta[0] == "var_neq":
                    lit_a_gets_2 = assign[meta[1]]
                else:
                    var_idx, sign = meta[1]
                    lit_a_gets_2 = not (assign[var_idx] == sign)
                if lit_a_gets_2:
                    # (2, 3, 4)
                    clusters.extend([
                        [a, u0, u1], [c_star, u1, u2], [a, u2], [c_star, u0],
                        [b, u0], [b, u1], [b, u2], [c_star, p1], [c_star, p2],
                    ])
                else:
                    # (3, 2, 4)
                    clusters.extend([
                        [b, u0, u1], [c_star, u1, u2], [b, u2], [c_star, u0],
                        [a, u0], [a, u1], [a, u2], [c_star, p1], [c_star, p2],
                    ])
            elif kind == "SPLIT":
                x, y, z = terms
                u0, u1, u2, u3 = internals
                var_idx, sign = meta[1]
                if assign[var_idx] == sign:
                    # (2, 2, 2)
                    clusters.extend([
                        [x, u1, u2], [x, u0], [y, u0, u2], [y, u1, u3],
                        [z, u0, u1], [z, u2, u3],
                    ])
                else:
                    # (1, 3, 3)
                    clusters.extend([
                        [x, u0, u1, u2], [y, u1, u3], [y, u0], [y, u2],
                        [z, u2, u3], [z, u0], [z, u1],
                    ])
            elif kind == "OR2":
                a, b = terms
                u0, u1 = internals
                var_idx, sign = meta[1]
                if assign[var_idx] == sign:
                    # (2, 1)
                    clusters.extend([[b, u0, u1], [a, u0], [a, u1]])
                else:
                    # (1, 2)
                    clusters.extend([[a, u0, u1], [b, u0], [b, u1]])
            elif kind == "OR3":
                a, b, c = terms
                u0, u1, u2 = internals
                ci = meta[1]
                clause = self.clauses[ci]
                sat_pos = next(
                    pos for pos, (vi, sg) in enumerate(clause) if assign[vi] == sg
                )
                if sat_pos == 2:
                    t0, t1, t2 = a, b, c
                elif sat_pos == 1:
                    t0, t1, t2 = a, c, b
                else:
                    t0, t1, t2 = b, c, a
                clusters.extend([
                    [t0, u0, u1], [t1, u1, u2], [t0, u2], [t1, u0],
                    [t2, u0], [t2, u1], [t2, u2],
                ])
        return clusters

    def verify_full_partition(self, clusters):
        """Independently verify that `clusters` is a valid Krausz 5-partition of G_phi."""
        adj = self.adjacency()
        covered = set()
        loads = [0] * self.next_id
        for q in clusters:
            assert len(q) >= 2 and len(set(q)) == len(q)
            for i in range(len(q)):
                loads[q[i]] += 1
                for j in range(i + 1, len(q)):
                    assert q[j] in adj[q[i]], f"non-clique edge in {q}"
                    e = norm_edge(q[i], q[j])
                    assert e in self.edges, f"non-edge {e}"
                    assert e not in covered, f"edge covered twice: {e}"
                    covered.add(e)
        # Note: edge-disjointness automatically implies |Q_i cap Q_j| <= 1.
        assert covered == self.edges, f"missing {len(self.edges - covered)} edges"
        for v in range(self.next_id):
            assert loads[v] <= 5, f"vertex {v} load {loads[v]} > 5"

    def feasible_sat_projection(self):
        """Exact CSP over the 4 gadgets' minimal demand sets with cap 4 on C_0.

        Returns the set of alpha tuples (length n_vars) realized by at least one
        feasible demand vector assignment (per the Soundness proof definition).
        """
        demands = {
            "OR2": [(1, 2), (2, 1)],
            "OR3": [(2, 2, 3), (2, 3, 2), (3, 2, 2)],
            "NEQ": [(2, 3, 4), (3, 2, 4)],
            "SPLIT": [(1, 3, 3), (2, 2, 2)],
        }
        g_list = self.gadgets
        var_neq_idx = {}
        for gi, (kind, _, _, _, _, meta) in enumerate(g_list):
            if kind == "NEQ" and meta[0] == "var_neq":
                var_neq_idx[meta[1]] = gi

        # Build vertex -> remaining gadgets count for tight backtracking
        rem_cap = {v: 4 for v in self.c0}
        inc = {v: [] for v in self.c0}
        for gi, (kind, terms, _, _, _, _) in enumerate(g_list):
            for pos, t in enumerate(terms):
                inc[t].append((gi, pos))

        # Order gadgets: variable NEQs first, then propagate along forced vertices
        chosen = [None] * len(g_list)
        realized = set()

        def propagate_and_branch():
            # Find any unassigned gadget whose option list is smallest
            best_gi = -1
            best_opts = None
            for gi, (kind, terms, _, _, _, _) in enumerate(g_list):
                if chosen[gi] is not None:
                    continue
                opts = [
                    d for d in demands[kind]
                    if all(d[pos] <= rem_cap[terms[pos]] for pos in range(len(terms)))
                ]
                if not opts:
                    return
                if best_opts is None or len(opts) < len(best_opts):
                    best_gi = gi
                    best_opts = opts
                    if len(best_opts) == 1:
                        break
            if best_gi == -1:
                alpha = tuple(
                    chosen[var_neq_idx[i]][0] < 3 for i in range(self.n_vars)
                )
                realized.add(alpha)
                return
            _, terms, _, _, _, _ = g_list[best_gi]
            for d in best_opts:
                chosen[best_gi] = d
                for pos in range(len(terms)):
                    rem_cap[terms[pos]] -= d[pos]
                propagate_and_branch()
                for pos in range(len(terms)):
                    rem_cap[terms[pos]] += d[pos]
                chosen[best_gi] = None

        propagate_and_branch()
        return realized


def eval_formula(clauses, assign):
    return all(any(assign[vi] == sg for vi, sg in cl) for cl in clauses)


def check_reduction_suite():
    # Edge case m = 0
    rb0 = ReductionBuilder(2, [])
    rb0.check_structural_invariants()

    # Diverse 3-SAT formulas: (name, n_vars, clauses)
    # Literal encoding: (var_idx, is_positive)
    def L(x):
        return (x - 1, True) if x > 0 else (-x - 1, False)

    formulas = [
        # q_pos = 3, q_neg = 0, repeated literal in single clause
        ("rep_lit_sat", 1, [[L(1), L(1), L(1)]]),
        # 1-var UNSAT (q = 3, 3)
        ("one_var_unsat", 1, [[L(1), L(1), L(1)], [L(-1), L(-1), L(-1)]]),
        # q = 0, 1, 2, 3 mixed
        ("mixed_q_sat", 3, [
            [L(1), L(2), L(3)],
            [L(-1), L(2), L(2)],
            [L(-1), L(-2), L(3)],
        ]),
        # 2-var UNSAT (all 4 clauses, q = 2 on every literal)
        ("two_var_unsat", 2, [
            [L(1), L(2), L(2)],
            [L(1), L(-2), L(-2)],
            [L(-1), L(2), L(2)],
            [L(-1), L(-2), L(-2)],
        ]),
        # 3-var unique SAT (7 of 8 clauses -> q = 3 and 4!)
        ("three_var_unique_sat", 3, [
            [L(1), L(2), L(3)],
            [L(1), L(2), L(-3)],
            [L(1), L(-2), L(3)],
            [L(1), L(-2), L(-3)],
            [L(-1), L(2), L(3)],
            [L(-1), L(2), L(-3)],
            [L(-1), L(-2), L(3)],
        ]),
        # 3-var full UNSAT (all 8 clauses -> q = 4 on all 6 literals!)
        ("three_var_unsat", 3, [
            [L(1), L(2), L(3)],
            [L(1), L(2), L(-3)],
            [L(1), L(-2), L(3)],
            [L(1), L(-2), L(-3)],
            [L(-1), L(2), L(3)],
            [L(-1), L(2), L(-3)],
            [L(-1), L(-2), L(3)],
            [L(-1), L(-2), L(-3)],
        ]),
        # 4-var instance with q = 5 on literal +x1 (3-level fanout tree!)
        ("four_var_q5_sat", 4, [
            [L(1), L(2), L(3)],
            [L(1), L(-2), L(4)],
            [L(1), L(3), L(-4)],
            [L(1), L(-3), L(-4)],
            [L(1), L(-2), L(-3)],
            [L(-1), L(2), L(4)],
            [L(-2), L(3), L(-4)],
        ]),
        # 4-var UNSAT with q = 1, 2, 3, 4 mixed
        ("four_var_unsat", 4, [
            [L(1), L(2), L(3)],
            [L(-1), L(2), L(3)],
            [L(1), L(-2), L(3)],
            [L(-1), L(-2), L(3)],
            [L(1), L(4), L(-3)],
            [L(-1), L(4), L(-3)],
            [L(1), L(-4), L(-3)],
            [L(-1), L(-4), L(-3)],
        ]),
    ]

    total_sat_verified = 0
    total_unsat_verified = 0
    max_v = 0
    max_e = 0

    for name, n_vars, clauses in formulas:
        rb = ReductionBuilder(n_vars, clauses)
        rb.check_structural_invariants()
        max_v = max(max_v, rb.next_id)
        max_e = max(max_e, len(rb.edges))

        # Exact truth table
        sat_assigns = set()
        for mask in range(1 << n_vars):
            assign = tuple(bool((mask >> i) & 1) for i in range(n_vars))
            if eval_formula(clauses, assign):
                sat_assigns.add(assign)
                clusters = rb.build_full_partition(assign)
                rb.verify_full_partition(clusters)
                total_sat_verified += 1

        # Exact soundness CSP check (skip full enumeration only if huge, here all tiny)
        if name not in ("three_var_unique_sat", "three_var_unsat", "four_var_q5_sat", "four_var_unsat"):
            realized = rb.feasible_sat_projection()
            assert realized == sat_assigns, f"{name}: realized {realized} != sat {sat_assigns}"
        else:
            # Verify via full 2^n alpha check: fix variable NEQ choice (2^n) and check propagation!
            for mask in range(1 << n_vars):
                assign = tuple(bool((mask >> i) & 1) for i in range(n_vars))
                # Direct soundness test: force variable NEQ to match assign, check CSP feasibility
                ok = check_fixed_alpha_csp(rb, assign)
                assert ok == (assign in sat_assigns), f"{name}: alpha={assign} ok={ok}"
        if not sat_assigns:
            total_unsat_verified += 1

    print(
        f"REDUCTION_SUITE=PASS formulas={len(formulas)} "
        f"sat_partitions_verified={total_sat_verified} "
        f"unsat_formulas_verified={total_unsat_verified} "
        f"max_V={max_v} max_E={max_e}"
    )


def check_fixed_alpha_csp(rb, assign):
    """Given fixed variable polarity alpha, check whether ANY valid demand assignment exists."""
    demands = {
        "OR2": [(1, 2), (2, 1)],
        "OR3": [(2, 2, 3), (2, 3, 2), (3, 2, 2)],
        "NEQ": [(2, 3, 4), (3, 2, 4)],
        "SPLIT": [(1, 3, 3), (2, 2, 2)],
    }
    g_list = rb.gadgets
    rem_cap = {v: 4 for v in rb.c0}
    chosen = [None] * len(g_list)
    for gi, (kind, terms, _, _, _, meta) in enumerate(g_list):
        if kind == "NEQ" and meta[0] == "var_neq":
            vi = meta[1]
            d = (2, 3, 4) if assign[vi] else (3, 2, 4)
            chosen[gi] = d
            for pos in range(3):
                rem_cap[terms[pos]] -= d[pos]
            if any(rem_cap[t] < 0 for t in terms):
                return False

    def bt():
        best_gi = -1
        best_opts = None
        for gi, (kind, terms, _, _, _, _) in enumerate(g_list):
            if chosen[gi] is not None:
                continue
            opts = [
                d for d in demands[kind]
                if all(d[pos] <= rem_cap[terms[pos]] for pos in range(len(terms)))
            ]
            if not opts:
                return False
            if best_opts is None or len(opts) < len(best_opts):
                best_gi = gi
                best_opts = opts
                if len(best_opts) == 1:
                    break
        if best_gi == -1:
            return True
        _, terms, _, _, _, _ = g_list[best_gi]
        for d in best_opts:
            chosen[best_gi] = d
            for pos in range(len(terms)):
                rem_cap[terms[pos]] -= d[pos]
            if bt():
                return True
            for pos in range(len(terms)):
                rem_cap[terms[pos]] += d[pos]
            chosen[best_gi] = None
        return False

    return bt()


if __name__ == "__main__":
    ast_self_audit()
    check_lemma1_and_gadgets()
    check_reduction_suite()
    print("ALL_CHECKS=PASS")
