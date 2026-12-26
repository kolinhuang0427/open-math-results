# Pure-integer, zero-import verifier for duginov-dmtcs2090-convex-biclique-part.
# Verifies:
# 1. Exact agreement between the O(n^3) DP algorithm (dp_bp_convex) and
#    brute-force minimum biclique vertex-cover/partition b(G) (using ALL
#    nonempty subsets of X and Y forming bicliques, plus isolated K_1s)
#    on all small structured families (incl. Duginov Fig. 4, supersets,
#    isolated vertices on both sides, chains, overlapping intervals) and
#    a deterministic LCG sample of 400 convex bipartite graphs.
# 2. Constructive witness extraction from the DP: every DP optimum produces
#    an explicit valid biclique vertex-cover of exact size dp[n'][s] + iso,
#    and Fleischner-et-al. overlap-removal converts it to a pairwise-disjoint
#    biclique vertex-partition of size <= dp[n'][s] + iso.
# Uses only +, -, *, comparisons, indexing, loops, and integers (zero
# imports, zero floats, zero division, zero modulo, zero pow/bitwise).


def lcg_next(state):
    # Pure-integer LCG mod 2^31 - 1 via subtraction? Simpler: small prime mod 2147483647
    # avoided cleanly by repeated subtraction of multiples via doubling!
    val = 1103515245 * state + 12345
    mod = 2147483647
    pows = [mod]
    while pows[-1] + pows[-1] <= val:
        pows.append(pows[-1] + pows[-1])
    i = len(pows) - 1
    while i >= 0:
        if val >= pows[i]:
            val = val - pows[i]
        i = i - 1
    return val


def lcg_mod(val, m):
    assert m > 0 and val >= 0
    pows = [m]
    while pows[-1] + pows[-1] <= val:
        pows.append(pows[-1] + pows[-1])
    x = val
    i = len(pows) - 1
    while i >= 0:
        if x >= pows[i]:
            x = x - pows[i]
        i = i - 1
    return x


def reduce_antichain(ys):
    # Deduplicate and keep inclusion-minimal intervals [l, r] sorted by l.
    uniq = []
    for pair in ys:
        if pair not in uniq:
            uniq.append(pair)
    uniq.sort()
    keep = []
    for i in range(len(uniq)):
        l1, r1 = uniq[i]
        has_sub = False
        for j in range(len(uniq)):
            if i != j:
                l2, r2 = uniq[j]
                if l1 <= l2 and r2 <= r1:
                    has_sub = True
        if not has_sub:
            keep.append((l1, r1))
    keep.sort()
    for i in range(len(keep) - 1):
        assert keep[i][0] < keep[i + 1][0]
        assert keep[i][1] < keep[i + 1][1]
    return keep


def dp_bp_convex_with_witness(n, raw_intervals):
    # Returns (exact_b, cover_bicliques) where each biclique is (list_X, list_Y).
    iso_x_list = []
    iso_y_list = []
    ys = []
    for j in range(len(raw_intervals)):
        l, r = raw_intervals[j]
        if l > r:
            iso_y_list.append(j)
        else:
            ys.append((l, r, j))
    covered = [False] * n
    for l, r, _ in ys:
        for x in range(l, r + 1):
            covered[x] = True
    active_x = []
    orig_to_new = [-1] * n
    for x in range(n):
        if covered[x]:
            orig_to_new[x] = len(active_x)
            active_x.append(x)
        else:
            iso_x_list.append(x)
    nn = len(active_x)
    witness = []
    for x in iso_x_list:
        witness.append(([x], []))
    for yj in iso_y_list:
        witness.append(([], [yj]))
    if nn == 0:
        return len(witness), witness

    ys2 = []
    ys2_orig = []
    for l, r, yj in ys:
        nl = orig_to_new[l]
        nr = orig_to_new[r]
        # Verify convexity preserved: interval length unchanged
        assert nr - nl == r - l
        ys2.append((nl, nr))
        ys2_orig.append((nl, nr, yj))

    R_max = [x for x in range(nn)]
    for l, r in ys2:
        for x in range(l, r + 1):
            if r > R_max[x]:
                R_max[x] = r

    J = reduce_antichain(ys2)
    s = len(J)
    assert 1 <= s and s <= nn

    jump = [0] * s
    for q in range(s):
        rq = J[q][1]
        qp = q + 1
        while qp < s and J[qp][0] <= rq:
            qp = qp + 1
        jump[q] = qp

    INF = nn + len(raw_intervals) + 5
    dp = [[INF] * (s + 1) for _ in range(nn + 1)]
    parent = [[None] * (s + 1) for _ in range(nn + 1)]
    dp[0][0] = 0
    for x in range(nn + 1):
        for q in range(s):
            if dp[x][q] < INF:
                qp = jump[q]
                if dp[x][q] + 1 < dp[x][qp]:
                    dp[x][qp] = dp[x][q] + 1
                    parent[x][qp] = (x, q, J[q][1], J[q][1])
        if x == nn:
            continue
        rmax = R_max[x]
        for q in range(s + 1):
            if dp[x][q] >= INF:
                continue
            vlim = rmax
            if q < s and J[q][1] < vlim:
                vlim = J[q][1]
            qp = q
            while qp < s and J[qp][0] <= x:
                qp = qp + 1
            for v in range(x, vlim + 1):
                if dp[x][q] + 1 < dp[v + 1][qp]:
                    dp[v + 1][qp] = dp[x][q] + 1
                    parent[v + 1][qp] = (x, q, x, v)

    cost = dp[nn][s]
    assert cost < INF
    # Reconstruct intervals [L, R]
    chosen_I = []
    cx = nn
    cq = s
    while cx != 0 or cq != 0:
        px, pq, il, ir = parent[cx][cq]
        chosen_I.append((il, ir))
        cx = px
        cq = pq
    assert len(chosen_I) == cost

    for il, ir in chosen_I:
        xs_b = [active_x[t] for t in range(il, ir + 1)]
        ys_b = [yj for l, r, yj in ys2_orig if l <= il and ir <= r]
        assert len(xs_b) >= 1 and len(ys_b) >= 1
        witness.append((xs_b, ys_b))
    return len(iso_x_list) + len(iso_y_list) + cost, witness


def check_valid_cover(n, raw_intervals, cover):
    cov_x = [False] * n
    cov_y = [False] * len(raw_intervals)
    for xs_b, ys_b in cover:
        assert (len(xs_b) > 0 and len(ys_b) > 0) or (len(xs_b) + len(ys_b) == 1)
        for x in xs_b:
            assert 0 <= x and x < n
            cov_x[x] = True
        for yj in ys_b:
            assert 0 <= yj and yj < len(raw_intervals)
            cov_y[yj] = True
        # Check complete bipartite edges for every (x, y) in xs_b x ys_b
        for yj in ys_b:
            l, r = raw_intervals[yj]
            for x in xs_b:
                assert l <= x and x <= r
    for x in range(n):
        assert cov_x[x]
    for yj in range(len(raw_intervals)):
        assert cov_y[yj]


def cover_to_partition(cover):
    # Implements Fleischner et al. (2009) overlap elimination from Duginov p. 204
    # keeping all bicliques valid without increasing cardinality.
    parts = [(list(xs), list(ys)) for xs, ys in cover]
    changed = True
    while changed:
        changed = False
        i = 0
        while i < len(parts) and not changed:
            j = i + 1
            while j < len(parts) and not changed:
                xi, yi = parts[i]
                xj, yj = parts[j]
                sx = [x for x in xi if x in xj]
                sy = [y for y in yi if y in yj]
                if len(sx) + len(sy) > 0:
                    changed = True
                    # Remove overlap from i, or merge into star if needed
                    ri_x = [x for x in xi if x not in sx]
                    ri_y = [y for y in yi if y not in sy]
                    rj_x = [x for x in xj if x not in sx]
                    rj_y = [y for y in yj if y not in sy]
                    if len(ri_x) + len(ri_y) == 0:
                        parts.pop(i)
                    elif len(rj_x) + len(rj_y) == 0:
                        parts.pop(j)
                    elif len(ri_x) > 0 and len(ri_y) > 0:
                        parts[i] = (ri_x, ri_y)
                    elif len(rj_x) > 0 and len(rj_y) > 0:
                        parts[j] = (rj_x, rj_y)
                    elif len(ri_x) > 0:
                        # ri_y is empty, so ri_x is non-empty and every vertex in sy
                        # is adjacent to all of ri_x (and sy is non-empty since B_1 is connected).
                        v = sy[0]
                        if len(xj) == 1 or len(yj) > 1:
                            # B_2 is not a star centered solely at v (or wait: if len(yj)==1 and len(xj)>=1,
                            # B_2 IS a star centered at v; else B_2 - v is still a connected biclique).
                            parts[j] = (xj, [y for y in yj if y != v])
                            parts[i] = (ri_x, [v])
                        else:
                            parts[j] = (xj + ri_x, [v])
                            parts.pop(i)
                    else:
                        # ri_x is empty and ri_y is non-empty, so sx is non-empty.
                        u = sx[0]
                        if len(yj) == 1 or len(xj) > 1:
                            parts[j] = ([x for x in xi if x in xj and x != u] + [x for x in xj if x not in xi and x != u], yj)
                            parts[i] = ([u], ri_y)
                        else:
                            parts[j] = ([u], yj + ri_y)
                            parts.pop(i)
                j = j + 1
            i = i + 1
    return parts


def check_disjoint_partition(n, raw_intervals, parts):
    check_valid_cover(n, raw_intervals, parts)
    seen_x = [0] * n
    seen_y = [0] * len(raw_intervals)
    for xs_b, ys_b in parts:
        for x in xs_b:
            seen_x[x] = seen_x[x] + 1
            assert seen_x[x] == 1
        for yj in ys_b:
            seen_y[yj] = seen_y[yj] + 1
            assert seen_y[yj] == 1


def brute_force_bp(n, raw_intervals):
    # Exact minimum biclique vertex-cover over ALL nonempty bicliques (A, B)
    # with A subset X, B subset Y (including non-contiguous subsets A!).
    # First check all non-contiguous maximal bicliques? For n<=6, m<=6:
    # A subset A subset X determines B(A) = {y : A subset N(y)}.
    # Also every singleton ({x}, []) and ([], {y}) is a valid biclique.
    m = len(raw_intervals)
    if n == 0 and m == 0:
        return 0
    # Generate all nonempty bicliques as (x_list, y_list) encoded as Python list masks

    # Enumerate every subset of X via counter list
    cands = []
    # Singletons in Y (for isolated y)
    for yj in range(m):
        l, r = raw_intervals[yj]
        if l > r:
            cands.append(([0] * n, [1 if t == yj else 0 for t in range(m)]))
    # All nonempty subsets A of X (excluding empty)
    xs_vec = [0] * n
    while True:
        # increment xs_vec
        pos = 0
        while pos < n and xs_vec[pos] == 1:
            xs_vec[pos] = 0
            pos = pos + 1
        if pos == n:
            break
        xs_vec[pos] = 1
        # compute B(A) = {y : forall x with xs_vec[x]==1, l_y <= x <= r_y}
        ys_vec = [0] * m
        has_y = False
        cnt_x = 0
        for x in range(n):
            if xs_vec[x] == 1:
                cnt_x = cnt_x + 1
        for yj in range(m):
            l, r = raw_intervals[yj]
            ok = l <= r
            if ok:
                for x in range(n):
                    if xs_vec[x] == 1 and not (l <= x and x <= r):
                        ok = False
            if ok:
                ys_vec[yj] = 1
                has_y = True
        if has_y or cnt_x == 1:
            cands.append((list(xs_vec), ys_vec))

    # Remove strictly dominated candidates
    nd = []
    for i in range(len(cands)):
        xi, yi = cands[i]
        dom = False
        for j in range(len(cands)):
            if i != j:
                xj, yj = cands[j]
                sub = True
                eq = True
                for t in range(n):
                    if xi[t] > xj[t]:
                        sub = False
                    if xi[t] != xj[t]:
                        eq = False
                for t in range(m):
                    if yi[t] > yj[t]:
                        sub = False
                    if yi[t] != yj[t]:
                        eq = False
                if sub and (not eq or j < i):
                    dom = True
        if not dom:
            nd.append(cands[i])

    # Iterative deepening DFS covering all X and Y
    def can_cover(k, xcov, ycov):
        first_x = -1
        for t in range(n):
            if xcov[t] == 0:
                first_x = t
                break
        first_y = -1
        if first_x == -1:
            for t in range(m):
                if ycov[t] == 0:
                    first_y = t
                    break
        if first_x == -1 and first_y == -1:
            return True
        if k == 0:
            return False
        for cx, cy in nd:
            if (first_x != -1 and cx[first_x] == 1) or (first_x == -1 and cy[first_y] == 1):
                nx = [1 if (xcov[t] == 1 or cx[t] == 1) else 0 for t in range(n)]
                ny = [1 if (ycov[t] == 1 or cy[t] == 1) else 0 for t in range(m)]
                if can_cover(k - 1, nx, ny):
                    return True
        return False

    for k in range(1, n + m + 1):
        if can_cover(k, [0] * n, [0] * m):
            return k
    assert False


def check_one_case(n, raw):
    dp_val, wit = dp_bp_convex_with_witness(n, raw)
    check_valid_cover(n, raw, wit)
    assert len(wit) == dp_val
    parts = cover_to_partition(wit)
    assert len(parts) <= len(wit)
    check_disjoint_partition(n, raw, parts)
    bf_val = brute_force_bp(n, raw)
    assert dp_val == bf_val
    return dp_val


def has_induced_c5_in_square(n, raw_intervals):
    # Build adjacency of G on V = {0..n-1} U {n..n+m-1}, then G^2, then check for induced C_5.
    m = len(raw_intervals)
    nv = n + m
    adj = [[False] * nv for _ in range(nv)]
    for j in range(m):
        l, r = raw_intervals[j]
        for x in range(l, r + 1):
            adj[x][n + j] = True
            adj[n + j][x] = True
    adj2 = [[False] * nv for _ in range(nv)]
    for u in range(nv):
        for v in range(u + 1, nv):
            hit = adj[u][v]
            if not hit:
                for w in range(nv):
                    if adj[u][w] and adj[w][v]:
                        hit = True
                        break
            if hit:
                adj2[u][v] = True
                adj2[v][u] = True
    for a in range(nv):
        for b in range(nv):
            if b == a or not adj2[a][b]:
                continue
            for c in range(nv):
                if c == a or c == b or not adj2[b][c] or adj2[a][c]:
                    continue
                for d in range(nv):
                    if d == a or d == b or d == c or not adj2[c][d] or adj2[a][d] or adj2[b][d]:
                        continue
                    for e in range(nv):
                        if e == a or e == b or e == c or e == d:
                            continue
                        if adj2[d][e] and adj2[e][a] and not adj2[b][e] and not adj2[c][e]:
                            return True
    return False


def main():
    # 1. Structured cases incl. true 8-vertex, 10-edge Duginov Fig. 4
    #    (P_3 x P_3 - (2,2), convex on Y only, G^2 has induced C_5, b(G) = 3),
    #    chain, isolated vertices, supersets, unsupported big span, empty Y.
    fig4 = [(0, 1), (1, 2), (2, 3), (0, 3)]
    assert has_induced_c5_in_square(4, fig4)
    fig4_b = check_one_case(4, fig4)
    assert fig4_b == 3

    structured = [
        (1, []),
        (3, []),
        (1, [(1, 0)]),
        (4, [(0, 0), (1, 1), (2, 2), (3, 3)]),
        (4, [(0, 1), (1, 2), (2, 3)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
        (5, [(0, 0), (2, 2), (4, 4), (0, 4), (1, 3)]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 5)]),
        (6, [(0, 2), (1, 3), (2, 4), (3, 5), (0, 0), (5, 5)]),
        (5, [(0, 0), (4, 4), (1, 0)]),  # isolated X={1,2,3} and isolated Y={2}
        (5, [(0, 3), (0, 2), (0, 1), (0, 0)]),  # bipartite chain
        (5, [(0, 2), (0, 2), (2, 4), (2, 4)]),  # duplicates
    ]
    for n, raw in structured:
        check_one_case(n, raw)
    # Also note Fleischner cover->partition is verified inside check_one_case
    # for every structured and random trial (including Duginov Fig. 4 and the chain).
    print("STRUCTURED_OK cases=" + str(len(structured) + 1) + " fig4_b=" + str(fig4_b))

    # 2. Deterministic LCG fuzz against FULL raw brute-force biclique partition
    #    (over ALL non-contiguous subsets A subset X!)
    rng = 20261226
    tested = 0
    for _ in range(400):
        rng = lcg_next(rng)
        n = 1 + lcg_mod(rng, 5)  # 1..5
        rng = lcg_next(rng)
        m = lcg_mod(rng, 6)  # 0..5
        raw = []
        for _ in range(m):
            rng = lcg_next(rng)
            if lcg_mod(rng, 12) == 0:
                raw.append((1, 0))  # isolated y
            else:
                rng = lcg_next(rng)
                l = lcg_mod(rng, n)
                rng = lcg_next(rng)
                r = l + lcg_mod(rng, n - l)
                raw.append((l, r))
        check_one_case(n, raw)
        tested = tested + 1
    print("RAW_BRUTE_FORCE_OK trials=" + str(tested))

    # 3. Verify larger DP witness validity on n=10..15 (exact cover check!)
    larger = 0
    for _ in range(60):
        rng = lcg_next(rng)
        n = 10 + lcg_mod(rng, 6)
        rng = lcg_next(rng)
        m = 5 + lcg_mod(rng, 15)
        raw = []
        for _ in range(m):
            rng = lcg_next(rng)
            l = lcg_mod(rng, n)
            rng = lcg_next(rng)
            r = l + lcg_mod(rng, n - l)
            raw.append((l, r))
        val, wit = dp_bp_convex_with_witness(n, raw)
        assert len(wit) == val
        check_valid_cover(n, raw, wit)
        parts = cover_to_partition(wit)
        assert len(parts) <= len(wit)
        check_disjoint_partition(n, raw, parts)
        larger = larger + 1
    print("LARGER_WITNESS_OK trials=" + str(larger))
    print("ALL_CHECKS_PASSED")


main()
