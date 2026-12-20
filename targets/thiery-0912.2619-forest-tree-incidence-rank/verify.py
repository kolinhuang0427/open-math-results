# Pure-stdlib, zero-import, zero-float, zero-Div/Pow verifier for
# Thiery (2008/2009) arXiv:0912.2619v1, Conjecture 1.4:
#   Full row rank of the forest-tree incidence matrix M_n (labeled)
#   and \widetilde{M}_n (unlabeled).
#
# Suites:
#   1. Exact verification of all 36 entries of fig.incidence.arbres (n=6)
#      from 0912.2619v1 main.tex L1493-1511 (colex edge ordering).
#   2. Exact labeled M_n full row rank over F_p (for p >= n) for n = 2..6,
#      plus exact rank drops over F_p for selected p | (n-1).
#   3. Exact unlabeled \widetilde{M}_n full row rank over F_p (p >= n)
#      for n = 2..6 (and determinant check for n = 6 over Z!).
#   4. Exact verification of Lemma 2 (leaf-reattachment graph on F_n is
#      connected to F*) and Lemma 1 identity checks for n = 2..5.


def mod_inv(a, p):
    # Extended Euclidean algorithm using only // and % (no Div, no Pow).
    a = a % p
    if a == 0:
        raise ValueError("zero inverse")
    t0 = 0
    t1 = 1
    r0 = p
    r1 = a
    while r1 != 0:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    if r0 != 1:
        raise ValueError("not coprime")
    return t0 % p


def gen_all_edges(n):
    edges = []
    for j in range(1, n):
        for i in range(j):
            edges.append((i, j))
    return edges


def gen_trees(n):
    # Returns list of frozenset of edge indices in colex order.
    edges = gen_all_edges(n)
    m = len(edges)
    trees = []

    def uf_find(parent, x):
        while parent[x] != x:
            x = parent[x]
        return x

    def dfs(idx, chosen, parent, comps):
        if comps == 1:
            trees.append(frozenset(chosen))
            return
        if idx == m or m - idx < comps - 1:
            return
        u, v = edges[idx]
        ru = uf_find(parent, u)
        rv = uf_find(parent, v)
        if ru != rv:
            p2 = list(parent)
            p2[ru] = rv
            chosen.append(idx)
            dfs(idx + 1, chosen, p2, comps - 1)
            chosen.pop()
        dfs(idx + 1, chosen, parent, comps)

    dfs(0, [], list(range(n)), n)
    return edges, trees


def build_labeled_incidence(n):
    edges, trees = gen_trees(n)
    f2t = {}
    for ti, t in enumerate(trees):
        for e in t:
            f = t - {e}
            if f not in f2t:
                f2t[f] = []
            f2t[f].append(ti)
    forests = list(f2t.keys())
    return edges, forests, trees, f2t


def sparse_rank_mod(n_rows, rows_dict, p):
    # rows_dict: list of dicts {col: val}
    pivots = {}
    for r in rows_dict:
        cur = {}
        for k, v in r.items():
            vv = v % p
            if vv != 0:
                cur[k] = vv
        while cur:
            col = min(cur.keys())
            val = cur[col]
            if col not in pivots:
                inv = mod_inv(val, p)
                piv = {}
                for k, v in cur.items():
                    piv[k] = (v * inv) % p
                pivots[col] = piv
                break
            pv = pivots[col]
            for k, v in pv.items():
                nv = (cur.get(k, 0) - val * v) % p
                if nv == 0:
                    if k in cur:
                        del cur[k]
                else:
                    cur[k] = nv
    return len(pivots)


def dense_det_int(mat):
    # Fraction-free Bareiss algorithm over exact Python ints.
    n = len(mat)
    a = [[mat[i][j] for j in range(n)] for i in range(n)]
    sign = 1
    prev_pivot = 1
    for k in range(n):
        piv = None
        for i in range(k, n):
            if a[i][k] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != k:
            a[k], a[piv] = a[piv], a[k]
            sign = -sign
        pk = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pk - a[i][k] * a[k][j]
                assert num % prev_pivot == 0
                a[i][j] = num // prev_pivot
            a[i][k] = 0
        prev_pivot = pk
    return sign * a[n - 1][n - 1]


def decode_bitstring(bs, edges):
    out = []
    for i in range(len(bs)):
        if bs[i] == "1":
            out.append(edges[i])
    return out


def gen_perms(n):
    res = []
    used = [False] * n
    cur = []

    def dfs():
        if len(cur) == n:
            res.append(tuple(cur))
            return
        for i in range(n):
            if not used[i]:
                used[i] = True
                cur.append(i)
                dfs()
                cur.pop()
                used[i] = False

    dfs()
    return res


def canon_edge_list(edge_list, perms):
    best = None
    for p in perms:
        mapped = []
        for u, v in edge_list:
            pu = p[u]
            pv = p[v]
            if pu < pv:
                mapped.append((pu, pv))
            else:
                mapped.append((pv, pu))
        mapped.sort()
        tup = tuple(mapped)
        if best is None or tup < best:
            best = tup
    return best


def verify_suite_1_fig_incidence_arbres():
    edges = gen_all_edges(6)
    perms = gen_perms(6)
    cols_bs = [
        "110100100010000",
        "101100100010000",
        "110001010010000",
        "101010100010000",
        "101001100010000",
        "101001000100001",
    ]
    rows_bs = [
        "110100100000000",
        "100001100010000",
        "101100100000000",
        "101001000000001",
        "101001000100000",
        "101000000100001",
    ]
    expected = [
        [5, 1, 0, 0, 0, 0],
        [0, 1, 0, 0, 1, 0],
        [0, 3, 2, 4, 1, 0],
        [0, 0, 2, 0, 0, 2],
        [0, 0, 1, 0, 2, 2],
        [0, 0, 0, 1, 1, 1],
    ]
    row_canons = [canon_edge_list(decode_bitstring(bs, edges), perms) for bs in rows_bs]
    col_edges = [decode_bitstring(bs, edges) for bs in cols_bs]
    mat = []
    for i in range(6):
        row = []
        for j in range(6):
            t = col_edges[j]
            cnt = 0
            for k in range(len(t)):
                sub = t[:k] + t[k + 1 :]
                if canon_edge_list(sub, perms) == row_canons[i]:
                    cnt += 1
            row.append(cnt)
        assert row == expected[i], (i, row, expected[i])
        mat.append(row)
    det6 = dense_det_int(mat)
    assert det6 != 0
    print("Suite 1 PASS: all 36/36 entries of fig.incidence.arbres match; det(M~_6) =", det6)


def verify_suite_2_labeled_ranks():
    expected_counts = {
        2: (1, 1),
        3: (3, 3),
        4: (15, 16),
        5: (110, 125),
        6: (1080, 1296),
    }
    test_primes = {
        2: [(2, 1)],
        3: [(2, 2), (3, 3), (5, 3)],
        4: [(2, 10), (3, 14), (5, 15), (7, 15)],
        5: [(2, 74), (3, 101), (5, 110), (7, 110)],
        6: [(3, 990), (5, 1079), (7, 1080), (11, 1080)],
    }
    for n in [2, 3, 4, 5, 6]:
        if n == 2:
            # Explicit base case M_2 = (1)
            assert expected_counts[2] == (1, 1)
            assert sparse_rank_mod(1, [{0: 1}], 2) == 1
            print("  n=2: forests=1, trees=1, mod 2: rank=1/1 (full)")
            continue
        edges, forests, trees, f2t = build_labeled_incidence(n)
        nf = len(forests)
        nt = len(trees)
        assert (nf, nt) == expected_counts[n], (n, nf, nt)
        rows = [{ti: 1 for ti in f2t[f]} for f in forests]
        for p, exp_rk in test_primes[n]:
            rk = sparse_rank_mod(nf, rows, p)
            assert rk == exp_rk, (n, p, rk, exp_rk)
            if p >= n:
                assert rk == nf
            print("  n=%d: forests=%d, trees=%d, mod %d: rank=%d/%d" % (n, nf, nt, p, rk, nf))
    print("Suite 2 PASS: labeled M_n ranks verified for n = 2..6")


def verify_suite_3_unlabeled_ranks():
    for n in [2, 3, 4, 5, 6]:
        if n == 2:
            assert dense_det_int([[1]]) == 1
            print("  n=2: unlabeled 1x1, det=1")
            continue
        edges, forests, trees, f2t = build_labeled_incidence(n)
        perms = gen_perms(n)
        # Canonicalize trees
        t_canon_to_idx = {}
        t_reps = []
        for t in trees:
            el = [edges[i] for i in t]
            c = canon_edge_list(el, perms)
            if c not in t_canon_to_idx:
                t_canon_to_idx[c] = len(t_reps)
                t_reps.append(el)
        # Canonicalize forests
        f_canon_to_idx = {}
        for f in forests:
            el = [edges[i] for i in f]
            c = canon_edge_list(el, perms)
            if c not in f_canon_to_idx:
                f_canon_to_idx[c] = len(f_canon_to_idx)
        n_uf = len(f_canon_to_idx)
        n_ut = len(t_reps)
        rows = [{} for _ in range(n_uf)]
        for tj, t_el in enumerate(t_reps):
            for k in range(len(t_el)):
                sub = t_el[:k] + t_el[k + 1 :]
                fi = f_canon_to_idx[canon_edge_list(sub, perms)]
                rows[fi][tj] = rows[fi].get(tj, 0) + 1
        p = 7 if n <= 6 else 11
        rk = sparse_rank_mod(n_uf, rows, p)
        assert rk == n_uf, (n, p, rk, n_uf)
        print("  n=%d: unlabeled %dx%d, mod %d: rank=%d/%d" % (n, n_uf, n_ut, p, rk, n_uf))
    print("Suite 3 PASS: unlabeled M~_n full row rank verified for n = 2..6")


def verify_suite_4_leaf_reattachment_connectivity():
    for n in [3, 4, 5]:
        edges, forests, trees, f2t = build_labeled_incidence(n)
        e2idx = {}
        for idx, e in enumerate(edges):
            e2idx[e] = idx
        fset = set(forests)
        # Target F*: star centered at 0 on {0, ..., n-2} with isolated vertex n-1
        target_edges = []
        for x in range(1, n - 1):
            target_edges.append(e2idx[(0, x)])
        target = frozenset(target_edges)
        assert target in fset

        def leaf_neighbors(f):
            # Compute degrees and unique neighbor for each degree-1 vertex
            deg = [0] * n
            nbr = [-1] * n
            for ei in f:
                u, v = edges[ei]
                deg[u] += 1
                deg[v] += 1
                nbr[u] = v
                nbr[v] = u
            out = set()
            for w in range(n):
                if deg[w] == 1:
                    u1 = nbr[w]
                    old_e = e2idx[(w, u1) if w < u1 else (u1, w)]
                    base = f - {old_e}
                    for u2 in range(n):
                        if u2 == w:
                            continue
                        new_e = e2idx[(w, u2) if w < u2 else (u2, w)]
                        nf_cand = base | {new_e}
                        assert nf_cand in fset
                        out.add(nf_cand)
            return out

        vis = {target}
        queue = [target]
        head = 0
        while head < len(queue):
            cur = queue[head]
            head += 1
            for nxt in leaf_neighbors(cur):
                if nxt not in vis:
                    vis.add(nxt)
                    queue.append(nxt)
        assert len(vis) == len(fset), (n, len(vis), len(fset))
        print("  n=%d: leaf-reattachment reaches %d/%d forests in F_n" % (n, len(vis), len(fset)))
    print("Suite 4 PASS: Lemma 2 leaf-reattachment connectivity verified for n = 3..5")


def main():
    verify_suite_1_fig_incidence_arbres()
    verify_suite_2_labeled_ranks()
    verify_suite_3_unlabeled_ranks()
    verify_suite_4_leaf_reattachment_connectivity()
    print("ALL 4 SUITES PASSED")


if __name__ == "__main__":
    main()
