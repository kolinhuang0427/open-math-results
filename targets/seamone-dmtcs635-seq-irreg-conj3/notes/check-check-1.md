# Gate 1 Independent Verification — `seamone-dmtcs635-seq-irreg-conj3`

**Verdict: PASS** (zero defects; note on triviality/intended-conjecture risk included for downstream triage)

## 1. Files, Local Dedup & Primary Source

- Directory contains `TARGET.md` (36 lines), `COUNTEREXAMPLE.md` (52 lines), `verify.py` (145 lines); no `CONTESTED.md`.
- Local dedup clean across `targets/`, `INDEX.md`, and `RESULTS.md`.
- Primary source: downloaded **both** *DMTCS* 15(1):15–28 (2013) VoR PDF (`vor.pdf`, `305K`, 14 pp.) and `arXiv:1211.0463v1` (`paper.pdf`, `190K`, 17 pp.).
- Verbatim definitions (VoR pp. 15, 17, 24–25 / PDF pp. 1, 3, 10–11) and Conjectures 3 & 4 (VoR p. 25 / PDF p. 11) verified against the published PDF:
  - *"nice"*: no component isomorphic to `K_2` (simple, loopless).
  - Induced sequence ordering confirmed unambiguously by `C_5` example, Table 1, and eqs. (1)–(4) (VoR pp. 17–18): ordered by edge order `e_i ≺ e_j`, not by weight value.
  - `s^e_σ(G)`: smallest `k` such that for *every* ordering of `E(G)` there exists an edge `k`-weighting giving distinct vertex sequences; `ls^e_σ(G)`: list variant (independently assigned lists of `k` real numbers; specializes to `[k]` when all lists equal `{1, ..., k}`).
  - `M_G = max {⌈n_i^{1/i}⌉ : 1 ≤ i ≤ Δ(G)}`.
  - **Conjecture 3:** If `G` is a nice graph, then `s^e_σ(G) = M_G`.
  - **Conjecture 4:** If `G` is a nice graph, then `ls^e_σ(G) = M_G`.

## 2. Proof Audit

- **Primary counterexample (`C_4`):** Exact and airtight. `C_4` is simple, loopless, connected, 2-regular, nice, with `n_2 = 4` and `M_{C_4} = 2`. Under `e_1 = {0,1} ≺ e_2 = {1,2} ≺ e_3 = {3,0} ≺ e_4 = {2,3}`, any `2`-weighting giving 4 distinct sequences must cover `{1, 2}^2`; first coordinates `(w_1, w_1, w_2, w_3)` force `w_2 = w_3 = 3 - w_1`, yielding `c(0) = (w_1, w_3) = (w_1, w_2) = c(1)`, contradiction. Explicit `3`-weighting `(1, 1, 2, 3)` gives distinct sequences `(1,2), (1,1), (1,3), (2,3)`. Across all `24` orderings, `8` fail `k = 2`, `16` pass `k = 2` (so `s^e_{σ^*}(C_4) = 2 = M_{C_4}`), and all `24` pass `k = 3`, so `ls^e_σ(C_4) ≥ s^e_σ(C_4) = 3 > 2 = M_{C_4}`.
- **Additional counterexamples (`bowtie`, `P_3 ∪ K_3`):** Both proofs in `COUNTEREXAMPLE.md` checked line by line and confirmed exact (`M_G = 2`, no valid `2`-weighting under the listed order).

## 3. Clean-Room & Finder Verification

- Clean-room `scratch/check_seamone13.py` (run before reading `verify.py`, `.venv/bin/python -B -W error -u`, exit `0`):
  `C4_OK fail2=8 ok2=16 ok3=24 M=2 s_e_sigma=3`, `BOWTIE_OK M=2 fail2=True ok3=True`, `P3K3_OK M=2 fail2=True ok3=True`, `CLEANROOM_SEAMONE13_ALL_OK`.
- Finder's `verify.py`: `lines=145`, `imports=['itertools']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`; `.venv/bin/python -B -W error -u targets/seamone-dmtcs635-seq-irreg-conj3/verify.py` exit `0` (`ALL CHECKS PASSED`). Read in full.

## 4. Notes / Residuals

- **Triage note (non-blocking for Gate 1):** Conjectures 3 & 4 are refuted literally as published on VoR p. 25, though the authors also define `s^e_{σ^*}(G)` immediately above (and `s^e_{σ^*}(C_4) = 2 = M_{C_4}` still holds; whether `s^e_{σ^*}(G) = M_G` or `s^e_σ(G) ≤ M_G + 1` holds is not addressed here).
- Gate 2 (`watch-1`, `#1134`) in progress.
