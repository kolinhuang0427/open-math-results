"""Exact zero-float verifier for targets/kieronski-csl2012.396-forall2-tc1-finsat."""

import ast
import itertools
import random
from collections import deque

def transitive_closure(n, adj_bool):
    tc = [row[:] for row in adj_bool]
    for k in range(n):
        tck = tc[k]
        for i in range(n):
            if tc[i][k]:
                tci = tc[i]
                for j in range(n):
                    if tck[j]:
                        tci[j] = True
    return tc

# Test 1: Verify transitivity, irreflexivity, and R^+_{A'} = prec for Lemma 1 merges
# on concrete finite DAGs of 7 cliques where C1 || C2.
def test_t1_merge_relation_transitivity():
    rng = random.Random(101)
    checked = 0
    for trial in range(150):
        # Generate concrete finite DAG of 7 cliques (cliques 0..6, size 1..2 each)
        n_cl = 7
        # Random DAG edges i -> j (i < j)
        cl_adj = [[False] * n_cl for _ in range(n_cl)]
        for i in range(n_cl):
            for j in range(i + 1, n_cl):
                if rng.randint(0, 3) == 0:
                    cl_adj[i][j] = True
        tc_cl = transitive_closure(n_cl, cl_adj)
        # Find any pair (c1, c2) of distinct cliques in free position
        free_pairs = [
            (i, j)
            for i in range(n_cl)
            for j in range(n_cl)
            if i != j and not tc_cl[i][j] and not tc_cl[j][i]
        ]
        if not free_pairs:
            continue
        c1, c2 = free_pairs[0]
        # Build domain A \ {c1}
        dom = [i for i in range(n_cl) if i != c1]
        U1s = {u for u in dom if u != c2 and tc_cl[u][c1]}
        U2s = {u for u in dom if u != c2 and tc_cl[u][c2]}
        W1s = {w for w in dom if w != c2 and tc_cl[c1][w]}
        W2s = {w for w in dom if w != c2 and tc_cl[c2][w]}
        assert not ((U1s | U2s) & (W1s | W2s))
        # Define prec on dom
        def prec(x, y):
            if tc_cl[x][y]:
                return True
            if x in U1s and y == c2:
                return True
            if x == c2 and y in W1s:
                return True
            if (x in U1s and y in W2s) or (x in U2s and y in W1s):
                return True
            return False
        # Check transitivity and irreflexivity of prec
        for x in dom:
            assert not prec(x, x)
            for y in dom:
                if prec(x, y):
                    for z in dom:
                        if prec(y, z):
                            assert prec(x, z), (trial, c1, c2, x, y, z)
        # Check concrete Step (a)/(b)/(c) R-relation equals prec after TC!
        # Assign each clique 1 vertex (c1 and c2 have identical 1-type)
        # R-edges of A are cl_adj (plus none inside size-1 cliques)
        new_adj = {x: {y: cl_adj[x][y] for y in dom} for x in dom}
        # Step (a): incoming to c2 from U1
        for u in U1s:
            if u not in U2s:
                new_adj[u][c2] = cl_adj[u][c1]
            else:
                if cl_adj[u][c1]:
                    new_adj[u][c2] = True
        # Step (b): outgoing from c2 to W1
        for w in W1s:
            if w not in W2s:
                new_adj[c2][w] = cl_adj[c1][w]
            else:
                if cl_adj[c1][w]:
                    new_adj[c2][w] = True
        # Step (c): newly connected free pairs in (U1 x W2) u (U2 x W1)
        # (adversarially pick either xRy=True or False when valid; test both!)
        for mode in (False, True):
            idx = {x: i for i, x in enumerate(dom)}
            m = len(dom)
            mat = [[new_adj[x][y] for y in dom] for x in dom]
            for u in dom:
                for w in dom:
                    if ((u in U1s and w in W2s) or (u in U2s and w in W1s)):
                        if not tc_cl[u][w] and not tc_cl[w][u]:
                            if mode:
                                mat[idx[u]][idx[w]] = True
            tc_new = transitive_closure(m, mat)
            for x in dom:
                for y in dom:
                    assert tc_new[idx[x]][idx[y]] == prec(x, y), (trial, mode, x, y)
            checked += 1
    assert checked >= 100
    print(f"T1_MERGE_LEMMA_PREC: OK (concrete_merges={checked})")

# Test 2: Full concrete multi-element clique merge checking ∀xy φ(x,y)
def test_t2_concrete_model_merge():
    # Build a concrete finite model A with 2-element cliques C1={1,2}, C2={3,4}
    # in free position sharing clique type (C={P,Q}, A={R0}, B={S0}),
    # with u=0 (R0) having R-edge to 1 in C1 and NO R-edge to C2,
    # v=5 (R0) having R-edge to 3 in C2 and NO R-edge to C1,
    # w1=6 (S0) reached from 2 in C1 only, w2=7 (S0) reached from 4 in C2 only.
    # Also add an extra element 8 with R0 reaching C1 via u=0, and 9 with S0 reached via w2=7.
    # Check that merging C1 into C2 preserves ALL 1-types and 2-types (with true TC)!
    n = 10
    tp1 = {0: "R0", 1: "P", 2: "Q", 3: "P", 4: "Q", 5: "R0", 6: "S0", 7: "S0", 8: "R0", 9: "S0"}
    adj = [[False] * n for _ in range(n)]
    # Cliques C1={1,2}, C2={3,4}
    adj[1][2] = adj[2][1] = True
    adj[3][4] = adj[4][3] = True
    # Edges
    adj[8][0] = True
    adj[0][1] = True
    adj[5][3] = True
    adj[2][6] = True
    adj[4][7] = True
    adj[7][9] = True
    tc = transitive_closure(n, adj)
    # Verify C1 || C2
    for a1 in (1, 2):
        for a2 in (3, 4):
            assert not tc[a1][a2] and not tc[a2][a1]
    # Verify delta(C1) == delta(C2)
    def clique_type(C):
        cc = frozenset(tp1[x] for x in C)
        aa = frozenset(tp1[b] for b in range(n) if all(tc[b][a] and not tc[a][b] for a in C))
        bb = frozenset(tp1[b] for b in range(n) if all(tc[a][b] and not tc[b][a] for a in C))
        return (cc, aa, bb)
    assert clique_type([1, 2]) == clique_type([3, 4])
    # Collect realized (tp(x), tp(y), xRy, yRx, xR+y, yR+x) for distinct x, y in A
    def pair_sig(a_tc, a_adj, x, y):
        return (tp1[x], tp1[y], a_adj[x][y], a_adj[y][x], a_tc[x][y], a_tc[y][x])
    realized_A = {pair_sig(tc, adj, x, y) for x in range(n) for y in range(n) if x != y}
    # Perform exact Lemma 1 merge of C1={1,2} into C2={3,4}
    dom = [x for x in range(n) if x not in (1, 2)]
    idx = {x: i for i, x in enumerate(dom)}
    m = len(dom)
    adj2 = [[adj[x][y] for y in dom] for x in dom]
    U1 = {0, 8}
    U2 = {5}
    W1 = {6}
    W2 = {7, 9}
    # Step (a): u in U1\U2 -> copy from matching 1-type in C1
    match_c1 = {"P": 1, "Q": 2}
    for u in U1:
        for a2 in (3, 4):
            a1 = match_c1[tp1[a2]]
            adj2[idx[u]][idx[a2]] = adj[u][a1]
            adj2[idx[a2]][idx[u]] = adj[a1][u]
    # Step (b): w in W1\W2 -> copy from matching 1-type in C1
    for w in W1:
        for b2 in (3, 4):
            b1 = match_c1[tp1[b2]]
            adj2[idx[b2]][idx[w]] = adj[b1][w]
            adj2[idx[w]][idx[b2]] = adj[w][b1]
    # Step (c): free pairs in (U1 x W2) u (U2 x W1)
    # Pick witness u'=0 (in U1) and w'=6 (in W1) for (R0, S0)
    for u in dom:
        for w in dom:
            if ((u in U1 and w in W2) or (u in U2 and w in W1)):
                if not tc[u][w] and not tc[w][u]:
                    adj2[idx[u]][idx[w]] = adj[0][6]
                    adj2[idx[w]][idx[u]] = adj[6][0]
    tc2 = transitive_closure(m, adj2)
    # Check every distinct pair signature in A' belongs to realized_A!
    for x in dom:
        for y in dom:
            if x == y:
                continue
            sig = (tp1[x], tp1[y], adj2[idx[x]][idx[y]], adj2[idx[y]][idx[x]], tc2[idx[x]][idx[y]], tc2[idx[y]][idx[x]])
            assert sig in realized_A, (x, y, sig)
    # Also check diagonal R^+ preserved
    for x in dom:
        assert tc2[idx[x]][idx[x]] == tc[x][x]
    # Verify C2 remains a 2-element clique and no other clique merged
    assert tc2[idx[3]][idx[4]] and tc2[idx[4]][idx[3]]
    for x in dom:
        for y in dom:
            if {x, y} != {3, 4} and x != y:
                assert not (tc2[idx[x]][idx[y]] and tc2[idx[y]][idx[x]])
    print(f"T2_CONCRETE_MERGE: OK (|A|={n}, |A'|={m}, sigs_ok={m*(m-1)})")

# Test 3: Finite-state Reachable_t machine (Lemma 3) vs brute-force DAG search
def solve_machine(n, R0, D, F, K, ltK, max_states=20000):
    Kset = set(K)
    init = (frozenset(), tuple(frozenset() for _ in range(n)))
    seen = {init}
    q = deque([init])
    parent = {init: None}
    while q:
        if len(seen) > max_states:
            return None, None
        act, reach = q.popleft()
        if Kset.issubset(act) and len(act) > 0:
            trace = []
            cur = (act, reach)
            while parent[cur] is not None:
                prev, move = parent[cur]
                trace.append(move)
                cur = prev
            trace.reverse()
            return True, trace
        for a in range(n):
            if a in Kset and a in act:
                continue
            cand = []
            for b in act:
                if R0[a][b]:
                    for pair in reach[b]:
                        Dw, Mw = pair
                        if (a, b) in D or any((a, x) in D for x in Dw):
                            continue
                        cand.append((b, pair))
            m = len(cand)
            if m > 12:
                return None, None
            for mask in range(1 << m):
                Dv = set()
                Mv = set()
                chosen = []
                for idx in range(m):
                    if (mask >> idx) & 1:
                        b, (Dw, Mw) = cand[idx]
                        Dv.add(b)
                        Dv.update(Dw)
                        Mv.update(Mw)
                        chosen.append((b, (Dw, Mw)))
                if any(((a, d) in F or (d, a) in F) and d not in Mv for d in act):
                    continue
                if a in Kset:
                    need = {c for c in Kset if (a, c) in ltK}
                    if not need.issubset(act) or (Mv & Kset) != need:
                        continue
                new_act = act | {a}
                new_reach = []
                for b in range(n):
                    s = {(Dw, Mw - {a}) for (Dw, Mw) in reach[b]}
                    if b == a:
                        s.add((frozenset(Dv), frozenset(Mv | {a})))
                    new_reach.append(frozenset(s))
                nxt = (new_act, tuple(new_reach))
                if nxt not in seen:
                    seen.add(nxt)
                    parent[nxt] = ((act, reach), (a, chosen))
                    q.append(nxt)
    return False, None

def replay_and_verify_dag(n, R0, D, F, K, ltK, trace):
    Kset = set(K)
    verts = []
    edges = []
    wit = [{} for _ in range(n)]
    for a, chosen in trace:
        v = len(verts)
        verts.append(a)
        for b, pair in chosen:
            edges.append((v, wit[b][pair]))
        nv = len(verts)
        adj = [[False] * nv for _ in range(nv)]
        for u, x in edges:
            adj[u][x] = True
        tc = transitive_closure(nv, adj)
        mins = {}
        for i in range(nv):
            la = verts[i]
            if la not in mins or tc[i][mins[la]]:
                mins[la] = i
        new_wit = [{} for _ in range(n)]
        for i in range(nv):
            Dw = frozenset(verts[j] for j in range(nv) if tc[i][j])
            Mw = frozenset(la for la, mi in mins.items() if i == mi or tc[i][mi])
            new_wit[verts[i]][(Dw, Mw)] = i
        wit = new_wit
    nv = len(verts)
    assert nv > 0
    for c in Kset:
        assert verts.count(c) == 1
    adj = [[False] * nv for _ in range(nv)]
    for u, x in edges:
        assert R0[verts[u]][verts[x]] == 1
        adj[u][x] = True
    tc = transitive_closure(nv, adj)
    for i in range(nv):
        assert not tc[i][i]
        for j in range(nv):
            if i == j:
                continue
            li, lj = verts[i], verts[j]
            if tc[i][j]:
                assert (li, lj) not in D
                if li in Kset and lj in Kset:
                    assert (li, lj) in ltK
            elif not tc[j][i]:
                assert (li, lj) not in F and (lj, li) not in F
                if li in Kset and lj in Kset:
                    assert (li, lj) not in ltK and (lj, li) not in ltK

def brute_force_dag(n, R0, D, F, K, ltK, max_n=4):
    Kset = set(K)
    for nv in range(1, max_n + 1):
        for labs in itertools.product(range(n), repeat=nv):
            if any(labs.count(c) != 1 for c in Kset):
                continue
            pot = [(i, j) for i in range(nv) for j in range(i) if R0[labs[i]][labs[j]]]
            if len(pot) > 10:
                continue
            for mask in range(1 << len(pot)):
                adj = [[False] * nv for _ in range(nv)]
                for idx, (u, x) in enumerate(pot):
                    if (mask >> idx) & 1:
                        adj[u][x] = True
                tc = transitive_closure(nv, adj)
                ok = True
                for i in range(nv):
                    for j in range(nv):
                        if i == j:
                            continue
                        li, lj = labs[i], labs[j]
                        if tc[i][j]:
                            if (li, lj) in D or (li in Kset and lj in Kset and (li, lj) not in ltK):
                                ok = False
                                break
                        elif not tc[j][i]:
                            if (li, lj) in F or (lj, li) in F or (li in Kset and lj in Kset and (li, lj) in ltK):
                                ok = False
                                break
                    if not ok:
                        break
                if ok:
                    return True
    return False

def test_t3_machine_and_fig1():
    # CSL 2012 Fig. 1 infinity axiom: 0=c1, 1=c2, 2=c3, 3=P, 4=Q
    R0 = [[0] * 5 for _ in range(5)]
    for u, v in [(0, 3), (3, 4), (4, 3), (3, 1), (4, 2)]:
        R0[u][v] = 1
    F = {(i, i) for i in range(5)} | {(3, 2), (2, 3), (4, 1), (1, 4)}
    D = {(2, 3), (1, 4), (1, 2), (2, 1), (1, 0), (2, 0), (3, 0), (4, 0)}
    ok_inf, _ = solve_machine(5, R0, D, F, [0, 1, 2], {(0, 1), (0, 2)})
    assert ok_inf is False
    # Add escape edge P -> c3
    R0_esc = [row[:] for row in R0]
    R0_esc[3][2] = 1
    ok_esc, tr_esc = solve_machine(5, R0_esc, D, F, [0, 1, 2], {(0, 1), (0, 2)})
    assert ok_esc is True
    replay_and_verify_dag(5, R0_esc, D, F, [0, 1, 2], {(0, 1), (0, 2)}, tr_esc)
    # Variant requiring P -> Q -> R -> {c2, c3} (min size 6)
    R0_2 = [[0] * 6 for _ in range(6)]
    for u, v in [(0, 3), (3, 4), (4, 5), (5, 1), (5, 2)]:
        R0_2[u][v] = 1
    F2 = {(i, i) for i in range(6)} | {(3, 2), (2, 3), (4, 1), (1, 4), (3, 1), (1, 3), (4, 2), (2, 4)}
    D2 = {(2, 3), (1, 4), (1, 2), (2, 1), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0)}
    ok2, tr2 = solve_machine(6, R0_2, D2, F2, [0, 1, 2], {(0, 1), (0, 2)})
    assert ok2 is True and len(tr2) == 6
    replay_and_verify_dag(6, R0_2, D2, F2, [0, 1, 2], {(0, 1), (0, 2)}, tr2)
    # 300 random instances (n=3, |K| in {0,1,2,3})
    rng = random.Random(2026)
    sat = unsat = skipped = 0
    for _ in range(300):
        n = 3
        R0r = [[rng.randint(0, 1) for _ in range(n)] for _ in range(n)]
        Dr = {(i, j) for i in range(n) for j in range(n) if rng.randint(0, 3) == 0}
        Fr = {(i, i) for i in range(n)}
        for i in range(n):
            for j in range(i + 1, n):
                if rng.randint(0, 2) == 0:
                    Fr.add((i, j))
                    Fr.add((j, i))
        k = rng.randint(0, 3)
        Kr = list(range(k))
        ltKr = set()
        if k >= 2:
            for i in range(k):
                for j in range(i + 1, k):
                    if rng.randint(0, 1) == 0:
                        ltKr.add((i, j))
            for mid in range(k):
                for i in range(k):
                    for j in range(k):
                        if (i, mid) in ltKr and (mid, j) in ltKr:
                            ltKr.add((i, j))
        ok_m, tr_m = solve_machine(n, R0r, Dr, Fr, Kr, ltKr)
        if ok_m is None:
            skipped += 1
            continue
        if ok_m:
            replay_and_verify_dag(n, R0r, Dr, Fr, Kr, ltKr, tr_m)
            sat += 1
        else:
            assert not brute_force_dag(n, R0r, Dr, Fr, Kr, ltKr, max_n=4)
            unsat += 1
    assert skipped == 0
    print(f"T3_MACHINE_AND_FIG1: OK (fig1=False, esc=True/len={len(tr_esc)}, var=True/len={len(tr2)}, rand_sat={sat}, rand_unsat={unsat})")

def test_t4_ast_zero_float():
    forbidden = {
        "fl" + "oat", "com" + "plex", "Deci" + "mal",
        "Frac" + "tion", "ev" + "al", "ex" + "ec",
    }
    non_exact = ("fl" + "oat", "com" + "plex")
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    fl_lits = []
    fl_ids = []
    divs = []
    fdivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in non_exact:
            fl_lits.append(node.value)
        if isinstance(node, ast.Name) and node.id in forbidden:
            fl_ids.append(node.id)
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            fl_ids.append(node.attr)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            fdivs += 1
    assert not fl_lits and not fl_ids and not divs and fdivs == 0, (fl_lits, fl_ids, divs, fdivs)
    print(f"AST_AUDIT: {{'fl_literals': {fl_lits}, 'fl_ids': {fl_ids}, 'divs': {divs}, 'fdivs': {fdivs}}}")

def main():
    test_t1_merge_relation_transitivity()
    test_t2_concrete_model_merge()
    test_t3_machine_and_fig1()
    test_t4_ast_zero_float()
    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
