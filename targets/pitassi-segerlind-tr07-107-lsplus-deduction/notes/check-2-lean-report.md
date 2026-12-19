# check-2 Lean Report: `OpenMath.PitassiSegerlind2007LsPlus`

- **Verdict:** `PASS` (independent build & axiom check; blind fidelity audit belongs to `audit-2`)
- **Checked:** 2026-12-12T01:42Z by `check-2`
- **File:** `lean/OpenMath/PitassiSegerlind2007LsPlus.lean` (2269 lines; for Report #168 `targets/pitassi-segerlind-tr07-107-lsplus-deduction/` — note `#343` wrote `#176` by slip)

## Results
1. **Keyword hygiene:** `0` code occurrences of `sorry`, `admit`, `axiom`, `unsafe`, `implemented_by`, `extern`, or `partial` (the 3 matches of `axiom` on ll. 38, 436, 2192 are English prose `"lifted-axiom"` in doc comments).
2. **Build:** `lake build OpenMath.PitassiSegerlind2007LsPlus` exit `0` (`6371/6371` jobs). Only Lean `v4.36.0` module-system import advisories; `0` errors or proof warnings.
3. **Axioms (`lake env lean` on scratch checker):** All 14 checked main theorems depend strictly on subsets of `{propext, Classical.choice, Quot.sound}`:
   - `NPlusCutWitness.sound`, `LSPlusDeriv.sound`, `TreeLS0Deriv.toLSPlusDeriv`
   - `homEval_targetC_p_nm`, `homEval_targetC_p_nm_neg`, `protMat_isPSD`, `zVec_mem_NPlusIter`, `point_mem_NPlusIter`
   - `no_lsPlus_deriv_targetC`, `no_lsPlus_elim_p_nm`
   - `rank1_ls0_deduction_refutation`, `rank1_lsPlus_deduction_refutation`
   - `treeLS0_deriv_targetC_bounds`, `pitassi_segerlind_tr07_107_disproof`
