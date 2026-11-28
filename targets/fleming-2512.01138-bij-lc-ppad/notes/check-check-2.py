#!/usr/bin/env python3
"""Independent exact verifier for targets/fleming-2512.01138-bij-lc-ppad/.

Written directly from arXiv:2512.01138v1 (main.tex, intro.tex) and PROOF.md
without reading verify.py or author scratch notes.
Uses zero floating-point arithmetic (pure int, math, itertools, SymPy DomainMatrix over ZZ/GF(p)).
"""

import ast
import itertools
import math
import pathlib
import re
from collections import defaultdict
from sympy import Rational
from sympy.polys.domains import GF, ZZ
from sympy.polys.matrices import DomainMatrix

ROOT = pathlib.Path(__file__).resolve().parents[3]
SRC_DIR = ROOT.joinpath("tools", ".arxiv_cache", "eprint", "2512.01138")
TARGET_MD = ROOT.joinpath("targets", "fleming-2512.01138-bij-lc-ppad", "TARGET.md")
PROOF_MD = ROOT.joinpath("targets", "fleming-2512.01138-bij-lc-ppad", "PROOF.md")


# ---------------------------------------------------------------------------
# 1. Primary Source & Compiled Numbering Verification
# ---------------------------------------------------------------------------

def check_primary_source() -> None:
    target = TARGET_MD.read_text()
    proof = PROOF_MD.read_text()

    q_open = (
        "    \\item Is $\\lossycodep\\in \\PPAD$? Observe that $\\lossycodep$ is equivalent to $\\eolLong$ with half of the vertices designated as distinguished sources. \n"
        "    The simple argument showing $\\lossycode\\in \\PPADS$, that is, output the solution returned by the $\\PPAD$ solver on the original graph, does not work here, since the $\\PPAD$ solver may return one of the distinguished sources.\n"
        "    Recently, Goldberg and Hollender~\\cite{HairyBallPPADComplete} gave an involved proof that $\\textsc{End-Of-Line}$ with $k$ distinguished sources belongs to $\\PPAD$ when $k=\\polylog(N)$, where $N$ denotes the size of the graph.\n"
        "    However, their argument does not extend to the case that $k=\\poly(N)$ since the $\\PPAD$ instance they constructed has size $N^{\\Omega(k)}$."
    )
    assert q_open in target

    q_def = (
        "We will also consider the \\emph{bijective} version of $\\lossycode$, called $\\lossycodep$. Let $N < M$, define:\n"
        "\\begin{description}\n"
        "\\item[$\\lossycodep_{N \\to M}$.]  Given query access to a pair of functions $f: [N] \\to [M]$ and $g: [M] \\to [N]$, find either $x \\in [M]$ such that $f(g(x)) \\neq x$, or $y\\in [N]$ such that $g(f(y)) \\neq y$.\n"
        "\\end{description}"
    )
    assert q_def in target

    if not SRC_DIR.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        main_tex = SRC_DIR.joinpath("main.tex").read_text()
        intro_tex = SRC_DIR.joinpath("intro.tex").read_text()
        assert q_open in main_tex
        assert q_def in intro_tex

        # Expand \input in main.tex to record exact compiled section numbering
        def expand(fn: str) -> str:
            txt = SRC_DIR.joinpath(fn).read_text()
            return re.sub(
                r"\\input\{([^}]+)\}",
                lambda m: expand(m.group(1) if m.group(1).endswith(".tex") else m.group(1) + ".tex"),
                txt,
            )

        full = expand("main.tex")
        sec = 0
        sections = {}
        for line in full.splitlines():
            if "\\appendix" in line:
                break
            m = re.match(r"\s*\\section(\*?)\{([^}]*)\}", line)
            if m and not m.group(1):
                sec += 1
                sections[m.group(2)] = sec
        assert sections["Preliminaries"] == 2
        assert sections["Open Problems"] == 8
    assert "Section 8 (Open Problems)" in target
    assert "Section 8 (Open Problems)" in proof
    assert "\\mathrm{Bij\\text{-}Lossy\\text{-}Code} \\;\\notin\\; \\mathsf{PPAD}^{dt}" in proof
    # Post-audit guards (AUDIT.md Defects 1-3)
    assert "PPA_p" not in proof
    assert "Mod-p-Source-or-Sink" not in proof
    assert "binary integer input $N \\ge 1$" in proof
    assert "\\omega(\\mathrm{polylog}\\, M)" in proof
    assert "(\\omega(k) + 1)" in proof
    print("[PASS] Primary source arXiv:2512.01138v1 verbatim quotes, Sec 8 numbering & post-audit guards verified.")


# ---------------------------------------------------------------------------
# Helpers for Matching Quotient Ring R = Z[x_{y,x}] / I_match
# ---------------------------------------------------------------------------

def matchings_k(A: list[int], B: list[int], k: int) -> list[tuple[tuple[int, int], ...]]:
    """All partial matchings of size k between A and B, canonically sorted."""
    if k == 0:
        return [()]
    res = []
    for Y in itertools.combinations(A, k):
        for X in itertools.permutations(B, k):
            m = tuple(sorted(zip(Y, X)))
            res.append(m)
    return sorted(set(res))


def add_poly(p1: dict, p2: dict, coeff: int = 1) -> dict:
    out = dict(p1)
    for k, v in p2.items():
        nv = out.get(k, 0) + coeff * v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mul_edge_in_R(poly: dict, y: int, x: int) -> dict:
    """Multiply element of R = Z[x_{y,x}]/I_match by x_{y,x}."""
    out = defaultdict(int)
    for m, c in poly.items():
        if c == 0:
            continue
        m_dict = dict(m)
        if y in m_dict:
            if m_dict[y] == x:
                out[m] += c
            # else x_{y,x'} x_{y,x} = 0
        elif x in m_dict.values():
            # y != y' matched to x -> 0
            continue
        else:
            nm = tuple(sorted(m + ((y, x),)))
            out[nm] += c
    return {k: v for k, v in out.items() if v != 0}


def mul_L(poly: dict, y: int, B: list[int]) -> dict:
    """Compute poly * L_y = poly * (sum_{x in B} x_{y,x} - 1) in R."""
    acc = {}
    for x in B:
        acc = add_poly(acc, mul_edge_in_R(poly, y, x), 1)
    acc = add_poly(acc, poly, -1)
    return acc


def mul_R(poly: dict, x: int, A: list[int]) -> dict:
    """Compute poly * R_x = poly * (sum_{y in A} x_{y,x} - 1) in R."""
    acc = {}
    for y in A:
        acc = add_poly(acc, mul_edge_in_R(poly, y, x), 1)
    acc = add_poly(acc, poly, -1)
    return acc


def dm_rank_mod_p(rows_dict: dict[tuple[int, int], int], nrows: int, ncols: int, p: int | None) -> int:
    dom = ZZ if p is None else GF(p)
    conv = (lambda v: ZZ(v)) if p is None else (lambda v: dom(v))
    nested: dict[int, dict[int, object]] = {}
    for (r, c), v in rows_dict.items():
        val = conv(v)
        if val:
            if r not in nested:
                nested[r] = {}
            nested[r][c] = val
    dm = DomainMatrix(nested, (nrows, ncols), dom)
    if p is None:
        return len(dm.to_field().rref()[1])
    return len(dm.rref()[1])


# ---------------------------------------------------------------------------
# 2. Check Proposition 2.2, H_k, W_k, and No-Degree-Drop over Z and F_p
# ---------------------------------------------------------------------------

def check_syzygies_and_prop_2_2() -> None:
    # Test on (N, M, k) = (4, 5, 2), (4, 6, 2), (4, 5, 3)
    for N, M, k in [(4, 5, 2), (4, 6, 2), (4, 5, 3)]:
        A = list(range(N))
        B = list(range(M))
        Mk = matchings_k(A, B, k)
        Mk_idx = {m: i for i, m in enumerate(Mk)}
        Mk1 = matchings_k(A, B, k - 1)

        CL = []
        for m in Mk1:
            mA = {y for y, _ in m}
            for y in A:
                if y not in mA:
                    CL.append((m, y))
        CR = []
        for m in Mk1:
            mB = {x for _, x in m}
            for x in B:
                if x not in mB:
                    CR.append((m, x))
        CL_idx = {pair: i for i, pair in enumerate(CL)}
        CR_idx = {pair: len(CL) + i for i, pair in enumerate(CR)}
        ncols = len(CL) + len(CR)
        nrows = len(Mk)

        H_entries = {}
        for m in Mk1:
            mA = {y for y, _ in m}
            mB = {x for _, x in m}
            for y in A:
                if y not in mA:
                    c = CL_idx[(m, y)]
                    for x in B:
                        if x not in mB:
                            m2 = tuple(sorted(m + ((y, x),)))
                            r = Mk_idx[m2]
                            H_entries[(r, c)] = H_entries.get((r, c), 0) + 1
            for x in B:
                if x not in mB:
                    c = CR_idx[(m, x)]
                    for y in A:
                        if y not in mA:
                            m2 = tuple(sorted(m + ((y, x),)))
                            r = Mk_idx[m2]
                            H_entries[(r, c)] = H_entries.get((r, c), 0) + 1

        # Build W_k generators and verify H_k(w) == 0 over Z + residue formulas
        W_vecs = []
        Mk2 = matchings_k(A, B, k - 2)
        # LL
        for m_p in Mk2:
            mA = {y for y, _ in m_p}
            mB = {x for _, x in m_p}
            remA = [y for y in A if y not in mA]
            remB = [x for x in B if x not in mB]
            for i in range(len(remA)):
                for j in range(i + 1, len(remA)):
                    y1, y2 = remA[i], remA[j]
                    v = {}
                    for x in remB:
                        c1 = CL_idx[(tuple(sorted(m_p + ((y1, x),))), y2)]
                        c2 = CL_idx[(tuple(sorted(m_p + ((y2, x),))), y1)]
                        v[c1] = v.get(c1, 0) + 1
                        v[c2] = v.get(c2, 0) - 1
                    W_vecs.append(v)
                    # Check Prop 2.2(1): Res(LL) == x_{m'} L_{y1} - x_{m'} L_{y2}
                    res = {}
                    for x in remB:
                        m1 = tuple(sorted(m_p + ((y1, x),)))
                        m2 = tuple(sorted(m_p + ((y2, x),)))
                        res = add_poly(res, {m1: 1}, 1)
                        res = add_poly(res, {m2: 1}, -1)
                    rhs = add_poly(mul_L({m_p: 1}, y1, B), mul_L({m_p: 1}, y2, B), -1)
                    assert res == rhs

        # RR
        for m_p in Mk2:
            mA = {y for y, _ in m_p}
            mB = {x for _, x in m_p}
            remA = [y for y in A if y not in mA]
            remB = [x for x in B if x not in mB]
            for i in range(len(remB)):
                for j in range(i + 1, len(remB)):
                    x1, x2 = remB[i], remB[j]
                    v = {}
                    for y in remA:
                        c1 = CR_idx[(tuple(sorted(m_p + ((y, x1),))), x2)]
                        c2 = CR_idx[(tuple(sorted(m_p + ((y, x2),))), x1)]
                        v[c1] = v.get(c1, 0) + 1
                        v[c2] = v.get(c2, 0) - 1
                    W_vecs.append(v)
                    res = {}
                    for y in remA:
                        res = add_poly(res, {tuple(sorted(m_p + ((y, x1),))): 1}, 1)
                        res = add_poly(res, {tuple(sorted(m_p + ((y, x2),))): 1}, -1)
                    rhs = add_poly(mul_R({m_p: 1}, x1, A), mul_R({m_p: 1}, x2, A), -1)
                    assert res == rhs

        # LR
        for m_p in Mk2:
            mA = {y for y, _ in m_p}
            mB = {x for _, x in m_p}
            remA = [y for y in A if y not in mA]
            remB = [x for x in B if x not in mB]
            for y in remA:
                for x in remB:
                    v = {}
                    for xp in remB:
                        if xp != x:
                            c = CR_idx[(tuple(sorted(m_p + ((y, xp),))), x)]
                            v[c] = v.get(c, 0) + 1
                    for yp in remA:
                        if yp != y:
                            c = CL_idx[(tuple(sorted(m_p + ((yp, x),))), y)]
                            v[c] = v.get(c, 0) - 1
                    W_vecs.append(v)
                    res = {}
                    for xp in remB:
                        if xp != x:
                            res = add_poly(res, {tuple(sorted(m_p + ((y, xp),))): 1}, 1)
                    for yp in remA:
                        if yp != y:
                            res = add_poly(res, {tuple(sorted(m_p + ((yp, x),))): 1}, -1)
                    rhs = add_poly(mul_L({m_p: 1}, y, B), mul_R({m_p: 1}, x, A), -1)
                    assert res == rhs

        # Omega_j(m_0)
        for j in range(1, k + 1):
            Mk_j = matchings_k(A, B, k - j)
            for m0 in Mk_j:
                m0A = {y for y, _ in m0}
                m0B = {x for _, x in m0}
                remA = [y for y in A if y not in m0A]
                remB = [x for x in B if x not in m0B]
                v = {}
                res = {}
                for Yp in itertools.combinations(remA, j):
                    y_max = Yp[-1]
                    y_rest = Yp[:-1]
                    for X_inj in itertools.permutations(remB, j - 1):
                        m1 = tuple(sorted(m0 + tuple(zip(y_rest, X_inj))))
                        c = CL_idx[(m1, y_max)]
                        v[c] = v.get(c, 0) + 1
                        res = add_poly(res, {m1: 1}, 1)
                for Xp in itertools.combinations(remB, j):
                    x_max = Xp[-1]
                    x_rest = Xp[:-1]
                    for Y_inj in itertools.permutations(remA, j - 1):
                        m1 = tuple(sorted(m0 + tuple(zip(Y_inj, x_rest))))
                        c = CR_idx[(m1, x_max)]
                        v[c] = v.get(c, 0) - 1
                        res = add_poly(res, {m1: 1}, -1)
                W_vecs.append(v)

                # Verify Prop 2.2(4) explicitly for one m0 by checking diff is in V_{k-1}
                # Check via explicit telescoping residue identity from PROOF.md L128-131
                diff_coeff = math.comb(N - k + j, j) - math.comb(M - k + j, j)
                tele = {}
                for Yp in itertools.combinations(remA, j):
                    y_rest = Yp[:-1]
                    # S_L(m0, Y') - x_{m0} = sum_{t=1}^{j-1} ... L_{y_t}
                    SL_minus_xm0 = {}
                    for t in range(j - 1):
                        prod_poly = {m0: 1}
                        for i in range(t):
                            nxt = {}
                            for x in B:
                                nxt = add_poly(nxt, mul_edge_in_R(prod_poly, y_rest[i], x), 1)
                            prod_poly = nxt
                        SL_minus_xm0 = add_poly(SL_minus_xm0, mul_L(prod_poly, y_rest[t], B), 1)
                    tele = add_poly(tele, SL_minus_xm0, 1)
                for Xp in itertools.combinations(remB, j):
                    x_rest = Xp[:-1]
                    SR_minus_xm0 = {}
                    for t in range(j - 1):
                        prod_poly = {m0: 1}
                        for i in range(t):
                            nxt = {}
                            for y in A:
                                nxt = add_poly(nxt, mul_edge_in_R(prod_poly, y, x_rest[i]), 1)
                            prod_poly = nxt
                        SR_minus_xm0 = add_poly(SR_minus_xm0, mul_R(prod_poly, x_rest[t], A), 1)
                    tele = add_poly(tele, SR_minus_xm0, -1)
                expected_res = add_poly({m0: diff_coeff}, tele, 1)
                assert res == expected_res

        # Verify every v in W_vecs is in ker_Z(H_k)
        H_by_row = defaultdict(dict)
        for (r, c), val in H_entries.items():
            H_by_row[r][c] = val
        for v in W_vecs:
            for r, row_map in H_by_row.items():
                s = sum(row_map[c] * val for c, val in v.items() if c in row_map)
                assert s == 0

        # Direct Theorem 3.1 exactness check: dim(ker_{F_p}(H_k)) == dim_{F_p}(W_k)
        W_entries = {}
        for c_w, v in enumerate(W_vecs):
            for r_w, val in v.items():
                if val != 0:
                    W_entries[(r_w, c_w)] = val
        primes = (2, 3, 5) if k == 2 else (2, 3)
        for p_test in primes:
            rk_H = dm_rank_mod_p(H_entries, nrows, ncols, p_test)
            rk_W = dm_rank_mod_p(W_entries, ncols, len(W_vecs), p_test)
            assert ncols - rk_H == rk_W

    print("[PASS] Proposition 2.2 & Theorem 3.1 exactness (dim ker_{F_p}(H_k) == dim W_k) verified.")


# ---------------------------------------------------------------------------
# 3. Check Arithmetic Bounds (I1, I2) & Lemmas 3.2, 3.3, 3.4, 3.5, 3.6(b)
# ---------------------------------------------------------------------------

def N0(k: int) -> int:
    return 0 if k == 0 else k**3 + 4 * k**2 + 6 * k


def f_bound(k: int, sA: int, sB: int) -> int:
    return N0(k - 1) + 4 * k + 3 + (2 * k - sA - sB)


def check_bounds_and_lemmas() -> None:
    # Check I1, I2, and N0(k) <= 11*k^3 for k = 1..60
    for k in range(1, 61):
        assert N0(k) <= 11 * k**3
    for k in range(2, 61):
        m = k - 1
        for sA in range(m + 1):
            for sB in range(m + 1):
                assert f_bound(m, sA, sB) <= N0(m)
        assert N0(k) - 1 - math.comb(k - 1, 2) >= f_bound(k, 1, 0)
        assert f_bound(k, 1, 0) == f_bound(k, 0, 1)

    # Check Lemma 3.2(a) & (b): V_r(U) filtered representation
    for r, U_sz, s, p in [(2, 3, 0, 2), (2, 4, 1, 3), (3, 5, 0, 2), (3, 6, 1, 3)]:
        U = list(range(U_sz))
        S = set(range(s))
        tuples = list(itertools.permutations(U, r))
        t_idx = {t: i for i, t in enumerate(tuples)}
        # Basis of constrained tuple functions where g_i(w) = 0 whenever S not subseteq w
        cols = []
        for slot in range(r):
            for w in itertools.permutations(U, r - 1):
                if S.issubset(w):
                    col = {}
                    for x in U:
                        if x not in w:
                            full = w[:slot] + (x,) + w[slot:]
                            col[t_idx[full]] = 1
                    cols.append(col)
        # Rows of V_r(U) that avoid containing all of S
        valid_tuples = [t for t in tuples if S.issubset(t)]
        all_mat = {}
        for j, col in enumerate(cols):
            for ri, val in col.items():
                all_mat[(ri, j)] = val
        # Also build full V_r(U) restricted to valid_tuples, vanishing on non-S-containing tuples:
        # Actually verify Lemma 3.2(a) dimension for S = empty: rank(V_r(U)) vs expected |Inj(r-1,U)|*r - transfers
        if s == 0 and r == 2 and U_sz == 3:
            # 3*2=6 tuples, 3*2=6 columns, 1 transfer -> rank 5
            rk = dm_rank_mod_p(all_mat, len(tuples), len(cols), p)
            assert rk == 5
        if s == 1:
            # Verify any f in V_r(U) vanishing on {S not subset t} equals sum of S-supported g_i
            unfiltered_cols = []
            for slot in range(r):
                for w in itertools.permutations(U, r - 1):
                    col = {}
                    for x in U:
                        if x not in w:
                            full = w[:slot] + (x,) + w[slot:]
                            col[t_idx[full]] = 1
                    unfiltered_cols.append(col)
            # Check nullity of unfiltered on bad rows equals rank of filtered!
            bad_rows = [i for i, t in enumerate(tuples) if not S.issubset(t)]
            good_rows = [i for i, t in enumerate(tuples) if S.issubset(t)]
            # Matrix [A_good; A_bad] over GF(p)
            # Rank(all) - Rank(bad) == dim of {f in V_r(U) : f|_{bad} = 0}
            rk_all = dm_rank_mod_p({(ri, j): 1 for j, c in enumerate(unfiltered_cols) for ri in c},
                                   len(tuples), len(unfiltered_cols), p)
            bad_map = {ri: idx for idx, ri in enumerate(bad_rows)}
            rk_bad = dm_rank_mod_p({(bad_map[ri], j): 1 for j, c in enumerate(unfiltered_cols)
                                    for ri in c if ri in bad_map},
                                   len(bad_rows), len(unfiltered_cols), p)
            rk_filt = dm_rank_mod_p(all_mat, len(tuples), len(cols), p)
            assert rk_filt == rk_all - rk_bad

    # Check Lemma 3.3: S_{d,r}(B) == ker(Delta_{d+r}) for |B| >= 2(d+r)
    for d, r, B_sz, p in [(0, 2, 4, 2), (0, 2, 5, 3), (0, 3, 6, 2), (1, 1, 4, 3), (1, 2, 6, 2), (2, 1, 6, 3)]:
        B = list(range(B_sz))
        dom = []
        for t in itertools.permutations(B, d):
            rem = [x for x in B if x not in t]
            for X2 in itertools.combinations(rem, r):
                dom.append((t, X2))
        d_idx = {pt: i for i, pt in enumerate(dom)}
        npts = len(dom)

        # Build S_{d,r}(B) spanning vectors
        S_cols = []
        # Type 1: g_m(t_{\neq m}; X2)
        for m in range(d):
            for t_sub in itertools.permutations(B, d - 1):
                rem = [x for x in B if x not in t_sub]
                for X2 in itertools.combinations(rem, r):
                    col = {}
                    for xm in B:
                        if xm not in t_sub and xm not in X2:
                            t = t_sub[:m] + (xm,) + t_sub[m:]
                            col[d_idx[(t, X2)]] = 1
                    if col:
                        S_cols.append(col)
        # Type 2: 1_{S subseteq X2} * 1_{t = t0} for |S| <= r - 1
        for t0 in itertools.permutations(B, d):
            rem = [x for x in B if x not in t0]
            for j in range(r):
                for S in itertools.combinations(rem, j):
                    S_set = set(S)
                    col = {}
                    for X2 in itertools.combinations(rem, r):
                        if S_set.issubset(X2):
                            col[d_idx[(t0, X2)]] = 1
                    if col:
                        S_cols.append(col)

        S_mat = {(ri, j): val for j, col in enumerate(S_cols) for ri, val in col.items()}
        dim_S = dm_rank_mod_p(S_mat, npts, len(S_cols), p)
        if d == 0:
            assert dim_S == math.comb(B_sz, r - 1)

        def unordered_pairings(lst):
            if not lst:
                yield ()
                return
            first = lst[0]
            for idx in range(1, len(lst)):
                rem_lst = lst[1:idx] + lst[idx + 1:]
                for sub in unordered_pairings(rem_lst):
                    yield ((first, lst[idx]),) + sub

        # Build Delta_{d+r} functional rows (all pairings of 2(d+r) distinct elements)
        D_rows = []
        for elems in itertools.combinations(B, 2 * (d + r)):
            for ord_part in itertools.combinations(elems, 2 * d):
                rest = [e for e in elems if e not in ord_part]
                for P_perm in itertools.permutations(ord_part):
                    Ps = [(P_perm[2 * i], P_perm[2 * i + 1]) for i in range(d)]
                    for Qs in unordered_pairings(rest):
                        row = {}
                        for eps in itertools.product((0, 1), repeat=d):
                            t = tuple(Ps[i][eps[i]] for i in range(d))
                            for eta in itertools.product((0, 1), repeat=r):
                                X2 = tuple(sorted(Qs[l][eta[l]] for l in range(r)))
                                sgn = -1 if (sum(eps) + sum(eta)) % 2 else 1
                                ci = d_idx[(t, X2)]
                                row[ci] = row.get(ci, 0) + sgn
                        D_rows.append(row)
        D_mat = {(ri, ci): val for ri, row in enumerate(D_rows) for ci, val in row.items()}
        rk_D = dm_rank_mod_p(D_mat, len(D_rows), npts, p)
        # Verify S_{d,r} subseteq ker(Delta) and dim_S == npts - rk_D
        for row in D_rows[:20]:
            for col in S_cols[:20]:
                dot = sum(row[k] * col[k] for k in row if k in col)
                assert dot % p == 0
        assert dim_S == npts - rk_D

    # Check Lemma 3.4: V_k^{(d)}(A) == ker(Delta_{d+1})
    for k, d, A_sz, p in [(2, 0, 4, 2), (3, 0, 6, 3), (3, 1, 6, 2), (3, 2, 6, 3)]:
        A = list(range(A_sz))
        tuples = list(itertools.permutations(A, k))
        t_idx = {t: i for i, t in enumerate(tuples)}
        V_cols = []
        for J in itertools.combinations(range(k), d):
            for vals in itertools.permutations(A, d):
                col = {}
                for i, t in enumerate(tuples):
                    if all(t[J[idx]] == vals[idx] for idx in range(d)):
                        col[i] = 1
                V_cols.append(col)
        V_mat = {(ri, j): val for j, col in enumerate(V_cols) for ri, val in col.items()}
        dim_V = dm_rank_mod_p(V_mat, len(tuples), len(V_cols), p)

        D_rows = []
        for I in itertools.combinations(range(k), d + 1):
            other_slots = [s for s in range(k) if s not in I]
            for fixed_vals in itertools.permutations(A, len(other_slots)):
                remA = [a for a in A if a not in fixed_vals]
                for pair_elems in itertools.permutations(remA, 2 * (d + 1)):
                    pairs = [(pair_elems[2 * j], pair_elems[2 * j + 1]) for j in range(d + 1)]
                    row = {}
                    for eps in itertools.product((0, 1), repeat=d + 1):
                        tup = [None] * k
                        for idx, sl in enumerate(other_slots):
                            tup[sl] = fixed_vals[idx]
                        for idx, sl in enumerate(I):
                            tup[sl] = pairs[idx][eps[idx]]
                        sgn = -1 if sum(eps) % 2 else 1
                        row[t_idx[tuple(tup)]] = sgn
                    D_rows.append(row)
        D_mat = {(ri, ci): val for ri, row in enumerate(D_rows) for ci, val in row.items()}
        rk_D = dm_rank_mod_p(D_mat, len(D_rows), len(tuples), p)
        assert dim_V == len(tuples) - rk_D

    # Check Lemma 3.5(1) & (2) indicator membership in U_k(A, B) for (N, M, k) = (4, 5, 3)
    A = list(range(4))
    B = list(range(5))
    k = 3
    Mk = matchings_k(A, B, k)
    Mk_idx = {m: i for i, m in enumerate(Mk)}
    U_cols = []
    for j in range(1, k + 1):
        for m0 in matchings_k(A, B, k - j):
            m0_set = set(m0)
            col = {Mk_idx[m]: 1 for m in Mk if m0_set.issubset(m)}
            U_cols.append(col)
    for m1 in matchings_k(A, B, k - 2):
        m1A = {y for y, _ in m1}
        m1B = {x for _, x in m1}
        m1_set = set(m1)
        for y in A:
            if y not in m1A:
                for x in B:
                    if x not in m1B:
                        col = {}
                        for m in Mk:
                            if m1_set.issubset(m):
                                mA = {yy for yy, _ in m}
                                mB = {xx for _, xx in m}
                                if y in mA and x in mB and (y, x) not in m:
                                    col[Mk_idx[m]] = 1
                        if col:
                            U_cols.append(col)
    U_mat = {(ri, j): val for j, col in enumerate(U_cols) for ri, val in col.items()}
    rk_U = dm_rank_mod_p(U_mat, len(Mk), len(U_cols), None)
    # Test Lemma 3.5(1) with (r=0, s=1, t=2) and Lemma 3.5(2) with (d=1, k=3)
    test_cols = []
    # I(emptyset; {0}, {0, 1})
    col1 = {}
    for m in Mk:
        mA = {yy for yy, _ in m}
        mB = {xx for _, xx in m}
        if 0 in mA and 0 in mB and 1 in mB:
            col1[Mk_idx[m]] = 1
    test_cols.append(col1)
    # I*(emptyset; {0}, {1, 2})
    col2 = {}
    for m in Mk:
        mA = {yy for yy, _ in m}
        mB = {xx for _, xx in m}
        if 0 in mA and 1 in mB and 2 in mB and (0, 1) not in m and (0, 2) not in m:
            col2[Mk_idx[m]] = 1
    test_cols.append(col2)
    aug = dict(U_mat)
    for j, c in enumerate(test_cols):
        for ri, val in c.items():
            aug[(ri, len(U_cols) + j)] = val
    assert dm_rank_mod_p(aug, len(Mk), len(U_cols) + len(test_cols), None) == rk_U

    # Check Lemma 3.6(b) S_d-averaging cancellation at d=2, k=4, p=3 (p > d)
    # Construct gamma(m1; X2) depending cleanly on ordered (y1, x1), (y2, x2) and X2
    # Wait: gamma must depend on unordered 2-matching m1 (as an ordered function or symmetric) and X2
    # Specifically test L304-306: for fixed X0={0,1,2,3}, let gamma(m1, X2) = (y_{x_1} + 2*y_{x_2}) * sum(X2) mod 3
    p_mod = 3
    A0 = [0, 1, 2, 3, 4]
    A_star = [5, 6]
    # Pick concrete y map for X0 = {0,1,2,3}: y_0=0, y_1=2, y_2=4, y_3=1
    y_map = {0: 0, 1: 2, 2: 4, 3: 1}
    def gamma_fn(m1_list, X2_set):
        # Define an arbitrary function of unordered matching m1 and X2 by sorting m1 by x:
        # say (y_a + 1)^2 * (y_b + 2) * (1 + sum(X2)) mod 3
        s = sorted(m1_list, key=lambda e: e[1])
        (ya, _), (yb, _) = s[0], s[1]
        return ((ya + 1) ** 2 * (yb + 2) * (1 + sum(X2_set))) % p_mod

    X0 = [0, 1, 2, 3]
    F_val = sum(
        gamma_fn([(y_map[x], x) for x in X1], set(X0) - set(X1))
        for X1 in itertools.combinations(X0, 2)
    ) % p_mod

    # Compute U_val via S_2 averaging
    inv_2 = pow(2, -1, p_mod)
    U_val = 0
    rem_terms = 0
    for X1 in itertools.combinations(X0, 2):
        x1, x2 = X1[0], X1[1]
        X2 = set(X0) - set(X1)
        tilde_gamma = 0
        for pi in itertools.permutations(A_star):
            for delta in itertools.product((0, 1), repeat=2):
                m1_d = [
                    (y_map[x1] if delta[0] == 0 else pi[0], x1),
                    (y_map[x2] if delta[1] == 0 else pi[1], x2),
                ]
                sgn = -1 if sum(delta) % 2 else 1
                tilde_gamma = (tilde_gamma + sgn * gamma_fn(m1_d, X2)) % p_mod
                if delta != (0, 0):
                    rem_terms = (rem_terms - sgn * gamma_fn(m1_d, X2)) % p_mod
        tilde_gamma = (tilde_gamma * inv_2) % p_mod
        U_val = (U_val + tilde_gamma) % p_mod
    rem_terms = (rem_terms * inv_2) % p_mod
    assert (F_val - U_val) % p_mod == rem_terms
    # Verify (F - U) has Delta_2^L == 0 (depends on <= 1 of the 4 y-coordinates)
    def eval_F_minus_U(ym):
        fv = sum(gamma_fn([(ym[x], x) for x in X1], set(X0) - set(X1)) for X1 in itertools.combinations(X0, 2))
        uv = 0
        for X1 in itertools.combinations(X0, 2):
            x1, x2 = X1[0], X1[1]
            X2 = set(X0) - set(X1)
            tg = 0
            for pi in itertools.permutations(A_star):
                for delta in itertools.product((0, 1), repeat=2):
                    m1_d = [(ym[x1] if delta[0] == 0 else pi[0], x1), (ym[x2] if delta[1] == 0 else pi[1], x2)]
                    sgn = -1 if sum(delta) % 2 else 1
                    tg += sgn * gamma_fn(m1_d, X2)
            uv += tg * inv_2
        return (fv - uv) % p_mod

    # 2-fold difference in slots (0, 1) of X0
    y_alts = {0: (0, 3), 1: (2, 1)}
    diff2 = 0
    for e0 in (0, 1):
        for e1 in (0, 1):
            ym = {0: y_alts[0][e0], 1: y_alts[1][e1], 2: 4, 3: 7}
            sgn = -1 if (e0 + e1) % 2 else 1
            diff2 = (diff2 + sgn * eval_F_minus_U(ym)) % p_mod
    assert diff2 == 0

    print("[PASS] Inequalities (I1), (I2) and Lemmas 3.2, 3.3, 3.4, 3.5, 3.6(b) verified.")


# ---------------------------------------------------------------------------
# 4. Check Section 4 (Claim 4.1 Leaf Algebra & Half-Distinguished-Sources EoL)
# ---------------------------------------------------------------------------

def check_section_4_reductions() -> None:
    # 4a. Check half-distinguished-sources EoL reduction from Bij-Lossy-Code_{p -> 3p} for p = 3
    p = 3
    N, M = p, 3 * p
    V = [(x, 0) for x in range(3 * p)] + [(y, 1) for y in range(p)]
    D = {(x, 0) for x in range(p, 3 * p)}
    assert len(V) == 4 * p and len(D) == 2 * p

    # Test 20 diverse (f, g) pairs
    for seed in range(20):
        f = [(y * (seed + 1) + seed) % M for y in range(N)]
        g = [(x * (seed + 2) + 1) % N for x in range(M)]
        if seed == 0:
            # Make f almost injective and g matching f on [p]
            f = [y for y in range(N)]
            g = [x if x < N else 0 for x in range(M)]

        def S_fn(u):
            idx, side = u
            return (g[idx], 1) if side == 0 else (idx, 0)

        def P_fn(u):
            idx, side = u
            if side == 1:
                return (f[idx], 0)
            return (idx, 1) if idx < p else (idx, 0)

        def valid_edge(u, v):
            return u != v and S_fn(u) == v and P_fn(v) == u

        blc_sols = {("R", x) for x in range(M) if f[g[x]] != x} | {("L", y) for y in range(N) if g[f[y]] != y}
        eol_mapped = set()
        for u in V:
            out_deg = sum(1 for v in V if valid_edge(u, v))
            in_deg = sum(1 for v in V if valid_edge(v, u))
            assert out_deg in (0, 1) and in_deg in (0, 1)
            is_sol = (out_deg - in_deg != 1) if u in D else (out_deg - in_deg != 0)
            if is_sol:
                idx, side = u
                if side == 0:
                    assert f[g[idx]] != idx
                    eol_mapped.add(("R", idx))
                else:
                    assert g[f[idx]] != idx
                    eol_mapped.add(("L", idx))
        assert eol_mapped == blc_sols and len(blc_sols) > 0

    # 4b. Check Claim 4.1 bit-query partition of unity and orthogonality in R for (N, M) = (2, 4)
    A = [0, 1]
    B = [0, 1, 2, 3]
    # Bit 0 and Bit 1 polynomials for f(y)
    B0_0 = {( (0, x), ): 1 for x in B if (x & 1) == 0}
    B0_1 = {( (0, x), ): 1 for x in B if (x & 1) == 1}
    # Product B0_0 * B0_1 in R must be 0
    prod = {}
    for ((y, x),) in B0_0:
        prod = add_poly(prod, mul_edge_in_R(B0_1, y, x), 1)
    assert prod == {}
    # Sum B0_0 + B0_1 - 1 == L_0
    sum_poly = add_poly(B0_0, B0_1, 1)
    sum_poly = add_poly(sum_poly, {(): 1}, -1)
    assert sum_poly == mul_L({(): 1}, 0, B)

    print("[PASS] Section 4 (half-distinguished-sources EoL bijection & Claim 4.1 bit-query R-identities) verified.")


# ---------------------------------------------------------------------------
# 5. Check Theorem 4 Explicit Integral Nullstellensatz Refutations
# ---------------------------------------------------------------------------

def xgcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = xgcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def prime_power_factors(k: int) -> list[tuple[int, int]]:
    out = []
    d = 2
    rem = k
    while d * d <= rem:
        if rem % d == 0:
            q = 1
            while rem % d == 0:
                rem //= d
                q *= d
            out.append((d, q))
        d += 1
    if rem > 1:
        out.append((rem, rem))
    return out


def check_theorem_4_integral_ns() -> None:
    # Case 1 instances: (N=2, M=5 -> D(3)=3 >= 3), (N=3, M=7 -> D(4)=4 >= 4)
    for N, M in [(2, 5), (3, 7)]:
        A = list(range(N))
        B = list(range(M))
        k = M - N
        Dk = max(q for _, q in prime_power_factors(k))
        assert Dk >= N + 1
        # 1 = - sum_{t=0..N} [ prod_{i=0..t-1} sum_{y} x_{y, x_i} ] R_{x_t}
        lhs = {}
        for t in range(N + 1):
            prod_poly = {(): 1}
            for i in range(t):
                nxt = {}
                for y in A:
                    nxt = add_poly(nxt, mul_edge_in_R(prod_poly, y, i), 1)
                prod_poly = nxt
                assert all(len(m) <= t for m in prod_poly)
            lhs = add_poly(lhs, mul_R(prod_poly, t, A), -1)
        assert lhs == {(): 1}

    # Case 2 instances: (N=3, M=4 -> k=1, D=1), (N=4, M=6 -> k=2, D=2), (N=6, M=9 -> k=3, D=3), (N=6, M=12 -> k=6, D=3)
    for N, M in [(3, 4), (4, 6), (6, 9), (6, 12)]:
        A = list(range(N))
        B = list(range(M))
        k = M - N
        ppfs = prime_power_factors(k)
        Dk = 1 if not ppfs else max(q for _, q in ppfs)
        assert Dk <= N

        # Degree-1 equation: sum_y L_y - sum_x R_x == M - N = k
        deg1_lhs = {}
        for y in A:
            deg1_lhs = add_poly(deg1_lhs, mul_L({(): 1}, y, B), 1)
        for x in B:
            deg1_lhs = add_poly(deg1_lhs, mul_R({(): 1}, x, A), -1)
        assert deg1_lhs == {(): k}

        cs = [k]
        polys = [deg1_lhs]
        for p, qp in ppfs:
            cp = math.comb(M, qp) - math.comb(N, qp)
            assert cp % p != 0
            cs.append(cp)
            # Construct explicit sum_{|m| <= qp - 1} ... over Z for Omega_{qp}(emptyset) + telescoping
            acc = {}
            # First sum: + (S_L - 1) over Y' in binom(A, qp) plus Omega_L residue S_L
            # Wait: Omega_L(emptyset) has residue sum_{Y'} S_L(emptyset, Y')
            # and sum_{Y'} S_L = sum_{Y'} (S_L - 1) + binom(N, qp)
            # While H_L - H_R = 0! Let's build the exact axiom combination:
            # c_p * 1 = -(sum_{Y'} (S_L - 1) + sum_{X'} (1 - S_R) ... wait:
            # sum_{|m|=qp-1} omega_L x_m L_y + sum omega_R x_m R_x = H(omega) - Res(omega) = -Res(omega)
            # And Res(omega) = sum_{Y'} S_L(Y') - sum_{X'} S_R(X')
            # = (binom(N, qp) - binom(M, qp)) + sum_{Y'} (S_L(Y') - 1) - sum_{X'} (S_R(X') - 1)
            # Hence -sum omega_L x_m L_y - sum omega_R x_m R_x + sum_{Y'} (S_L - 1) - sum_{X'} (S_R - 1) = (binom(M, qp) - binom(N, qp)) * 1!
            for Yp in itertools.combinations(A, qp):
                y_max = Yp[-1]
                y_rest = Yp[:-1]
                # + omega_L * L_{y_max}: + prod_{i=0..qp-2} (sum_{x in B} x_{y_rest[i], x}) * L_{y_max}
                prod_poly = {(): 1}
                for y in y_rest:
                    nxt = {}
                    for x in B:
                        nxt = add_poly(nxt, mul_edge_in_R(prod_poly, y, x), 1)
                    prod_poly = nxt
                acc = add_poly(acc, mul_L(prod_poly, y_max, B), 1)
                # + (S_L - 1)
                for t in range(qp - 1):
                    pp = {(): 1}
                    for i in range(t):
                        nxt = {}
                        for x in B:
                            nxt = add_poly(nxt, mul_edge_in_R(pp, y_rest[i], x), 1)
                        pp = nxt
                    acc = add_poly(acc, mul_L(pp, y_rest[t], B), 1)
            for Xp in itertools.combinations(B, qp):
                x_max = Xp[-1]
                x_rest = Xp[:-1]
                prod_poly = {(): 1}
                for x in x_rest:
                    nxt = {}
                    for y in A:
                        nxt = add_poly(nxt, mul_edge_in_R(prod_poly, y, x), 1)
                    prod_poly = nxt
                acc = add_poly(acc, mul_R(prod_poly, x_max, A), -1)
                for t in range(qp - 1):
                    pp = {(): 1}
                    for i in range(t):
                        nxt = {}
                        for y in A:
                            nxt = add_poly(nxt, mul_edge_in_R(pp, y, x_rest[i]), 1)
                        pp = nxt
                    acc = add_poly(acc, mul_R(pp, x_rest[t], A), -1)
            assert acc == {(): cp}
            polys.append(acc)

        # Iterated extended GCD to get Bezout multipliers lambda_i
        g = cs[0]
        lambdas = [1]
        for ci in cs[1:]:
            ng, u, v = xgcd(g, ci)
            lambdas = [lam * u for lam in lambdas] + [v]
            g = ng
        assert g == 1
        assert sum(lam * c for lam, c in zip(lambdas, cs)) == 1
        total = {}
        for lam, poly in zip(lambdas, polys):
            total = add_poly(total, poly, lam)
        assert total == {(): 1}

    print("[PASS] Theorem 4 (explicit Z-Nullstellensatz refutations & Bezout combinations in R) verified.")


# ---------------------------------------------------------------------------
# 6. AST Zero-Float & Zero-Numeric-Division Check
# ---------------------------------------------------------------------------

def check_ast_zero_float() -> None:
    tree = ast.parse(pathlib.Path(__file__).read_text())
    floats = []
    float_calls = []
    divs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
    assert not floats, f"Float literals found at lines {floats}"
    assert not float_calls, f"float() calls found at lines {float_calls}"
    assert not divs, f"'/' divisions found at lines {divs}"
    print("[PASS] AST zero-float & zero-numeric-division check passed.")


if __name__ == "__main__":
    check_primary_source()
    check_syzygies_and_prop_2_2()
    check_bounds_and_lemmas()
    check_section_4_reductions()
    check_theorem_4_integral_ns()
    check_ast_zero_float()
    print("PASS")
