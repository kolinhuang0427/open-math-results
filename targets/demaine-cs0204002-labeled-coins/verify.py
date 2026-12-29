#!/usr/bin/env python3
"""Exact zero-float verifier for targets/demaine-cs0204002-labeled-coins/PROOF.md.

Verifies:
1. Lemma 1: Full S_5 reachability (120/120 perms, 720 states) on 2x3 with 5 coins
   preserving span = [0,1]x[0,2] at every move.
2. Lemma 2 & Theorem 2 (B3): Connectedness of Gbar_R (2<=w,h<=8), explicit
   ordered subrectangle cover Q_1..Q_m with hole paths wholly inside U_k
   (2<=w,h<=6), and 3x3 1-hole odd permutation.
3. Main Theorem (B1): Explicit constructive e-swaps for all 99 rects
   (2<=w,h<=11, (w,h)!=(2,2)), full round-trip normalization (p,q)->(s1,s2)->(p,q)
   across ALL sequentially 2-adjacent pairs (p,q) in R \\ L (2<=w,h<=6), plus
   negative control (3x3 degree-0 pair (2,2),(1,1): 11,061 states, 1/120 perm).
4. Theorem 3 (B4): ALL 1,316 intermediate DDV row-major canonical densities
   |L|+3 <= n_R <= wh-2 for 2<=w,h<=9, (w,h)!=(2,2), verifying every move for
   legality and span preservation and confirming a single connected transposition
   component (full S_{n_R}).
5. Proposition 4 (Obstructions, incl. B2a & Perimeter Bottleneck): Exact full BFS
   for single 2x2 (1 state), 1x3+2x2 (52 states, 4 perms, exact orbit sets),
   1x5+2x2 (10,716 states, 4 perms, orbits [1,1,1,2,2,2,2]), 2x2+2x2 (1248 states,
   24/720 perms preserving 3 pairs), 1x4+2x2 positive contrast (1920 states,
   120/120 perms), plus 4-coin perimeter-bottleneck check on 3x3 and 2x4.
6. Proposition 3 (Cross-component swaps, incl. B2a & B2b): Round-trip 2x2<->2x3
   (non-literal return refilling s1 before s2 + negative control for literal
   reverse), 1x4<->2x3 4-move swap, 1x5<->2x3 depth<=5 impossibility + 6-move
   3-cycle & exact transposition for all odd-half-perimeter R2 (2<=w2,h2<=6) and
   even-half-perimeter R2 with |L2|+3 coins, plus 1x6/1x7 exact swaps with 3x3.
"""

from collections import deque
from itertools import combinations


DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def is_odd(n):
    return (n & 1) == 1


def abs_int(n):
    return -n if n < 0 else n


def manhattan(a, b):
    return abs_int(a[0] - b[0]) + abs_int(a[1] - b[1])


def span_set(pts, box):
    x0, x1, y0, y1 = box
    s = set(pts)
    changed = True
    while changed:
        changed = False
        add = set()
        for x, y in s:
            for dx, dy in DIRS:
                nx, ny = x + dx, y + dy
                if (nx, ny) not in s and x0 <= nx <= x1 and y0 <= ny <= y1:
                    cnt = 0
                    for ex, ey in DIRS:
                        if (nx + ex, ny + ey) in s:
                            cnt += 1
                    if cnt >= 2:
                        add.add((nx, ny))
        if add:
            s |= add
            changed = True
    return s


def span_is_box(pts, box):
    x0, x1, y0, y1 = box
    return len(span_set(pts, box)) == (x1 - x0 + 1) * (y1 - y0 + 1)


def apply_moves(start_pos, moves, box, check_span=True):
    """Apply list of (src, dst) moves to list/tuple of labeled coin positions.
    Returns final tuple of positions after checking legality and span at every step.
    """
    pos = list(start_pos)
    occ_to_idx = {p: i for i, p in enumerate(pos)}
    assert len(occ_to_idx) == len(pos), "duplicate coin positions in start"
    if check_span:
        assert span_is_box(occ_to_idx.keys(), box), f"start span fail: {pos}"
    x0, x1, y0, y1 = box
    for step, (src, dst) in enumerate(moves, 1):
        assert src in occ_to_idx, f"step {step}: src {src} unoccupied"
        assert dst not in occ_to_idx, f"step {step}: dst {dst} occupied"
        assert x0 <= dst[0] <= x1 and y0 <= dst[1] <= y1, f"step {step}: dst {dst} out of box"
        cnt = 0
        for dx, dy in DIRS:
            nb = (dst[0] + dx, dst[1] + dy)
            if nb in occ_to_idx and nb != src:
                cnt += 1
        assert cnt >= 2, f"step {step}: {src}->{dst} has only {cnt} neighbors"
        idx = occ_to_idx.pop(src)
        pos[idx] = dst
        occ_to_idx[dst] = idx
        if check_span:
            assert span_is_box(occ_to_idx.keys(), box), f"step {step}: {src}->{dst} broke span"
    return tuple(pos)


def invert_moves(moves):
    return [(dst, src) for (src, dst) in reversed(moves)]


def canon_L(w, h):
    path = [(0, y) for y in range(h - 1, -1, -1)] + [(x, 0) for x in range(1, w)]
    res = [path[i] for i in range(0, len(path), 2)]
    if res[-1] != path[-1]:
        res.append(path[-1])
    return res


def std_extras(w, h):
    if is_odd(h):
        if w == 2:
            return ((0, 1), (1, 1))
        return ((0, 1), (1, 0))
    return ((0, 0), (1, 1))


def shift_moves(moves, ox, oy):
    return [((a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy)) for (a, b) in moves]


def transpose_moves(moves):
    return [((a[1], a[0]), (b[1], b[0])) for (a, b) in moves]


# Local gadgets (all verified by exact simulation in suite_3).

# Gadget A: h-odd, w>=3, corner (0,0) swapped with e1=(0,1) using (0,2),(2,0),(0,1),(1,0).
GADGET_A = [
    ((0, 0), (1, 1)),
    ((0, 1), (2, 1)),
    ((2, 0), (0, 1)),
    ((1, 1), (2, 0)),
    ((0, 1), (1, 1)),
    ((2, 0), (0, 1)),
    ((1, 1), (2, 0)),
    ((2, 1), (0, 0)),
]

# Gadget 3x5-c1: h-odd, w>=3, (0,2) swapped with e1=(0,1) using (0,0),(0,2),(2,0),(0,1),(1,0).
GADGET_CORNER_LEG1 = [
    ((0, 0), (1, 1)),
    ((1, 0), (1, 2)),
    ((0, 2), (1, 0)),
    ((1, 1), (0, 0)),
    ((0, 1), (1, 1)),
    ((1, 0), (0, 1)),
    ((1, 1), (0, 2)),
    ((1, 2), (1, 0)),
]

# Gadget w2o-corner: h-odd, w=2, (0,0) swapped with e2=(1,1) using (0,2),(1,0),(0,1),(1,1).
GADGET_E = [
    ((0, 0), (1, 2)),
    ((1, 1), (0, 0)),
    ((1, 2), (1, 1)),
]

# Gadget w2o-hook: h-odd, w=2, (1,0) swapped with e1=(0,1) using (0,2),(0,0),(0,1),(1,1).
GADGET_D = [
    ((1, 0), (1, 2)),
    ((0, 1), (1, 0)),
    ((1, 2), (0, 1)),
]

# Gadget He: h-odd, w=2, (0,2) swapped with e2=(1,1) using (0,0),(1,0),(0,1),(1,1).
GADGET_HE = [
    ((0, 0), (1, 2)),
    ((0, 2), (0, 0)),
    ((1, 1), (0, 2)),
    ((0, 0), (1, 1)),
    ((1, 2), (0, 0)),
]

# Elevator E_step (for w=2, h odd): shifts (1,0),(0,1),(1,1) -> (1,2),(0,3),(1,3).
# Forward and reverse orders differ so that every destination has >= 2 neighbors.
ELEV_W2_ODD = [
    ((1, 0), (1, 2)),
    ((0, 1), (0, 3)),
    ((1, 1), (1, 3)),
]

ELEV_W2_ODD_REV = [
    ((0, 3), (0, 1)),
    ((1, 3), (1, 1)),
    ((1, 2), (1, 0)),
]

# Staircase start for h-odd, w>=3 (y=0..4):
STAIR_START_HODD_W3 = [
    ((0, 0), (1, 1)),
    ((0, 1), (1, 2)),
    ((1, 0), (0, 3)),
]

# Staircase start for h-even (both w=2 and w>=3):
STAIR_START_HEVEN = [
    ((0, 0), (0, 2)),
    ((0, 1), (1, 2)),
    ((0, 2), (1, 3)),
    ((1, 1), (0, 4)),
]

# Universal staircase shift S_j (relative origin y=0):
STAIR_STEP = [
    ((0, 1), (1, 2)),
    ((1, 1), (1, 3)),
    ((0, 2), (0, 4)),
]

# Universal staircase swap of c_{j+1}=(0,3) with e2=(0,2) (relative origin y=0):
STAIR_PRE_TOP = [
    ((0, 1), (1, 2)),
    ((1, 1), (1, 3)),
]

STAIR_TOP_SWAP = [
    ((0, 3), (1, 1)),
    ((1, 2), (0, 1)),
    ((0, 2), (1, 2)),
    ((1, 1), (0, 2)),
    ((1, 2), (0, 3)),
    ((0, 1), (1, 2)),
]

# h-even, w>=3 base swaps (e1=(0,0), e2=(1,1)):
HEVEN_W3_SWAP_01 = [
    ((0, 1), (2, 0)),
    ((1, 0), (0, 1)),
    ((2, 0), (0, 2)),
    ((0, 1), (1, 0)),
    ((0, 0), (0, 1)),
    ((0, 2), (0, 0)),
]

HEVEN_W3_SWAP_10 = [
    ((1, 0), (0, 2)),
    ((0, 1), (1, 0)),
    ((0, 2), (2, 0)),
    ((1, 0), (0, 1)),
    ((0, 0), (1, 0)),
    ((2, 0), (0, 0)),
]

# h-even, w=3, h>=4 base swaps (with (0,3) present, e1=(0,0), e2=(1,1)):
HEVEN_W3_BASE_01 = [
    ((1, 0), (0, 2)),
    ((0, 1), (1, 2)),
    ((0, 0), (0, 1)),
    ((0, 2), (1, 0)),
    ((1, 2), (0, 0)),
]

HEVEN_W3_BASE_10 = [
    ((1, 0), (0, 2)),
    ((0, 0), (1, 0)),
    ((0, 2), (0, 0)),
]

# h-even, w=3, h>=4: swap (2,0) with e2=(1,1) (with (0,3) present).
HEVEN_W3_SWAP_20 = [
    ((0, 1), (2, 1)),
    ((2, 0), (0, 1)),
    ((1, 1), (2, 0)),
    ((0, 1), (1, 1)),
    ((2, 1), (0, 1)),
]

# h-even, w=4, h>=4: swap (3,0) with e1=(0,0) (with (0,3) present).
HEVEN_W4_SWAP_30 = [
    ((0, 1), (2, 0)),
    ((1, 0), (2, 1)),
    ((1, 1), (1, 0)),
    ((2, 0), (3, 1)),
    ((3, 0), (2, 0)),
    ((1, 0), (3, 0)),
    ((3, 1), (1, 0)),
    ((2, 0), (1, 1)),
    ((1, 0), (0, 1)),
    ((2, 1), (1, 0)),
]

# h=2, w>=5 odd: swap (0,1) with e2=(1,1) inside [0,3]x[0,1] (with (3,0) present).
H2_W5_SWAP_01 = [
    ((0, 1), (2, 0)),
    ((1, 0), (2, 1)),
    ((1, 1), (1, 0)),
    ((2, 0), (1, 1)),
    ((1, 0), (0, 1)),
    ((2, 1), (1, 0)),
]

# h-even, w=2, h=4 base swaps (L={(0,3),(0,1),(1,0)}, e1=(0,0), e2=(1,1)):
W2_H4_SWAP_03 = [
    ((1, 0), (0, 2)),
    ((0, 1), (1, 2)),
    ((1, 1), (0, 1)),
    ((0, 2), (1, 3)),
    ((0, 3), (0, 2)),
    ((0, 1), (0, 3)),
    ((1, 3), (0, 1)),
    ((0, 2), (1, 1)),
    ((0, 1), (1, 0)),
    ((1, 2), (0, 1)),
]

W2_H4_SWAP_01 = [
    ((1, 0), (0, 2)),
    ((0, 1), (1, 0)),
    ((0, 2), (0, 1)),
    ((1, 0), (0, 2)),
    ((0, 1), (1, 0)),
    ((0, 0), (0, 1)),
    ((0, 2), (0, 0)),
]

W2_H4_SWAP_10 = [
    ((1, 0), (0, 2)),
    ((0, 1), (1, 2)),
    ((1, 1), (0, 1)),
    ((0, 2), (1, 1)),
    ((0, 1), (1, 0)),
    ((1, 2), (0, 1)),
]

# h-even, w=2, h>=6 base swaps (with (0,5) present, e1=(0,0), e2=(1,1)):
W2_HEVEN_SWAP_01 = [
    ((0, 1), (0, 4)),
    ((1, 0), (0, 1)),
    ((0, 4), (0, 2)),
    ((0, 1), (1, 0)),
    ((0, 0), (0, 1)),
    ((0, 2), (0, 0)),
]

W2_HEVEN_SWAP_03 = [
    ((1, 0), (0, 2)),
    ((0, 1), (1, 2)),
    ((1, 1), (0, 1)),
    ((0, 2), (1, 3)),
    ((0, 3), (0, 2)),
    ((0, 1), (0, 3)),
    ((1, 3), (0, 1)),
    ((0, 2), (1, 1)),
    ((0, 1), (1, 0)),
    ((1, 2), (0, 1)),
]

W2_HEVEN_SWAP_10 = [
    ((1, 0), (0, 2)),
    ((0, 1), (1, 2)),
    ((1, 1), (0, 1)),
    ((0, 2), (1, 1)),
    ((0, 1), (1, 0)),
    ((1, 2), (0, 1)),
]

# h-odd, w=4 horizontal tail swaps:
HODD_W4_SWAP_20 = [
    ((2, 0), (1, 1)),
    ((0, 1), (2, 0)),
    ((1, 1), (0, 1)),
]

HODD_W4_SWAP_30 = [
    ((0, 0), (1, 1)),
    ((0, 1), (2, 1)),
    ((1, 0), (3, 1)),
    ((3, 0), (0, 1)),
    ((2, 1), (3, 0)),
    ((3, 1), (1, 0)),
    ((1, 1), (0, 0)),
]

# Step-1 tail swaps at the far right end of a horizontal staircase:
TAIL_END_SWAP_30 = [
    ((3, 0), (2, 1)),
    ((1, 1), (3, 0)),
    ((2, 1), (1, 1)),
]

TAIL_END_SWAP_40 = [
    ((1, 0), (2, 1)),
    ((1, 1), (3, 1)),
    ((2, 0), (4, 1)),
    ((4, 0), (1, 1)),
    ((3, 1), (4, 0)),
    ((4, 1), (2, 0)),
    ((2, 1), (1, 0)),
]


def swap_e1_e2_moves(w, h):
    if is_odd(h):
        if w == 2:
            return [((0, 1), (1, 2)), ((1, 1), (0, 1)), ((1, 2), (1, 1))]
        return [
            ((0, 0), (1, 1)),
            ((0, 1), (1, 2)),
            ((1, 0), (0, 1)),
            ((1, 2), (1, 0)),
            ((1, 1), (0, 0)),
        ]
    if h == 2:
        if w == 3:
            return [((0, 0), (2, 1)), ((1, 1), (0, 0)), ((2, 1), (1, 1))]
        return [((0, 0), (2, 0)), ((1, 1), (0, 0)), ((2, 0), (1, 1))]
    return [((0, 0), (0, 2)), ((1, 1), (0, 0)), ((0, 2), (1, 1))]


def norm_fwd_moves(w, h, p, q):
    """Valid span-preserving move sequence taking (p, q) -> (s1, s2) preserving labels."""
    s1, s2 = std_extras(w, h)
    if (p, q) == (s1, s2):
        return []
    if (p, q) == (s2, s1):
        return swap_e1_e2_moves(w, h)
    if p == s2:
        return [(q, s1)] + swap_e1_e2_moves(w, h)
    if q == s1:
        return [(p, s2)] + swap_e1_e2_moves(w, h)
    if p == s1:
        return [(q, s2)]
    if q == s2:
        return [(p, s1)]
    return [(p, s1), (q, s2)]


def norm_back_moves(w, h, p, q):
    """Valid span-preserving move sequence taking (s1, s2) -> (p, q) preserving labels,
    assuming p has >= 2 neighbors in L and q has >= 2 neighbors in L u {p}."""
    s1, s2 = std_extras(w, h)
    if (p, q) == (s1, s2):
        return []
    if (p, q) == (s2, s1):
        return swap_e1_e2_moves(w, h)
    if s1 == q:
        return swap_e1_e2_moves(w, h) + [(s2, p)]
    if s2 == p:
        return swap_e1_e2_moves(w, h) + [(s1, q)]
    if s1 == p:
        return [(s2, q)]
    if s2 == q:
        return [(s1, p)]
    return [(s1, p), (s2, q)]


def build_vertical_stair_swap(y_target, y_max, prefix_moves, start_y):
    t = 0
    yy = start_y
    while yy + 2 < y_target:
        t += 1
        yy += 2
    seq = list(prefix_moves)
    for k in range(t):
        seq.extend(shift_moves(STAIR_STEP, 0, start_y - 1 + 2 * k))
    pre = shift_moves(STAIR_PRE_TOP, 0, yy - 1)
    swap = shift_moves(STAIR_TOP_SWAP, 0, yy - 1)
    return seq + pre + swap + invert_moves(pre) + invert_moves(seq)


def build_eswap(w, h, target):
    L = canon_L(w, h)
    assert target in L
    tx, ty = target

    if h == 2:
        if w == 3:
            if target == (0, 1):
                return [((1, 0), (2, 1)), ((1, 1), (1, 0)), ((0, 1), (1, 1)), ((1, 0), (0, 1)), ((2, 1), (1, 0))]
            if target == (1, 0):
                return [((1, 0), (2, 1)), ((0, 0), (1, 0)), ((2, 1), (0, 0))]
            return [((0, 1), (2, 1)), ((2, 0), (0, 1)), ((1, 1), (2, 0)), ((0, 1), (1, 1)), ((2, 1), (0, 1))]
        if w == 4:
            tmap = {(0, 1): W2_H4_SWAP_10, (1, 0): W2_H4_SWAP_01, (3, 0): W2_H4_SWAP_03}
            return transpose_moves(tmap[target])
        if not is_odd(w):
            return transpose_moves(build_eswap(2, w, (ty, tx)))
        if target == (0, 1):
            return H2_W5_SWAP_01
        if target == (1, 0):
            return transpose_moves(W2_H4_SWAP_01)
        pre = [((0, 0), (2, 0))]
        if tx == w - 1:
            steps = []
            xx = 1
            while xx + 2 < w - 2:
                steps.extend(transpose_moves(shift_moves(STAIR_STEP, 0, xx - 1)))
                xx += 2
            tail = shift_moves(TAIL_END_SWAP_40, w - 5, 0)
            return pre + steps + tail + invert_moves(steps) + invert_moves(pre)
        if tx == w - 2:
            steps = []
            xx = 1
            while xx + 2 < w - 2:
                steps.extend(transpose_moves(shift_moves(STAIR_STEP, 0, xx - 1)))
                xx += 2
            tail = shift_moves(TAIL_END_SWAP_30, w - 5, 0)
            return pre + steps + tail + invert_moves(steps) + invert_moves(pre)
        t = 0
        xx = 1
        while xx + 2 < tx:
            t += 1
            xx += 2
        steps = []
        for k in range(t):
            steps.extend(transpose_moves(shift_moves(STAIR_STEP, 0, 2 * k)))
        pt = transpose_moves(shift_moves(STAIR_PRE_TOP, 0, xx - 1))
        sw = transpose_moves(shift_moves(STAIR_TOP_SWAP, 0, xx - 1))
        return pre + steps + pt + sw + invert_moves(pt) + invert_moves(steps) + invert_moves(pre)

    if w == 2:
        if is_odd(h):
            if target == (0, 0):
                return GADGET_E
            if target == (1, 0):
                return GADGET_D
            elev = []
            elev_rev = []
            y = 0
            ys = []
            while y + 2 < ty:
                elev.extend(shift_moves(ELEV_W2_ODD, 0, y))
                ys.append(y)
                y += 2
            for yy in reversed(ys):
                elev_rev.extend(shift_moves(ELEV_W2_ODD_REV, 0, yy))
            sw = shift_moves(GADGET_HE, 0, y)
            return elev + sw + elev_rev
        else:
            if h == 4:
                return {(0, 3): W2_H4_SWAP_03, (0, 1): W2_H4_SWAP_01, (1, 0): W2_H4_SWAP_10}[target]
            if target == (0, 1):
                return W2_HEVEN_SWAP_01
            if target == (0, 3):
                return W2_HEVEN_SWAP_03
            if target == (1, 0):
                return W2_HEVEN_SWAP_10
            return build_vertical_stair_swap(ty, h - 1, STAIR_START_HEVEN, 3)

    if is_odd(h):
        if tx == 0:
            if ty == 0:
                return GADGET_A
            if ty == 2:
                return GADGET_CORNER_LEG1
            return build_vertical_stair_swap(ty, h - 1, STAIR_START_HODD_W3, 2)
        if tx == 2:
            return transpose_moves(GADGET_CORNER_LEG1)
        if tx == 3:
            assert w == 4
            return HODD_W4_SWAP_30
        if is_odd(w) or tx <= w - 3:
            return transpose_moves(build_vertical_stair_swap(tx, w - 1, STAIR_START_HODD_W3, 2))
        pre = transpose_moves(STAIR_START_HODD_W3)
        steps = []
        xx = 2
        while xx + 2 < w - 2:
            steps.extend(transpose_moves(shift_moves(STAIR_STEP, 0, xx - 1)))
            xx += 2
        if tx == w - 2:
            tail = shift_moves(TAIL_END_SWAP_30, w - 5, 0)
        else:
            tail = shift_moves(TAIL_END_SWAP_40, w - 5, 0)
        return pre + steps + tail + invert_moves(steps) + invert_moves(pre)

    if target == (0, 1):
        return HEVEN_W3_BASE_01 if w == 3 else HEVEN_W3_SWAP_01
    if target == (1, 0):
        return HEVEN_W3_BASE_10 if w == 3 else HEVEN_W3_SWAP_10
    if tx == 0:
        if ty == 3:
            return W2_HEVEN_SWAP_03
        return build_vertical_stair_swap(ty, h - 1, STAIR_START_HEVEN, 3)
    if w == 3:
        assert target == (2, 0)
        return HEVEN_W3_SWAP_20
    if w == 4:
        assert target == (3, 0)
        return HEVEN_W4_SWAP_30
    pre = [((0, 0), (2, 0))]
    if tx == 3:
        if w == 5:
            sw = shift_moves(TAIL_END_SWAP_30, 0, 0)
            return pre + sw + invert_moves(pre)
        pt = transpose_moves(shift_moves(STAIR_PRE_TOP, 0, 0))
        sw = transpose_moves(shift_moves(STAIR_TOP_SWAP, 0, 0))
        return pre + pt + sw + invert_moves(pt) + invert_moves(pre)
    if is_odd(w) and tx >= w - 2:
        steps = []
        xx = 1
        while xx + 2 < w - 2:
            steps.extend(transpose_moves(shift_moves(STAIR_STEP, 0, xx - 1)))
            xx += 2
        if tx == w - 2:
            tail = shift_moves(TAIL_END_SWAP_30, w - 5, 0)
        else:
            tail = shift_moves(TAIL_END_SWAP_40, w - 5, 0)
        return pre + steps + tail + invert_moves(steps) + invert_moves(pre)
    t = 0
    xx = 1
    while xx + 2 < tx:
        t += 1
        xx += 2
    steps = []
    for k in range(t):
        steps.extend(transpose_moves(shift_moves(STAIR_STEP, 0, 2 * k)))
    pt = transpose_moves(shift_moves(STAIR_PRE_TOP, 0, xx - 1))
    sw = transpose_moves(shift_moves(STAIR_TOP_SWAP, 0, xx - 1))
    return pre + steps + pt + sw + invert_moves(pt) + invert_moves(steps) + invert_moves(pre)


def bfs_perms(start, all_box_pts, max_states=100000):
    n = len(start)
    seen = {start}
    q = deque([start])
    while q and len(seen) < max_states:
        st = q.popleft()
        occ = set(st)
        empties = [p for p in all_box_pts if p not in occ]
        for i in range(n):
            sx, sy = st[i]
            for dx, dy in empties:
                cnt = 0
                for ex, ey in DIRS:
                    nb = (dx + ex, dy + ey)
                    if nb in occ and nb != (sx, sy):
                        cnt += 1
                if cnt >= 2:
                    nst = st[:i] + ((dx, dy),) + st[i + 1:]
                    if nst not in seen:
                        seen.add(nst)
                        q.append(nst)
    assert len(seen) < max_states, "BFS hit state cap"
    pos_set = set(start)
    perms = [st for st in seen if set(st) == pos_set]
    return len(seen), perms


def suite_1_lemma1():
    pts = [(x, y) for y in range(3) for x in range(2)]
    start = ((0, 0), (1, 0), (0, 1), (1, 1), (0, 2))
    ns, perms = bfs_perms(start, pts, max_states=5000)
    assert ns == 720 and len(perms) == 120
    box = (0, 1, 0, 2)
    seen = {start}
    q = deque([start])
    while q:
        st = q.popleft()
        assert span_is_box(st, box)
        occ = set(st)
        empties = [p for p in pts if p not in occ]
        for i in range(5):
            sx, sy = st[i]
            for dx, dy in empties:
                cnt = 0
                for ex, ey in DIRS:
                    nb = (dx + ex, dy + ey)
                    if nb in occ and nb != (sx, sy):
                        cnt += 1
                if cnt >= 2:
                    nst = st[:i] + ((dx, dy),) + st[i + 1:]
                    if nst not in seen:
                        seen.add(nst)
                        q.append(nst)
    assert len(seen) == 720
    print("Suite 1 PASS: Lemma 1 (2x3 5-coin full S_5, 120/120 perms, 720 span-preserving states)")


def suite_2_lemma2_and_thm2():
    checked = 0
    for w in range(2, 9):
        for h in range(2, 9):
            if w == 2 and h == 2:
                continue
            pts = [(x, y) for y in range(h) for x in range(w)]
            seen = {pts[0]}
            q = deque([pts[0]])
            while q:
                u = q.popleft()
                for v in pts:
                    if v not in seen and manhattan(u, v) >= 2:
                        seen.add(v)
                        q.append(v)
            assert len(seen) == len(pts), f"Gbar disconnected for {w}x{h}"
            checked += 1

    # Explicit B3 verification: ordered cover Q_1..Q_m with hole path gamma wholly inside U_k!
    cover_checks = 0
    for w in range(2, 7):
        for h in range(2, 7):
            if w == 2 and h == 2:
                continue
            box = (0, w - 1, 0, h - 1)
            pts = [(x, y) for y in range(h) for x in range(w)]
            # Test corner and interior hole positions
            holes = [(0, 0), (w - 1, h - 1), (1, 1)]
            for u0 in holes:
                # Build grid of 2x3 subrectangles (if h >= 3) or 3x2 (if h == 2)
                if h >= 3:
                    origins = [(x, y) for x in range(w - 1) for y in range(h - 2)]
                    def cells_of(ox, oy):
                        return {(x, y) for x in range(ox, ox + 2) for y in range(oy, oy + 3)}
                else:
                    origins = [(x, y) for x in range(w - 2) for y in range(h - 1)]
                    def cells_of(ox, oy):
                        return {(x, y) for x in range(ox, ox + 3) for y in range(oy, oy + 2)}
                # Pick starting origin containing u0, BFS in origin grid
                start_orig = next(o for o in origins if u0 in cells_of(o[0], o[1]))
                orig_set = set(origins)
                order = [start_orig]
                vis_o = {start_orig}
                oq = deque([start_orig])
                while oq:
                    ox, oy = oq.popleft()
                    for dx, dy in DIRS:
                        no = (ox + dx, oy + dy)
                        if no in orig_set and no not in vis_o:
                            vis_o.add(no)
                            order.append(no)
                            oq.append(no)
                assert len(order) == len(origins)
                U = set(cells_of(order[0][0], order[0][1]))
                start_coins = [p for p in pts if p != u0]
                for o in order[1:]:
                    Q = cells_of(o[0], o[1])
                    inter = sorted(U & Q)
                    assert len(inter) >= 3
                    u_dst = inter[0]
                    # Shortest path from u0 to u_dst in Gbar_{U} (wholly inside U!)
                    par = {u0: None}
                    pq = deque([u0])
                    while pq and u_dst not in par:
                        cur = pq.popleft()
                        for nxt in U:
                            if nxt not in par and manhattan(cur, nxt) >= 2:
                                par[nxt] = cur
                                pq.append(nxt)
                    assert u_dst in par, f"Gbar_U disconnected at {w}x{h}"
                    path = []
                    cur = u_dst
                    while cur is not None:
                        path.append(cur)
                        cur = par[cur]
                    path.reverse()
                    # Hole moves u0 -> p1 -> p2 -> ... -> u_dst correspond to coin moves (p1->u0), (p2->p1), ...
                    gamma = [(path[i + 1], path[i]) for i in range(len(path) - 1)]
                    mid = apply_moves(start_coins, gamma, box, check_span=True)
                    back = apply_moves(mid, invert_moves(gamma), box, check_span=True)
                    assert back == tuple(start_coins)
                    # Check coins outside U fixed pointwise, and S = tau^{-1}(Q \ {u_dst}) covers Q \ U & meets U \ {u0}!
                    pos_to_orig = {mid[i]: start_coins[i] for i in range(len(start_coins))}
                    for p in Q - U:
                        assert pos_to_orig[p] == p
                    S = {pos_to_orig[p] for p in Q if p != u_dst}
                    assert len(S & (U - {u0})) >= 2
                    assert (U - {u0}) | S == (U | Q) - {u0}
                    U = U | Q
                assert U == set(pts)
                cover_checks += 1

    # 3x3 1-hole odd perm check
    pts33 = [(x, y) for y in range(3) for x in range(3)]
    s33 = tuple(p for p in pts33 if p != (2, 2))
    idx = {p: k for k, p in enumerate(s33)}
    seen = {s33}
    q = deque([s33])
    found_odd = False
    while q and not found_odd:
        st = q.popleft()
        occ = set(st)
        empties = [p for p in pts33 if p not in occ]
        for i in range(8):
            sx, sy = st[i]
            for dx, dy in empties:
                cnt = 0
                for ex, ey in DIRS:
                    nb = (dx + ex, dy + ey)
                    if nb in occ and nb != (sx, sy):
                        cnt += 1
                if cnt >= 2:
                    nst = st[:i] + ((dx, dy),) + st[i + 1:]
                    if nst not in seen:
                        assert span_is_box(nst, (0, 2, 0, 2))
                        seen.add(nst)
                        q.append(nst)
                        if set(nst) == set(s33):
                            p = [idx[x] for x in nst]
                            inv = 0
                            for a in range(8):
                                for b in range(a + 1, 8):
                                    if p[a] > p[b]:
                                        inv += 1
                            if is_odd(inv):
                                found_odd = True
                                break
            if found_odd:
                break
    assert found_odd
    print(f"Suite 2 PASS: Lemma 2 & Thm 2 (Gbar_R connected {checked} rects; {cover_checks} U_k-path covers; 3x3 odd perm)")


def suite_3_main_theorem():
    total_rects = 0
    total_swaps = 0
    max_moves = 0
    for w in range(2, 12):
        for h in range(2, 12):
            if w == 2 and h == 2:
                continue
            box = (0, w - 1, 0, h - 1)
            L = canon_L(w, h)
            e1, e2 = std_extras(w, h)
            start = tuple(L) + (e1, e2)
            assert span_is_box(L, box), f"canon_L span fail {w}x{h}"
            nL = len(L)
            emoves = swap_e1_e2_moves(w, h)
            efin = apply_moves(start, emoves, box, check_span=True)
            exp_e = tuple(L) + (e2, e1)
            assert efin == exp_e, f"e-swap fail {w}x{h}: {efin} != {exp_e}"
            for idx, c in enumerate(L):
                moves = build_eswap(w, h, c)
                fin = apply_moves(start, moves, box, check_span=True)
                exp1 = list(start)
                exp1[idx], exp1[nL] = exp1[nL], exp1[idx]
                exp2 = list(start)
                exp2[idx], exp2[nL + 1] = exp2[nL + 1], exp2[idx]
                assert fin == tuple(exp1) or fin == tuple(exp2), (
                    f"FAIL {w}x{h} target={c} (idx={idx}): fin={fin}, start={start}"
                )
                total_swaps += 1
                if len(moves) > max_moves:
                    max_moves = len(moves)
            total_rects += 1

    # B1 regression: FULL ROUND-TRIP normalization (p,q) -> (s1,s2) -> permute -> (p,q)
    # across ALL sequentially 2-adjacent pairs (p, q) in R \ L for 2 <= w, h <= 6!
    roundtrip_checks = 0
    for w in range(2, 7):
        for h in range(2, 7):
            if w == 2 and h == 2:
                continue
            box = (0, w - 1, 0, h - 1)
            L = canon_L(w, h)
            Lset = set(L)
            s1, s2 = std_extras(w, h)
            rest = [(x, y) for y in range(h) for x in range(w) if (x, y) not in Lset]
            for p in rest:
                deg_p = sum(1 for dx, dy in DIRS if (p[0] + dx, p[1] + dy) in Lset)
                if deg_p < 2:
                    continue
                Lp = Lset | {p}
                for q in rest:
                    if q == p:
                        continue
                    deg_q = sum(1 for dx, dy in DIRS if (q[0] + dx, q[1] + dy) in Lp)
                    if deg_q < 2:
                        continue
                    start = tuple(L) + (p, q)
                    fwd = norm_fwd_moves(w, h, p, q)
                    back = norm_back_moves(w, h, p, q)
                    # Check exact round-trip of (e1, e2) swap at (p, q)
                    sw_e = fwd + swap_e1_e2_moves(w, h) + back
                    fin_e = apply_moves(start, sw_e, box, check_span=True)
                    assert fin_e == tuple(L) + (q, p), f"roundtrip e-swap fail {w}x{h} {(p,q)}"
                    # Check exact round-trip of corner e-swap at (p, q)
                    c0 = L[0]
                    sw_c = fwd + build_eswap(w, h, c0) + back
                    fin_c = apply_moves(start, sw_c, box, check_span=True)
                    nL = len(L)
                    exp1 = list(start)
                    exp1[0], exp1[nL] = exp1[nL], exp1[0]
                    exp2 = list(start)
                    exp2[0], exp2[nL + 1] = exp2[nL + 1], exp2[0]
                    assert fin_c == tuple(exp1) or fin_c == tuple(exp2), f"roundtrip c-swap fail {w}x{h} {(p,q)}"
                    roundtrip_checks += 1

    # B1 negative control: non-2-adjacent (p, q) = ((w-1,h-1),(w-2,h-2)) on odd w,h >= 3 has deg 0!
    for w, h in ((3, 3), (5, 5)):
        L = canon_L(w, h)
        C_bad = set(L) | {(w - 1, h - 1), (w - 2, h - 2)}
        for u in C_bad:
            deg = sum(1 for dx, dy in DIRS if (u[0] + dx, u[1] + dy) in C_bad)
            assert deg == 0, f"expected deg 0 on {w}x{h}"
    pts33 = [(x, y) for y in range(3) for x in range(3)]
    s33_bad = tuple(canon_L(3, 3)) + ((2, 2), (1, 1))
    ns_bad, perms_bad = bfs_perms(s33_bad, pts33, max_states=20000)
    assert ns_bad == 11061 and len(perms_bad) == 1

    print(
        f"Suite 3 PASS: Main Theorem verified ({total_rects} rects, {total_swaps} e-swaps max_len={max_moves}; "
        f"{roundtrip_checks} seq-2-adj round-trips; 3x3 deg-0 neg control: 1/120 perm in {ns_bad} states)"
    )


class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[ra] = rb

    def num_components(self):
        return len({self.find(x) for x in self.parent})


def pair_rev(step_list):
    """Build (fwd, rev) where each item is (m,) or (m_refill, m_roll) [reversed as m_refill then m_roll]."""
    fwd, rev = [], []
    for item in step_list:
        fwd.extend(item)
    for item in reversed(step_list):
        if len(item) == 1:
            m = item[0]
            rev.append((m[1], m[0]))
        else:
            m_ref, m_rol = item
            rev.append((m_ref[1], m_ref[0]))
            rev.append((m_rol[1], m_rol[0]))
    return fwd, rev


def suite_4_intermediate_canonical():
    """B4 verification: ALL intermediate DDV row-major canonical densities |L|+3 <= n_R <= wh-2
    for 2 <= w, h <= 9, (w, h) != (2, 2) (1,316 configurations!)."""

    def add_clique_5(uf, occ_set, box_Q):
        x0, x1, y0, y1 = box_Q
        assert (x1 - x0 + 1) * (y1 - y0 + 1) == 6
        in_q = [(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1) if (x, y) in occ_set]
        assert len(in_q) == 5 and span_is_box(in_q, box_Q)
        for p in in_q[1:]:
            uf.union(in_q[0], p)

    def conj_clique_5(uf, start_occ, setup, box_Q, rect_box, rev=None):
        start_list = sorted(start_occ)
        fin = apply_moves(start_list, setup, rect_box, check_span=True)
        pos_to_orig = {fin[i]: start_list[i] for i in range(len(start_list))}
        x0, x1, y0, y1 = box_Q
        in_q = [(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1) if (x, y) in pos_to_orig]
        assert len(in_q) == 5
        if rev is None:
            rev = invert_moves(setup)
        back = apply_moves(fin, rev, rect_box, check_span=True)
        assert back == tuple(start_list)
        origs = [pos_to_orig[p] for p in in_q]
        for o in origs[1:]:
            uf.union(origs[0], o)

    def conj_swap(uf, start_occ, setup, local, rect_box, rev=None):
        start_list = sorted(start_occ)
        if rev is None:
            rev = invert_moves(setup)
        fin = apply_moves(start_list, list(setup) + list(local) + list(rev), rect_box, check_span=True)
        assert set(fin) == start_occ
        moved = [i for i in range(len(start_list)) if fin[i] != start_list[i]]
        assert len(moved) == 2
        a, b = start_list[moved[0]], start_list[moved[1]]
        assert fin[moved[0]] == b and fin[moved[1]] == a
        uf.union(a, b)

    # First verify sequential 2-adjacency of DDV row-major canonical order for 2 <= w, h <= 11
    for w in range(2, 12):
        for h in range(2, 12):
            if w == 2 and h == 2:
                continue
            L = canon_L(w, h)
            occ = set(L)
            extra = [(x, y) for y in range(h) for x in range(w) if (x, y) not in occ]
            for z in extra:
                cnt = sum(1 for dx, dy in DIRS if (z[0] + dx, z[1] + dy) in occ)
                assert cnt >= 2
                occ.add(z)

    total_densities = 0
    for w in range(2, 10):
        for h in range(2, 10):
            if w == 2 and h == 2:
                continue
            box = (0, w - 1, 0, h - 1)
            L = canon_L(w, h)
            Lset = set(L)
            extra = [(x, y) for y in range(h) for x in range(w) if (x, y) not in Lset]
            for k in range(3, len(extra) - 1):
                Z = extra[:k]
                C = Lset | set(Z)
                u0 = extra[k]
                xu, yu = u0
                uf = UnionFind(C)

                if yu == 0:
                    for i in range(k - 1):
                        conj_swap(uf, C, [], [(Z[i], u0), (Z[i + 1], Z[i]), (u0, Z[i + 1])], box)
                    if not is_odd(h):
                        setup_far = [(Z[k - 1], (1, 1))]
                        conj_clique_5(uf, C, setup_far, (0, 2, 0, 1), box)
                        if h >= 4:
                            for c in canon_L(2, h):
                                if c[0] == 0 and c[1] >= 3:
                                    conj_swap(uf, C, setup_far, build_eswap(2, h, c), box)
                        roll = list(setup_far)
                        for a in range(0, xu - 4):
                            roll.append(((a, 1), (a + 2, 1)))
                            if a + 3 < xu - 2:
                                conj_clique_5(uf, C, roll, (a + 1, a + 3, 0, 1), box)
                        steps_spec = [((Z[k - 1], (1, 1)),), (((0, 0), (2, 1)),)]
                        for a in range(1, xu - 4):
                            steps_spec.append((((a, 1), (a + 2, 1)),))
                        steps_spec.append(((Z[1], (xu - 2, 0)), ((xu - 4, 1), (xu - 2, 1))))
                        fwd2, rev2 = pair_rev(steps_spec)
                        conj_clique_5(uf, C, fwd2, (xu - 3, xu - 1, 0, 1), box, rev=rev2)
                        stair_fwd = fwd2 + [((xu - 3, 1), (xu - 1, 1)), ((xu - 2, 0), (xu, 0))]
                        stair_rev = [((xu, 0), (xu - 2, 0)), ((xu - 1, 1), (xu - 3, 1))] + rev2
                        rem_x = sorted(x for (x, y) in L if y == 0 and x > xu)
                        ox = xu - 2
                        for tx in rem_x:
                            if tx in (w - 1, w - 2) and is_odd(w + h):
                                st, xx = [], ox + 1
                                while xx + 2 < w - 2:
                                    st.extend(transpose_moves(shift_moves(STAIR_STEP, 0, xx - 1)))
                                    xx += 2
                                tail = shift_moves(TAIL_END_SWAP_40 if tx == w - 1 else TAIL_END_SWAP_30, w - 5, 0)
                                conj_swap(uf, C, stair_fwd + st, tail, box, rev=invert_moves(st) + stair_rev)
                            else:
                                st, xx = [], ox + 1
                                while xx + 2 < tx:
                                    st.extend(transpose_moves(shift_moves(STAIR_STEP, 0, xx - 1)))
                                    xx += 2
                                pt = transpose_moves(shift_moves(STAIR_PRE_TOP, 0, xx - 1))
                                sw = transpose_moves(shift_moves(STAIR_TOP_SWAP, 0, xx - 1))
                                conj_swap(uf, C, stair_fwd + st + pt, sw, box, rev=invert_moves(pt) + invert_moves(st) + stair_rev)
                    else:
                        setup_h = [(Z[k - 1], (0, 1)), (Z[k - 2], (1, 1))]
                        conj_clique_5(uf, C, setup_h, (0, 2, 0, 1), box)
                        for ty in range(2, h, 2):
                            elev, elev_rev, y, ys = [], [], 0, []
                            while y + 2 < ty:
                                elev.extend(shift_moves(ELEV_W2_ODD, 0, y))
                                ys.append(y)
                                y += 2
                            for yy in reversed(ys):
                                elev_rev.extend(shift_moves(ELEV_W2_ODD_REV, 0, yy))
                            sw = shift_moves(GADGET_HE, 0, y)
                            conj_swap(uf, C, setup_h + elev, sw, box, rev=elev_rev + invert_moves(setup_h))
                        steps_spec = [((Z[k - 1], (0, 1)),), ((Z[k - 2], (1, 1)),)]
                        for a in range(0, xu - 6):
                            steps_spec.append((((a, 1), (a + 2, 1)),))
                            if a + 3 < xu - 4:
                                ft, rt = pair_rev(steps_spec)
                                conj_clique_5(uf, C, ft, (a + 1, a + 3, 0, 1), box, rev=rt)
                        steps_spec.append(((Z[0], (xu - 4, 0)), ((xu - 6, 1), (xu - 4, 1))))
                        ft, rt = pair_rev(steps_spec)
                        conj_clique_5(uf, C, ft, (xu - 5, xu - 3, 0, 1), box, rev=rt)
                        steps_spec.append((((xu - 5, 1), (xu - 3, 1)),))
                        steps_spec.append((((xu - 4, 0), (xu - 2, 0)), ((xu - 4, 1), (xu - 2, 1))))
                        fwd2, rev2 = pair_rev(steps_spec)
                        conj_clique_5(uf, C, fwd2, (xu - 3, xu - 1, 0, 1), box, rev=rev2)
                        stair_fwd = fwd2 + [((xu - 3, 1), (xu - 1, 1)), ((xu - 2, 0), (xu, 0))]
                        stair_rev = [((xu, 0), (xu - 2, 0)), ((xu - 1, 1), (xu - 3, 1))] + rev2
                        rem_x = sorted(x for (x, y) in L if y == 0 and x > xu)
                        ox = xu - 2
                        for tx in rem_x:
                            if tx in (w - 1, w - 2) and is_odd(w + h):
                                st, xx = [], ox + 1
                                while xx + 2 < w - 2:
                                    st.extend(transpose_moves(shift_moves(STAIR_STEP, 0, xx - 1)))
                                    xx += 2
                                tail = shift_moves(TAIL_END_SWAP_40 if tx == w - 1 else TAIL_END_SWAP_30, w - 5, 0)
                                conj_swap(uf, C, stair_fwd + st, tail, box, rev=invert_moves(st) + stair_rev)
                            else:
                                st, xx = [], ox + 1
                                while xx + 2 < tx:
                                    st.extend(transpose_moves(shift_moves(STAIR_STEP, 0, xx - 1)))
                                    xx += 2
                                pt = transpose_moves(shift_moves(STAIR_PRE_TOP, 0, xx - 1))
                                sw = transpose_moves(shift_moves(STAIR_TOP_SWAP, 0, xx - 1))
                                conj_swap(uf, C, stair_fwd + st + pt, sw, box, rev=invert_moves(pt) + invert_moves(st) + stair_rev)

                elif yu == 1:
                    if xu == 0:
                        for i in range(k - 1):
                            conj_swap(uf, C, [], [(Z[i], u0), (Z[i + 1], Z[i]), (u0, Z[i + 1])], box)
                        setup = [(Z[k - 1], (0, 1)), (Z[k - 2], (1, 1))]
                        conj_clique_5(uf, C, setup, (0, 2, 0, 1), box)
                        for ty in range(2, h, 2):
                            elev, elev_rev, y, ys = [], [], 0, []
                            while y + 2 < ty:
                                elev.extend(shift_moves(ELEV_W2_ODD, 0, y))
                                ys.append(y)
                                y += 2
                            for yy in reversed(ys):
                                elev_rev.extend(shift_moves(ELEV_W2_ODD_REV, 0, yy))
                            sw = shift_moves(GADGET_HE, 0, y)
                            conj_swap(uf, C, setup + elev, sw, box, rev=elev_rev + invert_moves(setup))
                        x_e1, x_e2 = Z[k - 2][0], Z[k - 1][0]
                        steps_spec = [((Z[k - 1], (0, 1)),), ((Z[k - 2], (1, 1)),)]
                        for a in range(0, x_e1 - 2):
                            steps_spec.append((((a, 1), (a + 2, 1)),))
                            if a + 3 < x_e1:
                                ft, rt = pair_rev(steps_spec)
                                conj_clique_5(uf, C, ft, (a + 1, a + 3, 0, 1), box, rev=rt)
                        steps_spec.append(((Z[0], (x_e1, 0)), ((x_e1 - 2, 1), (x_e1, 1))))
                        ft, rt = pair_rev(steps_spec)
                        conj_clique_5(uf, C, ft, (x_e1 - 1, x_e1 + 1, 0, 1), box, rev=rt)
                        steps_spec.append((((x_e1 - 1, 1), (x_e1 + 1, 1)),))
                        steps_spec.append((((x_e1, 0), (x_e2, 0)), ((x_e1, 1), (x_e2, 1))))
                        ft, rt = pair_rev(steps_spec)
                        conj_clique_5(uf, C, ft, (x_e2 - 1, x_e2 + 1, 0, 1), box, rev=rt)
                        for a in range(x_e2 - 1, w - 3):
                            steps_spec.append((((a, 1), (a + 2, 1)),))
                            ft, rt = pair_rev(steps_spec)
                            conj_clique_5(uf, C, ft, (a + 1, a + 3, 0, 1), box, rev=rt)
                    elif xu == 1:
                        z_row0 = [z for z in Z if z[1] == 0]
                        z_far = z_row0[-1]
                        setup = [(z_far, (1, 1))]
                        conj_clique_5(uf, C, setup, (0, 2, 0, 1), box)
                        if is_odd(h):
                            for ty in range(2, h, 2):
                                elev, elev_rev, y, ys = [], [], 0, []
                                while y + 2 < ty:
                                    elev.extend(shift_moves(ELEV_W2_ODD, 0, y))
                                    ys.append(y)
                                    y += 2
                                for yy in reversed(ys):
                                    elev_rev.extend(shift_moves(ELEV_W2_ODD_REV, 0, yy))
                                sw = shift_moves(GADGET_HE, 0, y)
                                conj_swap(uf, C, setup + elev, sw, box, rev=elev_rev + invert_moves(setup))
                        elif h >= 4:
                            for c in canon_L(2, h):
                                if c[0] == 0 and c[1] >= 3:
                                    conj_swap(uf, C, setup, build_eswap(2, h, c), box)
                        xf = z_far[0]
                        steps_spec = [((z_far, (1, 1)),)]
                        for a in range(0, xf - 2):
                            steps_spec.append((((a, 1), (a + 2, 1)),))
                            if a + 3 < xf:
                                ft, rt = pair_rev(steps_spec)
                                conj_clique_5(uf, C, ft, (a + 1, a + 3, 0, 1), box, rev=rt)
                        refill = z_row0[1] if (not is_odd(h)) else z_row0[0]
                        steps_spec.append(((refill, z_far), ((xf - 2, 1), (xf, 1))))
                        ft, rt = pair_rev(steps_spec)
                        conj_clique_5(uf, C, ft, (xf - 1, xf + 1, 0, 1), box, rev=rt)
                        for a in range(xf - 1, w - 3):
                            steps_spec.append((((a, 1), (a + 2, 1)),))
                            ft, rt = pair_rev(steps_spec)
                            conj_clique_5(uf, C, ft, (a + 1, a + 3, 0, 1), box, rev=rt)
                    else:
                        sub_pts = [(x, y) for x in range(xu + 1) for y in range(2) if (x, y) != u0]
                        assert all(p in C for p in sub_pts) and len(sub_pts) == 2 * (xu + 1) - 1
                        for p in sub_pts[1:]:
                            uf.union(sub_pts[0], p)
                        roll = []
                        for a in range(xu - 2, w - 3):
                            roll.append(((a, 1), (a + 2, 1)))
                            conj_clique_5(uf, C, roll, (a + 1, a + 3, 0, 1), box)
                        if is_odd(h):
                            for ty in range(2, h, 2):
                                elev, elev_rev, y, ys = [], [], 0, []
                                while y + 2 < ty:
                                    elev.extend(shift_moves(ELEV_W2_ODD, 0, y))
                                    ys.append(y)
                                    y += 2
                                for yy in reversed(ys):
                                    elev_rev.extend(shift_moves(ELEV_W2_ODD_REV, 0, yy))
                                sw = shift_moves(GADGET_HE, 0, y)
                                conj_swap(uf, C, elev, sw, box, rev=elev_rev)
                        elif h >= 4:
                            for c in canon_L(2, h):
                                if c[0] == 0 and c[1] >= 3:
                                    conj_swap(uf, C, [], build_eswap(2, h, c), box)

                else:
                    B_pts = [(x, y) for x in range(w) for y in range(yu)]
                    assert all(p in C for p in B_pts)
                    if w == 2 and yu == 2:
                        assert xu == 1
                        add_clique_5(uf, C, (0, 1, 0, 2))
                    else:
                        non_adj_B = [p for p in B_pts if manhattan(p, u0) >= 2]
                        assert len(non_adj_B) >= 2
                        for v in non_adj_B[:2]:
                            apply_moves(sorted(C), [(v, u0)], box, check_span=True)
                            rem_B = [p for p in B_pts if p != v]
                            for p in rem_B[1:]:
                                uf.union(rem_B[0], p)
                        if xu >= 1:
                            add_clique_5(uf, C, (xu - 1, xu, yu - 2, yu))
                            v_b = (xu, yu - 2)
                            for x in range(xu - 1):
                                conj_swap(uf, C, [], [((x, yu), u0), (v_b, (x, yu)), (u0, v_b)], box)
                    up_ys = sorted(y for (x, y) in L if x == 0 and y > yu)
                    if up_ys:
                        y1 = up_ys[0]
                        if y1 == yu + 1:
                            if xu >= 2:
                                setup_up, rev_up = [], []
                            elif xu == 1:
                                setup_up, rev_up = [((0, yu - 2), (1, yu))], [((1, yu), (0, yu - 2))]
                            else:
                                setup_up = [((1, yu - 2), (0, yu)), ((0, yu - 2), (1, yu))]
                                rev_up = [((0, yu), (1, yu - 2)), ((1, yu), (0, yu - 2))]
                            for ty in up_ys:
                                elev, elev_rev, y, ys = [], [], yu - 1, []
                                while y + 2 < ty:
                                    elev.extend(shift_moves(ELEV_W2_ODD, 0, y))
                                    ys.append(y)
                                    y += 2
                                for yy in reversed(ys):
                                    elev_rev.extend(shift_moves(ELEV_W2_ODD_REV, 0, yy))
                                sw = shift_moves(GADGET_HE, 0, y)
                                conj_swap(uf, C, setup_up + elev, sw, box, rev=elev_rev + rev_up)
                        else:
                            assert y1 == yu + 2 and xu >= 1
                            if xu == 1:
                                setup_up = shift_moves(ELEV_W2_ODD, 0, yu - 2)
                                rev_up = shift_moves(ELEV_W2_ODD_REV, 0, yu - 2)
                            else:
                                setup_up = [((0, yu - 1), (0, yu + 1)), ((1, yu - 1), (1, yu + 1))]
                                rev_up = [((1, yu + 1), (1, yu - 1)), ((0, yu + 1), (0, yu - 1))]
                            for ty in up_ys:
                                elev, elev_rev, y, ys = [], [], yu, []
                                while y + 2 < ty:
                                    elev.extend(shift_moves(ELEV_W2_ODD, 0, y))
                                    ys.append(y)
                                    y += 2
                                for yy in reversed(ys):
                                    elev_rev.extend(shift_moves(ELEV_W2_ODD_REV, 0, yy))
                                sw = shift_moves(GADGET_HE, 0, y)
                                conj_swap(uf, C, setup_up + elev, sw, box, rev=elev_rev + rev_up)

                assert uf.num_components() == 1, f"disconnected at {w}x{h} k={k}"
                total_densities += 1

    print(f"Suite 4 PASS: Theorem 3 verified across all {total_densities} intermediate canonical densities (2<=w,h<=9)")


def suite_5_obstructions():
    # 1. Single 2x2: 4 coins, 0 moves
    pts22 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    s22 = ((0, 0), (1, 1), (0, 1), (1, 0))
    ns22, perms22 = bfs_perms(s22, pts22)
    assert ns22 == 1 and len(perms22) == 1

    # 2. R1 = 1x3, R2 = 2x2 (6 coins): exact orbit sets verified (fixing N2!)
    pts1 = [(0, 0), (0, 1), (0, 2), (10, 0), (10, 1), (11, 0), (11, 1)]
    s1 = ((0, 0), (0, 2), (10, 0), (11, 1), (10, 1), (11, 0))
    ns1, perms1 = bfs_perms(s1, pts1)
    orb_sets1 = [frozenset(st[i] for st in perms1) for i in range(6)]
    exp_orbs1 = [
        frozenset(((0, 0),)),
        frozenset(((0, 2),)),
        frozenset(((10, 0), (11, 1))),
        frozenset(((10, 0), (11, 1))),
        frozenset(((10, 1), (11, 0))),
        frozenset(((10, 1), (11, 0))),
    ]
    assert ns1 == 52 and len(perms1) == 4 and orb_sets1 == exp_orbs1

    # 3. R1 = 1x5, R2 = 2x2 (7 coins, B2a obstruction!): 10,716 states, 4 perms, (0,2) trapped!
    pts15 = [(0, y) for y in range(5)] + [(10, 0), (10, 1), (11, 0), (11, 1)]
    s15 = ((0, 0), (0, 2), (0, 4), (10, 0), (11, 1), (10, 1), (11, 0))
    ns15, perms15 = bfs_perms(s15, pts15, max_states=30000)
    orbs15 = sorted(len(set(st[i] for st in perms15)) for i in range(7))
    assert ns15 == 10716 and len(perms15) == 4 and orbs15 == [1, 1, 1, 2, 2, 2, 2]
    assert {st[1] for st in perms15} == {(0, 2)}

    # 4. R1 = 2x2, R2 = 2x2 (6 coins): 24/720 perms preserving 3 diagonal pairs
    pts2 = [(0, 0), (0, 1), (1, 0), (1, 1), (10, 0), (10, 1), (11, 0), (11, 1)]
    s2 = ((0, 0), (1, 1), (10, 0), (11, 1), (10, 1), (11, 0))
    ns2, perms2 = bfs_perms(s2, pts2)
    idx2 = {p: k for k, p in enumerate(s2)}
    pairs = {frozenset((0, 1)), frozenset((2, 3)), frozenset((4, 5))}
    for st in perms2:
        perm = [idx2[p] for p in st]
        img_pairs = {frozenset((perm[0], perm[1])), frozenset((perm[2], perm[3])), frozenset((perm[4], perm[5]))}
        assert img_pairs == pairs
    assert ns2 == 1248 and len(perms2) == 24

    # 5. Even-half-perimeter perimeter-bottleneck check on 3x3 and 2x4 (m = 3):
    # Every 3-coin spanning set B has 0 edges, and adding any 2-adjacent s1 leaves 0 coins of B removable or movable!
    for w2, h2 in ((3, 3), (2, 4)):
        b2 = (0, w2 - 1, 0, h2 - 1)
        pts = [(x, y) for x in range(w2) for y in range(h2)]
        span_m = {frozenset(c) for c in combinations(pts, 3) if span_is_box(c, b2)}
        for B in span_m:
            # Independent set check
            for a, b in combinations(B, 2):
                assert manhattan(a, b) >= 2
            for s1 in pts:
                if s1 in B:
                    continue
                deg = sum(1 for dx, dy in DIRS if (s1[0] + dx, s1[1] + dy) in B)
                if deg >= 2:
                    S = B | {s1}
                    for x in B:
                        assert (S - {x}) not in span_m
                        for dst in pts:
                            if dst not in S:
                                d2 = sum(1 for dx, dy in DIRS if (dst[0] + dx, dst[1] + dy) in (S - {x}))
                                if d2 >= 2:
                                    assert not span_is_box((S - {x}) | {dst}, b2)

    # 6. Positive contrast: R1 = 1x4, R2 = 2x2 -> full S_5 on non-endpoints (120/120 perms)
    pts3 = [(0, 0), (0, 1), (0, 2), (0, 3), (10, 0), (10, 1), (11, 0), (11, 1)]
    s3 = ((0, 0), (0, 3), (0, 2), (10, 0), (11, 1), (10, 1), (11, 0))
    ns3, perms3 = bfs_perms(s3, pts3)
    orbs3 = sorted(len(set(st[i] for st in perms3)) for i in range(7))
    assert ns3 == 1920 and len(perms3) == 120 and orbs3 == [1, 1, 5, 5, 5, 5, 5]

    print(
        "Suite 5 PASS: Obstructions verified "
        "(2x2: 1; 1x3+2x2: 52/4 exact orbits; 1x5+2x2: 10716/4 trapped (0,2); "
        "2x2+2x2: 1248/24; 3x3 & 2x4 bottleneck exact; 1x4+2x2: 1920/120)"
    )


def suite_6_cross_component():
    def multi_ok(occ, boxes):
        for b in boxes:
            sub = [p for p in occ if b[0] <= p[0] <= b[1] and b[2] <= p[1] <= b[3]]
            if not span_is_box(sub, b):
                return False
        return True

    def check_multi(start, moves, boxes):
        pos = list(start)
        occ_to_idx = {p: i for i, p in enumerate(pos)}
        assert multi_ok(occ_to_idx.keys(), boxes)
        for step, (src, dst) in enumerate(moves, 1):
            assert src in occ_to_idx and dst not in occ_to_idx
            cnt = 0
            for dx, dy in DIRS:
                nb = (dst[0] + dx, dst[1] + dy)
                if nb in occ_to_idx and nb != src:
                    cnt += 1
            assert cnt >= 2, f"step {step}: {src}->{dst} deg={cnt}"
            i = occ_to_idx.pop(src)
            pos[i] = dst
            occ_to_idx[dst] = i
            assert multi_ok(occ_to_idx.keys(), boxes), f"step {step}: {src}->{dst} span broken"
        return tuple(pos)

    # 1. B2b fix: R1 = 2x2 <-> R2 = 2x3 FULL ROUND-TRIP (non-literal return refilling s1 before s2)
    boxes1 = [(0, 1, 0, 1), (10, 11, 0, 2)]
    s1 = ((0, 0), (1, 1), (10, 0), (10, 2), (11, 0), (10, 1), (11, 1))
    mv1_fwd = [((10, 1), (1, 0)), ((11, 1), (0, 1)), ((0, 0), (10, 1)), ((1, 1), (11, 1))]
    mv1_ret = [((11, 1), (1, 1)), ((10, 1), (0, 0)), ((1, 0), (10, 1)), ((0, 1), (11, 1))]
    fin1 = check_multi(s1, mv1_fwd, boxes1)
    assert fin1 == ((10, 1), (11, 1), (10, 0), (10, 2), (11, 0), (1, 0), (0, 1))
    # Permute inside R2 (swap (10,0) with s2=(11,1) via GADGET_E shifted by (10,0)) and return!
    sw_r2 = shift_moves(GADGET_E, 10, 0)
    round1 = check_multi(s1, mv1_fwd + sw_r2 + mv1_ret, boxes1)
    # Coin 1 (originally at (1,1), moved to (11,1)) swapped with Coin 2 (originally at (10,0))!
    assert round1 == ((0, 0), (10, 0), (1, 1), (10, 2), (11, 0), (10, 1), (11, 1))
    # Negative control: literal invert_moves(mv1_fwd) fails at step 3!
    lit_failed = False
    try:
        check_multi(fin1, invert_moves(mv1_fwd), boxes1)
    except AssertionError:
        lit_failed = True
    assert lit_failed

    # 2. B5 fix: R1 = 1x4 interior <-> R2 = 2x3 (4-move 3-cycle gamma + exact transpositions gamma*sigma, sigma*gamma)
    #    and R1 = 1x4 <-> R2 = 2x2 (5-move direct exact transposition + depth<=4 BFS proving 5 moves minimal)
    boxes2 = [(0, 0, 0, 3), (10, 11, 0, 2)]
    s2 = ((0, 0), (0, 3), (0, 2), (10, 0), (10, 2), (11, 0), (10, 1), (11, 1))
    mv2_gamma = [((10, 1), (0, 1)), ((0, 2), (10, 1)), ((11, 1), (0, 2)), ((0, 1), (11, 1))]
    fin2 = check_multi(s2, mv2_gamma, boxes2)
    moved2 = {(s2[i], fin2[i]) for i in range(len(s2)) if s2[i] != fin2[i]}
    assert moved2 == {((0, 2), (10, 1)), ((10, 1), (11, 1)), ((11, 1), (0, 2))}
    sig23 = shift_moves(swap_e1_e2_moves(2, 3), 10, 0)
    # gamma * sigma = exact transposition ((0,2), (11,1)) in 4 + 3 = 7 moves:
    fin2_sw2 = check_multi(s2, mv2_gamma + sig23, boxes2)
    assert {(s2[i], fin2_sw2[i]) for i in range(len(s2)) if s2[i] != fin2_sw2[i]} == {((0, 2), (11, 1)), ((11, 1), (0, 2))}
    # sigma * gamma = exact transposition ((0,2), (10,1)) in 3 + 4 = 7 moves:
    fin2_sw1 = check_multi(s2, sig23 + mv2_gamma, boxes2)
    assert {(s2[i], fin2_sw1[i]) for i in range(len(s2)) if s2[i] != fin2_sw1[i]} == {((0, 2), (10, 1)), ((10, 1), (0, 2))}
    # Direct 5-move exact transposition on R1 = 1x4, R2 = 2x2 (s2=(11,0) independently 2-adj to {(10,0),(11,1)}):
    boxes2b = [(0, 0, 0, 3), (10, 11, 0, 1)]
    s2b = ((0, 0), (0, 3), (0, 2), (10, 0), (11, 1), (10, 1), (11, 0))
    mv2_5 = [((10, 1), (0, 1)), ((0, 2), (10, 1)), ((11, 0), (0, 2)), ((10, 1), (11, 0)), ((0, 1), (10, 1))]
    fin2b = check_multi(s2b, mv2_5, boxes2b)
    assert {(s2b[i], fin2b[i]) for i in range(len(s2b)) if s2b[i] != fin2b[i]} == {((0, 2), (11, 0)), ((11, 0), (0, 2))}
    # Exhaustive depth<=4 BFS on 1x4 + 2x2 confirming 0 exact 2-cycles moving (0,2) in <= 4 moves:
    pts2b = [(0, y) for y in range(4)] + [(x, y) for x in range(10, 12) for y in range(2)]
    occ2b = set(s2b)
    seen4 = {s2b}
    q4 = deque([(s2b, 0)])
    while q4:
        st, d = q4.popleft()
        if d >= 4:
            continue
        occ = set(st)
        empties = [p for p in pts2b if p not in occ]
        for i in range(len(st)):
            sx, sy = st[i]
            for dx, dy in empties:
                cnt = sum(1 for ex, ey in DIRS if (dx + ex, dy + ey) in occ and (dx + ex, dy + ey) != (sx, sy))
                if cnt >= 2:
                    nst = st[:i] + ((dx, dy),) + st[i + 1:]
                    if nst not in seen4 and multi_ok(nst, boxes2b):
                        if set(nst) == occ2b and nst[2] != (0, 2):
                            mv_cnt = sum(1 for j in range(len(st)) if nst[j] != s2b[j])
                            assert mv_cnt != 2, "unexpected <=4-move exact 2-cycle moving (0,2)!"
                        seen4.add(nst)
                        q4.append((nst, d + 1))

    # 3. R1 = 1x5 <-> R2 = 2x3: verify depth<=5 BFS finds 0 returning swaps of (0,2) (>= 6 moves necessary!)
    boxes3 = [(0, 0, 0, 4), (10, 11, 0, 2)]
    pts3 = [(0, y) for y in range(5)] + [(x, y) for x in range(10, 12) for y in range(3)]
    s3 = ((0, 0), (0, 4), (0, 2), (10, 0), (10, 2), (11, 0), (10, 1), (11, 1))
    seen5 = {s3}
    q5 = deque([(s3, 0)])
    occ3 = set(s3)
    while q5:
        st, d = q5.popleft()
        if d >= 5:
            continue
        occ = set(st)
        empties = [p for p in pts3 if p not in occ]
        for i in range(8):
            sx, sy = st[i]
            for dx, dy in empties:
                cnt = sum(1 for ex, ey in DIRS if (dx + ex, dy + ey) in occ and (dx + ex, dy + ey) != (sx, sy))
                if cnt >= 2:
                    nst = st[:i] + ((dx, dy),) + st[i + 1:]
                    if nst not in seen5 and multi_ok(nst, boxes3):
                        assert not (set(nst) == occ3 and nst[2] != (0, 2)), "unexpected <=5 move swap!"
                        seen5.add(nst)
                        q5.append((nst, d + 1))

    # 4. R1 = 1x5 + ALL odd-half-perimeter R2 (2<=w2,h2<=6): 6-move 3-cycle + exact transposition!
    ox = 20
    odd_r2_cnt = 0
    for w2 in range(2, 7):
        for h2 in range(2, 7):
            if not is_odd(w2 + h2):
                continue
            b2 = (ox, ox + w2 - 1, 0, h2 - 1)
            boxes = [(0, 0, 0, 4), b2]
            L1_5 = [(0, 0), (0, 2), (0, 4)]
            L2_raw = canon_L(w2, h2)
            L2_c = [(x + ox, y) for (x, y) in L2_raw]
            if w2 == 2:
                ss1, ss2, xc = (ox, 1), (ox + 1, 1), (ox, 0)
            elif w2 == 3:
                ss1, ss2, xc = (ox, 0), (ox + 1, 1), (ox + 1, 0)
            elif is_odd(h2):
                ss1, ss2, xc = (ox + w2 - 3, 0), (ox, 1), (ox + w2 - 2, 0)
            else:
                ss1, ss2, xc = (ox + w2 - 3, 0), (ox, 0), (ox + w2 - 2, 0)
            st = tuple(L1_5 + L2_c + [ss1, ss2])
            mv6 = [(ss1, (0, 1)), (ss2, (0, 3)), ((0, 2), ss1), (xc, (0, 2)), ((0, 1), xc), ((0, 3), ss2)]
            fin = check_multi(st, mv6, boxes)
            moved = {(st[i], fin[i]) for i in range(len(st)) if st[i] != fin[i]}
            assert moved == {((0, 2), ss1), (xc, (0, 2)), (ss1, xc)}
            odd_r2_cnt += 1

    # 5. R1 = 1x5 + even-half-perimeter R2 with |L2|+3 coins (3x3, 2x4, 4x4): 6-move 3-cycle!
    for w2, h2 in ((3, 3), (2, 4), (4, 4)):
        b2 = (ox, ox + w2 - 1, 0, h2 - 1)
        boxes = [(0, 0, 0, 4), b2]
        L1_5 = [(0, 0), (0, 2), (0, 4)]
        L2_raw = canon_L(w2, h2)
        L2_set = set(L2_raw)
        ex = [(x, y) for y in range(h2) for x in range(w2) if (x, y) not in L2_set]
        z0, z1, z2 = [(x + ox, y) for (x, y) in ex[:3]]
        L2_c = [(x + ox, y) for (x, y) in L2_raw]
        st = tuple(L1_5 + L2_c + [z0, z1, z2])
        mv6 = [(z1, (0, 1)), (z2, (0, 3)), ((0, 2), z1), (z0, (0, 2)), ((0, 1), z0), ((0, 3), z2)]
        fin = check_multi(st, mv6, boxes)
        moved = {(st[i], fin[i]) for i in range(len(st)) if st[i] != fin[i]}
        assert moved == {((0, 2), z1), (z0, (0, 2)), (z1, z0)}

    # 6. R1 = 1x6 and 1x7 + even-half-perimeter R2 = 3x3 (only 5 coins!): exact transpositions!
    boxes16 = [(0, 0, 0, 5), (10, 12, 0, 2)]
    s16 = ((0, 0), (0, 2), (0, 4), (0, 5), (10, 0), (10, 2), (12, 0), (10, 1), (11, 0))
    beta16 = [((10, 1), (0, 1)), ((11, 0), (0, 3)), ((0, 2), (10, 1)), ((0, 4), (0, 2)), ((0, 1), (0, 4)), ((0, 3), (11, 0))]
    sig33 = shift_moves(swap_e1_e2_moves(3, 3), 10, 0)
    # beta16 is 3-cycle ((0,2)->(10,1)->(0,4)->(0,2)):
    # beta16 + sig33 + beta16^2 swaps (0,2) with (11,0); beta16^2 + sig33 + beta16 swaps (0,4) with (11,0)!
    fin16_02 = check_multi(s16, beta16 + sig33 + beta16 + beta16, boxes16)
    assert {(s16[i], fin16_02[i]) for i in range(len(s16)) if s16[i] != fin16_02[i]} == {((0, 2), (11, 0)), ((11, 0), (0, 2))}
    fin16_04 = check_multi(s16, beta16 + beta16 + sig33 + beta16, boxes16)
    assert {(s16[i], fin16_04[i]) for i in range(len(s16)) if s16[i] != fin16_04[i]} == {((0, 4), (11, 0)), ((11, 0), (0, 4))}

    boxes17 = [(0, 0, 0, 6), (10, 12, 0, 2)]
    s17 = ((0, 0), (0, 2), (0, 4), (0, 6), (10, 0), (10, 2), (12, 0), (10, 1), (11, 0))
    tau17 = [((10, 1), (0, 1)), ((11, 0), (0, 3)), ((0, 2), (0, 5)), ((0, 4), (0, 2)), ((0, 1), (0, 4)), ((0, 3), (10, 1)), ((0, 5), (11, 0))]
    alpha17 = tau17 + sig33
    fin17_02 = check_multi(s17, alpha17 + sig33 + alpha17 + alpha17, boxes17)
    assert {(s17[i], fin17_02[i]) for i in range(len(s17)) if s17[i] != fin17_02[i]} == {((0, 2), (11, 0)), ((11, 0), (0, 2))}
    fin17_04 = check_multi(s17, alpha17 + alpha17 + sig33 + alpha17, boxes17)
    assert {(s17[i], fin17_04[i]) for i in range(len(s17)) if s17[i] != fin17_04[i]} == {((0, 4), (11, 0)), ((11, 0), (0, 4))}

    print(
        f"Suite 6 PASS: Cross-component swaps verified "
        f"(2x2<->2x3 round-trip + neg ctrl; 1x4 4-move 3-cycle + 7-move transpositions + 5-move 2x2 min; "
        f"1x5>=6-move + {odd_r2_cnt} odd-perim R2 + 3 |L2|+3 R2; 1x6 & 1x7 exact transpositions with 3x3)"
    )


if __name__ == "__main__":
    suite_1_lemma1()
    suite_2_lemma2_and_thm2()
    suite_3_main_theorem()
    suite_4_intermediate_canonical()
    suite_5_obstructions()
    suite_6_cross_component()
    print("PASS")
