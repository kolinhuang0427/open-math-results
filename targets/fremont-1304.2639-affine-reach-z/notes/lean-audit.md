# Lean 4 Fidelity & Soundness Audit — `Fremont13042639AffineReachZ.lean` (Lean #15 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #15 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Fremont13042639AffineReachZ.lean` (`1,583` lines, trailing newline at L1584; imported in `lean/OpenMath.lean` L91)
- **Target & Primary Source Checked:**
  - `targets/fremont-1304.2639-affine-reach-z/PROOF.md` (referenced via `RESULTS.md` L9749–9762; author `verify.py` left unread)
  - Daniel Fremont (`arXiv:1304.2639v1`, Dec. 2012 / Apr. 2013) and Stefan Jaax & Stefan Kiefer (`arXiv:1905.05114v3`, *MFCS 2020*, `conclusions.tex`).
  - Checked `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `0` overlapping hits (`KieferWolfowitz.lean` is unrelated stochastic approximation).
- **Verdict:** **PASS** — `0` blocking defects, `41/41` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`, fresh compile `0` errors / `0` warnings, exact 6-way equivalence from arbitrary finite deterministic LBA `(M, w)` with explicit polynomial cardinality and magnitude bounds.

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L91):** `import OpenMath.Fremont13042639AffineReachZ`.
2. **Build & Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake build OpenMath.Fremont13042639AffineReachZ`: exit `0` (`Build completed successfully (6371 jobs)`). Emits only the 4 repo-wide Mathlib `module`-system import warnings.
   - `cd lean && lake env lean OpenMath/Fremont13042639AffineReachZ.lean`: exit `0`, **0 errors, 0 warnings** (fresh compile from source).
3. **Comment-Stripped Forbidden-Token Scan (`0` unsafe hits):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`, `Decidable`. Separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit` directives.
   - All `14` `eval` hits are `AffineMap.eval` (defined at L56 as `f.a * z + f.b`).
   - The sole `instance` (`L262–264`) is `Fintype (NormState Q0 qacc L0 L) := Fintype.ofEquiv _ (normStateEquiv Q0 qacc L0 L).symm` (completely benign).
4. **`#print axioms` (`41/41` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - No axioms (2): `evalSeq_nil`, `evalSeq_cons`.
   - `[propext]` (5): `UTMat.act_mul`, `affineToUTMat_det`, `utMat_foldl_act`, `utMatReachPos_iff_reachZPos`, `iterStep_add`.
   - `[propext, Quot.sound]` (9): `evalSeq_append`, `normLBA_q0_ne_qacc`, `normLBA_head_q0`, `normLBA_head_qacc`, `normLBA_wipe_reaches_acc`, `csaReachN_trans`, `cyclicBuf_top`, `cyclicBuf_eq_const_iff`, `csaRotTape_cyclicBuf`.
   - `[propext, Classical.choice, Quot.sound]` (25): `fremont_expanding_bound`, `normLBA_head_consistent`, `normLBA_right_reaches_acc`, `lemma1_cleanup_iff`, `csaOfLBA_rot_forward`, `csaOfLBA_rot_backward`, `lemma2_lba_to_csa_iff`, `slopeA_bounds`, `base_sum_lt_pow`, `base_sum_inj`, `digitC_lt_slopeA`, `tapeVal_lt_weightW`, `encConf_injective`, `encConf_bounds`, `tapeVal_split_top`, `tapeVal_csaRotTape`, `affineOfEdge_eval_encConf`, `affineOfEdge_match`, `not_inTrap_encConf`, `inTrap_step`, `inTrap_evalSeq`, `affineOfEdge_mismatch_trap`, `lemma3_band_escape_iff`, `affineOfEdge_b_abs_le`, `theorem_fremont_end_to_end`.
5. **Independent Anti-Vacuity Instantiation (`lake env lean --stdin`, exit `0`):**
   - Instantiated `theorem_fremont_end_to_end` on a concrete 2-state deterministic LBA `toyM` (`Q0 = Alph = Bool`, `L0 = 1`) on accepting input `true` (deriving `ReachZPos F x y` with `4 ≤ k, x ≠ y`), rejecting input `false` (deriving `¬ ReachZ F x y`), and on the `q0 = qacc` immediate-accept edge case `toyImm` (deriving `ReachZPos F x y` with `x ≠ y`).

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `AffineMap`, `evalSeq`, `AllNonneg` | `L50–75` | **Exact** | Standard 1D integer affine maps `z ↦ a * z + b`, left-to-right composition `List.foldl`, and `AllNonneg` requiring start, every intermediate iterate, and endpoint `≥ 0`. |
| `ReachZ`, `ReachZPos`, `ReachN`, `ReachNPos` | `L78–91` | **Exact** | Monoid (`t ≥ 0`) and semigroup (`t ≥ 1`) stateless reachability over `ℤ` and over `ℕ`. |
| `UTMat`, `det`, `mul`, `act`, `UTMatReachPos` | `L94–125` | **Exact** | `2 × 2` upper-triangular integer matrices `[[a, b], [0, 1]]` (`UT[A_22 = 1]`), exact determinant `a * 1 - b * 0`, matrix multiplication, action on `(x, 1)^⊤`, and semigroup reachability `(x, 1)^⊤ ↦ (y, 1)^⊤`. |
| `DetLBA`, `moveHead`, `DetLBA.step`, `DetLBA.Accepts` | `L179–236` | **Exact** | Standard 1-tape deterministic LBA on `Fin L0` (`L0 ≥ 1`), halting/rejecting on `none` or out-of-bounds head move, starting at `(q0, 0, w)` and accepting iff `qacc` is reached in some `n ≥ 0` steps. |
| `lemma1_cleanup_iff`, `lemma2_lba_to_csa_iff`, `lemma3_band_escape_iff` | `L441`, `L761`, `L1276` | **Exact** | Faithful formalizations of Lemmas 1–3 of `PROOF.md` (head-encoded cleanup, 1-way cyclic-shift automaton `CSA` on `L ≥ 2`, uniform-slope band-escape encoding `a = 2^k ≥ 16`). |
| `theorem_fremont_end_to_end` | `L1406–1425` | **Exact** | Quantifies over all finite `Q0, Alph` (`|Alph| ≥ 2`), all `M : DetLBA Q0 Alph` (`L0 ≥ 1`), and all `w : Fin M.L0 → Alph` (including `q0 = qacc` and `L0 = 1`). Produces `k, x, y, Ffin` with `4 ≤ k`, `2^k < 2(|Alph|+1)(mBound+2)`, `Ffin.card ≤ mBound^2 * |Alph|^2`, `0 ≤ x, y < mBound * (2^k)^L`, `x ≠ y`, uniform slope & `UTMat` determinant `2^k`, `|f.b| ≤ (mBound+2) * (2^k)^(L+1)` (`mBound = ((|Q0| + 2) L + 1) L`, `L = max L₀ 2`), and the full 6-way equivalence `M.Accepts w ↔ ReachNPos ↔ ReachN ↔ ReachZPos ↔ ReachZ ↔ UTMatReachPos`. |
| `fremont_expanding_bound` | `L152–156` | **Exact** | For all `F` with `|f.a| ≥ 2, |f.b| ≤ B`, `R = max (1 + B) |y|`, `R < |z| → R < |evalSeq fs z|`. |

---

## 3. Non-Blocking Transparency Notes

1. **`M1` — Standard complexity-theoretic boundary (header L40–42):** Logspace TM computability of `(M, w) ↦ (k, x, y, Ffin)` (supported by the explicit polynomial cardinality/bit-length bounds and the constructive `affineOfEdge` map in the proof body), `PSPACE`-completeness of `LBA-Acc`, and `PSPACE` membership (Finkel–Göller–Haase 2013 / Savitch via `fremont_expanding_bound`) are outside the Lean kernel.
2. **`M2` — Matrix monoid & original `RESULTS.md` scope:** `UTMatReachPos` is stated for the nonempty matrix semigroup (`t ≥ 1`); monoid (`t ≥ 0`) equivalence follows immediately since `x ≠ y` (and `UTMat.id.act (x, 1) = (x, 1) ≠ (y, 1)`). All original exclusions in `RESULTS.md` (`AffineReach_Q`, `A_22 = 0`, bounded `|F|` / constant slope, Fremont `Case (B)`) remain unchanged.
