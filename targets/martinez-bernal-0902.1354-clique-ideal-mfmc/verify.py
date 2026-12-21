"""Exact zero-float verification of the 14-vertex counterexample G' (and 10-vertex G)
to Conjecture 1.1 (\\label{con:ideal}) of Martinez-Bernal, O'Shea, and Villarreal,
"Ehrhart clutters: Regularity and Max-Flow Min-Cut" (arXiv:0902.1354v3; EJC 17 (2010) #R52).

Uses strictly exact integer arithmetic (zero floats, zero ast.Div, zero ast.Pow,
zero external dependencies).
"""

import itertools


def det_int(mat):
    """Exact integer determinant via fraction-free Bareiss algorithm."""
    n = len(mat)
    a = [row[:] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap = -1
            for r in range(k + 1, n):
                if a[r][k] != 0:
                    swap = r
                    break
            if swap == -1:
                return 0
            a[k], a[swap] = a[swap], a[k]
            sign = -sign
        piv = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * piv - a[i][k] * a[k][j]
                assert num % prev_pivot == 0
                a[i][j] = num // prev_pivot
            a[i][k] = 0
        prev_pivot = piv
    return sign * a[n - 1][n - 1]


def build_G_prime():
    """14-vertex, 28-edge perfect graph G':
    - K_{2,2,2} (octahedron) on {0..5} with parts {0,5}, {1,4}, {2,3}
    - 4 simplicial caps: 6->{0,1,3}, 7->{0,2,4}, 8->{1,2,5}, 9->{3,4,5}
    - 4 pendant vertices: 10->6, 11->7, 12->8, 13->9
    """
    n = 14
    adj = [set() for _ in range(n)]
    edges = []
    def add(u, v):
        assert 0 <= u < v < n
        assert v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
        edges.append((u, v))

    # K_{2,2,2} on {0..5}, non-edges (0,5), (1,4), (2,3)
    for u in range(6):
        for v in range(u + 1, 6):
            if (u, v) not in ((0, 5), (1, 4), (2, 3)):
                add(u, v)
    # 4 simplicial caps
    caps = [(6, (0, 1, 3)), (7, (0, 2, 4)), (8, (1, 2, 5)), (9, (3, 4, 5))]
    for c, tri in caps:
        for u in tri:
            add(u, c)
    # 4 pendant edges
    for i in range(4):
        add(6 + i, 10 + i)
    return n, adj, sorted(edges)


def maximal_cliques(n, adj):
    res = []
    def bk(R, P, X):
        if not P and not X:
            res.append(tuple(sorted(R)))
            return
        u = max(P | X, key=lambda x: len(P & adj[x]))
        for v in list(P - adj[u]):
            bk(R | {v}, P & adj[v], X & adj[v])
            P.remove(v)
            X.add(v)
    bk(set(), set(range(n)), set())
    return sorted(res)


def verify_perfect_all_induced(n, adj):
    """Directly verify chi(H) == omega(H) for all 2^n induced subgraphs H of G'."""
    parts = ((0, 5), (1, 4), (2, 3))
    caps = ((6, (0, 1, 3)), (7, (0, 2, 4)), (8, (1, 2, 5)), (9, (3, 4, 5)))
    for mask in range(1, 1 << n):
        col = {}
        next_c = 0
        # Color K_{2,2,2} part: one color per occupied part
        for pt in parts:
            occ = [u for u in pt if (mask >> u) & 1]
            if occ:
                for u in occ:
                    col[u] = next_c
                next_c += 1
        # Lower bound omega from occupied parts
        omega_lb = next_c
        # Color caps
        cap_clique_witness = None
        for c, tri in caps:
            if not ((mask >> c) & 1):
                continue
            occ_tri = tuple(u for u in tri if (mask >> u) & 1)
            used = {col[u] for u in occ_tri}
            if len(occ_tri) + 1 > omega_lb:
                omega_lb = len(occ_tri) + 1
                cap_clique_witness = occ_tri + (c,)
            chosen = 0
            while chosen in used:
                chosen += 1
            col[c] = chosen
        # Color pendants
        pendant_witness = None
        for i in range(4):
            p = 10 + i
            if not ((mask >> p) & 1):
                continue
            c = 6 + i
            if (mask >> c) & 1:
                col[p] = 1 if col[c] == 0 else 0
                if omega_lb < 2:
                    omega_lb = 2
                    pendant_witness = (c, p)
            else:
                col[p] = 0
        if omega_lb == 0:
            omega_lb = 1
        # Verify coloring is proper
        verts = [v for v in range(n) if (mask >> v) & 1]
        for u in verts:
            for v in adj[u]:
                if v > u and ((mask >> v) & 1):
                    assert col[u] != col[v]
        num_colors = max(col.values()) + 1
        # Verify a clique of size omega_lb exists (hence chi(H) == omega(H) == omega_lb)
        assert num_colors == omega_lb, (mask, num_colors, omega_lb)
        # Double-check clique witness explicitly
        if omega_lb == 4:
            found_k4 = any(
                ((mask >> c) & 1) and all((mask >> u) & 1 for u in tri)
                for c, tri in caps
            )
            assert found_k4
        elif omega_lb == 3:
            if cap_clique_witness is not None and len(cap_clique_witness) == 3:
                wset = cap_clique_witness
            else:
                wset = tuple(next(u for u in pt if (mask >> u) & 1) for pt in parts)
            for a, b in itertools.combinations(wset, 2):
                assert b in adj[a]
        elif omega_lb == 2:
            if pendant_witness is not None:
                assert pendant_witness[1] in adj[pendant_witness[0]]
            else:
                has_edge = any(
                    ((mask >> v) & 1) for u in verts for v in adj[u] if v > u
                )
                assert has_edge


def verify_polyhedron_integral(ineqs, dim):
    """Verify via exact integer Bareiss determinants that every extreme point
    of {x in R^dim : r . x >= rhs for (r, rhs) in ineqs} lies in Z^dim.
    Also returns count of extreme points and verifies all are in {0, 1}^dim.
    """
    m = len(ineqs)
    verts = set()
    for idxs in itertools.combinations(range(m), dim):
        mat = [ineqs[i][0] for i in idxs]
        d = det_int(mat)
        if d == 0:
            continue
        b = [ineqs[i][1] for i in idxs]
        # Cramer's rule: x_j = num[j] / d
        nums = []
        for j in range(dim):
            mj = [row[:] for row in mat]
            for r in range(dim):
                mj[r][j] = b[r]
            nums.append(det_int(mj))
        # Check feasibility against all inequalities (multiply by |d|)
        feasible = True
        for r, rhs in ineqs:
            lhs = sum(r[j] * nums[j] for j in range(dim))
            if d > 0:
                if lhs < rhs * d:
                    feasible = False
                    break
            else:
                if lhs > rhs * d:
                    feasible = False
                    break
        if not feasible:
            continue
        # Check integrality (and in fact {0, 1})
        pt = []
        for nj in nums:
            assert nj % d == 0, ("Non-integral extreme point!", idxs, nums, d)
            val = nj // d
            assert val in (0, 1), ("Extreme point outside {0,1}!", idxs, nums, d)
            pt.append(val)
        verts.add(tuple(pt))
    return verts


def exact_min_cover(n, cliques, w):
    best = sum(w) + 1
    best_cov = None
    for mask in range(1, 1 << n):
        cost = sum(w[v] for v in range(n) if (mask >> v) & 1)
        if cost >= best:
            continue
        if all(any((mask >> v) & 1 for v in c) for c in cliques):
            best = cost
            best_cov = tuple(v for v in range(n) if (mask >> v) & 1)
    return best, best_cov


def exact_max_packing(n, cliques, w):
    m = len(cliques)
    best = 0
    best_y = None
    y = [0] * m
    rem = list(w)
    def dfs(i, cur):
        nonlocal best, best_y
        if i == m:
            if cur > best:
                best = cur
                best_y = tuple(y)
            return
        # Simple exact upper bound: remaining total weight // min_clique_size (here 2)
        if cur + (sum(rem) // 2) <= best:
            return
        c = cliques[i]
        mx = min(rem[v] for v in c)
        for val in range(mx, -1, -1):
            y[i] = val
            for v in c:
                rem[v] -= val
            dfs(i + 1, cur + val)
            for v in c:
                rem[v] += val
        y[i] = 0
    dfs(0, 0)
    return best, best_y


def main():
    n, adj, edges = build_G_prime()
    assert n == 14 and len(edges) == 28

    # 1. Verify maximal cliques of G'
    cliques = maximal_cliques(n, adj)
    expected_cliques = [
        (0, 1, 2), (0, 1, 3, 6), (0, 2, 4, 7), (0, 3, 4),
        (1, 2, 5, 8), (1, 3, 5), (2, 4, 5), (3, 4, 5, 9),
        (6, 10), (7, 11), (8, 12), (9, 13),
    ]
    assert cliques == expected_cliques, cliques
    # Confirm clutter property (no clique is a subset of another) and no isolated vertices
    for i, c1 in enumerate(cliques):
        assert len(c1) >= 2
        for j, c2 in enumerate(cliques):
            if i != j:
                assert not set(c1).issubset(set(c2))
    assert set().union(*cliques) == set(range(n))

    # 2. Verify G' is perfect (directly on all 2^14 - 1 nonempty induced subgraphs)
    verify_perfect_all_induced(n, adj)

    # 3. Verify C(G') is ideal: exact Bareiss check of all 81 projected pointed polyhedra P_sigma in R^6
    #    (See COUNTEREXAMPLE.md for the exact projection lemma from Q(A') in R^14 to P_sigma in R^6.)
    q6 = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5)]
    tris = [(0, 1, 3), (0, 2, 4), (1, 2, 5), (3, 4, 5)]
    total_verts_seen = set()
    for state in itertools.product((0, 1, 2), repeat=4):
        ineqs = []
        for i in range(6):
            row = [0] * 6
            row[i] = 1
            ineqs.append((row, 0))
        for c in q6:
            row = [0] * 6
            for v in c:
                row[v] = 1
            ineqs.append((row, 1))
        for j in range(4):
            row = [0] * 6
            for v in tris[j]:
                row[v] = 1
            if state[j] == 0:
                ineqs.append((row, 1))
            elif state[j] == 2:
                ineqs.append(([-x for x in row], -1))
        vs = verify_polyhedron_integral(ineqs, 6)
        total_verts_seen |= vs

    # 4. Also directly verify the 10-vertex induced subgraph G = G'[{0..9}] is ideal via exact Bareiss
    #    on all C(8, k) * C(10, k) bases (1 <= k <= 8) of Q(A_10) = {x >= 0 : x A_10 >= 1}.
    cliques10 = [c for c in cliques if all(v < 10 for v in c)]
    assert len(cliques10) == 8
    verts10 = set()
    cand10 = 0
    inv10 = 0
    feas10 = 0
    for k in range(1, 9):
        for r_idx in itertools.combinations(range(8), k):
            for c_idx in itertools.combinations(range(10), k):
                cand10 += 1
                sub = [[1 if c_idx[j] in cliques10[r_idx[i]] else 0 for j in range(k)] for i in range(k)]
                d = det_int(sub)
                if d == 0:
                    continue
                inv10 += 1
                nums = []
                for j in range(k):
                    mj = [row[:] for row in sub]
                    for i in range(k):
                        mj[i][j] = 1
                    nums.append(det_int(mj))
                # Nonnegativity on active cols
                ok = True
                for nj in nums:
                    if (d > 0 and nj < 0) or (d < 0 and nj > 0):
                        ok = False
                        break
                if not ok:
                    continue
                # Feasibility on all 8 clique rows
                for c in cliques10:
                    lhs = sum(nums[j] for j in range(k) if c_idx[j] in c)
                    if (d > 0 and lhs < d) or (d < 0 and lhs > d):
                        ok = False
                        break
                if not ok:
                    continue
                feas10 += 1
                x = [0] * 10
                for j in range(k):
                    assert nums[j] % d == 0, (r_idx, c_idx, nums, d)
                    val = nums[j] // d
                    assert val in (0, 1), (r_idx, c_idx, nums, d)
                    x[c_idx[j]] = val
                verts10.add(tuple(x))
    assert cand10 == 43757 and inv10 == 9411 and feas10 == 6304, (cand10, inv10, feas10)

    # 5. Verify G' fails MFMC (and even unweighted tau = nu) at w = (1, 1, ..., 1)
    w1 = [1] * n
    tau_gp, cov_gp = exact_min_cover(n, cliques, w1)
    nu_gp, y_gp = exact_max_packing(n, cliques, w1)
    assert tau_gp == 6, tau_gp
    assert nu_gp == 5, nu_gp
    assert nu_gp < tau_gp

    # Verify fractional packing certificate y* achieving 6 for w = 1^14 (exact integers times 2!)
    y_star_2 = [1, 0, 0, 1, 0, 1, 1, 0, 2, 2, 2, 2]
    assert sum(y_star_2) == 12  # i.e. <1, y*> = 6
    for v in range(n):
        load2 = sum(y_star_2[i] for i, c in enumerate(cliques) if v in c)
        assert load2 <= 2 * w1[v], (v, load2)

    # Verify G' also certifies I(C(G'))^{(6)} != I(C(G'))^6 via m' = prod_{v=0}^{13} x_v:
    # (every minimal vertex cover has size >= 6, while max pairwise-disjoint cliques is 5)
    assert tau_gp == 6 and nu_gp == 5

    # 6. Verify 10-vertex G fails MFMC at w = (1,1,1,1,1,1,0,0,0,0) (tau = nu* = 2, nu = 1)
    w10 = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0]
    tau_g, cov_g = exact_min_cover(10, cliques10, w10)
    nu_g, y_g = exact_max_packing(10, cliques10, w10)
    assert tau_g == 2, tau_g
    assert nu_g == 1, nu_g
    y10_star_2 = [1, 0, 0, 1, 0, 1, 1, 0]
    assert sum(y10_star_2) == 4  # i.e. <1, y*> = 2
    for v in range(10):
        load2 = sum(y10_star_2[i] for i, c in enumerate(cliques10) if v in c)
        assert load2 <= 2 * w10[v], (v, load2)

    # 7. Confirm G' is non-Meyniel and non-uniform (sanity check vs Theorems in 0902.1354)
    sizes = sorted({len(c) for c in cliques})
    assert sizes == [2, 3, 4]
    # Odd cycle (0, 1, 5, 4, 7) has only the single chord (0, 4), hence non-Meyniel!
    cyc5 = (0, 1, 5, 4, 7)  # edges: 0-1, 1-5, 5-4, 4-7, 7-0
    for i in range(5):
        assert cyc5[(i + 1) % 5] in adj[cyc5[i]]
    chords = [
        (cyc5[i], cyc5[j])
        for i in range(5) for j in range(i + 2, 5)
        if not (i == 0 and j == 4) and cyc5[j] in adj[cyc5[i]]
    ]
    assert len(chords) == 1, chords

    print(
        f"PASS: G' (n={n}, m={len(edges)}, |C|={len(cliques)}, sizes={sizes}, "
        f"perfect=all_{(1 << n) - 1}_induced, 81_P_sigma_verts={len(total_verts_seen)}_all_01, "
        f"w=1^14: tau={tau_gp}=nu*, nu={nu_gp}<6, cov={cov_gp}, y={y_gp}); "
        f"G10 (n=10, |C|={len(cliques10)}, cand={cand10}, inv={inv10}, feas={feas10}, Q_verts={len(verts10)}_all_01, "
        f"w=[1^6,0^4]: tau={tau_g}=nu*, nu={nu_g}<2, cov={cov_g}); "
        f"non-Meyniel 5-cycle={cyc5} chords={chords}"
    )


if __name__ == "__main__":
    main()
