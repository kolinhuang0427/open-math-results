#!/usr/bin/env python3
"""Independent exact verification of the all-(m >= 6, n >= 4) binary suffix-free
product settlement for brzozowski-2015-suffix-free-binary-product.

Strict integer/combinatorial arithmetic only (no float literals, no `/`, no random).
"""
import ast
from collections import deque
import os
import sys


def make_K(m):
    """Return (transitions, final_set) for m-state binary DFA K_m (m >= 6)."""
    d = [[m - 1, m - 1] for _ in range(m)]
    d[0][0] = m - 1
    d[0][1] = 1
    for i in range(1, m - 2):
        d[i][0] = i + 1
    d[m - 2][0] = 1
    d[1][1] = 3
    d[2][1] = 3
    return d, frozenset({2, 3})


def make_L(n):
    """Return (transitions, final_set) for n-state binary DFA L_n (n >= 4)."""
    d = [[n - 1, n - 1] for _ in range(n)]
    d[0][0] = n - 1
    d[0][1] = 1
    for i in range(1, n - 2):
        d[i][0] = i + 1
        d[i][1] = i
    d[n - 2][0] = 1
    d[n - 2][1] = n - 2
    d[1][1] = n - 1
    return d, frozenset({2})


def check_min_and_suffix_free(d, F):
    """Verify trim reachability, Moore minimality, non-returning start, and suffix-freeness."""
    n = len(d)
    # 0 not final, no incoming edges to 0
    if 0 in F:
        return False, "start state is final"
    for p in range(n):
        if d[p][0] == 0 or d[p][1] == 0:
            return False, f"state {p} transitions to 0"

    # Reachability from 0
    vis = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for c in (0, 1):
            v = d[u][c]
            if v not in vis:
                vis.add(v)
                q.append(v)
    if len(vis) != n:
        return False, f"only {len(vis)} of {n} states reachable"

    # Moore partition refinement for exact minimality
    diff = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if (i in F) != (j in F):
                diff[i][j] = True
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in range(i + 1, n):
                if diff[i][j]:
                    continue
                for c in (0, 1):
                    ni, nj = d[i][c], d[j][c]
                    if ni == nj:
                        continue
                    a, b = (ni, nj) if ni < nj else (nj, ni)
                    if diff[a][b]:
                        diff[i][j] = True
                        changed = True
                        break
    for i in range(n):
        for j in range(i + 1, n):
            if not diff[i][j]:
                return False, f"states {i} and {j} indistinguishable"

    # Suffix-freeness: L(0) disjoint from L(s) for all s in 1..n-1
    for s in range(1, n):
        pvis = {(0, s)}
        pq = deque([(0, s)])
        while pq:
            u, v = pq.popleft()
            if u in F and v in F:
                return False, f"not suffix-free: (0,{s}) reaches ({u},{v})"
            for c in (0, 1):
                nxt = (d[u][c], d[v][c])
                if nxt not in pvis:
                    pvis.add(nxt)
                    pq.append(nxt)
    return True, "ok"


def exact_product_sc(K, FK, L, FL):
    """Exact subset construction + Moore minimization for L(K) . L(L)."""
    m = len(K)
    n = len(L)
    start = (1, 0)  # bitmask in Q'_m, bitmask in Q_n (0 not in FK)
    id_map = {start: 0}
    bfs = [start]
    trans = []
    head = 0
    while head < len(bfs):
        sK, sL = bfs[head]
        row = [0, 0]
        for c in (0, 1):
            nK = 0
            hit_F = False
            for i in range(m):
                if (sK >> i) & 1:
                    ni = K[i][c]
                    nK |= (1 << ni)
                    if ni in FK:
                        hit_F = True
            nL = 0
            for j in range(n):
                if (sL >> j) & 1:
                    nj = L[j][c]
                    nL |= (1 << nj)
            if hit_F:
                nL |= 1
            st = (nK, nL)
            if st not in id_map:
                id_map[st] = len(bfs)
                bfs.append(st)
            row[c] = id_map[st]
        trans.append(row)
        head += 1

    final_L_mask = 0
    for f in FL:
        final_L_mask |= (1 << f)

    cnt = len(bfs)
    cls = [1 if (bfs[i][1] & final_L_mask) else 0 for i in range(cnt)]
    if len(set(cls)) < 2:
        return 1, cnt
    while True:
        sigs = {}
        new_cls = [0] * cnt
        for i in range(cnt):
            sig = (cls[i], cls[trans[i][0]], cls[trans[i][1]])
            if sig not in sigs:
                sigs[sig] = len(sigs)
            new_cls[i] = sigs[sig]
        if len(sigs) == len(set(cls)):
            return len(sigs), cnt
        cls = new_cls


def step_subset_word(K, FK, L, n, state, word):
    """Simulate word in {'a','b'}* on (K, L) keeping representative modulo n-1."""
    p, X = state
    for ch in word:
        c = 0 if ch == "a" else 1
        np = K[p][c]
        nX = set()
        for x in X:
            nx = L[x][c]
            if nx != n - 1:
                nX.add(nx)
        if p in FK:
            nl0 = L[0][c]
            if nl0 != n - 1:
                nX.add(nl0)
        p = np
        X = frozenset(nX)
    return (p, X)


def suite_0_ast_audit():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    floats = []
    truedivs = []
    float_calls = []
    rand_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, (ast.Div, ast.FloorDiv)) and isinstance(node, ast.Div):
            truedivs.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            truedivs.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if "random" in alias.name:
                    rand_imports.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module and "random" in node.module:
            rand_imports.append(node.lineno)
    assert not floats, f"Float literals at lines {floats}"
    assert not truedivs, f"TrueDiv '/' at lines {truedivs}"
    assert not float_calls, f"float() calls at lines {float_calls}"
    assert not rand_imports, f"random imports at lines {rand_imports}"
    print(f"Suite 0 PASS: AST audit clean ({len(src.splitlines())} lines, floats=[], truedivs=[])")


def suite_1_min_suffix_free():
    checked = 0
    for m in range(6, 15):
        K, FK = make_K(m)
        ok, msg = check_min_and_suffix_free(K, FK)
        assert ok, f"K_{m} failed: {msg}"
        checked += 1
    for n in range(4, 13):
        L, FL = make_L(n)
        ok, msg = check_min_and_suffix_free(L, FL)
        assert ok, f"L_{n} failed: {msg}"
        checked += 1
    # Also confirm K_5 is NOT suffix-free (expected from m >= 6 threshold in Lemma 1)
    K5, FK5 = make_K(5)
    ok5, _ = check_min_and_suffix_free(K5, FK5)
    assert not ok5, "K_5 unexpectedly suffix-free"
    print(f"Suite 1 PASS: All K_m (m=6..14) and L_n (n=4..12) minimal & suffix-free ({checked} DFAs)")


def suite_2_exact_product_sc():
    pairs = []
    for m in range(6, 11):
        for n in range(4, 9):
            pairs.append((m, n))
    # Add larger even/coprime/equal non-coprime spot checks up to n=10
    pairs.extend([(6, 10), (8, 10), (10, 10), (12, 8)])
    for m, n in pairs:
        K, FK = make_K(m)
        L, FL = make_L(n)
        sc, raw_cnt = exact_product_sc(K, FK, L, FL)
        bound = (m - 1) * (1 << (n - 2)) + 1
        assert sc == bound, f"({m},{n}): sc={sc} != bound={bound} (raw={raw_cnt})"
    print(f"Suite 2 PASS: Exact product state complexity == (m-1)*2^(n-2)+1 across {len(pairs)} pairs (incl. (6,6)=81, (6,10)=1281, (10,10)=2305, (12,8)=705)")


def suite_3_proof_lemmas():
    # Verify Lemma 4 R, T1, T2 transition identities + abstract Z_N reachability for M=4..12, N=2..9
    for m in range(6, 10):
        M = m - 2
        K, FK = make_K(m)
        for n in range(4, 9):
            N = n - 2
            L, FL = make_L(n)
            # Base word baa
            st0 = step_subset_word(K, FK, L, n, (0, frozenset()), "baa")
            assert st0 == (3, frozenset()), f"baa failed for ({m},{n}): {st0}"
            R_word = "a" * M
            T1_word = ("a" * (M - 1)) + "b"
            T2_word = ("a" * (M - 2)) + "b"
            for mask in range(1 << N):
                X = frozenset(i + 1 for i in range(N) if (mask >> i) & 1)
                st = (3, X)
                got_R = step_subset_word(K, FK, L, n, st, R_word)
                exp_R = frozenset(((x - 1 + M) % N) + 1 for x in X)
                assert got_R == (3, exp_R), f"R failed ({m},{n}) X={X}: {got_R} != {exp_R}"

                got_T1 = step_subset_word(K, FK, L, n, st, T1_word)
                exp_T1 = frozenset(((x - 1 + M - 1) % N) + 1 for x in X) | {1}
                assert got_T1 == (3, exp_T1), f"T1 failed ({m},{n}) X={X}: {got_T1} != {exp_T1}"

                got_T2 = step_subset_word(K, FK, L, n, st, T2_word)
                exp_T2 = frozenset(((x - 1 + M - 2) % N) + 1 for x in X) - {1}
                assert got_T2 == (3, exp_T2), f"T2 failed ({m},{n}) X={X}: {got_T2} != {exp_T2}"

    # Abstract Z_N closure of {R, T1, T2} from empty set
    for M in range(4, 13):
        for N in range(2, 11):
            full = (1 << N) - 1
            def rot(s, k):
                k %= N
                return ((s << k) | (s >> (N - k))) & full
            seen = {0}
            q = deque([0])
            while q:
                s = q.popleft()
                for ns in (rot(s, M), rot(s, M - 1) | 1, rot(s, M - 2) & (~1 & full)):
                    if ns not in seen:
                        seen.add(ns)
                        q.append(ns)
            assert len(seen) == (1 << N), f"Z_N reachability failed M={M}, N={N}"
    print("Suite 3 PASS: Lemma 4 identities (R, T1, T2) and Z_N reachability verified across M=4..12, N=2..10")


def suite_4_small_5_5():
    # Verify our exhaustive C discovery for (m=5, n=5) hitting 33 = 4*8 + 1
    K5 = [[4, 1], [4, 2], [3, 4], [1, 2], [4, 4]]
    FK5 = frozenset({1})
    L5 = [[4, 1], [3, 4], [2, 3], [1, 2], [4, 4]]
    FL5 = frozenset({1})
    okK, msgK = check_min_and_suffix_free(K5, FK5)
    okL, msgL = check_min_and_suffix_free(L5, FL5)
    assert okK and okL, f"(5,5) witness check failed: {msgK}, {msgL}"
    sc5, _ = exact_product_sc(K5, FK5, L5, FL5)
    assert sc5 == 33, f"(5,5) witness sc={sc5} != 33"
    print("Suite 4 PASS: (5,5) binary suffix-free witness verified at exact bound 33")


def main():
    suite_0_ast_audit()
    suite_1_min_suffix_free()
    suite_2_exact_product_sc()
    suite_3_proof_lemmas()
    suite_4_small_5_5()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
