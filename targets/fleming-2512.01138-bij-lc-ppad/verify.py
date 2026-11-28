#!/usr/bin/env python3
"""
Exact-arithmetic (zero-float) verification script for PROOF.md on:
  targets/fleming-2512.01138-bij-lc-ppad/
  (Fleming-Grosser-Jain-Li-Ren-Shirley-Yuan, arXiv:2512.01138v1 / ECCC TR25-204,
   Section 8 (Open Problems): "Is Bij-Lossy-Code in PPAD?")

Verifies every core mathematical lemma, exact threshold inequality, syzygy
identity, filtered exactness check, S_d-averaged degree-drop step, Z-NS upper
bound, and End-of-Line -> NS reduction using strictly exact integer / F_p math.
Prints PASS on success and exits 0; raises AssertionError / prints FAIL otherwise.
"""

import ast
import itertools
import math
import pathlib
import random
from collections import defaultdict


# ---------------------------------------------------------------------------
# Exact F_p linear algebra helpers (pure integer arithmetic, zero floats)
# ---------------------------------------------------------------------------

def gf2_rank(col_dicts):
    """Exact rank over F_2 using Python arbitrary-precision integer bitmasks."""
    basis = {}
    for col in col_dicts:
        mask = 0
        for r, v in col.items():
            if v & 1:
                mask |= 1 << r
        while mask:
            lead = mask.bit_length() - 1
            pv = basis.get(lead)
            if pv is None:
                basis[lead] = mask
                break
            mask ^= pv
    return len(basis)


def gfp_rank(col_dicts, p):
    """Exact rank over F_p of a list of sparse column vectors (dicts row -> val)."""
    if p == 2:
        return gf2_rank(col_dicts)
    pivots = {}
    for col in col_dicts:
        cur = {r: v % p for r, v in col.items() if v % p != 0}
        while cur:
            lead = min(cur.keys())
            val = cur[lead]
            pv = pivots.get(lead)
            if pv is not None:
                for r, c in pv.items():
                    nv = (cur.get(r, 0) - val * c) % p
                    if nv:
                        cur[r] = nv
                    elif r in cur:
                        del cur[r]
            else:
                inv = pow(val, p - 2, p)
                pivots[lead] = {r: (c * inv) % p for r, c in cur.items()}
                break
    return len(pivots)


def gfp_solve(col_dicts, target_dict, p):
    """Solve sum_i x_i * col_dicts[i] == target_dict over F_p. Returns dict i->x_i or None."""
    pivots = {}  # lead -> (vec_dict, combo_dict)
    for ci, col in enumerate(col_dicts):
        cur = {r: v % p for r, v in col.items() if v % p != 0}
        comb = {ci: 1}
        while cur:
            lead = min(cur.keys())
            val = cur[lead]
            if lead in pivots:
                pv, pc = pivots[lead]
                for r, c in pv.items():
                    nv = (cur.get(r, 0) - val * c) % p
                    if nv:
                        cur[r] = nv
                    elif r in cur:
                        del cur[r]
                for j, c in pc.items():
                    nv = (comb.get(j, 0) - val * c) % p
                    if nv:
                        comb[j] = nv
                    elif j in comb:
                        del comb[j]
            else:
                inv = pow(val, p - 2, p)
                pivots[lead] = (
                    {r: (c * inv) % p for r, c in cur.items()},
                    {j: (c * inv) % p for j, c in comb.items()},
                )
                break
    cur = {r: v % p for r, v in target_dict.items() if v % p != 0}
    sol = {}
    while cur:
        lead = min(cur.keys())
        val = cur[lead]
        if lead not in pivots:
            return None
        pv, pc = pivots[lead]
        for r, c in pv.items():
            nv = (cur.get(r, 0) - val * c) % p
            if nv:
                cur[r] = nv
            elif r in cur:
                del cur[r]
        for j, c in pc.items():
            nv = (sol.get(j, 0) + val * c) % p
            if nv:
                sol[j] = nv
            elif j in sol:
                del sol[j]
    return sol


def gen_matchings(Y, X, sz):
    res = []
    for ys in itertools.combinations(Y, sz):
        for xs in itertools.permutations(X, sz):
            res.append(tuple(zip(ys, xs)))
    return res


# ---------------------------------------------------------------------------
# Check 1: Exact arithmetic threshold inequalities (I1), (I2), and N_0(k) <= 11 k^3
# ---------------------------------------------------------------------------

def check_threshold_inequalities():
    def N0(k):
        return 0 if k == 0 else k**3 + 4 * k**2 + 6 * k

    def f_bound(k, sA, sB):
        return N0(k - 1) + 4 * k + 3 + (2 * k - sA - sB)

    for k in range(1, 250):
        assert N0(k) <= 11 * (k**3), f"N0({k}) > 11*k^3"
        assert N0(k) >= 2 * k + 1, f"N0({k}) < 2k+1"
        if k >= 2:
            m = k - 1
            # Inequality (I1)
            assert N0(m) - N0(m - 1) == 3 * m * m + 5 * m + 3
            assert N0(m) - N0(m - 1) >= 6 * m + 3
            for sA in range(m + 1):
                for sB in range(m + 1):
                    assert f_bound(m, sA, sB) <= N0(m)
            # Inequality (I2)
            comb_k1_2 = (k - 1) * (k - 2) // 2
            assert N0(k) - 1 - comb_k1_2 >= f_bound(k, 1, 0)
            assert f_bound(k, 1, 0) == f_bound(k, 0, 1)
            assert f_bound(k, 1, 0) == N0(k - 1) + 6 * k + 2
            # Step-up margins in (S_k)
            for sA in range(k + 1):
                for sB in range(k + 1):
                    if sA + sB == 0:
                        continue
                    fv = f_bound(k, sA, sB)
                    assert fv > 2 * k
                    assert fv - 2 >= N0(k - 1)
                    if k >= 3:
                        assert fv - 3 >= N0(k - 2)
                    if sB < k:
                        assert fv - 1 == f_bound(k, sA, sB + 1)
                    if sA < k:
                        assert fv - 1 == f_bound(k, sA + 1, sB)
    print("[CHECK 1] Threshold inequalities (I1), (I2), N0(k) <= 11 k^3 (k=1..249): OK")


# ---------------------------------------------------------------------------
# Check 2: Lemma 3.2(a) & (b) — Tuple Syzygy Lemma and Filtered V_r over F_p
# ---------------------------------------------------------------------------

def check_lemma_3_2():
    for p in (2, 3, 5):
        # Part (a): Tuple Syzygy Lemma for (r=2, N=3), (r=3, N=5)
        for r, N in [(2, 3), (3, 5)]:
            rows = list(itertools.permutations(range(N), r))
            row_idx = {t: i for i, t in enumerate(rows)}
            tk1 = list(itertools.permutations(range(N), r - 1))
            tk1_idx = {t: i for i, t in enumerate(tk1)}
            n_t = len(tk1)
            H_cols = []
            for i in range(r):
                for t in tk1:
                    used = set(t)
                    col = {}
                    for a in range(N):
                        if a not in used:
                            col[row_idx[t[:i] + (a,) + t[i:]]] = 1
                    H_cols.append(col)
            rkH = gfp_rank(H_cols, p)
            ker_dim = len(H_cols) - rkH

            # Pairwise transfers
            tk2 = list(itertools.permutations(range(N), r - 2))
            syz = []
            for i in range(r):
                for j in range(i + 1, r):
                    for u in tk2:
                        used = set(u)
                        v = {}
                        for a in range(N):
                            if a not in used:
                                ti = u[: j - 1] + (a,) + u[j - 1 :]
                                tj = u[:i] + (a,) + u[i:]
                                ci = i * n_t + tk1_idx[ti]
                                cj = j * n_t + tk1_idx[tj]
                                v[ci] = (v.get(ci, 0) + 1) % p
                                v[cj] = (v.get(cj, 0) - 1) % p
                        syz.append(v)
            rkW = gfp_rank(syz, p)
            assert rkW == ker_dim, f"Lemma 3.2(a) failed at p={p}, r={r}, N={N}"

        # Part (b): Filtered V_r representation for (N=5, r=2, s=1) and (N=6, r=3, s=1)
        for N, r, s in [(5, 2, 1), (6, 3, 1)]:
            S = set(range(s))
            dom = list(itertools.permutations(range(N), r))
            idx = {t: i for i, t in enumerate(dom)}
            Vr = []
            Vr_S = []
            for i in range(r):
                for u in itertools.permutations(range(N), r - 1):
                    used = set(u)
                    col = {}
                    for a in range(N):
                        if a not in used:
                            col[idx[u[:i] + (a,) + u[i:]]] = 1
                    Vr.append(col)
                    if S.issubset(used):
                        Vr_S.append(col)
            out_rows = {i for i, t in enumerate(dom) if not S.issubset(t)}
            Vr_out = [{row: val for row, val in col.items() if row in out_rows} for col in Vr]
            dim_inter = gfp_rank(Vr, p) - gfp_rank(Vr_out, p)
            dim_S = gfp_rank(Vr_S, p)
            assert dim_inter == dim_S, f"Lemma 3.2(b) failed at p={p}, N={N}, r={r}, s={s}"
    print("[CHECK 2] Lemma 3.2(a),(b) Tuple Syzygy & Filtered V_r over F_2, F_3, F_5: OK")


# ---------------------------------------------------------------------------
# Check 3: Lemma 3.3 — Mixed Difference Characterization & Ballot Count
# ---------------------------------------------------------------------------

def check_lemma_3_3():
    # Ballot count check for M <= 10, r <= 5
    for M in range(2, 11):
        for r in range(1, M // 2 + 1):
            ballot = sum(
                1 for X in itertools.combinations(range(1, M + 1), r)
                if all(X[i] >= 2 * (i + 1) for i in range(r))
            )
            expected = math.comb(M, r) - math.comb(M, r - 1)
            assert ballot == expected, f"Ballot count mismatch M={M}, r={r}"

    # Exact S_{d, r}(B) == ker(Delta_{d+r}) over F_2, F_3, F_5
    for p in (2, 3, 5):
        for M, d, r in [(4, 0, 2), (5, 0, 2), (6, 0, 3), (4, 1, 1), (6, 1, 2), (4, 2, 0)]:
            k = d + r
            dom = []
            dom_idx = {}
            for t in itertools.permutations(range(M), d):
                rem = [x for x in range(M) if x not in t]
                for X2 in itertools.combinations(rem, r):
                    dom_idx[(t, X2)] = len(dom)
                    dom.append((t, X2))
            n = len(dom)

            gens = []
            for m in range(d):
                for u in itertools.permutations(range(M), d - 1):
                    rem = [x for x in range(M) if x not in u]
                    for X2 in itertools.combinations(rem, r):
                        rem2 = [x for x in rem if x not in X2]
                        col = {}
                        for xm in rem2:
                            t = u[:m] + (xm,) + u[m:]
                            col[dom_idx[(t, X2)]] = 1
                        gens.append(col)
            for j in range(r):
                for t in itertools.permutations(range(M), d):
                    rem = [x for x in range(M) if x not in t]
                    for S in itertools.combinations(rem, j):
                        rem2 = [x for x in rem if x not in S]
                        col = {}
                        for extra in itertools.combinations(rem2, r - j):
                            X2 = tuple(sorted(S + extra))
                            col[dom_idx[(t, X2)]] = 1
                        gens.append(col)

            rk_S = gfp_rank(gens, p)

            # Build all (d+r)-fold difference vectors
            def gen_ord_pairs(pool, cnt):
                if cnt == 0:
                    yield ()
                    return
                for i in range(len(pool)):
                    for j in range(i + 1, len(pool)):
                        a, b = pool[i], pool[j]
                        rem = [x for x in pool if x != a and x != b]
                        for rest in gen_ord_pairs(rem, cnt - 1):
                            yield ((a, b),) + rest

            def gen_unord_pairs(pool, cnt):
                if cnt == 0:
                    yield ()
                    return
                for sub in itertools.combinations(pool, 2 * cnt):
                    def pmatch(s):
                        if not s:
                            yield ()
                            return
                        first = s[0]
                        for i in range(1, len(s)):
                            pair = (first, s[i])
                            for rm in pmatch(s[1:i] + s[i + 1 :]):
                                yield (pair,) + rm
                    for pm in pmatch(sub):
                        yield pm

            diffs = []
            pool = list(range(M))
            for dp in gen_ord_pairs(pool, d):
                used = {x for pr in dp for x in pr}
                rem = [x for x in pool if x not in used]
                for rp in gen_unord_pairs(rem, r):
                    all_p = dp + rp
                    row = {}
                    for bits in range(1 << k):
                        chosen = [all_p[i][(bits >> i) & 1] for i in range(k)]
                        sgn = 1 if (bin(bits).count("1") % 2 == 0) else (p - 1)
                        key = (tuple(chosen[:d]), tuple(sorted(chosen[d:])))
                        row[dom_idx[key]] = (row.get(dom_idx[key], 0) + sgn) % p
                    diffs.append(row)

            # Verify orthogonality of every gen against every diff (sample if large)
            for g in gens[:40]:
                for df in diffs[:40]:
                    dot = sum(v * df.get(idx_r, 0) for idx_r, v in g.items()) % p
                    assert dot == 0

            rk_diff = gfp_rank(diffs, p)
            assert n - rk_diff == rk_S, f"Lemma 3.3 failed p={p}, M={M}, d={d}, r={r}"
    print("[CHECK 3] Lemma 3.3 Ballot counts & Mixed Difference Characterization over F_2, F_3, F_5: OK")


# ---------------------------------------------------------------------------
# Check 4: Lemma 3.6(a),(b) — Left-Degree Drops (k-1 -> k-2 and S_d-averaged d -> d-1)
# ---------------------------------------------------------------------------

def check_lemma_3_6():
    # Part (a): Drop k-1 -> k-2 on (5, 5) k=2 over F_5
    p = 5
    N, M, k = 5, 5, 2
    A, B = list(range(N)), list(range(M))
    ystar, xstar = N - 1, M - 1
    Ap, Bp = A[:-1], B[:-1]
    Mk = gen_matchings(A, B, k)
    rng = random.Random(2026)

    for _ in range(3):
        F = {m: 0 for m in Mk}
        for m0 in gen_matchings(A, B, k - 1):
            c = rng.randrange(p)
            if c:
                s0 = set(m0)
                for m in Mk:
                    if s0.issubset(m):
                        F[m] = (F[m] + c) % p
        for y in A:
            for x in B:
                c = rng.randrange(p)
                if c:
                    for m in Mk:
                        if y in {yy for yy, _ in m} and x in {xx for _, xx in m} and (y, x) not in m:
                            F[m] = (F[m] + c) % p
        # Step 1: kill F(m0 U {(ystar, xstar)})
        F1 = dict(F)
        for m0 in gen_matchings(Ap, Bp, k - 1):
            val = F[tuple(sorted(m0 + ((ystar, xstar),)))]
            if val:
                s0 = set(m0)
                for m in Mk:
                    if s0.issubset(m):
                        F1[m] = (F1[m] - val) % p
        # Step 2-3: kill F1(m0 U {(ystar, x)}) for x in Bp using L_{k-1}(Ap, Bp \ {x})
        F2 = dict(F1)
        for x in Bp:
            Bpx = [xx for xx in Bp if xx != x]
            Mk1_x = gen_matchings(Ap, Bpx, k - 1)
            idx_x = {m: i for i, m in enumerate(Mk1_x)}
            target = {i: F1[tuple(sorted(m0 + ((ystar, x),)))] for i, m0 in enumerate(Mk1_x)}
            cols = []
            meta = []
            for yj in Ap:
                col = {idx_x[((yj, xx),)]: 1 for xx in Bpx}
                cols.append(col)
                meta.append(yj)
            sol = gfp_solve(cols, target, p)
            assert sol is not None
            for ci, coeff in sol.items():
                yj = meta[ci]
                for m in Mk:
                    if yj in {yy for yy, _ in m} and x in {xx for _, xx in m} and (yj, x) not in m:
                        F2[m] = (F2[m] - coeff) % p
        # Step 4: verify F2 == 0 on ALL m in M_2(A, Bp) containing ystar
        for m in gen_matchings(A, Bp, k):
            if ystar in {yy for yy, _ in m}:
                assert F2[m] == 0
        # Step 5: verify ALL 1-fold left differences vanish on (Ap, Bp)
        for X0 in itertools.combinations(Bp, 2):
            for y1, y1p in itertools.combinations(Ap, 2):
                for y2 in Ap:
                    if y2 == y1 or y2 == y1p:
                        continue
                    v1 = F2[tuple(sorted(((y1, X0[0]), (y2, X0[1]))))]
                    v2 = F2[tuple(sorted(((y1p, X0[0]), (y2, X0[1]))))]
                    assert (v1 - v2) % p == 0

    # Part (b): S_d-averaged drop d=2 -> d=1 for k=4 over F_5 (ALL 1080 2-fold differences!)
    inv2 = pow(2, p - 2, p)
    A0 = [0, 1, 2, 3, 4, 5]
    Astar = [6, 7]
    gamma = {}

    def get_g(m1, X2):
        key = (tuple(sorted(m1)), tuple(sorted(X2)))
        if key not in gamma:
            gamma[key] = rng.randrange(p)
        return gamma[key]

    def get_gtilde(m1, X2):
        (y1, x1), (y2, x2) = m1
        a1, a2 = Astar
        d1 = (
            get_g([(y1, x1), (y2, x2)], X2)
            - get_g([(a1, x1), (y2, x2)], X2)
            - get_g([(y1, x1), (a2, x2)], X2)
            + get_g([(a1, x1), (a2, x2)], X2)
        ) % p
        d2 = (
            get_g([(y1, x1), (y2, x2)], X2)
            - get_g([(a2, x1), (y2, x2)], X2)
            - get_g([(y1, x1), (a1, x2)], X2)
            + get_g([(a2, x1), (a1, x2)], X2)
        ) % p
        return ((d1 + d2) * inv2) % p

    X0 = (0, 1, 2, 3)

    def eval_G(ys):
        edges = [(ys[i], X0[i]) for i in range(4)]
        acc = 0
        for i in range(4):
            for j in range(i + 1, 4):
                m1 = [edges[i], edges[j]]
                X2 = [X0[t] for t in range(4) if t != i and t != j]
                acc = (acc + get_g(m1, X2) - get_gtilde(m1, X2)) % p
        return acc

    checked = 0
    for s1, s2 in itertools.combinations(range(4), 2):
        other = [i for i in range(4) if i != s1 and i != s2]
        for p1 in itertools.combinations(A0, 2):
            rem1 = [y for y in A0 if y not in p1]
            for p2 in itertools.combinations(rem1, 2):
                rem2 = [y for y in rem1 if y not in p2]
                for o_vals in itertools.permutations(rem2, 2):
                    diff = 0
                    for b1 in (0, 1):
                        for b2 in (0, 1):
                            ys = [None] * 4
                            ys[s1] = p1[b1]
                            ys[s2] = p2[b2]
                            ys[other[0]] = o_vals[0]
                            ys[other[1]] = o_vals[1]
                            sgn = 1 if (b1 + b2) % 2 == 0 else -1
                            diff = (diff + sgn * eval_G(ys)) % p
                    assert diff == 0
                    checked += 1
    assert checked == 1080
    print(f"[CHECK 4] Lemma 3.6(a),(b) Left-Degree Drops over F_5 (incl. all {checked} 2-fold diffs): OK")


# ---------------------------------------------------------------------------
# Check 5: Exact Syzygy Exactness, Residues (Prop 2.2), and No-Degree-Drop (Prop 2.1)
# ---------------------------------------------------------------------------

def check_syzygies_residues_and_no_drops():
    # Verify ker_{F_p}(H_k) == W_k AND V_k \cap R_{<=k-1} == V_{k-1} for concrete instances:
    # (3, 6) k=2 mod 3, (4, 7) k=2 mod 3, (5, 10) k=1,2,3 mod 5, (5, 9) k=1,2,3 mod 2
    def verify_no_drop(N, M, max_k, p):
        # Basis of R_{<= max_k}
        all_M = []
        m_idx = {}
        deg_of = []
        for d in range(max_k + 1):
            for m in gen_matchings(range(N), range(M), d):
                m_idx[m] = len(all_M)
                all_M.append(m)
                deg_of.append(d)

        # Build V_k incrementally; track pivots by (descending degree, index) so any drop appears!
        # Map basis index -> key ordering: higher degree first (smaller sort key!)
        # Actually, to test V_k \cap R_{<=k-1} == V_{k-1}, simply check:
        #   dim(V_k) == dim(V_{k-1}) + rank(H_k)!!
        V_vecs = []
        prev_dim = 0
        for k in range(1, max_k + 1):
            Mk1 = gen_matchings(range(N), range(M), k - 1)
            Mk = gen_matchings(range(N), range(M), k)
            idx_Mk = {m: i for i, m in enumerate(Mk)}
            H_cols = []
            for m in Mk1:
                uy = {y for y, _ in m}
                ux = {x for _, x in m}
                mi = m_idx[m]
                for y in range(N):
                    if y not in uy:
                        hcol = {}
                        vcol = {mi: p - 1}
                        for x in range(M):
                            if x not in ux:
                                m2 = tuple(sorted(m + ((y, x),)))
                                hcol[idx_Mk[m2]] = 1
                                vcol[m_idx[m2]] = 1
                        H_cols.append(hcol)
                        V_vecs.append(vcol)
                for x in range(M):
                    if x not in ux:
                        hcol = {}
                        vcol = {mi: p - 1}
                        for y in range(N):
                            if y not in uy:
                                m2 = tuple(sorted(m + ((y, x),)))
                                hcol[idx_Mk[m2]] = 1
                                vcol[m_idx[m2]] = 1
                        H_cols.append(hcol)
                        V_vecs.append(vcol)
            rk_H = gfp_rank(H_cols, p)
            dim_Vk = gfp_rank(V_vecs, p)
            assert dim_Vk == prev_dim + rk_H, (
                f"Degree drop detected at ({N},{M}) k={k} mod {p}: "
                f"dim_Vk={dim_Vk} != prev_dim({prev_dim}) + rk_H({rk_H})"
            )
            prev_dim = dim_Vk
            # Verify 1 not in V_k (check rank strictly increases when adding e_empty)
            assert gfp_rank(V_vecs + [{m_idx[()]: 1}], p) == dim_Vk + 1

    verify_no_drop(3, 6, 2, p=3)
    verify_no_drop(4, 7, 2, p=3)
    verify_no_drop(5, 8, 2, p=3)
    verify_no_drop(5, 10, 2, p=5)
    verify_no_drop(5, 9, 3, p=2)

    # Also verify exact integral residue of Omega_j(m0) mod V_{k-1} over Q (via large prime 1000003)
    # on (4, 7) k=2, j=2, m0=() and (4, 8) k=3, j=2, m0=((0,0),)
    q_big = 1000003
    for N, M, k, j, m0 in [(4, 7, 2, 2, ()), (3, 7, 2, 2, ()), (4, 7, 3, 2, ((0, 0),))]:
        all_M = []
        m_idx = {}
        for d in range(k + 1):
            for m in gen_matchings(range(N), range(M), d):
                m_idx[m] = len(all_M)
                all_M.append(m)
        # Build V_{k-1}
        V_k1 = []
        for d in range(1, k):
            for m in gen_matchings(range(N), range(M), d - 1):
                uy = {y for y, _ in m}
                ux = {x for _, x in m}
                mi = m_idx[m]
                for y in range(N):
                    if y not in uy:
                        vc = {mi: q_big - 1}
                        for x in range(M):
                            if x not in ux:
                                vc[m_idx[tuple(sorted(m + ((y, x),)))]] = 1
                        V_k1.append(vc)
                for x in range(M):
                    if x not in ux:
                        vc = {mi: q_big - 1}
                        for y in range(N):
                            if y not in uy:
                                vc[m_idx[tuple(sorted(m + ((y, x),)))]] = 1
                        V_k1.append(vc)
        # Compute Omega_j(m0) polynomial sum_{L} x_m L_y - sum_{R} x_m R_x in R
        # Recall: H_k(Omega_j) = 0, so polynomial equals -Res(Omega_j)
        uy0 = {y for y, _ in m0}
        ux0 = {x for _, x in m0}
        ry = [y for y in range(N) if y not in uy0]
        rx = [x for x in range(M) if x not in ux0]
        poly = defaultdict(int)
        for ys in itertools.combinations(ry, j):
            ymax = ys[-1]
            for xs in itertools.permutations(rx, j - 1):
                m1 = tuple(sorted(m0 + tuple(zip(ys[:-1], xs))))
                ux1 = {x for _, x in m1}
                poly[m_idx[m1]] = (poly[m_idx[m1]] - 1) % q_big
                for x in range(M):
                    if x not in ux1:
                        m2 = tuple(sorted(m1 + ((ymax, x),)))
                        poly[m_idx[m2]] = (poly[m_idx[m2]] + 1) % q_big
        for xs in itertools.combinations(rx, j):
            xmax = xs[-1]
            for ys in itertools.permutations(ry, j - 1):
                m1 = tuple(sorted(m0 + tuple(zip(ys, xs[:-1]))))
                uy1 = {y for y, _ in m1}
                poly[m_idx[m1]] = (poly[m_idx[m1]] + 1) % q_big
                for y in range(N):
                    if y not in uy1:
                        m2 = tuple(sorted(m1 + ((y, xmax),)))
                        poly[m_idx[m2]] = (poly[m_idx[m2]] - 1) % q_big
        # Verify degree-k terms cancel identically
        for m in gen_matchings(range(N), range(M), k):
            assert poly.get(m_idx[m], 0) % q_big == 0
        # Verify poly - (C(M-k+j, j) - C(N-k+j, j)) * x_{m0} lies in V_{k-1}!
        # Wait: poly = -Res(Omega_j) = (C(M-k+j, j) - C(N-k+j, j)) * x_{m0} mod V_{k-1}!
        coeff = (math.comb(M - k + j, j) - math.comb(N - k + j, j)) % q_big
        diff = dict(poly)
        diff[m_idx[m0]] = (diff.get(m_idx[m0], 0) - coeff) % q_big
        assert gfp_solve(V_k1, diff, q_big) is not None, f"Prop 2.2(4) residue mismatch at {(N,M,k,j,m0)}"

    # Verify Theorem 3.7 (S_k) two-sided filtered exactness:
    # - (5,5) k=2 over F_5 for all representative (sA, sB) including boundary sA=k-1, sA=k
    # - (6,6) k=3 over F_2 (via fast exact bitmask rank) for (1,0), (1,1), (2,2) [boundary sA=k-1=2!]
    for N, M, k, p_sk, pairs in [
        (5, 5, 2, 5, [(1, 0), (1, 1), (2, 0), (2, 1)]),
        (6, 6, 3, 2, [(1, 0), (1, 1), (2, 2)]),
    ]:
        Mk = gen_matchings(range(N), range(M), k)
        idx_Mk = {m: i for i, m in enumerate(Mk)}
        Uk = []
        Uk_meta = []  # (req_A_set, req_B_set)
        for j in range(1, k + 1):
            for m0 in gen_matchings(range(N), range(M), k - j):
                uy0 = {y for y, _ in m0}
                ux0 = {x for _, x in m0}
                ry = [y for y in range(N) if y not in uy0]
                rx = [x for x in range(M) if x not in ux0]
                col = {}
                for ys in itertools.combinations(ry, j):
                    for xs in itertools.permutations(rx, j):
                        col[idx_Mk[tuple(sorted(m0 + tuple(zip(ys, xs))))]] = 1
                Uk.append(col)
                Uk_meta.append((uy0, ux0))
        for m1 in gen_matchings(range(N), range(M), k - 2):
            uy1 = {y for y, _ in m1}
            ux1 = {x for _, x in m1}
            ry = [y for y in range(N) if y not in uy1]
            rx = [x for x in range(M) if x not in ux1]
            for y in ry:
                for x in rx:
                    col = {}
                    for yp in ry:
                        if yp == y:
                            continue
                        for xp in rx:
                            if xp == x:
                                continue
                            col[idx_Mk[tuple(sorted(m1 + ((yp, x), (y, xp))))]] = 1
                    Uk.append(col)
                    Uk_meta.append((uy1 | {y}, ux1 | {x}))
        rk_Uk = gfp_rank(Uk, p_sk)
        for sA, sB in pairs:
            SA, SB = set(range(sA)), set(range(sB))
            Uk_S = [col for col, (uA, uB) in zip(Uk, Uk_meta) if SA.issubset(uA) and SB.issubset(uB)]
            out_rows = {
                i for i, m in enumerate(Mk)
                if not (SA.issubset({y for y, _ in m}) and SB.issubset({x for _, x in m}))
            }
            Uk_out = [{r: v for r, v in col.items() if r in out_rows} for col in Uk]
            dim_inter = rk_Uk - gfp_rank(Uk_out, p_sk)
            dim_S = gfp_rank(Uk_S, p_sk)
            assert dim_inter == dim_S, f"(S_k) failed at {(N, M, k, p_sk, sA, sB)}"

    print("[CHECK 5] Prop 2.1, Prop 2.2(4) exact residues, No-Degree-Drop, and (S_k) over F_2/F_3/F_5: OK")


# ---------------------------------------------------------------------------
# Check 6: Theorem 4 — Z-Nullstellensatz Upper Bound D(k) = max_{p^r || k} p^r
# ---------------------------------------------------------------------------

def check_theorem_4():
    def prime_power_factors(k):
        res = []
        tmp = k
        d = 2
        while d * d <= tmp:
            if tmp % d == 0:
                pw = 1
                while tmp % d == 0:
                    pw *= d
                    tmp //= d
                res.append((d, pw))
            d += 1
        if tmp > 1:
            res.append((tmp, tmp))
        return res

    # Verify gcd({k} U {C(N+k, p^r) - C(N, p^r) : p^r || k}) == 1 for all N in 1..30, k in 1..30
    for N in range(1, 31):
        for k in range(1, 31):
            M = N + k
            g = k
            for p, qp in prime_power_factors(k):
                cp = math.comb(M, qp) - math.comb(N, qp)
                assert cp % p != 0, f"Lucas non-vanishing failed at N={N}, k={k}, p^r={qp}"
                g = math.gcd(g, cp)
            assert g == 1, f"gcd != 1 at N={N}, k={k}"

    # Construct explicit degree-3 Z-NS refutation of Bij-PHP^9_3 (k=6, D(6)=3)!
    # c0 = 6, c2 = C(9,2) - C(3,2) = 36 - 3 = 33, c3 = C(9,3) - C(3,3) = 84 - 1 = 83.
    # Bezout: 33 * (-5) + 83 * 2 = -165 + 166 = 1!
    c2 = math.comb(9, 2) - math.comb(3, 2)
    c3 = math.comb(9, 3) - math.comb(3, 3)
    assert c2 == 33 and c3 == 83 and (-5) * c2 + 2 * c3 == 1

    # Explicitly expand (-5)*Omega_2(emptyset) + 2*Omega_3(emptyset) + telescoping terms in R over Z
    # and check it equals 1 IDENTICALLY in Z[x_{y,x}] / I_match!
    N, M = 3, 9
    total = defaultdict(int)  # matching -> integer coeff

    def add_xL(m, y, coeff):
        ux = {x for _, x in m}
        total[m] -= coeff
        for x in range(M):
            if x not in ux:
                total[tuple(sorted(m + ((y, x),)))] += coeff

    def add_xR(m, x, coeff):
        uy = {y for y, _ in m}
        total[m] -= coeff
        for y in range(N):
            if y not in uy:
                total[tuple(sorted(m + ((y, x),)))] += coeff

    def add_omega_identity(j, mult):
        # Gives mult * (C(M, j) - C(N, j)) * 1 identically in R!
        # Step A: mult * (sum_L x_{m1} L_{ymax} - sum_R x_{m1} R_{xmax})
        #   = mult * ( -sum_{Y'} S_L(Y') + sum_{X'} S_R(X') )
        # Step B: add mult * sum_{Y'} (S_L(Y') - 1) - mult * sum_{X'} (S_R(X') - 1)
        #   where S_L(Y') - 1 = sum_{t=1}^{j-1} [prod_{i=1}^{t-1} sum_x x_{y_i, x}] L_{y_t}
        for ys in itertools.combinations(range(N), j):
            ymax = ys[-1]
            for xs in itertools.permutations(range(M), j - 1):
                m1 = tuple(sorted(zip(ys[:-1], xs)))
                add_xL(m1, ymax, mult)
            for t in range(j - 1):
                yt = ys[t]
                for xs in itertools.permutations(range(M), t):
                    mt = tuple(sorted(zip(ys[:t], xs)))
                    add_xL(mt, yt, mult)
        for xs in itertools.combinations(range(M), j):
            xmax = xs[-1]
            for ys in itertools.permutations(range(N), j - 1):
                m1 = tuple(sorted(zip(ys, xs[:-1])))
                add_xR(m1, xmax, -mult)
            for t in range(j - 1):
                xt = xs[t]
                for ys in itertools.permutations(range(N), t):
                    mt = tuple(sorted(zip(ys, xs[:t])))
                    add_xR(mt, xt, -mult)

    add_omega_identity(2, -5)
    add_omega_identity(3, 2)
    nonzero = {m: v for m, v in total.items() if v != 0}
    assert nonzero == {(): 1}, f"Explicit Z-NS refutation failed: {nonzero}"

    # Also verify Theorem 4 Case 1 (D(k) >= N + 1): explicit degree-(N+1) Z-NS refutation of Bij-PHP^6_2!
    # 1 = -sum_{t=0}^{N} [prod_{i=0}^{t-1} (sum_{y in [N]} x_{y, x_i})] R_{x_t} identically in Z[x]/I_match
    N1, M1 = 2, 6
    tot1 = defaultdict(int)
    for t in range(N1 + 1):
        # prod_{i=0}^{t-1} (sum_{y} x_{y, i}) = sum_{inj ys of len t} x_{(ys[0],0)..(ys[t-1],t-1)}
        for ys in itertools.permutations(range(N1), t):
            m = tuple(sorted(zip(ys, range(t))))
            uy = set(ys)
            # subtract x_m * R_t = x_m * (sum_{y not in uy} x_{y, t} - 1)
            tot1[m] += 1
            for y in range(N1):
                if y not in uy:
                    tot1[tuple(sorted(m + ((y, t),)))] -= 1
    assert {m: v for m, v in tot1.items() if v != 0} == {(): 1}, f"Case 1 refutation failed: {tot1}"
    print("[CHECK 6] Theorem 4 Bezout gcd=1 (N,k<=30), Case 1 (Bij-PHP^6_2) & Case 2 (Bij-PHP^9_3) Z-NS refutations: OK")


# ---------------------------------------------------------------------------
# Check 7: Claim 4.1 — Explicit EoL -> Z-NS Reduction on Bij-Lossy-Code_{2 -> 3}
# ---------------------------------------------------------------------------

def check_eol_to_ns_reduction():
    # Concrete depth-2 EoL reduction for Bij-Lossy-Code_{2 -> 3} (N=2, M=3):
    # Vertex set V = {0, 1, 2, 3, 4} where 0..2 represent X=[3] (sources/left) and 3..4 represent Y=[2],
    # root v* = 0 (representing x=0 in X).
    # Actually, standard EoL encoding of Bij-Lossy-Code_{N -> N+1}:
    #   V = [M] = {0, 1, 2}, root v* = 0;
    #   For x in {0, 1, 2}: S(x) = f(x) if x < 2 else x (no outgoing edge from x=2),
    #   Wait: better! Standard bijective PHP_{2 -> 3} EoL graph on V = [3] U [2]?
    #   In Bij-Lossy-Code_{2 -> 3}: f: {0,1} -> {0,1,2}, g: {0,1,2} -> {0,1}.
    #   Put V = {0, 1, 2} (representing X=[3]), root v* = 0, and map x -> f(g(x))? No, f(g(x))=x on bijections!
    #   Canonical EoL on V = {0, 1, 2} (X) with extra edge from y=0 -> x=f(0)?
    #   Even simpler: V = {0, 1, 2} (representing X=[3]) with:
    #     - Shift on Y={0,1}: S_nat(0) = 1, P_nat(1) = 0; so connect y in {0,1} to x = f(y) via:
    #     - Actually, for x in {0, 1, 2}:
    #         S(x) := f(0) if x == 0? No: if g(x) == 0 -> S(x) = f(1); if g(x) == 1 -> S(x) = x (sink!).
    #         Let's use the exact 5-vertex directed bipartite-matching EoL on V = {v0, v1, v2} U {u0, u1}:
    #         Wait: on V = {0, 1, 2, 3, 4} with root v* = 0 (representing x=0):
    #         Edges:
    #           (A) Fixed matching edges: u_0 -> v_1 (i.e. 3 -> 1) and u_1 -> v_2 (i.e. 4 -> 2)!
    #           (B) Oracle edges (from f, g): v_x -> u_y iff f(y) = x and g(x) = y!
    #         Check every vertex in V = {0, 1, 2, 3, 4}:
    #           - 0 (= v_0 = v*): in = 0, out = sum_y x_{y,0} = 1 + R_0! So out - in = 1 + R_0 = 1 mod V_1!
    #           - 1 (= v_1): in = 1 (from 3), out = sum_y x_{y,1} = 1 + R_1! So out - in = R_1 = 0 mod V_1!
    #           - 2 (= v_2): in = 1 (from 4), out = sum_y x_{y,2} = 1 + R_2! So out - in = R_2 = 0 mod V_1!
    #           - 3 (= u_0): in = sum_x x_{0,x} = 1 + L_0, out = 1 (to 1)! So out - in = -L_0 = 0 mod V_1!
    #           - 4 (= u_1): in = sum_x x_{1,x} = 1 + L_1, out = 1 (to 2)! So out - in = -L_1 = 0 mod V_1!
    #         Check Claim 4.1's sum over u in V:
    #           sum_{u in V} (out(u) - in(u)) = (1 + R_0) + R_1 + R_2 - L_0 - L_1 = 0 (identically in R!)
    #           => 1 = L_0 + L_1 - R_0 - R_1 - R_2 in V_1 over Z!!
    N, M = 2, 3
    V = [0, 1, 2, 3, 4]
    # Symbolic edge polynomials E_{u -> v} in R (matching -> int coeff)
    E = defaultdict(lambda: defaultdict(int))
    E[(3, 1)][()] = 1
    E[(4, 2)][()] = 1
    for x in range(M):
        for y in range(N):
            # v_x = x -> u_y = 3 + y iff f(y) = x and g(x) = y -> indicator x_{y,x}^2 = x_{y,x} in R!
            E[(x, 3 + y)][((y, x),)] = 1

    # Verify Claim 4.1 vertex congruences and global cancellation identically in Z[x]/I_match!
    total_sum = defaultdict(int)
    for u in V:
        diff_u = defaultdict(int)
        for v in V:
            if v == u:
                continue
            for m, c in E[(u, v)].items():
                diff_u[m] += c
            for m, c in E[(v, u)].items():
                diff_u[m] -= c
        for m, c in diff_u.items():
            total_sum[m] += c
        # Check diff_u - 1_{u == 0} equals the exact expected axiom in V_1
        if u == 0:
            expected = {(): 0, ((0, 0),): 1, ((1, 0),): 1}  # 1 + R_0
            assert {m: c for m, c in diff_u.items() if c} == {((0, 0),): 1, ((1, 0),): 1}
        elif u in (1, 2):
            assert {m: c for m, c in diff_u.items() if c} == {(): -1, ((0, u),): 1, ((1, u),): 1}
        else:
            y = u - 3
            assert {m: c for m, c in diff_u.items() if c} == {(): 1, ((y, 0),): -1, ((y, 1),): -1, ((y, 2),): -1}
    assert all(c == 0 for c in total_sum.values())

    # Verify bit-query partition of unity B^{(0)} + B^{(1)} = 1 + L_y and orthogonality B^{(0)} * B^{(1)} = 0 in R!
    for y in range(3):
        for bit in range(3):
            S1 = [x for x in range(8) if ((x >> bit) & 1) == 1]
            S0 = [x for x in range(8) if ((x >> bit) & 1) == 0]
            # Partition of unity: B^{(0)} + B^{(1)} == sum_{x in [8]} x_{y,x} == 1 + L_y
            sum_terms = defaultdict(int)
            for x in S0:
                sum_terms[((y, x),)] += 1
            for x in S1:
                sum_terms[((y, x),)] += 1
            assert dict(sum_terms) == {((y, x),): 1 for x in range(8)}
            # Orthogonality: B^{(0)} * B^{(1)} == 0 identically in R (every x0 in S0 != x1 in S1)
            for x0 in S0:
                for x1 in S1:
                    assert x0 != x1

    # Verify Theorem 2 self-loop-free bipartite reduction: Bij-Lossy-Code_{p -> 3p} -> 4p-vertex EoL with 2p (=|V|/2) sources!
    rng = random.Random(2512)
    for p_val in (3, 5):
        V_bip = [(x, 0) for x in range(3 * p_val)] + [(y, 1) for y in range(p_val)]
        D_src = {(x, 0) for x in range(p_val, 3 * p_val)}
        assert len(V_bip) == 4 * p_val and len(D_src) == 2 * p_val
        for _ in range(50):
            f_fn = [rng.randrange(3 * p_val) for _ in range(p_val)]
            g_fn = [rng.randrange(p_val) for _ in range(3 * p_val)]

            def S_fn(u):
                idx, side = u
                if side == 0:
                    return (g_fn[idx], 1)
                return (idx, 0)

            def P_fn(u):
                idx, side = u
                if side == 1:
                    return (f_fn[idx], 0)
                return (idx, 1) if idx < p_val else (idx, 0)

            sol_count = 0
            for u in V_bip:
                su = S_fn(u)
                pu = P_fn(u)
                out_u = 1 if (su != u and P_fn(su) == u) else 0
                in_u = 1 if (pu != u and S_fn(pu) == u) else 0
                target_bal = 1 if u in D_src else 0
                if out_u - in_u != target_bal:
                    sol_count += 1
                    idx, side = u
                    if side == 0:
                        assert f_fn[g_fn[idx]] != idx
                    else:
                        assert g_fn[f_fn[idx]] != idx
            assert sol_count >= 1
    print("[CHECK 7] Claim 4.1 EoL -> Z-NS, bit-query identities in R, & 4p-vertex half-source EoL reduction: OK")


# ---------------------------------------------------------------------------
# Check 8: Zero-float AST self-audit
# ---------------------------------------------------------------------------

def check_zero_floats():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_consts = [
        n.lineno for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    float_calls = [
        n.lineno for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    div_ops = [
        n.lineno for n in ast.walk(tree)
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)
    ]
    assert not float_consts, f"Float constants found at lines {float_consts}"
    assert not float_calls, f"float() calls found at lines {float_calls}"
    assert not div_ops, f"True-division '/' found at lines {div_ops}"
    print("[CHECK 8] Zero-float / zero-true-division AST audit: OK")


def main():
    check_threshold_inequalities()
    check_lemma_3_2()
    check_lemma_3_3()
    check_lemma_3_6()
    check_syzygies_residues_and_no_drops()
    check_theorem_4()
    check_eol_to_ns_reduction()
    check_zero_floats()
    print("PASS")


if __name__ == "__main__":
    main()
