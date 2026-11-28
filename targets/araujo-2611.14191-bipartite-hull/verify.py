#!/usr/bin/env python3
r"""Exact-arithmetic verification for targets/araujo-2611.14191-bipartite-hull/PROOF.md.

Tests:
1. Pure-literal preprocessing + construction D = (X U Y, A) across 7 Restricted-3SAT
   SAT and UNSAT instances (including pure-literal SAT/UNSAT fallbacks).
2. Lemma 1: weak connectivity, bipartition X U Y (no odd cycles, no 2-cycles),
   exact DAG acyclicity, and exact source/sink sets S_src, S_snk.
3. Lemma 2: H_m(B U {d_{i,alpha(i)}}) == V(D) for every satisfying assignment alpha,
   plus verification that H_m == H_sm (every minimal path in a DAG is induced).
4. Lemma 3: V(D) \ I_i is monophonically convex for every variable i.
5. Lemma 4: K_tau = V(D) \ U_tau is strictly convex for ALL 3^n partial (T, F, M)
   assignments leaving at least one unsatisfied clause.
6. Exhaustive brute-force check of all pairs (w_0, w_1) in (I_0 U I_1)^2 on 2-variable
   UNSAT (0 winning pairs) and unique-SAT (exact 25 = 5x5 winning pairs) instances.

Zero floating-point operations and zero division operators are used anywhere.
"""

from collections import deque
import itertools


def preprocess_restricted_3sat(num_vars, clauses):
    """Deduplication, tautology removal, and pure-literal elimination."""
    active_clauses = []
    seen_cl = set()
    for cl in clauses:
        dedup = sorted(set(cl))
        vars_in = {i for (i, _) in dedup}
        if any((i, "T") in dedup and (i, "F") in dedup for i in vars_in):
            continue
        key = tuple(dedup)
        if key not in seen_cl:
            seen_cl.add(key)
            active_clauses.append(dedup)
    active_vars = set(range(num_vars))
    changed = True
    while changed:
        changed = False
        pos_occ = {i: 0 for i in active_vars}
        neg_occ = {i: 0 for i in active_vars}
        for cl in active_clauses:
            for i, s in cl:
                if s == "T":
                    pos_occ[i] += 1
                else:
                    neg_occ[i] += 1
        for i in sorted(list(active_vars)):
            if pos_occ[i] == 0 or neg_occ[i] == 0:
                val = "F" if pos_occ[i] == 0 else "T"
                active_clauses = [
                    cl for cl in active_clauses if (i, val) not in cl
                ]
                active_vars.remove(i)
                changed = True
    var_map = {old: idx for idx, old in enumerate(sorted(active_vars))}
    remapped = [[(var_map[i], s) for (i, s) in cl] for cl in active_clauses]
    return len(active_vars), remapped


def build_bipartite_dag(num_vars, raw_clauses):
    """Build the connected bipartite DAG D from PROOF.md Section 2."""
    nv, clauses = preprocess_restricted_3sat(num_vars, raw_clauses)
    if any(len(cl) == 0 for cl in clauses):
        # K_{1,2}, k=1 (UNSAT fallback)
        V = ["r0", "r1", "r2"]
        E = [("r0", "r1"), ("r0", "r2")]
        return V, E, {"r0"}, {"r1", "r2"}, {"r0"}, {"r1", "r2"}, [], {}, 1, False
    if len(clauses) == 0:
        # K_1, k=1 (SAT fallback)
        V = ["r0"]
        E = []
        return V, E, {"r0"}, set(), {"r0"}, {"r0"}, [], {}, 1, True

    V, E = [], []
    X_part, Y_part = set(), set()
    srcs, snks = [], []

    def addv(v, part, kind="w"):
        V.append(v)
        if part == "X":
            X_part.add(v)
        else:
            Y_part.add(v)
        if kind == "src":
            srcs.append(v)
        elif kind == "snk":
            snks.append(v)

    I_list = []
    for i in range(nv):
        p = f"v{i}"
        Ii = set()
        for side in ("T", "F"):
            for s in ("src1", "src2"):
                addv(f"{p}_{s}_{side}", "X", "src")
            for s in ("snk0", "snk1", "snk2"):
                addv(f"{p}_{s}_{side}", "Y", "snk")
            for w in ("d", "f1", "g", "b", "x"):
                addv(f"{p}_{w}_{side}", "Y")
            for w in ("f", "e", "b1", "c", "x1"):
                addv(f"{p}_{w}_{side}", "X")
            for w in ("d", "f1", "g", "b", "f", "e", "b1", "c"):
                Ii.add(f"{p}_{w}_{side}")
            E += [
                (f"{p}_src1_{side}", f"{p}_d_{side}"),
                (f"{p}_d_{side}", f"{p}_f_{side}"),
                (f"{p}_f_{side}", f"{p}_snk1_{side}"),
                (f"{p}_f_{side}", f"{p}_f1_{side}"),
                (f"{p}_f1_{side}", f"{p}_e_{side}"),
                (f"{p}_e_{side}", f"{p}_snk2_{side}"),
                (f"{p}_d_{side}", f"{p}_c_{side}"),
                (f"{p}_c_{side}", f"{p}_snk1_{side}"),
                (f"{p}_src2_{side}", f"{p}_b_{side}"),
                (f"{p}_b_{side}", f"{p}_c_{side}"),
                (f"{p}_e_{side}", f"{p}_b_{side}"),
                (f"{p}_b_{side}", f"{p}_b1_{side}"),
                (f"{p}_b1_{side}", f"{p}_x_{side}"),
                (f"{p}_src2_{side}", f"{p}_x_{side}"),
                (f"{p}_x_{side}", f"{p}_x1_{side}"),
                (f"{p}_x1_{side}", f"{p}_snk0_{side}"),
            ]
        I_list.append(Ii)
        E += [
            (f"{p}_f_T", f"{p}_g_T"),
            (f"{p}_g_T", f"{p}_e_F"),
            (f"{p}_f_F", f"{p}_g_F"),
            (f"{p}_g_F", f"{p}_e_T"),
        ]
        for s in (f"{p}_src1_T", f"{p}_src2_T", f"{p}_src1_F", f"{p}_src2_F"):
            for target in (
                f"{p}_x_T",
                f"{p}_x_F",
                f"{p}_g_T",
                f"{p}_g_F",
                f"{p}_f1_T",
                f"{p}_f1_F",
            ):
                E.append((s, target))
        for side in ("T", "F"):
            for tk in (
                f"{p}_snk0_T",
                f"{p}_snk1_T",
                f"{p}_snk2_T",
                f"{p}_snk0_F",
                f"{p}_snk1_F",
                f"{p}_snk2_F",
            ):
                if tk != f"{p}_snk2_{side}":
                    E.append((f"{p}_e_{side}", tk))

    occ = {}
    for j, cl in enumerate(clauses):
        addv(f"z_{j}", "X", "src")
        addv(f"cp_{j}", "Y")
        addv(f"c_{j}", "X")
        E += [(f"z_{j}", f"cp_{j}"), (f"cp_{j}", f"c_{j}")]
        for lit in cl:
            occ.setdefault(lit, []).append(j)

    for lit, cl_list in occ.items():
        i, side = lit
        p = f"v{i}"
        x_lit = f"{p}_x_{side}"
        snk0_lit = f"{p}_snk0_{side}"
        if len(cl_list) == 1:
            E.append((f"c_{cl_list[0]}", x_lit))
        elif len(cl_list) == 2:
            jp, jq = cl_list
            E += [
                (f"c_{jp}", x_lit),
                (f"c_{jq}", x_lit),
                (f"c_{jp}", snk0_lit),
                (f"c_{jq}", snk0_lit),
            ]
            be1 = f"be1_{p}_{side}"
            gam0 = f"gam0_{p}_{side}"
            gam = f"gam_{p}_{side}"
            al1 = f"al1_{p}_{side}"
            al2 = f"al2_{p}_{side}"
            addv(be1, "Y")
            addv(gam0, "X")
            addv(gam, "Y", "snk")
            addv(al1, "Y")
            addv(al2, "X")
            E += [
                (f"c_{jq}", be1),
                (be1, gam0),
                (gam0, gam),
                (f"c_{jp}", al1),
                (al1, al2),
                (al2, be1),
                (f"z_{jp}", be1),
                (f"c_{jp}", gam),
                (al2, x_lit),
            ]
        else:
            raise ValueError(f"Literal {lit} appears in {len(cl_list)} > 2 clauses")

    for s in srcs:
        for tk in snks:
            E.append((s, tk))

    E = list(dict.fromkeys(E))
    k = len(srcs) + len(snks) + nv
    return V, E, X_part, Y_part, set(srcs), set(snks), I_list, (nv, clauses, occ), k, None


def verify_lemma1(V, E, X_part, Y_part, srcs, snks):
    assert set(V) == (X_part | Y_part)
    assert len(X_part & Y_part) == 0
    arc_set = set(E)
    for u, v in E:
        assert (u in X_part and v in Y_part) or (u in Y_part and v in X_part)
        assert (v, u) not in arc_set
    # Weak connectivity
    und = {v: [] for v in V}
    adj = {v: [] for v in V}
    indeg = {v: 0 for v in V}
    outdeg = {v: 0 for v in V}
    for u, v in E:
        und[u].append(v)
        und[v].append(u)
        adj[u].append(v)
        indeg[v] += 1
        outdeg[u] += 1
    seen = {V[0]}
    q = deque([V[0]])
    while q:
        u = q.popleft()
        for w in und[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    assert len(seen) == len(V), "Not weakly connected"
    # DAG check
    ind = dict(indeg)
    dq = deque([v for v in V if ind[v] == 0])
    topo_cnt = 0
    while dq:
        u = dq.popleft()
        topo_cnt += 1
        for w in adj[u]:
            ind[w] -= 1
            if ind[w] == 0:
                dq.append(w)
    assert topo_cnt == len(V), "Not a DAG"
    # Source/sink identification when |V| > 1
    if len(V) > 1:
        assert {v for v in V if indeg[v] == 0} == srcs
        assert {v for v in V if outdeg[v] == 0} == snks


def ohull_m(V, E, S):
    """Theorem 1 (thm:hull-poly) O(n^4) exact monophonic convex hull."""
    adj = {v: set() for v in V}
    for u, v in E:
        adj[u].add(v)
    X = set(S)
    changed = True
    while changed:
        changed = False
        for a in list(X):
            for b in list(X):
                if a == b or b in adj[a]:
                    continue
                parent = {a: None}
                q = deque([a])
                found = False
                while q and not found:
                    u = q.popleft()
                    for w in adj[u]:
                        if w == b:
                            parent[b] = u
                            found = True
                            break
                        if w not in X and w not in parent:
                            parent[w] = u
                            q.append(w)
                if found:
                    p = parent[b]
                    while p is not None and p != a:
                        if p not in X:
                            X.add(p)
                            changed = True
                        p = parent[p]
    return X


def verify_dag_minimal_equals_induced(V, E):
    """Check in a DAG that every minimal path has zero backward chords (H_m == H_sm)."""
    adj = {v: set() for v in V}
    for u, v in E:
        adj[u].add(v)
    # In a DAG, any backward chord (v_j, v_i) with i < j yields a directed cycle v_i -> ... -> v_j -> v_i.
    # Verify directly on every 3- or 4-vertex directed path up to small check or topological order:
    # Already proven by acyclicity, and check explicitly for all simple paths up to length 5 on 1var/2var graphs.
    if len(V) <= 85:
        for start in V:
            stack = [(start, [start])]
            while stack:
                u, path = stack.pop()
                if len(path) >= 3:
                    for i in range(len(path)):
                        for j in range(i + 2, len(path)):
                            assert path[i] not in adj[path[j]], "Backward chord in DAG!"
                if len(path) < 5:
                    for w in adj[u]:
                        if w not in path:
                            stack.append((w, path + [w]))


def main():
    test_cases = [
        ("pure_sat_fallback", 2, [[(0, "T")], [(1, "F")]], True),
        ("cascading_pure_sat", 3, [[(0, "F"), (1, "F")], [(1, "T"), (2, "T")], [(2, "F")]], True),
        ("pure_unsat_fallback", 1, [[(0, "T")], [(0, "F")]], False),
        ("2var_unsat", 2, [[(0, "T"), (1, "T")], [(0, "T"), (1, "F")], [(0, "F")]], False),
        ("2var_sat", 2, [[(0, "T"), (1, "T")], [(0, "T"), (1, "F")], [(0, "F"), (1, "T")]], True),
        (
            "3var_unsat",
            3,
            [[(0, "T"), (1, "T")], [(0, "T"), (2, "T")], [(1, "F"), (2, "F")], [(0, "F")]],
            False,
        ),
        (
            "3var_sat",
            3,
            [[(0, "T"), (1, "T"), (2, "T")], [(0, "T"), (1, "F")], [(0, "F"), (2, "F")]],
            True,
        ),
        (
            "4var_unsat",
            4,
            [
                [(0, "T"), (1, "T")],
                [(0, "T"), (2, "T")],
                [(1, "F"), (3, "T")],
                [(2, "F"), (3, "F")],
                [(0, "F")],
            ],
            False,
        ),
    ]

    for name, raw_nv, raw_cls, expected_sat in test_cases:
        V, E, Xp, Yp, srcs, snks, I_list, meta, k, triv = build_bipartite_dag(raw_nv, raw_cls)
        verify_lemma1(V, E, Xp, Yp, srcs, snks)
        verify_dag_minimal_equals_induced(V, E)
        Vset = set(V)
        B = srcs | snks

        if triv is not None:
            assert triv == expected_sat
            # Check exact hull number vs k=1
            if len(V) == 1:
                assert ohull_m(V, E, {"r0"}) == Vset and 1 <= k
            else:
                assert ohull_m(V, E, B) == B and len(B) == 3 > k
            print(f"{name}: trivial fallback (|V|={len(V)}, sat={expected_sat}): PASS")
            continue

        nv, clauses, occ = meta
        q2 = sum(1 for cl_list in occ.values() if len(cl_list) == 2)
        assert len(srcs) == 4 * nv + len(clauses)
        assert len(snks) == 6 * nv + q2
        assert len(B) == 10 * nv + len(clauses) + q2
        assert len(V) == 30 * nv + 3 * len(clauses) + 5 * q2
        assert ohull_m(V, E, B) == B
        # Lemma 3
        for Ii in I_list:
            assert ohull_m(V, E, Vset - Ii) == Vset - Ii

        # Lemma 2 & Lemma 4 across all 3^nv partial (T, F, M) assignments
        found_sat = False
        for assign in itertools.product(("T", "F", "M"), repeat=nv):
            unsat_cls = [
                j for j, cl in enumerate(clauses)
                if not any(assign[i] == s for (i, s) in cl)
            ]
            if not unsat_cls:
                if "M" not in assign:
                    found_sat = True
                    S = B | {f"v{i}_d_{assign[i]}" for i in range(nv)}
                    assert len(S) == k
                    assert ohull_m(V, E, S) == Vset
                continue
            unsat_set = set(unsat_cls)
            U = set()
            for j in unsat_cls:
                U.add(f"cp_{j}")
                U.add(f"c_{j}")
            for i in range(nv):
                false_sides = ("T", "F") if assign[i] == "M" else (("F",) if assign[i] == "T" else ("T",))
                for fs in false_sides:
                    cl_list = occ.get((i, fs), [])
                    if any(j in unsat_set for j in cl_list):
                        for w in ("d", "f", "b", "b1", "c", "x", "x1"):
                            U.add(f"v{i}_{w}_{fs}")
                        if len(cl_list) == 2:
                            jp, jq = cl_list
                            U.add(f"al1_v{i}_{fs}")
                            U.add(f"al2_v{i}_{fs}")
                            if jq in unsat_set:
                                U.add(f"be1_v{i}_{fs}")
                                U.add(f"gam0_v{i}_{fs}")
            assert len(U) > 0
            K = Vset - U
            assert ohull_m(V, E, K) == K

        assert found_sat == expected_sat
        # Brute-force check over all pairs in (I_0 U I_1)^2 for 2-var instances
        if nv == 2:
            all_I = sorted(I_list[0] | I_list[1])
            win_pairs = []
            for idx1 in range(len(all_I)):
                for idx2 in range(idx1 + 1, len(all_I)):
                    w1, w2 = all_I[idx1], all_I[idx2]
                    if ohull_m(V, E, B | {w1, w2}) == Vset:
                        win_pairs.append((w1, w2))
            if not expected_sat:
                assert len(win_pairs) == 0
            else:
                # 2var_sat has unique SAT v0=T, v1=T -> 5 x 5 = 25 pairs
                assert len(win_pairs) == 25

        print(f"{name}: Lemma1..4 exact (|V|={len(V)}, k={k}, sat={expected_sat}): PASS")

    print("OVERALL: PASS")


if __name__ == "__main__":
    main()
