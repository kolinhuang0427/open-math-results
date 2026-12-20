"""
Exact, pure-stdlib, zero-float verification suite for:
  targets/durr-cs9903020-bar-tiling-tomo/PROOF.md

Verifies:
  Suite 1: Universal (2h+1) x 2v block tilings M^R, M^Y, M^G across all
           3 <= h <= 12, 2 <= v <= 8 (70 pairs): disjoint tiling, exact
           projections (m, n, c, d), Lemma 1 recurrences, affine-independence
           determinants, and Psi(M^c) = 0.
  Suite 2: Exhaustive pure-backtracking block enumeration:
           (2a) Unconstrained enumeration of R_{7 x 4} for (h=3, v=2) (all 90
                projection vectors, unconstrained L1=7 hyperplane, and exact
                35 tilings under (S1)+(S2) with Psi >= 0 and Psi = 0 iff in
                {M^R, M^Y, M^G}).
           (2b) Exhaustive (S1)+(S2) backtracking across all (h, v) in
                {3..7} x {2..5} (20 pairs): exactly 35 tilings each, Psi >= 0,
                and Psi = 0 iff in {M^R, M^Y, M^G}.
  Suite 3: End-to-end 3-Color Tomography -> Rectangle R_{a x b} -> Torus
           T_{a x b} reductions on YES instances (including h nmid Q padding)
           and a tricky 2-color-Gale-Ryser-feasible 3-color-INFEASIBLE
           instance, checking both completeness and soundness (zero tilings
           on NO instance).
  Suite 4: Independent pure-stdlib backtracking ground-truth verification of
           Theorem 3 (Torus T_{a x b} with uniform m, arbitrary n) across
           exhaustive edge cases and hundreds of small instances, plus large
           instances and Theorem prop:unif-torus recovery.
"""

import math
import random


# ---------------------------------------------------------------------------
# Common exact grid/tiling verifiers
# ---------------------------------------------------------------------------

def verify_rectangle_tiling(a, b, h, v, h_bars, v_bars, expected_m=None, expected_n=None):
    """Independently verify a complete {R_{h x 1}, R_{1 x v}}-tiling of R_{a x b}."""
    grid = [[0] * a for _ in range(b)]
    m_cnt = [0] * a
    n_cnt = [0] * b
    c_cnt = [0] * a
    d_cnt = [0] * b

    for i0, j0 in h_bars:
        assert 0 <= j0 < b, f"h_bar row out of bounds: {(i0, j0)}"
        assert 0 <= i0 and i0 + h <= a, f"h_bar col out of bounds: {(i0, j0)}"
        n_cnt[j0] += 1
        c_cnt[i0] += 1
        for u in range(h):
            assert grid[j0][i0 + u] == 0, f"overlap at ({i0 + u}, {j0})"
            grid[j0][i0 + u] = 1

    for i0, j0 in v_bars:
        assert 0 <= i0 < a, f"v_bar col out of bounds: {(i0, j0)}"
        assert 0 <= j0 and j0 + v <= b, f"v_bar row out of bounds: {(i0, j0)}"
        m_cnt[i0] += 1
        d_cnt[j0] += 1
        for t in range(v):
            assert grid[j0 + t][i0] == 0, f"overlap at ({i0}, {j0 + t})"
            grid[j0 + t][i0] = 2

    for j in range(b):
        for i in range(a):
            assert grid[j][i] != 0, f"uncovered cell ({i}, {j})"

    if expected_m is not None:
        assert m_cnt == list(expected_m), f"m mismatch: {m_cnt} != {expected_m}"
    if expected_n is not None:
        assert n_cnt == list(expected_n), f"n mismatch: {n_cnt} != {expected_n}"

    # Verify Lemma 1 start-count recurrences
    c_rec = [0] * a
    for i in range(a):
        prev = sum(c_rec[i - u] for u in range(1, h) if i - u >= 0)
        c_rec[i] = b - v * m_cnt[i] - prev
    assert c_rec == c_cnt, f"Lemma 1 c recurrence mismatch: {c_rec} != {c_cnt}"

    d_rec = [0] * b
    for j in range(b):
        prev = sum(d_rec[j - t] for t in range(1, v) if j - t >= 0)
        d_rec[j] = a - h * n_cnt[j] - prev
    assert d_rec == d_cnt, f"Lemma 1 d recurrence mismatch: {d_rec} != {d_cnt}"

    return m_cnt, n_cnt, c_cnt, d_cnt


def verify_torus_tiling(a, b, h, v, h_bars, v_bars, expected_m=None, expected_n=None):
    """Independently verify a complete {R_{h x 1}, R_{1 x v}}-tiling of T_{a x b}."""
    grid = [[0] * a for _ in range(b)]
    m_cnt = [0] * a
    n_cnt = [0] * b

    for i0, j0 in h_bars:
        assert h <= a, f"horizontal bar length {h} > a={a}"
        assert 0 <= i0 < a and 0 <= j0 < b
        n_cnt[j0] += 1
        for u in range(h):
            col = (i0 + u) % a
            assert grid[j0][col] == 0, f"torus overlap at ({col}, {j0})"
            grid[j0][col] = 1

    for i0, j0 in v_bars:
        assert v <= b, f"vertical bar height {v} > b={b}"
        assert 0 <= i0 < a and 0 <= j0 < b
        m_cnt[i0] += 1
        for t in range(v):
            row = (j0 + t) % b
            assert grid[row][i0] == 0, f"torus overlap at ({i0}, {row})"
            grid[row][i0] = 2

    for j in range(b):
        for i in range(a):
            assert grid[j][i] != 0, f"torus uncovered cell ({i}, {j})"

    if expected_m is not None:
        assert m_cnt == list(expected_m), f"torus m mismatch: {m_cnt} != {expected_m}"
    if expected_n is not None:
        assert n_cnt == list(expected_n), f"torus n mismatch: {n_cnt} != {expected_n}"
    return m_cnt, n_cnt


# ---------------------------------------------------------------------------
# Block gadgets M^R, M^Y, M^G for any h >= 3, v >= 2
# ---------------------------------------------------------------------------

def build_block_gadget(h, v, color):
    """Construct explicit (h_bars, v_bars) on R_{(2h+1) x 2v} for color in {'R','Y','G'}."""
    assert h >= 3 and v >= 2
    a = 2 * h + 1
    b = 2 * v
    h_bars = []
    v_bars = []
    if color == "R":
        for j in range(b):
            h_bars.append((2, j))
        for i in range(a):
            if not (2 <= i <= h + 1):
                v_bars.append((i, 0))
                v_bars.append((i, v))
    elif color == "Y":
        for j in range(b):
            if j == 0 or j >= v + 1:
                h_bars.append((2, j))
        for i in range(a):
            if 2 <= i <= h + 1:
                v_bars.append((i, 1))
            else:
                v_bars.append((i, 0))
                v_bars.append((i, v))
    elif color == "G":
        for j in range(b):
            if j == 0 or j >= v + 1:
                h_bars.append((0, j))
                h_bars.append((h + 1, j))
        for i in range(a):
            if i == h:
                v_bars.append((i, 0))
                v_bars.append((i, v))
            else:
                v_bars.append((i, 1))
    else:
        raise ValueError(color)
    return h_bars, v_bars


# ---------------------------------------------------------------------------
# Suite 1: Universal Block Gadget Check across 70 (h, v) pairs
# ---------------------------------------------------------------------------

def suite1_block_gadgets():
    pairs_checked = 0
    for h in range(3, 13):
        for v in range(2, 9):
            a = 2 * h + 1
            b = 2 * v
            projs = {}
            for col in ("R", "Y", "G"):
                hb, vb = build_block_gadget(h, v, col)
                m, n, c, d = verify_rectangle_tiling(a, b, h, v, hb, vb)
                # Verify support conditions (S1) and (S2)
                for i in range(a):
                    if i not in (0, 2, h + 1):
                        assert c[i] == 0
                for j in range(b):
                    if j not in (0, 1, v):
                        assert d[j] == 0
                # Verify Psi = 0
                psi = n[v] - n[2 * v - 1] + m[h]
                assert psi == 0, f"Psi nonzero for ({h},{v},{col}): {psi}"
                projs[col] = (m, n, c, d)

            # Verify exact closed-form 2-coordinate summaries & determinants
            mR, nR, _, _ = projs["R"]
            mY, nY, _, _ = projs["Y"]
            mG, nG, _, _ = projs["G"]
            assert (nR[v], nR[2 * v - 1]) == (1, 1)
            assert (nY[v], nY[2 * v - 1]) == (0, 1)
            assert (nG[v], nG[2 * v - 1]) == (0, 2)
            det_n = (nY[v] - nR[v]) * (nG[2 * v - 1] - nR[2 * v - 1]) - (
                nY[2 * v - 1] - nR[2 * v - 1]
            ) * (nG[v] - nR[v])
            assert det_n == -1

            assert (mR[0], mR[h]) == (2, 0)
            assert (mY[0], mY[h]) == (2, 1)
            assert (mG[0], mG[h]) == (1, 2)
            det_m = (mY[0] - mR[0]) * (mG[h] - mR[h]) - (mY[h] - mR[h]) * (
                mG[0] - mR[0]
            )
            assert det_m == 1
            pairs_checked += 1

    print(f"[PASS] Suite 1: Verified M^R, M^Y, M^G on {pairs_checked} (h, v) pairs (3<=h<=12, 2<=v<=8).")


# ---------------------------------------------------------------------------
# Suite 2: Independent Pure-Backtracking Exhaustive Block Enumeration
# ---------------------------------------------------------------------------

def enumerate_block_tilings(h, v, allowed_c=None, allowed_d=None):
    """
    Pure-stdlib exhaustive backtracking over ALL valid {R_{h x 1}, R_{1 x v}}-tilings
    of R_{(2h+1) x 2v}, optionally restricting horizontal start cols to allowed_c
    and vertical start rows to allowed_d.
    """
    a = 2 * h + 1
    b = 2 * v
    grid = [[0] * a for _ in range(b)]
    h_bars = []
    v_bars = []
    results = []

    def dfs(pos):
        while pos < a * b and grid[pos // a][pos % a] != 0:
            pos += 1
        if pos == a * b:
            m = [0] * a
            n = [0] * b
            for _, j0 in h_bars:
                n[j0] += 1
            for i0, _ in v_bars:
                m[i0] += 1
            results.append((tuple(m), tuple(n), tuple(h_bars), tuple(v_bars)))
            return
        j = pos // a
        i = pos % a
        # Option 1: horizontal bar starting at (i, j)
        if i + h <= a and (allowed_c is None or i in allowed_c):
            ok = True
            for u in range(h):
                if grid[j][i + u] != 0:
                    ok = False
                    break
            if ok:
                for u in range(h):
                    grid[j][i + u] = 1
                h_bars.append((i, j))
                dfs(pos + 1)
                h_bars.pop()
                for u in range(h):
                    grid[j][i + u] = 0
        # Option 2: vertical bar starting at (i, j)
        if j + v <= b and (allowed_d is None or j in allowed_d):
            ok = True
            for t in range(v):
                if grid[j + t][i] != 0:
                    ok = False
                    break
            if ok:
                for t in range(v):
                    grid[j + t][i] = 2
                v_bars.append((i, j))
                dfs(pos + 1)
                v_bars.pop()
                for t in range(v):
                    grid[j + t][i] = 0

    dfs(0)
    return results


def suite2_exhaustive_blocks():
    # (2a) Unconstrained enumeration on R_{7 x 4} for (h=3, v=2)
    all_4x7 = enumerate_block_tilings(3, 2)
    distinct_proj = set((m, n) for m, n, _, _ in all_4x7)
    assert len(distinct_proj) == 90, f"Expected 90 projections on 4x7, got {len(distinct_proj)}"

    # Verify target projections
    targets_32 = {}
    for col in ("R", "Y", "G"):
        hb, vb = build_block_gadget(3, 2, col)
        m, n, _, _ = verify_rectangle_tiling(7, 4, 3, 2, hb, vb)
        targets_32[col] = (tuple(m), tuple(n))

    # Check the unconstrained L1=7 hyperplane f(m, n) = n_2 - n_3 - 2*m_1 + 2*m_2 - m_3 >= -4
    eq_proj = set()
    for m, n in distinct_proj:
        val = n[2] - n[3] - 2 * m[1] + 2 * m[2] - m[3]
        assert val >= -4, f"Unconstrained hyperplane violated: {val} at {(m, n)}"
        if val == -4:
            eq_proj.add((m, n))
    assert eq_proj == set(targets_32.values())

    # (2b) Exhaustive (S1)+(S2) enumeration across all (h, v) in {3..7} x {2..5}
    checked_2b = 0
    for h in range(3, 8):
        for v in range(2, 6):
            sols = enumerate_block_tilings(h, v, allowed_c={0, 2, h + 1}, allowed_d={0, 1, v})
            assert len(sols) == 35, f"Expected 35 (S1)+(S2) tilings for ({h},{v}), got {len(sols)}"
            zero_sols = []
            for m, n, hb, vb in sols:
                psi = n[v] - n[2 * v - 1] + m[h]
                assert psi >= 0, f"Psi < 0 for ({h},{v}): {psi}"
                if psi == 0:
                    zero_sols.append((set(hb), set(vb)))
            assert len(zero_sols) == 3, f"Expected 3 Psi=0 tilings for ({h},{v}), got {len(zero_sols)}"
            expected_sets = []
            for col in ("R", "Y", "G"):
                hb, vb = build_block_gadget(h, v, col)
                expected_sets.append((set(hb), set(vb)))
            for s_pair in zero_sols:
                assert s_pair in expected_sets
            for e_pair in expected_sets:
                assert e_pair in zero_sols
            checked_2b += 1

    print(
        f"[PASS] Suite 2: Full unconstrained 4x7 enumeration ({len(all_4x7)} tilings, "
        f"90 projections) + exhaustive (S1)+(S2) enumeration on {checked_2b} (h, v) pairs "
        "(all 35 tilings, Psi >= 0, exactly 3 achieve Psi = 0)."
    )


# ---------------------------------------------------------------------------
# Suite 3: End-to-End 3-Color -> Rectangle -> Torus Reduction (YES & NO)
# ---------------------------------------------------------------------------

def reduce_3color_to_rect(h, v, rho, sigma):
    """Apply Theorem 1 reduction from P x Q 3-Color Tomography to R_{a x b}."""
    P = len(rho["R"])
    Q = len(sigma["R"])
    a = Q * (2 * h + 1)
    b = P * (2 * v)
    bm = {}
    bn = {}
    for col in ("R", "Y", "G"):
        hb, vb = build_block_gadget(h, v, col)
        m, n, _, _ = verify_rectangle_tiling(2 * h + 1, 2 * v, h, v, hb, vb)
        bm[col] = m
        bn[col] = n
    m_out = [0] * a
    n_out = [0] * b
    for y in range(Q):
        for i in range(2 * h + 1):
            m_out[y * (2 * h + 1) + i] = sum(sigma[c][y] * bm[c][i] for c in ("R", "Y", "G"))
    for x in range(P):
        for j in range(2 * v):
            n_out[x * (2 * v) + j] = sum(rho[c][x] * bn[c][j] for c in ("R", "Y", "G"))
    return a, b, m_out, n_out


def reduce_3color_to_torus(h, v, rho, sigma):
    """Apply Theorem 2 reduction (padding + Theorem 1 + Lemma 3 wall) to T_{a x b}."""
    P = len(rho["R"])
    Q = len(sigma["R"])
    pad = (-Q) % h
    rho_p = {
        "R": [r + pad for r in rho["R"]],
        "Y": list(rho["Y"]),
        "G": list(rho["G"]),
    }
    sigma_p = {
        "R": list(sigma["R"]) + [P] * pad,
        "Y": list(sigma["Y"]) + [0] * pad,
        "G": list(sigma["G"]) + [0] * pad,
    }
    a_p, b_p, m_p, n_p = reduce_3color_to_rect(h, v, rho_p, sigma_p)
    assert a_p % h == 0 and b_p % v == 0
    a = a_p + 1
    b = b_p + v
    m_t = m_p + [b // v]
    n_t = n_p + [a_p // h] * v
    return a, b, m_t, n_t, a_p, b_p, pad


def gale_ryser_feasible(r_vec, s_vec):
    """Exact Gale-Ryser check for 2-color tomography (pure integers)."""
    if sum(r_vec) != sum(s_vec):
        return False
    P = len(r_vec)
    Q = len(s_vec)
    if any(x < 0 or x > Q for x in r_vec) or any(y < 0 or y > P for y in s_vec):
        return False
    r_sorted = sorted(r_vec, reverse=True)
    # Conjugate s* of s_vec: s*[k] = |{y : s_vec[y] >= k+1}| for k=0..P-1
    s_conj = [sum(1 for y in s_vec if y >= k + 1) for k in range(P)]
    pref_r = 0
    pref_s = 0
    for k in range(P):
        pref_r += r_sorted[k]
        pref_s += s_conj[k]
        if pref_r > pref_s:
            return False
    return True


def solve_reduced_rect_via_lemma1_and_backtracking(h, v, a, b, m_vec, n_vec):
    """
    Independent verifier for a reduced rectangle instance:
    1. Computes forced start-counts (c, d) from (m_vec, n_vec) using ONLY Lemma 1.
    2. Extracts the forced block partition and allowed per-block start positions.
    3. Enumerates ALL valid (S1)+(S2) block tilings (not restricting to {R,Y,G}!)
       and searches exhaustively over all P x Q assignments of those 35 block tilings
       matching exact global projections (m_vec, n_vec).
    Returns list of all valid full block-assignment solutions (each a P x Q matrix of
    block indices).
    """
    # Step 1: Lemma 1 recurrences
    c_rec = [0] * a
    for i in range(a):
        prev = sum(c_rec[i - u] for u in range(1, h) if i - u >= 0)
        c_rec[i] = b - v * m_vec[i] - prev
        if c_rec[i] < 0:
            return []
    d_rec = [0] * b
    for j in range(b):
        prev = sum(d_rec[j - t] for t in range(1, v) if j - t >= 0)
        d_rec[j] = a - h * n_vec[j] - prev
        if d_rec[j] < 0:
            return []

    bw = 2 * h + 1
    bh = 2 * v
    assert a % bw == 0 and b % bh == 0
    Q = a // bw
    P = b // bh

    # Check exact block separation from c_rec and d_rec
    for y in range(Q):
        for i in range(bw):
            if i not in (0, 2, h + 1):
                assert c_rec[y * bw + i] == 0
    for x in range(P):
        for j in range(bh):
            if j not in (0, 1, v):
                assert d_rec[x * bh + j] == 0

    # All 35 legal (S1)+(S2) blocks
    blocks = enumerate_block_tilings(h, v, allowed_c={0, 2, h + 1}, allowed_d={0, 1, v})
    assert len(blocks) == 35

    # Exact backtracking over ALL 35 block types per cell (x, y)
    rem_m = [list(m_vec[y * bw : (y + 1) * bw]) for y in range(Q)]
    rem_n = [list(n_vec[x * bh : (x + 1) * bh]) for x in range(P)]
    # Precompute block maxes for safe pruning
    max_bm = [max(bk[0][i] for bk in blocks) for i in range(bw)]
    max_bn = [max(bk[1][j] for bk in blocks) for j in range(bh)]

    sols = []
    assign = [[None] * Q for _ in range(P)]

    def bt(idx):
        if idx == P * Q:
            if all(val == 0 for row in rem_m for val in row) and all(
                val == 0 for row in rem_n for val in row
            ):
                sols.append([list(row) for row in assign])
            return
        x = idx // Q
        y = idx % Q
        rem_cols_in_row = Q - 1 - y
        rem_rows_in_col = P - 1 - x
        for b_idx, (bm, bn, _, _) in enumerate(blocks):
            ok = True
            for i in range(bw):
                nv = rem_m[y][i] - bm[i]
                if nv < 0 or nv > rem_rows_in_col * max_bm[i]:
                    ok = False
                    break
            if not ok:
                continue
            for j in range(bh):
                nv = rem_n[x][j] - bn[j]
                if nv < 0 or nv > rem_cols_in_row * max_bn[j]:
                    ok = False
                    break
            if not ok:
                continue
            for i in range(bw):
                rem_m[y][i] -= bm[i]
            for j in range(bh):
                rem_n[x][j] -= bn[j]
            assign[x][y] = b_idx
            bt(idx + 1)
            for i in range(bw):
                rem_m[y][i] += bm[i]
            for j in range(bh):
                rem_n[x][j] += bn[j]

    bt(0)
    return sols, blocks


def suite3_end_to_end_reductions():
    # Case 3a: YES instance of size 2 x 3 (tests h nmid Q padding when h=4!)
    M_yes = [
        ["R", "Y", "G"],
        ["G", "R", "Y"],
    ]
    P_y, Q_y = 2, 3
    rho_yes = {c: [sum(1 for y in range(Q_y) if M_yes[x][y] == c) for x in range(P_y)] for c in ("R", "Y", "G")}
    sigma_yes = {c: [sum(1 for x in range(P_y) if M_yes[x][y] == c) for y in range(Q_y)] for c in ("R", "Y", "G")}

    for h, v in [(3, 2), (4, 2), (3, 3)]:
        # Rectangle completeness + soundness
        a, b, m_vec, n_vec = reduce_3color_to_rect(h, v, rho_yes, sigma_yes)
        # Construct explicit tiling from M_yes
        h_bars, v_bars = [], []
        for x in range(P_y):
            for y in range(Q_y):
                bhb, bvb = build_block_gadget(h, v, M_yes[x][y])
                for i0, j0 in bhb:
                    h_bars.append((y * (2 * h + 1) + i0, x * (2 * v) + j0))
                for i0, j0 in bvb:
                    v_bars.append((y * (2 * h + 1) + i0, x * (2 * v) + j0))
        verify_rectangle_tiling(a, b, h, v, h_bars, v_bars, m_vec, n_vec)

        # Exhaustive soundness check over ALL 35 (S1)+(S2) block types
        sols, blocks = solve_reduced_rect_via_lemma1_and_backtracking(h, v, a, b, m_vec, n_vec)
        assert len(sols) >= 1
        # Identify R, Y, G indices in blocks
        col_by_idx = {}
        for col in ("R", "Y", "G"):
            hb, vb = build_block_gadget(h, v, col)
            target_set = (set(hb), set(vb))
            for idx, (_, _, bhb, bvb) in enumerate(blocks):
                if (set(bhb), set(bvb)) == target_set:
                    col_by_idx[idx] = col
        assert len(col_by_idx) == 3
        for sol in sols:
            # Every single block MUST be in {R, Y, G}, and the recovered matrix solves 3-Color!
            for x in range(P_y):
                for y in range(Q_y):
                    assert sol[x][y] in col_by_idx, "Non-target block appeared in valid tiling!"
            rec_M = [[col_by_idx[sol[x][y]] for y in range(Q_y)] for x in range(P_y)]
            for c in ("R", "Y", "G"):
                assert [sum(1 for y in range(Q_y) if rec_M[x][y] == c) for x in range(P_y)] == rho_yes[c]
                assert [sum(1 for x in range(P_y) if rec_M[x][y] == c) for y in range(Q_y)] == sigma_yes[c]

        # Torus completeness check (including padding when h nmid Q_y!)
        a_t, b_t, m_t, n_t, a_p, b_p, pad = reduce_3color_to_torus(h, v, rho_yes, sigma_yes)
        M_pad = [row + ["R"] * pad for row in M_yes]
        Q_p = Q_y + pad
        th_bars, tv_bars = [], []
        for x in range(P_y):
            for y in range(Q_p):
                bhb, bvb = build_block_gadget(h, v, M_pad[x][y])
                for i0, j0 in bhb:
                    th_bars.append((y * (2 * h + 1) + i0, x * (2 * v) + j0))
                for i0, j0 in bvb:
                    tv_bars.append((y * (2 * h + 1) + i0, x * (2 * v) + j0))
        # Wall column a_p: b_t // v vertical bars
        for k in range(b_t // v):
            tv_bars.append((a_p, k * v))
        # Wall rows b_p .. b_t - 1: a_p // h horizontal bars each
        for j in range(b_p, b_t):
            for k in range(a_p // h):
                th_bars.append((k * h, j))
        verify_torus_tiling(a_t, b_t, h, v, th_bars, tv_bars, m_t, n_t)

    # Case 3b: Tricky 3 x 3 NO instance (ALL THREE colors individually Gale-Ryser feasible!)
    rho_no = {"R": [2, 1, 0], "G": [1, 0, 2], "Y": [0, 2, 1]}
    sigma_no = {"R": [2, 1, 0], "G": [0, 2, 1], "Y": [1, 0, 2]}
    for c in ("R", "G", "Y"):
        assert gale_ryser_feasible(rho_no[c], sigma_no[c]), f"color {c} not GR-feasible"
    for x in range(3):
        assert sum(rho_no[c][x] for c in ("R", "G", "Y")) == 3
    for y in range(3):
        assert sum(sigma_no[c][y] for c in ("R", "G", "Y")) == 3

    # Independently confirm NO 3-coloring exists by brute force over 3^9 matrices
    found_3col = False
    for mask in range(19683):
        tmp = mask
        mat = [[None] * 3 for _ in range(3)]
        for x in range(3):
            for y in range(3):
                mat[x][y] = ("R", "G", "Y")[tmp % 3]
                tmp //= 3
        if all(
            [sum(1 for y in range(3) if mat[x][y] == c) for x in range(3)] == rho_no[c]
            and [sum(1 for x in range(3) if mat[x][y] == c) for y in range(3)] == sigma_no[c]
            for c in ("R", "G", "Y")
        ):
            found_3col = True
            break
    assert not found_3col, "Tricky NO instance unexpectedly had a 3-coloring!"

    # Verify our reduced rectangle instances have ZERO solutions over ALL 35 (S1)+(S2) block types!
    for h, v in [(3, 2), (4, 2), (3, 3)]:
        a, b, m_vec, n_vec = reduce_3color_to_rect(h, v, rho_no, sigma_no)
        sols, _ = solve_reduced_rect_via_lemma1_and_backtracking(h, v, a, b, m_vec, n_vec)
        assert len(sols) == 0, f"Reduced NO instance for ({h},{v}) had {len(sols)} tilings!"

    print(
        "[PASS] Suite 3: End-to-end 3-Color -> Rectangle & Torus reductions verified on "
        "YES (h=3,4; v=2,3 incl. h nmid Q padding) and tricky GR-feasible 3-color-NO instances (0 tilings)."
    )


# ---------------------------------------------------------------------------
# Suite 4: Independent Backtracking Ground-Truth Verification of Theorem 3
# ---------------------------------------------------------------------------

def torus_uniform_m_theorem3(a, b, h, v, m, n_vec):
    """Exact implementation of Theorem 3 (O(a+b) decision, O(ab) reconstruction, zero floats)."""
    assert a >= 1 and b >= 1 and h >= 1 and v >= 1 and m >= 0
    assert len(n_vec) == b
    r = [a - h * nj for nj in n_vec]
    if any(rj < 0 or rj > a for rj in r):
        return False, None
    if m == 0:
        if any(rj != 0 for rj in r):
            return False, None
        h_bars = []
        for j in range(b):
            for k in range(n_vec[j]):
                h_bars.append((k * h, j))
        return True, (h_bars, [])

    g = math.gcd(b, v)
    q = b // g
    p = v // g
    # (C2) Residue-class sum check
    for c in range(g):
        rc = sum(r[u] for u in range(c, b, g))
        if rc != a * p * m:
            return False, None
    # Note (C1)+(C2) automatically implies sum(r) == a*v*m <= a*b, so v <= v*m <= b
    assert 1 <= v <= b

    # Compute Delta_{c, t} and pos_t[u]
    delta = [[0] * q for _ in range(g)]
    pos_t = [0] * b
    for c in range(g):
        cur = 0
        for t in range(q):
            idx = (c + t * v) % b
            pos_t[idx] = t
            delta[c][t] = cur
            nxt = (c + (t + 1) * v) % b
            cur += r[nxt] - r[(nxt - 1) % b]
        assert cur == 0

    D = r[v - 1] - sum(delta[u % g][pos_t[u]] for u in range(v))
    assert D % p == 0, f"Bezout integrality failed: D={D}, p={p}"
    T = D // p
    L = [max(-delta[c][t] for t in range(q)) for c in range(g)]
    if sum(L) > T:
        return False, None

    # Reconstruct y
    y0 = [L[c] for c in range(g)]
    y0[0] += T - sum(L)
    y = [0] * b
    for c in range(g):
        for t in range(q):
            y[(c + t * v) % b] = y0[c] + delta[c][t]
    assert all(yj >= 0 for yj in y)
    assert sum(y) == a * m

    # Cyclic-modular vertical placement: bar k -> col (k mod a)
    v_bars = []
    P_pref = [0] * b
    k = 0
    for j in range(b):
        for _ in range(y[j]):
            v_bars.append((k % a, j))
            k += 1
        P_pref[j] = k
    assert k == a * m

    # Circular-arc complement horizontal placement
    h_bars = []
    for j in range(b):
        start_col = P_pref[j] % a
        for idx_h in range(n_vec[j]):
            h_bars.append(((start_col + idx_h * h) % a, j))
    return True, (h_bars, v_bars)


def torus_backtrack_ground_truth(a, b, h, v, m_vec, n_vec):
    """
    Completely independent pure-stdlib exact backtracking solver for T_{a x b}
    bar tiling with projections (m_vec, n_vec). Uses ZERO algebra from Theorem 3!
    """
    if sum(m_vec) * v + sum(n_vec) * h != a * b:
        return False
    if any(mi > 0 for mi in m_vec) and v > b:
        return False
    if any(nj > 0 for nj in n_vec) and h > a:
        return False

    grid = [[0] * a for _ in range(b)]
    rem_m = list(m_vec)
    rem_n = list(n_vec)

    def dfs(pos):
        while pos < a * b and grid[pos // a][pos % a] != 0:
            pos += 1
        if pos == a * b:
            return all(x == 0 for x in rem_m) and all(y == 0 for y in rem_n)
        j = pos // a
        i = pos % a
        # Try placing a horizontal bar covering (i, j): can start at (i - u) mod a for 0 <= u < h
        # Wait: since pos is the FIRST uncovered cell in row-major order, any horizontal bar
        # covering (i, j) whose cells are all currently uncovered can either start at i
        # (covering i..i+h-1 mod a), OR wrap around from the right of row j!
        if rem_n[j] > 0 and h <= a:
            seen_starts = set()
            for u in range(h):
                i0 = (i - u) % a
                if i0 in seen_starts:
                    continue
                seen_starts.add(i0)
                ok = True
                for s in range(h):
                    if grid[j][(i0 + s) % a] != 0:
                        ok = False
                        break
                if ok:
                    for s in range(h):
                        grid[j][(i0 + s) % a] = 1
                    rem_n[j] -= 1
                    if dfs(pos + 1):
                        return True
                    rem_n[j] += 1
                    for s in range(h):
                        grid[j][(i0 + s) % a] = 0
        # Try placing a vertical bar covering (i, j): can start at (j - t) mod b for 0 <= t < v
        if rem_m[i] > 0 and v <= b:
            seen_starts = set()
            for t in range(v):
                j0 = (j - t) % b
                if j0 in seen_starts:
                    continue
                seen_starts.add(j0)
                ok = True
                for s in range(v):
                    if grid[(j0 + s) % b][i] != 0:
                        ok = False
                        break
                if ok:
                    for s in range(v):
                        grid[(j0 + s) % b][i] = 2
                    rem_m[i] -= 1
                    if dfs(pos + 1):
                        return True
                    rem_m[i] += 1
                    for s in range(v):
                        grid[(j0 + s) % b][i] = 0
        return False

    return dfs(0)


def suite4_torus_uniform_m():
    rng = random.Random(20261220)
    tested = 0
    yes_cnt = 0
    no_cnt = 0

    # (4a) Explicit corner & boundary cases
    edge_cases = [
        # (a, b, h, v, m, n_vec)
        (1, 1, 1, 1, 0, [1]),
        (1, 1, 1, 1, 1, [0]),
        (1, 4, 2, 2, 2, [0, 0, 0, 0]),
        (1, 4, 5, 2, 2, [0, 0, 0, 0]),  # h > a with n=0
        (4, 1, 2, 5, 0, [2]),           # v > b with m=0
        (4, 3, 2, 4, 0, [2, 2, 2]),     # v > b with m=0
        (5, 3, 2, 4, 0, [2, 2, 2]),     # m=0 infeasible (h*n != a)
        (4, 4, 2, 4, 1, [0, 0, 0, 0]),  # v == b, m=1
        (5, 6, 2, 2, 1, [2, 2, 2, 2, 1, 1]),  # gcd(a,h)=1, non-uniform n, YES
        (5, 4, 2, 2, 1, [2, 1, 1, 1]),        # fails (C2) mod 2, NO
        (6, 6, 3, 3, 1, [1, 1, 2, 0, 1, 1]),  # g=3, test (C2)/(C3)
        (6, 6, 2, 3, 1, [3, 0, 0, 3, 0, 0]),  # r=[0,6,6,0,6,6], sum=24!=18
        (4, 6, 2, 3, 1, [2, 0, 1, 0, 2, 1]),  # r=[0,4,2,4,0,2], g=3, R_0=4, R_1=4, R_2=4 -> check!
    ]
    for a, b, h, v, m, nv in edge_cases:
        ok3, til = torus_uniform_m_theorem3(a, b, h, v, m, nv)
        ok_gt = torus_backtrack_ground_truth(a, b, h, v, [m] * a, nv)
        assert ok3 == ok_gt, f"Edge mismatch on {(a,b,h,v,m,nv)}: Thm3={ok3}, GT={ok_gt}"
        if ok3:
            verify_torus_tiling(a, b, h, v, til[0], til[1], [m] * a, nv)
            yes_cnt += 1
        else:
            no_cnt += 1
        tested += 1

    # (4b) Exhaustive + randomized small torus sweep against independent ground truth
    # Restrict a*b <= 18 so raw unconstrained torus backtracking finishes instantaneously
    small_configs = []
    for a in range(1, 7):
        for b in range(1, 7):
            if a * b > 18:
                continue
            for h in range(1, a + 2):
                for v in range(1, b + 2):
                    small_configs.append((a, b, h, v))
    rng.shuffle(small_configs)

    for a, b, h, v in small_configs[:160]:
        max_m = b // v if v <= b else 0
        for m in range(0, max_m + 1):
            rem = a * b - a * v * m
            if rem < 0 or rem % h != 0:
                continue
            tot_n = rem // h
            max_nj = a // h if h <= a else 0
            if tot_n > b * max_nj:
                continue
            seen = set()
            for _ in range(10):
                nv = [0] * b
                left = tot_n
                idxs = list(range(b))
                rng.shuffle(idxs)
                for idx in idxs:
                    cap = min(max_nj, left)
                    if cap > 0:
                        val = rng.randint(0, cap)
                        nv[idx] = val
                        left -= val
                for idx in idxs:
                    if left == 0:
                        break
                    add = min(max_nj - nv[idx], left)
                    nv[idx] += add
                    left -= add
                if left != 0:
                    continue
                t = tuple(nv)
                if t in seen:
                    continue
                seen.add(t)
                if len(seen) > 4:
                    break
                ok3, til = torus_uniform_m_theorem3(a, b, h, v, m, nv)
                ok_gt = torus_backtrack_ground_truth(a, b, h, v, [m] * a, nv)
                assert ok3 == ok_gt, f"Mismatch on {(a,b,h,v,m,nv)}: Thm3={ok3}, GT={ok_gt}"
                if ok3:
                    verify_torus_tiling(a, b, h, v, til[0], til[1], [m] * a, nv)
                    yes_cnt += 1
                else:
                    no_cnt += 1
                tested += 1

    # (4c) Large non-uniform torus reconstruction (incl. gcd(a, h) = 1 and g = gcd(b, v) > 1)
    large_checked = 0
    for a, b, h, v, m, n0 in [
        (56, 32, 5, 6, 2, 7),   # gcd(a,h)=1, g=gcd(b,v)=2, ab=1792=672+1120
        (49, 28, 4, 6, 2, 7),   # gcd(a,h)=1, g=gcd(b,v)=2, ab=1372=588+784
        (65, 39, 7, 9, 2, 5),   # gcd(a,h)=1, g=gcd(b,v)=3, ab=2535=1170+1365
        (64, 48, 6, 10, 3, 4),  # g=gcd(b,v)=2, ab=3072=1920+1152
    ]:
        assert a * b == a * m * v + b * n0 * h
        ok_base, til_base = torus_uniform_m_theorem3(a, b, h, v, m, [n0] * b)
        assert ok_base
        # Extract base start-row counts y_base from valid vertical bars
        y_src = [0] * b
        for _, j0 in til_base[1]:
            y_src[j0] += 1
        # Apply random h-multiple perturbations preserving y >= 0 and 0 <= r_j <= a
        for _ in range(40):
            j1 = rng.randrange(b)
            j2 = rng.randrange(b)
            if j1 == j2 or y_src[j1] < h:
                continue
            y_src[j1] -= h
            y_src[j2] += h
            r_try = [sum(y_src[(j - t) % b] for t in range(v)) for j in range(b)]
            if not all(0 <= rj <= a for rj in r_try):
                y_src[j1] += h
                y_src[j2] -= h
        r_src = [sum(y_src[(j - t) % b] for t in range(v)) for j in range(b)]
        assert all(0 <= rj <= a and (a - rj) % h == 0 for rj in r_src)
        nv_large = [(a - rj) // h for rj in r_src]
        assert len(set(nv_large)) >= 2, "Expected genuinely non-uniform n_vec"
        ok3, til = torus_uniform_m_theorem3(a, b, h, v, m, nv_large)
        assert ok3, f"Large feasible instance rejected: {(a, b, h, v, m)}"
        verify_torus_tiling(a, b, h, v, til[0], til[1], [m] * a, nv_large)
        large_checked += 1

    # (4d) Recovery of cs/9903020v3 Theorem prop:unif-torus (ab = amv + bnh)
    unif_both_checked = 0
    for a in range(2, 16):
        for b in range(2, 16):
            for h in range(1, 5):
                for v in range(1, 5):
                    for m in range(1, b // v + 1):
                        rem = a * b - a * m * v
                        if rem > 0 and rem % (b * h) == 0:
                            n_val = rem // (b * h)
                            ok3, til = torus_uniform_m_theorem3(a, b, h, v, m, [n_val] * b)
                            assert ok3
                            verify_torus_tiling(a, b, h, v, til[0], til[1], [m] * a, [n_val] * b)
                            unif_both_checked += 1
                            if unif_both_checked >= 60:
                                break
                    if unif_both_checked >= 60:
                        break
                if unif_both_checked >= 60:
                    break
            if unif_both_checked >= 60:
                break
        if unif_both_checked >= 60:
            break

    print(
        f"[PASS] Suite 4: Verified Theorem 3 against independent backtracking on {tested} "
        f"torus instances ({yes_cnt} YES, {no_cnt} NO, 0 mismatches), {large_checked} large "
        f"non-uniform tori (up to 64x48), and {unif_both_checked} prop:unif-torus instances."
    )


def main():
    suite1_block_gadgets()
    suite2_exhaustive_blocks()
    suite3_end_to_end_reductions()
    suite4_torus_uniform_m()
    print("ALL SUITES PASSED!")


if __name__ == "__main__":
    main()
