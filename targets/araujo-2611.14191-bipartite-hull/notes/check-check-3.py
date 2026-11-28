#!/usr/bin/env python3
"""Independent zero-float verifier for targets/araujo-2611.14191-bipartite-hull."""

import itertools
from collections import deque


def build_dag_from_proof(clauses, n_vars):
    """
    Build D = (X disjoint Y, A) directly from PROOF.md L28-53.
    clauses: list of lists of (var_idx, side) with var_idx in 1..n_vars, side in ('T', 'F').
    Assumes preprocessed nonempty clauses where every (i, 'F') has 1 occ and (i, 'T') has 1 or 2 occs.
    """
    m = len(clauses)
    occ = {(i, s): [] for i in range(1, n_vars + 1) for s in ("T", "F")}
    for j, cl in enumerate(clauses, start=1):
        for i, s in cl:
            occ[(i, s)].append(j)

    for i in range(1, n_vars + 1):
        assert len(occ[(i, "F")]) == 1, f"occ({i}, F) = {occ[(i, 'F')]}"
        assert len(occ[(i, "T")]) in (1, 2), f"occ({i}, T) = {occ[(i, 'T')]}"

    X = set()
    Y = set()
    S_src = set()
    S_snk = set()
    edges = set()

    def add_x(v, is_src=False):
        assert v not in Y, f"Vertex {v} in both X and Y"
        X.add(v)
        if is_src:
            S_src.add(v)

    def add_y(v, is_snk=False):
        assert v not in X, f"Vertex {v} in both X and Y"
        Y.add(v)
        if is_snk:
            S_snk.add(v)

    def add_arc(u, v):
        edges.add((u, v))

    # Step 1: Variable gadgets
    for i in range(1, n_vars + 1):
        for s in ("T", "F"):
            add_x(f"src1_{i}_{s}", is_src=True)
            add_x(f"src2_{i}_{s}", is_src=True)
            add_y(f"snk0_{i}_{s}", is_snk=True)
            add_y(f"snk1_{i}_{s}", is_snk=True)
            add_y(f"snk2_{i}_{s}", is_snk=True)

            for name in ("d", "f1", "g", "b", "x"):
                add_y(f"{name}_{i}_{s}")
            for name in ("f", "e", "b1", "c", "x1"):
                add_x(f"{name}_{i}_{s}")

            internal = [
                (f"src1_{i}_{s}", f"d_{i}_{s}"),
                (f"d_{i}_{s}", f"f_{i}_{s}"),
                (f"f_{i}_{s}", f"snk1_{i}_{s}"),
                (f"f_{i}_{s}", f"f1_{i}_{s}"),
                (f"f1_{i}_{s}", f"e_{i}_{s}"),
                (f"e_{i}_{s}", f"snk2_{i}_{s}"),
                (f"d_{i}_{s}", f"c_{i}_{s}"),
                (f"c_{i}_{s}", f"snk1_{i}_{s}"),
                (f"src2_{i}_{s}", f"b_{i}_{s}"),
                (f"b_{i}_{s}", f"c_{i}_{s}"),
                (f"e_{i}_{s}", f"b_{i}_{s}"),
                (f"b_{i}_{s}", f"b1_{i}_{s}"),
                (f"b1_{i}_{s}", f"x_{i}_{s}"),
                (f"src2_{i}_{s}", f"x_{i}_{s}"),
                (f"x_{i}_{s}", f"x1_{i}_{s}"),
                (f"x1_{i}_{s}", f"snk0_{i}_{s}"),
            ]
            for u, v in internal:
                add_arc(u, v)

        # Cross-side bridges
        add_arc(f"f_{i}_T", f"g_{i}_T")
        add_arc(f"g_{i}_T", f"e_{i}_F")
        add_arc(f"f_{i}_F", f"g_{i}_F")
        add_arc(f"g_{i}_F", f"e_{i}_T")

        # Local blocking chords
        local_srcs = [f"src1_{i}_T", f"src2_{i}_T", f"src1_{i}_F", f"src2_{i}_F"]
        local_targets = [f"x_{i}_T", f"x_{i}_F", f"g_{i}_T", f"g_{i}_F", f"f1_{i}_T", f"f1_{i}_F"]
        for u in local_srcs:
            for v in local_targets:
                add_arc(u, v)

        all_var_sinks = [
            f"snk0_{i}_T", f"snk1_{i}_T", f"snk2_{i}_T",
            f"snk0_{i}_F", f"snk1_{i}_F", f"snk2_{i}_F",
        ]
        for s in ("T", "F"):
            for snk in all_var_sinks:
                if snk != f"snk2_{i}_{s}":
                    add_arc(f"e_{i}_{s}", snk)

    # Step 2: Clause gadgets
    for j in range(1, m + 1):
        add_x(f"z_{j}", is_src=True)
        add_y(f"cp_{j}")
        add_x(f"c_{j}")
        add_arc(f"z_{j}", f"cp_{j}")
        add_arc(f"cp_{j}", f"c_{j}")

    # Step 3: Literal-Clause couplings
    q2 = 0
    for i in range(1, n_vars + 1):
        for s in ("T", "F"):
            oc = occ[(i, s)]
            if len(oc) == 1:
                (j,) = oc
                add_arc(f"c_{j}", f"x_{i}_{s}")
            else:
                assert len(oc) == 2
                q2 += 1
                j_p, j_q = oc
                add_y(f"be1_{i}_{s}")
                add_y(f"al1_{i}_{s}")
                add_x(f"gam0_{i}_{s}")
                add_x(f"al2_{i}_{s}")
                add_y(f"gam_{i}_{s}", is_snk=True)
                arcs_2 = [
                    (f"c_{j_p}", f"x_{i}_{s}"),
                    (f"c_{j_q}", f"x_{i}_{s}"),
                    (f"c_{j_p}", f"snk0_{i}_{s}"),
                    (f"c_{j_q}", f"snk0_{i}_{s}"),
                    (f"c_{j_q}", f"be1_{i}_{s}"),
                    (f"be1_{i}_{s}", f"gam0_{i}_{s}"),
                    (f"gam0_{i}_{s}", f"gam_{i}_{s}"),
                    (f"z_{j_p}", f"be1_{i}_{s}"),
                    (f"c_{j_p}", f"al1_{i}_{s}"),
                    (f"al1_{i}_{s}", f"al2_{i}_{s}"),
                    (f"al2_{i}_{s}", f"be1_{i}_{s}"),
                    (f"c_{j_p}", f"gam_{i}_{s}"),
                    (f"al2_{i}_{s}", f"x_{i}_{s}"),
                ]
                for u, v in arcs_2:
                    add_arc(u, v)

    # Step 4: Global source-sink bipartite closure
    for u in S_src:
        for v in S_snk:
            add_arc(u, v)

    V = X | Y
    adj = {v: set() for v in V}
    radj = {v: set() for v in V}
    for u, v in edges:
        assert u in V and v in V
        adj[u].add(v)
        radj[v].add(u)

    return {
        "V": V,
        "X": X,
        "Y": Y,
        "S_src": S_src,
        "S_snk": S_snk,
        "B": S_src | S_snk,
        "edges": edges,
        "adj": adj,
        "radj": radj,
        "occ": occ,
        "q2": q2,
        "n": n_vars,
        "m": m,
    }


def verify_lemma1(G):
    V, X, Y = G["V"], G["X"], G["Y"]
    S_src, S_snk = G["S_src"], G["S_snk"]
    edges, adj, radj = G["edges"], G["adj"], G["radj"]
    n, m, q2 = G["n"], G["m"], G["q2"]

    assert X.isdisjoint(Y)
    assert len(S_src) == 4 * n + m
    assert len(S_snk) == 6 * n + q2
    assert len(G["B"]) == 10 * n + m + q2
    assert len(V) == 30 * n + 3 * m + 5 * q2

    # Bipartite orientation & no self-loops / 2-cycles
    for u, v in edges:
        assert u != v
        assert (u in X and v in Y) or (u in Y and v in X), f"Non-bipartite arc {(u, v)}"
        assert (v, u) not in edges, f"2-cycle {(u, v)}"

    # Exact sources, sinks, and white in/out degrees
    for v in V:
        if v in S_src:
            assert len(radj[v]) == 0 and len(adj[v]) >= len(S_snk) >= 1
        elif v in S_snk:
            assert len(adj[v]) == 0 and len(radj[v]) >= len(S_src) >= 1
        else:
            assert len(radj[v]) >= 1 and len(adj[v]) >= 1, f"Dead white {v}"

    # Weak connectivity
    start = next(iter(V))
    seen = {start}
    dq = deque([start])
    while dq:
        u = dq.popleft()
        for w in adj[u] | radj[u]:
            if w not in seen:
                seen.add(w)
                dq.append(w)
    assert seen == V, "Not weakly connected"

    # Verify explicit topological layer ordering from PROOF.md L59-61
    rank = {}
    for v in S_src:
        rank[v] = 0
    for i in range(1, n + 1):
        for s in ("T", "F"):
            rank[f"d_{i}_{s}"] = 1
            rank[f"f_{i}_{s}"] = 2
            rank[f"f1_{i}_{s}"] = 3
            rank[f"g_{i}_{s}"] = 3
            rank[f"e_{i}_{s}"] = 4
            rank[f"b_{i}_{s}"] = 5
            rank[f"c_{i}_{s}"] = 6
            rank[f"b1_{i}_{s}"] = 6
    for j in range(1, m + 1):
        rank[f"cp_{j}"] = 7
        rank[f"c_{j}"] = 8
    for i in range(1, n + 1):
        for s in ("T", "F"):
            if len(G["occ"][(i, s)]) == 2:
                rank[f"be1_{i}_{s}"] = 11
                rank[f"gam0_{i}_{s}"] = 12
                rank[f"al1_{i}_{s}"] = 9
                rank[f"al2_{i}_{s}"] = 10
            rank[f"x_{i}_{s}"] = 13
            rank[f"x1_{i}_{s}"] = 14
    for v in S_snk:
        rank[v] = 15

    assert set(rank.keys()) == V
    for u, v in edges:
        assert rank[u] < rank[v], f"Arc {(u, v)} violates topological order: {rank[u]} >= {rank[v]}"


def compute_all_minimal_paths(G):
    """
    Enumerate every minimal directed path (L268: no forward chord v_a -> v_b with a < b - 1)
    and verify on DAGs that minimal paths coincide with induced paths (no backward chord either).
    Returns dict {(u, v): set of internal vertices across all minimal u->v paths}.
    """
    V, adj = G["V"], G["adj"]
    internal_map = {}

    def dfs(u, curr, path):
        nonlocal path_count
        if len(path) >= 3:
            key = (u, curr)
            s = internal_map.get(key)
            if s is None:
                s = set()
                internal_map[key] = s
            s.update(path[1:-1])
            path_count += 1
            # Verify induced (no backward chords in DAG)
            for idx_a in range(len(path)):
                for idx_b in range(idx_a + 2, len(path)):
                    assert path[idx_a] not in adj[path[idx_b]], "Backward chord in DAG!"

        # Extend to nxt such that no earlier vertex path[:-1] has an arc to nxt
        earlier = path[:-1]
        for nxt in adj[curr]:
            blocked = False
            for prev_v in earlier:
                if nxt in adj[prev_v]:
                    blocked = True
                    break
            if not blocked:
                path.append(nxt)
                dfs(u, nxt, path)
                path.pop()

    path_count = 0
    for u in V:
        dfs(u, u, [u])
    return internal_map, path_count


def hull_closure(S, internal_map):
    """Compute ohullm(S) = ohullsm(S) using precomputed minimal-path intervals."""
    H = set(S)
    changed = True
    while changed:
        changed = False
        h_list = list(H)
        add = set()
        for a in h_list:
            for b in h_list:
                if a != b:
                    iv = internal_map.get((a, b))
                    if iv:
                        add.update(iv)
        new_nodes = add - H
        if new_nodes:
            H.update(new_nodes)
            changed = True
    return H


def is_convex(K, internal_map):
    """Check directly if K is monophonically convex: no minimal path with endpoints in K escapes K."""
    for a in K:
        for b in K:
            if a != b:
                iv = internal_map.get((a, b))
                if iv and not iv.issubset(K):
                    return False, (a, b, iv - K)
    return True, None


def verify_lemma2_and_paths(G, clauses, alpha, internal_map):
    """Check ohullm(S) == V(D) and verify every explicit chordless path listed in PROOF.md L72-80."""
    n = G["n"]
    adj = G["adj"]
    B = G["B"]
    S = set(B) | {f"d_{i}_{alpha[i]}" for i in range(1, n + 1)}
    assert len(S) == len(B) + n

    def assert_minimal_path(p):
        for idx in range(len(p) - 1):
            assert p[idx + 1] in adj[p[idx]], f"Missing arc {p[idx]} -> {p[idx + 1]}"
        for idx_a in range(len(p)):
            for idx_b in range(idx_a + 2, len(p)):
                assert p[idx_b] not in adj[p[idx_a]], f"Chord {p[idx_a]} -> {p[idx_b]} in {p}"

    for i in range(1, n + 1):
        s = alpha[i]
        sbar = "F" if s == "T" else "T"
        assert_minimal_path([f"d_{i}_{s}", f"f_{i}_{s}", f"snk1_{i}_{s}"])
        assert_minimal_path([f"d_{i}_{s}", f"c_{i}_{s}", f"snk1_{i}_{s}"])
        assert_minimal_path([f"f_{i}_{s}", f"f1_{i}_{s}", f"e_{i}_{s}", f"snk2_{i}_{s}"])
        assert_minimal_path([f"f_{i}_{s}", f"g_{i}_{s}", f"e_{i}_{sbar}", f"snk2_{i}_{sbar}"])
        assert_minimal_path([f"e_{i}_{s}", f"b_{i}_{s}", f"c_{i}_{s}"])
        assert_minimal_path([f"b_{i}_{s}", f"b1_{i}_{s}", f"x_{i}_{s}", f"x1_{i}_{s}", f"snk0_{i}_{s}"])

    for j, cl in enumerate(clauses, start=1):
        sat_lits = [(i, side) for (i, side) in cl if alpha[i] == side]
        assert sat_lits
        i_sat, s_sat = sat_lits[0]
        assert_minimal_path([f"z_{j}", f"cp_{j}", f"c_{j}", f"x_{i_sat}_{s_sat}"])

    for i in range(1, n + 1):
        s = alpha[i]
        sbar = "F" if s == "T" else "T"
        for side in (sbar, s):
            oc = G["occ"][(i, side)]
            if len(oc) == 1:
                if side == sbar:
                    (j,) = oc
                    assert_minimal_path([f"c_{j}", f"x_{i}_{side}", f"x1_{i}_{side}", f"snk0_{i}_{side}"])
            else:
                j_p, j_q = oc
                assert_minimal_path([f"c_{j_q}", f"be1_{i}_{side}", f"gam0_{i}_{side}", f"gam_{i}_{side}"])
                assert_minimal_path([f"c_{j_p}", f"al1_{i}_{side}", f"al2_{i}_{side}", f"be1_{i}_{side}"])
                if side == sbar:
                    assert_minimal_path([f"al1_{i}_{side}", f"al2_{i}_{side}", f"x_{i}_{side}", f"x1_{i}_{side}", f"snk0_{i}_{side}"])

        assert_minimal_path([f"e_{i}_{sbar}", f"b_{i}_{sbar}", f"b1_{i}_{sbar}", f"x_{i}_{sbar}"])
        assert_minimal_path([f"b_{i}_{sbar}", f"c_{i}_{sbar}", f"snk1_{i}_{sbar}"])
        assert_minimal_path([f"src1_{i}_{sbar}", f"d_{i}_{sbar}", f"c_{i}_{sbar}"])
        assert_minimal_path([f"d_{i}_{sbar}", f"f_{i}_{sbar}", f"snk1_{i}_{sbar}"])
        assert_minimal_path([f"f_{i}_{sbar}", f"f1_{i}_{sbar}", f"e_{i}_{sbar}", f"snk2_{i}_{sbar}"])
        assert_minimal_path([f"f_{i}_{sbar}", f"g_{i}_{sbar}", f"e_{i}_{s}", f"snk2_{i}_{s}"])

    H = hull_closure(S, internal_map)
    assert H == G["V"], f"Lemma 2 closure missed {G['V'] - H}"


def verify_lemma3_and_lemma4(G, clauses, internal_map):
    V, n, occ = G["V"], G["n"], G["occ"]
    # Lemma 3
    for i in range(1, n + 1):
        I_i = {
            f"{name}_{i}_{s}"
            for s in ("T", "F")
            for name in ("d", "f", "f1", "e", "b", "b1", "c", "g")
        }
        ok, witness = is_convex(V - I_i, internal_map)
        assert ok, f"Lemma 3 failed for i={i}: {witness}"

    # Lemma 4 for ALL 3^n partial assignments tau: {1..n} -> {'T', 'F', 'M'}
    for vals in itertools.product(("T", "F", "M"), repeat=n):
        tau = {i: vals[i - 1] for i in range(1, n + 1)}
        U_clauses = {
            j for j, cl in enumerate(clauses, start=1)
            if all(tau[i] != s for (i, s) in cl)
        }
        if not U_clauses:
            continue
        U_tau = set()
        for j in U_clauses:
            U_tau.update({f"cp_{j}", f"c_{j}"})
        for i in range(1, n + 1):
            for s in ("T", "F"):
                if tau[i] != s and (set(occ[(i, s)]) & U_clauses):
                    U_tau.update({
                        f"d_{i}_{s}", f"f_{i}_{s}", f"b_{i}_{s}",
                        f"b1_{i}_{s}", f"c_{i}_{s}", f"x_{i}_{s}", f"x1_{i}_{s}"
                    })
                    if len(occ[(i, s)]) == 2:
                        j_p, j_q = occ[(i, s)]
                        U_tau.update({f"al1_{i}_{s}", f"al2_{i}_{s}"})
                        if j_q in U_clauses:
                            U_tau.update({f"be1_{i}_{s}", f"gam0_{i}_{s}"})
        assert len(U_tau) > 0
        ok, witness = is_convex(V - U_tau, internal_map)
        assert ok, f"Lemma 4 failed for tau={tau}: {witness}"


def sat_solutions(clauses, n_vars):
    sols = []
    for vals in itertools.product(("T", "F"), repeat=n_vars):
        alpha = {i: vals[i - 1] for i in range(1, n_vars + 1)}
        if all(any(alpha[i] == s for (i, s) in cl) for cl in clauses):
            sols.append(alpha)
    return sols


def verify_exact_hull_number_small(G, clauses, internal_map, is_sat):
    """Brute-force check ohnm(D) = ohnsm(D) <= |B| + n iff Phi is SAT (without assuming Lemma 3/4)."""
    V, B, n = G["V"], G["B"], G["n"]
    white = sorted(V - B)

    # First verify B itself is NOT a hull set (unless n == 0)
    assert hull_closure(B, internal_map) != V

    found_size_le = False
    found_lt = False
    for size in range(1, n + 1):
        for pick in itertools.combinations(white, size):
            if hull_closure(B | set(pick), internal_map) == V:
                if size < n:
                    found_lt = True
                found_size_le = True
                break
        if found_size_le:
            break

    assert not found_lt, f"Unexpected hull set smaller than |B|+n={len(B)+n}"
    assert found_size_le == is_sat, f"SAT={is_sat} mismatch with hull<=|B|+n={found_size_le}"


def preprocess_restricted_3sat(phi0, n_orig):
    """
    Corrected preprocessing from PROOF.md L23-30:
    1. Intra-clause deduplication, tautology removal, duplicate-clause deletion.
    2. Iterative elimination of both pure-negative (0 pos -> x_i=F) and pure-positive (0 neg -> x_i=T).
    """
    seen_cl = set()
    cur = []
    for cl in phi0:
        dedup = sorted(set(cl))
        vars_pos = {v for v, s in dedup if s == "T"}
        vars_neg = {v for v, s in dedup if s == "F"}
        if vars_pos & vars_neg:
            continue  # tautology
        key = tuple(dedup)
        if key not in seen_cl:
            seen_cl.add(key)
            cur.append(dedup)

    active = set(range(1, n_orig + 1))
    assigned = {}
    changed = True
    while changed:
        changed = False
        for i in sorted(active):
            pos = sum(1 for cl in cur if (i, "T") in cl)
            neg = sum(1 for cl in cur if (i, "F") in cl)
            if pos == 0:
                assigned[i] = "F"
                cur = [cl for cl in cur if (i, "F") not in cl]
                active.remove(i)
                changed = True
                break
            elif neg == 0:
                assigned[i] = "T"
                cur = [cl for cl in cur if (i, "T") not in cl]
                active.remove(i)
                changed = True
                break

    if any(len(cl) == 0 for cl in cur):
        return ("EMPTY_CLAUSE", [], 0, assigned)
    if len(cur) == 0:
        return ("NO_CLAUSES", [], 0, assigned)

    remap = {old_i: new_i for new_i, old_i in enumerate(sorted(active), start=1)}
    new_clauses = [[(remap[i], s) for (i, s) in cl] for cl in cur]
    return ("REDUCED", new_clauses, len(active), assigned)


def verify_patched_preprocessing_and_l99():
    """Verify PROOF.md L22-31 preprocessing on cascading pure-literal formulas and L103-105 Case 2."""
    # Formula Phi_0: C1 = (~x1 v ~x2), C2 = (x2 v x3), C3 = (~x3) -> SAT (x1=F, x2=T, x3=F)
    phi0 = [
        [(1, "F"), (2, "F")],
        [(2, "T"), (3, "T")],
        [(3, "F")],
    ]
    status, clauses, n_rem, assigned = preprocess_restricted_3sat(phi0, 3)
    assert status == "NO_CLAUSES" and n_rem == 0, f"Unexpected {status}, {clauses}"
    # Check assigned satisfies original phi0
    for i in (1, 2, 3):
        if i not in assigned:
            assigned[i] = "T"
    assert all(any(assigned[i] == s for i, s in cl) for cl in phi0)

    # Larger formula with cascading pure literals leaving an active reduced core:
    # (~x1 v ~x2), (x2 v x4 v x5), (~x4), (x4 v ~x5), (x4 v x5) -> x1=F removes C1, x2 pure pos -> T removes C2,
    # leaving x4, x5 in C3=(~x4), C4=(x4 v ~x5), C5=(x4 v x5) -> WAIT: x5 has (~x5) and (x5) -> active!
    # Wait: let's add (~x4) so x4 has neg=1, pos=2; x5 has neg=1, pos=1! Wait: C2 had x4,x5 too so wait:
    # Let's check: x1: neg=1, pos=0; x2: neg=1 (in C1), pos=1 (in C2);
    # x4: pos in C4, C5 (2 occs), neg in C3 (1 occ) -> total 3 occs!
    # x5: neg in C4 (1 occ), pos in C5 (1 occ) -> total 2 occs!
    phi1 = [
        [(1, "F"), (2, "F")],
        [(2, "T"), (3, "T")],
        [(3, "F")],  # Wait: removing x2 removes C2, making x3 pure-neg! Instead keep C2 = (x2 v x4):
    ]
    phi2 = [
        [(1, "F"), (2, "F")],
        [(2, "T"), (3, "T")],
        [(3, "T"), (4, "T")],
        [(3, "F"), (4, "F")],  # Wait: x4 neg=1, pos=1; x3 pos=2, neg=1 -> x1=F -> x2 pure pos -> x2=T removes C2 -> x3 stays (pos=1, neg=1)!
    ]
    # Check phi2 is valid Restricted-3SAT:
    # x1: 1 neg (C1), 0 pos; x2: 1 neg (C1), 1 pos (C2); x3: 2 pos (C2,C3), 1 neg (C4); x4: 1 pos (C3), 1 neg (C4).
    status2, cl2, n2, asg2 = preprocess_restricted_3sat(phi2, 4)
    assert status2 == "REDUCED" and n2 == 2 and len(cl2) == 2
    G2 = build_dag_from_proof(cl2, n2)
    verify_lemma1(G2)
    im2, _ = compute_all_minimal_paths(G2)
    sols2 = sat_solutions(cl2, n2)
    assert len(sols2) > 0
    for alpha in sols2:
        verify_lemma2_and_paths(G2, cl2, alpha, im2)
    verify_lemma3_and_lemma4(G2, cl2, im2)

    # Check L103-105 Case 2: (z_{j_p}, be1_{i,s}) -> gam0_{i,s} -> gam_{i,s} blocked by (z_{j_p}, gam_{i,s})
    phi_2occ = [[(1, "T")], [(1, "T")], [(1, "F")]]
    G_2 = build_dag_from_proof(phi_2occ, 1)
    assert ("z_1", "be1_1_T") in G_2["edges"]
    assert ("be1_1_T", "gam0_1_T") in G_2["edges"]
    assert ("gam0_1_T", "gam_1_T") in G_2["edges"]
    assert ("z_1", "gam_1_T") in G_2["edges"]
    return {"phi0_status": status, "phi2_reduced": (n2, len(cl2)), "case2_chord_ok": True}


def main():
    # Preprocessed benchmark suite (after proper pure-pos/pure-neg preprocessing):
    # Test 1: n=1 UNSAT with 1-occ positive and 1-occ negative: (x1) & (~x1)
    # Test 2: n=1 UNSAT with 2-occ positive and 1-occ negative: (x1) & (x1) & (~x1)
    # Test 3: n=2 SAT with 2-occ positive: (x1 v x2) & (x1 v ~x2) & (~x1 v x2)
    # Test 4: n=2 UNSAT with 2-occ positive: (x1 v x2) & (x1 v ~x2) & (~x1 v ~x2) & (x2) -- wait x2 has 3 occs? Check:
    # For n=2 UNSAT: C1=(x1 v x2), C2=(x1 v ~x2), C3=(~x1), C4=(x2)? Wait: if x1=F, C1->x2=T, C2 ok, C3 ok, C4 ok -> SAT!
    # Unsat n=2 with each neg occ=1 and pos occ in {1,2}:
    # C1=(x1), C2=(x1), C3=(~x1 v x2), C4=(~x2)? No, x1=T satisfies C1,C2, x2=F satisfies C3,C4.
    # Make C1=(x1 v x2), C2=(~x1 v x2), C3=(x1 v ~x2), C4=(~x2)? No, x1=T,x2=T satisfies? C4 false -> x2=F -> C1: x1=T, C2 ok, C3 ok -> SAT.
    # Unsat n=2: C1=(x1 v x2), C2=(~x1), C3=(~x2): x1=F, x2=F falsifies C1!
    # Check occs: (1,T)=1, (1,F)=1, (2,T)=1, (2,F)=1 -> UNSAT!
    # Also n=2 UNSAT with 2-occ: C1=(x1 v x2), C2=(x1 v x2), C3=(~x1), C4=(~x2): (1,T)=2, (1,F)=1, (2,T)=2, (2,F)=1 -> UNSAT!
    # Also n=3 SAT with mixed 1-occ and 2-occ:
    # C1=(x1 v x2), C2=(x1 v x3), C3=(~x1 v x2), C4=(~x2 v ~x3):
    # occs: (1,T)=2, (1,F)=1, (2,T)=2, (2,F)=1, (3,T)=1, (3,F)=1.

    benchmarks = [
        ("n1_unsat_1occ", 1, [[(1, "T")], [(1, "F")]], True),
        ("n1_unsat_2occ", 1, [[(1, "T")], [(1, "T")], [(1, "F")]], True),
        ("n2_sat_2occ", 2, [[(1, "T"), (2, "T")], [(1, "T"), (2, "F")], [(1, "F"), (2, "T")]], True),
        ("n2_unsat_1occ", 2, [[(1, "T"), (2, "T")], [(1, "F")], [(2, "F")]], True),
        ("n2_unsat_2occ", 2, [[(1, "T"), (2, "T")], [(1, "T"), (2, "T")], [(1, "F")], [(2, "F")]], True),
        ("n3_sat_mixed", 3, [[(1, "T"), (2, "T")], [(1, "T"), (3, "T")], [(1, "F"), (2, "T")], [(2, "F"), (3, "F")]], False),
    ]

    for name, n_vars, clauses, do_bruteforce in benchmarks:
        G = build_dag_from_proof(clauses, n_vars)
        verify_lemma1(G)
        internal_map, path_cnt = compute_all_minimal_paths(G)
        sols = sat_solutions(clauses, n_vars)
        for alpha in sols:
            verify_lemma2_and_paths(G, clauses, alpha, internal_map)
        verify_lemma3_and_lemma4(G, clauses, internal_map)
        if do_bruteforce:
            verify_exact_hull_number_small(G, clauses, internal_map, is_sat=(len(sols) > 0))
        print(
            f"CHECK {name}: |V|={len(G['V'])} |B|={len(G['B'])} k={len(G['B'])+n_vars} "
            f"paths={path_cnt} sols={len(sols)} bruteforce={do_bruteforce} -> OK"
        )

    res = verify_patched_preprocessing_and_l99()
    print(f"PATCHED_CHECKS: {res}")
    print("PASS")


if __name__ == "__main__":
    main()
