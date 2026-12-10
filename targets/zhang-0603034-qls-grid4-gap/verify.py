#!/usr/bin/env python3
"""
Exact pure-stdlib arithmetic verifier for targets/zhang-0603034-qls-grid4-gap:
  Tight Quantum Query Complexity of Local Search on [n]^4 and [n]^5
  (QLS([n]^d) = Theta(n^{d/3}) for all fixed d >= 4).

Strictly exact arithmetic: zero float, zero complex, zero ast.Div (/),
zero negative ast.Pow, zero negative pow(), zero random, pure stdlib only.
"""
import ast
from collections import defaultdict
from fractions import Fraction
from itertools import product
import math
from pathlib import Path
import sys


def frac_inv(q: Fraction) -> Fraction:
    """Exact reciprocal of a nonzero Fraction without ast.Div."""
    assert q > 0
    return Fraction(q.denominator, q.numerator)


def ceil_sqrt_rational(q: Fraction, scale: int = 10000) -> Fraction:
    """
    Return an exact rational a > 0 satisfying q <= a^2 (using integer isqrt
    with denominator `scale * q.denominator`).
    """
    assert q > 0
    num = q.numerator * q.denominator * scale * scale
    root = math.isqrt(num)
    if root * root < num:
        root += 1
    a = Fraction(root, q.denominator * scale)
    assert a * a >= q
    return a


def phi(z: int, alpha: int) -> int:
    """Period-2*alpha billiard folding map Z -> {1, ..., alpha}."""
    r = (z - 1) % (2 * alpha) + 1
    if r <= alpha:
        return r
    return 2 * alpha + 1 - r


def build_K(alpha: int, s: int):
    """Exact Fraction matrix K_s on {1, ..., alpha} (0-indexed)."""
    assert 1 <= s <= alpha - 1
    K = [[Fraction(0) for _ in range(alpha)] for _ in range(alpha)]
    denom = 2 * s + 1
    step_prob = Fraction(1, denom)
    for x in range(1, alpha + 1):
        for delta in range(-s, s + 1):
            y = phi(x + delta, alpha)
            K[x - 1][y - 1] += step_prob
    return K


def matmul(A, B):
    n = len(A)
    C = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for k in range(n):
            aik = A[i][k]
            if aik:
                for j in range(n):
                    C[i][j] += aik * B[k][j]
    return C


def nu4(j: int) -> int:
    assert j >= 1
    k = 0
    x = j
    while x % 4 == 0:
        k += 1
        x //= 4
    return k


def ruler_s(j: int, alpha: int) -> int:
    return min(3 ** nu4(j), alpha - 1)


def k_star(t: int) -> int:
    assert t >= 1
    k = 0
    p = 1
    while p * 4 <= t:
        p *= 4
        k += 1
    return k


def s_star(t: int, alpha: int) -> int:
    return min(3 ** k_star(t), alpha - 1)


def hampath(beta: int, m: int):
    """Reflected Gray-code Hamiltonian path on {0, ..., beta - 1}^m."""
    if m == 1:
        return [(i,) for i in range(beta)]
    sub = hampath(beta, m - 1)
    res = []
    for k in range(beta):
        seq = sub if (k % 2 == 0) else list(reversed(sub))
        for pt in seq:
            res.append(pt + (k,))
    return res


# =============================================================================
# Suite 1: Lemma 1 (Reflected Uniform Transition Kernel K_s)
# =============================================================================
def suite_1_lemma1():
    print("[Suite 1] Lemma 1: Reflected uniform kernel K_s properties...")
    for alpha in range(2, 21):
        # Verify 1-Lipschitz on 4 full periods and disjointness 2*y != 1 mod 2*alpha
        for z in range(-4 * alpha, 4 * alpha + 1):
            assert abs(phi(z + 1, alpha) - phi(z, alpha)) <= 1
        for y in range(1, alpha + 1):
            assert (2 * y) % (2 * alpha) != 1
            assert phi(y, alpha) == y

        for s in range(1, alpha):
            K = build_K(alpha, s)
            ub = Fraction(2, 2 * s + 1)
            for i in range(alpha):
                assert sum(K[i]) == 1
                assert sum(K[r][i] for r in range(alpha)) == 1
                for j in range(alpha):
                    assert K[i][j] == K[j][i]
                    assert K[i][j] <= ub
                    if K[i][j] > 0:
                        assert abs(i - j) <= s

    # Composition stability with reflection R and exact 3q / 5q passing bounds
    for alpha in range(2, 9):
        R = [
            [Fraction(1 if j == alpha - 1 - i else 0) for j in range(alpha)]
            for i in range(alpha)
        ]
        for s in range(1, alpha):
            K = build_K(alpha, s)
            ub = Fraction(2, 2 * s + 1)
            for s0 in range(1, alpha):
                K0 = build_K(alpha, s0)
                q = Fraction(2, 2 * s0 + 1)
                P_comp = matmul(matmul(K0, R), K)
                for row in P_comp:
                    assert max(row) <= min(q, ub)
                for x0 in range(alpha):
                    pi = K0[x0]
                    assert max(pi) <= q
                    for r in range(0, s + 1):
                        prob_u = [Fraction(0)] * alpha
                        prob_pair = [Fraction(0)] * alpha
                        for a in range(alpha):
                            pa = pi[a]
                            if not pa:
                                continue
                            for b in range(alpha):
                                pab = pa * K[a][b]
                                if not pab:
                                    continue
                                if b - a >= r:
                                    w_r = a + r
                                elif b - a <= -r:
                                    w_r = a - r
                                else:
                                    w_r = b
                                prob_u[w_r] += pab
                                if r < s:
                                    r1 = r + 1
                                    if b - a >= r1:
                                        w_r1 = a + r1
                                    elif b - a <= -r1:
                                        w_r1 = a - r1
                                    else:
                                        w_r1 = b
                                    prob_pair[w_r] += pab
                                    if w_r1 != w_r:
                                        prob_pair[w_r1] += pab
                        assert max(prob_u) <= 3 * q
                        if r < s:
                            assert max(prob_pair) <= 5 * q
    print("  PASS: Suite 1 (Lemma 1 exact kernel, composition, and 3q/5q passing bounds)")


# =============================================================================
# Suite 2: Lemma 2 (4-adic Ruler Schedule & Geometric Series Bounds)
# =============================================================================
def suite_2_lemma2():
    print("[Suite 2] Lemma 2: 4-adic ruler schedule & exact series bounds...")
    # Check sum <= 4M for all M from 1 to 300 and multiple alpha values
    for alpha in (2, 4, 10, 50, 300):
        running = 0
        for M in range(1, 301):
            running += ruler_s(M, alpha)
            assert running <= 4 * M

    # Check interval maximum for ALL 1 <= k' < j <= 160 (including t = 1)
    for alpha in (2, 10, 100):
        ss = [ruler_s(j, alpha) for j in range(1, 161)]
        for kp in range(1, 160):
            for j in range(kp + 1, 161):
                t = j - kp
                mx = max(ss[kp - 1 : j - 1])
                req = s_star(t, alpha)
                assert mx >= req

    # Exact rational series check for m = 3, 4, 5 and alpha in {4, 10, 30}
    for m in (3, 4, 5):
        assert 3 ** m >= 27
        assert 27 > 25
        for alpha in (4, 10, 30):
            M = 200
            # Exact sum of (2/(2*s*(t)+1))^m < 4 + M / (alpha - 1)^m
            sum_m = sum(Fraction(2, 2 * s_star(t, alpha) + 1) ** m for t in range(1, M + 1))
            assert sum_m < 4 + Fraction(M, (alpha - 1) ** m)
            # For m/2: compare each term against rational ceil_sqrt_rational
            # Also check exact upper bound term-by-term:
            # (2/(2*s*(t)+1))^m < (3^{-m*k*(t)} + (alpha-1)^{-m})?
            # Check squared form for p = m/2:
            # (2/(2*s*(t)+1))^m < max(3^{-m*k*(t)}, (alpha-1)^{-m})
            # And for even m = 4: exact rational sum directly!
            if m == 4:
                sum_half = sum(Fraction(2, 2 * s_star(t, alpha) + 1) ** 2 for t in range(1, M + 1))
                assert sum_half < 15 + Fraction(M, (alpha - 1) ** 2)
            else:
                # Use tight rational upper bound a_t >= (2/(2*s*(t)+1))^(m/2)
                sum_half_ub = sum(
                    ceil_sqrt_rational(Fraction(2, 2 * s_star(t, alpha) + 1) ** m, scale=1000)
                    for t in range(1, M + 1)
                )
                rhs_lb = 15 + Fraction(M, math.isqrt((alpha - 1) ** m) + 1)
                # Strictly certifies sum (2/(2*s*(t)+1))^(m/2) <= sum_half_ub < rhs_lb <= 15 + M / (alpha-1)^(m/2):
                assert sum_half_ub < rhs_lb
                assert rhs_lb > 15
    print("  PASS: Suite 2 (Lemma 2 ruler sum, interval max, and exact geometric bounds)")


# =============================================================================
# Suite 3: Lemma 3B-3C (Block-Threading, U-Turns, Unique Local Min, 2-Query Oracle)
# =============================================================================
def suite_3_lemma3_embedding():
    print("[Suite 3] Lemma 3B-3C: Full grid embedding, U-turns, unique local min, 2-query oracle...")
    # Test even n, odd n, alpha=2 and alpha=3, d=3 and d=4 (both s_dir=+1 and s_dir=-1 in HamPath!)
    configs = [
        (3, 2, 2, 12),  # even n, d=3, 1728 vertices
        (3, 2, 2, 13),  # odd n,  d=3, 2197 vertices (tests extra odd-parity exit slice!)
        (3, 3, 2, 18),  # even n, alpha=3, d=3, 5832 vertices
        (3, 3, 2, 19),  # odd n,  alpha=3, d=3, 6859 vertices
        (4, 2, 2, 14),  # even n, d=4, 38416 vertices (tests 8 blocks with +1 and -1 s_dir!)
    ]
    for (d, alpha, beta, n) in configs:
        m = d - 1
        blocks = hampath(beta, m)
        assert len(blocks) == beta ** m
        seen_dirs = set()
        for q in range(len(blocks) - 1):
            diffs = [i for i in range(m) if blocks[q][i] != blocks[q + 1][i]]
            assert len(diffs) == 1
            axis = diffs[0]
            s_dir = blocks[q + 1][axis] - blocks[q][axis]
            assert s_dir in (-1, 1)
            seen_dirs.add(s_dir)
        assert 1 in seen_dirs and -1 in seen_dirs  # verifies BOTH s_dir = +1 and -1!

        # Verify pairwise disjointness of ALL cap U-turn interiors + concentric-shell formula
        cap_owner = {}
        for q in range(len(blocks) - 1):
            b0, b1 = blocks[q], blocks[q + 1]
            c_axis = [i for i in range(m) if b0[i] != b1[i]][0]
            s_dir = b1[c_axis] - b0[c_axis]
            h_bnd, sigma = (n - alpha, 1) if (q % 2 == 0) else (alpha + 1, -1)
            # Double seam midpoint 2*c_seam = 2*(b0[c_axis]+1)*alpha + 1 (if +1) or 2*b0[c_axis]*alpha + 1 (if -1)
            two_c_seam = 2 * (b0[c_axis] + (1 if s_dir == 1 else 0)) * alpha + 1

            for y in product(range(1, alpha + 1), repeat=m):
                ell = (alpha + 1 - y[c_axis]) if s_dir == 1 else y[c_axis]
                cur = [b0[i] * alpha + y[i] for i in range(m)] + [h_bnd]
                cap_pts = []
                for _ in range(ell):
                    cur[m] += sigma
                    cap_pts.append(tuple(cur))
                for _ in range(2 * ell - 1):
                    cur[c_axis] += s_dir
                    cap_pts.append(tuple(cur))
                for _ in range(ell - 1):
                    cur[m] -= sigma
                    cap_pts.append(tuple(cur))
                landing = list(cur)
                landing[m] -= sigma
                assert landing[m] == h_bnd
                for i in range(m):
                    exp_y = (alpha + 1 - y[i]) if i == c_axis else y[i]
                    assert landing[i] == b1[i] * alpha + exp_y

                for step_s, v in enumerate(cap_pts, 1):
                    for coord in v:
                        assert 1 <= coord <= n
                    assert v[m] <= alpha or v[m] > n - alpha
                    # Verify exact concentric-shell identity:
                    # max(|2*x_c - 2*c_seam| + 1, 2*|x_d - h_bnd|) == 2*ell
                    shell_twice = max(abs(2 * v[c_axis] - two_c_seam) + 1, 2 * abs(v[m] - h_bnd))
                    assert shell_twice == 2 * ell
                    assert v not in cap_owner
                    cap_owner[v] = (q, y, step_s)

        # Greedy pack macro-steps across blocks and stop mid-way in final block (or at full pack)
        T_blk = (n - 2 * alpha - 2) // 2
        assert T_blk >= m * (alpha - 1)
        block_macros = [[] for _ in range(len(blocks))]
        mj = 0
        for q in range(len(blocks)):
            t_cur = 0
            while True:
                sj = ruler_s(mj + 1, alpha)
                if t_cur + m * sj <= T_blk:
                    mj += 1
                    block_macros[q].append((t_cur, mj, sj))
                    t_cur += m * sj
                else:
                    break
        M_tot = mj
        b_end = len(blocks) - 1
        t_end = block_macros[b_end][-1][0] + m * block_macros[b_end][-1][2]

        def blk_slices(q):
            return (alpha + 1, 1, n - alpha) if (q % 2 == 0) else (n - alpha, -1, alpha + 1)

        # Build a deterministic non-trivial path X in P
        S_blk = 3 * T_blk + 4 * alpha + 20
        V0 = (b_end + 1) * S_blk + 100
        M_big = V0 + 100

        path_v = []
        f_map = {}

        def add_v(v, val):
            assert val > 0
            if path_v:
                prev = path_v[-1]
                assert sum(abs(a - b) for a, b in zip(prev, v)) == 1
                assert val < f_map[prev]
            assert v not in f_map
            path_v.append(v)
            f_map[v] = val

        y_cur = [1] * m
        lcg = 77777
        for q in range(b_end + 1):
            b = blocks[q]
            h_entry, dir_q, h_exit = blk_slices(q)
            Vb = V0 - q * S_blk
            max_t = t_end if q == b_end else T_blk
            add_v(tuple([b[i] * alpha + y_cur[i] for i in range(m)] + [h_entry]), Vb + 1)

            w_seq = [list(y_cur)]
            for (_, _, sj) in block_macros[q]:
                y_next = []
                for c in range(m):
                    lcg = (1103515245 * lcg + 12345) & 0x7FFFFFFF
                    delta = (lcg % (2 * sj + 1)) - sj
                    y_next.append(phi(y_cur[c] + delta, alpha))
                cur = list(y_cur)
                for c in range(m):
                    for _ in range(sj):
                        if cur[c] < y_next[c]:
                            cur[c] += 1
                        elif cur[c] > y_next[c]:
                            cur[c] -= 1
                        w_seq.append(list(cur))
                assert cur == y_next
                y_cur = y_next
            while len(w_seq) <= max_t:
                w_seq.append(list(y_cur))

            add_v(tuple([b[i] * alpha + w_seq[0][i] for i in range(m)] + [h_entry + dir_q]), Vb)
            for t in range(max_t):
                z_tt = h_entry + dir_q * (1 + 2 * t)
                z_t1t = h_entry + dir_q * (2 + 2 * t)
                z_t1t1 = h_entry + dir_q * (3 + 2 * t)
                if w_seq[t + 1] != w_seq[t]:
                    add_v(tuple([b[i] * alpha + w_seq[t + 1][i] for i in range(m)] + [z_tt]), Vb - 3 * t - 1)
                add_v(tuple([b[i] * alpha + w_seq[t + 1][i] for i in range(m)] + [z_t1t]), Vb - 3 * t - 2)
                add_v(tuple([b[i] * alpha + w_seq[t + 1][i] for i in range(m)] + [z_t1t1]), Vb - 3 * (t + 1))

            if q < b_end:
                z_fin = h_entry + dir_q * (1 + 2 * max_t)
                if z_fin != h_exit:
                    assert z_fin + dir_q == h_exit
                    add_v(tuple([b[i] * alpha + y_cur[i] for i in range(m)] + [h_exit]), Vb - 3 * max_t - 1)
                b1 = blocks[q + 1]
                c_axis = [i for i in range(m) if b[i] != b1[i]][0]
                s_dir = b1[c_axis] - b[c_axis]
                sigma = 1 if (q % 2 == 0) else -1
                ell = (alpha + 1 - y_cur[c_axis]) if s_dir == 1 else y_cur[c_axis]
                cur = [b[i] * alpha + y_cur[i] for i in range(m)] + [h_exit]
                step_s = 0
                for _ in range(ell):
                    cur[m] += sigma
                    step_s += 1
                    add_v(tuple(cur), Vb - 3 * max_t - 1 - step_s)
                for _ in range(2 * ell - 1):
                    cur[c_axis] += s_dir
                    step_s += 1
                    add_v(tuple(cur), Vb - 3 * max_t - 1 - step_s)
                for _ in range(ell - 1):
                    cur[m] -= sigma
                    step_s += 1
                    add_v(tuple(cur), Vb - 3 * max_t - 1 - step_s)
                y_cur[c_axis] = alpha + 1 - y_cur[c_axis]

        v_start = path_v[0]
        v_end = path_v[-1]
        path_set = set(path_v)
        blk_to_q = {b: q for q, b in enumerate(blocks)}

        def sim_f(v):
            q_cnt = 0
            if any(v[i] > alpha * beta for i in range(m)):
                return sum(abs(a - b) for a, b in zip(v, v_start)) + M_big, q_cnt
            if v[m] <= alpha or v[m] > n - alpha:
                if v not in cap_owner:
                    return sum(abs(a - b) for a, b in zip(v, v_start)) + M_big, q_cnt
                q, _, step_s = cap_owner[v]
                if q >= b_end:
                    return sum(abs(a - b) for a, b in zip(v, v_start)) + M_big, q_cnt
                q_cnt += 1
                if v not in path_set:
                    return sum(abs(a - b) for a, b in zip(v, v_start)) + M_big, q_cnt
                return V0 - q * S_blk - 3 * T_blk - 1 - step_s, q_cnt
            b_coord = tuple((v[i] - 1) // alpha for i in range(m))
            q = blk_to_q[b_coord]
            if q > b_end:
                return sum(abs(a - b) for a, b in zip(v, v_start)) + M_big, q_cnt
            h_entry, dir_q, _ = blk_slices(q)
            max_t = t_end if q == b_end else T_blk
            off = (v[m] - h_entry) * dir_q
            if q == b_end and off > 1 + 2 * max_t:
                return sum(abs(a - b) for a, b in zip(v, v_start)) + M_big, q_cnt
            q_cnt += 1
            if v not in path_set:
                return sum(abs(a - b) for a, b in zip(v, v_start)) + M_big, q_cnt
            Vb = V0 - q * S_blk
            if off == 0:
                return Vb + 1, q_cnt
            if off == 1 + 2 * max_t:
                return Vb - 3 * max_t, q_cnt
            if off == 2 + 2 * T_blk:
                return Vb - 3 * T_blk - 1, q_cnt
            if off % 2 == 0:
                t = (off - 2) // 2
                return Vb - 3 * t - 2, q_cnt
            t = (off - 1) // 2
            v_prev = list(v)
            v_prev[m] -= dir_q
            q_cnt += 1
            if tuple(v_prev) in path_set:
                return Vb - 3 * t, q_cnt
            return Vb - 3 * t - 1, q_cnt

        local_mins = []
        for v in product(range(1, n + 1), repeat=d):
            sv, qc = sim_f(v)
            assert qc <= 2
            tv = f_map[v] if v in path_set else sum(abs(a - b) for a, b in zip(v, v_start)) + M_big
            assert sv == tv
            is_lmin = True
            for axis in range(d):
                for step in (-1, 1):
                    nc = v[axis] + step
                    if 1 <= nc <= n:
                        nb = list(v)
                        nb[axis] = nc
                        nbt = tuple(nb)
                        nv = f_map[nbt] if nbt in path_set else sum(abs(a - b) for a, b in zip(nbt, v_start)) + M_big
                        if nv < tv:
                            is_lmin = False
                            break
                if not is_lmin:
                    break
            if is_lmin:
                local_mins.append(v)
        assert local_mins == [v_end]
        print(f"    d={d}, alpha={alpha}, beta={beta}, n={n} ({n**d} verts): M={M_tot}, unique local min & 2-query oracle PASS")
    print("  PASS: Suite 3 (Lemma 3B-3C embedding, U-turns, unique local min, 2-query oracle)")


# =============================================================================
# Suite 4: Lemma 4 (Exact DP Multi-Scale Transition & Reflection Passing Bound)
# =============================================================================
def suite_4_lemma4_dp():
    print("[Suite 4] Lemma 4: Exact Fraction DP multi-scale transition + reflection passing bound...")
    alpha = 10
    M = 32
    K_cache = {s: build_K(alpha, s) for s in (1, 3, 9)}
    R = [[Fraction(1 if j == alpha - 1 - i else 0) for j in range(alpha)] for i in range(alpha)]
    I_mat = [[Fraction(1 if j == i else 0) for j in range(alpha)] for i in range(alpha)]
    refl_after = {5, 11, 17, 23, 29}

    pairs_checked = 0
    for kp in range(1, M):
        P = I_mat
        for j in range(kp + 1, M + 1):
            sj_prev = ruler_s(j - 1, alpha)
            P = matmul(P, K_cache[sj_prev])
            if (j - 1) in refl_after:
                P = matmul(P, R)
            t = j - kp
            st = s_star(t, alpha)
            q_bound = Fraction(2, 2 * st + 1)
            mx = max(max(row) for row in P)
            assert mx <= q_bound
            pairs_checked += 1
            if j in (kp + 1, kp + 4, kp + 16, M):
                sj = ruler_s(j, alpha)
                Kj = K_cache[sj]
                for x0 in (0, 1, alpha // 2, alpha - 1):
                    pi = P[x0]
                    for r in range(0, sj):
                        prob_pair = [Fraction(0)] * alpha
                        for a_idx in range(alpha):
                            pa = pi[a_idx]
                            if not pa:
                                continue
                            for b_idx in range(alpha):
                                pab = pa * Kj[a_idx][b_idx]
                                if not pab:
                                    continue
                                w_r = a_idx + r if b_idx - a_idx >= r else (a_idx - r if b_idx - a_idx <= -r else b_idx)
                                w_r1 = a_idx + r + 1 if b_idx - a_idx >= r + 1 else (a_idx - r - 1 if b_idx - a_idx <= -(r + 1) else b_idx)
                                prob_pair[w_r] += pab
                                if w_r1 != w_r:
                                    prob_pair[w_r1] += pab
                        assert max(prob_pair) <= 5 * q_bound
    assert pairs_checked == M * (M - 1) // 2
    print(f"  PASS: Suite 4 (Exact DP verified across all {pairs_checked} pairs with s_j in {{1,3,9}} & 5 reflections)")


# =============================================================================
# Suite 5: Theorem 2 (Exact Rational Brute-Force Adversary Weight Scheme)
# =============================================================================
def suite_5_theorem2_adversary():
    print("[Suite 5] Theorem 2: Exact rational brute-force adversary weight-scheme check...")

    # Part 5A: 2D-spatial path family (m=2, alpha=2, M=3 -> 64 paths)
    m = 2
    alpha = 2
    M = 3
    K1 = build_K(alpha, 1)
    states = list(product(range(1, alpha + 1), repeat=m))
    x0 = (1, 1)

    def trans_prob_2d(u, v):
        return K1[u[0] - 1][v[0] - 1] * K1[u[1] - 1][v[1] - 1]

    paths = []
    for seq in product(states, repeat=M):
        full = (x0,) + seq
        prob = Fraction(1)
        for j in range(1, M + 1):
            prob *= trans_prob_2d(full[j - 1], full[j])
        if prob == 0:
            continue
        w_seq = [full[0]]
        for j in range(1, M + 1):
            cur = list(full[j - 1])
            nxt = list(full[j])
            for c in range(m):
                if cur[c] < nxt[c]:
                    cur[c] += 1
                elif cur[c] > nxt[c]:
                    cur[c] -= 1
                w_seq.append(tuple(cur))
        vset = {(w_seq[0], 0)}
        for t in range(len(w_seq) - 1):
            if w_seq[t + 1] != w_seq[t]:
                vset.add((w_seq[t + 1], 2 * t))
            vset.add((w_seq[t + 1], 2 * t + 1))
            vset.add((w_seq[t + 1], 2 * t + 2))
        paths.append((full, prob, vset))

    assert sum(p for _, p, _ in paths) == 1
    assert len(paths) == 64

    def slice_to_macro_2d(z):
        if z == 2 * m * M:
            return M
        return ((z // 2) // m) + 1

    # Exact rational P_bar and rational a_{k,j} >= sqrt(P_bar), b_{k,j} = 1/a_{k,j}
    pbar_2d = {}
    a_2d = {}
    b_2d = {}
    for kp in range(1, M + 1):
        for j in range(kp, M + 1):
            pb = Fraction(1) if kp == j else min(Fraction(1), 5 * (Fraction(2, 3) ** m))
            pbar_2d[(kp, j)] = pb
            a_val = ceil_sqrt_rational(pb)
            a_2d[(kp, j)] = a_val
            b_2d[(kp, j)] = frac_inv(a_val)

    w_X = defaultdict(Fraction)
    u_Xi = defaultdict(Fraction)
    v_Yi = defaultdict(Fraction)
    for ix, (fx, px, vx) in enumerate(paths):
        for iy, (fy, py, vy) in enumerate(paths):
            if fx[-1] == fy[-1]:
                continue
            k = 1
            while fx[k] == fy[k]:
                k += 1
            mu_pref = Fraction(1)
            for r in range(1, k):
                mu_pref *= trans_prob_2d(fx[r - 1], fx[r])
            wxy = px * py * frac_inv(mu_pref)
            w_X[ix] += wxy
            for i in (vx ^ vy):
                j = slice_to_macro_2d(i[1])
                assert 1 <= k <= j
                uval = (a_2d[(k, j)] if i in vx else b_2d[(k, j)]) * wxy
                vval = (b_2d[(k, j)] if i in vx else a_2d[(k, j)]) * wxy
                assert uval * vval == wxy * wxy
                u_Xi[(ix, i)] += uval
                v_Yi[(iy, i)] += vval

    lb_w_factor = M - 2 * M * (Fraction(2, 3) ** m)
    for ix, (_, px, _) in enumerate(paths):
        assert w_X[ix] >= lb_w_factor * px
    for (ix, i), uval in u_Xi.items():
        px = paths[ix][1]
        j = slice_to_macro_2d(i[1])
        ub_sum = sum(a_2d[(kp, j)] for kp in range(1, j + 1))
        assert uval <= ub_sum * px
        assert v_Yi[(ix, i)] == uval  # exact symmetry!

    # Part 5B: Multi-scale block-threaded instance (odd n=15, alpha=3, beta=3, s=[2,2,1,2],
    # lazy padding, top & bottom U-turns, reflections, mid-block stop -> 63 valid paths)
    alpha_b = 3
    beta_b = 3
    n_b = 15
    T_blk_b = (n_b - 2 * alpha_b - 2) // 2
    assert T_blk_b == 3
    ss_b = [2, 2, 1, 2]
    M_b = len(ss_b)
    block_macros = [[] for _ in range(beta_b)]
    q_cur, t_cur = 0, 0
    for mj, sj in enumerate(ss_b, 1):
        if t_cur + sj > T_blk_b:
            q_cur += 1
            t_cur = 0
        block_macros[q_cur].append((t_cur, mj, sj))
        t_cur += sj
    b_end, t_end = q_cur, t_cur
    assert b_end == 2 and t_end == 2

    def blk_slices_b(q):
        return (alpha_b + 1, 1, n_b - alpha_b) if (q % 2 == 0) else (n_b - alpha_b, -1, alpha_b + 1)

    K_b = {1: build_K(alpha_b, 1), 2: build_K(alpha_b, 2)}
    v_to_macro = {}
    for q in range(b_end):
        last_mj = block_macros[q][-1][1]
        _, _, h_exit = blk_slices_b(q)
        sigma = 1 if (q % 2 == 0) else -1
        for y1 in range(1, alpha_b + 1):
            ell = alpha_b + 1 - y1
            cur = [q * alpha_b + y1, h_exit]
            for _ in range(ell):
                cur[1] += sigma
                v_to_macro[tuple(cur)] = last_mj
            for _ in range(2 * ell - 1):
                cur[0] += 1
                v_to_macro[tuple(cur)] = last_mj
            for _ in range(ell - 1):
                cur[1] -= sigma
                v_to_macro[tuple(cur)] = last_mj
    for q in range(b_end + 1):
        h_entry, dir_q, h_exit = blk_slices_b(q)
        max_t = t_end if q == b_end else T_blk_b
        prev_mj = block_macros[q - 1][-1][1] if q > 0 else 0
        for y1 in range(1, alpha_b + 1):
            v_to_macro[(q * alpha_b + y1, h_entry)] = prev_mj
        t_to_mj = {}
        for (ts, mj, sj) in block_macros[q]:
            for dt in range(sj):
                t_to_mj[ts + dt] = mj
        last_mj = block_macros[q][-1][1]
        for t in range(max_t):
            mj = t_to_mj.get(t, last_mj)
            for off in (1 + 2 * t, 2 + 2 * t):
                z = h_entry + dir_q * off
                for y1 in range(1, alpha_b + 1):
                    v_to_macro[(q * alpha_b + y1, z)] = mj
        z_fin = h_entry + dir_q * (1 + 2 * max_t)
        for y1 in range(1, alpha_b + 1):
            v_to_macro[(q * alpha_b + y1, z_fin)] = last_mj
        if q < b_end and z_fin != h_exit:
            for y1 in range(1, alpha_b + 1):
                v_to_macro[(q * alpha_b + y1, h_exit)] = last_mj

    paths_b = []
    for seq in product(range(1, alpha_b + 1), repeat=M_b):
        prob = Fraction(1)
        y_tmp = 1
        for q in range(b_end + 1):
            for (_, mj, sj) in block_macros[q]:
                yn = seq[mj - 1]
                prob *= K_b[sj][y_tmp - 1][yn - 1]
                y_tmp = yn
            if q < b_end:
                y_tmp = alpha_b + 1 - y_tmp
        if prob == 0:
            continue
        y_cur = 1
        pv = []
        for q in range(b_end + 1):
            h_entry, dir_q, h_exit = blk_slices_b(q)
            max_t = t_end if q == b_end else T_blk_b
            pv.append((q * alpha_b + y_cur, h_entry))
            w_seq = [y_cur]
            for (_, mj, sj) in block_macros[q]:
                yn = seq[mj - 1]
                cur = y_cur
                for _ in range(sj):
                    if cur < yn:
                        cur += 1
                    elif cur > yn:
                        cur -= 1
                    w_seq.append(cur)
                y_cur = yn
            while len(w_seq) <= max_t:
                w_seq.append(y_cur)
            pv.append((q * alpha_b + w_seq[0], h_entry + dir_q))
            for t in range(max_t):
                if w_seq[t + 1] != w_seq[t]:
                    pv.append((q * alpha_b + w_seq[t + 1], h_entry + dir_q * (1 + 2 * t)))
                pv.append((q * alpha_b + w_seq[t + 1], h_entry + dir_q * (2 + 2 * t)))
                pv.append((q * alpha_b + w_seq[t + 1], h_entry + dir_q * (3 + 2 * t)))
            if q < b_end:
                z_fin = h_entry + dir_q * (1 + 2 * max_t)
                if z_fin != h_exit:
                    pv.append((q * alpha_b + y_cur, h_exit))
                sigma = 1 if (q % 2 == 0) else -1
                ell = alpha_b + 1 - y_cur
                cur = [q * alpha_b + y_cur, h_exit]
                for _ in range(ell):
                    cur[1] += sigma
                    pv.append(tuple(cur))
                for _ in range(2 * ell - 1):
                    cur[0] += 1
                    pv.append(tuple(cur))
                for _ in range(ell - 1):
                    cur[1] -= sigma
                    pv.append(tuple(cur))
                y_cur = alpha_b + 1 - y_cur
        assert len(pv) == len(set(pv))
        paths_b.append((seq, prob, set(pv), pv[-1]))

    assert sum(p for _, p, _, _ in paths_b) == 1
    assert len(paths_b) == 63

    block_ends = {block_macros[q][-1][1] for q in range(b_end)}

    def step_prob_b(prev_x, next_x, r):
        st = (alpha_b + 1 - prev_x) if (r - 1) in block_ends else prev_x
        return K_b[ss_b[r - 1]][st - 1][next_x - 1]

    a_b, b_b = {}, {}
    for kp in range(1, M_b + 1):
        for j in range(kp, M_b + 1):
            pb = Fraction(1) if kp == j else min(Fraction(1), 5 * Fraction(2, 2 * max(ss_b[kp - 1 : j - 1]) + 1))
            av = ceil_sqrt_rational(pb)
            a_b[(kp, j)] = av
            b_b[(kp, j)] = frac_inv(av)

    u_b = defaultdict(Fraction)
    for ix, (sx, px, vx, endx) in enumerate(paths_b):
        for iy, (sy, py, vy, endy) in enumerate(paths_b):
            if endx == endy:
                continue
            k = 1
            while sx[k - 1] == sy[k - 1]:
                k += 1
            mu_pref = Fraction(1)
            prev = 1
            for r in range(1, k):
                mu_pref *= step_prob_b(prev, sx[r - 1], r)
                prev = sx[r - 1]
            wxy = px * py * frac_inv(mu_pref)
            for i in (vx ^ vy):
                j = v_to_macro[i]
                assert 1 <= k <= j
                uval = (a_b[(k, j)] if i in vx else b_b[(k, j)]) * wxy
                vval = (b_b[(k, j)] if i in vx else a_b[(k, j)]) * wxy
                assert uval * vval == wxy * wxy
                u_b[(ix, i)] += uval

    for (ix, i), uval in u_b.items():
        px = paths_b[ix][1]
        j = v_to_macro[i]
        ub_sum = sum(a_b[(kp, j)] for kp in range(1, j + 1))
        assert uval <= ub_sum * px

    print("  PASS: Suite 5 (Exact rational brute-force adversary verified on 64-path 2D & 63-path multi-scale block families)")


# =============================================================================
# Suite 6: Lemma 3A, Theorem 1 Constants, and Self-AST Purity Audit
# =============================================================================
def suite_6_constants_and_ast():
    print("[Suite 6] Lemma 3A, Theorem 1 exact constants, and AST purity audit...")
    # Exact algebraic inequalities in Lemma 2, Theorem 2, and Theorem 1
    assert 25 < 27                                              # 4 / (3*sqrt(3)) < 4/5
    assert Fraction(3, 1) * frac_inv(1 - Fraction(4, 5)) == 15  # sum 3*(4/5)^k = 15
    assert Fraction(3, 1) * frac_inv(1 - Fraction(4, 27)) == Fraction(81, 23) < 4
    assert 5 * 16 < 81                                          # sqrt(5) < 9/4
    assert 1 + Fraction(9, 4) * 16 == 37                        # C = 37
    assert 1 - Fraction(8, 27) - Fraction(1, 27) - Fraction(4, 25) == Fraction(38, 75) > Fraction(1, 2)
    assert 17 * 17 > 12 * 12 * 2                                # 1 - 2*sqrt(2)/3 > 1/18
    assert 2 * 37 == 74
    assert 2 * 74 == 148
    assert 18 * 148 == 2664
    assert 4 * 2664 == 10656
    assert 32 * 10656 == 340992
    assert 340992 * 3 * (2 ** 3) == 8183808                     # d = 4 constant
    assert 340992 * 4 * (2 ** 4) == 21823488                    # d = 5 constant

    # Check exact threshold n_0(d) = (4d)^ceil(3(d-1)/(d-3)) for d = 4..12
    for d in range(4, 13):
        m = d - 1
        e_d = (3 * m + (d - 3) - 1) // (d - 3)
        assert e_d * (d - 3) >= 3 * m
        assert (e_d - 1) * (d - 3) < 3 * m
        assert 4 <= e_d <= 9
        if d == 4:
            assert e_d == 9
        if d == 5:
            assert e_d == 6
        n0 = (4 * d) ** e_d
        # Exact integer alpha = max{a : a^(3m) <= n0^(2d)}
        target = n0 ** (2 * d)
        lo, hi = 1, n0
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid ** (3 * m) <= target:
                lo = mid
            else:
                hi = mid - 1
        alpha = lo
        assert alpha ** (3 * m) <= target < (alpha + 1) ** (3 * m)
        assert alpha >= 4
        assert (2 * (alpha - 1)) ** (3 * m) > target
        assert 4 * d * alpha <= n0
        beta = n0 // alpha
        assert beta >= 16
        assert 2 * beta * alpha > n0
        T_blk = (n0 - 2 * alpha - 2) // 2
        T_use = T_blk - m * (alpha - 1)
        assert 4 * T_use >= n0
        assert T_blk > m * (alpha - 1)
        M1 = (beta ** m * T_use) // (4 * m)
        M2 = math.isqrt((alpha - 1) ** m)
        M = min(M1, M2)
        assert 4 * m * M <= (beta ** m) * T_use
        assert M * M <= (alpha - 1) ** m
        assert M >= 25
        assert (M * 32 * m * (2 ** m)) ** 3 >= n0 ** d

    # Self-AST purity audit: pure stdlib only, zero float/complex/ast.Div/neg-Pow/random
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "collections", "fractions", "itertools", "math", "pathlib", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden import from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/) operator found!")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Forbidden negative exponent in ast.Pow!")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "complex", "eval", "exec"}:
                raise AssertionError(f"Forbidden call: {node.func.id}")
            if isinstance(node.func, ast.Name) and node.func.id == "pow" and len(node.args) >= 2:
                exp = node.args[1]
                if isinstance(exp, ast.UnaryOp) and isinstance(exp.op, ast.USub):
                    raise AssertionError("Forbidden negative exponent in pow()!")
            if isinstance(node.func, ast.Attribute) and node.func.attr in {"sqrt", "log", "random", "randint"}:
                raise AssertionError(f"Forbidden attribute call: .{node.func.attr}")
    print("  PASS: Suite 6 (All constants, n_0(d) thresholds for d=4..12, and AST purity verified)")


def main():
    suite_1_lemma1()
    suite_2_lemma2()
    suite_3_lemma3_embedding()
    suite_4_lemma4_dp()
    suite_5_theorem2_adversary()
    suite_6_constants_and_ast()
    print("\nALL 6 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
