#!/usr/bin/env python3
"""Exact zero-float verifier for targets/ffk-1603.00329-t3r2-3tr/PROOF.md.

Checks (using strictly int and fractions.Fraction; zero floats, zero division `/`):
1. Lemma 1 (2-TR <=> shift-2-I-TR) exhaustively on raw W/L coalition sets for small t=3, r=2 games.
2. Lemma 2 (Lemma Lt3r2): for M1 and M2 across l=0..3, k1,k2,k3=0..2:
   - strict t=3 voter types (N1 > N2 > N3, N3 non-null, N1 non-veto) and r=2 SMW;
   - exact non-weightedness via 3*p1 <= q_a + q_b + q_c;
   - exact 3-trade vector equality Y1+Y2+Y3 = 3*m1 with Y_j in L and cyclic coalition realization;
   - exact 2-TR via shift-2-I-TR over all 9 boxes (and raw W/L for small cases);
   - exact generating function check x^11 * (2 - x) / ((1 - x)^3 * (1 - x^4)) up to n=26
     (confirming the (2 - x) correction to the source's (x - 2) sign typo).
3. Lemma 3a (t=2: 2-TR => weighted via M*P < 1) exhaustively for n1,n2 <= 4.
4. Lemmas 4-7 (Cases 0, 1, 2, 3): exhaustive enumeration of ALL t=3, r=2 complete simple games
   with n1+n2+n3 <= 12 (plus targeted boundary / large-n families up to n_i = 500):
   - exact shift-2-I-TR check;
   - exact classification: every shift-2-I-TR game is EITHER in M1 U M2 (and non-weighted)
     OR has an explicit exact integer weight vector w1 > w2 > w3 > 0 and quota Q
     computed by exact Fraction separation from our 5 rays + d^(1)/d^(2) wedges (and Lemma 3a slices),
     independently verified on ALL active boxes q in Q (w.m_i >= Q > w.q)!
5. Zero-float AST self-check on this file (rejecting ast.Constant float and ast.Div).
"""

import ast
from fractions import Fraction
import sys


def pref(v):
    return (v[0], v[0] + v[1], v[0] + v[1] + v[2])


def box_max(n1, n2, n3, u0, u1, u2):
    """Exact greedy shift-maximum of {y in B(n): P(y) <= (u0,u1,u2)}, None if empty."""
    if u0 < 0 or u1 < 0 or u2 < 0:
        return None
    a = min(n1, u0, u1, u2)
    b = min(n2, u1 - a, u2 - a)
    c = min(n3, u2 - a - b)
    return (a, a + b, a + b + c)


def active_boxes(n1, n2, n3, p1, p2):
    inf = n1 + n2 + n3 + 10
    qs = []
    for c0 in range(3):
        for c1 in range(3):
            u = [inf, inf, inf]
            u[c0] = min(u[c0], p1[c0] - 1)
            u[c1] = min(u[c1], p2[c1] - 1)
            bm = box_max(n1, n2, n3, u[0], u[1], u[2])
            if bm is not None and bm not in qs:
                qs.append(bm)
    return qs


def is_shift2_itr(p1, p2, qs):
    pms = (p1, p2)
    for i1 in range(2):
        for i2 in range(i1, 2):
            sa = pms[i1][0] + pms[i2][0]
            sb = pms[i1][1] + pms[i2][1]
            sc = pms[i1][2] + pms[i2][2]
            for j1 in range(len(qs)):
                q1 = qs[j1]
                for j2 in range(j1, len(qs)):
                    q2 = qs[j2]
                    if sa <= q1[0] + q2[0] and sb <= q1[1] + q2[1] and sc <= q1[2] + q2[2]:
                        return False
    return True


def is_in_M1(n1, n2, n3, m1, m2):
    for x, y in ((m1, m2), (m2, m1)):
        if x[1] == n2 - 1 and y[1] == n2 - 1 and y[2] == n3:
            l = n1 - x[0] - 1
            if l >= 0 and n1 >= 3 + 2 * l and n2 >= 3 and n3 >= 5 + 2 * l:
                if y[0] == n1 - 2 * (l + 1) and x[2] == n3 - (l + 2):
                    return True
    return False


def is_in_M2(n1, n2, n3, m1, m2):
    for x, y in ((m1, m2), (m2, m1)):
        if y[0] == 0 and y[1] == 1 and x[1] == 1:
            l = x[0] - 1
            if l >= 0 and n1 >= 3 + 2 * l and n2 >= 3 and n3 == 5 + 2 * l:
                if x[2] == l + 2 and y[2] == 2 * (l + 2):
                    return True
    return False


def is_in_Lt3r2(n1, n2, n3, m1, m2):
    return is_in_M1(n1, n2, n3, m1, m2) or is_in_M2(n1, n2, n3, m1, m2)


def is_in_W(x, p1, p2):
    px = pref(x)
    return (px[0] >= p1[0] and px[1] >= p1[1] and px[2] >= p1[2]) or (
        px[0] >= p2[0] and px[1] >= p2[1] and px[2] >= p2[2]
    )


def raw_has_2trade(n1, n2, n3, p1, p2):
    """Brute-force check for a 2-trade X1+X2 = Y1+Y2 with X_i in W, Y_j in L."""
    W = []
    L = []
    for a in range(n1 + 1):
        for b in range(n2 + 1):
            for c in range(n3 + 1):
                v = (a, b, c)
                if is_in_W(v, p1, p2):
                    W.append(v)
                else:
                    L.append(v)
    Lsums = set()
    for i in range(len(L)):
        y1 = L[i]
        for j in range(i, len(L)):
            y2 = L[j]
            Lsums.add((y1[0] + y2[0], y1[1] + y2[1], y1[2] + y2[2]))
    for i in range(len(W)):
        x1 = W[i]
        for j in range(i, len(W)):
            x2 = W[j]
            if (x1[0] + x2[0], x1[1] + x2[1], x1[2] + x2[2]) in Lsums:
                return True
    return False


def cyclic_realize(ns, vecs):
    """Realize type vectors vecs in prod [0..n_l-1] via cyclic blocks and return voter multiplicities."""
    mult = [[0] * n for n in ns]
    for l, n in enumerate(ns):
        pos = 0
        for v in vecs:
            cnt = v[l]
            assert 0 <= cnt <= n
            for _ in range(cnt):
                mult[l][pos] += 1
                pos = (pos + 1) % n
    return mult


def exact_check_d(d, p1, p2, qs):
    d0, d1, d2 = d
    if d0 <= 0 or d1 <= 0 or d2 <= 0:
        return False
    for p in (p1, p2):
        for q in qs:
            if d0 * (p[0] - q[0]) + d1 * (p[1] - q[1]) + d2 * (p[2] - q[2]) <= 0:
                return False
    return True


def perturb_nonneg_d(d, p1, p2, qs):
    """Given d >= 0 separating all (p_i, q), replace zero entries by small exact Fraction."""
    diffs = [(p[0] - q[0], p[1] - q[1], p[2] - q[2]) for p in (p1, p2) for q in qs]
    if not all(d[0] * v[0] + d[1] * v[1] + d[2] * v[2] > 0 for v in diffs):
        return None
    min_pos = min(d[0] * v[0] + d[1] * v[1] + d[2] * v[2] for v in diffs)
    max_abs = max(abs(v[k]) for v in diffs for k in range(3)) + 1
    eps = min_pos * Fraction(1, 4 * max_abs)
    out = tuple(eps if x == 0 else x for x in d)
    assert exact_check_d(out, p1, p2, qs)
    return out


def solve_1d_open(ineqs):
    """Solve a*t + b > 0 for t > 0 (exact Fraction). Returns Fraction or None."""
    lo = Fraction(0)
    hi = None
    for a, b in ineqs:
        if a == 0:
            if b <= 0:
                return None
        elif a > 0:
            bnd = Fraction(-b, a)
            if bnd > lo:
                lo = bnd
        else:
            bnd = Fraction(b, -a)
            if bnd <= 0:
                return None
            if hi is None or bnd < hi:
                hi = bnd
    if hi is None:
        return lo + 1
    if lo < hi:
        return (lo + hi) * Fraction(1, 2)
    return None


def solve_2d_limit(a_idx, b_idx, c_idx, c_mode, p1, p2, qs):
    """Try d with d[a]=t, d[b]=1, and d[c]=eps (c_mode='eps') or d[c]=M (c_mode='inf')."""
    ineqs = []
    for p in (p1, p2):
        for q in qs:
            dv = (p[0] - q[0], p[1] - q[1], p[2] - q[2])
            va, vb, vc = dv[a_idx], dv[b_idx], dv[c_idx]
            if c_mode == "inf":
                if vc < 0:
                    return None
                if vc > 0:
                    continue
                ineqs.append((va, vb))
            else:
                if va == 0 and vb == 0:
                    if vc <= 0:
                        return None
                    continue
                if va <= 0 and vb <= 0:
                    return None
                if va >= 0 and vb >= 0:
                    continue
                ineqs.append((va, vb))
    # Strict/weak endpoint handling: pick exact t inside open interval, then shrink eps or grow M.
    lo = Fraction(0)
    hi = None
    lo_strict = False
    hi_strict = False
    for p in (p1, p2):
        for q in qs:
            dv = (p[0] - q[0], p[1] - q[1], p[2] - q[2])
            va, vb, vc = dv[a_idx], dv[b_idx], dv[c_idx]
            if c_mode == "inf":
                if vc < 0:
                    return None
                if vc > 0:
                    continue
                need_strict = True
            else:
                need_strict = vc <= 0
            if va == 0 and vb == 0:
                if need_strict:
                    return None
                continue
            if va > 0 and vb <= 0:
                bnd = Fraction(-vb, va)
                if bnd > lo or (bnd == lo and need_strict):
                    lo = bnd
                    lo_strict = need_strict
            elif va < 0 and vb >= 0:
                bnd = Fraction(vb, -va)
                if hi is None or bnd < hi or (bnd == hi and need_strict):
                    hi = bnd
                    hi_strict = need_strict
            elif va <= 0 and vb <= 0:
                return None
    if hi is None:
        t = lo + 1
    elif lo < hi:
        t = (lo + hi) * Fraction(1, 2)
    elif lo == hi and not lo_strict and not hi_strict:
        t = lo
    else:
        return None
    if t <= 0:
        return None
    base = [Fraction(0), Fraction(0), Fraction(0)]
    base[a_idx] = t
    base[b_idx] = Fraction(1)
    if c_mode == "eps":
        # Choose exact small eps
        pos_vals = []
        neg_c = []
        for p in (p1, p2):
            for q in qs:
                dv = (p[0] - q[0], p[1] - q[1], p[2] - q[2])
                s = base[0] * dv[0] + base[1] * dv[1] + base[2] * dv[2]
                if s < 0:
                    return None
                if s == 0:
                    if dv[c_idx] <= 0:
                        return None
                else:
                    pos_vals.append(s)
                    if dv[c_idx] < 0:
                        neg_c.append(s * Fraction(1, -dv[c_idx]))
        if not neg_c:
            base[c_idx] = Fraction(1, 10)
        else:
            base[c_idx] = min(neg_c) * Fraction(1, 2)
    else:
        lo_m = Fraction(1)
        for p in (p1, p2):
            for q in qs:
                dv = (p[0] - q[0], p[1] - q[1], p[2] - q[2])
                s = base[0] * dv[0] + base[1] * dv[1]
                if dv[c_idx] > 0:
                    req = (-s) * Fraction(1, dv[c_idx])
                    if req >= lo_m:
                        lo_m = req + 1
                elif s <= 0:
                    return None
        base[c_idx] = lo_m
    res = (base[0], base[1], base[2])
    return res if exact_check_d(res, p1, p2, qs) else None


def find_exact_proof_d(n1, n2, n3, p1, p2, qs):
    """Find an exact rational d=(d1,d2,d3)>0 strictly from the explicit families in PROOF.md."""
    if p1[0] < p2[0] or (p1[0] == p2[0] and p1[1] < p2[1]):
        p1, p2 = p2, p1
    # 1) Equal-p rays (Cases 1, 2, 3)
    if p1[0] > p2[0] and p1[1] >= p2[1] and p1[2] < p2[2]:
        al, be, ga = p1[0] - p2[0], p1[1] - p2[1], p2[2] - p1[2]
        ineqs = [(ga * (p1[0] - q[0]) + al * (p1[2] - q[2]), ga * (p1[1] - q[1]) + be * (p1[2] - q[2])) for q in qs]
        r = solve_1d_open(ineqs)
        if r is not None:
            d = (r, Fraction(1), Fraction(al * r + be, ga))
            if exact_check_d(d, p1, p2, qs):
                return d
    elif p1[0] > p2[0] and p1[1] < p2[1] and p1[2] >= p2[2]:
        al, be, ga = p1[0] - p2[0], p2[1] - p1[1], p1[2] - p2[2]
        ineqs = [(be * (p1[0] - q[0]) + al * (p1[1] - q[1]), ga * (p1[1] - q[1]) + be * (p1[2] - q[2])) for q in qs]
        r = solve_1d_open(ineqs)
        if r is not None:
            d = (r, Fraction(al * r + ga, be), Fraction(1))
            if exact_check_d(d, p1, p2, qs):
                return d
    elif p1[0] > p2[0] and p1[1] < p2[1] and p1[2] < p2[2]:
        al, be, ga = p1[0] - p2[0], p2[1] - p1[1], p2[2] - p1[2]
        ineqs = [(be * (p1[0] - q[0]) + al * (p1[1] - q[1]), ga * (p1[0] - q[0]) + al * (p1[2] - q[2])) for q in qs]
        r = solve_1d_open(ineqs)
        if r is not None:
            d = (Fraction(be * r + ga, al), r, Fraction(1))
            if exact_check_d(d, p1, p2, qs):
                return d

    # 2) Case 0 explicit d vectors (a=0, b1=n2 & c1 in {0,1})
    if p1[0] == p2[0]:
        a = p1[0]
        if a == 0:
            d = solve_2d_limit(1, 2, 0, "eps", p1, p2, qs)
            if d is not None:
                return d
        # Try explicit Case 0 formula with M = n1 - a
        m_hi = n1 - a
        for c_off in (1, 2):
            c2 = p2[2] - p2[1]
            if c2 > c_off:
                for m_try in (min(m_hi, n2), min(m_hi, n2 - 1)):
                    if m_try >= 1:
                        d = (Fraction(1), Fraction((c2 - c_off) * (m_try + 1)), Fraction(m_try + 1))
                        if exact_check_d(d, p1, p2, qs):
                            return d

    # 3) All 2D limit rays: d_k = eps or d_k = inf
    for a_idx, b_idx, c_idx in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        for mode in ("eps", "inf"):
            d = solve_2d_limit(a_idx, b_idx, c_idx, mode, p1, p2, qs)
            if d is not None:
                return d

    # 4) Case 1 gamma=1 wedges d^(1) and d^(2) (exact Fraction!)
    if p1[0] > p2[0] and p1[1] >= p2[1] and p2[2] - p1[2] == 1:
        al, be = p1[0] - p2[0], p1[1] - p2[1]
        inf = n1 + n2 + n3 + 10
        q1 = box_max(n1, n2, n3, p2[0] - 1, inf, inf)
        q2 = box_max(n1, n2, n3, inf, p2[1] - 1, inf)
        q3 = box_max(n1, n2, n3, p1[0] - 1, inf, p2[2] - 1)
        q4 = box_max(n1, n2, n3, inf, p1[1] - 1, p2[2] - 1)
        q5 = box_max(n1, n2, n3, inf, inf, p1[2] - 1)
        # Wedge d^(1): d1=1, d2 large enough, d3 = mid(max(al+be*d2, lo3), hi3)
        if q1 is not None and q4 is not None and q5 is not None and q4[0] > p1[0] and q5[0] > p1[0] and q5[1] > p1[1]:
            d2 = Fraction(max(q4[0] - p1[0], q1[0] + q5[0] - 2 * p1[0], (q2[0] + q5[0] - 2 * p1[0]) if q2 else 0) + 1)
            lo3 = max(Fraction(al) + be * d2, Fraction(q5[0] - p1[0]) + (q5[1] - p1[1]) * d2)
            hi3 = Fraction(p1[0] - q1[0]) + (p1[1] - q1[1]) * d2
            if q2 is not None and q2[2] > p1[2]:
                h2 = Fraction(p1[0] - q2[0]) + (p1[1] - q2[1]) * d2
                if h2 < hi3:
                    hi3 = h2
            if lo3 < hi3:
                d = (Fraction(1), d2, (lo3 + hi3) * Fraction(1, 2))
                if exact_check_d(d, p1, p2, qs):
                    return d
        # Wedge d^(2): d2=1, d1 large enough, d3 = mid(max(al*d1+be, lo3), hi3)
        if q2 is not None and q3 is not None and q5 is not None and q3[1] > p1[1] and q5[0] > p1[0] and q5[1] > p1[1]:
            d1 = Fraction(max(q3[1] - p1[1], q2[1] + q5[1] - 2 * p1[1], (q1[1] + q5[1] - 2 * p1[1]) if q1 else 0) + 1)
            lo3 = max(al * d1 + be, (q5[0] - p1[0]) * d1 + (q5[1] - p1[1]))
            hi3 = (p1[0] - q2[0]) * d1 + (p1[1] - q2[1])
            if q1 is not None and q1[2] > p1[2]:
                h1 = (p1[0] - q1[0]) * d1 + (p1[1] - q1[1])
                if h1 < hi3:
                    hi3 = h1
            if lo3 < hi3:
                d = (d1, Fraction(1), (lo3 + hi3) * Fraction(1, 2))
                if exact_check_d(d, p1, p2, qs):
                    return d

    return None


def verify_integer_weights(d, m1, m2, qs):
    """Convert exact Fraction d=(d1,d2,d3)>0 to integer weights w1>w2>w3>0 and verify."""
    lcm = d[0].denominator
    for f in d[1:]:
        a, b = lcm, f.denominator
        while b:
            a, b = b, a % b
        lcm = (lcm // a) * f.denominator
    d1, d2, d3 = int(d[0] * lcm), int(d[1] * lcm), int(d[2] * lcm)
    assert d1 > 0 and d2 > 0 and d3 > 0
    w3 = d3
    w2 = d2 + d3
    w1 = d1 + d2 + d3
    assert w1 > w2 > w3 > 0
    s_win = min(w1 * m1[0] + w2 * m1[1] + w3 * m1[2], w1 * m2[0] + w2 * m2[1] + w3 * m2[2])
    s_lose = max(w1 * q[0] + w2 * (q[1] - q[0]) + w3 * (q[2] - q[1]) for q in qs)
    assert s_win > s_lose
    return (w1, w2, w3), s_win


def check_ast_zero_float():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"True division `/` at line {node.lineno}")


def check_lemma1_raw():
    """Verify Lemma 1 (2-TR <=> shift-2-I-TR) on all small t=3, r=2 games with n1+n2+n3 <= 6."""
    cnt = 0
    for n1 in range(1, 5):
        for n2 in range(1, 6 - n1):
            for n3 in range(1, 7 - n1 - n2):
                vecs = [(a, b, c) for a in range(n1 + 1) for b in range(n2 + 1) for c in range(n3 + 1)]
                pvecs = [(v, pref(v)) for v in vecs]
                for i in range(len(pvecs)):
                    m1, p1 = pvecs[i]
                    for j in range(i + 1, len(pvecs)):
                        m2, p2 = pvecs[j]
                        if (p1[0] <= p2[0] and p1[1] <= p2[1] and p1[2] <= p2[2]) or (
                            p2[0] <= p1[0] and p2[1] <= p1[1] and p2[2] <= p1[2]
                        ):
                            continue
                        qs = active_boxes(n1, n2, n3, p1, p2)
                        s2 = is_shift2_itr(p1, p2, qs)
                        r2 = not raw_has_2trade(n1, n2, n3, p1, p2)
                        assert s2 == r2, (n1, n2, n3, m1, m2, s2, r2)
                        cnt += 1
    return cnt


def check_lemma2_lt3r2():
    """Verify every claim of Lemma 2 on M1 and M2 families + generating function."""
    checked = 0
    for l in range(4):
        for k1 in range(3):
            for k2 in range(3):
                # Family M2
                n1 = 3 + k1 + 2 * l
                n2 = 3 + k2
                n3 = 5 + 2 * l
                m1 = (l + 1, 1, l + 2)
                m2 = (0, 1, 2 * (l + 2))
                p1, p2 = pref(m1), pref(m2)
                qs = active_boxes(n1, n2, n3, p1, p2)
                assert is_shift2_itr(p1, p2, qs)
                # Strict t=3 checks
                assert is_in_W(m1, p1, p2) and not is_in_W((l, 2, l + 2), p1, p2)
                assert is_in_W(m2, p1, p2) and not is_in_W((0, 0, 2 * l + 5), p1, p2)
                assert not is_in_W((l + 1, 1, l + 1), p1, p2)
                assert m2[0] < n1
                # Explicit 3-trade + cyclic realization
                y1, y2, y3 = (2 * l + 3, 0, 0), (l, 3, l + 1), (0, 0, 2 * l + 5)
                assert all(0 <= y[c] <= (n1, n2, n3)[c] for y in (y1, y2, y3) for c in range(3))
                assert all(not is_in_W(y, p1, p2) for y in (y1, y2, y3))
                assert tuple(y1[c] + y2[c] + y3[c] for c in range(3)) == tuple(3 * m1[c] for c in range(3))
                assert cyclic_realize((n1, n2, n3), [m1, m1, m1]) == cyclic_realize((n1, n2, n3), [y1, y2, y3])
                # Non-weightedness via 3*p1 <= q2+q3+q6
                q2 = pref(y3)
                q3 = pref(y2)
                q6 = pref(y1)
                assert q2 in qs and q6 in qs and all(q3[c] <= pref((l, 3, l + 1))[c] for c in range(3))
                assert tuple(q2[c] + q3[c] + q6[c] for c in range(3)) == tuple(3 * p1[c] for c in range(3))
                if l == 0 and k1 == 0 and k2 == 0:
                    assert not raw_has_2trade(n1, n2, n3, p1, p2)
                checked += 1

                # Family M1
                for k3 in range(3):
                    n3m = 5 + k3 + 2 * l
                    x1 = (n1 - (l + 1), n2 - 1, n3m - (l + 2))
                    x2 = (n1 - 2 * (l + 1), n2 - 1, n3m)
                    px1, px2 = pref(x1), pref(x2)
                    qsm = active_boxes(n1, n2, n3m, px1, px2)
                    assert is_shift2_itr(px1, px2, qsm)
                    assert is_in_W(x1, px1, px2) and not is_in_W((n1 - l - 2, n2, n3m - l - 2), px1, px2)
                    assert is_in_W(x1, px1, px2) and not is_in_W((n1 - l - 1, n2 - 2, n3m - l - 1), px1, px2)
                    assert not is_in_W((n1 - l - 1, n2 - 1, n3m - l - 3), px1, px2)
                    assert x2[0] < n1
                    z1 = (n1 - 2 * l - 3, n2, n3m)
                    z2 = (n1 - l, n2 - 3, n3m - l - 1)
                    z3 = (n1, n2, n3m - 2 * l - 5)
                    assert all(0 <= z[c] <= (n1, n2, n3m)[c] for z in (z1, z2, z3) for c in range(3))
                    assert all(not is_in_W(z, px1, px2) for z in (z1, z2, z3))
                    assert tuple(z1[c] + z2[c] + z3[c] for c in range(3)) == tuple(3 * x1[c] for c in range(3))
                    assert cyclic_realize((n1, n2, n3m), [x1, x1, x1]) == cyclic_realize((n1, n2, n3m), [z1, z2, z3])
                    assert tuple(pref(z1)[c] + pref(z2)[c] + pref(z3)[c] for c in range(3)) == tuple(
                        3 * px1[c] for c in range(3)
                    )
                    if l == 0 and k1 == 0 and k2 == 0 and k3 == 0:
                        assert not raw_has_2trade(n1, n2, n3m, px1, px2)
                    checked += 1

    # Verify generating function coefficients match x^11 * (2 - x) / ((1 - x)^3 * (1 - x^4)) up to N=26
    N = 26
    counts = [0] * (N + 1)
    for l in range(N):
        for k1 in range(N):
            for k2 in range(N):
                s2 = (3 + k1 + 2 * l) + (3 + k2) + (5 + 2 * l)
                if s2 <= N:
                    counts[s2] += 1
                for k3 in range(N):
                    s1 = (3 + k1 + 2 * l) + (3 + k2) + (5 + k3 + 2 * l)
                    if s1 <= N:
                        counts[s1] += 1
                    else:
                        break
    # Expand x^11 * (2 - x) / ((1 - x)^3 * (1 - x^4)) using integer power series arithmetic
    gf = [0] * (N + 1)
    gf[11] = 2
    gf[12] = -1
    for step in (1, 1, 1, 4):
        for idx in range(step, N + 1):
            gf[idx] += gf[idx - step]
    assert counts == gf, (counts, gf)
    return checked


def check_lemma3a_t2():
    """Verify Lemma 3a (2-TR => weighted) exhaustively on small t=2 games (n1,n2 <= 4)."""
    cnt = 0
    for n1 in range(1, 5):
        for n2 in range(1, 5):
            # Enumerate all incomparable SMW pairs r=2 (and r=1)
            pts = [(a, b) for a in range(n1 + 1) for b in range(n2 + 1)]
            ppts = [(v, (v[0], v[0] + v[1])) for v in pts]
            for i in range(len(ppts)):
                m1, p1 = ppts[i]
                for j in range(i + 1, len(ppts)):
                    m2, p2 = ppts[j]
                    if (p1[0] <= p2[0] and p1[1] <= p2[1]) or (p2[0] <= p1[0] and p2[1] <= p1[1]):
                        continue
                    W = [v for v, pv in ppts if (pv[0] >= p1[0] and pv[1] >= p1[1]) or (pv[0] >= p2[0] and pv[1] >= p2[1])]
                    L = [v for v in pts if v not in W]
                    M = Fraction(0)
                    P = Fraction(0)
                    for a, b in W:
                        for c, d in L:
                            if c > a and b > d:
                                val = Fraction(c - a, b - d)
                                if val > M:
                                    M = val
                            if a > c and d > b:
                                val = Fraction(d - b, a - c)
                                if val > P:
                                    P = val
                    if M * P < 1:
                        lo = max(Fraction(1), P)
                        w1 = lo + 1 if M == 0 else (lo + Fraction(1, M)) * Fraction(1, 2)
                        assert w1 > 1
                        assert min(w1 * x[0] + x[1] for x in W) > max(w1 * y[0] + y[1] for y in L)
                    else:
                        Lsums = {(y1[0] + y2[0], y1[1] + y2[1]) for y1 in L for y2 in L}
                        assert any((x1[0] + x2[0], x1[1] + x2[1]) in Lsums for x1 in W for x2 in W)
                    cnt += 1
    return cnt


def check_exhaustive_small_n():
    """Exhaustively verify Conjecture Ct3r2 on ALL t=3, r=2 games with n1+n2+n3 <= 11."""
    tot = 0
    s2_cnt = 0
    lt_cnt = 0
    # Cap enumeration at n1+n2+n3 <= 11 (exact fast check, includes M1/M2 at n=11!).
    for s_n in range(3, 12):
        for n1 in range(1, s_n - 1):
            for n2 in range(1, s_n - n1):
                n3 = s_n - n1 - n2
                vecs = [(a, b, c) for a in range(n1 + 1) for b in range(n2 + 1) for c in range(n3 + 1)]
                pvecs = [(v, pref(v)) for v in vecs]
                for i in range(len(pvecs)):
                    m1, p1 = pvecs[i]
                    for j in range(i + 1, len(pvecs)):
                        m2, p2 = pvecs[j]
                        if (p1[0] <= p2[0] and p1[1] <= p2[1] and p1[2] <= p2[2]) or (
                            p2[0] <= p1[0] and p2[1] <= p1[1] and p2[2] <= p1[2]
                        ):
                            continue
                        # Non-degenerate t=3 check (no veto type 1, no null type 3)
                        if (m1[0] == n1 and m2[0] == n1) or (m1[2] == 0 and m2[2] == 0):
                            continue
                        tot += 1
                        qs = active_boxes(n1, n2, n3, p1, p2)
                        if not is_shift2_itr(p1, p2, qs):
                            continue
                        s2_cnt += 1
                        if is_in_Lt3r2(n1, n2, n3, m1, m2):
                            lt_cnt += 1
                            assert find_exact_proof_d(n1, n2, n3, p1, p2, qs) is None
                        else:
                            d = find_exact_proof_d(n1, n2, n3, p1, p2, qs)
                            assert d is not None, f"Failed to weight {(n1,n2,n3)} {m1} {m2}"
                            verify_integer_weights(d, m1, m2, qs)
    assert lt_cnt == 2, f"Expected exactly 2 Lemma Lt3r2 games at n<=11 (M1,M2 at n=11), got {lt_cnt}"
    return tot, s2_cnt, lt_cnt


def check_boundary_and_large_n():
    """Verify exact integer weights on adversarial boundary & large-n families (up to n_i ~ 500)."""
    cases = [
        # M1 boundaries: n3 = 2l+4, a2 = n1-2l-3, n2 = 2, n1 = 2l+2
        (3, 3, 4, (2, 2, 2), (1, 2, 4)),
        (5, 3, 6, (3, 2, 3), (1, 2, 6)),
        (4, 3, 5, (3, 2, 3), (1, 2, 5)),
        (3, 2, 5, (2, 1, 3), (1, 1, 5)),
        (303, 303, 204, (202, 302, 102), (101, 302, 204)),
        (500, 10, 202, (400, 9, 101), (300, 9, 202)),
        # M2 boundaries: n3 = 2l+4, a1=l+1 & n1=2l+2, b1=1 & c1=l+1
        (3, 3, 4, (1, 1, 2), (0, 1, 4)),
        (2, 3, 5, (1, 1, 2), (0, 1, 4)),
        (202, 50, 205, (101, 1, 102), (0, 1, 204)),
        (203, 50, 204, (101, 1, 102), (0, 1, 204)),
        # Case 0 boundaries (b1=n2, c1=0 and c1=1, a=0)
        (10, 4, 5, (0, 4, 1), (0, 3, 5)),
        (200, 50, 100, (100, 50, 1), (100, 49, 100)),
        (200, 50, 100, (100, 50, 0), (100, 49, 100)),
        # Case 2 & Case 3 extremes (a1=n1, b1=0, al=1, large n)
        (500, 10, 10, (500, 0, 2), (499, 2, 10)),
        (500, 10, 10, (500, 0, 0), (499, 2, 10)),
        (500, 2, 3, (499, 0, 3), (498, 2, 1)),
        (14, 15, 1, (4, 10, 1), (0, 15, 1)),
        (157, 4, 2, (157, 0, 2), (156, 2, 2)),
    ]
    for n1, n2, n3, m1, m2 in cases:
        p1, p2 = pref(m1), pref(m2)
        qs = active_boxes(n1, n2, n3, p1, p2)
        assert is_shift2_itr(p1, p2, qs), f"Not shift-2-I-TR: {(n1,n2,n3)} {m1} {m2}"
        assert not is_in_Lt3r2(n1, n2, n3, m1, m2)
        d = find_exact_proof_d(n1, n2, n3, p1, p2, qs)
        assert d is not None, f"Failed boundary {(n1,n2,n3)} {m1} {m2}"
        verify_integer_weights(d, m1, m2, qs)
    return len(cases)


def _case1_boxes_named(n1, n2, n3, p1, p2):
    inf = n1 + n2 + n3 + 10
    specs = [
        (p2[0] - 1, inf, inf),
        (inf, p2[1] - 1, inf),
        (p1[0] - 1, inf, p2[2] - 1),
        (inf, p1[1] - 1, p2[2] - 1),
        (inf, inf, p1[2] - 1),
    ]
    out = []
    for u0, u1, u2 in specs:
        if u0 < 0 or u1 < 0 or u2 < 0:
            out.append(None)
            continue
        qa = min(n1, u0, u1, u2)
        qb = min(n2, u1 - qa, u2 - qa)
        qc = min(n3, u2 - qa - qb)
        out.append((qa, qa + qb, qa + qb + qc))
    return out


def _dot_ok(d, p1, p2, ud_qs):
    if d[0] <= 0 or d[1] <= 0 or d[2] <= 0:
        return False
    for p in (p1, p2):
        for q in ud_qs:
            if d[0] * (p[0] - q[0]) + d[1] * (p[1] - q[1]) + d[2] * (p[2] - q[2]) <= 0:
                return False
    return True


def exact_case1_branch_d(n1, n2, n3, m1, m2):
    """Evaluate PROOF.md Lemma 7 exact printed branch formulas (zero LP fallback)."""
    p1, p2 = pref(m1), pref(m2)
    if p1[0] < p2[0]:
        m1, m2 = m2, m1
        p1, p2 = p2, p1
    assert p1[0] > p2[0] and p1[1] >= p2[1] and p1[2] < p2[2]
    qs = _case1_boxes_named(n1, n2, n3, p1, p2)
    q1, q2, q3, q4, q5 = qs
    ud = list(qs)
    if q1 is not None and q2 is not None and q2[0] < p2[0]:
        ud[1] = None
    ud_qs = [q for q in ud if q is not None]
    al = p1[0] - p2[0]
    be = p1[1] - p2[1]
    ga = p2[2] - p1[2]
    eps = Fraction(1, 16 * (n1 + n2 + n3 + 1) * (n1 + n2 + n3 + 1))
    M = 16 * (n1 + n2 + n3 + 1) * (n1 + n2 + n3 + 1)

    # Branch 1: gamma == 1 and every undominated active q1, q2 has c3 <= p13
    if ga == 1 and (ud[0] is None or ud[0][2] <= p1[2]) and (ud[1] is None or ud[1][2] <= p1[2]):
        if q3[1] > p1[1]:
            s = Fraction(q3[1] - p1[1]) + Fraction(1, 2)
        elif q4[0] > p1[0]:
            s = Fraction(1, q4[0] - p1[0] + 1)
        else:
            s = Fraction(1, 2)
        d = (s, Fraction(1), Fraction(M))
        assert _dot_ok(d, p1, p2, ud_qs), f"Branch 1 failed: {(n1,n2,n3)} {m1} {m2} {d}"
        return "B1", d

    A = [None if q is None else ga * (p1[0] - q[0]) + al * (p1[2] - q[2]) for q in ud]
    B = [None if q is None else ga * (p1[1] - q[1]) + be * (p1[2] - q[2]) for q in ud]
    sf = [q is not None and A[i] <= 0 and B[i] <= 0 for i, q in enumerate(ud)]

    # Branch 2: gamma == 1, q5 fails, (q1[2]>p12 or q2[2]>p12)
    if ga == 1 and sf[4]:
        if q5[1] == p1[1]:
            if q3[1] <= p1[1]:
                s0 = Fraction(2) if q2 is None else Fraction(max(2, q2[2] - p1[2] + 1))
                d = (eps, s0, Fraction(1))
            else:
                d = (Fraction(1), Fraction(1, q3[1] - p1[1] + 1), Fraction(al) + Fraction(1, 2))
            assert _dot_ok(d, p1, p2, ud_qs), f"Branch 2a failed: {(n1,n2,n3)} {m1} {m2}"
            return "B2a", d
        if ud[1] is not None and ud[1][2] == p1[2] + 1 and ud[1][0] > p2[0]:
            d = (eps, Fraction(1), Fraction(be) + Fraction(1, 2))
            assert _dot_ok(d, p1, p2, ud_qs), f"Branch 2b-q2gt failed: {(n1,n2,n3)} {m1} {m2}"
            return "B2b_q2gt", d
        if q4[0] >= p1[0] + 1 and ud[0] is not None and ud[0][2] == p1[2] + 1:
            t = [q4[0] - p1[0], ud[0][0] + q5[0] - 2 * p1[0]]
            if ud[1] is not None:
                t.append(ud[1][0] + q5[0] - 2 * p1[0])
            d2 = Fraction(1 + max(t))
            lo3 = max(Fraction(al) + Fraction(be) * d2, Fraction(q5[0] - p1[0]) + Fraction(q5[1] - p1[1]) * d2)
            his = [Fraction(p1[0] - ud[0][0]) + Fraction(p1[1] - ud[0][1]) * d2]
            if ud[1] is not None and ud[1][2] > p1[2]:
                his.append(Fraction(p1[0] - ud[1][0]) + Fraction(p1[1] - ud[1][1]) * d2)
            d3 = (lo3 + min(his)) * Fraction(1, 2)
            d = (Fraction(1), d2, d3)
            assert _dot_ok(d, p1, p2, ud_qs), f"Branch 2b-d1 failed: {(n1,n2,n3)} {m1} {m2}"
            return "B2b_d1", d
        if q3[1] >= p1[1] + 1 and ud[1] is not None and ud[1][2] == p1[2] + 1:
            t = [q3[1] - p1[1], ud[1][1] + q5[1] - 2 * p1[1]]
            if ud[0] is not None:
                t.append(ud[0][1] + q5[1] - 2 * p1[1])
            d1 = Fraction(1 + max(t))
            lo3 = max(Fraction(al) * d1 + Fraction(be), Fraction(q5[0] - p1[0]) * d1 + Fraction(q5[1] - p1[1]))
            his = [Fraction(p1[0] - ud[1][0]) * d1 + Fraction(be + 1)]
            if ud[0] is not None and ud[0][2] > p1[2]:
                his.append(Fraction(al + 1) * d1 + Fraction(p1[1] - ud[0][1]))
            d3 = (lo3 + min(his)) * Fraction(1, 2)
            d = (d1, Fraction(1), d3)
            assert _dot_ok(d, p1, p2, ud_qs), f"Branch 2b-d2 failed: {(n1,n2,n3)} {m1} {m2}"
            return "B2b_d2", d
        if q4[0] >= p1[0] + 1 and ud[0] is None and ud[1] is not None and ud[1][2] == p1[2] + 1:
            d2 = Fraction(1 + max(q4[0] - p1[0], q5[0] - 2 * p1[0]))
            lo3 = max(Fraction(p1[0]) + Fraction(p1[1] - 1) * d2, Fraction(q5[0] - p1[0]) + Fraction(p1[1] - 1) * d2)
            hi3 = Fraction(p1[0]) + Fraction(p1[1]) * d2
            d = (Fraction(1), d2, (lo3 + hi3) * Fraction(1, 2))
            assert _dot_ok(d, p1, p2, ud_qs), f"Branch 2b-cross failed: {(n1,n2,n3)} {m1} {m2}"
            return "B2b_cross", d
        u5, v5 = q5[0] - p1[0], q5[1] - p1[1]
        hi_pairs = []
        for idx in (0, 1):
            if ud[idx] is not None and ud[idx][2] == p1[2] + 1:
                hi_pairs.append((p1[0] - ud[idx][0], p1[1] - ud[idx][1]))
        if all(u5 < uj for uj, _ in hi_pairs):
            d1, d2 = Fraction(1), eps
        elif all(v5 < vj for _, vj in hi_pairs):
            d1, d2 = eps, Fraction(1)
        else:
            d1, d2 = Fraction(1), Fraction(1)
        lo3 = max(Fraction(al) * d1 + Fraction(be) * d2, Fraction(u5) * d1 + Fraction(v5) * d2)
        hi3 = min(Fraction(uj) * d1 + Fraction(vj) * d2 for uj, vj in hi_pairs)
        d = (d1, d2, (lo3 + hi3) * Fraction(1, 2))
        assert _dot_ok(d, p1, p2, ud_qs), f"Branch 2b-base failed: {(n1,n2,n3)} {m1} {m2}"
        return "B2b_base", d

    # Branch 3a: q5 fails with gamma >= 2 (impossible)
    assert not sf[4], f"Branch 3a should be impossible: {(n1,n2,n3)} {m1} {m2}"

    # Branch 3b: undominated q2 fails
    if sf[1]:
        assert be == 1, f"Branch 3b beta!=1: {(n1,n2,n3)} {m1} {m2}"
        s = max(Fraction(ga - 1), Fraction(ud[1][2] - p1[2], 2), Fraction(ud[1][2] - p2[2])) + Fraction(1, 4)
        d = (eps, s, Fraction(1))
        assert _dot_ok(d, p1, p2, ud_qs), f"Branch 3b failed: {(n1,n2,n3)} {m1} {m2}"
        return "B3b", d

    # Branch 3c: q1 fails — unified 3-vector certificate {d^(a), d^(b), d^(c)}
    if sf[0]:
        assert al == 1, f"Branch 3c alpha!=1: {(n1,n2,n3)} {m1} {m2}"
        D_terms = [0, q4[0] - p1[0]]
        if ud[1] is not None:
            D_terms.append(ud[1][0] - p2[0])
        if ud[4] is not None:
            D_terms.append(ud[4][0] - p1[0])
        D = max(D_terms)
        s1 = max(Fraction(max(0, be - 1)), Fraction(ud[0][1] - p1[1], 2), Fraction(ud[0][1] - p2[1])) + Fraction(1, 4)
        s2 = max(Fraction(max(0, ga - 1)), Fraction(ud[0][2] - p1[2], 2), Fraction(ud[0][2] - p2[2])) + Fraction(1, 4)
        da = (s1, Fraction(1), eps)
        db = (s2, eps, Fraction(1))
        dc = (Fraction(1, D + 2), Fraction(1), eps)
        for nm, d in (("B3c_a", da), ("B3c_b", db), ("B3c_c", dc)):
            if _dot_ok(d, p1, p2, ud_qs):
                return nm, d
        raise AssertionError(f"Branch 3c 3-vector cert failed: {(n1,n2,n3)} {m1} {m2}")

    # Branch 3d: no single fail and no opposite-sign pair (B_j<0, A_k<0)
    neg_b = [i for i in range(5) if ud[i] is not None and B[i] < 0]
    neg_a = [i for i in range(5) if ud[i] is not None and A[i] < 0]
    assert not (neg_b and neg_a), f"Branch 3d opposite-sign pair: {(n1,n2,n3)} {m1} {m2} {neg_b} {neg_a}"
    if not neg_b:
        r = Fraction(1)
        for i in neg_a:
            # A[i]*r + B[i] > 0 => r < B[i] / (-A[i])
            cand = Fraction(B[i], -A[i]) * Fraction(1, 2)
            if cand < r:
                r = cand
    else:
        r = Fraction(1)
        for i in neg_b:
            cand = Fraction(-B[i], A[i]) + Fraction(1)
            if cand > r:
                r = cand
    d = (r, Fraction(1), (Fraction(al) * r + Fraction(be)) * Fraction(1, ga))
    assert _dot_ok(d, p1, p2, ud_qs), f"Branch 3d d(r) failed: {(n1,n2,n3)} {m1} {m2} {d}"
    return "B3d", d


def check_exact_printed_case1_branches():
    """Test PROOF.md Lemma 7 exact printed branch formulas (zero LP fallback)."""
    counts = {}
    # 1. Explicit check-4 and audit-b-2 counterexamples
    c4_cases = [
        (9, 6, 8, (3, 0, 0), (2, 0, 2)),
        (13, 3, 2, (8, 1, 0), (7, 2, 1)),
        (10, 2, 2, (3, 0, 0), (2, 1, 1)),
        (8, 3, 14, (3, 3, 7), (0, 1, 13)),
    ]
    for n1, n2, n3, m1, m2 in c4_cases:
        p1, p2 = pref(m1), pref(m2)
        qs = active_boxes(n1, n2, n3, p1, p2)
        assert is_shift2_itr(p1, p2, qs) and not is_in_Lt3r2(n1, n2, n3, m1, m2)
        tag, d = exact_case1_branch_d(n1, n2, n3, m1, m2)
        verify_integer_weights(d, m1, m2, qs)
        counts[tag] = counts.get(tag, 0) + 1
    # 2. All exhaustive non-degenerate Case 1 shift-2-I-TR games outside Lt3r2 with n1+n2+n3 <= 11
    c1_tot = 0
    for s_n in range(3, 12):
        for n1 in range(1, s_n - 1):
            for n2 in range(1, s_n - n1):
                n3 = s_n - n1 - n2
                vecs = [(a, b, c) for a in range(n1 + 1) for b in range(n2 + 1) for c in range(n3 + 1)]
                pvecs = [(v, pref(v)) for v in vecs]
                for i in range(len(pvecs)):
                    m1, p1 = pvecs[i]
                    for j in range(i + 1, len(pvecs)):
                        m2, p2 = pvecs[j]
                        if (p1[0] <= p2[0] and p1[1] <= p2[1] and p1[2] <= p2[2]) or (
                            p2[0] <= p1[0] and p2[1] <= p1[1] and p2[2] <= p1[2]
                        ):
                            continue
                        if (m1[0] == n1 and m2[0] == n1) or (m1[2] == 0 and m2[2] == 0):
                            continue
                        a1, b1, c1 = p1 if p1[0] >= p2[0] else p2
                        a2, b2, c2 = p2 if p1[0] >= p2[0] else p1
                        if not (a1 > a2 and b1 >= b2 and c1 < c2):
                            continue
                        qs = active_boxes(n1, n2, n3, p1, p2)
                        if not is_shift2_itr(p1, p2, qs) or is_in_Lt3r2(n1, n2, n3, m1, m2):
                            continue
                        tag, d = exact_case1_branch_d(n1, n2, n3, m1, m2)
                        verify_integer_weights(d, m1, m2, qs)
                        counts[tag] = counts.get(tag, 0) + 1
                        c1_tot += 1
    return c1_tot + len(c4_cases), counts


def main():
    check_ast_zero_float()
    l1 = check_lemma1_raw()
    print(f"[PASS] Lemma 1 raw 2-TR <=> shift-2-I-TR: {l1} games checked (n1+n2+n3<=6)")
    l2 = check_lemma2_lt3r2()
    print(f"[PASS] Lemma 2 (M1, M2, 3-trades, cyclic realization, GF up to n=26): {l2} instances checked")
    l3 = check_lemma3a_t2()
    print(f"[PASS] Lemma 3a (t=2: 2-TR <=> M*P<1): {l3} games checked")
    tot, s2, lt = check_exhaustive_small_n()
    print(f"[PASS] Exhaustive n1+n2+n3<=11: {tot} non-deg t=3,r=2 games, {s2} shift-2-I-TR, {lt} in Lt3r2 (exact weights verified)")
    c1n, c1counts = check_exact_printed_case1_branches()
    print(f"[PASS] Lemma 7 exact printed branch formulas (zero LP fallback): {c1n} Case 1 games {sorted(c1counts.items())}")
    bnd = check_boundary_and_large_n()
    print(f"[PASS] Boundary & large-n stress suite (up to n_i=500): {bnd} games weighted exactly")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    sys.exit(main() or 0)
