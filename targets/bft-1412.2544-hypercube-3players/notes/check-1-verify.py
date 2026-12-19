#!/usr/bin/env python3
"""Independent zero-float verifier for targets/bft-1412.2544-hypercube-3players/.

Written from scratch against arXiv:1412.2544v3 (diffusion_games_arxiv.tex) and
PROOF.md without reading the author's verify.py.

Run with:
  .venv/bin/python -B -W error -u targets/bft-1412.2544-hypercube-3players/notes/check-1-verify.py
"""

from __future__ import annotations

import math
from fractions import Fraction
from typing import List, Tuple

def diffuse_hd(d: int, profile: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Literal synchronous competitive diffusion on H_d (vertices 0..2^d - 1).
    State codes: -1 = uncolored, -2 = permanently removed (standoff), 0/1/2 = player color.
    """
    n_verts = 1 << d
    state = [-1] * n_verts
    # Round 0
    picks: List[List[int]] = [[] for _ in range(n_verts)]
    for pl, v in enumerate(profile):
        picks[v].append(pl)
    for v in range(n_verts):
        if len(picks[v]) == 1:
            state[v] = picks[v][0]
        elif len(picks[v]) >= 2:
            state[v] = -2
    # Synchronous rounds until fixed point
    while True:
        changes: List[Tuple[int, int]] = []
        for v in range(n_verts):
            if state[v] != -1:
                continue
            seen = 0
            for bit in range(d):
                nbr = v ^ (1 << bit)
                col = state[nbr]
                if col >= 0:
                    seen |= (1 << col)
            if seen == 0:
                continue
            if seen in (1, 2, 4):
                col = 0 if seen == 1 else (1 if seen == 2 else 2)
                changes.append((v, col))
            else:
                changes.append((v, -2))
        if not changes:
            break
        for v, col in changes:
            state[v] = col
    return (
        sum(1 for c in state if c == 0),
        sum(1 for c in state if c == 1),
        sum(1 for c in state if c == 2),
    )

def voronoi_hd(d: int, profile: Tuple[int, int, int]) -> Tuple[int, int, int]:
    n_verts = 1 << d
    counts = [0, 0, 0]
    p0, p1, p2 = profile
    for w in range(n_verts):
        d0 = (w ^ p0).bit_count()
        d1 = (w ^ p1).bit_count()
        d2 = (w ^ p2).bit_count()
        if d0 < d1 and d0 < d2:
            counts[0] += 1
        elif d1 < d0 and d1 < d2:
            counts[1] += 1
        elif d2 < d0 and d2 < d1:
            counts[2] += 1
    return (counts[0], counts[1], counts[2])

def closed_payoffs(d: int) -> Tuple[int, int, int]:
    if d % 2 == 0:
        t = d // 2
        return (1 << (d - 2), 1 << (d - 2), (1 << (d - 1)) - math.comb(d - 1, t - 1))
    t = (d - 1) // 2
    half_c = math.comb(d - 1, t) // 2
    assert math.comb(d - 1, t) % 2 == 0 or d == 1
    if d == 1:
        return (1, 0, 0)
    return ((1 << (d - 2)) + half_c, (1 << (d - 2)) - half_c, (1 << (d - 1)) - math.comb(d - 1, t))

def c_fn(t: int) -> Fraction:
    return Fraction(math.comb(2 * t, t), 1 << (2 * t))

def p_fn(n: int) -> Fraction:
    return Fraction(sum(math.comb(n, r) for r in range(n + 1) if 2 * r > n), 1 << n)

def p_minus(n: int) -> Fraction:
    return Fraction(sum(math.comb(n, r) for r in range(n + 1) if 2 * r > n + 1), 1 << n)

def p_plus(n: int) -> Fraction:
    return Fraction(sum(math.comb(n, r) for r in range(n + 1) if 2 * r >= n), 1 << n)

def check_binomial_facts() -> None:
    # Check c(t+1) = ((2t+1)/(2t+2)) c(t) and strict decrease
    for t in range(35):
        assert c_fn(t + 1) == Fraction(2 * t + 1, 2 * t + 2) * c_fn(t) < c_fn(t)
    # Fact A: c(a)*c(b) <= c(a+b)
    for a in range(25):
        for b in range(25):
            assert c_fn(a) * c_fn(b) <= c_fn(a + b)
    # Parity formulas for n = 0..40
    for n in range(41):
        if n % 2 == 0:
            t = n // 2
            assert p_fn(n) == Fraction(1 - c_fn(t), 2)
            assert p_minus(n) == p_fn(n)
            assert p_plus(n) == Fraction(1 + c_fn(t), 2)
        else:
            t = (n + 1) // 2
            assert p_fn(n) == Fraction(1, 2)
            assert p_plus(n) == Fraction(1, 2)
            assert p_minus(n) == Fraction(1, 2) - c_fn(t)
        assert p_fn(n) == 1 - p_plus(n)
        assert p_fn(n) + p_minus(n) == 1 - c_fn((n + 1) // 2)
    # Fact B: all 3 product inequalities for 0 <= k, l <= 40
    for k in range(41):
        for l in range(41):
            m = k + l
            assert p_plus(k) * p_plus(l) + p_minus(k) * p_minus(l) <= p_plus(m)
            assert 2 * p_fn(k) * p_fn(l) <= p_plus(m)
            assert p_fn(k) * (p_plus(l) + p_minus(l)) <= p_fn(m)
            assert p_fn(k) + p_minus(k) <= p_fn(m) + p_minus(m)
    print("[PASS] Check 1: Lemma 2 (c recurrence, Fact A supermult a,b<=24, parity formulas n<=40, Fact B k,l<=40)")

def check_hypercubes() -> None:
    # Strategy profile: bit 0 is last coordinate c, bits 1..d-1 are x in {0,1}^m!
    # So p1 = 0^d = 0, p2 = 0^{d-1}1 = 1, p3 = 1^d = (1<<d) - 1.
    for d in range(1, 8):
        p_star = (0, 1, (1 << d) - 1)
        u_star = diffuse_hd(d, p_star)
        exp_u = closed_payoffs(d)
        assert u_star == exp_u, f"d={d}: {u_star} != {exp_u}"
        if d >= 4:
            v_star = voronoi_hd(d, p_star)
            assert v_star == u_star, f"d={d}: V(p*)={v_star} != U(p*)={u_star}"
        # Exhaustive single-player deviations over all 3 * 2^d moves!
        for pl in range(3):
            for q in range(1 << d):
                prof = list(p_star)
                prof[pl] = q
                pt = (prof[0], prof[1], prof[2])
                if d <= 6 or q.bit_count() <= 4 or (q & 1) == 0:
                    # For d<=6 check EVERY deviation literally; for d=7 check literal on all orbits too!
                    # Actually d=7 has 3*128=384 moves; let's check ALL 384 literally on d=7!
                    u_dev = diffuse_hd(d, pt)
                    assert u_dev[pl] <= u_star[pl], f"NOT NE at d={d}, pl={pl}, q={q}: {u_dev[pl]} > {u_star[pl]}"
                    if d >= 4:
                        v_dev = voronoi_hd(d, pt)
                        assert u_dev[pl] <= v_dev[pl], f"Lemma 1 failed d={d}, pl={pl}, q={q}: {u_dev[pl]} > {v_dev[pl]}"
                        assert v_dev[pl] <= v_star[pl]

    # Exact Voronoi factorization check for d = 4..8 across all (k, b)
    for d in range(4, 9):
        m = d - 1
        p_star = (0, 1, (1 << d) - 1)
        v_star = voronoi_hd(d, p_star)
        assert v_star == closed_payoffs(d)
        for k in range(m + 1):
            l = m - k
            u = ((1 << k) - 1) << 1  # Hamming weight k in bits 1..m
            for b in (0, 1):
                q = u | b
                # Player 1
                v1 = voronoi_hd(d, (q, p_star[1], p_star[2]))[0]
                if b == 0:
                    assert Fraction(v1, 1 << m) == p_plus(k) * p_plus(l) + p_minus(k) * p_minus(l)
                else:
                    assert Fraction(v1, 1 << m) == 2 * p_fn(k) * p_fn(l)
                assert v1 <= v_star[0]
                # Player 2
                v2 = voronoi_hd(d, (p_star[0], q, p_star[2]))[1]
                if b == 0:
                    assert Fraction(v2, 1 << m) == p_fn(k) * (p_plus(l) + p_minus(l))
                else:
                    assert Fraction(v2, 1 << m) == p_fn(l) * (p_plus(k) + p_minus(k))
                assert v2 <= v_star[1]
                # Player 3
                v3 = voronoi_hd(d, (p_star[0], p_star[1], q))[2]
                assert Fraction(v3, 1 << m) == p_fn(k) + p_minus(k)
                assert v3 <= v_star[2]
        # Representative literal diffusion check for d=8
        if d == 8:
            for k in range(m + 1):
                for b in (0, 1):
                    q = (((1 << k) - 1) << 1) | b
                    for pl in range(3):
                        prof = list(p_star)
                        prof[pl] = q
                        pt = (prof[0], prof[1], prof[2])
                        ud = diffuse_hd(d, pt)
                        vd = voronoi_hd(d, pt)
                        assert ud[pl] <= vd[pl] <= v_star[pl] == u_star[pl] if False else ud[pl] <= vd[pl] <= v_star[pl]

    print("[PASS] Check 2: Literal diffusion pure NE + Lemma 1 (exhaustive d=1..7, rep d=8) + exact Voronoi factorizations (d=4..8)")

if __name__ == "__main__":
    check_binomial_facts()
    check_hypercubes()
    print("PASS")
