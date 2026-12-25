# Gate 1 Independent Verification: `loding-fsttcs2009.2328-fo2-data-between`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Date:** 2026-12-23
- **Primary Source:** *LIPIcs* FSTTCS 2009, Vol. 4, pp. 311–322 (`scratch/src_loding09/paper.pdf`, 12 pp.), `doi:10.4230/LIPIcs.FSTTCS.2009.2328`, C. Löding & K. Wong, *On Nondeterministic Unranked Tree Automata with Sibling Constraints* (`Creative Commons Attribution-NonCommercial-No Derivative Works 3.0 License` on PDF p. 12).

## 1. File & Hygiene Checks
- `targets/loding-fsttcs2009.2328-fo2-data-between/TARGET.md`, `PROOF.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*fsttcs2009.2328*`.

## 2. Verbatim Primary Source Alignment
Verified against `LIPIcs.FSTTCS.2009.2328.pdf` (`page_text`, pp. 1, 10–12):
- **Data words & `FO^2(~, <, S)` (pp. 320–321):** finite sequences of `(a_i, d_i) in Sigma x N_+` with `Sigma = {a, b}`, signature `{a, b, <, S, ~}` (plus `=`).
- **Open question (printed p. 321 / PDF p. 11, §5):** *"between every two $a$-positions carrying the same data value there exists a $b$-position ... $\forall x \forall y. [x < y \land a(x) \land a(y) \land \neg(\exists z. x < z < y \land b(z)) \to x \not\sim y]$. To the best of our knowledge, it is still an open question whether this language can be expressed in $\mathrm{FO}^2(\sim, <, S)$ (see [16])."* Verbatim match.

## 3. Hand Audit of `PROOF.md`
- **Construction (`A_n, B_n`):** `d_r = 2^r`, `C_r = 2^{r+2}`, `f = 2 d_n + 1`, `K = C_n + 4`, `u = (b, 1) F (a, 2) F` (`|u| = 2f + 2 = 2^{n+2} + 4`). `A_n = u^{2K+1} (b, 1) in L` and `B_n = u^K ((b, 1) F (a, 2) F (a, 2) F) u^K (b, 1) not in L`. Consecutive special positions differ by `f + 1 = 2 d_n + 2 > 2 d_n`; `C_r - C_{r-1} = 2^{r+1} >= 4`; `C_{r-1} + 3 <= C_n - 1 < K`. Sound.
- **Zones & Local Types:** `L_r, R_r, I_r` disjoint, `L_r(A_n) ~= L_r(B_n)` and `R_r(A_n) ~= R_r(B_n)` since `C_r <= C_n < K`. Observation (1) (`p != p' => (p ~ p' <=> loc_r(p) = loc_r(p') in {(b,0),(a_2,0)})`), Observation (2) (every `loc_r` type realized in `[s_b(U*) - d_r, s_b(U*) + |u| - 1]` for any buffered copy `U*`), and Observation (3) (downward closure `r -> r - 1`) all hold identically. Sound.
- **2-Pebble EF Game (`Round 1` + Inductive Step `r -> r - 1`):**
  - `Inv_0^{(2)}` (`d_0 = 1`) preserves `a, b, =, <, ~, S`.
  - Round 1 achieves `Inv_{n-1}^{(1)}` (all positions in `L_{n-1}, R_{n-1}, I_{n-1}`, using copy `C_{n-1} + 2 < K`).
  - Case 1 (`q'_2 = q_1`): trivial downward closure.
  - Case 2 (`0 < |q'_2 - q_1| <= d_{r-1}`): `p'_2 = p_1 + delta` stays in bounds; `2 d_{r-1} = d_r` preserves `loc_{r-1}`; `d_{r-1} < |u| <= (C_r - C_{r-1})|u|` preserves `pos_L^{(r-1)}, pos_R^{(r-1)}`; `0 < |delta| < f + 1` ensures `p'_2 !~ p_1` and `q'_2 !~ q_1`.
  - Case 3 (`|q'_2 - q_1| > d_{r-1}`, WLOG `q'_2 > q_1`): Subcases 3a (`q'_2 in L_{r-1}`), 3b (`q'_2 in R_{r-1}`), 3c (`q'_2 in I_{r-1}, q_1 in R_r`), and 3d (`q'_2 in I_{r-1}, q_1 not in R_r`, anchoring `U*` at copy `C_{r-1} + 2` from the right so `C_{r-1} + 3 <= C_n - 1 < K`, `p'_2 in I_{r-1}(A_n)`, and `p'_2 - p_1 >= 2|u| - d_{r-1} > d_{r-1}`), plus symmetric `q'_2 < q_1` anchoring from the left, all preserve `Inv_{r-1}^{(2)}`.
  - Note: after Round 1 (`r = n - 1`) and `n - 1` inductive steps, Duplicator holds `Inv_0^{(2)}` after Round `n`, winning the `n`-round 2-pebble EF game for every `n >= 1`. Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_loding09.py`, zero floats, written and run before reading `verify.py`):**
  ```
  EF_OK n=1 |A|=301 |B|=307 in_L=(T,F) round1_all=OK step_checks=9728
  EF_OK n=2 |A|=821 |B|=831 in_L=(T,F) round1_all=OK step_checks=1934
  EF_OK n=3 |A|=2629 |B|=2647 in_L=(T,F) round1_all=OK step_checks=3060
  ALL_CLEANROOM_CHECKS_PASSED
  CLEANROOM_EXIT=0
  ```
  (Note: initial run hit two minor typos in the clean-room test harness: `len(B) == (2K+1)u_len + f + 2` and `pos_L(u_len, r, q1)`; fixed and re-verified exit `0`.)
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/loding-fsttcs2009.2328-fo2-data-between/verify.py`):**
  ```
  lines=390 imports=['ast', 'os'] floats=0 divs=0 fdivs=1
  EF_CHECK_OK n=1: |A|=301 |B|=307 anchor_pairs_checked=72
  EF_CHECK_OK n=2: |A|=821 |B|=831 anchor_pairs_checked=148
  EF_CHECK_OK n=3: |A|=2629 |B|=2647 anchor_pairs_checked=224
  FO2_SANITY_FORMULAS_OK: agree on all FO^2 tests, differ on FO^3 property L
  AST_AUDIT: {'floats': [], 'float_ids': [], 'divs': [], 'fdivs': 1}
  ALL_CHECKS_PASSED
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Gate 2 pending with `watch-3` (`#835`): scan OpenAlex `W1498432341` (12 citers), `BMSSD JACM 2011` (`hal-00645452v1`), `LMCS 9(2:1)2013`, `Segoufin CSL 2006 [16]`, and post-2009 data-word `FO^2(~, <, S)` papers for any prior proof of inexpressibility of this block-distinct language.
