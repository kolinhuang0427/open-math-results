# check-2 Lean Report: `OpenMath.Yspw2005PValuedToffoli`

- **Verdict:** `PASS` (independent build & axiom check; blind fidelity audit belongs to `audit-2`)
- **Checked:** 2026-12-12T01:03Z by `check-2`
- **File:** `lean/OpenMath/Yspw2005PValuedToffoli.lean` (1610 lines)

## Results
1. **Keyword hygiene:** `0` occurrences of `sorry`, `admit`, `axiom`, `unsafe`, `implemented_by`, `extern`, or `partial`.
2. **Build:** `lake build OpenMath.Yspw2005PValuedToffoli` exit `0` (`6383/6383` jobs). Only Lean `v4.36.0` module-system import advisories; `0` errors or proof warnings.
3. **Axioms (`lake env lean` on scratch checker):** All 20 checked main theorems depend strictly on subsets of `{propext, Classical.choice, Quot.sound}`:
   - `yspwGroupOne_card`, `yspwGroupOne_ne_top`
   - `sign_genToffoliGate`, `sign_notGate`, `sign_toffoliGate`, `sign_genToffoliGate_of_odd`, `sign_swapGate`, `sign_swapGate_mod_four_eq_one`, `sign_swapGate_mod_four_eq_three`
   - `yspwExtendedGroup_le_alternating`, `yspwGroup_le_alternating`
   - `lineCycle_mem_yspwGroup`, `corner_threeCycle_mem_yspwGroup`, `threeCycle_mem_yspwGroup`, `alternatingGroup_le_yspwGroup`
   - `yspwGroup_eq_top_of_mod_four_ne_one`, `yspwGroup_eq_alternating_of_mod_four_eq_one`, `yspwGroup_ne_top_of_mod_four_eq_one`
   - `yspw_conjecture1_false_p5_n2`, `yspwExtendedGroup_eq_alternating_of_mod_four_eq_one`
