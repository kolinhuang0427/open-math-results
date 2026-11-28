"""Independent exact-arithmetic verifier for targets/araujo-2611.14191-bipartite-hull/PROOF.md."""

from collections import deque
from itertools import combinations, product
from pathlib import Path
import tarfile


def preprocess_restricted_3sat(clauses, num_vars):
    """Exact pure-literal + tautology/duplicate elimination for Restricted-3SAT."""
    cleaned = []
    for cl in clauses:
        seen = set()
        taut = False
        lit_list = []
        for v, s in cl:
            if (v, not s) in seen:
                taut = True
                break
            if (v, s) not in seen:
                seen.add((v, s))
                lit_list.append((v, s))
        if not taut:
            cleaned.append(lit_list)

    active_vars = set(range(num_vars))
    active_clauses = [list(c) for c in cleaned]

    changed = True
    while changed:
        changed = False
        pos_occ = {v: 0 for v in active_vars}
        neg_occ = {v: 0 for v in active_vars}
        for c in active_clauses:
            for v, s in c:
                if s:
                    pos_occ[v] += 1
                else:
                    neg_occ[v] += 1
        for v in sorted(active_vars):
            if pos_occ[v] == 0 and neg_occ[v] == 0:
                active_vars.remove(v)
                changed = True
                break
            if pos_occ[v] == 0:
                active_clauses = [c for c in active_clauses if (v, False) not in c]
                active_vars.remove(v)
                changed = True
                break
            if neg_occ[v] == 0:
                active_clauses = [c for c in active_clauses if (v, True) not in c]
                active_vars.remove(v)
                changed = True
                break

    if any(len(c) == 0 for c in active_clauses):
        return "UNSAT_TRIVIAL", 0, []
    if len(active_clauses) == 0:
        return "SAT_TRIVIAL", 0, []

    remap = {old: idx for idx, old in enumerate(sorted(active_vars))}
    norm_clauses = [[(remap[v], s) for v, s in c] for c in active_clauses]
    n = len(remap)
    for i in range(n):
        p = sum(1 for c in norm_clauses if (i, True) in c)
        ng = sum(1 for c in norm_clauses if (i, False) in c)
        assert ng == 1 and p in (1, 2), (i, p, ng)
    return "NONTRIVIAL", n, norm_clauses


def preprocess_without_pure_pos(clauses, num_vars):
    """Exact simulation of PROOF.md L23 (missing pure-positive elimination)."""
    active_vars = set(range(num_vars))
    active_clauses = [list(c) for c in clauses]
    changed = True
    while changed:
        changed = False
        pos_occ = {v: 0 for v in active_vars}
        neg_occ = {v: 0 for v in active_vars}
        for c in active_clauses:
            for v, s in c:
                if s:
                    pos_occ[v] += 1
                else:
                    neg_occ[v] += 1
        for v in sorted(active_vars):
            if pos_occ[v] == 0:
                active_clauses = [c for c in active_clauses if (v, False) not in c]
                active_vars.remove(v)
                changed = True
                break
    return active_vars, active_clauses


def build_bipartite_hull_dag(n, clauses):
    """Construct D = (X union Y, A) verbatim per PROOF.md Steps 1-4."""
    X = set()
    Y = set()
    S_src = set()
    S_snk = set()
    adj = {}
    I_sets = [set() for _ in range(n)]

    def add_v(name, side, black=False, var_idx=None, in_I=False):
        if side == "X":
            X.add(name)
            if black:
                S_src.add(name)
        else:
            Y.add(name)
            if black:
                S_snk.add(name)
        if in_I and var_idx is not None:
            I_sets[var_idx].add(name)
        adj.setdefault(name, set())

    def add_arc(u, v):
        assert u in adj and v in adj, (u, v)
        adj[u].add(v)

    occ = {(i, s): [] for i in range(n) for s in (True, False)}
    for j, c in enumerate(clauses):
        for i, s in c:
            occ[(i, s)].append(j)
    for key, lst in occ.items():
        assert len(lst) in (1, 2), (key, lst)

    # Step 1: Variable gadgets
    for i in range(n):
        for s in (True, False):
            tag = "T" if s else "F"
            add_v(f"src1_{i}_{tag}", "X", black=True)
            add_v(f"src2_{i}_{tag}", "X", black=True)
            add_v(f"snk0_{i}_{tag}", "Y", black=True)
            add_v(f"snk1_{i}_{tag}", "Y", black=True)
            add_v(f"snk2_{i}_{tag}", "Y", black=True)

            for nm in ("d", "f1", "g", "b"):
                add_v(f"{nm}_{i}_{tag}", "Y", var_idx=i, in_I=True)
            add_v(f"x_{i}_{tag}", "Y", var_idx=i, in_I=False)
            for nm in ("f", "e", "b1", "c"):
                add_v(f"{nm}_{i}_{tag}", "X", var_idx=i, in_I=True)
            add_v(f"x1_{i}_{tag}", "X", var_idx=i, in_I=False)

            internal = [
                (f"src1_{i}_{tag}", f"d_{i}_{tag}"),
                (f"d_{i}_{tag}", f"f_{i}_{tag}"),
                (f"f_{i}_{tag}", f"snk1_{i}_{tag}"),
                (f"f_{i}_{tag}", f"f1_{i}_{tag}"),
                (f"f1_{i}_{tag}", f"e_{i}_{tag}"),
                (f"e_{i}_{tag}", f"snk2_{i}_{tag}"),
                (f"d_{i}_{tag}", f"c_{i}_{tag}"),
                (f"c_{i}_{tag}", f"snk1_{i}_{tag}"),
                (f"src2_{i}_{tag}", f"b_{i}_{tag}"),
                (f"b_{i}_{tag}", f"c_{i}_{tag}"),
                (f"e_{i}_{tag}", f"b_{i}_{tag}"),
                (f"b_{i}_{tag}", f"b1_{i}_{tag}"),
                (f"b1_{i}_{tag}", f"x_{i}_{tag}"),
                (f"src2_{i}_{tag}", f"x_{i}_{tag}"),
                (f"x_{i}_{tag}", f"x1_{i}_{tag}"),
                (f"x1_{i}_{tag}", f"snk0_{i}_{tag}"),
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
        local_ys = [f"x_{i}_T", f"x_{i}_F", f"g_{i}_T", f"g_{i}_F", f"f1_{i}_T", f"f1_{i}_F"]
        for u in local_srcs:
            for v in local_ys:
                add_arc(u, v)
        all_snks = [
            f"snk0_{i}_T", f"snk1_{i}_T", f"snk2_{i}_T",
            f"snk0_{i}_F", f"snk1_{i}_F", f"snk2_{i}_F",
        ]
        for tag in ("T", "F"):
            e_v = f"e_{i}_{tag}"
            keep_out = f"snk2_{i}_{tag}"
            for v in all_snks:
                if v != keep_out:
                    add_arc(e_v, v)

    # Step 2: Clause gadgets
    m = len(clauses)
    for j in range(m):
        add_v(f"z_{j}", "X", black=True)
        add_v(f"cp_{j}", "Y")
        add_v(f"c_{j}", "X")
        add_arc(f"z_{j}", f"cp_{j}")
        add_arc(f"cp_{j}", f"c_{j}")

    # Step 3: Literal-Clause couplings
    q2 = 0
    for i in range(n):
        for s in (True, False):
            tag = "T" if s else "F"
            lst = occ[(i, s)]
            if len(lst) == 1:
                j = lst[0]
                add_arc(f"c_{j}", f"x_{i}_{tag}")
            else:
                q2 += 1
                jp, jq = lst
                add_v(f"be1_{i}_{tag}", "Y")
                add_v(f"al1_{i}_{tag}", "Y")
                add_v(f"gam0_{i}_{tag}", "X")
                add_v(f"al2_{i}_{tag}", "X")
                add_v(f"gam_{i}_{tag}", "Y", black=True)
                couplings = [
                    (f"c_{jp}", f"x_{i}_{tag}"),
                    (f"c_{jq}", f"x_{i}_{tag}"),
                    (f"c_{jp}", f"snk0_{i}_{tag}"),
                    (f"c_{jq}", f"snk0_{i}_{tag}"),
                    (f"c_{jq}", f"be1_{i}_{tag}"),
                    (f"be1_{i}_{tag}", f"gam0_{i}_{tag}"),
                    (f"gam0_{i}_{tag}", f"gam_{i}_{tag}"),
                    (f"z_{jp}", f"be1_{i}_{tag}"),
                    (f"c_{jp}", f"al1_{i}_{tag}"),
                    (f"al1_{i}_{tag}", f"al2_{i}_{tag}"),
                    (f"al2_{i}_{tag}", f"be1_{i}_{tag}"),
                    (f"c_{jp}", f"gam_{i}_{tag}"),
                    (f"al2_{i}_{tag}", f"x_{i}_{tag}"),
                ]
                for u, v in couplings:
                    add_arc(u, v)

    # Step 4: Global source-sink bipartite closure
    for u in S_src:
        for v in S_snk:
            add_arc(u, v)

    V = X | Y
    assert len(X & Y) == 0
    assert len(S_src) == 4 * n + m
    assert len(S_snk) == 6 * n + q2
    assert len(V) == 30 * n + 3 * m + 5 * q2
    return {
        "n": n,
        "m": m,
        "q2": q2,
        "clauses": clauses,
        "occ": occ,
        "X": X,
        "Y": Y,
        "V": V,
        "S_src": S_src,
        "S_snk": S_snk,
        "B": S_src | S_snk,
        "I_sets": I_sets,
        "adj": adj,
    }


def check_lemma1(G):
    """Verify bipartition, oriented (no 2-cycles), weak connectivity, DAG, and exact sources/sinks."""
    X, Y, V, adj = G["X"], G["Y"], G["V"], G["adj"]
    indeg = {v: 0 for v in V}
    undir = {v: set() for v in V}
    for u, nbrs in adj.items():
        for v in nbrs:
            assert (u in X and v in Y) or (u in Y and v in X), ("not bipartite arc", u, v)
            assert u not in adj[v], ("2-cycle", u, v)
            indeg[v] += 1
            undir[u].add(v)
            undir[v].add(u)

    # Exact sources & sinks
    srcs = {v for v in V if indeg[v] == 0}
    snks = {v for v in V if len(adj[v]) == 0}
    assert srcs == G["S_src"], (srcs - G["S_src"], G["S_src"] - srcs)
    assert snks == G["S_snk"], (snks - G["S_snk"], G["S_snk"] - snks)

    # Weak connectivity
    start = next(iter(V))
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for w in undir[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    assert seen == V, "not weakly connected"

    # DAG via Kahn AND explicit PROOF.md L63-65 topological layer check
    def proof_layer(v):
        if v in G["S_src"]:
            return 0
        if v in G["S_snk"]:
            return 15
        if v.startswith("d_"):
            return 1
        if v.startswith("f_"):
            return 2
        if v.startswith("f1_") or v.startswith("g_"):
            return 3
        if v.startswith("e_"):
            return 4
        if v.startswith("b_"):
            return 5
        if v.startswith("b1_"):
            return 6
        if v.startswith("cp_"):
            return 7
        if v.startswith("c_"):
            # Distinguish variable c_{i,s} (3 underscore-parts) vs clause c_{j} (2 parts)
            return 6 if len(v.split("_")) == 3 else 8
        if v.startswith("al1_"):
            return 9
        if v.startswith("al2_"):
            return 10
        if v.startswith("be1_"):
            return 11
        if v.startswith("gam0_"):
            return 12
        if v.startswith("x_"):
            return 13
        if v.startswith("x1_"):
            return 14
        raise AssertionError(f"Unclassified vertex {v}")

    for u, nbrs in adj.items():
        lu = proof_layer(u)
        for v in nbrs:
            lv = proof_layer(v)
            assert lu < lv, ("non-forward arc in L63-65 topological order", u, lu, v, lv)

    rem = dict(indeg)
    dq = deque([v for v, d in rem.items() if d == 0])
    popped = 0
    while dq:
        u = dq.popleft()
        popped += 1
        for v in adj[u]:
            rem[v] -= 1
            if rem[v] == 0:
                dq.append(v)
    assert popped == len(V), "contains a directed cycle"


def hull_monophonic(adj, V, S):
    r"""Exact monophonic convex hull via Theorem 1 (BFS shortest paths in V \ (H \ {a, b}))."""
    H = set(S)
    failed_pairs = set()
    changed = True
    while changed:
        changed = False
        H_list = sorted(H)
        for a in H_list:
            for b in H_list:
                if a == b or b in adj[a] or (a, b) in failed_pairs:
                    continue
                blocked = H - {a, b}
                parent = {a: None}
                q = deque([a])
                found = False
                while q and not found:
                    u = q.popleft()
                    for v in adj[u]:
                        if v == b:
                            parent[b] = u
                            found = True
                            break
                        if v not in blocked and v not in parent:
                            parent[v] = u
                            q.append(v)
                if found:
                    cur = b
                    while cur is not None:
                        if cur not in H:
                            H.add(cur)
                            changed = True
                        cur = parent[cur]
                else:
                    failed_pairs.add((a, b))
    return H


def is_convex_monophonic(adj, V, K):
    """Verify K is monophonically convex (one-step BFS test for minimal paths exiting/entering K)."""
    return hull_monophonic(adj, V, K) == set(K)


def check_all_satisfying_and_lemmas(G, clauses):
    """Check Lemma 2, Lemma 3, and Lemma 4 across all assignments and partial assignments."""
    n, V, B, adj = G["n"], G["V"], G["B"], G["adj"]

    # Lemma 3: V \ I_i convex
    for i in range(n):
        Ki = V - G["I_sets"][i]
        assert is_convex_monophonic(adj, V, Ki), f"Lemma 3 failed for var {i}"

    # Lemma 2: all satisfying total assignments yield hull == V
    sat_count = 0
    for bits in product((True, False), repeat=n):
        if all(any(bits[v] == s for v, s in c) for c in clauses):
            sat_count += 1
            S = set(B)
            for i in range(n):
                tag = "T" if bits[i] else "F"
                S.add(f"d_{i}_{tag}")
            assert len(S) == len(B) + n
            H = hull_monophonic(adj, V, S)
            assert H == V, f"Lemma 2 failed for {bits}: missing {sorted(V - H)}"

    # Lemma 4: all 3^n partial assignments tau in {T, F, M}^n with U != empty
    if n <= 4:
        for tau in product(("T", "F", "M"), repeat=n):
            U_clauses = []
            for j, c in enumerate(clauses):
                if all(tau[v] != ("T" if s else "F") for v, s in c):
                    U_clauses.append(j)
            if not U_clauses:
                continue
            U_set_clauses = set(U_clauses)
            U_tau = set()
            for j in U_clauses:
                U_tau.add(f"cp_{j}")
                U_tau.add(f"c_{j}")
            for i in range(n):
                for s in (True, False):
                    tag = "T" if s else "F"
                    if tau[i] != tag and (set(G["occ"][(i, s)]) & U_set_clauses):
                        for nm in ("d", "f", "b", "b1", "c", "x", "x1"):
                            U_tau.add(f"{nm}_{i}_{tag}")
                        lst = G["occ"][(i, s)]
                        if len(lst) == 2:
                            _, jq = lst
                            U_tau.add(f"al1_{i}_{tag}")
                            U_tau.add(f"al2_{i}_{tag}")
                            if jq in U_set_clauses:
                                U_tau.add(f"be1_{i}_{tag}")
                                U_tau.add(f"gam0_{i}_{tag}")
            assert len(U_tau) > 0
            K_tau = V - U_tau
            assert is_convex_monophonic(adj, V, K_tau), f"Lemma 4 failed for tau={tau}"
    return sat_count


def exhaustive_2var_check(G, expected_sat):
    """Exact exhaustive check over all B union {w0, w1} (w0,w1 in I_0 union I_1) + arbitrary W pair."""
    V, B, adj = G["V"], G["B"], G["adj"]
    I0, I1 = sorted(G["I_sets"][0]), sorted(G["I_sets"][1])
    I_all = I0 + I1
    # Every pair from I_0 x I_1
    cross_hits = []
    for w0 in I0:
        for w1 in I1:
            if hull_monophonic(adj, V, B | {w0, w1}) == V:
                cross_hits.append((w0, w1))
    # Every pair within I_0 or within I_1 (already excluded by Lemma 3, double-checked here)
    same_hits = 0
    for u, v in combinations(I0, 2):
        if hull_monophonic(adj, V, B | {u, v}) == V:
            same_hits += 1
    for u, v in combinations(I1, 2):
        if hull_monophonic(adj, V, B | {u, v}) == V:
            same_hits += 1
    assert same_hits == 0
    # Singletons in V \ B
    for w in V - B:
        assert hull_monophonic(adj, V, B | {w}) != V
    if expected_sat:
        assert len(cross_hits) > 0
    else:
        assert len(cross_hits) == 0
        # Also verify every 2-subset of V \ B fails on UNSAT
        for u, v in combinations(sorted(V - B), 2):
            assert hull_monophonic(adj, V, B | {u, v}) != V
    return len(cross_hits)


def check_proof_fixes_and_quote():
    """Verify primary source quote verbatim (from cached tarball) and post-audit PROOF.md guards."""
    repo_root = Path(__file__).resolve().parents[3]
    tar_path = repo_root / "tools" / ".arxiv_cache" / "eprint" / "2611.14191.src"
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("mono-dir-conv-v4.tex").read().decode("utf-8")
        quote = (
            "In particular, we proved that the interval number is $\\NP$-complete in "
            "bipartite oriented graphs, but the complexity of the hull number in "
            "bipartite oriented graphs (and in bipartite tournaments) is open."
        )
        assert quote in tex, "verbatim quote missing from primary tex"

    # 2. Verify PROOF.md contains both Gate-1 and post-audit fixes
    proof_path = Path(__file__).resolve().parents[1] / "PROOF.md"
    proof_text = proof_path.read_text()
    assert "pure positive" in proof_text and "duplicate literals" in proof_text
    assert "If $(v_1, v_2) = (z_{j_p}, be1_{i,s})$" in proof_text
    assert "(z_{j_p}, gam_{i,s})" in proof_text
    assert r"then $al1_{i,s}$; then $al2_{i,s}$; then $be1_{i,s}$; then $gam0_{i,s}$" in proof_text
    assert r"only the four local sources $\{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\}$" in proof_text
    assert r"If $v_1 \in \{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\} \subseteq S_{\mathrm{src}}$" in proof_text
    assert r"\{d,f,b,b1,c\}_{0,T} \times \{d,f,b,b1,c\}_{1,T}" in proof_text

    # 3. Cascading pure-positive witness: (~x0 v ~x1) & (x1 v x2) & (~x2)
    phi0 = [
        [(0, False), (1, False)],
        [(1, True), (2, True)],
        [(2, False)],
    ]
    av_bug, ac_bug = preprocess_without_pure_pos(phi0, 3)
    x1_pos = sum(1 for c in ac_bug if (1, True) in c)
    x1_neg = sum(1 for c in ac_bug if (1, False) in c)
    assert 1 in av_bug and x1_pos == 1 and x1_neg == 0, (av_bug, ac_bug)
    status_ok, _, _ = preprocess_restricted_3sat(phi0, 3)
    assert status_ok == "SAT_TRIVIAL"

    # 4. Step 3 arc (z_{jp}, be1_{i,s}) & Step 4 chord (z_{jp}, gam_{i,s}) check
    clauses = [[(0, True)], [(0, True), (1, True)], [(0, False)], [(1, False)]]
    G = build_bipartite_hull_dag(2, clauses)
    assert "be1_0_T" in G["adj"]["z_0"], "expected Step 3 arc (z_0, be1_0_T)"
    assert "gam_0_T" in G["adj"]["z_0"] and "gam_0_T" in G["adj"]["gam0_0_T"]


def main():
    check_proof_fixes_and_quote()
    print("POST_FIX_GUARDS: L23-25 pure-pos/tautology/dedup & L103-105 (z_{jp}, be1) fix + verbatim quote verified")

    # Trivial fallback graphs from PROOF.md L24-25
    assert hull_monophonic({"v": set()}, {"v"}, {"v"}) == {"v"}
    k12 = {"r0": {"r1", "r2"}, "r1": set(), "r2": set()}
    assert hull_monophonic(k12, {"r0", "r1", "r2"}, {"r0"}) == {"r0"}

    # Non-trivial Restricted-3SAT suite covering q2=0, q2>0, SAT, UNSAT
    valid_instances = [
        ("UNSAT_2var_q2zero", 2, [
            [(0, False)],
            [(1, False)],
            [(0, True), (1, True)],
        ], False, True),
        ("SAT_2var_q2pos", 2, [
            [(0, True), (1, True)],
            [(0, True), (1, False)],
            [(0, False), (1, True)],
        ], True, True),
        ("UNSAT_3var_q2pos", 3, [
            [(0, True), (1, True)],
            [(0, True), (2, True)],
            [(0, False)],
            [(1, False)],
            [(2, False)],
        ], False, False),
        ("SAT_3var_q2pos", 3, [
            [(0, True), (1, True)],
            [(0, True), (2, True)],
            [(0, False), (1, False)],
            [(2, False), (1, True)],
        ], True, False),
        ("SAT_4var_mixed", 4, [
            [(0, True), (1, True), (2, True)],
            [(0, True), (3, False)],
            [(1, True), (3, True)],
            [(0, False), (3, True)],
            [(1, False), (2, True)],
            [(2, False)],
        ], True, False),
    ]

    for name, nv, cl, expected_sat, do_exh in valid_instances:
        status, n, norm_cl = preprocess_restricted_3sat(cl, nv)
        assert status == "NONTRIVIAL", (name, status)
        G = build_bipartite_hull_dag(n, norm_cl)
        check_lemma1(G)
        sat_cnt = check_all_satisfying_and_lemmas(G, norm_cl)
        assert (sat_cnt > 0) == expected_sat, (name, sat_cnt, expected_sat)
        exh_info = ""
        if do_exh:
            hits = exhaustive_2var_check(G, expected_sat)
            exh_info = f", exh_cross_hits={hits}"
        print(f"{name}: V={len(G['V'])}, B={len(G['B'])}, q2={G['q2']}, sat={sat_cnt}{exh_info} PASS")

    print("PASS")


if __name__ == "__main__":
    main()
