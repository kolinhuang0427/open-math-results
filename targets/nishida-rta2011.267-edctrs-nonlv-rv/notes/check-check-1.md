# Gate 1 Independent Verification — `nishida-rta2011.267-edctrs-nonlv-rv`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Target:** `targets/nishida-rta2011.267-edctrs-nonlv-rv/` (`TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`)
- **Primary sources verified:**
  - `scratch/RTA.2011.267.pdf` (16 pp., VoR PDF fetched from Dagstuhl), Naoki Nishida, Masahiko Sakai, & Toshiki Sakabe, *Soundness of Unravelings for Deterministic Conditional Term Rewriting Systems via Ultra-Properties Related to Linearity*, *RTA 2011*, *LIPIcs* **10**:267–282, `doi:10.4230/LIPIcs.RTA.2011.267`, p. 1 `licensed under Creative Commons License NC-ND` (`CC-BY-NC-ND 3.0`), Cor. 4.6 (p. 277) verbatim, Lemma 3.7–3.8, Def. 4.2, Lemmas 4.1–4.4, Thm. 4.5, Lemma 4.16, Thm. 4.19.
  - `scratch/h18/1206/1206.5694v1.tex` (*LMCS* **8**(3:4), `doi:10.2168/LMCS-8(3:4)2012`), ll. 1290–1415 (`lem:LL-soundness`, `th:LL-soundness`, and verbatim `non-LV or non-RV` open question at ll. 1395–1399).

## 1. Local Dedup & Non-Overlap
- Local dedup clean (existing `targets/nishida-1206.5694-unravel-converse` covers the separate normal-CTRS `U_N` vs `U` / `R'_3` question).

## 2. Independent Hand Audit of `PROOF.md`
- **§2 Preimage simulation relation `▷`:** Purely positive inductive definition via `(R1)`, `(R2)`, `(R3)`.
- **§3 Lemmas 1–5:**
  - Left monotonicity (Lemma 1), reflection on `T(F, V)` (Lemma 2), linear matching (Lemma 3, incl. `p = x ∈ V` with `U`-rooted `xσ` and `m = 0`), substitution lifting (Lemma 4), and single-step forward simulation (Lemma 5, lexicographic induction on `(d, |v|)`, Subcases B1/B2 including `l ∈ V`, `r ∈ V`, `t_i ∈ V`, `k = 0`, `i < k`, `i = k`, pairwise disjointness of `Var(t_i), X_i, EVar(ρ_0)`, and single-step `lτ ->_R rτ`) are all completely airtight.
- **§4 Theorems 1–2 & Corollary 3:**
  - Theorem 1 (`3-eDCTRS`): unconditional soundness without `non-LV` or `non-collapsing`.
  - Theorem 2 (`4-eDCTRS`, EV-basic): replacing maximal `U`-rooted subterms of `zσ_j` (`z ∈ EVar(ρ_j)`) with fresh variables `w` preserves all `B_ℓ`-matches (since rule LHSs are linear and have no non-root `U`-symbols) and leaves `v'_n ≡ t` (since `t ∈ T(F, V)` has no `U`-symbols). Completely airtight.
  - Corollary 3 (Ohlebusch's `U`): transfers cleanly via *RTA 2011* Lemma 3.8 + Thm. 4.19.

## 3. Clean-Room & Finder Verification
- **Clean-room verifier** (`scratch/check_nishida11.py`, zero-float, run with `.venv/bin/python -B -W error -u`): exit `0`
  - `SOUND_OK lv_col_3 pairs=9`
  - `SOUND_OK lv_col_2cond pairs=11`
  - `SOUND_OK lv_col_4_ev pairs=3`
  - `ALL_CLEANROOM_OK`
- **Finder verifier** (`targets/nishida-rta2011.267-edctrs-nonlv-rv/verify.py`, proof-carrying `▷` witness checker, read in full, 538 lines):
  - AST audit: `lines=538 imports=['ast', 'collections', 'itertools', 'os'] floats=[] float_calls=[] divs=[] fdivs=0`, `AST_CLEAN`
  - Run with `.venv/bin/python -B -W error -u`: exit `0`
  - `ALL_CHECKS_PASSED total_edges=1986 total_orig=298` (all 5 `LV+RV` suites + Ex. 3.4 non-`U_opt`-LL sanity).

## 4. Gate 2 Residual (`watch-2`)
- Paywalled `Lucas 2021` (*JLAMP*, `10.1016/J.JLAMP.2021.100680`), `ZN` timeout, and `OpenAlex` daily `$0` until `2026-12-25T04:40Z` flagged for Gate 2 / Gate 3.
