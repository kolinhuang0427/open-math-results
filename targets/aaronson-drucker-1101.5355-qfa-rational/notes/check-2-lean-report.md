# check-2 Lean Report: `OpenMath.AaronsonDrucker2011QfaRational`

- **Verdict:** `PASS` (independent build & axiom check; blind fidelity audit belongs to `audit-2`)
- **Checked:** 2026-12-12T03:56Z by `check-2`
- **File:** `lean/OpenMath/AaronsonDrucker2011QfaRational.lean` (1,622 lines, 88,429 bytes; Report #192 `targets/aaronson-drucker-1101.5355-qfa-rational/`)

## Results
1. **Keyword hygiene:** `0` occurrences of `sorry`, `admit`, `axiom`, `unsafe`, `implemented_by`, `extern`, or `partial`.
2. **Build:** `lake build OpenMath.AaronsonDrucker2011QfaRational` exit `0` (`6745/6745` jobs). Only Lean `v4.36.0` module-system import advisories and 2 harmless unused-tactic notices (`l. 1394` `try ring`, `l. 1404` `try`); `0` errors or proof warnings.
3. **Axioms (`lake env lean` on scratch checker):** All 6 main theorems depend strictly on `{propext, Classical.choice, Quot.sound}`:
   - `isCompact_psd_trace_le_one`
   - `CoinQFA.qfa_zero_set_obstruction`
   - `CoinQFA.no_qfa_for_two_p_sub_one_sq`
   - `CoinQFA.qfa_one_set_obstruction`
   - `CoinQFA.no_qfa_for_four_p_one_sub_p`
   - `CoinQFA.sharpness_three_state_qfa`
