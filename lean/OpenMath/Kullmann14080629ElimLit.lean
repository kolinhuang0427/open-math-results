import Mathlib.Data.Finset.Card
import Mathlib.Tactic

/-!
# Exact Characterization of Literal Elimination in Saturated Minimally Unsatisfiable CNFs (`Question que:elimlit`, Part 1)

Formalization of `targets/kullmann-1408.0629-elimlit/PROOF.md`, resolving **Part 1** of
`Question que:elimlit` of Oliver Kullmann and Xishun Zhao (`arXiv:1408.0629v1` 2014 / `v5` 2017,
§1.5.1 L2717–2719): Lemma `lem:uhit1l` (stated in `1408.0629v5` only for `UHIT`) holds verbatim
for **all** saturated minimally unsatisfiable clause-sets `F ∈ SMU`, yielding an exact
`AC^0 ⊆ L ⊆ P` syntactic characterization.

## Main Theorems

1. `lemma1_smu_splitting` (`lem:auxSMUSAT(3)` forward direction): For any `F ∈ SMU` and any
   literal `l` with `l.var ∈ varsOf F`, clause restriction `E ↦ E.erase l.neg` is injective on
   `{E ∈ F | l ∉ E}`, and `applyLit l F ∈ MU`.
2. `theorem1_smu_elimlit_iff`: For any `F ∈ SMU`, `C ∈ F`, and `x ∈ C`, letting
   `C' := C.erase x` and `F' := insert C' (F.erase C)`:
   - `IsMU F' ↔ ¬ ∃ D ∈ F.erase C, C' ⊂ D`
   - `IsMU F' ↔ ¬ ∃ D ∈ F.erase C, insert x.neg C' ⊆ D`
   (in particular `(1) ⇔ (2) ⇔ (3)` of `PROOF.md`).
3. `remark1_saturation_essential`: The explicit 5-clause `F₀ ∈ MU \ SMU` demonstrates that
   saturation is strictly necessary for Theorem 1 (`¬ ∃ D ∈ F₀.erase C, C' ⊂ D`, yet `¬ IsMU F₀'`).
-/

namespace OpenMath.Kullmann14080629ElimLit

/-! ## Section 1: Clause-Set Definitions (`MU`, `SMU`, Partial Restriction `φ * F`) -/

/-- Propositional literal over arbitrary decidable variable type `V`. -/
structure Lit (V : Type*) where
  var : V
  pos : Bool
  deriving DecidableEq

/-- Complementary literal `¬l`. -/
def Lit.neg {V : Type*} (l : Lit V) : Lit V := ⟨l.var, !l.pos⟩

@[simp] lemma Lit.neg_var {V : Type*} (l : Lit V) : l.neg.var = l.var := rfl
@[simp] lemma Lit.neg_neg {V : Type*} (l : Lit V) : l.neg.neg = l := by
  cases l with | mk v b => cases b <;> rfl
lemma Lit.neg_ne_self {V : Type*} (l : Lit V) : l.neg ≠ l := by
  cases l with | mk v b => cases b <;> intro h <;> cases h

abbrev Clause (V : Type*) := Finset (Lit V)
abbrev ClauseSet (V : Type*) := Finset (Clause V)

/-- A clause is tautological (clashing) iff it contains both `l` and `l.neg` for some `l`. -/
def Clause.IsTaut {V : Type*} [DecidableEq V] (C : Clause V) : Prop :=
  ∃ v : V, ⟨v, true⟩ ∈ C ∧ ⟨v, false⟩ ∈ C

def ClauseSet.ClashFree {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  ∀ C ∈ F, ¬ C.IsTaut

def evalLit {V : Type*} (τ : V → Bool) (l : Lit V) : Bool :=
  (τ l.var == l.pos)

lemma evalLit_neg {V : Type*} (τ : V → Bool) (l : Lit V) :
    evalLit τ l.neg = !evalLit τ l := by
  cases l with | mk v b => cases h : τ v <;> cases b <;> simp [evalLit, Lit.neg, h]

def SatClause {V : Type*} (τ : V → Bool) (C : Clause V) : Prop :=
  ∃ l ∈ C, evalLit τ l = true

def Sat {V : Type*} (F : ClauseSet V) : Prop :=
  ∃ τ : V → Bool, ∀ C ∈ F, SatClause τ C

def varsOf {V : Type*} [DecidableEq V] (F : ClauseSet V) : Finset V :=
  F.biUnion (fun C => C.image Lit.var)

def clauseVars {V : Type*} [DecidableEq V] (C : Clause V) : Finset V :=
  C.image Lit.var

/-- Minimally unsatisfiable (`MU`). -/
def IsMU {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  F.ClashFree ∧ ¬ Sat F ∧ ∀ C ∈ F, Sat (F.erase C)

/-- Saturated minimally unsatisfiable (`SMU`): `F ∈ MU` and for every `E ∈ F` and literal `l`
    with `l.var ∈ varsOf F \ clauseVars E`, `(F \ {E}) ∪ {E ∪ {l}}` is satisfiable. -/
def IsSMU {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  IsMU F ∧ ∀ E ∈ F, ∀ l : Lit V, l.var ∈ varsOf F → l.var ∉ clauseVars E →
    Sat (insert (insert l E) (F.erase E))

/-- Single-literal restriction `⟨l ↦ 1⟩ * F = { E \ {¬l} | E ∈ F, l ∉ E }`. -/
def applyLit {V : Type*} [DecidableEq V] (l : Lit V) (F : ClauseSet V) : ClauseSet V :=
  (F.filter (fun E => l ∉ E)).image (fun E => E.erase l.neg)

/-- Updating a total assignment `τ` to set literal `l` to `true`. -/
def setLit {V : Type*} [DecidableEq V] (τ : V → Bool) (l : Lit V) : V → Bool :=
  fun v => if v = l.var then l.pos else τ v

lemma evalLit_setLit_self {V : Type*} [DecidableEq V] (τ : V → Bool) (l : Lit V) :
    evalLit (setLit τ l) l = true := by
  simp [evalLit, setLit]

lemma evalLit_setLit_of_ne {V : Type*} [DecidableEq V] (τ : V → Bool) {l y : Lit V}
    (hne : y.var ≠ l.var) : evalLit (setLit τ l) y = evalLit τ y := by
  simp [evalLit, setLit, hne]

lemma not_ssubset_of_isMU {V : Type*} [DecidableEq V] {F : ClauseSet V} (hmu : IsMU F)
    {C D : Clause V} (hC : C ∈ F) (hD : D ∈ F) (hsub : C ⊆ D) : C = D := by
  by_contra hne
  rcases hmu.2.2 D hD with ⟨τ, hτ⟩
  apply hmu.2.1
  refine ⟨τ, fun E hE => ?_⟩
  by_cases hED : E = D
  · subst hED
    rcases hτ C (Finset.mem_erase.mpr ⟨hne, hC⟩) with ⟨l, hlC, hlt⟩
    exact ⟨l, hsub hlC, hlt⟩
  · exact hτ E (Finset.mem_erase.mpr ⟨hED, hE⟩)

lemma not_mem_neg_of_not_taut {V : Type*} [DecidableEq V] {C : Clause V} (ht : ¬ C.IsTaut)
    {x : Lit V} (hx : x ∈ C) : x.neg ∉ C := by
  intro hneg
  apply ht
  cases x with
  | mk v b =>
    cases b
    · exact ⟨v, hneg, hx⟩
    · exact ⟨v, hx, hneg⟩

lemma mem_clauseVars_of_mem {V : Type*} [DecidableEq V] {C : Clause V} {l : Lit V} (hl : l ∈ C) :
    l.var ∈ clauseVars C :=
  Finset.mem_image.mpr ⟨l, hl, rfl⟩

lemma mem_varsOf_of_mem {V : Type*} [DecidableEq V] {F : ClauseSet V} {C : Clause V} {l : Lit V}
    (hC : C ∈ F) (hl : l ∈ C) : l.var ∈ varsOf F :=
  Finset.mem_biUnion.mpr ⟨C, hC, Finset.mem_image.mpr ⟨l, hl, rfl⟩⟩

lemma not_mem_clauseVars_iff {V : Type*} [DecidableEq V] {C : Clause V} {l : Lit V} :
    l.var ∉ clauseVars C ↔ l ∉ C ∧ l.neg ∉ C := by
  simp only [clauseVars, Finset.mem_image, not_exists, not_and]
  constructor
  · intro h
    exact ⟨fun hl => h l hl rfl, fun hn => h l.neg hn rfl⟩
  · rintro ⟨h1, h2⟩ ⟨v, b⟩ hmem hvar
    dsimp at hvar
    subst hvar
    cases l with
    | mk v' b' =>
      cases b <;> cases b'
      · exact h1 hmem
      · exact h2 hmem
      · exact h2 hmem
      · exact h1 hmem

/-! ## Section 2: Lemma 1 (Saturation Splitting `lem:auxSMUSAT(3)`) -/

theorem lemma1_smu_splitting {V : Type*} [DecidableEq V] {F : ClauseSet V} (hsmu : IsSMU F)
    {l : Lit V} (hl_var : l.var ∈ varsOf F) :
    Set.InjOn (fun E : Clause V => E.erase l.neg) (F.filter (fun E => l ∉ E) : Set (Clause V)) ∧
    IsMU (applyLit l F) := by
  have hmu : IsMU F := hsmu.1
  -- Part 1: Injectivity of `E ↦ E.erase l.neg` on `F_{¬l}`
  have hinj : Set.InjOn (fun E : Clause V => E.erase l.neg)
      (F.filter (fun E => l ∉ E) : Set (Clause V)) := by
    intro E₁ hE₁ E₂ hE₂ hEq
    dsimp only at hEq
    simp only [Finset.mem_coe, Finset.mem_filter] at hE₁ hE₂
    by_cases h1 : l.neg ∈ E₁ <;> by_cases h2 : l.neg ∈ E₂
    · rw [← Finset.insert_erase h1, ← Finset.insert_erase h2, hEq]
    · have hsub : E₂ ⊆ E₁ := by
        intro y hy
        have hy' : y ∈ E₂.erase l.neg := Finset.mem_erase.mpr ⟨fun h => h2 (h ▸ hy), hy⟩
        rw [← hEq] at hy'
        exact (Finset.mem_erase.mp hy').2
      exact (not_ssubset_of_isMU hmu hE₂.1 hE₁.1 hsub).symm
    · have hsub : E₁ ⊆ E₂ := by
        intro y hy
        have hy' : y ∈ E₁.erase l.neg := Finset.mem_erase.mpr ⟨fun h => h1 (h ▸ hy), hy⟩
        rw [hEq] at hy'
        exact (Finset.mem_erase.mp hy').2
      exact not_ssubset_of_isMU hmu hE₁.1 hE₂.1 hsub
    · rw [Finset.erase_eq_of_notMem h1, Finset.erase_eq_of_notMem h2] at hEq
      exact hEq
  refine ⟨hinj, ?_, ?_, ?_⟩
  · -- Clash-freeness of `applyLit l F`
    intro E' hE' ⟨v, hpos, hneg⟩
    rcases Finset.mem_image.mp hE' with ⟨E, hE, rfl⟩
    have hEF := (Finset.mem_filter.mp hE).1
    exact hmu.1 E hEF ⟨v, (Finset.mem_erase.mp hpos).2, (Finset.mem_erase.mp hneg).2⟩
  · -- Unsatisfiability of `applyLit l F`
    rintro ⟨τ, hτ⟩
    apply hmu.2.1
    refine ⟨setLit τ l, fun E hE => ?_⟩
    by_cases hlE : l ∈ E
    · exact ⟨l, hlE, evalLit_setLit_self τ l⟩
    · have hmem : E.erase l.neg ∈ applyLit l F :=
        Finset.mem_image.mpr ⟨E, Finset.mem_filter.mpr ⟨hE, hlE⟩, rfl⟩
      rcases hτ (E.erase l.neg) hmem with ⟨y, hy, hyt⟩
      have ⟨hy_ne_neg, hyE⟩ := Finset.mem_erase.mp hy
      have hy_var_ne : y.var ≠ l.var := by
        intro hveq
        cases y with | mk vy by_ =>
        cases l with | mk vl bl =>
          dsimp at hveq; subst hveq
          cases by_ <;> cases bl
          · exact hlE hyE
          · exact hy_ne_neg rfl
          · exact hy_ne_neg rfl
          · exact hlE hyE
      exact ⟨y, hyE, by rw [evalLit_setLit_of_ne τ hy_var_ne]; exact hyt⟩
  · -- Minimality: for every `E' ∈ applyLit l F`, `(applyLit l F).erase E'` is satisfiable
    intro E' hE'
    rcases Finset.mem_image.mp hE' with ⟨E, hE_filt, rfl⟩
    have ⟨hEF, hlE⟩ := Finset.mem_filter.mp hE_filt
    -- Construct `τ` satisfying `F.erase E` with `evalLit τ l = true`:
    have hτ_exists : ∃ τ : V → Bool, (∀ D ∈ F.erase E, SatClause τ D) ∧ evalLit τ l = true := by
      by_cases hnegE : l.neg ∈ E
      · rcases hmu.2.2 E hEF with ⟨τ, hτ⟩
        have hfalsE : ¬ SatClause τ E := by
          intro hsatE
          apply hmu.2.1
          refine ⟨τ, fun D hD => ?_⟩
          by_cases hDE : D = E
          · subst hDE; exact hsatE
          · exact hτ D (Finset.mem_erase.mpr ⟨hDE, hD⟩)
        have hneg_false : evalLit τ l.neg = false := by
          cases h : evalLit τ l.neg
          · rfl
          · exact absurd ⟨l.neg, hnegE, h⟩ hfalsE
        have hl_true : evalLit τ l = true := by
          simpa [evalLit_neg] using hneg_false
        exact ⟨τ, hτ, hl_true⟩
      · have hnotvar : l.var ∉ clauseVars E := not_mem_clauseVars_iff.mpr ⟨hlE, hnegE⟩
        rcases hsmu.2 E hEF l hl_var hnotvar with ⟨τ, hτ⟩
        have hτ_erase : ∀ D ∈ F.erase E, SatClause τ D := fun D hD =>
          hτ D (Finset.mem_insert_of_mem hD)
        have hfalsE : ¬ SatClause τ E := by
          intro hsatE
          apply hmu.2.1
          refine ⟨τ, fun D hD => ?_⟩
          by_cases hDE : D = E
          · subst hDE; exact hsatE
          · exact hτ_erase D (Finset.mem_erase.mpr ⟨hDE, hD⟩)
        rcases hτ (insert l E) (Finset.mem_insert_self _ _) with ⟨y, hy, hyt⟩
        rcases Finset.mem_insert.mp hy with rfl | hyE
        · exact ⟨τ, hτ_erase, hyt⟩
        · exact absurd ⟨y, hyE, hyt⟩ hfalsE
    rcases hτ_exists with ⟨τ, hτ_erase, hl_true⟩
    refine ⟨τ, fun D' hD' => ?_⟩
    rcases Finset.mem_erase.mp hD' with ⟨hD'_ne, hD'_mem⟩
    rcases Finset.mem_image.mp hD'_mem with ⟨D, hD_filt, rfl⟩
    have ⟨hDF, hlD⟩ := Finset.mem_filter.mp hD_filt
    have hDE : D ≠ E := fun h => hD'_ne (by rw [h])
    rcases hτ_erase D (Finset.mem_erase.mpr ⟨hDE, hDF⟩) with ⟨y, hyD, hyt⟩
    have hy_ne_neg : y ≠ l.neg := by
      intro hyneg
      rw [hyneg, evalLit_neg, hl_true] at hyt
      cases hyt
    exact ⟨y, Finset.mem_erase.mpr ⟨hy_ne_neg, hyD⟩, hyt⟩

/-! ## Section 3: Theorem 1 (`(1) ⇔ (2) ⇔ (3)` Exact Characterization on `SMU`) -/

theorem theorem1_smu_elimlit_iff {V : Type*} [DecidableEq V] {F : ClauseSet V} (hsmu : IsSMU F)
    {C : Clause V} (hC : C ∈ F) {x : Lit V} (hx : x ∈ C) :
    let C' := C.erase x
    let F' := insert C' (F.erase C)
    (IsMU F' ↔ ¬ ∃ D ∈ F.erase C, C' ⊂ D) ∧
    (IsMU F' ↔ ¬ ∃ D ∈ F.erase C, insert x.neg C' ⊆ D) := by
  intro C' F'
  have hmu : IsMU F := hsmu.1
  have hC'_ssub : C' ⊂ C := Finset.erase_ssubset hx
  have hC'_not_mem : C' ∉ F.erase C := by
    intro hmem
    have hEq := not_ssubset_of_isMU hmu (Finset.mem_erase.mp hmem).2 hC (Finset.erase_subset x C)
    exact hC'_ssub.2 (hEq ▸ Finset.Subset.rfl)
  have hnegx_not_C' : x.neg ∉ C' := fun h =>
    not_mem_neg_of_not_taut (hmu.1 C hC) hx (Finset.mem_erase.mp h).2
  -- Equivalence `(2) ↔ (3)`
  have h23 : (¬ ∃ D ∈ F.erase C, C' ⊂ D) ↔ (¬ ∃ D ∈ F.erase C, insert x.neg C' ⊆ D) := by
    apply not_congr
    constructor
    · rintro ⟨D, hD, hC'D⟩
      have ⟨hDC, hDF⟩ := Finset.mem_erase.mp hD
      have hx_not_D : x ∉ D := by
        intro hxD
        have hCD : C ⊆ D := by
          rw [← Finset.insert_erase hx]
          exact Finset.insert_subset_iff.mpr ⟨hxD, hC'D.1⟩
        exact hDC (not_ssubset_of_isMU hmu hC hDF hCD).symm
      have hnegx_in_D : x.neg ∈ D := by
        by_contra hnegx_not_D
        have hnotvar : x.neg.var ∉ clauseVars D :=
          not_mem_clauseVars_iff.mpr ⟨hnegx_not_D, by simpa using hx_not_D⟩
        have hxvar : x.neg.var ∈ varsOf F := by
          simpa using mem_varsOf_of_mem hC hx
        rcases hsmu.2 D hDF x.neg hxvar hnotvar with ⟨τ, hτ⟩
        have hτ_erase : ∀ E ∈ F.erase D, SatClause τ E := fun E hE =>
          hτ E (Finset.mem_insert_of_mem hE)
        have hfalsD : ¬ SatClause τ D := by
          intro hsatD
          apply hmu.2.1
          refine ⟨τ, fun E hE => ?_⟩
          by_cases hED : E = D
          · subst hED; exact hsatD
          · exact hτ_erase E (Finset.mem_erase.mpr ⟨hED, hE⟩)
        have hnegx_true : evalLit τ x.neg = true := by
          rcases hτ (insert x.neg D) (Finset.mem_insert_self _ _) with ⟨y, hy, hyt⟩
          rcases Finset.mem_insert.mp hy with rfl | hyD
          · exact hyt
          · exact absurd ⟨y, hyD, hyt⟩ hfalsD
        rcases hτ_erase C (Finset.mem_erase.mpr ⟨hDC.symm, hC⟩) with ⟨y, hyC, hyt⟩
        by_cases hyx : y = x
        · subst hyx
          rw [evalLit_neg, hyt] at hnegx_true
          cases hnegx_true
        · have hyC' : y ∈ C' := Finset.mem_erase.mpr ⟨hyx, hyC⟩
          exact hfalsD ⟨y, hC'D.1 hyC', hyt⟩
      exact ⟨D, hD, Finset.insert_subset_iff.mpr ⟨hnegx_in_D, hC'D.1⟩⟩
    · rintro ⟨D, hD, hsub⟩
      have ⟨hnegD, hC'D⟩ := Finset.insert_subset_iff.mp hsub
      refine ⟨D, hD, Finset.ssubset_iff_subset_ne.mpr ⟨hC'D, fun hEq => hnegx_not_C' (hEq ▸ hnegD)⟩⟩
  -- Equivalence `(1) ↔ (2)`
  have h12 : IsMU F' ↔ ¬ ∃ D ∈ F.erase C, C' ⊂ D := by
    have hF'_unsat : ¬ Sat F' := by
      rintro ⟨τ, hτ⟩
      apply hmu.2.1
      refine ⟨τ, fun E hE => ?_⟩
      by_cases hEC : E = C
      · subst hEC
        rcases hτ C' (Finset.mem_insert_self _ _) with ⟨y, hyC', hyt⟩
        exact ⟨y, (Finset.mem_erase.mp hyC').2, hyt⟩
      · exact hτ E (Finset.mem_insert_of_mem (Finset.mem_erase.mpr ⟨hEC, hE⟩))
    constructor
    · -- `(1) ⇒ (2)`
      rintro hmu' ⟨D, hD, hC'D⟩
      have hD_ne_C' : D ≠ C' := fun h => hC'D.2 (h ▸ Finset.Subset.rfl)
      have hD_in_F' : D ∈ F' := Finset.mem_insert_of_mem hD
      rcases hmu'.2.2 D hD_in_F' with ⟨τ, hτ⟩
      apply hF'_unsat
      refine ⟨τ, fun E hE => ?_⟩
      by_cases hED : E = D
      · subst hED
        rcases hτ C' (Finset.mem_erase.mpr ⟨hD_ne_C'.symm, Finset.mem_insert_self _ _⟩) with
          ⟨y, hyC', hyt⟩
        exact ⟨y, hC'D.1 hyC', hyt⟩
      · exact hτ E (Finset.mem_erase.mpr ⟨hED, hE⟩)
    · -- `(2) ⇒ (1)`
      intro hno_sup
      refine ⟨?_, hF'_unsat, ?_⟩
      · -- Clash-free
        intro E hE ⟨v, hpos, hneg⟩
        rcases Finset.mem_insert.mp hE with rfl | hEF
        · exact hmu.1 C hC ⟨v, (Finset.mem_erase.mp hpos).2, (Finset.mem_erase.mp hneg).2⟩
        · exact hmu.1 E (Finset.mem_erase.mp hEF).2 ⟨v, hpos, hneg⟩
      · -- Minimality
        intro E hE
        rcases Finset.mem_insert.mp hE with rfl | hD_mem
        · -- `E = C'`: `F'.erase C' = F.erase C` is satisfiable
          rw [Finset.erase_insert hC'_not_mem]
          exact hmu.2.2 C hC
        · -- `E = D ∈ F.erase C`: find `l ∈ C' \ D` and apply Lemma 1!
          have ⟨hDC, hDF⟩ := Finset.mem_erase.mp hD_mem
          have hnot_sub : ¬ (C' ⊆ E) := by
            intro hsub
            by_cases hEq : C' = E
            · subst hEq
              exact hC'_not_mem hD_mem
            · exact hno_sup ⟨E, hD_mem, Finset.ssubset_iff_subset_ne.mpr ⟨hsub, hEq⟩⟩
          rcases Finset.not_subset.mp hnot_sub with ⟨l, hlC', hl_not_D⟩
          have hl_var : l.var ∈ varsOf F := mem_varsOf_of_mem hC (Finset.mem_erase.mp hlC').2
          have ⟨hinj, hmu_l⟩ := lemma1_smu_splitting hsmu hl_var
          have hD_filt : E ∈ F.filter (fun X => l ∉ X) := Finset.mem_filter.mpr ⟨hDF, hl_not_D⟩
          have hD'_mem : E.erase l.neg ∈ applyLit l F := Finset.mem_image.mpr ⟨E, hD_filt, rfl⟩
          rcases hmu_l.2.2 (E.erase l.neg) hD'_mem with ⟨τ, hτ⟩
          refine ⟨setLit τ l, fun G hG => ?_⟩
          rcases Finset.mem_erase.mp hG with ⟨hGD, hGF'⟩
          rcases Finset.mem_insert.mp hGF' with rfl | hG_F
          · -- `G = C'`: satisfied by `l ∈ C'`!
            exact ⟨l, hlC', evalLit_setLit_self τ l⟩
          · -- `G ∈ F \ {C, E}`: either `l ∈ G` (satisfied by `l`) or `G.erase l.neg ∈ (applyLit l F).erase (E.erase l.neg)`
            have hGF := (Finset.mem_erase.mp hG_F).2
            by_cases hlG : l ∈ G
            · exact ⟨l, hlG, evalLit_setLit_self τ l⟩
            · have hG_filt : G ∈ F.filter (fun X => l ∉ X) := Finset.mem_filter.mpr ⟨hGF, hlG⟩
              have hG'_ne : G.erase l.neg ≠ E.erase l.neg := fun hEq =>
                hGD (hinj hG_filt hD_filt hEq)
              have hG'_mem : G.erase l.neg ∈ (applyLit l F).erase (E.erase l.neg) :=
                Finset.mem_erase.mpr ⟨hG'_ne, Finset.mem_image.mpr ⟨G, hG_filt, rfl⟩⟩
              rcases hτ (G.erase l.neg) hG'_mem with ⟨y, hy, hyt⟩
              have ⟨hy_ne_neg, hyG⟩ := Finset.mem_erase.mp hy
              have hy_var_ne : y.var ≠ l.var := by
                intro hveq
                cases y with | mk vy by_ =>
                cases l with | mk vl bl =>
                  dsimp at hveq; subst hveq
                  cases by_ <;> cases bl
                  · exact hlG hyG
                  · exact hy_ne_neg rfl
                  · exact hy_ne_neg rfl
                  · exact hlG hyG
              exact ⟨y, hyG, by rw [evalLit_setLit_of_ne τ hy_var_ne]; exact hyt⟩
  exact ⟨h12, h12.trans h23⟩

/-- Syntactic check for literal elimination in `SMU`: no `D ∈ F \ {C}` contains `(C \ {x}) ∪ {¬x}`. -/
def canElimLit {V : Type*} [DecidableEq V] (F : ClauseSet V) (C : Clause V) (x : Lit V) : Bool :=
  decide (∀ D ∈ F.erase C, ¬ (insert x.neg (C.erase x) ⊆ D))

/-- Corollary 2 (syntactic decidability): on `SMU`, `IsMU F'` is exactly equivalent to the
    computable syntactic check `canElimLit F C x = true`. -/
theorem corollary2_elimlit_decidable {V : Type*} [DecidableEq V] {F : ClauseSet V}
    (hsmu : IsSMU F) {C : Clause V} (hC : C ∈ F) {x : Lit V} (hx : x ∈ C) :
    IsMU (insert (C.erase x) (F.erase C)) ↔ canElimLit F C x = true := by
  unfold canElimLit
  rw [decide_eq_true_iff, (theorem1_smu_elimlit_iff hsmu hC hx).2]
  simp only [not_exists, not_and]

/-! ## Section 4: Remark 1 — Saturation Is Essential (`F₀ ∈ MU \ SMU`) -/

/-- Explicit 5-clause, 4-variable formula `F₀ = {{3,-1}, {1,-4}, {-3,-1}, {4,-2}, {1,2}}` on `Fin 4`
    (with `0 ↔ var 1`, `1 ↔ var 2`, `2 ↔ var 3`, `3 ↔ var 4`). -/
def c0 : Clause (Fin 4) := {⟨2, true⟩, ⟨0, false⟩}
def c1 : Clause (Fin 4) := {⟨0, true⟩, ⟨3, false⟩}
def c2 : Clause (Fin 4) := {⟨2, false⟩, ⟨0, false⟩}
def c3 : Clause (Fin 4) := {⟨3, true⟩, ⟨1, false⟩}
def c4 : Clause (Fin 4) := {⟨0, true⟩, ⟨1, true⟩}
def F0 : ClauseSet (Fin 4) := {c0, c1, c2, c3, c4}

theorem remark1_saturation_essential :
    let x : Lit (Fin 4) := ⟨3, true⟩
    let C' := c3.erase x
    let F0' := insert C' (F0.erase c3)
    IsMU F0 ∧ ¬ IsSMU F0 ∧ c3 ∈ F0 ∧ x ∈ c3 ∧
    (¬ ∃ D ∈ F0.erase c3, C' ⊂ D) ∧
    ¬ IsMU F0' := by
  intro x C' F0'
  have hcf : F0.ClashFree := by
    intro C hC ⟨v, hpos, hneg⟩
    simp only [F0, Finset.mem_insert, Finset.mem_singleton] at hC
    rcases hC with rfl | rfl | rfl | rfl | rfl <;>
      fin_cases v <;> simp [c0, c1, c2, c3, c4] at hpos hneg
  have hunsat : ¬ Sat F0 := by
    rintro ⟨τ, hτ⟩
    have h0 := hτ c0 (by simp [F0])
    have h1 := hτ c1 (by simp [F0])
    have h2 := hτ c2 (by simp [F0])
    have h3 := hτ c3 (by simp [F0])
    have h4 := hτ c4 (by simp [F0])
    cases ht0 : τ 0 <;> cases ht1 : τ 1 <;> cases ht2 : τ 2 <;> cases ht3 : τ 3 <;>
      simp [SatClause, evalLit, c0, c1, c2, c3, c4, ht0, ht1, ht2, ht3] at h0 h1 h2 h3 h4
  have hmin : ∀ C ∈ F0, Sat (F0.erase C) := by
    intro C hC
    simp only [F0, Finset.mem_insert, Finset.mem_singleton] at hC
    rcases hC with rfl | rfl | rfl | rfl | rfl
    · refine ⟨fun i => decide (i = 0 ∨ i = 3), fun D hD => ?_⟩
      rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
      simp only [F0, Finset.mem_insert, Finset.mem_singleton] at hmem
      rcases hmem with rfl | rfl | rfl | rfl | rfl
      · exact absurd rfl hne
      · exact ⟨⟨0, true⟩, by simp [c1], by simp [evalLit]⟩
      · exact ⟨⟨2, false⟩, by simp [c2], by simp [evalLit]⟩
      · exact ⟨⟨3, true⟩, by simp [c3], by simp [evalLit]⟩
      · exact ⟨⟨0, true⟩, by simp [c4], by simp [evalLit]⟩
    · refine ⟨fun i => decide (i = 1 ∨ i = 3), fun D hD => ?_⟩
      rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
      simp only [F0, Finset.mem_insert, Finset.mem_singleton] at hmem
      rcases hmem with rfl | rfl | rfl | rfl | rfl
      · exact ⟨⟨0, false⟩, by simp [c0], by simp [evalLit]⟩
      · exact absurd rfl hne
      · exact ⟨⟨0, false⟩, by simp [c2], by simp [evalLit]⟩
      · exact ⟨⟨3, true⟩, by simp [c3], by simp [evalLit]⟩
      · exact ⟨⟨1, true⟩, by simp [c4], by simp [evalLit]⟩
    · refine ⟨fun i => decide (i = 0 ∨ i = 2 ∨ i = 3), fun D hD => ?_⟩
      rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
      simp only [F0, Finset.mem_insert, Finset.mem_singleton] at hmem
      rcases hmem with rfl | rfl | rfl | rfl | rfl
      · exact ⟨⟨2, true⟩, by simp [c0], by simp [evalLit]⟩
      · exact ⟨⟨0, true⟩, by simp [c1], by simp [evalLit]⟩
      · exact absurd rfl hne
      · exact ⟨⟨3, true⟩, by simp [c3], by simp [evalLit]⟩
      · exact ⟨⟨0, true⟩, by simp [c4], by simp [evalLit]⟩
    · refine ⟨fun i => decide (i = 1), fun D hD => ?_⟩
      rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
      simp only [F0, Finset.mem_insert, Finset.mem_singleton] at hmem
      rcases hmem with rfl | rfl | rfl | rfl | rfl
      · exact ⟨⟨0, false⟩, by simp [c0], by simp [evalLit]⟩
      · exact ⟨⟨3, false⟩, by simp [c1], by simp [evalLit]⟩
      · exact ⟨⟨0, false⟩, by simp [c2], by simp [evalLit]⟩
      · exact absurd rfl hne
      · exact ⟨⟨1, true⟩, by simp [c4], by simp [evalLit]⟩
    · refine ⟨fun _ => false, fun D hD => ?_⟩
      rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
      simp only [F0, Finset.mem_insert, Finset.mem_singleton] at hmem
      rcases hmem with rfl | rfl | rfl | rfl | rfl
      · exact ⟨⟨0, false⟩, by simp [c0], by simp [evalLit]⟩
      · exact ⟨⟨3, false⟩, by simp [c1], by simp [evalLit]⟩
      · exact ⟨⟨0, false⟩, by simp [c2], by simp [evalLit]⟩
      · exact ⟨⟨1, false⟩, by simp [c3], by simp [evalLit]⟩
      · exact absurd rfl hne
  have hno_sup : ¬ ∃ D ∈ F0.erase c3, C' ⊂ D := by
    rintro ⟨D, hD, hsub⟩
    rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
    have hl_in_C' : (⟨1, false⟩ : Lit (Fin 4)) ∈ C' := by simp [C', c3, x]
    have hl_in_D : (⟨1, false⟩ : Lit (Fin 4)) ∈ D := hsub.1 hl_in_C'
    simp only [F0, Finset.mem_insert, Finset.mem_singleton] at hmem
    rcases hmem with rfl | rfl | rfl | rfl | rfl
    · simp [c0] at hl_in_D
    · simp [c1] at hl_in_D
    · simp [c2] at hl_in_D
    · exact hne rfl
    · simp [c4] at hl_in_D
  have hnot_mu' : ¬ IsMU F0' := by
    intro hmu'
    have hc1_ne_c3 : c1 ≠ c3 := by
      intro h; have : (⟨0, true⟩ : Lit (Fin 4)) ∈ c3 := by rw [← h]; simp [c1]
      simp [c3] at this
    have hc1_in_F0' : c1 ∈ F0' :=
      Finset.mem_insert_of_mem (Finset.mem_erase.mpr ⟨hc1_ne_c3, by simp [F0]⟩)
    rcases hmu'.2.2 c1 hc1_in_F0' with ⟨τ, hτ⟩
    have hC'_ne_c1 : C' ≠ c1 := by
      intro h; have : (⟨1, false⟩ : Lit (Fin 4)) ∈ c1 := by rw [← h]; simp [C', c3, x]
      simp [c1] at this
    have hc0_ne_c1 : c0 ≠ c1 := by
      intro h; have : (⟨2, true⟩ : Lit (Fin 4)) ∈ c1 := by rw [← h]; simp [c0]
      simp [c1] at this
    have hc0_ne_c3 : c0 ≠ c3 := by
      intro h; have : (⟨2, true⟩ : Lit (Fin 4)) ∈ c3 := by rw [← h]; simp [c0]
      simp [c3] at this
    have hc2_ne_c1 : c2 ≠ c1 := by
      intro h; have : (⟨2, false⟩ : Lit (Fin 4)) ∈ c1 := by rw [← h]; simp [c2]
      simp [c1] at this
    have hc2_ne_c3 : c2 ≠ c3 := by
      intro h; have : (⟨2, false⟩ : Lit (Fin 4)) ∈ c3 := by rw [← h]; simp [c2]
      simp [c3] at this
    have hc4_ne_c1 : c4 ≠ c1 := by
      intro h; have : (⟨1, true⟩ : Lit (Fin 4)) ∈ c1 := by rw [← h]; simp [c4]
      simp [c1] at this
    have hc4_ne_c3 : c4 ≠ c3 := by
      intro h; have : (⟨1, true⟩ : Lit (Fin 4)) ∈ c3 := by rw [← h]; simp [c4]
      simp [c3] at this
    have hC' := hτ C' (Finset.mem_erase.mpr ⟨hC'_ne_c1, Finset.mem_insert_self _ _⟩)
    have h0 := hτ c0 (Finset.mem_erase.mpr ⟨hc0_ne_c1, Finset.mem_insert_of_mem (Finset.mem_erase.mpr ⟨hc0_ne_c3, by simp [F0]⟩)⟩)
    have h2 := hτ c2 (Finset.mem_erase.mpr ⟨hc2_ne_c1, Finset.mem_insert_of_mem (Finset.mem_erase.mpr ⟨hc2_ne_c3, by simp [F0]⟩)⟩)
    have h4 := hτ c4 (Finset.mem_erase.mpr ⟨hc4_ne_c1, Finset.mem_insert_of_mem (Finset.mem_erase.mpr ⟨hc4_ne_c3, by simp [F0]⟩)⟩)
    cases ht0 : τ 0 <;> cases ht1 : τ 1 <;> cases ht2 : τ 2 <;>
      simp [SatClause, evalLit, C', c0, c2, c3, c4, x, ht0, ht1, ht2] at hC' h0 h2 h4
  have hnot_smu : ¬ IsSMU F0 := fun hsmu =>
    hnot_mu' ((theorem1_smu_elimlit_iff hsmu (by simp [F0]) (by simp [c3, x])).1.mpr hno_sup)
  exact ⟨⟨hcf, hunsat, hmin⟩, hnot_smu, by simp [F0], by simp [c3, x], hno_sup, hnot_mu'⟩

end OpenMath.Kullmann14080629ElimLit
