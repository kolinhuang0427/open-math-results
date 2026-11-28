#!/usr/bin/env python3
"""Exact zero-float verifier for PROOF.md on Pálvölgyi (arXiv:1007.1841v1, L452-458).

Verifies using exact integer / rational (Fraction) arithmetic only (zero floats):
  1. Definition, symmetry, and row-triple identities of W_m and Wbar_m (m = 2..12).
  2. Explicit binary protocol tree construction & exhaustive input evaluation for
     W_m (m = 2..15) and padded f_n on {0,1}^n x {0,1}^n (n = 3, 4, 5), confirming
     exact leaf counts (3m zero-leaves, 2m one-leaves, 5m total, ratio 3/2).
  3. Exact rational ranks rank_Q(W_m) = 2m and rank_Q(Wbar_m) = 2m + 1, plus
     explicit invertibility of the submatrices in Lemmas 4 and 5 (m = 2..12).
  4. Exact verification of the 6-row table (c_D, c_E, c_F, delta_i) in Lemma 7.
  5. Exhaustive verification on W_2 (all 63x63 nonempty submatrices & all splits)
     of Lemma 6, Lemma 7 (Psi subadditivity), and exact DP values C^P_0(W_2) = 6,
     C^P_1(W_2) = 4, C^P(W_2) = 10, plus Psi(R, C) <= C^P_0(W_2[R x C]) everywhere.
  6. Exhaustive verification of all 255 nontrivial Alice root splits of W_3 (9x9)
     and comprehensive deterministic tests of Cases 1, 2, 3a, 3b, 3c of Lemma 7 on
     W_3, W_4, W_5, W_6.
  7. Exact verification of the (2m+1)-rectangle pinwheel 0-partition of W_m (Section 7).
"""

from fractions import Fraction
import random
import sys


def build_W(m):
    """Build 3m x 3m matrix W_m with rows A,B,C (0..m-1, m..2m-1, 2m..3m-1)
    and cols D,E,F (0..m-1, m..2m-1, 2m..3m-1)."""
    n = 3 * m
    W = [[0] * n for _ in range(n)]
    for i in range(m):
        for j in range(m):
            if i != j:
                W[i][j] = 1              # (a_i, d_j)
                W[i][m + j] = 1          # (a_i, e_j)
                W[m + i][j] = 1          # (b_i, d_j)
            W[m + i][m + j] = 1          # (b_i, e_j)
            if i == j:
                W[m + i][2 * m + j] = 1  # (b_i, f_j)
                W[2 * m + i][m + j] = 1  # (c_i, e_j)
                W[2 * m + i][2 * m + j] = 1  # (c_i, f_j)
    return W


def complement(M):
    return [[1 - x for x in row] for row in M]


def rank_Q(mat):
    """Exact rank over Q using Fraction Gaussian elimination."""
    if not mat or not mat[0]:
        return 0
    rows = [[Fraction(x) for x in r] for r in mat]
    R = len(rows)
    C = len(rows[0])
    rk = 0
    for c in range(C):
        piv = None
        for r in range(rk, R):
            if rows[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][c]
        for r in range(rk + 1, R):
            if rows[r][c] != 0:
                fac = rows[r][c] / pv
                for j in range(c, C):
                    rows[r][j] -= fac * rows[rk][j]
        rk += 1
    return rk


def det_Q(mat):
    """Exact determinant over Q using Fraction Gaussian elimination."""
    n = len(mat)
    rows = [[Fraction(x) for x in r] for r in mat]
    sign = 1
    for c in range(n):
        piv = None
        for r in range(c, n):
            if rows[r][c] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            rows[c], rows[piv] = rows[piv], rows[c]
            sign = -sign
        pv = rows[c][c]
        for r in range(c + 1, n):
            if rows[r][c] != 0:
                fac = rows[r][c] / pv
                for j in range(c, n):
                    rows[r][j] -= fac * rows[c][j]
    d = Fraction(sign)
    for i in range(n):
        d *= rows[i][i]
    return d


# --- Explicit Protocol Tree Representation (per szakdolgozat.tex L144) ---
# Node is either ('leaf', bit) or ('A', subset_of_X, child_if_1, child_if_0)
#                              or ('B', subset_of_Y, child_if_1, child_if_0).

def build_strip_tree(m, i):
    """5-leaf protocol tree on strip B_i = {a_i, b_i, c_i} x Y_m (Proposition 3)."""
    a_i, b_i, c_i = i, m + i, 2 * m + i
    d_i, e_i, f_i = i, m + i, 2 * m + i

    yes_ef = ('A', frozenset([a_i]), ('leaf', 0), ('leaf', 1))
    d_e_other = frozenset(
        [j for j in range(m) if j != i] + [m + j for j in range(m) if j != i]
    )
    ab_branch = ('B', d_e_other, ('leaf', 1), ('leaf', 0))
    no_ef = ('A', frozenset([c_i]), ('leaf', 0), ab_branch)
    return ('B', frozenset([e_i, f_i]), yes_ef, no_ef)


def build_protocol_W(m):
    """Explicit binary protocol tree computing W_m with 3m 0-leaves and 2m 1-leaves."""
    tree = build_strip_tree(m, m - 1)
    for i in range(m - 2, -1, -1):
        B_i = frozenset([i, m + i, 2 * m + i])
        tree = ('A', B_i, build_strip_tree(m, i), tree)
    return tree


def lift_protocol(tree, pi_X, pi_Y):
    """Lift a protocol tree on X_m x Y_m to {0,1}^n x {0,1}^n via pi_X, pi_Y."""
    kind = tree[0]
    if kind == 'leaf':
        return tree
    _, S, c1, c0 = tree
    if kind == 'A':
        S_lifted = frozenset(x for x, v in enumerate(pi_X) if v in S)
        return ('A', S_lifted, lift_protocol(c1, pi_X, pi_Y), lift_protocol(c0, pi_X, pi_Y))
    else:
        S_lifted = frozenset(y for y, v in enumerate(pi_Y) if v in S)
        return ('B', S_lifted, lift_protocol(c1, pi_X, pi_Y), lift_protocol(c0, pi_X, pi_Y))


def eval_protocol(tree, x, y):
    node = tree
    while node[0] != 'leaf':
        kind, S, c1, c0 = node
        val = x if kind == 'A' else y
        node = c1 if val in S else c0
    return node[1]


def count_leaves(tree):
    if tree[0] == 'leaf':
        return (1, 0) if tree[1] == 0 else (0, 1)
    l0, l1 = count_leaves(tree[2])
    r0, r1 = count_leaves(tree[3])
    return (l0 + r0, l1 + r1)


def Psi(m, Wbar, R, C):
    if not R or not C:
        return 0
    sub = [[Wbar[r][c] for c in C] for r in R]
    rk = rank_Q(sub)
    Rset = set(R)
    Cset = set(C)
    k = sum(
        1 for i in range(m)
        if (i in Rset and m + i in Rset and 2 * m + i in Rset
            and i in Cset and m + i in Cset and 2 * m + i in Cset)
    )
    return rk + (k - 1 if k >= 1 else 0)


def exact_dp_W2(W2):
    """Exact DP computing (C^P, C^P_0, C^P_1) for all nonempty submatrices of 6x6 W_2."""
    n = 6
    row_ones = [0] * n
    for i in range(n):
        mask = 0
        for j in range(n):
            if W2[i][j] == 1:
                mask |= (1 << j)
        row_ones[i] = mask

    memo = {}

    def solve(rm, cm):
        key = (rm, cm)
        if key in memo:
            return memo[key]
        has0 = False
        has1 = False
        t = rm
        while t:
            lsb = t & -t
            i = lsb.bit_length() - 1
            v = row_ones[i] & cm
            if v:
                has1 = True
            if v != cm:
                has0 = True
            if has0 and has1:
                break
            t ^= lsb
        if not has1:
            res = (1, 1, 0)
            memo[key] = res
            return res
        if not has0:
            res = (1, 0, 1)
            memo[key] = res
            return res
        best_cp = 100
        best_0 = 100
        best_1 = 100
        lsb_r = rm & -rm
        rest_r = rm ^ lsb_r
        s = rest_r
        while s:
            a = solve(rm ^ s, cm)
            b = solve(s, cm)
            if a[0] + b[0] < best_cp:
                best_cp = a[0] + b[0]
            if a[1] + b[1] < best_0:
                best_0 = a[1] + b[1]
            if a[2] + b[2] < best_1:
                best_1 = a[2] + b[2]
            s = (s - 1) & rest_r
        lsb_c = cm & -cm
        rest_c = cm ^ lsb_c
        s = rest_c
        while s:
            a = solve(rm, cm ^ s)
            b = solve(rm, s)
            if a[0] + b[0] < best_cp:
                best_cp = a[0] + b[0]
            if a[1] + b[1] < best_0:
                best_0 = a[1] + b[1]
            if a[2] + b[2] < best_1:
                best_1 = a[2] + b[2]
            s = (s - 1) & rest_c
        res = (best_cp, best_0, best_1)
        memo[key] = res
        return res

    for rm in range(1, 1 << n):
        for cm in range(1, 1 << n):
            solve(rm, cm)
    return memo


def verify_all():
    # 1 & 3. Identities, exact ranks, determinants, and pinwheel 0-partition (m = 2..12)
    for m in range(2, 13):
        W = build_W(m)
        Wbar = complement(W)
        n = 3 * m

        # Symmetry
        for i in range(n):
            for j in range(n):
                assert W[i][j] == W[j][i], f"Asymmetry at m={m}, ({i},{j})"

        # Row-triple identities
        for i in range(m):
            for y in range(n):
                assert W[i][y] + W[2 * m + i][y] == W[m + i][y]
                assert Wbar[i][y] - Wbar[m + i][y] + Wbar[2 * m + i][y] == 1

        # Exact ranks and Lemma 4 & 5 submatrices
        assert rank_Q(W) == 2 * m, f"rank(W_{m}) != {2 * m}"
        sub_W_rows = list(range(m)) + list(range(2 * m, 3 * m))
        sub_W = [[W[r][c] for c in sub_W_rows] for r in sub_W_rows]
        assert det_Q(sub_W) == ((-1) ** (m - 1)) * (m - 1)

        assert rank_Q(Wbar) == 2 * m + 1, f"rank(Wbar_{m}) != {2 * m + 1}"
        sub_Wb_idx = list(range(2 * m)) + [2 * m]
        sub_Wb = [[Wbar[r][c] for c in sub_Wb_idx] for r in sub_Wb_idx]
        assert det_Q(sub_Wb) == ((-1) ** (m + 1)) * (m - 1)

        # Psi at root
        assert Psi(m, Wbar, list(range(n)), list(range(n))) == 3 * m

        # Section 7: (2m+1)-rectangle pinwheel 0-partition of W_m
        rects = []
        # E = A x F
        rects.append((set(range(m)), set(range(2 * m, 3 * m))))
        # P_j = ({a_j} U (C \ {c_j})) x {d_j, e_j}
        for j in range(m):
            R_p = {j} | {2 * m + i for i in range(m) if i != j}
            C_p = {j, m + j}
            rects.append((R_p, C_p))
        # Q_i = {b_i, c_i} x ({d_i} U (F \ {f_i}))
        for i in range(m):
            R_q = {m + i, 2 * m + i}
            C_q = {i} | {2 * m + j for j in range(m) if j != i}
            rects.append((R_q, C_q))
        assert len(rects) == 2 * m + 1
        cover_count = [[0] * n for _ in range(n)]
        for R_rect, C_rect in rects:
            for r in R_rect:
                for c in C_rect:
                    assert W[r][c] == 0, f"Pinwheel rect hit 1 at m={m}, ({r},{c})"
                    cover_count[r][c] += 1
        for r in range(n):
            for c in range(n):
                expected = 1 if W[r][c] == 0 else 0
                assert cover_count[r][c] == expected, f"Pinwheel cover mismatch at m={m}, ({r},{c})"

    # 2. Explicit protocol tree evaluation for W_m (m = 2..15) and padded f_n (n = 3, 4, 5)
    for m in range(2, 16):
        W = build_W(m)
        T = build_protocol_W(m)
        l0, l1 = count_leaves(T)
        assert l0 == 3 * m and l1 == 2 * m
        assert Fraction(l0, l1) == Fraction(3, 2)
        n = 3 * m
        for x in range(n):
            for y in range(n):
                assert eval_protocol(T, x, y) == W[x][y]

    for n_bits in (3, 4, 5):
        N = 1 << n_bits
        m = N // 3
        assert m >= 2
        W = build_W(m)
        pi = [min(t, 3 * m - 1) for t in range(N)]
        # Verify right inverse sigma
        sigma = list(range(3 * m))
        for i in range(3 * m):
            assert pi[sigma[i]] == i
        T_W = build_protocol_W(m)
        T_f = lift_protocol(T_W, pi, pi)
        l0, l1 = count_leaves(T_f)
        assert l0 == 3 * m and l1 == 2 * m and l0 + l1 == 5 * m
        assert Fraction(l0, l1) == Fraction(3, 2)
        for x in range(N):
            for y in range(N):
                assert eval_protocol(T_f, x, y) == W[pi[x]][pi[y]]

    # 4. Exact verification of the 6-row table in Lemma 7 (on W_4, K = {0,1,2,3}, i = 1)
    m_tab = 4
    Wb4 = complement(build_W(m_tab))
    eps = {0: 1, 1: -1, 2: 1}  # type 0=a, 1=b, 2=c
    expected_table = {
        frozenset([0]): ((0, 0, 1), (1, 1, 0)),
        frozenset([1, 2]): ((1, 1, 0), (-1, -1, 0)),
        frozenset([1]): ((0, 0, -1), (-1, 0, 1)),
        frozenset([0, 2]): ((1, 1, 2), (1, 0, -1)),
        frozenset([2]): ((1, 1, 1), (0, -1, -1)),
        frozenset([0, 1]): ((0, 0, 0), (0, 1, 1)),
    }
    i_test = 1
    for S_types, (c_triple, d_triple) in expected_table.items():
        vec = [0] * (3 * m_tab)
        for tp in S_types:
            row_idx = tp * m_tab + i_test
            for col in range(3 * m_tab):
                vec[col] += eps[tp] * Wb4[row_idx][col]
        for j in range(m_tab):
            for blk, base_c in enumerate(c_triple):
                expected_val = base_c + (d_triple[blk] if j == i_test else 0)
                assert vec[blk * m_tab + j] == expected_val

    # 5. Exhaustive verification on W_2 (all 63x63 submatrices, all splits, exact DP)
    W2 = build_W(2)
    Wb2 = complement(W2)
    dp2 = exact_dp_W2(W2)
    assert dp2[(63, 63)] == (10, 6, 4), f"W_2 exact DP mismatch: {dp2[(63, 63)]}"

    psi2 = {}
    for rm in range(1, 64):
        R = [i for i in range(6) if (rm >> i) & 1]
        for cm in range(1, 64):
            C = [j for j in range(6) if (cm >> j) & 1]
            p = Psi(2, Wb2, R, C)
            psi2[(rm, cm)] = p
            cp, cp0, cp1 = dp2[(rm, cm)]
            assert p <= cp0, f"Psi > C^P_0 at W_2 ({rm},{cm}): {p} > {cp0}"
            # Leaf base cases (Lemma 6)
            vals = {W2[r][c] for r in R for c in C}
            if vals == {0}:
                assert p == 1
            elif vals == {1}:
                assert p == 0

    for rm in range(1, 64):
        for cm in range(1, 64):
            p = psi2[(rm, cm)]
            s = (rm - 1) & rm
            while s > 0:
                assert psi2[(s, cm)] + psi2[(rm ^ s, cm)] >= p
                s = (s - 1) & rm
            s = (cm - 1) & cm
            while s > 0:
                assert psi2[(rm, s)] + psi2[(rm, cm ^ s)] >= p
                s = (s - 1) & cm

    # 6. Exhaustive Alice root splits of W_3 (all 255 nontrivial splits) + Cases 1,2,3a,3b,3c
    W3 = build_W(3)
    Wb3 = complement(W3)
    full9 = list(range(9))
    assert Psi(3, Wb3, full9, full9) == 9
    for mask in range(1, 1 << 8):
        R1 = [i for i in range(9) if (mask >> i) & 1]
        R2 = [i for i in range(9) if not ((mask >> i) & 1)]
        assert Psi(3, Wb3, R1, full9) + Psi(3, Wb3, R2, full9) >= 9

    # Explicit stress tests covering Cases 1, 2, 3a, 3b, 3c on m = 3, 4, 5, 6
    rng = random.Random(20261128)
    for m in (3, 4, 5, 6):
        Wm = build_W(m)
        Wbm = complement(Wm)
        all_rc = list(range(3 * m))
        # Explicit Subcases 3a, 3b, 3c (all blocks split in the same direction, k1=k2=0)
        for pair_side in ([0], [1], [2]):
            # All indices choose the same 1-element side
            R1 = [tp * m + i for i in range(m) for tp in pair_side]
            R2 = [r for r in all_rc if r not in set(R1)]
            assert Psi(m, Wbm, R1, all_rc) + Psi(m, Wbm, R2, all_rc) >= 3 * m
            # Half choose 1-element side, half choose 2-element complement (same direction!)
            R1_mix = []
            for i in range(m):
                if i % 2 == 0:
                    R1_mix.extend(tp * m + i for tp in pair_side)
                else:
                    R1_mix.extend(tp * m + i for tp in (0, 1, 2) if tp not in pair_side)
            R2_mix = [r for r in all_rc if r not in set(R1_mix)]
            assert Psi(m, Wbm, R1_mix, all_rc) + Psi(m, Wbm, R2_mix, all_rc) >= 3 * m

        # Seeded random submatrices with k >= 2 across Cases 1, 2, 3
        for _ in range(120):
            k = rng.randint(2, m)
            K = rng.sample(range(m), k)
            R_set = set()
            C_set = set()
            for i in K:
                R_set.update([i, m + i, 2 * m + i])
                C_set.update([i, m + i, 2 * m + i])
            for x in range(3 * m):
                if rng.randint(0, 2) == 0:
                    R_set.add(x)
                if rng.randint(0, 2) == 0:
                    C_set.add(x)
            R = sorted(R_set)
            C = sorted(C_set)
            R1 = [r for r in R if rng.randint(0, 1) == 0]
            if not R1 or len(R1) == len(R):
                R1 = R[: len(R) // 2]
            R2 = [r for r in R if r not in set(R1)]
            assert Psi(m, Wbm, R1, C) + Psi(m, Wbm, R2, C) >= Psi(m, Wbm, R, C)

    print("PASS")


if __name__ == "__main__":
    try:
        verify_all()
    except AssertionError as exc:
        print(f"FAIL: {exc}")
        sys.exit(1)
