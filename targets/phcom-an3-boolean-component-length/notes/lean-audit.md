# Lean 4 Fidelity & Soundness Audit — `PhcomAn3BooleanComponentLength.lean` (Pass 2 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #12 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/PhcomAn3BooleanComponentLength.lean` (`1,308` lines, trailing newline at L1309; imported in `lean/OpenMath.lean` L88)
- **Targets & Primary Source Checked:**
  - `targets/phcom-an3-boolean-component-length/TARGET.md`, `PROOF.md`, and `AUDIT.md` (author `verify.py` left unread)
  - Marcus Schaefer & Christopher Umans, *Completeness in the Polynomial-Time Hierarchy: A Compendium* (`https://ovid.cs.depaul.edu/documents/phcom.pdf`, Oct 5, 2008), Problem `[*AN3] BOOLEAN EXPRESSION COMPONENT LENGTH` (p. 18, citing Wagner 1986 `[87]`) and `[L1] ∀∃3SAT` (pp. 2–3).
  - Note: Wagner 1986 (*Acta Informatica* 23(3):325–356) full text is paywalled; verified against `phcom.pdf` p. 18 verbatim.
- **Verdict:** **PASS (Pass 2)** — **0 blocking defects remaining**; all Pass-1 blocking defects (`B1`–`B3`) and optional/minor items (`M1`–`M3`) are cleanly resolved and verified. `51/51` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`, fresh compile `0` errors / `0` warnings.

---

## 1. Pass-2 Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L88):** `git diff lean/OpenMath.lean` adds only L88 `import OpenMath.PhcomAn3BooleanComponentLength` and L89 `import OpenMath.Kullmann160401288Basicn` (both now audited **PASS**).
2. **Build & Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake build OpenMath.PhcomAn3BooleanComponentLength`: exit `0` (`Build completed successfully (6375 jobs)`). Emits only the 4 repo-wide Mathlib `module`-system import warnings (`consider adding module to the start of this file`).
   - `cd lean && lake env lean OpenMath/PhcomAn3BooleanComponentLength.lean`: exit `0`, **0 errors, 0 warnings** (fresh compile from source).
3. **Comment-Stripped Forbidden-Token Scan (`0` unsafe hits):**
   - Stripped all `--` and nested `/- ... -/` comments; scanned for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `eval`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `instance`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`, `Decidable`. Only `eval` matched (`36` occurrences, all `BoolFormula.eval` / helper names; separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit`, or forbidden tokens anywhere in code).
4. **`#print axioms` (`51/51` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - `[propext]` (6): `bitMSB_zero`, `BoolFormula.isConstFreeNNF_isNNF`, `BoolFormula.eval_rename`, `BoolFormula.litCount_rename`, `BoolFormula.constFreeNNF_rename`, `allNegList_constFreeNNF`.
   - `[propext, Quot.sound]` (9): `hasCompGe_iff_sigma2`, `xBits_eq_of_div_eq`, `yBits_eq_of_mod_eq`, `hasCompGe_mono`, `BoolFormula.nodeCount_le_of_constFreeNNF`, `allNegList_litCount`, `noGadgetFormula_litCount`, `redSyntax_litCount`, `redSyntax_constFreeNNF`.
   - `[propext, Classical.choice, Quot.sound]` (36): `eq_zero_of_all_bitMSB_false`, `gBit_eq_true_iff`, `gBit_eq_false_iff`, `valMSB_lt_pow`, `bitMSB_valMSB`, `xBits_of_block`, `yBits_of_suffix`, `theorem1_an3_exact_gap`, `fixed_yes_gadget`, `fixed_no_gadget`, `valMSB_bitMSB`, `mem_lang_iff`, `isConnectedB_eq_true`, `isComponentB_eq_true`, `optCompLen_eq_zero_of_empty`, `exists_component_containing`, `exists_component_card_ge_iff_hasCompGe`, `le_optCompLen_iff_hasCompGe`, `optCompLen_ge_iff_sigma2`, `valLSB_rev_eq_valMSB`, `optCompLen_lsb_eq_msb`, `allNegList_eval`, `noGadgetFormula_eval`, `redSyntax_eval`, `redFormula_zero_component`, `theorem1_an3_syntactic`, `syntactic_fixed_gadgets`, `theorem_epsilon_gap`, `approx_separation_conv1_conv2`, `no_gadget_gap`, `nat_log2_le_real_logb2`, `logb2_ge_three`, `redSyntax_encBitLen_le`, `noGadget_encBitLen_le`, `theorem_lbit_gap`, `no_gadget_lbit_threshold`.
5. **Independent End-to-End Anti-Vacuity Instantiation (`lake env lean --stdin`, exit `0`):**
   - `ψ_yes := BoolFormula.or (.var 0) (.var 1)` (`IsConstFreeNNF`) → `optCompLen 15 (redSyntax 1 12 1 ψ_yes).eval = 8192` (`m = l = 1, K = 2, S₀ = 6, t = 12, N = 15`).
   - `ψ_no := BoolFormula.var 1` (`IsConstFreeNNF`) → `optCompLen 13 (redSyntax 1 10 1 ψ_no).eval = 1` (`m = l = 1, K = 2, S₀ = 5, t = 10, N = 13`).
   - Instantiated `theorem_epsilon_gap` (`2 ≤ ⌈1 / (1/3)⌉`) and `theorem_lbit_gap` (`ε = 1/3, C = 30`).

---

## 2. Pass-2 Resolution of All Pass-1 Defects — **VERIFIED**

| Item | Lines | Status | Verification |
|---|---|---|---|
| **`B1` (Primary-source `L(φ)` / `IsConnected` / `IsComponent` / `OPT` & `valMSB_bitMSB`)** | `L543–732` | **RESOLVED** | Proves `valMSB_bitMSB` (`u < 2^N → valMSB N (bitMSB N u) = u`), `lang N φ`, `mem_lang_iff`, `IsConnected` and `IsComponent` matching `phcom [*AN3]` (p. 18) verbatim, computable `isConnectedB`/`isComponentB` with exact reflection lemmas, `optCompLen` (`= 0` on empty `lang` via `optCompLen_eq_zero_of_empty`), `hasCompGe_mono`, `exists_component_card_ge_iff_hasCompGe` (all `k : ℕ`, incl. `k = 0`), `le_optCompLen_iff_hasCompGe`, and `optCompLen_ge_iff_sigma2` (covering `0 ≤ optCompLen`, `2^N < k → ¬ (k ≤ optCompLen)`, and `1 ≤ k` with `k ≤ 2^N` on RHS, preventing `ℕ`-underflow). |
| **`B2` (Syntactic `BoolFormula`, `litCount`, & `theorem1_an3_syntactic`)** | `L761–1049` | **RESOLVED** | Defines `BoolFormula n` over `{⊤, ⊥, var, ¬, ∧, ∨}`, `eval`, `litCount` (`var ↦ 1`, `not` preserves, `and/or` add, `top/bot ↦ 0`), `nodeCount`, `IsNNF`, `IsConstFreeNNF` (with `nodeCount + 1 ≤ 3 * litCount`), `allNegList`, `noGadgetFormula`, `yesGadgetFormula`, `xyEmbed`, and `redSyntax`. `theorem1_an3_syntactic` proves exact `φ.litCount = ψ.litCount + 1 + N = (K + 1) * S₀`, `N < φ.litCount`, `K * φ.litCount = (K + 1) * t`, `IsComponent (lang N φ.eval) {0}`, `1 ≤ optCompLen`, exact YES `optCompLen = 2^(t + l)`, NO `1 ≤ optCompLen ≤ 2^l - 1`, and `∀ j : Fin N, IsEssential φ.eval j`. `syntactic_fixed_gadgets` proves `litCount` `1` / `s`, `optCompLen = 1`, and essentiality for all variables. Semantic `theorem1_an3_exact_gap` (`L275–288`) remains intact and unchanged. |
| **`B3` (`ε ∈ (0, 1)` exponent gaps, Conv. 1/2, & NO-gadget gap)** | `L1054–1133` | **RESOLVED** | `theorem_epsilon_gap` proves `2 ≤ K = ⌈1/ε⌉`, `(1 - ε) * N < (1 - ε) * φ.litCount < t`, and `(2 : ℝ)^((1 - ε) * N) < (2 : ℝ)^((1 - ε) * φ.litCount) < (2 : ℝ)^t`. `approx_separation_conv1_conv2` proves the promise gap `2^l - 1 < 2^(t+l) / α` and strict separation under Convention 1 (threshold `2^l`) and Convention 2 (threshold `2^(t+l)`) for all `1 ≤ α ≤ 2^t`. `no_gadget_gap` proves `2^((1 - ε) * s) < 2^s`, `1 < 2^s / 2^((1 - ε) * s)`, and `∀ 0 < α < 2^s, 1 < 2^s / α`. |
| **`M1` (Theorem 1(2) binary encoding length `L_bit`)** | `L1137–1306` | **RESOLVED** | Explicit prefix-code bit-length `encBitLen N φ k := φ.nodeCount * (Nat.log 2 (max N 2) + 4) + (Nat.log 2 (max k 2) + 2)` (generously covers 3-bit opcode + `⌊log₂ N⌋ + 1`-bit variable index per node plus binary `k`). `redSyntax_encBitLen_le` (for `IsConstFreeNNF ψ`, subsuming nonempty 3-DNF) and `noGadget_encBitLen_le` (`s ≥ 4`) prove `encBitLen ≤ 30 * t * log₂ t`. `theorem_lbit_gap` proves both `∃ t₀ ≥ 8, L^(1 - ε) < t` and `∃ c > 0, c * (L / log₂ L) < t` (`c = 1 / (2 * C)`). `no_gadget_lbit_threshold` gives `∃ s ≥ 8, (encBitLen s (noGadgetFormula s) (2^s))^(1 - ε) < s`. |
| **`M2` & `M3` (Docstrings, cleanup, LSB-first)** | `L14–48`, `L523`, `L735–756` | **RESOLVED** | Every identifier in the module docstring matches its exact Lean declaration; `zBits` removed; `IsComponent (lang N φ.eval) {0}` exported; `valLSB_rev_eq_valMSB` and `optCompLen_lsb_eq_msb` prove exact equality of the LSB-first language of `φ ∘ Fin.rev` and `lang N φ`. |

---

## 3. Residual Scope Notes (Non-Blocking; For `RESULTS.md` Transparency)

- **Standard complexity-theoretic boundary (`M4`):** Polynomial-time Turing-machine runtime of the reduction, membership/completeness in `Σ_2^p`, and `Σ_2^p`-completeness of `∃∀-3DNF` (Stockmeyer 1976; Wrathall 1976) remain outside Lean, consistent with all other `OpenMath` complexity formalizations.
- **DNF distribution (`Remark 2`):** Not separately formalized (`theorem1_an3_syntactic` applies to arbitrary `BoolFormula (m + l)` and `redSyntax_encBitLen_le` assumes `IsConstFreeNNF`, which subsumes nonempty 3-DNF; Remark 2's distributed-DNF variant uses `S₀ = |ψ| + r + m + l + 1`).
- **Fixed NO-gadget `L_bit / log L_bit` & `fixed_no_gadget`:** `theorem_lbit_gap`'s second conjunct gives `c = 1 / 60` (`C = 30`) directly for `noGadgetFormula s` (`s ≥ 8`) via `noGadget_encBitLen_le` (note `no_gadget_lbit_threshold` explicitly packages the `L^(1 - ε) < s` conjunct). `optCompLen_lsb_eq_msb` proves exact language equality `L_LSB(φ ∘ rev) = L_MSB(φ)`, which immediately implies identical `optCompLen`.
- **Minor arithmetic sanity note:** In `encBitLen`, since `nodeCount ≥ 1`, `encBitLen ≥ 8 ≥ 2`, matching `2 ≤ L` in `theorem_lbit_gap`; `redSyntax_encBitLen_le` also applies without `top`/`bot` (empty 3-DNF `⊥` is handled trivially in `O(1)` time by brute force).

**Final Verdict:** **PASS** — ready for Gate 5 coordinator approval as **`Lean-checked`** (Lean #12).
