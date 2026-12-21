# `check-1` Report — `targets/kulkarni-1509.06361-subgraph-iso-davg/`

- **Verdict:** **PASS** (1 tiny non-blocking nit in `verify.py` L364: `w * nu1_cnt` overcounts `w - st` as `w`, making `exact_max_advantage` a sound upper bound rather than exact equality on `st > 0` branches; proof itself is 100% airtight).
- **Date:** `2026-12-21`
- **Primary sources checked:**
  - `tools/.arxiv_cache/eprint/1509.06361/file.tex` (L578, L878–886) and `tools/.arxiv_cache/abs/1509.06361.html` (`v1`: `2015-09-21`, `v2`: `2015-09-22`, `Comments: 16 pages, 2 figures`).
  - `tools/.arxiv_cache/eprint/2612.06110/three-halves-revised.tex` (L289–344, Sun & Wang Lemmas 5 & 6) — attribution matches verbatim.

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

1. **Verbatim quote match:** `file.tex` L878–886 matches `TARGET.md` L19–20 and `PROOF.md` L7–10 verbatim (including literal typo `d_{avg}^H)` disclosed). Turán boundary remark matches `file.tex` L578 verbatim.
2. **Strict `CHARTER.md` L15 compliance:** **PASS.** Completely settles Question 1(b) with explicit universal constants for all $n \ge 2$ and all non-empty $n$-vertex simple graphs $H$: $R_{1/3}(f_H) \ge R_{1/3}^{\mathrm{exp}}(f_H) > \frac{7}{6144}\frac{n^2}{d_{\mathrm{avg}}(H)+1}$ (giving $> \frac{7}{12288}\frac{n^2}{d_{\mathrm{avg}}(H)}$ for $d_{\mathrm{avg}}(H) \ge 1$ and optimal $> \frac{1}{192}n^2 = \Omega(\binom{n}{2})$ for $0 < d_{\mathrm{avg}}(H) < 1$), plus Theorem 1 ($> \frac{1}{48}\alpha_H^2$) and Corollary 3 (bounded-error Gröger $> \frac{7}{12288}n^{3/2}$ and $D_{3/4}$ quantile sharpening). Questions 1(a), 1(c), and 2 are cleanly disclosed as non-claims (parked in sibling target).

## 2. Manual Line-by-Line Proof Audit (`PROOF.md`)

- **Lemma 1 (Minterm & Minimal 0-Certificate):** Coupling `P` vs `P \ {e}` with same tape `R` gives `Pr[queries e on P] >= 2/3 - 1/3 = 1/3`; linearity of expectation gives `E_R[q(A_R, P)] >= |P|/3` directly in `R_{1/3}^{exp}`. Duality yields part (2). Airtight.
- **Lemma 2 (Swap Bound on `R_{1/3}^{exp}`):** `s - D - 1 >= 1` case: deterministic `ux` depending only on `(Q, u)`, `>= s - D - 1` good `v`, independence of `R` from `(Q, u, v)` yields `Pr[E_diff] >= k(s-D-1)/(3s(s-1))`. Exact symmetry `(Q, Q', R) =^d (Q', Q, R)` yields `Pr[E_{0->1}] >= k(s-D-1)/(6s(s-1))`. Conditional on `(Q, R)`, unordered `{u, v}` is uniform over `C(S, 2)` and each absent `yz` turns into an edge for at most `deg_Q(y) + deg_Q(z) <= 2D` pairs. Union bound + `E_{Q,R}[q(A_R, Q)] <= T` gives `k(s-D-1) <= 24DT`. Airtight.
- **Lemma 3 (`OR_a o AND_w`):** Coupled `nu_0, nu_1` (single `0` per row vs flipping uniform `(i*, c_{i*})`). Conditional on `Y_0^{(-i)}`, along the all-`1` path in row `i` (`j_1, ..., j_r`, `0 <= r <= w`), `E[Z_i | Y_0^{(-i)}] = r/w` and `E[Q_i | Y_0^{(-i)}] >= ((w-r)r + r(r+1)/2)/w = r(2w-r+1)/(2w) >= ((w+1)/2)(r/w)`. Summing over `i` and averaging over `R` yields `R_{1/3}^{exp} >= a(w+1)/6 > aw/6`. Airtight.
- **Theorem 1 (`> alpha_H^2 / 48`):** Split restriction `P_H` (`|D|=nu-1, |S|=alpha+1`): `P_H(empty)=0` (bijection maps `S` to an `(alpha+1)`-IS of `H`), `P_H(K_{1,r_0})=1`.
  - Case 1 (`r_0 <= 7 alpha / 8`): `deg_Z(v) >= alpha/8 + 1`, `|Z| > alpha^2/16`, Lemma 1(2) gives `> alpha^2/48`.
  - Case 2 (`r_0 > 7 alpha / 8, nu >= n/8`): `|E(H)| > (7/64) alpha n > (7/64) alpha^2`, Lemma 1(1) gives `> (7/192) alpha^2 > alpha^2/48`.
  - Case 3 (`r_0 > 7 alpha / 8, nu < n/8`): `n >= 9, alpha >= 8, deg_H(c) > 49n/64`. `a = floor((alpha+1)/2), b = ceil((alpha+1)/2)`, `alpha/2 <= a <= (alpha+1)/2`, `a-1 < alpha/2`. Step 3.1: every `v in B'` has deg `<= |D| + |A'| < 36n/64 < 49n/64`, so `phi(C) subseteq D U A'` and `B' subseteq phi(I)`. Step 3.2: `w* = r_0 - (a-1)` satisfies `3 alpha / 8 < w* <= b`; both sufficiency and involution-swapping necessity (`phi' = sigma o phi` fixing `u_0` and `B'`) verified exact. Step 3.3: fixing `b - w*` columns to `0` yields `OR_a o AND_{w*}`, Lemma 3 gives `> aw*/6 > alpha^2/32 > alpha^2/48`. Airtight.
- **Theorem 2 (`> (7/6144) n^2 / (d+1)`):**
  - Case B1 (`alpha >= n/2`): `> n^2/192 > (7/6144) n^2/(d+1)`.
  - Case B2 (`alpha < n/2, d >= n/16`): `|E(H)| >= n^2/32`, `|E|/3 >= n^2/96 > (7/6144) n^2/(d+1)`.
  - Case B3 (`alpha < n/2, d < n/16`): `d > 1` (since `|E| >= n - alpha > n/2`), hence `n >= 17`; `D = floor(4d)` satisfies `4 <= D <= 4d < n/4` and `D+1 > 4d`; Markov gives `|V_high| < n/4`, `s > 3n/4`, `g_S(empty)=0`, `g_S(H[S])=1`; minterm `P_0 subseteq H[S]` has `Delta(P_0) <= D`, `|I_0| <= alpha < n/2`, `k = s - |I_0| > n/4`, `s - D - 1 > 7n/16`; Lemma 2 gives `> 7n^2/(6144 d) > 7n^2/(6144(d+1))`. Both `d >= 1` and `0 < d < 1` consequences exact. Airtight.
- **Corollary 3:** Both `(1)` bounded-error Gröger (`> (7/12288) n^{3/2}`) and `(2)` `D_{3/4}` quantile bound verified exact (noting `alpha < n/2` and `D_{3/4} < n/4` imply `n >= 5` and `D_{3/4} >= 1`, so `s - D_{3/4} - 1 >= n/4 > 0`). Airtight.

## 3. Independent Clean-Room Verification (before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_kulkarni.py` (exact `int`/`Fraction`, zero floats, zero `/`).
- Run: `.venv/bin/python -B -W error -u .../clean_check_kulkarni.py` -> **exit `0`**, `CLEAN-ROOM KULKARNI-1509.06361 CHECK: PASS`:
  - `CHECK 1`: ALL Thm 1, Thm 2, and Cor 3(1) exact inequalities hold for ALL valid tuples across `n = 2..100`.
  - `CHECK 2`: Lemma 3 single-row inequality exact for `1 <= w <= 50, 0 <= r <= w`; exact DP `max_D (Pr[hit] - (2/(a(w+1))) E[Q]) = 0 <= 0` for `(a,w) in {(1,1),(1,2),(2,2),(2,3),(3,2)}` at full depth `a*w`.
  - `CHECK 3`: Concrete `K_{2,4}` unsplit refutation (`K_{2,3}` embeds `K_{2,4}`), `K_{1,8}` Case 3 (`102` tests incl. all-deg-4, single-deg-5, 100 random), and Case B3 `H = 8 K_2 U K_3` (`n=19, alpha=9, D<=4`) exact `good >= s-D-1` & `hit <= 2D`.

## 4. Author `verify.py` Audit & Execution (after clean-room PASS)

- Full read of `targets/kulkarni-1509.06361-subgraph-iso-davg/verify.py` (530 lines): clean, faithful, non-tautological.
  - **Tiny non-blocking nit (`verify.py` L364):** `exact_max_advantage` computes `nu1_cnt` missing the factor `(w - st)` for `idx` and multiplies by `w` instead (`w >= w - st`), so it computes a sound upper bound on the true leaf gain rather than exact DP equality on branches with `st > 0`; asserting `<= 2*depth/(a*(w+1))` remains completely sound and passes all 29 configs.
- External AST check: `floats: [] divs_pows: [] imports: ['from fractions import Fraction', 'from itertools import combinations, permutations']`.
- Run: `.venv/bin/python -B -W error -u targets/kulkarni-1509.06361-subgraph-iso-davg/verify.py` -> **exit `0`**:
  - `Suite 1 PASS: audited 8400 Case-3 tuples and 14599 Case-B3 (n, e) pairs across n <= 120.`
  - `Suite 2 PASS: verified K_{2,4} refutation, K_{1,8} exhaustive mu_0/mu_1 (625/625 NO, 125/125 YES), n=17 adjacent & independent-C exact w*=7 thresholds, and C_6 Case-1 certificates.`
  - `Suite 3 PASS: verified single-row conditioning (w <= 50) and exact DP optimal advantages across 29 (a, w, M) configs.`
  - `Suite 4 PASS: verified H8 (alpha=3, s=7, D=3, minterm k=7), exact Swap-Bound good/hitting counts, and C_5 orbit swap symmetry.`
  - `PASS`
