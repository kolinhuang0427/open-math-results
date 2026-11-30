#!/usr/bin/env python3
"""Exact zero-float verification script for targets/hell-1608.03368-digraph-semilattice/PROOF.md.

Verifies all 5 suites using strictly integer / exact discrete arithmetic (zero floats, zero truediv):
  Suite 1 (Lemma 1): 3-SAT -> Distinct-Variable NAE-3SAT reduction (exact truth-table equivalence).
  Suite 2 (Lemmas 2-3 & Theorem 1 <=): Digraph D(Phi) construction, graph invariants, core T_3,
          and exhaustive verification of the height-5 rooted-tree LCA semilattice polymorphism.
  Suite 3 (Lemma 2 exhaustive & Theorem 1 =>): Exhaustive semilattice backtracking on small
          structures H vs D(H), plus direct exact refutation of every semilattice on D(Phi_UNSAT).
  Suite 4 (Corollary 1): Higher-arity padding (r = 3, 4) exact semilattice equivalence.
  Suite 5 (Proposition 1): Exact PROP fixed-point and all 30 singleton-consistency checks on the
          SAC-invariant table M for the 36-vertex, 93-arc unsatisfiable DAG D(Phi_UNSAT).
"""

from collections import deque
import random
import sys


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 (3-SAT -> Distinct-Variable NAE-3SAT)
# ---------------------------------------------------------------------------

PHI_UNSAT = (
    3,
    [
        ((0, True), (1, True), (2, True)),
        ((0, False), (1, True), (2, True)),
        ((0, True), (1, False), (2, True)),
        ((0, True), (1, True), (2, False)),
    ],
)

PHI_SAT = (3, [((0, True), (1, True), (2, True))])


def reduce_3sat_to_distinct_nae3sat(n_vars, clauses_3sat):
    """Exact implementation of Lemma 1."""
    simplified = []
    for cl in clauses_3sat:
        seen = {}
        taut = False
        dedup = []
        for vi, pos in cl:
            if vi in seen:
                if seen[vi] != pos:
                    taut = True
                    break
            else:
                seen[vi] = pos
                dedup.append((vi, pos))
        if taut:
            continue
        if len(dedup) == 0:
            return PHI_UNSAT
        simplified.append(dedup)

    if len(simplified) == 0:
        return PHI_SAT

    next_var = n_vars
    s_var = next_var
    next_var += 1

    nae_clauses = []
    for cl in simplified:
        r = len(cl)
        if r == 1:
            l1 = cl[0]
            a_v, b_v, c_v = next_var, next_var + 1, next_var + 2
            next_var += 3
            nae_clauses.append((l1, (s_var, True), (a_v, True)))
            nae_clauses.append((l1, (s_var, True), (b_v, True)))
            nae_clauses.append((l1, (s_var, True), (c_v, True)))
            nae_clauses.append(((a_v, True), (b_v, True), (c_v, True)))
        elif r == 2:
            nae_clauses.append((cl[0], cl[1], (s_var, True)))
        elif r == 3:
            w_v = next_var
            next_var += 1
            nae_clauses.append((cl[0], cl[1], (w_v, True)))
            nae_clauses.append(((w_v, False), cl[2], (s_var, True)))
        else:
            raise AssertionError("Expected <= 3 literals per clause")

    return next_var, nae_clauses


def is_3sat_satisfiable(n_vars, clauses):
    for mask in range(1 << n_vars):
        ok = True
        for cl in clauses:
            sat_cl = False
            for vi, pos in cl:
                val = (mask >> vi) & 1
                if (val == 1 and pos) or (val == 0 and not pos):
                    sat_cl = True
                    break
            if not sat_cl:
                ok = False
                break
        if ok:
            return True
    return False


def find_nae_assignment(n_vars, nae_clauses):
    """Exact backtracking solver for NAE-3SAT (guaranteed exact, handles up to ~20 vars fast)."""
    adj_cl = [[] for _ in range(n_vars)]
    for ci, cl in enumerate(nae_clauses):
        for vi, _ in cl:
            adj_cl[vi].append(ci)

    assign = [-1] * n_vars

    def eval_lit(vi, pos):
        v = assign[vi]
        if v == -1:
            return -1
        return v if pos else (1 - v)

    def backtrack(idx):
        if idx == n_vars:
            return tuple(assign)
        for val in (0, 1):
            assign[idx] = val
            ok = True
            for ci in adj_cl[idx]:
                l0, l1, l2 = nae_clauses[ci]
                v0 = eval_lit(l0[0], l0[1])
                v1 = eval_lit(l1[0], l1[1])
                v2 = eval_lit(l2[0], l2[1])
                if v0 != -1 and v1 != -1 and v2 != -1:
                    if v0 == v1 and v1 == v2:
                        ok = False
                        break
            if ok:
                res = backtrack(idx + 1)
                if res is not None:
                    return res
        assign[idx] = -1
        return None

    return backtrack(0)


def suite_1_lemma1():
    # Edge cases: empty clause, tautology, duplicate literals, 1/2/3-literal clauses
    edge_cases = [
        (2, []),
        (2, [[]]),
        (2, [[(0, True), (0, False)]]),
        (2, [[(0, True), (0, True)], [(0, False)]]),
        (2, [[(0, True)], [(1, False)]]),
        (2, [[(0, True), (1, True)], [(0, False), (1, False)]]),
        (3, [[(0, True), (1, True), (2, True)], [(0, False)], [(1, False)], [(2, False)]]),
        (3, [[(0, True), (0, True), (1, False)], [(1, True), (2, True), (2, True)], [(0, False), (2, False)]]),
    ]
    rng = random.Random(160803368)
    for _ in range(200):
        nv = rng.choice([2, 3, 4])
        nc = rng.randint(1, 7)
        cls = []
        for _c in range(nc):
            r = rng.choice([1, 2, 3, 3, 3])
            cl = [(rng.randrange(nv), rng.choice([True, False])) for _ in range(r)]
            cls.append(cl)
        edge_cases.append((nv, cls))

    n_sat = 0
    n_unsat = 0
    for nv, cls in edge_cases:
        s3 = is_3sat_satisfiable(nv, cls)
        nv_nae, nae_cls = reduce_3sat_to_distinct_nae3sat(nv, cls)
        assert nv_nae >= 3 and len(nae_cls) >= 1
        for cl in nae_cls:
            assert len(cl) == 3
            vs = [vi for vi, _ in cl]
            assert len(set(vs)) == 3, f"Non-distinct vars in clause {cl}"
            for vi in vs:
                assert 0 <= vi < nv_nae
        tau = find_nae_assignment(nv_nae, nae_cls)
        s_nae = tau is not None
        assert s3 == s_nae, f"Mismatch 3SAT={s3} vs NAE={s_nae} on {nv}, {cls}"
        if s3:
            n_sat += 1
        else:
            n_unsat += 1

    assert n_sat > 0 and n_unsat > 0
    print(f"Suite 1 PASS: {len(edge_cases)} 3-SAT instances ({n_sat} SAT, {n_unsat} UNSAT) exact match.")


# ---------------------------------------------------------------------------
# Digraph D(Phi) construction & rooted-tree LCA polymorphism (Lemmas 2-3, Thm 1)
# ---------------------------------------------------------------------------

def build_digraph_from_nae(n_vars, clauses):
    """Build D(Phi) = D(H(Phi)) from Distinct-Variable NAE-3SAT instance."""
    m = len(clauses)
    idx = {}
    cur = 0

    def add_v(name):
        nonlocal cur
        idx[name] = cur
        cur += 1
        return idx[name]

    botV = add_v("botV")
    P = [add_v(f"p{i}") for i in range(n_vars)]
    Q = [add_v(f"q{i}") for i in range(n_vars)]
    botC = add_v("botC")
    X = [add_v(f"x{j}") for j in range(m)]
    Y = [add_v(f"y{j}") for j in range(m)]
    Z = [add_v(f"z{j}") for j in range(m)]
    L_verts = [botV] + P + Q
    W_verts = [botC] + X + Y + Z
    A_verts = L_verts + W_verts

    bstar = add_v("bstar")
    Uvar = [add_v(f"uv{i}") for i in range(n_vars)]
    Uc = [[add_v(f"uc{j}_{t}") for t in range(3)] for j in range(m)]

    edges = set()
    for w in W_verts:
        edges.add((botV, w))
    for u in L_verts:
        edges.add((u, botC))
    for j, cl in enumerate(clauses):
        pairs = ((X[j], Y[j]), (Y[j], Z[j]), (Z[j], X[j]))
        seen_vars = set()
        for (vi, pos), (c_v, d_v) in zip(cl, pairs):
            assert vi not in seen_vars
            seen_vars.add(vi)
            if pos:
                edges.add((P[vi], c_v))
                edges.add((Q[vi], d_v))
            else:
                edges.add((P[vi], d_v))
                edges.add((Q[vi], c_v))

    for a in A_verts:
        edges.add((a, bstar))
    for i in range(n_vars):
        edges.add((P[i], Uvar[i]))
        edges.add((Q[i], Uvar[i]))
    for j in range(m):
        edges.add((X[j], Uc[j][0]))
        edges.add((Y[j], Uc[j][0]))
        edges.add((Y[j], Uc[j][1]))
        edges.add((Z[j], Uc[j][1]))
        edges.add((Z[j], Uc[j][2]))
        edges.add((X[j], Uc[j][2]))

    meta = {
        "n_vars": n_vars,
        "m_clauses": m,
        "botV": botV,
        "botC": botC,
        "bstar": bstar,
        "P": P,
        "Q": Q,
        "X": X,
        "Y": Y,
        "Z": Z,
        "L": L_verts,
        "W": W_verts,
        "A": A_verts,
        "Uvar": Uvar,
        "Uc": Uc,
    }
    return cur, sorted(edges), idx, meta


def check_graph_invariants(n, edges, meta):
    """Verify exact vertex/arc counts, irreflexivity, connectedness, DAG depth = 2, core T_3."""
    nv = meta["n_vars"]
    mc = meta["m_clauses"]
    assert n == 3 * nv + 6 * mc + 3
    assert len(edges) == 6 * nv + 18 * mc + 3

    edge_set = set(edges)
    # Irreflexive
    for u, v in edges:
        assert u != v, f"Loop found at {u}"

    # Connected (undirected BFS from 0)
    undir = [[] for _ in range(n)]
    out_adj = [[] for _ in range(n)]
    in_deg = [0] * n
    for u, v in edges:
        undir[u].append(v)
        undir[v].append(u)
        out_adj[u].append(v)
        in_deg[v] += 1
    vis = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for w in undir[u]:
            if w not in vis:
                vis.add(w)
                q.append(w)
    assert len(vis) == n, "Digraph is not connected"

    # DAG & exact longest directed path length = 2
    in_deg_copy = list(in_deg)
    q = deque(i for i in range(n) if in_deg_copy[i] == 0)
    topo = []
    dp = [0] * n
    while q:
        u = q.popleft()
        topo.append(u)
        for v in out_adj[u]:
            if dp[u] + 1 > dp[v]:
                dp[v] = dp[u] + 1
            in_deg_copy[v] -= 1
            if in_deg_copy[v] == 0:
                q.append(v)
    assert len(topo) == n, "Digraph has a directed cycle"
    assert max(dp) == 2, f"Expected longest directed path length 2, got {max(dp)}"

    # Retraction onto T_3 = {botV, botC, bstar}
    botV, botC, bstar = meta["botV"], meta["botC"], meta["bstar"]
    L_set, W_set = set(meta["L"]), set(meta["W"])
    rho = {}
    for v in range(n):
        if v in L_set:
            rho[v] = botV
        elif v in W_set:
            rho[v] = botC
        else:
            rho[v] = bstar
    assert rho[botV] == botV and rho[botC] == botC and rho[bstar] == bstar
    for u, v in edges:
        assert (rho[u], rho[v]) in edge_set
    core_arcs = {(u, v) for u in (botV, botC, bstar) for v in (botV, botC, bstar) if (u, v) in edge_set}
    assert core_arcs == {(botV, botC), (botV, bstar), (botC, bstar)}


def build_tree_and_lca(n, clauses, tau, meta):
    """Build exact rooted tree T (height 5) and its LCA table f[u][v]."""
    botV, botC, bstar = meta["botV"], meta["botC"], meta["bstar"]
    P, Q = meta["P"], meta["Q"]
    X, Y, Z = meta["X"], meta["Y"], meta["Z"]
    Uvar, Uc = meta["Uvar"], meta["Uc"]

    parent = {bstar: None}
    parent[botV] = bstar
    for u in Uvar:
        parent[u] = bstar
    for triple in Uc:
        for c in triple:
            parent[c] = bstar

    for i in range(meta["n_vars"]):
        if tau[i] == 1:
            parent[P[i]] = botV
            parent[Q[i]] = P[i]
        else:
            parent[Q[i]] = botV
            parent[P[i]] = Q[i]

    parent[botC] = botV
    for j, cl in enumerate(clauses):
        vals = [tau[vi] if pos else (1 - tau[vi]) for vi, pos in cl]
        assert not (vals[0] == vals[1] and vals[1] == vals[2])
        lt = set()
        lt.add((X[j], Y[j]) if vals[0] == 1 else (Y[j], X[j]))
        lt.add((Y[j], Z[j]) if vals[1] == 1 else (Z[j], Y[j]))
        lt.add((Z[j], X[j]) if vals[2] == 1 else (X[j], Z[j]))
        ordered = sorted(
            (X[j], Y[j], Z[j]),
            key=lambda v: sum(1 for u in (X[j], Y[j], Z[j]) if (u, v) in lt),
        )
        assert (ordered[0], ordered[1]) in lt and (ordered[1], ordered[2]) in lt and (ordered[0], ordered[2]) in lt
        parent[ordered[0]] = botC
        parent[ordered[1]] = ordered[0]
        parent[ordered[2]] = ordered[1]

    assert len(parent) == n
    # Compute root paths and tree height
    paths = []
    max_depth = 0
    for v in range(n):
        p = []
        cur = v
        while cur is not None:
            p.append(cur)
            cur = parent[cur]
        p.reverse()
        assert p[0] == bstar
        if len(p) - 1 > max_depth:
            max_depth = len(p) - 1
        paths.append(p)
    assert max_depth == 5, f"Expected tree height 5, got {max_depth}"

    f = [[0] * n for _ in range(n)]
    for u in range(n):
        pu = paths[u]
        for v in range(n):
            pv = paths[v]
            k = 0
            lim = len(pu) if len(pu) < len(pv) else len(pv)
            while k < lim and pu[k] == pv[k]:
                k += 1
            f[u][v] = pu[k - 1]
    return f


def verify_sl_exhaustive(n, edges, f):
    """Exhaustively check all 4 semilattice polymorphism axioms."""
    for i in range(n):
        assert f[i][i] == i
        for j in range(n):
            assert f[i][j] == f[j][i]
    for i in range(n):
        fi = f[i]
        for j in range(n):
            fij = fi[j]
            ffij = f[fij]
            fj = f[j]
            for k in range(n):
                assert ffij[k] == fi[fj[k]]
    edge_set = set(edges)
    for u1, v1 in edges:
        fu1 = f[u1]
        fv1 = f[v1]
        for u2, v2 in edges:
            assert (fu1[u2], fv1[v2]) in edge_set


def suite_2_sat_instances():
    fano_minus_1 = (
        7,
        [
            ((0, True), (1, True), (3, True)),
            ((1, True), (2, True), (4, True)),
            ((2, True), (3, True), (5, True)),
            ((3, True), (4, True), (6, True)),
            ((4, True), (5, True), (0, True)),
            ((5, True), (6, True), (1, True)),
        ],
    )
    sat_instances = [
        ("n3_m1", 3, [((0, True), (1, True), (2, True))], (0, 0, 1)),
        (
            "n3_m3",
            3,
            [
                ((0, True), (1, True), (2, True)),
                ((0, False), (1, True), (2, True)),
                ((0, True), (1, False), (2, True)),
            ],
            (0, 0, 1),
        ),
        (
            "n4_m5",
            4,
            [
                ((0, True), (1, True), (2, True)),
                ((1, False), (2, True), (3, True)),
                ((0, True), (2, False), (3, False)),
                ((0, False), (1, False), (3, True)),
                ((0, True), (1, True), (3, False)),
            ],
            (0, 0, 1, 0),
        ),
        (
            "n5_m6",
            5,
            [
                ((0, True), (1, False), (2, True)),
                ((1, True), (2, False), (3, True)),
                ((2, True), (3, False), (4, True)),
                ((3, True), (4, False), (0, True)),
                ((4, True), (0, False), (1, True)),
                ((0, True), (2, True), (4, False)),
            ],
            (0, 0, 0, 0, 0),
        ),
        ("fano_minus_1_n7_m6", fano_minus_1[0], fano_minus_1[1], (0, 0, 0, 1, 1, 1, 0)),
    ]
    for name, nv, cls, tau in sat_instances:
        n, edges, _, meta = build_digraph_from_nae(nv, cls)
        check_graph_invariants(n, edges, meta)
        f = build_tree_and_lca(n, cls, tau, meta)
        verify_sl_exhaustive(n, edges, f)
    print(f"Suite 2 PASS: {len(sat_instances)} SAT digraphs (up to n=60, m=153) exhaustively verified.")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 2 exhaustive check + direct exact refutation of D(Phi_UNSAT)
# ---------------------------------------------------------------------------

def has_sl_backtrack(n, relations):
    """Exact backtracking solver deciding if relational structure (range(n), relations) has a SL polymorphism.
    Each relation is (arity, set_of_tuples). Used on small structures (n <= 7).
    """
    full = (1 << n) - 1
    dom = [[full] * n for _ in range(n)]
    for i in range(n):
        dom[i][i] = 1 << i

    # Pre-restrict domains via unary relations
    for arity, rel in relations:
        if arity == 1:
            mask = 0
            for (a,) in rel:
                mask |= 1 << a
            for (a,) in rel:
                for (b,) in rel:
                    if a != b:
                        dom[a][b] &= mask
                        if dom[a][b] == 0:
                            return False

    rel_lists = [(arity, list(rel), set(rel)) for arity, rel in relations]
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    f = [[-1] * n for _ in range(n)]
    for i in range(n):
        f[i][i] = i

    def partial_ok(i, j, v):
        # Check associativity on all triples involving (i, j) whose values are assigned
        # Check f(f(a,b), c) == f(a, f(b,c)) whenever all 4 lookups are defined
        for a in range(n):
            for b in range(n):
                fab = f[a][b]
                if fab == -1:
                    continue
                for c in range(n):
                    fbc = f[b][c]
                    if fbc == -1:
                        continue
                    lhs = f[fab][c]
                    rhs = f[a][fbc]
                    if lhs != -1 and rhs != -1 and lhs != rhs:
                        return False
        # Check all relations on all pairs of tuples whose coordinate meets are defined
        for arity, rlist, rset in rel_lists:
            if arity == 1:
                continue
            for t1 in rlist:
                for t2 in rlist:
                    out = []
                    defined = True
                    for d in range(arity):
                        val = f[t1[d]][t2[d]]
                        if val == -1:
                            defined = False
                            break
                        out.append(val)
                    if defined and tuple(out) not in rset:
                        return False
        return True

    def bt(p_idx):
        if p_idx == len(pairs):
            return True
        i, j = pairs[p_idx]
        mask = dom[i][j]
        while mask:
            bit = mask & -mask
            v = bit.bit_length() - 1
            f[i][j] = f[j][i] = v
            if partial_ok(i, j, v):
                if bt(p_idx + 1):
                    return True
            f[i][j] = f[j][i] = -1
            mask ^= bit
        return False

    return bt(0)


def build_lemma2_digraph(n_A, R_edges, unary_list):
    k = len(unary_list)
    n = n_A + k + 1
    bstar = n_A
    edges = set(R_edges)
    for a in range(n_A):
        edges.add((a, bstar))
    for r, u_set in enumerate(unary_list):
        br = n_A + 1 + r
        for a in u_set:
            edges.add((a, br))
    return n, sorted(edges)


def suite_3_lemma2_and_unsat():
    # 3a. Exhaustive Lemma 2 verification on small YES and NO structures (|V(D(H))| <= 7)
    small_cases = [
        # (n_A, R_edges, unary_list, expected)
        # Directed 3-cycle (no SL) + 1 unary
        (3, [(0, 1), (1, 2), (2, 0)], [{0, 1}], False),
        # Reflexive 3-cycle C_3^* (no SL) + 1 unary
        (3, [(0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (2, 0)], [{0, 1}], False),
        # P3 (0->1->2) with unary {0,2} (YES: 0<1<2)
        (3, [(0, 1), (1, 2)], [{0, 2}], True),
        # P4+shortcut (0->1->2->3, 0->3): NO SL
        (4, [(0, 1), (1, 2), (2, 3), (0, 3)], [{1, 2}], False),
        # Repaired P4+shortcut #4 on 5 vertices with unary {2,3} (forbids repair 1 -> NO!)
        (5, [(0, 1), (0, 2), (0, 4), (1, 4), (2, 3), (3, 4)], [{2, 3}], False),
        # Same repaired P4+shortcut #4 on 5 vertices with unary {1,2,3} (allows f(2,3)=1 -> YES!)
        (5, [(0, 1), (0, 2), (0, 4), (1, 4), (2, 3), (3, 4)], [{1, 2, 3}], True),
        # 2-matching + triangle incompatibility on 4 vertices? 0->2, 1->3 with {0,1},{2,3} -> YES
        (4, [(0, 2), (1, 3)], [{0, 1}, {2, 3}], True),
    ]
    for idx_c, (n_A, R_edges, unary_list, expected) in enumerate(small_cases):
        rels_H = [(2, R_edges)] + [(1, [(a,) for a in u_set]) for u_set in unary_list]
        ok_H = has_sl_backtrack(n_A, rels_H)
        n_D, edges_D = build_lemma2_digraph(n_A, R_edges, unary_list)
        ok_D = has_sl_backtrack(n_D, [(2, edges_D)])
        assert ok_H == expected and ok_D == expected, (
            f"Lemma 2 mismatch case {idx_c}: ok_H={ok_H}, ok_D={ok_D}, expected={expected}"
        )

    # 3b. Direct exact refutation of ANY semilattice polymorphism on D(Phi_UNSAT) (n=36, m=93)
    nv, cls = PHI_UNSAT
    n, edges, _, meta = build_digraph_from_nae(nv, cls)
    check_graph_invariants(n, edges, meta)
    assert n == 36 and len(edges) == 93

    edge_set = set(edges)
    in_nbr = [set() for _ in range(n)]
    for u, v in edges:
        in_nbr[v].add(u)

    P, Q = meta["P"], meta["Q"]
    X, Y, Z = meta["X"], meta["Y"], meta["Z"]
    Uvar, Uc = meta["Uvar"], meta["Uc"]

    # Step 1: Verify exact in-neighborhoods forcing conservativity on {p_i, q_i} and {c_{j,t}, d_{j,t}}
    for i in range(nv):
        assert in_nbr[Uvar[i]] == {P[i], Q[i]}
    for j in range(len(cls)):
        assert in_nbr[Uc[j][0]] == {X[j], Y[j]}
        assert in_nbr[Uc[j][1]] == {Y[j], Z[j]}
        assert in_nbr[Uc[j][2]] == {Z[j], X[j]}

    # Step 2: Verify exact matching restrictions between {p_i, q_i} and {c_{j,t}, d_{j,t}}
    for j, cl in enumerate(cls):
        pairs = ((X[j], Y[j]), (Y[j], Z[j]), (Z[j], X[j]))
        for (vi, pos), (c_v, d_v) in zip(cl, pairs):
            sub = {(u, w) for u in (P[vi], Q[vi]) for w in (c_v, d_v) if (u, w) in edge_set}
            expected_sub = {(P[vi], c_v), (Q[vi], d_v)} if pos else {(P[vi], d_v), (Q[vi], c_v)}
            assert sub == expected_sub

    # Step 3: Exhaustively verify all 2^3 = 8 choices of (f(p_0,q_0), f(p_1,q_1), f(p_2,q_2))
    # produce a forced associativity contradiction in at least one clause triangle {x_j, y_j, z_j}.
    for mask in range(1 << nv):
        fpq = [P[i] if ((mask >> i) & 1) else Q[i] for i in range(nv)]
        contradicted = False
        for j, cl in enumerate(cls):
            pairs = ((X[j], Y[j]), (Y[j], Z[j]), (Z[j], X[j]))
            forced = {}
            for (vi, pos), (c_v, d_v) in zip(cl, pairs):
                # Homomorphism forces (fpq[vi], f(c_v, d_v)) in matching
                cands = [w for w in (c_v, d_v) if (fpq[vi], w) in edge_set]
                assert len(cands) == 1
                forced[(c_v, d_v)] = forced[(d_v, c_v)] = cands[0]
            # Evaluate both sides of associativity f(f(x, y), z) vs f(x, f(y, z))
            xj, yj, zj = X[j], Y[j], Z[j]
            fxy = forced[(xj, yj)]
            fyz = forced[(yj, zj)]
            lhs = zj if fxy == zj else forced[(fxy, zj)]
            rhs = xj if fyz == xj else forced[(xj, fyz)]
            if lhs != rhs:
                contradicted = True
                break
        assert contradicted, f"No associativity contradiction for mask={mask}"

    print(
        f"Suite 3 PASS: {len(small_cases)} exhaustive Lemma 2 structures matched + "
        f"all 8/8 cases on D(Phi_UNSAT) (n=36, m=93) refuted by exact associativity."
    )


# ---------------------------------------------------------------------------
# Suite 4: Corollary 1 (Higher-arity padding r = 3, 4)
# ---------------------------------------------------------------------------

def suite_4_corollary1():
    digraphs = [
        (3, [(0, 1), (1, 2)], True),                       # P3 (YES)
        (3, [(0, 1), (1, 2), (2, 0)], False),              # C3 (NO)
        (3, [(0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (2, 0)], False),  # C3^* (NO)
        (4, [(0, 1), (1, 2), (2, 3), (0, 3)], False),      # P4+shortcut (NO)
        (4, [(0, 1), (1, 2), (2, 3)], True),               # P4 (YES)
    ]
    checked = 0
    for n, edges, expected in digraphs:
        ok_d = has_sl_backtrack(n, [(2, edges)])
        assert ok_d == expected
        for r in (3, 4):
            padded = [tuple([a] * (r - 2) + [u, v]) for a in range(n) for (u, v) in edges]
            ok_r = has_sl_backtrack(n, [(r, padded)])
            assert ok_r == expected, f"Padding mismatch n={n}, r={r}"
            checked += 1
    print(f"Suite 4 PASS: {checked} higher-arity padded structures (r=3,4) exact match.")


# ---------------------------------------------------------------------------
# Suite 5: Proposition 1 (SAC invariant M on 36-vertex D(Phi_UNSAT))
# ---------------------------------------------------------------------------

def propagate(n, edges, adj, in_adj, dom):
    changed = True
    while changed:
        changed = False
        for idx1, (u1, v1) in enumerate(edges):
            for idx2 in range(idx1, len(edges)):
                u2, v2 = edges[idx2]
                lu, lv = dom[u1][u2], dom[v1][v2]
                if (u1 == v1 and u2 == v2) or (u1 == v2 and u2 == v1):
                    nlu = 0
                    t = lu
                    while t:
                        b = t & -t
                        x = b.bit_length() - 1
                        if (adj[x] >> x) & 1:
                            nlu |= b
                        t ^= b
                    if nlu == 0:
                        return False
                    if nlu != lu:
                        dom[u1][u2] = dom[u2][u1] = nlu
                        changed = True
                    continue
                nlu = 0
                t = lu
                while t:
                    b = t & -t
                    if adj[b.bit_length() - 1] & lv:
                        nlu |= b
                    t ^= b
                if nlu == 0:
                    return False
                nlv = 0
                t = lv
                while t:
                    b = t & -t
                    if in_adj[b.bit_length() - 1] & nlu:
                        nlv |= b
                    t ^= b
                if nlv == 0:
                    return False
                if nlu != lu or nlv != lv:
                    dom[u1][u2] = dom[u2][u1] = nlu
                    dom[v1][v2] = dom[v2][v1] = nlv
                    changed = True

        for i in range(n):
            di = dom[i]
            for j in range(n):
                lij = di[j]
                dj = dom[j]
                for k in range(i, n):
                    if i == j and j == k:
                        continue
                    ljk = dj[k]
                    lhs = 0
                    t = lij
                    while t:
                        b = t & -t
                        lhs |= dom[b.bit_length() - 1][k]
                        t ^= b
                    rhs = 0
                    t = ljk
                    while t:
                        b = t & -t
                        rhs |= di[b.bit_length() - 1]
                        t ^= b
                    inter = lhs & rhs
                    if inter == 0:
                        return False
                    nlij = 0
                    t = lij
                    while t:
                        b = t & -t
                        if dom[b.bit_length() - 1][k] & inter:
                            nlij |= b
                        t ^= b
                    nljk = 0
                    t = ljk
                    while t:
                        b = t & -t
                        if di[b.bit_length() - 1] & inter:
                            nljk |= b
                        t ^= b
                    if nlij == 0 or nljk == 0:
                        return False
                    if nlij != lij:
                        dom[i][j] = dom[j][i] = nlij
                        lij = nlij
                        changed = True
                    if nljk != ljk:
                        dom[j][k] = dom[k][j] = nljk
                        ljk = nljk
                        changed = True
                    if (nlij & (nlij - 1)) == 0 and (nljk & (nljk - 1)) == 0:
                        a = nlij.bit_length() - 1
                        b = nljk.bit_length() - 1
                        ak = dom[a][k] & dom[i][b]
                        if ak == 0:
                            return False
                        if ak != dom[a][k]:
                            dom[a][k] = dom[k][a] = ak
                            changed = True
                        if ak != dom[i][b]:
                            dom[i][b] = dom[b][i] = ak
                            changed = True
    return True


def suite_5_sac_invariant():
    nv, cls = PHI_UNSAT
    n, edges, _, meta = build_digraph_from_nae(nv, cls)
    adj = [0] * n
    in_adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        in_adj[v] |= 1 << u

    botV, botC, bstar = meta["botV"], meta["botC"], meta["bstar"]
    L_set = set(meta["L"])
    W_set = set(meta["W"])
    A_set = set(meta["A"])
    var_of = {}
    for i in range(nv):
        var_of[meta["P"][i]] = i
        var_of[meta["Q"][i]] = i
    cl_of = {}
    for j in range(len(cls)):
        cl_of[meta["X"][j]] = j
        cl_of[meta["Y"][j]] = j
        cl_of[meta["Z"][j]] = j

    M = [[0] * n for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if u == v:
                M[u][v] = 1 << u
            elif u not in A_set or v not in A_set:
                M[u][v] = 1 << bstar
            elif u in L_set and v in L_set:
                if u != botV and v != botV and var_of[u] == var_of[v]:
                    M[u][v] = (1 << u) | (1 << v)
                else:
                    M[u][v] = 1 << botV
            elif u in W_set and v in W_set:
                if u != botC and v != botC and cl_of[u] == cl_of[v]:
                    M[u][v] = (1 << u) | (1 << v)
                else:
                    M[u][v] = 1 << botC
            else:
                M[u][v] = 1 << botV

    # Check M is an exact PROP fixed point
    M_test = [row[:] for row in M]
    assert propagate(n, edges, adj, in_adj, M_test)
    assert M_test == M, "M was not an exact fixed point of PROP"

    # Check every singleton restriction on all non-singleton pairs survives PROP
    non_singleton_pairs = 0
    singleton_tests = 0
    for i in range(n):
        for j in range(i + 1, n):
            mask = M[i][j]
            if mask & (mask - 1):
                non_singleton_pairs += 1
                t = mask
                while t:
                    b = t & -t
                    d2 = [row[:] for row in M]
                    d2[i][j] = d2[j][i] = b
                    assert propagate(n, edges, adj, in_adj, d2)
                    singleton_tests += 1
                    t ^= b

    assert non_singleton_pairs == 15 and singleton_tests == 30
    print(
        f"Suite 5 PASS: SAC-invariant M on D(Phi_UNSAT) (n=36, m=93) is exact PROP fixed point; "
        f"all {singleton_tests}/30 singleton restrictions pass PROP."
    )


def main():
    suite_1_lemma1()
    suite_2_sat_instances()
    suite_3_lemma2_and_unsat()
    suite_4_corollary1()
    suite_5_sac_invariant()
    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"FAIL: {exc}")
        sys.exit(1)
