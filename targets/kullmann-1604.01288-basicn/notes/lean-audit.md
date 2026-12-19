# Lean 4 Fidelity & Soundness Audit — `Kullmann160401288Basicn.lean` (PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Kullmann160401288Basicn.lean` (`1,190` lines, trailing newline at L1191; imported in `lean/OpenMath.lean` L89)
- **Targets & Primary Sources Checked:**
  - `targets/kullmann-1604.01288-basicn/TARGET.md`, `PROOF.md`, and `AUDIT.md` (author `verify.py` left unread)
  - Oliver Kullmann & Xishun Zhao, *"Unsatisfiable hitting clause-sets with three more clauses than variables"*, `arXiv:1604.01288v1` (`tools/.arxiv_cache/eprint/1604.01288/main.tex`, §1 `L1865–1890`, `def:maxvarhitdef`, `con:basicn`, `exp:uhit12`)
  - Oliver Kullmann & Xishun Zhao, *"Bounds for variables with few occurrences in conjunctive normal forms"*, `arXiv:1408.0629v5` (`tools/.arxiv_cache/eprint/1408.0629/main.tex`, §15.4 `L4737–4749`, `con:finhit`, plus isomorphism sign-flip convention `L4277`)
- **Verdict:** **PASS** — `0` blocking defects, `0` soundness/axiom/vacuity issues, `23/23` declarations strictly `[propext, Classical.choice, Quot.sound]`, fresh compile `0` errors / `0` warnings. Faithfully and unconditionally formalizes `con:basicn` (`maxnhitdef(1) = 0`, `maxnhitdef(k) ≤ 5k - 6` for `k ≥ 2`) and `con:finhit` (finitely many isomorphism types).

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L89):** Imports `OpenMath.Kullmann160401288Basicn`. *(Staging note for Gate 5 / `@c-clk`: `git diff lean/OpenMath.lean` currently also contains L88 `import OpenMath.PhcomAn3BooleanComponentLength` [Pass-1 FAIL, `#761`]; stage only L89 unless `PhcomAn3BooleanComponentLength` has cleared Pass-2 audit.)*
2. **Build & Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake build OpenMath.Kullmann160401288Basicn`: exit `0` (`Build completed successfully (6371 jobs)`). Emits only the 5 repo-wide Mathlib `module`-system import warnings (`consider adding module to the start of this file`).
   - `cd lean && lake env lean OpenMath/Kullmann160401288Basicn.lean`: exit `0`, **0 errors, 0 warnings** (fresh check from source).
3. **Comment-Stripped Forbidden-Token Scan (`0` unsafe hits):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `eval`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`.
   - The sole `instance` (`L59–61`) is `Decidable (C.FalsifiedBy α)` via `inferInstanceAs (Decidable (∀ l ∈ C, α l.1 ≠ l.2))` (completely benign).
4. **`#print axioms` (`23/23` declarations strictly `[propext, Classical.choice, Quot.sound]`):**
   - `varClauses_eq_union`, `disjoint_litClauses`, `varClauses_nonempty`, `falsifyingSet_nonempty`, `falsifyingSet_disjoint`, `falsifyingSet_biUnion_univ`, `wIP_add_left`, `wIP_smul_left`, `wIP_sum_left`, `wIP_symm`, `wIP_self_pos`, `linearIndependent_of_wIP_orthogonal`, `zProd_flip`, `sum_falsifyingSet_zProd`, `lemma1_disjoint_orthogonality`, `lemma2_matching_bound`, `lemma3_empty_slot_bound`, `theorem_basicn_bound`, `relabelClauseSet_uhitns`, `corollary_finhit_finitely_many_types`, `uhitns_singleton_empty`, `card_falsifyingSet_mul`, `theorem_basicn_bound_source`.
5. **Independent Anti-Vacuity Instantiation (`lake env lean --stdin`, exit `0`):**
   - Verified `IsUHITns ({∅} : Finset (Clause ℕ))` (`k = 1`, `n = 0`) and `IsUHITns D3` (`D3 = {{1,2,3}, {-1,-2,-3}, {-1,2}, {-2,3}, {-3,1}}` from `1604.01288v1` `exp:uhit12`, on infinite ambient type `U = ℕ`, `n = 3`, `m = 5`, `δ = 2`) and instantiated `theorem_basicn_bound_source` directly on `D3`.
   - Verified `UHITns D2Fin` (`D2` on `Fin 2`, `n = 2`, `m = 4`, `δ = 2`) and instantiated `corollary_finhit_finitely_many_types 2` yielding `n : Fin 5` and `e : Fin 2 ≃ Fin n.val` preserving `UHITns` and `card = 4`.

---

## 2. Primary-Source & Definition-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `Lit`, `Lit.neg`, `Clause`, `IsClashFree`, `FalsifiedBy`, `litClauses`, `varClauses` | `L43–68` | **Exact** | Finite clash-free sets of signed variables `V × Bool`; `FalsifiedBy` requires `α l.1 ≠ l.2` for all `l ∈ C`. Exact match to `1604.01288v1` §1 and `PROOF.md` §1. |
| `UHITns` | `L71–75` | **Exact** | Clash-free, pairwise hitting, unsatisfiable over `V → Bool`, and `≥ 2` positive + `≥ 2` negative occurrences for every `v : V` (forcing `var(F) = V` and, by `disjoint_litClauses`, `≥ 4` distinct clauses per variable). |
| `varsOf`, `IsUHITns` | `L985–995` | **Exact** | Polymorphic over arbitrary `[DecidableEq U]` (including infinite/uncountable `U`). Uses exact `varsOf F = F.biUnion (fun C => C.image Prod.fst)` and exact rational weight sum `∑ C ∈ F, ((2 : ℚ)⁻¹) ^ C.card = 1`, matching `1604.01288v1` `L1867` verbatim. Rules out `F = ∅` (`0 ≠ 1`), accepts `{∅}` (`2^0 = 1`), and rules out `∅ ∈ F` with `|F| ≥ 2`. |
| `lemma1_disjoint_orthogonality` | `L280–312` | **Exact** | Uses `wIP F f g = ∑ C ∈ F, |B(C)| * f C * g C` over `ℚ` (positive `2^n` scaling of `⟨f, g⟩_w`); proves `wIP (u_S) (u_T) = 0` for disjoint `S, T` with `(S ∪ T).Nonempty`. |
| `IsGEdge`, `IsMatching`, `lemma2_matching_bound` | `L315–571` | **Exact** | Exact overlap-non-containment graph `G` (`PROOF.md` L44–46) and pairwise vertex-disjoint matching `M : Fin t → V × V`. Proves `1 + Fintype.card V + t ≤ F.card` via `LinearIndependent.fintype_card_le_finrank` on `Unit ⊕ V ⊕ Fin t → ({C // C ∈ F} → ℚ)`. |
| `lemma3_empty_slot_bound` | `L577–774` | **Exact** | Proves `2 * (I.card + 1) ≤ F.card` for any nonempty independent set `I` in `G` via laminar rooted forest and pairwise-disjoint empty-slot clause-sets. |
| `theorem_basicn_bound` | `L784–890` | **Exact** | Proves `Fintype.card V < F.card` (ruling out `ℕ`-subtraction underflow and `δ ≤ 0`), `F.card - Fintype.card V = 1 → Fintype.card V = 0 ∧ F = {∅}`, and `2 ≤ F.card - Fintype.card V → Fintype.card V ≤ 5 * (F.card - Fintype.card V) - 6` (since `k ≥ 2 ⇒ 5k ≥ 10 > 6`, no underflow). |
| `theorem_basicn_bound_source` | `L1073–1188` | **Exact** | Proves the exact bridge `IsUHITns F → UHITns F'` on `V = {v // v ∈ varsOf F}` via `card_falsifyingSet_mul` (`L997`, `|B(C)| * 2^|C| = 2^|V|`), transferring all three conclusions to `(varsOf F).card` and `F.card` over arbitrary ambient `U`. |
| `relabelClauseSet_uhitns`, `corollary_finhit_finitely_many_types` | `L893–968` | **Exact** | For every `k ≥ 1` and `UHITns F` with `F.card - |V| = k`, produces `n : Fin (N_k + 1)` (`N_1 = 0`, `N_k = 5k - 6`) and bijection `e : V ≃ Fin n.val` with `UHITns (relabelClauseSet e F)` and `(relabelClauseSet e F).card = F.card` (hence deficiency `k`). Pure variable renaming is strictly finer than Kullmann–Zhao's sign-flip + renaming isomorphism (`1408.0629v5` `L4277`), so finiteness of isomorphism types follows immediately (every representative lives in the finite sigma type `Σ n : Fin (N_k + 1), Finset (Clause (Fin n.val))`). |
| `uhitns_singleton_empty` | `L971–980` | **Exact** | Witnesses attainment `maxnhitdef(1) = 0` via `{∅}` on `Fin 0` (`δ = 1`, `n = 0`). |

All 7 declarations referenced in the module docstring (`L19–35`) match their exact Lean identifiers.

---

## 3. Non-Blocking Transparency Notes

1. **`corollary_finhit_finitely_many_types` ambient-type form & explicit count:** Stated on `UHITns` (finite `V = var(F)`) rather than directly on `IsUHITns` (arbitrary `U`), though `theorem_basicn_bound_source` already supplies the `IsUHITns → UHITns` restriction to `V = {v // v ∈ varsOf F}`. Also does not state the explicit `2^{3^{N_k}}` cardinality bound from `PROOF.md` L116 (finiteness is immediate from `Σ n : Fin (N_k + 1), Finset (Clause (Fin n.val))`).
2. **`maxnhitdef` wrapper & `IsUHITns` singleton:** `maxnhitdef` is not separately defined as an `sSup` in `ℕ_0 ∪ {+∞}`; instead `theorem_basicn_bound_source` gives the universal bound over all `IsUHITns F` and `uhitns_singleton_empty` witnesses `k = 1, n = 0` on `UHITns` (also verified directly for `IsUHITns ({∅} : Finset (Clause ℕ))` in §1.5). Note `k = 1` implies `F = {∅}`, so `maxnhitdef(1) = 0` and `maxnhitdef(k) ≤ 5k - 6` for all `k ≥ 2` follow directly.
3. **Unestablished / out-of-scope items (unchanged from `RESULTS.md`):** Does not settle the stronger exact conjecture `con:concfinhitstr` (`maxnhitdef(k) = 4k - 5` for `k ≥ 2`) or formalize the external `lem:conjimplcomp` computability corollary (`k ↦ minnonmerh(k)`).
