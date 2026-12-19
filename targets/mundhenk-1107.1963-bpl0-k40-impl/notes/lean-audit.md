# Lean 4 Fidelity & Soundness Audit — `Mundhenk11071963Bpl0K40Impl.lean` (Lean #16 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #16 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Mundhenk11071963Bpl0K40Impl.lean` (`540` lines, read in full; imported in `lean/OpenMath.lean` L92)
- **Target & Primary Source Checked:**
  - `targets/mundhenk-1107.1963-bpl0-k40-impl` (`RESULTS.md` L11252–11265; author `verify.py` left unread)
  - Martin Mundhenk and Felix Weiss, *"Intuitionistic implication makes model checking hard"*, `arXiv:1107.1963v3` / *LMCS* 8(2:3):1–25 (2012), `tools/.arxiv_cache/eprint/1107.1963/2-Preliminaries.tex` (implicational fragments & `GT'` L274–304, `ASAGAP` L364–378).
  - Checked `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `0` hits for `mundhenk|bpl0|k40|asagap|godeltarski|basicpropositional`.
- **Verdict:** **PASS** — `0` blocking defects, `24/24` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`, fresh compile `0` errors / `0` warnings, exact fidelity to `arXiv:1107.1963v3` definitions of `BPL_0^⇒`, `K4_0^→`, `GT'`, and `ASAGAP`.

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L92):** `import OpenMath.Mundhenk11071963Bpl0K40Impl`.
2. **Build & Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake build OpenMath.Mundhenk11071963Bpl0K40Impl`: exit `0` (`Build completed successfully (6371 jobs)`). Emits only the 3 repo-wide Mathlib `module`-system import warnings.
   - `cd lean && lake env lean OpenMath/Mundhenk11071963Bpl0K40Impl.lean`: exit `0`, **0 errors, 0 warnings** (fresh compile from source).
3. **Comment-Stripped Forbidden-Token Scan (`0` unsafe hits):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`. Separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit` directives.
   - All `32` `eval` hits are `Bpl0Imp.eval` / `Modal0.eval`.
   - Both `instance` declarations are completely benign: `Fintype Gadget` (L175–177, explicit 5-element set) and `instDecidableBplEval` (L512–518, computable structural recursion over `Bpl0Imp`).
4. **`#print axioms` (`24/24` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - No axioms (3): `gtTrans_eval`, `bpl_eval_top`, `frame_nonempty`.
   - `[propext]` (5): `gtTrans_size`, `ASAGAP.apath_top`, `eval_gamma1`, `eval_gamma2`, `eval_delta`.
   - `[propext, Quot.sound]` (7): `ASAGAP.apath_odd`, `ASAGAP.apath_even`, `pseudoEdge_sl_lt`, `frameRel_transitive`, `thetaD_size`, `eval_beta2`, `eval_thetaD`.
   - `[propext, Classical.choice, Quot.sound]` (9): `card_gadget`, `card_frame_states`, `psiD_size_le`, `psi_size_le`, `eval_beta1`, `eval_psiD_iff`, `theorem_bpl0_imp_reduction`, `theorem_k40_imp_reduction`, `asagap_nonvacuous`.
5. **Non-Vacuity (`asagap_nonvacuous`, L521–538):**
   - Explicitly exhibits both a YES instance (`Fin 2`, `m = 2`, `0 → 1`) and a NO instance (`Fin 3`, `m = 2`, `0 → 2`, `t = 1`) of `ASAGAP` (note `asagap_nonvacuous` feeds directly into both main reduction theorems).

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `Bpl0Imp`, `Bpl0Imp.eval` | `L39–55` | **Exact** | Matches `2-Preliminaries.tex` L276: `φ ::= ⊥ | (φ ⇒ φ)` with standard Visser BPL semantics over transitive frames (no reflexivity): `u ⊨ ⊥ := False`, `u ⊨ α ⇒ β := ∀ v, R u v → v ⊨ α → v ⊨ β`. |
| `K40Imp`, `Modal0`, `Modal0.eval`, `toModal`, `gtTrans` | `L58–89` | **Exact** | Matches `2-Preliminaries.tex` L284–297: strictly implicational modal fragment `φ ::= ⊥ | □(φ → φ)` embedded via `K40Imp.toModal` into standard full modal Kripke semantics `Modal0.eval` (`⊥`, `→`, `□`), and `gtTrans` is `GT'` (`⊥ ↦ ⊥`, `α ⇒ β ↦ □(GT'(α) → GT'(β))`). |
| `ASAGAP`, `apath` | `L113–139` | **Exact** | Matches `2-Preliminaries.tex` L365–371: `m ≥ 2` even slices `1..m`, edges strictly `i → i + 1`, every node with `sl u < m` has out-degree `≥ 1`, `s ∈ V_1`, `t ∈ V_m`; `apath` checks `w = t` at slice `m`, `∃` at odd slices, `∀` at even slices `< m`. |
| `frameRel`, `frameRel_transitive`, `card_frame_states` | `L200–230` | **Exact** | Adjoins 5 gadget states `W = {a_1, a_2, b, c_1, c_2}`, pseudo-transitive closure on `V`, `R_W = {(a_2, a_1), (c_2, c_1), (c_2, b), (b, b)}`, `V → {c_1, c_2, b}`, and `(V \ {t}) → {a_1, a_2}`. Proves transitivity and `|V ⊕ Gadget| = |V| + 5` (nonempty). |
| `theorem_bpl0_imp_reduction` | `L490–497` | **Exact** | Transitivity, `|V| + 5`, `(psi G.m).size ≤ 2 m^2 + 12 m + 15`, and `Bpl0Imp.eval (frameRel G) (psi G.m) (.inl G.s) ↔ ¬ G.apath G.s`. |
| `theorem_k40_imp_reduction` | `L503–509` | **Exact** | Transitivity, `|V| + 5`, `(gtTrans (psi G.m)).size ≤ 2 m^2 + 12 m + 15`, and `Modal0.eval (frameRel G) (gtTrans (psi G.m)).toModal (.inl G.s) ↔ ¬ G.apath G.s`. |

---

## 3. Non-Blocking Transparency Notes

1. **`M1` — `K40Imp.size` vs `Modal0` node count:** `K40Imp.size` (L82–84) counts each `boxImp` connective as 1 node (giving `≤ 2 m^2 + 12 m + 15`); in expanded `Modal0` (`□` and `→` separately), each `boxImp` expands to 2 nodes, so the expanded tree size is `≤ 2 * (psi G.m).size ≤ 4 m^2 + 24 m + 30` (still quadratic). Also `m ≤ |V|` follows directly from `hs`, `out_pos`, and `edge_sl`.
2. **`M2` — Standard complexity-theoretic boundary (header L30–31):** Logspace TM computability of the reduction, `P`-completeness of `ASAGAP` (`lemma:ASAGAP-P-complete`), and `P`-membership of `FE(K)` (`thm:FisherLadner`) remain outside the Lean kernel. All original `RESULTS.md` exclusions (finite tree semantics, `FE(S4_i^→)`/`FE(S4.2_i^→)`) remain unchanged.
