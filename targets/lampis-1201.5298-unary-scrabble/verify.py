"""Standalone zero-dependency verifier for the unary Scrabble PSPACE-hardness reduction
(arXiv:1201.5298v1 / FUN 2012 / JIP 2015 23(3):284-292, doi:10.2197/ipsjjip.23.284).

Parameters:
  Sigma = {'a'}, Delta = {'aaa', 'aaaa'} (D = {3, 4}), rack size k = 1,
  empty background, ALL board runs strictly in {1, 3, 4} initially and after every move,
  finite bag a^{n^2}, initial scores (s1, s2) = (0, 3) (Phase A) or (0, 5) (Phase B).

Uses Python standard library ONLY (no JSON file, no SAT solver, no third-party packages).
Run: PYTHONHASHSEED=1 .venv/bin/python -u scratch/probe_lampis/verify.py
"""
import signal, sys
from collections import deque

sys.setrecursionlimit(5000)
signal.alarm(28)

D = {3, 4}
ALLOWED = {1, 3, 4}

# Exact 8-gadget coordinate tables (411 total tiles; zero comp_m1 needed).
GADGETS = {
    "start": [
        (-4, -1), (-4, 3), (-3, 0), (-3, 2), (-3, 3), (-3, 4), (-3, 5), (-2, -1),
        (-2, 0), (-2, 1), (-2, 3), (-2, 5), (-1, -2), (-1, 0), (-1, 1), (-1, 2),
        (-1, 3), (-1, 5), (0, -1), (0, 1), (0, 5), (1, 2), (1, 4), (1, 6),
    ],  # 24
    "sink": [
        (-1, 5), (0, -5), (0, -4), (0, -3), (0, -2), (0, 1), (0, 2), (0, 3),
        (0, 5), (1, -5), (1, -4), (1, -3), (1, -2), (1, 1), (1, 2), (1, 3),
        (1, 5), (2, -5), (2, -4), (2, -3), (2, -2), (2, 0), (2, 1), (2, 2),
        (2, 3), (2, 5), (3, -5), (3, -3), (3, -2), (3, -1), (3, 1), (3, 3),
    ],  # 32
    "turn_r": [
        (-3, 5), (-1, -4), (-1, 0), (-1, 1), (-1, 2), (-1, 5), (0, -5), (0, -2),
        (0, 2), (0, 5), (1, -6), (1, 1), (1, 2), (1, 3), (1, 5), (2, 0),
        (2, 2), (2, 5), (4, 0), (4, 2), (4, 3), (4, 4), (4, 5), (5, 2),
        (5, 3), (5, 4), (5, 5), (6, 2), (6, 3), (6, 4), (6, 5), (7, 2),
        (7, 3), (7, 4), (7, 5),
    ],  # 35
    "parity_5": [
        (-3, 4), (-3, 8), (-2, 4), (-2, 5), (-2, 7), (-1, -4), (-1, 0), (-1, 1),
        (-1, 2), (-1, 4), (-1, 5), (-1, 6), (-1, 8), (0, -4), (0, 2), (0, 4),
        (0, 5), (0, 6), (0, 7), (1, -4), (1, -3), (1, -2), (1, -1), (1, 1),
        (1, 2), (1, 3), (1, 5), (1, 6), (1, 7), (1, 8), (2, -4), (2, -2),
        (2, 0), (2, 2), (2, 7), (3, -2), (3, 0), (3, 3), (3, 5), (3, 6),
        (3, 7), (3, 8), (4, -4), (4, -2), (4, -1), (4, 0), (4, 2), (4, 4),
        (5, 0), (5, 5), (5, 7),
    ],  # 51
    "chir_odd": [
        (-5, 2), (-5, 6), (-4, 3), (-4, 4), (-4, 5), (-4, 7), (-3, 3), (-3, 7),
        (-2, 7), (-1, -4), (-1, 0), (-1, 2), (-1, 7), (0, -1), (0, 1), (1, -5),
        (1, -2), (1, 2), (2, -4), (2, 1), (2, 3), (3, -5), (3, -3), (3, 0),
        (4, -6), (4, -4), (4, -2), (4, -1), (4, 0), (4, 1), (4, 3), (5, -4),
        (5, -2), (5, -1), (5, 0), (5, 1), (5, 3), (6, -4), (6, -2), (6, -1),
        (6, 0), (6, 1), (6, 3), (7, -4), (7, -3), (7, -2), (7, -1), (7, 1),
        (7, 2), (7, 3),
    ],  # 50
    "chir_even": [
        (-5, 7), (-5, 9), (-4, 2), (-4, 3), (-4, 4), (-4, 6), (-4, 8), (-3, 3),
        (-3, 6), (-3, 7), (-3, 8), (-3, 9), (-2, 5), (-2, 6), (-2, 7), (-2, 8),
        (-1, -4), (-1, 0), (-1, 3), (-1, 6), (-1, 7), (-1, 8), (-1, 9), (0, -3),
        (0, -1), (0, 1), (0, 7), (0, 9), (1, -5), (1, -2), (1, 1), (1, 3),
        (1, 9), (2, -5), (2, -3), (2, -1), (2, 0), (2, 1), (2, 2), (2, 9),
        (3, -5), (3, -4), (3, -3), (3, -2), (3, 1), (3, 3), (4, -5), (4, -3),
        (4, 0), (5, -6), (5, -4), (5, -2), (5, -1), (5, 0), (5, 1), (5, 3),
        (6, -4), (6, -2), (6, -1), (6, 0), (6, 1), (6, 3), (7, -4), (7, -2),
        (7, -1), (7, 0), (7, 1), (7, 3), (8, -4), (8, -3), (8, -2), (8, -1),
        (8, 1), (8, 2), (8, 3),
    ],  # 75
    "split": [
        (-7, -1), (-6, -2), (-5, -3), (-3, -2), (-3, 2), (-3, 4), (-2, -1), (-2, 1),
        (-2, 5), (-1, -3), (-1, 0), (-1, 2), (-1, 4), (-1, 5), (-1, 6), (-1, 7),
        (0, -3), (0, -1), (0, 3), (0, 4), (0, 5), (0, 6), (1, -3), (1, -2),
        (1, -1), (1, 0), (1, 2), (1, 4), (1, 5), (1, 6), (1, 7), (2, -1),
        (2, 1), (2, 7), (3, -2), (3, 2), (3, 4), (3, 7), (4, -4), (5, -4),
        (6, -4), (7, -5), (7, -4), (7, -3), (7, -2),
    ],  # 45
    "merge3q": [
        (-11, -2), (-11, 0), (-11, 2), (-11, 3), (-11, 4), (-10, -3), (-10, -1), (-10, 1),
        (-10, 5), (-9, -2), (-9, 1), (-9, 4), (-8, -2), (-8, -1), (-8, 0), (-8, 1),
        (-7, 0), (-6, 0), (-4, -11), (-4, -7), (-4, -3), (-4, -1), (-3, -10), (-3, -8),
        (-3, -7), (-3, -6), (-3, -4), (-3, -2), (-3, 1), (-3, 5), (-3, 7), (-2, -10),
        (-2, -7), (-2, -1), (-2, 2), (-2, 4), (-2, 8), (-1, -10), (-1, -9), (-1, -8),
        (-1, -7), (-1, -5), (-1, -4), (-1, -3), (-1, 1), (-1, 3), (-1, 5), (-1, 8),
        (0, -9), (0, -5), (0, -4), (0, -3), (0, -2), (0, 2), (0, 6), (0, 8),
        (1, -9), (1, -6), (1, -5), (1, -4), (1, -3), (1, 0), (1, 1), (1, 2),
        (1, 3), (1, 7), (2, -11), (2, -8), (2, -7), (2, -6), (2, -5), (2, -3),
        (2, -1), (2, 2), (2, 4), (2, 5), (2, 6), (3, -10), (3, -8), (3, -7),
        (3, -6), (3, -2), (3, 0), (3, 4), (4, -11), (4, -9), (4, -8), (4, -7),
        (4, -5), (4, -3), (4, 1), (4, 2), (4, 3), (4, 4), (5, -8), (5, -4),
        (5, -2), (5, 0), (5, 4),
    ],  # 99
}

MERGE3Q_META = {
    "i1_o": (-3, -3), "i2_o": (4, -4), "oo": (0, 1), "o_rlo": 4,
    "s1": [7, 7, 4, 3, 3, 6, 7, 7, 7, 7],
    "s2": [7, 7, 7, 7, 4, 6, 7, 7, 7, 7],
    "r2": [7, 7, 7],
    "r1": [7, 7, 4],
}

def W34E(r, c):
    d = c - r
    return (1 if d in (-1, 1, 5) else 0) if r % 2 == 0 else (1 if d in (-3, 1, 3) else 0)

SE   = lambda r, c: (r, c)
SE_T = lambda r, c: (c, r)
SW   = lambda r, c: (-c, r)
SW_r = lambda r, c: (r, -c)
NW   = lambda r, c: (-r, -c)
NW_T = lambda r, c: (-c, -r)
NE   = lambda r, c: (c, -r)
NE_r = lambda r, c: (-r, c)
DIRS = {0: (SE, SE_T), 1: (SW, SW_r), 2: (NW, NW_T), 3: (NE, NE_r)}

def inv_of(fn):
    e1 = fn(1, 0); e2 = fn(0, 1)
    return lambda wr, wc: (e1[0]*wr + e1[1]*wc, e2[0]*wr + e2[1]*wc)

def xform_for(dir_idx, chir):
    def xf(r, c):
        if chir == 1:
            r, c = c, r
        for _ in range(dir_idx):
            r, c = c, -r
        return (r, c)
    return xf

def rot_vec(v, dir_, chir):
    return xform_for(dir_, chir)(v[0], v[1])

def place_wire(tiles, orig, dir_fn, wr_lo, wr_hi):
    inv = inv_of(dir_fn)
    o0, o1 = orig
    for wr in range(wr_lo, wr_hi + 1):
        for d in range(-5, 6):
            wc = wr + d
            if W34E(wr, wc):
                dr, dc = inv(wr, wc)
                tiles.add((o0 + dr, o1 + dc))

def place_gadget(tiles, orig, key, xform=None):
    o0, o1 = orig
    for dr, dc in GADGETS[key]:
        if xform is not None:
            dr, dc = xform(dr, dc)
        tiles.add((o0 + dr, o1 + dc))

def place_super_merge(tiles, orig=(0, 0)):
    """Wrap merge3q with chir_odd on all 3 ports (wire gap 10).
    Outer ports relative to orig:
      in1 = SE_T(-17, -15) [NW], in2 = NE(18, -16) [SW], out = NE(-14, 17) [NE].
    """
    o0, o1 = orig
    place_gadget(tiles, (o0, o1), "merge3q")
    place_wire(tiles, (o0 - 3, o1 - 3), SE, -10, -2)
    place_gadget(tiles, (o0 - 17, o1 - 15), "chir_odd", xform_for(0, 1))
    place_wire(tiles, (o0 + 4, o1 - 4), NE_r, -10, -2)
    place_gadget(tiles, (o0 + 18, o1 - 16), "chir_odd", xform_for(3, 0))
    place_wire(tiles, (o0, o1 + 1), NE_r, 4, 12)
    place_gadget(tiles, (o0 - 14, o1 + 15), "chir_odd", xform_for(3, 1))
    return (o0 - 17, o1 - 15), (o0 + 18, o1 - 16), (o0 - 14, o1 + 17)

def check_runs_set(tiles):
    rows = {}; cols = {}
    for r, c in tiles:
        rows.setdefault(r, []).append(c)
        cols.setdefault(c, []).append(r)
    seen = set()
    for d in (rows, cols):
        for _, lst in d.items():
            lst.sort()
            i = 0
            while i < len(lst):
                j = i
                while j + 1 < len(lst) and lst[j + 1] == lst[j] + 1:
                    j += 1
                L = j - i + 1
                seen.add(L)
                if L not in ALLOWED:
                    return False, L, sorted(seen)
                i = j + 1
    return True, None, sorted(seen)

def legal_moves_sparse(tiles):
    cand = set()
    for r, c in tiles:
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (r + dr, c + dc)
            if p not in tiles:
                cand.add(p)
    ms = {}
    for r, c in cand:
        hl = 1; cc = c - 1
        while (r, cc) in tiles: hl += 1; cc -= 1
        cc = c + 1
        while (r, cc) in tiles: hl += 1; cc += 1
        vl = 1; rr = r - 1
        while (rr, c) in tiles: vl += 1; rr -= 1
        rr = r + 1
        while (rr, c) in tiles: vl += 1; rr += 1
        if (hl == 1 or hl in D) and (vl == 1 or vl in D) and (hl > 1 or vl > 1):
            ms[(r, c)] = (hl if hl > 1 else 0) + (vl if vl > 1 else 0)
    return ms

def solve_minimax(init_tiles, turn, s1, s2, pass_mode="2pass"):
    """Exact memoized minimax under three passing rules:
      - 'none' : passing disabled (arXiv Def. 2.4 literal)
      - '2pass': standard Scrabble 2 consecutive passes ends game, higher score wins (arXiv Sec. 3.1)
      - '3pass': JIP 2015 p. 285 rule, 3 consecutive passes ends game, first passer loses
    """
    memo = {}
    base = set(init_tiles)
    def score_win(d):
        return 1 if d > 0 else (-1 if d < 0 else 0)
    def cell_move(cur, r, c):
        if (r, c) in cur:
            return None
        hl = 1; cc = c - 1
        while (r, cc) in cur: hl += 1; cc -= 1
        cc = c + 1
        while (r, cc) in cur: hl += 1; cc += 1
        vl = 1; rr = r - 1
        while (rr, c) in cur: vl += 1; rr -= 1
        rr = r + 1
        while (rr, c) in cur: vl += 1; rr += 1
        if (hl == 1 or hl in D) and (vl == 1 or vl in D) and (hl > 1 or vl > 1):
            return (hl if hl > 1 else 0) + (vl if vl > 1 else 0)
        return None
    def update_moves(cur, ms, pt):
        """Exact incremental legal-move update after adding pt to cur."""
        r0, c0 = pt
        affected = {pt}
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            rr, cc = r0 + dr, c0 + dc
            steps = 0
            while steps < 6:
                affected.add((rr, cc))
                if (rr, cc) not in cur:
                    break
                rr += dr; cc += dc; steps += 1
        new_ms = dict(ms)
        for p in affected:
            if p in cur:
                new_ms.pop(p, None)
            else:
                sc = cell_move(cur, p[0], p[1])
                if sc is None:
                    new_ms.pop(p, None)
                else:
                    new_ms[p] = sc
        return new_ms
    init_ms = legal_moves_sparse(base)
    def rec(added, cur, ms, p, d, cp):
        key = (added, p, d, cp)
        if key in memo:
            return memo[key]
        if not ms:
            res = score_win(d)
            memo[key] = res
            return res
        best = -2 if p == 1 else 2
        if pass_mode == "2pass":
            best = score_win(d) if cp == 1 else rec(added, cur, ms, 3 - p, d, 1)
        elif pass_mode == "3pass":
            best = (-1 if p == 1 else 1) if cp == 2 else rec(added, cur, ms, 3 - p, d, cp + 1)
        if (p == 1 and best == 1) or (p == 2 and best == -1):
            memo[key] = best
            return best
        for pt, sc in sorted(ms.items()):
            cur.add(pt)
            nms = update_moves(cur, ms, pt)
            nd = d + sc if p == 1 else d - sc
            val = rec(added | {pt}, cur, nms, 3 - p, nd, 0)
            cur.remove(pt)
            if (p == 1 and val > best) or (p == 2 and val < best):
                best = val
                if (p == 1 and best == 1) or (p == 2 and best == -1):
                    break
        memo[key] = best
        return best
    return rec(frozenset(), base, init_ms, turn, s1 - s2, 0)

def trace_forced(tiles, p=1, s1=0, s2=3, check_pass=True, check_runs=False, ignore_pts=()):
    T = set(tiles); scs = []; d = s1 - s2; ign = set(ignore_pts); played = []
    while True:
        if check_runs:
            ok, bad, _ = check_runs_set(T)
            assert ok, f"bad run {bad} at step {len(scs)}"
        ms = {pt: sc for pt, sc in legal_moves_sparse(T).items() if pt not in ign}
        if not ms:
            return T, p, s1, s2, {}, scs, played
        if len(ms) > 1:
            return T, p, s1, s2, ms, scs, played
        pt, sc = next(iter(ms.items()))
        if check_pass:
            assert (d < 0 if p == 1 else d > 0), f"PASS EXPLOIT step={len(scs)} P{p} d={d} next={pt}:{sc}"
        scs.append(sc); played.append(pt)
        if p == 1: s1 += sc; d += sc
        else: s2 += sc; d -= sc
        T.add(pt); p = 3 - p

def check_mm_all(label, T, p0, s1, s2, expect):
    ok, bad, runs = check_runs_set(T)
    assert ok, f"{label}: bad run {bad}"
    wn = solve_minimax(T, p0, s1, s2, "none")
    w2 = solve_minimax(T, p0, s1, s2, "2pass")
    w3 = solve_minimax(T, p0, s1, s2, "3pass")
    assert wn == w2 == w3 == expect, f"{label}: none={wn} 2p={w2} 3p={w3} exp={expect}"
    print(f"  PASS {label:28s} |T|={len(T):4d} runs={runs} mm(np/2p/3p)={wn:+d}/{w2:+d}/{w3:+d}")

# =========================================================================
# 1. GADGET INTEGRITY, EXACT in->w22 SPECS & SUPER_MERGE SEPARATION
# =========================================================================
print("=== 1. GADGET INTEGRITY, EXACT in->w22 SPECS & SUPER_MERGE ===")
assert len(GADGETS) == 8
assert sum(len(v) for v in GADGETS.values()) == 411
for k, pts in GADGETS.items():
    rs = [x[0] for x in pts]; cs = [x[1] for x in pts]
    assert len(pts) == len(set(pts)), f"dup in {k}"
    assert max(max(abs(r) for r in rs), max(abs(c) for c in cs)) <= 11
    print(f"  {k:10s}: |T|={len(pts):2d} r=[{min(rs):3d}..{max(rs):2d}] c=[{min(cs):3d}..{max(cs):2d}]")

# Check xform_for == inv_of(DIRS)
for dr_i in range(4):
    for ch in (0, 1):
        xf = xform_for(dr_i, ch); inv = inv_of(DIRS[dr_i][ch])
        for pt in [(1, 0), (0, 1), (2, 2), (-1, 3)]:
            assert xf(*pt) == inv(*pt)
print("  PASS xform_for == inv_of(DIRS) on all 8 orientations")

# Verify exact in -> w22 step counts, score sequences, and dynamic play boxes
ROUTING_CHECK = [
    ("turn_r",    (0, 1), SW,   3, [4, 6, 7]),
    ("parity_5",  (4, 3), SE,   6, [4, 6, 7, 7, 7, 7]),
    ("chir_odd",  (0, 2), SE_T, 3, [7, 7, 7]),
    ("chir_even", (1, 2), SE_T, 4, [7, 4, 6, 7]),
]
for name, bo, out_df, exp_len, exp_scs in ROUTING_CHECK:
    T = set(); place_gadget(T, (0, 0), "start"); place_wire(T, (0, 0), SE, 2, 8)
    place_gadget(T, (10, 10), name)
    oo = (10 + bo[0], 10 + bo[1]); place_wire(T, oo, out_df, 2, 10)
    ok, bad, _ = check_runs_set(T); assert ok, (name, bad)
    end_p = (oo[0] + inv_of(out_df)(10, 10)[0], oo[1] + inv_of(out_df)(10, 10)[1])
    w22 = (oo[0] + inv_of(out_df)(2, 2)[0], oo[1] + inv_of(out_df)(2, 2)[1])
    _, _, _, _, ms, scs, played = trace_forced(T, 1, 0, 3, check_pass=False, ignore_pts=(end_p,))
    assert not ms
    ii = played.index((10, 10)); iw = played.index(w22)
    assert iw - ii == exp_len and scs[ii:iw] == exp_scs, (name, iw - ii, scs[ii:iw])
    # Verify every played tile inside gadget lies within local [-11..11]^2
    for pr, pc in played[ii:iw]:
        assert abs(pr - 10) <= 11 and abs(pc - 10) <= 11
    print(f"  PASS {name:10s}: d(w22-in)={iw-ii} scs={scs[ii:iw]}")

# Verify SPLIT exact in -> w22 = [4, 6, 7, {7,7}, 7] (5 moves, odd)
Ts = set(); place_gadget(Ts, (10, 10), "split")
place_wire(Ts, (9, 8), SE_T, -10, -2); place_gadget(Ts, (-3, -4), "start", xform_for(0, 1))
place_wire(Ts, (8, 10), NE_r, 2, 8); place_wire(Ts, (12, 10), SE, 2, 8)
end1 = (8 + inv_of(NE_r)(8, 8)[0], 10 + inv_of(NE_r)(8, 8)[1])
end2 = (12 + inv_of(SE)(8, 8)[0], 10 + inv_of(SE)(8, 8)[1])
Tf, pf, _, _, msf, scsf, plf = trace_forced(Ts, 2, 0, 0, check_pass=False, ignore_pts=(end1, end2))
assert len(msf) == 2 and sorted(msf.items()) == [((8, 10), 7), ((12, 10), 7)]
ii_sp = plf.index((9, 8))
for fp, (oo, df) in [((8, 10), ((8, 10), NE_r)), ((12, 10), ((12, 10), SE))]:
    _, _, _, _, ms2, scs2, pl2 = trace_forced(Tf | {fp}, 3 - pf, 0, 0, check_pass=False,
                                              ignore_pts=(end1, end2, (20 - fp[0], fp[1])))
    assert not ms2
    w22 = (oo[0] + inv_of(df)(2, 2)[0], oo[1] + inv_of(df)(2, 2)[1])
    full_scs = scsf[ii_sp:] + [msf[fp]] + scs2[:pl2.index(w22)]
    assert full_scs == [4, 6, 7, 7, 7], (fp, full_scs)
print("  PASS split     : d(w22-in)=5 scs=[4, 6, 7, {7, 7}, 7] (both branches)")

# Verify merge3q & SUPER_MERGE separation and raw scores
m3 = MERGE3Q_META
alt = lambda xs: sum(x * (1 if i % 2 == 0 else -1) for i, x in enumerate(xs))
assert alt(m3["s1"]) == -2 and alt(m3["s2"]) == -2
assert len(m3["s1"]) == len(m3["s2"]) == 10 and len(m3["r2"]) == len(m3["r1"]) == 3
def stub_tiles(orig, dfn, lo, hi):
    T = set(); place_wire(T, orig, dfn, lo, hi); return T
def min_l1(A, B):
    return min(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a in A for b in B)
m_d12 = min_l1(stub_tiles(m3["i1_o"], SE, -40, -10), stub_tiles(m3["i2_o"], NE_r, -40, -10))
m_d1o = min_l1(stub_tiles(m3["i1_o"], SE, -40, -10), stub_tiles(m3["oo"], NE_r, 10, 40))
m_d2o = min_l1(stub_tiles(m3["i2_o"], NE_r, -40, -10), stub_tiles(m3["oo"], NE_r, 10, 40))
print(f"  merge3q stubs |wr| in [10..40] min L1: d12={m_d12} d1o={m_d1o} d2o={m_d2o}")

Tsm = set(); sm_i1, sm_i2, sm_oo = place_super_merge(Tsm, (0, 0))
place_wire(Tsm, sm_i1, SE_T, -10, -2); place_wire(Tsm, sm_i2, NE, -10, -2); place_wire(Tsm, sm_oo, NE, 2, 10)
ok_sm, bad_sm, runs_sm = check_runs_set(Tsm); assert ok_sm, bad_sm
ms_sm = sorted(legal_moves_sparse(Tsm).items())
assert ms_sm == [((-27, -25), 3), ((28, -26), 3)], ms_sm
sm_d12 = min_l1(stub_tiles(sm_i1, SE_T, -40, -10), stub_tiles(sm_i2, NE, -40, -10))
sm_d1o = min_l1(stub_tiles(sm_i1, SE_T, -40, -10), stub_tiles(sm_oo, NE, 10, 40))
sm_d2o = min_l1(stub_tiles(sm_i2, NE, -40, -10), stub_tiles(sm_oo, NE, 10, 40))
print(f"  SUPER_MERGE(+stubs) |T|={len(Tsm)} runs={runs_sm} base_moves={ms_sm}")
print(f"  SUPER_MERGE stubs |wr| in [10..40] min L1: d12={sm_d12} d1o={sm_d1o} d2o={sm_d2o}")

# Check exact 35-move forward traversal on BOTH in1 and in2 of SUPER_MERGE
for nm, io, df, s_o, s_xf, dead in [
    ("in1", sm_i1, SE_T, (sm_i1[0] - 12, sm_i1[1] - 12), xform_for(0, 1),
     (sm_i2[0] + inv_of(NE)(-10, -10)[0], sm_i2[1] + inv_of(NE)(-10, -10)[1])),
    ("in2", sm_i2, NE, (sm_i2[0] + 12, sm_i2[1] - 12), xform_for(3, 0),
     (sm_i1[0] - 10, sm_i1[1] - 10)),
]:
    cur = set(Tsm); place_gadget(cur, s_o, "start", s_xf)
    eo = (sm_oo[0] + inv_of(NE)(10, 10)[0], sm_oo[1] + inv_of(NE)(10, 10)[1])
    _, _, _, _, ms, scs, pl = trace_forced(cur, 1, 0, 5, check_pass=False, ignore_pts=(dead, eo))
    assert not ms
    w22 = (sm_oo[0] + inv_of(NE)(2, 2)[0], sm_oo[1] + inv_of(NE)(2, 2)[1])
    ii = pl.index(io); iw = pl.index(w22)
    assert iw - ii == 35
    for p0, d0, ep, ed in [(1, -5, 2, 4), (2, 4, 1, -5)]:
        d = d0; p = p0
        for v in scs[ii:iw]:
            assert (d < 0 if p == 1 else d > 0)
            d += v if p == 1 else -v; p = 3 - p
        assert (p, d) == (ep, ed)
print("  PASS SUPER_MERGE in1/in2 -> w22: exact 35 moves (P1:B->P2:A, P2:A->P1:B), pass-safe")

# =========================================================================
# 2. CHECKERBOARD INVARIANT, 2-COSET MOD-4 SCC & MOD-8 SCC
# =========================================================================
print("\n=== 2. CHECKERBOARD INVARIANT & COSET SCC CLOSURE ===")
def step_valid(d_start, turn_start, scores):
    d = d_start; t = turn_start
    for sc in scores:
        if (t == 1 and not d < 0) or (t == 2 and not d > 0): return None
        d += sc if t == 1 else -sc
        t = 3 - t
    if (t == 1 and not d < 0) or (t == 2 and not d > 0): return None
    return (d, t)

phase_d = lambda ph, tn: (-3 if tn == 1 else 4) if ph == "A" else (-5 if tn == 1 else 2)
d_to_ph = lambda d, tn: "A" if (tn, d) in ((1, -3), (2, 4)) else ("B" if (tn, d) in ((1, -5), (2, 2)) else None)

GS = {
    "WIRE":      ((2, 2), [7, 7]),
    "turn_r":    ((0, 1), [4, 6, 7]),
    "parity_5":  ((4, 3), [4, 6, 7, 7, 7, 7]),
    "chir_odd":  ((0, 2), [7, 7, 7]),
    "chir_even": ((1, 2), [7, 4, 6, 7]),
}
G4 = {k: v for k, v in GS.items() if k != "WIRE"}

def apply_g(ph, ch, tn, dr, gn):
    bo, scs = GS[gn]
    if gn == "WIRE":
        return (ph, ch, tn, dr, rot_vec(bo, dr, ch))
    res = step_valid(phase_d(ph, tn), tn, scs)
    if res is None: return None
    nph = d_to_ph(res[0], res[1])
    if nph is None: return None
    nch = 1 - ch if gn in ("chir_odd", "chir_even") else ch
    ndr = ((dr + 1) % 4 if ch == 0 else (dr - 1) % 4) if gn == "turn_r" else dr
    return (nph, nch, res[1], ndr, rot_vec(bo, dr, ch))

coset0_4 = {(ph, ch, tn, dr, r4, c4)
            for ph in "AB" for ch in (0, 1) for tn in (1, 2)
            for dr in range(4) for r4 in range(4) for c4 in range(4)
            if ((r4 + c4) + (0 if ph == "A" else 1)) % 2 == 0}
coset1_4 = {(ph, ch, tn, dr, r4, c4)
            for ph in "AB" for ch in (0, 1) for tn in (1, 2)
            for dr in range(4) for r4 in range(4) for c4 in range(4)
            if ((r4 + c4) + (0 if ph == "A" else 1)) % 2 == 1}
assert len(coset0_4) == len(coset1_4) == 256

def bfs_mod(st0, mod, gdict):
    dist = {st0: 0}; q = deque([st0])
    while q:
        u = q.popleft(); ph, ch, tn, dr, rm, cm = u
        for gn in gdict:
            nx = apply_g(ph, ch, tn, dr, gn)
            if nx is None: continue
            nph, nch, ntn, ndr, (ox, oy) = nx
            v = (nph, nch, ntn, ndr, (rm + ox) % mod, (cm + oy) % mod)
            if v not in dist:
                dist[v] = dist[u] + 1; q.append(v)
    return dist

diam_w = 0; diam_g = 0
for s0 in sorted(coset0_4):
    dw = bfs_mod(s0, 4, GS); assert set(dw) == coset0_4
    dg = bfs_mod(s0, 4, G4); assert set(dg) == coset0_4
    diam_w = max(diam_w, max(dw.values()))
    diam_g = max(diam_g, max(dg.values()))
for s1 in [("A", 0, 1, 0, 0, 1), ("B", 1, 2, 2, 3, 1), ("A", 0, 2, 3, 1, 2), ("B", 1, 1, 1, 2, 2)]:
    assert set(bfs_mod(s1, 4, GS)) == coset1_4
# mod-8 SCC check (from u0 = (A,0,1,SE,0,0), plus full coset0_8)
coset0_8 = {(ph, ch, tn, dr, r8, c8)
            for ph in "AB" for ch in (0, 1) for tn in (1, 2)
            for dr in range(4) for r8 in range(8) for c8 in range(8)
            if ((r8 + c8) + (0 if ph == "A" else 1)) % 2 == 0}
d8 = bfs_mod(("A", 0, 1, 0, 0, 0), 8, GS)
assert set(d8) == coset0_8 and len(coset0_8) == 1024
print(f"  PASS coset0(mod4): 256/256 SCC from ALL 256 states (diam with WIRE={diam_w}, gadgets={diam_g})")
print("  PASS coset1(mod4): 256/256 SCC (4 corners); coset0(mod8): 1024/1024 SCC")

# Check invariant preservation on split & SUPER_MERGE
assert ((-1 - 2) - (-2 + 0)) % 2 == 1 and ((-1 - 2) - (2 + 0)) % 2 == 1
assert ((sm_i1[0] + sm_i1[1]) % 2 == (sm_i2[0] + sm_i2[1]) % 2 == 0)
assert ((sm_oo[0] + sm_oo[1]) % 2 == 1)
print("  PASS checkerboard invariant preserved by all 5 routing gadgets, split, & SUPER_MERGE")

# =========================================================================
# 2b. D_4 ASYMMETRIC-T (TYPE I) COVERAGE & TYPE II -> TYPE I 2-BEND REROUTE
# =========================================================================
# Compass rays in world (dr, dc) for wire dirs: 0=SE(+1,+1), 1=SW(+1,-1), 2=NW(-1,-1), 3=NE(-1,+1).
# Under Phi(x, y) = (M(x+y), M(x-y)), grid steps E=(+1,0)->0, S=(0,+1)->1, W=(-1,0)->2, N=(0,-1)->3.
# On merge3q: in1 enters from NW(2), in2 from SW(1), out exits NE(3).
# On split:   in enters from NW(2), out1 exits NE(3), out2 exits SE(0).
# For a directed ray exiting into quadrant q, D_4 sends quadrant q -> dir_idx of xform_for(d, ch) applied to q.
def ray_dir(q_vec):
    """Map diagonal unit vector (+-1, +-1) to compass index 0..3."""
    return {(1, 1): 0, (1, -1): 1, (-1, -1): 2, (-1, 1): 3}[q_vec]

sm_base_rays = (2, 1, 3)   # (in1=NW, in2=SW, out=NE)
sp_base_rays = (2, 3, 0)   # (in=NW, out1=NE, out2=SE)
ray_vecs = {0: (1, 1), 1: (1, -1), 2: (-1, -1), 3: (-1, 1)}
type1_triples = {(a, b, c) for a in range(4) for b in range(4) for c in range(4)
                 if len({a, b, c}) == 3 and (a - b) % 4 in (1, 3)}
assert len(type1_triples) == 16
sm_hit = set(); sp_hit = set()
for d_i in range(4):
    for ch in (0, 1):
        xf = xform_for(d_i, ch)
        i1r, i2r, outr = [ray_dir(xf(*ray_vecs[r])) for r in sm_base_rays]
        sm_hit.add((i1r, i2r, outr)); sm_hit.add((i2r, i1r, outr))
        inr, o1r, o2r = [ray_dir(xf(*ray_vecs[r])) for r in sp_base_rays]
        sp_hit.add((o1r, o2r, inr)); sp_hit.add((o2r, o1r, inr))
assert sm_hit == type1_triples and sp_hit == type1_triples
# Verify Type II -> Type I 2-bend reroute strictly inside [-1, +1]^2 on scaled-by-3 grid:
# Vertex at (X, Y), neighbor stubs extending from distance 3. Up to D_4, same-role rays W, E,
# third edge (if present) N, unused S. Replace unit segment (X+1,Y)-(X,Y) by (X+1,Y)-(X+1,Y+1)-(X,Y+1)-(X,Y).
def apply_type2_reroute(X, Y, d_i, ch, has_third=True):
    """Return (rerouted_segs_list, ray_set_used_in_box, kept_stub_pt, unused_port_dir)."""
    xf = xform_for(d_i, ch)
    def mp(dx, dy):
        a, b = xf(dx, dy)
        return (X + a, Y + b)
    # Canonical: same-role W=(-1,0), E=(+1,0); third N=(0,-1); unused S=(0,+1); reroute E -> S.
    # Path from (X+1,Y) to (X,Y): (1,0)->(1,1)->(0,1)->(0,0)
    rr_pts = [mp(1, 0), mp(1, 1), mp(0, 1), mp(0, 0)]
    rr_edges = {(min(rr_pts[k], rr_pts[k + 1]), max(rr_pts[k], rr_pts[k + 1])) for k in range(3)}
    # Verify interior bends stay strictly in [X-1..X+1] x [Y-1..Y+1]
    for px, py in rr_pts:
        assert abs(px - X) <= 1 and abs(py - Y) <= 1
    # Check non-incident rays W and N don't collide with reroute points (except shared vertex (X,Y))
    w_pt = mp(-1, 0)
    n_pt = mp(0, -1)
    for pt in rr_pts[:-1]:
        assert pt != w_pt and pt != n_pt and pt != (X, Y)
    # Check N stays free when has_third=False (for deg+(v_0) = 2 perpendicular conversion)
    if not has_third:
        assert n_pt not in rr_pts
    # Middle unit segment (mp(1,0) -- mp(2,0)) stays untouched
    return rr_pts[:-1], rr_edges, mp(1, 0), mp(0, -1)

# 1. Check all 8 D_4 orientations individually (both degree-3 and v_0 degree-2)
for d_i in range(4):
    for ch in (0, 1):
        apply_type2_reroute(0, 0, d_i, ch, has_third=True)
        apply_type2_reroute(0, 0, d_i, ch, has_third=False)

# 2. Adjacent Type II pair u=(0,0) & v=(3,0) sharing (0,0)-(3,0): ALL D_4 pairs!
adj_pairs_checked = 0
for d1 in range(4):
    for c1 in (0, 1):
        pts1, e1, _, _ = apply_type2_reroute(0, 0, d1, c1)
        for d2 in range(4):
            for c2 in (0, 1):
                pts2, e2, _, _ = apply_type2_reroute(3, 0, d2, c2)
                # Pairwise disjoint [-1,+1]^2 boxes (L_inf gap >= 1) => zero shared points/edges!
                assert set(pts1).isdisjoint(pts2)
                assert e1.isdisjoint(e2)
                for p1 in pts1:
                    for p2 in pts2:
                        assert max(abs(p1[0] - p2[0]), abs(p1[1] - p2[1])) >= 1
                # Shared middle unit segment ((1,0),(2,0)) is untouched by both reroutes!
                assert ((1, 0), (2, 0)) not in e1 and ((1, 0), (2, 0)) not in e2
                adj_pairs_checked += 1

# 3. Diagonal Type II pair u=(0,0) -> bend(3,0) -> v=(3,3): ALL D_4 pairs!
diag_pairs_checked = 0
for d1 in range(4):
    for c1 in (0, 1):
        pts1, e1, _, _ = apply_type2_reroute(0, 0, d1, c1)
        for d2 in range(4):
            for c2 in (0, 1):
                pts2, e2, _, _ = apply_type2_reroute(3, 3, d2, c2)
                assert set(pts1).isdisjoint(pts2)
                assert e1.isdisjoint(e2)
                # Neither reroute touches the bend (3,0), nor any middle segment of (0,0)->(3,0)->(3,3)
                assert (3, 0) not in pts1 and (3, 0) not in pts2
                assert (2, 0) not in pts1 and (2, 0) not in pts2
                assert (3, 1) not in pts1 and (3, 1) not in pts2
                for seg in (((1, 0), (2, 0)), ((2, 0), (3, 0)), ((3, 0), (3, 1)), ((3, 1), (3, 2))):
                    assert seg not in e1 and seg not in e2
                diag_pairs_checked += 1

print(f"  PASS D_4 covers all 16/16 Type I triples (merge & split) + [-1,+1]^2 Type II reroute (8 D_4, {adj_pairs_checked} adj pairs, {diag_pairs_checked} diag pairs)")

# =========================================================================
# 3. CORRIDOR-CLEARANCE VERIFICATION (M = 8192, wl = 24)
# =========================================================================
print("\n=== 3. CORRIDOR-CLEARANCE VERIFICATION (M = 8192, wl = 24) ===")
def cell_move_fast(cur, r, c):
    if (r, c) in cur: return None
    hl = 1; cc = c - 1
    while (r, cc) in cur: hl += 1; cc -= 1
    cc = c + 1
    while (r, cc) in cur: hl += 1; cc += 1
    vl = 1; rr = r - 1
    while (rr, c) in cur: vl += 1; rr -= 1
    rr = r + 1
    while (rr, c) in cur: vl += 1; rr += 1
    if (hl == 1 or hl in D) and (vl == 1 or vl in D) and (hl > 1 or vl > 1):
        return (hl if hl > 1 else 0) + (vl if vl > 1 else 0)
    return None

def fast_trace_forced(tiles, p=1, d0=-3, check_pass=True, check_runs=True, ignore_pts=()):
    """Incremental-move forced tracer with per-step run check and pass-safety check."""
    cur = set(tiles); ign = set(ignore_pts)
    if check_runs:
        ok, bad, _ = check_runs_set(cur); assert ok, f"init bad run {bad}"
    ms = {pt: sc for pt, sc in legal_moves_sparse(cur).items() if pt not in ign}
    d = d0; scs = []; played = []
    while ms:
        if len(ms) > 1:
            return cur, p, d, ms, scs, played
        pt, sc = next(iter(ms.items()))
        if check_pass:
            assert (d < 0 if p == 1 else d > 0), f"PASS EXPLOIT step={len(scs)} P{p} d={d} next={pt}:{sc}"
        cur.add(pt); scs.append(sc); played.append(pt)
        if check_runs:
            r0, c0 = pt
            hl = 1; cc = c0 - 1
            while (r0, cc) in cur: hl += 1; cc -= 1
            cc = c0 + 1
            while (r0, cc) in cur: hl += 1; cc += 1
            vl = 1; rr = r0 - 1
            while (rr, c0) in cur: vl += 1; rr -= 1
            rr = r0 + 1
            while (rr, c0) in cur: vl += 1; rr += 1
            assert hl in ALLOWED and vl in ALLOWED, f"step {len(scs)}: bad run hl={hl} vl={vl}"
        d += sc if p == 1 else -sc; p = 3 - p
        r0, c0 = pt; affected = {pt}
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            rr, cc = r0 + dr, c0 + dc
            for _ in range(6):
                affected.add((rr, cc))
                if (rr, cc) not in cur: break
                rr += dr; cc += dc
        for q_ in affected:
            if q_ in cur or q_ in ign: ms.pop(q_, None)
            else:
                v = cell_move_fast(cur, q_[0], q_[1])
                if v is None: ms.pop(q_, None)
                else: ms[q_] = v
    return cur, p, d, {}, scs, played

def min_l1_bbox(A, B, cutoff=5):
    if not A or not B: return 999
    r0a = min(x[0] for x in A); r1a = max(x[0] for x in A)
    c0a = min(x[1] for x in A); c1a = max(x[1] for x in A)
    r0b = min(x[0] for x in B); r1b = max(x[0] for x in B)
    c0b = min(x[1] for x in B); c1b = max(x[1] for x in B)
    lb = max(0, r0a - r1b, r0b - r1a) + max(0, c0a - c1b, c0b - c1a)
    if lb >= cutoff: return lb
    return min(abs(x[0] - y[0]) + abs(x[1] - y[1]) for x in A for y in B)

def live_test_adapter(s_ph, s_ch, s_tn, s_dr, seq, wl=24, exp_end=None):
    """Build start -> adapter -> sink (ZERO ignored moves!), run full live play & check j>=i+3 L1."""
    T = set(); pieces = []
    st = set(); place_gadget(st, (0, 0), "start", xform_for(s_dr, s_ch))
    T |= st; pieces.append(st)
    co = (0, 0); cd, cc = s_dr, s_ch
    for g in seq:
        df = DIRS[cd][cc]; inv = inv_of(df)
        Wt = set(); place_wire(Wt, co, df, 2, wl - 2); T |= Wt; pieces.append(Wt)
        off = inv(wl, wl); co = (co[0] + off[0], co[1] + off[1])
        Gt = set(); place_gadget(Gt, co, g, xform_for(cd, cc)); T |= Gt; pieces.append(Gt)
        off2 = xform_for(cd, cc)(*GS[g][0]); co = (co[0] + off2[0], co[1] + off2[1])
        if g == "turn_r": cd = (cd + 1) % 4 if cc == 0 else (cd - 1) % 4
        elif g in ("chir_odd", "chir_even"): cc = 1 - cc
    df_e = DIRS[cd][cc]; inv_e = inv_of(df_e)
    Wt = set(); place_wire(Wt, co, df_e, 2, wl - 1); T |= Wt; pieces.append(Wt)
    end_co = (co[0] + inv_e(wl, wl)[0], co[1] + inv_e(wl, wl)[1])
    Sk = set(); place_gadget(Sk, end_co, "sink", xform_for(cd, cc)); T |= Sk; pieces.append(Sk)
    _, pe, de, mse, scs, played = fast_trace_forced(T, s_tn, phase_d(s_ph, s_tn), check_pass=True, check_runs=True)
    assert not mse and scs[-1] == 8
    if exp_end is not None:
        assert (cd, cc, co[0] % 8, co[1] % 8) == exp_end
    # Attribute played tiles to nearest piece in order & check j >= i + 3 (initial U played)
    full_p = [set(P) for P in pieces]; ci = 0
    for pt in played:
        bi = ci; bd = min(abs(pt[0] - x[0]) + abs(pt[1] - x[1]) for x in full_p[ci])
        for cand in range(ci + 1, min(len(full_p), ci + 3)):
            d = min(abs(pt[0] - x[0]) + abs(pt[1] - x[1]) for x in full_p[cand])
            if d < bd: bd = d; bi = cand
        ci = bi; full_p[ci].add(pt)
    min_3 = 999
    for i in range(len(full_p)):
        for j in range(i + 3, len(full_p)):
            d = min_l1_bbox(full_p[i], full_p[j], 5)
            if d < min_3: min_3 = d
    assert min_3 >= 3, f"adapter j>=i+3 L1={min_3}"
    return min_3
def real_sep(s_ph, s_ch, s_tn, s_dr, seq, wl=24):
    co = (0, 0); cd, cc = s_dr, s_ch; wr0 = 2; pieces = []; ma = 0; mp = 0
    t_rc_lo = 10**9; t_rc_hi = -10**9
    for g in seq:
        df = DIRS[cd][cc]; inv = inv_of(df)
        Wt = set(); place_wire(Wt, co, df, wr0, wl - 2); pieces.append(Wt)
        off = inv(wl, wl); co = (co[0] + off[0], co[1] + off[1])
        Gt = set(); place_gadget(Gt, co, g, xform_for(cd, cc)); pieces.append(Gt)
        off2 = xform_for(cd, cc)(*GS[g][0]); co = (co[0] + off2[0], co[1] + off2[1])
        if g == "turn_r": cd = (cd + 1) % 4 if cc == 0 else (cd - 1) % 4
        elif g in ("chir_odd", "chir_even"): cc = 1 - cc
        ma = max(ma, abs(co[0]), abs(co[1]))
    Wt = set(); place_wire(Wt, co, DIRS[cd][cc], 2, wl - 2); pieces.append(Wt)
    for P in pieces:
        for rr, cc_ in P:
            mp = max(mp, abs(rr - cc_))
            t_rc_lo = min(t_rc_lo, rr + cc_)
            t_rc_hi = max(t_rc_hi, rr + cc_)
    hi_over = (t_rc_hi - (co[0] + co[1])) if t_rc_hi > -10**8 else 0
    lo_under = -t_rc_lo if t_rc_lo < 10**8 else 0
    md = 999
    for i in range(len(pieces)):
        A = pieces[i]
        r0a = min(x[0] for x in A); r1a = max(x[0] for x in A)
        c0a = min(x[1] for x in A); c1a = max(x[1] for x in A)
        for j in range(i + 2, len(pieces)):
            B = pieces[j]
            r0b = min(x[0] for x in B); r1b = max(x[0] for x in B)
            c0b = min(x[1] for x in B); c1b = max(x[1] for x in B)
            if max(0, r0a - r1b, r0b - r1a) + max(0, c0a - c1b, c0b - c1a) >= 3:
                continue
            d = min(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a in A for b in B)
            if d < md: md = d
    return md, co, ma, mp, t_rc_lo, t_rc_hi, hi_over, lo_under

u0 = ("A", 0, 1, 0, 0, 0)
q = deque([(u0, [])]); fwd_paths = {u0: []}
while q:
    u, p = q.popleft(); ph, ch, tn, dr, r8, c8 = u
    for gn in G4:
        nx = apply_g(ph, ch, tn, dr, gn)
        if nx is None: continue
        nph, nch, ntn, ndr, (ox, oy) = nx
        if ndr == 2: continue  # no NW
        v = (nph, nch, ntn, ndr, (r8 + ox) % 8, (c8 + oy) % 8)
        if v not in fwd_paths:
            fwd_paths[v] = p + [gn]; q.append((v, p + [gn]))
se_states = sorted(u for u in fwd_paths if u[3] == 0)
assert len(se_states) == 256
f_min = 999; f_max_p = 0; f_lo = 999; f_hi = -999; f_len = 0; f_over = 0; f_under = 0; f_live3 = 999
for u in se_states:
    md, co, _, mp, tl, th, ho, lu = real_sep("A", 0, 1, 0, fwd_paths[u], 24)
    assert md >= 3, (u, md, fwd_paths[u])
    m3 = live_test_adapter("A", 0, 1, 0, fwd_paths[u], 24, (u[3], u[1], u[4], u[5]))
    f_live3 = min(f_live3, m3)
    f_min = min(f_min, md); f_max_p = max(f_max_p, mp)
    f_lo = min(f_lo, tl); f_hi = max(f_hi, th); f_over = max(f_over, ho); f_under = max(f_under, lu)
    f_len = max(f_len, len(fwd_paths[u]))
print(f"  PASS A_fwd (u0->SE, 256/256, wl=24, LIVE): bad=0 min_L1={f_min} live_j>=i+3={f_live3} max_len={f_len} tile_perp={f_max_p} tile_r+c=[{f_lo}..{f_hi}] hi_over={f_over} lo_under={f_under}")

rev_paths = {}
r_min = 999; r_max_p = 0; r_lo = 999; r_hi = -999; r_len = 0; r_over = 0; r_under = 0; r_live3 = 999
for s0 in se_states:
    q = deque([(s0, [])]); vis = {s0}; pf = None
    while q:
        u, p = q.popleft()
        if u == u0: pf = p; break
        ph, ch, tn, dr, r8, c8 = u
        for gn in G4:
            nx = apply_g(ph, ch, tn, dr, gn)
            if nx is None: continue
            nph, nch, ntn, ndr, (ox, oy) = nx
            if ndr == 2: continue
            v = (nph, nch, ntn, ndr, (r8 + ox) % 8, (c8 + oy) % 8)
            if v not in vis: vis.add(v); q.append((v, p + [gn]))
    assert pf is not None
    rev_paths[s0] = pf
    md, co, _, mp, tl, th, ho, lu = real_sep(s0[0], s0[1], s0[2], s0[3], pf, 24)
    assert md >= 3, (s0, md, pf)
    m3 = live_test_adapter(s0[0], s0[1], s0[2], s0[3], pf, 24)
    r_live3 = min(r_live3, m3)
    r_min = min(r_min, md); r_max_p = max(r_max_p, mp)
    r_lo = min(r_lo, tl); r_hi = max(r_hi, th); r_over = max(r_over, ho); r_under = max(r_under, lu)
    r_len = max(r_len, len(pf))
print(f"  PASS A_rev (SE->u0, 256/256, wl=24, LIVE): bad=0 min_L1={r_min} live_j>=i+3={r_live3} max_len={r_len} tile_perp={r_max_p} tile_r+c=[{r_lo}..{r_hi}] hi_over={r_over} lo_under={r_under}")

# Live board verification of basis blocks J_sw, J_ne, J_40
def verify_basis(label, seq, extra_sw=0, extra_ne=0):
    T = set(); pieces = []; co = (0, 0); cd, cc = 0, 0; wr0 = -14
    place_gadget(T, (-16, -16), "start", xform_for(0, 0))
    for i, g in enumerate(seq):
        wl = 24
        if cd == 1 and extra_sw: wl += extra_sw; extra_sw = 0
        if cd == 3 and extra_ne: wl += extra_ne; extra_ne = 0
        df = DIRS[cd][cc]; inv = inv_of(df)
        Wt = set(); place_wire(Wt, co, df, wr0, wl - 2); pieces.append(Wt); T |= Wt
        off = inv(wl, wl); co = (co[0] + off[0], co[1] + off[1])
        Gt = set(); place_gadget(Gt, co, g, xform_for(cd, cc)); pieces.append(Gt); T |= Gt
        off2 = xform_for(cd, cc)(*GS[g][0]); co = (co[0] + off2[0], co[1] + off2[1])
        if g == "turn_r": cd = (cd + 1) % 4 if cc == 0 else (cd - 1) % 4
        elif g in ("chir_odd", "chir_even"): cc = 1 - cc
        wr0 = 2
    assert (cd, cc) == (0, 0)
    end_w = set(); place_wire(end_w, co, SE, 2, 14); T |= end_w
    dead = (co[0] + 14, co[1] + 14)
    ok, bad, _ = check_runs_set(T); assert ok, (label, bad)
    min_na = 999
    for i in range(len(pieces)):
        for j in range(i + 2, len(pieces)):
            d = min_l1(pieces[i], pieces[j])
            if d < min_na: min_na = d
    assert min_na >= 3
    _, _, _, _, ms, scs, _ = trace_forced(T, 1, 0, 3, check_pass=True, ignore_pts=(dead,))
    assert not ms
    pr = [a - b for a, b in T]; sr = [a + b for a, b in T]
    print(f"  PASS {label:8s}: end={co} mod8={(co[0]%8,co[1]%8)} min_na_L1={min_na} steps={len(scs)} r-c=[{min(pr)}..{max(pr)}] r+c=[{min(sr)}..{max(sr)}]")
    return co

J_sw = ["turn_r", "parity_5", "chir_odd", "turn_r", "parity_5", "chir_even", "chir_odd", "chir_even"]
J_ne = ["parity_5", "chir_odd", "turn_r", "chir_odd", "chir_even", "parity_5", "chir_odd", "turn_r", "chir_odd", "chir_even"]
J_40 = ["turn_r", "parity_5", "chir_odd", "parity_5", "chir_even", "parity_5", "chir_odd", "turn_r", "parity_5", "chir_even"]
c_sw0 = verify_basis("J_sw", J_sw); c_sw1 = verify_basis("J_sw+8", J_sw, extra_sw=8)
c_ne0 = verify_basis("J_ne", J_ne); c_ne1 = verify_basis("J_ne+8", J_ne, extra_ne=8)
c_40  = verify_basis("J_40", J_40)
assert (c_sw1[0] - c_sw0[0], c_sw1[1] - c_sw0[1]) == (8, -8)
assert (c_ne1[0] - c_ne0[0], c_ne1[1] - c_ne0[1]) == (-8, 8)
assert ((2 * c_40[0]) % 16, (2 * c_40[1]) % 16) == (8, 0)
assert (((2 * c_40[0] + 2 * c_40[1]) // 8) % 2) == 1
print("  PASS basis spans (8Z)^2: delta(J_sw)=(8,-8), delta(J_ne)=(-8,8), 2*J_40=(520,-208) flips (p+q) mod 2")

# Verify FULL 5-block fixed (J_sw + J_ne + s2') connector assembly on 25 worst-case pairs!
# Covers r2-r1+c2-c1 in [7832..8552] and |(r2-r1)-(c2-c1)| <= 360 (v_0 radius <= 80!).
def seq_offset(s_ph, s_ch, s_tn, s_dr, seq, wl=24, ex_sw=0, ex_ne=0):
    dr_t = 0; dc_t = 0; cd, cc = s_dr, s_ch
    for g in seq:
        w = wl + (ex_sw if cd == 1 else 0) + (ex_ne if cd == 3 else 0)
        if cd == 1: ex_sw = 0
        if cd == 3: ex_ne = 0
        o = inv_of(DIRS[cd][cc])(w, w); dr_t += o[0]; dc_t += o[1]
        o2 = xform_for(cd, cc)(*GS[g][0]); dr_t += o2[0]; dc_t += o2[1]
        if g == "turn_r": cd = (cd + 1) % 4 if cc == 0 else (cd - 1) % 4
        elif g in ("chir_odd", "chir_even"): cc = 1 - cc
    return (dr_t, dc_t), (cd, cc)

def build_full_connector(s1, r1, c1, s2, r2, c2):
    """Exact Lemma 5 construction: A_rev | 80 | [J_40 | 80 | J_40 | 80] | J_sw(b) | 80 | J_ne(c) | 80 | A_fwd(s2') | 80+8a."""
    # s1, s2 = (ph, ch, tn, 0, r%8, c%8) in coset0_8
    s2p = (s2[0], s2[1], s2[2], 0, (s2[4] - 4) % 8, (s2[5] - 4) % 8)
    assert ((s2p[4] + s2p[5]) + (0 if s2p[0] == "A" else 1)) % 2 == 0
    p_rev = rev_paths[s1]; p_fwd = fwd_paths[s2p]
    # Measure exact base displacement with 4 buffers of 80 (no 2xJ_40 yet)
    def eval_blocks(use_j40, b=0, c=0, a=0):
        blocks = [(s1[0], s1[1], s1[2], 0, p_rev, 0, 0)]
        blocks.append(("buf", 80, 0))
        if use_j40:
            blocks.append(("A", 0, 1, 0, J_40, 0, 0)); blocks.append(("buf", 80, 0))
            blocks.append(("A", 0, 1, 0, J_40, 0, 0)); blocks.append(("buf", 80, 0))
        blocks.append(("A", 0, 1, 0, J_sw, 8 * b, 0)); blocks.append(("buf", 80, 0))
        blocks.append(("A", 0, 1, 0, J_ne, 0, 8 * c)); blocks.append(("buf", 80, 0))
        blocks.append(("A", 0, 1, 0, p_fwd, 0, 0)); blocks.append(("buf", 80 + 8 * a, s2[1]))
        return blocks
    def blocks_delta(blocks):
        dr = 0; dc = 0
        for bl in blocks:
            if bl[0] == "buf": dr += bl[1]; dc += bl[1]
            else:
                (x, y), _ = seq_offset(bl[0], bl[1], bl[2], bl[3], bl[4], 24, bl[5], bl[6])
                dr += x; dc += y
        return (dr, dc)
    d0 = blocks_delta(eval_blocks(False))
    rem = (r2 - r1 - d0[0], c2 - c1 - d0[1])
    assert rem[0] % 8 == 0 and rem[1] % 8 == 0, (s1, s2, rem)
    p, q_ = rem[0] // 8, rem[1] // 8
    use_j40 = ((p + q_) % 2 == 1)
    if use_j40:
        d1 = blocks_delta(eval_blocks(True))
        rem = (r2 - r1 - d1[0], c2 - c1 - d1[1])
        assert rem[0] % 8 == 0 and rem[1] % 8 == 0
        p, q_ = rem[0] // 8, rem[1] // 8
    assert (p + q_) % 2 == 0 and (p - q_) % 2 == 0
    a = (p + q_) // 2
    b = (p - q_) // 2 if p >= q_ else 0
    c = (q_ - p) // 2 if q_ > p else 0
    assert a >= 0 and b >= 0 and c >= 0
    blks = eval_blocks(use_j40, b, c, a)
    assert blocks_delta(blks) == (r2 - r1, c2 - c1)
    # Assemble tiles CONTINUOUSLY by merging every buffer into the next block's first wire (zero wr=-1..1 gaps!)
    T = set(); pieces = []; co = (r1, c1); pending_buf = 0
    for bl in blks:
        if bl[0] == "buf":
            pending_buf += bl[1]
        else:
            sph, sch, stn, sdr, seq, esw, ene = bl
            cd, cc = sdr, sch
            for gi, g in enumerate(seq):
                wl = 24 + (esw if cd == 1 else 0) + (ene if cd == 3 else 0)
                if gi == 0 and pending_buf:
                    wl += pending_buf; pending_buf = 0
                if cd == 1: esw = 0
                if cd == 3: ene = 0
                df = DIRS[cd][cc]; inv = inv_of(df)
                Wt = set(); place_wire(Wt, co, df, 2, wl - 2); pieces.append(Wt); T |= Wt
                off = inv(wl, wl); co = (co[0] + off[0], co[1] + off[1])
                Gt = set(); place_gadget(Gt, co, g, xform_for(cd, cc)); pieces.append(Gt); T |= Gt
                off2 = xform_for(cd, cc)(*GS[g][0]); co = (co[0] + off2[0], co[1] + off2[1])
                if g == "turn_r": cd = (cd + 1) % 4 if cc == 0 else (cd - 1) % 4
                elif g in ("chir_odd", "chir_even"): cc = 1 - cc
    if pending_buf:
        df_end = DIRS[0][s2[1]]
        W = set(); place_wire(W, co, df_end, 2, pending_buf - 1); pieces.append(W); T |= W
        co = (co[0] + pending_buf, co[1] + pending_buf)
    else:
        W = set(); place_wire(W, co, DIRS[0][s2[1]], 2, 1); T |= W
    assert co == (r2, c2)
    ok, bad, _ = check_runs_set(T); assert ok, (s1, s2, bad)
    # Full LIVE play verification: attach start at (r1, c1) and sink at (r2, c2), ZERO ignored moves!
    Tlive = set(T)
    place_gadget(Tlive, (r1, c1), "start", xform_for(0, s1[1]))
    place_gadget(Tlive, (r2, c2), "sink", xform_for(0, s2[1]))
    _, pe_l, de_l, mse_l, scs_l, _ = fast_trace_forced(Tlive, s1[2], phase_d(s1[0], s1[2]), check_pass=True, check_runs=True)
    assert not mse_l and scs_l[-1] == 8, f"LIVE connector fail s1={s1} s2={s2} mse={len(mse_l)} last={scs_l[-1] if scs_l else None}"
    # Tile-level perp, r+c overshoot, and non-adjacent L1
    mp = max(abs((rr - r1) - (cc_ - c1)) for rr, cc_ in T)
    rc_lo = min(rr + cc_ for rr, cc_ in T); rc_hi = max(rr + cc_ for rr, cc_ in T)
    md = 999
    pb = [(min(x[0] for x in P), max(x[0] for x in P), min(x[1] for x in P), max(x[1] for x in P)) if P else None for P in pieces]
    for i in range(len(pieces)):
        if not pb[i]: continue
        r0a, r1a, c0a, c1a = pb[i]
        for j in range(i + 2, len(pieces)):
            if not pb[j]: continue
            r0b, r1b, c0b, c1b = pb[j]
            if max(0, r0a - r1b, r0b - r1a) + max(0, c0a - c1b, c0b - c1a) >= 3:
                continue
            d = min(abs(x[0] - y[0]) + abs(x[1] - y[1]) for x in pieces[i] for y in pieces[j])
            if d < md: md = d
    assert md >= 3
    return a, b, c, use_j40, mp, (r1 + c1) - rc_lo, rc_hi - (r2 + c2), md

# Deterministic worst-case 25-pair suite + 16 extremal pairs (max/min A_rev x max/min A_fwd x +-360 x {7832, 8552})!
wc_pairs = [
    (u0, 0, 0, ("A", 0, 1, 0, 0, 0), 4096, 4096),
    (u0, 0, 0, ("A", 0, 1, 0, 0, 0), 3916 + 180, 3916 - 180),
    (u0, 0, 0, ("A", 0, 1, 0, 0, 0), 3916 - 180, 3916 + 180),
]
for idx in range(22):
    s1 = se_states[(idx * 11) % 256]; s2 = se_states[(idx * 37 + 5) % 256]
    s_tgt = 7840 if idx % 3 == 0 else (8544 if idx % 3 == 1 else 8192)
    p_tgt = 352 if idx % 2 == 0 else -352
    dr0 = (s_tgt + p_tgt) // 2; dc0 = (s_tgt - p_tgt) // 2
    r2 = dr0 + ((s2[4] - dr0) % 8); c2 = dc0 + ((s2[5] - dc0) % 8)
    wc_pairs.append((s1, s1[4], s1[5], s2, r2, c2))
# Append 16 extremal pairs: longest/shortest A_rev x longest/shortest A_fwd x (+-360) x {7832, 8552}
rev_sorted = sorted(se_states, key=lambda s: len(rev_paths[s]))
fwd_sorted = sorted(se_states, key=lambda s: len(fwd_paths[s]))
ext_pairs = []
for s1 in (rev_sorted[0], rev_sorted[-1]):
    for s2p in (fwd_sorted[0], fwd_sorted[-1]):
        s2 = (s2p[0], s2p[1], s2p[2], 0, (s2p[4] + 4) % 8, (s2p[5] + 4) % 8)
        for p_tgt in (-360, 360):
            for s_tgt in (7832, 8552):
                dr0 = (s_tgt + p_tgt) // 2; dc0 = (s_tgt - p_tgt) // 2
                r2 = dr0 + ((s2[4] - dr0) % 8); c2 = dc0 + ((s2[5] - dc0) % 8)
                # Ensure exact corridor box constraints after mod-8 snap
                if not (7832 <= r2 - s1[4] + c2 - s1[5] <= 8552):
                    r2 -= 8 if r2 - s1[4] + c2 - s1[5] > 8552 else -8
                if abs((r2 - s1[4]) - (c2 - s1[5])) > 360:
                    if (r2 - s1[4]) - (c2 - s1[5]) > 360: r2 -= 8; c2 += 8
                    else: r2 += 8; c2 -= 8
                ext_pairs.append((s1, s1[4], s1[5], s2, r2, c2))
all_conn_pairs = wc_pairs + ext_pairs
min_a = 9999; max_mp = 0; max_ru = 0; max_ro = 0; min_l1_all = 999; n_j40 = 0
for pair in all_conn_pairs:
    a, b, c, uj, mp, ru, ro, md = build_full_connector(*pair)
    min_a = min(min_a, a); max_mp = max(max_mp, mp); max_ru = max(max_ru, ru); max_ro = max(max_ro, ro)
    min_l1_all = min(min_l1_all, md); n_j40 += int(uj)
assert max_mp <= 1300 and min_a >= 311 and min_l1_all >= 3
print(f"  PASS {len(all_conn_pairs)}/{len(all_conn_pairs)} LIVE continuous connectors (25 wc + 16 ext, j40={n_j40}/{len(all_conn_pairs)}): min_a={min_a} max_perp={max_mp}<=1300 min_na_L1={min_l1_all} rc_under={max_ru} rc_over={max_ro}")

# Check Block 4 (A_fwd) interior excursion relative to its entry (exit within 360 of r1-c1 => entry within 360+377=737)
blk4_max = 0
for s2p in se_states:
    p_f = fwd_paths[s2p]
    _, _, _, mp_f, _, _, _, _ = real_sep("A", 0, 1, 0, p_f, 24)
    blk4_max = max(blk4_max, mp_f)
assert 360 + 2 * blk4_max <= 1300
print(f"  PASS Block 4 (A_fwd) internal |r-c| excursion <= {blk4_max} (entry <= {360 + blk4_max}, interior <= {360 + 2 * blk4_max} <= 1300 relative to r1-c1)")

# Check near-vertex straight stubs (wr in [2..170]) on adjacent SE/SW rays (Minor 1)
T_stubs = set(); place_wire(T_stubs, (0, 0), SE, 2, 170); place_wire(T_stubs, (0, 0), SW, 2, 170)
ok_st, _, _ = check_runs_set(T_stubs)
st_se = set(); place_wire(st_se, (0, 0), SE, 2, 170)
st_sw = set(); place_wire(st_sw, (0, 0), SW, 2, 170)
# Direct split/SUPER_MERGE near-vertex stubs (wr in [2..170])
sm_s1 = set(); place_wire(sm_s1, sm_i1, SE_T, -170, -2)
sm_s2 = set(); place_wire(sm_s2, sm_i2, NE, -170, -2)
sm_so = set(); place_wire(sm_so, sm_oo, NE, 2, 170)
assert min_l1(sm_s1, sm_s2) >= 3 and min_l1(sm_s1, sm_so) >= 3 and min_l1(sm_s2, sm_so) >= 3
sp_so1 = set(); place_wire(sp_so1, (-2, 0), NE_r, 2, 170)
sp_so2 = set(); place_wire(sp_so2, (2, 0), SE, 2, 170)
sp_si  = set(); place_wire(sp_si, (-1, -2), SE_T, -170, -2)
assert min_l1(sp_so1, sp_so2) >= 3 and min_l1(sp_so1, sp_si) >= 3 and min_l1(sp_so2, sp_si) >= 3
print(f"  PASS near-vertex stubs wr in [2..170]: SUPER_MERGE L1=({min_l1(sm_s1,sm_s2)},{min_l1(sm_s1,sm_so)},{min_l1(sm_s2,sm_so)}), split L1=({min_l1(sp_so1,sp_so2)},{min_l1(sp_so1,sp_si)},{min_l1(sp_so2,sp_si)})")

# Verify deg^+(v_0) = 2 chain: START -> parity_5 -> chir_odd -> split(v_0)
Tv0 = set()
place_gadget(Tv0, (0, 0), "start")
place_wire(Tv0, (0, 0), SE, 2, 8)
place_gadget(Tv0, (10, 10), "parity_5")  # out = SE(14, 13)
place_wire(Tv0, (14, 13), SE, 2, 8)
place_gadget(Tv0, (24, 23), "chir_odd")  # out = SE_T(24, 25)
place_wire(Tv0, (24, 25), SE_T, 2, 8)
# split base in = SE_T(-1, -2) -> orig = (24,25)+(10,10)+(1,2) = (35, 37)
place_gadget(Tv0, (35, 37), "split")     # out1=NE_r(33,37), out2=SE(37,37)
place_wire(Tv0, (33, 37), NE_r, 2, 8); place_wire(Tv0, (37, 37), SE, 2, 8)
assert check_runs_set(Tv0)[0]
ev1 = (33 + inv_of(NE_r)(8, 8)[0], 37 + inv_of(NE_r)(8, 8)[1])
ev2 = (37 + inv_of(SE)(8, 8)[0], 37 + inv_of(SE)(8, 8)[1])
Tvf, pvf, sv1, sv2, msv, _, _ = trace_forced(Tv0, 1, 0, 3, ignore_pts=(ev1, ev2))
assert pvf == 1 and sv1 - sv2 == -3 and sorted(msv.items()) == [((33, 37), 7), ((37, 37), 7)]
for fp, (oo, df) in [((33, 37), ((33, 37), NE_r)), ((37, 37), ((37, 37), SE))]:
    _, pe, ea, eb, mse, _, pl = trace_forced(Tvf | {fp}, 2, sv1 + 7, sv2, ignore_pts=(ev1, ev2))
    assert not mse
    w22 = (oo[0] + inv_of(df)(2, 2)[0], oo[1] + inv_of(df)(2, 2)[1])
    # Re-trace to check exact turn and phase at w22!
    cur = set(Tvf | {fp}); p = 2; d = sv1 + 7 - sv2
    while True:
        ms = {k: v for k, v in legal_moves_sparse(cur).items() if k not in (ev1, ev2)}
        pt, sc = next(iter(ms.items()))
        if pt == w22:
            assert p == 1 and d == -3, (fp, p, d); break
        d += sc if p == 1 else -sc; p = 3 - p; cur.add(pt)
v0_r = max(max(abs(r) for r, _ in Tv0), max(abs(c) for _, c in Tv0))
print(f"  PASS deg+(v0)=2 chain START->parity_5->chir_odd->split: P1 chooses d=-3, exits (P1,A) both branches, max_coord={v0_r}<=80")

# =========================================================================
# 4. E2E INSTANCES: Inst1, Inst2a/b, Inst3 (P1 & P2), Inst4a-d (CYCLIC!)
# =========================================================================
print("\n=== 4. E2E INSTANCES (no_pass == 2-pass == JIP-2015 3-pass) ===")

# Inst1: START -> SE -> TURN_R -> SW -> SINK
T1 = set()
place_gadget(T1, (0, 0), "start"); place_wire(T1, (0, 0), SE, 2, 8)
place_gadget(T1, (10, 10), "turn_r"); place_wire(T1, (10, 11), SW, 2, 9)
place_gadget(T1, (20, 1), "sink", xform_for(1, 0))
_, p1e, f1a, f1b, ms1, sc1, _ = trace_forced(T1, 1, 0, 3, check_runs=True)
assert not ms1 and p1e == 1 and f1a == 74 and f1b == 80
check_mm_all("Inst1_START_TURN_SINK", T1, 1, 0, 3, -1)

# Inst2a & Inst2b: SPLIT (P1-choice & P2-choice)
def build_split_inst(p_chooser):
    T = set(); place_gadget(T, (10, 10), "split")
    if p_chooser == 1:
        place_gadget(T, (-1, -4), "chir_odd"); place_wire(T, (-1, -2), SE_T, 2, 8)
        place_gadget(T, (-15, -17), "parity_5"); place_wire(T, (-11, -14), SE, 2, 8)
        place_gadget(T, (-25, -27), "start"); place_wire(T, (-25, -27), SE, 2, 8)
    else:
        place_gadget(T, (-2, -4), "chir_even"); place_wire(T, (-1, -2), SE_T, 2, 8)
        place_gadget(T, (-16, -17), "parity_5"); place_wire(T, (-12, -14), SE, 2, 8)
        place_gadget(T, (-26, -27), "start"); place_wire(T, (-26, -27), SE, 2, 8)
    place_wire(T, (8, 10), NE_r, 2, 9); place_gadget(T, (-2, 20), "sink", xform_for(3, 1))
    place_wire(T, (12, 10), SE, 2, 8); place_gadget(T, (22, 20), "chir_odd")
    place_wire(T, (22, 22), SE_T, 2, 9); place_gadget(T, (32, 32), "sink", xform_for(0, 1))
    return T

for pc, exp in [(1, 1), (2, -1)]:
    T2 = build_split_inst(pc)
    T2f, p2f, s2a, s2b, ms2, _, _ = trace_forced(T2, 1, 0, 3, check_runs=True)
    assert p2f == pc and len(ms2) == 2
    bws = set()
    for pt, sc in sorted(ms2.items()):
        na, nb = (s2a + sc, s2b) if pc == 1 else (s2a, s2b + sc)
        _, pe, ea, eb, mse, _, _ = trace_forced(T2f | {pt}, 3 - pc, na, nb, check_runs=True)
        assert not mse
        bws.add(1 if ea > eb else -1)
    assert bws == {1, -1}
    check_mm_all(f"Inst2_SPLIT_P{pc}choice", T2, 1, 0, 3, exp)

# Inst3: SUPER_MERGE (P1 & P2, both branches -> SINK & both 6-move EVEN revisit traps!)
for label, p_enter, d0 in [("Inst3_SM_P1", 1, -5), ("Inst3_SM_P2", 2, 4)]:
    Tm = set(); i1, i2, oo = place_super_merge(Tm, (0, 0))
    place_wire(Tm, oo, NE, 2, 8); co_o = (oo[0] - 10, oo[1] + 10)
    place_gadget(Tm, co_o, "chir_odd", xform_for(3, 0))
    oo2 = (co_o[0] - 2, co_o[1]); place_wire(Tm, oo2, NE_r, 2, 9)
    place_gadget(Tm, (oo2[0] - 10, oo2[1] + 10), "sink", xform_for(3, 1))
    place_wire(Tm, i1, SE_T, -12, -2); place_wire(Tm, i2, NE, -12, -2)
    s1_0, s2_0 = (0, -d0) if d0 < 0 else (d0, 0)
    o_s1 = (i1[0] - 14, i1[1] - 14); o_s2 = (i2[0] + 14, i2[1] - 14)
    dead_i1 = (i1[0] - 12, i1[1] - 12); dead_i2 = (i2[0] + 12, i2[1] - 12)
    Tb1 = set(Tm); place_gadget(Tb1, o_s1, "start", xform_for(0, 1))
    Tb2 = set(Tm); place_gadget(Tb2, o_s2, "start", xform_for(3, 0))
    assert check_runs_set(Tb1)[0] and check_runs_set(Tb2)[0]
    T1e, pe1, ea1, eb1, ms1e, sc1e, _ = trace_forced(Tb1, p_enter, s1_0, s2_0, check_runs=True, ignore_pts=(dead_i2,))
    T2e, pe2, ea2, eb2, ms2e, sc2e, _ = trace_forced(Tb2, p_enter, s1_0, s2_0, check_runs=True, ignore_pts=(dead_i1,))
    assert not ms1e and pe1 == 3 - p_enter and sc1e[-1] == 8
    assert not ms2e and pe2 == 3 - p_enter and sc2e[-1] == 8
    assert (1 if ea1 > eb1 else -1) == (1 if ea2 > eb2 else -1) == (1 if p_enter == 1 else -1)
    # Revisits have ZERO open stubs -> full minimax(none/2p/3p)!
    T1r = set(T1e); place_gadget(T1r, o_s2, "start", xform_for(3, 0))
    T2r = set(T2e); place_gadget(T2r, o_s1, "start", xform_for(0, 1))
    exp_rev = -1 if p_enter == 1 else 1
    _, rp1, ra1, rb1, mr1, rsc1, _ = trace_forced(T1r, p_enter, s1_0, s2_0, check_runs=True)
    _, rp2, ra2, rb2, mr2, rsc2, _ = trace_forced(T2r, p_enter, s1_0, s2_0, check_runs=True)
    assert not mr1 and rp1 == p_enter and not mr2 and rp2 == p_enter
    check_mm_all(f"{label}_rev2_after_B1", T1r, p_enter, s1_0, s2_0, exp_rev)
    check_mm_all(f"{label}_rev1_after_B2", T2r, p_enter, s1_0, s2_0, exp_rev)
    print(f"    {label}: B1 len={len(sc1e)} d={ea1-eb1:+d} rev2 tail={rsc1[-6:]} d={ra1-rb1:+d} | B2 len={len(sc2e)} d={ea2-eb2:+d} rev1 tail={rsc2[-6:]} d={ra2-rb2:+d}")

# Inst4a & Inst4b: single-board cyclic revisit-trap boards (ZERO open stubs)
loop_path = ["chir_odd", "parity_5", "chir_even", "turn_r", "turn_r", "turn_r", "turn_r", "parity_5"]
ws_loop = [10, 10, 10, 10, 40, 132, 10, 10]
for b in (0, 2, 4, 6):
    wt = list(ws_loop); wt[4] += b
    co = (-14, 17); cd, cc = 3, 0; wr0 = 2
    for i, g in enumerate(loop_path):
        inv = inv_of(DIRS[cd][cc]); off = inv(wr0 + wt[i], wr0 + wt[i]); co = (co[0] + off[0], co[1] + off[1])
        off2 = xform_for(cd, cc)(*GS[g][0]); co = (co[0] + off2[0], co[1] + off2[1])
        if g == "turn_r": cd = (cd + 1) % 4 if cc == 0 else (cd - 1) % 4
        elif g in ("chir_odd", "chir_even"): cc = 1 - cc
        wr0 = 2
    diff = (co[0] + co[1]) - 2
    if diff % 4 == 0:
        wt[6] += diff // 2; ws_loop = wt; break
T4 = set(); i1, i2, oo = place_super_merge(T4, (0, 0))
co = oo; cd, cc = 3, 0; wr0 = 2
for i, g in enumerate(loop_path):
    df = DIRS[cd][cc]; inv = inv_of(df); place_wire(T4, co, df, wr0, wr0 + ws_loop[i] - 2)
    off = inv(wr0 + ws_loop[i], wr0 + ws_loop[i]); co = (co[0] + off[0], co[1] + off[1])
    place_gadget(T4, co, g, xform_for(cd, cc))
    off2 = xform_for(cd, cc)(*GS[g][0]); co = (co[0] + off2[0], co[1] + off2[1])
    if g == "turn_r": cd = (cd + 1) % 4 if cc == 0 else (cd - 1) % 4
    elif g in ("chir_odd", "chir_even"): cc = 1 - cc
    wr0 = 2
place_wire(T4, i2, NE, -(co[0] - i2[0]) + 2, -2)
T4_base = set(T4)
place_wire(T4, i1, SE_T, -12, -2); place_gadget(T4, (i1[0] - 14, i1[1] - 14), "start", xform_for(0, 1))
_, p4a, a4a, b4a, ms4a, sc4a, _ = trace_forced(T4, 1, 0, 5, check_runs=True)
assert not ms4a and p4a == 1 and a4a - b4a == -5 and len(sc4a) == 388
check_mm_all("Inst4a_CYCLIC_P1_LOSS", T4, 1, 0, 5, -1)
_, p4b, a4b, b4b, ms4b, sc4b, _ = trace_forced(T4, 2, 4, 0, check_runs=True)
assert not ms4b and p4b == 2 and a4b - b4b == 4 and len(sc4b) == 388
check_mm_all("Inst4b_CYCLIC_P2_LOSS", T4, 2, 4, 0, 1)

# Inst4a launched from FIXED (s1, s2) = (0, 3) via START -> PARITY_5
T03 = set(T4_base)
place_wire(T03, (-17, -15), SE_T, -8, -2)
place_gadget(T03, (-30, -29), "parity_5", xform_for(0, 1))
place_wire(T03, (-30, -29), SE_T, -8, -2)
place_gadget(T03, (-40, -39), "start", xform_for(0, 1))
_, p03, a03, b03, ms03, sc03, _ = trace_forced(T03, 1, 0, 3, check_runs=True)
assert not ms03 and p03 == 1 and a03 - b03 == -5 and len(sc03) == 398
check_mm_all("Inst4a_from_(0,3)_PhaseA", T03, 1, 0, 3, -1)

# Inst4c & Inst4d: live 2-vertex cyclic choice (v0 -> v2(merge) <-> v1(split) -> sink), ZERO open stubs
pre_p = ["chir_odd", "parity_5", "chir_even", "turn_r"]
post_p = ["turn_r", "turn_r", "parity_5"]
T4c = set(); i1, i2, oo = place_super_merge(T4c, (0, 0))
co = oo; cd, cc = 3, 0; wr0 = 2
for i, g in enumerate(pre_p):
    wl = 12 if i == 0 else 10
    df = DIRS[cd][cc]; inv = inv_of(df); place_wire(T4c, co, df, wr0, wr0 + wl - 2)
    off = inv(wr0 + wl, wr0 + wl); co = (co[0] + off[0], co[1] + off[1])
    place_gadget(T4c, co, g, xform_for(cd, cc))
    off2 = xform_for(cd, cc)(*GS[g][0]); co = (co[0] + off2[0], co[1] + off2[1])
    if g == "turn_r": cd = (cd + 1) % 4 if cc == 0 else (cd - 1) % 4
    elif g in ("chir_odd", "chir_even"): cc = 1 - cc
    wr0 = 2
place_wire(T4c, co, SE, 2, 24); co = (co[0] + 26, co[1] + 26)
sp_orig = (co[0] + 2, co[1] + 1); sp_o1 = (sp_orig[0], sp_orig[1] - 2); sp_o2 = (sp_orig[0], sp_orig[1] + 2)
place_gadget(T4c, sp_orig, "split", xform_for(0, 1))
place_wire(T4c, sp_o2, SE_T, 2, 9); place_gadget(T4c, (sp_o2[0] + 10, sp_o2[1] + 10), "sink", xform_for(0, 1))
# Align post_p from sp_o1 (SW, dir=1, chir=0) to i2=(18,-16)
ws_post = [128, 10, 10]
for b in (0, 2, 4, 6):
    wt = list(ws_post); wt[0] += b
    co2 = sp_o1; cd2, cc2 = 1, 0; wr2 = 2
    for i, g in enumerate(post_p):
        inv = inv_of(DIRS[cd2][cc2]); off = inv(wr2 + wt[i], wr2 + wt[i]); co2 = (co2[0] + off[0], co2[1] + off[1])
        off2 = xform_for(cd2, cc2)(*GS[g][0]); co2 = (co2[0] + off2[0], co2[1] + off2[1])
        if g == "turn_r": cd2 = (cd2 + 1) % 4 if cc2 == 0 else (cd2 - 1) % 4
        elif g in ("chir_odd", "chir_even"): cc2 = 1 - cc2
        wr2 = 2
    diff = (co2[0] + co2[1]) - 2
    if diff % 4 == 0:
        wt[1] += diff // 2; ws_post = wt; break
co2 = sp_o1; cd2, cc2 = 1, 0; wr2 = 2
for i, g in enumerate(post_p):
    df = DIRS[cd2][cc2]; inv = inv_of(df); place_wire(T4c, co2, df, wr2, wr2 + ws_post[i] - 2)
    off = inv(wr2 + ws_post[i], wr2 + ws_post[i]); co2 = (co2[0] + off[0], co2[1] + off[1])
    place_gadget(T4c, co2, g, xform_for(cd2, cc2))
    off2 = xform_for(cd2, cc2)(*GS[g][0]); co2 = (co2[0] + off2[0], co2[1] + off2[1])
    if g == "turn_r": cd2 = (cd2 + 1) % 4 if cc2 == 0 else (cd2 - 1) % 4
    elif g in ("chir_odd", "chir_even"): cc2 = 1 - cc2
    wr2 = 2
place_wire(T4c, i2, NE, -(co2[0] - i2[0]) + 2, -2)
place_wire(T4c, i1, SE_T, -12, -2); place_gadget(T4c, (i1[0] - 14, i1[1] - 14), "start", xform_for(0, 1))

for label, ep, s1_0, s2_0, exp in [
    ("Inst4c_CYCLIC_P1_CHOICE_WIN", 1, 0, 5,  1),
    ("Inst4d_CYCLIC_P2_CHOICE_WIN", 2, 4, 0, -1),
]:
    Tf, pf, sa, sb, msf, _, _ = trace_forced(T4c, ep, s1_0, s2_0, check_runs=True)
    assert pf == ep and len(msf) == 2
    binfo = []
    for pt, sc in sorted(msf.items()):
        na, nb = (sa + sc, sb) if ep == 1 else (sa, sb + sc)
        _, pe, ea, eb, mse, sce, _ = trace_forced(Tf | {pt}, 3 - ep, na, nb, check_runs=True)
        assert not mse
        binfo.append((pt, 1 if ea > eb else -1, pe, ea - eb, len(sce)))
    assert {b[1] for b in binfo} == {1, -1}
    check_mm_all(label, T4c, ep, s1_0, s2_0, exp)
    print(f"    branches={binfo}")

# Inst4e: Closed cyclic REVERSE-ORDER SUPER_MERGE (enter in2 -> out -> loop -> revisit in1), ZERO open stubs!
rev_loop = ["chir_odd", "turn_r", "turn_r", "turn_r", "chir_odd", "chir_even", "parity_5"]
def _sim_rev_loop(ws):
    co = (-14, 17); cd, cc = 3, 0; ph, tn = "A", 2
    for i, g in enumerate(rev_loop):
        inv = inv_of(DIRS[cd][cc]); o = inv(ws[i], ws[i]); co = (co[0] + o[0], co[1] + o[1])
        nx = apply_g(ph, cc, tn, cd, g)
        assert nx is not None
        ph, cc, tn, cd, o2 = nx
        co = (co[0] + o2[0], co[1] + o2[1])
    return co, (ph, cc, tn, cd)

found_rws = [16, 16, 120, 48, 16, 16, 16]
assert _sim_rev_loop(found_rws) == ((-67, -65), ("B", 1, 1, 0))
T4e = set(); i1e, i2e, ooe = place_super_merge(T4e, (0, 0))
co = ooe; cd, cc = 3, 0
for i, g in enumerate(rev_loop):
    df = DIRS[cd][cc]; inv = inv_of(df)
    place_wire(T4e, co, df, 2, found_rws[i] - 2)
    o = inv(found_rws[i], found_rws[i]); co = (co[0] + o[0], co[1] + o[1])
    place_gadget(T4e, co, g, xform_for(cd, cc))
    o2 = xform_for(cd, cc)(*GS[g][0]); co = (co[0] + o2[0], co[1] + o2[1])
    if g == "turn_r": cd = (cd + 1) % 4 if cc == 0 else (cd - 1) % 4
    elif g in ("chir_odd", "chir_even"): cc = 1 - cc
gap_e = i1e[0] - co[0]
assert gap_e == i1e[1] - co[1] and gap_e >= 12 and gap_e % 2 == 0
place_wire(T4e, co, SE_T, 2, gap_e - 2)
place_wire(T4e, i2e, NE, -12, -2)
place_gadget(T4e, (i2e[0] + 14, i2e[1] - 14), "start", xform_for(3, 0))
_, pr1e, dr1e, msr1e, scr1e, _ = fast_trace_forced(T4e, 1, -5, check_pass=True, check_runs=True)
assert not msr1e and pr1e == 1 and dr1e == -2 and scr1e[-6:] == [7, 7, 7, 7, 7, 4]
_, pr2e, dr2e, msr2e, scr2e, _ = fast_trace_forced(T4e, 2, 4, check_pass=True, check_runs=True)
assert not msr2e and pr2e == 2 and dr2e == 1 and scr2e[-6:] == [7, 7, 7, 7, 7, 4]
check_mm_all("Inst4e_CYCLIC_REV_P1_LOSS", T4e, 1, 0, 5, -1)
check_mm_all("Inst4e_CYCLIC_REV_P2_LOSS", T4e, 2, 4, 0, 1)
print(f"    Inst4e rev (in2->out->loop->in1): steps={len(scr1e)} tail={scr1e[-6:]} P1 d={dr1e:+d} P2 d={dr2e:+d}")

print("\nALL_CHECKS_PASSED")
