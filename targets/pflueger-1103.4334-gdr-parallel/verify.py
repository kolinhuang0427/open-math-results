"""Exact zero-float, zero-division verifier for pflueger-1103.4334-gdr-parallel."""

from itertools import combinations, permutations
import random


def det_f2(mat):
    n = len(mat)
    if n == 0:
        return 1
    a = [row[:] for row in mat]
    for i in range(n):
        piv = None
        for r in range(i, n):
            if a[r][i] == 1:
                piv = r
                break
        if piv is None:
            return 0
        if piv != i:
            a[i], a[piv] = a[piv], a[i]
        prow = a[i]
        for r in range(i + 1, n):
            if a[r][i] == 1:
                rr = a[r]
                for c in range(i, n):
                    rr[c] ^= prow[c]
    return 1


def inv_f2(mat):
    n = len(mat)
    aug = [mat[i][:] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for i in range(n):
        piv = None
        for r in range(i, n):
            if aug[r][i] == 1:
                piv = r
                break
        assert piv is not None
        if piv != i:
            aug[i], aug[piv] = aug[piv], aug[i]
        for r in range(n):
            if r != i and aug[r][i] == 1:
                for c in range(2 * n):
                    aug[r][c] ^= aug[i][c]
    return [row[n:] for row in aug]


def matmul_f2(a, b):
    m = len(a)
    k = len(b)
    n = len(b[0]) if k else 0
    out = [[0] * n for _ in range(m)]
    for i in range(m):
        for t in range(k):
            if a[i][t]:
                for j in range(n):
                    out[i][j] ^= b[t][j]
    return out


def submat(mat, idx):
    return [[mat[r][c] for c in idx] for r in idx]


def pair_verts(s):
    res = []
    for i in s:
        res.append(2 * i)
        res.append(2 * i + 1)
    return res


def pivot_f2(b, y_set):
    n = len(b)
    y_list = sorted(y_set)
    rest = [v for v in range(n) if v not in y_set]
    p_inv = inv_f2(submat(b, y_list))
    u = [[b[r][c] for c in rest] for r in y_list]
    ut = [[b[r][c] for c in y_list] for r in rest]
    z = submat(b, rest)
    p_inv_u = matmul_f2(p_inv, u)
    ut_p_inv = matmul_f2(ut, p_inv)
    schur = matmul_f2(ut_p_inv, u)
    out = [[0] * n for _ in range(n)]
    for a, ra in enumerate(y_list):
        for c, cc in enumerate(y_list):
            out[ra][cc] = p_inv[a][c]
    for a, ra in enumerate(y_list):
        for c, cc in enumerate(rest):
            out[ra][cc] = p_inv_u[a][c]
            out[cc][ra] = ut_p_inv[c][a]
    for a, ra in enumerate(rest):
        for c, cc in enumerate(rest):
            out[ra][cc] = z[a][c] ^ schur[a][c]
    return out


def apply_gdr(adj, u, v):
    n = len(adj)
    nu = {x for x in range(n) if adj[u][x] and x != u and x != v}
    nv = {x for x in range(n) if adj[v][x] and x != u and x != v}
    res = [row[:] for row in adj]
    for x in nu:
        for y in nv:
            if x == y:
                continue
            if x in nv and y in nu:
                continue
            res[x][y] ^= 1
            res[y][x] ^= 1
    for x in range(n):
        res[u][x] = 0
        res[x][u] = 0
        res[v][x] = 0
        res[x][v] = 0
    return res


def brute_gdr_parallel(n, b):
    a = [row[:] for row in b]
    for i in range(n):
        a[2 * i][2 * i + 1] = 1
        a[2 * i + 1][2 * i] = 1
    for perm in permutations(range(n)):
        cur = a
        for i in perm:
            if cur[2 * i][2 * i + 1] == 0:
                return False
            cur = apply_gdr(cur, 2 * i, 2 * i + 1)
    return True


def count_pm(mat):
    n = len(mat)
    verts = list(range(n))

    def rec(rem):
        if not rem:
            return 1
        u = rem[0]
        tot = 0
        for idx in range(1, len(rem)):
            v = rem[idx]
            if mat[u][v]:
                tot += rec(rem[1:idx] + rem[idx + 1 :])
        return tot

    return rec(verts)


def poly_mod_f2(a, b):
    # a, b are integer bitmasks of polynomials over F_2
    db = b.bit_length() - 1
    while a.bit_length() - 1 >= db:
        shift = (a.bit_length() - 1) - db
        a ^= b << shift
    return a


def poly_gcd_f2(a, b):
    while b:
        a, b = b, poly_mod_f2(a, b)
    return a


def poly_mul_f2_mod(a, b, mod, deg):
    res = 0
    hi = 1 << deg
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        if a & hi:
            a ^= mod
        b >>= 1
    return res


def gf_inv(a, mod, deg):
    assert a != 0
    exp = (1 << deg) - 2
    res = 1
    base = a
    while exp:
        if exp & 1:
            res = poly_mul_f2_mod(res, base, mod, deg)
        base = poly_mul_f2_mod(base, base, mod, deg)
        exp >>= 1
    return res


def is_irreducible_f2(poly):
    deg = poly.bit_length() - 1
    # Check gcd(poly, x^(2^k) + x) == 1 for 1 <= k <= deg/2 (using 2*k <= deg)
    x_pow = 2  # x
    k = 1
    while 2 * k <= deg:
        x_pow = poly_mul_f2_mod(x_pow, x_pow, poly, deg)
        g = poly_gcd_f2(poly, x_pow ^ 2)
        if g != 1:
            return False
        k += 1
    return True


def det_gf(mat, mod, deg):
    n = len(mat)
    a = [row[:] for row in mat]
    for i in range(n):
        piv = None
        for r in range(i, n):
            if a[r][i] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != i:
            a[i], a[piv] = a[piv], a[i]
        inv = gf_inv(a[i][i], mod, deg)
        prow = a[i]
        for r in range(i + 1, n):
            if a[r][i] != 0:
                f = poly_mul_f2_mod(a[r][i], inv, mod, deg)
                rr = a[r]
                for c in range(i, n):
                    rr[c] ^= poly_mul_f2_mod(f, prow[c], mod, deg)
    return 1


def b_from_edges(n, edges):
    b = [[0] * (2 * n) for _ in range(2 * n)]
    for u, v in edges:
        b[u][v] = 1
        b[v][u] = 1
    return b


def witness_extract(n, b, rng, mod, deg):
    # Find i with non-vanishing M^(i)(y)
    order = 1 << deg
    hit_i = None
    for i in range(n):
        y = [rng.randrange(1, order) for _ in range(n)]
        m = [row[:] for row in b]
        for j in range(n):
            if j != i:
                m[2 * j][2 * j + 1] = y[j]
                m[2 * j + 1][2 * j] = y[j]
        if det_gf(m, mod, deg) != 0:
            hit_i = i
            break
    if hit_i is None:
        return None
    z = set()
    for j in range(n):
        if j == hit_i:
            continue
        y = [rng.randrange(1, order) for _ in range(n)]
        m = [row[:] for row in b]
        for t in range(n):
            if t != hit_i and t != j and t not in z:
                m[2 * t][2 * t + 1] = y[t]
                m[2 * t + 1][2 * t] = y[t]
        if det_gf(m, mod, deg) != 0:
            z.add(j)
    r_set = sorted(z | {hit_i})
    assert det_f2(submat(b, pair_verts(r_set))) == 1
    return r_set


def witness_descent(n, b, r_init, rng, mod, deg):
    # Matches PROOF.md L104: given nonempty R with det_F2(B_R)==1, return nonempty S <= R with det_F2(A_S)==0.
    r_cur = list(r_init)
    assert len(r_cur) >= 2 and det_f2(submat(b, pair_verts(r_cur))) == 1
    while True:
        a_r = submat(b, pair_verts(r_cur))
        for p in range(len(r_cur)):
            a_r[2 * p][2 * p + 1] = 1
            a_r[2 * p + 1][2 * p] = 1
        if det_f2(a_r) == 0:
            return r_cur
        found_sub = None
        for k in r_cur:
            sub_r = [x for x in r_cur if x != k]
            sub_b = submat(b, pair_verts(sub_r))
            for _ in range(16):
                w = witness_extract(len(sub_r), sub_b, rng, mod, deg)
                if w is not None:
                    found_sub = [sub_r[idx] for idx in w]
                    break
            if found_sub is not None:
                break
        assert found_sub is not None
        r_cur = found_sub


def eval_pi_explicit(n, b, i, y, mod, deg):
    total = 0
    others = [j for j in range(n) if j != i]
    for mask in range(1 << len(others)):
        r_set = [i]
        prod = 1
        for bit, j in enumerate(others):
            if (mask >> bit) & 1:
                r_set.append(j)
            else:
                prod = poly_mul_f2_mod(prod, y[j], mod, deg)
        if det_f2(submat(b, pair_verts(r_set))) == 1:
            total ^= prod
    return total


def main():
    rng = random.Random(20261221)

    # TEST 1: Lemma 4 irreducibility of Phi_{3^{r+1}}(x) = x^(2*3^r) + x^(3^r) + 1 over F_2
    t = 1
    for r in range(3):
        poly = (1 << (2 * t)) ^ (1 << t) ^ 1
        assert is_irreducible_f2(poly), f"Phi_{3 * t} reducible"
        # check ord_{3^(r+1)}(2) == 2*t
        m = 3 * t
        val = 1
        for k in range(1, 2 * t + 1):
            val = (val * 2) % m
            if k < 2 * t:
                assert val != 1
            else:
                assert val == 1
        t *= 3
    print("TEST 1 (Lemma 4: Phi_{3^{r+1}} irreducible, r=0..2): PASS")

    # TEST 2: Lemmas 1-3 (gdr parallel <=> all det(A_S)=1 <=> all nonempty det(B_R)=0)
    # Include n=1, n=2 (empty & C_4), explicit C_6, n=4 chord-swap graph, and 120 random graphs (n=3,4)
    cases = [
        (1, []),  # n=1: YES
        (2, []),  # n=2 empty B: YES
        (2, [(0, 2), (1, 3)]),  # n=2 C_4: NO
        (3, [(0, 2), (1, 4), (3, 5)]),  # C_6: NO
        (3, [(0, 4), (0, 5), (1, 2), (1, 3), (2, 4), (3, 4)]),  # n=3 even-PM: YES
        (4, [(0, 7), (1, 2), (1, 5), (2, 6), (3, 4), (5, 6)]),  # n=4 even-PM: YES
    ]
    for n in [3, 4]:
        for idx in range(60):
            edges = []
            for i in range(n):
                for j in range(i + 1, n):
                    q = [[1 if rng.randrange(4) == 0 else 0 for _ in range(2)] for _ in range(2)]
                    if idx % 2 == 1 and ((q[0][0] * q[1][1]) ^ (q[0][1] * q[1][0])) == 1:
                        q[0][0] ^= 1
                    for a in range(2):
                        for c in range(2):
                            if q[a][c]:
                                edges.append((2 * i + a, 2 * j + c))
            cases.append((n, edges))

    yes_cnt = 0
    no_cnt = 0
    for n, edges in cases:
        b = b_from_edges(n, edges)
        a = [row[:] for row in b]
        for i in range(n):
            a[2 * i][2 * i + 1] = 1
            a[2 * i + 1][2 * i] = 1
        gdr_ok = brute_gdr_parallel(n, b)
        all_a = True
        all_b = True
        for r in range(1, n + 1):
            for s in combinations(range(n), r):
                idx = pair_verts(s)
                da = det_f2(submat(a, idx))
                db = det_f2(submat(b, idx))
                if da != 1:
                    all_a = False
                if db != 0:
                    all_b = False
                if n <= 3:
                    assert da == (count_pm(submat(a, idx)) & 1)
                    assert db == (count_pm(submat(b, idx)) & 1)
        assert gdr_ok == all_a == all_b
        if gdr_ok:
            yes_cnt += 1
        else:
            no_cnt += 1
    assert yes_cnt > 0 and no_cnt > 0
    print(f"TEST 2 (Lemmas 1-3, {len(cases)} graphs, yes={yes_cnt}, no={no_cnt}): PASS")

    # TEST 3: Theorem 1 det(M^(i)(y)) = P_i(y)^2, coRP, witness_extract, & L104 descent over K_1 (|K_1|=64)
    deg = 6
    mod = (1 << 6) ^ (1 << 3) ^ 1
    order = 1 << deg
    assert is_irreducible_f2(mod)
    # Explicit det_K(M^(i)(y)) == P_i(y)^2 check (over K_1) on C_6, C_4, and first 10 n=3,4 cases
    for n, edges in cases[2:12]:
        b = b_from_edges(n, edges)
        for i in range(n):
            y = [rng.randrange(1, order) for _ in range(n)]
            m = [row[:] for row in b]
            for j in range(n):
                if j != i:
                    m[2 * j][2 * j + 1] = y[j]
                    m[2 * j + 1][2 * j] = y[j]
            # Exact determinant value via Gaussian elimination over K_1
            a = [row[:] for row in m]
            det_val = 1
            for col in range(2 * n):
                piv = None
                for rr in range(col, 2 * n):
                    if a[rr][col] != 0:
                        piv = rr
                        break
                if piv is None:
                    det_val = 0
                    break
                if piv != col:
                    a[col], a[piv] = a[piv], a[col]
                det_val = poly_mul_f2_mod(det_val, a[col][col], mod, deg)
                inv = gf_inv(a[col][col], mod, deg)
                prow = a[col]
                for rr in range(col + 1, 2 * n):
                    if a[rr][col] != 0:
                        fac = poly_mul_f2_mod(a[rr][col], inv, mod, deg)
                        row_r = a[rr]
                        for cc in range(col, 2 * n):
                            row_r[cc] ^= poly_mul_f2_mod(fac, prow[cc], mod, deg)
            pi_val = eval_pi_explicit(n, b, i, y, mod, deg)
            pi_sq = poly_mul_f2_mod(pi_val, pi_val, mod, deg)
            assert det_val == pi_sq, (n, edges, i, det_val, pi_sq)

    descent_triggered = 0
    for n, edges in cases:
        b = b_from_edges(n, edges)
        all_b = all(
            det_f2(submat(b, pair_verts(s))) == 0
            for r in range(1, n + 1)
            for s in combinations(range(n), r)
        )
        w = None
        for _ in range(8):
            w = witness_extract(n, b, rng, mod, deg)
            if w is not None:
                break
        if all_b:
            assert w is None
        else:
            assert w is not None and len(w) >= 2
            assert det_f2(submat(b, pair_verts(w))) == 1
            a_w = submat(b, pair_verts(w))
            for p in range(len(w)):
                a_w[2 * p][2 * p + 1] = 1
                a_w[2 * p + 1][2 * p] = 1
            if det_f2(a_w) == 1:
                descent_triggered += 1
            s_wit = witness_descent(n, b, w, rng, mod, deg)
            assert det_f2(submat(b, pair_verts(s_wit))) == 1
            a_s = submat(b, pair_verts(s_wit))
            for p in range(len(s_wit)):
                a_s[2 * p][2 * p + 1] = 1
                a_s[2 * p + 1][2 * p] = 1
            assert det_f2(a_s) == 0
    # Explicit n=4 graph where det(B_{0,1,2,3}) == 1 AND det(A_{0,1,2,3}) == 1 (forces L104 descent!):
    # C_4 on {0,1} (0-2,1-3) + C_4 on {2,3} (4-6,5-7) + C_4 on {0,2} (0-5,1-4).
    b_desc = b_from_edges(4, [(0, 2), (1, 3), (4, 6), (5, 7), (0, 5), (1, 4)])
    a_desc = [row[:] for row in b_desc]
    for i in range(4):
        a_desc[2 * i][2 * i + 1] = 1
        a_desc[2 * i + 1][2 * i] = 1
    assert det_f2(b_desc) == 1 and det_f2(a_desc) == 1, (det_f2(b_desc), det_f2(a_desc))
    s_desc = witness_descent(4, b_desc, [0, 1, 2, 3], rng, mod, deg)
    assert len(s_desc) < 4 and det_f2(submat(b_desc, pair_verts(s_desc))) == 1
    a_sd = submat(b_desc, pair_verts(s_desc))
    for p in range(len(s_desc)):
        a_sd[2 * p][2 * p + 1] = 1
        a_sd[2 * p + 1][2 * p] = 1
    assert det_f2(a_sd) == 0
    # Also verify exact C_6 witness R={0,1,2} and det(A_R)=0
    b_c6 = b_from_edges(3, [(0, 2), (1, 4), (3, 5)])
    a_c6 = [row[:] for row in b_c6]
    for i in range(3):
        a_c6[2 * i][2 * i + 1] = 1
        a_c6[2 * i + 1][2 * i] = 1
    assert det_f2(b_c6) == 1 and det_f2(a_c6) == 0
    print(f"TEST 3 (Theorem 1 det=P_i^2, coRP, witness + L104 descent [rand_trig={descent_triggered}]): PASS")

    # TEST 4: Theorem 2 contraction-to-twist identity across all 2^(2n-2) subsets
    checked_twists = 0
    split_s_cnt = 0
    for n, edges in cases[:35]:
        b = b_from_edges(n, edges)
        for i in range(n):
            ei = {2 * i, 2 * i + 1}
            wi = [v for v in range(2 * n) if v not in ei]
            # find s_i = {x, y} in wi with det_f2(B[e_i, {x, y}]) == 1
            s_i = None
            for x, y in combinations(wi, 2):
                q = [[b[2 * i][x], b[2 * i][y]], [b[2 * i + 1][x], b[2 * i + 1][y]]]
                if det_f2(q) == 1:
                    s_i = {x, y}
                    break
            if s_i is None:
                # Confirm every F' subset gives det_f2(B[e_i U F']) == 0
                for k in range(0, len(wi) + 1, 2):
                    for fp in combinations(wi, k):
                        sub = sorted(ei | set(fp))
                        assert det_f2(submat(b, sub)) == 0
                continue
            x_v, y_v = sorted(s_i)
            if (x_v ^ 1) != y_v:
                split_s_cnt += 1
            yi = ei | s_i
            assert det_f2(submat(b, sorted(yi))) == 1
            bp = pivot_f2(b, yi)
            # Confirm alternating over F_2
            for u in range(2 * n):
                assert bp[u][u] == 0
                for v in range(2 * n):
                    assert bp[u][v] == bp[v][u]
            # Confirm exact Tucker twist identity for ALL F' in wi
            for mask in range(1 << len(wi)):
                fp = {wi[t] for t in range(len(wi)) if (mask >> t) & 1}
                t_set = fp ^ s_i
                lhs = det_f2(submat(bp, sorted(t_set)))
                rhs = det_f2(submat(b, sorted(ei | fp)))
                assert lhs == rhs
            checked_twists += 1
    assert checked_twists >= 20 and split_s_cnt >= 10
    print(f"TEST 4 (Theorem 2 twist identity, {checked_twists} twists, {split_s_cnt} split-pair S_i): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
