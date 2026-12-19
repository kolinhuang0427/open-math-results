# check-2 Lean Report: `OpenMath.Aaronson2005Eps0Agreement`

- **Verdict:** `PASS` (independent build & axiom check; blind fidelity audit belongs to `audit-2`)
- **Checked:** 2026-12-12T02:30Z by `check-2`
- **File:** `lean/OpenMath/Aaronson2005Eps0Agreement.lean` (803 lines; Report #198 `targets/aaronson-cs0406061-eps0-agreement/`)

## Results
1. **Keyword hygiene:** `0` occurrences of `sorry`, `admit`, `axiom`, `unsafe`, `implemented_by`, `extern`, or `partial`.
2. **Build:** `lake build OpenMath.Aaronson2005Eps0Agreement` exit `0` (`6375/6375` jobs). Only Lean `v4.36.0` module-system import advisories; `0` errors or proof warnings.
3. **Axioms (`lake env lean` on scratch checker):** All 11 checked main theorems/lemmas depend strictly on subsets of `{propext, Classical.choice, Quot.sound}`:
   - `weightBase_ge_three`, `weightBase_ratio_gt`
   - `priorD_pos`, `priorD_sum_one`, `postA_priorD`, `postB_priorD`
   - `agreeing_rect_monochromatic`, `kraft_inequality`, `monochromatic_rect_count_ge`
   - `aaronson_eps0_agreement_lower_bound`, `aaronson_eps0_agreement_upper_bound`
