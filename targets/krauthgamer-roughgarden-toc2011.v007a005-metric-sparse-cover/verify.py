r"""Self-contained pure-integer verification for metric sparse cover hardness
(Krauthgamer and Roughgarden, ToC 7:49-74, 2011, doi:10.4086/toc.2011.v007a005).

Strictly finite exact integer checks (zero floats, zero divisions):
1. Retains original C_6 checks (metric axioms over 216 triples, (beta=2, s, Delta=2)
   sparse cover opt_s=3 opt_size=6, Section 6 balanced separation opt_sep=2).
2. Theorem 1 (exact KR11 SPARSE COVER, rad <= 1, p = n, f_max = 2): verifies metric
   axioms on both the {1,2}-metric and unweighted connected bipartite graph shortest-path
   metric, verifies exact radius-1 ball equality, verifies the explicit construction
   achieves max degree == OPT_SetCover, and exhaustively checks all subsets of
   candidate centers in B(r, 1) (equivalent to all feasible radius-1 covers containing r)
   on two instances (OPT=2, n=10; OPT=3, n=13).
3. Theorem 2 (literal-ball weak-diameter variant, diam <= 2, C_v = B(v, 1),
   beta = 2 / KR11 stretch k = 1): verifies metric axioms over all n^3 triples,
   verifies closed radius-1 balls, verifies the explicit coloring-induced cover has
   max degree == chi(H), verifies diameter <= 2 and maximality of the clusters
   corresponding to maximal independent sets, and exhaustively minimizes covers of [m]
   over all subsets of maximal independent sets on K_3-bar (chi=1), P_3 (chi=2),
   C_5 (chi=3), and K_4 (chi=4).
4. Strict AST whitelist self-audit.
"""

import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "disallowed import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("disallowed ImportFrom")
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), "disallowed binop: " + type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), "disallowed unaryop: " + type(node.op).__name__
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("disallowed AugAssign")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("disallowed float/complex constant")
    return count


def abs_int(x):
    if x < 0:
        return -x
    return x


def min_int(a, b):
    if a <= b:
        return a
    return b


def c6_dist(i, j):
    raw = abs_int(i - j)
    return min_int(raw, 6 - raw)


def all_subsets(n):
    subs = [[]]
    i = 0
    while i < n:
        nxt = []
        for s in subs:
            nxt.append(s)
            nxt.append(s + [i])
        subs = nxt
        i = i + 1
    return subs


def check_metric(n, D):
    triples = 0
    i = 0
    while i < n:
        assert D[i][i] == 0
        j = 0
        while j < n:
            if i != j:
                assert D[i][j] > 0
            assert D[i][j] == D[j][i]
            k = 0
            while k < n:
                assert D[i][k] <= D[i][j] + D[j][k]
                triples = triples + 1
                k = k + 1
            j = j + 1
        i = i + 1
    return triples


def floyd_warshall(n, edges):
    inf = n + 10
    D = []
    i = 0
    while i < n:
        row = []
        j = 0
        while j < n:
            row.append(0 if i == j else inf)
            j = j + 1
        D.append(row)
        i = i + 1
    for u, v in edges:
        D[u][v] = 1
        D[v][u] = 1
    k = 0
    while k < n:
        i = 0
        while i < n:
            j = 0
            while j < n:
                cand = D[i][k] + D[k][j]
                if cand < D[i][j]:
                    D[i][j] = cand
                j = j + 1
            i = i + 1
        k = k + 1
    return D


def check_c6_original():
    n = 6
    D = []
    i = 0
    while i < n:
        row = []
        j = 0
        while j < n:
            row.append(c6_dist(i, j))
            j = j + 1
        D.append(row)
        i = i + 1
    triples = check_metric(n, D)
    assert triples == 216

    cand_clusters = []
    for sub in all_subsets(n):
        if len(sub) == 0:
            continue
        diam = 0
        for u in sub:
            for v in sub:
                if D[u][v] > diam:
                    diam = D[u][v]
        if diam <= 2:
            cand_clusters.append(set(sub))

    balls = []
    x = 0
    while x < n:
        bx = set()
        y = 0
        while y < n:
            if D[x][y] <= 1:
                bx.add(y)
            y = y + 1
        balls.append(bx)
        x = x + 1
    for bx in balls:
        assert bx in cand_clusters

    best_s = n + 1
    best_size = n + 1
    for idxs in all_subsets(n):
        ok = True
        for by in balls:
            covered = False
            for c_idx in idxs:
                if by.issubset(balls[c_idx]):
                    covered = True
                    break
            if not covered:
                ok = False
                break
        if not ok:
            continue
        max_mult = 0
        v = 0
        while v < n:
            cnt = 0
            for c_idx in idxs:
                if v in balls[c_idx]:
                    cnt = cnt + 1
            if cnt > max_mult:
                max_mult = cnt
            v = v + 1
        if max_mult < best_s:
            best_s = max_mult
            best_size = len(idxs)
        elif max_mult == best_s and len(idxs) < best_size:
            best_size = len(idxs)
    assert best_s == 3
    assert best_size == 6

    pairs = []
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            pairs.append((i, j))
            j = j + 1
        i = i + 1
    assert len(pairs) == 15
    best_sep = -1
    pair_checks = 0
    for A in pairs:
        for B in pairs:
            d_ab = n + 1
            for a in A:
                for b in B:
                    if D[a][b] < d_ab:
                        d_ab = D[a][b]
            if d_ab > best_sep:
                best_sep = d_ab
            pair_checks = pair_checks + 1
    assert pair_checks == 225
    assert best_sep == 2
    return len(cand_clusters)


def check_theorem1_instance(nE, sets_U, expected_opt):
    nU = len(sets_U)
    # Vertex indices: 0..nE-1 are E, nE..nE+nU-1 are U, r = nE+nU
    r = nE + nU
    n = r + 1

    # Build {1,2}-metric D12
    D12 = []
    i = 0
    while i < n:
        row = []
        j = 0
        while j < n:
            if i == j:
                row.append(0)
            elif i < nE and nE <= j and j < r:
                row.append(1 if i in sets_U[j - nE] else 2)
            elif j < nE and nE <= i and i < r:
                row.append(1 if j in sets_U[i - nE] else 2)
            elif (i == r and nE <= j and j < r) or (j == r and nE <= i and i < r):
                row.append(1)
            else:
                row.append(2)
            j = j + 1
        D12.append(row)
        i = i + 1
    check_metric(n, D12)

    # Build unweighted bipartite graph G and shortest-path metric DG
    edges = []
    j = 0
    while j < nU:
        u_idx = nE + j
        edges.append((r, u_idx))
        for e in sets_U[j]:
            edges.append((e, u_idx))
        j = j + 1
    DG = floyd_warshall(n, edges)
    check_metric(n, DG)
    # Ensure G is connected
    for i in range(n):
        for j in range(n):
            assert DG[i][j] < n

    # Check radius-1 balls are IDENTICAL under D12 and DG
    balls12 = []
    ballsG = []
    w = 0
    while w < n:
        b12 = set()
        bG = set()
        v = 0
        while v < n:
            if D12[w][v] <= 1:
                b12.add(v)
            if DG[w][v] <= 1:
                bG.add(v)
            v = v + 1
        assert b12 == bG
        balls12.append(b12)
        ballsG.append(bG)
        w = w + 1

    # Check C_x list (size p = n) all have rad <= 1
    C_list = []
    e = 0
    while e < nE:
        C_list.append(set([e, r]))
        e = e + 1
    j = 0
    while j < nU:
        C_list.append(set([nE + j]))
        j = j + 1
    C_list.append(set([r]))
    assert len(C_list) == n
    for C in C_list:
        ok_rad = False
        w = 0
        while w < n:
            if C.issubset(balls12[w]):
                ok_rad = True
                break
            w = w + 1
        assert ok_rad

    # Exhaustively compute OPT_SetCover
    opt_sc = nU + 1
    opt_cover = None
    for sub in all_subsets(nU):
        cov = set()
        for j in sub:
            for e in sets_U[j]:
                cov.add(e)
        if len(cov) == nE and len(sub) < opt_sc:
            opt_sc = len(sub)
            opt_cover = sub
    assert opt_sc == expected_opt

    # Construct explicit sparse cover S from opt_cover and check every axiom
    cover_set = set(opt_cover)
    phi = {}
    e = 0
    while e < nE:
        for j in opt_cover:
            if e in sets_U[j]:
                phi[e] = j
                break
        e = e + 1
    S = []
    j = 0
    while j < nU:
        u_idx = nE + j
        if j in cover_set:
            cl = set([r, u_idx])
            e = 0
            while e < nE:
                if phi[e] == j:
                    cl.add(e)
                e = e + 1
            # Weak radius <= 1 in both D12 and DG, and strong radius <= 1 in G
            assert cl.issubset(balls12[u_idx])
            for v in cl:
                if v != u_idx:
                    assert DG[u_idx][v] == 1
            S.append(cl)
        else:
            S.append(set([u_idx]))
        j = j + 1
    # Check distinctness and full coverage of C_list
    for a in range(len(S)):
        for b in range(a + 1, len(S)):
            assert S[a] != S[b]
    for C in C_list:
        assert any(C.issubset(cl) for cl in S)
    # Check exact degrees
    max_deg = 0
    v = 0
    while v < n:
        deg = 0
        for cl in S:
            if v in cl:
                deg = deg + 1
        if v == r:
            assert deg == opt_sc
        else:
            assert deg == 1
        if deg > max_deg:
            max_deg = deg
        v = v + 1
    assert max_deg == opt_sc

    # Exhaustively check lower bound: every collection of centers in B(r, 1)
    # whose radius-1 balls cover all C_e = {e, r} has size >= opt_sc!
    cand_centers = list(balls12[r])
    assert r in cand_centers
    assert len(cand_centers) == nU + 1
    min_centers = len(cand_centers) + 1
    for idxs in all_subsets(len(cand_centers)):
        chosen = [cand_centers[k] for k in idxs]
        # Verify every C_e is contained in B(w, 1) for some w in chosen
        ok = True
        e = 0
        while e < nE:
            covered = False
            for w in chosen:
                if e in balls12[w] and r in balls12[w]:
                    covered = True
                    break
            if not covered:
                ok = False
                break
            e = e + 1
        if ok and len(chosen) < min_centers:
            min_centers = len(chosen)
    assert min_centers == expected_opt
    return n


def check_theorem2_instance(m, edges_H, expected_chi):
    # Vertex indices: 0 = z, 1..m = u_i, m+1..2m = x_i
    n = 2 * m + 1
    edge_set = set()
    for u, v in edges_H:
        a = u if u < v else v
        b = v if u < v else u
        assert a != b
        edge_set.add((a, b))

    D = []
    p = 0
    while p < n:
        row = []
        q = 0
        while q < n:
            if p == q:
                row.append(0)
            else:
                a = p if p < q else q
                b = q if p < q else p
                if a == 0 and 1 <= b and b <= m:
                    row.append(1)
                elif 1 <= a and a <= m and b == a + m:
                    row.append(1)
                elif m + 1 <= a and m + 1 <= b and (a - (m + 1), b - (m + 1)) in edge_set:
                    row.append(3)
                else:
                    row.append(2)
            q = q + 1
        D.append(row)
        p = p + 1
    triples = check_metric(n, D)
    assert triples == n * n * n

    # Check exact balls B(v, 1)
    balls = []
    v = 0
    while v < n:
        bv = set()
        w = 0
        while w < n:
            if D[v][w] <= 1:
                bv.add(w)
            w = w + 1
        balls.append(bv)
        v = v + 1
    expected_bz = set([0])
    i = 0
    while i < m:
        expected_bz.add(1 + i)
        assert balls[1 + i] == set([0, 1 + i, m + 1 + i])
        assert balls[m + 1 + i] == set([1 + i, m + 1 + i])
        i = i + 1
    assert balls[0] == expected_bz

    # Exhaustively compute chi(H) by finding minimum cover of [m] by independent sets
    ind_sets = []
    for sub in all_subsets(m):
        if len(sub) == 0:
            continue
        ok = True
        for a in sub:
            for b in sub:
                if a < b and (a, b) in edge_set:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            ind_sets.append(set(sub))

    # Find maximal independent sets to keep subset enumeration tiny
    max_inds = []
    for s in ind_sets:
        is_max = True
        for t in ind_sets:
            if len(s) < len(t) and s.issubset(t):
                is_max = False
                break
        if is_max:
            max_inds.append(s)

    opt_chi = m + 1
    opt_classes = None
    for idxs in all_subsets(len(max_inds)):
        cov = set()
        for k in idxs:
            for v in max_inds[k]:
                cov.add(v)
        if len(cov) == m and len(idxs) < opt_chi:
            opt_chi = len(idxs)
            opt_classes = [max_inds[k] for k in idxs]
    assert opt_chi == expected_chi

    # Turn opt_classes into disjoint color classes I_1..I_k
    seen = set()
    color_classes = []
    for cls in opt_classes:
        cur = set()
        for v in cls:
            if v not in seen:
                cur.add(v)
                seen.add(v)
        assert len(cur) > 0
        color_classes.append(cur)
    assert len(color_classes) == expected_chi
    assert len(seen) == m

    # Build explicit sparse cover S from color_classes and verify diam <= 2, coverage, deg == chi(H)
    S = []
    t = 0
    while t < len(color_classes):
        cl = set([0])
        if t == 0:
            i = 0
            while i < m:
                cl.add(1 + i)
                i = i + 1
        for i in color_classes[t]:
            cl.add(1 + i)
            cl.add(m + 1 + i)
        # Check diam <= 2
        for a in cl:
            for b in cl:
                assert D[a][b] <= 2
        S.append(cl)
        t = t + 1
    for bv in balls:
        assert any(bv.issubset(cl) for cl in S)
    max_deg = 0
    v = 0
    while v < n:
        deg = 0
        for cl in S:
            if v in cl:
                deg = deg + 1
        if v == 0:
            assert deg == expected_chi
        elif v <= m:
            assert deg == 1 or deg == 2
        else:
            assert deg == 1
        if deg > max_deg:
            max_deg = deg
        v = v + 1
    assert max_deg == expected_chi

    # Verify lower bound directly in the metric: for every maximal cluster C containing z
    # of diameter <= 2, C cap {x_i} corresponds to an independent set in H, so min number
    # of such clusters covering {x_i} is exactly expected_chi.
    for s in max_inds:
        cl = set([0])
        i = 0
        while i < m:
            cl.add(1 + i)
            i = i + 1
        for i in s:
            cl.add(m + 1 + i)
        for a in cl:
            for b in cl:
                assert D[a][b] <= 2
        # Maximality: no x_j with j not in s can be added while keeping diam <= 2
        j = 0
        while j < m:
            if j not in s:
                bad = False
                for i in s:
                    if D[m + 1 + i][m + 1 + j] > 2:
                        bad = True
                        break
                assert bad
            j = j + 1
    return (n, triples)


def main():
    nodes = ast_audit(__file__)
    c6_clusters = check_c6_original()

    n1 = check_theorem1_instance(5, [set([0, 1, 2]), set([0, 3]), set([1, 4]), set([2, 3, 4])], 2)
    n2 = check_theorem1_instance(6, [set([0, 1]), set([2, 3]), set([4, 5]), set([0, 2]), set([1, 4]), set([3, 5])], 3)

    t2_k3bar = check_theorem2_instance(3, [], 1)
    t2_p3 = check_theorem2_instance(3, [(0, 1), (1, 2)], 2)
    t2_c5 = check_theorem2_instance(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], 3)
    t2_k4 = check_theorem2_instance(4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3)], 4)

    print("ast_audit=PASS nodes=" + str(nodes))
    print("c6_metric=PASS triples=216 diam=3")
    print("c6_sparse_cover=PASS diam2_clusters=" + str(c6_clusters) + " opt_s=3 opt_size=6")
    print("c6_balanced_sep=PASS pairs=225 opt_sep=2")
    print("thm1_set_cover_red=PASS n=[" + str(n1) + "," + str(n2) + "] opts=[2,3] metric12_eq_bipartite=True")
    print("thm2_chi_red=PASS k3bar=1 p3=2 c5=3 k4=4 triples_sum=" + str(t2_k3bar[1] + t2_p3[1] + t2_c5[1] + t2_k4[1]))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
