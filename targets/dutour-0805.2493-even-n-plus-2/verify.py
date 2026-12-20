"""Pure-stdlib zero-import exact-integer verification for targets/dutour-0805.2493-even-n-plus-2.

Zero floats, zero complex, zero ast.Div, zero ast.Pow, zero imports.

Verifies:
1. All parameter-component type tuples (a, b, w, c, u, z) for even m = n + 2 satisfy:
   - n + 2 - 2*r == s - w - u - 2*z,
   - if s <= 1 then n + 2 - 2*r <= 0,
   - if s >= 2 then n + 2 - 2*r <= s,
   exhaustively for n = 4, 6, 8, 10, 12, 14 (with z in {0, 1, 2}).
2. Cross-intersecting matchings bound (Lemma 3): exhaustive check on K_4 (all 3 matchings
   of size 2 are pairwise cross-intersecting, no pair equal) and all triples of 2-matchings
   on 5 and 6 vertices (no matching of size 3 cross-intersects any matching of size >= 2).
3. Exact arithmetic bound for all even n from 4 to 200:
   for n >= 8, 2 * (n*(n+1)//2) < n*(n+2) - max(6, (n+2)//2).
   Prints explicit lower bounds for n = 4, 6, 8, 10, 12, 14, 16.
4. Verifies the known n = 4 (m = 6, N = 10) and n = 6 (m = 8, N = 21) packings from
   0805.2493v2 PackingProbability.tex and flte8_6.tex #1 are non-extensible and hit our
   bound tightly (s = [2, 0, 2, 0], sum = 4 at n = 4; s = [0, 0, 0, 2, 2, 2], sum = 6 at n = 6),
   and that the n = 6, N = 22 structure flte8_6.tex #2 hits the |T| = 1 bound tightly
   (s = [0, 0, 0, 0, 0, 4], sum = 4, N = 22).
"""


def check_lemma2_types():
    checked = 0
    for n in (4, 6, 8, 10, 12, 14):
        m = n + 2
        for a in range(m // 4 + 1):
            rem1 = m - 4 * a
            for b in range(rem1 // 3 + 1):
                rem2 = rem1 - 3 * b
                for w in range(rem2 // 2 + 1):
                    rem3 = rem2 - 2 * w
                    for c in range(rem3 // 2 + 1):
                        u = rem3 - 2 * c
                        for z in (0, 1, 2):
                            r = a + b + w + c + u + z
                            s = 2 * a + b + w
                            diff = m - 2 * r
                            assert diff == s - w - u - 2 * z, (n, a, b, w, c, u, z)
                            assert (b + u) % 2 == 0, (n, a, b, w, c, u, z)
                            if s <= 1:
                                assert diff <= 0, (n, a, b, w, c, u, z, diff)
                            else:
                                assert diff <= s, (n, a, b, w, c, u, z, diff)
                            checked += 1
    return f"Lemma 2 exhaustive column-type check OK ({checked} tuples, even n=4..14)"


def check_lemma3_matchings():
    # Enumerate all 2-edge matchings on 4, 5, 6 vertices and verify cross-intersection lemma
    def matchings_of_size(v_count, k):
        edges = [(i, j) for i in range(v_count) for j in range(i + 1, v_count)]
        out = []

        def rec(idx, used_mask, cur):
            if len(cur) == k:
                out.append(tuple(cur))
                return
            if idx == len(edges):
                return
            a, b = edges[idx]
            em = (1 << a) | (1 << b)
            if (used_mask & em) == 0:
                cur.append(em)
                rec(idx + 1, used_mask | em, cur)
                cur.pop()
            rec(idx + 1, used_mask, cur)

        rec(0, 0, [])
        return out

    def cross_int(m1, m2):
        for p in m1:
            for q in m2:
                if (p & q) == 0:
                    return False
        return True

    # On 6 vertices, no 3-matching cross-intersects any 2-matching
    m6_3 = matchings_of_size(6, 3)
    m6_2 = matchings_of_size(6, 2)
    for a in m6_3:
        for b in m6_2:
            assert not cross_int(a, b)

    # On 5 vertices, any pair of cross-intersecting 2-matchings uses only 4 vertices
    # and forms two distinct 1-factors of that K_4
    m5_2 = matchings_of_size(5, 2)
    ci_pairs = 0
    for i in range(len(m5_2)):
        for j in range(i + 1, len(m5_2)):
            if cross_int(m5_2[i], m5_2[j]):
                u1 = m5_2[i][0] | m5_2[i][1]
                u2 = m5_2[j][0] | m5_2[j][1]
                assert u1 == u2 and u1.bit_count() == 4
                ci_pairs += 1
    assert ci_pairs == 5 * 3  # 5 choices of 4-subset, C(3,2) = 3 pairs of 1-factors each

    # On 6 vertices, every maximal clique of pairwise cross-intersecting 2-matchings has size 3
    adj = {}
    for i in range(len(m6_2)):
        adj[i] = set()
    for i in range(len(m6_2)):
        for j in range(i + 1, len(m6_2)):
            if cross_int(m6_2[i], m6_2[j]):
                adj[i].add(j)
                adj[j].add(i)
                u1 = m6_2[i][0] | m6_2[i][1]
                u2 = m6_2[j][0] | m6_2[j][1]
                assert u1 == u2 and u1.bit_count() == 4
    # No 4-clique: each vertex i has neighbors only among the 2 other 1-factors on the same 4-set
    for i in range(len(m6_2)):
        assert len(adj[i]) == 2
        nbs = list(adj[i])
        assert nbs[1] in adj[nbs[0]]

    return "Lemma 3 cross-intersecting matchings OK (K_4, K_5, K_6 exhaustive)"


def check_bound_arithmetic():
    summary = []
    for n in range(4, 202, 2):
        m = n + 2
        half_m = m // 2
        cap = 6 if 6 >= half_m else half_m
        # Minimum integer N with 2*N >= n*m - cap
        rhs = n * m - cap
        lb = (rhs + 1) // 2
        target = (n * (n + 1)) // 2
        if n == 4:
            assert lb == 9 and lb <= target, (n, lb, target)
        elif n == 6:
            assert lb == target, (n, lb, target)
        else:
            assert lb > target, (n, lb, target)
        if n <= 16:
            summary.append(f"n={n}: N>={lb} vs {target}")
    return "Arithmetic bound OK (even n=4..200): " + ", ".join(summary)


def verify_packing(name, mat, expected_N, expected_s):
    m = len(mat)
    n = len(mat[0])
    # Pairwise non-overlapping
    for i in range(m):
        for j in range(i + 1, m):
            ok = False
            for c in range(n):
                if mat[i][c][0] == mat[j][c][0] and mat[i][c][1] != mat[j][c][1]:
                    ok = True
                    break
            assert ok, (name, i, j)
    # Parameter count and distinctness across coordinates
    coord_params = []
    all_params = set()
    s_list = []
    col_opts = []
    for c in range(n):
        by_p = {}
        for i in range(m):
            p, b = mat[i][c]
            if p not in by_p:
                by_p[p] = [0, 0]
            by_p[p][b] |= 1 << i
        ps = set(by_p.keys())
        assert all_params.isdisjoint(ps), (name, c)
        all_params |= ps
        coord_params.append(ps)
        s_c = 0
        opts = []
        for d in by_p.values():
            for b in (0, 1):
                sz = d[b].bit_count()
                assert sz <= 2, (name, c, sz)
                if sz == 2:
                    s_c += 1
                if sz > 0:
                    opts.append(d[b])
        s_list.append(s_c)
        col_opts.append(opts)
    assert len(all_params) == expected_N, (name, len(all_params), expected_N)
    assert s_list == expected_s, (name, s_list, expected_s)

    # Verify non-extensible: no choice of 1 option per col covers all m cubes
    full = (1 << m) - 1

    def has_ext(c, cov):
        if cov == full:
            return True
        if c == n:
            return False
        for mk in col_opts[c]:
            if has_ext(c + 1, cov | mk):
                return True
        return False

    assert not has_ext(0, 0), (name, "extensible!")

    # Verify Universal Union-Size Bound for all q=1,2 subsets
    for c in range(n):
        for mk in col_opts[c]:
            assert mk.bit_count() <= 2
    for c1 in range(n):
        for c2 in range(c1 + 1, n):
            for mk1 in col_opts[c1]:
                for mk2 in col_opts[c2]:
                    assert (mk1 | mk2).bit_count() <= 3


def check_known_packings():
    # n=4, m=6, N=10 from 0805.2493v2 PackingProbability.tex L1351-1359
    m4 = [
        [(1, 0), (2, 0), (3, 0), (4, 0)],
        [(5, 0), (6, 0), (7, 0), (4, 1)],
        [(1, 1), (8, 0), (7, 1), (9, 0)],
        [(5, 1), (8, 1), (3, 1), (10, 0)],
        [(1, 1), (6, 1), (7, 0), (10, 1)],
        [(5, 0), (2, 1), (7, 1), (9, 1)],
    ]
    verify_packing("n=4", m4, 10, [2, 0, 2, 0])

    # n=6, m=8, N=21 from 0805.2493v2 flte8_6.tex #1
    m6_21 = [
        [(1, 0), (5, 0), (9, 0), (14, 1), (17, 1), (19, 0)],
        [(1, 1), (6, 0), (10, 0), (13, 1), (16, 1), (19, 0)],
        [(2, 0), (5, 1), (11, 0), (13, 0), (18, 0), (20, 0)],
        [(2, 1), (7, 0), (9, 1), (15, 0), (16, 0), (21, 0)],
        [(3, 0), (6, 1), (12, 0), (14, 0), (18, 1), (21, 1)],
        [(3, 1), (8, 0), (10, 1), (15, 1), (17, 0), (20, 1)],
        [(4, 0), (7, 1), (12, 1), (13, 1), (17, 1), (19, 1)],
        [(4, 1), (8, 1), (11, 1), (14, 1), (16, 1), (19, 1)],
    ]
    verify_packing("n=6 #1 (N=21)", m6_21, 21, [0, 0, 0, 2, 2, 2])

    # n=6, m=8, N=22 from 0805.2493v2 flte8_6.tex #2
    m6_22 = [
        [(1, 0), (5, 0), (9, 0), (13, 0), (17, 0), (21, 0)],
        [(1, 1), (6, 0), (10, 0), (14, 0), (18, 0), (21, 0)],
        [(2, 0), (5, 1), (10, 1), (15, 0), (19, 0), (22, 0)],
        [(2, 1), (6, 1), (9, 1), (16, 0), (20, 0), (22, 0)],
        [(3, 0), (7, 0), (11, 0), (13, 1), (18, 1), (22, 1)],
        [(3, 1), (8, 0), (12, 0), (14, 1), (17, 1), (22, 1)],
        [(4, 0), (7, 1), (12, 1), (15, 1), (20, 1), (21, 1)],
        [(4, 1), (8, 1), (11, 1), (16, 1), (19, 1), (21, 1)],
    ]
    verify_packing("n=6 #2 (N=22)", m6_22, 22, [0, 0, 0, 0, 0, 4])

    return "Known packings n=4 (N=10), n=6 #1 (N=21), n=6 #2 (N=22) verified non-extensible & tight"


def main():
    print(check_lemma2_types())
    print(check_lemma3_matchings())
    print(check_bound_arithmetic())
    print(check_known_packings())
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
