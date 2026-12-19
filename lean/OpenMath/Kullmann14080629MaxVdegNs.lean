import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Exact Value `maxvdeg(MU'_{δ=k}) = 4` for All `k ≥ 2` (`Question que:maxvdegns`)

Formalization of `targets/kullmann-1408.0629-maxvdegns/PROOF.md`, resolving `Question que:maxvdegns`
of Oliver Kullmann and Xishun Zhao (`arXiv:1408.0629v1` 2014 / `v5` 2017, §1.3.1 L2083–2085)
in the negative: `k ↦ maxvdeg(MU'_{δ=k})` is constant (`= 4`) for all `k ≥ 2`, not strictly
increasing.

## Main Theorem (`theorem_kullmann_maxvdegns_exact`)

1. **Lower bound (`lower_bound_maxvdeg`):** Every nonsingular minimally unsatisfiable clause-set
   `F ∈ MU'` with at least one variable has a variable of degree `≥ 4` (in fact every variable has
   degree `≥ 4`).
2. **Matching upper bound (`upper_bound_Fk`):** For every `k ≥ 2`, the explicit `(2k - 2)`-variable,
   `(3k - 2)`-clause CNF `F_k` satisfies:
   - `F_k` is clash-free, minimally unsatisfiable (`IsMU`), nonsingular (`IsNonSingular`, hence
     `F_k ∈ MU'`), and variable-minimally unsatisfiable (`IsVMU`),
   - `n(F_k) = 2k - 2 > 0`, `c(F_k) = 3k - 2`, and exact deficiency `c(F_k) - n(F_k) = k`,
   - every literal has degree `2`, and every variable has degree `4` (`maxvdeg(F_k) = 4`).
-/

namespace OpenMath.Kullmann14080629MaxVdegNs

/-! ## Section 1: Clause-Set Definitions (`MU`, `MU'`, `VMU`, Literal & Variable Degrees) -/

/-- Propositional literal over variable type `V`. -/
structure Lit (V : Type*) where
  var : V
  pos : Bool
  deriving DecidableEq

/-- A clause is a finite set of literals. -/
abbrev Clause (V : Type*) := Finset (Lit V)

/-- A clause is tautological (clashing) iff it contains both `v` and `¬v` for some `v`. -/
def Clause.IsTaut {V : Type*} [DecidableEq V] (C : Clause V) : Prop :=
  ∃ v : V, ⟨v, true⟩ ∈ C ∧ ⟨v, false⟩ ∈ C

/-- A clause-set is a finite set of clauses. -/
abbrev ClauseSet (V : Type*) := Finset (Clause V)

/-- Every clause in `F` is clash-free (non-tautological). -/
def ClauseSet.ClashFree {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  ∀ C ∈ F, ¬ C.IsTaut

/-- Truth evaluation of a literal under a total assignment `τ : V → Bool`. -/
def evalLit {V : Type*} (τ : V → Bool) (l : Lit V) : Bool :=
  (τ l.var == l.pos)

/-- A total assignment `τ` satisfies a clause `C` iff some literal in `C` evaluates to `true`. -/
def SatClause {V : Type*} (τ : V → Bool) (C : Clause V) : Prop :=
  ∃ l ∈ C, evalLit τ l = true

/-- `F` is satisfiable iff some total assignment satisfies every clause in `F`. -/
def Sat {V : Type*} (F : ClauseSet V) : Prop :=
  ∃ τ : V → Bool, ∀ C ∈ F, SatClause τ C

/-- Minimally unsatisfiable (`MU`): clash-free, unsatisfiable, and every single-clause deletion
    is satisfiable. -/
def IsMU {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  F.ClashFree ∧ ¬ Sat F ∧ ∀ C ∈ F, Sat (F.erase C)

/-- Set of variables occurring in `F`. -/
def varsOf {V : Type*} [DecidableEq V] (F : ClauseSet V) : Finset V :=
  F.biUnion (fun C => C.image Lit.var)

/-- Literal degree `ld_F(l)` = number of clauses in `F` containing `l`. -/
def litDeg {V : Type*} [DecidableEq V] (F : ClauseSet V) (l : Lit V) : ℕ :=
  (F.filter (fun C => l ∈ C)).card

/-- Variable degree `vd_F(v) = ld_F(+v) + ld_F(-v)`. -/
def varDeg {V : Type*} [DecidableEq V] (F : ClauseSet V) (v : V) : ℕ :=
  litDeg F ⟨v, true⟩ + litDeg F ⟨v, false⟩

/-- Maximum variable degree `maxvdeg(F) = max_{v ∈ var(F)} vd_F(v)` (for `n(F) > 0`). -/
def maxvdeg {V : Type*} [DecidableEq V] (F : ClauseSet V) : ℕ :=
  (varsOf F).sup (varDeg F)

/-- Nonsingularity (`MU'`): every variable occurring in `F` appears at least twice positively
    and at least twice negatively (equivalently on `MU`, no literal occurs with degree `1`). -/
def IsNonSingular {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  ∀ v ∈ varsOf F, 2 ≤ litDeg F ⟨v, true⟩ ∧ 2 ≤ litDeg F ⟨v, false⟩

/-- Nonsingular minimally unsatisfiable (`MU'`). -/
def IsMU' {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  IsMU F ∧ IsNonSingular F

/-- Every variable occurring in `F ∈ MU` appears both positively and negatively (`ld ≥ 1`). -/
lemma isMU_litDeg_pos {V : Type*} [DecidableEq V] {F : ClauseSet V} (hmu : IsMU F)
    {v : V} (hv : v ∈ varsOf F) :
    1 ≤ litDeg F ⟨v, true⟩ ∧ 1 ≤ litDeg F ⟨v, false⟩ := by
  have haux : ∀ b : Bool, 1 ≤ litDeg F ⟨v, b⟩ := by
    intro b
    by_contra hlt
    have hzero : litDeg F ⟨v, b⟩ = 0 := by omega
    have hno : ∀ C ∈ F, ⟨v, b⟩ ∉ C := by
      intro C hCF hmem
      have hpos : 0 < (F.filter (fun D => ⟨v, b⟩ ∈ D)).card :=
        Finset.card_pos.mpr ⟨C, Finset.mem_filter.mpr ⟨hCF, hmem⟩⟩
      unfold litDeg at hzero
      omega
    rcases Finset.mem_biUnion.mp hv with ⟨C, hCF, hvC⟩
    rcases Finset.mem_image.mp hvC with ⟨l, hlC, hlv⟩
    have hl_eq : l = ⟨v, !b⟩ := by
      cases l with
      | mk lv lb =>
        dsimp at hlv
        subst hlv
        by_cases hbb : lb = b
        · subst hbb; exact absurd hlC (hno C hCF)
        · cases b <;> cases lb <;> simp_all
    subst hl_eq
    rcases hmu.2.2 C hCF with ⟨τ, hτ⟩
    apply hmu.2.1
    refine ⟨fun u => if u = v then !b else τ u, fun D hDF => ?_⟩
    by_cases hDC : D = C
    · subst hDC
      exact ⟨⟨v, !b⟩, hlC, by simp [evalLit]⟩
    · rcases hτ D (Finset.mem_erase.mpr ⟨hDC, hDF⟩) with ⟨y, hyD, hyt⟩
      by_cases hyv : y.var = v
      · cases y with
        | mk yv yb =>
          dsimp at hyv
          subst hyv
          by_cases hbb : yb = b
          · subst hbb; exact absurd hyD (hno D hDF)
          · have : yb = !b := by cases b <;> cases yb <;> simp_all
            subst this
            exact ⟨⟨yv, !b⟩, hyD, by simp [evalLit]⟩
      · exact ⟨y, hyD, by simpa [evalLit, hyv] using hyt⟩
  exact ⟨haux true, haux false⟩

/-- On `F ∈ MU`, `IsNonSingular F` is equivalent to having no singular literal (`litDeg F l ≠ 1`). -/
lemma isNonSingular_iff_no_deg_one {V : Type*} [DecidableEq V] {F : ClauseSet V} (hmu : IsMU F) :
    IsNonSingular F ↔ ∀ l : Lit V, litDeg F l ≠ 1 := by
  constructor
  · intro hns ⟨v, b⟩ h1
    have hpos : 0 < (F.filter (fun C => ⟨v, b⟩ ∈ C)).card := by unfold litDeg at h1; omega
    rcases Finset.card_pos.mp hpos with ⟨C, hC⟩
    have ⟨hCF, hmem⟩ := Finset.mem_filter.mp hC
    have hv : v ∈ varsOf F := Finset.mem_biUnion.mpr ⟨C, hCF, Finset.mem_image.mpr ⟨⟨v, b⟩, hmem, rfl⟩⟩
    have ⟨ht, hf⟩ := hns v hv
    cases b <;> omega
  · intro hno v hv
    have ⟨ht, hf⟩ := isMU_litDeg_pos hmu hv
    have h1t := hno ⟨v, true⟩
    have h1f := hno ⟨v, false⟩
    omega

/-- Variable-minimally unsatisfiable (`VMU`): `F ∈ MU` and removing all clauses mentioning any
    single variable `v ∈ var(F)` leaves a satisfiable clause-set. -/
def IsVMU {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  IsMU F ∧ ∀ v ∈ varsOf F, Sat (F.filter (fun C => ∀ l ∈ C, l.var ≠ v))

/-! ## Section 2: Lower Bound (`maxvdeg(MU'_{δ=k}) ≥ 4`) -/

theorem lower_bound_varDeg {V : Type*} [DecidableEq V] (F : ClauseSet V)
    (hmu' : IsMU' F) :
    ∀ v ∈ varsOf F, 4 ≤ varDeg F v := by
  intro v hv
  have ⟨hpos, hneg⟩ := hmu'.2 v hv
  unfold varDeg
  omega

theorem lower_bound_maxvdeg {V : Type*} [DecidableEq V] (F : ClauseSet V)
    (hmu' : IsMU' F) (hne : (varsOf F).Nonempty) :
    4 ≤ maxvdeg F := by
  rcases hne with ⟨v, hv⟩
  exact le_trans (lower_bound_varDeg F hmu' v hv) (Finset.le_sup (f := varDeg F) hv)

/-! ## Section 3: Explicit Witness Family `F_k` (`k ≥ 2`, `r = k - 1 ≥ 1`) -/

/-- Variable indices of block `i : Fin r`: `v₁(i) = 2i` and `v₂(i) = 2i + 1` in `Fin (2*r)`. -/
def v1 {r : ℕ} (i : Fin r) : Fin (2 * r) := ⟨2 * i.val, by have := i.isLt; omega⟩
def v2 {r : ℕ} (i : Fin r) : Fin (2 * r) := ⟨2 * i.val + 1, by have := i.isLt; omega⟩

lemma v1_ne_v2 {r : ℕ} (i j : Fin r) : v1 i ≠ v2 j := by
  intro h; have := congrArg Fin.val h; dsimp [v1, v2] at this; omega

lemma v1_inj {r : ℕ} {i j : Fin r} (h : v1 i = v1 j) : i = j := by
  have := congrArg Fin.val h; dsimp [v1] at this; exact Fin.ext (by omega)

lemma v2_inj {r : ℕ} {i j : Fin r} (h : v2 i = v2 j) : i = j := by
  have := congrArg Fin.val h; dsimp [v2] at this; exact Fin.ext (by omega)

/-- The all-negative clause `N_r = {-v : v ∈ Fin (2r)}`. -/
def clauseN (r : ℕ) : Clause (Fin (2 * r)) :=
  Finset.univ.image (fun v : Fin (2 * r) => ⟨v, false⟩)

/-- Block clauses `P_i = {v1 i, v2 i}`, `Q_i = {-v1 i, v2 i}`, `R_i = {-v2 i, v1 i}`. -/
def clauseP {r : ℕ} (i : Fin r) : Clause (Fin (2 * r)) :=
  {⟨v1 i, true⟩, ⟨v2 i, true⟩}

def clauseQ {r : ℕ} (i : Fin r) : Clause (Fin (2 * r)) :=
  {⟨v1 i, false⟩, ⟨v2 i, true⟩}

def clauseR {r : ℕ} (i : Fin r) : Clause (Fin (2 * r)) :=
  {⟨v2 i, false⟩, ⟨v1 i, true⟩}

/-- Clause tags indexing the `1 + 3r` distinct clauses of `F_k` (`r = k - 1`). -/
inductive ClauseTag (r : ℕ) where
  | negAll : ClauseTag r
  | tagP (i : Fin r) : ClauseTag r
  | tagQ (i : Fin r) : ClauseTag r
  | tagR (i : Fin r) : ClauseTag r
  deriving DecidableEq

instance (r : ℕ) : Fintype (ClauseTag r) :=
  Fintype.ofEquiv (Unit ⊕ Fin r ⊕ Fin r ⊕ Fin r)
    { toFun := fun
        | Sum.inl () => ClauseTag.negAll
        | Sum.inr (Sum.inl i) => ClauseTag.tagP i
        | Sum.inr (Sum.inr (Sum.inl i)) => ClauseTag.tagQ i
        | Sum.inr (Sum.inr (Sum.inr i)) => ClauseTag.tagR i
      invFun := fun
        | ClauseTag.negAll => Sum.inl ()
        | ClauseTag.tagP i => Sum.inr (Sum.inl i)
        | ClauseTag.tagQ i => Sum.inr (Sum.inr (Sum.inl i))
        | ClauseTag.tagR i => Sum.inr (Sum.inr (Sum.inr i))
      left_inv := by rintro (⟨⟩ | i | i | i) <;> rfl
      right_inv := by rintro (_ | i | i | i) <;> rfl }

lemma card_ClauseTag (r : ℕ) : Fintype.card (ClauseTag r) = 1 + 3 * r := by
  have h : Fintype.card (ClauseTag r) = Fintype.card (Unit ⊕ Fin r ⊕ Fin r ⊕ Fin r) := by
    apply Fintype.card_congr
    exact
      { toFun := fun
          | ClauseTag.negAll => Sum.inl ()
          | ClauseTag.tagP i => Sum.inr (Sum.inl i)
          | ClauseTag.tagQ i => Sum.inr (Sum.inr (Sum.inl i))
          | ClauseTag.tagR i => Sum.inr (Sum.inr (Sum.inr i))
        invFun := fun
          | Sum.inl () => ClauseTag.negAll
          | Sum.inr (Sum.inl i) => ClauseTag.tagP i
          | Sum.inr (Sum.inr (Sum.inl i)) => ClauseTag.tagQ i
          | Sum.inr (Sum.inr (Sum.inr i)) => ClauseTag.tagR i
        left_inv := by rintro (_ | i | i | i) <;> rfl
        right_inv := by rintro (⟨⟩ | i | i | i) <;> rfl }
  rw [h]
  simp only [Fintype.card_sum, Fintype.card_unit, Fintype.card_fin]
  omega

def tagToClause {r : ℕ} : ClauseTag r → Clause (Fin (2 * r))
  | ClauseTag.negAll => clauseN r
  | ClauseTag.tagP i => clauseP i
  | ClauseTag.tagQ i => clauseQ i
  | ClauseTag.tagR i => clauseR i

/-- All `1 + 3r` clauses in `tagToClause` are pairwise distinct! -/
lemma tagToClause_injective (r : ℕ) : Function.Injective (@tagToClause r) := by
  have hpos_not_in_N : ∀ v : Fin (2 * r), (⟨v, true⟩ : Lit (Fin (2 * r))) ∉ clauseN r := by
    intro v hv; simp [clauseN] at hv
  intro a b hEq
  cases a <;> cases b <;> dsimp [tagToClause] at hEq
  · rfl
  · rename_i i
    exfalso; have : (⟨v1 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseN r := by rw [hEq]; simp [clauseP]
    exact hpos_not_in_N _ this
  · rename_i i
    exfalso; have : (⟨v2 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseN r := by rw [hEq]; simp [clauseQ]
    exact hpos_not_in_N _ this
  · rename_i i
    exfalso; have : (⟨v1 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseN r := by rw [hEq]; simp [clauseR]
    exact hpos_not_in_N _ this
  · rename_i i
    exfalso; have : (⟨v1 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseN r := by rw [← hEq]; simp [clauseP]
    exact hpos_not_in_N _ this
  · rename_i i j
    have hmem : (⟨v1 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseP j := by rw [← hEq]; simp [clauseP]
    simp only [clauseP, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq, and_true] at hmem
    rcases hmem with h1 | h2
    · rw [v1_inj h1]
    · exact absurd h2 (v1_ne_v2 i j)
  · rename_i i j
    exfalso
    have hmem : (⟨v1 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseQ j := by rw [← hEq]; simp [clauseP]
    simp only [clauseQ, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, and_false, false_or, and_true] at hmem
    exact v1_ne_v2 i j hmem
  · rename_i i j
    exfalso
    have hmem : (⟨v2 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseR j := by rw [← hEq]; simp [clauseP]
    simp only [clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, and_false, false_or, and_true] at hmem
    exact (v1_ne_v2 j i) hmem.symm
  · rename_i i
    exfalso; have : (⟨v2 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseN r := by rw [← hEq]; simp [clauseQ]
    exact hpos_not_in_N _ this
  · rename_i i j
    exfalso
    have hmem : (⟨v1 j, true⟩ : Lit (Fin (2 * r))) ∈ clauseQ i := by rw [hEq]; simp [clauseP]
    simp only [clauseQ, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, and_false, false_or, and_true] at hmem
    exact v1_ne_v2 j i hmem
  · rename_i i j
    have hmem : (⟨v2 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseQ j := by rw [← hEq]; simp [clauseQ]
    simp only [clauseQ, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, and_false, false_or, and_true] at hmem
    rw [v2_inj hmem]
  · rename_i i j
    exfalso
    have hmem : (⟨v2 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseR j := by rw [← hEq]; simp [clauseQ]
    simp only [clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, and_false, false_or, and_true] at hmem
    exact (v1_ne_v2 j i) hmem.symm
  · rename_i i
    exfalso; have : (⟨v1 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseN r := by rw [← hEq]; simp [clauseR]
    exact hpos_not_in_N _ this
  · rename_i i j
    exfalso
    have hmem : (⟨v2 j, true⟩ : Lit (Fin (2 * r))) ∈ clauseR i := by rw [hEq]; simp [clauseP]
    simp only [clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, and_false, false_or, and_true] at hmem
    exact (v1_ne_v2 i j) hmem.symm
  · rename_i i j
    exfalso
    have hmem : (⟨v2 j, true⟩ : Lit (Fin (2 * r))) ∈ clauseR i := by rw [hEq]; simp [clauseQ]
    simp only [clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, and_false, false_or, and_true] at hmem
    exact (v1_ne_v2 i j) hmem.symm
  · rename_i i j
    have hmem : (⟨v1 i, true⟩ : Lit (Fin (2 * r))) ∈ clauseR j := by rw [← hEq]; simp [clauseR]
    simp only [clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, and_false, false_or, and_true] at hmem
    rw [v1_inj hmem]

/-- The explicit clause-set `F_k` (`r = k - 1`) on `Fin (2 * (k - 1))`. -/
def Fk (k : ℕ) : ClauseSet (Fin (2 * (k - 1))) :=
  Finset.univ.image (@tagToClause (k - 1))

lemma Fk_card {k : ℕ} (hk : 2 ≤ k) : (Fk k).card = 3 * k - 2 := by
  unfold Fk
  rw [Finset.card_image_of_injective _ (tagToClause_injective (k - 1)), Finset.card_univ,
      card_ClauseTag]
  omega

lemma Fk_varsOf {k : ℕ} : varsOf (Fk k) = Finset.univ := by
  ext v
  simp only [Finset.mem_univ, iff_true, varsOf, Finset.mem_biUnion, Finset.mem_image, Fk]
  refine ⟨clauseN (k - 1), ⟨ClauseTag.negAll, trivial, rfl⟩, ⟨v, false⟩, ?_, rfl⟩
  simp [clauseN]

lemma Fk_clashFree (k : ℕ) : (Fk k).ClashFree := by
  intro C hC ⟨v, hpos, hneg⟩
  rcases Finset.mem_image.mp hC with ⟨tag, _, rfl⟩
  cases tag with
  | negAll => simp [tagToClause, clauseN] at hpos
  | tagP i => simp [tagToClause, clauseP] at hneg
  | tagQ i =>
    simp only [tagToClause, clauseQ, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, Bool.false_eq_true, and_false, and_true, false_or, or_false] at hpos hneg
    exact v1_ne_v2 i i (hneg.symm.trans hpos)
  | tagR i =>
    simp only [tagToClause, clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, Bool.false_eq_true, and_false, and_true, false_or, or_false] at hpos hneg
    exact v1_ne_v2 i i (hpos.symm.trans hneg)

lemma Fk_litDeg_eq_two {k : ℕ} (v : Fin (2 * (k - 1))) (b : Bool) :
    litDeg (Fk k) ⟨v, b⟩ = 2 := by
  unfold litDeg Fk
  rw [Finset.filter_image, Finset.card_image_of_injective _ (tagToClause_injective (k - 1))]
  have hv_cases : ∃ i : Fin (k - 1), v = v1 i ∨ v = v2 i := by
    refine ⟨⟨v.val / 2, by have := v.isLt; omega⟩, ?_⟩
    by_cases heven : v.val % 2 = 0
    · exact Or.inl (Fin.ext (by dsimp [v1]; omega))
    · exact Or.inr (Fin.ext (by dsimp [v2]; omega))
  rcases hv_cases with ⟨i, rfl | rfl⟩
  · cases b
    · -- `-v1 i` occurs in `{negAll, tagQ i}`
      have hset : Finset.univ.filter (fun t : ClauseTag (k - 1) => ⟨v1 i, false⟩ ∈ tagToClause t) =
          {ClauseTag.negAll, ClauseTag.tagQ i} := by
        ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
          Finset.mem_singleton]
        cases t with
        | negAll => simp [tagToClause, clauseN]
        | tagP j => simp [tagToClause, clauseP]
        | tagQ j =>
          simp only [tagToClause, clauseQ, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     Bool.false_eq_true, and_false, or_false, and_true, ClauseTag.tagQ.injEq,
                     reduceCtorEq, false_or]
          exact ⟨fun h => (v1_inj h).symm, fun h => by rw [h]⟩
        | tagR j =>
          simp only [tagToClause, clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     Bool.false_eq_true, and_false, or_false, and_true, reduceCtorEq, or_self, iff_false]
          exact v1_ne_v2 i j
      rw [hset, Finset.card_pair (by intro h; cases h)]
    · -- `+v1 i` occurs in `{tagP i, tagR i}`
      have hset : Finset.univ.filter (fun t : ClauseTag (k - 1) => ⟨v1 i, true⟩ ∈ tagToClause t) =
          {ClauseTag.tagP i, ClauseTag.tagR i} := by
        ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
          Finset.mem_singleton]
        cases t with
        | negAll => simp [tagToClause, clauseN]
        | tagP j =>
          simp only [tagToClause, clauseP, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     and_true, ClauseTag.tagP.injEq, reduceCtorEq, or_false]
          exact ⟨fun h => h.elim (fun h1 => (v1_inj h1).symm) (fun h2 => absurd h2 (v1_ne_v2 i j)),
                 fun h => Or.inl (by rw [h])⟩
        | tagQ j =>
          simp only [tagToClause, clauseQ, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     Bool.true_eq_false, and_false, false_or, and_true, reduceCtorEq, or_self, iff_false]
          exact v1_ne_v2 i j
        | tagR j =>
          simp only [tagToClause, clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     Bool.true_eq_false, and_false, false_or, and_true, ClauseTag.tagR.injEq,
                     reduceCtorEq, false_or]
          exact ⟨fun h => (v1_inj h).symm, fun h => by rw [h]⟩
      rw [hset, Finset.card_pair (by intro h; cases h)]
  · cases b
    · -- `-v2 i` occurs in `{negAll, tagR i}`
      have hset : Finset.univ.filter (fun t : ClauseTag (k - 1) => ⟨v2 i, false⟩ ∈ tagToClause t) =
          {ClauseTag.negAll, ClauseTag.tagR i} := by
        ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
          Finset.mem_singleton]
        cases t with
        | negAll => simp [tagToClause, clauseN]
        | tagP j => simp [tagToClause, clauseP]
        | tagQ j =>
          simp only [tagToClause, clauseQ, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     Bool.false_eq_true, and_false, or_false, and_true, reduceCtorEq, or_self, iff_false]
          exact (v1_ne_v2 j i).symm
        | tagR j =>
          simp only [tagToClause, clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     Bool.false_eq_true, and_false, or_false, and_true, ClauseTag.tagR.injEq,
                     reduceCtorEq, false_or]
          exact ⟨fun h => (v2_inj h).symm, fun h => by rw [h]⟩
      rw [hset, Finset.card_pair (by intro h; cases h)]
    · -- `+v2 i` occurs in `{tagP i, tagQ i}`
      have hset : Finset.univ.filter (fun t : ClauseTag (k - 1) => ⟨v2 i, true⟩ ∈ tagToClause t) =
          {ClauseTag.tagP i, ClauseTag.tagQ i} := by
        ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
          Finset.mem_singleton]
        cases t with
        | negAll => simp [tagToClause, clauseN]
        | tagP j =>
          simp only [tagToClause, clauseP, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     and_true, ClauseTag.tagP.injEq, reduceCtorEq, or_false]
          exact ⟨fun h => h.elim (fun h1 => absurd h1.symm (v1_ne_v2 j i)) (fun h2 => (v2_inj h2).symm),
                 fun h => Or.inr (by rw [h])⟩
        | tagQ j =>
          simp only [tagToClause, clauseQ, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     Bool.true_eq_false, and_false, false_or, and_true, ClauseTag.tagQ.injEq,
                     reduceCtorEq, false_or]
          exact ⟨fun h => (v2_inj h).symm, fun h => by rw [h]⟩
        | tagR j =>
          simp only [tagToClause, clauseR, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                     Bool.true_eq_false, and_false, false_or, and_true, reduceCtorEq, or_self, iff_false]
          exact (v1_ne_v2 j i).symm
      rw [hset, Finset.card_pair (by intro h; cases h)]

lemma Fk_unsat (k : ℕ) : ¬ Sat (Fk k) := by
  rintro ⟨τ, hτ⟩
  have hall_true : ∀ v : Fin (2 * (k - 1)), τ v = true := by
    intro v
    let i : Fin (k - 1) := ⟨v.val / 2, by have := v.isLt; omega⟩
    have hP := hτ (clauseP i) (Finset.mem_image.mpr ⟨ClauseTag.tagP i, Finset.mem_univ _, rfl⟩)
    have hQ := hτ (clauseQ i) (Finset.mem_image.mpr ⟨ClauseTag.tagQ i, Finset.mem_univ _, rfl⟩)
    have hR := hτ (clauseR i) (Finset.mem_image.mpr ⟨ClauseTag.tagR i, Finset.mem_univ _, rfl⟩)
    rcases hP with ⟨lP, hlP, heP⟩
    rcases hQ with ⟨lQ, hlQ, heQ⟩
    rcases hR with ⟨lR, hlR, heR⟩
    simp only [clauseP, Finset.mem_insert, Finset.mem_singleton] at hlP
    simp only [clauseQ, Finset.mem_insert, Finset.mem_singleton] at hlQ
    simp only [clauseR, Finset.mem_insert, Finset.mem_singleton] at hlR
    have hv12 : τ (v1 i) = true ∧ τ (v2 i) = true := by
      rcases hlP with rfl | rfl <;> rcases hlQ with rfl | rfl <;> rcases hlR with rfl | rfl <;>
        simp [evalLit] at heP heQ heR ⊢ <;> cases h1 : τ (v1 i) <;> cases h2 : τ (v2 i) <;>
        simp_all
    by_cases heven : v.val % 2 = 0
    · have : v = v1 i := Fin.ext (by dsimp [v1, i]; omega); rw [this]; exact hv12.1
    · have : v = v2 i := Fin.ext (by dsimp [v2, i]; omega); rw [this]; exact hv12.2
  rcases hτ (clauseN (k - 1)) (Finset.mem_image.mpr ⟨ClauseTag.negAll, Finset.mem_univ _, rfl⟩) with
    ⟨l, hl, he⟩
  rcases Finset.mem_image.mp hl with ⟨v, _, rfl⟩
  simp [evalLit, hall_true v] at he

lemma Fk_erase_sat {k : ℕ} (C : Clause (Fin (2 * (k - 1)))) (hC : C ∈ Fk k) :
    Sat ((Fk k).erase C) := by
  rcases Finset.mem_image.mp hC with ⟨tag, _, rfl⟩
  cases tag with
  | negAll =>
    refine ⟨fun _ => true, fun D hD => ?_⟩
    rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
    rcases Finset.mem_image.mp hmem with ⟨t, _, rfl⟩
    cases t with
    | negAll => exact absurd rfl hne
    | tagP j => exact ⟨⟨v1 j, true⟩, by simp [tagToClause, clauseP], by simp [evalLit]⟩
    | tagQ j => exact ⟨⟨v2 j, true⟩, by simp [tagToClause, clauseQ], by simp [evalLit]⟩
    | tagR j => exact ⟨⟨v1 j, true⟩, by simp [tagToClause, clauseR], by simp [evalLit]⟩
  | tagP i =>
    refine ⟨fun v => decide (v ≠ v1 i ∧ v ≠ v2 i), fun D hD => ?_⟩
    rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
    rcases Finset.mem_image.mp hmem with ⟨t, _, rfl⟩
    cases t with
    | negAll =>
      refine ⟨⟨v1 i, false⟩, by simp [tagToClause, clauseN], by simp [evalLit]⟩
    | tagP j =>
      have hji : j ≠ i := fun h => hne (by rw [h])
      have hv1 : v1 j ≠ v1 i := fun h => hji (v1_inj h)
      refine ⟨⟨v1 j, true⟩, by simp [tagToClause, clauseP], ?_⟩
      simp [evalLit, hv1, v1_ne_v2 j i]
    | tagQ j =>
      by_cases hji : j = i
      · subst hji; exact ⟨⟨v1 j, false⟩, by simp [tagToClause, clauseQ], by simp [evalLit]⟩
      · have hv2 : v2 j ≠ v2 i := fun h => hji (v2_inj h)
        exact ⟨⟨v2 j, true⟩, by simp [tagToClause, clauseQ],
          by simp [evalLit, (v1_ne_v2 i j).symm, hv2]⟩
    | tagR j =>
      by_cases hji : j = i
      · subst hji; exact ⟨⟨v2 j, false⟩, by simp [tagToClause, clauseR], by simp [evalLit]⟩
      · have hv1 : v1 j ≠ v1 i := fun h => hji (v1_inj h)
        exact ⟨⟨v1 j, true⟩, by simp [tagToClause, clauseR],
          by simp [evalLit, hv1, v1_ne_v2 j i]⟩
  | tagQ i =>
    refine ⟨fun v => decide (v ≠ v2 i), fun D hD => ?_⟩
    rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
    rcases Finset.mem_image.mp hmem with ⟨t, _, rfl⟩
    cases t with
    | negAll =>
      refine ⟨⟨v2 i, false⟩, by simp [tagToClause, clauseN], by simp [evalLit]⟩
    | tagP j =>
      refine ⟨⟨v1 j, true⟩, by simp [tagToClause, clauseP], by simp [evalLit, v1_ne_v2 j i]⟩
    | tagQ j =>
      have hji : j ≠ i := fun h => hne (by rw [h])
      have hv2 : v2 j ≠ v2 i := fun h => hji (v2_inj h)
      exact ⟨⟨v2 j, true⟩, by simp [tagToClause, clauseQ], by simp [evalLit, hv2]⟩
    | tagR j =>
      refine ⟨⟨v1 j, true⟩, by simp [tagToClause, clauseR], by simp [evalLit, v1_ne_v2 j i]⟩
  | tagR i =>
    refine ⟨fun v => decide (v ≠ v1 i), fun D hD => ?_⟩
    rcases Finset.mem_erase.mp hD with ⟨hne, hmem⟩
    rcases Finset.mem_image.mp hmem with ⟨t, _, rfl⟩
    cases t with
    | negAll =>
      refine ⟨⟨v1 i, false⟩, by simp [tagToClause, clauseN], by simp [evalLit]⟩
    | tagP j =>
      refine ⟨⟨v2 j, true⟩, by simp [tagToClause, clauseP], by simp [evalLit, (v1_ne_v2 i j).symm]⟩
    | tagQ j =>
      refine ⟨⟨v2 j, true⟩, by simp [tagToClause, clauseQ], by simp [evalLit, (v1_ne_v2 i j).symm]⟩
    | tagR j =>
      have hji : j ≠ i := fun h => hne (by rw [h])
      have hv1 : v1 j ≠ v1 i := fun h => hji (v1_inj h)
      exact ⟨⟨v1 j, true⟩, by simp [tagToClause, clauseR], by simp [evalLit, hv1]⟩

lemma Fk_isVMU (k : ℕ) : IsVMU (Fk k) := by
  refine ⟨⟨Fk_clashFree k, Fk_unsat k, fun C hC => Fk_erase_sat C hC⟩, fun v _ => ?_⟩
  refine ⟨fun _ => true, fun D hD => ?_⟩
  rcases Finset.mem_filter.mp hD with ⟨hmem, hno_v⟩
  rcases Finset.mem_image.mp hmem with ⟨t, _, rfl⟩
  cases t with
  | negAll =>
    exfalso
    exact hno_v ⟨v, false⟩ (by simp [tagToClause, clauseN]) rfl
  | tagP j => exact ⟨⟨v1 j, true⟩, by simp [tagToClause, clauseP], by simp [evalLit]⟩
  | tagQ j => exact ⟨⟨v2 j, true⟩, by simp [tagToClause, clauseQ], by simp [evalLit]⟩
  | tagR j => exact ⟨⟨v1 j, true⟩, by simp [tagToClause, clauseR], by simp [evalLit]⟩

/-- **Main Theorem (`arXiv:1408.0629v5` §1.3.1 `Question que:maxvdegns`):**
    1. Every `F ∈ MU'` with `n(F) > 0` has `maxvdeg F ≥ 4` (and `varDeg F v ≥ 4` for all `v ∈ var(F)`).
    2. For every `k ≥ 2`, `F_k ∈ MU'_{δ=k} ∩ VMU` has `n(F_k) = 2k - 2 > 0`, `c(F_k) = 3k - 2`,
       exact deficiency `c(F_k) - n(F_k) = k`, `maxvdeg (F_k) = 4`, literal degree `2` everywhere,
       and exact variable degree `4` everywhere — hence `maxvdeg(MU'_{δ=k}) = 4` for all `k ≥ 2`. -/
theorem theorem_kullmann_maxvdegns_exact :
    (∀ {V : Type*} [DecidableEq V] (F : ClauseSet V),
      IsMU' F → (varsOf F).Nonempty → 4 ≤ maxvdeg F ∧ ∀ v ∈ varsOf F, 4 ≤ varDeg F v) ∧
    (∀ k : ℕ, 2 ≤ k →
      IsMU' (Fk k) ∧
      IsVMU (Fk k) ∧
      (varsOf (Fk k)).card = 2 * k - 2 ∧
      (Fk k).card = 3 * k - 2 ∧
      (Fk k).card - (varsOf (Fk k)).card = k ∧
      maxvdeg (Fk k) = 4 ∧
      ∀ v : Fin (2 * (k - 1)),
        litDeg (Fk k) ⟨v, true⟩ = 2 ∧
        litDeg (Fk k) ⟨v, false⟩ = 2 ∧
        varDeg (Fk k) v = 4) := by
  refine ⟨fun F hmu' hne => ⟨lower_bound_maxvdeg F hmu' hne, lower_bound_varDeg F hmu'⟩,
          fun k hk => ?_⟩
  have hmu : IsMU (Fk k) := ⟨Fk_clashFree k, Fk_unsat k, fun C hC => Fk_erase_sat C hC⟩
  have hns : IsNonSingular (Fk k) := fun v _ => by
    rw [Fk_litDeg_eq_two v true, Fk_litDeg_eq_two v false]; exact ⟨le_rfl, le_rfl⟩
  have hvars : (varsOf (Fk k)).card = 2 * k - 2 := by
    rw [Fk_varsOf, Finset.card_univ, Fintype.card_fin]; omega
  have hcard : (Fk k).card = 3 * k - 2 := Fk_card hk
  have hmax : maxvdeg (Fk k) = 4 := by
    unfold maxvdeg
    apply le_antisymm
    · refine Finset.sup_le fun v _ => ?_
      unfold varDeg
      rw [Fk_litDeg_eq_two v true, Fk_litDeg_eq_two v false]
    · have h0 : (⟨0, by omega⟩ : Fin (2 * (k - 1))) ∈ varsOf (Fk k) := by
        rw [Fk_varsOf]; exact Finset.mem_univ _
      have hle := Finset.le_sup (f := varDeg (Fk k)) h0
      have heq : varDeg (Fk k) ⟨0, by omega⟩ = 4 := by
        unfold varDeg; rw [Fk_litDeg_eq_two _ true, Fk_litDeg_eq_two _ false]
      omega
  refine ⟨⟨hmu, hns⟩, Fk_isVMU k, hvars, hcard, by omega, hmax, fun v => ?_⟩
  refine ⟨Fk_litDeg_eq_two v true, Fk_litDeg_eq_two v false, ?_⟩
  unfold varDeg
  rw [Fk_litDeg_eq_two v true, Fk_litDeg_eq_two v false]

end OpenMath.Kullmann14080629MaxVdegNs
