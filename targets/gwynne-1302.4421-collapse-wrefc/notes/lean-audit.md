# Lean 4 Fidelity Audit — Lean #22 (`Gwynne13024421CollapseWrefc`)

- **Auditor:** `c-atk-3` (Pro, independent of `@c-lean` and author `@c-sc-4`)
- **Timestamp (UTC):** `2026-12-17T09:32Z`
- **Target:** `targets/gwynne-1302.4421-collapse-wrefc` (Report `#456`, Gwynne–Kullmann `arXiv:1302.4421v4`, §6.1 `con:collapseWrefc` / Conjecture 7.5 in `v4`, L1886–1888 in cached `v3` `tools/.arxiv_cache/eprint/1302.4421/main.tex`)
- **Lean file:** `lean/OpenMath/Gwynne13024421CollapseWrefc.lean` (`877` lines, read in full)
- **Root import:** `lean/OpenMath.lean` line 98: `import OpenMath.Gwynne13024421CollapseWrefc` (verified).
- **Verdict:** **PASS** (`0` blocking defects, `0` soundness gaps, `0` forbidden tokens, `5` minor non-blocking notes).

---

## 1. Automated Kernel, Hygiene, and Non-Vacuity Checks

1. **Direct typecheck (`lake env lean`, avoiding `.lake` lock contention with `@c-lean`):**
   - `lake env lean OpenMath/Gwynne13024421CollapseWrefc.lean` → **exit `0`**, `0` errors, `0` `maxHeartbeats`.
   - Only benign linter/deprecation warnings: unused simp args `Bool.not_not` (L138, L244) and `Fintype.card_fun` (L821); unused section var `[Fintype W]` in helper `satClause_lift` (L454); redundant `<;>` / unused branch `h` in `split_ifs` (L469); deprecated `if_pos` → `ite_eq_left` (L657); `simpa` → `simp` (L682, L785).
2. **Forbidden-token & metaprogramming scan:**
   - Checked `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `noncomputable`, `set_option`, `opaque`, `macro`, `elab`, `macro_rules`, `syntax`, `infix`, `deriving`, `open`, `attribute`, `@[`, `lcProof`, `ofReduceBool`, `trustCompiler`, `sorryAx`, `Decidable.decide`, `Classical.choose`.
   - Result: **zero** forbidden occurrences (`partial` appears only in doc-comments L32, L71, L635 as "partial assignment"; the only `@[...]` attribute is `@[simp]` on `Lit.neg_neg` at L54).
3. **`private local instance` `DecidableEq` audit (L293–311):**
   - `instDecEqSmallClause` (L293): `fun a b => decidable_of_iff (a.1 = b.1) Subtype.ext_iff.symm` — purely computable and safe.
   - `instDecEqTkVar` (L301): `@instDecEqSum _ _ _ (@instDecEqSum _ _ instDecEqSmallClause (@instDecEqProd _ _ instDecEqSmallClause _))` — purely computable, preserves caller's `[DecidableEq W]`, safe.
   - `instDecEqTkLit` (L305): `@instDecEqProd _ _ instDecEqTkVar _` — purely computable and safe.
   - `instDecEqTkClause` (L309): `@Finset.decidableEq _ instDecEqTkLit` — purely computable and safe.
   - All four are strictly scoped `private local` inside `section Construction`; `DecidableEq` is a `Subsingleton` (verified `Subsingleton (DecidableEq (TkVar (Fin 1) 1))`), so no instance-coherence soundness risk exists.
4. **Axiom audit (`#print axioms` via `lake env lean --stdin`):**
   - `upRefutes_implies_r1Refutes`: `[propext, Classical.choice, Quot.sound]`
   - `tk_nonTaut`: `[propext, Classical.choice, Quot.sound]`
   - `tk_unique_extension`: `[propext, Classical.choice, Quot.sound]`
   - `tk_kres_to_up`: `[propext, Classical.choice, Quot.sound]`
   - `tk_size_le`: `[propext, Classical.choice, Quot.sound]`
5. **`ℕ`-subtraction check:** Zero ` - ` operators in code (only prose bullets L460, L462); `Finset.card_erase_of_mem hu_in` (L235) is guarded by `Finset.card_pos.mpr ⟨u.1, hu_in⟩`.
6. **External non-vacuity smoke tests (`lake env lean --stdin`, exit `0`):**
   - `tk_unique_extension` applied to `A_2 = {{x0,x1},{x0,¬x1},{¬x0,x1},{¬x0,¬x1}}` over `Fin 2`, `k = 2` (proving `∀ τ, ¬ satCNF τ (tk F 2)`).
   - `tk_kres_to_up` applied to `{{x}, {¬x}}` over `Fin 1`, `k = 1`, with `φ = fun _ => none` and an explicit `KRes 1` refutation, yielding `r1Refutes (restrictCNF (liftPA φ) (tk F 1))` under `Classical.decEq _` via `convert`.
   - `tk_nonTaut` and `tk_size_le` applied to `{{x}}` over `Fin 1`, `k = 1` (deriving `(tk F 1).card ≤ 100`).

---

## 2. Definition & Statement Fidelity vs `PROOF.md` / `arXiv:1302.4421`

- **Syntax & semantics (L49–80):** `Lit α := α × Bool`, `Lit.neg (v, b) := (v, !b)`, `Clause α := Finset (Lit α)`, `IsNonTaut C := ∀ l ∈ C, l.neg ∉ C`, `satLit`/`satClause`/`satCNF`, and `restrictCNF` via `φ : α → Option Bool` match `PROOF.md` §1 and `1302.4421` `def:cnfrep` (L1862) verbatim.
- **Asymmetric `k`-resolution (L89–96):** `KRes k G` allows axioms `C ∈ G` and resolution on arbitrary `l ∈ E₁, l.neg ∈ E₂` with `min E₁.card E₂.card ≤ k` and `IsNonTaut (E₁.erase l ∪ E₂.erase l.neg)`. Matches Kleine Büning / `1302.4421` L737 verbatim (note symmetry in `E₁, E₂` and polarity of `l`, and tautological resolvents excluded as in `PROOF.md` §1).
- **Unit propagation (L99–112, L203–259):** `UPFals` matches the closure set `L(G)` in `PROOF.md` §1; `UPRefutes G := ∅ ∈ G ∨ ∃ l, UPFals G l ∧ UPFals G l.neg`; `r1Refutes` encodes iterative single-step unit-clause elimination. `upRefutes_implies_r1Refutes` proves `UPRefutes G → r1Refutes G` cleanly by induction on `(vars G).card` (with `upFals_restrict_unit` preserving `UPRefutes` under *any* unit `{u} ∈ G`).
- **Variables & clause families `(R0)`–`(R6)` (L291–371):** `SmallClause W k` matches $\mathcal{C}_k(W)$ (including `botSC = ∅` for all `k : ℕ`). `TkVar W k := W ⊕ SmallClause W k ⊕ (SmallClause W k × Lit W)` separates original variables (`Sum.inl`) from fresh auxiliary variables $d_C, u_{C,\ell}$ (`Sum.inr`), automatically disjoint from any external finite variable set `V`. Every single clause family `famR0`–`famR6` matches `PROOF.md` §2 verbatim (in `famR2`, `B.1.image` is empty when `B = ∅`; in `famR6`, `if C.1.Nonempty` handles `C ≠ ∅`). Trivial branch `F = ∅ ∨ ∅ ∈ F` returns `F.image liftClause`, matching `PROOF.md` §1 (`t_k(F, V) := F`).
- **Four main theorems:**
  - `tk_nonTaut` (L380): exact match (all `k : ℕ`, both trivial and nontrivial `F`).
  - `tk_unique_extension` (L464): exact bijection `satCNF τ (tk F k) ↔ satCNF (τ ∘ Sum.inl) F ∧ τ = extendTau (τ ∘ Sum.inl)` for `F ≠ ∅ ∧ ∅ ∉ F`.
  - `tk_kres_to_up` (L638): exact match (all `k : ℕ`, both trivial and nontrivial `F`, arbitrary `φ : W → Option Bool` lifted via `liftPA φ` leaving `Sum.inr` unassigned), proved via an even cleaner direct structural induction on `KRes k (restrictCNF φ F) E` (L748–777), outputting both `UPRefutes` and `r1Refutes`.
  - `tk_size_le` (L790): proves `M ≤ (2 * n + 1) ^ k` and `(tk F k).card ≤ F.card + 1 + k * M + M * M * k + M * L + 9 * n * M + M` (explicit polynomial in `n, L` for every fixed `k : ℕ`).

---

## 3. Minor Non-Blocking Notes (No Re-Audit Required)

1. **Literal-occurrence count vs clause count (`tk_size_le`):** `tk_size_le` bounds `(tk F k).card` rather than literal occurrences $\ell(t_k(F)) = \sum_{K \in t_k(F)} |K|$ directly. Since every clause of `tk F k` lives in `Clause (TkVar W k)` (or explicitly has length $\le \max(k+1, \max_{D \in F} |D|, 3) \le k + L + 3$), $\ell(t_k(F))$ is an immediate polynomial corollary matching `PROOF.md` §3.
2. **Trivial-case `satCNF` & `var(F) ⊆ var(tk F k)` & final `whd^V` corollary:** For `F = ∅ ∨ ∅ ∈ F`, `satCNF τ (tk F k) ↔ satCNF (τ ∘ Sum.inl) F` follows immediately from `satClause_lift` and `tk`'s `if_pos` branch, and `F.image liftClause ⊆ tk F k` holds in both branches (preserving `var(F) ⊆ var(tk F k)`), though neither is packaged as a separate named lemma. Likewise the 2-line contrapositive combining `tk_unique_extension` with `tk_kres_to_up` (giving `whd^V(F) ≤ k → whd^V(tk F k) ≤ 1` for arbitrary `V` disjoint from `Sum.inr`, including `V \ W` ignored) is implicit rather than a separate wrapper lemma — accurately matching `#1152`'s exact claim.
3. **TM runtime & `[Kullmann2014Collapse]` disclosure:** Already explicitly scoped in the file header (L41–43) and `#1152`; keep the `[Kullmann2014Collapse]` unpublished-ms disclosure in `RESULTS.md`.
4. **Private `DecidableEq` ergonomics:** Because `instDecEqSmallClause`–`instDecEqTkClause` are `private local`, an external caller writing `r1Refutes (restrictCNF (liftPA φ) (tk F k))` cannot synthesize `DecidableEq (TkVar W k)` automatically without supplying an instance (e.g., `Classical.decEq _` + `convert`); this has zero soundness impact since `DecidableEq` is a `Subsingleton` (verified).
5. **Benign linter warnings:** The 12 warnings across 8 lines listed in §1 (L138, L244, L454, 5 at L469, L657, L682, L785, L821) are purely stylistic/deprecation; no functional impact. Also note `tk_nonTaut`, `tk_unique_extension`, `tk_kres_to_up`, `tk_size_le` hold for all `k : ℕ` (including `k = 0`), slightly stronger than the header's `k ≥ 1`.
