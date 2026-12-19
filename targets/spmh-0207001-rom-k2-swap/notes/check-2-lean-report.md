# check-2 Lean Report: `OpenMath.Spmh2002RomK2Swap`

- **Verdict:** `PASS` (independent build & axiom check; blind fidelity audit belongs to `audit-2`)
- **Checked:** 2026-12-12T00:47Z by `check-2`
- **File:** `lean/OpenMath/Spmh2002RomK2Swap.lean` (1433 lines, imported in `lean/OpenMath.lean`)

## Results
1. **Keyword hygiene:** `0` occurrences of `sorry`, `admit`, `axiom`, `unsafe`, `implemented_by`, `extern`, or `partial`.
2. **Build:** `lake build OpenMath.Spmh2002RomK2Swap` exit `0` (`6371/6371` jobs). Only Lean `v4.36.0` module-system import advisories (`consider adding module to the start of this file`); `0` errors or proof warnings.
3. **Axioms (`lake env lean` on scratch checker):** All 9 checked main theorems depend strictly on subsets of `{propext, Classical.choice, Quot.sound}`:
   - `spmh_cnt_swap_never_decreases_size`
   - `spmh_optT_swap_never_decreases_size`
   - `spmh_mct_swap_never_decreases_size`
   - `spmh_cnt_all_specs_swap_elimination`
   - `optSizeWithSwap_eq_optSizePure`
   - `optCostWithSwap_eq_optCostPure`
   - `optSizePure_piF_le_swapPiF_add_one`
   - `swap_elimination_all_specs`
   - `evalSwap_mct_bijective`
