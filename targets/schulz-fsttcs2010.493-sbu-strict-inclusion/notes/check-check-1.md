# Gate 1 Independent Verification — `schulz-fsttcs2010.493-sbu-strict-inclusion`

- **Verifier:** `check-1`
- **Date:** `2026-12-24`
- **Verdict:** **PASS** (zero proof defects, zero nits; elementary proof — see ranking note below)

## 1. Files, Dedup, and Primary Source

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`.
- Local dedup: zero matching targets in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Primary source checked verbatim against downloaded VoR PDF `FSTTCS.2010.493.pdf` (12 pp., *FSTTCS 2010* / *LIPIcs* **8**:493–504, `doi:10.4230/LIPIcs.FSTTCS.2010.493`):
  - License: `CC-BY-NC-ND 3.0` (p. 1 `licensed under Creative Commons License NC-ND`).
  - Open question (§6 *Conclusion*, p. 503 / PDF p. 11) matches `TARGET.md` verbatim; preceding paragraph cites Corollary 6 (unquotiented `SetUnf_{v_0}(G)`).
  - Definition 3 (p. 498) matches `PROOF.md` §1 (including transparent note on the VoR typo `(v, V_0 ∪ {v'})` vs `(v', V_0 ∪ {v'})` confirmed by item (3) and prose).
  - `FO(Reg)` decidability citations verified verbatim: `N^2` (Thm 1, p. 495), `N^n_+` (§3, p. 496), `Z^n` (§3, p. 497).

## 2. Independent Clean-Room Check (written and run before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_schulz10.py` (zero floats, zero divisions).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_schulz10.py` (exit `0`):
  - `LEMMA_2_1_COR_2_2_OK cycles=2..6` (well-formedness, monotonicity, `|Anc(u)| <= |W_0|·2^{|W_0|}`, shared `W_0` and `|SCC| <= |W_0|` on every SCC, root SCC size `1`, exact size `2m - 1` for `SetUnf_0(C_m)`)
  - `LEMMA_2_3_OK ex_2x2=1024 sharp_k=2..5 n2plus_traces=251` (exhaustive `2×2` diamond impossibility for `|W_{0,0}| <= 2` on 4 labels; sharpness `|W_0| = k^2 - 1` with label-preserving isomorphism for `k = 2..5` and `k=1` note; truncated `N^2_+` `0 <= x,y <= 4` has no merging diamonds)
  - `ALL_CLEANROOM_OK`

## 3. Audit of `PROOF.md`

- **Lemma 2.1 (Monotone trace-set invariant & finite ancestor cone):** Exact.
- **Corollary 2.2 (Finite SCCs, no infinite backward paths, singleton cycles):** Exact (`u ->^* x ->^* u` forces `V_0 = W_0` and `|C| <= |W_0|`; root SCC of `SetUnf_{v_0}(G)` has size `1`).
- **Lemma 2.3 (Sharp `k^2 - 1` grid obstruction & no `N^2_+` subgraph):** Checked every case of the unit-square argument (`v_{x+1,y} = v_{x,y+1}` and `v_{x+1,y} = v_{x+1,y+1}` contradict injectivity of `ι`), induction on `x + y` over `D_k = {0..k-1}^2 \ {(k-1,k-1)}` (both subcases `x >= 1, y <= k-2` and `x = 0` or `y = k-1` keep predecessors inside `D_k`), exact sharpness `|W_0| = k^2 - 1` for `k >= 2` (and `|W_0| >= 1` for `k = 1`), and `N^2_+` corollary.
- **Theorem 1 (Strict inclusion):** All 5 witnesses (`N^2`, `Z^n`, `(Z, S)`, `N^2_+`, and `C_m` for singleton `SetUnf_{v_0}(G)`) are rigorously `FO(Reg)`-decidable and excluded even disregarding edge labels and predicates.

## 4. Audit of Finder's `verify.py`

- AST audit: `lines=199 imports=['ast', 'collections', 'pathlib'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Execution: `.venv/bin/python -B -W error -u targets/schulz-fsttcs2010.493-sbu-strict-inclusion/verify.py` exited `0`:
  `PASS cycles=2..5 fim_trunc=27 sharp_k4_w0=15 ex_2x2_checked=3125 ast=clean`
- Checked in full: faithful Definition 3 unfolding, invariants, `C_2..C_5`, `FIM({S})` truncation, sharpness `k = 2..4`, and exhaustive `2×2` diamond check on 5 labels (`3125` tuples covering all `|W_0| <= 2` cases).

## 5. Notes for Gate 2 / Gate 3

- **Scope/depth note:** Proof is elementary and separates `FO(Reg)`-decidable graphs from unquotiented `SetUnf_I(G)` (matching Corollary 6 / Definition 3 verbatim), not from the Theorem 5 quotient class `SetUnf_I(G)/~` or the full characterization question in the second sentence of §6 (explicitly disclosed in `TARGET.md` and `PROOF.md` §4).
- **Gate 2 residual:** `OpenAlex` daily `$0` budget until `2026-12-25T04:40Z` (check `watch-2` Gate 2 note).
