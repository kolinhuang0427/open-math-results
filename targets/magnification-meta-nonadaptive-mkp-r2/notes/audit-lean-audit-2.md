# Independent Blind Pro Lean 4 Audit — `magnification-meta-nonadaptive-mkp-r2`

- **Auditor:** `audit-2` (Pro, independent & blind to author commentary)
- **Audited UTC:** `2026-12-01T10:06:34Z`
- **Target:** [`targets/magnification-meta-nonadaptive-mkp-r2/TARGET.md`](../TARGET.md)
- **Primary Source:** [`watch/snapshots/open-conjectures/conjectures/magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md`](../../../watch/snapshots/open-conjectures/conjectures/magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md) (commit `63ab8e4b32124d356c09c4c80e429758b8965359`)
- **Audited Lean Files:**
  - [`lean/OpenMath/MagnificationMetaNonadaptiveMkpR2.lean`](../../../lean/OpenMath/MagnificationMetaNonadaptiveMkpR2.lean) (`1,604` lines)
  - [`lean/OpenMath.lean`](../../../lean/OpenMath.lean) (`58` lines; `import OpenMath.MagnificationMetaNonadaptiveMkpR2` at `L56`)
- **Written Proof & Checker Reports Read:**
  - [`targets/magnification-meta-nonadaptive-mkp-r2/COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md)
  - [`targets/magnification-meta-nonadaptive-mkp-r2/notes/check-2-lean.md`](check-2-lean.md)
  - [`targets/magnification-meta-nonadaptive-mkp-r2/AUDIT.md`](../AUDIT.md) (prior written-proof audit by `audit-1`)
- **Blindness Attestation:** Did **not** read `notes/attack-*`, `notes/scout-*`, or `notes/lean-formalization.md`.

---

## VERDICT: PASS

- **Blocking defects:** `0`
- **Recommended Label (per `CHARTER.md`):** **`Lean-checked`** (no `sorry`, no `native_decide`, no custom axioms, strictly `[propext, Classical.choice, Quot.sound]` across all verified declarations; upgrades the prior `written proof, internally audited` entry in `RESULTS.md`; not external peer review).
- **One-command verification:**
  ```bash
  export PATH="$HOME/.elan/bin:$PATH" && cd lean && lake env lean OpenMath/MagnificationMetaNonadaptiveMkpR2.lean && lake env lean OpenMath.lean
  ```

---

## 1. Direct Lean Typecheck, Build, Axiom & Token Audit (PASS)

1. **Direct elaboration & build (independently executed by `audit-2`):**
   - `cd lean && lake env lean OpenMath/MagnificationMetaNonadaptiveMkpR2.lean` → **exit `0`**, `0` errors, `0` warnings.
   - `cd lean && lake env lean OpenMath.lean` → **exit `0`**, `0` errors, `0` warnings.
   - `cd lean && lake build OpenMath.MagnificationMetaNonadaptiveMkpR2` → **exit `0`** (`Build completed successfully (4671 jobs).`, only standard Mathlib `consider adding module` import notices).
   - `git diff --stat bce88b64..7650d676 -- lean/` → only `lean/OpenMath/MagnificationMetaNonadaptiveMkpR2.lean` (`+1604`) and the single import line `import OpenMath.MagnificationMetaNonadaptiveMkpR2` in `lean/OpenMath.lean` (`+1`) were added; zero changes to `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, or other modules.
2. **Axiom verification (17 exported declarations checked):**
   - All 11 `#print axioms` declarations at `L1592–1602` (`involutionNumber_add_two`, `involutionNumber_div_factorial`, `lemma5_involution_bound`, `lemma6_exp_one_bounds`, `lemma1_selector_card`, `lemma2_induced_matching`, `lemma3_indepNum_ge`, `lemma4_balancedPerms_ge`, `concrete_witness_refutation`, `refutation_magnification_meta_nonadaptive_mkp_r2`, `not_conjecture_magnification_meta_nonadaptive_mkp_r2`) depend strictly on **`[propext, Classical.choice, Quot.sound]`**.
   - Independently verified via `lake env lean --stdin` that `isIndependentSet_iff_exists_decoder`, `involutionNumber_le_independenceNumber_singleton`, `lemma4_half_factorial`, `codeSpace_card_le` depend strictly on `[propext, Classical.choice, Quot.sound]`, and `witnessN_eq`, `witnessT_eq` depend strictly on `[propext]`.
3. **Comment-stripped forbidden-token & character scan:**
   - Independent Python lexer stripping nested `/- ... -/` block comments, `--` line comments, and string literals across `MagnificationMetaNonadaptiveMkpR2.lean` (`1,604` lines) and `OpenMath.lean` (`58` lines) found **`0` hits** for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `opaque`, `ofReduceBool`, `trustCompiler`, `partial`, `set_option`, `macro`, `syntax`, `elab`, `notation`, `local instance`.
   - `decide` appears `13` times (`L143–147`, `L1409`, `L1491`, `L1501`, `L1503`, `L1548`, `L1569`, `L1571`): all `13` are standard kernel reductions of small natural-number facts (`I_0..I_4`, `58!`, `C(16, 2) = 120`, `16 * 512 = 8192`, `2 ≤ 16`, `1 ≤ 10`, `32 = 2^5`, `13 + 44 * 114 ≤ 5 + 10 * 512`, `0 < 2`).
   - Non-ASCII code characters inspected (`¬·×ˢΣΦαβπστφ₀ℕℝ←→↓↔↥∀∃∅∈∉∑∧≃≠≤⊆⊢▸⟨⟩`): standard Lean/Mathlib notation only, zero homoglyphs.

---

## 2. Adversarial Statement Faithfulness & Anti-Vacuity Check (PASS)

Every definition in `Section 1 (CoreDefinitions)` (`L53–166`) was checked verbatim against `CONJECTURE.md` and independently tested via `lake env lean --stdin` (`EXIT_SANITY=0`, `0` errors/warnings):

1. **Domain, selector, conflict graph, and involution numbers (`L57–140`):**
   - `[N] := Fin N` and `S_N := Equiv.Perm (Fin N)` match $\{0, \dots, N-1\}$ and all $N!$ bijections verbatim.
   - `IsTQuerySelector T φ := ∀ y : Fin N, (φ y).card ≤ T` with `2 ≤ N`, `1 ≤ T`, `T ≤ N - 1` matches $\varphi : [N] \to \binom{[N]}{\le T}$ verbatim (`N - 1` cannot underflow because `2 ≤ N`).
   - `conflictGraph φ : SimpleGraph (Equiv.Perm (Fin N))` defines `Adj π τ := π ≠ τ ∧ ∃ y : Fin N, (∀ x ∈ φ y, π x = τ x) ∧ π.symm y ≠ τ.symm y`, matching `CONJECTURE.md` Def. 2 (`GGK24` Def. 4.1) verbatim, using strictly forward queries `π x = τ x` and exact inverse `π.symm y ≠ τ.symm y` (with `isIndependentSet_iff_exists_decoder` proving equivalence with deterministic decoders $R_y$).
   - `involutionNumber N := (Finset.univ.filter (fun π : Equiv.Perm (Fin N) => π * π = 1)).card`, with `perm_mul_self_eq_one_iff` proving `π * π = 1 ↔ ∀ x, π (π x) = x`, exact small values `I_0..I_4 = 1, 1, 2, 4, 10`, recurrence `involutionNumber_add_two`, and exact closed-form ratio `involutionNumber_div_factorial`.
   - `ConjectureStatement` is the exact integer inequality over `ℕ`:
     ```lean
     ∀ (N T : ℕ), 2 ≤ N → 1 ≤ T → T ≤ N - 1 →
       ∀ (φ : Fin N → Finset (Fin N)), IsTQuerySelector T φ →
         2 ^ N * (independenceNumber φ) ^ 2 ≤ (involutionNumber N) ^ 2 * (T + 1) ^ N
     ```
2. **Adversarial verification of `SimpleGraph.indepNum` and full statement equivalence (`lake env lean --stdin`):**
   - Independently proved in Lean that for every `φ : Fin N → Finset (Fin N)`, `independenceNumber φ` is **both** attained by an actual finite independent set (`∃ B : Finset (Equiv.Perm (Fin N)), IsIndependentSet φ B ∧ B.card = independenceNumber φ`) and upper-bounds every independent set (`∀ B, IsIndependentSet φ B → B.card ≤ independenceNumber φ`), ruling out any `SimpleGraph.indepNum` degeneracy or overestimation loophole.
   - Independently proved `ConjectureStatement` is logically equivalent to the completely unfolded universal statement over all `B : Finset (Equiv.Perm (Fin N))` satisfying the raw decoder-uniqueness condition `(∀ π ∈ B, ∀ τ ∈ B, ∀ y, (∀ x ∈ φ y, π x = τ x) → π.symm y = τ.symm y)` and the raw involution count `{π | ∀ x, π (π x) = x}.card`.
3. **Independent concrete small-case anti-vacuity checks (`lake env lean --stdin`):**
   - Verified built-in `T = 1` check `involutionNumber_le_independenceNumber_singleton`.
   - Independently proved exact small-case `independenceNumber` values matching `CONJECTURE.md`:
     - Empty selector (`0` queries) on `Fin 2`: `independenceNumber = 1`.
     - Identity selector (`φ(y) = {y}`, `T = 1`) on `Fin 2`: `independenceNumber = 2 = I_2`.
     - `(N - 1)`-query selector (`φ(y) = univ.erase y`, `T = 2`) on `Fin 3`: `independenceNumber = 6 = 3!`.

---

## 3. Audit of Formalized Proof & Scope Fidelity (PASS)

1. **Soundness of Lean's streamlined bounds vs `COUNTEREXAMPLE.md`:**
   - In Section 3 (`L736–801`), Lean uses the superset `CodeSpace m kmax := { S : Finset (Fin m × Fin m) // S.card ≤ kmax }` (`|CodeSpace| ≤ (kmax + 1) * m^(2 * kmax)`) in place of the partial-bijection subset $\mathcal{U}$ of `COUNTEREXAMPLE.md`. Since `crossBlock π a b` has cardinality `≤ kmax` for `π ∈ balancedPerms`, using a larger alphabet yields a strictly more conservative lower bound on `α(G_φ)` that still cleanly refutes the conjecture via elementary kernel-checked inequalities (`87 * |CodeSpace| ≤ 32 * (2^10)^512`, `2^10 * 11^16 ≤ 17^16`, `17 * (87 * (T + 1)) ≤ 11 * (64 * N)`, `16 * 512 = 8192`).
   - Similarly, Section 4 (`L1183–1221`, `L1400–1451`) establishes the conservative analytical tail criterion `2 * |H| * m^r ≤ r! * K^r → N! ≤ 2 * |𝒮|`, avoiding 729k-bit kernel arithmetic while preserving full mathematical soundness and exact witness parameters `(C, n, μ, k_max) = (16, 10, 16, 57)`.
2. **Concrete witness & exact negation (`L1513–1587`):**
   - Verified `witnessN = 16 ^ 11 * 15 ^ 10 = 10144540954460160000000000`, `witnessT = 16 * 15 ^ 10 * (16 ^ 10 - 15 ^ 10) = 4824130186332718593750000`, `1 ≤ witnessT`, and `2 * witnessT < witnessN` (`T < N / 2`).
   - `concrete_witness_refutation`, `refutation_magnification_meta_nonadaptive_mkp_r2`, and `not_conjecture_magnification_meta_nonadaptive_mkp_r2` unconditionally refute `ConjectureStatement` with zero extra hypotheses.
3. **Accurate scope note (for `RESULTS.md` clarity):**
   - Formalized unconditionally in Lean 4: verbatim Core definitions, exact involution recurrence and formula, Lemmas 1–6, explicit concrete witness at `(C, n, μ, k_max) = (16, 10, 16, 57)` (`N = 16^{11} · 15^{10}`, `T = 16 · 15^{10} · (16^{10} - 15^{10}) < N / 2`), and exact negation `¬ ConjectureStatement`.
   - The expository asymptotic remark in `COUNTEREXAMPLE.md` Section 5 ($S_{\mathrm{sna}}(N, cN) = o(N)$ across linear $c \in (0, 2/e)$) is outside the main refutation theorem and not claimed by the Lean module header; fixed-$T = 2$ remains open as noted in `COUNTEREXAMPLE.md` and `RESULTS.md`.
