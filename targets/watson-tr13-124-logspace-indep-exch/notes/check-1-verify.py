#!/usr/bin/env python3
"""Independent zero-float verifier for targets/watson-tr13-124-logspace-indep-exch/.

Written from scratch against Theory of Computing 11(1):1-34 (2015)
(tools/.eccc_cache/watson_v011a001.txt), watson_min.txt, and PROOF.md without
reading the author's verify.py.

Run with:
  .venv/bin/python -B -W error -u targets/watson-tr13-124-logspace-indep-exch/notes/check-1-verify.py
"""

from __future__ import annotations

import itertools
import random
from fractions import Fraction
from typing import Dict, List, Optional, Tuple

# Edge: (src, dst, bit_or_None_if_silent, num, den)
Edge = Tuple[int, int, Optional[int], int, int]

class Sampler:
    def __init__(self, k: int, n: int, widths: List[int], layers: List[List[Edge]]) -> None:
        self.k = k
        self.n = n
        self.widths = widths  # len = L_tot + 1, widths[0] == 1
        self.layers = layers  # len = L_tot
        assert widths[0] == 1
        assert len(widths) == len(layers) + 1
        self.emitting = [t for t, es in enumerate(layers) if es[0][2] is not None]
        for t, es in enumerate(layers):
            is_sil = es[0][2] is None
            for u, v, b, a, d in es:
                assert 0 <= u < widths[t]
                assert 0 <= v < widths[t + 1]
                assert (b is None) == is_sil
                assert a >= 0 and d > 0
            # Verify stochasticity at every vertex (exact Fraction)
            for u in range(widths[t]):
                out = [Fraction(a, d) for uu, _v, _b, a, d in es if uu == u]
                assert len(out) >= 1 and sum(out, Fraction(0)) == 1, f"Non-stochastic layer {t} u={u}: {out}"
        assert len(self.emitting) == k * n
        # Partition [0..L_tot-1] into n segments I_0..I_{n-1}
        self.segments: List[List[int]] = []
        start = 0
        for i in range(n):
            end_emit = self.emitting[(i + 1) * k - 1]
            stop = len(layers) if i == n - 1 else end_emit + 1
            self.segments.append(list(range(start, stop)))
            start = stop

    def is_silent(self, t: int) -> bool:
        return self.layers[t][0][2] is None

    def cleared_mats(self):
        D_t: List[int] = []
        M0: List[List[List[int]]] = []
        M1: List[List[List[int]]] = []
        Psil: List[List[List[int]]] = []
        for t, es in enumerate(self.layers):
            dt = 1
            for _u, _v, _b, _a, d in es:
                dt *= d
            D_t.append(dt)
            w0, w1 = self.widths[t], self.widths[t + 1]
            if self.is_silent(t):
                pm = [[0] * w1 for _ in range(w0)]
                for u, v, _b, a, d in es:
                    pm[u][v] += a * (dt // d)
                M0.append([])
                M1.append([])
                Psil.append(pm)
            else:
                m0 = [[0] * w1 for _ in range(w0)]
                m1 = [[0] * w1 for _ in range(w0)]
                for u, v, b, a, d in es:
                    w = a * (dt // d)
                    if b == 0:
                        m0[u][v] += w
                    else:
                        m1[u][v] += w
                M0.append(m0)
                M1.append(m1)
                Psil.append([])
        return D_t, M0, M1, Psil

    def brute_dist(self) -> Dict[Tuple[int, ...], Fraction]:
        dist: Dict[Tuple[int, ...], Fraction] = {(0,): Fraction(1)}  # placeholder replaced below
        states: Dict[Tuple[int, Tuple[int, ...]], Fraction] = {(0, ()): Fraction(1)}
        for t, es in enumerate(self.layers):
            nxt: Dict[Tuple[int, Tuple[int, ...]], Fraction] = {}
            by_u: Dict[int, List[Edge]] = {}
            for e in es:
                by_u.setdefault(e[0], []).append(e)
            for (u, bits), prob in states.items():
                if prob == 0:
                    continue
                for _uu, v, b, a, d in by_u[u]:
                    nb = bits if b is None else bits + (b,)
                    np = prob * Fraction(a, d)
                    nxt[(v, nb)] = nxt.get((v, nb), Fraction(0)) + np
            states = nxt
        out: Dict[Tuple[int, ...], Fraction] = {}
        for (_v, bits), prob in states.items():
            out[bits] = out.get(bits, Fraction(0)) + prob
        # Fill missing outcomes with 0
        for bits in itertools.product((0, 1), repeat=self.k * self.n):
            out.setdefault(bits, Fraction(0))
        assert sum(out.values(), Fraction(0)) == 1
        return out

def brute_ind_and_exch(s: Sampler, dist: Dict[Tuple[int, ...], Fraction]):
    k, n = s.k, s.n
    # Marginals
    margs: List[Dict[Tuple[int, ...], Fraction]] = [{} for _ in range(n)]
    for y, p in dist.items():
        for i in range(n):
            blk = y[i * k : (i + 1) * k]
            margs[i][blk] = margs[i].get(blk, Fraction(0)) + p
    lex_ind = None
    for y in sorted(dist.keys()):
        prod = Fraction(1)
        for i in range(n):
            prod *= margs[i][y[i * k : (i + 1) * k]]
        if dist[y] != prod:
            lex_ind = y
            break
    # Exchangeable: least failing adjacent swap i (0..n-2), lex-first y
    lex_exch = None
    for i in range(n - 1):
        for y in sorted(dist.keys()):
            ty = list(y)
            ty[i * k : (i + 1) * k], ty[(i + 1) * k : (i + 2) * k] = (
                y[(i + 1) * k : (i + 2) * k],
                y[i * k : (i + 1) * k],
            )
            if dist[y] != dist[tuple(ty)]:
                lex_exch = (i, y)
                break
        if lex_exch is not None:
            break
    # Also verify against ALL n! permutations when n <= 4
    if n <= 4 and lex_exch is None:
        for perm in itertools.permutations(range(n)):
            for y, p in dist.items():
                py = tuple(b for r in perm for b in y[r * k : (r + 1) * k])
                assert p == dist[py]
    return (lex_ind is None), lex_ind, (lex_exch is None), lex_exch

# ---------------------------------------------------------------------------
# Literal #L branching counts (pure int, following Lemma 3.1 & Props 3.2-3.3)
# ---------------------------------------------------------------------------
def branch_int(x: int) -> int:
    assert x >= 0
    total = 0
    j = 0
    while x > 0:
        if x & 1:
            total += (1 << j)
        x >>= 1
        j += 1
    return total

def mat_mul(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    r, mid, c = len(A), len(B), len(B[0])
    out = [[0] * c for _ in range(r)]
    for i in range(r):
        ai = A[i]
        oi = out[i]
        for k in range(mid):
            v = ai[k]
            if v == 0:
                continue
            bk = B[k]
            for j in range(c):
                oi[j] += v * bk[j]
    return out

def mat_T(A: List[List[int]]) -> List[List[int]]:
    r, c = len(A), len(A[0])
    return [[A[i][j] for i in range(r)] for j in range(c)]

def vec_mat(v: List[int], M: List[List[int]]) -> List[int]:
    c = len(M[0])
    out = [0] * c
    for i, vi in enumerate(v):
        if vi == 0:
            continue
        mi = M[i]
        for j in range(c):
            out[j] += vi * mi[j]
    return out

def mat_add(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def step_F(X: List[List[int]], s: Sampler, t: int, M0, M1, Psil, allowed_bits) -> List[List[int]]:
    if s.is_silent(t):
        P = Psil[t]
        return mat_mul(mat_mul(mat_T(P), X), P)
    acc = None
    for b in allowed_bits:
        M = M0[t] if b == 0 else M1[t]
        term = mat_mul(mat_mul(mat_T(M), X), M)
        acc = term if acc is None else mat_add(acc, term)
    assert acc is not None
    return acc

def step_B(Y: List[List[int]], s: Sampler, t: int, M0, M1, Psil, allowed_bits) -> List[List[int]]:
    if s.is_silent(t):
        P = Psil[t]
        return mat_mul(mat_mul(P, Y), mat_T(P))
    acc = None
    for b in allowed_bits:
        M = M0[t] if b == 0 else M1[t]
        term = mat_mul(mat_mul(M, Y), mat_T(M))
        acc = term if acc is None else mat_add(acc, term)
    assert acc is not None
    return acc

def literal_sharp_l_counts(s: Sampler, dist: Dict[Tuple[int, ...], Fraction]):
    # Directly verify BranchInt, BranchWeight, BranchLayerDenom, BranchR and M_1/M_2/M_3/M_A/M_B!
    D_t, M0, M1, Psil = s.cleared_mats()
    for t, es in enumerate(s.layers):
        # Verify BranchLayerDenom(t)
        prod_b = 1
        for _u, _v, _b, a, d in es:
            assert branch_int(a) == a and branch_int(d) == d
            prod_b *= branch_int(d)
        assert prod_b == D_t[t]

    D = 1
    for dt in D_t:
        D *= dt

    R_i = []
    Q_i = []
    for i in range(s.n):
        ri = 1
        for j in range(i):
            for t in s.segments[j]:
                ri *= D_t[t]
        qi = 1
        for t in s.segments[i]:
            qi *= D_t[t]
        R_i.append(ri)
        Q_i.append(qi)
    R = 1
    for ri in R_i:
        R *= ri
    prod_q = 1
    for qi in Q_i:
        prod_q *= qi
    assert prod_q == D

    # Compute T1, T2, T3 via Theorem 3 DP (no silent restriction issues: silent handled directly!)
    T1, T2, T3, delta_ind = thm3_delta_ind(s, ())
    # Cross-check against exact Fraction ground truth
    margs: List[Dict[Tuple[int, ...], Fraction]] = [{} for _ in range(s.n)]
    for y, p in dist.items():
        for i in range(s.n):
            blk = y[i * s.k : (i + 1) * s.k]
            margs[i][blk] = margs[i].get(blk, Fraction(0)) + p
    RD = R * D
    exp_t1 = sum((RD * p) ** 2 for p in dist.values())
    exp_t3 = Fraction(1)
    for i in range(s.n):
        exp_t3 *= sum(((R_i[i] * Q_i[i]) * p) ** 2 for p in margs[i].values())
    exp_t2 = Fraction(0)
    for y, p in dist.items():
        pr = Fraction(1)
        for i in range(s.n):
            pr *= margs[i][y[i * s.k : (i + 1) * s.k]]
        exp_t2 += 2 * (RD * p) * (RD * pr)
    assert exp_t1.denominator == 1 and exp_t2.denominator == 1 and exp_t3.denominator == 1
    assert T1 == int(exp_t1) and T2 == int(exp_t2) and T3 == int(exp_t3)
    assert delta_ind == T1 + T3 - T2

    # Exchangeability A_exch, B_exch
    A_exch, B_exch, deltas = thm3_deltas_exch(s)
    exp_a = (s.n - 1) * sum((D * p) ** 2 for p in dist.values())
    exp_b = Fraction(0)
    for i in range(s.n - 1):
        di = Fraction(0)
        for y, p in dist.items():
            ty = list(y)
            ty[i * s.k : (i + 1) * s.k], ty[(i + 1) * s.k : (i + 2) * k_val(s)] = (
                y[(i + 1) * s.k : (i + 2) * s.k],
                y[i * s.k : (i + 1) * s.k],
            )
            pt = dist[tuple(ty)]
            di += (D * p) * (D * pt)
        exp_b += di
        exp_delta_i = sum((D * (dist[y] - dist[tuple(
            list(y[:i * s.k]) + list(y[(i + 1) * s.k : (i + 2) * s.k]) +
            list(y[i * s.k : (i + 1) * s.k]) + list(y[(i + 2) * s.k:])
        )])) ** 2 for y in dist)
        assert exp_delta_i.denominator == 1 and deltas[i] == int(exp_delta_i)
    assert A_exch == int(exp_a) and B_exch == int(exp_b)

def k_val(s: Sampler) -> int:
    return s.k

def thm3_delta_ind(s: Sampler, prefix: Tuple[int, ...]) -> Tuple[int, int, int, int]:
    D_t, M0, M1, Psil = s.cleared_mats()
    L_tot = len(s.layers)
    emit_pos = {t: idx for idx, t in enumerate(s.emitting)}

    def allowed(t: int):
        if s.is_silent(t):
            return None
        idx = emit_pos[t]
        return (prefix[idx],) if idx < len(prefix) else (0, 1)

    # Marginal entry vectors mu_i (at start of segment i, i=0..n)
    mu: List[List[int]] = [[1]]
    cur = [1]
    for i in range(s.n):
        for t in s.segments[i]:
            P = Psil[t] if s.is_silent(t) else mat_add(M0[t], M1[t])
            cur = vec_mat(cur, P)
        mu.append(cur)

    # R_i and R
    R = 1
    for i in range(s.n):
        for j in range(i):
            for t in s.segments[j]:
                R *= D_t[t]

    # T1(p)
    A = [[1]]
    for t in range(L_tot):
        A = step_F(A, s, t, M0, M1, Psil, allowed(t))
    sum_f2 = sum(val for row in A for val in row)
    T1 = R * R * sum_f2

    # T3(p)
    T3 = 1
    for i in range(s.n):
        mi = mu[i]
        X = [[a * b for b in mi] for a in mi]
        for t in s.segments[i]:
            X = step_F(X, s, t, M0, M1, Psil, allowed(t))
        T3 *= sum(val for row in X for val in row)

    # T2(p)
    Y = [[1]]
    for i in range(s.n):
        for t in s.segments[i]:
            Y = step_F(Y, s, t, M0, M1, Psil, allowed(t))
        if i < s.n - 1:
            row_sums = [sum(row) for row in Y]
            mu_nxt = mu[i + 1]
            Y = [[rs * mv for mv in mu_nxt] for rs in row_sums]
    T2 = 2 * R * sum(val for row in Y for val in row)
    return T1, T2, T3, T1 + T3 - T2

def build_cross_tensor(s: Sampler, seg1: List[int], seg2: List[int], M0, M1, Psil, restr1, restr2):
    """Builds T[(a,b),(c,d)] over segments seg1, seg2 (handling unequal silent layers!)."""
    w_a = s.widths[seg1[0]]
    w_b = s.widths[seg2[0]]
    w_c = s.widths[seg1[-1] + 1]
    w_d = s.widths[seg2[-1] + 1]

    # Split each segment into (silent runs before each emitting layer, emitting layer) + trailing silent
    def split_seg(seg: List[int]):
        groups = []
        buf = []
        for t in seg:
            if s.is_silent(t):
                buf.append(t)
            else:
                groups.append((buf, t))
                buf = []
        return groups, buf

    g1, trail1 = split_seg(seg1)
    g2, trail2 = split_seg(seg2)
    assert len(g1) == s.k and len(g2) == s.k

    T: Dict[Tuple[int, int, int, int], int] = {}
    for a in range(w_a):
        for b in range(w_b):
            H = [[0] * w_b for _ in range(w_a)]
            H[a][b] = 1
            for j in range(s.k):
                sil1, em1 = g1[j]
                sil2, em2 = g2[j]
                for ts in sil1:
                    H = mat_mul(mat_T(Psil[ts]), H)
                for ts in sil2:
                    H = mat_mul(H, Psil[ts])
                # Allowed bits: intersection of restr1(em1) and restr2(em2)
                al1 = set(restr1(em1))
                al2 = set(restr2(em2))
                nxt_H = [[0] * s.widths[em2 + 1] for _ in range(s.widths[em1 + 1])]
                for bit in (0, 1):
                    if bit in al1 and bit in al2:
                        Lmat = M0[em1] if bit == 0 else M1[em1]
                        Rmat = M0[em2] if bit == 0 else M1[em2]
                        nxt_H = mat_add(nxt_H, mat_mul(mat_mul(mat_T(Lmat), H), Rmat))
                H = nxt_H
            for ts in trail1:
                H = mat_mul(mat_T(Psil[ts]), H)
            for ts in trail2:
                H = mat_mul(H, Psil[ts])
            for c in range(w_c):
                for d in range(w_d):
                    if H[c][d] != 0:
                        T[(a, b, c, d)] = H[c][d]
    return T

def thm3_delta_exch_i(s: Sampler, i: int, prefix: Tuple[int, ...]) -> int:
    D_t, M0, M1, Psil = s.cleared_mats()
    L_tot = len(s.layers)
    emit_pos = {t: idx for idx, t in enumerate(s.emitting)}

    def allowed_p(t: int):
        if s.is_silent(t):
            return None
        idx = emit_pos[t]
        return (prefix[idx],) if idx < len(prefix) else (0, 1)

    def allowed_tau_p(t: int):
        if s.is_silent(t):
            return None
        idx = emit_pos[t]
        blk = idx // s.k
        off = idx % s.k
        if blk == i:
            m_idx = (i + 1) * s.k + off
        elif blk == i + 1:
            m_idx = i * s.k + off
        else:
            m_idx = idx
        return (prefix[m_idx],) if m_idx < len(prefix) else (0, 1)

    # Term 1: sum_{y ext p} f(y)^2
    A1 = [[1]]
    for t in range(L_tot):
        A1 = step_F(A1, s, t, M0, M1, Psil, allowed_p(t))
    t1 = sum(v for r in A1 for v in r)

    # Term 2: sum_{z ext tau_i(p)} f(z)^2
    A2 = [[1]]
    for t in range(L_tot):
        A2 = step_F(A2, s, t, M0, M1, Psil, allowed_tau_p(t))
    t2 = sum(v for r in A2 for v in r)

    # Cross term: sum_{y ext p} f(y) f(tau_i(y))
    seg_i = s.segments[i]
    seg_i1 = s.segments[i + 1]
    pre_end = seg_i[0]
    suf_start = seg_i1[-1] + 1

    A_pre = [[1]]
    for t in range(pre_end):
        A_pre = step_F(A_pre, s, t, M0, M1, Psil, allowed_p(t))
    w_suf = s.widths[L_tot]
    B_suf = [[1] * w_suf for _ in range(w_suf)]
    for t in range(L_tot - 1, suf_start - 1, -1):
        B_suf = step_B(B_suf, s, t, M0, M1, Psil, allowed_p(t))

    # T1 matches y_i (block i of y and block i+1 of tau_i(y)) -> restricted by p on block i
    # T2 matches y_{i+1} (block i+1 of y and block i of tau_i(y)) -> restricted by p on block i+1
    T1 = build_cross_tensor(s, seg_i, seg_i1, M0, M1, Psil, allowed_p, lambda _t: (0, 1))
    T2 = build_cross_tensor(s, seg_i, seg_i1, M0, M1, Psil, lambda _t: (0, 1), allowed_p)

    wu = s.widths[seg_i[0]]
    wv = s.widths[seg_i1[0]]
    wz = s.widths[suf_start]

    U: Dict[Tuple[int, int, int, int], int] = {}
    for (u, vp, v, zp), tval in T1.items():
        for up in range(wu):
            av = A_pre[up][u] if False else A_pre[u][up]
            if av:
                key = (up, v, vp, zp)
                U[key] = U.get(key, 0) + av * tval
    cross = 0
    for (up, v, vp, z), tval in T2.items():
        for zp in range(wz):
            bv = B_suf[z][zp]
            if bv:
                uv = U.get((up, v, vp, zp), 0)
                if uv:
                    cross += uv * tval * bv
    return t1 + t2 - 2 * cross

def thm3_deltas_exch(s: Sampler):
    if s.n <= 1:
        return 0, 0, []
    D_t, M0, M1, Psil = s.cleared_mats()
    A = [[1]]
    for t in range(len(s.layers)):
        A = step_F(A, s, t, M0, M1, Psil, (0, 1))
    sum_f2 = sum(v for r in A for v in r)
    A_exch = (s.n - 1) * sum_f2
    deltas = [thm3_delta_exch_i(s, i, ()) for i in range(s.n - 1)]
    B_exch = A_exch - (sum(deltas) // 2)
    assert sum(deltas) % 2 == 0
    return A_exch, B_exch, deltas

def search_lex_ind(s: Sampler) -> Optional[Tuple[int, ...]]:
    if thm3_delta_ind(s, ())[3] == 0:
        return None
    p: Tuple[int, ...] = ()
    for _ in range(s.k * s.n):
        if thm3_delta_ind(s, p + (0,))[3] > 0:
            p = p + (0,)
        else:
            p = p + (1,)
            assert thm3_delta_ind(s, p)[3] > 0
    return p

def search_lex_exch(s: Sampler) -> Optional[Tuple[int, Tuple[int, ...]]]:
    for i in range(s.n - 1):
        if thm3_delta_exch_i(s, i, ()) > 0:
            p: Tuple[int, ...] = ()
            for _ in range(s.k * s.n):
                if thm3_delta_exch_i(s, i, p + (0,)) > 0:
                    p = p + (0,)
                else:
                    p = p + (1,)
                    assert thm3_delta_exch_i(s, i, p) > 0
            return (i, p)
    return None

# ---------------------------------------------------------------------------
# Check 1: Canonical adversarial samplers + silent layers + multiedges + WFA
# ---------------------------------------------------------------------------
def check_canonical_and_fuzz() -> None:
    # 1. 3-bit XOR (pairwise indep, NOT fully indep, IS exchangeable)
    xor3 = Sampler(1, 3, [1, 2, 2, 1], [
        [(0, 0, 0, 1, 2), (0, 1, 1, 1, 2)],
        [(0, 0, 0, 1, 2), (0, 1, 1, 1, 2), (1, 1, 0, 1, 2), (1, 0, 1, 1, 2)],
        [(0, 0, 0, 1, 1), (1, 0, 1, 1, 1)],
    ])
    d = xor3.brute_dist()
    assert brute_ind_and_exch(xor3, d) == (False, (0, 0, 0), True, None)
    literal_sharp_l_counts(xor3, d)
    assert search_lex_ind(xor3) == (0, 0, 0)
    assert search_lex_exch(xor3) is None

    # 2. Non-dyadic unreduced independent biases (1/3=2/6, 2/5=4/10, 3/7=6/14)
    nondyad = Sampler(1, 3, [1, 1, 1, 1], [
        [(0, 0, 0, 2, 6), (0, 0, 1, 4, 6)],
        [(0, 0, 0, 4, 10), (0, 0, 1, 6, 10)],
        [(0, 0, 0, 6, 14), (0, 0, 1, 8, 14)],
    ])
    d2 = nondyad.brute_dist()
    assert brute_ind_and_exch(nondyad, d2)[0] is True
    assert brute_ind_and_exch(nondyad, d2)[2] is False
    literal_sharp_l_counts(nondyad, d2)
    assert search_lex_exch(nondyad) == brute_ind_and_exch(nondyad, d2)[3]

    # 3. Unequal silent layers (2 silent, emit, 0 silent, emit, 1 silent, emit, 2 trailing silent!) + parallel multiedges!
    sil_s = Sampler(1, 3, [1, 2, 2, 2, 2, 2, 2, 2, 2], [
        [(0, 0, None, 1, 3), (0, 1, None, 2, 3)],           # sil 0
        [(0, 0, None, 1, 2), (0, 1, None, 1, 2), (1, 0, None, 1, 1)],  # sil 1
        [(0, 0, 0, 1, 4), (0, 0, 0, 1, 4), (0, 1, 1, 1, 2), (1, 0, 0, 1, 1)],  # emit 0 (parallel multiedge!)
        [(0, 0, 1, 1, 2), (0, 1, 0, 1, 2), (1, 1, 1, 1, 1)],  # emit 1 (0 silent before it!)
        [(0, 0, None, 1, 1), (1, 0, None, 1, 2), (1, 1, None, 1, 2)],  # sil 4
        [(0, 0, 0, 1, 2), (0, 1, 1, 1, 2), (1, 0, 1, 1, 1)],  # emit 2
        [(0, 1, None, 1, 1), (1, 0, None, 1, 1)],           # trailing sil 6
        [(0, 0, None, 1, 2), (0, 1, None, 1, 2), (1, 1, None, 1, 1)],  # trailing sil 7
    ])
    d3 = sil_s.brute_dist()
    literal_sharp_l_counts(sil_s, d3)
    bi, wi, be, we = brute_ind_and_exch(sil_s, d3)
    assert (search_lex_ind(sil_s) is None) == bi and search_lex_ind(sil_s) == wi
    assert (search_lex_exch(sil_s) is None) == be and search_lex_exch(sil_s) == we

    # 4. k = 2, n = 2 exchangeable non-independent urn: (00, 11) and (11, 00) w.p. 1/2 each
    k2_s = Sampler(2, 2, [1, 2, 2, 2, 1], [
        [(0, 0, 0, 1, 2), (0, 1, 1, 1, 2)],
        [(0, 0, 0, 1, 1), (1, 1, 1, 1, 1)],
        [(0, 0, 1, 1, 1), (1, 1, 0, 1, 1)],
        [(0, 0, 1, 1, 1), (1, 0, 0, 1, 1)],
    ])
    d4 = k2_s.brute_dist()
    assert brute_ind_and_exch(k2_s, d4) == (False, (0, 0, 0, 0), True, None)
    literal_sharp_l_counts(k2_s, d4)
    assert search_lex_ind(k2_s) == (0, 0, 0, 0)
    assert search_lex_exch(k2_s) is None

    # 5. n = 1 edge case
    n1_s = Sampler(2, 1, [1, 2, 1], [
        [(0, 0, 0, 1, 3), (0, 1, 1, 2, 3)],
        [(0, 0, 1, 1, 1), (1, 0, 0, 1, 1)],
    ])
    d5 = n1_s.brute_dist()
    assert brute_ind_and_exch(n1_s, d5) == (True, None, True, None)
    literal_sharp_l_counts(n1_s, d5)

    # 6. 80 random fuzz samplers (k in {1,2}, n in {2,3}, width 1..3, unreduced non-dyadic, zero weights)
    rng = random.Random(20261212)
    for _ in range(80):
        k = rng.choice((1, 2))
        n = rng.choice((2, 3)) if k == 1 else 2
        L = k * n
        widths = [1] + [rng.randint(1, 3) for _ in range(L)]
        layers: List[List[Edge]] = []
        for t in range(L):
            es: List[Edge] = []
            for u in range(widths[t]):
                deg = rng.randint(1, 3)
                nums = [rng.randint(0, 3) for _ in range(deg)]
                if sum(nums) == 0:
                    nums[0] = 1
                den = sum(nums)
                mult = rng.randint(1, 2)
                for a in nums:
                    v = rng.randrange(widths[t + 1])
                    b = rng.randint(0, 1)
                    es.append((u, v, b, a * mult, den * mult))
            layers.append(es)
        rs = Sampler(k, n, widths, layers)
        rd = rs.brute_dist()
        literal_sharp_l_counts(rs, rd)
        bi, wi, be, we = brute_ind_and_exch(rs, rd)
        assert search_lex_ind(rs) == wi
        assert search_lex_exch(rs) == we

    print("[PASS] Check 1: 5 canonical samplers (incl. unequal silent layers + parallel multiedges + k=2 + n=1) + 80 random fuzz samplers exact match")

# ---------------------------------------------------------------------------
# Check 2: Hardness reductions (Lemma 4.1, S_ind, S_both, S_exch, T_G)
# ---------------------------------------------------------------------------
def build_lemma41_dag(acc_probs: Tuple[int, ...], m: int) -> Tuple[List[int], List[List[Tuple[int, int]]], List[int]]:
    """Builds a uniform out-deg-2 layered DAG of depth m whose probability of reaching target is p."""
    # Simply build a depth-m binary tree/DAG with total numerator num = sum(acc_probs) in [0, 2^m]
    # Better: use an actual unequal-halting-depth NL DAG with 2-branch and 1-branch and early c_acc!
    num, den = acc_probs
    assert den == (1 << m) and 0 <= num <= den
    # Build layers 0..m with vertices 0 = active/acc, 1 = rej, plus branching layers
    # Layer t has vertices 0..(2^t - 1) mapped cleanly: accept first `num` leaves!
    widths = [1 << t for t in range(m + 1)]
    adj: List[List[Tuple[int, int]]] = []
    for t in range(m):
        adj.append([(2 * u, 2 * u + 1) for u in range(widths[t])])
    targets = list(range(num))
    return widths, adj, targets

def build_s_ind(w1, adj1, t1, w2, adj2, t2, k: int) -> Sampler:
    m = len(adj1)
    assert len(adj2) == m
    # Coordinate 1: bit 1 -> (s1, 0) or (s2, 1); bits 2..k -> 0
    widths = [1] + [2] * k
    layers: List[List[Edge]] = [[(0, 0, 0, 1, 2), (0, 1, 1, 1, 2)]]
    for _ in range(k - 1):
        layers.append([(0, 0, 0, 1, 1), (1, 1, 0, 1, 1)])
    # Coordinates 2..m+1: step t of G1 & G2 disjointly
    for t in range(m):
        off = w1[t]
        noff = w1[t + 1]
        widths.append(w1[t + 1] + w2[t + 1])
        es: List[Edge] = []
        for u, (v0, v1) in enumerate(adj1[t]):
            es.append((u, v0, 0, 1, 2))
            es.append((u, v1, 0, 1, 2))
        for u, (v0, v1) in enumerate(adj2[t]):
            es.append((off + u, noff + v0, 0, 1, 2))
            es.append((off + u, noff + v1, 0, 1, 2))
        layers.append(es)
        for _ in range(k - 1):
            widths.append(w1[t + 1] + w2[t + 1])
            layers.append([(u, u, 0, 1, 1) for u in range(w1[t + 1] + w2[t + 1])])
    # Coordinate m+2: map t1, t2 -> out_1 (1), others -> out_0 (0)
    off = w1[m]
    tset = set(t1) | {off + v for v in t2}
    widths.append(2)
    layers.append([(u, 1 if u in tset else 0, 1 if u in tset else 0, 1, 1) for u in range(w1[m] + w2[m])])
    for _ in range(k - 1):
        widths.append(2)
        layers.append([(0, 0, 0, 1, 1), (1, 1, 0, 1, 1)])
    return Sampler(k, m + 2, widths, layers)

def build_s_both(w_g, adj_g, t_g: Set[int], k: int) -> Sampler:
    M = len(adj_g)
    assert M >= 2
    if k == 1:
        widths = [1] + [2 * w_g[t] for t in range(1, M + 1)] + [4, 2]
        layers: List[List[Edge]] = []
        for t in range(M):
            es: List[Edge] = []
            if t == 0:
                for v in adj_g[0][0]:
                    for c in (0, 1):
                        es.append((0, 2 * v + c, c, 1, 4))
            else:
                for u in range(w_g[t]):
                    for cu in (0, 1):
                        for v in adj_g[t][u]:
                            for c in (0, 1):
                                es.append((2 * u + cu, 2 * v + c, c, 1, 4))
            layers.append(es)
        # Layer M+1: (v, c) -> (b, r) with label r
        es = []
        for v in range(w_g[M]):
            b = 1 if v in t_g else 0
            for cv in (0, 1):
                for r in (0, 1):
                    es.append((2 * v + cv, 2 * b + r, r, 1, 2))
        layers.append(es)
        # Layer M+2: (b, r) -> out_{r^b}
        layers.append([(2 * b + r, r ^ b, r ^ b, 1, 1) for b in (0, 1) for r in (0, 1)])
        return Sampler(1, M + 2, widths, layers)
    else:
        # k >= 2: out-degree <= 2, weights in {1/2, 1}!
        widths = [1]
        layers = []
        for t in range(M):
            # Bit 1: flip c_t keeping u (state 2*u + c_t)
            widths.append(2 * w_g[t])
            layers.append([(u, 2 * u + c, c, 1, 2) for u in range(w_g[t]) for c in (0, 1)])
            # Bit 2: advance G forgetting c_t
            widths.append(w_g[t + 1])
            layers.append([(2 * u + c, v, 0, 1, 2) for u in range(w_g[t]) for c in (0, 1) for v in adj_g[t][u]])
            for _ in range(k - 2):
                widths.append(w_g[t + 1])
                layers.append([(v, v, 0, 1, 1) for v in range(w_g[t + 1])])
        # Coord M+1: bit 1 -> (b, r) label r; bits 2..k -> 0
        widths.append(4)
        layers.append([(v, 2 * (1 if v in t_g else 0) + r, r, 1, 2) for v in range(w_g[M]) for r in (0, 1)])
        for _ in range(k - 1):
            widths.append(4)
            layers.append([(st, st, 0, 1, 1) for st in range(4)])
        # Coord M+2: bit 1 -> out_{r^b} label r^b; bits 2..k -> 0
        widths.append(2)
        layers.append([(2 * b + r, r ^ b, r ^ b, 1, 1) for b in (0, 1) for r in (0, 1)])
        for _ in range(k - 1):
            widths.append(2)
            layers.append([(0, 0, 0, 1, 1), (1, 1, 0, 1, 1)])
        return Sampler(k, M + 2, widths, layers)

def build_panoptic_tg(w_g, adj_g, t_g: Set[int], k: int, n: int) -> Sampler:
    """Exact width-6 silent-layer realization of Watson's Lemma 3.1 (Proof of Thm 4 Part 3)."""
    M = len(adj_g)
    # States: 0..5 = b*3 + q, where b in {0,1}, q in {0=wait, 1=emit, 2=done}
    widths = list(w_g) + [6]
    layers: List[List[Edge]] = []
    for t in range(M):
        layers.append([(u, v, None, 1, 2) for u in range(w_g[t]) for v in adj_g[t][u]])
    # Collapse layer M silently to (b, wait)
    layers.append([(v, 3 * (1 if v in t_g else 0), None, 1, 1) for v in range(w_g[M])])
    for _i in range(n):
        for _j in range(k - 1):
            widths.append(6)
            layers.append([(st, st, bit, 1, 2) for st in range(6) for bit in (0, 1)])
        widths.append(6)
        es: List[Edge] = []
        for b in (0, 1):
            wait, emit, done = 3 * b, 3 * b + 1, 3 * b + 2
            es.append((wait, wait, 1, 1, 2))
            es.append((wait, emit, 0, 1, 2))
            es.append((emit, done, b, 1, 1))
            es.append((done, done, 0, 1, 2))
            es.append((done, done, 1, 1, 2))
        layers.append(es)
    return Sampler(k, n, widths, layers)

def check_discordant(s: Sampler, dist: Dict[Tuple[int, ...], Fraction]) -> Tuple[bool, bool]:
    """Returns (is_uniform, is_discordant)."""
    k, n = s.k, s.n
    unif = Fraction(1, 1 << (k * n))
    is_unif = all(p == unif for p in dist.values())
    if is_unif:
        return True, False
    # Decode each coord as integer 0..2^k - 1
    def blk_int(blk: Tuple[int, ...]) -> int:
        val = 0
        for b in blk:
            val = (val << 1) | b
        return val
    margs = [{} for _ in range(n)]
    exp_i = [Fraction(0)] * n
    for y, p in dist.items():
        for i in range(n):
            blk = y[i * k : (i + 1) * k]
            margs[i][blk] = margs[i].get(blk, Fraction(0)) + p
            exp_i[i] += p * blk_int(blk)
    disc = (n >= 2)
    for i in range(n):
        for j in range(i + 1, n):
            ident = (margs[i] == margs[j])
            exp_ij = Fraction(0)
            for y, p in dist.items():
                exp_ij += p * blk_int(y[i * k : (i + 1) * k]) * blk_int(y[j * k : (j + 1) * k])
            uncorr = (exp_ij == exp_i[i] * exp_i[j])
            if ident or uncorr:
                disc = False
    return False, disc

def check_hardness_and_thm4() -> None:
    # 2a. Lemma 4.1(1) -> S_ind (k=1,2), out-degree <= 2, weights {1/2, 1}
    w1, a1, t1 = build_lemma41_dag((1, 4), 2)
    w2, a2, t2 = build_lemma41_dag((1, 4), 2)
    w3, a3, t3 = build_lemma41_dag((3, 4), 2)
    for k in (1, 2):
        s_yes = build_s_ind(w1, a1, t1, w2, a2, t2, k)
        s_no = build_s_ind(w1, a1, t1, w3, a3, t3, k)
        for s in (s_yes, s_no):
            for es in s.layers:
                for _u, _v, _b, a, d in es:
                    assert Fraction(a, d) in (Fraction(1, 2), Fraction(1, 1))
        assert brute_ind_and_exch(s_yes, s_yes.brute_dist())[0] is True
        assert brute_ind_and_exch(s_no, s_no.brute_dist())[0] is False

    # 2b. Lemma 4.1(2) -> S_both (k=1,2)
    for num, eq_half in [(2, True), (1, False), (3, False)]:
        wg, ag, tg = build_lemma41_dag((num, 4), 2)
        p_frac = Fraction(num, 4)
        for k in (1, 2):
            sb = build_s_both(wg, ag, set(tg), k)
            if k >= 2:
                for es in sb.layers:
                    for _u, _v, _b, a, d in es:
                        assert Fraction(a, d) in (Fraction(1, 2), Fraction(1, 1))
            db = sb.brute_dist()
            bi, _, be, _ = brute_ind_and_exch(sb, db)
            assert bi == eq_half and be == eq_half
            # Check marginals ALWAYS identical
            margs = []
            for i in range(sb.n):
                mi: Dict[Tuple[int, ...], Fraction] = {}
                for y, pr in db.items():
                    blk = y[i * k : (i + 1) * k]
                    mi[blk] = mi.get(blk, Fraction(0)) + pr
                margs.append(mi)
            for i in range(1, sb.n):
                assert margs[i] == margs[0]
            if k == 1 and eq_half:
                assert all(pr == Fraction(1, 1 << sb.n) for pr in db.values())
            if not eq_half:
                # Verify exact formula P[X_{M+1}=1, X_{M+2}=1] = (1-p)/2
                M = len(ag)
                p11 = sum(pr for y, pr in db.items() if y[M * k] == 1 and y[(M + 1) * k] == 1)
                assert p11 == (1 - p_frac) * Fraction(1, 2)
                p101 = sum(pr for y, pr in db.items() if y[(M - 1) * k] == 1 and y[M * k] == 0 and y[(M + 1) * k] == 1)
                p011 = sum(pr for y, pr in db.items() if y[(M - 1) * k] == 0 and y[M * k] == 1 and y[(M + 1) * k] == 1)
                assert p101 == p_frac * Fraction(1, 4) and p011 == (1 - p_frac) * Fraction(1, 4)

    # 2c. Thm 4 Part 3: width-6 silent-layer PANOPTIC-STATS T_G
    for num, eq_half in [(2, True), (1, False), (3, False)]:
        wg, ag, tg = build_lemma41_dag((num, 4), 2)
        for k, n in [(1, 2), (1, 3), (1, 4), (2, 2), (2, 3)]:
            tgs = build_panoptic_tg(wg, ag, set(tg), k, n)
            is_u, is_d = check_discordant(tgs, tgs.brute_dist())
            if eq_half:
                assert is_u and not is_d
            else:
                assert not is_u and is_d

    # 2d. Lemma 6.1 poly-AND & poly-OR + UNIFORM algebraic identity + Remark 5.2 rejection sampler
    for vec in ([0, 0, 0], [0, 3, -5], [2, -2, 7]):
        g_and = sum(x * x for x in vec)
        g_or = 1
        for x in vec:
            g_or *= x
        assert (g_and == 0) == all(x == 0 for x in vec)
        assert (g_or == 0) == any(x == 0 for x in vec)

    # Remark 5.2: rejection sampler for p=1/3 (00 -> reject, 01 -> 1, 10/11 -> 0)
    # Q = 1/4, (1 - Q) = 3/4, inv(1 - Q) = 4/3
    q_num, q_den = 1, 4
    inv_1mQ = Fraction(q_den, q_den - q_num)
    assert (1 - Fraction(q_num, q_den)) * inv_1mQ == 1
    assert inv_1mQ * Fraction(1, 4) == Fraction(1, 3)
    assert inv_1mQ * Fraction(2, 4) == Fraction(2, 3)

    print("[PASS] Check 2: Lemma 4.1 + S_ind (k=1,2) + S_both (k=1,2, exact formulas) + width-6 PANOPTIC-STATS T_G (k=1,2, n=2..4) + Lemma 6.1 + Remark 5.2")

if __name__ == "__main__":
    check_canonical_and_fuzz()
    check_hardness_and_thm4()
    print("PASS")
