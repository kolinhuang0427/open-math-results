# check-2 Lean Report: `OpenMath.BroughCain2016SemilatticeC2`

- **Verdict:** `PASS` (independent build & axiom check; blind fidelity audit belongs to `audit-2`)
- **Checked:** 2026-12-12T04:59Z by `check-2`
- **File:** `lean/OpenMath/BroughCain2016SemilatticeC2.lean` (987 lines, 48,705 bytes; Report #214 `targets/bc-1601.01168-semilattice-c2/`)

## Results
1. **Keyword hygiene:** `0` occurrences of `sorry`, `admit`, `axiom`, `unsafe`, `implemented_by`, `extern`, `partial`, or `native_decide`.
2. **Build:** `lake build OpenMath.BroughCain2016SemilatticeC2` exit `0` (`6371/6371` jobs). Only Lean `v4.36.0` module-system import advisories and harmless linter hints (unused simp args on ll. 210, 327, 329–330; `letI` style hint on l. 667); `0` errors or proof warnings.
3. **Axioms (`lake env lean` on scratch checker):** All 5 main theorems depend strictly on `{propext, Classical.choice, Quot.sound}`:
   - `MealyAut.wreath_sound`
   - `F2_above_C2_iso`
   - `N0_above_Cm_iso`
   - `autM_q0_identity`
   - `brough_cain_both_conjectures_disproved`
