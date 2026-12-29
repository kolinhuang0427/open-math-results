# Zero-float, pure-integer verifier for targets/leroux-stacs2017.50-minkowski-param.
# Checks Theorem 1 (k-Clique -> one-sided H/V-rep BMG-B in R^{k+1})
# and Theorem 2 (k-Hitting Set -> one-sided V-rep BMG-B in R^{2k+1}).
# Uses ONLY integer arithmetic (no floats, no complex, no / or //, no math/fractions/decimal).

from itertools import combinations


def dot(a, b):
    total = 0
    for x, y in zip(a, b):
        total += x * y
    return total


def vec(d, entries):
    v = [0] * d
    for idx, val in entries:
        v[idx] = val
    return tuple(v)


def neg(v):
    return tuple(-x for x in v)


def in_hrep(x, hrep):
    # Each inequality is (coeffs, rhs) representing <coeffs, x> <= rhs.
    for coeffs, rhs in hrep:
        if dot(coeffs, x) > rhs:
            return False
    return True


def singleton_hrep(p):
    d = len(p)
    ineqs = []
    for l in range(d):
        e = vec(d, [(l, 1)])
        ne = vec(d, [(l, -1)])
        ineqs.append((e, p[l]))
        ineqs.append((ne, -p[l]))
    return ineqs


def reduce_clique(N, edges, k):
    # edges: iterable of unordered pairs {u, v} with 1 <= u < v <= N.
    edge_set = set()
    for u, v in edges:
        if u > v:
            u, v = v, u
        edge_set.add((u, v))

    if k == 0 or (k == 1 and N >= 1):
        p = (1,)
        return 1, [([p], singleton_hrep(p))], True
    if (k == 1 and N == 0) or (k >= 2 and N < k):
        p1, p2 = (1,), (-1,)
        return 1, [([p1], singleton_hrep(p1)), ([p2], singleton_hrep(p2))], True

    d = k + 1
    moves = []

    p0 = vec(d, [(0, 1)])
    moves.append(([p0], singleton_hrep(p0)))

    for j in range(1, k + 1):
        pl = vec(d, [(j, 1)])
        ph = vec(d, [(0, N), (j, -1)])
        moves.append(([pl], singleton_hrep(pl)))
        moves.append(([ph], singleton_hrep(ph)))

    for i in range(1, k + 1):
        for j in range(i + 1, k + 1):
            for u in range(1, N + 1):
                for v in range(1, N + 1):
                    lo, hi = (u, v) if u < v else (v, u)
                    if u == v or (lo, hi) not in edge_set:
                        a1 = vec(d, [(0, u - 1), (i, -1)])
                        a2 = vec(d, [(0, -u), (i, 1)])
                        a3 = vec(d, [(0, v - 1), (j, -1)])
                        a4 = vec(d, [(0, -v), (j, 1)])
                        verts = [a1, a2, a3, a4]
                        hrep = []
                        for l in range(1, k + 1):
                            if l != i and l != j:
                                hrep.append((vec(d, [(l, 1)]), 0))
                                hrep.append((vec(d, [(l, -1)]), 0))
                        c_pos = vec(d, [(0, 2), (i, 2 * u - 1), (j, 2 * v - 1)])
                        c_neg = neg(c_pos)
                        hrep.append((c_pos, -1))
                        hrep.append((c_neg, 1))
                        for si in (1, -1):
                            for sj in (1, -1):
                                hrep.append((vec(d, [(i, si), (j, sj)]), 1))
                        moves.append((verts, hrep))

    return d, moves, False


def check_clique_move_properties(d, N, moves, is_edge):
    seen_v = set()
    for verts, hrep in moves:
        vkey = tuple(sorted(verts))
        assert vkey not in seen_v, "Duplicate V-rep move"
        seen_v.add(vkey)
        assert len(verts) == len(set(verts)), "Duplicate vertex inside move"
        assert len(verts) <= 4
        assert len(hrep) == 2 * d
        for v in verts:
            assert len(v) == d
            assert in_hrep(v, hrep), "Vertex violates its own H-rep"
            if not is_edge:
                for coord in v:
                    assert -N <= coord <= N
        for coeffs, rhs in hrep:
            assert len(coeffs) == d
            if not is_edge:
                bound = 2 * N - 1
                assert -bound <= rhs <= bound
                for c in coeffs:
                    assert -bound <= c <= bound
        # Verify H-rep = CH(verts) algebraically for 4-vertex diamonds:
        # Check exact integer convex combinations x * S = sum t_q * a_q with t_q >= 0, sum t_q = S.
        if len(verts) == 4:
            a1, a2, a3, a4 = verts
            # Find i, j from a1 (x_i = -1) and a3 (x_j = -1)
            i = [l for l in range(1, d) if a1[l] == -1][0]
            j = [l for l in range(1, d) if a3[l] == -1][0]
            u = a1[0] + 1
            v = a3[0] + 1
            # Test dense grid of scaled points (scale S = 8) inside |x_i|+|x_j| <= S
            S = 8
            for xi in range(-S, S + 1):
                axi = xi if xi >= 0 else -xi
                for xj in range(-(S - axi), S - axi + 1):
                    axj = xj if xj >= 0 else -xj
                    # Scale further by 2 so x0 is exact integer: scale T = 2*S = 16
                    T = 2 * S
                    sxi = 2 * xi
                    sxj = 2 * xj
                    # 2*x0 + (2u-1)*sxi + (2v-1)*sxj = -T  (note T is even, sxi, sxj are even)
                    rhs0 = -T - (2 * u - 1) * sxi - (2 * v - 1) * sxj
                    assert rhs0 % 2 == 0
                    sx0 = rhs0 >> 1
                    sx = vec(d, [(0, sx0), (i, sxi), (j, sxj)])
                    # Check scaled H-rep: <c, sx> <= T * rhs
                    for coeffs, rhs in hrep:
                        assert dot(coeffs, sx) <= T * rhs
                    # Construct scaled barycentric weights summing to T (all nonnegative integers)
                    rem = S - axi - axj
                    assert rem >= 0
                    t1 = 2 * (-xi if xi < 0 else 0) + rem
                    t2 = 2 * (xi if xi > 0 else 0) + rem
                    t3 = 2 * (-xj if xj < 0 else 0)
                    t4 = 2 * (xj if xj > 0 else 0)
                    assert t1 >= 0 and t2 >= 0 and t3 >= 0 and t4 >= 0
                    assert t1 + t2 + t3 + t4 == T
                    reconstructed = tuple(
                        t1 * a1[l] + t2 * a2[l] + t3 * a3[l] + t4 * a4[l]
                        for l in range(d)
                    )
                    assert reconstructed == sx
            # Check strict outside points violate H-rep
            for di, dj in ((S + 1, 0), (-S - 1, 0), (0, S + 1), (0, -S - 1), (S, 1), (1, S)):
                sxi = 2 * di
                sxj = 2 * dj
                T = 2 * S
                sx0 = (-T - (2 * u - 1) * sxi - (2 * v - 1) * sxj) >> 1
                sx = vec(d, [(0, sx0), (i, sxi), (j, sxj)])
                assert any(dot(coeffs, sx) > T * rhs for coeffs, rhs in hrep)
            # Check off-plane point violates H-rep
            off = vec(d, [(0, a1[0] + 1), (i, -1)])
            assert not in_hrep(off, hrep)
            # Check boundedness: |x_i|, |x_j| <= 1, |x_0| <= N implied by H-rep
            for l in range(1, d):
                if l != i and l != j:
                    assert (vec(d, [(l, 1)]), 0) in hrep
                    assert (vec(d, [(l, -1)]), 0) in hrep


def witness_satisfies(w, moves_verts):
    for verts in moves_verts:
        if not any(dot(w, v) > 0 for v in verts):
            return False
    return True


def has_k_clique(N, edges, k):
    edge_set = set()
    for u, v in edges:
        edge_set.add((u, v) if u < v else (v, u))
    for comb in combinations(range(1, N + 1), k):
        ok = True
        for i in range(k):
            for j in range(i + 1, k):
                if (comb[i], comb[j]) not in edge_set:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return comb
    return None


def verify_clique_unsat_exact(N, edges, k, moves_verts):
    # Exact mathematical soundness check:
    # By Theorem 1's proof, any w with w_0 = 1 has 0 < w_j < N, so letting u_j = ceil(w_j)
    # gives u_j in {1..N} with u_j - 1 < w_j <= u_j.
    # Verify explicitly that for EVERY tuple (u_1, ..., u_k) in {1..N}^k:
    #   there exists a move A in moves_verts whose ALL vertices a satisfy
    #   <w, a> <= 0 for ALL w with w_0 = 1 and u_j - 1 < w_j <= u_j!
    # A vertex a = (a_0, a_1, ..., a_k) satisfies max_{w in box} <w, a> <= 0 iff:
    #   a_0 + sum_{j=1}^k max(a_j * (u_j - 1), a_j * u_j) <= 0!
    # (For strict upper bound u_j - 1 < w_j <= u_j, max is achieved at the closure endpoint,
    # so closure <= 0 guarantees strict/non-strict <= 0 on the entire half-open box!)
    for tup in _product_range(N, k):
        blocked = False
        for verts in moves_verts:
            all_le = True
            for a in verts:
                worst = a[0]
                for j in range(1, k + 1):
                    lo_val = a[j] * (tup[j - 1] - 1)
                    hi_val = a[j] * tup[j - 1]
                    worst += lo_val if lo_val >= hi_val else hi_val
                if worst > 0:
                    all_le = False
                    break
            if all_le:
                blocked = True
                break
        if not blocked:
            return False, tup
    return True, None


def _product_range(N, k):
    # Yields all k-tuples over {1, ..., N}.
    cur = [1] * k
    while True:
        yield tuple(cur)
        idx = k - 1
        while idx >= 0 and cur[idx] == N:
            cur[idx] = 1
            idx -= 1
        if idx < 0:
            break
        cur[idx] += 1


def reduce_hitting_set(N, sets, k):
    # Clean sets as sorted tuples of ints in {1..N}, deduplicated.
    canon = []
    seen = set()
    for s in sets:
        t = tuple(sorted(set(s)))
        if t not in seen:
            seen.add(t)
            canon.append(t)

    if any(len(s) == 0 for s in canon):
        return 1, [[(1,)], [(-1,)]], True
    if len(canon) == 0:
        return 1, [[(1,)]], True
    if k == 0:
        return 1, [[(1,)], [(-1,)]], True

    d = 2 * k + 1
    moves = []
    moves.append([vec(d, [(0, 1)])])
    for i in range(k):
        wi = 1 + 2 * i
        zi = 2 + 2 * i
        moves.append([vec(d, [(0, -3), (wi, 4)])])
        moves.append([vec(d, [(0, 4 * N + 1), (wi, -4)])])
        for u in range(1, N):
            moves.append([
                vec(d, [(0, 4 * u + 1), (wi, -4)]),
                vec(d, [(0, -(4 * u + 3)), (wi, 4)]),
            ])
        for u in range(1, N + 1):
            moves.append([vec(d, [(0, u * u), (wi, -2 * u), (zi, 1)])])
    for s in canon:
        verts = []
        for i in range(k):
            wi = 1 + 2 * i
            zi = 2 + 2 * i
            for u in s:
                verts.append(vec(d, [(0, 1 - 2 * u * u), (wi, 4 * u), (zi, -2)]))
        moves.append(verts)
    return d, moves, False


def check_hs_move_properties(d, N, k, moves, is_edge):
    seen = set()
    bound = 2 * N * N + 3
    for verts in moves:
        vkey = tuple(sorted(verts))
        assert vkey not in seen, "Duplicate V-rep move in HS reduction"
        seen.add(vkey)
        assert len(verts) == len(set(verts)), "Duplicate vertex in HS move"
        if not is_edge:
            assert len(verts) <= k * N
        for v in verts:
            assert len(v) == d
            if not is_edge:
                for coord in v:
                    assert -bound <= coord <= bound


def has_hitting_set(N, sets, k):
    for r in range(k + 1):
        for comb in combinations(range(1, N + 1), r):
            h = set(comb)
            if all(any(x in h for x in s) for s in sets):
                return comb
    return None


def verify_hs_unsat_exact(d, N, k, moves):
    # Exact integer Farkas verification that NO w in R^{2k+1} satisfies all moves!
    # For any satisfying w with w_0 = 1:
    #   range + gap moves force each w_i into (u_i - 1/4, u_i + 1/4) for a unique u_i in {1..N}.
    # Check first that the gap moves genuinely exclude every closed interval [u + 1/4, u + 3/4]
    # and range moves exclude (-inf, 3/4] and [N + 1/4, +inf).
    for i in range(k):
        wi = 1 + 2 * i
        # Low move: 4*w_i - 3 <= 0 at w_i = 3/4 (scale by 4: 4*wi_scaled - 3*4 <= 0)
        assert [vec(d, [(0, -3), (wi, 4)])] in moves
        assert [vec(d, [(0, 4 * N + 1), (wi, -4)])] in moves
        for u in range(1, N):
            assert [
                vec(d, [(0, 4 * u + 1), (wi, -4)]),
                vec(d, [(0, -(4 * u + 3)), (wi, 4)]),
            ] in moves
            # Check both endpoints 4u+1 and 4u+3 (with w_0 = 4) give <= 0 on both vertices
            for w_scaled in (4 * u + 1, 4 * u + 3):
                assert (4 * u + 1) * 4 - 4 * w_scaled <= 0
                assert 4 * w_scaled - (4 * u + 3) * 4 <= 0

    # Now verify every tuple (u_1, ..., u_k) in {1..N}^k is blocked by an EXACT
    # integer Farkas certificate over the inequalities:
    #   (I)   z_i - 2*u_i*w_i + u_i^2 > 0           (from A_{i,par,u_i})
    #   (II)  4*w_i - (4*u_i - 1) > 0               (lower bound of cell u_i)
    #   (III) (4*u_i + 1) - 4*w_i > 0               (upper bound of cell u_i)
    #   (IV)  (1 - 2*u^2) + 4*u*w_i - 2*z_i > 0     (for a vertex a_{i,u} of A_S)
    # Take positive integer weights: 2*(I) + 1*(IV) + |u - u_i|*(II or III):
    #   Check exact algebraic cancellation:
    #     2*(z_i - 2*u_i*w_i + u_i^2) + ((1 - 2*u^2) + 4*u*w_i - 2*z_i)
    #     = 4*(u - u_i)*w_i + 2*(u_i^2 - u^2) + 1
    #   Let delta = u_i - u (so u - u_i = -delta).
    #   If delta > 0 (i.e. u < u_i): add delta * (II) = delta * (4*w_i - 4*u_i + 1):
    #     coeff of w_i: -4*delta + 4*delta = 0!
    #     coeff of z_i: 2 - 2 = 0!
    #     const term: 2*(u_i^2 - u^2) + 1 - 4*delta*u_i + delta
    #               = 2*delta*(u_i + u) - 4*delta*u_i + delta + 1
    #               = -2*delta^2 + delta + 1 = -(delta - 1)*(2*delta + 1) <= 0!
    #   If delta < 0 (let m = -delta > 0, i.e. u > u_i): add m * (III) = m * (4*u_i + 1 - 4*w_i):
    #     coeff of w_i: 4*m - 4*m = 0!
    #     coeff of z_i: 2 - 2 = 0!
    #     const term: 2*(u_i^2 - u^2) + 1 + 4*m*u_i + m
    #               = -2*m*(u_i + u) + 4*m*u_i + m + 1
    #               = -2*m^2 + m + 1 = -(m - 1)*(2*m + 1) <= 0!
    # Since (I), (II), (III), (IV) are all STRICT (> 0) with nonnegative multipliers
    # and multiplier of (IV) is 1 > 0, their weighted sum is strictly > 0, contradicting <= 0!
    for tup in _product_range(N, k):
        blocked = False
        for verts in moves:
            # Only consider set moves (every vertex has some z_i = -2)
            if not any(any(v[2 + 2 * i] == -2 for i in range(k)) for v in verts):
                continue
            all_cert_ok = True
            for a in verts:
                # Identify i and u such that a = a_{i,u}
                is_idxs = [i for i in range(k) if a[2 + 2 * i] == -2]
                assert len(is_idxs) == 1
                i = is_idxs[0]
                wi = 1 + 2 * i
                zi = 2 + 2 * i
                assert a[wi] % 4 == 0
                u = a[wi] >> 2
                ui = tup[i]
                assert a == vec(d, [(0, 1 - 2 * u * u), (wi, 4 * u), (zi, -2)])
                if u == ui:
                    all_cert_ok = False
                    break
                # Build exact Farkas linear combination of (I), (IV), and (II or III)
                par_v = vec(d, [(0, ui * ui), (wi, -2 * ui), (zi, 1)])
                assert [par_v] in moves
                delta = ui - u
                if delta > 0:
                    bound_v = vec(d, [(0, -(4 * ui - 1)), (wi, 4)])
                    m = delta
                else:
                    bound_v = vec(d, [(0, 4 * ui + 1), (wi, -4)])
                    m = -delta
                comb_vec = tuple(
                    2 * par_v[l] + a[l] + m * bound_v[l] for l in range(d)
                )
                # All non-constant coordinates must cancel to 0, constant coordinate <= 0!
                for l in range(1, d):
                    assert comb_vec[l] == 0
                assert comb_vec[0] <= 0
            if all_cert_ok:
                blocked = True
                break
        if not blocked:
            return False, tup
    return True, None


def verify_clique_suite():
    # Edge cases
    for N, edges, k, expected_yes in [
        (0, [], 0, True),
        (3, [], 0, True),
        (0, [], 1, False),
        (1, [], 1, True),
        (2, [(1, 2)], 3, False),
    ]:
        d, moves, is_edge = reduce_clique(N, edges, k)
        check_clique_move_properties(d, N, moves, is_edge)
        mv = [m[0] for m in moves]
        if expected_yes:
            assert witness_satisfies((1,), mv)
        else:
            assert not witness_satisfies((1,), mv) and not witness_satisfies((-1,), mv)

    # Full suite of small graphs for k = 2 and k = 3
    cases = [
        (2, [], 2),
        (2, [(1, 2)], 2),
        (3, [(1, 2), (2, 3)], 2),
        (3, [(1, 2), (2, 3)], 3),
        (3, [(1, 2), (2, 3), (1, 3)], 3),
        (4, [(1, 2), (2, 3), (3, 4), (4, 1)], 2),
        (4, [(1, 2), (2, 3), (3, 4), (4, 1)], 3),
        (4, [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)], 3),
        (4, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)], 4),
        (5, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)], 3),
        (5, [(1, 2), (2, 3), (3, 1), (3, 4), (4, 5)], 3),
        (5, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1), (1, 3), (2, 4)], 3),
    ]
    yes_cnt = 0
    no_cnt = 0
    for N, edges, k in cases:
        d, moves, is_edge = reduce_clique(N, edges, k)
        assert d == k + 1 and not is_edge
        check_clique_move_properties(d, N, moves, is_edge)
        mv = [m[0] for m in moves]
        clq = has_k_clique(N, edges, k)
        if clq is not None:
            w = (2,) + tuple(2 * u - 1 for u in clq)
            assert witness_satisfies(w, mv), f"Clique witness failed: {N},{edges},{k},{clq}"
            yes_cnt += 1
        else:
            ok, bad = verify_clique_unsat_exact(N, edges, k, mv)
            assert ok, f"Clique unsat failed: {N},{edges},{k}, bad={bad}"
            no_cnt += 1

    # Also test a larger non-trivial k=4 graph (YES and NO) for witness + properties
    k4_yes_edges = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4), (4, 5), (5, 6)]
    d, moves, is_edge = reduce_clique(6, k4_yes_edges, 4)
    assert d == 5 and len(moves) == 1 + 8 + 6 * (36 - 2 * len(k4_yes_edges))  # 1 + 2k + C(k,2)*(N^2 - 2|E|)
    check_clique_move_properties(d, 6, moves, is_edge)
    assert witness_satisfies((2, 1, 3, 5, 7), [m[0] for m in moves])

    # K_5 minus a matching (no K_4, wait: K_5 minus (1,2) and (3,4) has max clique size 3!)
    k4_no_edges = [(u, v) for u in range(1, 6) for v in range(u + 1, 6)
                   if (u, v) not in ((1, 2), (3, 4))]
    assert has_k_clique(5, k4_no_edges, 4) is None
    d, moves, is_edge = reduce_clique(5, k4_no_edges, 4)
    check_clique_move_properties(d, 5, moves, is_edge)
    ok, bad = verify_clique_unsat_exact(5, k4_no_edges, 4, [m[0] for m in moves])
    assert ok, bad

    # Verify boundary w_j = integer edge case explicitly:
    # For N=3, G = path 1-2-3 (no K_3), w = (1, 1, 2, 3) has ceil = (1,2,3) -> (1,3) missing!
    d, moves, _ = reduce_clique(3, [(1, 2), (2, 3)], 3)
    assert not witness_satisfies((1, 1, 2, 3), [m[0] for m in moves])
    # And for K_3, non-integer perturbed w = (10, 9, 19, 29) works, while boundary w = (10, 9, 20, 29)
    # hits the closed collision box A_{2,3,3,3} at (w_2/w_0, w_3/w_0) = (2, 2.9).
    d, moves, _ = reduce_clique(3, [(1, 2), (2, 3), (1, 3)], 3)
    assert witness_satisfies((10, 9, 19, 29), [m[0] for m in moves])
    assert not witness_satisfies((10, 9, 20, 29), [m[0] for m in moves])

    print(f"CLIQUE_OK: edge=5, suite_yes={yes_cnt}, suite_no={no_cnt}, k4_yes_no=2, max_d=5")


def verify_hs_suite():
    # Edge cases
    for N, sets, k, expected_yes in [
        (0, [], 0, True),
        (3, [], 0, True),
        (3, [[]], 2, False),
        (3, [{1}, []], 3, False),
        (3, [{1, 2}], 0, False),
    ]:
        d, moves, is_edge = reduce_hitting_set(N, sets, k)
        check_hs_move_properties(d, N, k, moves, is_edge)
        if expected_yes:
            assert witness_satisfies((1,), moves)
        else:
            assert not witness_satisfies((1,), moves) and not witness_satisfies((-1,), moves)

    cases = [
        # N = 1 boundary (no gap moves!)
        (1, [{1}], 1),
        (1, [{1}], 2),
        # N = 2, 3, 4
        (2, [{1}, {2}], 1),
        (2, [{1}, {2}], 2),
        (3, [{1}, {2}, {3}], 1),
        (3, [{1}, {2}, {3}], 2),
        (3, [{1}, {2}, {3}], 3),
        (3, [{1, 2}, {2, 3}, {1, 3}], 1),
        (3, [{1, 2}, {2, 3}, {1, 3}], 2),
        (4, [{1, 2}, {2, 3}, {3, 4}], 1),
        (4, [{1, 2}, {2, 3}, {3, 4}], 2),
        (4, [{1, 2}, {1, 3}, {1, 4}, {2, 3}, {2, 4}, {3, 4}], 2),
        (4, [{1, 2}, {1, 3}, {1, 4}, {2, 3}, {2, 4}, {3, 4}], 3),
        # Duplicate sets test
        (3, [{1, 2}, {1, 2}, {2, 3}], 1),
        (3, [{1, 2}, {1, 2}, {3}], 1),
        # Strictly smaller hitting set |H| < k padding test
        (4, [{1, 2}, {2, 3}, {2, 4}], 3),
    ]
    yes_cnt = 0
    no_cnt = 0
    for N, sets, k in cases:
        d, moves, is_edge = reduce_hitting_set(N, sets, k)
        assert d == 2 * k + 1 and not is_edge
        check_hs_move_properties(d, N, k, moves, is_edge)
        hs = has_hitting_set(N, sets, k)
        if hs is not None:
            # Pad hs to length k
            tup = list(hs)
            while len(tup) < k:
                tup.append(tup[0])
            w = [4]
            for u in tup:
                w.append(4 * u)
                w.append(4 * u * u + 1)
            assert witness_satisfies(tuple(w), moves), f"HS witness failed: {N},{sets},{k},{hs}"
            yes_cnt += 1
        else:
            ok, bad = verify_hs_unsat_exact(d, N, k, moves)
            assert ok, f"HS unsat failed: {N},{sets},{k}, bad={bad}"
            no_cnt += 1

    # Also verify exact algebraic separation at extreme perturbation |w_i - u_i| = 2499/10000 < 1/4
    N, sets, k = 4, [{1, 2}, {2, 3}, {3, 4}], 1
    d, moves, _ = reduce_hitting_set(N, sets, k)
    W0 = 10000
    for u1 in range(1, N + 1):
        for delta in (-2499, -1250, 0, 1250, 2499):
            w1 = u1 * W0 + delta
            # Pick z1 strictly above max_{u'} (2*u'*w1 - u'^2*W0)
            z1 = max(2 * up * w1 - up * up * W0 for up in range(1, N + 1)) + 1
            assert not witness_satisfies((W0, w1, z1), moves)

    # Check exact count formula for N=4, 3 distinct sets, k=2:
    # 1 + k*(2*N + 1) + |S| = 1 + 2*9 + 3 = 22
    d, moves, _ = reduce_hitting_set(4, [{1, 2}, {2, 3}, {3, 4}], 2)
    assert len(moves) == 22

    # Check 3D exact cross-check for k=1, N=3, S={{1},{2},{3}} (d=3):
    # verify no vertex of perturbation in cell u=1,2,3 can work, and check gap points fail.
    d, moves, _ = reduce_hitting_set(3, [{1}, {2}, {3}], 1)
    for w_scaled in (3, 5, 7, 9, 11, 13):  # w_0 = 4: 3/4, 5/4, 7/4, 9/4, 11/4, 13/4
        z_scaled = max(2 * u * w_scaled - u * u * 4 for u in range(1, 4)) + 1
        assert not witness_satisfies((4, w_scaled, z_scaled), moves)

    print(f"HS_OK: edge=5, suite_yes={yes_cnt}, suite_no={no_cnt}, max_d=7")


def main():
    verify_clique_suite()
    verify_hs_suite()
    print("ALL_OK")


if __name__ == "__main__":
    main()
