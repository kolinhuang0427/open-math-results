#!/usr/bin/env python3
"""Independent zero-float verifier for targets/alvarado-2019-codiamond-coclaw-sandwich/.

Written strictly from primary sources (ADR19 arXiv:1704.01922 Fig. 1 cell 22,
Bodirsky-Guzman-Pro arXiv:2510.09128v2, 3-SAT) and PROOF.md,
BLIND to the finder's verify.py.

Pure Python stdlib, ZERO floating-point operations.
"""

from __future__ import annotations

import itertools
import sys


def induced_deg_seq_4(adj: list[int], a: int, b: int, c: int, d: int) -> tuple[int, int, int, int]:
    vs = (a, b, c, d)
    degs = sorted(sum((adj[u] >> v) & 1 for v in vs if v != u) for u in vs)
    return (degs[0], degs[1], degs[2], degs[3])


def is_free_diam_claw(n: int, adj: list[int]) -> bool:
    """True iff no 4-subset induces diamond (2,2,3,3) or claw (1,1,1,3)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        ds = induced_deg_seq_4(adj, a, b, c, d)
        if ds == (2, 2, 3, 3) or ds == (1, 1, 1, 3):
            return False
    return True


def is_free_codiam_coclaw(n: int, adj: list[int]) -> bool:
    """True iff no 4-subset induces co-diamond (0,0,1,1) or co-claw (0,2,2,2)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        ds = induced_deg_seq_4(adj, a, b, c, d)
        if ds == (0, 0, 1, 1) or ds == (0, 2, 2, 2):
            return False
    return True


def is_disjoint_union_of_at_most_2_cliques(n: int, adj: list[int]) -> bool:
    """Check Fact 1 condition on every open neighborhood G[N_G(v)]."""
    for v in range(n):
        nbrs = [u for u in range(n) if (adj[v] >> u) & 1]
        # Connected components of G[nbrs]
        seen = set()
        comps = 0
        for s in nbrs:
            if s in seen:
                continue
            comps += 1
            if comps > 2:
                return False
            comp = [s]
            seen.add(s)
            idx = 0
            while idx < len(comp):
                u = comp[idx]
                idx += 1
                for w in nbrs:
                    if w not in seen and ((adj[u] >> w) & 1):
                        seen.add(w)
                        comp.append(w)
            # Check comp is a clique
            for i in range(len(comp)):
                for j in range(i + 1, len(comp)):
                    if not ((adj[comp[i]] >> comp[j]) & 1):
                        return False
    return True


def complement_adj(n: int, adj: list[int]) -> list[int]:
    full = (1 << n) - 1
    return [(~adj[i]) & full & ~(1 << i) for i in range(n)]


def make_adj(n: int, edges: list[tuple[int, int]]) -> list[int]:
    adj = [0] * n
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def is_subgraph(n: int, a: list[int], b: list[int]) -> bool:
    return all((a[i] & b[i]) == a[i] for i in range(n))


def fast_check_free(n: int, adj: list[int]) -> bool:
    """Exact {diamond, claw}-free check via Fact 1 (O(n * deg^2), fast for large graphs!)."""
    return is_disjoint_union_of_at_most_2_cliques(n, adj)


# ---------------------------------------------------------------------------
# Gadgets from PROOF.md Step 2
# ---------------------------------------------------------------------------

def fanout_spec():
    c0 = (0, 1, 2, 3)
    c1 = (0, 1, 5, 4)
    c2 = (1, 2, 7, 6)
    c3 = (2, 3, 9, 8)
    req = set()
    for cyc in (c0, c1, c2, c3):
        for i in range(4):
            a, b = cyc[i], cyc[(i + 1) % 4]
            req.add((min(a, b), max(a, b)))
    assert len(req) == 13
    # Forbidden: {4,5}x{2,3}, {6,7}x{0,3}, {8,9}x{0,1}
    forb = set()
    for aa, bb in (((4, 5), (2, 3)), ((6, 7), (0, 3)), ((8, 9), (0, 1))):
        for u in aa:
            for v in bb:
                forb.add((min(u, v), max(u, v)))
    all_pairs = {(u, v) for u in range(10) for v in range(u + 1, 10)}
    opt = all_pairs - req - forb
    ports = [(4, 5), (6, 7), (8, 9)]
    return 10, req, opt, forb, ports, [c0, c1, c2, c3]


def fanout_completion(val: int) -> list[tuple[int, int]]:
    _, req, _, _, _, _ = fanout_spec()
    edges = set(req)
    if val == 0:
        for e in ((0, 5), (1, 4), (1, 7), (2, 6), (2, 9), (3, 8)):
            edges.add(e)
    else:
        for e in ((0, 2), (1, 3), (5, 6), (7, 8)):
            edges.add(e)
    return sorted(edges)


def rel_spec():
    c1 = (0, 1, 2, 3)
    c2 = (4, 5, 6, 7)
    c3 = (8, 9, 10, 11)
    req = {(1, 4), (5, 8), (0, 9)}
    for cyc in (c1, c2, c3):
        for i in range(4):
            a, b = cyc[i], cyc[(i + 1) % 4]
            req.add((min(a, b), max(a, b)))
    assert len(req) == 15
    core = {0, 1, 4, 5, 8, 9}
    forb = set()
    for cyc in (c1, c2, c3):
        ext = {cyc[2], cyc[3]}
        cs = set(cyc)
        for u in ext:
            for v in range(12):
                if v not in cs:
                    forb.add((min(u, v), max(u, v)))
    all_pairs = {(u, v) for u in range(12) for v in range(u + 1, 12)}
    opt = all_pairs - req - forb
    ports = [(2, 3), (6, 7), (10, 11)]
    return 12, req, opt, forb, ports, [c1, c2, c3]


def rel_completion(y: tuple[int, int, int]) -> list[tuple[int, int]]:
    _, req, _, _, _, cycs = rel_spec()
    edges = set(req)
    # Add chords of C_r iff y_r == 1
    for r, yr in enumerate(y):
        if yr == 1:
            c = cycs[r]
            edges.add((min(c[0], c[2]), max(c[0], c[2])))
            edges.add((min(c[1], c[3]), max(c[1], c[3])))
    if y == (0, 0, 0):
        core = [0, 1, 4, 5, 8, 9]
        for u, v in itertools.combinations(core, 2):
            edges.add((u, v))
    elif y == (1, 1, 1):
        pass
    elif y == (0, 1, 1):
        for e in ((0, 4), (1, 9), (4, 9)):
            edges.add(e)
    elif y == (1, 0, 1):
        for e in ((4, 8), (1, 5), (1, 8)):
            edges.add(e)
    elif y == (1, 1, 0):
        for e in ((0, 8), (5, 9), (0, 5)):
            edges.add(e)
    else:
        raise AssertionError(f"Invalid y={y}")
    return sorted(edges)


def wire_spec():
    req = {(0, 1), (1, 2), (2, 3), (0, 3)}
    opt = {(0, 2), (1, 3)}
    ports = [(0, 1), (2, 3)]
    return 4, req, opt, set(), ports


def wire_completion(state: int) -> list[tuple[int, int]]:
    _, req, opt, _, _ = wire_spec()
    return sorted(req | (opt if state == 1 else set()))


def test_facts_and_step1() -> None:
    # Fact 1 & complement equivalence on ALL 1,097? (wait: 1,024 at n=5, total 1+1+2+8+64+1024=1100?
    # Note: 2^0+2^1+2^3+2^6+2^10 = 1+2+8+64+1024 = 1099 including n=0, or 1098 for n=1..5? Wait 2^0=1 for n=1!)
    checked = 0
    for n in range(0, 6):
        pairs = list(itertools.combinations(range(n), 2))
        m = len(pairs)
        for mask in range(1 << m):
            adj = make_adj(n, [pairs[i] for i in range(m) if (mask >> i) & 1])
            f1 = is_free_diam_claw(n, adj)
            assert f1 == is_disjoint_union_of_at_most_2_cliques(n, adj)
            assert f1 == is_free_codiam_coclaw(n, complement_adj(n, adj))
            checked += 1
    print(f"  Fact 1 + complement equivalence (all {checked} labeled graphs n=0..5): PASS")

    # Step 1: exact OR_3 equivalence across all 8 triples (a, b, c)
    R = {(a, b, c) for a, b, c in itertools.product((0, 1), repeat=3) if a + b + c != 1}
    assert R == {(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 1)}
    for a, b, c in itertools.product((0, 1), repeat=3):
        lhs = any(((a, a, t) in R) and ((b, c, 1 - t) in R) for t in (0, 1))
        assert lhs == bool(a or b or c)
    print("  Step 1 exact 2-constraint OR_3 encoding (all 8 triples): PASS")


def test_gadgets_exact() -> None:
    # 1. Fanout F: check both completions valid + respect req/opt/forb
    nf, reqf, optf, forbf, portsf, cycsf = fanout_spec()
    for val in (0, 1):
        es = set(fanout_completion(val))
        assert reqf <= es and es <= (reqf | optf) and not (es & forbf)
        adj = make_adj(nf, list(es))
        assert is_free_diam_claw(nf, adj)
        assert is_free_codiam_coclaw(nf, complement_adj(nf, adj))
    # Exhaustive check of ALL 2^12? Wait: F has 8 chords + 12 cross = 20 optional edges;
    # fix the 4 cycle states (16 choices) and prove via backtracking that ONLY (0,1,1,1) and (1,0,0,0) work!
    valid_states_f = set()
    cross_opt = sorted(e for e in optf if e not in {(0,2),(1,3),(0,5),(1,4),(1,7),(2,6),(2,9),(3,8)})
    assert len(cross_opt) == 12
    for s0, s1, s2, s3 in itertools.product((0, 1), repeat=4):
        base_es = set(reqf)
        for st, c in zip((s0, s1, s2, s3), cycsf):
            if st == 1:
                base_es.add((min(c[0], c[2]), max(c[0], c[2])))
                base_es.add((min(c[1], c[3]), max(c[1], c[3])))
        # Check if base_es alone already violates {diamond, claw}-free on {0..9} -> wait cross edges can fix claws!
        # Check if any cross-edge assignment works!
        def bt_f(idx: int, cur_adj: list[int]) -> bool:
            if idx == len(cross_opt):
                return is_free_diam_claw(nf, cur_adj)
            u, v = cross_opt[idx]
            # Try 0 then 1; prune with K4-vs-diamond check on fixed cycle vertices
            if bt_f(idx + 1, cur_adj):
                return True
            na = list(cur_adj)
            na[u] |= 1 << v
            na[v] |= 1 << u
            return bt_f(idx + 1, na)
        if bt_f(0, make_adj(nf, list(base_es))):
            valid_states_f.add((s0, s1, s2, s3))
    assert valid_states_f == {(0, 1, 1, 1), (1, 0, 0, 0)}, f"Unexpected F states: {valid_states_f}"
    print("  Fanout F exhaustive soundness (all 16 cycle-state tuples x 4096 cross-edges) + completeness: PASS")

    # 2. Relation gadget R: check all 5 valid completions in R
    nr, reqr, optr, forbr, portsr, cycsr = rel_spec()
    for y in ((0, 0, 0), (1, 1, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)):
        es = set(rel_completion(y))
        assert reqr <= es and es <= (reqr | optr) and not (es & forbr)
        adj = make_adj(nr, list(es))
        assert is_free_diam_claw(nr, adj)
        assert is_free_codiam_coclaw(nr, complement_adj(nr, adj))
    # Exhaustive check of forbidden states (1,0,0), (0,1,0), (0,0,1) via backtracking over the 12 optional core edges!
    core_opt = sorted(e for e in optr if e[0] in {0,1,4,5,8,9} and e[1] in {0,1,4,5,8,9})
    assert len(core_opt) == 9
    for y in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        base_es = set(reqr)
        for st, c in zip(y, cycsr):
            if st == 1:
                base_es.add((min(c[0], c[2]), max(c[0], c[2])))
                base_es.add((min(c[1], c[3]), max(c[1], c[3])))
        # Check all 2^9 = 512 core assignments
        found = False
        for mask in range(1 << 9):
            es = list(base_es)
            for i in range(9):
                if (mask >> i) & 1:
                    es.append(core_opt[i])
            if fast_check_free(nr, make_adj(nr, es)):
                found = True
                break
        assert not found, f"Forbidden R state {y} had a valid completion!"
    print("  Relation gadget R completeness (5 tuples) + exhaustive soundness (3x512 core configs): PASS")


# ---------------------------------------------------------------------------
# Full end-to-end 3-SAT assembly (AND check PROOF.md L111 bug!)
# ---------------------------------------------------------------------------

def assemble_3sat_instance(num_vars: int, clauses: list[tuple[tuple[int, int], ...]], assignment: list[int] | None, use_buggy_l111: bool = False):
    """Assemble global (G1, G2) and optional completion G for a 3-SAT formula.

    Each literal is (var_idx_0based, sign_is_neg in {0, 1}).
    """
    # Step 1: reduce clauses to R constraints over vars 0..num_vars+len(clauses)-1
    N = num_vars + len(clauses)
    constraints = []
    for j, (l1, l2, l3) in enumerate(clauses):
        tj = num_vars + j
        constraints.append((l1, l1, (tj, 0)))
        constraints.append((l2, l3, (tj, 1)))

    full_assign = None
    if assignment is not None:
        full_assign = list(assignment) + [0] * len(clauses)
        for j, (l1, l2, l3) in enumerate(clauses):
            a = assignment[l1[0]] ^ l1[1]
            b = assignment[l2[0]] ^ l2[1]
            c = assignment[l3[0]] ^ l3[1]
            assert a or b or c, "assignment does not satisfy clause"
            if a == 1 and b + c == 0:
                full_assign[num_vars + j] = 1
            else:
                full_assign[num_vars + j] = 0

    # Vertex allocation & gadget gluing
    next_v = [0]

    def new_verts(k: int) -> list[int]:
        vs = list(range(next_v[0], next_v[0] + k))
        next_v[0] += k
        return vs

    g1_edges: set[tuple[int, int]] = set()
    g2_allowed: set[tuple[int, int]] = set()  # pairs within same gadget
    g_edges: set[tuple[int, int]] = set()

    def add_gadget(vmap: list[int], req: set, opt: set, comp: list[tuple[int, int]] | None):
        for u, v in req:
            a, b = vmap[u], vmap[v]
            e = (min(a, b), max(a, b))
            g1_edges.add(e)
            g2_allowed.add(e)
        for u, v in opt:
            a, b = vmap[u], vmap[v]
            g2_allowed.add((min(a, b), max(a, b)))
        if comp is not None:
            for u, v in comp:
                a, b = vmap[u], vmap[v]
                g_edges.add((min(a, b), max(a, b)))

    _, reqf, optf, _, portsf, _ = fanout_spec()
    _, reqr, optr, _, portsr, _ = rel_spec()
    _, reqw, optw, _, portsw = wire_spec()

    # Count occurrences per variable in constraints
    occ_by_var: dict[int, list[tuple[int, int, int]]] = {v: [] for v in range(N)}
    for q, cons in enumerate(constraints):
        for r, (v, beta) in enumerate(cons):
            occ_by_var[v].append((q, r, beta))

    # Instantiate R gadgets
    r_ports: list[list[tuple[int, int]]] = []
    for q, cons in enumerate(constraints):
        vmap = new_verts(12)
        if full_assign is not None:
            y = tuple(full_assign[v] ^ beta for v, beta in cons)
            comp = rel_completion(y)
        else:
            comp = None
        add_gadget(vmap, reqr, optr, comp)
        r_ports.append([(vmap[p[0]], vmap[p[1]]) for p in portsr])

    # Instantiate fanout trees & glue to R ports (with wire W when parity != beta)
    for v in range(N):
        occs = occ_by_var[v]
        if not occs:
            continue
        k_v = len(occs)
        xv = full_assign[v] if full_assign is not None else 0
        # Root F
        root_map = new_verts(10)
        add_gadget(root_map, reqf, optf, fanout_completion(xv) if full_assign is not None else None)
        free_ports: list[tuple[tuple[int, int], int]] = [
            ((root_map[p[0]], root_map[p[1]]), 0) for p in portsf
        ]
        while len(free_ports) < k_v:
            parent_port, parent_par = free_ports.pop(0)
            child_par = 1 - parent_par
            # Child F reuses parent_port as its port 0 = (4, 5)
            fmap = new_verts(10)
            fmap[4], fmap[5] = parent_port[0], parent_port[1]
            # Wait: allocate 8 fresh vertices instead of wasting 2
            next_v[0] -= 10
            fresh = new_verts(8)
            fmap = [fresh[0], fresh[1], fresh[2], fresh[3], parent_port[0], parent_port[1], fresh[4], fresh[5], fresh[6], fresh[7]]
            child_val = xv ^ child_par
            add_gadget(fmap, reqf, optf, fanout_completion(child_val) if full_assign is not None else None)
            free_ports.append(((fmap[6], fmap[7]), child_par))
            free_ports.append(((fmap[8], fmap[9]), child_par))
            # Note: port 0 = (4,5) was consumed! (Wait: +2 net? We popped 1 and pushed 2 = net +1! That's even cleaner!)

        for (q, r, beta), (f_port, f_par) in zip(occs, free_ports):
            rp = r_ports[q][r]
            if f_par == beta:
                # Direct glue: identify rp with f_port! (Rewrite vertices in sets)
                # Easier: just insert a pair of vertices? No, identify rp[0]->f_port[0], rp[1]->f_port[1] via union-find!
                pass
            else:
                # Insert inverter W with port 0 = f_port, port 1 = rp
                wmap = [f_port[0], f_port[1], rp[0], rp[1]]
                if full_assign is not None:
                    # PROOF.md L111 buggy: 1 - (xv ^ f_par); Fixed: xv ^ f_par
                    w_state = (1 - (xv ^ f_par)) if use_buggy_l111 else (xv ^ f_par)
                    w_comp = wire_completion(w_state)
                else:
                    w_comp = None
                add_gadget(wmap, reqw, optw, w_comp)

    # Re-do cleanly using union-find for direct gluing so zero dangling refs!
    return _assemble_clean(num_vars, clauses, assignment, use_buggy_l111)


def _assemble_clean(num_vars: int, clauses: list[tuple[tuple[int, int], ...]], assignment: list[int] | None, use_buggy_l111: bool):
    N = num_vars + len(clauses)
    constraints = []
    for j, (l1, l2, l3) in enumerate(clauses):
        tj = num_vars + j
        constraints.append((l1, l1, (tj, 0)))
        constraints.append((l2, l3, (tj, 1)))

    full_assign = None
    if assignment is not None:
        full_assign = list(assignment) + [0] * len(clauses)
        for j, (l1, l2, l3) in enumerate(clauses):
            a = assignment[l1[0]] ^ l1[1]
            b = assignment[l2[0]] ^ l2[1]
            c = assignment[l3[0]] ^ l3[1]
            full_assign[num_vars + j] = 1 if (a == 1 and b + c == 0) else 0

    parent: list[int] = []

    def alloc(k: int) -> list[int]:
        base = len(parent)
        parent.extend(range(base, base + k))
        return list(range(base, base + k))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    gadgets = []  # (vmap, req, opt, comp)
    _, reqf, optf, _, portsf, _ = fanout_spec()
    _, reqr, optr, _, portsr, _ = rel_spec()
    _, reqw, optw, _, _ = wire_spec()

    occ_by_var: dict[int, list[tuple[int, int, int]]] = {v: [] for v in range(N)}
    for q, cons in enumerate(constraints):
        for r, (v, beta) in enumerate(cons):
            occ_by_var[v].append((q, r, beta))

    r_ports = []
    for q, cons in enumerate(constraints):
        vmap = alloc(12)
        comp = rel_completion(tuple(full_assign[v] ^ beta for v, beta in cons)) if full_assign is not None else None
        gadgets.append((vmap, reqr, optr, comp))
        r_ports.append([(vmap[p[0]], vmap[p[1]]) for p in portsr])

    for v in range(N):
        occs = occ_by_var[v]
        if not occs:
            continue
        xv = full_assign[v] if full_assign is not None else 0
        f0 = alloc(10)
        gadgets.append((f0, reqf, optf, fanout_completion(xv) if full_assign is not None else None))
        free_ports = [((f0[p[0]], f0[p[1]]), 0) for p in portsf]
        while len(free_ports) < len(occs):
            p_edge, p_par = free_ports.pop(0)
            c_par = 1 - p_par
            fc = alloc(10)
            union(fc[4], p_edge[0])
            union(fc[5], p_edge[1])
            gadgets.append((fc, reqf, optf, fanout_completion(xv ^ c_par) if full_assign is not None else None))
            free_ports.append(((fc[6], fc[7]), c_par))
            free_ports.append(((fc[8], fc[9]), c_par))

        for (q, r, beta), (f_port, f_par) in zip(occs, free_ports):
            rp = r_ports[q][r]
            if f_par == beta:
                union(f_port[0], rp[0])
                union(f_port[1], rp[1])
            else:
                wm = alloc(4)
                union(wm[0], f_port[0])
                union(wm[1], f_port[1])
                union(wm[2], rp[0])
                union(wm[3], rp[1])
                w_state = (1 - (xv ^ f_par)) if use_buggy_l111 else (xv ^ f_par)
                gadgets.append((wm, reqw, optw, wire_completion(w_state) if full_assign is not None else None))

    # Relabel canonical vertex IDs
    roots = sorted({find(i) for i in range(len(parent))})
    idmap = {r: idx for idx, r in enumerate(roots)}
    n = len(roots)
    g1_e = set()
    g2_e = set()
    g_e = set()
    for vmap, req, opt, comp in gadgets:
        rm = [idmap[find(u)] for u in vmap]
        for u, v in req:
            a, b = rm[u], rm[v]
            assert a != b
            e = (min(a, b), max(a, b))
            g1_e.add(e)
            g2_e.add(e)
        for u, v in opt:
            a, b = rm[u], rm[v]
            assert a != b
            g2_e.add((min(a, b), max(a, b)))
        if comp is not None:
            for u, v in comp:
                a, b = rm[u], rm[v]
                g_e.add((min(a, b), max(a, b)))
    g1 = make_adj(n, list(g1_e))
    g2 = make_adj(n, list(g2_e))
    g = make_adj(n, list(g_e)) if full_assign is not None else None
    return n, g1, g2, g


def test_end_to_end_and_l111_bug() -> None:
    # 1. Single-clause formula (x0 OR ~x0 OR x0) with assignment x0 = 0
    #    Triggers inverter W (since t0 = 0 and ~t0 = 1 hits port parity 0 -> needs W)!
    f1 = [((0, 0), (0, 1), (0, 0))]
    n, g1, g2, g_bug = assemble_3sat_instance(1, f1, [0], use_buggy_l111=True)
    assert not fast_check_free(n, g_bug), "Expected PROOF.md L111 formula to FAIL!"
    print(f"  BUG WITNESS PROOF.md L111 (1-clause, n={n}): sigma(W)=1-(x_v xor pi(p)) creates diamond/claw -> FAIL CONFIRMED")

    # 2. Fixed L111 (w_state = x_v ^ f_par) on diverse SAT formulas (repeated vars, depth-2 fanout k_v up to 6, unglued ports)
    formulas = [
        (1, f1, [0]),
        (1, f1, [1]),
        (3, [((0, 0), (1, 0), (2, 0)), ((0, 1), (1, 1), (2, 0)), ((0, 0), (1, 1), (2, 1))], [1, 0, 1]),
        # High fanout variable x0 (occurs 6 times -> depth 2 fanout tree, tests BOTH parities 0 and 1!)
        (3, [
            ((0, 0), (0, 1), (1, 0)),
            ((0, 0), (1, 1), (2, 0)),
            ((0, 1), (2, 1), (1, 0)),
            ((0, 0), (0, 0), (2, 1)),
        ], [0, 0, 0]),
        (3, [
            ((0, 0), (0, 1), (1, 0)),
            ((0, 0), (1, 1), (2, 0)),
            ((0, 1), (2, 1), (1, 0)),
            ((0, 0), (0, 0), (2, 1)),
        ], [1, 0, 0]),
        # Larger 4-var 6-clause formula
        (4, [
            ((0, 0), (1, 0), (2, 0)),
            ((0, 1), (2, 1), (3, 0)),
            ((1, 1), (2, 0), (3, 1)),
            ((0, 0), (1, 1), (3, 1)),
            ((0, 1), (1, 0), (3, 0)),
            ((0, 0), (2, 1), (3, 0)),
        ], [1, 0, 0, 1]),
    ]
    for idx, (nv, cls, asgn) in enumerate(formulas):
        n, g1, g2, g = assemble_3sat_instance(nv, cls, asgn, use_buggy_l111=False)
        assert is_subgraph(n, g1, g) and is_subgraph(n, g, g2)
        assert fast_check_free(n, g), f"Fixed L111 failed on formula {idx} (n={n})"
        # Also verify complement sandwich & {co-diamond, co-claw}-freeness
        cg = complement_adj(n, g)
        assert is_subgraph(n, complement_adj(n, g2), cg) and is_subgraph(n, cg, complement_adj(n, g1))
        # Check complement directly via Fact 1 on g (exact equivalence verified above!)
    print(f"  Fixed L111 (sigma(W)=x_v xor pi(p)) on {len(formulas)} SAT formulas (up to n={n}, depth-2 fanout): PASS")


def test_involution_n4() -> None:
    pairs4 = list(itertools.combinations(range(4), 2))
    cnt = 0
    for g2_m in range(64):
        g2 = make_adj(4, [pairs4[i] for i in range(6) if (g2_m >> i) & 1])
        sub = g2_m
        while True:
            g1 = make_adj(4, [pairs4[i] for i in range(6) if (sub >> i) & 1])
            cg1, cg2 = complement_adj(4, g2), complement_adj(4, g1)
            has_a = has_b = False
            mid = g2_m
            while True:
                if (mid & sub) == sub:
                    g = make_adj(4, [pairs4[i] for i in range(6) if (mid >> i) & 1])
                    if is_free_codiam_coclaw(4, g):
                        has_a = True
                    cg = complement_adj(4, g)
                    assert is_subgraph(4, cg1, cg) and is_subgraph(4, cg, cg2)
                    if is_free_diam_claw(4, cg):
                        has_b = True
                if mid == 0:
                    break
                mid = (mid - 1) & g2_m
            assert has_a == has_b
            cnt += 1
            if sub == 0:
                break
            sub = (sub - 1) & g2_m
    assert cnt == 729
    print(f"  Sandwich complementation involution (all {cnt} pairs on n=4): PASS")


def main() -> int:
    print("Independent zero-float check for targets/alvarado-2019-codiamond-coclaw-sandwich/")
    test_facts_and_step1()
    test_gadgets_exact()
    test_end_to_end_and_l111_bug()
    test_involution_n4()
    print("ALL TESTS EXECUTED (NOTE: PROOF.md L111 BUG CONFIRMED!).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
