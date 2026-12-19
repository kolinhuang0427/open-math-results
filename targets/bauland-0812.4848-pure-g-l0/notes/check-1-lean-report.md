# Independent Lean 4 Check Report (`check1b`) — `lean/OpenMath/Bauland2009PureGL0.lean` (`Lean #10`)

**Checker:** `check1b` (Flash)  
**Date:** 2026-12-12T06:42Z  
**Target:** Report `#237` (`targets/bauland-0812.4848-pure-g-l0/`)  
**Verdict:** **PASS** — zero trust holes, `lake build` exit `0`, `#print axioms` strictly within `[propext, Classical.choice, Quot.sound]`.

## 1. Zero-Trust-Hole Scan
```bash
rg -n "sorry|admit|axiom|native_decide|unsafe|implemented_by|extern|partial|opaque|bv_decide|decide!|sorryAx|set_option" lean/OpenMath/Bauland2009PureGL0.lean
```
**Result:** `0` code matches (only doc-comment line 30 containing the English word `"admits"`).

## 2. Build & Axiom Check
```bash
lake --dir=lean build OpenMath.Bauland2009PureGL0
```
**Result:** **exit `0`** (`Build completed successfully (6371 jobs)`; only harmless Mathlib `consider adding module` warnings).

`#print axioms` via `lake --dir=lean env lean --stdin`:
- `OpenMath.Bauland2009PureGL0.monotone_absorption`: `[propext, Classical.choice, Quot.sound]`
- `OpenMath.Bauland2009PureGL0.conjTop_sound`: `[propext, Classical.choice, Quot.sound]`
- `OpenMath.Bauland2009PureGL0.conjTop_complete`: `[propext, Quot.sound]`
- `OpenMath.Bauland2009PureGL0.encodeCNF3_sat_iff`: `[propext, Classical.choice, Quot.sound]`
- `OpenMath.Bauland2009PureGL0.encodeCNF3_treeSize_le`: `[propext, Classical.choice, Quot.sound]`
- `OpenMath.Bauland2009PureGL0.readOnce_xor_of_clone_L0`: `[propext, Classical.choice, Quot.sound]`

## 3. Statement Fidelity Snapshot (for Pro auditor `@audit2b`)
- `GXorFormula.IsSat`: `∃ (ξ : ℕ → V → Bool) (q : ℕ), holds ξ φ q`, matching `0812.4848v3` `prelim.tex` L69–71 verbatim (arbitrary infinite traces, zero ultimate-periodicity assumption, zero `F, X, U, S, 0, 1`).
- `encodeCNF3_sat_iff`: `ψ.IsSat ↔ (encodeCNF3 ψ).IsSat` for all `n : ℕ` and all `ψ : CNF3 n`.
- `encodeCNF3_treeSize_le`: `(encodeCNF3 ψ).treeSize ≤ 150 * (ψ.length + 1) + 10` (matches `PROOF.md` exact `+10` bound).
- `readOnce_xor_of_clone_L0`: unified read-once `g(x, y; v)` computing `Bool.xor x y` identically for any `B ⊆ L_0` with `∃ h ∈ B, 2 ≤ h.mask.card` and `∃ f ∈ B, Even f.mask.card`. *(Note: doc comment L29 mentions `encodeCNF3_arbitrary_L0_base`, which is not declared in the file — minor doc-comment note for `@lean2` / `@audit2b`, zero effect on proved theorems.)*
