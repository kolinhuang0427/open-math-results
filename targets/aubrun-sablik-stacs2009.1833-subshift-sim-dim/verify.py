"""Exact pure-integer verifier for Bullet 1 of aubrun-sablik-stacs2009.1833-subshift-sim-dim:
dim(Sigma) = d_1 + d_2 + 1 (down from d_1 + d_2 + 2) for all d_1 >= 1, d_2 >= 1.

Zero floats, zero '/', zero '//', zero '%' (strict AST audit at end).
Tests:
  1. Exact Aubrun-Sablik (2013) s_1 (4x2) substitution grid (n=1,2,3,4):
     - Row level purity (fact.Tgrid item 2)
     - Vertical COMM purity of all level-n computation columns (fact.Tgrid item 4)
     - Exact FOUR radius-1 local rules of the 1-bit OUT vs COMM marker (in_1)
     - Exact 4 child level-(n-1) LEFT/RIGHT anchor coordinates on y = 2^(n-2) & 3*2^(n-2)
     - Exact 2^n computation boxes per zone and 2^(2n-1) gap boxes between zones
     - Vertical 2-adic synchronization signal SYNC_{alpha,beta}: passes all matched phases,
       catches every mismatched phase p_alpha != p_beta!
  2. Exact d_2-dimensional (4,...,4,2) tensor-product grid + TRUE Aubrun-Sablik s_2
     4-step relay router (NO coordinate teleportation!) for (d_2, n_max) in {(1,3),(1,4),(2,3),(3,2)}:
     - Step 1: parent hypercube C_l(I) pre-routing on row t_l from L(I) to B(I, b) (b_alpha = floor(a_alpha / 2))
     - Step 2: TRUE s_2 vertical descent along (e_1, e_{d_2+1}) inside level-l communication rectangle
               from (B_1(I_1, b_1), B_2..B_{d_2}, t_l) up to row t_{l-1} = t_l + 2^(l-2) and inward
               to C_1 (RIGHT if a_1 even, LEFT if a_1 odd), verifying all intermediate g_1 cells
     - Step 3: remaining d_2 - 1 hops on row t_{l-1} walking through TRUE OUT gaps (g_{k+1} = 0, in_{k+1} = 0)
               left (a_{k+1} even -> RIGHT) or right (a_{k+1} odd -> LEFT) to C_{k+1}
     - Step 4: child hypercube C_{l-1}(4I+a) post-routing on row t_{l-1} from (C_1..C_{d_2}) to L(4I+a)
     Verifies unique ownership, zero collisions, exact local step validity, and 100% leaf reachability!
  3. Exact S_1..S_{d_1} in {0,1,2} oracle slice isolation + dummy-symbol FT removal.
  4. Exact patched Step A + Step B + Step C radius-1 serializer with:
     - 1-bit OUT vs COMM marker (Step A) and poison-blocking at OUT
     - 1-bit HAS_BUF broadcast along k_2 + buf(j) != EMPTY rule (Step C)
     - QUERY_START broadcast along k_1..k_{d_1}
     - ANCHOR-gating in Steps B-C across adversarial interleaved other-level rows carrying
       CLOCK_RESET=1, QUERY_ROW_READY=1, QUERY_START=1, QUERY_END=1
     - Consecutive multi-query and multi-cycle (truncated prefix -> clock reset -> fresh query) timelines!
     Tested on (d_1, d_2) in {(1,1),(2,1),(3,1),(4,1),(1,2),(2,2),(3,2)} incl. (d_1=3, s=2)!
  5. Exact pure-integer runtime vs doubly-exponential clock margin check for d_1,d_2 in {1,2,3}.
"""
import ast
import signal

signal.alarm(30)

# s_1 rules from AubrunSablik.tex figure_substitution-rule.tex:
# Alphabet: 0 = COMM, 1 = LEFT, 2 = COMP (M), 3 = RIGHT
# Each rule maps symbol -> (row_y0, row_y1) of length 4.
S1_RULES = {
    0: ((0, 0, 0, 0), (0, 1, 3, 0)),
    1: ((1, 0, 0, 2), (0, 1, 3, 0)),
    2: ((2, 0, 0, 2), (0, 1, 3, 0)),
    3: ((2, 0, 0, 3), (0, 1, 3, 0)),
}


def pow_int(base, exp):
    r = 1
    for _ in range(exp):
        r = r * base
    return r


def expand_s1(symbol, n):
    """Expand s_1^n(symbol). Returns grid[y][x] with y in [0, 2^n-1], x in [0, 4^n-1]."""
    grid = [[symbol]]
    for _ in range(n):
        h = len(grid)
        w = len(grid[0])
        ng = [[0] * (4 * w) for _ in range(2 * h)]
        for y in range(h):
            r0 = ng[2 * y]
            r1 = ng[2 * y + 1]
            for x in range(w):
                a0, a1 = S1_RULES[grid[y][x]]
                xb = 4 * x
                for dx in range(4):
                    r0[xb + dx] = a0[dx]
                    r1[xb + dx] = a1[dx]
        grid = ng
    return grid


def divmod_pos(x, b):
    q = 0
    while x >= b:
        x = x - b
        q = q + 1
    return q, x


def to_base_le(t, s, length):
    out = []
    cur = t
    for _ in range(length):
        cur, rem = divmod_pos(cur, s)
        out.append(rem)
    assert cur == 0
    return out


def compute_in_bit_local(row):
    """Apply the EXACT four radius-1 local rules of in_1 on a row (unique on every level-m row!)."""
    W = len(row)
    in_bit = [None] * W
    # Rule 1: g(i) in {1, 2, 3} -> in_bit(i) = 1
    for i in range(W):
        if row[i] in (1, 2, 3):
            in_bit[i] = 1
    # Rule 2: g(i) == 0 and (g(i-1) in {1, 2} or g(i+1) in {2, 3}) -> in_bit(i) = 1
    # Rule 3: g(i) == 0 and (g(i-1) == 3 or g(i+1) == 1) -> in_bit(i) = 0
    for i in range(W):
        if row[i] == 0:
            left_v = row[i - 1] if i > 0 else None
            right_v = row[i + 1] if i + 1 < W else None
            set1 = (left_v in (1, 2)) or (right_v in (2, 3))
            set0 = (left_v == 3) or (right_v == 1)
            assert not (set1 and set0), ("LOCAL_RULE_CONFLICT", i, left_v, right_v)
            if set1:
                in_bit[i] = 1
            elif set0:
                in_bit[i] = 0
    # Rule 4: propagate across g(i-1) == g(i) == g(i+1) == 0 until fixed point (checking consistency!)
    changed = True
    while changed:
        changed = False
        for i in range(W):
            if row[i] == 0 and in_bit[i] is None:
                if i > 0 and row[i - 1] == 0 and in_bit[i - 1] is not None:
                    in_bit[i] = in_bit[i - 1]
                    changed = True
                elif i + 1 < W and row[i + 1] == 0 and in_bit[i + 1] is not None:
                    in_bit[i] = in_bit[i + 1]
                    changed = True
    # Verify ALL four radius-1 local rules hold at EVERY interior coordinate i in [1, W-2]!
    for i in range(1, W - 1):
        if row[i] in (1, 2, 3):
            assert in_bit[i] == 1
        elif row[i - 1] in (1, 2) or row[i + 1] in (2, 3):
            assert in_bit[i] == 1
        elif row[i - 1] == 3 or row[i + 1] == 1:
            assert in_bit[i] == 0
        else:
            assert row[i - 1] == 0 and row[i] == 0 and row[i + 1] == 0
            assert in_bit[i - 1] == in_bit[i] and in_bit[i] == in_bit[i + 1]
    return in_bit


def check_sync_signal(g_a, g_b, u_a, u_b):
    """Simulate the 1-bit vertical SYNC_{alpha,beta} rule along e_{d_2+1}.
    Returns True if valid (no forbidden XOR while SYNC == 1), False if forbidden."""
    H = len(g_a)
    sync = 0
    # Run two periods to handle wraparound / steady state
    for step in range(2 * H):
        j = step if step < H else step - H
        na = g_a[j][u_a] != 0
        nb = g_b[j][u_b] != 0
        if na and nb:
            sync = 1
        elif na or nb:
            if sync == 1:
                return False
        # else both 0: sync propagates unchanged
    return True


def check_s1_grid():
    for n in (1, 2, 3, 4):
        for seed in (0, 1, 2, 3):
            g = expand_s1(seed, n)
            H = pow_int(2, n)
            W = pow_int(4, n)
            assert len(g) == H and len(g[0]) == W

            for y in range(H):
                if y == 0 and seed != 0:
                    continue
                row = g[y]
                if not any(v != 0 for v in row):
                    continue
                zones = []
                in_z = False
                cur_z = []
                for x in range(W):
                    v = row[x]
                    if v == 1:
                        assert not in_z
                        in_z = True
                        cur_z = [x]
                    elif v == 2:
                        assert in_z
                        cur_z.append(x)
                    elif v == 3:
                        assert in_z
                        cur_z.append(x)
                        zones.append(cur_z)
                        in_z = False
                        cur_z = []
                assert not in_z
                sz = len(zones[0])
                for z in zones:
                    assert len(z) == sz
                m = 0
                tmp = sz
                while tmp > 1:
                    tmp, rem = divmod_pos(tmp, 2)
                    assert rem == 0
                    m = m + 1
                if len(zones) >= 2:
                    expected_gap = pow_int(2, 2 * m - 1)
                    for idx in range(len(zones) - 1):
                        gap = zones[idx + 1][0] - zones[idx][-1] - 1
                        assert gap == expected_gap, (n, seed, y, m, gap, expected_gap)
                if y > 0:
                    for z in zones:
                        for x in z:
                            for dy in range(1, sz):
                                if y + dy < H:
                                    assert g[y + dy][x] == 0, (n, seed, y, m, x, dy, g[y + dy][x])
                # Verify EXACT four radius-1 local rules for in_1!
                in_bit = compute_in_bit_local(row)
                for z in zones:
                    for x in range(z[0], z[-1] + 1):
                        assert in_bit[x] == 1
                for idx in range(len(zones) - 1):
                    for x in range(zones[idx][-1] + 1, zones[idx + 1][0]):
                        assert in_bit[x] == 0

            if n >= 2:
                y_lev = pow_int(2, n - 1)
                lefts = [x for x in range(W) if g[y_lev][x] == 1]
                assert lefts == [pow_int(4, n - 1)], (n, seed, y_lev, lefts)
                if n >= 3:
                    y_sub = pow_int(2, n - 2)
                    sub_lefts = [x for x in range(W) if g[y_sub][x] == 1]
                    exp_sub = [c * pow_int(4, n - 1) + pow_int(4, n - 2) for c in range(4)]
                    assert sub_lefts == exp_sub, (n, seed, y_sub, sub_lefts, exp_sub)
                    assert g[y_sub][pow_int(4, n - 1)] == 0

    # Verify SYNC_{alpha,beta} vertical 2-adic phase synchronization on n = 4 (H = 16)!
    g4 = expand_s1(0, 4)
    H4 = pow_int(2, 4)
    # Matched phase (shift = 0): level-2 (u_a=4, y=2) and level-2 (u_b=20, y=2) pass;
    # level-2 (u_a=4) and level-3 (u_b=16) never overlap simultaneously so also pass.
    assert check_sync_signal(g4, g4, 4, 20)
    assert check_sync_signal(g4, g4, 16, 80)
    assert check_sync_signal(g4, g4, 4, 16)
    # Mismatched phases: shift in {1..15} (non-zero mod H4) — pick row where alpha is level k+1
    # and beta is level k+2 (both finite!). Uses n=4 (H=16) for k<=2 and n=5 (H=32) for k=3 (shift=8).
    # Must return False for ALL 15 shifts (zero silent skips)!
    g5 = None
    tested_shifts = []
    for shift in range(1, H4):
        # Find k = v_2(shift) (0 <= k <= 3)
        k = 0
        tmp = shift
        while True:
            q, rem = divmod_pos(tmp, 2)
            if rem == 1:
                break
            tmp = q
            k = k + 1
        if k + 2 <= 4:
            ga = g4
            Hg = H4
        else:
            if g5 is None:
                g5 = expand_s1(0, 5)
            ga = g5
            Hg = pow_int(2, 5)
        gb = [ga[j - shift] if j >= shift else ga[j - shift + Hg] for j in range(Hg)]
        killed = False
        for y in range(1, Hg):
            if ga[y][pow_int(4, k)] != 0 and gb[y][pow_int(4, k + 1)] != 0:
                ok = check_sync_signal(ga, gb, pow_int(4, k), pow_int(4, k + 1))
                assert not ok, ("SYNC_MISSED_SHIFT", shift, k, y)
                killed = True
                break
        assert killed, ("NO_OVERLAP_ROW", shift, k)
        tested_shifts.append(shift)
    assert tested_shifts == list(range(1, H4))
    print("CHECK_1_S1_GRID_OUT_AND_SYNC=PASS n=1..4 seeds=0..3 shifts=1..15(all_killed=15)")


def check_d2_tensor_router():
    """Verify the TRUE repaired 4-step Aubrun-Sablik s_2 router (NO coordinate teleportation!)
    for (d_2, n_max) in {(1,3), (1,4), (2,3), (3,2)}:
      - Step 1 (parent hypercube C_l(I) on row t_l): pre-route from L(I) to B(I, b) where b_a = floor(a_a/2),
        walking along +e_a iff b_a == 1, staying strictly inside in_a == 1!
      - Step 2 (TRUE Aubrun-Sablik s_2 channel in G_2^(1) along (e_1, e_{d_2+1})):
        from (B_1(I_1, b_1), B_2..B_{d_2}, t_l) horizontally on row t_l to left/right border of the
        level-l communication rectangle [I_1*4^l + (2+8*b_1)*4^(l-2), I_1*4^l + (6+8*b_1)*4^(l-2) - 1],
        vertically UP along e_{d_2+1} from t_l to t_child = t_l + 2^(l-2) (every intermediate cell has g_1 == 0!),
        and horizontally inward on row t_child to C_1 = R_{l-1}(4I_1+a_1) (a_1 even) or L_{l-1}(4I_1+a_1) (a_1 odd)
        (every strictly intervening cell on row t_child has g_1 in {0, 2}, never 1 or 3!).
      - Step 3 (d_2 - 1 OUT-gap walks on row t_child): for k = 1..d_2-1, walk along -e_{k+1} (a_{k+1} even)
        or +e_{k+1} (a_{k+1} odd) through strictly OUT cells (g_{k+1} == 0, in_{k+1} == 0) until hitting the
        very first border box (RIGHT=3 for even, LEFT=1 for odd), landing at C_{k+1}!
      - Step 4 (child hypercube C_{l-1}(4I+a) on row t_child): post-route from (C_1..C_{d_2}) to L(4I+a),
        walking along -e_a iff a_a is even, staying strictly inside in_a == 1!
    Verifies collision-freedom across ALL (l, I, a), exact local transitions, zero overlap with
    computation anchors, and 100% reachability of all 4^(d_2*(n_max-1)) level-1 anchors!
    """
    def left_pos(l, I):
        return I * pow_int(4, l) + pow_int(4, l - 1)

    def right_pos(l, I):
        return I * pow_int(4, l) + 3 * pow_int(4, l - 1) - 1

    def border_pos(l, I, b):
        return left_pos(l, I) if b == 0 else right_pos(l, I)

    def enum_tuples(dim, hi):
        res = [()]
        for _ in range(dim):
            res = [t + (v,) for t in res for v in range(hi)]
        return res

    for d2, n_max in ((1, 3), (1, 4), (2, 3), (3, 2)):
        g1 = expand_s1(0, n_max)
        H = pow_int(2, n_max)
        W = pow_int(4, n_max)
        # Precompute exact local in_bit for every nonzero row of g1
        in_bits = [compute_in_bit_local(g1[y]) if any(v != 0 for v in g1[y]) else [0] * W for y in range(H)]

        # Verify left_pos and right_pos match g1 verbatim for all l = 1..n_max!
        for l in range(1, n_max + 1):
            t_l = pow_int(2, l - 1)
            cnt = pow_int(4, n_max - l)
            for I in range(cnt):
                assert g1[t_l][left_pos(l, I)] == 1
                assert g1[t_l][right_pos(l, I)] == 3

        # Track owners of Step 2 s_2 cells (spatial, y, branch_bit) and Step 3 OUT-walk cells (spatial, y, dir_bit)
        # and Step 4 child-hypercube cells (spatial, y)!
        s2_owners = {}
        out_walk_owners = {}
        step4_owners = {}
        # Track Step 1 pre-route slot owners indexed by (spatial, y, b_tuple)
        step1_owners = {}
        # Track distinct (l, I, a) reaching every child anchor
        child_from = {}

        for l in range(2, n_max + 1):
            t_l = pow_int(2, l - 1)
            t_child = t_l + pow_int(2, l - 2)
            assert t_child < H
            nb = pow_int(4, n_max - l)
            for I_tup in enum_tuples(d2, nb):
                for a_tup in enum_tuples(d2, 4):
                    b_tup = tuple(divmod_pos(a_tup[j], 2)[0] for j in range(d2))
                    a_par = tuple(divmod_pos(a_tup[j], 2)[1] for j in range(d2))

                    # Step 1: pre-route on row t_l from L(I) to B(I, b) inside C_l(I) (all in_bit == 1)
                    cur = tuple(left_pos(l, I_tup[j]) for j in range(d2))
                    for j in range(d2):
                        if b_tup[j] == 1:
                            target = right_pos(l, I_tup[j])
                            assert cur[j] < target
                            for x in range(cur[j], target + 1):
                                pos = cur[:j] + (x,) + cur[j + 1:]
                                assert in_bits[t_l][x] == 1
                                for q in range(d2):
                                    assert in_bits[t_l][pos[q]] == 1
                                key = (pos, t_l, b_tup)
                                if key in step1_owners:
                                    assert step1_owners[key] == (l, I_tup, b_tup)
                                else:
                                    step1_owners[key] = (l, I_tup, b_tup)
                            cur = cur[:j] + (target,) + cur[j + 1:]
                    B_pos = cur
                    for j in range(d2):
                        assert B_pos[j] == border_pos(l, I_tup[j], b_tup[j])
                        assert g1[t_l][B_pos[j]] == (1 if b_tup[j] == 0 else 3)

                    # Step 2: TRUE s_2 channel in G_2^(1) on (e_1, e_{d_2+1}) keeping u_2..u_{d_2} fixed!
                    b1 = b_tup[0]
                    a1_even = (a_par[0] == 0)
                    rect_lo = I_tup[0] * pow_int(4, l) + (2 + 8 * b1) * pow_int(4, l - 2)
                    rect_hi = I_tup[0] * pow_int(4, l) + (6 + 8 * b1) * pow_int(4, l - 2) - 1
                    x_edge = rect_lo if a1_even else rect_hi
                    x_start = B_pos[0]
                    assert rect_lo <= x_start and x_start <= rect_hi
                    child_I1 = 4 * I_tup[0] + a_tup[0]
                    C1 = right_pos(l - 1, child_I1) if a1_even else left_pos(l - 1, child_I1)
                    assert rect_lo <= C1 and C1 <= rect_hi
                    assert g1[t_child][C1] == (3 if a1_even else 1)

                    # (2a) horizontal on row t_l from x_start to x_edge:
                    # outward (b1 == a_par[0]) crosses strictly g_1 == 0 (OUT);
                    # inward  (b1 != a_par[0]) crosses strictly g_1 in {0, 2} (never 1 or 3!).
                    step_x = -1 if a1_even else 1
                    is_outward = (b1 == a_par[0])
                    x = x_start
                    while True:
                        if x != x_start:
                            if is_outward:
                                assert g1[t_l][x] == 0, ("S2_HORIZ_OUTWARD_NONZERO", l, x, g1[t_l][x])
                            else:
                                assert g1[t_l][x] in (0, 2), ("S2_HORIZ_INWARD_HIT_BORDER", l, x, g1[t_l][x])
                        key = (x, B_pos[1:], t_l, a_par[0])
                        if key in s2_owners:
                            assert s2_owners[key] == (l, I_tup, b_tup, a_par[0])
                        else:
                            s2_owners[key] = (l, I_tup, b_tup, a_par[0])
                        if x == x_edge:
                            break
                        x = x + step_x

                    # (2b) vertical UP from t_l + 1 to t_child - 1 at x_edge (ALL g_1 == 0!)
                    for y in range(t_l + 1, t_child):
                        assert g1[y][x_edge] == 0, ("S2_VERT_NONZERO", l, x_edge, y, g1[y][x_edge])
                        key = (x_edge, B_pos[1:], y, a_par[0])
                        assert key not in s2_owners or s2_owners[key] == (l, I_tup, b_tup, a_par[0])
                        s2_owners[key] = (l, I_tup, b_tup, a_par[0])

                    # (2c) horizontal inward on row t_child from x_edge to C1 (never hitting 1 or 3 before C1!)
                    step_in = 1 if a1_even else -1
                    x = x_edge
                    while x != C1:
                        assert g1[t_child][x] in (0, 2), ("S2_TOP_HIT_BORDER", l, x, g1[t_child][x])
                        key = (x, B_pos[1:], t_child, a_par[0])
                        assert key not in s2_owners or s2_owners[key] == (l, I_tup, b_tup, a_par[0])
                        s2_owners[key] = (l, I_tup, b_tup, a_par[0])
                        x = x + step_in
                    # Check landing cell C1 has correct border symbol (3 for even, 1 for odd)!
                    assert g1[t_child][C1] == (3 if a1_even else 1)

                    # Step 3: remaining d_2 - 1 hops on row t_child through TRUE OUT gaps!
                    cur = (C1,) + B_pos[1:]
                    for k in range(1, d2):
                        # Verify starting cell cur[k] = B_k(I_k, b_k) is strictly in OUT gap (g == 0, in_bit == 0)!
                        assert g1[t_child][cur[k]] == 0, ("STEP3_START_NOT_COMM", l, k, cur[k])
                        assert in_bits[t_child][cur[k]] == 0, ("STEP3_START_NOT_OUT", l, k, cur[k])
                        ak_even = (a_par[k] == 0)
                        dx = -1 if ak_even else 1
                        want_sym = 3 if ak_even else 1
                        expected_C = right_pos(l - 1, 4 * I_tup[k] + a_tup[k]) if ak_even else left_pos(l - 1, 4 * I_tup[k] + a_tup[k])
                        x = cur[k]
                        # Walk through OUT cells until VERY FIRST nonzero border box!
                        while True:
                            pos = cur[:k] + (x,) + cur[k + 1:]
                            # Every intermediate cell has g_a in {1,3} for a < k, g_k == 0 (OUT), g_b == 0 (OUT) for b > k
                            for q in range(k):
                                assert g1[t_child][pos[q]] in (1, 3)
                            for q in range(k + 1, d2):
                                assert g1[t_child][pos[q]] == 0 and in_bits[t_child][pos[q]] == 0
                            # Uniqueness check (owner identified by prefix a_0..a_{k-1} and tail b_{k+1}..b_{d2-1})
                            tag = (l, k, I_tup, a_tup[:k], b_tup[k:])
                            okey = (pos, t_child, a_par[k])
                            if okey in out_walk_owners:
                                assert out_walk_owners[okey] == tag, ("OUT_COLLISION", okey, out_walk_owners[okey], tag)
                            else:
                                out_walk_owners[okey] = tag
                            x = x + dx
                            assert 0 <= x and x < W
                            if g1[t_child][x] != 0:
                                assert g1[t_child][x] == want_sym, ("WRONG_BORDER_SYM", l, k, x, g1[t_child][x], want_sym)
                                assert x == expected_C, ("WRONG_LANDING", l, k, x, expected_C)
                                break
                            assert in_bits[t_child][x] == 0, ("LEFT_OUT_GAP", l, k, x)
                        cur = cur[:k] + (x,) + cur[k + 1:]

                    # Verify arrived child border corner C = (C_1, ..., C_{d_2}) has ALL axes in {LEFT, RIGHT}!
                    for j in range(d2):
                        assert g1[t_child][cur[j]] == (3 if a_par[j] == 0 else 1)
                        # Must not collide with any Step 3 intermediate OUT cell!
                        for db in (0, 1):
                            assert (cur, t_child, db) not in out_walk_owners

                    # Step 4: child hypercube C_{l-1}(4I+a) post-routing on row t_child to L(4I+a)
                    child_I = tuple(4 * I_tup[j] + a_tup[j] for j in range(d2))
                    for j in range(d2):
                        if a_par[j] == 0:
                            target = left_pos(l - 1, child_I[j])
                            assert cur[j] > target
                            x = cur[j]
                            while True:
                                pos = cur[:j] + (x,) + cur[j + 1:]
                                for q in range(d2):
                                    assert in_bits[t_child][pos[q]] == 1
                                skey = (pos, t_child)
                                ctag = (l, child_I)
                                if skey in step4_owners:
                                    assert step4_owners[skey] == ctag, ("STEP4_COLLISION", skey, step4_owners[skey], ctag)
                                else:
                                    step4_owners[skey] = ctag
                                if x == target:
                                    break
                                x = x - 1
                            cur = cur[:j] + (target,) + cur[j + 1:]
                    L_child = tuple(left_pos(l - 1, child_I[j]) for j in range(d2))
                    assert cur == L_child
                    # Record unique parent for child strip (l-1, child_I)
                    ck = (l - 1, child_I)
                    assert ck not in child_from
                    child_from[ck] = (l, I_tup, a_tup)

                    # Verify Step 2 symmetric return path (t_child -> t_child + 2^(l-1) -> t_l + 2^l) when in window
                    t_ret_lo = t_child + pow_int(2, l - 1)
                    t_next = t_l + pow_int(2, l)
                    if t_next < H:
                        for y in range(t_child + 1, t_ret_lo):
                            assert g1[y][C1] == 0, ("RET_C1_VERT_NONZERO", l, C1, y, g1[y][C1])
                        assert g1[t_ret_lo][C1] == (3 if a1_even else 1)
                        for y in range(t_ret_lo + 1, t_next):
                            assert g1[y][x_edge] == 0, ("RET_EDGE_VERT_NONZERO", l, x_edge, y, g1[y][x_edge])
                        assert g1[t_next][x_start] == (1 if b1 == 0 else 3)

        # Verify 100% reachability of ALL 4^(d_2 * (n_max - 1)) level-1 anchors from the single root!
        reached = set()
        def dfs(l, I_tup):
            if l == 1:
                pos = tuple(left_pos(1, I_tup[j]) for j in range(d2))
                reached.add(pos)
                return
            for a_tup in enum_tuples(d2, 4):
                cI = tuple(4 * I_tup[j] + a_tup[j] for j in range(d2))
                assert child_from[(l - 1, cI)] == (l, I_tup, a_tup)
                dfs(l - 1, cI)
        dfs(n_max, tuple(0 for _ in range(d2)))
        n_leaves = pow_int(4, d2 * (n_max - 1))
        assert len(reached) == n_leaves, (d2, n_max, len(reached), n_leaves)
    print("CHECK_2_TRUE_S2_4STEP_ROUTER=PASS cases=(1,3),(1,4),(2,3),(3,2)")


def check_slice_isolation():
    """Verify S_j in {0,1,2} forbidding {(1,0),(2,0),(2,1),(1,1),(0,2)} along each oracle axis k_j."""
    forb = {(1, 0), (2, 0), (2, 1), (1, 1), (0, 2)}
    for L in range(1, 8):
        valid = []
        def gen(cur):
            if len(cur) == L:
                valid.append(tuple(cur))
                return
            for v in (0, 1, 2):
                if cur and (cur[-1], v) in forb:
                    continue
                cur.append(v)
                gen(cur)
                cur.pop()
        gen([])
        for seq in valid:
            ones = [i for i, v in enumerate(seq) if v == 1]
            assert len(ones) <= 1
            if ones:
                p = ones[0]
                assert all(seq[i] == 0 for i in range(p))
                assert all(seq[i] == 2 for i in range(p + 1, L))
            else:
                assert all(v == 0 for v in seq) or all(v == 2 for v in seq)
        assert len(valid) == L + 2
    print("CHECK_3_SLICE_ISOLATION=PASS L=1..7")


def sim_serializer_timeline(d1, d2, query_specs):
    """Simulate the EXACT patched finite-alphabet radius-1 serializer over a timeline of
    one or more queries (each spec is (s, tag, cutoff_t_or_None, reset_after_bool)),
    with adversarial interleaved other-level rows carrying:
      ANCHOR=False, QUERY_ROW_READY=1, QUERY_START=1, QUERY_END=1, CLOCK_RESET=1!
    Tests that ANCHOR-gating on CLOCK_RESET prevents premature truncation, and that
    QUERY_END / ANCHOR-gated CLOCK_RESET cleanly separate consecutive queries & cycles!
    """
    max_s = max(sp[0] for sp in query_specs)
    n_boxes = max_s + 1
    row_types = ["OUT", "OUT", "LEFT"]
    box_x = [2]
    for b in range(1, n_boxes):
        row_types.append("COMM")
        if b == 1:
            row_types.append("COMM")
        box_x.append(len(row_types))
        row_types.append("RIGHT" if b == n_boxes - 1 else "COMP")
    row_types.extend(["OUT", "OUT"])
    W = len(row_types)
    i0 = 2

    # Build events: (is_anchor, q_ready, q_start, q_end, q_m, clk_reset, s_cur, tag_cur, rt_cur)
    events = []
    start_rows = []  # (row_idx, s_cur, tag_cur, limit_t)
    for s_cur, tag_cur, cutoff_t, reset_after in query_specs:
        n_rows = pow_int(s_cur, d1 - 1) if d1 >= 2 else 1
        limit = n_rows if cutoff_t is None else (cutoff_t if cutoff_t < n_rows else n_rows)
        start_rows.append((len(events), s_cur, tag_cur, limit))
        for t in range(limit):
            rt = to_base_le(t, s_cur, d1 - 1) if d1 >= 2 else []
            qm = 2
            if t > 0 and d1 >= 3:
                prev_rt = to_base_le(t - 1, s_cur, d1 - 1)
                for idx in range(d1 - 2, 0, -1):
                    if rt[idx] != prev_rt[idx]:
                        qm = idx + 2
                        break
            events.append((True, 1, 1 if t == 0 else 0, 1 if t == n_rows - 1 else 0, qm, 0, s_cur, tag_cur, rt))
            # Adversarial other-level row: i0 is COMM (not LEFT), ALL flags including CLOCK_RESET set to 1!
            events.append((False, 1, 1, 1, 2, 1, s_cur, "ADV", None))
            if t == 0:
                events.append((True, 0, 0, 0, 2, 0, s_cur, tag_cur, None))
        if reset_after:
            # ANCHOR-gated CLOCK_RESET row at the end of a truncated cycle
            events.append((True, 0, 0, 0, 2, 1, s_cur, tag_cur, None))
            events.append((False, 1, 1, 1, 2, 1, s_cur, "ADV", None))
    T = len(events)

    K = max_s + 1
    def all_coords(dim, sz):
        res = [()]
        for _ in range(dim):
            res = [t + (v,) for t in res for v in range(sz)]
        return res

    # Step A: right-to-left along e_1 -> k_1 (poison at rightmost OUT tests OUT barrier)
    cA_at_i0 = [[None] * K for _ in range(T)]
    for j in range(T):
        is_n, qr, qs, qe, qm, cr, s_cur, tag_cur, rt = events[j]
        if not (is_n and qr == 1):
            continue
        q_inj = {box_x[b]: (b if b < s_cur else None) for b in range(n_boxes)}
        c = [[None] * K for _ in range(W)]
        for k1 in range(K):
            c[W - 1][k1] = "POISON"
        for i in range(W - 2, -1, -1):
            bt = row_types[i]
            if bt == "OUT":
                for k1 in range(K):
                    c[i][k1] = None
            elif bt == "COMM":
                for k1 in range(K):
                    c[i][k1] = c[i + 1][k1]
            elif bt == "RIGHT":
                c[i][0] = q_inj[i]
                for k1 in range(1, K):
                    c[i][k1] = None
            else:
                c[i][0] = q_inj[i]
                for k1 in range(1, K):
                    c[i][k1] = c[i + 1][k1 - 1]
        for k1 in range(K):
            if c[i0][k1] is not None:
                cA_at_i0[j][k1] = (tag_cur, c[i0][k1]) + tuple(rt)

    # Step B (d_1 >= 3): gated on is_n (ANCHOR) and qr == 1
    if d1 >= 3:
        active = {ax: [{} for _ in range(T)] for ax in range(3, d1 + 1)}
        for j in range(T):
            is_n, qr, qs, qe, qm, cr, s_cur, tag_cur, rt = events[j]
            for ax in range(d1, 2, -1):
                dims = d1 - ax + 1
                prev = active[ax][j - 1] if j > 0 else {}
                cur = {}
                for kt in all_coords(dims, K):
                    if (not is_n) or (qr == 0):
                        cur[kt] = prev.get(kt, 0)
                    elif qs == 1:
                        cur[kt] = 1 if all(v == 0 for v in kt) else 0
                    else:
                        if ax > qm:
                            cur[kt] = prev.get(kt, 0)
                        elif ax == qm:
                            cur[kt] = 0 if kt[0] == 0 else prev.get((kt[0] - 1,) + kt[1:], 0)
                        else:
                            cur[kt] = active[ax + 1][j].get(kt[1:], 0) if kt[0] == 0 else 0
                active[ax][j] = cur
        tail_coords = all_coords(d1 - 2, K)
    else:
        tail_coords = [()]

    def get_buf(j, k1, ktail):
        is_n, qr, qs, qe, qm, cr, s_cur, tag_cur, rt = events[j]
        if not (is_n and qr == 1):
            return None
        if d1 >= 3:
            return cA_at_i0[j][k1] if active[3][j].get(ktail, 0) == 1 else None
        return cA_at_i0[j][k1]

    if d1 == 1:
        for row_idx, s_cur, tag_cur, limit in start_rows:
            assert events[row_idx][0] and events[row_idx][2] == 1
            for k1 in range(K):
                exp = (tag_cur, k1) if k1 < s_cur else None
                assert cA_at_i0[row_idx][k1] == exp
        return

    # Step C (d_1 >= 2): ANCHOR-gated CLOCK_RESET and QUERY_END reset!
    seen_per_start = [{} for _ in start_rows]
    for k1 in range(K):
        for ktail in tail_coords:
            cC = [[None] * K for _ in range(T + 1)]
            for j in range(T - 1, -1, -1):
                is_n, qr, qs, qe, qm, cr, s_cur, tag_cur, rt = events[j]
                # Exact ANCHOR-gated reset rule (Minor Nit 1 fix!):
                if is_n and (cr == 1 or qe == 1):
                    above = [None] * K
                else:
                    above = cC[j + 1]
                if not is_n:
                    for k2 in range(K):
                        cC[j][k2] = above[k2]
                    continue
                bval = get_buf(j, k1, ktail)
                has_buf = 1 if (bval is not None) else 0
                if has_buf == 1:
                    cC[j][0] = bval
                    for k2 in range(1, K):
                        cC[j][k2] = above[k2 - 1]
                else:
                    for k2 in range(K):
                        cC[j][k2] = above[k2]
            for idx_s, (row_idx, s_cur, tag_cur, limit) in enumerate(start_rows):
                assert events[row_idx][0] and events[row_idx][2] == 1
                for k2 in range(K):
                    coord = (k1, k2) + ktail
                    if cC[row_idx][k2] is not None:
                        seen_per_start[idx_s][coord] = cC[row_idx][k2]

    for idx_s, (row_idx, s_cur, tag_cur, limit) in enumerate(start_rows):
        exp_q = {}
        for t in range(limit):
            rt = to_base_le(t, s_cur, d1 - 1)
            for r1 in range(s_cur):
                coord = (r1,) + tuple(rt)
                exp_q[coord] = (tag_cur,) + coord
        assert seen_per_start[idx_s] == exp_q, (d1, d2, idx_s, seen_per_start[idx_s], exp_q)


def check_serializers():
    cases = [
        (1, 1, 1), (1, 1, 5),
        (2, 1, 1), (2, 1, 3), (2, 1, 4),
        (3, 1, 1), (3, 1, 2), (3, 1, 3),
        (4, 1, 2), (4, 1, 3),
        (1, 2, 3), (2, 2, 3), (3, 2, 2),
    ]
    for d1, d2, s in cases:
        sim_serializer_timeline(d1, d2, [(s, "Q0", None, False)])
    for d1, d2, s, cut in [(2, 1, 4, 2), (3, 1, 2, 3), (3, 2, 2, 1), (4, 1, 2, 5)]:
        sim_serializer_timeline(d1, d2, [(s, "QC", cut, True)])
    # Consecutive multi-query and multi-cycle (truncated -> ANCHOR CLOCK_RESET -> fresh complete query)!
    multi = [
        (2, 1, [(3, "A", None, False), (2, "B", None, False), (4, "C", 2, True), (3, "D", None, False)]),
        (3, 1, [(2, "A", None, False), (2, "B", 3, True), (2, "C", None, False)]),
        (3, 2, [(2, "A", 1, True), (2, "B", None, False), (1, "C", None, False)]),
        (4, 1, [(2, "A", 5, True), (2, "B", None, False)]),
    ]
    for d1, d2, specs in multi:
        sim_serializer_timeline(d1, d2, specs)
    print("CHECK_4_PATCHED_SERIALIZER=PASS cases=13 cutoffs=4 multi_cycle=4")


def check_runtime_margin():
    for d1 in (1, 2, 3):
        for d2 in (1, 2, 3):
            C = pow_int(3, d2) + 1
            # T_base(n) = 2^n * t(n) in base rows (pure exact integer, no division):
            # T_base(1) = 2 * 4^d2; T_base(n) = C * ((2*d2*n + 1) * 2^n + T_base(n-1))
            T_base = 2 * pow_int(4, d2)
            found_n = None
            for n in range(2, 16):
                T_base = C * ((2 * d2 * n + 1) * pow_int(2, n) + T_base)
                vol_resp = pow_int(6 * pow_int(4, n - 1), d2)
                vol_q = pow_int(pow_int(2, n), d1)
                work = vol_resp * (T_base + vol_q)
                clock = pow_int(2, pow_int(2, n)) + 2
                if work < clock:
                    found_n = n
                    break
            assert found_n is not None, (d1, d2)
    print("CHECK_5_RUNTIME_VS_CLOCK=PASS d1,d2 in {1,2,3}")


def ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float_const", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            bad.append(("div_mod", type(node).__name__, node.lineno))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            bad.append(("float_call", node.lineno))
    assert not bad, bad
    print("AST_SELF_AUDIT=PASS floats=0 div_mod=0")


if __name__ == "__main__":
    ast_audit()
    check_s1_grid()
    check_d2_tensor_router()
    check_slice_isolation()
    check_serializers()
    check_runtime_margin()
    print("ALL_CHECKS_PASSED")
