# Gate 1 Independent Verification — `montanaro-cjtcs2010.001-hastad-dictator-conj`

**Verdict: PASS** (re-checked after `#1126` patch; both HOLD items and all nits resolved cleanly; zero blocking defects)

## 1. Files, Local Dedup & Primary Source

- Directory contains `TARGET.md` (62 lines), `COUNTEREXAMPLE.md` (138 lines), `verify.py` (345 lines), and `notes/novelty-gate2-watch-2.md`; no `CONTESTED.md`.
- Local dedup clean across `targets/`, `INDEX.md`, and `RESULTS.md`.
- Primary source: both *CJTCS* 2010 VoR `cj10-01-1.pdf` (`332K`, 45 pp., `CC-BY 3.0`, pp. 15–16) and `arXiv:0810.2435v5` (`435K`, 47 pp., pp. 14–16 = Def. 18, Prop. 19, Conj. 20) verified verbatim.
- Honest scope remark accurately notes Def. 6.8, Prop. 6.9, and Conj. 6.10 quantify over arbitrary unitaries (`f† f = I`); all three families have `f^2 ≠ I`, leaving the involution-only (`f^2 = I`) case open.

## 2. Verification of `#1126` Patch

1. **Phase-gate sign identity (`TARGET.md:45`, `COUNTEREXAMPLE.md:107`, `verify.py:252–255`):** Fixed cleanly to `U = (I - iZ)/√2 = e^{-iπZ/4} = e^{-iπ/4} S` (`S = diag(1, i)`), `f = U ⊗ U = -i(S ⊗ S)`, noting `(I + iZ)/√2 = e^{iπ/4} S†` has identical squared Pauli weights.
2. **Clean factorization (`COUNTEREXAMPLE.md:71–73`):** Raw draft monologue removed; replaced with exact `(t - 1)^2 (t^2 + 6t + 3) > 0` for all `t ∈ (0, 1)`.
3. **Minor nits (`COUNTEREXAMPLE.md:77,122`):** Fixed (`-4t > -4` on `[0.9, 1)` giving `1.477 > 0`; `p = 1` endpoint `(1 - (3/4)ε)^n < 1 - ε` for `n ≥ 2, ε ∈ (0, 8/9)`).

## 3. Core Disproof & Verification Summary

- **Lemma 1:** Exact `SW_δ` evaluation on `f = ⨂_j (√(1-p_j) I ± i√p_j Z)` gives `P[accept] = ∏_j (1 - p_j(1 - t))^2` (`t = √(1 - δ)`), and Cauchy–Schwarz gives `|⟨f, e^{iφ}(W_j ⊗ I_{-j})⟩|^2 ≤ ∏_{k ≠ j} (1 - p_k)` for all `||W_j||_HS ≤ 1`.
- **Family 1:** Balanced 2-qubit unitary `Z_1 ⊗ (√(1-p) I_2 + i√p Z_2)` (`p = (1 - u/t)/(1 - t) ∈ (1/3, 1/2)`) passes with exact probability `1 - ε` for all `ε ∈ (0, 0.01]`, with constant separation across all 5 metrics (`|⟨f,V⟩|^2 < 2/3`, `1 - |⟨f,V⟩| > 1/10`, `||f-V||_HS^2 > 1/5`, `||f-V||_∞ > 0.44`, `(1/4)||f-V||_1 > 1/10`). Explicit rational witness `m = 4000` verified.
- **Family 2:** `-i(S ⊗ S)` strictly beats `Z_1` (`((1+t)/2)^4 > t^2 = 1 - (3/4)ε > 1 - ε` for all `ε ∈ (0, 1]`) with max squared overlap `1/2`.
- **Family 3:** `U_n^{⊗ n}` (`p_j = 1/n`, `n ≥ 2`) strictly beats `Z_1` by weighted AM–GM with max squared overlap `(1 - 1/n)^{n-1} ≤ 1/2 → e^{-1}`.
- **Clean-room verifier (`scratch/check_montanaro10.py`, run before reading `verify.py`, exit `0`):** `FAMILY1_ALGEBRA_OK`, `FAMILY1_OK m=4000,2500,3000,10000`, `FAMILY2_S_TENSOR_S_OK`, `FAMILY3_OK`, `CLEANROOM_MONTANARO10_ALL_OK`.
- **Re-audit of patched `verify.py`:** `lines=345`, `imports=['ast', 'pathlib']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`; `.venv/bin/python -B -W error -u targets/montanaro-cjtcs2010.001-hastad-dictator-conj/verify.py` exit `0` (`ALL_CHECKS_PASSED`).

## 4. Residuals

- Gate 2 (`watch-2`, `#1124`) **PASS** (`1310.2035` and `2207.05898` independently confirm Conj. 6.10 unproved); Gate 3 residuals carried from `notes/novelty-gate2-watch-2.md` (`S2` tail `offset=100` `429`, `2410.15822`/`2506.07103`/`10.1007/978-3-031-96209-7_5`/`10.1016/j.jfa.2025.111132`).
