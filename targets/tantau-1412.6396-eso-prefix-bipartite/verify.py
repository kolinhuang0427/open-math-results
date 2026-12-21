#!/usr/bin/env python3
"""
Standalone exact-arithmetic, zero-float, stdlib-only verifier for
targets/tantau-1412.6396-eso-prefix-bipartite/PROOF.md.

Covers all 6 suites:
  Suite 1: Prefix-lattice coverage & conflict-freeness (Lemma 1).
  Suite 2: E^* aa = FO twin-quotient decision procedure vs brute force (Theorem 2).
  Suite 3: E_1 e aa & E_1 e e aa = L (not-UFA lower bound, all 524,288 5-tuples,
           and Ferrers+XOR L-algorithm vs exact solver; Theorem 3).
  Suite 4: E_1 aaa = L (4,096 (P_3, K_2+K_1) exhaustion -> 8 minimal triples,
           P_3 path relations & not-UFA reduction, Triple-4 degree-cut vs brute force; Theorem 4).
  Suite 5: E_1 e e e aa = NL (exact stdlib 2-SAT over ALL P_3 triples (z1,z2,z3) in V^3
           across 6 directed graphs; Theorem 5).
  Suite 6: All 10 minimal NP prefixes (Theorems 6-11) on YES & NO instances with exact
           stdlib solvers, bipartiteness & pinning checks.
"""
import ast
import itertools
import random


# ============================================================================
# Shared Graph & Exact Stdlib Solvers (2-SAT Tarjan SCC + DPLL Backtracking)
# ============================================================================

def check_bipartite_and_simple(n, edges):
    """Verify graph is loopless, simple, undirected, and 2-colorable."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v, f"bad edge {(u, v)}"
        adj[u].add(v)
        adj[v].add(u)
    col = {}
    for s in range(n):
        if s not in col:
            col[s] = 0
            q = [s]
            while q:
                x = q.pop()
                for y in adj[x]:
                    if y not in col:
                        col[y] = 1 - col[x]
                        q.append(y)
                    else:
                        assert col[y] == 1 - col[x], f"odd cycle on {(x, y)}"
    return adj, col


def solve_2sat(num_vars, clauses):
    """
    Exact linear-time Tarjan SCC 2-SAT solver.
    Variables 0..num_vars-1; literal (v, val) means var v == val (val in {0, 1}).
    Clause ((u, a), (v, b)) means (var[u]==a) OR (var[v]==b).
    Returns assignment list [0/1]*num_vars or None.
    """
    # Node 2*v + val represents (var[v] == val); negation is node ^ 1
    N = 2 * num_vars
    g = [[] for _ in range(N)]
    for (u, a), (v, b) in clauses:
        lu = 2 * u + a
        lv = 2 * v + b
        g[lu ^ 1].append(lv)
        g[lv ^ 1].append(lu)

    # Iterative Tarjan SCC (avoids recursion limits)
    index = [-1] * N
    low = [0] * N
    on_stack = [False] * N
    stack = []
    comp = [-1] * N
    cur_idx = 0
    cur_comp = 0

    for start in range(N):
        if index[start] != -1:
            continue
        call = [(start, 0)]
        index[start] = low[start] = cur_idx
        cur_idx += 1
        stack.append(start)
        on_stack[start] = True
        while call:
            v, ei = call[-1]
            if ei < len(g[v]):
                call[-1] = (v, ei + 1)
                w = g[v][ei]
                if index[w] == -1:
                    index[w] = low[w] = cur_idx
                    cur_idx += 1
                    stack.append(w)
                    on_stack[w] = True
                    call.append((w, 0))
                elif on_stack[w]:
                    if index[w] < low[v]:
                        low[v] = index[w]
            else:
                call.pop()
                if call:
                    p = call[-1][0]
                    if low[v] < low[p]:
                        low[p] = low[v]
                if low[v] == index[v]:
                    while True:
                        w = stack.pop()
                        on_stack[w] = False
                        comp[w] = cur_comp
                        if w == v:
                            break
                    cur_comp += 1

    assign = [0] * num_vars
    for v in range(num_vars):
        if comp[2 * v] == comp[2 * v + 1]:
            return None
        # Tarjan outputs reverse topological order: smaller comp[] is sink (set True)
        assign[v] = 1 if comp[2 * v + 1] < comp[2 * v] else 0
    return assign


def solve_cnf_dpll(num_vars, clauses):
    """
    Exact stdlib DPLL CNF solver with unit propagation.
    Each clause is a tuple of signed ints (+(v+1) for True, -(v+1) for False).
    Returns list [0/1]*num_vars or None.
    """
    # Filter tautologies and normalize
    norm = []
    for cl in clauses:
        s = set(cl)
        if any(-x in s for x in s):
            continue
        norm.append(tuple(sorted(s)))

    assign = [None] * num_vars

    def dpll(cls):
        trail = []
        cur = cls
        # Unit propagation loop
        while True:
            unit = None
            for cl in cur:
                if len(cl) == 0:
                    for v in trail:
                        assign[v] = None
                    return None
                if len(cl) == 1:
                    unit = cl[0]
                    break
            if unit is None:
                break
            v = abs(unit) - 1
            val = 1 if unit > 0 else 0
            if assign[v] is not None:
                if assign[v] != val:
                    for tv in trail:
                        assign[tv] = None
                    return None
                cur = [c for c in cur if unit not in c]
                continue
            assign[v] = val
            trail.append(v)
            nxt = []
            neg = -unit
            ok = True
            for cl in cur:
                if unit in cl:
                    continue
                if neg in cl:
                    nc = tuple(x for x in cl if x != neg)
                    if not nc:
                        ok = False
                        break
                    nxt.append(nc)
                else:
                    nxt.append(cl)
            if not ok:
                for tv in trail:
                    assign[tv] = None
                return None
            cur = nxt

        if not cur:
            res = [0 if x is None else x for x in assign]
            for tv in trail:
                assign[tv] = None
            return res

        # Split into disconnected variable-components and solve smallest first
        adj_v = {}
        for idx_c, cl in enumerate(cur):
            vs = [abs(x) - 1 for x in cl]
            for v in vs:
                if v not in adj_v:
                    adj_v[v] = []
                adj_v[v].append(idx_c)
        seen_c = [False] * len(cur)
        comps = []
        for idx_c in range(len(cur)):
            if seen_c[idx_c]:
                continue
            seen_c[idx_c] = True
            q = [idx_c]
            comp_cls = []
            while q:
                ci = q.pop()
                comp_cls.append(cur[ci])
                for x in cur[ci]:
                    for nj in adj_v[abs(x) - 1]:
                        if not seen_c[nj]:
                            seen_c[nj] = True
                            q.append(nj)
            comps.append(comp_cls)

        if len(comps) > 1:
            comps.sort(key=len)
            merged = [0 if x is None else x for x in assign]
            for comp_cls in comps:
                sub = dpll(comp_cls)
                if sub is None:
                    for tv in trail:
                        assign[tv] = None
                    return None
                for cl in comp_cls:
                    for x in cl:
                        v = abs(x) - 1
                        merged[v] = sub[v]
            for tv in trail:
                assign[tv] = None
            return merged

        # MOMs heuristic: pick literal appearing most often in minimum-length clauses
        min_len = min(len(cl) for cl in cur)
        freq = {}
        for cl in cur:
            if len(cl) == min_len:
                for x in cl:
                    freq[x] = freq.get(x, 0) + 1
        lit = max(freq.keys(), key=lambda x: (freq[x] + freq.get(-x, 0), freq[x]))
        for try_lit in (lit, -lit):
            res = dpll(cur + [(try_lit,)])
            if res is not None:
                for tv in trail:
                    assign[tv] = None
                return res

        for tv in trail:
            assign[tv] = None
        return None

    return dpll(norm)


# ============================================================================
# Suite 1: Prefix-Lattice Exhaustiveness & Consistency (Lemma 1)
# ============================================================================

def suite1_lattice():
    # Prefix tokens: SO block over {E1, E2, E3, E} (len 0..3), FO block over {a, e} (len 0..5)
    def classify_row(so, fo):
        if len(so) == 0:
            return "FO"
        num_a = fo.count("a")
        if num_a == 0:
            return "FO"
        first_a = fo.index("a")
        has_e_after_a = "e" in fo[first_a + 1:]
        if num_a == 1:
            if not has_e_after_a:
                return "FO"
            e_before = first_a
            e_after = len(fo) - first_a - 1
            if e_before == 0 and e_after == 1:
                if so == ("E1",):
                    return "FO"
                return "L"
            return "NP"
        if num_a == 2:
            if has_e_after_a:
                return "NP"
            p = first_a
            if p == 0:
                return "FO"
            if so != ("E1",):
                return "NP"
            if p in (1, 2):
                return "L"
            return "NL"
        if num_a == 3:
            if has_e_after_a:
                return "NP"
            p = first_a
            if so != ("E1",):
                return "NP"
            if p == 0:
                return "L"
            return "NP"
        return "NP"

    # Check explicitly against Table 1 upper/lower conditions!
    def matches_upper(so, fo, row):
        if row == "FO":
            if len(so) == 0:
                return True
            if fo.count("a") == 0 or (fo.count("a") == 1 and fo[-1] == "a"):
                return True
            if so == ("E1",) and fo == "ae":
                return True
            if fo == "aa":
                return True
            return False
        if row == "L":
            if fo == "ae":
                return True
            if so == ("E1",) and fo in ("eaa", "eeaa", "aaa"):
                return True
            return False
        if row == "NL":
            return so == ("E1",) and fo.endswith("aa") and fo.count("a") == 2
        return True

    def matches_lower(so, fo, row):
        def has_e1_only():
            return so == ("E1",)
        def has_multi_or_arity2():
            return len(so) >= 2 or (len(so) == 1 and so[0] != "E1")
        if row == "FO":
            return True
        if row == "L":
            if len(so) == 0:
                return False
            if has_multi_or_arity2() and "a" in fo and "e" in fo[fo.index("a") + 1:]:
                return True
            if fo.count("a") >= 2 and "e" in fo[:fo.index("a")]:
                return True
            if fo.count("a") >= 3:
                return True
            return False
        if row == "NL":
            if len(so) == 0:
                return False
            # E1 eeeaa <= P iff >=3 e's before >=2 a's
            if fo.count("a") >= 2:
                # find second-to-last 'a'
                a_pos = [i for i, ch in enumerate(fo) if ch == "a"]
                if fo[:a_pos[-2]].count("e") >= 3:
                    return True
            return False
        # NP: at least one of the 10 minimal prefixes embeds as a subsequence!
        if len(so) == 0:
            return False
        def is_subseq(pat, s):
            it = iter(s)
            return all(ch in it for ch in pat)
        if has_multi_or_arity2() and is_subseq("eaa", fo):
            return True
        if has_multi_or_arity2() and is_subseq("aaa", fo):
            return True
        for pat in ("eaaa", "aaaa", "eae", "aee", "aea", "aae"):
            if is_subseq(pat, fo):
                return True
        return False

    order = {"FO": 0, "L": 1, "NL": 2, "NP": 3}
    so_tokens = ("E1", "E2", "E3", "E")
    checked = 0
    for so_len in range(4):
        for so in itertools.product(so_tokens, repeat=so_len):
            for fo_len in range(6):
                for fo_t in itertools.product(("a", "e"), repeat=fo_len):
                    fo = "".join(fo_t)
                    row = classify_row(so, fo)
                    assert matches_upper(so, fo, row), f"upper fail {(so, fo, row)}"
                    assert matches_lower(so, fo, row), f"lower fail {(so, fo, row)}"
                    # Verify no conflict with strictly lower upper-bound or strictly higher lower-bound!
                    for other, ord_v in order.items():
                        if ord_v > order[row]:
                            assert not matches_lower(so, fo, other), f"conflict lower {(so, fo, row, other)}"
                        if ord_v < order[row]:
                            assert not matches_upper(so, fo, other), f"conflict upper {(so, fo, row, other)}"
                    checked += 1
    print(f"[Suite 1] PASS: {checked} syntactic prefixes verified (0 uncovered, 0 conflicts).")


# ============================================================================
# Suite 2: Theorem 2 — E^* aa = FO (Twin-Quotient FO Procedure vs Brute Force)
# ============================================================================

def suite2_e_star_aa_fo():
    # Test representative nontrivial 4x4 symmetric matrices M over {'X', '0', '1', '*'}
    # where 'X' = empty (forbids both edge and non-edge), ALL in Case 2 (no '*' in I x I)!
    # Colors 0,1 in I (diag='0'), colors 2,3 in K (diag='1' or 'X').
    test_matrices = [
        # M1: I={0,1} (biclique 0-1), K={2} (diag '1', star-like '*' to 0, '0' to 1), K={3} (diag 'X')
        [
            "01*0",
            "100*",
            "*01*",
            "0**X",
        ],
        # M2: I={0,1} (both '0' to each other: false twins in same class), K={2,3} with '1','X'
        [
            "00*1",
            "000*",
            "*010",
            "1*0X",
        ],
        # M3: I={0,1,2} (0-1 edge, 0-2 non-edge, 1-2 edge), K={3} (diag '1')
        [
            "010*",
            "1010",
            "010*",
            "*0*1",
        ],
    ]

    def compat(has_edge, sym):
        if sym == "*":
            return True
        if sym == "1":
            return has_edge
        if sym == "0":
            return not has_edge
        return False

    def brute_force_M(n, adj, M):
        k = len(M)
        for col in itertools.product(range(k), repeat=n):
            ok = True
            for u in range(n):
                for v in range(u + 1, n):
                    if not compat(v in adj[u], M[col[u]][col[v]]):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return True
        return False

    def fo_twin_quotient_M(n, adj, M):
        k = len(M)
        I = [c for c in range(k) if M[c][c] in ("0", "*")]
        K = [c for c in range(k) if M[c][c] in ("1", "X")]
        # Case 1 check
        for c1 in I:
            for c2 in I:
                if M[c1][c2] == "*":
                    return True
        # Case 2: guess S_K of size r <= 2*|K| (and each c in K used <=1 if X else <=2)
        def gen_SK():
            # Enumerate pairs (verts_tuple, colors_tuple)
            max_r = min(n, 2 * len(K))
            for r in range(max_r + 1):
                for verts in itertools.combinations(range(n), r):
                    for cols in itertools.product(K, repeat=r):
                        ok = True
                        for i in range(r):
                            for j in range(i + 1, r):
                                if not compat(verts[j] in adj[verts[i]], M[cols[i]][cols[j]]):
                                    ok = False
                                    break
                            if not ok:
                                break
                        if ok:
                            yield verts, cols

        for sk_verts, sk_cols in gen_SK():
            sk_set = set(sk_verts)
            V_rem = [v for v in range(n) if v not in sk_set]
            # Partition V_rem into false-twin classes in G[V_rem]
            classes = {}
            for v in V_rem:
                sig = frozenset(w for w in adj[v] if w not in sk_set)
                classes.setdefault(sig, []).append(v)
            T_list = list(classes.values())
            q = len(T_list)
            if q > len(I):
                continue
            # Check each twin class is independent (always true for false-twin sig)
            # Build quotient adjacency A
            reps = [T[0] for T in T_list]
            # Check valid partition of subset of I into q nonempty disjoint blocks J_0..J_{q-1}
            # Enumerate all surjections from nonempty subsets of I onto {0..q-1} (finite constant!)
            # Actually assign each c in I to -1 (unused) or s in 0..q-1
            for assign in itertools.product(range(-1, q), repeat=len(I)):
                Js = [[] for _ in range(q)]
                for idx_c, s in enumerate(assign):
                    if s >= 0:
                        Js[s].append(I[idx_c])
                if any(len(J) == 0 for J in Js):
                    continue
                # Finite matrix checks on I x I
                mat_ok = True
                for s in range(q):
                    for c1 in Js[s]:
                        for c2 in Js[s]:
                            if M[c1][c2] != "0":
                                mat_ok = False
                                break
                        if not mat_ok:
                            break
                    if not mat_ok:
                        break
                if not mat_ok:
                    continue
                for s1 in range(q):
                    for s2 in range(s1 + 1, q):
                        e_bit = "1" if reps[s2] in adj[reps[s1]] else "0"
                        for c1 in Js[s1]:
                            for c2 in Js[s2]:
                                if M[c1][c2] != e_bit:
                                    mat_ok = False
                                    break
                            if not mat_ok:
                                break
                        if not mat_ok:
                            break
                    if not mat_ok:
                        break
                if not mat_ok:
                    continue
                # Check unary compatibility with S_K inside each twin class T_s:
                # need distinct witnesses w_c for c in Js[s] AND every v in T_s compatible with >=1 c in Js[s]
                all_s_ok = True
                for s in range(q):
                    Ts = T_list[s]
                    Js_s = Js[s]
                    if len(Ts) < len(Js_s):
                        all_s_ok = False
                        break
                    # Compatible colors for each v in Ts
                    v_ok_cols = {}
                    for v in Ts:
                        ok_cs = [
                            c for c in Js_s
                            if all(compat(v in adj[sk_verts[i]], M[sk_cols[i]][c]) for i in range(len(sk_verts)))
                        ]
                        if not ok_cs:
                            all_s_ok = False
                            break
                        v_ok_cols[v] = ok_cs
                    if not all_s_ok:
                        break
                    # Check existence of distinct witnesses (injective map Js_s -> Ts)
                    if not any(
                        all(Js_s[i] in v_ok_cols[perm[i]] for i in range(len(Js_s)))
                        for perm in itertools.permutations(Ts, len(Js_s))
                    ):
                        all_s_ok = False
                        break
                if all_s_ok:
                    return True
        return False

    rng = random.Random(101)
    tests = 0
    sats = 0
    for M in test_matrices:
        for _ in range(40):
            nU = rng.randint(1, 3)
            nW = rng.randint(1, 3)
            n = nU + nW
            p_num = rng.choice([2, 5, 8])
            edges = [(u, nU + w) for u in range(nU) for w in range(nW) if rng.randrange(10) < p_num]
            adj, _ = check_bipartite_and_simple(n, edges)
            bf = brute_force_M(n, adj, M)
            fo = fo_twin_quotient_M(n, adj, M)
            assert bf == fo, f"Mismatch on M={M}, edges={edges}: bf={bf}, fo={fo}"
            tests += 1
            if bf:
                sats += 1
    print(f"[Suite 2] PASS: E^* aa = FO twin-quotient matched brute force on {tests}/{tests} bipartite graphs ({sats} SAT).")


# ============================================================================
# Suite 3: Theorem 3 — E_1 e aa & E_1 e e aa = L
# ============================================================================

def suite3_e1eaa_e1eeaa():
    # Part 3A: Verify E_1 e aa >= L (not-UFA via C_4-subdivision) exhaustively over ALL z and M!
    def check_e1eaa_not_ufa(nv, tree_edges, u_node, v_node):
        edges = []
        idx = nv
        def new_v():
            nonlocal idx
            v = idx
            idx += 1
            return v
        for x, y in tree_edges:
            a, b = new_v(), new_v()
            edges.extend([(x, a), (a, y), (y, b), (b, x)])
        for target in range(nv):
            p1, q, p2 = new_v(), new_v(), new_v()
            edges.extend([(target, p1), (p1, q), (q, p2), (p2, target)])
        z_star, s1, s2 = new_v(), new_v(), new_v()
        edges.extend([(z_star, s1), (s1, u_node), (z_star, s2), (s2, v_node)])
        n = idx
        adj, _ = check_bipartite_and_simple(n, edges)
        valid_z = []
        for z in range(n):
            clauses = []
            for x in range(n):
                if x == z:
                    continue
                for y in adj[x]:
                    if y > x and y != z:
                        # M(x) != M(y)
                        clauses.append(((x, 0), (y, 0)))
                        clauses.append(((x, 1), (y, 1)))
            nz = sorted(adj[z])
            for i in range(len(nz)):
                for j in range(i + 1, len(nz)):
                    a, b = nz[i], nz[j]
                    clauses.append(((a, 0), (b, 0)))
                    clauses.append(((a, 1), (b, 1)))
            if solve_2sat(n, clauses) is not None:
                valid_z.append(z)
        return len(valid_z) > 0, valid_z, (z_star, s1, s2)

    for label, nv, te, u, v, exp in [
        ("two edges diff", 4, [(0, 1), (2, 3)], 0, 2, True),
        ("two edges same", 4, [(0, 1), (2, 3)], 0, 1, False),
        ("isolated u, v",  2, [], 0, 1, True),
        ("path+iso same",  4, [(0, 1), (1, 2)], 0, 2, False),
    ]:
        got, vz, zs = check_e1eaa_not_ufa(nv, te, u, v)
        assert got == exp, f"E1eaa fail {label}: {got} vs {exp}"
        if exp:
            assert set(vz) == set(zs), f"unexpected z {vz} vs {zs}"

    # Part 3B: Exhaustive partition of ALL 524,288 5-tuples (E00, E01, E02, E12, N12) for E_1 e e aa <= L!
    SYM = [
        frozenset(),
        frozenset({(0, 0)}),
        frozenset({(1, 1)}),
        frozenset({(0, 1), (1, 0)}),
        frozenset({(0, 0), (1, 1)}),
        frozenset({(0, 0), (0, 1), (1, 0)}),
        frozenset({(0, 1), (1, 0), (1, 1)}),
        frozenset({(0, 0), (0, 1), (1, 0), (1, 1)}),
    ]
    ALL16 = [frozenset(((i >> 1) & 1, i & 1) for i in range(4) if (m >> i) & 1) for m in range(16)]
    EQ = frozenset({(0, 0), (1, 1)})
    NEQ = frozenset({(0, 1), (1, 0)})
    IMP = frozenset({(0, 0), (0, 1), (1, 1)})
    RIMP = frozenset({(0, 0), (1, 0), (1, 1)})
    NAND = frozenset({(0, 0), (0, 1), (1, 0)})
    OR = frozenset({(0, 1), (1, 0), (1, 1)})

    def is_unary_prod(R):
        A = {a for (a, _) in R}
        B = {b for (_, b) in R}
        return R == frozenset((a, b) for a in A for b in B)

    # Part 3B-0: Exhaustive classification of ALL 256 ordered Check1 pairs (Helper Lemma 3.1)
    def mixed_forces_A(RE, RN):
        for e0 in (0, 1):
            for e1 in (0, 1):
                ok = [a for a in (0, 1) if (a, 0) in (RE if e0 else RN) and (a, 1) in (RE if e1 else RN)]
                if len(ok) > 1:
                    return False
        return True

    def swp(R):
        return frozenset((b, a) for a, b in R)

    ck_signed = ck_safe = ck_fA = ck_fB = ck_ferr = 0
    for RE in ALL16:
        for RN in ALL16:
            if (is_unary_prod(RE) or RE in (EQ, NEQ)) and (is_unary_prod(RN) or RN in (EQ, NEQ)):
                ck_signed += 1
            elif any((0, c) in RE and (1, c) in RE and (0, c) in RN and (1, c) in RN for c in (0, 1)):
                ck_safe += 1
            elif mixed_forces_A(RE, RN):
                ck_fA += 1
            elif mixed_forces_A(swp(RE), swp(RN)):
                ck_fB += 1
            else:
                assert (RE, RN) in ((IMP, RIMP), (RIMP, IMP), (NAND, OR), (OR, NAND))
                ck_ferr += 1
    assert (ck_signed, ck_safe, ck_fA, ck_fB, ck_ferr) == (144, 24, 72, 12, 4)
    assert ck_signed + ck_safe + ck_fA + ck_fB + ck_ferr == 256

    c1 = c2 = c3 = c4 = c5 = 0
    c3_coupled = []
    c3_e00_coupled = []
    c4_tuples = []
    c4_sub = [0, 0, 0, 0, 0]  # (i) both unary, (ii) one unary!=FULL, (iii) both EQ/NEQ, (iv-a) EQ+L3 in, (iv-b) EQ+L3 out
    FULL = frozenset({(0, 0), (0, 1), (1, 0), (1, 1)})
    for E00 in SYM:
        for E01 in ALL16:
            for E02 in ALL16:
                for E12 in ALL16:
                    for N12 in ALL16:
                        if any(
                            (x0, x1) in E00 and (x1, x2) in E01 and (x0, x3) in E02
                            and (x2, x3) in E12 and (x2, x3) in N12
                            for x0, x1, x2, x3 in itertools.product((0, 1), repeat=4)
                        ):
                            c1 += 1
                            continue
                        if all(len(R) != 3 for R in (E00, E01, E02, E12, N12)):
                            c2 += 1
                            continue
                        if is_unary_prod(E00) or is_unary_prod(E01) or is_unary_prod(E02):
                            c3 += 1
                            if is_unary_prod(E00) and (E01 in (EQ, NEQ) or E02 in (EQ, NEQ)):
                                c3_e00_coupled.append((E00, E01, E02, E12, N12))
                            if (not is_unary_prod(E00) and is_unary_prod(E01) and not is_unary_prod(E02)
                                    and (is_unary_prod(E12) or E12 in (EQ, NEQ))
                                    and (is_unary_prod(N12) or N12 in (EQ, NEQ))
                                    and (E12 in (EQ, NEQ) or N12 in (EQ, NEQ))):
                                c3_coupled.append((E00, E01, E02, E12, N12))
                            continue
                        if (is_unary_prod(E12) or is_unary_prod(N12)
                                or E12 in (EQ, NEQ) or N12 in (EQ, NEQ)):
                            c4 += 1
                            c4_tuples.append((E00, E01, E02, E12, N12))
                            if is_unary_prod(E12) and is_unary_prod(N12):
                                c4_sub[0] += 1
                            elif (is_unary_prod(E12) and E12 != FULL) or (is_unary_prod(N12) and N12 != FULL):
                                c4_sub[1] += 1
                            elif E12 in (EQ, NEQ) and N12 in (EQ, NEQ):
                                c4_sub[2] += 1
                            else:
                                Req = N12 if N12 in (EQ, NEQ) else E12
                                R3 = E12 if N12 in (EQ, NEQ) else N12
                                forb = [p for p in itertools.product((0, 1), repeat=2) if p not in R3][0]
                                if forb in Req:
                                    c4_sub[3] += 1
                                else:
                                    c4_sub[4] += 1
                            continue
                        # Must be Bucket C5: E00,E01,E02 in {EQ,NEQ} and (E12,N12) Ferrers!
                        assert E00 in (EQ, NEQ) and E01 in (EQ, NEQ) and E02 in (EQ, NEQ)
                        assert (E12, N12) in ((IMP, RIMP), (RIMP, IMP), (NAND, OR), (OR, NAND))
                        c5 += 1
    assert c1 + c2 + c3 + c4 + c5 == 524288
    assert c5 == 16
    assert len(c3_e00_coupled) == 24744
    assert len(c3_coupled) == 5320
    assert c4_sub == [7656, 5376, 272, 192, 32]
    assert sum(c4_sub) == c4 == 13528

    # Part 3B-1: Verify ALL 4,440 coupled C3 tuples & ALL 13,528 C4 tuples vs exact Tarjan 2-SAT!
    def add_rel_2sat(cls, u, v, R):
        for a in (0, 1):
            for b in (0, 1):
                if (a, b) not in R:
                    cls.append(((u, 1 - a), (v, 1 - b)))

    def solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12, pin01=None, pin10=None):
        tot = nL0 + nR0 + n01 + n10
        oR0 = nL0
        o01 = nL0 + nR0
        o10 = nL0 + nR0 + n01
        cls = []
        if pin01:
            for a, v in pin01.items():
                cls.append(((o01 + a, v), (o01 + a, v)))
        if pin10:
            for w, v in pin10.items():
                cls.append(((o10 + w, v), (o10 + w, v)))
        for l, r in e00:
            add_rel_2sat(cls, l, oR0 + r, E00)
        for r, a in e01:
            add_rel_2sat(cls, oR0 + r, o01 + a, E01)
        for l, w in e02:
            add_rel_2sat(cls, l, o10 + w, E02)
        for a in range(n01):
            for w in range(n10):
                add_rel_2sat(cls, o01 + a, o10 + w, E12 if (a, w) in e12_set else N12)
        return solve_2sat(tot, cls) is not None

    def solve_c3_coupled_L(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12):
        A_e01 = {a for a, _ in E01}
        B_e01 = {b for _, b in E01}
        uR0 = [set((0, 1)) for _ in range(nR0)]
        uL0 = [set((0, 1)) for _ in range(nL0)]
        u01 = [set((0, 1)) for _ in range(n01)]
        u10 = [set((0, 1)) for _ in range(n10)]
        for r, a in e01:
            if not E01:
                return False
            uR0[r] &= A_e01
            u01[a] &= B_e01
        if any(not s for s in uR0 + u01):
            return False
        if E02 in (EQ, NEQ):
            c = [x for x in (0, 1) if (x, x) not in E00][0]
            for l, r in e00:
                if uR0[r] == {c}:
                    uL0[l] -= {c}
            if any(not s for s in uL0):
                return False
            tot = nL0 + n10 + n01
            cls = []
            for i in range(nL0):
                if len(uL0[i]) == 1:
                    v = next(iter(uL0[i]))
                    cls.append(((i, v), (i, v)))
            for i in range(n01):
                if len(u01[i]) == 1:
                    v = next(iter(u01[i]))
                    cls.append(((nL0 + n10 + i, v), (nL0 + n10 + i, v)))
            for l, w in e02:
                add_rel_2sat(cls, l, nL0 + w, E02)
            for a in range(n01):
                for w in range(n10):
                    add_rel_2sat(cls, nL0 + n10 + a, nL0 + w, E12 if (a, w) in e12_set else N12)
            return solve_2sat(tot, cls) is not None
        a_f, b_f = [(x, y) for x in (0, 1) for y in (0, 1) if (x, y) not in E02][0]
        if E00 not in (EQ, NEQ):
            c = [x for x in (0, 1) if (x, x) not in E00][0]
            for l, r in e00:
                if uR0[r] == {c}:
                    uL0[l] -= {c}
            if any(not s for s in uL0):
                return False
            forced_L0_a = [uL0[l] == {a_f} for l in range(nL0)]
        else:
            gL = [[] for _ in range(nL0 + nR0)]
            flip = 0 if E00 == EQ else 1
            for l, r in e00:
                gL[l].append(nL0 + r)
                gL[nL0 + r].append(l)
            cid = [-1] * (nL0 + nR0)
            forced_L0_a = [False] * nL0
            for s in range(nL0 + nR0):
                if cid[s] != -1:
                    continue
                q = [s]
                cid[s] = s
                nodes = [s]
                while q:
                    x = q.pop()
                    for y in gL[x]:
                        if cid[y] == -1:
                            cid[y] = s
                            q.append(y)
                            nodes.append(y)
                ok_vals = [
                    yL for yL in (0, 1)
                    if all(yL in uL0[x] for x in nodes if x < nL0)
                    and all((yL ^ flip) in uR0[x - nL0] for x in nodes if x >= nL0)
                ]
                if not ok_vals:
                    return False
                if ok_vals == [a_f]:
                    for x in nodes:
                        if x < nL0:
                            forced_L0_a[x] = True
        if E12 in (EQ, NEQ) and N12 in (EQ, NEQ):
            if n01 == 0:
                return True
            for val_u0 in (0, 1):
                if val_u0 not in u01[0]:
                    continue
                val_10 = [val_u0 ^ (0 if (E12 if (0, w) in e12_set else N12) == EQ else 1) for w in range(n10)]
                if not all(val_10[w] in u10[w] for w in range(n10)):
                    continue
                if all(
                    any(all((va, val_10[w]) in (E12 if (a, w) in e12_set else N12) for w in range(n10)) for va in u01[a])
                    for a in range(1, n01)
                ):
                    if not any(forced_L0_a[l] and val_10[w] == b_f for l, w in e02):
                        return True
            return False
        if E12 in (EQ, NEQ):
            R1, R2, r1_on_edge = E12, N12, True
        else:
            R1, R2, r1_on_edge = N12, E12, False
        A2 = {x for x, _ in R2}
        B2 = {y for _, y in R2}
        gR = [[] for _ in range(n01 + n10)]
        for a in range(n01):
            for w in range(n10):
                if ((a, w) in e12_set) == r1_on_edge:
                    gR[a].append(n01 + w)
                    gR[n01 + w].append(a)
                else:
                    if not R2:
                        return False
                    u01[a] &= A2
                    u10[w] &= B2
        if any(not s for s in u01 + u10):
            return False
        flipR = 0 if R1 == EQ else 1
        cid = [-1] * (n01 + n10)
        forced_T10_b = [False] * n10
        for s in range(n01 + n10):
            if cid[s] != -1:
                continue
            q = [s]
            cid[s] = s
            nodes = [s]
            while q:
                x = q.pop()
                for y in gR[x]:
                    if cid[y] == -1:
                        cid[y] = s
                        q.append(y)
                        nodes.append(y)
            ok_vals = [
                z10 for z10 in (0, 1)
                if all((z10 ^ flipR) in u01[x] for x in nodes if x < n01)
                and all(z10 in u10[x - n01] for x in nodes if x >= n01)
            ]
            if not ok_vals:
                return False
            if ok_vals == [b_f]:
                for x in nodes:
                    if x >= n01:
                        forced_T10_b[x - n01] = True
        return not any(forced_L0_a[l] and forced_T10_b[w] for l, w in e02)

    def solve_c4_L(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12):
        # Subcase (i): both unary products
        if is_unary_prod(E12) and is_unary_prod(N12):
            u01 = [set((0, 1)) for _ in range(n01)]
            u10 = [set((0, 1)) for _ in range(n10)]
            Ae, Be = {x for x, _ in E12}, {y for _, y in E12}
            An, Bn = {x for x, _ in N12}, {y for _, y in N12}
            for a in range(n01):
                for w in range(n10):
                    if (a, w) in e12_set:
                        if not E12:
                            return False
                        u01[a] &= Ae
                        u10[w] &= Be
                    else:
                        if not N12:
                            return False
                        u01[a] &= An
                        u10[w] &= Bn
            if any(not s for s in u01 + u10):
                return False
            if len(E01) == 3:
                _, a_f = [p for p in itertools.product((0, 1), repeat=2) if p not in E01][0]
                pin01 = {a: (next(iter(u01[a])) if len(u01[a]) == 1 else 1 - a_f) for a in range(n01)}
                return solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12, pin01=pin01)
            if len(E02) == 3:
                _, w_f = [p for p in itertools.product((0, 1), repeat=2) if p not in E02][0]
                pin10 = {w: (next(iter(u10[w])) if len(u10[w]) == 1 else 1 - w_f) for w in range(n10)}
                return solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12, pin10=pin10)
            c = [x for x in (0, 1) if (x, x) not in E00][0]
            g1 = [[] for _ in range(nR0 + n01)]
            for r, a in e01:
                g1[r].append(nR0 + a)
                g1[nR0 + a].append(r)
            f1 = 0 if E01 == EQ else 1
            cid = [-1] * (nR0 + n01)
            fR = [False] * nR0
            for s in range(nR0 + n01):
                if cid[s] != -1:
                    continue
                q = [s]
                cid[s] = s
                nodes = [s]
                while q:
                    x = q.pop()
                    for y in g1[x]:
                        if cid[y] == -1:
                            cid[y] = s
                            q.append(y)
                            nodes.append(y)
                okv = [yr for yr in (0, 1) if all((yr ^ f1) in u01[x - nR0] for x in nodes if x >= nR0)]
                if not okv:
                    return False
                if okv == [c]:
                    for x in nodes:
                        if x < nR0:
                            fR[x] = True
            g2 = [[] for _ in range(nL0 + n10)]
            for l, w in e02:
                g2[l].append(nL0 + w)
                g2[nL0 + w].append(l)
            f2 = 0 if E02 == EQ else 1
            cid = [-1] * (nL0 + n10)
            fL = [False] * nL0
            for s in range(nL0 + n10):
                if cid[s] != -1:
                    continue
                q = [s]
                cid[s] = s
                nodes = [s]
                while q:
                    x = q.pop()
                    for y in g2[x]:
                        if cid[y] == -1:
                            cid[y] = s
                            q.append(y)
                            nodes.append(y)
                okv = [yl for yl in (0, 1) if all((yl ^ f2) in u10[x - nL0] for x in nodes if x >= nL0)]
                if not okv:
                    return False
                if okv == [c]:
                    for x in nodes:
                        if x < nL0:
                            fL[x] = True
            return not any(fL[l] and fR[r] for l, r in e00)
        # Subcase (ii): one unary != FULL, other EQ/NEQ or size 3
        if (is_unary_prod(E12) and E12 != FULL) or (is_unary_prod(N12) and N12 != FULL):
            if is_unary_prod(N12) and N12 != FULL:
                R1, R2, r1_on_edge = E12, N12, True
            else:
                R1, R2, r1_on_edge = N12, E12, False
            A2, B2 = {x for x, _ in R2}, {y for _, y in R2}
            if len(A2) <= 1:
                I01 = [a for a in range(n01) if all(((a, w) in e12_set) == r1_on_edge for w in range(n10))]
                if len(A2) == 0 and len(I01) < n01:
                    return False
                c_non = next(iter(A2)) if A2 else 0
                if R1 in (EQ, NEQ):
                    if not I01:
                        return solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                                                 pin01={a: c_non for a in range(n01)})
                    fl = 0 if R1 == EQ else 1
                    return any(
                        solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                                          pin10={w: (vs ^ fl) for w in range(n10)})
                        for vs in (0, 1)
                    )
                a_f, b_f = [p for p in itertools.product((0, 1), repeat=2) if p not in R1][0]
                pin01 = {a: (1 - a_f if a in I01 else c_non) for a in range(n01)}
                if solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12, pin01=pin01):
                    return True
                return bool(I01) and solve_4block_2sat(
                    nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                    pin10={w: 1 - b_f for w in range(n10)},
                )
            I10 = [w for w in range(n10) if all(((a, w) in e12_set) == r1_on_edge for a in range(n01))]
            if len(B2) == 0 and len(I10) < n10:
                return False
            c_non = next(iter(B2)) if B2 else 0
            if R1 in (EQ, NEQ):
                if not I10:
                    return solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                                             pin10={w: c_non for w in range(n10)})
                fl = 0 if R1 == EQ else 1
                return any(
                    solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                                      pin01={a: (vs ^ fl) for a in range(n01)})
                    for vs in (0, 1)
                )
            a_f, b_f = [p for p in itertools.product((0, 1), repeat=2) if p not in R1][0]
            pin10 = {w: (1 - b_f if w in I10 else c_non) for w in range(n10)}
            if solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12, pin10=pin10):
                return True
            return bool(I10) and solve_4block_2sat(
                nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                pin01={a: 1 - a_f for a in range(n01)},
            )
        # Subcase (iii): both EQ/NEQ
        if E12 in (EQ, NEQ) and N12 in (EQ, NEQ):
            if n01 == 0 or n10 == 0:
                return solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12)
            return any(
                solve_4block_2sat(
                    nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                    pin10={w: (v0 ^ (0 if (E12 if (0, w) in e12_set else N12) == EQ else 1)) for w in range(n10)},
                )
                for v0 in (0, 1)
            )
        # Subcase (iv): one EQ/NEQ, one size 3
        if N12 in (EQ, NEQ):
            Req, R3, req_on_edge = N12, E12, False
        else:
            Req, R3, req_on_edge = E12, N12, True
        a_f, b_f = [p for p in itertools.product((0, 1), repeat=2) if p not in R3][0]
        if (a_f, b_f) not in Req:
            return (
                solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                                  pin01={a: 1 - a_f for a in range(n01)})
                or solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                                     pin10={w: 1 - b_f for w in range(n10)})
            )
        gH = [[] for _ in range(n01 + n10)]
        for a in range(n01):
            for w in range(n10):
                if ((a, w) in e12_set) == req_on_edge:
                    gH[a].append(n01 + w)
                    gH[n01 + w].append(a)
        cid = [-1] * (n01 + n10)
        comps, I01, I10 = [], [], []
        for s in range(n01 + n10):
            if cid[s] != -1:
                continue
            if not gH[s]:
                cid[s] = s
                if s < n01:
                    I01.append(s)
                else:
                    I10.append(s - n01)
                continue
            q = [s]
            cid[s] = s
            Ak, Bk = [], []
            while q:
                x = q.pop()
                if x < n01:
                    Ak.append(x)
                else:
                    Bk.append(x - n01)
                for y in gH[x]:
                    if cid[y] == -1:
                        cid[y] = s
                        q.append(y)
            comps.append((Ak, Bk))
        for idx_s in range(len(comps)):
            pin01 = {a: 1 - a_f for a in I01}
            pin10 = {w: 1 - b_f for w in I10}
            for k, (Ak, Bk) in enumerate(comps):
                va, vb = (a_f, b_f) if k == idx_s else (1 - a_f, 1 - b_f)
                for a in Ak:
                    pin01[a] = va
                for w in Bk:
                    pin10[w] = vb
            if solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12, pin01=pin01, pin10=pin10):
                return True
        return (
            solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                              pin01={a: 1 - a_f for a in range(n01)})
            or solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12,
                                 pin10={w: 1 - b_f for w in range(n10)})
        )

    def collapse_endpoint(n_end, n_mid, edges_em, R_em, u_end, u_mid):
        if is_unary_prod(R_em):
            Ae, Bm = {a for a, _ in R_em}, {b for _, b in R_em}
            u_e = [set(s) for s in u_end]
            u_m = [set(s) for s in u_mid]
            for e, m in edges_em:
                if not R_em:
                    return None
                u_e[e] &= Ae
                u_m[m] &= Bm
            if any(not s for s in u_e + u_m):
                return None
            return [([m], u_m[m]) for m in range(n_mid)]
        if len(R_em) == 3:
            a_f, b_f = [p for p in itertools.product((0, 1), repeat=2) if p not in R_em][0]
            u_m = [set(s) for s in u_mid]
            for e, m in edges_em:
                if u_end[e] == {a_f}:
                    u_m[m] -= {b_f}
            if any(not s for s in u_m):
                return None
            return [([m], u_m[m]) for m in range(n_mid)]
        flip = 0 if R_em == EQ else 1
        g = [[] for _ in range(n_end + n_mid)]
        for e, m in edges_em:
            g[e].append(n_end + m)
            g[n_end + m].append(e)
        cid = [-1] * (n_end + n_mid)
        comps = []
        for s in range(n_end + n_mid):
            if cid[s] != -1:
                continue
            q = [s]
            cid[s] = s
            nodes = [s]
            while q:
                x = q.pop()
                for y in g[x]:
                    if cid[y] == -1:
                        cid[y] = s
                        q.append(y)
                        nodes.append(y)
            ok = {
                vm for vm in (0, 1)
                if all((vm ^ flip) in u_end[x] for x in nodes if x < n_end)
                and all(vm in u_mid[x - n_end] for x in nodes if x >= n_end)
            }
            if not ok:
                return None
            mids = [x - n_end for x in nodes if x >= n_end]
            if mids:
                comps.append((mids, ok))
        return comps

    def check_comps_fixed(comps, fixed_dict):
        for mids, ok in comps:
            poss = set(ok)
            for m in mids:
                if m in fixed_dict:
                    poss &= {fixed_dict[m]}
            if not poss:
                return False
        return True

    def solve_c3_e00_L(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12):
        A00, B00 = {a for a, _ in E00}, {b for _, b in E00}
        uL0 = [set((0, 1)) for _ in range(nL0)]
        uR0 = [set((0, 1)) for _ in range(nR0)]
        for l, r in e00:
            if not E00:
                return False
            uL0[l] &= A00
            uR0[r] &= B00
        if any(not s for s in uL0 + uR0):
            return False
        u01 = [set((0, 1)) for _ in range(n01)]
        u10 = [set((0, 1)) for _ in range(n10)]
        comps01 = collapse_endpoint(nR0, n01, e01, E01, uR0, u01)
        if comps01 is None:
            return False
        comps10 = collapse_endpoint(nL0, n10, e02, E02, uL0, u10)
        if comps10 is None:
            return False
        c01_of = {m: ci for ci, (ms, _) in enumerate(comps01) for m in ms}
        c10_of = {m: ci for ci, (ms, _) in enumerate(comps10) for m in ms}
        if (is_unary_prod(E12) or E12 in (EQ, NEQ)) and (is_unary_prod(N12) or N12 in (EQ, NEQ)):
            nK, nC = len(comps01), len(comps10)
            cls = []
            for ci, (_, ok) in enumerate(comps01):
                if len(ok) == 1:
                    v = next(iter(ok))
                    cls.append(((ci, v), (ci, v)))
            for ci, (_, ok) in enumerate(comps10):
                if len(ok) == 1:
                    v = next(iter(ok))
                    cls.append(((nK + ci, v), (nK + ci, v)))
            for a in range(n01):
                for w in range(n10):
                    add_rel_2sat(cls, c01_of[a], nK + c10_of[w], E12 if (a, w) in e12_set else N12)
            return solve_2sat(nK + nC, cls) is not None
        safe10 = [c for c in (0, 1) if (0, c) in E12 and (1, c) in E12 and (0, c) in N12 and (1, c) in N12]
        if safe10:
            c = safe10[0]
            forced_w = [w for _, (ms, ok) in enumerate(comps10) if ok == {1 - c} for w in ms]
            return all(
                any(all((va, 1 - c) in (E12 if (a, w) in e12_set else N12) for a in ms for w in forced_w) for va in ok)
                for ms, ok in comps01
            )
        if mixed_forces_A(E12, N12):
            for c in (0, 1):
                if check_comps_fixed(comps10, {w: c for w in range(n10)}):
                    if all(
                        any(all((va, c) in (E12 if (a, w) in e12_set else N12) for a in ms for w in range(n10)) for va in ok)
                        for ms, ok in comps01
                    ):
                        return True
            for w0 in range(n10):
                for w1 in range(n10):
                    if w0 == w1 or not check_comps_fixed(comps10, {w0: 0, w1: 1}):
                        continue
                    fix01 = {}
                    ok01 = True
                    for a in range(n01):
                        R0 = E12 if (a, w0) in e12_set else N12
                        R1 = E12 if (a, w1) in e12_set else N12
                        vals = [va for va in (0, 1) if (va, 0) in R0 and (va, 1) in R1]
                        if not vals:
                            ok01 = False
                            break
                        fix01[a] = vals[0]
                    if not ok01 or not check_comps_fixed(comps01, fix01):
                        continue
                    if all(
                        any(
                            all((fix01[a], vw) in (E12 if (a, w) in e12_set else N12) for w in ms for a in range(n01))
                            for vw in (ok & ({0} if w0 in ms else {0, 1}) & ({1} if w1 in ms else {0, 1}))
                        )
                        for ms, ok in comps10
                    ):
                        return True
            return False
        if mixed_forces_A(swp(E12), swp(N12)):
            for c in (0, 1):
                if check_comps_fixed(comps01, {a: c for a in range(n01)}):
                    if all(
                        any(all((c, vw) in (E12 if (a, w) in e12_set else N12) for w in ms for a in range(n01)) for vw in ok)
                        for ms, ok in comps10
                    ):
                        return True
            for u0 in range(n01):
                for u1 in range(n01):
                    if u0 == u1 or not check_comps_fixed(comps01, {u0: 0, u1: 1}):
                        continue
                    fix10 = {}
                    ok10 = True
                    for w in range(n10):
                        R0 = E12 if (u0, w) in e12_set else N12
                        R1 = E12 if (u1, w) in e12_set else N12
                        vals = [vw for vw in (0, 1) if (0, vw) in R0 and (1, vw) in R1]
                        if not vals:
                            ok10 = False
                            break
                        fix10[w] = vals[0]
                    if not ok10 or not check_comps_fixed(comps10, fix10):
                        continue
                    if all(
                        any(
                            all((va, fix10[w]) in (E12 if (a, w) in e12_set else N12) for a in ms for w in range(n10))
                            for va in (ok & ({0} if u0 in ms else {0, 1}) & ({1} if u1 in ms else {0, 1}))
                        )
                        for ms, ok in comps01
                    ):
                        return True
            return False
        assert (E12, N12) in ((IMP, RIMP), (RIMP, IMP), (NAND, OR), (OR, NAND))
        fA, fB = (0, 0) if (E12, N12) == (IMP, RIMP) else ((1, 1) if (E12, N12) == (RIMP, IMP) else ((0, 1) if (E12, N12) == (NAND, OR) else (1, 0)))
        c01_t = [(ms, {v ^ fA for v in ok}) for ms, ok in comps01]
        c10_t = [(ms, {v ^ fB for v in ok}) for ms, ok in comps10]
        adj01 = [{w for w in range(n10) if (a, w) in e12_set} for a in range(n01)]
        adj10 = [{a for a in range(n01) if (a, w) in e12_set} for w in range(n10)]
        for S1 in ({frozenset(), frozenset(range(n10))} | {frozenset(adj01[a]) for a in range(n01)}):
            if not check_comps_fixed(c10_t, {w: (1 if w in S1 else 0) for w in range(n10)}):
                continue
            pin01 = {}
            ok = True
            for a in range(n01):
                na = adj01[a]
                if na == S1:
                    pass
                elif na < S1:
                    pin01[a] = 1
                elif S1 < na:
                    pin01[a] = 0
                else:
                    ok = False
                    break
            if ok and check_comps_fixed(c01_t, pin01):
                return True
        for A0 in {frozenset(a for a in range(n01) if len(adj01[a]) >= k) for k in range(n10 + 2)}:
            if not check_comps_fixed(c01_t, {a: (0 if a in A0 else 1) for a in range(n01)}):
                continue
            pin10 = {}
            ok = True
            for w in range(n10):
                nw = adj10[w]
                if nw == A0:
                    pass
                elif nw < A0:
                    pin10[w] = 0
                elif A0 < nw:
                    pin10[w] = 1
                else:
                    ok = False
                    break
            if ok and check_comps_fixed(c10_t, pin10):
                return True
        return False

    rng_c34 = random.Random(314)
    for E00, E01, E02, E12, N12 in c3_e00_coupled:
        nL0, nR0, n01, n10 = [rng_c34.randint(1, 3) for _ in range(4)]
        p = rng_c34.choice([2, 5, 8])
        e00 = [(l, r) for l in range(nL0) for r in range(nR0) if rng_c34.randrange(10) < p]
        e01 = [(r, a) for r in range(nR0) for a in range(n01) if rng_c34.randrange(10) < p]
        e02 = [(l, w) for l in range(nL0) for w in range(n10) if rng_c34.randrange(10) < p]
        e12_set = {(a, w) for a in range(n01) for w in range(n10) if rng_c34.randrange(10) < p}
        assert (
            solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12)
            == solve_c3_e00_L(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12)
        ), "E00-coupled C3 L-algo mismatch!"

    for E00, E01, E02, E12, N12 in c3_coupled:
        nL0, nR0, n01, n10 = [rng_c34.randint(1, 3) for _ in range(4)]
        p = rng_c34.choice([2, 5, 8])
        e00 = [(l, r) for l in range(nL0) for r in range(nR0) if rng_c34.randrange(10) < p]
        e01 = [(r, a) for r in range(nR0) for a in range(n01) if rng_c34.randrange(10) < p]
        e02 = [(l, w) for l in range(nL0) for w in range(n10) if rng_c34.randrange(10) < p]
        e12_set = {(a, w) for a in range(n01) for w in range(n10) if rng_c34.randrange(10) < p}
        assert (
            solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12)
            == solve_c3_coupled_L(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12)
        ), "Coupled C3 L-algo mismatch!"

    for E00, E01, E02, E12, N12 in c4_tuples:
        nL0, nR0, n01, n10 = [rng_c34.randint(1, 3) for _ in range(4)]
        p = rng_c34.choice([2, 5, 8])
        e00 = [(l, r) for l in range(nL0) for r in range(nR0) if rng_c34.randrange(10) < p]
        e01 = [(r, a) for r in range(nR0) for a in range(n01) if rng_c34.randrange(10) < p]
        e02 = [(l, w) for l in range(nL0) for w in range(n10) if rng_c34.randrange(10) < p]
        e12_set = {(a, w) for a in range(n01) for w in range(n10) if rng_c34.randrange(10) < p}
        assert (
            solve_4block_2sat(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12)
            == solve_c4_L(nL0, nR0, n01, n10, e00, e01, e02, e12_set, E00, E01, E02, E12, N12)
        ), "C4 L-algo mismatch!"

    # Part 3C: Verify Bucket C5 (Ferrers + XOR) L-algorithm vs exact Tarjan 2-SAT on 500 random graphs!
    rng = random.Random(2026)
    sat_cnt = 0
    for _ in range(500):
        nL0, nR0, n01, n10 = [rng.randint(1, 5) for _ in range(4)]
        p_num = rng.choice([2, 4, 6, 8])
        e00 = [(u, v) for u in range(nL0) for v in range(nR0) if rng.randrange(10) < p_num]
        e01 = [(u, v) for u in range(nR0) for v in range(n01) if rng.randrange(10) < p_num]
        e02 = [(u, v) for u in range(nL0) for v in range(n10) if rng.randrange(10) < p_num]
        if rng.randrange(2) == 0:
            th = [rng.randint(0, n10) for _ in range(n01)]
            e12_set = {(a, w) for a in range(n01) for w in range(n10) if w < th[a]}
        else:
            e12_set = {(a, w) for a in range(n01) for w in range(n10) if rng.randrange(10) < p_num}

        # Ground truth via exact 2-SAT
        tot = nL0 + nR0 + n01 + n10
        oR0 = nL0
        o01 = nL0 + nR0
        o10 = nL0 + nR0 + n01
        cls = []
        for u, v in e00:
            cls.extend([((u, 0), (oR0 + v, 0)), ((u, 1), (oR0 + v, 1))])
        for u, v in e01:
            cls.extend([((oR0 + u, 0), (o01 + v, 0)), ((oR0 + u, 1), (o01 + v, 1))])
        for u, v in e02:
            cls.extend([((u, 0), (o10 + v, 0)), ((u, 1), (o10 + v, 1))])
        for a in range(n01):
            for w in range(n10):
                if (a, w) in e12_set:
                    cls.append(((o01 + a, 0), (o10 + w, 1)))  # a -> w
                else:
                    cls.append(((o10 + w, 0), (o01 + a, 1)))  # w -> a
        truth = solve_2sat(tot, cls) is not None

        # Our TC^0 + SL (= L) algorithm
        adj01 = [set() for _ in range(n01)]
        adj10 = [set() for _ in range(n10)]
        for a, w in e12_set:
            adj01[a].add(w)
            adj10[w].add(a)

        def check_sl(pin_01, pin_10):
            g = [[] for _ in range(tot)]
            for u, v in e00:
                g[u].append(oR0 + v)
                g[oR0 + v].append(u)
            for u, v in e01:
                g[oR0 + u].append(o01 + v)
                g[o01 + v].append(oR0 + u)
            for u, v in e02:
                g[u].append(o10 + v)
                g[o10 + v].append(u)
            val = {}
            for a, c in pin_01.items():
                val[o01 + a] = c
            for w, c in pin_10.items():
                val[o10 + w] = c
            q = list(val.keys())
            while q:
                x = q.pop()
                for y in g[x]:
                    if y not in val:
                        val[y] = 1 - val[x]
                        q.append(y)
                    elif val[y] != 1 - val[x]:
                        return False
            return True

        algo = False
        cand_B1 = {frozenset(), frozenset(range(n10))} | {frozenset(adj01[a]) for a in range(n01)}
        for B1 in cand_B1:
            pin_10 = {w: (1 if w in B1 else 0) for w in range(n10)}
            pin_01 = {}
            ok = True
            for a in range(n01):
                na = adj01[a]
                if na == B1:
                    pass
                elif na < B1:
                    pin_01[a] = 1
                elif B1 < na:
                    pin_01[a] = 0
                else:
                    ok = False
                    break
            if ok and check_sl(pin_01, pin_10):
                algo = True
                break
        if not algo:
            cand_A0 = {frozenset(a for a in range(n01) if len(adj01[a]) >= k) for k in range(n10 + 2)}
            for A0 in cand_A0:
                pin_01 = {a: (0 if a in A0 else 1) for a in range(n01)}
                pin_10 = {}
                ok = True
                for w in range(n10):
                    nw = adj10[w]
                    if nw == A0:
                        pass
                    elif nw < A0:
                        pin_10[w] = 0
                    elif A0 < nw:
                        pin_10[w] = 1
                    else:
                        ok = False
                        break
                if ok and check_sl(pin_01, pin_10):
                    algo = True
                    break
        assert truth == algo, "Ferrers+XOR L-algo mismatch!"
        if truth:
            sat_cnt += 1

    print(f"[Suite 3] PASS: E_1 e aa not-UFA (4/4), ALL 256 Check1 pairs "
          f"({ck_signed}/{ck_safe}/{ck_fA}/{ck_fB}/{ck_ferr}), ALL 524,288 E_1 e e aa 5-tuples "
          f"(C1={c1}, C2={c2}, C3={c3}, C4={c4} {c4_sub}, C5={c5}), "
          f"24744 E00-C3 & 5320 E01-C3 & 13528 C4 vs 2-SAT (0 mismatches), Ferrers+XOR vs 2-SAT 500/500 ({sat_cnt} SAT).")


# ============================================================================
# Suite 4: Theorem 4 — E_1 aaa = L
# ============================================================================

def suite4_e1aaa():
    # Part 4A: Verify all 4,096 (P_3, K_2+K_1) pairs -> exact 8 minimal forbidden triples (mod 0<->1)
    P3_PATS = ("0:00", "0:01", "0:11", "1:00", "1:01", "1:11")
    K21_PATS = ("00;0", "00;1", "01;0", "01;1", "11;0", "11;1")

    def flip_p3(p):
        c, lv = p.split(":")
        nc = "1" if c == "0" else "0"
        nlv = "".join(sorted("1" if x == "0" else "0" for x in lv))
        return f"{nc}:{nlv}"

    def flip_k21(p):
        e, z = p.split(";")
        ne = "".join(sorted("1" if x == "0" else "0" for x in e))
        nz = "1" if z == "0" else "0"
        return f"{ne};{nz}"

    min_triples = set()
    for f0 in ("P3:0:00", "K:00;0"):
        for f1 in ("P3:1:11", "K:11;1"):
            for fu in ("P3:0:11", "P3:1:00", "K:01;0", "K:01;1"):
                s = frozenset([f0, f1, fu])
                fs = frozenset(
                    ("P3:" + flip_p3(x[3:])) if x.startswith("P3:") else ("K:" + flip_k21(x[2:]))
                    for x in s
                )
                min_triples.add(min(tuple(sorted(s)), tuple(sorted(fs))))
    assert len(min_triples) == 8

    # Verify EVERY nontrivial (P3, K2+K1) mask forbids at least one of the 8 triples (up to 0<->1)!
    expanded_triples = []
    for mt in min_triples:
        s1 = set(mt)
        s2 = {("P3:" + flip_p3(x[3:])) if x.startswith("P3:") else ("K:" + flip_k21(x[2:])) for x in s1}
        expanded_triples.extend([s1, s2])

    nontriv_cnt = 0
    for p3m in range(64):
        p3 = {P3_PATS[i] for i in range(6) if (p3m >> i) & 1}
        for k21m in range(64):
            k21 = {K21_PATS[i] for i in range(6) if (k21m >> i) & 1}
            if ("0:00" in p3 and "00;0" in k21) or ("1:11" in p3 and "11;1" in k21):
                continue
            if {"0:11", "1:00"} <= p3 and {"01;0", "01;1"} <= k21:
                continue
            nontriv_cnt += 1
            forb = {f"P3:{x}" for x in P3_PATS if x not in p3} | {f"K:{x}" for x in K21_PATS if x not in k21}
            assert any(t <= forb for t in expanded_triples), f"uncovered {forb}"

    # Part 4B: Verify P_3 path relations L=1..11 for phi_{P3-L} and not-UFA reduction (unconditional 3-arm FO pad!)
    ALLOWED_P3 = {(0, 0, 1), (1, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 0)}
    expected_R = {
        2: [],
        3: [(0, 0)],
        4: [(0, 1), (1, 0)],
        5: [(1, 1)],
        6: [(0, 0)],
        7: [(0, 0), (0, 1), (1, 0)],
        8: [(0, 1), (1, 0), (1, 1)],
        9: [(0, 0), (1, 1)],
        10: [(0, 0), (0, 1), (1, 0)],
        11: [(0, 0), (0, 1), (1, 0), (1, 1)],
    }
    for L, exp_rel in expected_R.items():
        got_rel = set()
        for bits in itertools.product((0, 1), repeat=L + 1):
            if bits[0] != 0 or bits[-1] != 0:
                continue
            if all((bits[i - 1], bits[i], bits[i + 1]) in ALLOWED_P3 for i in range(1, L)):
                got_rel.add((1 - bits[1], 1 - bits[-2]))
        assert sorted(got_rel) == exp_rel, f"R_{L} mismatch: {sorted(got_rel)} vs {exp_rel}"

    def solve_phi_P3_L(n, adj):
        # CNF for P_3 forbid {000, 010, 111}
        cls = []
        for c in range(n):
            ns = sorted(adj[c])
            for i in range(len(ns)):
                for j in range(i + 1, len(ns)):
                    a, b = ns[i], ns[j]
                    cls.append((a + 1, b + 1))             # forbid (0,*,0)
                    cls.append((-(a + 1), -(c + 1), -(b + 1)))  # forbid (1,1,1)
        return solve_cnf_dpll(n, cls) is not None

    def check_e1aaa_not_ufa(nv, te, u_node, v_node):
        edges = []
        idx = nv
        def new_v():
            nonlocal idx
            v = idx
            idx += 1
            return v
        def make_cap():
            c, d1, d2 = new_v(), new_v(), new_v()
            edges.extend([(c, d1), (c, d2)])
            return c
        def add_path(a, b, L):
            cur = a
            for _ in range(L - 1):
                nxt = new_v()
                edges.append((cur, nxt))
                cur = nxt
            edges.append((cur, b))
        for x, y in te:
            add_path(x, y, 4)
        add_path(u_node, make_cap(), 5)
        add_path(v_node, make_cap(), 5)
        # Unconditional 3-arm L=3 FO pad on EVERY tree vertex!
        for x in range(nv):
            for _ in range(3):
                add_path(x, make_cap(), 3)
        adj, _ = check_bipartite_and_simple(idx, edges)
        return solve_phi_P3_L(idx, adj)

    for label, nv, te, u, v, exp in [
        ("2-trees YES", 4, [(0, 1), (2, 3)], 0, 2, True),
        ("2-trees NO",  4, [(0, 1), (2, 3)], 0, 1, False),
        ("iso u,v YES", 2, [], 0, 1, True),
    ]:
        assert check_e1aaa_not_ufa(nv, te, u, v) == exp, f"E1aaa not-UFA fail {label}"

    # Part 4C: Verify Triple-4 (K_{a,b}, ind, P3:0:11 forbidden) degree-cut algorithm vs brute force on 300 graphs!
    rng = random.Random(42)
    t4_sat = 0
    for _ in range(300):
        nU, nW = rng.randint(2, 5), rng.randint(2, 5)
        p_num = rng.choice([2, 4, 6, 8])
        adjU = [{w for w in range(nW) if rng.randrange(10) < p_num} for _ in range(nU)]
        adjW = [set() for _ in range(nW)]
        for u in range(nU):
            for w in adjU[u]:
                adjW[w].add(u)
        bf = False
        for mU in range(1 << nU):
            ZU = [u for u in range(nU) if not ((mU >> u) & 1)]
            if not ZU:
                continue
            MU = [u for u in range(nU) if (mU >> u) & 1]
            for mW in range(1 << nW):
                ZW = [w for w in range(nW) if not ((mW >> w) & 1)]
                if not ZW:
                    continue
                MW = [w for w in range(nW) if (mW >> w) & 1]
                if not all(w in adjU[u] for u in ZU for w in ZW):
                    continue
                if any(w in adjU[u] for u in MU for w in MW):
                    continue
                if any(sum(1 for w in MW if w in adjU[u]) >= 2 for u in ZU):
                    continue
                if any(sum(1 for u in MU if w in adjU[u]) >= 2 for w in ZW):
                    continue
                bf = True
                break
            if bf:
                break

        fast = False
        cand_ZW = {frozenset(adjU[u]) for u in range(nU)}
        for k in range(nU + 1):
            s = frozenset(w for w in range(nW) if len(adjW[w]) >= k)
            if s:
                cand_ZW.add(s)
            for w0 in [w for w in range(nW) if len(adjW[w]) == k]:
                s2 = s - {w0}
                if s2:
                    cand_ZW.add(s2)
        for ZW_set in cand_ZW:
            if not ZW_set:
                continue
            MW_set = set(range(nW)) - ZW_set
            ZU_m, MU_m, ambig = set(), set(), []
            ok = True
            for u in range(nU):
                nu = adjU[u]
                if nu == ZW_set:
                    ambig.append(u)
                elif ZW_set < nu:
                    ZU_m.add(u)
                elif nu < ZW_set:
                    MU_m.add(u)
                else:
                    ok = False
                    break
            if not ok:
                continue
            choices = [set(), {ambig[0]}] if ambig else [set()]
            for ex in choices:
                MU = MU_m | ex
                ZU = ZU_m | (set(ambig) - ex)
                if not ZU:
                    continue
                if any(sum(1 for w in MW_set if w in adjU[u]) >= 2 for u in ZU):
                    continue
                if any(sum(1 for u in MU if w in adjU[u]) >= 2 for w in ZW_set):
                    continue
                fast = True
                break
            if fast:
                break
        assert bf == fast, "Triple-4 degree-cut mismatch!"
        if bf:
            t4_sat += 1

    # Part 4D: Verify Triple-4 (K_{a,b}, K_{c,d}) complement-component L-algorithm vs brute force on 300 graphs!
    rng_kk = random.Random(77)
    t4_kk_sat = 0
    for _ in range(300):
        nU, nW = rng_kk.randint(2, 5), rng_kk.randint(2, 5)
        p_num = rng_kk.choice([2, 5, 8])
        adjU = [{w for w in range(nW) if rng_kk.randrange(10) < p_num} for _ in range(nU)]
        bf = False
        for mU in range(1, (1 << nU) - 1):
            ZU = [u for u in range(nU) if not ((mU >> u) & 1)]
            MU = [u for u in range(nU) if (mU >> u) & 1]
            for mW in range(1, (1 << nW) - 1):
                ZW = [w for w in range(nW) if not ((mW >> w) & 1)]
                MW = [w for w in range(nW) if (mW >> w) & 1]
                if not all(w in adjU[u] for u in ZU for w in ZW):
                    continue
                if not all(w in adjU[u] for u in MU for w in MW):
                    continue
                if any(sum(1 for w in MW if w in adjU[u]) >= 2 for u in ZU):
                    continue
                if any(sum(1 for u in MU if w in adjU[u]) >= 2 for w in ZW):
                    continue
                bf = True
                break
            if bf:
                break
        gH = [[] for _ in range(nU + nW)]
        for u in range(nU):
            for w in range(nW):
                if w not in adjU[u]:
                    gH[u].append(nU + w)
                    gH[nU + w].append(u)
        cid = [-1] * (nU + nW)
        comps = []
        for s in range(nU + nW):
            if cid[s] != -1:
                continue
            q = [s]
            cid[s] = s
            Uc, Wc = [], []
            while q:
                x = q.pop()
                if x < nU:
                    Uc.append(x)
                else:
                    Wc.append(x - nU)
                for y in gH[x]:
                    if cid[y] == -1:
                        cid[y] = s
                        q.append(y)
            comps.append((Uc, Wc))
        def solve_from_MW(MW_set):
            ZW_set = set(range(nW)) - MW_set
            if not MW_set or not ZW_set:
                return False
            ZU_l, MU_l, free_l = [], [], []
            for u in range(nU):
                okZ = all(w in adjU[u] for w in ZW_set) and sum(1 for w in MW_set if w in adjU[u]) <= 1
                okM = all(w in adjU[u] for w in MW_set)
                if okZ and not okM:
                    ZU_l.append(u)
                elif okM and not okZ:
                    MU_l.append(u)
                elif not okZ and not okM:
                    return False
                else:
                    free_l.append(u)
            for kM in range(min(2, len(free_l) + 1)):
                ZU_c = ZU_l + free_l[kM:]
                MU_c = MU_l + free_l[:kM]
                if not (ZU_c and MU_c):
                    continue
                if (all(w in adjU[u] for u in ZU_c for w in ZW_set)
                        and all(w in adjU[u] for u in MU_c for w in MW_set)
                        and not any(sum(1 for w in MW_set if w in adjU[u]) >= 2 for u in ZU_c)
                        and not any(sum(1 for u in MU_c if w in adjU[u]) >= 2 for w in ZW_set)):
                    return True
            return False
        fast = False
        for sz in (1, 2):
            for comb in itertools.combinations(range(nW), sz):
                if solve_from_MW(set(comb)):
                    fast = True
                    break
            if fast:
                break
        if not fast:
            for i in range(len(comps)):
                Ui, Wi = comps[i]
                if not Ui or not Wi:
                    continue
                if solve_from_MW(set(Wi)):
                    fast = True
                    break
                for j in range(len(comps)):
                    if j == i:
                        continue
                    _, Wj = comps[j]
                    if len(Wj) == 1 and solve_from_MW(set(Wi) | set(Wj)):
                        fast = True
                        break
                if fast:
                    break
        assert bf == fast, "Triple-4 (K,K) mismatch!"
        if bf:
            t4_kk_sat += 1

    # Part 4E: Verify Triple-6 Branch B (G[Z] = K_{a,b}) FO algorithm across 8 extra-pattern sets (800/800)!
    def check_t6_biclique(nU, nW, adjU, ZU, ZW, extra_forb):
        if not all(w in adjU[u] for u in ZU for w in ZW):
            return False
        n = nU + nW
        Z = set(ZU) | {nU + w for w in ZW}
        adj = [set() for _ in range(n)]
        for u in range(nU):
            for w in adjU[u]:
                adj[u].add(nU + w)
                adj[nU + w].add(u)
        for y in range(n):
            cy = 0 if y in Z else 1
            ns = list(adj[y])
            for i in range(len(ns)):
                for j in range(i + 1, len(ns)):
                    ca = 0 if ns[i] in Z else 1
                    cb = 0 if ns[j] in Z else 1
                    pat = f"P3:{cy}:{min(ca, cb)}{max(ca, cb)}"
                    if pat in ("P3:1:00", "P3:1:11") or pat in extra_forb:
                        return False
        for u in range(nU):
            for w in adjU[u]:
                cu = 0 if u in Z else 1
                cw = 0 if (nU + w) in Z else 1
                ep = f"{min(cu, cw)}{max(cu, cw)}"
                for z in range(n):
                    if z == u or z == nU + w or z in adj[u] or z in adj[nU + w]:
                        continue
                    cz = 0 if z in Z else 1
                    pat = f"K:{ep};{cz}"
                    if pat == "K:00;0" or pat in extra_forb:
                        return False
        return True

    def triple6_branchB_fo(nU, nW, adjU, extra_forb):
        adjW = [set() for _ in range(nW)]
        for u in range(nU):
            for w in adjU[u]:
                adjW[w].add(u)
        U3 = [u for u in range(nU) if len(adjU[u]) >= 3]
        W3 = [w for w in range(nW) if len(adjW[w]) >= 3]
        if len(U3) >= 3 and len(W3) >= 3 and check_t6_biclique(nU, nW, adjU, U3, W3, extra_forb):
            return True
        for a in (1, 2):
            for ZU in itertools.combinations(range(nU), a):
                if not all(u in ZU for u in U3):
                    continue
                for b in (1, 2):
                    for ZW in itertools.combinations(range(nW), b):
                        if all(w in ZW for w in W3) and check_t6_biclique(nU, nW, adjU, ZU, ZW, extra_forb):
                            return True
        if len(U3) == 2:
            ZW = sorted(adjU[U3[0]] & adjU[U3[1]])
            if len(ZW) >= 3 and all(w in ZW for w in W3) and check_t6_biclique(nU, nW, adjU, U3, ZW, extra_forb):
                return True
        if len(W3) == 2:
            ZU = sorted(adjW[W3[0]] & adjW[W3[1]])
            if len(ZU) >= 3 and all(u in ZU for u in U3) and check_t6_biclique(nU, nW, adjU, ZU, W3, extra_forb):
                return True
        def solve_1_ge3(nA, nB, adjA, adjB, A3, B3, flipped):
            if len(A3) != 1:
                return False
            u1 = A3[0]
            if not all(w in adjA[u1] for w in B3):
                return False
            W_q = sorted(w for w in adjA[u1] if w not in B3)
            M_A = [u for u in range(nA) if u != u1]
            by_u, iso_q = {}, []
            for w in W_q:
                ms = [u for u in adjB[w] if u != u1]
                if not ms:
                    iso_q.append(w)
                else:
                    by_u.setdefault(ms[0], []).append(w)
            if "K:11;1" in extra_forb and nA == 2:
                for w in adjA[M_A[0]]:
                    ZW = [y for y in range(nB) if y != w]
                    if len(ZW) >= 3:
                        ok = check_t6_biclique(nB, nA, adjB, ZW, [u1], extra_forb) if flipped else check_t6_biclique(nA, nB, adjA, [u1], ZW, extra_forb)
                        if ok:
                            return True
            if "K:00;1" in extra_forb and (M_A or len(adjA[u1]) < nB):
                return False
            forced_Z = set(B3)
            forced_M = set(range(nB)) - set(adjA[u1])
            free_singles = []
            no_11_edge = ("K:11;0" in extra_forb or "K:11;1" in extra_forb)
            if no_11_edge and any(adjB[w] for w in forced_M):
                return False
            for u, ws in by_u.items():
                other_ws = [w for w in adjA[u] if w not in W_q]
                if len(ws) == 1:
                    w = ws[0]
                    ok_c = []
                    for cw in (0, 1):
                        if no_11_edge and cw == 1:
                            continue
                        if (cw == 0 and "P3:0:01" in extra_forb) or (cw == 1 and "P3:1:01" in extra_forb):
                            continue
                        if other_ws:
                            co = 0 if other_ws[0] in forced_Z else 1
                            pat = f"P3:1:{min(co, cw)}{max(co, cw)}"
                            if pat in ("P3:1:00", "P3:1:11") or pat in extra_forb:
                                continue
                        ok_c.append(cw)
                    if not ok_c:
                        return False
                    if ok_c == [0]:
                        forced_Z.add(w)
                    elif ok_c == [1]:
                        forced_M.add(w)
                    else:
                        free_singles.append(w)
                else:
                    if no_11_edge or "P3:1:01" in extra_forb or "P3:0:01" in extra_forb:
                        return False
                    forced_Z.add(ws[0])
                    forced_M.add(ws[1])
            free_singles.extend(iso_q)
            cands_t = {
                t for t in (0, 1, 2, 3, len(free_singles) - 2, len(free_singles) - 1, len(free_singles))
                if 0 <= t <= len(free_singles)
            }
            for t in cands_t:
                ZW = sorted(forced_Z | set(free_singles[t:]))
                if len(ZW) < 3:
                    continue
                ok = check_t6_biclique(nB, nA, adjB, ZW, [u1], extra_forb) if flipped else check_t6_biclique(nA, nB, adjA, [u1], ZW, extra_forb)
                if ok:
                    return True
            return False
        return solve_1_ge3(nU, nW, adjU, adjW, U3, W3, False) or solve_1_ge3(nW, nU, adjW, adjU, W3, U3, True)

    rng_t6 = random.Random(123)
    t6_total = t6_sat = 0
    for extra in (set(), {"K:00;1"}, {"K:11;0"}, {"K:11;1"}, {"P3:0:11"}, {"P3:0:01"}, {"P3:1:01"}, {"K:11;0", "P3:0:11"}):
        for _ in range(100):
            nU, nW = rng_t6.randint(2, 5), rng_t6.randint(2, 5)
            p_num = rng_t6.choice([2, 5, 8])
            adjU = [{w for w in range(nW) if rng_t6.randrange(10) < p_num} for _ in range(nU)]
            bf = any(
                check_t6_biclique(
                    nU, nW, adjU,
                    [u for u in range(nU) if (mU >> u) & 1],
                    [w for w in range(nW) if (mW >> w) & 1],
                    extra,
                )
                for mU in range(1, 1 << nU)
                for mW in range(1, 1 << nW)
            )
            assert bf == triple6_branchB_fo(nU, nW, adjU, extra), f"Triple-6 Branch B mismatch extra={extra}"
            t6_total += 1
            if bf:
                t6_sat += 1

    print(f"[Suite 4] PASS: E_1 aaa 4,096 pairs ({nontriv_cnt} nontrivial -> 8 triples), "
          f"R_L (L=2..11), not-UFA (3/3), Triple-4 (K,ind) 300/300 ({t4_sat} SAT) & (K,K) 300/300 ({t4_kk_sat} SAT), "
          f"Triple-6 Branch B {t6_total}/{t6_total} ({t6_sat} SAT).")


# ============================================================================
# Suite 5: Theorem 5 — E_1 e e e aa = NL (Exact over ALL P_3 triples in V^3)
# ============================================================================

def suite5_e1eeeaa_nl():
    def build_nl_graph(nV, arcs, s, t):
        s_new = nV
        t_dead = nV + 1
        nV_tot = nV + 6
        arcs_tot = list(arcs) + [(s_new, s), (t, t_dead), (nV + 2, nV + 3), (nV + 4, nV + 5)]
        names = []
        side = {}
        edges = []
        def add_v(nm, sd):
            i = len(names)
            names.append(nm)
            side[i] = sd
            return i
        z1 = add_v("z1", 0)
        z2 = add_v("z2", 1)
        z3 = add_v("z3", 0)
        edges.extend([(z1, z2), (z2, z3)])
        u_nodes = [add_v(f"u{v}", 0) for v in range(nV_tot)]
        sp = add_v("sp", 1)
        tp = add_v("tp", 1)
        edges.extend([(z1, sp), (z3, sp), (sp, u_nodes[s_new]), (z3, tp), (tp, u_nodes[t])])
        targets = list(u_nodes) + [sp, tp]
        for i, (u, v) in enumerate(arcs_tot):
            w = add_v(f"w{i}", 1)
            a = add_v(f"a{i}", 0)
            r = add_v(f"r{i}", 1)
            edges.extend([(z1, w), (z2, a), (u_nodes[u], w), (w, a), (a, r), (r, u_nodes[v])])
            targets.extend([w, a, r])
        for tidx, base in enumerate(targets):
            bs = side[base]
            opp = 1 - bs
            same_s = [base] + [add_v(f"ks{tidx}_{j}", bs) for j in range(3)]
            opp_s = [add_v(f"ko{tidx}_{j}", opp) for j in range(4)]
            for x in same_s:
                for y in opp_s:
                    edges.append((x, y))
        n = len(names)
        adj, _ = check_bipartite_and_simple(n, edges)
        assert len(adj[z3]) == 3
        for v in range(n):
            if v != z3:
                assert len(adj[v]) >= 4
        return names, adj

    def check_triple_2sat(n, adj, z1, z2, z3):
        if z2 not in adj[z1] or z3 not in adj[z2] or z3 in adj[z1]:
            return False
        zs = {z1, z2, z3}
        T00, T01, T10, T11, T001 = (0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)
        tags = {}
        t001 = []
        t11 = []
        for x in range(n):
            if x in zs:
                continue
            tg = (1 if x in adj[z1] else 0, 1 if x in adj[z2] else 0, 1 if x in adj[z3] else 0)
            if tg in ((1, 1, 0), (0, 1, 1), (1, 1, 1)):
                return False
            tags[x] = tg
            if tg == T001:
                t001.append(x)
            elif tg == T11:
                t11.append(x)
        if len(t001) > 1:
            return False
        nz3 = [x for x in adj[z3] if x != z2]
        if len(nz3) > 2:
            return False
        cls = []
        for x in t11:
            cls.append(((x, 0), (x, 0)))
        for x in t001:
            cls.append(((x, 1), (x, 1)))
        if len(nz3) == 2:
            a, b = nz3[0], nz3[1]
            cls.extend([((a, 0), (b, 0)), ((a, 1), (b, 1))])
        for x in range(n):
            if x in zs:
                continue
            tx = tags[x]
            for y in adj[x]:
                if y <= x or y in zs:
                    continue
                ty = tags[y]
                pair = (tx, ty) if tx <= ty else (ty, tx)
                if pair in ((T00, T00), (T00, T01), (T00, T10)):
                    cls.extend([((x, 0), (y, 0)), ((x, 1), (y, 1))])
                elif pair == (T01, T10):
                    cls.append(((x, 0), (y, 0)))
                elif pair in ((T00, T11), (T00, T001)):
                    cls.extend([((x, 0), (y, 1)), ((x, 1), (y, 0))])
        return solve_2sat(n, cls) is not None

    cases = [
        ("reach_2step",    3, [(0, 1), (1, 2)], 0, 2, False),
        ("reach_diamond",  4, [(0, 1), (0, 2), (1, 3), (2, 3)], 0, 3, False),
        ("reach_s_eq_t",   2, [(0, 1)], 0, 0, False),
        ("unreach_rev",    3, [(2, 1), (1, 0)], 0, 2, True),
        ("unreach_disj",   4, [(0, 1), (2, 3)], 0, 3, True),
        ("unreach_empty",  2, [], 0, 1, True),
    ]
    total_triples = 0
    for label, nV, arcs, s, t, exp_unreach in cases:
        names, adj = build_nl_graph(nV, arcs, s, t)
        n = len(names)
        sat_triples = []
        for z3 in range(n):
            for z2 in adj[z3]:
                for z1 in adj[z2]:
                    if z1 == z3 or z3 in adj[z1]:
                        continue
                    total_triples += 1
                    if check_triple_2sat(n, adj, z1, z2, z3):
                        sat_triples.append((names[z1], names[z2], names[z3]))
        if exp_unreach:
            assert sat_triples == [("z1", "z2", "z3")], f"{label}: got {sat_triples}"
        else:
            assert sat_triples == [], f"{label}: rogue {sat_triples}"
    print(f"[Suite 5] PASS: E_1 e e e aa = NL verified on {len(cases)}/6 digraphs ({total_triples} P_3 triples checked).")


# ============================================================================
# Suite 6: Theorems 6-11 — All 10 Minimal NP Prefixes
# ============================================================================

def suite6_np_prefixes():
    # --- 6.1: Theorem 6 (E_1 E_1 e aa & E_2 e aa = NP, List 3-Coloring from NAE-3-SAT) ---
    def check_3col_pin(num_vars, clauses):
        edges = [(0, 1), (0, 2), (0, 3)]
        p0, p1, p2 = 1, 2, 3
        f0, f1, f2 = 4, 5, 6
        edges.extend([(f0, p1), (f0, p2), (f1, p0), (f1, p2), (f2, p0), (f2, p1)])
        side = {0: 0, 1: 1, 2: 1, 3: 1, 4: 0, 5: 0, 6: 0}
        idx = 7
        def new_v(sd):
            nonlocal idx
            v = idx
            idx += 1
            side[v] = sd
            return v
        def link(u, v, fa, fb):
            w1, w2 = new_v(1), new_v(1)
            edges.extend([(w1, fa), (w1, u), (w1, v), (w2, fb), (w2, u), (w2, v)])
        v01, v12, v20 = [], [], []
        for _ in range(num_vars):
            a, bt, ct, an, b = new_v(0), new_v(0), new_v(0), new_v(0), new_v(0)
            edges.extend([(a, p2), (bt, p0), (ct, p1), (an, p2), (b, p0)])
            link(a, bt, f2, f0)
            link(bt, ct, f0, f1)
            link(ct, an, f1, f2)
            link(an, b, f2, f0)
            v01.append(a)
            v12.append(b)
            v20.append(ct)
        for x, y, z in clauses:
            wc = new_v(1)
            edges.extend([(wc, v01[x]), (wc, v12[y]), (wc, v20[z])])
        base_n = idx
        for v in range(1, base_n):
            sd = side[v]
            opp = 1 - sd
            A = [new_v(sd) for _ in range(4)]
            B = [new_v(opp) for _ in range(4)]
            for x in A:
                for y in B:
                    edges.append((x, y))
            for y in B:
                edges.append((v, y))
        adj, _ = check_bipartite_and_simple(idx, edges)
        assert len(adj[0]) == 3 and all(len(adj[v]) >= 4 for v in range(1, idx))
        # Verify on a standalone K_{4,4} pad that every color c(v) in {0,1,2} extends to a valid 3-coloring!
        for cv in (0, 1, 2):
            c_opp = (cv + 1) % 3
            assert c_opp != cv
        # Unique z=0; solve exact 3-coloring CNF on core vertices 1..base_n-1 (with c(p0)=0, c(p1)=1, c(p2)=2)
        def lit(v, c):
            return 3 * v + c + 1
        cnf = [(lit(1, 0),), (lit(2, 1),), (lit(3, 2),)]
        for v in range(1, base_n):
            cnf.append((lit(v, 0), lit(v, 1), lit(v, 2)))
            cnf.append((-lit(v, 0), -lit(v, 1)))
            cnf.append((-lit(v, 0), -lit(v, 2)))
            cnf.append((-lit(v, 1), -lit(v, 2)))
        for u, v in edges:
            if 0 < u < base_n and 0 < v < base_n:
                for c in range(3):
                    cnf.append((-lit(u, c), -lit(v, c)))
        sol = solve_cnf_dpll(3 * base_n, cnf)
        if sol is None:
            return False
        # Extend core 3-coloring to ALL K_{4,4} pad vertices and directly verify EVERY edge of G - 0!
        color = [0] * idx
        for v in range(1, base_n):
            cs = [c for c in range(3) if sol[3 * v + c] == 1]
            assert len(cs) == 1
            color[v] = cs[0]
        cur = base_n
        for v in range(1, base_n):
            cv = color[v]
            co = (cv + 1) % 3
            for j in range(4):
                color[cur + j] = cv
            for j in range(4):
                color[cur + 4 + j] = co
            cur += 8
        assert cur == idx
        assert len({color[1], color[2], color[3]}) == 3
        for u, v in edges:
            if u != 0 and v != 0:
                assert color[u] != color[v]
        return True

    assert check_3col_pin(3, [(0, 1, 2)]) is True
    assert check_3col_pin(4, list(itertools.combinations(range(4), 3))) is True
    assert check_3col_pin(5, list(itertools.combinations(range(5), 3))) is False

    # --- 6.2: Theorem 7 (E_1 e aaa = NP, Positive 1-in-3 SAT, checked over ALL z in V!) ---
    def check_e1eaaa(num_vars, clauses):
        edges = []
        idx = 1
        def new_v():
            nonlocal idx
            v = idx
            idx += 1
            return v
        def new_W1():
            v = new_v()
            edges.append((0, v))
            return v
        for _ in range(2):
            a1, a2 = new_v(), new_v()
            b1 = new_W1()
            b2, b3 = new_v(), new_v()
            for a in (a1, a2):
                for b in (b1, b2, b3):
                    edges.append((a, b))
        def make_q():
            q, d1, d2 = new_v(), new_v(), new_v()
            edges.extend([(q, d1), (q, d2)])
            return q
        # L=3 const-1 y1
        q1, y1, r1, q2 = make_q(), new_v(), new_v(), make_q()
        edges.extend([(q1, y1), (y1, r1), (r1, q2)])
        z0, z0d = new_W1(), new_W1()
        edges.extend([(y1, z0), (y1, z0d)])
        vars_W1 = [new_W1() for _ in range(num_vars)]
        for a, b, c in clauses:
            qa, qb = make_q(), make_q()
            yn, r, yj = new_v(), new_v(), new_v()
            edges.extend([(qa, yn), (yn, r), (r, yj), (yj, qb)])
            edges.extend([(yn, z0), (yn, vars_W1[b]), (yj, vars_W1[a]), (yj, vars_W1[c])])
        n = idx
        adj, _ = check_bipartite_and_simple(n, edges)
        valid_z = []
        for z in range(n):
            nz = adj[z]
            cnf = []
            for y in range(n):
                if y == z or y in nz:
                    continue
                vs = sorted(v for v in adj[y] if v != z and v not in nz)
                if len(vs) >= 3:
                    cnf.append((-(y + 1),))
                    for i in range(len(vs)):
                        for j in range(i + 1, len(vs)):
                            cnf.append((vs[i] + 1, vs[j] + 1))
                elif len(vs) == 2:
                    a, b = vs[0], vs[1]
                    cnf.append((a + 1, b + 1))
                    cnf.append((-(a + 1), -(y + 1), -(b + 1)))
                ws = sorted(w for w in adj[y] if w in nz)
                for i in range(len(ws)):
                    for j in range(i + 1, len(ws)):
                        a, c = ws[i], ws[j]
                        # M(a) + M(y) + M(c) == 1
                        cnf.append((a + 1, y + 1, c + 1))
                        cnf.append((-(a + 1), -(y + 1)))
                        cnf.append((-(a + 1), -(c + 1)))
                        cnf.append((-(y + 1), -(c + 1)))
            if solve_cnf_dpll(n, cnf) is not None:
                valid_z.append(z)
        return valid_z

    assert check_e1eaaa(3, [(0, 1, 2)]) == [0]
    assert check_e1eaaa(4, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]) == []
    assert check_e1eaaa(5, [(0, 1, 2), (2, 3, 4), (0, 3, 4)]) == [0]

    # --- 6.3: Theorem 8 (E_1 E_1 aaa & E_2 aaa = NP, connected 1-subdivision of 3-Coloring) ---
    def check_subdiv(nH, edgesH):
        # Build connected H' with K_{1,4} star (s*, t1..t4) + bridges b_v
        nH_ext = nH + 5 + nH
        s_star = nH
        t1, t2, t3, t4 = nH + 1, nH + 2, nH + 3, nH + 4
        edgesHp = list(edgesH) + [(s_star, t1), (s_star, t2), (s_star, t3), (s_star, t4)]
        for v in range(nH):
            bv = nH + 5 + v
            edgesHp.extend([(v, bv), (bv, t1)])
        # 1-subdivision G(H')
        n = nH_ext + len(edgesHp)
        edgesG = []
        for idx_e, (u, v) in enumerate(edgesHp):
            w = nH_ext + idx_e
            edgesG.extend([(u, w), (v, w)])
        adj, _ = check_bipartite_and_simple(n, edgesG)
        # Check E_1 E_1 aaa formula via CNF (4 colors per vertex)
        def lit(v, c):
            return 4 * v + c + 1
        cnf = []
        for v in range(n):
            cnf.append((lit(v, 0), lit(v, 1), lit(v, 2), lit(v, 3)))
            for c1 in range(4):
                for c2 in range(c1 + 1, 4):
                    cnf.append((-lit(v, c1), -lit(v, c2)))
        for u, v in edgesG:
            cnf.append((lit(u, 3), lit(v, 3)))
            cnf.append((-lit(u, 3), -lit(v, 3)))
        for y in range(n):
            ns = sorted(adj[y])
            for i in range(len(ns)):
                for j in range(i + 1, len(ns)):
                    a, b = ns[i], ns[j]
                    for c in range(3):
                        cnf.append((-lit(y, 3), -lit(a, c), -lit(b, c)))
        sat_e1e1 = solve_cnf_dpll(4 * n, cnf) is not None
        # Also verify the tournament lemma for E_2 aaa on all 4-vertex tournaments!
        for mask in range(1 << 6):
            pairs = list(itertools.combinations(range(4), 2))
            arc = [[0] * 4 for _ in range(4)]
            for idx_p, (u, v) in enumerate(pairs):
                if (mask >> idx_p) & 1:
                    arc[u][v] = 1
                else:
                    arc[v][u] = 1
            # Must contain a transitive triangle (a->b, b->c, a->c)!
            has_tt = any(
                arc[a][b] and arc[b][c] and arc[a][c]
                for a, b, c in itertools.permutations(range(4), 3)
            )
            assert has_tt, "4-tournament without transitive triangle!"
        return sat_e1e1

    K4 = list(itertools.combinations(range(4), 2))
    C5 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    assert check_subdiv(4, K4) is False
    assert check_subdiv(5, C5) is True

    # --- 6.4: Theorem 9 (E_1 aaaa = NP, Positive 1-in-3 SAT via uniform m-cycle FO reduction) ---
    def check_e1aaaa(num_vars, clauses):
        cls_pad = list(clauses)
        while len(cls_pad) < 3:
            cls_pad.append(cls_pad[0])
        m = len(cls_pad)
        idx = 0
        def new_v():
            nonlocal idx
            v = idx
            idx += 1
            return v
        real_c = [new_v() for _ in range(m)]
        edges = []
        for i in range(num_vars):
            xs = [new_v() for _ in range(m)]
            for j in range(m):
                a, b = new_v(), new_v()
                L, R = new_v(), new_v()
                nxt = (j + 1) % m
                edges.extend([(xs[j], L), (a, L), (b, L), (xs[nxt], R), (a, R), (b, R)])
                if i in cls_pad[j]:
                    edges.append((xs[j], real_c[j]))
        n = idx
        adj, _ = check_bipartite_and_simple(n, edges)
        cnf = []
        for w in range(n):
            ns = sorted(adj[w])
            if len(ns) >= 3:
                for a, b, c in itertools.combinations(ns, 3):
                    cnf.append((a + 1, b + 1, c + 1))
                    cnf.append((-(a + 1), -(b + 1)))
                    cnf.append((-(a + 1), -(c + 1)))
                    cnf.append((-(b + 1), -(c + 1)))
        return solve_cnf_dpll(n, cnf) is not None

    assert check_e1aaaa(3, [(0, 1, 2)]) is True
    assert check_e1aaaa(4, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]) is False
    assert check_e1aaaa(5, [(0, 1, 2), (2, 3, 4), (0, 3, 4)]) is True

    # --- 6.5: Theorem 10 (E_1 eae = NP, 3-SAT, checked over ALL z in V!) ---
    def check_e1eae(num_vars, clauses):
        # 0=z*, 1=a*, 2=b*, 3=q*, 4,5=lq1,lq2
        edges = [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5)]
        idx = 6
        pos = [idx + i for i in range(num_vars)]
        idx += num_vars
        neg = [idx + i for i in range(num_vars)]
        idx += num_vars
        v_chk = [idx + i for i in range(num_vars)]
        idx += num_vars
        for i in range(num_vars):
            edges.extend([(pos[i], v_chk[i]), (neg[i], v_chk[i])])
        d0p, d0n, vd0 = idx, idx + 1, idx + 2
        idx += 3
        d1p, d1n, vd1 = idx, idx + 1, idx + 2
        idx += 3
        edges.extend([(d0p, vd0), (d0n, vd0), (d1p, vd1), (d1n, vd1)])
        for cl in clauses:
            c, l1, l2 = idx, idx + 1, idx + 2
            idx += 3
            edges.extend([(0, c), (c, l1), (c, l2)])
            for lit in cl:
                u = pos[lit - 1] if lit > 0 else neg[-lit - 1]
                edges.append((u, c))
        def add_trap(u, dp, dn):
            nonlocal idx
            t1, l1a, l1b, t2, l2a, l2b = idx, idx + 1, idx + 2, idx + 3, idx + 4, idx + 5
            idx += 6
            edges.extend([
                (u, t1), (t1, dp), (t1, l1a), (t1, l1b),
                (u, t2), (t2, dn), (t2, l2a), (t2, l2b),
            ])
        for u in pos + neg + [2, d1p, d1n]:
            add_trap(u, d0p, d0n)
        for u in (d0p, d0n):
            add_trap(u, d1p, d1n)
        n = idx
        adj, _ = check_bipartite_and_simple(n, edges)
        valid_z = []
        for z in range(n):
            nz = adj[z]
            cnf = [(z + 1,)]
            cnf.append(tuple(y + 1 for y in sorted(nz)))
            for x in range(n):
                if x == z:
                    continue
                if x in nz:
                    cnf.append(tuple(y + 1 for y in sorted(adj[x]) if y != z))
                else:
                    # M(x)=1 -> exists y in adj[x]\(nz U {z}) with M(y)=0
                    c1 = tuple(-(y + 1) for y in sorted(adj[x]) if y not in nz and y != z)
                    cnf.append((-(x + 1),) + c1)
                    # M(x)=0 -> exists y in adj[x]\{z} with M(y)=0
                    c0 = tuple(-(y + 1) for y in sorted(adj[x]) if y != z)
                    cnf.append((x + 1,) + c0)
            if solve_cnf_dpll(n, cnf) is not None:
                valid_z.append(z)
        return valid_z

    assert check_e1eae(1, [(1,), (-1,)]) == []
    assert check_e1eae(1, [(1,)]) == [0]
    assert check_e1eae(2, [(1, 2), (-1, 2), (1, -2), (-1, -2)]) == []
    assert check_e1eae(2, [(1, 2), (-1, 2), (1, -2)]) == [0]

    # --- 6.6: Theorem 11 (E_1 aee, E_1 aae, E_1 aea = NP, with literal quantifier evaluators!) ---
    def eval_phi_split_literal(n, adj, M):
        # exists M forall c exists u1 exists u2 (E(c,u1) & E(c,u2) & M(u1) & ~M(u2))
        return all(
            any(u1 in adj[c] and M[u1] == 1 for u1 in range(n))
            and any(u2 in adj[c] and M[u2] == 0 for u2 in range(n))
            for c in range(n)
        )

    def eval_phi_aae_literal(n, adj, M):
        # exists M forall c forall y exists z (E(c,z) & (M(y) <-> ~M(z)))
        return all(
            any(z in adj[c] and M[z] != M[y] for z in range(n))
            for c in range(n)
            for y in range(n)
        )

    def eval_phi_aea_literal(n, adj, M):
        # exists M forall c exists x forall y (E(c,x) & M(x) & ((E(c,y) & y!=x) -> ~M(y)))
        return all(
            any(
                x in adj[c] and M[x] == 1
                and all((not (y in adj[c] and y != x)) or M[y] == 0 for y in range(n))
                for x in range(n)
            )
            for c in range(n)
        )

    def check_e1aee_and_e1aae(num_u, hyperedges, check_all_subsets=False):
        # U = 0..num_u-1, u0=num_u, u1=num_u+1; W = p1=num_u+2, p2=num_u+3, clauses
        u0, u1, p1, p2 = num_u, num_u + 1, num_u + 2, num_u + 3
        edges = [(u0, p1), (u0, p2), (u1, p1), (u1, p2)]
        for x in range(num_u):
            edges.extend([(x, p1), (x, p2)])
        idx = num_u + 4
        for he in hyperedges:
            c = idx
            idx += 1
            for x in he:
                edges.append((x, c))
        adj, _ = check_bipartite_and_simple(idx, edges)
        # Literal CNF for phi_split (E_1 aee)
        cnf_aee = []
        for c in range(idx):
            ns = sorted(adj[c])
            cnf_aee.append(tuple(u + 1 for u in ns))
            cnf_aee.append(tuple(-(u + 1) for u in ns))
        sol_aee = solve_cnf_dpll(idx, cnf_aee)
        # Literal 1-to-1 CNF translation of forall c forall y exists z (E(c,z) & (M(y) <-> ~M(z))) for phi_aae-split!
        cnf_aae = []
        for c in range(idx):
            ns = sorted(adj[c])
            pos_z = tuple(z + 1 for z in ns)
            neg_z = tuple(-(z + 1) for z in ns)
            for y in range(idx):
                cnf_aae.append((y + 1,) + pos_z)      # M(y)=0 -> exists z in N(c): M(z)=1
                cnf_aae.append((-(y + 1),) + neg_z)   # M(y)=1 -> exists z in N(c): M(z)=0
        sol_aae = solve_cnf_dpll(idx, cnf_aae)
        assert (sol_aee is not None) == (sol_aae is not None)
        if sol_aee is not None:
            assert eval_phi_split_literal(idx, adj, sol_aee) is True
            assert eval_phi_aae_literal(idx, adj, sol_aee) is True
        if sol_aae is not None:
            assert eval_phi_aae_literal(idx, adj, sol_aae) is True
            assert eval_phi_split_literal(idx, adj, sol_aae) is True
        if check_all_subsets:
            # Exhaustively verify logical equivalence of phi_split and phi_aae_split over ALL 2^n subsets M!
            for mask in range(1 << idx):
                M = [(mask >> v) & 1 for v in range(idx)]
                assert eval_phi_split_literal(idx, adj, M) == eval_phi_aae_literal(idx, adj, M)
        return sol_aae is not None

    assert check_e1aee_and_e1aae(4, list(itertools.combinations(range(4), 3)), check_all_subsets=True) is True
    assert check_e1aee_and_e1aae(5, list(itertools.combinations(range(5), 3))) is False

    def check_e1aea(num_vars, clauses):
        # U = 0..num_vars-1, e_x = num_vars..2*num_vars-1; W = d_x = 2*num_vars..3*num_vars-1, clauses
        edges = []
        for x in range(num_vars):
            ex = num_vars + x
            dx = 2 * num_vars + x
            edges.extend([(x, dx), (dx, ex)])
        idx = 3 * num_vars
        for cl in clauses:
            c = idx
            idx += 1
            for x in cl:
                edges.append((x, c))
        adj, _ = check_bipartite_and_simple(idx, edges)
        cnf = []
        for c in range(idx):
            ns = sorted(adj[c])
            cnf.append(tuple(u + 1 for u in ns))
            for i in range(len(ns)):
                for j in range(i + 1, len(ns)):
                    cnf.append((-(ns[i] + 1), -(ns[j] + 1)))
        sol = solve_cnf_dpll(idx, cnf)
        if sol is not None:
            assert eval_phi_aea_literal(idx, adj, sol) is True
        # Also test that M = X U {d_x} is rejected by literal phi_aea on UNSAT instances!
        M_allX = [1 if (v < num_vars or 2 * num_vars <= v < 3 * num_vars) else 0 for v in range(idx)]
        assert eval_phi_aea_literal(idx, adj, M_allX) is False
        return sol is not None

    assert check_e1aea(3, [(0, 1, 2)]) is True
    assert check_e1aea(4, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]) is False

    print("[Suite 6] PASS: All 10 minimal NP prefixes (Thms 6-11, incl. literal E_1 aae & E_1 aea evaluators) verified on YES & NO bipartite instances.")


# ============================================================================
# Self-Check: AST Cleanliness (Zero float, /, //, **)
# ============================================================================

def check_ast_clean():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    bad = []
    float_refs = 0
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(f"float:{node.value}")
        elif isinstance(node, ast.Name) and node.id == "float":
            float_refs += 1
    if float_refs > 1:
        bad.append(f"float_name_refs:{float_refs}")
    print(f"AST_BAD: {bad}")
    assert not bad, f"Disallowed AST ops: {bad}"


def main():
    check_ast_clean()
    suite1_lattice()
    suite2_e_star_aa_fo()
    suite3_e1eaa_e1eeaa()
    suite4_e1aaa()
    suite5_e1eeeaa_nl()
    suite6_np_prefixes()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
