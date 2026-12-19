import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Negative Resolution of `Question que:extrSED` (`arXiv:1408.0629v5` §12)

Formalization of `targets/kullmann-1408.0629-extrSED/PROOF.md`, resolving `Question que:extrSED`
of Oliver Kullmann and Xishun Zhao (`arXiv:1408.0629v1` 2014 / `v5` 2017, §12 L4072–4074)
in the negative: extremal minimally unsatisfiable clause-sets `F ∈ MU_{δ=k}` achieving
`μvd(F) = mnM(k)` need **not** lie in `SED`, already at `k = 6` (where `mnM(6) = mnM_h(6) = 8`
by `thm:supminvdegk6`, L4447–4449), even within `UHIT' ∩ SMU' ∩ VMU`, and in fact for an
infinite family `{F_s}_{s ≥ 0} ⊆ UHIT_{δ=6} ∩ SMU ∩ MU_{δ=6} ∩ VMU`.

## Main Theorems

1. `theorem1_extrSED_counterexample`: At `s = 0`, `F := Fs 0` on `Fin 5` satisfies:
   - `IsUHIT' F`, `IsSMU' F`, `IsMU' F`, `IsVMU F` (hitting, saturated, nonsingular,
     variable-minimal, minimally unsatisfiable),
   - `(varsOf F).card = 5`, `F.card = 11`, exact deficiency `δ(F) = 6`,
   - exact literal degrees `(2, 9)` on `{0, 1}` and `(4, 4)` on `{2, 3, 4}`, hence
     exact variable degrees `[11, 11, 8, 8, 8]` and minimum variable degree `minVarDeg F = 8`,
   - exact surplus `5` (witnessed by `U = {2, 3, 4}` with `subDeficiency F U = 5 < 6 = δ(F)`
     and `∀ ∅ ≠ V' ⊆ var(F), 5 ≤ subDeficiency F V'`), hence `¬ IsSED F`.
2. `corollary2_extrSED_infinite_family`: For **every** `s : ℕ`, `Fs s` on `Fin (5 + s)` satisfies:
   - `IsUHIT (Fs s)`, `IsSMU (Fs s)`, `IsMU (Fs s)`, `IsVMU (Fs s)`,
   - `(varsOf (Fs s)).card = 5 + s`, `(Fs s).card = 11 + s`, exact deficiency `δ(Fs s) = 6`,
   - exact minimum variable degree `minVarDeg (Fs s) = 8`,
   - exact surplus `5 < 6 = δ(Fs s)`, hence `¬ IsSED (Fs s)`.
-/

namespace OpenMath.Kullmann14080629ExtrSed

/-! ## Section 1: Clause-Set Definitions (`MU`, `SMU`, `UHIT`, `VMU`, `μvd`, `surp`, `SED`) -/

/-- Propositional literal over variable type `V`. -/
structure Lit (V : Type*) where
  var : V
  pos : Bool
  deriving DecidableEq

/-- Complementary literal `¬l`. -/
def Lit.neg {V : Type*} (l : Lit V) : Lit V := ⟨l.var, !l.pos⟩

@[simp] lemma Lit.neg_var {V : Type*} (l : Lit V) : l.neg.var = l.var := rfl
@[simp] lemma Lit.neg_neg {V : Type*} (l : Lit V) : l.neg.neg = l := by
  cases l with | mk v b => cases b <;> rfl

abbrev Clause (V : Type*) := Finset (Lit V)
abbrev ClauseSet (V : Type*) := Finset (Clause V)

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

def clauseVars {V : Type*} [DecidableEq V] (C : Clause V) : Finset V :=
  C.image Lit.var

def varsOf {V : Type*} [DecidableEq V] (F : ClauseSet V) : Finset V :=
  F.biUnion clauseVars

def litDeg {V : Type*} [DecidableEq V] (F : ClauseSet V) (l : Lit V) : ℕ :=
  (F.filter (fun C => l ∈ C)).card

def varDeg {V : Type*} [DecidableEq V] (F : ClauseSet V) (v : V) : ℕ :=
  litDeg F ⟨v, true⟩ + litDeg F ⟨v, false⟩

/-- Minimum variable degree `μvd(F) = min_{v ∈ var(F)} vd_F(v)` for `n(F) > 0`. -/
def minVarDeg {V : Type*} [DecidableEq V] (F : ClauseSet V) (hne : (varsOf F).Nonempty) : ℕ :=
  ((varsOf F).image (varDeg F)).min' (hne.image _)

/-- Minimally unsatisfiable (`MU`). -/
def IsMU {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  F.ClashFree ∧ ¬ Sat F ∧ ∀ C ∈ F, Sat (F.erase C)

/-- Nonsingular (`ld_F(+v) ≥ 2` and `ld_F(-v) ≥ 2` for every `v ∈ var(F)`). -/
def IsNonSingular {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  ∀ v ∈ varsOf F, 2 ≤ litDeg F ⟨v, true⟩ ∧ 2 ≤ litDeg F ⟨v, false⟩

def IsMU' {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  IsMU F ∧ IsNonSingular F

/-- Saturated minimally unsatisfiable (`SMU`). -/
def IsSMU {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  IsMU F ∧ ∀ E ∈ F, ∀ l : Lit V, l.var ∈ varsOf F → l.var ∉ clauseVars E →
    Sat (insert (insert l E) (F.erase E))

def IsSMU' {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  IsSMU F ∧ IsNonSingular F

/-- Two clauses clash iff they share a pair of complementary literals. -/
def ClausesClash {V : Type*} [DecidableEq V] (C₁ C₂ : Clause V) : Prop :=
  ∃ l ∈ C₁, l.neg ∈ C₂

/-- Hitting clause-set: every two distinct clauses clash. -/
def IsHitting {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  ∀ C₁ ∈ F, ∀ C₂ ∈ F, C₁ ≠ C₂ → ClausesClash C₁ C₂

/-- Unsatisfiable hitting clause-set (`UHIT`): clash-free, hitting, and unsatisfiable. -/
def IsUHIT {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  F.ClashFree ∧ IsHitting F ∧ ¬ Sat F

def IsUHIT' {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  IsUHIT F ∧ IsNonSingular F

/-- Variable-minimally unsatisfiable (`VMU`). -/
def IsVMU {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  IsMU F ∧ ∀ v ∈ varsOf F, Sat (F.filter (fun C => ∀ l ∈ C, l.var ≠ v))

/-- Deficiency `δ(F) = c(F) - n(F)` in `ℤ`. -/
def deficiency {V : Type*} [DecidableEq V] (F : ClauseSet V) : ℤ :=
  (F.card : ℤ) - ((varsOf F).card : ℤ)

/-- Number of clauses in `F` touching variable subset `U`: `|{C ∈ F : var(C) ∩ U ≠ ∅}|`. -/
def touchCount {V : Type*} [DecidableEq V] (F : ClauseSet V) (U : Finset V) : ℕ :=
  (F.filter (fun C => ∃ l ∈ C, l.var ∈ U)).card

/-- Multi-clause-set restriction deficiency `δ(F[U]) = |{C ∈ F : var(C) ∩ U ≠ ∅}| - |U|`. -/
def subDeficiency {V : Type*} [DecidableEq V] (F : ClauseSet V) (U : Finset V) : ℤ :=
  (touchCount F U : ℤ) - (U.card : ℤ)

/-- `F ∈ SED` (surplus equals deficiency): `δ(F) ≥ 1` and `δ(F[U]) ≥ δ(F)` for all
    nonempty `U ⊆ var(F)` (equivalently `surp(F) = δ(F)` when `∅ ∉ F` and `n(F) > 0`). -/
def IsSED {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  1 ≤ deficiency F ∧ ∀ U : Finset V, U ⊆ varsOf F → U.Nonempty → deficiency F ≤ subDeficiency F U

/-! ## Section 2: General Lemma `UHIT ⊆ SMU ⊆ MU` -/

/-- Every clash-free clause is falsified by some total assignment. -/
lemma exists_falsifying_assignment {V : Type*} [DecidableEq V] {C : Clause V} (hcf : ¬ C.IsTaut) :
    ∃ τ : V → Bool, ∀ l ∈ C, evalLit τ l = false := by
  refine ⟨fun v => decide (⟨v, false⟩ ∈ C), fun l hl => ?_⟩
  cases l with
  | mk v b =>
    cases b
    · simp [evalLit, hl]
    · have hnotf : (⟨v, false⟩ : Lit V) ∉ C := fun hf => hcf ⟨v, hl, hf⟩
      simp [evalLit, hnotf]

/-- Every unsatisfiable hitting clause-set (`UHIT`) is saturated minimally unsatisfiable (`SMU`). -/
theorem isSMU_of_isUHIT {V : Type*} [DecidableEq V] {F : ClauseSet V} (huhit : IsUHIT F) :
    IsSMU F := by
  have ⟨hcf, hhit, hunsat⟩ := huhit
  have hmin : ∀ C ∈ F, Sat (F.erase C) := by
    intro C hCF
    rcases exists_falsifying_assignment (hcf C hCF) with ⟨τ, hτC⟩
    refine ⟨τ, fun D hD => ?_⟩
    rcases Finset.mem_erase.mp hD with ⟨hDC, hDF⟩
    rcases hhit C hCF D hDF hDC.symm with ⟨l, hlC, hlnegD⟩
    refine ⟨l.neg, hlnegD, ?_⟩
    rw [evalLit_neg, hτC l hlC]
    rfl
  refine ⟨⟨hcf, hunsat, hmin⟩, fun E hEF l _ hnotvar => ?_⟩
  rcases exists_falsifying_assignment (hcf E hEF) with ⟨τ, hτE⟩
  let τ' : V → Bool := fun v => if v = l.var then l.pos else τ v
  have hτ'E : ∀ y ∈ E, evalLit τ' y = false := by
    intro y hyE
    have hne : y.var ≠ l.var := fun h =>
      hnotvar (Finset.mem_image.mpr ⟨y, hyE, h⟩)
    simpa [τ', evalLit, hne] using hτE y hyE
  refine ⟨τ', fun D hD => ?_⟩
  rcases Finset.mem_insert.mp hD with rfl | hDerase
  · exact ⟨l, Finset.mem_insert_self _ _, by simp [τ', evalLit]⟩
  · rcases Finset.mem_erase.mp hDerase with ⟨hDE, hDF⟩
    rcases hhit E hEF D hDF hDE.symm with ⟨y, hyE, hynegD⟩
    refine ⟨y.neg, hynegD, ?_⟩
    rw [evalLit_neg, hτ'E y hyE]
    rfl

/-! ## Section 3: Explicit Infinite Family `F_s` (`s ≥ 0`) on `Fin (5 + s)` -/

/-- Variable indices in `Fin (5 + s)`: `0, 1` are `{1, 2}`, `2, 3, 4` are `{3, 4, 5}`,
    and `5 + j` is `w_{j+1}` for `j : Fin s`. -/
def v0 (s : ℕ) : Fin (5 + s) := ⟨0, by omega⟩
def v1 (s : ℕ) : Fin (5 + s) := ⟨1, by omega⟩
def v2 (s : ℕ) : Fin (5 + s) := ⟨2, by omega⟩
def v3 (s : ℕ) : Fin (5 + s) := ⟨3, by omega⟩
def v4 (s : ℕ) : Fin (5 + s) := ⟨4, by omega⟩
def vw {s : ℕ} (j : Fin s) : Fin (5 + s) := ⟨5 + j.val, by have := j.isLt; omega⟩

/-- The three clauses of `M({1, 2})`. -/
def clauseM0 (s : ℕ) : Clause (Fin (5 + s)) := {⟨v0 s, true⟩, ⟨v1 s, true⟩}
def clauseM1 (s : ℕ) : Clause (Fin (5 + s)) := {⟨v0 s, false⟩, ⟨v1 s, true⟩}
def clauseM2 (s : ℕ) : Clause (Fin (5 + s)) := {⟨v0 s, true⟩, ⟨v1 s, false⟩}

/-- Chain clause `{w_j, -1, -2, -w_1, ..., -w_{j-1}}`. -/
def chainClause {s : ℕ} (j : Fin s) : Clause (Fin (5 + s)) :=
  insert ⟨vw j, true⟩
    (insert ⟨v0 s, false⟩
      (insert ⟨v1 s, false⟩
        ((Finset.univ.filter (fun k : Fin s => k.val < j.val)).image
          (fun k => ⟨vw k, false⟩))))

/-- Padded `A_3({3, 4, 5})` clause `{(3,b2), (4,b3), (5,b4), -1, -2, -w_1, ..., -w_s}`. -/
def a3Clause (s : ℕ) (b2 b3 b4 : Bool) : Clause (Fin (5 + s)) :=
  insert ⟨v2 s, b2⟩
    (insert ⟨v3 s, b3⟩
      (insert ⟨v4 s, b4⟩
        (insert ⟨v0 s, false⟩
          (insert ⟨v1 s, false⟩
            (Finset.univ.image (fun k : Fin s => ⟨vw k, false⟩))))))

/-- Clause tags indexing the `11 + s` distinct clauses of `F_s`. -/
inductive ClauseTag (s : ℕ) where
  | m0 : ClauseTag s
  | m1 : ClauseTag s
  | m2 : ClauseTag s
  | chain (j : Fin s) : ClauseTag s
  | a3 (b2 b3 b4 : Bool) : ClauseTag s
  deriving DecidableEq

def clauseTagEquiv (s : ℕ) :
    ClauseTag s ≃ Unit ⊕ Unit ⊕ Unit ⊕ Fin s ⊕ (Bool × Bool × Bool) where
  toFun
    | ClauseTag.m0 => Sum.inl ()
    | ClauseTag.m1 => Sum.inr (Sum.inl ())
    | ClauseTag.m2 => Sum.inr (Sum.inr (Sum.inl ()))
    | ClauseTag.chain j => Sum.inr (Sum.inr (Sum.inr (Sum.inl j)))
    | ClauseTag.a3 b2 b3 b4 => Sum.inr (Sum.inr (Sum.inr (Sum.inr (b2, b3, b4))))
  invFun
    | Sum.inl () => ClauseTag.m0
    | Sum.inr (Sum.inl ()) => ClauseTag.m1
    | Sum.inr (Sum.inr (Sum.inl ())) => ClauseTag.m2
    | Sum.inr (Sum.inr (Sum.inr (Sum.inl j))) => ClauseTag.chain j
    | Sum.inr (Sum.inr (Sum.inr (Sum.inr (b2, b3, b4)))) => ClauseTag.a3 b2 b3 b4
  left_inv := by rintro (_ | _ | _ | j | ⟨b2, b3, b4⟩) <;> rfl
  right_inv := by rintro (⟨⟩ | ⟨⟩ | ⟨⟩ | j | ⟨b2, b3, b4⟩) <;> rfl

instance (s : ℕ) : Fintype (ClauseTag s) :=
  Fintype.ofEquiv _ (clauseTagEquiv s).symm

lemma card_ClauseTag (s : ℕ) : Fintype.card (ClauseTag s) = 11 + s := by
  rw [Fintype.card_congr (clauseTagEquiv s)]
  simp only [Fintype.card_sum, Fintype.card_unit, Fintype.card_fin, Fintype.card_prod,
             Fintype.card_bool]
  omega

def tagToClause {s : ℕ} : ClauseTag s → Clause (Fin (5 + s))
  | ClauseTag.m0 => clauseM0 s
  | ClauseTag.m1 => clauseM1 s
  | ClauseTag.m2 => clauseM2 s
  | ClauseTag.chain j => chainClause j
  | ClauseTag.a3 b2 b3 b4 => a3Clause s b2 b3 b4

/-- The explicit clause-set `F_s` (`s ≥ 0`) on `Fin (5 + s)`. -/
def Fs (s : ℕ) : ClauseSet (Fin (5 + s)) :=
  Finset.univ.image (@tagToClause s)

/-- Helper: every `tagToClause t` is clash-free. -/
lemma tagToClause_not_taut {s : ℕ} (t : ClauseTag s) : ¬ (tagToClause t).IsTaut := by
  rintro ⟨v, hpos, hneg⟩
  cases t with
  | m0 =>
    simp only [tagToClause, clauseM0, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.false_eq_true, and_false, or_self] at hneg
  | m1 =>
    simp only [tagToClause, clauseM1, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, Bool.false_eq_true, and_false, and_true, false_or, or_false] at hpos hneg
    have h01 : (v0 s).val = (v1 s).val := by rw [← hneg, hpos]
    dsimp [v0, v1] at h01; omega
  | m2 =>
    simp only [tagToClause, clauseM2, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
               Bool.true_eq_false, Bool.false_eq_true, and_false, and_true, false_or, or_false] at hpos hneg
    have h01 : (v0 s).val = (v1 s).val := by rw [← hpos, hneg]
    dsimp [v0, v1] at h01; omega
  | chain j =>
    simp only [tagToClause, chainClause, Finset.mem_insert, Finset.mem_image, Finset.mem_filter,
               Finset.mem_univ, true_and, Lit.mk.injEq, Bool.true_eq_false, Bool.false_eq_true,
               and_false, and_true, false_or, or_false, exists_false] at hpos hneg
    rcases hneg with hv0 | hv1 | ⟨k, hkj, hvk⟩
    · have := congrArg Fin.val (hpos.symm.trans hv0); dsimp [vw, v0] at this; omega
    · have := congrArg Fin.val (hpos.symm.trans hv1); dsimp [vw, v1] at this; omega
    · have := congrArg Fin.val (hpos.symm.trans hvk.symm); dsimp [vw] at this; omega
  | a3 b2 b3 b4 =>
    simp only [tagToClause, a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ,
               true_and, Lit.mk.injEq] at hpos hneg
    have hv_pos : v.val = 2 ∨ v.val = 3 ∨ v.val = 4 := by
      rcases hpos with ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨_, h⟩ | ⟨_, h⟩ | ⟨k, _, h⟩
      · left; exact congrArg Fin.val h
      · right; left; exact congrArg Fin.val h
      · right; right; exact congrArg Fin.val h
      · cases h
      · cases h
      · cases h
    rcases hneg with ⟨h2, hb2⟩ | ⟨h3, hb3⟩ | ⟨h4, hb4⟩ | ⟨hv0, _⟩ | ⟨hv1, _⟩ | ⟨k, hvk, _⟩
    · have hv2 : v = v2 s := h2
      subst hv2
      rcases hpos with ⟨_, hp2⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨_, h⟩ | ⟨_, h⟩ | ⟨k, _, h⟩
      · cases hb2.trans hp2.symm
      · have := congrArg Fin.val h; dsimp [v2, v3] at this; omega
      · have := congrArg Fin.val h; dsimp [v2, v4] at this; omega
      · cases h
      · cases h
      · cases h
    · have hv3 : v = v3 s := h3
      subst hv3
      rcases hpos with ⟨h, _⟩ | ⟨_, hp3⟩ | ⟨h, _⟩ | ⟨_, h⟩ | ⟨_, h⟩ | ⟨k, _, h⟩
      · have := congrArg Fin.val h; dsimp [v3, v2] at this; omega
      · cases hb3.trans hp3.symm
      · have := congrArg Fin.val h; dsimp [v3, v4] at this; omega
      · cases h
      · cases h
      · cases h
    · have hv4 : v = v4 s := h4
      subst hv4
      rcases hpos with ⟨h, _⟩ | ⟨h, _⟩ | ⟨_, hp4⟩ | ⟨_, h⟩ | ⟨_, h⟩ | ⟨k, _, h⟩
      · have := congrArg Fin.val h; dsimp [v4, v2] at this; omega
      · have := congrArg Fin.val h; dsimp [v4, v3] at this; omega
      · cases hb4.trans hp4.symm
      · cases h
      · cases h
      · cases h
    · have := congrArg Fin.val hv0; dsimp [v0] at this; omega
    · have := congrArg Fin.val hv1; dsimp [v1] at this; omega
    · have := congrArg Fin.val hvk; dsimp [vw] at this; omega

/-- Every two distinct clause tags produce clashing clauses. -/
lemma tagToClause_clash {s : ℕ} {t₁ t₂ : ClauseTag s} (hne : t₁ ≠ t₂) :
    ClausesClash (tagToClause t₁) (tagToClause t₂) := by
  have clash_symm : ∀ {A B : Clause (Fin (5 + s))}, ClausesClash A B → ClausesClash B A := by
    rintro A B ⟨l, hlA, hlB⟩; exact ⟨l.neg, hlB, by simpa using hlA⟩
  cases t₁ <;> cases t₂
  · exact absurd rfl hne
  · exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM0], by simp [tagToClause, clauseM1, Lit.neg]⟩
  · exact ⟨⟨v1 s, true⟩, by simp [tagToClause, clauseM0], by simp [tagToClause, clauseM2, Lit.neg]⟩
  · exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM0], by simp [tagToClause, chainClause, Lit.neg]⟩
  · exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM0], by simp [tagToClause, a3Clause, Lit.neg]⟩
  · exact ⟨⟨v0 s, false⟩, by simp [tagToClause, clauseM1], by simp [tagToClause, clauseM0, Lit.neg]⟩
  · exact absurd rfl hne
  · exact ⟨⟨v0 s, false⟩, by simp [tagToClause, clauseM1], by simp [tagToClause, clauseM2, Lit.neg]⟩
  · exact ⟨⟨v1 s, true⟩, by simp [tagToClause, clauseM1], by simp [tagToClause, chainClause, Lit.neg]⟩
  · exact ⟨⟨v1 s, true⟩, by simp [tagToClause, clauseM1], by simp [tagToClause, a3Clause, Lit.neg]⟩
  · exact ⟨⟨v1 s, false⟩, by simp [tagToClause, clauseM2], by simp [tagToClause, clauseM0, Lit.neg]⟩
  · exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM2], by simp [tagToClause, clauseM1, Lit.neg]⟩
  · exact absurd rfl hne
  · exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM2], by simp [tagToClause, chainClause, Lit.neg]⟩
  · exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM2], by simp [tagToClause, a3Clause, Lit.neg]⟩
  · exact ⟨⟨v0 s, false⟩, by simp [tagToClause, chainClause], by simp [tagToClause, clauseM0, Lit.neg]⟩
  · exact ⟨⟨v1 s, false⟩, by simp [tagToClause, chainClause], by simp [tagToClause, clauseM1, Lit.neg]⟩
  · exact ⟨⟨v0 s, false⟩, by simp [tagToClause, chainClause], by simp [tagToClause, clauseM2, Lit.neg]⟩
  · rename_i j₁ j₂
    have hjne : j₁ ≠ j₂ := fun h => hne (by rw [h])
    rcases lt_or_gt_of_ne (fun h => hjne (Fin.ext h)) with hlt | hgt
    · refine ⟨⟨vw j₁, true⟩, by simp [tagToClause, chainClause], ?_⟩
      simp only [tagToClause, chainClause, Lit.neg, Bool.not_true, Finset.mem_insert,
                 Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and]
      exact Or.inr (Or.inr (Or.inr ⟨j₁, hlt, rfl⟩))
    · refine ⟨⟨vw j₂, false⟩, ?_, by simp [tagToClause, chainClause, Lit.neg]⟩
      simp only [tagToClause, chainClause, Finset.mem_insert, Finset.mem_image,
                 Finset.mem_filter, Finset.mem_univ, true_and]
      exact Or.inr (Or.inr (Or.inr ⟨j₂, hgt, rfl⟩))
  · rename_i j b2 b3 b4
    refine ⟨⟨vw j, true⟩, by simp [tagToClause, chainClause], ?_⟩
    simp only [tagToClause, a3Clause, Lit.neg, Bool.not_true, Finset.mem_insert,
               Finset.mem_image, Finset.mem_univ, true_and]
    exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨j, rfl⟩))))
  · exact ⟨⟨v0 s, false⟩, by simp [tagToClause, a3Clause], by simp [tagToClause, clauseM0, Lit.neg]⟩
  · exact ⟨⟨v1 s, false⟩, by simp [tagToClause, a3Clause], by simp [tagToClause, clauseM1, Lit.neg]⟩
  · exact ⟨⟨v0 s, false⟩, by simp [tagToClause, a3Clause], by simp [tagToClause, clauseM2, Lit.neg]⟩
  · rename_i b2 b3 b4 j
    refine clash_symm ⟨⟨vw j, true⟩, by simp [tagToClause, chainClause], ?_⟩
    simp only [tagToClause, a3Clause, Lit.neg, Bool.not_true, Finset.mem_insert,
               Finset.mem_image, Finset.mem_univ, true_and]
    exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨j, rfl⟩))))
  · rename_i b2 b3 b4 c2 c3 c4
    by_cases h2 : b2 = c2
    · by_cases h3 : b3 = c3
      · have h4 : b4 ≠ c4 := fun h => hne (by rw [h2, h3, h])
        have hc4 : (!b4) = c4 := by cases b4 <;> cases c4 <;> simp_all
        refine ⟨⟨v4 s, b4⟩, by simp [tagToClause, a3Clause], ?_⟩
        rw [← hc4]; simp [tagToClause, a3Clause, Lit.neg]
      · have hc3 : (!b3) = c3 := by cases b3 <;> cases c3 <;> simp_all
        refine ⟨⟨v3 s, b3⟩, by simp [tagToClause, a3Clause], ?_⟩
        rw [← hc3]; simp [tagToClause, a3Clause, Lit.neg]
    · have hc2 : (!b2) = c2 := by cases b2 <;> cases c2 <;> simp_all
      refine ⟨⟨v2 s, b2⟩, by simp [tagToClause, a3Clause], ?_⟩
      rw [← hc2]; simp [tagToClause, a3Clause, Lit.neg]

/-- Pairwise clashing + clash-freeness immediately yields injectivity of `tagToClause`. -/
lemma tagToClause_injective (s : ℕ) : Function.Injective (@tagToClause s) := by
  intro t₁ t₂ hEq
  by_contra hne
  rcases tagToClause_clash hne with ⟨l, hl1, hl2⟩
  rw [← hEq] at hl2
  apply tagToClause_not_taut t₁
  cases l with
  | mk v b =>
    cases b
    · exact ⟨v, hl2, hl1⟩
    · exact ⟨v, hl1, hl2⟩

lemma Fs_card (s : ℕ) : (Fs s).card = 11 + s := by
  unfold Fs
  rw [Finset.card_image_of_injective _ (tagToClause_injective s), Finset.card_univ, card_ClauseTag]

lemma Fs_varsOf (s : ℕ) : varsOf (Fs s) = Finset.univ := by
  ext v
  simp only [Finset.mem_univ, iff_true, varsOf, clauseVars, Finset.mem_biUnion,
             Finset.mem_image, Fs]
  refine ⟨a3Clause s true true true, ⟨ClauseTag.a3 true true true, trivial, rfl⟩, ?_⟩
  by_cases h0 : v.val = 0
  · refine ⟨⟨v0 s, false⟩, by simp [a3Clause], Fin.ext (by dsimp [v0]; omega)⟩
  · by_cases h1 : v.val = 1
    · refine ⟨⟨v1 s, false⟩, by simp [a3Clause], Fin.ext (by dsimp [v1]; omega)⟩
    · by_cases h2 : v.val = 2
      · refine ⟨⟨v2 s, true⟩, by simp [a3Clause], Fin.ext (by dsimp [v2]; omega)⟩
      · by_cases h3 : v.val = 3
        · refine ⟨⟨v3 s, true⟩, by simp [a3Clause], Fin.ext (by dsimp [v3]; omega)⟩
        · by_cases h4 : v.val = 4
          · refine ⟨⟨v4 s, true⟩, by simp [a3Clause], Fin.ext (by dsimp [v4]; omega)⟩
          · let k : Fin s := ⟨v.val - 5, by have := v.isLt; omega⟩
            refine ⟨⟨vw k, false⟩, ?_, Fin.ext (by dsimp [vw, k]; omega)⟩
            simp only [a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ, true_and]
            exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨k, rfl⟩))))

lemma Fs_deficiency (s : ℕ) : deficiency (Fs s) = 6 := by
  unfold deficiency
  rw [Fs_card, Fs_varsOf, Finset.card_univ, Fintype.card_fin]
  omega

lemma Fs_clashFree (s : ℕ) : (Fs s).ClashFree := by
  intro C hC
  rcases Finset.mem_image.mp hC with ⟨t, _, rfl⟩
  exact tagToClause_not_taut t

lemma Fs_hitting (s : ℕ) : IsHitting (Fs s) := by
  intro C₁ hC₁ C₂ hC₂ hne
  rcases Finset.mem_image.mp hC₁ with ⟨t₁, _, rfl⟩
  rcases Finset.mem_image.mp hC₂ with ⟨t₂, _, rfl⟩
  exact tagToClause_clash (fun h => hne (by rw [h]))

lemma Fs_unsat (s : ℕ) : ¬ Sat (Fs s) := by
  rintro ⟨τ, hτ⟩
  have h01 : τ (v0 s) = true ∧ τ (v1 s) = true := by
    have hm0 := hτ (clauseM0 s) (Finset.mem_image.mpr ⟨ClauseTag.m0, Finset.mem_univ _, rfl⟩)
    have hm1 := hτ (clauseM1 s) (Finset.mem_image.mpr ⟨ClauseTag.m1, Finset.mem_univ _, rfl⟩)
    have hm2 := hτ (clauseM2 s) (Finset.mem_image.mpr ⟨ClauseTag.m2, Finset.mem_univ _, rfl⟩)
    cases h0 : τ (v0 s) <;> cases h1 : τ (v1 s) <;>
      simp [SatClause, evalLit, clauseM0, clauseM1, clauseM2, h0, h1] at hm0 hm1 hm2 ⊢
  have hw : ∀ j : Fin s, τ (vw j) = true := by
    intro j
    rcases j with ⟨jv, hj⟩
    induction jv using Nat.strong_induction_on with
    | ind n ih =>
      let j : Fin s := ⟨n, hj⟩
      have hch := hτ (chainClause j) (Finset.mem_image.mpr ⟨ClauseTag.chain j, Finset.mem_univ _, rfl⟩)
      rcases hch with ⟨l, hl, hlt⟩
      simp only [chainClause, Finset.mem_insert, Finset.mem_image, Finset.mem_filter,
                 Finset.mem_univ, true_and] at hl
      rcases hl with rfl | rfl | rfl | ⟨k, hkn, rfl⟩
      · simpa [evalLit] using hlt
      · simp [evalLit, h01.1] at hlt
      · simp [evalLit, h01.2] at hlt
      · have hk : τ (vw k) = true := ih k.val hkn k.isLt
        simp [evalLit, hk] at hlt
  have ha3 := hτ (a3Clause s (!τ (v2 s)) (!τ (v3 s)) (!τ (v4 s)))
    (Finset.mem_image.mpr ⟨ClauseTag.a3 (!τ (v2 s)) (!τ (v3 s)) (!τ (v4 s)), Finset.mem_univ _, rfl⟩)
  rcases ha3 with ⟨l, hl, hlt⟩
  simp only [a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ, true_and] at hl
  rcases hl with rfl | rfl | rfl | rfl | rfl | ⟨k, rfl⟩
  · cases h : τ (v2 s) <;> simp [evalLit, h] at hlt
  · cases h : τ (v3 s) <;> simp [evalLit, h] at hlt
  · cases h : τ (v4 s) <;> simp [evalLit, h] at hlt
  · simp [evalLit, h01.1] at hlt
  · simp [evalLit, h01.2] at hlt
  · simp [evalLit, hw k] at hlt

lemma Fs_isUHIT (s : ℕ) : IsUHIT (Fs s) :=
  ⟨Fs_clashFree s, Fs_hitting s, Fs_unsat s⟩

lemma Fs_isSMU (s : ℕ) : IsSMU (Fs s) :=
  isSMU_of_isUHIT (Fs_isUHIT s)

lemma Fs_isVMU (s : ℕ) : IsVMU (Fs s) := by
  refine ⟨(Fs_isSMU s).1, fun v _ => ?_⟩
  by_cases h01 : v = v0 s ∨ v = v1 s
  · -- Every clause of `F_s` mentions both `v0` and `v1`, so filtering leaves `∅`!
    refine ⟨fun _ => true, fun D hD => ?_⟩
    rcases Finset.mem_filter.mp hD with ⟨hmem, hnov⟩
    rcases Finset.mem_image.mp hmem with ⟨t, _, rfl⟩
    exfalso
    rcases h01 with rfl | rfl
    · cases t with
      | m0 => exact hnov ⟨v0 s, true⟩ (by simp [tagToClause, clauseM0]) rfl
      | m1 => exact hnov ⟨v0 s, false⟩ (by simp [tagToClause, clauseM1]) rfl
      | m2 => exact hnov ⟨v0 s, true⟩ (by simp [tagToClause, clauseM2]) rfl
      | chain j => exact hnov ⟨v0 s, false⟩ (by simp [tagToClause, chainClause]) rfl
      | a3 b2 b3 b4 => exact hnov ⟨v0 s, false⟩ (by simp [tagToClause, a3Clause]) rfl
    · cases t with
      | m0 => exact hnov ⟨v1 s, true⟩ (by simp [tagToClause, clauseM0]) rfl
      | m1 => exact hnov ⟨v1 s, true⟩ (by simp [tagToClause, clauseM1]) rfl
      | m2 => exact hnov ⟨v1 s, false⟩ (by simp [tagToClause, clauseM2]) rfl
      | chain j => exact hnov ⟨v1 s, false⟩ (by simp [tagToClause, chainClause]) rfl
      | a3 b2 b3 b4 => exact hnov ⟨v1 s, false⟩ (by simp [tagToClause, a3Clause]) rfl
  · -- Setting `τ ≡ true` satisfies every `m0, m1, m2, chain j`, and no `a3` survives filtering!
    refine ⟨fun _ => true, fun D hD => ?_⟩
    rcases Finset.mem_filter.mp hD with ⟨hmem, hnov⟩
    rcases Finset.mem_image.mp hmem with ⟨t, _, rfl⟩
    cases t with
    | m0 => exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM0], by simp [evalLit]⟩
    | m1 => exact ⟨⟨v1 s, true⟩, by simp [tagToClause, clauseM1], by simp [evalLit]⟩
    | m2 => exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM2], by simp [evalLit]⟩
    | chain j => exact ⟨⟨vw j, true⟩, by simp [tagToClause, chainClause], by simp [evalLit]⟩
    | a3 b2 b3 b4 =>
      exfalso
      have hnv0 : v.val ≠ 0 := fun h => h01 (Or.inl (Fin.ext h))
      have hnv1 : v.val ≠ 1 := fun h => h01 (Or.inr (Fin.ext h))
      by_cases h2 : v.val = 2
      · exact hnov ⟨v2 s, b2⟩ (by simp [tagToClause, a3Clause]) (Fin.ext (by dsimp [v2]; omega))
      · by_cases h3 : v.val = 3
        · exact hnov ⟨v3 s, b3⟩ (by simp [tagToClause, a3Clause]) (Fin.ext (by dsimp [v3]; omega))
        · by_cases h4 : v.val = 4
          · exact hnov ⟨v4 s, b4⟩ (by simp [tagToClause, a3Clause]) (Fin.ext (by dsimp [v4]; omega))
          · let k : Fin s := ⟨v.val - 5, by have := v.isLt; omega⟩
            have hmemk : (⟨vw k, false⟩ : Lit (Fin (5 + s))) ∈ a3Clause s b2 b3 b4 := by
              simp only [a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ, true_and]
              exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨k, rfl⟩))))
            exact hnov ⟨vw k, false⟩ hmemk (Fin.ext (by dsimp [vw, k]; omega))

/-! ## Section 4: Literal Degrees, Variable Degrees, and Exact `μvd(F_s) = 8` -/

lemma litDeg_eq_filter_tag (s : ℕ) (l : Lit (Fin (5 + s))) :
    litDeg (Fs s) l = (Finset.univ.filter (fun t : ClauseTag s => l ∈ tagToClause t)).card := by
  unfold litDeg Fs
  rw [Finset.filter_image, Finset.card_image_of_injective _ (tagToClause_injective s)]

lemma litDeg_v0_true (s : ℕ) : litDeg (Fs s) ⟨v0 s, true⟩ = 2 := by
  rw [litDeg_eq_filter_tag]
  have hset : Finset.univ.filter (fun t : ClauseTag s => ⟨v0 s, true⟩ ∈ tagToClause t) =
      {ClauseTag.m0, ClauseTag.m2} := by
    ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
      Finset.mem_singleton]
    cases t with
    | m0 => simp [tagToClause, clauseM0]
    | m1 =>
      simp only [tagToClause, clauseM1, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 Bool.true_eq_false, and_false, false_or, and_true, reduceCtorEq, or_self, iff_false]
      intro h; have := congrArg Fin.val h; dsimp [v0, v1] at this; omega
    | m2 => simp [tagToClause, clauseM2]
    | chain j =>
      simp only [tagToClause, chainClause, Finset.mem_insert, Finset.mem_image, Finset.mem_filter,
                 Finset.mem_univ, true_and, Lit.mk.injEq, Bool.true_eq_false, and_false, and_true,
                 or_false, exists_false, reduceCtorEq, or_self, iff_false]
      intro h; have := congrArg Fin.val h; dsimp [v0, vw] at this; omega
    | a3 b2 b3 b4 =>
      simp only [tagToClause, a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ,
                 Lit.mk.injEq, Bool.true_eq_false, and_false, or_false, exists_false,
                 reduceCtorEq, or_self, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩) <;>
        (have := congrArg Fin.val h; dsimp [v0, v2, v3, v4] at this; omega)
  rw [hset, Finset.card_pair (by intro h; cases h)]

lemma litDeg_v0_false (s : ℕ) : litDeg (Fs s) ⟨v0 s, false⟩ = 9 + s := by
  rw [litDeg_eq_filter_tag]
  have hcompl : Finset.univ.filter (fun t : ClauseTag s => ⟨v0 s, false⟩ ∈ tagToClause t) =
      (Finset.univ.erase ClauseTag.m0).erase ClauseTag.m2 := by
    ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_erase]
    cases t with
    | m0 =>
      simp [tagToClause, clauseM0]
    | m1 =>
      simp [tagToClause, clauseM1]
    | m2 =>
      simp only [tagToClause, clauseM2, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 Bool.false_eq_true, and_false, false_or, and_true, ne_eq, not_true_eq_false,
                 false_and, iff_false]
      intro h; have := congrArg Fin.val h; dsimp [v0, v1] at this; omega
    | chain j => simp [tagToClause, chainClause]
    | a3 b2 b3 b4 => simp [tagToClause, a3Clause]
  have hm2 : ClauseTag.m2 ∈ (Finset.univ : Finset (ClauseTag s)).erase ClauseTag.m0 :=
    Finset.mem_erase.mpr ⟨(by intro h; cases h), Finset.mem_univ _⟩
  rw [hcompl, Finset.card_erase_of_mem hm2, Finset.card_erase_of_mem (Finset.mem_univ _),
      Finset.card_univ, card_ClauseTag]
  omega

lemma litDeg_v1_true (s : ℕ) : litDeg (Fs s) ⟨v1 s, true⟩ = 2 := by
  rw [litDeg_eq_filter_tag]
  have hset : Finset.univ.filter (fun t : ClauseTag s => ⟨v1 s, true⟩ ∈ tagToClause t) =
      {ClauseTag.m0, ClauseTag.m1} := by
    ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
      Finset.mem_singleton]
    cases t with
    | m0 => simp [tagToClause, clauseM0]
    | m1 => simp [tagToClause, clauseM1]
    | m2 =>
      simp only [tagToClause, clauseM2, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 Bool.true_eq_false, and_false, or_false, and_true, reduceCtorEq, or_self, iff_false]
      intro h; have := congrArg Fin.val h; dsimp [v0, v1] at this; omega
    | chain j =>
      simp only [tagToClause, chainClause, Finset.mem_insert, Finset.mem_image, Finset.mem_filter,
                 Finset.mem_univ, true_and, Lit.mk.injEq, Bool.true_eq_false, and_false, and_true,
                 or_false, exists_false, reduceCtorEq, or_self, iff_false]
      intro h; have := congrArg Fin.val h; dsimp [v1, vw] at this; omega
    | a3 b2 b3 b4 =>
      simp only [tagToClause, a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ,
                 Lit.mk.injEq, Bool.true_eq_false, and_false, or_false, exists_false,
                 reduceCtorEq, or_self, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩) <;>
        (have := congrArg Fin.val h; dsimp [v1, v2, v3, v4] at this; omega)
  rw [hset, Finset.card_pair (by intro h; cases h)]

lemma litDeg_v1_false (s : ℕ) : litDeg (Fs s) ⟨v1 s, false⟩ = 9 + s := by
  rw [litDeg_eq_filter_tag]
  have hcompl : Finset.univ.filter (fun t : ClauseTag s => ⟨v1 s, false⟩ ∈ tagToClause t) =
      (Finset.univ.erase ClauseTag.m0).erase ClauseTag.m1 := by
    ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_erase]
    cases t with
    | m0 => simp [tagToClause, clauseM0]
    | m1 =>
      simp only [tagToClause, clauseM1, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 Bool.false_eq_true, and_false, or_false, and_true, ne_eq, not_true_eq_false,
                 false_and, iff_false]
      intro h; have := congrArg Fin.val h; dsimp [v0, v1] at this; omega
    | m2 => simp [tagToClause, clauseM2]
    | chain j => simp [tagToClause, chainClause]
    | a3 b2 b3 b4 => simp [tagToClause, a3Clause]
  have hm1 : ClauseTag.m1 ∈ (Finset.univ : Finset (ClauseTag s)).erase ClauseTag.m0 :=
    Finset.mem_erase.mpr ⟨(by intro h; cases h), Finset.mem_univ _⟩
  rw [hcompl, Finset.card_erase_of_mem hm1, Finset.card_erase_of_mem (Finset.mem_univ _),
      Finset.card_univ, card_ClauseTag]
  omega

lemma litDeg_v2 (s : ℕ) (b : Bool) : litDeg (Fs s) ⟨v2 s, b⟩ = 4 := by
  rw [litDeg_eq_filter_tag]
  let f : Bool × Bool → ClauseTag s := fun p => ClauseTag.a3 b p.1 p.2
  have hf_inj : Function.Injective f := by
    rintro ⟨x1, y1⟩ ⟨x2, y2⟩ h; cases h; rfl
  have hset : Finset.univ.filter (fun t : ClauseTag s => ⟨v2 s, b⟩ ∈ tagToClause t) =
      Finset.univ.image f := by
    ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, f]
    cases t with
    | m0 =>
      simp only [tagToClause, clauseM0, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩) <;> (have := congrArg Fin.val h; dsimp [v2, v0, v1] at this; omega)
    | m1 =>
      simp only [tagToClause, clauseM1, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩) <;> (have := congrArg Fin.val h; dsimp [v2, v0, v1] at this; omega)
    | m2 =>
      simp only [tagToClause, clauseM2, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩) <;> (have := congrArg Fin.val h; dsimp [v2, v0, v1] at this; omega)
    | chain j =>
      simp only [tagToClause, chainClause, Finset.mem_insert, Finset.mem_image, Finset.mem_filter,
                 Finset.mem_univ, true_and, Lit.mk.injEq, reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨k, _, h, _⟩) <;>
        (have := congrArg Fin.val h; dsimp [v2, v0, v1, vw] at this; omega)
    | a3 b2 b3 b4 =>
      constructor
      · intro hmem
        simp only [tagToClause, a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ,
                   true_and, Lit.mk.injEq] at hmem
        rcases hmem with ⟨_, rfl⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨k, h, _⟩
        · exact ⟨(b3, b4), rfl⟩
        · have := congrArg Fin.val h; dsimp [v2, v3] at this; omega
        · have := congrArg Fin.val h; dsimp [v2, v4] at this; omega
        · have := congrArg Fin.val h; dsimp [v2, v0] at this; omega
        · have := congrArg Fin.val h; dsimp [v2, v1] at this; omega
        · have := congrArg Fin.val h; dsimp [v2, vw] at this; omega
      · rintro ⟨⟨x, y⟩, hEq⟩
        cases hEq
        simp [tagToClause, a3Clause]
  rw [hset, Finset.card_image_of_injective _ hf_inj, Finset.card_univ, Fintype.card_prod,
      Fintype.card_bool]

lemma litDeg_v3 (s : ℕ) (b : Bool) : litDeg (Fs s) ⟨v3 s, b⟩ = 4 := by
  rw [litDeg_eq_filter_tag]
  let f : Bool × Bool → ClauseTag s := fun p => ClauseTag.a3 p.1 b p.2
  have hf_inj : Function.Injective f := by
    rintro ⟨x1, y1⟩ ⟨x2, y2⟩ h; cases h; rfl
  have hset : Finset.univ.filter (fun t : ClauseTag s => ⟨v3 s, b⟩ ∈ tagToClause t) =
      Finset.univ.image f := by
    ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, f]
    cases t with
    | m0 =>
      simp only [tagToClause, clauseM0, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩) <;> (have := congrArg Fin.val h; dsimp [v3, v0, v1] at this; omega)
    | m1 =>
      simp only [tagToClause, clauseM1, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩) <;> (have := congrArg Fin.val h; dsimp [v3, v0, v1] at this; omega)
    | m2 =>
      simp only [tagToClause, clauseM2, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩) <;> (have := congrArg Fin.val h; dsimp [v3, v0, v1] at this; omega)
    | chain j =>
      simp only [tagToClause, chainClause, Finset.mem_insert, Finset.mem_image, Finset.mem_filter,
                 Finset.mem_univ, true_and, Lit.mk.injEq, reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨k, _, h, _⟩) <;>
        (have := congrArg Fin.val h; dsimp [v3, v0, v1, vw] at this; omega)
    | a3 b2 b3 b4 =>
      constructor
      · intro hmem
        simp only [tagToClause, a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ,
                   true_and, Lit.mk.injEq] at hmem
        rcases hmem with ⟨h, _⟩ | ⟨_, rfl⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨k, h, _⟩
        · have := congrArg Fin.val h; dsimp [v3, v2] at this; omega
        · exact ⟨(b2, b4), rfl⟩
        · have := congrArg Fin.val h; dsimp [v3, v4] at this; omega
        · have := congrArg Fin.val h; dsimp [v3, v0] at this; omega
        · have := congrArg Fin.val h; dsimp [v3, v1] at this; omega
        · have := congrArg Fin.val h; dsimp [v3, vw] at this; omega
      · rintro ⟨⟨x, y⟩, hEq⟩
        cases hEq
        simp [tagToClause, a3Clause]
  rw [hset, Finset.card_image_of_injective _ hf_inj, Finset.card_univ, Fintype.card_prod,
      Fintype.card_bool]

lemma litDeg_v4 (s : ℕ) (b : Bool) : litDeg (Fs s) ⟨v4 s, b⟩ = 4 := by
  rw [litDeg_eq_filter_tag]
  let f : Bool × Bool → ClauseTag s := fun p => ClauseTag.a3 p.1 p.2 b
  have hf_inj : Function.Injective f := by
    rintro ⟨x1, y1⟩ ⟨x2, y2⟩ h; cases h; rfl
  have hset : Finset.univ.filter (fun t : ClauseTag s => ⟨v4 s, b⟩ ∈ tagToClause t) =
      Finset.univ.image f := by
    ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, f]
    cases t with
    | m0 =>
      simp only [tagToClause, clauseM0, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩) <;> (have := congrArg Fin.val h; dsimp [v4, v0, v1] at this; omega)
    | m1 =>
      simp only [tagToClause, clauseM1, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩) <;> (have := congrArg Fin.val h; dsimp [v4, v0, v1] at this; omega)
    | m2 =>
      simp only [tagToClause, clauseM2, Finset.mem_insert, Finset.mem_singleton, Lit.mk.injEq,
                 reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩) <;> (have := congrArg Fin.val h; dsimp [v4, v0, v1] at this; omega)
    | chain j =>
      simp only [tagToClause, chainClause, Finset.mem_insert, Finset.mem_image, Finset.mem_filter,
                 Finset.mem_univ, true_and, Lit.mk.injEq, reduceCtorEq, exists_false, iff_false]
      rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨k, _, h, _⟩) <;>
        (have := congrArg Fin.val h; dsimp [v4, v0, v1, vw] at this; omega)
    | a3 b2 b3 b4 =>
      constructor
      · intro hmem
        simp only [tagToClause, a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ,
                   true_and, Lit.mk.injEq] at hmem
        rcases hmem with ⟨h, _⟩ | ⟨h, _⟩ | ⟨_, rfl⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨k, h, _⟩
        · have := congrArg Fin.val h; dsimp [v4, v2] at this; omega
        · have := congrArg Fin.val h; dsimp [v4, v3] at this; omega
        · exact ⟨(b2, b3), rfl⟩
        · have := congrArg Fin.val h; dsimp [v4, v0] at this; omega
        · have := congrArg Fin.val h; dsimp [v4, v1] at this; omega
        · have := congrArg Fin.val h; dsimp [v4, vw] at this; omega
      · rintro ⟨⟨x, y⟩, hEq⟩
        cases hEq
        simp [tagToClause, a3Clause]
  rw [hset, Finset.card_image_of_injective _ hf_inj, Finset.card_univ, Fintype.card_prod,
      Fintype.card_bool]

lemma varDeg_vw_ge_nine {s : ℕ} (j : Fin s) : 9 ≤ varDeg (Fs s) (vw j) := by
  unfold varDeg
  have hpos : 1 ≤ litDeg (Fs s) ⟨vw j, true⟩ := by
    rw [litDeg_eq_filter_tag]
    exact Finset.card_pos.mpr ⟨ClauseTag.chain j,
      Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simp [tagToClause, chainClause]⟩⟩
  have hneg : 8 ≤ litDeg (Fs s) ⟨vw j, false⟩ := by
    rw [litDeg_eq_filter_tag]
    let g : Bool × Bool × Bool → ClauseTag s := fun p => ClauseTag.a3 p.1 p.2.1 p.2.2
    have hg_inj : Function.Injective g := by
      rintro ⟨a1, b1, c1⟩ ⟨a2, b2, c2⟩ h; cases h; rfl
    have hsub : Finset.univ.image g ⊆
        Finset.univ.filter (fun t : ClauseTag s => ⟨vw j, false⟩ ∈ tagToClause t) := by
      intro t ht
      rcases Finset.mem_image.mp ht with ⟨⟨b2, b3, b4⟩, _, rfl⟩
      refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
      simp only [g, tagToClause, a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ,
                 true_and]
      exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨j, rfl⟩))))
    calc 8 = (Finset.univ.image g).card := by
            rw [Finset.card_image_of_injective _ hg_inj, Finset.card_univ, Fintype.card_prod,
                Fintype.card_prod, Fintype.card_bool]
         _ ≤ _ := Finset.card_le_card hsub
  omega

lemma Fs_varDeg_ge_eight (s : ℕ) (v : Fin (5 + s)) : 8 ≤ varDeg (Fs s) v := by
  by_cases h0 : v.val = 0
  · have hv : v = v0 s := Fin.ext h0
    rw [hv, varDeg, litDeg_v0_true, litDeg_v0_false]; omega
  · by_cases h1 : v.val = 1
    · have hv : v = v1 s := Fin.ext h1
      rw [hv, varDeg, litDeg_v1_true, litDeg_v1_false]; omega
    · by_cases h2 : v.val = 2
      · have hv : v = v2 s := Fin.ext h2
        rw [hv, varDeg, litDeg_v2, litDeg_v2]
      · by_cases h3 : v.val = 3
        · have hv : v = v3 s := Fin.ext h3
          rw [hv, varDeg, litDeg_v3, litDeg_v3]
        · by_cases h4 : v.val = 4
          · have hv : v = v4 s := Fin.ext h4
            rw [hv, varDeg, litDeg_v4, litDeg_v4]
          · let j : Fin s := ⟨v.val - 5, by have := v.isLt; omega⟩
            have hv : v = vw j := Fin.ext (by dsimp [vw, j]; omega)
            rw [hv]
            have := varDeg_vw_ge_nine j
            omega

lemma Fs_varsOf_nonempty (s : ℕ) : (varsOf (Fs s)).Nonempty :=
  ⟨v0 s, by rw [Fs_varsOf]; exact Finset.mem_univ _⟩

lemma Fs_minVarDeg (s : ℕ) : minVarDeg (Fs s) (Fs_varsOf_nonempty s) = 8 := by
  unfold minVarDeg
  apply le_antisymm
  · have h8 : 8 ∈ (varsOf (Fs s)).image (varDeg (Fs s)) := by
      refine Finset.mem_image.mpr ⟨v2 s, by rw [Fs_varsOf]; exact Finset.mem_univ _, ?_⟩
      unfold varDeg; rw [litDeg_v2, litDeg_v2]
    exact Finset.min'_le _ _ h8
  · refine Finset.le_min' _ _ _ fun d hd => ?_
    rcases Finset.mem_image.mp hd with ⟨v, _, rfl⟩
    exact Fs_varDeg_ge_eight s v

/-! ## Section 5: Exact Surplus `surp(F_s) = 5 < 6 = δ(F_s)` and `F_s ∉ SED` -/

/-- Witness subset `U = {3, 4, 5}` (indices `2, 3, 4`). -/
def witnessU (s : ℕ) : Finset (Fin (5 + s)) := {v2 s, v3 s, v4 s}

lemma witnessU_card (s : ℕ) : (witnessU s).card = 3 := by
  unfold witnessU
  have h23 : v2 s ≠ v3 s := by intro h; have := congrArg Fin.val h; dsimp [v2, v3] at this; omega
  have h24 : v2 s ≠ v4 s := by intro h; have := congrArg Fin.val h; dsimp [v2, v4] at this; omega
  have h34 : v3 s ≠ v4 s := by intro h; have := congrArg Fin.val h; dsimp [v3, v4] at this; omega
  rw [Finset.card_insert_of_notMem (by simp [h23, h24]), Finset.card_pair h34]

lemma touchCount_witnessU (s : ℕ) : touchCount (Fs s) (witnessU s) = 8 := by
  unfold touchCount Fs
  rw [Finset.filter_image, Finset.card_image_of_injective _ (tagToClause_injective s)]
  let g : Bool × Bool × Bool → ClauseTag s := fun p => ClauseTag.a3 p.1 p.2.1 p.2.2
  have hg_inj : Function.Injective g := by
    rintro ⟨a1, b1, c1⟩ ⟨a2, b2, c2⟩ h; cases h; rfl
  have hset : Finset.univ.filter (fun t : ClauseTag s => ∃ l ∈ tagToClause t, l.var ∈ witnessU s) =
      Finset.univ.image g := by
    ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, g]
    cases t with
    | m0 =>
      simp only [tagToClause, clauseM0, witnessU, Finset.mem_insert, Finset.mem_singleton,
                 reduceCtorEq, exists_false, iff_false, not_exists, not_and]
      rintro l (rfl | rfl) (h | h | h) <;>
        (have := congrArg Fin.val h; dsimp [v0, v1, v2, v3, v4] at this; omega)
    | m1 =>
      simp only [tagToClause, clauseM1, witnessU, Finset.mem_insert, Finset.mem_singleton,
                 reduceCtorEq, exists_false, iff_false, not_exists, not_and]
      rintro l (rfl | rfl) (h | h | h) <;>
        (have := congrArg Fin.val h; dsimp [v0, v1, v2, v3, v4] at this; omega)
    | m2 =>
      simp only [tagToClause, clauseM2, witnessU, Finset.mem_insert, Finset.mem_singleton,
                 reduceCtorEq, exists_false, iff_false, not_exists, not_and]
      rintro l (rfl | rfl) (h | h | h) <;>
        (have := congrArg Fin.val h; dsimp [v0, v1, v2, v3, v4] at this; omega)
    | chain j =>
      simp only [tagToClause, chainClause, witnessU, Finset.mem_insert, Finset.mem_singleton,
                 Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and,
                 reduceCtorEq, exists_false, iff_false, not_exists, not_and]
      rintro l (rfl | rfl | rfl | ⟨k, _, rfl⟩) (h | h | h) <;>
        (have := congrArg Fin.val h; dsimp [v0, v1, v2, v3, v4, vw] at this; omega)
    | a3 b2 b3 b4 =>
      constructor
      · intro _; exact ⟨(b2, b3, b4), rfl⟩
      · intro _; exact ⟨⟨v2 s, b2⟩, by simp [tagToClause, a3Clause], by simp [witnessU]⟩
  rw [hset, Finset.card_image_of_injective _ hg_inj, Finset.card_univ, Fintype.card_prod,
      Fintype.card_prod, Fintype.card_bool]

lemma subDeficiency_witnessU (s : ℕ) : subDeficiency (Fs s) (witnessU s) = 5 := by
  unfold subDeficiency
  rw [touchCount_witnessU, witnessU_card]
  omega

/-- Every nonempty subset `U ⊆ var(F_s)` has `δ(F_s[U]) ≥ 5`, establishing exact `surp(F_s) = 5`. -/
lemma subDeficiency_ge_five (s : ℕ) (U : Finset (Fin (5 + s))) (hne : U.Nonempty) :
    5 ≤ subDeficiency (Fs s) U := by
  unfold subDeficiency touchCount Fs
  rw [Finset.filter_image, Finset.card_image_of_injective _ (tagToClause_injective s)]
  by_cases h01 : v0 s ∈ U ∨ v1 s ∈ U
  · -- Every clause in `F_s` mentions both `v0` and `v1`
    have hall : Finset.univ.filter (fun t : ClauseTag s => ∃ l ∈ tagToClause t, l.var ∈ U) =
        Finset.univ := by
      ext t; simp only [Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
      rcases h01 with hv0 | hv1
      · cases t with
        | m0 => exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM0], hv0⟩
        | m1 => exact ⟨⟨v0 s, false⟩, by simp [tagToClause, clauseM1], hv0⟩
        | m2 => exact ⟨⟨v0 s, true⟩, by simp [tagToClause, clauseM2], hv0⟩
        | chain j => exact ⟨⟨v0 s, false⟩, by simp [tagToClause, chainClause], hv0⟩
        | a3 b2 b3 b4 => exact ⟨⟨v0 s, false⟩, by simp [tagToClause, a3Clause], hv0⟩
      · cases t with
        | m0 => exact ⟨⟨v1 s, true⟩, by simp [tagToClause, clauseM0], hv1⟩
        | m1 => exact ⟨⟨v1 s, true⟩, by simp [tagToClause, clauseM1], hv1⟩
        | m2 => exact ⟨⟨v1 s, false⟩, by simp [tagToClause, clauseM2], hv1⟩
        | chain j => exact ⟨⟨v1 s, false⟩, by simp [tagToClause, chainClause], hv1⟩
        | a3 b2 b3 b4 => exact ⟨⟨v1 s, false⟩, by simp [tagToClause, a3Clause], hv1⟩
    rw [hall, Finset.card_univ, card_ClauseTag]
    have hUle : U.card ≤ 5 + s := by
      simpa [Fintype.card_fin] using Finset.card_le_univ U
    omega
  · push Not at h01
    by_cases hw : ∃ j : Fin s, vw j ∈ U
    · -- Let `j0` be the minimal chain index in `U`
      let S : Finset (Fin s) := Finset.univ.filter (fun j => vw j ∈ U)
      have hSne : S.Nonempty := by
        rcases hw with ⟨j, hj⟩; exact ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj⟩⟩
      let j0 : Fin s := S.min' hSne
      have hj0_mem : vw j0 ∈ U := (Finset.mem_filter.mp (Finset.min'_mem S hSne)).2
      have hj0_min : ∀ k : Fin s, vw k ∈ U → j0.val ≤ k.val := fun k hk =>
        Finset.min'_le S k (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hk⟩)
      -- Lower bound on touched clauses: `{chain k | j0 ≤ k} ⊔ {a3 b2 b3 b4}` has size `(s - j0) + 8`
      let tailChain : Finset (ClauseTag s) :=
        (Finset.univ.filter (fun k : Fin s => j0.val ≤ k.val)).image ClauseTag.chain
      let allA3 : Finset (ClauseTag s) :=
        Finset.univ.image (fun p : Bool × Bool × Bool => ClauseTag.a3 p.1 p.2.1 p.2.2)
      have hdisj : Disjoint tailChain allA3 := by
        rw [Finset.disjoint_left]
        intro t ht1 ht2
        rcases Finset.mem_image.mp ht1 with ⟨k, _, rfl⟩
        rcases Finset.mem_image.mp ht2 with ⟨⟨_, _, _⟩, _, hEq⟩
        cases hEq
      have hsub_touch : tailChain ∪ allA3 ⊆
          Finset.univ.filter (fun t : ClauseTag s => ∃ l ∈ tagToClause t, l.var ∈ U) := by
        intro t ht
        refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
        rcases Finset.mem_union.mp ht with hch | ha3
        · rcases Finset.mem_image.mp hch with ⟨k, hk, rfl⟩
          have hle : j0.val ≤ k.val := (Finset.mem_filter.mp hk).2
          by_cases hEq : j0 = k
          · subst hEq
            exact ⟨⟨vw j0, true⟩, by simp [tagToClause, chainClause], hj0_mem⟩
          · have hlt : j0.val < k.val := lt_of_le_of_ne hle (fun h => hEq (Fin.ext h))
            refine ⟨⟨vw j0, false⟩, ?_, hj0_mem⟩
            simp only [tagToClause, chainClause, Finset.mem_insert, Finset.mem_image,
                       Finset.mem_filter, Finset.mem_univ, true_and]
            exact Or.inr (Or.inr (Or.inr ⟨j0, hlt, rfl⟩))
        · rcases Finset.mem_image.mp ha3 with ⟨⟨b2, b3, b4⟩, _, rfl⟩
          refine ⟨⟨vw j0, false⟩, ?_, hj0_mem⟩
          simp only [tagToClause, a3Clause, Finset.mem_insert, Finset.mem_image, Finset.mem_univ,
                     true_and]
          exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨j0, rfl⟩))))
      have htail_card : tailChain.card =
          (Finset.univ.filter (fun k : Fin s => j0.val ≤ k.val)).card := by
        apply Finset.card_image_of_injective
        intro a b h; cases h; rfl
      have ha3_card : allA3.card = 8 := by
        rw [Finset.card_image_of_injective _ (by rintro ⟨a1, b1, c1⟩ ⟨a2, b2, c2⟩ h; cases h; rfl),
            Finset.card_univ, Fintype.card_prod, Fintype.card_prod, Fintype.card_bool]
      have htouch_ge : (Finset.univ.filter (fun k : Fin s => j0.val ≤ k.val)).card + 8 ≤
          (Finset.univ.filter (fun t : ClauseTag s => ∃ l ∈ tagToClause t, l.var ∈ U)).card := by
        calc (Finset.univ.filter (fun k : Fin s => j0.val ≤ k.val)).card + 8
            = tailChain.card + allA3.card := by rw [htail_card, ha3_card]
          _ = (tailChain ∪ allA3).card := (Finset.card_union_of_disjoint hdisj).symm
          _ ≤ _ := Finset.card_le_card hsub_touch
      -- Upper bound on `U.card`: `U ⊆ witnessU s ∪ {vw k | j0 ≤ k}` has size `≤ 3 + tail`
      have hU_sub : U ⊆ witnessU s ∪
          (Finset.univ.filter (fun k : Fin s => j0.val ≤ k.val)).image vw := by
        intro v hv
        have hnv0 : v.val ≠ 0 := fun h => h01.1 ((show v = v0 s from Fin.ext h) ▸ hv)
        have hnv1 : v.val ≠ 1 := fun h => h01.2 ((show v = v1 s from Fin.ext h) ▸ hv)
        by_cases h2 : v.val = 2
        · exact Finset.mem_union_left _ (by simp [witnessU, show v = v2 s from Fin.ext h2])
        · by_cases h3 : v.val = 3
          · exact Finset.mem_union_left _ (by simp [witnessU, show v = v3 s from Fin.ext h3])
          · by_cases h4 : v.val = 4
            · exact Finset.mem_union_left _ (by simp [witnessU, show v = v4 s from Fin.ext h4])
            · let k : Fin s := ⟨v.val - 5, by have := v.isLt; omega⟩
              have hvk : v = vw k := Fin.ext (by dsimp [vw, k]; omega)
              refine Finset.mem_union_right _ (Finset.mem_image.mpr ⟨k, ?_, hvk.symm⟩)
              exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj0_min k (hvk ▸ hv)⟩
      have hU_le : U.card ≤ 3 + (Finset.univ.filter (fun k : Fin s => j0.val ≤ k.val)).card := by
        calc U.card
            ≤ (witnessU s ∪ (Finset.univ.filter (fun k : Fin s => j0.val ≤ k.val)).image vw).card :=
              Finset.card_le_card hU_sub
          _ ≤ (witnessU s).card +
              ((Finset.univ.filter (fun k : Fin s => j0.val ≤ k.val)).image vw).card :=
              Finset.card_union_le _ _
          _ ≤ 3 + (Finset.univ.filter (fun k : Fin s => j0.val ≤ k.val)).card := by
              rw [witnessU_card]
              exact Nat.add_le_add_left Finset.card_image_le 3
      omega
    · -- `U ⊆ {2, 3, 4}` and `U.Nonempty`
      push Not at hw
      have hU_sub : U ⊆ witnessU s := by
        intro v hv
        have hnv0 : v.val ≠ 0 := fun h => h01.1 ((show v = v0 s from Fin.ext h) ▸ hv)
        have hnv1 : v.val ≠ 1 := fun h => h01.2 ((show v = v1 s from Fin.ext h) ▸ hv)
        by_cases h2 : v.val = 2
        · simp [witnessU, show v = v2 s from Fin.ext h2]
        · by_cases h3 : v.val = 3
          · simp [witnessU, show v = v3 s from Fin.ext h3]
          · by_cases h4 : v.val = 4
            · simp [witnessU, show v = v4 s from Fin.ext h4]
            · let k : Fin s := ⟨v.val - 5, by have := v.isLt; omega⟩
              have hvk : v = vw k := Fin.ext (by dsimp [vw, k]; omega)
              exact absurd (hvk ▸ hv) (hw k)
      have hU_le : U.card ≤ 3 := by
        calc U.card ≤ (witnessU s).card := Finset.card_le_card hU_sub
          _ = 3 := witnessU_card s
      rcases hne with ⟨u, hu⟩
      have hu_mem : u = v2 s ∨ u = v3 s ∨ u = v4 s := by
        have := hU_sub hu; simpa [witnessU] using this
      let allA3 : Finset (ClauseTag s) :=
        Finset.univ.image (fun p : Bool × Bool × Bool => ClauseTag.a3 p.1 p.2.1 p.2.2)
      have hsub_a3 : allA3 ⊆
          Finset.univ.filter (fun t : ClauseTag s => ∃ l ∈ tagToClause t, l.var ∈ U) := by
        intro t ht
        rcases Finset.mem_image.mp ht with ⟨⟨b2, b3, b4⟩, _, rfl⟩
        refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
        rcases hu_mem with rfl | rfl | rfl
        · exact ⟨⟨v2 s, b2⟩, by simp [tagToClause, a3Clause], hu⟩
        · exact ⟨⟨v3 s, b3⟩, by simp [tagToClause, a3Clause], hu⟩
        · exact ⟨⟨v4 s, b4⟩, by simp [tagToClause, a3Clause], hu⟩
      have htouch_ge : 8 ≤
          (Finset.univ.filter (fun t : ClauseTag s => ∃ l ∈ tagToClause t, l.var ∈ U)).card := by
        calc 8 = allA3.card := by
                rw [Finset.card_image_of_injective _ (by rintro ⟨a1, b1, c1⟩ ⟨a2, b2, c2⟩ h; cases h; rfl),
                    Finset.card_univ, Fintype.card_prod, Fintype.card_prod, Fintype.card_bool]
          _ ≤ _ := Finset.card_le_card hsub_a3
      omega

lemma Fs_not_isSED (s : ℕ) : ¬ IsSED (Fs s) := by
  intro hsed
  have hle := hsed.2 (witnessU s) (by rw [Fs_varsOf]; exact Finset.subset_univ _)
    ⟨v2 s, by simp [witnessU]⟩
  rw [Fs_deficiency, subDeficiency_witnessU] at hle
  omega

/-! ## Section 6: Main Theorems (Theorem 1 & Corollary 2) -/

/-- **Theorem 1 (`arXiv:1408.0629v5` §12 `Question que:extrSED`):**
    At `k = 6`, `F := Fs 0` on `Fin 5` satisfies:
    - `F ∈ UHIT'_{δ=6} ∩ SMU' ∩ MU'_{δ=6} ∩ VMU`,
    - `n(F) = 5`, `c(F) = 11`, `δ(F) = 6`,
    - exact literal degrees `(2, 9)` on `{0, 1}` and `(4, 4)` on `{2, 3, 4}`,
    - exact minimum variable degree `μvd(F) = 8` (`= mnM(6) = mnM_h(6)` by `thm:supminvdegk6`),
    - exact surplus `5 < 6 = δ(F)` (witnessed by `U = {2, 3, 4}`), hence `F ∉ SED`. -/
theorem theorem1_extrSED_counterexample :
    let F := Fs 0
    IsUHIT' F ∧
    IsSMU' F ∧
    IsMU' F ∧
    IsVMU F ∧
    (varsOf F).card = 5 ∧
    F.card = 11 ∧
    deficiency F = 6 ∧
    minVarDeg F (Fs_varsOf_nonempty 0) = 8 ∧
    (litDeg F ⟨v0 0, true⟩ = 2 ∧ litDeg F ⟨v0 0, false⟩ = 9 ∧ varDeg F (v0 0) = 11) ∧
    (litDeg F ⟨v1 0, true⟩ = 2 ∧ litDeg F ⟨v1 0, false⟩ = 9 ∧ varDeg F (v1 0) = 11) ∧
    (litDeg F ⟨v2 0, true⟩ = 4 ∧ litDeg F ⟨v2 0, false⟩ = 4 ∧ varDeg F (v2 0) = 8) ∧
    (litDeg F ⟨v3 0, true⟩ = 4 ∧ litDeg F ⟨v3 0, false⟩ = 4 ∧ varDeg F (v3 0) = 8) ∧
    (litDeg F ⟨v4 0, true⟩ = 4 ∧ litDeg F ⟨v4 0, false⟩ = 4 ∧ varDeg F (v4 0) = 8) ∧
    (subDeficiency F (witnessU 0) = 5 ∧
      ∀ U : Finset (Fin 5), U.Nonempty → 5 ≤ subDeficiency F U) ∧
    ¬ IsSED F := by
  intro F
  have hns : IsNonSingular F := by
    intro v _
    fin_cases v
    · show 2 ≤ litDeg (Fs 0) ⟨v0 0, true⟩ ∧ 2 ≤ litDeg (Fs 0) ⟨v0 0, false⟩
      rw [litDeg_v0_true, litDeg_v0_false]; omega
    · show 2 ≤ litDeg (Fs 0) ⟨v1 0, true⟩ ∧ 2 ≤ litDeg (Fs 0) ⟨v1 0, false⟩
      rw [litDeg_v1_true, litDeg_v1_false]; omega
    · show 2 ≤ litDeg (Fs 0) ⟨v2 0, true⟩ ∧ 2 ≤ litDeg (Fs 0) ⟨v2 0, false⟩
      rw [litDeg_v2, litDeg_v2]; omega
    · show 2 ≤ litDeg (Fs 0) ⟨v3 0, true⟩ ∧ 2 ≤ litDeg (Fs 0) ⟨v3 0, false⟩
      rw [litDeg_v3, litDeg_v3]; omega
    · show 2 ≤ litDeg (Fs 0) ⟨v4 0, true⟩ ∧ 2 ≤ litDeg (Fs 0) ⟨v4 0, false⟩
      rw [litDeg_v4, litDeg_v4]; omega
  refine ⟨⟨Fs_isUHIT 0, hns⟩, ⟨Fs_isSMU 0, hns⟩, ⟨(Fs_isSMU 0).1, hns⟩, Fs_isVMU 0, ?_, ?_,
          Fs_deficiency 0, Fs_minVarDeg 0, ?_, ?_, ?_, ?_, ?_,
          ⟨subDeficiency_witnessU 0, fun U hne => subDeficiency_ge_five 0 U hne⟩, Fs_not_isSED 0⟩
  · rw [Fs_varsOf, Finset.card_univ, Fintype.card_fin]
  · exact Fs_card 0
  · exact ⟨litDeg_v0_true 0, litDeg_v0_false 0, by unfold varDeg; rw [litDeg_v0_true, litDeg_v0_false]⟩
  · exact ⟨litDeg_v1_true 0, litDeg_v1_false 0, by unfold varDeg; rw [litDeg_v1_true, litDeg_v1_false]⟩
  · exact ⟨litDeg_v2 0 true, litDeg_v2 0 false, by unfold varDeg; rw [litDeg_v2, litDeg_v2]⟩
  · exact ⟨litDeg_v3 0 true, litDeg_v3 0 false, by unfold varDeg; rw [litDeg_v3, litDeg_v3]⟩
  · exact ⟨litDeg_v4 0 true, litDeg_v4 0 false, by unfold varDeg; rw [litDeg_v4, litDeg_v4]⟩

/-- **Corollary 2 (Infinitely Many Counterexamples at `k = 6`):**
    For every `s : ℕ`, `F_s` on `Fin (5 + s)` satisfies `F_s ∈ UHIT_{δ=6} ∩ SMU ∩ MU_{δ=6} ∩ VMU`,
    `n(F_s) = 5 + s`, `c(F_s) = 11 + s`, `δ(F_s) = 6`, `μvd(F_s) = 8`, exact surplus `5 < 6`,
    and `F_s ∉ SED`. -/
theorem corollary2_extrSED_infinite_family (s : ℕ) :
    IsUHIT (Fs s) ∧
    IsSMU (Fs s) ∧
    IsMU (Fs s) ∧
    IsVMU (Fs s) ∧
    (varsOf (Fs s)).card = 5 + s ∧
    (Fs s).card = 11 + s ∧
    deficiency (Fs s) = 6 ∧
    minVarDeg (Fs s) (Fs_varsOf_nonempty s) = 8 ∧
    (subDeficiency (Fs s) (witnessU s) = 5 ∧
      ∀ U : Finset (Fin (5 + s)), U.Nonempty → 5 ≤ subDeficiency (Fs s) U) ∧
    ¬ IsSED (Fs s) := by
  refine ⟨Fs_isUHIT s, Fs_isSMU s, (Fs_isSMU s).1, Fs_isVMU s, ?_, Fs_card s, Fs_deficiency s,
          Fs_minVarDeg s, ⟨subDeficiency_witnessU s, fun U hne => subDeficiency_ge_five s U hne⟩,
          Fs_not_isSED s⟩
  rw [Fs_varsOf, Finset.card_univ, Fintype.card_fin]

end OpenMath.Kullmann14080629ExtrSed
