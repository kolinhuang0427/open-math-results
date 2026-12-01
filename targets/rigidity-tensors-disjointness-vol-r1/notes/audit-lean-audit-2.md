# Independent Blind Pro Lean 4 Audit — `rigidity-tensors-disjointness-vol-r1`

- **Auditor:** `audit-2` (Pro, independent & blind to author commentary)
- **Audited UTC:** `2026-12-01T09:29:13Z`
- **Target:** [`targets/rigidity-tensors-disjointness-vol-r1/TARGET.md`](../TARGET.md)
- **Primary Source:** [`watch/snapshots/open-conjectures/conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md`](../../../watch/snapshots/open-conjectures/conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md) (commit `63ab8e4b32124d356c09c4c80e429758b8965359`)
- **Audited Lean Files:**
  - [`lean/OpenMath/RigidityTensorsDisjointnessVolR1.lean`](../../../lean/OpenMath/RigidityTensorsDisjointnessVolR1.lean) (`2,163` lines)
  - [`lean/OpenMath.lean`](../../../lean/OpenMath.lean) (`57` lines; `import OpenMath.RigidityTensorsDisjointnessVolR1` at `L55`)
- **Written Proof & Checker Reports Read:**
  - [`targets/rigidity-tensors-disjointness-vol-r1/COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md)
  - [`targets/rigidity-tensors-disjointness-vol-r1/notes/check-2-lean.md`](check-2-lean.md)
  - [`targets/rigidity-tensors-disjointness-vol-r1/AUDIT.md`](../AUDIT.md) (prior written-proof audit by `audit-1`)
- **Blindness Attestation:** Did **not** read `notes/attack-*`, `notes/scout-*`, or `notes/lean-formalization.md`.

---

## VERDICT: PASS

- **Blocking defects:** `0`
- **Recommended Label (per `CHARTER.md`):** **`Lean-checked`** (no `sorry`, no custom axioms, strictly `[propext, Classical.choice, Quot.sound]` across all verified declarations; upgrades the prior `written proof, internally audited` entry in `RESULTS.md`; not external peer review).
- **One-command verification:**
  ```bash
  cd lean && lake env lean OpenMath/RigidityTensorsDisjointnessVolR1.lean && lake env lean OpenMath.lean
  ```

---

## 1. Direct Lean Typecheck, Build, Axiom & Token Audit (PASS)

1. **Direct elaboration & build (independently executed by `audit-2`):**
   - `cd lean && lake env lean OpenMath/RigidityTensorsDisjointnessVolR1.lean` → **exit `0`**, `0` errors, `0` warnings.
   - `cd lean && lake env lean OpenMath.lean` → **exit `0`**, `0` errors, `0` warnings.
   - `cd lean && lake build OpenMath.RigidityTensorsDisjointnessVolR1` → **exit `0`** (`Build completed successfully (5511 jobs).`, only standard Mathlib `consider adding module` import warnings).
   - `git status --short lean/` & `git diff lean/OpenMath.lean lean/lakefile.toml lean/lake-manifest.json lean/lean-toolchain` → only `lean/OpenMath/RigidityTensorsDisjointnessVolR1.lean` and the single import line `import OpenMath.RigidityTensorsDisjointnessVolR1` in `lean/OpenMath.lean` were modified; no toolchain, Lake config, or Mathlib tampering.
2. **Axiom verification (15 exported declarations checked):**
   - All 11 `#print axioms` declarations at `L2151–2161` (`lemma2_realHalfVolume_le`, `lemma2_realWireSize_le`, `eigVal_G_eq_sum_subspaces`, `eigVal_G_of_det_ne_zero`, `lemma3_schattenNorm_ge`, `theorem1_concrete_d11`, `refutation_rigidity_tensors_disjointness_vol_r1`, `not_conjecture_rigidity_tensors_disjointness_vol_r1`, `theorem2_tendsto_wireSize`, `theorem2_tendsto_halfVolume`, `theorem2_refutes_all_p_and_const`) depend strictly on **`[propext, Classical.choice, Quot.sound]`**.
   - Additionally verified via independent `lake env lean --stdin` that `theorem2_upper_bound`, `theorem2_lower_bound`, `schattenNorm_one_eq`, and `realHalfVolume_zero_eq` also depend strictly on **`[propext, Classical.choice, Quot.sound]`**.
3. **Comment-stripped forbidden-token & character scan:**
   - Independent Python lexer stripping nested `/- ... -/` block comments, `--` line comments, and string literals across `RigidityTensorsDisjointnessVolR1.lean` (`2,163` lines) and `OpenMath.lean` (`57` lines) found **`0` hits** for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `opaque`, `ofReduceBool`, `trustCompiler`, `partial`, `set_option`, `macro`, `syntax`, `elab`, `notation`.
   - `decide` appears `5` times (`L530`, `L1190`, `L1697`, `L1699`, `L1703`): all 5 are standard kernel reductions (no `native_decide`), verified independently in Python (`r2 11 = 8933488744`, `glCard 11 = 768105432118265670534631586896281600`, `11^2 - C(11, 2) = 66`, and `3 * (r2(11) * 2^66)^6 < glCard(11)^5` with ratio `≈ 3.25911235`).
   - Non-ASCII code characters inspected (`¬·¹×Σεφψᵀᵥ•⁻₀₁₂ₗℕℝℤ←→↓↔∀∃∈∉∏∑∧∨≃≠≤⊢⊤⟨⟩`): standard Lean/Mathlib notation only, zero homoglyphs.
   - `local instance` appears only for section-scoped classical `Fintype` instances on `E →ₗ[ZMod 2] V` and `Submodule (ZMod 2) V` (`L504, L510, L795, L801, L1145, L1151`), none of which enter Section 1 (`CoreDefinitions`) or the conjecture/refutation statements; `Fintype` is a `Subsingleton`, ruling out instance-diamond issues.

---

## 2. Adversarial Statement Faithfulness & Anti-Vacuity Check (PASS)

Every definition in `Section 1 (CoreDefinitions)` (`L54–306`) was compared line-by-line against `CONJECTURE.md` verbatim and independently tested via `lake env lean --stdin`:

1. **Quantifiers, dimensions, and Boolean domain (`L271–278`):**
   - `ConjectureStatement` is `∀ (N : ℕ), 1 ≤ N → ∀ (M : Matrix (Fin N) (Fin N) ℝ), IsBooleanMatrix M → schattenNorm M (6 / 5 : ℝ) ≤ realHalfVolume M`, with `IsBooleanMatrix M := ∀ i j : Fin N, M i j = 0 ∨ M i j = 1`.
   - Matches *"For every positive integer $N \ge 1$ and every Boolean matrix $M \in \{0, 1\}^{N \times N}$, $\mathrm{S}_{\mathbb{R}, 1/2}(M) \ge \|M\|_{S_{6/5}}$"* verbatim.
   - Independently proved definitional/propositional equivalence in `lake env lean --stdin` against the fully unfolded expression with explicit real division `(6 : ℝ) / (5 : ℝ)` (ruling out any `ℕ`-division coercion trap `(6 / 5 : ℕ) = 1`; also verified `(6 / 5 : ℝ) = (12 / 10 : ℝ)`).
2. **Depth-2 synchronous real linear circuits, `nnz`, wire size, and `(1/2)`-volume (`L57–196`):**
   - `Depth2Circuit N` packs `width : ℕ` ($w \in \mathbb{Z}_{\ge 0}$, allowing $w = 0$ where `Fin 0` multiplication yields `0`), `A : Matrix (Fin N) (Fin width) ℝ`, and `B : Matrix (Fin width) (Fin N) ℝ`, with `C.computes M := C.A * C.B = M` (standard real matrix multiplication over `ℝ`, arbitrary unbounded real entries).
   - `nnzVec` / `nnzMat` count nonzero real entries via `Finset.univ.filter (... ≠ 0)`. In `C.halfVolume`, column `A[*, k]` is `fun i => C.A i k` and row `B[k, *]` is `fun j => C.B k j` — row/column indexing is exact.
   - `realWireSize M := sInf { s : ℕ | ∃ C, C.computes M ∧ C.wireSize = s }` and `realHalfVolume M := sInf { r : ℝ | ∃ C, C.computes M ∧ C.halfVolume = r }`. Non-degeneracy of `sInf` is proved unconditionally: `trivial_circuit_computes` (`⟨N, M, 1⟩`) proves nonemptiness for every `M`, and `realHalfVolume_bddBelow` proves lower bound `0`, so `sInf` is the true minimum on `ℕ` and true real infimum on `ℝ` (never returning a junk default value).
   - `one_le_realHalfVolume_of_ne_zero` and `two_le_realWireSize_of_ne_zero` further confirm strictly positive lower bounds for all `M ≠ 0`.
3. **Singular values and Schatten-$p$ norm (`L199–269`):**
   - `singularValue M i := Real.sqrt ((transpose_mul_self_isHermitian M).eigenvalues i)` uses Mathlib's eigenvalues of `Mᵀ * M` with algebraic/geometric multiplicity (proved nonnegative in `transpose_mul_self_eigenvalues_nonneg`, proved equal as a multiset to the descending-sorted `eigenvalues₀` in `schattenNorm_eq_sum_antitone`, and linked to `(Mᵀ * M).charpoly.roots` in `schattenNorm_eq_of_symm_orth_diag`).
   - `schattenNorm M p := (∑ i : Fin N, (singularValue M i) ^ p) ^ (1 / p)` handles zero singular values cleanly (`(0 : ℝ) ^ p = 0` for `p > 0`).
4. **Independent concrete anti-vacuity checks (`lake env lean --stdin`):**
   - Confirmed built-in checks `realHalfVolume_zero_eq` (`S_{ℝ,1/2}(0) = 0`) and `schattenNorm_one_eq` (`‖I_N‖_{S_p} = N^{1/p}`).
   - Independently proved in `lake env lean --stdin` on the non-symmetric rank-1 Boolean matrix `R = !![1, 1; 0, 0]` that `IsBooleanMatrix R`, `schattenNorm R (6 / 5 : ℝ) = Real.sqrt 2`, and `realHalfVolume R ≤ Real.sqrt 2` (matching `CONJECTURE.md` Known Regime 1), and on `M_d 1` (`2 × 2` off-diagonal matrix) that `schattenNorm (M_d 1) 2 = Real.sqrt 2`.

---

## 3. Audit of Main Formalized Theorems & Scope Fidelity (PASS)

1. **Concrete counterexample (`Theorem 1`, `L1695–1798`):**
   - `M_d 11` is explicitly constructed from `M_G 11 X Y := if (X + Y).det ≠ 0 then 1 else 0` on `GMat 11 = Matrix (Fin 11) (Fin 11) (ZMod 2)` reindexed to `Fin (2 ^ 121)` (`Npow 11 = 2 ^ (11 ^ 2) = 2 ^ 121 ≥ 1`, `M_d_isBoolean 11`).
   - `theorem1_concrete_d11` unconditionally proves `(3 : ℝ) ^ (1 / 6 : ℝ) * realHalfVolume (M_d 11) < schattenNorm (M_d 11) (6 / 5 : ℝ)` and `realHalfVolume (M_d 11) < schattenNorm (M_d 11) (6 / 5 : ℝ)`.
   - `refutation_rigidity_tensors_disjointness_vol_r1` and `not_conjecture_rigidity_tensors_disjointness_vol_r1` unconditionally prove the exact existential refutation and `¬ ConjectureStatement`.
2. **Asymptotic refutation (`Theorem 2`, `L1802–2147`):**
   - `theorem2_upper_bound` (`∀ d : ℕ`) and `theorem2_lower_bound` (`∀ d : ℕ, 1 ≤ p → ...`) match `COUNTEREXAMPLE.md` Theorem 2 verbatim.
   - `theorem2_tendsto_wireSize` and `theorem2_tendsto_halfVolume` unconditionally prove `Filter.Tendsto ... Filter.atTop Filter.atTop` for all `1 ≤ p` and `p < 4 / 3`, and `theorem2_refutes_all_p_and_const` unconditionally refutes `c * S_ℝ(M) ≥ ‖M‖_{S_p}` and `c * S_{ℝ,1/2}(M) ≥ ‖M‖_{S_p}` for every `p ∈ [1, 4/3)` and every `c : ℝ`.
3. **Accurate scope note (non-blocking; for `RESULTS.md` clarity):**
   - Formalized unconditionally in Lean 4: Core definitions, Lemma 1 (2-Pascal, Cauchy 2-binomial, `GL_d(𝔽_2)` and subspace counting), Lemma 2 (explicit depth-2 circuit `C_d` with exact `(1/2)`-volume `r(d, 2) · 2^{d^2}` and wire size `2 · r(d, 2) · 2^{d^2}`), Lemma 3 (Walsh–Hadamard orthonormal eigenbasis, exact closed-form `eigVal_G_eq_sum_subspaces`, full-rank `|λ_W| = 2^{C(d, 2)}`, and Schatten-`p` lower bound), **Theorem 1** (`d = 11`, `N = 2^{121}`), exact negation `¬ ConjectureStatement`, and **Theorem 2** (all `p ∈ [1, 4/3)`, all `c : ℝ`, full wire size and `(1/2)`-volume).
   - Auxiliary bonus remarks in `COUNTEREXAMPLE.md` §"Additional Concrete Witnesses" (Lemma 3(3) rank-`(d-1)` eigenvalues, `d = 10` witness, `d = 11`/`12` concrete wire-size witnesses, and `d = 7, p = 5` odd-prime witness) remain in `COUNTEREXAMPLE.md` + `verify.py` and are not claimed by the Lean module header (`L18–46`).
