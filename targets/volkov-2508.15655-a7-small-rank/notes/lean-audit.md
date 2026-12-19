# Lean 4 Fidelity & Soundness Audit — `Volkov250815655A7SmallRank.lean` (Lean #14 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #14 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Volkov250815655A7SmallRank.lean` (`1,125` lines, trailing newline at L1126; imported in `lean/OpenMath.lean` L90)
- **Targets & Primary Source Checked:**
  - `targets/volkov-2508.15655-a7-small-rank/TARGET.md`, `PROOF.md`, and `RESULTS.md` (L9905–9918) (author `verify.py` left unread)
  - M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026), `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`, §2 Item **A7** (L423–433).
  - Checked `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `0` hits for `cerny|synchroniz|resetthreshold|smallrank|volkov` (matching `#833`/`#855`).
- **Verdict:** **PASS** — `0` blocking defects on all Class A7 theorems (`theorem1_Ark_exact`, `stepA_single_cycle`, `corollary1_class_A7_circular`, `corollary2_class_A7_all_n`), `30/30` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`, fresh compile `0` errors / `0` warnings. See non-blocking transparency/tightening note `M1` on bonus `corollary3_pin_log_class`.

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L90):** `git diff lean/OpenMath.lean` adds strictly L90 `import OpenMath.Volkov250815655A7SmallRank`.
2. **Build & Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake build OpenMath.Volkov250815655A7SmallRank`: exit `0` (`Build completed successfully (6371 jobs)`). Emits only the 4 repo-wide Mathlib `module`-system import warnings (`consider adding module to the start of this file`).
   - `cd lean && lake env lean OpenMath/Volkov250815655A7SmallRank.lean`: exit `0`, **0 errors, 0 warnings** (fresh compile from source).
3. **Comment-Stripped Forbidden-Token Scan (`0` unsafe hits):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `eval`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`. Separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit` directives.
   - The sole `instance` (`L211–212`) is `Decidable (inArc p q x)` via `unfold inArc; infer_instance` (completely benign).
4. **`#print axioms` (`30/30` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - `[propext]` (2): `repeatBlock_length`, `resetWord_length`.
   - `[propext, Quot.sound]` (11): `evalWord_nil`, `evalWord_cons`, `evalWord_append`, `evalWord_a_rep`, `Ark_strongly_connected`, `resetWord_stage`, `resetWord_resets`, `embR_blockStep`, `evalB_lt`, `evalB_resetWord`, `stepA_single_cycle`.
   - `[propext, Classical.choice, Quot.sound]` (17): `stepA_bijective`, `stepC_image`, `stepC_image_card`, `arcCost_pos`, `coverPairs_nonempty`, `phi_nonneg`, `phi_le_arcCost`, `claim1_phi_univ`, `claim2_step_bound`, `phi_le_word_length`, `Ark_reset_length_ge`, `theorem1_Ark_exact`, `corollary1_class_A7_circular`, `stepB_c_image_card`, `evalB_reset_length_ge`, `corollary2_class_A7_all_n`, `corollary3_pin_log_class`.
5. **Independent Anti-Vacuity Instantiation (`lake env lean --stdin`, exit `0`):**
   - Instantiated `corollary1_class_A7_circular` at `r = 3, k = 2` (`n = 7`, `27 ≤ 36`, exact rank `3`, synchronizing word length `15`).
   - Instantiated `corollary2_class_A7_all_n` at `n = 6` and `n = 100`, and `corollary3_pin_log_class` at `n = 4` and `n = 16`.

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `stepA`, `stepC`, `step`, `evalWord` | `L41–58` | **Exact** | Binary total DFA on `Fin (k * r + 1)` over `Bool` (`true = a`, `false = c`): `i · a = (i + 1) % n`, `i · c = i % r` (`r ≥ 2, k ≥ 1`). Standard left-to-right `List.foldl`. |
| `stepA_single_cycle` | `L1102–1123` | **Exact** | Proves `a` acts transitively on `Fin n` with exact period `n` (single `n`-cycle, i.e., circular DFA). |
| `theorem1_Ark_exact` | `L875–886` | **Exact** | For all `r ≥ 2, k ≥ 1` (`r - 1 ≥ 1`, no `ℕ`-subtraction underflow): exact `|Q · c| = r`, strong connectivity (`∀ i j, ∃ w, evalWord i w = j`), synchronizing word `w` of length `(r - 1) * n + 1` mapping all states to `0`, and universal lower bound `(r - 1) * n + 1 ≤ w.length` over **all** `w : List Bool` and **all** target states `q₀ : Fin n`. |
| `corollary1_class_A7_circular` | `L893–903` | **Exact** | For all `r ≥ 2, k ≥ 1` with `r ^ 3 ≤ 6 * (k * r)` (exact integer form of `r ≤ ∛(6n - 6)` since `n = k * r + 1`, `6n - 6 = 6kr ≥ 12`, no underflow; strictly tighter than `PROOF.md`'s `k ≥ ⌈(r^3+6)/(6r)⌉`): exports `r ^ 3 ≤ 6 * n - 6` plus all four conjuncts of `theorem1_Ark_exact`. |
| `stepB`, `evalB`, `corollary2_class_A7_all_n` | `L907–915`, `L993–1046` | **Exact** | For every `n ≥ 6`, exhibits `r ≥ 2` maximal (`r ^ 3 ≤ 6 * n - 6 < (r + 1) ^ 3`), `k ≥ 1`, `k * r + 1 ≤ n`, `n - r + 1 ≤ k * r + 1` (no underflow since `r ≤ n - 1`), binary total DFA `B_{r, k, n}` on `Fin n` with `|Q · c| = r`, exact `rt = (r - 1) * (k * r + 1) + 1`, and `(r - 1) * (n - r + 1) + 1 ≤ (r - 1) * (k * r + 1) + 1`. |
| `corollary3_pin_log_class` | `L1051–1099` | **Exact (see `M1`)** | For every `n ≥ 4` with `r = 1 + Nat.log 2 n`, exports `2 ≤ r`, `k ≥ 1`, `k * r + 1 ≤ n`, `2 ^ (r - 1) ≤ n < 2 ^ r`, `|Q · c| = r`, and exact `rt(B_{r, k, n}) = (r - 1) * (k * r + 1) + 1`. |

All 10 declarations named in the module docstring (`L16–33`) match their exact Lean identifiers.

---

## 3. Non-Blocking Transparency Notes

1. **`M1` — Exported lower bound on `k` in bonus `corollary3_pin_log_class` (`L1051–1061`):** Unlike `corollary2_class_A7_all_n` (`L997`, `L1004`), the *return type* of `corollary3_pin_log_class` existentially quantifies `k ≥ 1` with `k * r + 1 ≤ n` without re-exporting `n - r + 1 ≤ k * r + 1` or `(r - 1) * (n - r + 1) + 1 ≤ (r - 1) * (k * r + 1) + 1` (even though the proof body sets `let k := (n - 1) / r` at `L1091` and already proves `hr_le_n1 : r ≤ n - 1`, and the docstring accurately describes the exported type as `rt(B_{r, k, n}) = (r - 1) * m + 1`). From the signature alone `k = 1` would satisfy the existential. When upgrading `RESULTS.md`, either note explicitly that Pin's `n - r + 1 ≤ k * r + 1` lower bound holds for the proof's `k = ⌊(n - 1)/r⌋` witness (and exported helpers `stepB_c_image_card`/`evalB_resetWord`/`evalB_reset_length_ge`) rather than in `corollary3_pin_log_class`'s existential type, or have `@c-lean` add the 5-line `n - r + 1 ≤ k * r + 1` conjunct (matching `L997`/`L1037–1041`).
2. **`M2` — Real-valued asymptotics & circularity bundling:** Real-valued `Filter.Tendsto` limits `(6^{1/3} - o(1)) n^{4/3}` and `(1 - o(1)) n log₂ n` are not separately stated; they follow directly from the formalized exact finite integer inequalities `r^3 ≤ 6n - 6 < (r + 1)^3`, `2^{r-1} ≤ n < 2^r`, `n - r + 1 ≤ m`, and `rt = (r - 1) m + 1`. Similarly, `stepA_single_cycle` is proved as a standalone lemma on the same `evalWord r k hr hk` rather than a 5th conjunct inside `theorem1_Ark_exact`.
3. **`M3` — Original report scope (unchanged from `RESULTS.md`):** Non-SC padding in `corollary2_class_A7_all_n` when `n ≢ 1 (mod r)` and the remaining gap between `Ω(n^{4/3})` and Berlinkov–Szykuła's `(n - 1)^2` upper bound remain as stated in `RESULTS.md`.
