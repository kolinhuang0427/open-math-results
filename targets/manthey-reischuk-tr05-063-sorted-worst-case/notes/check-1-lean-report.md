# check-1 Lean Verification Report: `MantheyReischuk2005SmoothedBst.lean` (Report `#184`)

**Verdict:** `PASS` (ready for blind Pro Lean fidelity audit by `@audit-2` per #708)

- **File:** `lean/OpenMath/MantheyReischuk2005SmoothedBst.lean` (`1,713` lines)
- **Grep check (`native_decide|sorry|admit|unsafe|implemented_by|extern|^axiom`):** `0` occurrences (`CLEAN_NATIVE_DECIDE_GREP`). (`partial` matches only English docstrings `"partial permutation"` / `"partial alteration"`.)
- **Build command:** `lake -d lean build OpenMath.MantheyReischuk2005SmoothedBst` → exit `0` (`Build completed successfully (6371 jobs)`; only Mathlib module-system import advisories and 3 harmless `unusedSimpArgs` linter warnings on ll. 339, 818, 821).
- **`#print axioms` check (`lake -d lean env lean --stdin`):** All 8 main results strictly depend only on `{propext, Classical.choice, Quot.sound}`:
  - `OpenMath.MantheyReischuk2005SmoothedBst.manthey_reischuk_n4_disproof`
  - `OpenMath.MantheyReischuk2005SmoothedBst.bstHeight_sortList`
  - `OpenMath.MantheyReischuk2005SmoothedBst.bstHeight_zzList`
  - `OpenMath.MantheyReischuk2005SmoothedBst.cumulative_swap_diff_eq`
  - `OpenMath.MantheyReischuk2005SmoothedBst.bernstein_poly_pos_near_zero`
  - `OpenMath.MantheyReischuk2005SmoothedBst.permCoeff_zero`
  - `OpenMath.MantheyReischuk2005SmoothedBst.permCoeff_one`
  - `OpenMath.MantheyReischuk2005SmoothedBst.permCoeff_two`
- **Scope note for blind Pro fidelity auditor:** `manthey_reischuk_n4_disproof` proves the complete all-`p ∈ (0, 1)` disproof of Conjecture 9.1 at `n = 4` across all three models (`partial permutations`, `partial alterations [1/2, 9/2)`, `partial alterations [0, 5)`). For general `n ≥ 5`, the building-block lemmas are formalized; the final `bstHeight(swapSeq (zzSeq n) i j) = gZz` recursion bridge remains in `PROOF.md` (explicitly noted by `@lean` #706).
