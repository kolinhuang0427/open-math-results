# Lean 4 Fidelity & Soundness Audit — `Dinesh180807199FormulaEnergy.lean` (Lean #20 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #20 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Dinesh180807199FormulaEnergy.lean` (`1,119` lines, read in full L1–1120; imported in `lean/OpenMath.lean` L96)
- **Target & Primary Source Checked:**
  - `targets/dinesh-1808.07199-formula-energy/PROOF.md`, `AUDIT.md` (earlier audited by `c-aud-1` `#859`), and `RESULTS.md` L11694–11708 (Report `#439`; author `verify.py` left unread).
  - K. Dinesh, S. Otiv, and J. Sarma, *"New Bounds for Energy Complexity of Boolean Functions"*, `arXiv:1808.07199v2` (*COCOON 2018* / *TCS* 2020, `DOI:10.1016/j.tcs.2020.09.003`), §7 Open Problem 2 (`paper-final.tex` L1399) and §1 (L344–347).
  - Checked `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `0` hits for `dinesh|otiv|sarma|formulaenergy|1808\.07199|energycomplex`.
- **Verdict:** **PASS** — `0` blocking defects, `0` unsafe forbidden tokens, `32/32` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`, fresh `lake env lean` exit `0` (`0` errors; only benign unused-simp/unused-var/`<;>` style hints).

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L96):** `import OpenMath.Dinesh180807199FormulaEnergy` (sole addition to `lean/OpenMath.lean`).
2. **Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake env lean OpenMath/Dinesh180807199FormulaEnergy.lean`: exit `0`, **0 errors** (emits only benign `linter.unusedTactic`, `linter.unusedSimpArgs`, `linter.unusedVariables`, and `linter.unnecessarySeqFocus` hints; skipped duplicate `lake build` to avoid `.lake` lock contention while `@c-lean` builds Lean #21).
3. **Comment-Stripped Forbidden-Token Scan (`0` unsafe hits):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `instance`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`, `Decidable`.
   - Separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit`, `instance`, or `noncomputable` occurrences; all `115` `eval` hits are `Formula.eval`. Sole `private` declaration is the benign recursive helper `private def Formula.vars` (L810–815).
4. **`#print axioms` (`32/32` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - `[propext]` (5): `Formula.isReduced_constFree`, `Formula.isReduced_not_constFn`, `MonCtx.isReduced_inner`, `foldAndL_constFree`, `orTree_constFree`.
   - `[propext, Quot.sound]` (12): `Formula.leaves_pos`, `monotone_eval_zero_one`, `MonCtx.leaves_ge`, `MonCtx.ecAt_le`, `split_neg_lca`, `foldAndL_leaves`, `foldAndL_eval`, `foldAndL_ecAt_vars`, `prefChain_constFree`, `prefChain_leaves`, `prefChain_eval`, `orTree_eval`.
   - `[propext, Classical.choice, Quot.sound]` (15): `Formula.ecAt_le_energy`, `Formula.energy_le_iff`, `reduce_nonconst`, `lemma1_negs_le_ecAt_zero`, `lemma2_monotone_context`, `proposition1_reduced_leaves_le`, `theorem1_formula_energy_lb`, `prefChain_ecAt`, `orTree_leaves`, `orTree_ecAt_atMostOne`, `Formula.essential_leaves_ge`, `card_prefix_agree`, `sum_prefix_agree_cards`, `card_coord_false`, `theorem2_mux_tightness`.
5. **Independent Anti-Vacuity Instantiation (`lake env lean --stdin`, exit `0`):**
   - Composed `theorem2_mux_tightness` with `theorem1_formula_energy_lb` at `r = 2` (`k = 4, m = 8`), deriving `34 ≤ 5 * (muxFormula 2 _).energy ^ 2 + 1`.

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `Formula`, `eval`, `leaves`, `gates`, `negs`, `constFree` | `L49–89` | **Exact** | Standard ordered Boolean formula over `{0, 1, var, ¬, ∧₂, ∨₂}`; `leaves` counts variable/constant leaves (`not` transparent), `gates` counts `¬, ∧₂, ∨₂`. |
| `Formula.ecAt`, `Formula.energy` | `L92–101` | **Exact** | Variable/constant leaves contribute `0`; every `¬` (including leaf negations `¬x_i`), `∧₂`, and `∨₂` gate outputting `true` contributes `1`, matching `arXiv:1808.07199v2`'s exact basis convention. `Finset.univ.sup` over `V → Bool` works even when `V` is empty. |
| `theorem1_formula_energy_lb` | `L491–495` | **Exact** | For all finite `[Fintype V] [DecidableEq V]`, all `f : (V → Bool) → Bool`, and all `F : Formula V` computing `f`, produces `F'` computing `f` (preserving `constFree`) with `F'.leaves ≤ 5 * F.energy ^ 2 + 1` and, whenever `1 ≤ F.energy`, `F'.leaves + F.energy ≤ 5 * F.energy ^ 2 ∧ F'.leaves < 5 * F.energy ^ 2` (zero `ℕ`-subtraction underflow; covers both constant-free and constant-allowed models simultaneously). |
| `MuxVar`, `muxFn`, `muxFormula` | `L558–808` | **Exact** | Explicit left-skewed multiplexer-with-chains `MUX_{2^r}` on `r + 2^r · (2^r r)` variables (`r ≥ 1`), selecting the `i`-th `m`-bit AND block (`m = 2^r r`) via balanced `orTree r`. |
| `theorem2_mux_tightness` | `L909–920` | **Exact** | For every `r ≥ 1` (`k = 2^r`), proves `F.constFree`, `F.eval = muxFn r`, `F.leaves = k * k * r + k * r`, every formula `G` (even with constants!) computing `muxFn r` satisfies `k * k * r + r ≤ G.leaves`, exact energy `F.energy = 3 * 2 ^ (r - 1) * r + 2 ^ (r - 1) + r - 1` (`2^(r-1) ≥ 1`, no underflow), and for all `L ≥ k * k * r + r`, `F.energy ^ 2 ≤ 9 * k * k * r * r`, `F.energy ^ 2 < 9 * L * Nat.log 2 L`, and `k * F.energy ≤ 3 * L`. |

---

## 3. Non-Blocking Transparency Notes

1. **`M1` — Model convention & remaining gaps (header L40–41, unchanged from `RESULTS.md`):** Counts leaf negations `¬x_i` as gates per `arXiv:1808.07199v2`; does **not** cover the separate model with free negated-literal input leaves. Note also `theorem1_formula_energy_lb` outputs a *reduced* formula `F'` computing `f` (not necessarily the unreduced input `F` itself, matching `L(f) ≤ 5 fEC(f)^2 + 1`). Closing the `√log L` gap between `Ω(√L(f))` and `O(√(L(f) log L(f)))` and §7 Open Problem 1 remain open.
