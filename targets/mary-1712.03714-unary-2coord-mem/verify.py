"""Zero-float exact verification for mary-1712.03714-unary-2coord-mem.

Verifies:
1. Theorem 1: 3-SAT -> 2CoordMem_{A,S} (pairwise distinct pairs, syntactic subclass,
   exact step bound L <= 2N+M, exact equivalence between satisfiability and BFS
   closure membership, plus the idempotent single-pattern Choose/Clear/S variant).
2. Theorem 2: Exact 2-coordinate analog O_{i,j}: (0,0)|->(1,1) (including O_{i,i})
   matches the perfect-matching reduction H_U on exhaustive small instances.
3. Theorem 3: Inflationary {M,I,up} and {M,C,up} with S={0}, t=1 match Claim 3.1
   (source SCC hitting matching), the matroid-intersection characterization (with
   direct check of the matching-matroid augmentation axiom), and exact C<->I duality.
"""

import ast
import collections
import itertools
import random


def ast_self_check(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed = {"ast", "collections", "itertools", "random"}
    banned_mods = {"deci" + "mal", "frac" + "tions", "cm" + "ath", "ma" + "th"}
    banned_syms = banned_mods | {
        "fl" + "oat",
        "comp" + "lex",
        "Deci" + "mal",
        "Frac" + "tion",
        "true" + "div",
        "floor" + "div",
        "ev" + "al",
        "ex" + "ec",
        "comp" + "ile",
        "__im" + "port__",
    }
    banned_const_types = {"fl" + "oat", "comp" + "lex"}
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                mod = a.name.split(".")[0]
                imports.add(mod)
                if mod in banned_mods or a.name in banned_syms:
                    raise AssertionError(f"disallowed import: {a.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                mod = node.module.split(".")[0]
                imports.add(mod)
                if mod in banned_mods or node.module in banned_syms:
                    raise AssertionError(f"disallowed import-from: {node.module}")
            for a in node.names:
                if a.name in banned_syms:
                    raise AssertionError(f"disallowed imported name: {a.name}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in banned_const_types:
                raise AssertionError(f"disallowed literal: {node.value!r}")
        elif isinstance(node, ast.Name) and node.id in banned_syms:
            raise AssertionError(f"disallowed name: {node.id}")
        elif isinstance(node, ast.Attribute) and node.attr in banned_syms:
            raise AssertionError(f"disallowed attr: {node.attr}")
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"disallowed division node: {type(node).__name__}")
    if not (imports <= allowed):
        raise AssertionError(f"unexpected imports: {imports - allowed}")
    print("AST_CLEAN_OK")


# --- Exact bitmask operator utilities ---

def make_op(i, j, table):
    """Build unary operator on coordinates (i, j) from 2-bit table {(a,b): (c,d)}."""
    def apply_op(state):
        a = (state >> i) & 1
        b = (state >> j) & 1
        c, d = table[(a, b)]
        nxt = state
        if c != a:
            nxt ^= 1 << i
        if d != b:
            nxt ^= 1 << j
        return nxt
    return (frozenset((i, j)), (i, j), table, apply_op)


G_A = {(0, 0): (1, 1), (1, 1): (0, 1), (0, 1): (0, 1), (1, 0): (1, 0)}
G_S = {(1, 0): (1, 1), (0, 0): (0, 0), (0, 1): (0, 1), (1, 1): (1, 1)}
G_CHOOSE = {(0, 0): (1, 1), (1, 1): (1, 1), (0, 1): (0, 1), (1, 0): (1, 0)}
G_CLEAR = {(0, 0): (0, 0), (1, 1): (0, 1), (0, 1): (0, 1), (1, 0): (1, 0)}
G_M = {(0, 0): (1, 1), (1, 1): (1, 1), (0, 1): (0, 1), (1, 0): (1, 0)}
G_I = {(1, 0): (1, 1), (0, 0): (0, 0), (0, 1): (0, 1), (1, 1): (1, 1)}
G_C = {(0, 0): (1, 0), (1, 1): (1, 1), (0, 1): (0, 1), (1, 0): (1, 0)}


def bfs_reachable(starts, target, ops):
    """Return (reachable, shortest_dist) via exact BFS over bitmask states."""
    dist = {}
    q = collections.deque()
    for s in starts:
        if s not in dist:
            dist[s] = 0
            q.append(s)
            if s == target:
                return True, 0
    while q:
        v = q.popleft()
        dv = dist[v]
        for _, _, _, fn in ops:
            nv = fn(v)
            if nv != v and nv not in dist:
                dist[nv] = dv + 1
                if nv == target:
                    return True, dv + 1
                q.append(nv)
    return False, -1


def sat_3sat(n_vars, clauses):
    for bits in range(1 << n_vars):
        ok = True
        for cl in clauses:
            cl_ok = False
            for var, pos in cl:
                val = (bits >> var) & 1
                if (val == 1) if pos else (val == 0):
                    cl_ok = True
                    break
            if not cl_ok:
                ok = False
                break
        if ok:
            return True
    return False


def reduce_3sat_to_2coord(n_vars, clauses, split_idempotent=False):
    clean = []
    for cl in clauses:
        lits = set(cl)
        has_taut = any((v, not p) in lits for (v, p) in lits)
        if has_taut:
            continue
        if not lits:
            # Trivial NO-instance: n=1, S={0}, t=1, F={}
            return 1, 1, [], True
        clean.append(sorted(lits))
    m_cls = len(clean)
    # Coord layout: p_a = 3*a, q_a = 3*a+1, u_a = 3*a+2, c_r = 3*n_vars + r
    n_coords = 3 * n_vars + m_cls
    target = 0
    ops = []
    pairs_seen = set()
    for a in range(n_vars):
        p_a, q_a, u_a = 3 * a, 3 * a + 1, 3 * a + 2
        target |= 1 << u_a
        if split_idempotent:
            ops.append(make_op(p_a, u_a, G_CHOOSE))
            ops.append(make_op(p_a, u_a, G_CLEAR))
            ops.append(make_op(q_a, u_a, G_CHOOSE))
            ops.append(make_op(q_a, u_a, G_CLEAR))
        else:
            for idx in (p_a, q_a):
                pr = frozenset((idx, u_a))
                assert pr not in pairs_seen
                pairs_seen.add(pr)
                ops.append(make_op(idx, u_a, G_A))
    for r, cl in enumerate(clean):
        c_r = 3 * n_vars + r
        target |= 1 << c_r
        for v, pos in cl:
            lit_coord = 3 * v if pos else 3 * v + 1
            pr = frozenset((lit_coord, c_r))
            assert pr not in pairs_seen
            pairs_seen.add(pr)
            ops.append(make_op(lit_coord, c_r, G_S))
    return n_coords, target, ops, False


def check_idempotent_single_pattern(table):
    non_id = sum(1 for k, v in table.items() if v != k)
    idem = all(table[table[k]] == table[k] for k in table)
    return non_id == 1 and idem


def verify_theorem1():
    assert check_idempotent_single_pattern(G_CHOOSE)
    assert check_idempotent_single_pattern(G_CLEAR)
    assert check_idempotent_single_pattern(G_S)

    # Corner cases
    corner_formulas = [
        (0, []),
        (2, []),
        (0, [[]]),
        (1, [[(0, True)], [(0, False)]]),
        (1, [[(0, True), (0, False)]]),
        (1, [[(0, True), (0, True)], [(0, False)]]),
        (2, [[(0, True), (1, True)], [(0, False), (1, True)], [(0, True), (1, False)]]),
        (2, [[(0, True), (1, True)], [(0, False), (1, True)], [(0, True), (1, False)], [(0, False), (1, False)]]),
        # Classic 3-SAT UNSAT (8 clauses) and SAT (7 clauses)
        (3, [
            [(0, p0), (1, p1), (2, p2)]
            for p0 in (False, True)
            for p1 in (False, True)
            for p2 in (False, True)
        ]),
        (3, [
            [(0, p0), (1, p1), (2, p2)]
            for p0 in (False, True)
            for p1 in (False, True)
            for p2 in (False, True)
            if not (p0 and not p1 and p2)
        ]),
    ]
    checked = 0
    for split in (False, True):
        for n_vars, clauses in corner_formulas:
            n_c, target, ops, trivial_no = reduce_3sat_to_2coord(n_vars, clauses, split_idempotent=split)
            if not split and not trivial_no:
                assert len({pr for pr, _, _, _ in ops}) == len(ops)
            reach, dist = bfs_reachable([0], target, ops)
            truth = sat_3sat(n_vars, clauses)
            assert reach == truth, f"Mismatch split={split} vars={n_vars} cls={clauses}: {reach} vs {truth}"
            if reach:
                assert dist <= 2 * n_vars + len(clauses)
            checked += 1

    # Random 2/3-SAT stress tests (n_vars=3, clauses<=4 => n_coords<=13, tiny state reach)
    rng = random.Random(20261224)
    for _ in range(120):
        n_vars = rng.choice([2, 3])
        m_cls = rng.randint(1, 4)
        lits_pool = [(v, p) for v in range(n_vars) for p in (False, True)]
        clauses = []
        for _ in range(m_cls):
            k = rng.randint(1, 3)
            clauses.append([rng.choice(lits_pool) for _ in range(k)])
        truth = sat_3sat(n_vars, clauses)
        # Only BFS when n_coords <= 12 (3*3 + 3 = 12, or 2*3 + 4 = 10)
        n_c, target, ops, trivial_no = reduce_3sat_to_2coord(n_vars, clauses, split_idempotent=False)
        if n_c <= 12:
            reach, dist = bfs_reachable([0], target, ops)
            assert reach == truth
            if reach:
                assert dist <= 2 * n_vars + m_cls
            checked += 1
        n_c2, target2, ops2, _ = reduce_3sat_to_2coord(n_vars, clauses, split_idempotent=True)
        if n_c2 <= 12:
            reach2, dist2 = bfs_reachable([0], target2, ops2)
            assert reach2 == truth
            if reach2:
                assert dist2 <= 2 * n_vars + m_cls
            checked += 1

    # Verify syntactic subclass invariant explicitly
    for n_vars, clauses in corner_formulas:
        n_c, target, ops, trivial_no = reduce_3sat_to_2coord(n_vars, clauses, split_idempotent=False)
        if trivial_no:
            continue
        ga_first = collections.Counter()
        ga_second = set()
        gs_first = set()
        gs_second = set()
        for _, (i, j), tbl, _ in ops:
            if tbl is G_A:
                ga_first[i] += 1
                ga_second.add(j)
            elif tbl is G_S:
                gs_first.add(i)
                gs_second.add(j)
        assert all(c == 1 for c in ga_first.values())
        assert ga_second.isdisjoint(ga_first.keys())
        assert ga_second.isdisjoint(gs_first)
        assert ga_second.isdisjoint(gs_second)
        assert gs_second.isdisjoint(ga_first.keys())
        assert gs_second.isdisjoint(gs_first)
        assert gs_first.issubset(ga_first.keys())

    # Verify step bound counterexample does NOT exist even for non-reduction 2-coord A,S check
    # Check an explicit witness sequence in Theorem 1 forward direction for a 3-SAT SAT instance
    sat_ex = [[(0, True), (1, False), (2, True)], [(0, False), (1, True), (2, False)], [(0, True), (2, False)]]
    n_c, target, ops, _ = reduce_3sat_to_2coord(3, sat_ex, split_idempotent=False)
    reach, dist = bfs_reachable([0], target, ops)
    assert reach and dist <= 2 * 3 + len(sat_ex)

    print(f"THEOREM1_OK checks={checked}")


# --- Exact perfect matching (bitmask DP, exact, zero floats) ---

def has_perfect_matching(n_verts, edges):
    if n_verts % 2 == 1:
        return False
    if n_verts == 0:
        return True
    adj = [0] * n_verts
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    full = (1 << n_verts) - 1
    memo = {0: True}

    def solve(mask):
        if mask in memo:
            return memo[mask]
        # pick lowest set bit u
        low = mask & -mask
        u = low.bit_length() - 1
        rest = mask ^ low
        cand = adj[u] & rest
        while cand:
            vb = cand & -cand
            cand ^= vb
            if solve(rest ^ vb):
                memo[mask] = True
                return True
        memo[mask] = False
        return False

    return solve(full)


def thm2_oracle(n, starts, target, edge_ops, loop_ops):
    """Test t in Cl_F(S) via Claim 2.1 + Claim 2.2 (perfect matching on H_U)."""
    for s in starts:
        if (s & ~target) != 0:
            continue
        u_mask = target & ~s
        u_list = [k for k in range(n) if (u_mask >> k) & 1]
        if not u_list:
            return True
        u_pos = {k: idx for idx, k in enumerate(u_list)}
        l_list = [k for k in u_list if k in loop_ops]
        g_edges = []
        for i, j in edge_ops:
            if i in u_pos and j in u_pos and i != j:
                g_edges.append((u_pos[i], u_pos[j]))
        if not l_list:
            if has_perfect_matching(len(u_list), g_edges):
                return True
        else:
            nu = len(u_list)
            nl = len(l_list)
            has_d = 1 if (nu % 2 != nl % 2) else 0
            hv = nu + nl + has_d
            h_edges = list(g_edges)
            for idx, k in enumerate(l_list):
                h_edges.append((u_pos[k], nu + idx))
            clique_nodes = list(range(nu, hv))
            for a_i in range(len(clique_nodes)):
                for b_i in range(a_i + 1, len(clique_nodes)):
                    h_edges.append((clique_nodes[a_i], clique_nodes[b_i]))
            if has_perfect_matching(hv, h_edges):
                return True
    return False


def make_loop_op(i):
    def apply_op(state):
        return state | (1 << i)
    return (frozenset((i,)), (i, i), None, apply_op)


def verify_theorem2():
    checked = 0
    # Exhaustive on n=3 (all edge subsets, all loop subsets, S={0}, t=all-ones + random S,t)
    all_e3 = list(itertools.combinations(range(3), 2))
    for em in range(1 << len(all_e3)):
        edge_ops = [all_e3[k] for k in range(len(all_e3)) if (em >> k) & 1]
        for lm in range(1 << 3):
            loop_ops = {k for k in range(3) if (lm >> k) & 1}
            ops = [make_op(i, j, G_M) for i, j in edge_ops] + [make_loop_op(k) for k in loop_ops]
            for t in range(1 << 3):
                reach, _ = bfs_reachable([0], t, ops)
                oracle = thm2_oracle(3, [0], t, edge_ops, loop_ops)
                assert reach == oracle, f"n=3 mismatch em={em} lm={lm} t={t}"
                checked += 1

    # Stress n=4,5,6 with multiple start vectors S and arbitrary targets t
    rng = random.Random(20261225)
    for _ in range(400):
        n = rng.choice([4, 5, 6])
        all_e = list(itertools.combinations(range(n), 2))
        edge_ops = [e for e in all_e if rng.randrange(3) == 0]
        loop_ops = {k for k in range(n) if rng.randrange(3) == 0}
        ops = [make_op(i, j, G_M) for i, j in edge_ops] + [make_loop_op(k) for k in loop_ops]
        starts = [rng.randrange(1 << n) for _ in range(rng.randint(1, 3))]
        target = rng.randrange(1 << n)
        reach, _ = bfs_reachable(starts, target, ops)
        oracle = thm2_oracle(n, starts, target, edge_ops, loop_ops)
        assert reach == oracle, f"n={n} mismatch"
        checked += 1

    # Also check n=0 corner case
    assert thm2_oracle(0, [0], 0, [], set()) is True
    assert thm2_oracle(0, [], 0, [], set()) is False
    checked += 2
    print(f"THEOREM2_OK checks={checked}")


# --- Theorem 3: source SCCs, matching matroid, and C<->I duality ---

def source_sccs(n, arcs):
    """Return list of frozenset source SCCs of digraph ([n], arcs) via Tarjan."""
    adj = [[] for _ in range(n)]
    for u, v in arcs:
        if u != v:
            adj[u].append(v)
    idx_counter = 0
    index = [-1] * n
    lowlink = [0] * n
    on_stack = [False] * n
    stack = []
    sccs = []

    def strongconnect(v):
        nonlocal idx_counter
        index[v] = idx_counter
        lowlink[v] = idx_counter
        idx_counter += 1
        stack.append(v)
        on_stack[v] = True
        for w in adj[v]:
            if index[w] == -1:
                strongconnect(w)
                if lowlink[w] < lowlink[v]:
                    lowlink[v] = lowlink[w]
            elif on_stack[w]:
                if index[w] < lowlink[v]:
                    lowlink[v] = index[w]
        if lowlink[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                comp.append(w)
                if w == v:
                    break
            sccs.append(frozenset(comp))

    for v in range(n):
        if index[v] == -1:
            strongconnect(v)

    comp_of = {}
    for ci, comp in enumerate(sccs):
        for v in comp:
            comp_of[v] = ci
    has_in = [False] * len(sccs)
    for u, v in arcs:
        cu, cv = comp_of[u], comp_of[v]
        if cu != cv:
            has_in[cv] = True
    return [sccs[ci] for ci in range(len(sccs)) if not has_in[ci]]


def covered_by_matching(n, edges, t_mask):
    """Oracle for restricted matching matroid M(G_M) via exact J_T perfect matching."""
    r_nodes = [k for k in range(n) if not ((t_mask >> k) & 1)]
    has_d = 1 if (n % 2 == 1) else 0
    j_edges = list(edges)
    for a_i in range(len(r_nodes)):
        for b_i in range(a_i + 1, len(r_nodes)):
            j_edges.append((r_nodes[a_i], r_nodes[b_i]))
    if has_d:
        for u in r_nodes:
            j_edges.append((u, n))
    return has_perfect_matching(n + has_d, j_edges)


def thm3_oracle_mi(n, edge_ops, arcs_i, up_ops):
    """Check Claim 3.1 + matroid-intersection transversal condition."""
    ks = [c for c in source_sccs(n, arcs_i) if c.isdisjoint(up_ops)]
    if not ks:
        return True
    # Check transversal existence using the restricted matching matroid oracle
    def dfs(idx, t_mask):
        if idx == len(ks):
            return True
        for v in ks[idx]:
            nm = t_mask | (1 << v)
            if covered_by_matching(n, edge_ops, nm):
                if dfs(idx + 1, nm):
                    return True
        return False

    return dfs(0, 0)


def check_matching_matroid_axiom(n, edges):
    """Verify M(G_M) satisfies hereditary + augmentation axioms directly."""
    ind = set()
    for mask in range(1 << n):
        if covered_by_matching(n, edges, mask):
            ind.add(mask)
    assert 0 in ind
    for s in ind:
        for k in range(n):
            if (s >> k) & 1:
                assert (s ^ (1 << k)) in ind
    for s1 in ind:
        c1 = s1.bit_count()
        for s2 in ind:
            if s2.bit_count() > c1:
                diff = s2 & ~s1
                ok = False
                while diff:
                    b = diff & -diff
                    diff ^= b
                    if (s1 | b) in ind:
                        ok = True
                        break
                assert ok, f"Augmentation failed n={n} edges={edges} s1={s1} s2={s2}"


def verify_theorem3():
    checked = 0
    rng = random.Random(20261226)

    # Check matching matroid axioms on all graphs with n=4 (64 graphs)
    all_e4 = list(itertools.combinations(range(4), 2))
    for em in range(1 << len(all_e4)):
        edges = [all_e4[k] for k in range(len(all_e4)) if (em >> k) & 1]
        check_matching_matroid_axiom(4, edges)
    checked += 1 << len(all_e4)

    # Check {M, I, up} and {M, C, up} duality & oracle vs exact BFS
    for _ in range(400):
        n = rng.choice([3, 4, 5])
        all_e = list(itertools.combinations(range(n), 2))
        all_a = [(i, j) for i in range(n) for j in range(n) if i != j]
        edge_ops = [e for e in all_e if rng.randrange(4) == 0]
        arcs_i = [a for a in all_a if rng.randrange(5) == 0]
        up_ops = {k for k in range(n) if rng.randrange(5) == 0}

        ops_mi = (
            [make_op(i, j, G_M) for i, j in edge_ops]
            + [make_op(i, j, G_I) for i, j in arcs_i]
            + [make_loop_op(k) for k in up_ops]
        )
        target = (1 << n) - 1
        reach_mi, _ = bfs_reachable([0], target, ops_mi)
        oracle_mi = thm3_oracle_mi(n, edge_ops, arcs_i, up_ops)
        assert reach_mi == oracle_mi, f"MI mismatch n={n} E={edge_ops} I={arcs_i} U={up_ops}"

        # Dual {M, C, up} with C_{j,i} for each I_{i,j}
        arcs_c = [(j, i) for i, j in arcs_i]
        ops_mc = (
            [make_op(i, j, G_M) for i, j in edge_ops]
            + [make_op(i, j, G_C) for i, j in arcs_c]
            + [make_loop_op(k) for k in up_ops]
        )
        reach_mc, _ = bfs_reachable([0], target, ops_mc)
        assert reach_mc == reach_mi, f"MC duality mismatch n={n} E={edge_ops} C={arcs_c} U={up_ops}"
        checked += 2

    # Specific tricky case: odd n, multiple source SCCs sharing M-edges (P_3 obstruction)
    assert thm3_oracle_mi(3, [(0, 1), (1, 2)], [], set()) is False
    reach_p3, _ = bfs_reachable([0], 7, [make_op(0, 1, G_M), make_op(1, 2, G_M)])
    assert reach_p3 is False
    # Add I_{0,2}: source SCCs are {0}, {1} -> matched by {0,1}!
    assert thm3_oracle_mi(3, [(0, 1), (1, 2)], [(0, 2)], set()) is True
    reach_p3i, _ = bfs_reachable([0], 7, [make_op(0, 1, G_M), make_op(1, 2, G_M), make_op(0, 2, G_I)])
    assert reach_p3i is True
    # Check matroid augmentation example: S1={0,1}, S2={2,3,4}, M={{0,2},{1,3},{2,3},{4,0}}
    check_matching_matroid_axiom(5, [(0, 2), (1, 3), (2, 3), (4, 0)])
    # Also check exact 2-pattern tables for C<->I complement reversal
    for a in (0, 1):
        for b in (0, 1):
            c, d = G_C[(a, b)]
            if (c, d) != (a, b):
                assert G_I[(1 - d, 1 - c)] == (1 - b, 1 - a)
            c2, d2 = G_M[(a, b)]
            if (c2, d2) != (a, b):
                assert G_M[(1 - c2, 1 - d2)] == (1 - a, 1 - b)
    checked += 5
    print(f"THEOREM3_OK checks={checked}")


def main():
    ast_self_check(__file__)
    verify_theorem1()
    verify_theorem2()
    verify_theorem3()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
