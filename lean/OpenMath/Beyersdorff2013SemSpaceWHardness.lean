import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.List.Chain
import Mathlib.Data.Nat.Find
import Mathlib.Order.Lattice.Nat
import Mathlib.Data.Set.Finite.Basic
import Mathlib.Data.Set.Finite.Lattice
import Mathlib.Tactic.Choose
import Mathlib.Tactic.Convert
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Push
import Mathlib.Tactic.SplitIfs
import Mathlib.Tactic.Tauto

/-!
# Sharp Asymmetric-Width Lower Bound on Semantic Space, Exact Semantic Space of PHP Variants,
and Collapse of Semantic Space 3 to Resolution Space 3 (`Beyersdorff–Kullmann 2013`)

This module formalizes the complete, unconditional settlement in
`targets/beyersdorff-1310.7627-semspace-whardness/PROOF.md` of the three open conjectures/questions
from Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*,
`arXiv:1310.7627v2` (`2013_PHP_arxiv2.tex`; published in part at *SAT 2014*, LNCS **8561**:170–187):

1. **Theorem 1 (Conjecture `con:improvesslb` & Question `que:conssemsp`, §7 L2817–2829 & L2782–2783):**
   - `lemma32_kConsistent_of_whd_gt`: `whd(F) > k` yields a `k`-consistent set of partial assignments.
   - `lemma33_no_semSeq_of_kConsistent`: no `F ∈ USAT` admitting a `k`-consistent set has a complete
     semantic `(k+1)`-sequence (`que:conssemsp`: YES).
   - `theorem1_whd_add_one_le_ss`: for every `F ∈ USAT`,
     `whd(F) + 1 ≤ ss(F) ≤ rs(F) ≤ ts(F) = hd(F) + 1`,
     and `ss(F) = 3 → whd(F) = 2` (`con:ss3` Remark 3, L2244).
   - `theorem1_ext_all_cls`: the exact §2.3 extension (`sec:extmeasures`, L1973–1978) preserves
     `whd(F) + 1 ≤ ss(F) ≤ rs(F) ≤ ts(F) = hd(F) + 1` for EVERY clause-set `F ∈ CLS`.
2. **Theorem 2 (Question `que:spacephp`, §9.2 L3031–3033):**
   - `theorem2_php_exact_space`: for every `m > k ≥ 0` and every variant
     `F ∈ {PHP m k, FPHP m k, OPHP m k, OFPHP m k}`, `ss(F) = rs(F) = ts(F) = k + 1`
     (proved directly via the full-matching semantic invariant for `OFPHP m k` and an explicit
     resolution tree of tree-space `≤ k + 1` for `PHP m k`).
3. **Theorem 3 (Conjecture `con:ss3`, §6.2 L2239–2240) & Proposition 4:**
   - `lemma51_mus_le_three`: complete classification of `≤ 3`-clause MUSes.
   - `lemma52_prime_implicate_three`: the 3-Clause Prime Implicate Structure Lemma (uniqueness of
     support-3 prime implicates and read-once 2-step derivation).
   - `theorem3_ss3_imp_rs3`: every complete semantic `3`-sequence compiles into a complete
     **strict** resolution `3`-sequence (zero pure deletions), giving `ss(F) = 3 ↔ rs(F) = 3`
     for all `F ∈ USAT` (and via `theorem3_ext_ss3_iff_rs3`, for all `F ∈ CLS`).
   - `prop4_k4_local_obstruction`: explicit `4`-clause local obstruction `(G, H)` at `k = 4`
     (unreachable without axiom re-downloads in resolution space `≤ 4`, yet reachable in 5 steps
     when `C₄` is re-downloadable).
-/

namespace OpenMath.Beyersdorff2013SemSpaceWHardness

/-! ## Section 1: Propositional Clause-Sets, Partial Assignments, Resolution, and Space Measures -/

section CoreDefinitions

/-- A propositional literal over variable type `V`: `(v, true)` is `+v`, `(v, false)` is `¬v`. -/
structure Lit (V : Type*) where
  var : V
  pos : Bool
  deriving DecidableEq

@[ext] lemma Lit.ext {V : Type*} {l₁ l₂ : Lit V} (hv : l₁.var = l₂.var) (hp : l₁.pos = l₂.pos) :
    l₁ = l₂ := by
  cases l₁; cases l₂; cases hv; cases hp; rfl

private lemma mem_of_getLast?_eq_some {α : Type*} {l : List α} {a : α} (h : l.getLast? = some a) :
    a ∈ l := by
  cases l with
  | nil => simp at h
  | cons x xs =>
    rw [List.getLast?_eq_some_getLast (List.cons_ne_nil x xs)] at h
    cases h
    exact List.getLast_mem _

private lemma getElem_eraseIdx_lt {α : Type*} (l : List α) (k j : ℕ)
    (hj : j < (l.eraseIdx k).length) (hjk : j < k) :
    (l.eraseIdx k)[j]'hj = l[j]'(by have := List.length_eraseIdx_le l k; omega) :=
  List.getElem_eraseIdx_of_lt hj hjk

private lemma getElem_eraseIdx_ge {α : Type*} (l : List α) (k j : ℕ)
    (hj : j < (l.eraseIdx k).length) (hkj : k ≤ j) :
    (l.eraseIdx k)[j]'hj = l[j + 1]'(by
      rw [List.length_eraseIdx] at hj
      split_ifs at hj <;> omega) :=
  List.getElem_eraseIdx_of_ge hj hkj

/-- Logical negation of a literal. -/
def Lit.neg {V : Type*} (l : Lit V) : Lit V :=
  ⟨l.var, !l.pos⟩

@[simp] lemma Lit.neg_var {V : Type*} (l : Lit V) : l.neg.var = l.var := rfl
@[simp] lemma Lit.neg_pos {V : Type*} (l : Lit V) : l.neg.pos = !l.pos := rfl
@[simp] lemma Lit.neg_neg {V : Type*} (l : Lit V) : l.neg.neg = l := by
  cases l; simp [Lit.neg]
lemma Lit.neg_ne_self {V : Type*} (l : Lit V) : l.neg ≠ l := by
  intro h; have := congrArg Lit.pos h; cases l.pos <;> simp at this
lemma Lit.neg_inj {V : Type*} {l₁ l₂ : Lit V} (h : l₁.neg = l₂.neg) : l₁ = l₂ := by
  simpa using congrArg Lit.neg h
lemma Lit.eq_or_eq_neg_of_var_eq {V : Type*} {l₁ l₂ : Lit V} (hv : l₁.var = l₂.var) :
    l₁ = l₂ ∨ l₁ = l₂.neg := by
  rcases l₁ with ⟨v₁, p₁⟩; rcases l₂ with ⟨v₂, p₂⟩
  dsimp only at hv; subst hv
  cases p₁ <;> cases p₂ <;> simp [Lit.neg]

/-- Evaluate a literal under a total truth assignment `τ : V → Bool`. -/
def Lit.eval {V : Type*} (τ : V → Bool) (l : Lit V) : Bool :=
  if l.pos then τ l.var else !(τ l.var)

@[simp] lemma Lit.eval_neg {V : Type*} (τ : V → Bool) (l : Lit V) :
    l.neg.eval τ = !(l.eval τ) := by
  cases l with | mk v p => cases p <;> simp [Lit.eval, Lit.neg]

/-- A non-tautological finite clause `C ∈ 𝒞ℒ`: a finite set of literals with `C ∩ C̄ = ∅`. -/
structure Clause (V : Type*) [DecidableEq V] where
  lits : Finset (Lit V)
  nontaut : ∀ l ∈ lits, l.neg ∉ lits

@[ext] lemma Clause.ext {V : Type*} [DecidableEq V] {C₁ C₂ : Clause V}
    (h : C₁.lits = C₂.lits) : C₁ = C₂ := by
  cases C₁; cases C₂; simp only at h; subst h; rfl

instance Clause.instDecidableEq {V : Type*} [DecidableEq V] : DecidableEq (Clause V) :=
  fun C₁ C₂ => decidable_of_iff (C₁.lits = C₂.lits) ⟨Clause.ext, congrArg Clause.lits⟩

/-- The empty clause `⊥ = ∅`. -/
def emptyClause {V : Type*} [DecidableEq V] : Clause V :=
  ⟨∅, by simp⟩

/-- Unit clause `{l}`. -/
def unitClause {V : Type*} [DecidableEq V] (l : Lit V) : Clause V :=
  ⟨{l}, by intro x hx hnx; simp only [Finset.mem_singleton] at hx hnx; subst hx; exact x.neg_ne_self hnx⟩

/-- Variables occurring in a clause `var(C)`. -/
def Clause.vars {V : Type*} [DecidableEq V] (C : Clause V) : Finset V :=
  C.lits.image Lit.var

lemma Clause.eq_of_mem_of_var_eq {V : Type*} [DecidableEq V] {C : Clause V} {l₁ l₂ : Lit V}
    (h₁ : l₁ ∈ C.lits) (h₂ : l₂ ∈ C.lits) (hv : l₁.var = l₂.var) : l₁ = l₂ := by
  rcases Lit.eq_or_eq_neg_of_var_eq hv with rfl | rfl
  · rfl
  · exact (C.nontaut l₂ h₂ h₁).elim

lemma Clause.card_eq_vars_card {V : Type*} [DecidableEq V] (C : Clause V) :
    C.lits.card = C.vars.card := by
  unfold Clause.vars
  symm
  exact Finset.card_image_of_injOn (fun l₁ h₁ l₂ h₂ hv => C.eq_of_mem_of_var_eq h₁ h₂ hv)

/-- Subclause `D` obtained by filtering literals of `C`. -/
def Clause.filter {V : Type*} [DecidableEq V] (C : Clause V) (p : Lit V → Prop) [DecidablePred p] :
    Clause V :=
  ⟨C.lits.filter p, fun l hl hnl =>
    C.nontaut l (Finset.mem_of_mem_filter l hl) (Finset.mem_of_mem_filter l.neg hnl)⟩

/-- A finite clause-set `F ∈ 𝒞ℒ𝒮`. -/
abbrev ClauseSet (V : Type*) [DecidableEq V] := Finset (Clause V)

/-- Variables occurring in a clause-set `var(F)`. -/
def ClauseSet.vars {V : Type*} [DecidableEq V] (F : ClauseSet V) : Finset V :=
  F.biUnion Clause.vars

/-- Total truth assignment `τ` satisfies clause `C`. -/
def Clause.satBy {V : Type*} [DecidableEq V] (τ : V → Bool) (C : Clause V) : Prop :=
  ∃ l ∈ C.lits, l.eval τ = true

/-- Total truth assignment `τ` satisfies clause-set `F`. -/
def ClauseSet.satBy {V : Type*} [DecidableEq V] (τ : V → Bool) (F : ClauseSet V) : Prop :=
  ∀ C ∈ F, C.satBy τ

/-- Satisfiability (`F ∈ 𝒮𝒜𝒯`) and unsatisfiability (`F ∈ 𝒰𝒮𝒜𝒯`). -/
def IsSat {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  ∃ τ : V → Bool, F.satBy τ

def IsUnsat {V : Type*} [DecidableEq V] (F : ClauseSet V) : Prop :=
  ¬ IsSat F

/-- Minimal unsatisfiability (`H ∈ ℳ𝒰𝒮𝒜𝒯`). -/
def IsMUS {V : Type*} [DecidableEq V] (H : ClauseSet V) : Prop :=
  IsUnsat H ∧ ∀ C ∈ H, IsSat (H.erase C)

/-- Semantic entailment `F ⊨ G`. -/
def Entails {V : Type*} [DecidableEq V] (F G : ClauseSet V) : Prop :=
  ∀ τ : V → Bool, F.satBy τ → G.satBy τ

/-- Prime implicate `D ∈ primec₀(F)`. -/
def IsPrimeImplicate {V : Type*} [DecidableEq V] (F : ClauseSet V) (D : Clause V) : Prop :=
  Entails F {D} ∧ ∀ D' : Clause V, D'.lits ⊂ D.lits → ¬ Entails F {D'}

@[simp] lemma emptyClause_not_satBy {V : Type*} [DecidableEq V] (τ : V → Bool) :
    ¬ emptyClause.satBy τ := by
  rintro ⟨l, hl, _⟩; exact Finset.notMem_empty l hl

lemma isUnsat_of_emptyClause_mem {V : Type*} [DecidableEq V] {F : ClauseSet V}
    (h : emptyClause ∈ F) : IsUnsat F := by
  rintro ⟨τ, hτ⟩; exact emptyClause_not_satBy τ (hτ emptyClause h)

lemma isSat_empty {V : Type*} [DecidableEq V] : IsSat (∅ : ClauseSet V) :=
  ⟨fun _ => false, fun _ h => (Finset.notMem_empty _ h).elim⟩

lemma entails_refl {V : Type*} [DecidableEq V] (F : ClauseSet V) : Entails F F :=
  fun _ h => h

lemma entails_trans {V : Type*} [DecidableEq V] {F G H : ClauseSet V}
    (h₁ : Entails F G) (h₂ : Entails G H) : Entails F H :=
  fun τ hτ => h₂ τ (h₁ τ hτ)

lemma entails_of_subset {V : Type*} [DecidableEq V] {F G : ClauseSet V} (h : G ⊆ F) :
    Entails F G :=
  fun _ hτ C hC => hτ C (h hC)

lemma isUnsat_of_entails {V : Type*} [DecidableEq V] {F G : ClauseSet V}
    (h : Entails F G) (hG : IsUnsat G) : IsUnsat F :=
  fun ⟨τ, hτ⟩ => hG ⟨τ, h τ hτ⟩

lemma isUnsat_mono {V : Type*} [DecidableEq V] {F G : ClauseSet V} (hsub : F ⊆ G)
    (hF : IsUnsat F) : IsUnsat G :=
  isUnsat_of_entails (entails_of_subset hsub) hF

/-- Every finite unsatisfiable clause-set contains a minimally unsatisfiable subset (`H ∈ MUSAT`). -/
lemma exists_isMUS_subset {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    ∃ H : ClauseSet V, H ⊆ F ∧ IsMUS H := by
  suffices ∀ n : ℕ, ∀ G : ClauseSet V, G.card ≤ n → IsUnsat G → ∃ H, H ⊆ G ∧ IsMUS H from
    this F.card F le_rfl hF
  intro n
  induction n with
  | zero =>
    intro G hcard hG
    have hGe : G = ∅ := Finset.card_eq_zero.mp (Nat.le_zero.mp hcard)
    subst hGe; exact (hG isSat_empty).elim
  | succ n ih =>
    intro G hcard hG
    by_cases hmus : ∀ C ∈ G, IsSat (G.erase C)
    · exact ⟨G, Finset.Subset.rfl, hG, hmus⟩
    · push Not at hmus
      rcases hmus with ⟨C, hCG, hunsat⟩
      have hcard' : (G.erase C).card ≤ n := by
        rw [Finset.card_erase_of_mem hCG]; omega
      rcases ih (G.erase C) hcard' hunsat with ⟨H, hHsub, hHmus⟩
      exact ⟨H, Finset.Subset.trans hHsub (Finset.erase_subset C G), hHmus⟩

/-- Every entailed clause `E` of `F` contains a prime implicate `D ⊆ E` of `F`. -/
lemma exists_primeImplicate_subset {V : Type*} [DecidableEq V] {F : ClauseSet V} {E : Clause V}
    (hE : Entails F {E}) : ∃ D : Clause V, D.lits ⊆ E.lits ∧ IsPrimeImplicate F D := by
  suffices ∀ n : ℕ, ∀ C : Clause V, C.lits.card ≤ n → Entails F {C} →
      ∃ D : Clause V, D.lits ⊆ C.lits ∧ IsPrimeImplicate F D from
    this E.lits.card E le_rfl hE
  intro n
  induction n with
  | zero =>
    intro C hcard hC
    refine ⟨C, Finset.Subset.rfl, hC, fun D' hss _ => ?_⟩
    have := Finset.card_lt_card hss; omega
  | succ n ih =>
    intro C hcard hC
    by_cases hmin : ∀ D' : Clause V, D'.lits ⊂ C.lits → ¬ Entails F {D'}
    · exact ⟨C, Finset.Subset.rfl, hC, hmin⟩
    · push Not at hmin
      rcases hmin with ⟨D', hss, hD'⟩
      have hcard' : D'.lits.card ≤ n := by
        have := Finset.card_lt_card hss; omega
      rcases ih D' hcard' hD' with ⟨D, hDsub, hDprime⟩
      exact ⟨D, Finset.Subset.trans hDsub hss.subset, hDprime⟩

/-! ### Partial Assignments and Instantiation `φ * F` (`2013_PHP_arxiv2.tex` §2.2) -/

/-- A partial truth assignment `φ : V ⇀ Bool` with finite domain, canonically represented by the
non-tautological finite set `trueLits` of literals that `φ` sets to `1` (`true`). -/
structure PartialAssign (V : Type*) [DecidableEq V] where
  trueLits : Finset (Lit V)
  consistent : ∀ l ∈ trueLits, l.neg ∉ trueLits

@[ext] lemma PartialAssign.ext {V : Type*} [DecidableEq V] {φ₁ φ₂ : PartialAssign V}
    (h : φ₁.trueLits = φ₂.trueLits) : φ₁ = φ₂ := by
  cases φ₁; cases φ₂; simp only at h; subst h; rfl

instance PartialAssign.instDecidableEq {V : Type*} [DecidableEq V] : DecidableEq (PartialAssign V) :=
  fun φ₁ φ₂ => decidable_of_iff (φ₁.trueLits = φ₂.trueLits) ⟨PartialAssign.ext, congrArg PartialAssign.trueLits⟩

/-- Empty partial assignment `∅`. -/
def emptyPartial {V : Type*} [DecidableEq V] : PartialAssign V :=
  ⟨∅, by simp⟩

/-- Domain `var(φ)` of a partial assignment. -/
def PartialAssign.vars {V : Type*} [DecidableEq V] (φ : PartialAssign V) : Finset V :=
  φ.trueLits.image Lit.var

/-- Sub-assignment ordering `ψ ⊆ φ`. -/
def PartialAssign.le {V : Type*} [DecidableEq V] (ψ φ : PartialAssign V) : Prop :=
  ψ.trueLits ⊆ φ.trueLits

lemma PartialAssign.eq_of_mem_of_var_eq {V : Type*} [DecidableEq V] {φ : PartialAssign V}
    {l₁ l₂ : Lit V} (h₁ : l₁ ∈ φ.trueLits) (h₂ : l₂ ∈ φ.trueLits) (hv : l₁.var = l₂.var) :
    l₁ = l₂ := by
  rcases Lit.eq_or_eq_neg_of_var_eq hv with rfl | rfl
  · rfl
  · exact (φ.consistent l₂ h₂ h₁).elim

lemma PartialAssign.card_eq_vars_card {V : Type*} [DecidableEq V] (φ : PartialAssign V) :
    φ.trueLits.card = φ.vars.card := by
  unfold PartialAssign.vars
  symm
  exact Finset.card_image_of_injOn (fun l₁ h₁ l₂ h₂ hv => φ.eq_of_mem_of_var_eq h₁ h₂ hv)

/-- Extend `φ` by setting literal `l` to `1` (assuming `l.var ∉ φ.vars`). -/
def PartialAssign.extendLit {V : Type*} [DecidableEq V] (φ : PartialAssign V) (l : Lit V)
    (hv : l.var ∉ φ.vars) : PartialAssign V :=
  ⟨insert l φ.trueLits, by
    intro x hx hnx
    simp only [Finset.mem_insert] at hx hnx
    rcases hx with rfl | hx
    · rcases hnx with h | h
      · exact x.neg_ne_self h
      · exact hv (Finset.mem_image.mpr ⟨x.neg, h, rfl⟩)
    · rcases hnx with h | h
      · exact hv (Finset.mem_image.mpr ⟨x, hx, by rw [← h]; rfl⟩)
      · exact φ.consistent x hx h⟩

/-- Restrict `φ` to a subset of literals `S ⊆ φ.trueLits`. -/
def PartialAssign.restrict {V : Type*} [DecidableEq V] (φ : PartialAssign V) (S : Finset (Lit V))
    (hS : S ⊆ φ.trueLits) : PartialAssign V :=
  ⟨S, fun l hl hnl => φ.consistent l (hS hl) (hS hnl)⟩

/-- The partial assignment `φ_D` falsifying every literal of a non-tautological clause `D`. -/
def PartialAssign.ofClauseNeg {V : Type*} [DecidableEq V] (D : Clause V) : PartialAssign V :=
  ⟨D.lits.image Lit.neg, by
    intro x hx hnx
    rcases Finset.mem_image.mp hx with ⟨l₁, hl₁, rfl⟩
    rcases Finset.mem_image.mp hnx with ⟨l₂, hl₂, hEq⟩
    have h12 : l₂ = l₁.neg := by simpa using congrArg Lit.neg hEq
    subst h12
    exact D.nontaut l₁ hl₁ hl₂⟩

/-- `φ` satisfies clause `C` (`φ * {C} = ⊤`). -/
def PartialAssign.satClause {V : Type*} [DecidableEq V] (φ : PartialAssign V) (C : Clause V) : Prop :=
  ∃ l ∈ C.lits, l ∈ φ.trueLits

instance PartialAssign.instDecidableSatClause {V : Type*} [DecidableEq V] (φ : PartialAssign V)
    (C : Clause V) : Decidable (φ.satClause C) := by
  unfold PartialAssign.satClause
  infer_instance

/-- `φ` satisfies clause-set `F` (`φ * F = ⊤`). -/
def PartialAssign.satSet {V : Type*} [DecidableEq V] (φ : PartialAssign V) (F : ClauseSet V) : Prop :=
  ∀ C ∈ F, φ.satClause C

/-- `φ` falsifies clause `C` (`⊥ ∈ φ * {C}`). -/
def PartialAssign.falsifiesClause {V : Type*} [DecidableEq V] (φ : PartialAssign V) (C : Clause V) : Prop :=
  ∀ l ∈ C.lits, l.neg ∈ φ.trueLits

/-- Instantiation `φ * C` of a clause (assuming `φ` does not satisfy `C`). -/
def PartialAssign.applyClause {V : Type*} [DecidableEq V] (φ : PartialAssign V) (C : Clause V) :
    Clause V :=
  C.filter (fun l => l.neg ∉ φ.trueLits)

/-- Instantiation `φ * F` of a clause-set: drop clauses satisfied by `φ`, remove falsified literals. -/
def applyPartial {V : Type*} [DecidableEq V] (φ : PartialAssign V) (F : ClauseSet V) : ClauseSet V :=
  (F.filter (fun C => ¬ φ.satClause C)).image (φ.applyClause)

/-- Total truth assignment `τ` extends `φ`. -/
def PartialAssign.extendsTo {V : Type*} [DecidableEq V] (φ : PartialAssign V) (τ : V → Bool) : Prop :=
  ∀ l ∈ φ.trueLits, l.eval τ = true

/-- Canonical total completion of `φ` setting all unassigned variables to `defaultVal v`. -/
def PartialAssign.complete {V : Type*} [DecidableEq V] (φ : PartialAssign V)
    (defaultVal : V → Bool) : V → Bool :=
  fun v => if ⟨v, true⟩ ∈ φ.trueLits then true
           else if ⟨v, false⟩ ∈ φ.trueLits then false
           else defaultVal v

lemma PartialAssign.extendsTo_complete {V : Type*} [DecidableEq V] (φ : PartialAssign V)
    (defaultVal : V → Bool) : φ.extendsTo (φ.complete defaultVal) := by
  intro l hl
  rcases l with ⟨v, p⟩
  cases p
  · have hnt : (⟨v, true⟩ : Lit V) ∉ φ.trueLits := φ.consistent ⟨v, false⟩ hl
    simp [PartialAssign.complete, Lit.eval, hnt, hl]
  · simp [PartialAssign.complete, Lit.eval, hl]

lemma PartialAssign.complete_of_not_mem_vars {V : Type*} [DecidableEq V] (φ : PartialAssign V)
    (defaultVal : V → Bool) {v : V} (hv : v ∉ φ.vars) :
    φ.complete defaultVal v = defaultVal v := by
  have ht : (⟨v, true⟩ : Lit V) ∉ φ.trueLits := fun h => hv (Finset.mem_image.mpr ⟨_, h, rfl⟩)
  have hf : (⟨v, false⟩ : Lit V) ∉ φ.trueLits := fun h => hv (Finset.mem_image.mpr ⟨_, h, rfl⟩)
  simp [PartialAssign.complete, ht, hf]

lemma PartialAssign.satBy_of_satClause {V : Type*} [DecidableEq V] {φ : PartialAssign V}
    {τ : V → Bool} (hext : φ.extendsTo τ) {C : Clause V} (hC : φ.satClause C) : C.satBy τ := by
  rcases hC with ⟨l, hlC, hlφ⟩
  exact ⟨l, hlC, hext l hlφ⟩

lemma PartialAssign.satBy_of_satSet {V : Type*} [DecidableEq V] {φ : PartialAssign V}
    {τ : V → Bool} (hext : φ.extendsTo τ) {F : ClauseSet V} (hF : φ.satSet F) : F.satBy τ :=
  fun C hC => φ.satBy_of_satClause hext (hF C hC)

lemma emptyClause_mem_applyPartial_iff {V : Type*} [DecidableEq V] (φ : PartialAssign V)
    (F : ClauseSet V) :
    emptyClause ∈ applyPartial φ F ↔ ∃ C ∈ F, φ.falsifiesClause C := by
  unfold applyPartial
  simp only [Finset.mem_image, Finset.mem_filter]
  constructor
  · rintro ⟨C, ⟨hCF, _⟩, hEq⟩
    refine ⟨C, hCF, fun l hl => ?_⟩
    by_contra hnot
    have hmem : l ∈ (φ.applyClause C).lits :=
      Finset.mem_filter.mpr ⟨hl, hnot⟩
    rw [hEq] at hmem
    exact Finset.notMem_empty l hmem
  · rintro ⟨C, hCF, hfals⟩
    refine ⟨C, ⟨hCF, fun ⟨l, hlC, hlφ⟩ => φ.consistent l hlφ (hfals l hlC)⟩, ?_⟩
    ext l
    simp only [PartialAssign.applyClause, Clause.filter, emptyClause, Finset.mem_filter,
      Finset.notMem_empty, iff_false, not_and, not_not]
    exact hfals l

lemma applyPartial_eq_empty_iff {V : Type*} [DecidableEq V] (φ : PartialAssign V)
    (F : ClauseSet V) :
    applyPartial φ F = ∅ ↔ φ.satSet F := by
  unfold applyPartial PartialAssign.satSet
  simp only [Finset.image_eq_empty, Finset.filter_eq_empty_iff, not_not]

lemma isSat_applyPartial_iff {V : Type*} [DecidableEq V] (φ : PartialAssign V) (F : ClauseSet V) :
    IsSat (applyPartial φ F) ↔ ∃ τ : V → Bool, φ.extendsTo τ ∧ F.satBy τ := by
  constructor
  · rintro ⟨τ₀, hτ₀⟩
    let τ := φ.complete τ₀
    refine ⟨τ, φ.extendsTo_complete τ₀, fun C hCF => ?_⟩
    by_cases hsat : φ.satClause C
    · exact φ.satBy_of_satClause (φ.extendsTo_complete τ₀) hsat
    · have hmem : φ.applyClause C ∈ applyPartial φ F :=
        Finset.mem_image.mpr ⟨C, Finset.mem_filter.mpr ⟨hCF, hsat⟩, rfl⟩
      rcases hτ₀ _ hmem with ⟨l, hl, hleval⟩
      simp only [PartialAssign.applyClause, Clause.filter, Finset.mem_filter] at hl
      refine ⟨l, hl.1, ?_⟩
      have hl_not : l ∉ φ.trueLits := fun h => hsat ⟨l, hl.1, h⟩
      have hv_not : l.var ∉ φ.vars := by
        intro hv
        rcases Finset.mem_image.mp hv with ⟨l', hl'φ, hveq⟩
        rcases Lit.eq_or_eq_neg_of_var_eq hveq with rfl | rfl
        · exact hl_not hl'φ
        · exact hl.2 hl'φ
      have hτv : τ l.var = τ₀ l.var := φ.complete_of_not_mem_vars τ₀ hv_not
      simpa [Lit.eval, hτv] using hleval
  · rintro ⟨τ, hext, hτ⟩
    refine ⟨τ, fun C' hC' => ?_⟩
    rcases Finset.mem_image.mp hC' with ⟨C, hCfilt, rfl⟩
    rcases Finset.mem_filter.mp hCfilt with ⟨hCF, _⟩
    rcases hτ C hCF with ⟨l, hlC, hleval⟩
    refine ⟨l, Finset.mem_filter.mpr ⟨hlC, fun hneg => ?_⟩, hleval⟩
    have hne := hext l.neg hneg
    rw [Lit.eval_neg, hleval] at hne
    exact absurd hne (by decide)

/-- Elementary semantic fact (`PROOF.md` §3 L102): if `φ` satisfies `G` and `G ⊨ {D}` for a
non-tautological clause `D`, then `φ` already satisfies `D`. -/
lemma PartialAssign.satClause_of_entails {V : Type*} [DecidableEq V] {φ : PartialAssign V}
    {G : ClauseSet V} {D : Clause V} (hφG : φ.satSet G) (hent : Entails G {D}) :
    φ.satClause D := by
  by_contra hnot
  -- Construct a total completion τ extending φ that falsifies every unassigned literal of D
  let defVal : V → Bool := fun v => if ⟨v, true⟩ ∈ D.lits then false else true
  let τ := φ.complete defVal
  have hτG : G.satBy τ := φ.satBy_of_satSet (φ.extendsTo_complete defVal) hφG
  have hτD : D.satBy τ := hent τ hτG D (Finset.mem_singleton_self D)
  rcases hτD with ⟨l, hlD, hleval⟩
  by_cases hv : l.var ∈ φ.vars
  · rcases Finset.mem_image.mp hv with ⟨l', hl'φ, hveq⟩
    rcases Lit.eq_or_eq_neg_of_var_eq hveq with rfl | rfl
    · exact hnot ⟨l', hlD, hl'φ⟩
    · have hne := φ.extendsTo_complete defVal l.neg hl'φ
      rw [Lit.eval_neg, hleval] at hne
      exact absurd hne (by decide)
  · have hτv : τ l.var = defVal l.var := φ.complete_of_not_mem_vars defVal hv
    rcases l with ⟨v, p⟩
    cases p
    · have hnt : (⟨v, true⟩ : Lit V) ∉ D.lits := D.nontaut ⟨v, false⟩ hlD
      simp [Lit.eval, hτv, defVal, hnt] at hleval
    · simp [Lit.eval, hτv, defVal, hlD] at hleval

lemma PartialAssign.satSet_of_entails {V : Type*} [DecidableEq V] {φ : PartialAssign V}
    {G H : ClauseSet V} (hφG : φ.satSet G) (hent : Entails G H) :
    φ.satSet H :=
  fun _ hD => φ.satClause_of_entails hφG (entails_trans hent (entails_of_subset (Finset.singleton_subset_iff.mpr hD)))

/-- Finiteness / maximality: any nonempty set `P` of partial assignments with `var(P) ⊆ S` (finite `S`)
has an inclusion-maximal element above any `φ ∈ P`. -/
lemma exists_maximal_partialAssign {V : Type*} [DecidableEq V] {S : Finset V}
    {P : Set (PartialAssign V)} (hvar : ∀ φ ∈ P, φ.vars ⊆ S) {φ : PartialAssign V} (hφ : φ ∈ P) :
    ∃ φMax ∈ P, φ.le φMax ∧ ∀ ψ ∈ P, φMax.le ψ → ψ = φMax := by
  have hbound : ∀ ψ ∈ P, ψ.trueLits.card ≤ S.card := fun ψ hψ => by
    rw [ψ.card_eq_vars_card]; exact Finset.card_le_card (hvar ψ hψ)
  suffices ∀ d : ℕ, ∀ ψ ∈ P, S.card - ψ.trueLits.card ≤ d →
      ∃ φMax ∈ P, ψ.le φMax ∧ ∀ χ ∈ P, φMax.le χ → χ = φMax from
    this (S.card - φ.trueLits.card) φ hφ le_rfl
  intro d
  induction d with
  | zero =>
    intro ψ hψ hd
    refine ⟨ψ, hψ, Finset.Subset.rfl, fun χ hχ hle => ?_⟩
    have h1 := hbound χ hχ
    have h2 : ψ.trueLits.card = S.card := by have := hbound ψ hψ; omega
    have heq : ψ.trueLits = χ.trueLits :=
      Finset.eq_of_subset_of_card_le hle (by omega)
    exact PartialAssign.ext heq.symm
  | succ d ih =>
    intro ψ hψ hd
    by_cases hmax : ∀ χ ∈ P, ψ.le χ → χ = ψ
    · exact ⟨ψ, hψ, Finset.Subset.rfl, hmax⟩
    · push Not at hmax
      rcases hmax with ⟨χ, hχ, hle, hne⟩
      have hss : ψ.trueLits ⊂ χ.trueLits :=
        Finset.ssubset_iff_subset_ne.mpr ⟨hle, fun h => hne (PartialAssign.ext h.symm)⟩
      have hlt : ψ.trueLits.card < χ.trueLits.card := Finset.card_lt_card hss
      have hd' : S.card - χ.trueLits.card ≤ d := by omega
      rcases ih χ hχ hd' with ⟨φMax, hM, hχM, hMmax⟩
      exact ⟨φMax, hM, Finset.Subset.trans hle hχM, hMmax⟩

/-! ### Resolution, Asymmetric Width (`whd`), Strahler Hardness (`hd`), Tree Space (`ts`),
Semantic Space (`ss`), and Resolution Space (`rs`) -/

/-- `R` is the resolvent `C₁ ⋄ C₂` of two resolvable non-tautological clauses (`def:resolution`). -/
def IsResolvent {V : Type*} [DecidableEq V] (C₁ C₂ R : Clause V) : Prop :=
  ∃ x : Lit V,
    C₁.lits.filter (fun l => l.neg ∈ C₂.lits) = {x} ∧
    R.lits = (C₁.lits.erase x) ∪ (C₂.lits.erase x.neg)

/-- Construct the resolvent clause given the unique clash literal `x`. -/
def mkResolvent {V : Type*} [DecidableEq V] (C₁ C₂ : Clause V) (x : Lit V)
    (hpiv : C₁.lits.filter (fun l => l.neg ∈ C₂.lits) = {x}) : Clause V :=
  ⟨(C₁.lits.erase x) ∪ (C₂.lits.erase x.neg), by
    intro l hl hnl
    simp only [Finset.mem_union, Finset.mem_erase] at hl hnl
    rcases hl with ⟨hlx, hl1⟩ | ⟨hlx, hl2⟩
    · rcases hnl with ⟨_, hnl1⟩ | ⟨_, hnl2⟩
      · exact C₁.nontaut l hl1 hnl1
      · have hmem : l ∈ C₁.lits.filter (fun y => y.neg ∈ C₂.lits) :=
          Finset.mem_filter.mpr ⟨hl1, hnl2⟩
        rw [hpiv, Finset.mem_singleton] at hmem
        exact hlx hmem
    · rcases hnl with ⟨hnlx, hnl1⟩ | ⟨_, hnl2⟩
      · have hmem : l.neg ∈ C₁.lits.filter (fun y => y.neg ∈ C₂.lits) :=
          Finset.mem_filter.mpr ⟨hnl1, by simpa using hl2⟩
        rw [hpiv, Finset.mem_singleton] at hmem
        exact hnlx hmem
      · exact C₂.nontaut l hl2 hnl2⟩

lemma isResolvent_mkResolvent {V : Type*} [DecidableEq V] {C₁ C₂ : Clause V} {x : Lit V}
    (hpiv : C₁.lits.filter (fun l => l.neg ∈ C₂.lits) = {x}) :
    IsResolvent C₁ C₂ (mkResolvent C₁ C₂ x hpiv) :=
  ⟨x, hpiv, rfl⟩

lemma isResolvent_comm {V : Type*} [DecidableEq V] {C₁ C₂ R : Clause V}
    (h : IsResolvent C₁ C₂ R) : IsResolvent C₂ C₁ R := by
  rcases h with ⟨x, hpiv, hR⟩
  refine ⟨x.neg, ?_, ?_⟩
  · ext y
    simp only [Finset.mem_filter, Finset.mem_singleton]
    constructor
    · rintro ⟨hy2, hny1⟩
      have hmem : y.neg ∈ C₁.lits.filter (fun l => l.neg ∈ C₂.lits) :=
        Finset.mem_filter.mpr ⟨hny1, by simpa using hy2⟩
      rw [hpiv, Finset.mem_singleton] at hmem
      simpa using congrArg Lit.neg hmem
    · rintro rfl
      have hmem : x ∈ C₁.lits.filter (fun l => l.neg ∈ C₂.lits) := by
        rw [hpiv]; exact Finset.mem_singleton_self x
      rcases Finset.mem_filter.mp hmem with ⟨hx1, hx2⟩
      exact ⟨hx2, by simpa using hx1⟩
  · rw [hR, Lit.neg_neg, Finset.union_comm]

lemma isResolvent_unique {V : Type*} [DecidableEq V] {C₁ C₂ R₁ R₂ : Clause V}
    (h₁ : IsResolvent C₁ C₂ R₁) (h₂ : IsResolvent C₁ C₂ R₂) : R₁ = R₂ := by
  rcases h₁ with ⟨x₁, hp₁, hR₁⟩
  rcases h₂ with ⟨x₂, hp₂, hR₂⟩
  have hx : x₁ = x₂ := Finset.singleton_injective (hp₁.symm.trans hp₂)
  subst hx
  exact Clause.ext (hR₁.trans hR₂.symm)

lemma isResolvent_sound {V : Type*} [DecidableEq V] {C₁ C₂ R : Clause V}
    (h : IsResolvent C₁ C₂ R) : Entails {C₁, C₂} {R} := by
  rcases h with ⟨x, _, hR⟩
  intro τ hτ D hD
  rw [Finset.mem_singleton] at hD; subst hD
  have h1 : C₁.satBy τ := hτ C₁ (by simp)
  have h2 : C₂.satBy τ := hτ C₂ (by simp)
  cases hx : x.eval τ
  · rcases h1 with ⟨l, hl1, hle⟩
    have hlx : l ≠ x := fun heq => by subst heq; rw [hx] at hle; exact Bool.false_ne_true hle
    exact ⟨l, by rw [hR]; exact Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hlx, hl1⟩), hle⟩
  · rcases h2 with ⟨l, hl2, hle⟩
    have hlx : l ≠ x.neg := fun heq => by
      subst heq; rw [Lit.eval_neg, hx] at hle; exact absurd hle (by decide)
    exact ⟨l, by rw [hR]; exact Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hlx, hl2⟩), hle⟩

/-- A resolution derivation tree `T : F ⊢ C` (`def:whd`, `2013_PHP_arxiv2.tex` L2021–2027). -/
inductive ResTree {V : Type*} [DecidableEq V] (F : ClauseSet V) : Clause V → Type _
  | axiomLeaf {C : Clause V} (hC : C ∈ F) : ResTree F C
  | resolve {C₁ C₂ R : Clause V} (hR : IsResolvent C₁ C₂ R)
      (t₁ : ResTree F C₁) (t₂ : ResTree F C₂) : ResTree F R

/-- Asymmetric width (w-hardness) of a resolution tree (`def:whd`, L2021–2027). -/
def ResTree.whd {V : Type*} [DecidableEq V] {F : ClauseSet V} : {C : Clause V} → ResTree F C → ℕ
  | _, .axiomLeaf _ => 0
  | _, @ResTree.resolve _ _ _ C₁ C₂ _ _ t₁ t₂ =>
      max (max t₁.whd t₂.whd) (min C₁.lits.card C₂.lits.card)

/-- Strahler hardness `hd(T)` of a resolution tree (`0` at leaves, `hd+1` on ties else `max`). -/
def ResTree.hd {V : Type*} [DecidableEq V] {F : ClauseSet V} : {C : Clause V} → ResTree F C → ℕ
  | _, .axiomLeaf _ => 0
  | _, .resolve _ t₁ t₂ =>
      if t₁.hd = t₂.hd then t₁.hd + 1 else max t₁.hd t₂.hd

/-- Tree-resolution space `ts(T) = hd(T) + 1` of a resolution tree. -/
def ResTree.ts {V : Type*} [DecidableEq V] {F : ClauseSet V} : {C : Clause V} → ResTree F C → ℕ
  | _, .axiomLeaf _ => 1
  | _, .resolve _ t₁ t₂ =>
      if t₁.ts = t₂.ts then t₁.ts + 1 else max t₁.ts t₂.ts

lemma ResTree.ts_eq_hd_add_one {V : Type*} [DecidableEq V] {F : ClauseSet V} :
    ∀ {C : Clause V} (t : ResTree F C), t.ts = t.hd + 1
  | _, .axiomLeaf _ => rfl
  | _, .resolve _ t₁ t₂ => by
    simp only [ResTree.ts, ResTree.hd, t₁.ts_eq_hd_add_one, t₂.ts_eq_hd_add_one]
    split_ifs with h₁ h₂
    · rfl
    · exact (h₂ (by omega)).elim
    · exact (h₁ (by omega)).elim
    · omega

def ResTree.mono {V : Type*} [DecidableEq V] {F G : ClauseSet V} (hsub : F ⊆ G) :
    {C : Clause V} → ResTree F C → ResTree G C
  | _, .axiomLeaf hC => .axiomLeaf (hsub hC)
  | _, .resolve hR t₁ t₂ => .resolve hR (t₁.mono hsub) (t₂.mono hsub)

lemma ResTree.whd_mono {V : Type*} [DecidableEq V] {F G : ClauseSet V} (hsub : F ⊆ G) :
    ∀ {C : Clause V} (t : ResTree F C), (t.mono hsub).whd = t.whd
  | _, .axiomLeaf _ => rfl
  | _, .resolve _ t₁ t₂ => by simp [ResTree.mono, ResTree.whd, t₁.whd_mono hsub, t₂.whd_mono hsub]

lemma ResTree.hd_mono {V : Type*} [DecidableEq V] {F G : ClauseSet V} (hsub : F ⊆ G) :
    ∀ {C : Clause V} (t : ResTree F C), (t.mono hsub).hd = t.hd
  | _, .axiomLeaf _ => rfl
  | _, .resolve _ t₁ t₂ => by simp [ResTree.mono, ResTree.hd, t₁.hd_mono hsub, t₂.hd_mono hsub]

lemma ResTree.sound {V : Type*} [DecidableEq V] {F : ClauseSet V} :
    ∀ {C : Clause V} (_ : ResTree F C), Entails F {C} := by
  intro C t
  induction t with
  | axiomLeaf hC => exact entails_of_subset (Finset.singleton_subset_iff.mpr hC)
  | resolve hR _ _ ih₁ ih₂ =>
    intro τ hτ
    refine isResolvent_sound hR τ (fun D hD => ?_)
    simp only [Finset.mem_insert, Finset.mem_singleton] at hD
    rcases hD with rfl | rfl
    · exact ih₁ τ hτ _ (Finset.mem_singleton_self _)
    · exact ih₂ τ hτ _ (Finset.mem_singleton_self _)

/-- `F ⊢^k C`: `C` has a resolution tree from `F` of asymmetric width `≤ k`. -/
def DerivesWhd {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ) (C : Clause V) : Prop :=
  Nonempty { t : ResTree F C // t.whd ≤ k }

def HasWhdLe {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ) : Prop :=
  DerivesWhd F k emptyClause

def HasHdLe {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ) : Prop :=
  Nonempty { t : ResTree F emptyClause // t.hd ≤ k }

def HasTsLe {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ) : Prop :=
  Nonempty { t : ResTree F emptyClause // t.ts ≤ k }

/-- Single semantic step (`def:spaceres`, L2081–2092): inference `M ⊨ M'` or axiom download. -/
def SemStep {V : Type*} [DecidableEq V] (F M M' : ClauseSet V) : Prop :=
  Entails M M' ∨ ∃ C ∈ F, M' = insert C M

/-- Complete semantic `k`-sequence for `F` (`def:spaceres`, L2081–2092). -/
def IsCompleteSemSeq {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ)
    (seq : List (ClauseSet V)) : Prop :=
  seq.head? = some ∅ ∧
  (∃ M_end, seq.getLast? = some M_end ∧ IsUnsat M_end) ∧
  (∀ M ∈ seq, M.card ≤ k) ∧
  seq.IsChain (SemStep F)

/-- `ss(F) ≤ k`. -/
def HasSemSpaceLe {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ) : Prop :=
  ∃ seq, IsCompleteSemSeq F k seq

/-- Single resolution step (`def:spaceresprop`, L2201–2212): deletion/addition of one resolvent,
pure deletion, or axiom download. -/
def ResStep {V : Type*} [DecidableEq V] (F M M' : ClauseSet V) : Prop :=
  (∃ C₁ ∈ M, ∃ C₂ ∈ M, ∃ R, IsResolvent C₁ C₂ R ∧ M' ⊆ insert R M) ∨
  M' ⊆ M ∨
  ∃ C ∈ F, M' = insert C M

/-- Strict resolution step with ZERO pure deletions: either `M' \ M = {R}` for a resolvent `R` of
two clauses in `M` with `R ∉ M`, or strict axiom download `M' = insert C M` with `C ∈ F \ M`. -/
def StrictResStep {V : Type*} [DecidableEq V] (F M M' : ClauseSet V) : Prop :=
  (∃ C₁ ∈ M, ∃ C₂ ∈ M, ∃ R, IsResolvent C₁ C₂ R ∧ R ∉ M ∧ R ∈ M' ∧ M' ⊆ insert R M) ∨
  ∃ C ∈ F, C ∉ M ∧ M' = insert C M

/-- Tree-resolution step (`def:treeres`, L2220): resolvent step MUST delete both parent clauses. -/
def TreeResStep {V : Type*} [DecidableEq V] (F M M' : ClauseSet V) : Prop :=
  (∃ C₁ ∈ M, ∃ C₂ ∈ M, ∃ R, IsResolvent C₁ C₂ R ∧ M' ⊆ insert R ((M.erase C₁).erase C₂)) ∨
  M' ⊆ M ∨
  ∃ C ∈ F, M' = insert C M

lemma strictResStep_imp_resStep {V : Type*} [DecidableEq V] {F M M' : ClauseSet V}
    (h : StrictResStep F M M') : ResStep F M M' := by
  rcases h with ⟨C₁, h₁, C₂, h₂, R, hR, _, _, hsub⟩ | ⟨C, hCF, _, hEq⟩
  · exact Or.inl ⟨C₁, h₁, C₂, h₂, R, hR, hsub⟩
  · exact Or.inr (Or.inr ⟨C, hCF, hEq⟩)

lemma treeResStep_imp_resStep {V : Type*} [DecidableEq V] {F M M' : ClauseSet V}
    (h : TreeResStep F M M') : ResStep F M M' := by
  rcases h with ⟨C₁, h₁, C₂, h₂, R, hR, hsub⟩ | hsub | hdl
  · refine Or.inl ⟨C₁, h₁, C₂, h₂, R, hR, Finset.Subset.trans hsub ?_⟩
    exact Finset.insert_subset_insert R (Finset.Subset.trans (Finset.erase_subset _ _) (Finset.erase_subset _ _))
  · exact Or.inr (Or.inl hsub)
  · exact Or.inr (Or.inr hdl)

lemma resStep_imp_semStep {V : Type*} [DecidableEq V] {F M M' : ClauseSet V}
    (h : ResStep F M M') : SemStep F M M' := by
  rcases h with ⟨C₁, h₁, C₂, h₂, R, hR, hsub⟩ | hsub | hdl
  · left
    intro τ hτ D hD
    have hD' := hsub hD
    simp only [Finset.mem_insert] at hD'
    rcases hD' with rfl | hDM
    · exact isResolvent_sound hR τ (fun E hE => by
        simp only [Finset.mem_insert, Finset.mem_singleton] at hE
        rcases hE with hEq | hEq
        · rw [hEq]; exact hτ C₁ h₁
        · rw [hEq]; exact hτ C₂ h₂) D (Finset.mem_singleton_self D)
    · exact hτ D hDM
  · exact Or.inl (entails_of_subset hsub)
  · exact Or.inr hdl

/-- Complete resolution `k`-sequence (`def:spaceresprop`, L2201–2212). -/
def IsCompleteResSeq {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ)
    (seq : List (ClauseSet V)) : Prop :=
  seq.head? = some ∅ ∧
  (∃ M_end, seq.getLast? = some M_end ∧ emptyClause ∈ M_end) ∧
  (∀ M ∈ seq, M.card ≤ k) ∧
  seq.IsChain (ResStep F)

/-- Complete strict resolution `k`-sequence (zero pure deletions). -/
def IsCompleteStrictResSeq {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ)
    (seq : List (ClauseSet V)) : Prop :=
  seq.head? = some ∅ ∧
  (∃ M_end, seq.getLast? = some M_end ∧ emptyClause ∈ M_end) ∧
  (∀ M ∈ seq, M.card ≤ k) ∧
  seq.IsChain (StrictResStep F)

/-- Complete tree-resolution `k`-sequence (`def:treeres`, L2220). -/
def IsCompleteTreeResSeq {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ)
    (seq : List (ClauseSet V)) : Prop :=
  seq.head? = some ∅ ∧
  (∃ M_end, seq.getLast? = some M_end ∧ emptyClause ∈ M_end) ∧
  (∀ M ∈ seq, M.card ≤ k) ∧
  seq.IsChain (TreeResStep F)

def HasResSpaceLe {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ) : Prop :=
  ∃ seq, IsCompleteResSeq F k seq

def HasTreeResSpaceLe {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ) : Prop :=
  ∃ seq, IsCompleteTreeResSeq F k seq

lemma hasStrictRes_imp_hasResSpaceLe {V : Type*} [DecidableEq V] {F : ClauseSet V} {k : ℕ}
    {seq : List (ClauseSet V)} (h : IsCompleteStrictResSeq F k seq) : HasResSpaceLe F k :=
  ⟨seq, h.1, h.2.1, h.2.2.1, h.2.2.2.imp (fun _ _ hs => strictResStep_imp_resStep hs)⟩

lemma hasTreeResSpaceLe_imp_hasResSpaceLe {V : Type*} [DecidableEq V] {F : ClauseSet V} {k : ℕ}
    (h : HasTreeResSpaceLe F k) : HasResSpaceLe F k := by
  rcases h with ⟨seq, h1, h2, h3, h4⟩
  exact ⟨seq, h1, h2, h3, h4.imp (fun _ _ hs => treeResStep_imp_resStep hs)⟩

lemma hasResSpaceLe_imp_hasSemSpaceLe {V : Type*} [DecidableEq V] {F : ClauseSet V} {k : ℕ}
    (h : HasResSpaceLe F k) : HasSemSpaceLe F k := by
  rcases h with ⟨seq, h1, ⟨Mend, hlast, hemp⟩, h3, h4⟩
  exact ⟨seq, h1, ⟨Mend, hlast, isUnsat_of_emptyClause_mem hemp⟩, h3,
    h4.imp (fun _ _ hs => resStep_imp_semStep hs)⟩

lemma hasSemSpaceLe_mono {V : Type*} [DecidableEq V] {F G : ClauseSet V} (hsub : F ⊆ G)
    {k : ℕ} (h : HasSemSpaceLe F k) : HasSemSpaceLe G k := by
  rcases h with ⟨seq, h1, h2, h3, h4⟩
  refine ⟨seq, h1, h2, h3, h4.imp (fun _ _ hs => ?_)⟩
  rcases hs with hent | ⟨C, hCF, hEq⟩
  · exact Or.inl hent
  · exact Or.inr ⟨C, hsub hCF, hEq⟩

lemma hasResSpaceLe_mono {V : Type*} [DecidableEq V] {F G : ClauseSet V} (hsub : F ⊆ G)
    {k : ℕ} (h : HasResSpaceLe F k) : HasResSpaceLe G k := by
  rcases h with ⟨seq, h1, h2, h3, h4⟩
  refine ⟨seq, h1, h2, h3, h4.imp (fun _ _ hs => ?_)⟩
  rcases hs with hres | hdel | ⟨C, hCF, hEq⟩
  · exact Or.inl hres
  · exact Or.inr (Or.inl hdel)
  · exact Or.inr (Or.inr ⟨C, hsub hCF, hEq⟩)

/-! ### Lifting Trees, Completeness of Resolution, and Esteban–Torán Tree-Space Simulation -/

/-- Lift a resolution tree from `φ * F` (where `φ` sets a single literal `l` to `1`) back to a
resolution tree from `F` deriving either `C` or `C ∪ {l.neg}`, WITHOUT increasing `hd` or `ts`! -/
private lemma liftTreeSingleLit {V : Type*} [DecidableEq V] {F : ClauseSet V} (l : Lit V) :
    ∀ {C : Clause V}
      (t : ResTree (applyPartial (PartialAssign.extendLit emptyPartial l (by simp [PartialAssign.vars, emptyPartial])) F) C),
      ∃ D : Clause V, Nonempty { u : ResTree F D //
        (D = C ∨ (l.neg ∈ D.lits ∧ D.lits.erase l.neg = C.lits)) ∧
        u.hd ≤ t.hd } := by
  intro C t
  let φl := PartialAssign.extendLit emptyPartial l (by simp [PartialAssign.vars, emptyPartial])
  induction t with
  | @axiomLeaf C hC =>
    rcases Finset.mem_image.mp hC with ⟨C₀, hC₀f, hC₀eq⟩
    rcases Finset.mem_filter.mp hC₀f with ⟨hC₀F, _⟩
    refine ⟨C₀, ⟨⟨.axiomLeaf hC₀F, ?_, le_rfl⟩⟩⟩
    by_cases hln : l.neg ∈ C₀.lits
    · right; refine ⟨hln, ?_⟩
      rw [← hC₀eq]
      ext y
      simp only [PartialAssign.applyClause, Clause.filter, PartialAssign.extendLit,
        emptyPartial, Finset.mem_erase, Finset.mem_filter, Finset.mem_insert,
        Finset.notMem_empty, or_false]
      constructor
      · rintro ⟨hne, hy⟩; exact ⟨hy, fun heq => hne (Lit.neg_inj (by simpa using heq))⟩
      · rintro ⟨hy, hne⟩; exact ⟨fun heq => hne (by rw [heq, Lit.neg_neg]), hy⟩
    · left
      rw [← hC₀eq]
      ext y
      simp only [PartialAssign.applyClause, Clause.filter, PartialAssign.extendLit,
        emptyPartial, Finset.mem_filter, Finset.mem_insert, Finset.notMem_empty, or_false]
      constructor
      · intro hy
        refine ⟨hy, fun heq => ?_⟩
        have hyl : y = l.neg := by simpa using congrArg Lit.neg heq
        exact hln (hyl ▸ hy)
      · exact And.left
  | @resolve C₁ C₂ R hR t₁ t₂ ih₁ ih₂ =>
    rcases ih₁ with ⟨D₁, ⟨⟨u₁, hD₁, hhd₁⟩⟩⟩
    rcases ih₂ with ⟨D₂, ⟨⟨u₂, hD₂, hhd₂⟩⟩⟩
    rcases hR with ⟨x, hpiv, hRlit⟩
    -- Notice l.var does not appear in C₁ or C₂
    have hnot_in : ∀ {A : Clause V},
        A ∈ applyPartial φl F → ∀ y ∈ A.lits, y ≠ l ∧ y ≠ l.neg := by
      intro A hA y hy
      rcases Finset.mem_image.mp hA with ⟨A₀, hA₀f, rfl⟩
      rcases Finset.mem_filter.mp hA₀f with ⟨_, hns⟩
      simp only [PartialAssign.applyClause, Clause.filter, Finset.mem_filter] at hy
      refine ⟨fun hyl => hns ⟨y, hy.1, by simp [φl, PartialAssign.extendLit, hyl]⟩,
              fun hyln => hy.2 (by simp [φl, PartialAssign.extendLit, hyln])⟩
    have htree_nvar : ∀ {A : Clause V} (_ : ResTree (applyPartial φl F) A),
        ∀ y ∈ A.lits, y ≠ l ∧ y ≠ l.neg := by
      intro A tA
      induction tA with
      | axiomLeaf hA => exact hnot_in hA
      | resolve hRa _ _ ia₁ ia₂ =>
        rcases hRa with ⟨xa, _, hRa_lit⟩
        intro y hy
        rw [hRa_lit, Finset.mem_union] at hy
        rcases hy with hy | hy
        · exact ia₁ y (Finset.mem_of_mem_erase hy)
        · exact ia₂ y (Finset.mem_of_mem_erase hy)
    have hxl : x ≠ l ∧ x ≠ l.neg := by
      have hx1 : x ∈ C₁.lits := by
        have hmem : x ∈ C₁.lits.filter (fun y => y.neg ∈ C₂.lits) := by rw [hpiv]; simp
        exact (Finset.mem_filter.mp hmem).1
      exact htree_nvar t₁ x hx1
    have hD1_not_l : l ∉ D₁.lits := by
      rcases hD₁ with rfl | ⟨hln, her⟩
      · intro hl1; exact (htree_nvar t₁ l hl1).1 rfl
      · exact D₁.nontaut l.neg hln |> fun h => by simpa using h
    have hD2_not_l : l ∉ D₂.lits := by
      rcases hD₂ with rfl | ⟨hln, her⟩
      · intro hl2; exact (htree_nvar t₂ l hl2).1 rfl
      · exact D₂.nontaut l.neg hln |> fun h => by simpa using h
    have hD1_sub : ∀ y, y ∈ D₁.lits ↔ y ∈ C₁.lits ∨ (y = l.neg ∧ l.neg ∈ D₁.lits) := by
      intro y
      rcases hD₁ with rfl | ⟨hln, her⟩
      · constructor
        · intro hy; exact Or.inl hy
        · rintro (hy | ⟨rfl, hln⟩)
          · exact hy
          · exact ((htree_nvar t₁ l.neg hln).2 rfl).elim
      · rw [← her, Finset.mem_erase]
        by_cases hy : y = l.neg <;> simp [hy, hln]
    have hD2_sub : ∀ y, y ∈ D₂.lits ↔ y ∈ C₂.lits ∨ (y = l.neg ∧ l.neg ∈ D₂.lits) := by
      intro y
      rcases hD₂ with rfl | ⟨hln, her⟩
      · constructor
        · intro hy; exact Or.inl hy
        · rintro (hy | ⟨rfl, hln⟩)
          · exact hy
          · exact ((htree_nvar t₂ l.neg hln).2 rfl).elim
      · rw [← her, Finset.mem_erase]
        by_cases hy : y = l.neg <;> simp [hy, hln]
    have hpivD : D₁.lits.filter (fun y => y.neg ∈ D₂.lits) = {x} := by
      ext y
      simp only [Finset.mem_filter, Finset.mem_singleton]
      constructor
      · rintro ⟨hy1, hny2⟩
        have hy1' : y ∈ C₁.lits := by
          rcases (hD1_sub y).mp hy1 with h | ⟨rfl, _⟩
          · exact h
          · simp only [Lit.neg_neg] at hny2; exact (hD2_not_l hny2).elim
        have hny2' : y.neg ∈ C₂.lits := by
          rcases (hD2_sub y.neg).mp hny2 with h | ⟨heq, _⟩
          · exact h
          · have : y = l := by simpa using congrArg Lit.neg heq
            exact (hD1_not_l (this ▸ hy1)).elim
        have hmem : y ∈ C₁.lits.filter (fun z => z.neg ∈ C₂.lits) :=
          Finset.mem_filter.mpr ⟨hy1', hny2'⟩
        rwa [hpiv, Finset.mem_singleton] at hmem
      · intro hyx
        subst hyx
        have hmem : y ∈ C₁.lits.filter (fun z => z.neg ∈ C₂.lits) := by rw [hpiv]; simp
        rcases Finset.mem_filter.mp hmem with ⟨hx1, hx2⟩
        exact ⟨(hD1_sub y).mpr (Or.inl hx1), (hD2_sub y.neg).mpr (Or.inl hx2)⟩
    let D := mkResolvent D₁ D₂ x hpivD
    refine ⟨D, ⟨⟨.resolve (isResolvent_mkResolvent hpivD) u₁ u₂, ?_, ?_⟩⟩⟩
    · by_cases hln : l.neg ∈ D₁.lits ∨ l.neg ∈ D₂.lits
      · right
        have hlnD : l.neg ∈ D.lits := by
          simp only [D, mkResolvent, Finset.mem_union, Finset.mem_erase]
          rcases hln with h1 | h2
          · exact Or.inl ⟨hxl.2.symm, h1⟩
          · exact Or.inr ⟨fun heq => hxl.1 (Lit.neg_inj heq).symm, h2⟩
        refine ⟨hlnD, ?_⟩
        ext y
        simp only [D, mkResolvent, hRlit, Finset.mem_erase, Finset.mem_union]
        rw [hD1_sub y, hD2_sub y]
        by_cases hyl : y = l.neg
        · subst hyl
          simp only [ne_eq, not_true_eq_false, false_and, false_iff, not_or, not_and]
          exact ⟨fun _ h => (htree_nvar t₁ l.neg h).2 rfl, fun _ h => (htree_nvar t₂ l.neg h).2 rfl⟩
        · simp [hyl]
      · push Not at hln
        left
        ext y
        simp only [D, mkResolvent, hRlit, Finset.mem_union, Finset.mem_erase]
        rw [hD1_sub y, hD2_sub y]
        simp [hln.1, hln.2]
    · simp only [ResTree.hd]
      split_ifs <;> omega

/-- **Completeness of Resolution (`exists_resTree_of_isUnsat`):**
Every finite unsatisfiable clause-set `F` admits a resolution refutation tree `ResTree F emptyClause`
(of Strahler hardness `≤ F.vars.card`). -/
theorem exists_resTree_of_isUnsat {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    HasHdLe F F.vars.card := by
  suffices ∀ n : ℕ, ∀ G : ClauseSet V, G.vars.card ≤ n → IsUnsat G → HasHdLe G n from
    this F.vars.card F le_rfl hF
  intro n
  induction n with
  | zero =>
    intro G hcard hG
    have hvars0 : G.vars = ∅ := Finset.card_eq_zero.mp (Nat.le_zero.mp hcard)
    have hemp : emptyClause ∈ G := by
      by_contra hnot
      apply hG
      refine ⟨fun _ => false, fun C hCG => ?_⟩
      have hCne : C.lits.Nonempty := by
        rw [Finset.nonempty_iff_ne_empty]
        intro he; exact hnot ((Clause.ext he : C = emptyClause) ▸ hCG)
      rcases hCne with ⟨l, hlC⟩
      have hv : l.var ∈ G.vars := Finset.mem_biUnion.mpr ⟨C, hCG, Finset.mem_image.mpr ⟨l, hlC, rfl⟩⟩
      rw [hvars0] at hv
      exact (Finset.notMem_empty _ hv).elim
    exact ⟨⟨.axiomLeaf hemp, by simp [ResTree.hd]⟩⟩
  | succ n ih =>
    intro G hcard hG
    by_cases hemp : emptyClause ∈ G
    · exact ⟨⟨.axiomLeaf hemp, by simp [ResTree.hd]⟩⟩
    · have hvars_ne : G.vars.Nonempty := by
        by_contra hno
        have h0 : G.vars = ∅ := Finset.not_nonempty_iff_eq_empty.mp hno
        apply hG
        refine ⟨fun _ => false, fun C hCG => ?_⟩
        have hCne : C.lits.Nonempty := by
          rw [Finset.nonempty_iff_ne_empty]; intro he; exact hemp ((Clause.ext he : C = emptyClause) ▸ hCG)
        rcases hCne with ⟨l, hlC⟩
        have hv : l.var ∈ G.vars := Finset.mem_biUnion.mpr ⟨C, hCG, Finset.mem_image.mpr ⟨l, hlC, rfl⟩⟩
        rw [h0] at hv; exact (Finset.notMem_empty _ hv).elim
      rcases hvars_ne with ⟨v, hvG⟩
      let lt : Lit V := ⟨v, true⟩
      let lf : Lit V := ⟨v, false⟩
      let φt := PartialAssign.extendLit emptyPartial lt (by simp [PartialAssign.vars, emptyPartial])
      let φf := PartialAssign.extendLit emptyPartial lf (by simp [PartialAssign.vars, emptyPartial])
      have hunsat_t : IsUnsat (applyPartial φt G) := by
        intro hsat; rcases (isSat_applyPartial_iff φt G).mp hsat with ⟨τ, _, hτ⟩
        exact hG ⟨τ, hτ⟩
      have hunsat_f : IsUnsat (applyPartial φf G) := by
        intro hsat; rcases (isSat_applyPartial_iff φf G).mp hsat with ⟨τ, _, hτ⟩
        exact hG ⟨τ, hτ⟩
      have hvars_sub : ∀ (l : Lit V), l.var = v →
          (applyPartial (PartialAssign.extendLit emptyPartial l (by simp [PartialAssign.vars, emptyPartial])) G).vars ⊆
          G.vars.erase v := by
        intro l hlv w hw
        rcases Finset.mem_biUnion.mp hw with ⟨C', hC', hwC'⟩
        rcases Finset.mem_image.mp hC' with ⟨C, hCf, rfl⟩
        rcases Finset.mem_filter.mp hCf with ⟨hCG, hns⟩
        rcases Finset.mem_image.mp hwC' with ⟨y, hy, rfl⟩
        simp only [PartialAssign.applyClause, Clause.filter, Finset.mem_filter] at hy
        refine Finset.mem_erase.mpr ⟨?_, Finset.mem_biUnion.mpr ⟨C, hCG, Finset.mem_image.mpr ⟨y, hy.1, rfl⟩⟩⟩
        intro hyv
        rcases Lit.eq_or_eq_neg_of_var_eq (hyv.trans hlv.symm) with rfl | rfl
        · exact hns ⟨y, hy.1, by simp [PartialAssign.extendLit]⟩
        · exact hy.2 (by simp [PartialAssign.extendLit])
      have hcard_t : (applyPartial φt G).vars.card ≤ n := by
        have h1 : (applyPartial φt G).vars.card ≤ (G.vars.erase v).card := Finset.card_le_card (hvars_sub lt rfl)
        rw [Finset.card_erase_of_mem hvG] at h1; omega
      have hcard_f : (applyPartial φf G).vars.card ≤ n := by
        have h1 : (applyPartial φf G).vars.card ≤ (G.vars.erase v).card := Finset.card_le_card (hvars_sub lf rfl)
        rw [Finset.card_erase_of_mem hvG] at h1; omega
      rcases ih (applyPartial φt G) hcard_t hunsat_t with ⟨⟨tt, htt⟩⟩
      rcases ih (applyPartial φf G) hcard_f hunsat_f with ⟨⟨tf, htf⟩⟩
      rcases liftTreeSingleLit lt tt with ⟨Dt, ⟨⟨ut, hDt, hudt⟩⟩⟩
      rcases liftTreeSingleLit lf tf with ⟨Df, ⟨⟨uf, hDf, hudf⟩⟩⟩
      rcases hDt with rfl | ⟨htn, hter⟩
      · exact ⟨⟨ut, by omega⟩⟩
      · rcases hDf with rfl | ⟨hfn, hfer⟩
        · exact ⟨⟨uf, by omega⟩⟩
        · have hDt_eq : Dt.lits = {lf} := by
            ext y; simp only [Finset.mem_singleton]
            by_cases h : y = lf
            · subst h; simpa [lt, lf, Lit.neg] using htn
            · constructor
              · intro hy
                have hy' : y ∈ Dt.lits.erase lt.neg := Finset.mem_erase.mpr ⟨by simpa [lt, lf, Lit.neg] using h, hy⟩
                rw [hter] at hy'; exact (Finset.notMem_empty y hy').elim
              · intro h'; exact (h h').elim
          have hDf_eq : Df.lits = {lt} := by
            ext y; simp only [Finset.mem_singleton]
            by_cases h : y = lt
            · subst h; simpa [lt, lf, Lit.neg] using hfn
            · constructor
              · intro hy
                have hy' : y ∈ Df.lits.erase lf.neg := Finset.mem_erase.mpr ⟨by simpa [lt, lf, Lit.neg] using h, hy⟩
                rw [hfer] at hy'; exact (Finset.notMem_empty y hy').elim
              · intro h'; exact (h h').elim
          have hres : IsResolvent Dt Df emptyClause := by
            refine ⟨lf, ?_, ?_⟩
            · ext y
              simp only [hDt_eq, hDf_eq, Finset.mem_filter, Finset.mem_singleton]
              constructor
              · exact And.left
              · rintro rfl; exact ⟨rfl, rfl⟩
            · ext y; simp [hDt_eq, hDf_eq, emptyClause, lt, lf, Lit.neg]
          refine ⟨⟨.resolve hres ut uf, ?_⟩⟩
          simp only [ResTree.hd]; split_ifs <;> omega

/-- **Esteban–Torán (2001) Resolution-Space Simulation (`resTree_exec_resSeq`):**
Every resolution tree `t : ResTree F C` can be executed from any base memory `M` to `insert C M`
using a sequence of `ResStep F` steps of peak clause-space `≤ M.card + t.ts`. -/
private lemma resTree_exec_resSeq {V : Type*} [DecidableEq V] {F : ClauseSet V} :
    ∀ {C : Clause V} (t : ResTree F C) (M : ClauseSet V),
      ∃ seq : List (ClauseSet V),
        seq.head? = some M ∧
        seq.getLast? = some (insert C M) ∧
        (∀ S ∈ seq, S.card ≤ M.card + t.ts) ∧
        seq.IsChain (ResStep F) := by
  intro C t
  -- Helper: glue two ResStep sequences meeting at a common endpoint
  have hglue : ∀ {A B D : ClauseSet V} {k : ℕ} (s₁ s₂ : List (ClauseSet V)),
      s₁.head? = some A → s₁.getLast? = some B →
      (∀ S ∈ s₁, S.card ≤ k) → s₁.IsChain (ResStep F) →
      s₂.head? = some B → s₂.getLast? = some D →
      (∀ S ∈ s₂, S.card ≤ k) → s₂.IsChain (ResStep F) →
      ∃ s : List (ClauseSet V),
        s.head? = some A ∧ s.getLast? = some D ∧
        (∀ S ∈ s, S.card ≤ k) ∧ s.IsChain (ResStep F) := by
    intro A B D k s₁ s₂ h1h h1l h1c h1ch h2h h2l h2c h2ch
    cases s₂ with
    | nil => simp at h2h
    | cons b₂ rest =>
      simp only [List.head?_cons, Option.some.injEq] at h2h
      subst h2h
      refine ⟨s₁ ++ rest, ?_, ?_, ?_, ?_⟩
      · cases s₁ with | nil => simp at h1h | cons a₁ r₁ => exact h1h
      · cases rest with
        | nil => simpa using h1l.trans h2l
        | cons r₀ rs =>
          rw [List.getLast?_append_of_ne_nil _ (List.cons_ne_nil r₀ rs)]
          simpa using h2l
      · intro S hS
        rcases List.mem_append.mp hS with h | h
        · exact h1c S h
        · exact h2c S (List.mem_cons_of_mem _ h)
      · cases s₁ with
        | nil => simp at h1h
        | cons a₁ r₁ =>
          rw [List.isChain_append]
          refine ⟨h1ch, h2ch.tail, ?_⟩
          intro x hx y hy
          rw [h1l, Option.mem_def, Option.some.injEq] at hx; subst hx
          cases rest with
          | nil => simp at hy
          | cons r₀ rs =>
            rw [List.head?_cons, Option.mem_def, Option.some.injEq] at hy; subst hy
            exact (List.isChain_cons_cons.mp h2ch).1
  induction t with
  | @axiomLeaf C hC =>
    intro M
    refine ⟨[M, insert C M], rfl, rfl, ?_, ?_⟩
    · intro S hS
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hS
      rcases hS with rfl | rfl
      · simp [ResTree.ts]
      · calc (insert C M).card ≤ M.card + 1 := Finset.card_insert_le C M
          _ = M.card + (ResTree.axiomLeaf hC).ts := rfl
    · simp only [List.isChain_cons_cons, List.isChain_singleton, and_true]
      exact Or.inr (Or.inr ⟨C, hC, rfl⟩)
  | @resolve C₁ C₂ R hR t₁ t₂ ih₁ ih₂ =>
    intro M
    have horder : ∀ {CA CB : Clause V} (tA : ResTree F CA) (tB : ResTree F CB)
        (hRA : IsResolvent CA CB R)
        (ihA : ∀ M' : ClauseSet V, ∃ s : List (ClauseSet V),
          s.head? = some M' ∧ s.getLast? = some (insert CA M') ∧
          (∀ S ∈ s, S.card ≤ M'.card + tA.ts) ∧ s.IsChain (ResStep F))
        (ihB : ∀ M' : ClauseSet V, ∃ s : List (ClauseSet V),
          s.head? = some M' ∧ s.getLast? = some (insert CB M') ∧
          (∀ S ∈ s, S.card ≤ M'.card + tB.ts) ∧ s.IsChain (ResStep F))
        (hle : tB.ts ≤ tA.ts),
        ∃ seq : List (ClauseSet V),
          seq.head? = some M ∧
          seq.getLast? = some (insert R M) ∧
          (∀ S ∈ seq, S.card ≤ M.card + (if tA.ts = tB.ts then tA.ts + 1 else max tA.ts tB.ts)) ∧
          seq.IsChain (ResStep F) := by
      intro CA CB tA tB hRA ihA ihB hle
      let bound := M.card + (if tA.ts = tB.ts then tA.ts + 1 else max tA.ts tB.ts)
      have hA_pos : 1 ≤ tA.ts := by rw [tA.ts_eq_hd_add_one]; omega
      have hA_le : M.card + tA.ts ≤ bound := by dsimp [bound]; split_ifs <;> omega
      have hB_le : (insert CA M).card + tB.ts ≤ bound := by
        have hi : (insert CA M).card ≤ M.card + 1 := Finset.card_insert_le CA M
        dsimp [bound]; split_ifs <;> omega
      have hR_le : (insert R M).card ≤ bound := by
        have hi : (insert R M).card ≤ M.card + 1 := Finset.card_insert_le R M
        dsimp [bound]; split_ifs <;> omega
      rcases ihA M with ⟨s₁, h1h, h1l, h1c, h1ch⟩
      rcases ihB (insert CA M) with ⟨s₂, h2h, h2l, h2c, h2ch⟩
      rcases hglue (k := bound) s₁ s₂ h1h h1l (fun S hS => le_trans (h1c S hS) hA_le) h1ch
        h2h h2l (fun S hS => le_trans (h2c S hS) hB_le) h2ch with ⟨s₁₂, h12h, h12l, h12c, h12ch⟩
      let M_top := insert CB (insert CA M)
      have hstep : ResStep F M_top (insert R M) := by
        left
        refine ⟨CA, Finset.mem_insert_of_mem (Finset.mem_insert_self CA M),
                CB, Finset.mem_insert_self CB _, R, hRA, ?_⟩
        intro D hD
        simp only [M_top, Finset.mem_insert] at hD ⊢
        rcases hD with rfl | hDM
        · exact Or.inl rfl
        · exact Or.inr (Or.inr (Or.inr hDM))
      have hfin_seq : [M_top, insert R M].IsChain (ResStep F) := by
        simp only [List.isChain_cons_cons, List.isChain_singleton, and_true]; exact hstep
      have hM_top_le : M_top.card ≤ bound :=
        h12c M_top (mem_of_getLast?_eq_some h12l)
      exact hglue (k := bound) s₁₂ [M_top, insert R M] h12h h12l h12c h12ch rfl rfl
        (by intro S hS; simp only [List.mem_cons, List.not_mem_nil, or_false] at hS
            rcases hS with rfl | rfl; exact hM_top_le; exact hR_le) hfin_seq
    by_cases hle : t₂.ts ≤ t₁.ts
    · exact horder t₁ t₂ hR ih₁ ih₂ hle
    · have hle' : t₁.ts ≤ t₂.ts := by omega
      rcases horder t₂ t₁ (isResolvent_comm hR) ih₂ ih₁ hle' with ⟨seq, hh, hl, hc, hch⟩
      refine ⟨seq, hh, hl, fun S hS => le_trans (hc S hS) ?_, hch⟩
      simp only [ResTree.ts]
      split_ifs <;> omega

/-- Every resolution refutation tree `t : ResTree F emptyClause` yields a complete resolution
`t.ts`-sequence (`rs(F) ≤ ts(F) = hd(F) + 1`). -/
theorem hasTsLe_imp_hasResSpaceLe {V : Type*} [DecidableEq V] {F : ClauseSet V} {k : ℕ}
    (h : HasTsLe F k) : HasResSpaceLe F k := by
  rcases h with ⟨⟨t, ht⟩⟩
  rcases resTree_exec_resSeq t ∅ with ⟨seq, hh, hl, hc, hch⟩
  refine ⟨seq, hh, ⟨insert emptyClause ∅, hl, Finset.mem_insert_self _ _⟩, ?_, hch⟩
  intro S hS
  have := hc S hS
  simp only [Finset.card_empty, zero_add] at this
  exact le_trans this ht

lemma hasTsLe_iff_hasHdLe {V : Type*} [DecidableEq V] {F : ClauseSet V} {k : ℕ} :
    HasTsLe F (k + 1) ↔ HasHdLe F k := by
  constructor
  · rintro ⟨⟨t, ht⟩⟩; exact ⟨⟨t, by rw [t.ts_eq_hd_add_one] at ht; omega⟩⟩
  · rintro ⟨⟨t, ht⟩⟩; exact ⟨⟨t, by rw [t.ts_eq_hd_add_one]; omega⟩⟩

lemma not_hasTsLe_zero {V : Type*} [DecidableEq V] (F : ClauseSet V) : ¬ HasTsLe F 0 := by
  rintro ⟨⟨t, ht⟩⟩; rw [t.ts_eq_hd_add_one] at ht; omega

lemma not_hasSemSpaceLe_zero {V : Type*} [DecidableEq V] (F : ClauseSet V) : ¬ HasSemSpaceLe F 0 := by
  rintro ⟨seq, _, ⟨Mend, hlast, hunsat⟩, hcard, _⟩
  have h0 : Mend.card = 0 := Nat.le_zero.mp (hcard Mend (mem_of_getLast?_eq_some hlast))
  rw [Finset.card_eq_zero.mp h0] at hunsat
  exact hunsat isSat_empty

/-- Restrict a resolution tree of asymmetric width `≤ k` by a single literal `l ↦ 1`
(producing a resolution tree of asymmetric width `≤ k` deriving a subclause of `l * C` whenever
`l ∉ C`). -/
private lemma restrictWhdTree {V : Type*} [DecidableEq V] {F : ClauseSet V} (l : Lit V) (k : ℕ) :
    ∀ {C : Clause V} (t : ResTree F C), t.whd ≤ k → l ∉ C.lits →
      ∃ D : Clause V, Nonempty { u : ResTree (applyPartial (PartialAssign.extendLit emptyPartial l
        (by simp [PartialAssign.vars, emptyPartial])) F) D //
        D.lits ⊆ (C.lits.erase l.neg) ∧ u.whd ≤ k } := by
  let φl := PartialAssign.extendLit emptyPartial l (by simp [PartialAssign.vars, emptyPartial])
  intro C t
  induction t with
  | @axiomLeaf C hC =>
    intro _ hlC
    have hns : ¬ φl.satClause C := by
      rintro ⟨y, hyC, hyφ⟩
      simp only [φl, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
        Finset.notMem_empty, or_false] at hyφ
      exact hlC (hyφ ▸ hyC)
    have hmem : φl.applyClause C ∈ applyPartial φl F :=
      Finset.mem_image.mpr ⟨C, Finset.mem_filter.mpr ⟨hC, hns⟩, rfl⟩
    refine ⟨φl.applyClause C, ⟨⟨.axiomLeaf hmem, ?_, by simp [ResTree.whd]⟩⟩⟩
    intro y hy
    simp only [PartialAssign.applyClause, Clause.filter, Finset.mem_filter, Finset.mem_erase,
      φl, PartialAssign.extendLit, emptyPartial, Finset.mem_insert, Finset.notMem_empty, or_false] at hy ⊢
    exact ⟨fun hyln => hy.2 (by rw [hyln, Lit.neg_neg]), hy.1⟩
  | @resolve C₁ C₂ R hR t₁ t₂ ih₁ ih₂ =>
    intro hwhd hlR
    simp only [ResTree.whd, max_le_iff] at hwhd
    rcases hwhd with ⟨⟨hw₁, hw₂⟩, hmin⟩
    rcases hR with ⟨x, hpiv, hRlit⟩
    have hxm : x ∈ C₁.lits.filter (fun l => l.neg ∈ C₂.lits) := by rw [hpiv]; simp
    have hx1 : x ∈ C₁.lits := (Finset.mem_filter.mp hxm).1
    have hx2 : x.neg ∈ C₂.lits := (Finset.mem_filter.mp hxm).2
    by_cases hxl : x = l
    · -- Pivot is l: l ∈ C₁ and l.neg ∈ C₂, so l ∉ C₂ (by nontaut) and C₂ \ {l.neg} ⊆ R \ {l.neg}!
      subst hxl
      have hl2 : x ∉ C₂.lits := fun h => C₂.nontaut x h hx2
      rcases ih₂ hw₂ hl2 with ⟨D₂, ⟨⟨u₂, hD₂sub, hu₂w⟩⟩⟩
      refine ⟨D₂, ⟨⟨u₂, Finset.Subset.trans hD₂sub ?_, hu₂w⟩⟩⟩
      intro y hy
      simp only [Finset.mem_erase, hRlit, Finset.mem_union] at hy ⊢
      exact ⟨hy.1, Or.inr hy⟩
    · by_cases hxln : x = l.neg
      · -- Pivot is l.neg: l.neg ∈ C₁ and l ∈ C₂, so l ∉ C₁ and C₁ \ {l.neg} ⊆ R \ {l.neg}!
        subst hxln
        have hl1 : l ∉ C₁.lits := fun h => C₁.nontaut l h (by simpa using hx1)
        rcases ih₁ hw₁ hl1 with ⟨D₁, ⟨⟨u₁, hD₁sub, hu₁w⟩⟩⟩
        refine ⟨D₁, ⟨⟨u₁, Finset.Subset.trans hD₁sub ?_, hu₁w⟩⟩⟩
        intro y hy
        simp only [Finset.mem_erase, hRlit, Finset.mem_union] at hy ⊢
        exact ⟨hy.1, Or.inl hy⟩
      · -- Pivot x is neither l nor l.neg, so l ∉ C₁ and l ∉ C₂ (else l ∈ R)!
        have hl1 : l ∉ C₁.lits := fun h => hlR (by
          rw [hRlit]; exact Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨Ne.symm hxl, h⟩))
        have hl2 : l ∉ C₂.lits := fun h => hlR (by
          rw [hRlit]; exact Finset.mem_union_right _ (Finset.mem_erase.mpr
            ⟨fun heq => hxln (by have h' := congrArg Lit.neg heq; simpa using h'.symm), h⟩))
        rcases ih₁ hw₁ hl1 with ⟨D₁, ⟨⟨u₁, hD₁sub, hu₁w⟩⟩⟩
        rcases ih₂ hw₂ hl2 with ⟨D₂, ⟨⟨u₂, hD₂sub, hu₂w⟩⟩⟩
        by_cases hxD1 : x ∈ D₁.lits
        · by_cases hnxD2 : x.neg ∈ D₂.lits
          · -- Both pivot literals survived: resolve D₁ and D₂ on x!
            have hpivD : D₁.lits.filter (fun y => y.neg ∈ D₂.lits) = {x} := by
              ext y; simp only [Finset.mem_filter, Finset.mem_singleton]
              constructor
              · rintro ⟨hy1, hny2⟩
                have hmem : y ∈ C₁.lits.filter (fun z => z.neg ∈ C₂.lits) :=
                  Finset.mem_filter.mpr ⟨Finset.mem_of_mem_erase (hD₁sub hy1),
                    Finset.mem_of_mem_erase (hD₂sub hny2)⟩
                rwa [hpiv, Finset.mem_singleton] at hmem
              · rintro rfl; exact ⟨hxD1, hnxD2⟩
            let D := mkResolvent D₁ D₂ x hpivD
            have hD1_le : D₁.lits.card ≤ C₁.lits.card :=
              le_trans (Finset.card_le_card hD₁sub) (Finset.card_erase_le)
            have hD2_le : D₂.lits.card ≤ C₂.lits.card :=
              le_trans (Finset.card_le_card hD₂sub) (Finset.card_erase_le)
            refine ⟨D, ⟨⟨.resolve (isResolvent_mkResolvent hpivD) u₁ u₂, ?_, ?_⟩⟩⟩
            · intro y hy
              simp only [D, mkResolvent, Finset.mem_union, Finset.mem_erase, hRlit] at hy ⊢
              rcases hy with ⟨hyx, hy1⟩ | ⟨hynx, hy2⟩
              · have h1 := Finset.mem_erase.mp (hD₁sub hy1)
                exact ⟨h1.1, Or.inl ⟨hyx, h1.2⟩⟩
              · have h2 := Finset.mem_erase.mp (hD₂sub hy2)
                exact ⟨h2.1, Or.inr ⟨hynx, h2.2⟩⟩
            · simp only [ResTree.whd, max_le_iff]
              refine ⟨⟨hu₁w, hu₂w⟩, ?_⟩
              exact le_trans (min_le_min hD1_le hD2_le) hmin
          · -- x.neg ∉ D₂, so D₂ ⊆ (C₂ \ {x.neg}) \ {l.neg} ⊆ R \ {l.neg}!
            refine ⟨D₂, ⟨⟨u₂, ?_, hu₂w⟩⟩⟩
            intro y hy
            have h2 := Finset.mem_erase.mp (hD₂sub hy)
            refine Finset.mem_erase.mpr ⟨h2.1, ?_⟩
            rw [hRlit]
            exact Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨fun heq => hnxD2 (heq ▸ hy), h2.2⟩)
        · -- x ∉ D₁, so D₁ ⊆ (C₁ \ {x}) \ {l.neg} ⊆ R \ {l.neg}!
          refine ⟨D₁, ⟨⟨u₁, ?_, hu₁w⟩⟩⟩
          intro y hy
          have h1 := Finset.mem_erase.mp (hD₁sub hy)
          refine Finset.mem_erase.mpr ⟨h1.1, ?_⟩
          rw [hRlit]
          exact Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨fun heq => hxD1 (heq ▸ hy), h1.2⟩)

/-- **Unit-Resolution / `whd ≤ 1` Collapse (`lem:semspspc` & `lem:resspspc`, L2176 & L2228):**
If `whd(F) ≤ 1`, then `ts(F) ≤ 2` (equivalently `hd(F) ≤ 1`), hence `rs(F) ≤ 2` and `ss(F) ≤ 2`. -/
theorem hasWhdLe_one_imp_hasTsLe_two {V : Type*} [DecidableEq V] {F : ClauseSet V}
    (h : HasWhdLe F 1) : HasTsLe F 2 := by
  suffices ∀ n : ℕ, ∀ G : ClauseSet V, G.vars.card ≤ n → HasWhdLe G 1 → HasTsLe G 2 from
    this F.vars.card F le_rfl h
  intro n
  induction n with
  | zero =>
    intro G hcard hG
    have hunsat : IsUnsat G := by
      rcases hG with ⟨⟨t, _⟩⟩
      exact isUnsat_of_entails t.sound (isUnsat_of_emptyClause_mem (Finset.mem_singleton_self _))
    rcases exists_resTree_of_isUnsat hunsat with ⟨⟨t, ht⟩⟩
    exact ⟨⟨t, by rw [t.ts_eq_hd_add_one]; omega⟩⟩
  | succ n ih =>
    intro G hcard ⟨⟨t, ht⟩⟩
    by_cases hemp : emptyClause ∈ G
    · exact ⟨⟨.axiomLeaf hemp, by simp [ResTree.ts]⟩⟩
    · -- Any 1-resolution tree deriving a clause of card ≤ 1 contains a leaf in G of card ≤ 1!
      have hex_leaf : ∀ {C : Clause V} (u : ResTree G C), u.whd ≤ 1 → C.lits.card ≤ 1 →
          ∃ A ∈ G, A.lits.card ≤ 1 := by
        intro C u
        induction u with
        | @axiomLeaf A hA => intro _ hAc; exact ⟨A, hA, hAc⟩
        | @resolve C₁ C₂ R _ u₁ u₂ iu₁ iu₂ =>
          intro hw _
          simp only [ResTree.whd, max_le_iff] at hw
          rcases hw with ⟨⟨hw₁, hw₂⟩, hmin⟩
          rcases min_le_iff.mp hmin with h1 | h2
          · exact iu₁ hw₁ h1
          · exact iu₂ hw₂ h2
      rcases hex_leaf t ht (by simp [emptyClause]) with ⟨A, hAG, hAc⟩
      have hAc1 : A.lits.card = 1 := by
        by_contra hne
        have h0 : A.lits.card = 0 := by omega
        exact hemp ((Clause.ext (Finset.card_eq_zero.mp h0) : A = emptyClause) ▸ hAG)
      rcases Finset.card_eq_one.mp hAc1 with ⟨l, hlA⟩
      have hunit : unitClause l ∈ G := by
        have : unitClause l = A := Clause.ext hlA.symm
        rwa [this]
      let φl := PartialAssign.extendLit emptyPartial l (by simp [PartialAssign.vars, emptyPartial])
      rcases restrictWhdTree l 1 t ht (by simp [emptyClause]) with ⟨D, ⟨⟨u, hDsub, huw⟩⟩⟩
      have hDemp : D = emptyClause := by
        ext y; simp only [emptyClause, Finset.notMem_empty, iff_false]
        intro hy; exact Finset.notMem_empty y (Finset.mem_of_mem_erase (hDsub hy))
      subst hDemp
      have hvars_sub : (applyPartial φl G).vars ⊆ G.vars.erase l.var := by
        intro w hw
        rcases Finset.mem_biUnion.mp hw with ⟨C', hC', hwC'⟩
        rcases Finset.mem_image.mp hC' with ⟨C, hCf, rfl⟩
        rcases Finset.mem_filter.mp hCf with ⟨hCG, hns⟩
        rcases Finset.mem_image.mp hwC' with ⟨y, hy, rfl⟩
        simp only [PartialAssign.applyClause, Clause.filter, Finset.mem_filter] at hy
        refine Finset.mem_erase.mpr ⟨?_, Finset.mem_biUnion.mpr ⟨C, hCG, Finset.mem_image.mpr ⟨y, hy.1, rfl⟩⟩⟩
        intro hyv
        rcases Lit.eq_or_eq_neg_of_var_eq hyv with rfl | rfl
        · exact hns ⟨y, hy.1, by simp [φl, PartialAssign.extendLit]⟩
        · exact hy.2 (by simp [φl, PartialAssign.extendLit])
      have hlvG : l.var ∈ G.vars :=
        Finset.mem_biUnion.mpr ⟨unitClause l, hunit, Finset.mem_image.mpr ⟨l, by simp [unitClause], rfl⟩⟩
      have hcard' : (applyPartial φl G).vars.card ≤ n := by
        have h1 : (applyPartial φl G).vars.card ≤ (G.vars.erase l.var).card := Finset.card_le_card hvars_sub
        rw [Finset.card_erase_of_mem hlvG] at h1; omega
      rcases ih (applyPartial φl G) hcard' ⟨⟨u, huw⟩⟩ with ⟨⟨t', ht'⟩⟩
      rcases liftTreeSingleLit l t' with ⟨D', ⟨⟨u', hD', hu'hd⟩⟩⟩
      have hu'ts : u'.ts ≤ 2 := by
        rw [u'.ts_eq_hd_add_one]; rw [t'.ts_eq_hd_add_one] at ht'; omega
      rcases hD' with rfl | ⟨hln, hler⟩
      · exact ⟨⟨u', hu'ts⟩⟩
      · have hD'_eq : D'.lits = {l.neg} := by
          ext y; simp only [Finset.mem_singleton]
          by_cases hy : y = l.neg
          · subst hy; exact ⟨fun _ => rfl, fun _ => hln⟩
          · constructor
            · intro hyD
              have hy' : y ∈ D'.lits.erase l.neg := Finset.mem_erase.mpr ⟨hy, hyD⟩
              rw [hler] at hy'; exact (Finset.notMem_empty y hy').elim
            · intro h'; exact (hy h').elim
        have hres : IsResolvent D' (unitClause l) emptyClause := by
          refine ⟨l.neg, ?_, ?_⟩
          · ext y
            simp only [hD'_eq, unitClause, Finset.mem_filter, Finset.mem_singleton]
            constructor
            · exact And.left
            · rintro rfl; exact ⟨rfl, by simp⟩
          · ext y; simp [hD'_eq, unitClause, emptyClause]
        refine ⟨⟨.resolve hres u' (.axiomLeaf hunit), ?_⟩⟩
        by_cases h1 : u'.ts = 1
        · simp [ResTree.ts, h1]
        · simp [ResTree.ts, h1]; omega

lemma hasWhdLe_zero_iff_emptyClause_mem {V : Type*} [DecidableEq V] (F : ClauseSet V) :
    HasWhdLe F 0 ↔ emptyClause ∈ F := by
  constructor
  · rintro ⟨⟨t, ht⟩⟩
    have hcard0 : ∀ {C : Clause V} (u : ResTree F C), u.whd = 0 → C = emptyClause → emptyClause ∈ F := by
      intro C u
      induction u with
      | axiomLeaf hC => intro _ rfl; exact hC
      | @resolve C₁ C₂ R hR u₁ u₂ iu₁ iu₂ =>
        intro hw _
        simp only [ResTree.whd, Nat.max_eq_zero_iff] at hw
        rcases hw with ⟨⟨hw₁, hw₂⟩, hmin⟩
        by_cases h1 : C₁.lits.card = 0
        · exact iu₁ hw₁ (Clause.ext (Finset.card_eq_zero.mp h1))
        · exact iu₂ hw₂ (Clause.ext (Finset.card_eq_zero.mp (by omega)))
    exact hcard0 t (Nat.le_zero.mp ht) rfl
  · intro h; exact ⟨⟨.axiomLeaf h, by simp [ResTree.whd]⟩⟩

/-! ### Exact Measure Functions on `USAT` (`whd`, `hd`, `ts`, `rs`, `ss`) and §2.3 Extension to `CLS` -/

section Measures
open scoped Classical

lemma exists_hasWhdLe_of_isUnsat {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    ∃ k, HasWhdLe F k := by
  rcases exists_resTree_of_isUnsat hF with ⟨⟨t, _⟩⟩
  exact ⟨t.whd, ⟨⟨t, le_rfl⟩⟩⟩

lemma exists_hasHdLe_of_isUnsat {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    ∃ k, HasHdLe F k :=
  ⟨F.vars.card, exists_resTree_of_isUnsat hF⟩

lemma exists_hasTsLe_of_isUnsat {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    ∃ k, HasTsLe F k := by
  rcases exists_resTree_of_isUnsat hF with ⟨⟨t, ht⟩⟩
  exact ⟨t.ts, ⟨⟨t, le_rfl⟩⟩⟩

lemma exists_hasResSpaceLe_of_isUnsat {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    ∃ k, HasResSpaceLe F k := by
  rcases exists_hasTsLe_of_isUnsat hF with ⟨k, hk⟩
  exact ⟨k, hasTsLe_imp_hasResSpaceLe hk⟩

lemma exists_hasSemSpaceLe_of_isUnsat {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    ∃ k, HasSemSpaceLe F k := by
  rcases exists_hasResSpaceLe_of_isUnsat hF with ⟨k, hk⟩
  exact ⟨k, hasResSpaceLe_imp_hasSemSpaceLe hk⟩

/-- Exact asymmetric width `whd(F)` for `F ∈ USAT` (`0` outside `USAT`). -/
noncomputable def whd {V : Type*} [DecidableEq V] (F : ClauseSet V) : ℕ :=
  if h : IsUnsat F then Nat.find (exists_hasWhdLe_of_isUnsat h) else 0

/-- Exact Strahler hardness `hd(F)` for `F ∈ USAT`. -/
noncomputable def hd {V : Type*} [DecidableEq V] (F : ClauseSet V) : ℕ :=
  if h : IsUnsat F then Nat.find (exists_hasHdLe_of_isUnsat h) else 0

/-- Exact tree-resolution space `ts(F) = hd(F) + 1` for `F ∈ USAT`. -/
noncomputable def ts {V : Type*} [DecidableEq V] (F : ClauseSet V) : ℕ :=
  if h : IsUnsat F then Nat.find (exists_hasTsLe_of_isUnsat h) else 0

/-- Exact resolution space `rs(F)` for `F ∈ USAT`. -/
noncomputable def rs {V : Type*} [DecidableEq V] (F : ClauseSet V) : ℕ :=
  if h : IsUnsat F then Nat.find (exists_hasResSpaceLe_of_isUnsat h) else 0

/-- Exact semantic space `ss(F)` for `F ∈ USAT`. -/
noncomputable def ss {V : Type*} [DecidableEq V] (F : ClauseSet V) : ℕ :=
  if h : IsUnsat F then Nat.find (exists_hasSemSpaceLe_of_isUnsat h) else 0

lemma whd_le_iff {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) {k : ℕ} :
    whd F ≤ k ↔ HasWhdLe F k := by
  simp only [whd, hF, ↓reduceDIte]
  constructor
  · intro hle
    rcases Nat.find_spec (exists_hasWhdLe_of_isUnsat hF) with ⟨⟨t, ht⟩⟩
    exact ⟨⟨t, le_trans ht hle⟩⟩
  · exact Nat.find_le

lemma hd_le_iff {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) {k : ℕ} :
    hd F ≤ k ↔ HasHdLe F k := by
  simp only [hd, hF, ↓reduceDIte]
  constructor
  · intro hle
    rcases Nat.find_spec (exists_hasHdLe_of_isUnsat hF) with ⟨⟨t, ht⟩⟩
    exact ⟨⟨t, le_trans ht hle⟩⟩
  · exact Nat.find_le

lemma ts_le_iff {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) {k : ℕ} :
    ts F ≤ k ↔ HasTsLe F k := by
  simp only [ts, hF, ↓reduceDIte]
  constructor
  · intro hle
    rcases Nat.find_spec (exists_hasTsLe_of_isUnsat hF) with ⟨⟨t, ht⟩⟩
    exact ⟨⟨t, le_trans ht hle⟩⟩
  · exact Nat.find_le

lemma rs_le_iff {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) {k : ℕ} :
    rs F ≤ k ↔ HasResSpaceLe F k := by
  simp only [rs, hF, ↓reduceDIte]
  constructor
  · intro hle
    rcases Nat.find_spec (exists_hasResSpaceLe_of_isUnsat hF) with ⟨seq, h1, h2, h3, h4⟩
    exact ⟨seq, h1, h2, fun S hS => le_trans (h3 S hS) hle, h4⟩
  · exact Nat.find_le

lemma ss_le_iff {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) {k : ℕ} :
    ss F ≤ k ↔ HasSemSpaceLe F k := by
  simp only [ss, hF, ↓reduceDIte]
  constructor
  · intro hle
    rcases Nat.find_spec (exists_hasSemSpaceLe_of_isUnsat hF) with ⟨seq, h1, h2, h3, h4⟩
    exact ⟨seq, h1, h2, fun S hS => le_trans (h3 S hS) hle, h4⟩
  · exact Nat.find_le

lemma ts_eq_hd_add_one {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    ts F = hd F + 1 := by
  apply le_antisymm
  · rw [ts_le_iff hF, hasTsLe_iff_hasHdLe, ← hd_le_iff hF]
  · have hpos : 1 ≤ ts F := by
      by_contra h0
      have htz : ts F = 0 := by omega
      exact not_hasTsLe_zero F ((ts_le_iff hF).mp (le_of_eq htz))
    have hhd : hd F ≤ ts F - 1 := by
      rw [hd_le_iff hF, ← hasTsLe_iff_hasHdLe]
      have : ts F - 1 + 1 = ts F := by omega
      rw [this, ← ts_le_iff hF]
    omega

lemma ss_le_rs {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    ss F ≤ rs F :=
  (ss_le_iff hF).mpr (hasResSpaceLe_imp_hasSemSpaceLe ((rs_le_iff hF).mp le_rfl))

lemma rs_le_ts {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    rs F ≤ ts F :=
  (rs_le_iff hF).mpr (hasTsLe_imp_hasResSpaceLe ((ts_le_iff hF).mp le_rfl))

lemma ss_pos {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) : 1 ≤ ss F := by
  by_contra h0
  exact not_hasSemSpaceLe_zero F ((ss_le_iff hF).mp (by omega))

/-- §2.3 Extension (`sec:extmeasures`, `2013_PHP_arxiv2.tex` L1973–1978) of a measure `h₀` on `USAT`
(with minimum value `minVal` attained on `{⊥}`) to EVERY clause-set `F ∈ CLS`:
- `extMeasure h₀ minVal ∅ := minVal`,
- for `F ≠ ∅`, `extMeasure h₀ minVal F := sSup { h₀ (applyPartial φ F) | φ : PartialAssign V, φ.vars ⊆ F.vars ∧ IsUnsat (applyPartial φ F) }`
(note restricting `φ.vars ⊆ F.vars` yields the exact same finite set of clause-sets `φ * F`,
guaranteeing the supremum is a true finite maximum!). -/
noncomputable def extMeasure {V : Type*} [DecidableEq V] (h₀ : ClauseSet V → ℕ) (minVal : ℕ)
    (F : ClauseSet V) : ℕ :=
  if F = ∅ then minVal
  else sSup { m : ℕ | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧ IsUnsat (applyPartial φ F) ∧
      m = h₀ (applyPartial φ F) }

/-- Finiteness of `{ applyPartial φ F | φ.vars ⊆ F.vars }`, ensuring `extMeasure` is a true finite maximum. -/
private lemma finite_extMeasure_set {V : Type*} [DecidableEq V] (h₀ : ClauseSet V → ℕ)
    (F : ClauseSet V) :
    { m : ℕ | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧ IsUnsat (applyPartial φ F) ∧
      m = h₀ (applyPartial φ F) }.Finite := by
  let allLits : Finset (Lit V) := F.vars.biUnion (fun v => {⟨v, true⟩, ⟨v, false⟩})
  have hsub : { m : ℕ | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧ IsUnsat (applyPartial φ F) ∧
      m = h₀ (applyPartial φ F) } ⊆
      (allLits.powerset.image (fun S =>
        if h : ∀ l ∈ S, l.neg ∉ S then h₀ (applyPartial ⟨S, h⟩ F) else 0) : Set ℕ) := by
    rintro m ⟨φ, hφv, _, rfl⟩
    simp only [Finset.mem_coe, Finset.mem_image, Finset.mem_powerset]
    refine ⟨φ.trueLits, ?_, ?_⟩
    · intro l hl
      have hv : l.var ∈ F.vars := hφv (Finset.mem_image.mpr ⟨l, hl, rfl⟩)
      refine Finset.mem_biUnion.mpr ⟨l.var, hv, ?_⟩
      rcases l with ⟨v, p⟩; cases p <;> simp
    · split_ifs with h
      · rfl
      · exact (h φ.consistent).elim
  exact Set.Finite.subset (Finset.finite_toSet _) hsub

/-- Every nonempty clause-set `F ≠ ∅` admits a partial assignment `φ` with `φ.vars ⊆ F.vars` and
`IsUnsat (applyPartial φ F)` (take `φ := φ_C` falsifying any `C ∈ F`!). -/
private lemma nonempty_extMeasure_set {V : Type*} [DecidableEq V] (h₀ : ClauseSet V → ℕ)
    {F : ClauseSet V} (hne : F ≠ ∅) :
    { m : ℕ | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧ IsUnsat (applyPartial φ F) ∧
      m = h₀ (applyPartial φ F) }.Nonempty := by
  rcases Finset.nonempty_iff_ne_empty.mpr hne with ⟨C, hCF⟩
  let φC := PartialAssign.ofClauseNeg C
  have hvars : φC.vars ⊆ F.vars := by
    intro v hv
    rcases Finset.mem_image.mp hv with ⟨x, hx, rfl⟩
    rcases Finset.mem_image.mp hx with ⟨l, hlC, rfl⟩
    exact Finset.mem_biUnion.mpr ⟨C, hCF, Finset.mem_image.mpr ⟨l, hlC, rfl⟩⟩
  have hunsat : IsUnsat (applyPartial φC F) := by
    apply isUnsat_of_emptyClause_mem
    rw [emptyClause_mem_applyPartial_iff]
    exact ⟨C, hCF, fun l hlC => Finset.mem_image.mpr ⟨l, hlC, rfl⟩⟩
  exact ⟨h₀ (applyPartial φC F), φC, hvars, hunsat, rfl⟩

lemma extMeasure_mono {V : Type*} [DecidableEq V] {h₁ h₂ : ClauseSet V → ℕ} {m₁ m₂ : ℕ}
    (hm : m₁ ≤ m₂) (hpt : ∀ G : ClauseSet V, IsUnsat G → h₁ G ≤ h₂ G) (F : ClauseSet V) :
    extMeasure h₁ m₁ F ≤ extMeasure h₂ m₂ F := by
  unfold extMeasure
  split_ifs with hF
  · exact hm
  · apply csSup_le (nonempty_extMeasure_set h₁ hF)
    rintro m ⟨φ, hφv, hunsat, rfl⟩
    have hmem : h₂ (applyPartial φ F) ∈ { m | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧
        IsUnsat (applyPartial φ F) ∧ m = h₂ (applyPartial φ F) } :=
      ⟨φ, hφv, hunsat, rfl⟩
    exact le_trans (hpt _ hunsat) (le_csSup (finite_extMeasure_set h₂ F).bddAbove hmem)

lemma extMeasure_add_const {V : Type*} [DecidableEq V] (h₀ : ClauseSet V → ℕ) (m₀ c : ℕ)
    (F : ClauseSet V) :
    extMeasure (fun G => h₀ G + c) (m₀ + c) F = extMeasure h₀ m₀ F + c := by
  unfold extMeasure
  split_ifs with hF
  · rfl
  · apply le_antisymm
    · apply csSup_le (nonempty_extMeasure_set (fun G => h₀ G + c) hF)
      rintro m ⟨φ, hφv, hunsat, rfl⟩
      have hmem : h₀ (applyPartial φ F) ∈ { m | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧
          IsUnsat (applyPartial φ F) ∧ m = h₀ (applyPartial φ F) } :=
        ⟨φ, hφv, hunsat, rfl⟩
      exact Nat.add_le_add_right (le_csSup (finite_extMeasure_set h₀ F).bddAbove hmem) c
    · have hne := nonempty_extMeasure_set h₀ hF
      have hbdd := (finite_extMeasure_set (fun G => h₀ G + c) F).bddAbove
      -- Use that sSup of a finite nonempty set of ℕ is attained!
      have hatt : sSup { m | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧
          IsUnsat (applyPartial φ F) ∧ m = h₀ (applyPartial φ F) } ∈
          { m | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧
          IsUnsat (applyPartial φ F) ∧ m = h₀ (applyPartial φ F) } :=
        Nat.sSup_mem hne (finite_extMeasure_set h₀ F).bddAbove
      rcases hatt with ⟨φ, hφv, hunsat, hEq⟩
      rw [hEq]
      exact le_csSup hbdd ⟨φ, hφv, hunsat, rfl⟩

noncomputable def extWhd {V : Type*} [DecidableEq V] : ClauseSet V → ℕ := extMeasure whd 0
noncomputable def extHd {V : Type*} [DecidableEq V] : ClauseSet V → ℕ := extMeasure hd 0
noncomputable def extTs {V : Type*} [DecidableEq V] : ClauseSet V → ℕ := extMeasure ts 1
noncomputable def extRs {V : Type*} [DecidableEq V] : ClauseSet V → ℕ := extMeasure rs 1
noncomputable def extSs {V : Type*} [DecidableEq V] : ClauseSet V → ℕ := extMeasure ss 1

end Measures

end CoreDefinitions

/-! ## Section 2: Theorem 1 — Sharp Asymmetric-Width Lower Bound (`con:improvesslb` & `que:conssemsp`) -/

section Theorem1
open scoped Classical

/-- **Definition 3.1 (`2013_PHP_arxiv2.tex` §5.4 Remark 1, L2651–2660):**
`k`-consistency of a set `𝒫` of partial assignments for `F`. -/
def IsKConsistent {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ)
    (P : Set (PartialAssign V)) : Prop :=
  (∀ φ ∈ P, φ.vars ⊆ F.vars) ∧
  P.Nonempty ∧
  (∀ φ ∈ P, ∀ ψ : PartialAssign V, ψ.le φ → ψ ∈ P) ∧
  (∀ φ ∈ P, emptyClause ∉ applyPartial φ F) ∧
  (∀ φ ∈ P, ∀ v ∈ F.vars, ∀ (hvφ : v ∉ φ.vars),
    (∃ b : Bool, φ.extendLit ⟨v, b⟩ hvφ ∈ P) ∨
    (∀ ψ : PartialAssign V, ∀ (hψφ : ψ.le φ), ψ.trueLits.card < k →
      ∀ b : Bool, ψ.extendLit ⟨v, b⟩ (fun hv => by
        rcases Finset.mem_image.mp hv with ⟨l, hl, hlv⟩
        exact hvφ (Finset.mem_image.mpr ⟨l, hψφ hl, hlv⟩)) ∈ P))

/-- Stronger `def:kconsis` (`L2647`) formulation (requires branch (ii) unconditionally for every `φ ∈ P`). -/
def IsKConsistentL2647 {V : Type*} [DecidableEq V] (F : ClauseSet V) (k : ℕ)
    (P : Set (PartialAssign V)) : Prop :=
  (∀ φ ∈ P, φ.vars ⊆ F.vars) ∧
  P.Nonempty ∧
  (∀ φ ∈ P, emptyClause ∉ applyPartial φ F) ∧
  (∀ φ ∈ P, ∀ v ∈ F.vars, ∀ (hvφ : v ∉ φ.vars),
    ∀ ψ : PartialAssign V, ∀ (hψφ : ψ.le φ), ψ.trueLits.card < k →
      ∀ b : Bool, ψ.extendLit ⟨v, b⟩ (fun hv => by
        rcases Finset.mem_image.mp hv with ⟨l, hl, hlv⟩
        exact hvφ (Finset.mem_image.mpr ⟨l, hψφ hl, hlv⟩)) ∈ P)

/-- Every `L2647` `k`-consistent set has downward closure satisfying Definition 3.1 (`IsKConsistent`). -/
lemma isKConsistent_downwardClosure_of_L2647 {V : Type*} [DecidableEq V] {F : ClauseSet V} {k : ℕ}
    {P : Set (PartialAssign V)} (hP : IsKConsistentL2647 F k P) :
    IsKConsistent F k { ψ | ∃ φ ∈ P, ψ.le φ } := by
  rcases hP with ⟨hvar, ⟨φ₀, hφ₀⟩, hnf, hext⟩
  refine ⟨?_, ⟨φ₀, φ₀, hφ₀, Finset.Subset.rfl⟩, ?_, ?_, ?_⟩
  · rintro ψ ⟨φ, hφ, hle⟩ v hv
    rcases Finset.mem_image.mp hv with ⟨l, hl, rfl⟩
    exact hvar φ hφ (Finset.mem_image.mpr ⟨l, hle hl, rfl⟩)
  · rintro ψ₁ ⟨φ, hφ, h1⟩ ψ₂ h2
    exact ⟨φ, hφ, Finset.Subset.trans h2 h1⟩
  · rintro ψ ⟨φ, hφ, hle⟩ hemp
    apply hnf φ hφ
    rw [emptyClause_mem_applyPartial_iff] at hemp ⊢
    rcases hemp with ⟨C, hCF, hfals⟩
    exact ⟨C, hCF, fun l hlC => hle (hfals l hlC)⟩
  · rintro ψ ⟨φ, hφ, hle⟩ v hvF hvψ
    by_cases hvφ : v ∈ φ.vars
    · left
      rcases Finset.mem_image.mp hvφ with ⟨l, hlφ, hlv⟩
      refine ⟨l.pos, φ, hφ, ?_⟩
      intro y hy
      simp only [PartialAssign.extendLit, Finset.mem_insert] at hy
      rcases hy with rfl | hyψ
      · cases l with | mk v' p => dsimp only at hlv; subst hlv; exact hlφ
      · exact hle hyψ
    · right
      intro χ hχψ hχcard b
      have hχφ : χ.le φ := Finset.Subset.trans hχψ hle
      exact ⟨χ.extendLit ⟨v, b⟩ _, hext φ hφ v hvF hvφ χ hχφ hχcard b, Finset.Subset.rfl⟩

/-- **Lemma 3.2 (`PROOF.md` §3 — Self-Contained `k`-Consistency from `whd(F) > k`):**
If `F ∈ USAT` and `¬ HasWhdLe F k` (i.e., `whd(F) > k`), then
`𝒫₀ := { φ | φ.vars ⊆ F.vars ∧ ∀ C, DerivesWhd F k C → ¬ φ.falsifiesClause C }`
is a `k`-consistent set of partial assignments for `F`. -/
theorem lemma32_kConsistent_of_whd_gt {V : Type*} [DecidableEq V] {F : ClauseSet V} {k : ℕ}
    (hgt : ¬ HasWhdLe F k) :
    IsKConsistent F k { φ | φ.vars ⊆ F.vars ∧ ∀ C : Clause V, DerivesWhd F k C → ¬ φ.falsifiesClause C } := by
  let P0 : Set (PartialAssign V) :=
    { φ | φ.vars ⊆ F.vars ∧ ∀ C : Clause V, DerivesWhd F k C → ¬ φ.falsifiesClause C }
  refine ⟨fun _ h => h.1, ?_, ?_, ?_, ?_⟩
  · -- (a) emptyPartial ∈ P0
    refine ⟨emptyPartial, by simp [PartialAssign.vars, emptyPartial], fun C hC hfals => ?_⟩
    have hCemp : C = emptyClause := by
      ext l; simp only [emptyClause, Finset.notMem_empty, iff_false]
      intro hl; exact Finset.notMem_empty l.neg (hfals l hl)
    exact hgt (show DerivesWhd F k emptyClause from hCemp ▸ hC)
  · -- (b) downward closed
    intro φ ⟨hvar, hnf⟩ ψ hle
    refine ⟨fun v hv => hvar (by
      rcases Finset.mem_image.mp hv with ⟨l, hl, rfl⟩
      exact Finset.mem_image.mpr ⟨l, hle hl, rfl⟩),
      fun C hC hfals => hnf C hC (fun l hl => hle (hfals l hl))⟩
  · -- (c) emptyClause ∉ applyPartial φ F
    intro φ ⟨_, hnf⟩ hemp
    rw [emptyClause_mem_applyPartial_iff] at hemp
    rcases hemp with ⟨C, hCF, hfals⟩
    exact hnf C ⟨⟨.axiomLeaf hCF, by simp [ResTree.whd]⟩⟩ hfals
  · -- (d) extension property
    intro φ ⟨hvar, hnf⟩ v hvF hvφ
    by_cases h1 : ∃ b : Bool, φ.extendLit ⟨v, b⟩ hvφ ∈ P0
    · exact Or.inl h1
    · right
      push Not at h1
      -- Extract C_0 (falsified by φ ∪ {v ↦ 0}) and C_1 (falsified by φ ∪ {v ↦ 1}) in F^(k)
      have hex_C : ∀ b : Bool, ∃ C : Clause V, DerivesWhd F k C ∧
          (φ.extendLit ⟨v, b⟩ hvφ).falsifiesClause C := by
        intro b
        have hnot := h1 b
        have hvb : (φ.extendLit ⟨v, b⟩ hvφ).vars ⊆ F.vars := by
          intro w hw
          rcases Finset.mem_image.mp hw with ⟨l, hl, rfl⟩
          simp only [PartialAssign.extendLit, Finset.mem_insert] at hl
          rcases hl with rfl | hlφ
          · exact hvF
          · exact hvar (Finset.mem_image.mpr ⟨l, hlφ, rfl⟩)
        simp only [P0, Set.mem_ofPred_eq, hvb, true_and, not_forall, not_not] at hnot
        rcases hnot with ⟨C, h1, h2⟩
        exact ⟨C, h1, h2⟩
      choose C_of hC_der hC_fals using hex_C
      intro ψ hψφ hψcard b
      by_contra hnot
      have hψv : v ∉ ψ.vars := fun hv => by
        rcases Finset.mem_image.mp hv with ⟨l, hl, hlv⟩
        exact hvφ (Finset.mem_image.mpr ⟨l, hψφ hl, hlv⟩)
      have hψb_vars : (ψ.extendLit ⟨v, b⟩ hψv).vars ⊆ F.vars := by
        intro w hw
        rcases Finset.mem_image.mp hw with ⟨l, hl, rfl⟩
        simp only [PartialAssign.extendLit, Finset.mem_insert] at hl
        rcases hl with rfl | hlψ
        · exact hvF
        · exact hvar (Finset.mem_image.mpr ⟨l, hψφ hlψ, rfl⟩)
      simp only [Set.mem_ofPred_eq, hψb_vars, true_and, not_forall, not_not] at hnot
      rcases hnot with ⟨E, hEder, hEfals⟩
      -- Show ⟨v, !b⟩ ∈ E.lits and every other literal of E is falsified by ψ, so |E| ≤ 1 + |ψ| ≤ k
      let lv : Lit V := ⟨v, !b⟩
      have hlv_mem : lv ∈ E.lits := by
        by_contra hno
        apply hnf E hEder
        intro y hyE
        have hyf := hEfals y hyE
        simp only [PartialAssign.extendLit, Finset.mem_insert] at hyf
        rcases hyf with hyeq | hyψ
        · have : y = lv := by
            have h1 := congrArg Lit.neg hyeq
            simp only [Lit.neg_neg] at h1
            exact h1
          exact (hno (this ▸ hyE)).elim
        · exact hψφ hyψ
      have hE_other_ψ : ∀ y ∈ E.lits.erase lv, y.neg ∈ ψ.trueLits := by
        intro y hy
        rcases Finset.mem_erase.mp hy with ⟨hyn, hyE⟩
        have hyf := hEfals y hyE
        simp only [PartialAssign.extendLit, Finset.mem_insert] at hyf
        rcases hyf with hyeq | hyψ
        · exfalso; apply hyn
          have h1 := congrArg Lit.neg hyeq
          simp only [Lit.neg_neg] at h1
          exact h1
        · exact hyψ
      have hE_card : E.lits.card ≤ k := by
        have hsub_vars : (E.lits.erase lv).image Lit.var ⊆ ψ.vars := by
          intro w hw
          rcases Finset.mem_image.mp hw with ⟨y, hy, rfl⟩
          exact Finset.mem_image.mpr ⟨y.neg, hE_other_ψ y hy, rfl⟩
        have hinj : Set.InjOn Lit.var (E.lits.erase lv : Set (Lit V)) :=
          fun l₁ h₁ l₂ h₂ hv => E.eq_of_mem_of_var_eq (Finset.mem_of_mem_erase h₁)
            (Finset.mem_of_mem_erase h₂) hv
        have h1 : (E.lits.erase lv).card ≤ ψ.trueLits.card := by
          rw [ψ.card_eq_vars_card, ← Finset.card_image_of_injOn hinj]
          exact Finset.card_le_card hsub_vars
        have h2 := Finset.card_erase_of_mem hlv_mem
        omega
      -- Now resolve E with C_of (!b) on lv = ⟨v, !b⟩!
      let C' := C_of (!b)
      have hC'_der : DerivesWhd F k C' := hC_der (!b)
      have hC'_fals : (φ.extendLit ⟨v, !b⟩ hvφ).falsifiesClause C' := hC_fals (!b)
      have hlv_neg_mem : lv.neg ∈ C'.lits := by
        by_contra hno
        apply hnf C' hC'_der
        intro y hyC
        have hyf := hC'_fals y hyC
        simp only [PartialAssign.extendLit, Finset.mem_insert] at hyf
        rcases hyf with hyeq | hyφ
        · have : y = lv.neg := by
            have h1 := congrArg Lit.neg hyeq
            simp only [Lit.neg_neg] at h1
            exact h1
          exact (hno (this ▸ hyC)).elim
        · exact hyφ
      have hC'_other_φ : ∀ y ∈ C'.lits.erase lv.neg, y.neg ∈ φ.trueLits := by
        intro y hy
        rcases Finset.mem_erase.mp hy with ⟨hyn, hyC⟩
        have hyf := hC'_fals y hyC
        simp only [PartialAssign.extendLit, Finset.mem_insert] at hyf
        rcases hyf with hyeq | hyφ
        · exfalso; apply hyn
          have h1 := congrArg Lit.neg hyeq
          simp only [Lit.neg_neg] at h1
          exact h1
        · exact hyφ
      have hpiv : E.lits.filter (fun y => y.neg ∈ C'.lits) = {lv} := by
        ext y; simp only [Finset.mem_filter, Finset.mem_singleton]
        constructor
        · rintro ⟨hyE, hnyC⟩
          by_contra hyn
          have h1 : y.neg ∈ φ.trueLits := hψφ (hE_other_ψ y (Finset.mem_erase.mpr ⟨hyn, hyE⟩))
          have hny_ne : y.neg ≠ lv.neg := fun h => hyn (Lit.neg_inj h)
          have h2 : y ∈ φ.trueLits := by
            simpa using hC'_other_φ y.neg (Finset.mem_erase.mpr ⟨hny_ne, hnyC⟩)
          exact φ.consistent y h2 h1
        · rintro rfl; exact ⟨hlv_mem, hlv_neg_mem⟩
      let R := mkResolvent E C' lv hpiv
      rcases hEder with ⟨⟨tE, htE⟩⟩
      rcases hC'_der with ⟨⟨tC', htC'⟩⟩
      have hRder : DerivesWhd F k R := by
        refine ⟨⟨.resolve (isResolvent_mkResolvent hpiv) tE tC', ?_⟩⟩
        simp only [ResTree.whd, max_le_iff]
        exact ⟨⟨htE, htC'⟩, le_trans (min_le_left _ _) hE_card⟩
      have hRfals : φ.falsifiesClause R := by
        intro y hyR
        simp only [R, mkResolvent, Finset.mem_union] at hyR
        rcases hyR with hyE | hyC
        · exact hψφ (hE_other_ψ y hyE)
        · exact hC'_other_φ y hyC
      exact hnf R hRder hRfals

/-- Normalization of a complete semantic `s`-sequence (`PROOF.md` §3, L85–95):
produces a sequence `seq` with `head? = some ∅`, all strict prefixes `SAT`, final state `USAT`,
every state of size `≤ s`, no no-op steps, and no two consecutive inference steps. -/
private lemma normalize_semSeq {V : Type*} [DecidableEq V] {F : ClauseSet V} {s : ℕ}
    (hsem : HasSemSpaceLe F s) :
    ∃ seq : List (ClauseSet V),
      seq.length ≥ 2 ∧
      seq.head? = some ∅ ∧
      (∀ i (hi : i < seq.length), (seq[i]'hi).card ≤ s) ∧
      (∀ i (hi : i + 1 < seq.length), IsSat (seq[i]' (by omega))) ∧
      (∀ (hlast : 0 < seq.length), IsUnsat (seq[seq.length - 1]' (by omega))) ∧
      (∀ i (hi : i + 1 < seq.length),
        (Entails (seq[i]' (by omega)) (seq[i + 1]'hi) ∧ seq[i]' (by omega) ≠ seq[i + 1]'hi) ∨
        (∃ C ∈ F, C ∉ seq[i]' (by omega) ∧ seq[i + 1]'hi = insert C (seq[i]' (by omega)))) ∧
      (∀ i (hi : i + 2 < seq.length),
        (∃ C ∈ F, C ∉ seq[i]' (by omega) ∧ seq[i + 1]' (by omega) = insert C (seq[i]' (by omega))) ∨
        (∃ C ∈ F, C ∉ seq[i + 1]' (by omega) ∧ seq[i + 2]'hi = insert C (seq[i + 1]' (by omega)))) := by
  -- Prove by strong induction on seq.length!
  suffices ∀ n : ℕ, ∀ seq : List (ClauseSet V), seq.length ≤ n → IsCompleteSemSeq F s seq →
      ∃ seq' : List (ClauseSet V),
        seq'.length ≥ 2 ∧
        seq'.head? = some ∅ ∧
        (∀ i (hi : i < seq'.length), (seq'[i]'hi).card ≤ s) ∧
        (∀ i (hi : i + 1 < seq'.length), IsSat (seq'[i]' (by omega))) ∧
        (∀ (hlast : 0 < seq'.length), IsUnsat (seq'[seq'.length - 1]' (by omega))) ∧
        (∀ i (hi : i + 1 < seq'.length),
          (Entails (seq'[i]' (by omega)) (seq'[i + 1]'hi) ∧ seq'[i]' (by omega) ≠ seq'[i + 1]'hi) ∨
          (∃ C ∈ F, C ∉ seq'[i]' (by omega) ∧ seq'[i + 1]'hi = insert C (seq'[i]' (by omega)))) ∧
        (∀ i (hi : i + 2 < seq'.length),
          (∃ C ∈ F, C ∉ seq'[i]' (by omega) ∧ seq'[i + 1]' (by omega) = insert C (seq'[i]' (by omega))) ∨
          (∃ C ∈ F, C ∉ seq'[i + 1]' (by omega) ∧ seq'[i + 2]'hi = insert C (seq'[i + 1]' (by omega)))) by
    rcases hsem with ⟨seq, hseq⟩
    exact this seq.length seq le_rfl hseq
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro seq hlen ⟨hhead, ⟨Mend, hlast, hunsat⟩, hcard, hchain⟩
    have hpos : 0 < seq.length := by cases seq <;> simp at hhead ⊢
    have hge2 : 2 ≤ seq.length := by
      by_contra hlt
      have h1 : seq.length = 1 := by omega
      rcases List.length_eq_one_iff.mp h1 with ⟨M₀, rfl⟩
      simp only [List.head?_cons, Option.some.injEq] at hhead
      simp only [List.getLast?_singleton, Option.some.injEq] at hlast
      subst hhead; subst hlast
      exact hunsat isSat_empty
    -- Helper: IsChain in indexed form
    have hstep_idx : ∀ i (hi : i + 1 < seq.length), SemStep F (seq[i]' (by omega)) (seq[i + 1]'hi) :=
      fun i hi => List.isChain_iff_getElem.mp hchain i hi
    -- 1. If some prefix element i < seq.length - 1 is already UNSAT, truncate to seq.take (i + 1)
    by_cases hearly : ∃ i, ∃ hi : i + 1 < seq.length, IsUnsat (seq[i]' (by omega))
    · rcases hearly with ⟨i, hi, hiu⟩
      let seq₁ := seq.take (i + 1)
      have hlen₁ : seq₁.length = i + 1 := List.length_take_of_le (by omega)
      have hlt₁ : seq₁.length < n := by omega
      have hcomp₁ : IsCompleteSemSeq F s seq₁ := by
        refine ⟨?_, ⟨seq[i]' (by omega), ?_, hiu⟩, ?_, ?_⟩
        · cases seq with | nil => simp at hhead | cons a r => simpa [seq₁] using hhead
        · rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))]
          congr 1
          rw [List.getLast_eq_getElem]
          simp [seq₁, hlen₁]
        · intro M hM; exact hcard M (List.mem_of_mem_take hM)
        · exact hchain.take (i + 1)
      exact ih seq₁.length hlt₁ seq₁ le_rfl hcomp₁
    push Not at hearly
    -- 2. If some step is a no-op seq[i] = seq[i+1], erase index i+1
    by_cases hnoop : ∃ i, ∃ hi : i + 1 < seq.length, seq[i]' (by omega) = seq[i + 1]'hi
    · rcases hnoop with ⟨i, hi, hEq⟩
      let seq₁ := seq.eraseIdx (i + 1)
      have hlen₁ : seq₁.length = seq.length - 1 := List.length_eraseIdx_of_lt hi
      have hlt₁ : seq₁.length < n := by omega
      have hcomp₁ : IsCompleteSemSeq F s seq₁ := by
        refine ⟨?_, ⟨Mend, ?_, hunsat⟩, ?_, ?_⟩
        · cases seq with | nil => simp at hhead | cons a r => simpa [seq₁] using hhead
        · rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))]
          rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
          simp only [Option.some.injEq] at hlast ⊢
          rw [List.getLast_eq_getElem] at hlast ⊢
          by_cases hlast_eq : i + 1 = seq.length - 1
          · have hlt_idx : seq₁.length - 1 < i + 1 := by omega
            have : seq₁[seq₁.length - 1]'(by omega) = seq[i]'(by omega) := by
              dsimp only [seq₁]
              rw [getElem_eraseIdx_lt seq (i + 1) _ _ hlt_idx]
              congr 1; omega
            rw [this, hEq]; convert hlast using 2
          · have hge_idx : i + 1 ≤ seq₁.length - 1 := by omega
            have : seq₁[seq₁.length - 1]'(by omega) = seq[seq.length - 1]'(by omega) := by
              dsimp only [seq₁]
              rw [getElem_eraseIdx_ge seq (i + 1) _ _ hge_idx]
              congr 1; omega
            rw [this]; exact hlast
        · intro M hM; exact hcard M (List.mem_of_mem_eraseIdx hM)
        · rw [List.isChain_iff_getElem]
          intro j hj
          by_cases hji : j < i
          · dsimp only [seq₁]
            rw [getElem_eraseIdx_lt seq (i + 1) j _ (by omega),
                getElem_eraseIdx_lt seq (i + 1) (j + 1) _ (by omega)]
            exact hstep_idx j (by omega)
          · by_cases hjeq : j = i
            · subst j
              dsimp only [seq₁]
              rw [getElem_eraseIdx_lt seq (i + 1) i _ (by omega),
                  getElem_eraseIdx_ge seq (i + 1) (i + 1) _ (by omega)]
              rw [hEq]
              exact hstep_idx (i + 1) (by omega)
            · dsimp only [seq₁]
              rw [getElem_eraseIdx_ge seq (i + 1) j _ (by omega),
                  getElem_eraseIdx_ge seq (i + 1) (j + 1) _ (by omega)]
              exact hstep_idx (j + 1) (by omega)
      exact ih seq₁.length hlt₁ seq₁ le_rfl hcomp₁
    push Not at hnoop
    -- 3. If two consecutive steps are both inferences (not strict downloads), merge by erasing index i+1!
    by_cases hconsec : ∃ i, ∃ hi : i + 2 < seq.length,
        Entails (seq[i]' (by omega)) (seq[i + 1]' (by omega)) ∧
        Entails (seq[i + 1]' (by omega)) (seq[i + 2]'hi)
    · rcases hconsec with ⟨i, hi, hent₁, hent₂⟩
      let seq₁ := seq.eraseIdx (i + 1)
      have hlen₁ : seq₁.length = seq.length - 1 := List.length_eraseIdx_of_lt (by omega)
      have hlt₁ : seq₁.length < n := by omega
      have hcomp₁ : IsCompleteSemSeq F s seq₁ := by
        refine ⟨?_, ⟨Mend, ?_, hunsat⟩, ?_, ?_⟩
        · cases seq with | nil => simp at hhead | cons a r => simpa [seq₁] using hhead
        · rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))]
          rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
          simp only [Option.some.injEq] at hlast ⊢
          rw [List.getLast_eq_getElem] at hlast ⊢
          have hge_idx : i + 1 ≤ seq₁.length - 1 := by omega
          have : seq₁[seq₁.length - 1]'(by omega) = seq[seq.length - 1]'(by omega) := by
            dsimp only [seq₁]
            rw [getElem_eraseIdx_ge seq (i + 1) _ _ hge_idx]
            congr 1; omega
          rw [this]; exact hlast
        · intro M hM; exact hcard M (List.mem_of_mem_eraseIdx hM)
        · rw [List.isChain_iff_getElem]
          intro j hj
          by_cases hji : j < i
          · dsimp only [seq₁]
            rw [getElem_eraseIdx_lt seq (i + 1) j _ (by omega),
                getElem_eraseIdx_lt seq (i + 1) (j + 1) _ (by omega)]
            exact hstep_idx j (by omega)
          · by_cases hjeq : j = i
            · subst j
              dsimp only [seq₁]
              rw [getElem_eraseIdx_lt seq (i + 1) i _ (by omega),
                  getElem_eraseIdx_ge seq (i + 1) (i + 1) _ (by omega)]
              exact Or.inl (entails_trans hent₁ hent₂)
            · dsimp only [seq₁]
              rw [getElem_eraseIdx_ge seq (i + 1) j _ (by omega),
                  getElem_eraseIdx_ge seq (i + 1) (j + 1) _ (by omega)]
              exact hstep_idx (j + 1) (by omega)
      exact ih seq₁.length hlt₁ seq₁ le_rfl hcomp₁
    push Not at hconsec
    -- Otherwise seq is ALREADY normalized!
    have hstrict : ∀ i (hi : i + 1 < seq.length),
        (Entails (seq[i]' (by omega)) (seq[i + 1]'hi) ∧ seq[i]' (by omega) ≠ seq[i + 1]'hi) ∨
        (∃ C ∈ F, C ∉ seq[i]' (by omega) ∧ seq[i + 1]'hi = insert C (seq[i]' (by omega))) := by
      intro i hi
      rcases hstep_idx i hi with hent | ⟨C, hCF, hEq⟩
      · exact Or.inl ⟨hent, hnoop i hi⟩
      · right
        refine ⟨C, hCF, fun hCin => hnoop i hi ?_, hEq⟩
        rw [hEq, Finset.insert_eq_of_mem hCin]
    refine ⟨seq, hge2, hhead, fun i hi => hcard _ (List.getElem_mem hi),
      fun i hi => Classical.not_not.mp (hearly i hi), ?_, hstrict, ?_⟩
    · intro _
      rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
      simp only [Option.some.injEq] at hlast
      rw [List.getLast_eq_getElem] at hlast
      rwa [hlast]
    · intro i hi
      rcases hstrict i (by omega) with ⟨hent₁, _⟩ | hdl₁
      · rcases hstrict (i + 1) hi with ⟨hent₂, _⟩ | hdl₂
        · exact (hconsec i hi hent₁ hent₂).elim
        · exact Or.inr hdl₂
      · exact Or.inl hdl₁

/-- **Lemma 3.3 (`PROOF.md` §3 — Settling Question `que:conssemsp`):**
If `F` admits a `k`-consistent set `P` of partial assignments (Definition 3.1), then `F` has NO
complete semantic `(k + 1)`-sequence (`¬ HasSemSpaceLe F (k + 1)`). -/
theorem lemma33_no_semSeq_of_kConsistent {V : Type*} [DecidableEq V] {F : ClauseSet V} {k : ℕ}
    {P : Set (PartialAssign V)} (hP : IsKConsistent F k P) :
    ¬ HasSemSpaceLe F (k + 1) := by
  intro hsem
  rcases hP with ⟨hvarP, ⟨φ₀, hφ₀⟩, hdownP, hnfP, hextP⟩
  rcases normalize_semSeq hsem with
    ⟨seq, hge2, hhead, hcard, hsat_pre, hunsat_last, hstrict, hno_consec⟩
  -- Helper: extend any φ ∈ P to a maximal element φMax ∈ P (where branch (ii) holds unconditionally!)
  have hmax_ext : ∀ φ ∈ P, ∃ φMax ∈ P, φ.le φMax ∧
      ∀ v ∈ F.vars, ∀ (hvM : v ∉ φMax.vars),
        ∀ ψ : PartialAssign V, ∀ (hψM : ψ.le φMax), ψ.trueLits.card < k →
          ∀ b : Bool, ψ.extendLit ⟨v, b⟩ (fun hv => by
            rcases Finset.mem_image.mp hv with ⟨l, hl, hlv⟩
            exact hvM (Finset.mem_image.mpr ⟨l, hψM hl, hlv⟩)) ∈ P := by
    intro φ hφ
    rcases exists_maximal_partialAssign hvarP hφ with ⟨φMax, hM, hle, hMmax⟩
    refine ⟨φMax, hM, hle, fun v hvF hvM => ?_⟩
    rcases hextP φMax hM v hvF hvM with ⟨b, hbin⟩ | hii
    · exfalso
      have hsub : φMax.le (φMax.extendLit ⟨v, b⟩ hvM) := Finset.subset_insert _ _
      have heq := hMmax _ hbin hsub
      have hmem : (⟨v, b⟩ : Lit V) ∈ φMax.trueLits := by
        rw [← heq]; exact Finset.mem_insert_self _ _
      exact hvM (Finset.mem_image.mpr ⟨⟨v, b⟩, hmem, rfl⟩)
    · exact hii
  -- Helper: from φMax ∈ P not satisfying C ∈ F, extract literal x* ∈ C with x*.var ∈ F.vars \ φMax.vars
  have hex_free_lit : ∀ φ ∈ P, ∀ C ∈ F, ¬ φ.satClause C →
      ∃ x : Lit V, x ∈ C.lits ∧ x.var ∈ F.vars ∧ x.var ∉ φ.vars := by
    intro φ hφ C hCF hnsat
    have hnfC : ¬ φ.falsifiesClause C := fun hfals =>
      hnfP φ hφ ((emptyClause_mem_applyPartial_iff φ F).mpr ⟨C, hCF, hfals⟩)
    unfold PartialAssign.falsifiesClause at hnfC
    push Not at hnfC
    rcases hnfC with ⟨x, hxC, hnxφ⟩
    refine ⟨x, hxC, Finset.mem_biUnion.mpr ⟨C, hCF, Finset.mem_image.mpr ⟨x, hxC, rfl⟩⟩, fun hv => ?_⟩
    rcases Finset.mem_image.mp hv with ⟨l, hlφ, hlv⟩
    rcases Lit.eq_or_eq_neg_of_var_eq hlv.symm with rfl | hneg
    · exact hnsat ⟨x, hxC, hlφ⟩
    · have : x.neg = l := by simpa using congrArg Lit.neg hneg
      exact hnxφ (this ▸ hlφ)
  -- Helper: shrink φ (satisfying S) to ψ ⊆ φ with ψ.trueLits.card ≤ S.card still satisfying S
  have hshrink : ∀ (φ : PartialAssign V) (S : ClauseSet V), φ.satSet S →
      ∃ ψ : PartialAssign V, ψ.le φ ∧ ψ.trueLits.card ≤ S.card ∧ ψ.satSet S := by
    intro φ S hφS
    have hpick : ∀ D : Clause V, D ∈ S → ∃ l ∈ D.lits, l ∈ φ.trueLits := hφS
    choose witness hwD hwφ using hpick
    let L : Finset (Lit V) := S.attach.image (fun ⟨D, hD⟩ => witness D hD)
    have hLsub : L ⊆ φ.trueLits := by
      intro l hl
      rcases Finset.mem_image.mp hl with ⟨⟨D, hD⟩, _, rfl⟩
      exact hwφ D hD
    refine ⟨φ.restrict L hLsub, hLsub, ?_, ?_⟩
    · calc L.card ≤ S.attach.card := Finset.card_image_le
        _ = S.card := Finset.card_attach
    · intro D hDS
      exact ⟨witness D hDS, hwD D hDS, Finset.mem_image.mpr ⟨⟨D, hDS⟩, Finset.mem_attach _ _, rfl⟩⟩
  -- Strong induction proving Invariant (★): ∀ t < seq.length - 1, |seq[t]| ≤ k → ∃ φ ∈ P, φ.satSet seq[t]
  have hinv : ∀ t (ht : t + 1 < seq.length), (seq[t]' (by omega)).card ≤ k →
      ∃ φ ∈ P, φ.satSet (seq[t]' (by omega)) := by
    intro t
    induction t using Nat.strongRecOn with
    | ind t ih =>
      intro ht htcard
      cases t with
      | zero =>
        have h0 : seq[0]' (by omega) = ∅ := by
          cases seq with | nil => simp at hhead | cons a r => simpa using hhead
        rw [h0]
        exact ⟨emptyPartial, hdownP φ₀ hφ₀ emptyPartial (Finset.empty_subset _),
          fun C hC => (Finset.notMem_empty C hC).elim⟩
      | succ t' =>
        rcases hstrict t' (by omega) with ⟨hent, _⟩ | ⟨C, hCF, hCnot, hEq⟩
        · -- Inference step seq[t'] ⊨ seq[t'+1]
          by_cases hprev_le : (seq[t']' (by omega)).card ≤ k
          · -- Case 2: c(F_{t'}) ≤ k
            rcases ih t' (by omega) (by omega) hprev_le with ⟨φ, hφ, hφsat⟩
            exact ⟨φ, hφ, φ.satSet_of_entails hφsat hent⟩
          · -- Case 3: c(F_{t'}) = k + 1, so previous step t'-1 → t' MUST be a strict axiom download!
            have ht'_pos : 0 < t' := by
              by_contra h0
              have hz : t' = 0 := by omega
              subst hz
              have h0eq : seq[0]' (by omega) = ∅ := by
                cases seq with | nil => simp at hhead | cons a r => simpa using hhead
              rw [h0eq] at hprev_le
              exact hprev_le (Nat.zero_le k)
            let s := t' - 1
            have hs_eq : s + 1 = t' := by omega
            have hdl_prev : ∃ C ∈ F, C ∉ seq[s]' (by omega) ∧
                seq[t']' (by omega) = insert C (seq[s]' (by omega)) := by
              rcases hno_consec s (by omega) with hdl1 | hdl2
              · simpa [hs_eq] using hdl1
              · rcases hdl2 with ⟨C', _, hC'not, hEq'⟩
                exfalso
                have hs2 : s + 2 = t' + 1 := by omega
                have hc_prev : (seq[t']' (by omega)).card + 1 = (seq[t' + 1]' (by omega)).card := by
                  have h' : seq[t' + 1]' (by omega) = insert C' (seq[t']' (by omega)) := by
                    simpa [hs_eq, hs2] using hEq'
                  rw [h', Finset.card_insert_of_notMem (by simpa [hs_eq] using hC'not)]
                omega
            rcases hdl_prev with ⟨C, hCF, hCnot, hEq_t'⟩
            have hs_card : (seq[s]' (by omega)).card ≤ k := by
              have hle := hcard t' (by omega)
              rw [hEq_t', Finset.card_insert_of_notMem hCnot] at hle
              omega
            rcases ih s (by omega) (by omega) hs_card with ⟨φs, hφs, hφs_sat⟩
            rcases hmax_ext φs hφs with ⟨φMax, hφMax, hleMax, hMax_ii⟩
            have hMax_s : φMax.satSet (seq[s]' (by omega)) := fun D hD =>
              let ⟨l, hlD, hlφ⟩ := hφs_sat D hD; ⟨l, hlD, hleMax hlφ⟩
            by_cases hMax_C : φMax.satClause C
            · refine ⟨φMax, hφMax, φMax.satSet_of_entails ?_ hent⟩
              intro D hD; rw [hEq_t', Finset.mem_insert] at hD
              rcases hD with rfl | hDs
              · exact hMax_C
              · exact hMax_s D hDs
            · by_cases hMax_t : φMax.satSet (seq[t' + 1]' (by omega))
              · exact ⟨φMax, hφMax, hMax_t⟩
              · -- Partition seq[t'+1] = U ⊔ S_sat
                let Ft := seq[t' + 1]' (by omega)
                let U := Ft.filter (fun D => ¬ φMax.satClause D)
                let Ssat := Ft.filter (fun D => φMax.satClause D)
                have hUne : U.Nonempty := by
                  unfold PartialAssign.satSet at hMax_t; push Not at hMax_t
                  rcases hMax_t with ⟨D, hDFt, hnsD⟩
                  exact ⟨D, Finset.mem_filter.mpr ⟨hDFt, hnsD⟩⟩
                have hsplit : U.card + Ssat.card = Ft.card := by
                  have hdisj : Disjoint U Ssat := Finset.disjoint_filter.mpr (fun _ _ h1 h2 => h1 h2)
                  have hun : U ∪ Ssat = Ft := by
                    ext D; simp only [U, Ssat, Finset.mem_union, Finset.mem_filter]
                    by_cases h : φMax.satClause D <;> simp [h]
                  rw [← Finset.card_union_of_disjoint hdisj, hun]
                have hSsat_lt : Ssat.card < k := by
                  have hUpos : 1 ≤ U.card := Finset.card_pos.mpr hUne
                  have hFt_le : Ft.card ≤ k := htcard
                  omega
                rcases hex_free_lit φMax hφMax C hCF hMax_C with ⟨xStar, hxStarC, hxStarF, hxStarNot⟩
                -- Crucial Claim: xStar ∈ D.lits for EVERY D ∈ U!
                have hcrucial : ∀ D ∈ U, xStar ∈ D.lits := by
                  intro D hDU
                  rcases Finset.mem_filter.mp hDU with ⟨hDFt, hnsD⟩
                  by_contra hxnot
                  let φ1 := φMax.extendLit xStar hxStarNot
                  have hnsD1 : ¬ φ1.satClause D := by
                    rintro ⟨l, hlD, hlφ1⟩
                    simp only [φ1, PartialAssign.extendLit, Finset.mem_insert] at hlφ1
                    rcases hlφ1 with rfl | hlMax
                    · exact hxnot hlD
                    · exact hnsD ⟨l, hlD, hlMax⟩
                  have hφ1_sat : φ1.satSet (seq[t']' (by omega)) := by
                    intro E hE; rw [hEq_t', Finset.mem_insert] at hE
                    rcases hE with rfl | hEs
                    · exact ⟨xStar, hxStarC, Finset.mem_insert_self _ _⟩
                    · rcases hMax_s E hEs with ⟨l, hlE, hlM⟩
                      exact ⟨l, hlE, Finset.mem_insert_of_mem hlM⟩
                  exact hnsD1 (φ1.satClause_of_entails hφ1_sat
                    (entails_trans hent (entails_of_subset (Finset.singleton_subset_iff.mpr hDFt))))
                -- Shrink φMax on Ssat to ψ with |ψ| ≤ |Ssat| < k, then extend by xStar!
                have hMax_Ssat : φMax.satSet Ssat := fun D hD => (Finset.mem_filter.mp hD).2
                rcases hshrink φMax Ssat hMax_Ssat with ⟨ψ, hψMax, hψcard, hψsat⟩
                have hψlt : ψ.trueLits.card < k := lt_of_le_of_lt hψcard hSsat_lt
                have hψnx : xStar.var ∉ ψ.vars := fun hv => by
                  rcases Finset.mem_image.mp hv with ⟨l, hl, hlv⟩
                  exact hxStarNot (Finset.mem_image.mpr ⟨l, hψMax hl, hlv⟩)
                let φt := ψ.extendLit xStar hψnx
                have hφtP : φt ∈ P := by
                  have hmem := hMax_ii xStar.var hxStarF hxStarNot ψ hψMax hψlt xStar.pos
                  convert hmem using 1
                refine ⟨φt, hφtP, fun D hDFt => ?_⟩
                by_cases hsatD : φMax.satClause D
                · rcases hψsat D (Finset.mem_filter.mpr ⟨hDFt, hsatD⟩) with ⟨l, hlD, hlψ⟩
                  exact ⟨l, hlD, Finset.mem_insert_of_mem hlψ⟩
                · exact ⟨xStar, hcrucial D (Finset.mem_filter.mpr ⟨hDFt, hsatD⟩),
                    Finset.mem_insert_self _ _⟩
        · -- Case 1: Strict axiom download seq[t'+1] = insert C seq[t']
          have ht'_card : (seq[t']' (by omega)).card < k := by
            rw [hEq, Finset.card_insert_of_notMem hCnot] at htcard; omega
          rcases ih t' (by omega) (by omega) (le_of_lt ht'_card) with ⟨φ, hφ, hφsat⟩
          rcases hmax_ext φ hφ with ⟨φMax, hφMax, hleMax, hMax_ii⟩
          have hMax_sat : φMax.satSet (seq[t']' (by omega)) := fun D hD =>
            let ⟨l, hlD, hlφ⟩ := hφsat D hD; ⟨l, hlD, hleMax hlφ⟩
          by_cases hMax_C : φMax.satClause C
          · refine ⟨φMax, hφMax, fun D hD => ?_⟩
            rw [hEq, Finset.mem_insert] at hD
            rcases hD with rfl | hD'
            · exact hMax_C
            · exact hMax_sat D hD'
          · rcases hex_free_lit φMax hφMax C hCF hMax_C with ⟨xStar, hxStarC, hxStarF, hxStarNot⟩
            rcases hshrink φMax (seq[t']' (by omega)) hMax_sat with ⟨ψ, hψMax, hψcard, hψsat⟩
            have hψlt : ψ.trueLits.card < k := lt_of_le_of_lt hψcard ht'_card
            have hψnx : xStar.var ∉ ψ.vars := fun hv => by
              rcases Finset.mem_image.mp hv with ⟨l, hl, hlv⟩
              exact hxStarNot (Finset.mem_image.mpr ⟨l, hψMax hl, hlv⟩)
            let φt := ψ.extendLit xStar hψnx
            have hφtP : φt ∈ P := by
              have hmem := hMax_ii xStar.var hxStarF hxStarNot ψ hψMax hψlt xStar.pos
              convert hmem using 1
            refine ⟨φt, hφtP, fun D hD => ?_⟩
            rw [hEq, Finset.mem_insert] at hD
            rcases hD with rfl | hD'
            · exact ⟨xStar, hxStarC, Finset.mem_insert_self _ _⟩
            · rcases hψsat D hD' with ⟨l, hlD, hlψ⟩
              exact ⟨l, hlD, Finset.mem_insert_of_mem hlψ⟩
  -- Final contradiction at the last step seq[q-2] → seq[q-1] (which must be a strict axiom download!)
  let q := seq.length
  have hlast_dl : ∃ C ∈ F, C ∉ seq[q - 2]' (by omega) ∧
      seq[q - 1]' (by omega) = insert C (seq[q - 2]' (by omega)) := by
    have hstep_last := hstrict (q - 2) (by omega)
    have hidx : q - 2 + 1 = q - 1 := by omega
    rcases hstep_last with ⟨hent, _⟩ | hdl
    · exfalso
      have hsat_prev := hsat_pre (q - 2) (by omega)
      have hunsat_fin := hunsat_last (by omega)
      have hent' : Entails (seq[q - 2]' (by omega)) (seq[q - 1]' (by omega)) := by
        simpa [hidx] using hent
      exact isUnsat_of_entails hent' hunsat_fin hsat_prev
    · simpa [hidx] using hdl
  rcases hlast_dl with ⟨C, hCF, hCnot, hEq_last⟩
  have hprev_card : (seq[q - 2]' (by omega)).card ≤ k := by
    have hle := hcard (q - 1) (by omega)
    rw [hEq_last, Finset.card_insert_of_notMem hCnot] at hle
    omega
  rcases hinv (q - 2) (by omega) hprev_card with ⟨φ, hφ, hφsat⟩
  -- Extend φ to satisfy C as well, contradicting IsUnsat (seq[q - 1])!
  have hsat_last : IsSat (seq[q - 1]' (by omega)) := by
    by_cases hC : φ.satClause C
    · refine ⟨φ.complete (fun _ => false), fun D hD => ?_⟩
      rw [hEq_last, Finset.mem_insert] at hD
      rcases hD with rfl | hD'
      · exact φ.satBy_of_satClause (φ.extendsTo_complete _) hC
      · exact φ.satBy_of_satClause (φ.extendsTo_complete _) (hφsat D hD')
    · rcases hex_free_lit φ hφ C hCF hC with ⟨xStar, hxStarC, _, hxStarNot⟩
      let φ' := φ.extendLit xStar hxStarNot
      refine ⟨φ'.complete (fun _ => false), fun D hD => ?_⟩
      rw [hEq_last, Finset.mem_insert] at hD
      rcases hD with rfl | hD'
      · exact φ'.satBy_of_satClause (φ'.extendsTo_complete _) ⟨xStar, hxStarC, Finset.mem_insert_self _ _⟩
      · rcases hφsat D hD' with ⟨l, hlD, hlφ⟩
        exact φ'.satBy_of_satClause (φ'.extendsTo_complete _) ⟨l, hlD, Finset.mem_insert_of_mem hlφ⟩
  exact hunsat_last (by omega) hsat_last

/-- **Theorem 1(1) (`PROOF.md` §3 — Resolution of Conjecture `con:improvesslb` on `USAT`):**
For EVERY unsatisfiable clause-set `F ∈ USAT`,
`whd(F) + 1 ≤ ss(F) ≤ rs(F) ≤ ts(F) = hd(F) + 1`. -/
theorem theorem1_whd_add_one_le_ss {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    whd F + 1 ≤ ss F ∧ ss F ≤ rs F ∧ rs F ≤ ts F ∧ ts F = hd F + 1 := by
  refine ⟨?_, ss_le_rs hF, rs_le_ts hF, ts_eq_hd_add_one hF⟩
  by_cases hw : whd F = 0
  · rw [hw]; exact ss_pos hF
  · let k := whd F - 1
    have hnot : ¬ HasWhdLe F k := by
      rw [← whd_le_iff hF]; omega
    have hkc := lemma32_kConsistent_of_whd_gt hnot
    have hnot_ss : ¬ HasSemSpaceLe F (k + 1) := lemma33_no_semSeq_of_kConsistent hkc
    rw [← ss_le_iff hF] at hnot_ss
    omega

/-- **Theorem 1(2) (`PROOF.md` §3 — Extension to ALL Clause-Sets `F ∈ CLS`):**
Under the §2.3 extension (`sec:extmeasures`, L1973–1978), EVERY clause-set `F ∈ CLS`
(both satisfiable and unsatisfiable) satisfies
`extWhd F + 1 ≤ extSs F ≤ extRs F ≤ extTs F = extHd F + 1`. -/
theorem theorem1_ext_all_cls {V : Type*} [DecidableEq V] (F : ClauseSet V) :
    extWhd F + 1 ≤ extSs F ∧ extSs F ≤ extRs F ∧ extRs F ≤ extTs F ∧ extTs F = extHd F + 1 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold extWhd extSs
    rw [← extMeasure_add_const whd 0 1 F]
    exact extMeasure_mono (by omega) (fun G hG => (theorem1_whd_add_one_le_ss hG).1) F
  · exact extMeasure_mono (by omega) (fun G hG => ss_le_rs hG) F
  · exact extMeasure_mono (by omega) (fun G hG => rs_le_ts hG) F
  · unfold extTs extHd
    rw [← extMeasure_add_const hd 0 1 F]
    unfold extMeasure
    split_ifs with hF
    · rfl
    · congr 1; ext m; simp only [Set.mem_ofPred_eq]
      exact exists_congr (fun φ => and_congr_right (fun _ => and_congr_right (fun hunsat => by
        rw [ts_eq_hd_add_one hunsat])))

/-- **Theorem 1(3) (`con:ss3` Remark 3, L2244):**
For every `F ∈ USAT`, `ss(F) = 3 → whd(F) = 2` (and in general `whd(F) ≤ 1 ↔ ss(F) ≤ 2`). -/
lemma whd_le_one_iff_ss_le_two {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    whd F ≤ 1 ↔ ss F ≤ 2 := by
  constructor
  · intro hw
    have hts : ts F ≤ 2 := (ts_le_iff hF).mpr (hasWhdLe_one_imp_hasTsLe_two ((whd_le_iff hF).mp hw))
    exact le_trans (ss_le_rs hF) (le_trans (rs_le_ts hF) hts)
  · intro hss
    have h1 := (theorem1_whd_add_one_le_ss hF).1
    omega

theorem theorem1_ss3_imp_whd2 {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F)
    (hss : ss F = 3) : whd F = 2 := by
  have hle : whd F ≤ 2 := by have := (theorem1_whd_add_one_le_ss hF).1; omega
  have hge : 2 ≤ whd F := by
    by_contra hlt
    have h2 : ss F ≤ 2 := (whd_le_one_iff_ss_le_two hF).mp (by omega)
    omega
  omega

end Theorem1

/-! ## Section 3: Theorem 2 — Exact Semantic Space of All Four PHP Variants (`que:spacephp`) -/

section Theorem2PHP
open scoped Classical

/-- Positive pigeon clause `P_i = {p_{i, j} : j ∈ Fin k}` (`def:php`, L2938–2953). -/
def phpPigeonClause (m k : ℕ) (i : Fin m) : Clause (Fin m × Fin k) :=
  ⟨Finset.univ.image (fun j : Fin k => (⟨(i, j), true⟩ : Lit (Fin m × Fin k))), by
    intro l hl hnl
    rcases Finset.mem_image.mp hl with ⟨j₁, _, rfl⟩
    rcases Finset.mem_image.mp hnl with ⟨j₂, _, hEq⟩
    have := congrArg Lit.pos hEq
    simp [Lit.neg] at this⟩

/-- Positive onto-hole clause `{p_{i, j} : i ∈ Fin m}` (`F_{≥1}`). -/
def phpHoleClause (m k : ℕ) (j : Fin k) : Clause (Fin m × Fin k) :=
  ⟨Finset.univ.image (fun i : Fin m => (⟨(i, j), true⟩ : Lit (Fin m × Fin k))), by
    intro l hl hnl
    rcases Finset.mem_image.mp hl with ⟨i₁, _, rfl⟩
    rcases Finset.mem_image.mp hnl with ⟨i₂, _, hEq⟩
    have := congrArg Lit.pos hEq
    simp [Lit.neg] at this⟩

/-- Binary negative clause `{¬v₁, ¬v₂}` (non-tautological for any `v₁, v₂`). -/
def negPairClause {V : Type*} [DecidableEq V] (v₁ v₂ : V) : Clause V :=
  ⟨{⟨v₁, false⟩, ⟨v₂, false⟩}, by
    intro l hl hnl
    simp only [Finset.mem_insert, Finset.mem_singleton] at hl hnl
    rcases hl with rfl | rfl <;> rcases hnl with h | h <;>
      (have hp := congrArg Lit.pos h; simp [Lit.neg] at hp)⟩

/-- `F^{≥1} = {P_i : i ∈ Fin m}`. -/
def phpFGe1 (m k : ℕ) : ClauseSet (Fin m × Fin k) :=
  Finset.univ.image (phpPigeonClause m k)

/-- `F_{≥1} = {{p_{i,j} : i ∈ Fin m} : j ∈ Fin k}`. -/
def phpFSubGe1 (m k : ℕ) : ClauseSet (Fin m × Fin k) :=
  Finset.univ.image (phpHoleClause m k)

/-- `F^{≤1} = {{¬p_{i, j₁}, ¬p_{i, j₂}} : i ∈ Fin m, j₁ < j₂}`. -/
def phpFLe1 (m k : ℕ) : ClauseSet (Fin m × Fin k) :=
  (Finset.univ.filter (fun p : Fin m × Fin k × Fin k => p.2.1 < p.2.2)).image
    (fun p => negPairClause (p.1, p.2.1) (p.1, p.2.2))

/-- `F_{≤1} = {{¬p_{i₁, j}, ¬p_{i₂, j}} : i₁ < i₂, j ∈ Fin k}`. -/
def phpFSubLe1 (m k : ℕ) : ClauseSet (Fin m × Fin k) :=
  (Finset.univ.filter (fun p : Fin m × Fin m × Fin k => p.1 < p.2.1)).image
    (fun p => negPairClause (p.1, p.2.2) (p.2.1, p.2.2))

/-- Standard Pigeonhole Principle `PHP^m_k = F^{≥1} ∪ F_{≤1}` (`def:php`). -/
def PHP (m k : ℕ) : ClauseSet (Fin m × Fin k) :=
  phpFGe1 m k ∪ phpFSubLe1 m k

/-- Functional PHP `FPHP^m_k = PHP^m_k ∪ F^{≤1}`. -/
def FPHP (m k : ℕ) : ClauseSet (Fin m × Fin k) :=
  PHP m k ∪ phpFLe1 m k

/-- Onto PHP `OPHP^m_k = PHP^m_k ∪ F_{≥1}`. -/
def OPHP (m k : ℕ) : ClauseSet (Fin m × Fin k) :=
  PHP m k ∪ phpFSubGe1 m k

/-- Onto-Functional PHP `OFPHP^m_k = PHP^m_k ∪ F^{≤1} ∪ F_{≥1}`. -/
def OFPHP (m k : ℕ) : ClauseSet (Fin m × Fin k) :=
  PHP m k ∪ phpFLe1 m k ∪ phpFSubGe1 m k

/-! ### Variable Renaming, Unit Elimination, and Inductive Tree-Space Upper Bound `ts(PHP m k) ≤ k + 1` -/

private def Lit.map {V W : Type*} (f : V → W) (l : Lit V) : Lit W :=
  ⟨f l.var, l.pos⟩

private lemma Lit.map_neg {V W : Type*} (f : V → W) (l : Lit V) :
    Lit.map f l.neg = (Lit.map f l).neg := rfl

private lemma Lit.map_injective {V W : Type*} {f : V → W} (hf : Function.Injective f) :
    Function.Injective (Lit.map f) := by
  rintro ⟨v₁, p₁⟩ ⟨v₂, p₂⟩ h
  simp only [Lit.map, Lit.mk.injEq] at h
  exact congrArg₂ Lit.mk (hf h.1) h.2

private def Clause.map {V W : Type*} [DecidableEq V] [DecidableEq W]
    {f : V → W} (hf : Function.Injective f) (C : Clause V) : Clause W :=
  ⟨C.lits.image (Lit.map f), by
    intro l hl hnl
    rcases Finset.mem_image.mp hl with ⟨x, hx, rfl⟩
    rcases Finset.mem_image.mp hnl with ⟨y, hy, hEq⟩
    have hxy : y = x.neg := Lit.map_injective hf (by simpa [Lit.map_neg] using hEq)
    exact C.nontaut x hx (hxy ▸ hy)⟩

private def ClauseSet.map {V W : Type*} [DecidableEq V] [DecidableEq W]
    {f : V → W} (hf : Function.Injective f) (F : ClauseSet V) : ClauseSet W :=
  F.image (Clause.map hf)

private lemma isResolvent_map {V W : Type*} [DecidableEq V] [DecidableEq W]
    {f : V → W} (hf : Function.Injective f) {C₁ C₂ R : Clause V}
    (hR : IsResolvent C₁ C₂ R) :
    IsResolvent (C₁.map hf) (C₂.map hf) (R.map hf) := by
  rcases hR with ⟨x, hpiv, hRlit⟩
  refine ⟨Lit.map f x, ?_, ?_⟩
  · ext y
    simp only [Clause.map, Finset.mem_filter, Finset.mem_image, Finset.mem_singleton]
    constructor
    · rintro ⟨⟨a, ha, rfl⟩, ⟨b, hb, hbEq⟩⟩
      have hba : b = a.neg := Lit.map_injective hf (by simpa [Lit.map_neg] using hbEq)
      have ha_mem : a ∈ C₁.lits.filter (fun l => l.neg ∈ C₂.lits) :=
        Finset.mem_filter.mpr ⟨ha, hba ▸ hb⟩
      rw [hpiv, Finset.mem_singleton] at ha_mem
      rw [ha_mem]
    · rintro rfl
      have hx : x ∈ C₁.lits.filter (fun l => l.neg ∈ C₂.lits) := by rw [hpiv]; simp
      rcases Finset.mem_filter.mp hx with ⟨hx1, hx2⟩
      exact ⟨⟨x, hx1, rfl⟩, ⟨x.neg, hx2, rfl⟩⟩
  · ext y
    simp only [Clause.map, hRlit, Finset.mem_image, Finset.mem_union, Finset.mem_erase]
    constructor
    · rintro ⟨a, ha, rfl⟩
      rcases ha with ⟨hax, ha1⟩ | ⟨hax, ha2⟩
      · exact Or.inl ⟨fun h => hax (Lit.map_injective hf h), ⟨a, ha1, rfl⟩⟩
      · exact Or.inr ⟨fun h => hax (Lit.map_injective hf (by simpa [Lit.map_neg] using h)), ⟨a, ha2, rfl⟩⟩
    · rintro (⟨hyx, a, ha1, rfl⟩ | ⟨hyx, a, ha2, rfl⟩)
      · exact ⟨a, Or.inl ⟨fun h => hyx (congrArg (Lit.map f) h), ha1⟩, rfl⟩
      · exact ⟨a, Or.inr ⟨fun h => hyx (by rw [h]; rfl), ha2⟩, rfl⟩

private def ResTree.mapVars {V W : Type*} [DecidableEq V] [DecidableEq W]
    {f : V → W} (hf : Function.Injective f) {F : ClauseSet V} :
    {C : Clause V} → ResTree F C → ResTree (F.map hf) (C.map hf)
  | _, .axiomLeaf hC => .axiomLeaf (Finset.mem_image.mpr ⟨_, hC, rfl⟩)
  | _, .resolve hR t₁ t₂ => .resolve (isResolvent_map hf hR) (t₁.mapVars hf) (t₂.mapVars hf)

private lemma ResTree.hd_mapVars {V W : Type*} [DecidableEq V] [DecidableEq W]
    {f : V → W} (hf : Function.Injective f) {F : ClauseSet V} :
    ∀ {C : Clause V} (t : ResTree F C), (t.mapVars hf).hd = t.hd
  | _, .axiomLeaf _ => rfl
  | _, .resolve _ t₁ t₂ => by simp [ResTree.mapVars, ResTree.hd, t₁.hd_mapVars hf, t₂.hd_mapVars hf]

private lemma hasHdLe_of_map_subset {V W : Type*} [DecidableEq V] [DecidableEq W]
    {f : V → W} (hf : Function.Injective f) {F : ClauseSet V} {G : ClauseSet W} {d : ℕ}
    (hsub : F.map hf ⊆ G) (hF : HasHdLe F d) : HasHdLe G d := by
  rcases hF with ⟨⟨t, ht⟩⟩
  have hemp : (emptyClause : Clause V).map hf = emptyClause := by
    ext y; simp [Clause.map, emptyClause]
  let t' : ResTree G emptyClause := hemp ▸ (t.mapVars hf).mono hsub
  refine ⟨⟨t', ?_⟩⟩
  have hhd : t'.hd = t.hd := by
    cases hemp
    change ((t.mapVars hf).mono hsub).hd = t.hd
    rw [ResTree.hd_mono, t.hd_mapVars hf]
  omega

private def applySingleLit {V : Type*} [DecidableEq V] (l : Lit V) (F : ClauseSet V) : ClauseSet V :=
  applyPartial (PartialAssign.extendLit emptyPartial l (by simp [PartialAssign.vars, emptyPartial])) F

private def applyLits {V : Type*} [DecidableEq V] : List (Lit V) → ClauseSet V → ClauseSet V
  | [], F => F
  | l :: rest, F => applyLits rest (applySingleLit l F)

/-- Unit elimination preserves `HasHdLe F d` for every `d ≥ 1`. -/
private lemma unitElim_hasHdLe {V : Type*} [DecidableEq V] {F : ClauseSet V} {l : Lit V} {d : ℕ}
    (hd : 1 ≤ d) (hunit : unitClause l ∈ F) (hres : HasHdLe (applySingleLit l F) d) :
    HasHdLe F d := by
  rcases hres with ⟨⟨t, ht⟩⟩
  rcases liftTreeSingleLit l t with ⟨D, ⟨⟨u, hD, huhd⟩⟩⟩
  rcases hD with rfl | ⟨hln, hler⟩
  · exact ⟨⟨u, le_trans huhd ht⟩⟩
  · have hD_eq : D.lits = {l.neg} := by
      ext y; simp only [Finset.mem_singleton]
      by_cases hy : y = l.neg
      · subst hy; exact ⟨fun _ => rfl, fun _ => hln⟩
      · constructor
        · intro hyD
          have hy' : y ∈ D.lits.erase l.neg := Finset.mem_erase.mpr ⟨hy, hyD⟩
          rw [hler] at hy'; exact (Finset.notMem_empty y hy').elim
        · intro h; exact (hy h).elim
    have hR : IsResolvent D (unitClause l) emptyClause := by
      refine ⟨l.neg, ?_, ?_⟩
      · ext y
        simp only [hD_eq, unitClause, Finset.mem_filter, Finset.mem_singleton]
        constructor
        · exact And.left
        · rintro rfl; exact ⟨rfl, by simp⟩
      · ext y; simp [hD_eq, unitClause, emptyClause]
    have hu_le : u.hd ≤ d := le_trans huhd ht
    refine ⟨⟨.resolve hR u (.axiomLeaf hunit), ?_⟩⟩
    by_cases h0 : u.hd = 0 <;> (simp [ResTree.hd, h0]; omega)

private lemma unitElim_list_hasHdLe {V : Type*} [DecidableEq V] {d : ℕ} (hd : 1 ≤ d) :
    ∀ (L : List (Lit V)) (G : ClauseSet V),
      L.Pairwise (fun x y => x.var ≠ y.var) →
      (∀ l ∈ L, unitClause l ∈ G) →
      HasHdLe (applyLits L G) d →
      HasHdLe G d := by
  intro L
  induction L with
  | nil => intro G _ _ h; exact h
  | cons l rest ih =>
    intro G hpw hunits hres
    rcases List.pairwise_cons.mp hpw with ⟨hl_ne, hpw_rest⟩
    have hlG : unitClause l ∈ G := hunits l (List.mem_cons_self ..)
    have hrest_units : ∀ r ∈ rest, unitClause r ∈ applySingleLit l G := by
      intro r hr
      have hrG : unitClause r ∈ G := hunits r (List.mem_cons_of_mem _ hr)
      have hne : l.var ≠ r.var := hl_ne r hr
      have hns : ¬ (PartialAssign.extendLit emptyPartial l (by simp [PartialAssign.vars, emptyPartial])).satClause
          (unitClause r) := by
        rintro ⟨y, hy, hyφ⟩
        simp only [unitClause, PartialAssign.extendLit, emptyPartial, Finset.mem_singleton,
          Finset.mem_insert, Finset.notMem_empty, or_false] at hy hyφ
        subst hy; exact hne (congrArg Lit.var hyφ).symm
      have hEq : (PartialAssign.extendLit emptyPartial l (by simp [PartialAssign.vars, emptyPartial])).applyClause
          (unitClause r) = unitClause r := by
        ext y
        simp only [PartialAssign.applyClause, Clause.filter, unitClause, PartialAssign.extendLit,
          emptyPartial, Finset.mem_filter, Finset.mem_singleton, Finset.mem_insert,
          Finset.notMem_empty, or_false]
        constructor
        · exact And.left
        · rintro rfl; exact ⟨rfl, fun h => hne (congrArg Lit.var h).symm⟩
      exact hEq ▸ Finset.mem_image.mpr ⟨unitClause r, Finset.mem_filter.mpr ⟨hrG, hns⟩, rfl⟩
    exact unitElim_hasHdLe hd hlG (ih (applySingleLit l G) hpw_rest hrest_units hres)

private lemma applyLits_mem_of_disjoint {V : Type*} [DecidableEq V] :
    ∀ (L : List (Lit V)) (G : ClauseSet V) (C : Clause V),
      C ∈ G → (∀ l ∈ L, l ∉ C.lits) →
      C.filter (fun y => y.neg ∉ L) ∈ applyLits L G := by
  intro L
  induction L with
  | nil =>
    intro G C hCG _
    have hEq : C.filter (fun y => y.neg ∉ ([] : List (Lit V))) = C := by
      ext y; simp [Clause.filter]
    change C.filter (fun y => y.neg ∉ ([] : List (Lit V))) ∈ G
    rw [hEq]; exact hCG
  | cons l rest ih =>
    intro G C hCG hdisj
    have hl_not : l ∉ C.lits := hdisj l (List.mem_cons_self ..)
    let φl := PartialAssign.extendLit emptyPartial l (by simp [PartialAssign.vars, emptyPartial])
    have hns : ¬ φl.satClause C := by
      rintro ⟨y, hyC, hyφ⟩
      simp only [φl, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
        Finset.notMem_empty, or_false] at hyφ
      exact hl_not (hyφ ▸ hyC)
    let C' := φl.applyClause C
    have hC'_mem : C' ∈ applySingleLit l G :=
      Finset.mem_image.mpr ⟨C, Finset.mem_filter.mpr ⟨hCG, hns⟩, rfl⟩
    have hdisj' : ∀ r ∈ rest, r ∉ C'.lits := by
      intro r hr hmem
      exact hdisj r (List.mem_cons_of_mem _ hr) (Finset.mem_of_mem_filter r hmem)
    have hfin := ih (applySingleLit l G) C' hC'_mem hdisj'
    have hEq : C'.filter (fun y => y.neg ∉ rest) = C.filter (fun y => y.neg ∉ l :: rest) := by
      ext y
      simp only [C', PartialAssign.applyClause, Clause.filter, φl, PartialAssign.extendLit,
        emptyPartial, Finset.mem_filter, Finset.mem_insert, Finset.notMem_empty, or_false,
        List.mem_cons, not_or]
      tauto
    simpa [applyLits, hEq] using hfin

/-- Resolving a clause `C` (derived with `hd ≤ d + 1`) sequentially against unit derivations of `¬l`
(each of `hd ≤ d`) for all `l ∈ C` yields a refutation of `hd ≤ d + 1`. -/
private lemma resolve_clause_with_units {V : Type*} [DecidableEq V] {F : ClauseSet V} {d : ℕ} :
    ∀ (n : ℕ) (C : Clause V), C.lits.card ≤ n →
      (Nonempty { t : ResTree F C // t.hd ≤ d + 1 }) →
      (∀ l ∈ C.lits, ∃ D : Clause V, (D = emptyClause ∨ D = unitClause l.neg) ∧
        Nonempty { u : ResTree F D // u.hd ≤ d }) →
      HasHdLe F (d + 1) := by
  intro n
  induction n with
  | zero =>
    intro C hcard ⟨⟨t, ht⟩⟩ _
    have hCemp : C = emptyClause := Clause.ext (Finset.card_eq_zero.mp (Nat.le_zero.mp hcard))
    exact ⟨⟨hCemp ▸ t, by cases hCemp; exact ht⟩⟩
  | succ n ih =>
    intro C hcard ⟨⟨t, ht⟩⟩ hunits
    by_cases hne : C.lits.Nonempty
    · rcases hne with ⟨l, hlC⟩
      rcases hunits l hlC with ⟨D, hD, ⟨⟨u, hu⟩⟩⟩
      rcases hD with rfl | rfl
      · exact ⟨⟨u, by omega⟩⟩
      · have hpiv : C.lits.filter (fun y => y.neg ∈ (unitClause l.neg).lits) = {l} := by
          ext y
          simp only [unitClause, Finset.mem_filter, Finset.mem_singleton]
          constructor
          · rintro ⟨_, hny⟩; exact Lit.neg_inj hny
          · rintro rfl; exact ⟨hlC, rfl⟩
        let C' := mkResolvent C (unitClause l.neg) l hpiv
        have hC'lits : C'.lits = C.lits.erase l := by
          ext y; simp [C', mkResolvent, unitClause]
        have hC'card : C'.lits.card ≤ n := by
          rw [hC'lits, Finset.card_erase_of_mem hlC]; omega
        have ht' : Nonempty { t' : ResTree F C' // t'.hd ≤ d + 1 } := by
          refine ⟨⟨.resolve (isResolvent_mkResolvent hpiv) t u, ?_⟩⟩
          simp only [ResTree.hd]; split_ifs <;> omega
        exact ih C' hC'card ht' (fun y hy => hunits y (Finset.mem_of_mem_erase (hC'lits ▸ hy)))
    · have hCemp : C = emptyClause := Clause.ext (Finset.not_nonempty_iff_eq_empty.mp hne)
      exact ⟨⟨hCemp ▸ t, by cases hCemp; exact ht⟩⟩

/-- **Inductive Tree-Hardness Upper Bound for `PHP^m_k`:**
For all integers `m > k ≥ 0`, `hd(PHP m k) ≤ k` (hence `ts(PHP m k) ≤ k + 1`). -/
theorem php_hasHdLe : ∀ (k m : ℕ), k < m → HasHdLe (PHP m k) k := by
  intro k
  induction k with
  | zero =>
    intro m hmk
    let i0 : Fin m := ⟨0, hmk⟩
    have hP0_mem : phpPigeonClause m 0 i0 ∈ PHP m 0 :=
      Finset.mem_union_left _ (Finset.mem_image.mpr ⟨i0, Finset.mem_univ _, rfl⟩)
    have hP0_eq : phpPigeonClause m 0 i0 = emptyClause := by
      ext l; simp [phpPigeonClause, emptyClause]
    exact ⟨⟨.axiomLeaf (hP0_eq ▸ hP0_mem), by simp [ResTree.hd]⟩⟩
  | succ k ih =>
    cases k with
    | zero =>
      -- Base k + 1 = 1 (m ≥ 2): explicit 2-step tree of hd = 1 from P_0, P_1, H_{0,1}
      intro m hmk
      let i0 : Fin m := ⟨0, by omega⟩
      let i1 : Fin m := ⟨1, by omega⟩
      let j0 : Fin 1 := ⟨0, by omega⟩
      have h01 : i0 < i1 := by simp [i0, i1, Fin.lt_def]
      have hP0 : phpPigeonClause m 1 i0 ∈ PHP m 1 :=
        Finset.mem_union_left _ (Finset.mem_image.mpr ⟨i0, Finset.mem_univ _, rfl⟩)
      have hP1 : phpPigeonClause m 1 i1 ∈ PHP m 1 :=
        Finset.mem_union_left _ (Finset.mem_image.mpr ⟨i1, Finset.mem_univ _, rfl⟩)
      have hH : negPairClause (i0, j0) (i1, j0) ∈ PHP m 1 :=
        Finset.mem_union_right _ (Finset.mem_image.mpr
          ⟨(i0, i1, j0), Finset.mem_filter.mpr ⟨Finset.mem_univ _, h01⟩, rfl⟩)
      have hP0_eq : (phpPigeonClause m 1 i0).lits = {⟨(i0, j0), true⟩} := by
        ext l; simp only [phpPigeonClause, Finset.mem_image, Finset.mem_univ, true_and,
          Finset.mem_singleton]
        constructor
        · rintro ⟨j, rfl⟩; rw [Subsingleton.elim j j0]
        · rintro rfl; exact ⟨j0, rfl⟩
      have hP1_eq : (phpPigeonClause m 1 i1).lits = {⟨(i1, j0), true⟩} := by
        ext l; simp only [phpPigeonClause, Finset.mem_image, Finset.mem_univ, true_and,
          Finset.mem_singleton]
        constructor
        · rintro ⟨j, rfl⟩; rw [Subsingleton.elim j j0]
        · rintro rfl; exact ⟨j0, rfl⟩
      have hne01 : i0 ≠ i1 := ne_of_lt h01
      have hR1 : IsResolvent (phpPigeonClause m 1 i0) (negPairClause (i0, j0) (i1, j0))
          (unitClause ⟨(i1, j0), false⟩) := by
        refine ⟨⟨(i0, j0), true⟩, ?_, ?_⟩
        · ext l
          simp only [hP0_eq, negPairClause, Finset.mem_filter, Finset.mem_singleton,
            Finset.mem_insert]
          constructor
          · exact And.left
          · rintro rfl; exact ⟨rfl, Or.inl rfl⟩
        · ext l
          simp only [hP0_eq, negPairClause, unitClause, Finset.mem_union, Finset.mem_erase,
            Finset.mem_insert, Finset.mem_singleton]
          constructor
          · rintro rfl
            refine Or.inr ⟨?_, Or.inr rfl⟩
            intro h; exact hne01 (congrArg (fun x : Lit _ => x.var.1) h).symm
          · rintro (⟨h1, h2⟩ | ⟨h1, h2 | h2⟩)
            · exact (h1 h2).elim
            · exact (h1 h2).elim
            · exact h2
      have hR2 : IsResolvent (unitClause ⟨(i1, j0), false⟩) (phpPigeonClause m 1 i1) emptyClause := by
        refine ⟨⟨(i1, j0), false⟩, ?_, ?_⟩
        · ext l
          simp only [unitClause, hP1_eq, Finset.mem_filter, Finset.mem_singleton]
          constructor
          · exact And.left
          · rintro rfl; exact ⟨rfl, rfl⟩
        · ext l; simp [unitClause, hP1_eq, emptyClause, Lit.neg]
      let t1 : ResTree (PHP m 1) (unitClause ⟨(i1, j0), false⟩) :=
        .resolve hR1 (.axiomLeaf hP0) (.axiomLeaf hH)
      let t2 : ResTree (PHP m 1) emptyClause :=
        .resolve hR2 t1 (.axiomLeaf hP1)
      exact ⟨⟨t2, by simp [t2, t1, ResTree.hd]⟩⟩
    | succ k' =>
      -- Inductive step: k' + 2 ≤ m - 1, using k' + 1 ≥ 1 so unit elimination preserves hd ≤ k' + 1!
      intro m hmk
      obtain ⟨m', rfl⟩ : ∃ m', m = m' + 1 := ⟨m - 1, by omega⟩
      let i0 : Fin (m' + 1) := 0
      let P0 := phpPigeonClause (m' + 1) (k' + 2) i0
      have hP0 : P0 ∈ PHP (m' + 1) (k' + 2) :=
        Finset.mem_union_left _ (Finset.mem_image.mpr ⟨i0, Finset.mem_univ _, rfl⟩)
      refine resolve_clause_with_units (d := k' + 1) P0.lits.card P0 le_rfl
        ⟨⟨.axiomLeaf hP0, by simp [ResTree.hd]⟩⟩ ?_
      intro l hlP0
      rcases Finset.mem_image.mp hlP0 with ⟨j, _, rfl⟩
      -- Show HasHdLe (applySingleLit ⟨(0, j), true⟩ (PHP (m'+1) (k'+2))) (k' + 1)
      let G := applySingleLit ⟨(i0, j), true⟩ (PHP (m' + 1) (k' + 2))
      let L : List (Lit (Fin (m' + 1) × Fin (k' + 2))) :=
        (List.finRange m').map (fun i : Fin m' => ⟨(i.succ, j), false⟩)
      have hpw : L.Pairwise (fun x y => x.var ≠ y.var) := by
        rw [List.pairwise_map]
        refine (List.nodup_finRange m').imp ?_
        intro a b hab hEq
        exact hab (Fin.succ_injective _ (congrArg Prod.fst hEq))
      have hunits : ∀ r ∈ L, unitClause r ∈ G := by
        intro r hr
        rcases List.mem_map.mp hr with ⟨i, _, rfl⟩
        have hlt : i0 < i.succ := Fin.succ_pos i
        have hH : negPairClause (i0, j) (i.succ, j) ∈ PHP (m' + 1) (k' + 2) :=
          Finset.mem_union_right _ (Finset.mem_image.mpr
            ⟨(i0, i.succ, j), Finset.mem_filter.mpr ⟨Finset.mem_univ _, hlt⟩, rfl⟩)
        let φ0 := PartialAssign.extendLit emptyPartial (⟨(i0, j), true⟩ : Lit _)
          (by simp [PartialAssign.vars, emptyPartial])
        have hns : ¬ φ0.satClause (negPairClause (i0, j) (i.succ, j)) := by
          rintro ⟨y, hy, hyφ⟩
          simp only [negPairClause, φ0, PartialAssign.extendLit, emptyPartial,
            Finset.mem_insert, Finset.mem_singleton, Finset.notMem_empty, or_false] at hy hyφ
          rcases hy with rfl | rfl <;> (have hp := congrArg Lit.pos hyφ; simp at hp)
        have hEq : φ0.applyClause (negPairClause (i0, j) (i.succ, j)) =
            unitClause ⟨(i.succ, j), false⟩ := by
          ext y
          simp only [PartialAssign.applyClause, Clause.filter, negPairClause, unitClause, φ0,
            PartialAssign.extendLit, emptyPartial, Finset.mem_filter, Finset.mem_insert,
            Finset.mem_singleton, Finset.notMem_empty, or_false]
          constructor
          · rintro ⟨rfl | rfl, hne⟩
            · exact (hne rfl).elim
            · rfl
          · rintro rfl
            refine ⟨Or.inr rfl, fun h => ?_⟩
            have := congrArg (fun x : Lit _ => x.var.1) h
            exact Fin.succ_ne_zero i this
        exact hEq ▸ Finset.mem_image.mpr ⟨negPairClause (i0, j) (i.succ, j),
          Finset.mem_filter.mpr ⟨hH, hns⟩, rfl⟩
      -- Embed PHP m' (k'+1) into applyLits L G via f(i, j') = (i.succ, j.succAbove j')
      let f : Fin m' × Fin (k' + 1) → Fin (m' + 1) × Fin (k' + 2) :=
        fun p => (p.1.succ, j.succAbove p.2)
      have hf : Function.Injective f := by
        rintro ⟨i₁, j₁⟩ ⟨i₂, j₂⟩ h
        simp only [f, Prod.mk.injEq] at h
        exact Prod.ext (Fin.succ_injective _ h.1) (j.succAbove_right_injective h.2)
      have hmap_sub : (PHP m' (k' + 1)).map hf ⊆ applyLits L G := by
        intro C hC
        rcases Finset.mem_image.mp hC with ⟨C₀, hC₀, rfl⟩
        rcases Finset.mem_union.mp hC₀ with hP | hH
        · -- Pigeon clause
          rcases Finset.mem_image.mp hP with ⟨i, _, rfl⟩
          let Cbig := phpPigeonClause (m' + 1) (k' + 2) i.succ
          have hCbig : Cbig ∈ PHP (m' + 1) (k' + 2) :=
            Finset.mem_union_left _ (Finset.mem_image.mpr ⟨i.succ, Finset.mem_univ _, rfl⟩)
          let φ0 := PartialAssign.extendLit emptyPartial (⟨(i0, j), true⟩ : Lit _)
            (by simp [PartialAssign.vars, emptyPartial])
          have hns : ¬ φ0.satClause Cbig := by
            rintro ⟨y, hy, hyφ⟩
            rcases Finset.mem_image.mp hy with ⟨j', _, rfl⟩
            simp only [φ0, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
              Finset.notMem_empty, or_false] at hyφ
            exact Fin.succ_ne_zero i (congrArg (fun x : Lit _ => x.var.1) hyφ)
          have hCbigG : Cbig ∈ G := by
            have hEq : φ0.applyClause Cbig = Cbig := by
              ext y
              simp only [PartialAssign.applyClause, Clause.filter, φ0, PartialAssign.extendLit,
                emptyPartial, Finset.mem_filter, Finset.mem_insert, Finset.notMem_empty, or_false]
              constructor
              · exact And.left
              · intro hy
                refine ⟨hy, fun h => ?_⟩
                rcases Finset.mem_image.mp hy with ⟨j', _, rfl⟩
                have hp := congrArg Lit.pos h; simp [Lit.neg] at hp
            exact hEq ▸ Finset.mem_image.mpr ⟨Cbig, Finset.mem_filter.mpr ⟨hCbig, hns⟩, rfl⟩
          have hdisj : ∀ r ∈ L, r ∉ Cbig.lits := by
            intro r hr hmem
            rcases List.mem_map.mp hr with ⟨i', _, rfl⟩
            rcases Finset.mem_image.mp hmem with ⟨j', _, hEq⟩
            have hp := congrArg Lit.pos hEq; simp at hp
          have hmem := applyLits_mem_of_disjoint L G Cbig hCbigG hdisj
          have hEq : Cbig.filter (fun y => y.neg ∉ L) = (phpPigeonClause m' (k' + 1) i).map hf := by
            ext y
            simp only [Cbig, Clause.filter, Clause.map, phpPigeonClause, Finset.mem_filter,
              Finset.mem_image, Finset.mem_univ, true_and, Lit.map, L, List.mem_map,
              List.mem_finRange]
            constructor
            · rintro ⟨⟨j', rfl⟩, hnotL⟩
              have hjne : j' ≠ j := by
                intro heq; subst heq; exact hnotL ⟨i, rfl⟩
              rcases Fin.exists_succAbove_eq hjne with ⟨j'', rfl⟩
              exact ⟨⟨(i, j''), true⟩, ⟨j'', rfl⟩, rfl⟩
            · rintro ⟨_, ⟨j'', rfl⟩, rfl⟩
              refine ⟨⟨j.succAbove j'', rfl⟩, ?_⟩
              rintro ⟨i', hEq⟩
              have hjEq : j = j.succAbove j'' := congrArg (fun x : Lit _ => x.var.2) hEq
              exact j.succAbove_ne j'' hjEq.symm
          exact hEq ▸ hmem
        · -- Hole conflict clause
          rcases Finset.mem_image.mp hH with ⟨⟨i₁, i₂, j'⟩, hfilt, rfl⟩
          have hlt : i₁ < i₂ := (Finset.mem_filter.mp hfilt).2
          have hlt' : i₁.succ < i₂.succ := Fin.succ_lt_succ_iff.mpr hlt
          let Cbig := negPairClause (i₁.succ, j.succAbove j') (i₂.succ, j.succAbove j')
          have hCbig : Cbig ∈ PHP (m' + 1) (k' + 2) :=
            Finset.mem_union_right _ (Finset.mem_image.mpr
              ⟨(i₁.succ, i₂.succ, j.succAbove j'),
               Finset.mem_filter.mpr ⟨Finset.mem_univ _, hlt'⟩, rfl⟩)
          let φ0 := PartialAssign.extendLit emptyPartial (⟨(i0, j), true⟩ : Lit _)
            (by simp [PartialAssign.vars, emptyPartial])
          have hns : ¬ φ0.satClause Cbig := by
            rintro ⟨y, hy, hyφ⟩
            simp only [Cbig, negPairClause, φ0, PartialAssign.extendLit, emptyPartial,
              Finset.mem_insert, Finset.mem_singleton, Finset.notMem_empty, or_false] at hy hyφ
            rcases hy with rfl | rfl <;> (have hp := congrArg Lit.pos hyφ; simp at hp)
          have hCbigG : Cbig ∈ G := by
            have hEq : φ0.applyClause Cbig = Cbig := by
              ext y
              simp only [PartialAssign.applyClause, Clause.filter, φ0, PartialAssign.extendLit,
                emptyPartial, Finset.mem_filter, Finset.mem_insert, Finset.notMem_empty, or_false]
              constructor
              · exact And.left
              · intro hy
                refine ⟨hy, fun h => ?_⟩
                simp only [Cbig, negPairClause, Finset.mem_insert, Finset.mem_singleton] at hy
                rcases hy with rfl | rfl <;>
                  exact j.succAbove_ne j' (congrArg (fun x : Lit _ => x.var.2) h)
            exact hEq ▸ Finset.mem_image.mpr ⟨Cbig, Finset.mem_filter.mpr ⟨hCbig, hns⟩, rfl⟩
          have hdisj : ∀ r ∈ L, r ∉ Cbig.lits := by
            intro r hr hmem
            rcases List.mem_map.mp hr with ⟨i', _, rfl⟩
            simp only [Cbig, negPairClause, Finset.mem_insert, Finset.mem_singleton] at hmem
            rcases hmem with h | h <;>
              exact j.succAbove_ne j' (congrArg (fun x : Lit _ => x.var.2) h).symm
          have hmem := applyLits_mem_of_disjoint L G Cbig hCbigG hdisj
          have hEq : Cbig.filter (fun y => y.neg ∉ L) =
              (negPairClause (i₁, j') (i₂, j')).map hf := by
            ext y
            simp only [Cbig, Clause.filter, Clause.map, negPairClause, Finset.mem_filter,
              Finset.mem_image, Finset.mem_insert, Finset.mem_singleton, Lit.map, L, List.mem_map,
              List.mem_finRange]
            constructor
            · rintro ⟨rfl | rfl, _⟩
              · exact ⟨⟨(i₁, j'), false⟩, Or.inl rfl, rfl⟩
              · exact ⟨⟨(i₂, j'), false⟩, Or.inr rfl, rfl⟩
            · rintro ⟨_, rfl | rfl, rfl⟩
              · refine ⟨Or.inl rfl, ?_⟩
                rintro ⟨i', _, hEq⟩; have hp := congrArg Lit.pos hEq; simp [Lit.neg] at hp
              · refine ⟨Or.inr rfl, ?_⟩
                rintro ⟨i', _, hEq⟩; have hp := congrArg Lit.pos hEq; simp [Lit.neg] at hp
          exact hEq ▸ hmem
      have hG_hd : HasHdLe G (k' + 1) :=
        unitElim_list_hasHdLe (by omega) L G hpw hunits
          (hasHdLe_of_map_subset hf hmap_sub (ih m' (by omega)))
      rcases hG_hd with ⟨⟨tG, htG⟩⟩
      rcases liftTreeSingleLit (⟨(i0, j), true⟩ : Lit _) tG with ⟨D, ⟨⟨u, hD, huhd⟩⟩⟩
      rcases hD with rfl | ⟨hln, hler⟩
      · exact ⟨emptyClause, Or.inl rfl, ⟨⟨u, le_trans huhd htG⟩⟩⟩
      · have hD_eq : D = unitClause (⟨(i0, j), true⟩ : Lit _).neg := by
          ext y; simp only [unitClause, Finset.mem_singleton]
          by_cases hy : y = (⟨(i0, j), true⟩ : Lit _).neg
          · subst hy; exact ⟨fun _ => rfl, fun _ => hln⟩
          · constructor
            · intro hyD
              have hy' : y ∈ D.lits.erase (⟨(i0, j), true⟩ : Lit _).neg :=
                Finset.mem_erase.mpr ⟨hy, hyD⟩
              rw [hler] at hy'; exact (Finset.notMem_empty y hy').elim
            · intro h; exact (hy h).elim
        exact ⟨D, Or.inr hD_eq, ⟨⟨u, le_trans huhd htG⟩⟩⟩

theorem php_hasTsLe (m k : ℕ) (hmk : k < m) : HasTsLe (PHP m k) (k + 1) :=
  (hasTsLe_iff_hasHdLe).mpr (php_hasHdLe k m hmk)

/-! ### Independent Direct Full-Matching Semantic Lower Bound `ss(OFPHP m k) ≥ k + 1` (Proof 2) -/

/-- Total truth assignment `τ(γ)` associated to a full matching `γ : Fin k ↪ Fin m`. -/
private def matchingAssign {m k : ℕ} (γ : Fin k ↪ Fin m) : (Fin m × Fin k) → Bool :=
  fun p => decide (γ p.2 = p.1)

/-- Partial injection `α ⊆ Fin m × Fin k` (matches distinct pigeons to distinct holes). -/
private def IsPartialMatching {m k : ℕ} (α : Finset (Fin m × Fin k)) : Prop :=
  (∀ p ∈ α, ∀ q ∈ α, p.1 = q.1 → p.2 = q.2) ∧
  (∀ p ∈ α, ∀ q ∈ α, p.2 = q.2 → p.1 = q.1)

/-- Full matching `γ` extends partial matching `α`. -/
private def MatchingExtends {m k : ℕ} (γ : Fin k ↪ Fin m) (α : Finset (Fin m × Fin k)) : Prop :=
  ∀ p ∈ α, γ p.2 = p.1

/-- Every partial matching `α` over `Fin m × Fin k` (with `k ≤ m`) extends to a full matching `γ : Fin k ↪ Fin m`. -/
private lemma exists_fullMatching_extending {m k : ℕ} (hkm : k ≤ m)
    {α : Finset (Fin m × Fin k)} (hα : IsPartialMatching α) :
    ∃ γ : Fin k ↪ Fin m, MatchingExtends γ α := by
  have hcard_le_k : ∀ β : Finset (Fin m × Fin k), IsPartialMatching β → β.card ≤ k := by
    intro β hβ
    have hinj : Set.InjOn Prod.snd (β : Set (Fin m × Fin k)) :=
      fun p hp q hq h => Prod.ext (hβ.2 p hp q hq h) h
    calc β.card = (β.image Prod.snd).card := (Finset.card_image_of_injOn hinj).symm
      _ ≤ (Finset.univ : Finset (Fin k)).card := Finset.card_le_card (Finset.subset_univ _)
      _ = k := Fintype.card_fin k
  suffices ∀ d : ℕ, ∀ β : Finset (Fin m × Fin k), IsPartialMatching β → k - β.card ≤ d →
      ∃ γ : Fin k ↪ Fin m, MatchingExtends γ β from
    this (k - α.card) α hα le_rfl
  intro d
  induction d with
  | zero =>
    intro β hβ hd
    have hcard : β.card = k := by have := hcard_le_k β hβ; omega
    have hinj_snd : Set.InjOn Prod.snd (β : Set (Fin m × Fin k)) :=
      fun p hp q hq h => Prod.ext (hβ.2 p hp q hq h) h
    have hH_card : (β.image Prod.snd).card = (Finset.univ : Finset (Fin k)).card := by
      rw [Finset.card_image_of_injOn hinj_snd, hcard, Finset.card_univ, Fintype.card_fin]
    have hH_univ : β.image Prod.snd = Finset.univ :=
      Finset.eq_of_subset_of_card_le (Finset.subset_univ _) (le_of_eq hH_card.symm)
    have hex : ∀ j : Fin k, ∃ i : Fin m, (i, j) ∈ β := by
      intro j
      have hj : j ∈ β.image Prod.snd := by rw [hH_univ]; exact Finset.mem_univ j
      rcases Finset.mem_image.mp hj with ⟨⟨i, j'⟩, hmem, rfl⟩
      exact ⟨i, hmem⟩
    choose g hg using hex
    have hginj : Function.Injective g := by
      intro j₁ j₂ hEq
      exact hβ.1 (g j₁, j₁) (hg j₁) (g j₂, j₂) (hg j₂) hEq
    refine ⟨⟨g, hginj⟩, fun ⟨i, j⟩ hp => ?_⟩
    exact hβ.2 (g j, j) (hg j) (i, j) hp rfl
  | succ d ih =>
    intro β hβ hd
    by_cases hfull : β.card = k
    · exact ih β hβ (by omega)
    · have hlt_k : β.card < k := by have := hcard_le_k β hβ; omega
      have hinj_snd : Set.InjOn Prod.snd (β : Set (Fin m × Fin k)) :=
        fun p hp q hq h => Prod.ext (hβ.2 p hp q hq h) h
      have hinj_fst : Set.InjOn Prod.fst (β : Set (Fin m × Fin k)) :=
        fun p hp q hq h => Prod.ext h (hβ.1 p hp q hq h)
      have hH_lt : (β.image Prod.snd).card < (Finset.univ : Finset (Fin k)).card := by
        rw [Finset.card_image_of_injOn hinj_snd, Finset.card_univ, Fintype.card_fin]; exact hlt_k
      have hP_lt : (β.image Prod.fst).card < (Finset.univ : Finset (Fin m)).card := by
        rw [Finset.card_image_of_injOn hinj_fst, Finset.card_univ, Fintype.card_fin]; omega
      rcases Finset.exists_mem_notMem_of_card_lt_card hH_lt with ⟨jStar, _, hjStar⟩
      rcases Finset.exists_mem_notMem_of_card_lt_card hP_lt with ⟨iStar, _, hiStar⟩
      let β' := insert (iStar, jStar) β
      have hnot : (iStar, jStar) ∉ β := fun h =>
        hjStar (Finset.mem_image.mpr ⟨(iStar, jStar), h, rfl⟩)
      have hβ' : IsPartialMatching β' := by
        constructor
        · intro p hp q hq h1
          simp only [β', Finset.mem_insert] at hp hq
          rcases hp with rfl | hp <;> rcases hq with rfl | hq
          · rfl
          · exact (hiStar (Finset.mem_image.mpr ⟨q, hq, h1.symm⟩)).elim
          · exact (hiStar (Finset.mem_image.mpr ⟨p, hp, h1⟩)).elim
          · exact hβ.1 p hp q hq h1
        · intro p hp q hq h2
          simp only [β', Finset.mem_insert] at hp hq
          rcases hp with rfl | hp <;> rcases hq with rfl | hq
          · rfl
          · exact (hjStar (Finset.mem_image.mpr ⟨q, hq, h2.symm⟩)).elim
          · exact (hjStar (Finset.mem_image.mpr ⟨p, hp, h2⟩)).elim
          · exact hβ.2 p hp q hq h2
      have hcard' : β'.card = β.card + 1 := Finset.card_insert_of_notMem hnot
      rcases ih β' hβ' (by omega) with ⟨γ, hγ⟩
      exact ⟨γ, fun p hp => hγ p (Finset.mem_insert_of_mem hp)⟩

/-- Every full matching `γ` satisfies all non-pigeon axioms `F_{≤1} ∪ F^{≤1} ∪ F_{≥1}` of `OFPHP^m_k`. -/
private lemma matchingAssign_sat_nonPigeon {m k : ℕ} (γ : Fin k ↪ Fin m) {C : Clause (Fin m × Fin k)}
    (hC : C ∈ phpFSubLe1 m k ∨ C ∈ phpFLe1 m k ∨ C ∈ phpFSubGe1 m k) :
    C.satBy (matchingAssign γ) := by
  rcases hC with h1 | h2 | h3
  · rcases Finset.mem_image.mp h1 with ⟨⟨i₁, i₂, j⟩, hfilt, rfl⟩
    have hne : i₁ ≠ i₂ := ne_of_lt (Finset.mem_filter.mp hfilt).2
    by_cases h : γ j = i₁
    · refine ⟨⟨(i₂, j), false⟩, by simp [negPairClause], ?_⟩
      simp [Lit.eval, matchingAssign, h, hne]
    · refine ⟨⟨(i₁, j), false⟩, by simp [negPairClause], ?_⟩
      simp [Lit.eval, matchingAssign, h]
  · rcases Finset.mem_image.mp h2 with ⟨⟨i, j₁, j₂⟩, hfilt, rfl⟩
    have hne : j₁ ≠ j₂ := ne_of_lt (Finset.mem_filter.mp hfilt).2
    by_cases h : γ j₁ = i
    · have h2ne : γ j₂ ≠ i := fun h2 => hne (γ.injective (h.trans h2.symm))
      refine ⟨⟨(i, j₂), false⟩, by simp [negPairClause], ?_⟩
      simp [Lit.eval, matchingAssign, h2ne]
    · refine ⟨⟨(i, j₁), false⟩, by simp [negPairClause], ?_⟩
      simp [Lit.eval, matchingAssign, h]
  · rcases Finset.mem_image.mp h3 with ⟨j, _, rfl⟩
    refine ⟨⟨(γ j, j), true⟩, Finset.mem_image.mpr ⟨γ j, Finset.mem_univ _, rfl⟩, ?_⟩
    simp [Lit.eval, matchingAssign]

/-- **Proof 2 (`PROOF.md` §4 — Independent Direct Full-Matching Semantic Lower Bound):**
For all integers `m > k ≥ 0`, `OFPHP m k` has NO complete semantic `k`-sequence (`ss(OFPHP m k) ≥ k + 1`). -/
theorem ofphp_not_hasSemSpaceLe (m k : ℕ) (hmk : k < m) :
    ¬ HasSemSpaceLe (OFPHP m k) k := by
  cases k with
  | zero => exact not_hasSemSpaceLe_zero (OFPHP m 0)
  | succ k' =>
    rintro ⟨seq, hhead, ⟨Mend, hlast, hunsat⟩, hcard, hchain⟩
    have hpos : 0 < seq.length := by cases seq <;> simp at hhead ⊢
    -- Invariant: at every step t < seq.length, ∃ partial matching α with |α| ≤ |seq[t]|
    -- such that EVERY full matching γ extending α satisfies seq[t].
    have hinv : ∀ t (ht : t < seq.length),
        ∃ α : Finset (Fin m × Fin (k' + 1)),
          IsPartialMatching α ∧
          α.card ≤ (seq[t]'ht).card ∧
          ∀ γ : Fin (k' + 1) ↪ Fin m, MatchingExtends γ α → (seq[t]'ht).satBy (matchingAssign γ) := by
      intro t
      induction t with
      | zero =>
        intro ht
        have h0 : seq[0]'ht = ∅ := by
          cases seq with | nil => simp at hhead | cons a r => simpa using hhead
        rw [h0]
        exact ⟨∅, ⟨fun _ h => (Finset.notMem_empty _ h).elim, fun _ h => (Finset.notMem_empty _ h).elim⟩,
          Nat.zero_le _, fun _ _ C hC => (Finset.notMem_empty C hC).elim⟩
      | succ t ih =>
        intro ht
        rcases ih (by omega) with ⟨α, hα, hαcard, hαsat⟩
        have hstep : SemStep (OFPHP m (k' + 1)) (seq[t]' (by omega)) (seq[t + 1]'ht) :=
          List.isChain_iff_getElem.mp hchain t ht
        rcases hstep with hent | ⟨C, hC_ofphp, hEq⟩
        · -- Inference step: pick one full matching β extending α, select (β j, j) per clause!
          rcases exists_fullMatching_extending (by omega : k' + 1 ≤ m) hα with ⟨β, hβ⟩
          have hβ_next : (seq[t + 1]'ht).satBy (matchingAssign β) :=
            hent (matchingAssign β) (hαsat β hβ)
          have hpick : ∀ D : Clause (Fin m × Fin (k' + 1)), D ∈ seq[t + 1]'ht →
              ∃ l ∈ D.lits, l.eval (matchingAssign β) = true := hβ_next
          choose witness hwD hwβ using hpick
          let α' : Finset (Fin m × Fin (k' + 1)) :=
            (seq[t + 1]'ht).attach.image (fun ⟨D, hD⟩ => (β (witness D hD).var.2, (witness D hD).var.2))
          have hα' : IsPartialMatching α' := by
            constructor
            · intro p hp q hq h1
              rcases Finset.mem_image.mp hp with ⟨⟨D₁, hD₁⟩, _, rfl⟩
              rcases Finset.mem_image.mp hq with ⟨⟨D₂, hD₂⟩, _, rfl⟩
              exact β.injective h1
            · intro p hp q hq h2
              rcases Finset.mem_image.mp hp with ⟨⟨D₁, hD₁⟩, _, rfl⟩
              rcases Finset.mem_image.mp hq with ⟨⟨D₂, hD₂⟩, _, rfl⟩
              exact congrArg β h2
          have hα'card : α'.card ≤ (seq[t + 1]'ht).card := by
            calc α'.card ≤ (seq[t + 1]'ht).attach.card := Finset.card_image_le
              _ = (seq[t + 1]'ht).card := Finset.card_attach
          refine ⟨α', hα', hα'card, fun γ hγ D hD => ?_⟩
          let l := witness D hD
          have hpair : (β l.var.2, l.var.2) ∈ α' :=
            Finset.mem_image.mpr ⟨⟨D, hD⟩, Finset.mem_attach _ _, rfl⟩
          have hγj : γ l.var.2 = β l.var.2 := hγ _ hpair
          refine ⟨l, hwD D hD, ?_⟩
          have heval : l.eval (matchingAssign γ) = l.eval (matchingAssign β) := by
            simp only [Lit.eval, matchingAssign, hγj]
          rw [heval]
          exact hwβ D hD
        · -- Axiom download seq[t+1] = insert C seq[t]
          by_cases hCin : C ∈ seq[t]' (by omega)
          · have hsame : seq[t + 1]'ht = seq[t]' (by omega) := by
              rw [hEq, Finset.insert_eq_of_mem hCin]
            exact ⟨α, hα, by rwa [hsame], fun γ hγ => by rw [hsame]; exact hαsat γ hγ⟩
          · have hcard_inc : (seq[t + 1]'ht).card = (seq[t]' (by omega)).card + 1 := by
              rw [hEq, Finset.card_insert_of_notMem hCin]
            have hnext_le : (seq[t + 1]'ht).card ≤ k' + 1 := hcard _ (List.getElem_mem ht)
            have hα_lt : α.card < k' + 1 := by omega
            have hC_cases : C ∈ phpFGe1 m (k' + 1) ∨ C ∈ phpFSubLe1 m (k' + 1) ∨
                C ∈ phpFLe1 m (k' + 1) ∨ C ∈ phpFSubGe1 m (k' + 1) := by
              simp only [OFPHP, PHP, Finset.mem_union] at hC_ofphp
              tauto
            rcases hC_cases with hP | hNonP
            · -- Pigeon axiom C = P_{i*}
              rcases Finset.mem_image.mp hP with ⟨iStar, _, rfl⟩
              by_cases hmatched : iStar ∈ α.image Prod.fst
              · rcases Finset.mem_image.mp hmatched with ⟨⟨i', j'⟩, hmem, hiEq⟩
                dsimp only at hiEq; subst hiEq
                refine ⟨α, hα, by omega, fun γ hγ D hD => ?_⟩
                rw [hEq, Finset.mem_insert] at hD
                rcases hD with rfl | hDt
                · refine ⟨⟨(i', j'), true⟩, Finset.mem_image.mpr ⟨j', Finset.mem_univ _, rfl⟩, ?_⟩
                  simp [Lit.eval, matchingAssign, hγ (i', j') hmem]
                · exact hαsat γ hγ D hDt
              · -- Pick an unmatched hole j* ∉ α.image Prod.snd
                have hinj_snd : Set.InjOn Prod.snd (α : Set (Fin m × Fin (k' + 1))) :=
                  fun p hp q hq h => Prod.ext (hα.2 p hp q hq h) h
                have hH_lt : (α.image Prod.snd).card < (Finset.univ : Finset (Fin (k' + 1))).card := by
                  rw [Finset.card_image_of_injOn hinj_snd, Finset.card_univ, Fintype.card_fin]; exact hα_lt
                rcases Finset.exists_mem_notMem_of_card_lt_card hH_lt with ⟨jStar, _, hjStar⟩
                let α' := insert (iStar, jStar) α
                have hα' : IsPartialMatching α' := by
                  constructor
                  · intro p hp q hq h1
                    simp only [α', Finset.mem_insert] at hp hq
                    rcases hp with rfl | hp <;> rcases hq with rfl | hq
                    · rfl
                    · exact (hmatched (Finset.mem_image.mpr ⟨q, hq, h1.symm⟩)).elim
                    · exact (hmatched (Finset.mem_image.mpr ⟨p, hp, h1⟩)).elim
                    · exact hα.1 p hp q hq h1
                  · intro p hp q hq h2
                    simp only [α', Finset.mem_insert] at hp hq
                    rcases hp with rfl | hp <;> rcases hq with rfl | hq
                    · rfl
                    · exact (hjStar (Finset.mem_image.mpr ⟨q, hq, h2.symm⟩)).elim
                    · exact (hjStar (Finset.mem_image.mpr ⟨p, hp, h2⟩)).elim
                    · exact hα.2 p hp q hq h2
                have hα'card : α'.card ≤ (seq[t + 1]'ht).card := by
                  have hle : α'.card ≤ α.card + 1 := Finset.card_insert_le (iStar, jStar) α
                  omega
                refine ⟨α', hα', hα'card, fun γ hγ D hD => ?_⟩
                rw [hEq, Finset.mem_insert] at hD
                rcases hD with rfl | hDt
                · refine ⟨⟨(iStar, jStar), true⟩, Finset.mem_image.mpr ⟨jStar, Finset.mem_univ _, rfl⟩, ?_⟩
                  simp [Lit.eval, matchingAssign, hγ (iStar, jStar) (Finset.mem_insert_self _ _)]
                · exact hαsat γ (fun p hp => hγ p (Finset.mem_insert_of_mem hp)) D hDt
            · -- Non-pigeon axiom: every full matching satisfies C automatically!
              refine ⟨α, hα, by omega, fun γ hγ D hD => ?_⟩
              rw [hEq, Finset.mem_insert] at hD
              rcases hD with rfl | hDt
              · exact matchingAssign_sat_nonPigeon γ hNonP
              · exact hαsat γ hγ D hDt
    -- Contradiction at the final state Mend = seq[seq.length - 1]
    rcases hinv (seq.length - 1) (by omega) with ⟨αend, hαend, _, hαend_sat⟩
    rcases exists_fullMatching_extending (by omega : k' + 1 ≤ m) hαend with ⟨γ, hγ⟩
    have hMend_eq : seq[seq.length - 1]' (by omega) = Mend := by
      rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
      simp only [Option.some.injEq] at hlast
      rw [List.getLast_eq_getElem] at hlast
      exact hlast
    exact hunsat ⟨matchingAssign γ, hMend_eq ▸ hαend_sat γ hγ⟩

/-- **Theorem 2 (`PROOF.md` §4 — Complete Resolution of Question `que:spacephp`):**
For ALL integers `m > k ≥ 0` and EVERY Pigeonhole Principle variant
`F ∈ {PHP m k, FPHP m k, OPHP m k, OFPHP m k}`,
`IsUnsat F` and `ss(F) = rs(F) = ts(F) = k + 1` (and `hd(F) = k`). -/
theorem theorem2_php_exact_space (m k : ℕ) (hmk : k < m) (F : ClauseSet (Fin m × Fin k))
    (hF_var : F = PHP m k ∨ F = FPHP m k ∨ F = OPHP m k ∨ F = OFPHP m k) :
    IsUnsat F ∧ ss F = k + 1 ∧ rs F = k + 1 ∧ ts F = k + 1 ∧ hd F = k := by
  have hsub_lo : PHP m k ⊆ F := by
    rcases hF_var with rfl | rfl | rfl | rfl
    · exact Finset.Subset.rfl
    · exact Finset.subset_union_left
    · exact Finset.subset_union_left
    · exact Finset.Subset.trans Finset.subset_union_left Finset.subset_union_left
  have hsub_hi : F ⊆ OFPHP m k := by
    rcases hF_var with rfl | rfl | rfl | rfl
    · exact Finset.Subset.trans Finset.subset_union_left Finset.subset_union_left
    · exact Finset.subset_union_left
    · intro C hC
      simp only [OPHP, OFPHP, Finset.mem_union] at hC ⊢
      tauto
    · exact Finset.Subset.rfl
  have hhd_le : HasHdLe F k := by
    rcases php_hasHdLe k m hmk with ⟨⟨t, ht⟩⟩
    exact ⟨⟨t.mono hsub_lo, by rwa [t.hd_mono hsub_lo]⟩⟩
  have hunsat : IsUnsat F := by
    rcases hhd_le with ⟨⟨t, _⟩⟩
    exact isUnsat_of_entails t.sound (isUnsat_of_emptyClause_mem (Finset.mem_singleton_self _))
  have hnot_ss : ¬ HasSemSpaceLe F k := fun h =>
    ofphp_not_hasSemSpaceLe m k hmk (hasSemSpaceLe_mono hsub_hi h)
  have hhd_nat : hd F ≤ k := (hd_le_iff hunsat).mpr hhd_le
  have hss_gt : ¬ ss F ≤ k := by rwa [ss_le_iff hunsat]
  have hchain := theorem1_whd_add_one_le_ss hunsat
  refine ⟨hunsat, by omega, by omega, by omega, by omega⟩

end Theorem2PHP

/-! ## Section 4: Theorem 3 (`con:ss3`: `ss = 3 → rs = 3`) & Proposition 4 (`k = 4` Local Obstruction) -/

section Theorem3AndProp4
open scoped Classical

/-! ### Exact Integer Counting & Lemma 5.1 (Classification of `≤ 3`-Clause MUSes) -/

/-- Exact integer counting (zero rationals/floats): every unsatisfiable clause-set `H` with
`H.card ≤ 3` contains a clause of length `≤ 1` (`4 · 2^n ≤ 3 · 2^n` contradiction). -/
private lemma exists_short_clause_of_isUnsat_card_le_three {V : Type*} [DecidableEq V]
    {H : ClauseSet V} (hunsat : IsUnsat H) (hcard : H.card ≤ 3) :
    ∃ C ∈ H, C.lits.card ≤ 1 := by
  by_contra hlong
  push Not at hlong
  let S := H.vars
  let Assign := { v : V // v ∈ S } → Bool
  let extA : Assign → V → Bool := fun τ v => if hv : v ∈ S then τ ⟨v, hv⟩ else false
  let fals (C : Clause V) : Finset Assign :=
    Finset.univ.filter (fun τ : Assign => ¬ C.satBy (extA τ))
  have hcover : (Finset.univ : Finset Assign) ⊆ H.biUnion fals := by
    intro τ _
    have hnsat : ¬ H.satBy (extA τ) := fun h => hunsat ⟨extA τ, h⟩
    unfold ClauseSet.satBy at hnsat; push Not at hnsat
    rcases hnsat with ⟨C, hCH, hnsC⟩
    exact Finset.mem_biUnion.mpr ⟨C, hCH, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hnsC⟩⟩
  have hcard_Assign : Fintype.card Assign = 2 ^ S.card := by
    simp [Assign, Fintype.card_bool]
  have hsum_ge : 2 ^ S.card ≤ ∑ C ∈ H, (fals C).card := by
    calc 2 ^ S.card = (Finset.univ : Finset Assign).card := by rw [Finset.card_univ, hcard_Assign]
      _ ≤ (H.biUnion fals).card := Finset.card_le_card hcover
      _ ≤ ∑ C ∈ H, (fals C).card := Finset.card_biUnion_le
  -- Each clause C ∈ H has ≥ 2 literals (on distinct variables in S), so 4 * (fals C).card ≤ 2 ^ S.card
  have hclause_bound : ∀ C ∈ H, 4 * (fals C).card ≤ 2 ^ S.card := by
    intro C hCH
    have hgt1 : 1 < C.lits.card := hlong C hCH
    rcases Finset.one_lt_card.mp hgt1 with ⟨l₁, hl₁, l₂, hl₂, hne⟩
    have hvne : l₁.var ≠ l₂.var := fun hv => hne (C.eq_of_mem_of_var_eq hl₁ hl₂ hv)
    have hv₁ : l₁.var ∈ S := Finset.mem_biUnion.mpr ⟨C, hCH, Finset.mem_image.mpr ⟨l₁, hl₁, rfl⟩⟩
    have hv₂ : l₂.var ∈ S := Finset.mem_biUnion.mpr ⟨C, hCH, Finset.mem_image.mpr ⟨l₂, hl₂, rfl⟩⟩
    let x₁ : { v : V // v ∈ S } := ⟨l₁.var, hv₁⟩
    let x₂ : { v : V // v ∈ S } := ⟨l₂.var, hv₂⟩
    have hxne : x₁ ≠ x₂ := fun h => hvne (congrArg Subtype.val h)
    have hfals_val : ∀ τ ∈ fals C, τ x₁ = !l₁.pos ∧ τ x₂ = !l₂.pos := by
      intro τ hτ
      have hns := (Finset.mem_filter.mp hτ).2
      have h1 : l₁.eval (extA τ) = false := by
        cases h : l₁.eval (extA τ)
        · rfl
        · exact (hns ⟨l₁, hl₁, h⟩).elim
      have h2 : l₂.eval (extA τ) = false := by
        cases h : l₂.eval (extA τ)
        · rfl
        · exact (hns ⟨l₂, hl₂, h⟩).elim
      simp only [Lit.eval, extA, hv₁, hv₂, ↓reduceDIte] at h1 h2
      constructor
      · cases hp : l₁.pos <;> simp_all [x₁]
      · cases hp : l₂.pos <;> simp_all [x₂]
    let φ : (Bool × Bool) × { τ : Assign // τ ∈ fals C } → Assign :=
      fun p x => if x = x₁ then p.1.1 else if x = x₂ then p.1.2 else p.2.1 x
    have hφ_inj : Function.Injective φ := by
      rintro ⟨⟨a₁, a₂⟩, ⟨τ, hτ⟩⟩ ⟨⟨b₁, b₂⟩, ⟨σ, hσ⟩⟩ hEq
      have h1 : a₁ = b₁ := by
        have := congrFun hEq x₁; simp [φ] at this; exact this
      have h2 : a₂ = b₂ := by
        have := congrFun hEq x₂; simp [φ, hxne.symm] at this; exact this
      have h3 : τ = σ := by
        funext x
        by_cases hx1 : x = x₁
        · subst hx1; exact (hfals_val τ hτ).1.trans (hfals_val σ hσ).1.symm
        · by_cases hx2 : x = x₂
          · subst hx2; exact (hfals_val τ hτ).2.trans (hfals_val σ hσ).2.symm
          · have := congrFun hEq x; simp [φ, hx1, hx2] at this; exact this
      subst h1; subst h2; subst h3; rfl
    have hle := Fintype.card_le_of_injective φ hφ_inj
    rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_bool, Fintype.card_coe, hcard_Assign] at hle
    omega
  have hsum4 : ∀ A : ClauseSet V, (∀ C ∈ A, 4 * (fals C).card ≤ 2 ^ S.card) →
      4 * ∑ C ∈ A, (fals C).card ≤ A.card * 2 ^ S.card := by
    intro A
    induction A using Finset.induction_on with
    | empty => intro _; simp
    | insert C s hCs ih =>
      intro hbd
      rw [Finset.sum_insert hCs, Finset.card_insert_of_notMem hCs]
      have h1 := hbd C (Finset.mem_insert_self C s)
      have h2 := ih (fun D hD => hbd D (Finset.mem_insert_of_mem hD))
      have : 4 * ((fals C).card + ∑ x ∈ s, (fals x).card) =
          4 * (fals C).card + 4 * ∑ x ∈ s, (fals x).card := Nat.mul_add ..
      have : (s.card + 1) * 2 ^ S.card = s.card * 2 ^ S.card + 2 ^ S.card := by
        rw [Nat.add_mul, Nat.one_mul]
      omega
  have h4 : 4 * 2 ^ S.card ≤ 3 * 2 ^ S.card := by
    calc 4 * 2 ^ S.card ≤ 4 * ∑ C ∈ H, (fals C).card := Nat.mul_le_mul_left 4 hsum_ge
      _ ≤ H.card * 2 ^ S.card := hsum4 H hclause_bound
      _ ≤ 3 * 2 ^ S.card := Nat.mul_le_mul_right _ hcard
  have hpos : 0 < 2 ^ S.card := Nat.two_pow_pos S.card
  omega

/-- Every nonempty clause is satisfiable (a single literal suffices). -/
private lemma isSat_singleton_of_ne_emptyClause {V : Type*} [DecidableEq V] {C : Clause V}
    (hne : C ≠ emptyClause) : IsSat ({C} : ClauseSet V) := by
  have hCne : C.lits.Nonempty := by
    rw [Finset.nonempty_iff_ne_empty]
    intro he; exact hne (Clause.ext he)
  rcases hCne with ⟨l, hlC⟩
  refine ⟨fun v => if v = l.var then l.pos else false, fun D hD => ?_⟩
  rw [Finset.mem_singleton] at hD; subst hD
  refine ⟨l, hlC, ?_⟩
  cases l with | mk v p => cases p <;> simp [Lit.eval]

/-- **Lemma 5.1 (`PROOF.md` §5 — Classification of `≤ 3`-Clause MUSes):**
For every `H ∈ MUSAT` with `H.card ≤ 3`:
1. If `H.card = 1`, then `H = {emptyClause}`.
2. If `H.card = 2`, then `H = {unitClause l, unitClause l.neg}` for some `l`.
3. If `H.card = 3`, then `H = {unitClause lu, H2, H3}` where `lu.var ≠ v.var`,
   `v ∈ H2.lits ⊆ {lu.neg, v}`, `v.neg ∈ H3.lits ⊆ {lu.neg, v.neg}`, `lu.neg ∈ H2.lits ∪ H3.lits`,
   `IsResolvent H2 H3 (unitClause lu.neg)`, and `IsResolvent (unitClause lu) (unitClause lu.neg) emptyClause`. -/
theorem lemma51_mus_le_three {V : Type*} [DecidableEq V] {H : ClauseSet V}
    (hmus : IsMUS H) (hcard : H.card ≤ 3) :
    (H.card = 1 → H = {emptyClause}) ∧
    (H.card = 2 → ∃ l : Lit V, H = {unitClause l, unitClause l.neg}) ∧
    (H.card = 3 → ∃ (lu v : Lit V) (H2 H3 : Clause V),
      lu.var ≠ v.var ∧
      H = {unitClause lu, H2, H3} ∧
      v ∈ H2.lits ∧ H2.lits ⊆ {lu.neg, v} ∧
      v.neg ∈ H3.lits ∧ H3.lits ⊆ {lu.neg, v.neg} ∧
      (lu.neg ∈ H2.lits ∨ lu.neg ∈ H3.lits) ∧
      IsResolvent H2 H3 (unitClause lu.neg) ∧
      IsResolvent (unitClause lu) (unitClause lu.neg) emptyClause) := by
  -- Helper for card = 1
  have h1 : ∀ G : ClauseSet V, IsMUS G → G.card = 1 → G = {emptyClause} := by
    intro G hG hGc
    rcases Finset.card_eq_one.mp hGc with ⟨C, rfl⟩
    by_cases hC : C = emptyClause
    · subst hC; rfl
    · exact (hG.1 (isSat_singleton_of_ne_emptyClause hC)).elim
  -- Helper: no MUS of size ≥ 2 contains emptyClause
  have hno_emp : ∀ G : ClauseSet V, IsMUS G → 2 ≤ G.card → emptyClause ∉ G := by
    intro G hG hGc hemp
    have hgt : 1 < G.card := by omega
    rcases Finset.one_lt_card.mp hgt with ⟨A, hAG, B, hBG, hAB⟩
    by_cases hA : A = emptyClause
    · exact hG.2 B hBG |> fun hsat =>
        isUnsat_of_emptyClause_mem (Finset.mem_erase.mpr ⟨hA ▸ hAB, hemp⟩) hsat
    · exact hG.2 A hAG |> fun hsat =>
        isUnsat_of_emptyClause_mem (Finset.mem_erase.mpr ⟨Ne.symm hA, hemp⟩) hsat
  -- Helper for card = 2
  have h2 : ∀ G : ClauseSet V, IsMUS G → G.card = 2 →
      ∃ l : Lit V, G = {unitClause l, unitClause l.neg} := by
    intro G hG hGc
    have hemp : emptyClause ∉ G := hno_emp G hG (by omega)
    rcases exists_short_clause_of_isUnsat_card_le_three hG.1 (by omega) with ⟨C₁, hC₁G, hC₁c⟩
    have hC₁1 : C₁.lits.card = 1 := by
      by_contra hne
      have h0 : C₁.lits.card = 0 := by omega
      exact hemp ((Clause.ext (Finset.card_eq_zero.mp h0) : C₁ = emptyClause) ▸ hC₁G)
    rcases Finset.card_eq_one.mp hC₁1 with ⟨l, hlC₁⟩
    have hC₁eq : C₁ = unitClause l := Clause.ext hlC₁
    subst hC₁eq
    have her_card : (G.erase (unitClause l)).card = 1 := by
      rw [Finset.card_erase_of_mem hC₁G, hGc]
    rcases Finset.card_eq_one.mp her_card with ⟨C₂, hC₂eq⟩
    have hC₂G : C₂ ∈ G := Finset.mem_of_mem_erase (hC₂eq.symm ▸ Finset.mem_singleton_self C₂)
    have hGeq : G = {unitClause l, C₂} := by
      ext D; simp only [Finset.mem_insert, Finset.mem_singleton]
      by_cases hD : D = unitClause l
      · subst hD; simp [hC₁G]
      · have : D ∈ G.erase (unitClause l) ↔ D = C₂ := by rw [hC₂eq, Finset.mem_singleton]
        simpa [Finset.mem_erase, hD] using this
    have hC₂_ne_emp : C₂ ≠ emptyClause := fun h => hemp (h ▸ hC₂G)
    have hC₂_lits : ∀ y ∈ C₂.lits, y = l.neg := by
      intro y hy
      by_contra hyn
      have hsat : IsSat G := by
        by_cases hyv : y.var = l.var
        · rcases Lit.eq_or_eq_neg_of_var_eq hyv with rfl | hneg
          · refine ⟨fun v => if v = y.var then y.pos else false, fun D hD => ?_⟩
            rw [hGeq, Finset.mem_insert, Finset.mem_singleton] at hD
            rcases hD with rfl | rfl
            · refine ⟨y, by simp [unitClause], ?_⟩; cases y with | mk v p => cases p <;> simp [Lit.eval]
            · refine ⟨y, hy, ?_⟩; cases y with | mk v p => cases p <;> simp [Lit.eval]
          · exact (hyn hneg).elim
        · refine ⟨fun v => if v = l.var then l.pos else if v = y.var then y.pos else false, fun D hD => ?_⟩
          rw [hGeq, Finset.mem_insert, Finset.mem_singleton] at hD
          rcases hD with rfl | rfl
          · refine ⟨l, by simp [unitClause], ?_⟩; cases l with | mk v p => cases p <;> simp [Lit.eval]
          · refine ⟨y, hy, ?_⟩; cases y with | mk v p => cases p <;> simp [Lit.eval, hyv]
      exact hG.1 hsat
    have hC₂_unit : C₂ = unitClause l.neg := by
      ext y; simp only [unitClause, Finset.mem_singleton]
      constructor
      · exact hC₂_lits y
      · rintro rfl
        have hne : C₂.lits.Nonempty := Finset.nonempty_iff_ne_empty.mpr (fun he => hC₂_ne_emp (Clause.ext he))
        rcases hne with ⟨y, hy⟩
        rwa [← hC₂_lits y hy]
    exact ⟨l, hC₂_unit ▸ hGeq⟩
  refine ⟨h1 H hmus, h2 H hmus, ?_⟩
  intro hcard3
  have hemp : emptyClause ∉ H := hno_emp H hmus (by omega)
  rcases exists_short_clause_of_isUnsat_card_le_three hmus.1 (by omega) with ⟨H1, hH1H, hH1c⟩
  have hH1_1 : H1.lits.card = 1 := by
    by_contra hne
    have h0 : H1.lits.card = 0 := by omega
    exact hemp ((Clause.ext (Finset.card_eq_zero.mp h0) : H1 = emptyClause) ▸ hH1H)
  rcases Finset.card_eq_one.mp hH1_1 with ⟨lu, hlu⟩
  have hH1eq : H1 = unitClause lu := Clause.ext hlu
  subst hH1eq
  have her_card : (H.erase (unitClause lu)).card = 2 := by
    rw [Finset.card_erase_of_mem hH1H, hcard3]
  rcases Finset.card_eq_two.mp her_card with ⟨A, B, hAB, her_eq⟩
  have hAH : A ∈ H := Finset.mem_of_mem_erase (her_eq.symm ▸ Finset.mem_insert_self A {B})
  have hBH : B ∈ H := Finset.mem_of_mem_erase (her_eq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_singleton_self B))
  have hAne1 : A ≠ unitClause lu := (Finset.mem_erase.mp (her_eq.symm ▸ Finset.mem_insert_self A {B})).1
  have hBne1 : B ≠ unitClause lu := (Finset.mem_erase.mp (her_eq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_singleton_self B))).1
  have hHeq : H = {unitClause lu, A, B} := by
    ext D; simp only [Finset.mem_insert, Finset.mem_singleton]
    by_cases hD : D = unitClause lu
    · subst hD; simp [hH1H]
    · have : D ∈ H.erase (unitClause lu) ↔ D = A ∨ D = B := by
        rw [her_eq, Finset.mem_insert, Finset.mem_singleton]
      simpa [Finset.mem_erase, hD] using this
  let φ := PartialAssign.extendLit emptyPartial lu (by simp [PartialAssign.vars, emptyPartial])
  have hnsA : ¬ φ.satClause A := by
    rintro ⟨y, hyA, hyφ⟩
    simp only [φ, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
      Finset.notMem_empty, or_false] at hyφ
    subst hyφ
    rcases hmus.2 A hAH with ⟨τ, hτ⟩
    apply hmus.1
    refine ⟨τ, fun D hD => ?_⟩
    by_cases hDA : D = A
    · subst hDA
      have h1 : (unitClause y).satBy τ := hτ (unitClause y) (Finset.mem_erase.mpr ⟨Ne.symm hAne1, hH1H⟩)
      rcases h1 with ⟨z, hz, hze⟩
      rw [show z = y from Finset.mem_singleton.mp hz] at hze
      exact ⟨y, hyA, hze⟩
    · exact hτ D (Finset.mem_erase.mpr ⟨hDA, hD⟩)
  have hnsB : ¬ φ.satClause B := by
    rintro ⟨y, hyB, hyφ⟩
    simp only [φ, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
      Finset.notMem_empty, or_false] at hyφ
    subst hyφ
    rcases hmus.2 B hBH with ⟨τ, hτ⟩
    apply hmus.1
    refine ⟨τ, fun D hD => ?_⟩
    by_cases hDB : D = B
    · subst hDB
      have h1 : (unitClause y).satBy τ := hτ (unitClause y) (Finset.mem_erase.mpr ⟨Ne.symm hBne1, hH1H⟩)
      rcases h1 with ⟨z, hz, hze⟩
      rw [show z = y from Finset.mem_singleton.mp hz] at hze
      exact ⟨y, hyB, hze⟩
    · exact hτ D (Finset.mem_erase.mpr ⟨hDB, hD⟩)
  have hA'_ne_emp : φ.applyClause A ≠ emptyClause := by
    intro hA0
    rcases hmus.2 B hBH with ⟨τ, hτ⟩
    have h1 : (unitClause lu).satBy τ := hτ (unitClause lu) (Finset.mem_erase.mpr ⟨Ne.symm hBne1, hH1H⟩)
    rcases h1 with ⟨z, hz, hze⟩
    rw [show z = lu from Finset.mem_singleton.mp hz] at hze
    have hA_sat : A.satBy τ := hτ A (Finset.mem_erase.mpr ⟨hAB, hAH⟩)
    rcases hA_sat with ⟨y, hyA, hye⟩
    have hyn : y.neg ∈ φ.trueLits := by
      by_contra hno
      have hmem : y ∈ (φ.applyClause A).lits := Finset.mem_filter.mpr ⟨hyA, hno⟩
      rw [hA0] at hmem; exact Finset.notMem_empty y hmem
    simp only [φ, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
      Finset.notMem_empty, or_false] at hyn
    have hye' : y.neg.eval τ = true := hyn ▸ hze
    rw [Lit.eval_neg, hye] at hye'; exact absurd hye' (by decide)
  have hB'_ne_emp : φ.applyClause B ≠ emptyClause := by
    intro hB0
    rcases hmus.2 A hAH with ⟨τ, hτ⟩
    have h1 : (unitClause lu).satBy τ := hτ (unitClause lu) (Finset.mem_erase.mpr ⟨Ne.symm hAne1, hH1H⟩)
    rcases h1 with ⟨z, hz, hze⟩
    rw [show z = lu from Finset.mem_singleton.mp hz] at hze
    have hB_sat : B.satBy τ := hτ B (Finset.mem_erase.mpr ⟨Ne.symm hAB, hBH⟩)
    rcases hB_sat with ⟨y, hyB, hye⟩
    have hyn : y.neg ∈ φ.trueLits := by
      by_contra hno
      have hmem : y ∈ (φ.applyClause B).lits := Finset.mem_filter.mpr ⟨hyB, hno⟩
      rw [hB0] at hmem; exact Finset.notMem_empty y hmem
    simp only [φ, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
      Finset.notMem_empty, or_false] at hyn
    have hye' : y.neg.eval τ = true := hyn ▸ hze
    rw [Lit.eval_neg, hye] at hye'; exact absurd hye' (by decide)
  have hA'_ne_B' : φ.applyClause A ≠ φ.applyClause B := by
    intro hEq
    rcases hmus.2 B hBH with ⟨τ, hτ⟩
    apply hmus.1
    refine ⟨τ, fun D hD => ?_⟩
    by_cases hDB : D = B
    · subst hDB
      have h1 : (unitClause lu).satBy τ := hτ (unitClause lu) (Finset.mem_erase.mpr ⟨Ne.symm hBne1, hH1H⟩)
      rcases h1 with ⟨z, hz, hze⟩
      rw [show z = lu from Finset.mem_singleton.mp hz] at hze
      rcases hτ A (Finset.mem_erase.mpr ⟨hAB, hAH⟩) with ⟨y, hyA, hye⟩
      have hmemA' : y ∈ (φ.applyClause A).lits := by
        refine Finset.mem_filter.mpr ⟨hyA, fun hyn => ?_⟩
        simp only [φ, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
          Finset.notMem_empty, or_false] at hyn
        have h' : y.neg.eval τ = true := hyn ▸ hze
        rw [Lit.eval_neg, hye] at h'; exact absurd h' (by decide)
      rw [hEq] at hmemA'
      exact ⟨y, Finset.mem_of_mem_filter y hmemA', hye⟩
    · exact hτ D (Finset.mem_erase.mpr ⟨hDB, hD⟩)
  let H' : ClauseSet V := {φ.applyClause A, φ.applyClause B}
  have hH'_eq : H' = applyPartial φ H := by
    ext D
    simp only [H', applyPartial, hHeq, Finset.mem_insert, Finset.mem_singleton, Finset.mem_image,
      Finset.mem_filter]
    have hsat1 : φ.satClause (unitClause lu) :=
      ⟨lu, Finset.mem_singleton_self lu, Finset.mem_insert_self lu _⟩
    constructor
    · rintro (rfl | rfl)
      · exact ⟨A, ⟨Or.inr (Or.inl rfl), hnsA⟩, rfl⟩
      · exact ⟨B, ⟨Or.inr (Or.inr rfl), hnsB⟩, rfl⟩
    · rintro ⟨C, ⟨rfl | rfl | rfl, hns⟩, rfl⟩
      · exact (hns hsat1).elim
      · exact Or.inl rfl
      · exact Or.inr rfl
  have hH'_unsat : IsUnsat H' := by
    rw [hH'_eq]; intro hsat
    rcases (isSat_applyPartial_iff φ H).mp hsat with ⟨τ, _, hτ⟩
    exact hmus.1 ⟨τ, hτ⟩
  have hH'_mus : IsMUS H' := by
    refine ⟨hH'_unsat, fun C hC => ?_⟩
    simp only [H', Finset.mem_insert, Finset.mem_singleton] at hC
    rcases hC with rfl | rfl
    · have : H'.erase (φ.applyClause A) = {φ.applyClause B} := by
        ext D; simp only [H', Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
        constructor
        · rintro ⟨hne, rfl | rfl⟩; exact (hne rfl).elim; rfl
        · rintro rfl; exact ⟨Ne.symm hA'_ne_B', Or.inr rfl⟩
      rw [this]; exact isSat_singleton_of_ne_emptyClause hB'_ne_emp
    · have : H'.erase (φ.applyClause B) = {φ.applyClause A} := by
        ext D; simp only [H', Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
        constructor
        · rintro ⟨hne, rfl | rfl⟩; rfl; exact (hne rfl).elim
        · rintro rfl; exact ⟨hA'_ne_B', Or.inl rfl⟩
      rw [this]; exact isSat_singleton_of_ne_emptyClause hA'_ne_emp
  have hH'_card : H'.card = 2 := Finset.card_pair hA'_ne_B'
  rcases h2 H' hH'_mus hH'_card with ⟨v₀, hv₀⟩
  -- Orient v so φ.applyClause A = unitClause v and φ.applyClause B = unitClause v.neg
  have horient : ∃ v : Lit V, φ.applyClause A = unitClause v ∧ φ.applyClause B = unitClause v.neg := by
    have hA_in : φ.applyClause A ∈ ({unitClause v₀, unitClause v₀.neg} : ClauseSet V) :=
      hv₀ ▸ Finset.mem_insert_self _ _
    have hB_in : φ.applyClause B ∈ ({unitClause v₀, unitClause v₀.neg} : ClauseSet V) :=
      hv₀ ▸ Finset.mem_insert_of_mem (Finset.mem_singleton_self _)
    simp only [Finset.mem_insert, Finset.mem_singleton] at hA_in hB_in
    rcases hA_in with hA1 | hA2 <;> rcases hB_in with hB1 | hB2
    · exact (hA'_ne_B' (hA1.trans hB1.symm)).elim
    · exact ⟨v₀, hA1, hB2⟩
    · exact ⟨v₀.neg, hA2, by simpa using hB1⟩
    · exact (hA'_ne_B' (hA2.trans hB2.symm)).elim
  rcases horient with ⟨v, hAv, hBv⟩
  have hv_mem_A : v ∈ A.lits := by
    have : v ∈ (φ.applyClause A).lits := by rw [hAv]; simp [unitClause]
    exact Finset.mem_of_mem_filter v this
  have hvn_mem_B : v.neg ∈ B.lits := by
    have : v.neg ∈ (φ.applyClause B).lits := by rw [hBv]; simp [unitClause]
    exact Finset.mem_of_mem_filter v.neg this
  have hvar_ne : lu.var ≠ v.var := by
    intro hveq
    rcases Lit.eq_or_eq_neg_of_var_eq hveq.symm with rfl | rfl
    · exact hnsA ⟨v, hv_mem_A, Finset.mem_insert_self v _⟩
    · have : lu.neg ∈ (φ.applyClause A).lits := by rw [hAv]; simp [unitClause]
      have h2 := (Finset.mem_filter.mp this).2
      exact h2 (by simp [φ, PartialAssign.extendLit])
  have hA_sub : A.lits ⊆ {lu.neg, v} := by
    intro y hyA
    simp only [Finset.mem_insert, Finset.mem_singleton]
    by_cases hyn : y = lu.neg
    · exact Or.inl hyn
    · right
      have hmem : y ∈ (φ.applyClause A).lits := by
        refine Finset.mem_filter.mpr ⟨hyA, fun h => ?_⟩
        simp only [φ, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
          Finset.notMem_empty, or_false] at h
        have h1 := congrArg Lit.neg h; simp only [Lit.neg_neg] at h1
        exact hyn h1
      rw [hAv] at hmem; exact Finset.mem_singleton.mp hmem
  have hB_sub : B.lits ⊆ {lu.neg, v.neg} := by
    intro y hyB
    simp only [Finset.mem_insert, Finset.mem_singleton]
    by_cases hyn : y = lu.neg
    · exact Or.inl hyn
    · right
      have hmem : y ∈ (φ.applyClause B).lits := by
        refine Finset.mem_filter.mpr ⟨hyB, fun h => ?_⟩
        simp only [φ, PartialAssign.extendLit, emptyPartial, Finset.mem_insert,
          Finset.notMem_empty, or_false] at h
        have h1 := congrArg Lit.neg h; simp only [Lit.neg_neg] at h1
        exact hyn h1
      rw [hBv] at hmem; exact Finset.mem_singleton.mp hmem
  have hlu_neg_in : lu.neg ∈ A.lits ∨ lu.neg ∈ B.lits := by
    by_contra hneither
    push Not at hneither
    rcases hmus.2 (unitClause lu) hH1H with ⟨τ, hτ⟩
    have hA_sat : A.satBy τ := hτ A (Finset.mem_erase.mpr ⟨hAne1, hAH⟩)
    have hB_sat : B.satBy τ := hτ B (Finset.mem_erase.mpr ⟨hBne1, hBH⟩)
    rcases hA_sat with ⟨y₁, hy₁A, hy₁e⟩
    rcases hB_sat with ⟨y₂, hy₂B, hy₂e⟩
    have hy₁v : y₁ = v := by
      rcases Finset.mem_insert.mp (hA_sub hy₁A) with rfl | h
      · exact (hneither.1 hy₁A).elim
      · exact Finset.mem_singleton.mp h
    have hy₂v : y₂ = v.neg := by
      rcases Finset.mem_insert.mp (hB_sub hy₂B) with rfl | h
      · exact (hneither.2 hy₂B).elim
      · exact Finset.mem_singleton.mp h
    subst hy₁v; subst hy₂v
    rw [Lit.eval_neg, hy₁e] at hy₂e; exact absurd hy₂e (by decide)
  have hv_ne_lun : v ≠ lu.neg := fun h => hvar_ne (congrArg Lit.var h).symm
  have hvn_ne_lun : v.neg ≠ lu.neg := fun h => hvar_ne (congrArg Lit.var h).symm
  have hres1 : IsResolvent A B (unitClause lu.neg) := by
    refine ⟨v, ?_, ?_⟩
    · ext y
      simp only [Finset.mem_filter, Finset.mem_singleton]
      constructor
      · rintro ⟨hyA, hnyB⟩
        rcases Finset.mem_insert.mp (hA_sub hyA) with rfl | h
        · rcases Finset.mem_insert.mp (hB_sub hnyB) with h1 | h1
          · exact (Lit.neg_ne_self _ h1).elim
          · exact (hvar_ne (by simpa using congrArg Lit.var (Finset.mem_singleton.mp h1))).elim
        · exact Finset.mem_singleton.mp h
      · rintro rfl; exact ⟨hv_mem_A, hvn_mem_B⟩
    · ext y
      simp only [unitClause, Finset.mem_singleton, Finset.mem_union, Finset.mem_erase]
      constructor
      · rintro rfl
        rcases hlu_neg_in with hA | hB
        · exact Or.inl ⟨hv_ne_lun.symm, hA⟩
        · exact Or.inr ⟨hvn_ne_lun.symm, hB⟩
      · rintro (⟨hyv, hyA⟩ | ⟨hyvn, hyB⟩)
        · rcases Finset.mem_insert.mp (hA_sub hyA) with rfl | h
          · rfl
          · exact (hyv (Finset.mem_singleton.mp h)).elim
        · rcases Finset.mem_insert.mp (hB_sub hyB) with rfl | h
          · rfl
          · exact (hyvn (Finset.mem_singleton.mp h)).elim
  have hres2 : IsResolvent (unitClause lu) (unitClause lu.neg) emptyClause := by
    refine ⟨lu, ?_, ?_⟩
    · ext y
      simp only [unitClause, Finset.mem_filter, Finset.mem_singleton]
      constructor
      · exact And.left
      · rintro rfl; exact ⟨rfl, rfl⟩
    · ext y; simp [unitClause, emptyClause]
  exact ⟨lu, v, A, B, hvar_ne, hHeq, hv_mem_A, hA_sub, hvn_mem_B, hB_sub, hlu_neg_in, hres1, hres2⟩

/-! ### Lemma 5.2 (3-Clause Prime Implicate Structure Lemma) -/

/-- Set `K(G)` of variables appearing in BOTH polarities in `G`. -/
def clashVars {V : Type*} [DecidableEq V] (G : ClauseSet V) : Finset V :=
  G.vars.filter (fun w => ⟨w, true⟩ ∈ G.biUnion Clause.lits ∧ ⟨w, false⟩ ∈ G.biUnion Clause.lits)

/-- `G ⊨ {D}` iff `φ_D * G ∈ USAT`. -/
private lemma entails_singleton_iff_isUnsat_applyPartial_ofClauseNeg {V : Type*} [DecidableEq V]
    (G : ClauseSet V) (D : Clause V) :
    Entails G {D} ↔ IsUnsat (applyPartial (PartialAssign.ofClauseNeg D) G) := by
  unfold IsUnsat
  rw [isSat_applyPartial_iff]
  constructor
  · rintro hent ⟨τ, hext, hτG⟩
    rcases hent τ hτG D (Finset.mem_singleton_self D) with ⟨l, hlD, hle⟩
    have hnl : l.neg ∈ (PartialAssign.ofClauseNeg D).trueLits :=
      Finset.mem_image.mpr ⟨l, hlD, rfl⟩
    have hne := hext l.neg hnl
    rw [Lit.eval_neg, hle] at hne; exact absurd hne (by decide)
  · intro hno τ hτG C hC
    rw [Finset.mem_singleton] at hC; subst hC
    by_contra hnsD
    apply hno
    refine ⟨τ, fun x hx => ?_, hτG⟩
    rcases Finset.mem_image.mp hx with ⟨l, hlD, rfl⟩
    cases h : l.eval τ
    · simp [Lit.eval_neg, h]
    · exact (hnsD ⟨l, hlD, h⟩).elim

/-- Every entailed clause `D` of `G` admits an inclusion-minimal support `G₀ ⊆ G` with `G₀ ⊨ {D}`. -/
private lemma exists_min_support_entails {V : Type*} [DecidableEq V] {G : ClauseSet V} {D : Clause V}
    (hent : Entails G {D}) :
    ∃ G₀ : ClauseSet V, G₀ ⊆ G ∧ Entails G₀ {D} ∧ ∀ C ∈ G₀, ¬ Entails (G₀.erase C) {D} := by
  suffices ∀ n : ℕ, ∀ A : ClauseSet V, A.card ≤ n → Entails A {D} →
      ∃ G₀, G₀ ⊆ A ∧ Entails G₀ {D} ∧ ∀ C ∈ G₀, ¬ Entails (G₀.erase C) {D} from
    this G.card G le_rfl hent
  intro n
  induction n with
  | zero =>
    intro A hcard hA
    refine ⟨A, Finset.Subset.rfl, hA, fun C hCA => ?_⟩
    have h0 : A = ∅ := Finset.card_eq_zero.mp (Nat.le_zero.mp hcard)
    exact (Finset.notMem_empty C (h0 ▸ hCA)).elim
  | succ n ih =>
    intro A hcard hA
    by_cases hmin : ∀ C ∈ A, ¬ Entails (A.erase C) {D}
    · exact ⟨A, Finset.Subset.rfl, hA, hmin⟩
    · push Not at hmin
      rcases hmin with ⟨C, hCA, hAer⟩
      have hcard' : (A.erase C).card ≤ n := by rw [Finset.card_erase_of_mem hCA]; omega
      rcases ih (A.erase C) hcard' hAer with ⟨G₀, hG₀sub, hG₀ent, hG₀min⟩
      exact ⟨G₀, Finset.Subset.trans hG₀sub (Finset.erase_subset C A), hG₀ent, hG₀min⟩

/-- If `G₀` is a minimal support for `D`, then `H := φ_D * G₀` is a MUS of exact size `G₀.card`,
with no clause of `G₀` satisfied by `φ_D` and `φ_D.applyClause` injective on `G₀`. -/
private lemma min_support_applyPartial_isMUS {V : Type*} [DecidableEq V] {G₀ : ClauseSet V}
    {D : Clause V} (hent : Entails G₀ {D}) (hmin : ∀ C ∈ G₀, ¬ Entails (G₀.erase C) {D}) :
    let φD := PartialAssign.ofClauseNeg D
    (∀ C ∈ G₀, ¬ φD.satClause C) ∧
    Set.InjOn φD.applyClause (G₀ : Set (Clause V)) ∧
    IsMUS (applyPartial φD G₀) ∧
    (applyPartial φD G₀).card = G₀.card := by
  intro φD
  have hunsat : IsUnsat (applyPartial φD G₀) :=
    (entails_singleton_iff_isUnsat_applyPartial_ofClauseNeg G₀ D).mp hent
  have hns : ∀ C ∈ G₀, ¬ φD.satClause C := by
    intro C hCG₀ hsatC
    apply hmin C hCG₀
    rw [entails_singleton_iff_isUnsat_applyPartial_ofClauseNeg]
    have hEq : applyPartial φD (G₀.erase C) = applyPartial φD G₀ := by
      ext E; simp only [applyPartial, Finset.mem_image, Finset.mem_filter, Finset.mem_erase]
      constructor
      · rintro ⟨A, ⟨⟨_, hA⟩, hnsA⟩, rfl⟩; exact ⟨A, ⟨hA, hnsA⟩, rfl⟩
      · rintro ⟨A, ⟨hA, hnsA⟩, rfl⟩
        exact ⟨A, ⟨⟨fun h => hnsA (h ▸ hsatC), hA⟩, hnsA⟩, rfl⟩
    rwa [hEq]
  have hinj : Set.InjOn φD.applyClause (G₀ : Set (Clause V)) := by
    intro C₁ h₁ C₂ h₂ hEq
    by_contra hne
    apply hmin C₁ h₁
    rw [entails_singleton_iff_isUnsat_applyPartial_ofClauseNeg]
    have hEqS : applyPartial φD (G₀.erase C₁) = applyPartial φD G₀ := by
      ext E; simp only [applyPartial, Finset.mem_image, Finset.mem_filter, Finset.mem_erase]
      constructor
      · rintro ⟨A, ⟨⟨_, hA⟩, hnsA⟩, rfl⟩; exact ⟨A, ⟨hA, hnsA⟩, rfl⟩
      · rintro ⟨A, ⟨hA, hnsA⟩, rfl⟩
        by_cases hA1 : A = C₁
        · subst hA1; exact ⟨C₂, ⟨⟨Ne.symm hne, h₂⟩, hns C₂ h₂⟩, hEq.symm⟩
        · exact ⟨A, ⟨⟨hA1, hA⟩, hnsA⟩, rfl⟩
    rwa [hEqS]
  have hfilt : G₀.filter (fun C => ¬ φD.satClause C) = G₀ :=
    Finset.filter_true_of_mem hns
  have hcard : (applyPartial φD G₀).card = G₀.card := by
    unfold applyPartial; rw [hfilt, Finset.card_image_of_injOn hinj]
  have hmus : IsMUS (applyPartial φD G₀) := by
    refine ⟨hunsat, fun E hE => ?_⟩
    unfold applyPartial at hE; rw [hfilt] at hE
    rcases Finset.mem_image.mp hE with ⟨C, hCG₀, rfl⟩
    have hsub : (applyPartial φD G₀).erase (φD.applyClause C) = applyPartial φD (G₀.erase C) := by
      ext A
      simp only [applyPartial, hfilt, Finset.mem_erase, Finset.mem_image, Finset.mem_filter]
      constructor
      · rintro ⟨hne, B, hBG₀, rfl⟩
        refine ⟨B, ⟨⟨fun h => hne (h ▸ rfl), hBG₀⟩, hns B hBG₀⟩, rfl⟩
      · rintro ⟨B, ⟨⟨hBC, hBG₀⟩, _⟩, rfl⟩
        exact ⟨fun h => hBC (hinj hBG₀ hCG₀ h), B, hBG₀, rfl⟩
    rw [hsub]
    have hnot := hmin C hCG₀
    rw [entails_singleton_iff_isUnsat_applyPartial_ofClauseNeg] at hnot
    exact Classical.not_not.mp hnot
  exact ⟨hns, hinj, hmus, hcard⟩

/-- **Lemma 5.2 (`PROOF.md` §5 — 3-Clause Prime Implicate Structure Lemma):**
For every clause-set `G` with `G.card ≤ 3` (in particular every satisfiable `G` with `|G| ≤ 3`)
and every prime implicate `D` of `G`,
one of the following three mutually exclusive support-size cases holds:
1. (`s(D) = 1`): `D ∈ G`.
2. (`s(D) = 2`): `D ∉ G` and `∃ C₁ ∈ G, ∃ C₂ ∈ G, C₁ ≠ C₂ ∧ IsResolvent C₁ C₂ D`.
3. (`s(D) = 3`): `G.card = 3`, `D ∉ G`, `(∀ C₁ ∈ G, ∀ C₂ ∈ G, ¬ IsResolvent C₁ C₂ D)`,
   there exist distinct `C_a, C_b, C_c` with `G = {C_a, C_b, C_c}` and a resolvent `R` with
   `IsResolvent C_a C_b R`, `R ∉ G`, `IsResolvent R C_c D`, `D ∉ insert R G`, AND
   `D.lits = (G.biUnion Clause.lits).filter (fun l => l.var ∉ clashVars G)`.
In particular, `G` has **at most ONE** prime implicate of support size 3! -/
theorem lemma52_prime_implicate_three {V : Type*} [DecidableEq V] {G : ClauseSet V}
    (hGcard : G.card ≤ 3) {D : Clause V} (hDprime : IsPrimeImplicate G D) :
    (D ∈ G) ∨
    (D ∉ G ∧ ∃ C₁ ∈ G, ∃ C₂ ∈ G, C₁ ≠ C₂ ∧ IsResolvent C₁ C₂ D) ∨
    (G.card = 3 ∧ D ∉ G ∧ (∀ C₁ ∈ G, ∀ C₂ ∈ G, ¬ IsResolvent C₁ C₂ D) ∧
      ∃ (Ca Cb Cc R : Clause V),
        Ca ≠ Cb ∧ Ca ≠ Cc ∧ Cb ≠ Cc ∧ G = {Ca, Cb, Cc} ∧
        IsResolvent Ca Cb R ∧ R ∉ G ∧
        IsResolvent R Cc D ∧ D ∉ insert R G ∧
        D.lits = (G.biUnion Clause.lits).filter (fun l => l.var ∉ clashVars G)) := by
  by_cases hDinG : D ∈ G
  · exact Or.inl hDinG
  · by_cases hRes2 : ∃ C₁ ∈ G, ∃ C₂ ∈ G, C₁ ≠ C₂ ∧ IsResolvent C₁ C₂ D
    · exact Or.inr (Or.inl ⟨hDinG, hRes2⟩)
    · -- Must have support size 3!
      rcases exists_min_support_entails hDprime.1 with ⟨G₀, hG₀sub, hG₀ent, hG₀min⟩
      let φD := PartialAssign.ofClauseNeg D
      rcases min_support_applyPartial_isMUS hG₀ent hG₀min with ⟨hns, hinj, hHmus, hHcard⟩
      have hG₀card_le : G₀.card ≤ 3 := le_trans (Finset.card_le_card hG₀sub) hGcard
      have hHcard_le : (applyPartial φD G₀).card ≤ 3 := hHcard ▸ hG₀card_le
      have hG₀pos : 1 ≤ G₀.card := by
        by_contra h0
        have hG₀e : G₀ = ∅ := Finset.card_eq_zero.mp (by omega)
        rw [hG₀e] at hG₀ent
        have hDunsat : IsUnsat (applyPartial φD ∅) :=
          (entails_singleton_iff_isUnsat_applyPartial_ofClauseNeg ∅ D).mp hG₀ent
        exact hDunsat (by simp [applyPartial, isSat_empty])
      have h51 := lemma51_mus_le_three hHmus hHcard_le
      -- Rule out G₀.card = 1
      have hnot1 : G₀.card ≠ 1 := by
        intro hc1
        have hH1 : applyPartial φD G₀ = {emptyClause} := h51.1 (hHcard.trans hc1)
        rcases Finset.card_eq_one.mp hc1 with ⟨C, hCeq⟩
        have hCG₀ : C ∈ G₀ := hCeq.symm ▸ Finset.mem_singleton_self C
        have hC_emp : φD.applyClause C = emptyClause := by
          have : φD.applyClause C ∈ applyPartial φD G₀ :=
            Finset.mem_image.mpr ⟨C, Finset.mem_filter.mpr ⟨hCG₀, hns C hCG₀⟩, rfl⟩
          rw [hH1, Finset.mem_singleton] at this; exact this
        have hCsubD : C.lits ⊆ D.lits := by
          intro l hlC
          have hln : l.neg ∈ φD.trueLits := by
            by_contra hno
            have hm : l ∈ (φD.applyClause C).lits := Finset.mem_filter.mpr ⟨hlC, hno⟩
            rw [hC_emp] at hm; exact Finset.notMem_empty l hm
          rcases Finset.mem_image.mp hln with ⟨y, hyD, hyEq⟩
          exact Lit.neg_inj hyEq ▸ hyD
        have hEq : C = D := by
          by_contra hne
          have hss : C.lits ⊂ D.lits :=
            Finset.ssubset_iff_subset_ne.mpr ⟨hCsubD, fun h => hne (Clause.ext h)⟩
          exact hDprime.2 C hss (entails_of_subset (Finset.singleton_subset_iff.mpr (hG₀sub hCG₀)))
        exact hDinG (hEq ▸ hG₀sub hCG₀)
      -- Rule out G₀.card = 2
      have hnot2 : G₀.card ≠ 2 := by
        intro hc2
        rcases h51.2.1 (hHcard.trans hc2) with ⟨u, hH2⟩
        rcases Finset.card_eq_two.mp hc2 with ⟨C₁, C₂, hne12, hG₀eq⟩
        have h1G₀ : C₁ ∈ G₀ := hG₀eq.symm ▸ Finset.mem_insert_self C₁ {C₂}
        have h2G₀ : C₂ ∈ G₀ := hG₀eq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_singleton_self C₂)
        have hm1 : φD.applyClause C₁ ∈ ({unitClause u, unitClause u.neg} : ClauseSet V) := by
          rw [← hH2]; exact Finset.mem_image.mpr ⟨C₁, Finset.mem_filter.mpr ⟨h1G₀, hns C₁ h1G₀⟩, rfl⟩
        have hm2 : φD.applyClause C₂ ∈ ({unitClause u, unitClause u.neg} : ClauseSet V) := by
          rw [← hH2]; exact Finset.mem_image.mpr ⟨C₂, Finset.mem_filter.mpr ⟨h2G₀, hns C₂ h2G₀⟩, rfl⟩
        have hne' : φD.applyClause C₁ ≠ φD.applyClause C₂ := fun h => hne12 (hinj h1G₀ h2G₀ h)
        have hor : ∃ x : Lit V, φD.applyClause C₁ = unitClause x ∧ φD.applyClause C₂ = unitClause x.neg := by
          simp only [Finset.mem_insert, Finset.mem_singleton] at hm1 hm2
          rcases hm1 with h1 | h1 <;> rcases hm2 with h2 | h2
          · exact (hne' (h1.trans h2.symm)).elim
          · exact ⟨u, h1, h2⟩
          · exact ⟨u.neg, h1, by simpa using h2⟩
          · exact (hne' (h1.trans h2.symm)).elim
        rcases hor with ⟨x, hC₁x, hC₂x⟩
        have hx1' : x ∈ (φD.applyClause C₁).lits := by rw [hC₁x]; simp [unitClause]
        have hxn2' : x.neg ∈ (φD.applyClause C₂).lits := by rw [hC₂x]; simp [unitClause]
        have hx1 : x ∈ C₁.lits := Finset.mem_of_mem_filter x hx1'
        have hxn2 : x.neg ∈ C₂.lits := Finset.mem_of_mem_filter x.neg hxn2'
        have hother1 : ∀ y ∈ C₁.lits.erase x, y ∈ D.lits := by
          intro y hy
          rcases Finset.mem_erase.mp hy with ⟨hyx, hy1⟩
          have hnyφ : y.neg ∈ φD.trueLits := by
            by_contra hno
            have hm : y ∈ (φD.applyClause C₁).lits := Finset.mem_filter.mpr ⟨hy1, hno⟩
            rw [hC₁x] at hm; exact hyx (Finset.mem_singleton.mp hm)
          rcases Finset.mem_image.mp hnyφ with ⟨z, hzD, hzEq⟩
          exact Lit.neg_inj hzEq ▸ hzD
        have hother2 : ∀ y ∈ C₂.lits.erase x.neg, y ∈ D.lits := by
          intro y hy
          rcases Finset.mem_erase.mp hy with ⟨hyx, hy2⟩
          have hnyφ : y.neg ∈ φD.trueLits := by
            by_contra hno
            have hm : y ∈ (φD.applyClause C₂).lits := Finset.mem_filter.mpr ⟨hy2, hno⟩
            rw [hC₂x] at hm; exact hyx (Finset.mem_singleton.mp hm)
          rcases Finset.mem_image.mp hnyφ with ⟨z, hzD, hzEq⟩
          exact Lit.neg_inj hzEq ▸ hzD
        have hpiv : C₁.lits.filter (fun y => y.neg ∈ C₂.lits) = {x} := by
          ext y; simp only [Finset.mem_filter, Finset.mem_singleton]
          constructor
          · rintro ⟨hy1, hny2⟩
            by_contra hyx
            have h1D : y ∈ D.lits := hother1 y (Finset.mem_erase.mpr ⟨hyx, hy1⟩)
            have h2D : y.neg ∈ D.lits := hother2 y.neg (Finset.mem_erase.mpr ⟨fun h => hyx (Lit.neg_inj h), hny2⟩)
            exact D.nontaut y h1D h2D
          · rintro rfl; exact ⟨hx1, hxn2⟩
        let R := mkResolvent C₁ C₂ x hpiv
        have hRsubD : R.lits ⊆ D.lits := by
          intro y hyR
          simp only [R, mkResolvent, Finset.mem_union] at hyR
          rcases hyR with h | h
          · exact hother1 y h
          · exact hother2 y h
        have hRent : Entails G {R} :=
          entails_trans (entails_of_subset (Finset.insert_subset (hG₀sub h1G₀) (Finset.singleton_subset_iff.mpr (hG₀sub h2G₀))))
            (isResolvent_sound (isResolvent_mkResolvent hpiv))
        have hReqD : R = D := by
          by_contra hne
          exact hDprime.2 R (Finset.ssubset_iff_subset_ne.mpr ⟨hRsubD, fun h => hne (Clause.ext h)⟩) hRent
        exact hRes2 ⟨C₁, hG₀sub h1G₀, C₂, hG₀sub h2G₀, hne12, hReqD ▸ isResolvent_mkResolvent hpiv⟩
      -- Therefore G₀.card = 3, so G₀ = G!
      have hG₀3 : G₀.card = 3 := by omega
      have hG₀_le_G : G₀.card ≤ G.card := Finset.card_le_card hG₀sub
      have hG3 : G.card = 3 := by omega
      have hG₀eqG : G₀ = G := Finset.eq_of_subset_of_card_le hG₀sub (by omega)
      rw [hG₀eqG] at hns hinj hHmus hHcard hG₀ent hG₀min hG₀card_le hHcard_le h51 hG₀3
      rcases h51.2.2 (hHcard.trans hG₀3) with
        ⟨lu, v, Ha, Hb, hvar_ne, hHeq, hvHa, hHa_sub, hvnHb, hHb_sub, hlun_in, hres_ab, _⟩
      -- Recover unique Cc, Ca, Cb ∈ G mapping to unitClause lu, Ha, Hb under φD.applyClause
      have hfiltG : G.filter (fun C => ¬ φD.satClause C) = G := Finset.filter_true_of_mem hns
      have hmem_pre : ∀ E ∈ applyPartial φD G, ∃ C ∈ G, φD.applyClause C = E := by
        intro E hE
        unfold applyPartial at hE; rw [hfiltG] at hE
        exact Finset.mem_image.mp hE
      rcases hmem_pre (unitClause lu) (hHeq.symm ▸ Finset.mem_insert_self _ _) with ⟨Cc, hCcG, hCc_ap⟩
      rcases hmem_pre Ha (hHeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_insert_self _ _)) with ⟨Ca, hCaG, hCa_ap⟩
      rcases hmem_pre Hb (hHeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self _))) with ⟨Cb, hCbG, hCb_ap⟩
      have hH_card3 : ({unitClause lu, Ha, Hb} : ClauseSet V).card = 3 := by rw [← hHeq]; omega
      have h1_ne_a : unitClause lu ≠ Ha := by
        intro heq; rw [heq, Finset.insert_idem] at hH_card3
        have := Finset.card_insert_le Ha {Hb}; simp only [Finset.card_singleton] at this; omega
      have h1_ne_b : unitClause lu ≠ Hb := by
        intro heq
        rw [heq, Finset.insert_comm Hb Ha, Finset.insert_eq_of_mem (Finset.mem_singleton_self Hb)] at hH_card3
        have := Finset.card_insert_le Ha {Hb}; simp only [Finset.card_singleton] at this; omega
      have ha_ne_b : Ha ≠ Hb := by
        intro heq
        rw [heq, Finset.insert_eq_of_mem (Finset.mem_singleton_self Hb)] at hH_card3
        have := Finset.card_insert_le (unitClause lu) {Hb}; simp only [Finset.card_singleton] at this; omega
      have hCa_ne_Cb : Ca ≠ Cb := fun h => ha_ne_b (hCa_ap.symm.trans ((congrArg _ h).trans hCb_ap))
      have hCa_ne_Cc : Ca ≠ Cc := fun h => h1_ne_a (hCc_ap.symm.trans ((congrArg _ h.symm).trans hCa_ap))
      have hCb_ne_Cc : Cb ≠ Cc := fun h => h1_ne_b (hCc_ap.symm.trans ((congrArg _ h.symm).trans hCb_ap))
      have hGeq : G = {Ca, Cb, Cc} := by
        have hsub : ({Ca, Cb, Cc} : ClauseSet V) ⊆ G := by
          intro X hX; simp only [Finset.mem_insert, Finset.mem_singleton] at hX
          rcases hX with rfl | rfl | rfl; exact hCaG; exact hCbG; exact hCcG
        have hc3 : ({Ca, Cb, Cc} : ClauseSet V).card = 3 := by
          rw [Finset.card_insert_of_notMem (by simp [hCa_ne_Cb, hCa_ne_Cc]),
              Finset.card_pair hCb_ne_Cc]
        exact (Finset.eq_of_subset_of_card_le hsub (by omega)).symm
      -- Key literal facts: any literal in Ca, Cb, Cc with var ∉ {lu.var, v.var} belongs to D!
      have hlu_not_D : lu.var ∉ D.vars := by
        intro hv
        rcases Finset.mem_image.mp hv with ⟨y, hyD, hyv⟩
        have hlu_in_Cc : lu ∈ Cc.lits :=
          Finset.mem_of_mem_filter lu (show lu ∈ (φD.applyClause Cc).lits by rw [hCc_ap]; simp [unitClause])
        rcases Lit.eq_or_eq_neg_of_var_eq hyv with hy_eq | hy_eq
        · have : lu.neg ∈ φD.trueLits := Finset.mem_image.mpr ⟨y, hyD, by rw [hy_eq]⟩
          have hmem : lu ∈ (φD.applyClause Cc).lits := by rw [hCc_ap]; simp [unitClause]
          exact (Finset.mem_filter.mp hmem).2 this
        · exact hns Cc hCcG ⟨lu, hlu_in_Cc, Finset.mem_image.mpr ⟨y, hyD, by rw [hy_eq, Lit.neg_neg]⟩⟩
      have hv_not_D : v.var ∉ D.vars := by
        intro hv
        rcases Finset.mem_image.mp hv with ⟨y, hyD, hyv⟩
        have hv_in_Ca : v ∈ Ca.lits :=
          Finset.mem_of_mem_filter v (show v ∈ (φD.applyClause Ca).lits by rw [hCa_ap]; exact hvHa)
        rcases Lit.eq_or_eq_neg_of_var_eq hyv with hy_eq | hy_eq
        · have hmem : v ∈ (φD.applyClause Ca).lits := by rw [hCa_ap]; exact hvHa
          exact (Finset.mem_filter.mp hmem).2 (Finset.mem_image.mpr ⟨y, hyD, by rw [hy_eq]⟩)
        · exact hns Ca hCaG ⟨v, hv_in_Ca, Finset.mem_image.mpr ⟨y, hyD, by rw [hy_eq, Lit.neg_neg]⟩⟩
      have hlit_in_D : ∀ C ∈ G, ∀ l ∈ C.lits, l.var ≠ lu.var → l.var ≠ v.var → l ∈ D.lits := by
        intro C hCG l hlC hlu_ne hv_ne
        have hnlφ : l.neg ∈ φD.trueLits := by
          by_contra hno
          have hmem : l ∈ (φD.applyClause C).lits := Finset.mem_filter.mpr ⟨hlC, hno⟩
          rw [hGeq, Finset.mem_insert, Finset.mem_insert, Finset.mem_singleton] at hCG
          rcases hCG with rfl | rfl | rfl
          · rw [hCa_ap] at hmem
            rcases Finset.mem_insert.mp (hHa_sub hmem) with rfl | h
            · exact hlu_ne rfl
            · exact hv_ne (congrArg Lit.var (Finset.mem_singleton.mp h))
          · rw [hCb_ap] at hmem
            rcases Finset.mem_insert.mp (hHb_sub hmem) with rfl | h
            · exact hlu_ne rfl
            · exact hv_ne ((congrArg Lit.var (Finset.mem_singleton.mp h)).trans (Lit.neg_var v))
          · rw [hCc_ap] at hmem
            exact hlu_ne (congrArg Lit.var (Finset.mem_singleton.mp hmem))
        rcases Finset.mem_image.mp hnlφ with ⟨y, hyD, hyEq⟩
        exact Lit.neg_inj hyEq ▸ hyD
      have hlu_Cc : lu ∈ Cc.lits :=
        Finset.mem_of_mem_filter lu (show lu ∈ (φD.applyClause Cc).lits by rw [hCc_ap]; simp [unitClause])
      have hv_Ca : v ∈ Ca.lits :=
        Finset.mem_of_mem_filter v (show v ∈ (φD.applyClause Ca).lits by rw [hCa_ap]; exact hvHa)
      have hvn_Cb : v.neg ∈ Cb.lits :=
        Finset.mem_of_mem_filter v.neg (show v.neg ∈ (φD.applyClause Cb).lits by rw [hCb_ap]; exact hvnHb)
      have hlun_in_ab : lu.neg ∈ Ca.lits ∨ lu.neg ∈ Cb.lits := by
        rcases hlun_in with h | h
        · exact Or.inl (Finset.mem_of_mem_filter lu.neg (show lu.neg ∈ (φD.applyClause Ca).lits by rw [hCa_ap]; exact h))
        · exact Or.inr (Finset.mem_of_mem_filter lu.neg (show lu.neg ∈ (φD.applyClause Cb).lits by rw [hCb_ap]; exact h))
      have hlu_not_Ca : lu ∉ Ca.lits := by
        intro h
        have hmem : lu ∈ (φD.applyClause Ca).lits := Finset.mem_filter.mpr ⟨h, fun hφ => by
          rcases Finset.mem_image.mp hφ with ⟨y, hyD, hyEq⟩
          exact hlu_not_D (Finset.mem_image.mpr ⟨y, hyD, congrArg Lit.var (Lit.neg_inj hyEq)⟩)⟩
        rw [hCa_ap] at hmem
        rcases Finset.mem_insert.mp (hHa_sub hmem) with h1 | h1
        · exact Lit.neg_ne_self lu h1.symm
        · exact hvar_ne (congrArg Lit.var (Finset.mem_singleton.mp h1))
      have hlu_not_Cb : lu ∉ Cb.lits := by
        intro h
        have hmem : lu ∈ (φD.applyClause Cb).lits := Finset.mem_filter.mpr ⟨h, fun hφ => by
          rcases Finset.mem_image.mp hφ with ⟨y, hyD, hyEq⟩
          exact hlu_not_D (Finset.mem_image.mpr ⟨y, hyD, congrArg Lit.var (Lit.neg_inj hyEq)⟩)⟩
        rw [hCb_ap] at hmem
        rcases Finset.mem_insert.mp (hHb_sub hmem) with h1 | h1
        · exact Lit.neg_ne_self lu h1.symm
        · exact hvar_ne ((congrArg Lit.var (Finset.mem_singleton.mp h1)).trans (Lit.neg_var v))
      have hv_not_Cc : v ∉ Cc.lits ∧ v.neg ∉ Cc.lits := by
        constructor <;> intro h
        · have hmem : v ∈ (φD.applyClause Cc).lits := Finset.mem_filter.mpr ⟨h, fun hφ => by
            rcases Finset.mem_image.mp hφ with ⟨y, hyD, hyEq⟩
            exact hv_not_D (Finset.mem_image.mpr ⟨y, hyD, congrArg Lit.var (Lit.neg_inj hyEq)⟩)⟩
          rw [hCc_ap] at hmem
          exact hvar_ne (congrArg Lit.var (Finset.mem_singleton.mp hmem)).symm
        · have hmem : v.neg ∈ (φD.applyClause Cc).lits := Finset.mem_filter.mpr ⟨h, fun hφ => by
            rcases Finset.mem_image.mp hφ with ⟨y, hyD, hyEq⟩
            exact hv_not_D (Finset.mem_image.mpr ⟨y, hyD, (congrArg Lit.var (Lit.neg_inj hyEq)).trans (Lit.neg_var v)⟩)⟩
          rw [hCc_ap] at hmem
          exact hvar_ne (congrArg Lit.var (Finset.mem_singleton.mp hmem)).symm
      -- Exact clashVars G = {lu.var, v.var}
      have hK_eq : clashVars G = {lu.var, v.var} := by
        have hpair : ∀ l : Lit V, l ∈ G.biUnion Clause.lits → l.neg ∈ G.biUnion Clause.lits →
            (⟨l.var, true⟩ : Lit V) ∈ G.biUnion Clause.lits ∧ (⟨l.var, false⟩ : Lit V) ∈ G.biUnion Clause.lits := by
          rintro ⟨w, p⟩ h1 h2
          cases p
          · exact ⟨h2, h1⟩
          · exact ⟨h1, h2⟩
        ext w
        simp only [clashVars, Finset.mem_filter, Finset.mem_insert, Finset.mem_singleton]
        constructor
        · rintro ⟨_, hwt, hwf⟩
          by_contra hnot
          push Not at hnot
          rcases Finset.mem_biUnion.mp hwt with ⟨Ct, hCtG, hlt⟩
          rcases Finset.mem_biUnion.mp hwf with ⟨Cf, hCfG, hlf⟩
          have htD : (⟨w, true⟩ : Lit V) ∈ D.lits := hlit_in_D Ct hCtG _ hlt hnot.1 hnot.2
          have hfD : (⟨w, false⟩ : Lit V) ∈ D.lits := hlit_in_D Cf hCfG _ hlf hnot.1 hnot.2
          exact D.nontaut ⟨w, true⟩ htD hfD
        · rintro (rfl | rfl)
          · have h1 : lu ∈ G.biUnion Clause.lits := Finset.mem_biUnion.mpr ⟨Cc, hCcG, hlu_Cc⟩
            have h2 : lu.neg ∈ G.biUnion Clause.lits := by
              rcases hlun_in_ab with h | h
              · exact Finset.mem_biUnion.mpr ⟨Ca, hCaG, h⟩
              · exact Finset.mem_biUnion.mpr ⟨Cb, hCbG, h⟩
            exact ⟨Finset.mem_biUnion.mpr ⟨Cc, hCcG, Finset.mem_image.mpr ⟨lu, hlu_Cc, rfl⟩⟩, hpair lu h1 h2⟩
          · have h1 : v ∈ G.biUnion Clause.lits := Finset.mem_biUnion.mpr ⟨Ca, hCaG, hv_Ca⟩
            have h2 : v.neg ∈ G.biUnion Clause.lits := Finset.mem_biUnion.mpr ⟨Cb, hCbG, hvn_Cb⟩
            exact ⟨Finset.mem_biUnion.mpr ⟨Ca, hCaG, Finset.mem_image.mpr ⟨v, hv_Ca, rfl⟩⟩, hpair v h1 h2⟩
      -- Step 1: R = Ca ⋄_v Cb
      have hpiv1 : Ca.lits.filter (fun y => y.neg ∈ Cb.lits) = {v} := by
        ext y; simp only [Finset.mem_filter, Finset.mem_singleton]
        constructor
        · rintro ⟨hyA, hnyB⟩
          by_cases hyv : y.var = v.var
          · exact Ca.eq_of_mem_of_var_eq hyA hv_Ca hyv
          · by_cases hylu : y.var = lu.var
            · rcases Lit.eq_or_eq_neg_of_var_eq hylu with rfl | rfl
              · exact (hlu_not_Ca hyA).elim
              · exact (hlu_not_Cb (by simpa using hnyB)).elim
            · have h1D := hlit_in_D Ca hCaG y hyA hylu hyv
              have h2D := hlit_in_D Cb hCbG y.neg hnyB hylu hyv
              exact (D.nontaut y h1D h2D).elim
        · rintro rfl; exact ⟨hv_Ca, hvn_Cb⟩
      let R := mkResolvent Ca Cb v hpiv1
      have hR_not_G : R ∉ G := by
        intro hRG
        rw [hGeq, Finset.mem_insert, Finset.mem_insert, Finset.mem_singleton] at hRG
        rcases hRG with h1 | h2 | h3
        · have hvR : v ∈ R.lits := h1.symm ▸ hv_Ca
          simp only [R, mkResolvent, Finset.mem_union, Finset.mem_erase] at hvR
          rcases hvR with ⟨hne, _⟩ | ⟨_, hvB⟩
          · exact hne rfl
          · exact Cb.nontaut v hvB hvn_Cb
        · have hvnR : v.neg ∈ R.lits := h2.symm ▸ hvn_Cb
          simp only [R, mkResolvent, Finset.mem_union, Finset.mem_erase] at hvnR
          rcases hvnR with ⟨_, hvnA⟩ | ⟨hne, _⟩
          · exact Ca.nontaut v hv_Ca hvnA
          · exact hne rfl
        · have hluR : lu ∈ R.lits := h3.symm ▸ hlu_Cc
          simp only [R, mkResolvent, Finset.mem_union, Finset.mem_erase] at hluR
          rcases hluR with ⟨_, hA⟩ | ⟨_, hB⟩
          · exact hlu_not_Ca hA
          · exact hlu_not_Cb hB
      -- Step 2: R ⋄_{lu.neg} Cc = D!
      have hlun_R : lu.neg ∈ R.lits := by
        simp only [R, mkResolvent, Finset.mem_union, Finset.mem_erase]
        rcases hlun_in_ab with hA | hB
        · exact Or.inl ⟨fun h => hvar_ne ((Lit.neg_var lu).symm.trans (congrArg Lit.var h)), hA⟩
        · exact Or.inr ⟨fun h => hvar_ne (by simpa using congrArg Lit.var h), hB⟩
      have hpiv2 : R.lits.filter (fun y => y.neg ∈ Cc.lits) = {lu.neg} := by
        ext y; simp only [Finset.mem_filter, Finset.mem_singleton]
        constructor
        · rintro ⟨hyR, hnyC⟩
          by_cases hylu : y.var = lu.var
          · exact R.eq_of_mem_of_var_eq hyR hlun_R hylu
          · by_cases hyv : y.var = v.var
            · rcases Lit.eq_or_eq_neg_of_var_eq hyv with rfl | rfl
              · exact (hv_not_Cc.2 hnyC).elim
              · exact (hv_not_Cc.1 (by simpa using hnyC)).elim
            · have h1D : y ∈ D.lits := by
                simp only [R, mkResolvent, Finset.mem_union, Finset.mem_erase] at hyR
                rcases hyR with ⟨_, hyA⟩ | ⟨_, hyB⟩
                · exact hlit_in_D Ca hCaG y hyA hylu hyv
                · exact hlit_in_D Cb hCbG y hyB hylu hyv
              have h2D := hlit_in_D Cc hCcG y.neg hnyC hylu hyv
              exact (D.nontaut y h1D h2D).elim
        · rintro rfl; exact ⟨hlun_R, by simpa using hlu_Cc⟩
      let D' := mkResolvent R Cc lu.neg hpiv2
      have hD'_lits : D'.lits = (G.biUnion Clause.lits).filter (fun l => l.var ∉ clashVars G) := by
        ext y
        simp only [D', R, mkResolvent, hK_eq, Finset.mem_union, Finset.mem_erase, Finset.mem_filter,
          Finset.mem_biUnion, Finset.mem_insert, Finset.mem_singleton, not_or, Lit.neg_neg]
        constructor
        · rintro (⟨hyln, ⟨hyv, hyA⟩ | ⟨hyvn, hyB⟩⟩ | ⟨hyl, hyC⟩)
          · have hneq_lu : y.var ≠ lu.var := fun hv => by
              rcases Lit.eq_or_eq_neg_of_var_eq hv with rfl | rfl
              · exact hlu_not_Ca hyA
              · exact hyln rfl
            have hneq_v : y.var ≠ v.var := fun hv => by
              rcases Lit.eq_or_eq_neg_of_var_eq hv with rfl | rfl
              · exact hyv rfl
              · exact Ca.nontaut v hv_Ca hyA
            exact ⟨⟨Ca, hCaG, hyA⟩, hneq_lu, hneq_v⟩
          · have hneq_lu : y.var ≠ lu.var := fun hv => by
              rcases Lit.eq_or_eq_neg_of_var_eq hv with rfl | rfl
              · exact hlu_not_Cb hyB
              · exact hyln rfl
            have hneq_v : y.var ≠ v.var := fun hv => by
              rcases Lit.eq_or_eq_neg_of_var_eq hv with h1 | h1
              · exact Cb.nontaut v (h1 ▸ hyB) hvn_Cb
              · exact hyvn h1
            exact ⟨⟨Cb, hCbG, hyB⟩, hneq_lu, hneq_v⟩
          · have hneq_lu : y.var ≠ lu.var := fun hv => by
              rcases Lit.eq_or_eq_neg_of_var_eq hv with rfl | rfl
              · exact hyl rfl
              · exact Cc.nontaut lu hlu_Cc hyC
            have hneq_v : y.var ≠ v.var := fun hv => by
              rcases Lit.eq_or_eq_neg_of_var_eq hv with rfl | rfl
              · exact hv_not_Cc.1 hyC
              · exact hv_not_Cc.2 hyC
            exact ⟨⟨Cc, hCcG, hyC⟩, hneq_lu, hneq_v⟩
        · rintro ⟨⟨C, hCG, hyC⟩, hneq_lu, hneq_v⟩
          rw [hGeq, Finset.mem_insert, Finset.mem_insert, Finset.mem_singleton] at hCG
          rcases hCG with rfl | rfl | rfl
          · exact Or.inl ⟨fun h => hneq_lu ((congrArg Lit.var h).trans (Lit.neg_var lu)),
              Or.inl ⟨fun h => hneq_v (congrArg Lit.var h), hyC⟩⟩
          · exact Or.inl ⟨fun h => hneq_lu ((congrArg Lit.var h).trans (Lit.neg_var lu)),
              Or.inr ⟨fun h => hneq_v ((congrArg Lit.var h).trans (Lit.neg_var v)), hyC⟩⟩
          · exact Or.inr ⟨fun h => hneq_lu (congrArg Lit.var h), hyC⟩
      have hD'_sub_D : D'.lits ⊆ D.lits := by
        intro y hy
        rw [hD'_lits, hK_eq, Finset.mem_filter] at hy
        rcases Finset.mem_biUnion.mp hy.1 with ⟨C, hCG, hyC⟩
        have hnot : y.var ≠ lu.var ∧ y.var ≠ v.var := by simpa using hy.2
        exact hlit_in_D C hCG y hyC hnot.1 hnot.2
      have hD'_ent : Entails G {D'} := by
        have hRent : Entails G {R} :=
          entails_trans (entails_of_subset (Finset.insert_subset hCaG (Finset.singleton_subset_iff.mpr hCbG)))
            (isResolvent_sound (isResolvent_mkResolvent hpiv1))
        intro τ hτ
        refine isResolvent_sound (isResolvent_mkResolvent hpiv2) τ (fun E hE => ?_)
        simp only [Finset.mem_insert, Finset.mem_singleton] at hE
        rcases hE with hE | hE
        · rw [hE]; exact hRent τ hτ R (Finset.mem_singleton_self R)
        · rw [hE]; exact hτ Cc hCcG
      have hD'_eq_D : D' = D := by
        by_contra hne
        exact hDprime.2 D' (Finset.ssubset_iff_subset_ne.mpr ⟨hD'_sub_D, fun h => hne (Clause.ext h)⟩) hD'_ent
      have hD_not_ins : D ∉ insert R G := by
        simp only [Finset.mem_insert, not_or]
        refine ⟨?_, hDinG⟩
        intro hEq
        have hlun_D : lu.neg ∈ D.lits := hEq.symm ▸ hlun_R
        exact hlu_not_D (Finset.mem_image.mpr ⟨lu.neg, hlun_D, rfl⟩)
      have hno_res2 : ∀ C₁ ∈ G, ∀ C₂ ∈ G, ¬ IsResolvent C₁ C₂ D := by
        intro C₁ h1 C₂ h2 hR
        by_cases h12 : C₁ = C₂
        · subst h12
          rcases hR with ⟨x, hpiv, _⟩
          have hm : x ∈ C₁.lits.filter (fun l => l.neg ∈ C₁.lits) := by rw [hpiv]; simp
          rcases Finset.mem_filter.mp hm with ⟨h1', h2'⟩
          exact C₁.nontaut x h1' h2'
        · exact hRes2 ⟨C₁, h1, C₂, h2, h12, hR⟩
      exact Or.inr (Or.inr ⟨hG3, hDinG, hno_res2, Ca, Cb, Cc, R, hCa_ne_Cb, hCa_ne_Cc, hCb_ne_Cc,
        hGeq, isResolvent_mkResolvent hpiv1, hR_not_G, hD'_eq_D ▸ isResolvent_mkResolvent hpiv2,
        hD_not_ins, hD'_eq_D ▸ hD'_lits⟩)

/-! ### Step 1 of Theorem 3: Self-Contained Prime-Implicate Normalization (`(R1)–(R4)`) -/

/-- Helper: download a list of clauses one-by-one starting from memory `M`. -/
private def downloadList {V : Type*} [DecidableEq V] (M : ClauseSet V) :
    List (Clause V) → List (ClauseSet V)
  | [] => [M]
  | C :: cs => M :: downloadList (insert C M) cs

private lemma downloadList_head? {V : Type*} [DecidableEq V] (M : ClauseSet V) (cs : List (Clause V)) :
    (downloadList M cs).head? = some M := by
  cases cs <;> rfl

private lemma downloadList_length {V : Type*} [DecidableEq V] (M : ClauseSet V) (cs : List (Clause V)) :
    (downloadList M cs).length = cs.length + 1 := by
  induction cs generalizing M with
  | nil => rfl
  | cons C cs ih => simp [downloadList, ih]

private lemma downloadList_getLast? {V : Type*} [DecidableEq V] (M : ClauseSet V) (cs : List (Clause V)) :
    (downloadList M cs).getLast? = some (M ∪ cs.toFinset) := by
  induction cs generalizing M with
  | nil => simp [downloadList]
  | cons C cs ih =>
    have hne : downloadList (insert C M) cs ≠ [] :=
      List.ne_nil_of_length_pos (by rw [downloadList_length]; omega)
    simp only [downloadList, List.getLast?_cons_of_ne_nil hne, ih]
    congr 1; ext D; simp only [Finset.mem_union, Finset.mem_insert, List.mem_toFinset, List.mem_cons]; tauto

private lemma downloadList_mem_subset {V : Type*} [DecidableEq V] (M : ClauseSet V) (cs : List (Clause V)) :
    ∀ S ∈ downloadList M cs, S ⊆ M ∪ cs.toFinset := by
  induction cs generalizing M with
  | nil =>
    intro S hS; simp only [downloadList, List.mem_singleton] at hS; subst hS; simp
  | cons C cs ih =>
    intro S hS
    simp only [downloadList, List.mem_cons] at hS
    rcases hS with rfl | hS'
    · exact Finset.subset_union_left
    · have hsub := ih (insert C M) S hS'
      intro D hD
      have := hsub hD
      simp only [Finset.mem_union, Finset.mem_insert, List.mem_toFinset, List.mem_cons] at this ⊢
      tauto

private lemma downloadList_isChain {V : Type*} [DecidableEq V] {F : ClauseSet V}
    (M : ClauseSet V) (cs : List (Clause V)) (hcs : ∀ C ∈ cs, C ∈ F) :
    (downloadList M cs).IsChain (SemStep F) := by
  induction cs generalizing M with
  | nil => simp [downloadList]
  | cons C cs ih =>
    have hrest := ih (insert C M) (fun D hD => hcs D (List.mem_cons_of_mem _ hD))
    cases cs with
    | nil =>
      simp only [downloadList, List.isChain_cons_cons, List.isChain_singleton, and_true]
      exact Or.inr ⟨C, hcs C (List.mem_cons_self ..), rfl⟩
    | cons C' cs' =>
      simp only [downloadList, List.isChain_cons_cons] at hrest ⊢
      exact ⟨Or.inr ⟨C, hcs C (List.mem_cons_self ..), rfl⟩, hrest⟩

/-- Helper: glue two `IsChain R` lists where `s₁.getLast? = some B`, `s₂.head? = some C`, and `R B C`. -/
private lemma isChain_append_of_rel {α : Type*} {R : α → α → Prop} {s₁ s₂ : List α}
    (h₁ : s₁.IsChain R) (h₂ : s₂.IsChain R)
    (hlink : ∀ x, s₁.getLast? = some x → ∀ y, s₂.head? = some y → R x y) :
    (s₁ ++ s₂).IsChain R := by
  rw [List.isChain_append]
  refine ⟨h₁, h₂, fun x hx y hy => ?_⟩
  rw [Option.mem_def] at hx hy
  exact hlink x hx y hy

/-- Helper `(R1)–(R3)` shrink step: either produces a strictly shorter `IsCompleteSemSeq F 3`
or certifies that `seq` has no early UNSAT, no no-op, no consecutive inferences, and no pure-subset step. -/
private lemma tryShrink_semSeq3 {V : Type*} [DecidableEq V] {F : ClauseSet V}
    (seq : List (ClauseSet V)) (hcomp : IsCompleteSemSeq F 3 seq) :
    (∃ seq₁ : List (ClauseSet V), seq₁.length < seq.length ∧ IsCompleteSemSeq F 3 seq₁) ∨
    (seq.length ≥ 2 ∧
     seq.head? = some ∅ ∧
     (∀ i (hi : i < seq.length), (seq[i]'hi).card ≤ 3) ∧
     (∀ i (hi : i + 1 < seq.length), IsSat (seq[i]' (by omega))) ∧
     (∀ (hpos : 0 < seq.length), IsUnsat (seq[seq.length - 1]' (by omega))) ∧
     (∀ i (hi : i + 1 < seq.length),
       (Entails (seq[i]' (by omega)) (seq[i + 1]'hi) ∧ ¬ (seq[i + 1]'hi ⊆ seq[i]' (by omega))) ∨
       (∃ C ∈ F, C ∉ seq[i]' (by omega) ∧ seq[i + 1]'hi = insert C (seq[i]' (by omega)))) ∧
     (∀ i (hi : i + 2 < seq.length),
       (∃ C ∈ F, C ∉ seq[i]' (by omega) ∧ seq[i + 1]' (by omega) = insert C (seq[i]' (by omega))) ∨
       (∃ C ∈ F, C ∉ seq[i + 1]' (by omega) ∧ seq[i + 2]'hi = insert C (seq[i + 1]' (by omega))))) := by
  rcases hcomp with ⟨hhead, ⟨Mend, hlast, hunsat⟩, hcard, hchain⟩
  have hpos : 0 < seq.length := by cases seq <;> simp at hhead ⊢
  have hge2 : 2 ≤ seq.length := by
    by_contra hlt
    have h1 : seq.length = 1 := by omega
    rcases List.length_eq_one_iff.mp h1 with ⟨M₀, rfl⟩
    simp only [List.head?_cons, Option.some.injEq] at hhead
    simp only [List.getLast?_singleton, Option.some.injEq] at hlast
    subst hhead; subst hlast
    exact hunsat isSat_empty
  have hstep_idx : ∀ i (hi : i + 1 < seq.length), SemStep F (seq[i]' (by omega)) (seq[i + 1]'hi) :=
    fun i hi => List.isChain_iff_getElem.mp hchain i hi
  -- (R1) Early UNSAT
  by_cases hearly : ∃ i, ∃ hi : i + 1 < seq.length, IsUnsat (seq[i]' (by omega))
  · rcases hearly with ⟨i, hi, hiu⟩
    let seq₁ := seq.take (i + 1)
    have hlen₁ : seq₁.length = i + 1 := List.length_take_of_le (by omega)
    refine Or.inl ⟨seq₁, by omega, ?_, ⟨seq[i]' (by omega), ?_, hiu⟩, ?_, hchain.take (i + 1)⟩
    · cases seq with | nil => simp at hhead | cons a r => simpa [seq₁] using hhead
    · rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))]
      congr 1; rw [List.getLast_eq_getElem]; simp [seq₁, hlen₁]
    · intro M hM; exact hcard M (List.mem_of_mem_take hM)
  push Not at hearly
  -- (R2a) No-op seq[i] = seq[i+1]
  by_cases hnoop : ∃ i, ∃ hi : i + 1 < seq.length, seq[i]' (by omega) = seq[i + 1]'hi
  · rcases hnoop with ⟨i, hi, hEq⟩
    let seq₁ := seq.eraseIdx (i + 1)
    have hlen₁ : seq₁.length = seq.length - 1 := List.length_eraseIdx_of_lt hi
    refine Or.inl ⟨seq₁, by omega, ?_, ⟨Mend, ?_, hunsat⟩, ?_, ?_⟩
    · cases seq with | nil => simp at hhead | cons a r => simpa [seq₁] using hhead
    · rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))]
      rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
      simp only [Option.some.injEq] at hlast ⊢
      rw [List.getLast_eq_getElem] at hlast ⊢
      by_cases hlast_eq : i + 1 = seq.length - 1
      · have hlt_idx : seq₁.length - 1 < i + 1 := by omega
        have : seq₁[seq₁.length - 1]'(by omega) = seq[i]'(by omega) := by
          dsimp only [seq₁]; rw [getElem_eraseIdx_lt seq (i + 1) _ _ hlt_idx]; congr 1; omega
        rw [this, hEq]; convert hlast using 2
      · have hge_idx : i + 1 ≤ seq₁.length - 1 := by omega
        have : seq₁[seq₁.length - 1]'(by omega) = seq[seq.length - 1]'(by omega) := by
          dsimp only [seq₁]; rw [getElem_eraseIdx_ge seq (i + 1) _ _ hge_idx]; congr 1; omega
        rw [this]; exact hlast
    · intro M hM; exact hcard M (List.mem_of_mem_eraseIdx hM)
    · rw [List.isChain_iff_getElem]
      intro j hj
      by_cases hji : j < i
      · dsimp only [seq₁]
        rw [getElem_eraseIdx_lt seq (i + 1) j _ (by omega),
          getElem_eraseIdx_lt seq (i + 1) (j + 1) _ (by omega)]
        exact hstep_idx j (by omega)
      · by_cases hjeq : j = i
        · subst j; dsimp only [seq₁]
          rw [getElem_eraseIdx_lt seq (i + 1) i _ (by omega),
            getElem_eraseIdx_ge seq (i + 1) (i + 1) _ (by omega)]
          rw [hEq]; exact hstep_idx (i + 1) (by omega)
        · dsimp only [seq₁]
          rw [getElem_eraseIdx_ge seq (i + 1) j _ (by omega),
            getElem_eraseIdx_ge seq (i + 1) (j + 1) _ (by omega)]
          exact hstep_idx (j + 1) (by omega)
  push Not at hnoop
  -- (R2b) Consecutive inferences
  by_cases hconsec : ∃ i, ∃ hi : i + 2 < seq.length,
      Entails (seq[i]' (by omega)) (seq[i + 1]' (by omega)) ∧
      Entails (seq[i + 1]' (by omega)) (seq[i + 2]'hi)
  · rcases hconsec with ⟨i, hi, hent₁, hent₂⟩
    let seq₁ := seq.eraseIdx (i + 1)
    have hlen₁ : seq₁.length = seq.length - 1 := List.length_eraseIdx_of_lt (by omega)
    refine Or.inl ⟨seq₁, by omega, ?_, ⟨Mend, ?_, hunsat⟩, ?_, ?_⟩
    · cases seq with | nil => simp at hhead | cons a r => simpa [seq₁] using hhead
    · rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))]
      rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
      simp only [Option.some.injEq] at hlast ⊢
      rw [List.getLast_eq_getElem] at hlast ⊢
      have hge_idx : i + 1 ≤ seq₁.length - 1 := by omega
      have : seq₁[seq₁.length - 1]'(by omega) = seq[seq.length - 1]'(by omega) := by
        dsimp only [seq₁]; rw [getElem_eraseIdx_ge seq (i + 1) _ _ hge_idx]; congr 1; omega
      rw [this]; exact hlast
    · intro M hM; exact hcard M (List.mem_of_mem_eraseIdx hM)
    · rw [List.isChain_iff_getElem]
      intro j hj
      by_cases hji : j < i
      · dsimp only [seq₁]
        rw [getElem_eraseIdx_lt seq (i + 1) j _ (by omega),
          getElem_eraseIdx_lt seq (i + 1) (j + 1) _ (by omega)]
        exact hstep_idx j (by omega)
      · by_cases hjeq : j = i
        · subst j; dsimp only [seq₁]
          rw [getElem_eraseIdx_lt seq (i + 1) i _ (by omega),
            getElem_eraseIdx_ge seq (i + 1) (i + 1) _ (by omega)]
          exact Or.inl (entails_trans hent₁ hent₂)
        · dsimp only [seq₁]
          rw [getElem_eraseIdx_ge seq (i + 1) j _ (by omega),
            getElem_eraseIdx_ge seq (i + 1) (j + 1) _ (by omega)]
          exact hstep_idx (j + 1) (by omega)
  push Not at hconsec
  -- (R3) Pure-subset step seq[t+1] ⊆ seq[t]
  by_cases hsub_step : ∃ t, ∃ ht : t + 1 < seq.length, seq[t + 1]'ht ⊆ seq[t]' (by omega)
  · rcases hsub_step with ⟨t, ht, hsub⟩
    by_cases hemp_next : seq[t + 1]'ht = ∅
    · -- Drop prefix seq.drop (t + 1)
      let seq₁ := seq.drop (t + 1)
      have hlen₁ : seq₁.length = seq.length - (t + 1) := List.length_drop
      refine Or.inl ⟨seq₁, by omega, ?_, ⟨Mend, ?_, hunsat⟩, ?_, ?_⟩
      · rw [List.head?_eq_some_head (List.ne_nil_of_length_pos (by omega))]
        congr 1; rw [List.head_eq_getElem]; simp [seq₁, hemp_next]
      · rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))]
        rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
        simp only [Option.some.injEq] at hlast ⊢
        rw [List.getLast_eq_getElem] at hlast ⊢
        simpa [seq₁, hlen₁, show t + 1 + (seq.length - (t + 1) - 1) = seq.length - 1 by omega] using hlast
      · intro M hM; exact hcard M (List.mem_of_mem_drop hM)
      · rw [List.isChain_iff_getElem]
        intro j hj
        simpa [seq₁, show t + 1 + (j + 1) = (t + 1 + j) + 1 by omega] using hstep_idx (t + 1 + j) (by omega)
    · -- Nonempty pure-subset step: locate last non-download index j < t
      have ht_pos : 0 < t := by
        by_contra h0
        have hz : t = 0 := by omega
        subst hz
        have h0eq : seq[0]' (by omega) = ∅ := by
          cases seq with | nil => simp at hhead | cons a r => simpa using hhead
        rw [h0eq] at hsub
        exact hemp_next (Finset.subset_empty.mp hsub)
      have hlast_nondl : ∀ k (hk : k < seq.length), ∃ j, ∃ hjk : j ≤ k,
          (j = 0 ∨ Entails (seq[j - 1]' (by omega)) (seq[j]' (by omega))) ∧
          ∀ r, j ≤ r → ∀ (hrt : r < k),
            ∃ C ∈ F, C ∉ seq[r]' (by omega) ∧ seq[r + 1]' (by omega) = insert C (seq[r]' (by omega)) := by
        intro k
        induction k with
        | zero => intro _; exact ⟨0, le_rfl, Or.inl rfl, fun _ _ hlt => (Nat.not_lt_zero _ hlt).elim⟩
        | succ k ih =>
          intro hk
          by_cases hdl : ∃ C ∈ F, C ∉ seq[k]' (by omega) ∧ seq[k + 1]'hk = insert C (seq[k]' (by omega))
          · rcases ih (by omega) with ⟨j, hjk, hj_prop, hrun⟩
            refine ⟨j, by omega, hj_prop, fun r hjr hrk => ?_⟩
            by_cases hr_eq : r = k
            · subst hr_eq; exact hdl
            · exact hrun r hjr (by omega)
          · refine ⟨k + 1, le_rfl, Or.inr ?_, fun r hjr hrk => (by omega)⟩
            rcases hstep_idx k hk with hent | ⟨C, hCF, hEq⟩
            · exact hent
            · exfalso; apply hdl
              refine ⟨C, hCF, fun hCin => hnoop k hk ?_, hEq⟩
              rw [hEq, Finset.insert_eq_of_mem hCin]
      rcases hlast_nondl t (by omega) with ⟨j, hjt, hj_prop, hrun⟩
      have hj_lt_t : j < t := by
        by_contra hge
        have hjeq : j = t := by omega
        subst j
        rcases hj_prop with h0 | hent_prev
        · omega
        · exact hconsec (t - 1) (by omega) (by simpa [show t - 1 + 1 = t by omega] using hent_prev)
            (by simpa [show t - 1 + 1 = t by omega, show t - 1 + 2 = t + 1 by omega] using entails_of_subset hsub)
      -- Properties of the strict download run from j to t
      have hrun_props : ∀ d (hd : j + d ≤ t),
          seq[j]' (by omega) ⊆ seq[j + d]' (by omega) ∧
          (seq[j + d]' (by omega) \ seq[j]' (by omega)).card = d ∧
          ∀ C ∈ seq[j + d]' (by omega) \ seq[j]' (by omega), C ∈ F := by
        intro d
        induction d with
        | zero => intro _; simp
        | succ d ih =>
          intro hd
          rcases ih (by omega) with ⟨hsub_d, hcard_d, hF_d⟩
          rcases hrun (j + d) (by omega) (by omega) with ⟨C, hCF, hCnot, hEq_d⟩
          have hCnot_j : C ∉ seq[j]' (by omega) := fun h => hCnot (hsub_d h)
          have hidx : j + (d + 1) = j + d + 1 := by omega
          have hEq' : seq[j + (d + 1)]' (by omega) = insert C (seq[j + d]' (by omega)) := by
            simpa [hidx] using hEq_d
          have hsdiff_eq : seq[j + (d + 1)]' (by omega) \ seq[j]' (by omega) =
              insert C (seq[j + d]' (by omega) \ seq[j]' (by omega)) := by
            rw [hEq']; ext D; simp only [Finset.mem_sdiff, Finset.mem_insert]
            constructor
            · rintro ⟨rfl | hD, hDn⟩; exact Or.inl rfl; exact Or.inr ⟨hD, hDn⟩
            · rintro (rfl | ⟨hD, hDn⟩); exact ⟨Or.inl rfl, hCnot_j⟩; exact ⟨Or.inr hD, hDn⟩
          have hCnot_sd : C ∉ seq[j + d]' (by omega) \ seq[j]' (by omega) :=
            fun h => hCnot (Finset.mem_sdiff.mp h).1
          refine ⟨by rw [hEq']; exact Finset.Subset.trans hsub_d (Finset.subset_insert _ _),
            by rw [hsdiff_eq, Finset.card_insert_of_notMem hCnot_sd, hcard_d], fun D hD => ?_⟩
          rw [hsdiff_eq, Finset.mem_insert] at hD
          rcases hD with rfl | hD'
          · exact hCF
          · exact hF_d D hD'
      rcases hrun_props (t - j) (by omega) with ⟨hsub_jt, hcard_jt, hF_jt⟩
      have hjt_idx : j + (t - j) = t := by omega
      have hcard_jt' : (seq[t]' (by omega) \ seq[j]' (by omega)).card = t - j := by
        simpa [hjt_idx] using hcard_jt
      have hF_jt' : ∀ C ∈ seq[t]' (by omega) \ seq[j]' (by omega), C ∈ F := by
        simpa [hjt_idx] using hF_jt
      let Base := seq[j]' (by omega) ∩ seq[t + 1]'ht
      let NeedS := seq[t + 1]'ht \ Base
      let Need := NeedS.toList
      have hNeedS_sub : NeedS ⊆ seq[t]' (by omega) \ seq[j]' (by omega) := by
        intro C hC
        simp only [NeedS, Base, Finset.mem_sdiff, Finset.mem_inter] at hC ⊢
        exact ⟨hsub hC.1, fun hCj => hC.2 ⟨hCj, hC.1⟩⟩
      have hNeed_len : Need.length ≤ t - j := by
        calc Need.length = NeedS.card := Finset.length_toList NeedS
          _ ≤ (seq[t]' (by omega) \ seq[j]' (by omega)).card := Finset.card_le_card hNeedS_sub
          _ = t - j := hcard_jt'
      have hNeed_F : ∀ C ∈ Need, C ∈ F := fun C hC =>
        hF_jt' C (hNeedS_sub (Finset.mem_toList.mp hC))
      have hBase_union : Base ∪ Need.toFinset = seq[t + 1]'ht := by
        ext C; simp only [Base, Need, NeedS, Finset.mem_union, Finset.mem_inter,
          List.mem_toFinset, Finset.mem_toList, Finset.mem_sdiff]
        by_cases h1 : C ∈ seq[j]' (by omega) <;> by_cases h2 : C ∈ seq[t + 1]'ht <;> simp [h1, h2]
      let mid := downloadList Base Need
      let seq₁ := seq.take j ++ mid ++ seq.drop (t + 2)
      have hlen_seq₁ : seq₁.length < seq.length := by
        simp only [seq₁, List.length_append, List.length_take_of_le (by omega : j ≤ seq.length),
          mid, downloadList_length, List.length_drop]
        omega
      have hhead_seq₁ : seq₁.head? = some ∅ := by
        cases j with
        | zero =>
          have h0eq : seq[0]' (by omega) = ∅ := by
            cases seq with | nil => simp at hhead | cons a r => simpa using hhead
          have hBase0 : Base = ∅ := by simp [Base, h0eq]
          simp only [seq₁, List.take_zero, List.nil_append, List.append_assoc]
          have hne : mid ≠ [] := List.ne_nil_of_length_pos (by rw [downloadList_length]; omega)
          rw [List.head?_append_of_ne_nil _ hne, downloadList_head?, hBase0]
        | succ j' =>
          have hne : seq.take (j' + 1) ≠ [] := List.ne_nil_of_length_pos (by rw [List.length_take_of_le (by omega)]; omega)
          simp only [seq₁, List.append_assoc]
          rw [List.head?_append_of_ne_nil _ hne]
          cases seq with | nil => simp at hhead | cons a r => simpa using hhead
      have hlast_seq₁ : seq₁.getLast? = some Mend := by
        by_cases hdrop : t + 2 < seq.length
        · have hne : seq.drop (t + 2) ≠ [] := List.ne_nil_of_length_pos (by rw [List.length_drop]; omega)
          rw [show seq₁ = (seq.take j ++ mid) ++ seq.drop (t + 2) from rfl,
              List.getLast?_append_of_ne_nil _ hne]
          rw [List.getLast?_eq_some_getLast hne]
          rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
          simp only [Option.some.injEq] at hlast ⊢
          rw [List.getLast_eq_getElem] at hlast ⊢
          simpa [List.length_drop, show t + 2 + (seq.length - (t + 2) - 1) = seq.length - 1 by omega] using hlast
        · have hdrop_nil : seq.drop (t + 2) = [] := List.drop_eq_nil_of_le (by omega)
          have hne_mid : mid ≠ [] := List.ne_nil_of_length_pos (by rw [downloadList_length]; omega)
          simp only [seq₁, hdrop_nil, List.append_nil]
          rw [List.getLast?_append_of_ne_nil _ hne_mid, downloadList_getLast?, hBase_union]
          rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
          simp only [Option.some.injEq] at hlast ⊢
          rw [List.getLast_eq_getElem] at hlast
          simpa [show t + 1 = seq.length - 1 by omega] using hlast
      have hcard_seq₁ : ∀ M ∈ seq₁, M.card ≤ 3 := by
        intro M hM
        simp only [seq₁, List.mem_append] at hM
        rcases hM with (h1 | h2) | h3
        · exact hcard M (List.mem_of_mem_take h1)
        · have hsubM := downloadList_mem_subset Base Need M h2
          rw [hBase_union] at hsubM
          exact le_trans (Finset.card_le_card hsubM) (hcard _ (List.getElem_mem ht))
        · exact hcard M (List.mem_of_mem_drop h3)
      have hchain_seq₁ : seq₁.IsChain (SemStep F) := by
        have hch_mid : mid.IsChain (SemStep F) := downloadList_isChain Base Need hNeed_F
        have hch_pref : (seq.take j ++ mid).IsChain (SemStep F) := by
          apply isChain_append_of_rel (hchain.take j) hch_mid
          intro x hx y hy
          cases j with
          | zero => simp at hx
          | succ j' =>
            have hne_tk : seq.take (j' + 1) ≠ [] := List.ne_nil_of_length_pos (by rw [List.length_take_of_le (by omega)]; omega)
            rw [List.getLast?_eq_some_getLast hne_tk, Option.some.injEq] at hx
            rw [List.getLast_eq_getElem] at hx
            have hx_eq : x = seq[j']' (by omega) := by
              simpa [List.length_take_of_le (by omega : j' + 1 ≤ seq.length)] using hx.symm
            rw [downloadList_head?, Option.some.injEq] at hy
            subst hx_eq; subst hy
            rcases hj_prop with h0 | hent_j
            · omega
            · exact Or.inl (entails_trans (by simpa using hent_j) (entails_of_subset Finset.inter_subset_left))
        have hch_drop : (seq.drop (t + 2)).IsChain (SemStep F) := by
          rw [List.isChain_iff_getElem]
          intro r hr
          simpa [show t + 2 + (r + 1) = (t + 2 + r) + 1 by omega] using hstep_idx (t + 2 + r) (by simp at hr; omega)
        apply isChain_append_of_rel hch_pref hch_drop
        intro x hx y hy
        have hne_mid : mid ≠ [] := List.ne_nil_of_length_pos (by rw [downloadList_length]; omega)
        rw [List.getLast?_append_of_ne_nil _ hne_mid, downloadList_getLast?, hBase_union, Option.some.injEq] at hx
        have hne_dr : seq.drop (t + 2) ≠ [] := by intro h; rw [h] at hy; simp at hy
        have ht2_lt : t + 2 < seq.length := by
          by_contra hge; exact hne_dr (List.drop_eq_nil_of_le (by omega))
        rw [List.head?_eq_some_head hne_dr, Option.some.injEq] at hy
        rw [List.head_eq_getElem] at hy
        have hy_eq : y = seq[t + 2]'ht2_lt := by simpa using hy.symm
        subst hx; subst hy_eq
        exact hstep_idx (t + 1) ht2_lt
      exact Or.inl ⟨seq₁, hlen_seq₁, hhead_seq₁, ⟨Mend, hlast_seq₁, hunsat⟩, hcard_seq₁, hchain_seq₁⟩
  push Not at hsub_step
  -- Otherwise seq is ALREADY (R1)–(R3)-reduced!
  have hstrict : ∀ i (hi : i + 1 < seq.length),
      (Entails (seq[i]' (by omega)) (seq[i + 1]'hi) ∧ ¬ (seq[i + 1]'hi ⊆ seq[i]' (by omega))) ∨
      (∃ C ∈ F, C ∉ seq[i]' (by omega) ∧ seq[i + 1]'hi = insert C (seq[i]' (by omega))) := by
    intro i hi
    rcases hstep_idx i hi with hent | ⟨C, hCF, hEq⟩
    · exact Or.inl ⟨hent, hsub_step i hi⟩
    · right
      refine ⟨C, hCF, fun hCin => hnoop i hi ?_, hEq⟩
      rw [hEq, Finset.insert_eq_of_mem hCin]
  refine Or.inr ⟨hge2, hhead, fun i hi => hcard _ (List.getElem_mem hi),
    fun i hi => Classical.not_not.mp (hearly i hi), ?_, hstrict, ?_⟩
  · intro _
    rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))] at hlast
    simp only [Option.some.injEq] at hlast
    rw [List.getLast_eq_getElem] at hlast
    rwa [hlast]
  · intro i hi
    rcases hstrict i (by omega) with ⟨hent₁, _⟩ | hdl₁
    · rcases hstrict (i + 1) hi with ⟨hent₂, _⟩ | hdl₂
      · exact (hconsec i hi hent₁ hent₂).elim
      · exact Or.inr hdl₂
    · exact Or.inl hdl₁

/-- Helper `(R4)` prime-implicate pass on an `(R1)–(R3)`-reduced sequence:
either shrinks length strictly via early UNSAT, or produces a same-length complete semantic 3-sequence
where every non-download step outputs ONLY prime implicates of the previous state. -/
private lemma primePass_semSeq3 {V : Type*} [DecidableEq V] {F : ClauseSet V}
    (seq : List (ClauseSet V))
    (hge2 : seq.length ≥ 2)
    (hhead : seq.head? = some ∅)
    (hcard : ∀ i (hi : i < seq.length), (seq[i]'hi).card ≤ 3)
    (hunsat_last : ∀ (_hpos : 0 < seq.length), IsUnsat (seq[seq.length - 1]' (by omega)))
    (hstrict : ∀ i (hi : i + 1 < seq.length),
      (Entails (seq[i]' (by omega)) (seq[i + 1]'hi) ∧ ¬ (seq[i + 1]'hi ⊆ seq[i]' (by omega))) ∨
      (∃ C ∈ F, C ∉ seq[i]' (by omega) ∧ seq[i + 1]'hi = insert C (seq[i]' (by omega)))) :
    (∃ seq₁ : List (ClauseSet V), seq₁.length < seq.length ∧ IsCompleteSemSeq F 3 seq₁) ∨
    (∃ seq' : List (ClauseSet V),
      seq'.length = seq.length ∧
      IsCompleteSemSeq F 3 seq' ∧
      ∀ i (hi : i + 1 < seq'.length),
        (∃ C ∈ F, seq'[i + 1]'hi = insert C (seq'[i]' (by omega))) ∨
        (∀ D ∈ seq'[i + 1]'hi, IsPrimeImplicate (seq'[i]' (by omega)) D)) := by
  have hbuild : ∀ k (hk : 1 ≤ k) (hkle : k ≤ seq.length),
      (∃ seq₁ : List (ClauseSet V), seq₁.length < seq.length ∧ IsCompleteSemSeq F 3 seq₁) ∨
      (∃ pref : List (ClauseSet V),
        ∃ hplen : pref.length = k,
        pref.head? = some ∅ ∧
        (∀ i (hi : i < k), (pref[i]' (by omega)).card ≤ (seq[i]' (by omega)).card ∧
          Entails (pref[i]' (by omega)) (seq[i]' (by omega))) ∧
        pref.IsChain (SemStep F) ∧
        (∀ i (hi : i + 1 < k),
          (∃ C ∈ F, pref[i + 1]' (by omega) = insert C (pref[i]' (by omega))) ∨
          (∀ D ∈ pref[i + 1]' (by omega), IsPrimeImplicate (pref[i]' (by omega)) D))) := by
    intro k
    induction k with
    | zero => intro hk; omega
    | succ k ih =>
      intro _ hkle
      cases k with
      | zero =>
        have h0eq : seq[0]' (by omega) = ∅ := by
          cases seq with | nil => simp at hhead | cons a r => simpa using hhead
        refine Or.inr ⟨[∅], rfl, rfl, fun i hi => ?_, by simp, fun i hi => by omega⟩
        have hi0 : i = 0 := by omega
        subst hi0; simp [h0eq, entails_refl]
      | succ k' =>
        rcases ih (by omega) (by omega) with hshort | ⟨pref, hplen, hphead, hpinv, hpch, hpprime⟩
        · exact Or.inl hshort
        · let Mprev := pref[k']' (by omega)
          by_cases hprev_unsat : IsUnsat Mprev
          · -- Early UNSAT: pref has length k'+1 < seq.length!
            refine Or.inl ⟨pref, by omega, hphead, ⟨Mprev, ?_, hprev_unsat⟩, ?_, hpch⟩
            · rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))]
              congr 1; rw [List.getLast_eq_getElem]; simp [Mprev, hplen]
            · intro M hM
              rcases List.mem_iff_getElem.mp hM with ⟨i, hi, rfl⟩
              exact le_trans (hpinv i (by omega)).1 (hcard i (by omega))
          · -- Extend pref by one state Mnext
            have hprev_inv := hpinv k' (by omega)
            have hstep_construct : ∃ Mnext : ClauseSet V,
                Mnext.card ≤ (seq[k' + 1]' (by omega)).card ∧
                Entails Mnext (seq[k' + 1]' (by omega)) ∧
                SemStep F Mprev Mnext ∧
                ((∃ C ∈ F, Mnext = insert C Mprev) ∨ (∀ D ∈ Mnext, IsPrimeImplicate Mprev D)) := by
              rcases hstrict k' (by omega) with ⟨hent, _⟩ | ⟨C, hCF, hCnot, hEq⟩
              · -- Inference step: replace each E ∈ seq[k'+1] by a prime implicate D_E ⊆ E of Mprev!
                have hent_all : Entails Mprev (seq[k' + 1]' (by omega)) :=
                  entails_trans hprev_inv.2 hent
                have hpick : ∀ E : Clause V, E ∈ seq[k' + 1]' (by omega) →
                    ∃ D : Clause V, D.lits ⊆ E.lits ∧ IsPrimeImplicate Mprev D := by
                  intro E hE
                  exact exists_primeImplicate_subset
                    (entails_trans hent_all (entails_of_subset (Finset.singleton_subset_iff.mpr hE)))
                choose dOf hdSub hdPrime using hpick
                let Mnext : ClauseSet V := (seq[k' + 1]' (by omega)).attach.image (fun ⟨E, hE⟩ => dOf E hE)
                refine ⟨Mnext, ?_, ?_, Or.inl ?_, Or.inr ?_⟩
                · calc Mnext.card ≤ (seq[k' + 1]' (by omega)).attach.card := Finset.card_image_le
                    _ = (seq[k' + 1]' (by omega)).card := Finset.card_attach
                · intro τ hτ E hE
                  have hDmem : dOf E hE ∈ Mnext :=
                    Finset.mem_image.mpr ⟨⟨E, hE⟩, Finset.mem_attach _ _, rfl⟩
                  rcases hτ _ hDmem with ⟨l, hlD, hle⟩
                  exact ⟨l, hdSub E hE hlD, hle⟩
                · intro τ hτ D hD
                  rcases Finset.mem_image.mp hD with ⟨⟨E, hE⟩, _, rfl⟩
                  exact (hdPrime E hE).1 τ hτ _ (Finset.mem_singleton_self _)
                · intro D hD
                  rcases Finset.mem_image.mp hD with ⟨⟨E, hE⟩, _, rfl⟩
                  exact hdPrime E hE
              · -- Strict axiom download: Mnext = insert C Mprev
                let Mnext := insert C Mprev
                refine ⟨Mnext, ?_, ?_, Or.inr ⟨C, hCF, rfl⟩, Or.inl ⟨C, hCF, rfl⟩⟩
                · have h1 : Mnext.card ≤ Mprev.card + 1 := Finset.card_insert_le C Mprev
                  have h2 : (seq[k' + 1]' (by omega)).card = (seq[k']' (by omega)).card + 1 := by
                    rw [hEq, Finset.card_insert_of_notMem hCnot]
                  have h3 : Mprev.card ≤ (seq[k']' (by omega)).card := hprev_inv.1
                  omega
                · intro τ hτ D hD
                  rw [hEq, Finset.mem_insert] at hD
                  rcases hD with hDC | hD'
                  · rw [hDC]; exact hτ C (Finset.mem_insert_self C Mprev)
                  · exact hprev_inv.2 τ (fun E hE => hτ E (Finset.mem_insert_of_mem hE)) D hD'
            rcases hstep_construct with ⟨Mnext, hMcard, hMent, hMstep, hMprop⟩
            let pref' := pref ++ [Mnext]
            have hplen' : pref'.length = k' + 2 := by simp [pref', hplen]
            refine Or.inr ⟨pref', hplen', ?_, ?_, ?_, ?_⟩
            · rw [List.head?_append_of_ne_nil _ (List.ne_nil_of_length_pos (by omega))]
              exact hphead
            · intro i hi
              by_cases hilt : i < k' + 1
              · have hget : pref'[i]' (by omega) = pref[i]' (by omega) :=
                  List.getElem_append_left (by omega)
                rw [hget]; exact hpinv i hilt
              · have hieq : i = k' + 1 := by omega
                subst i
                have hget : pref'[k' + 1]' (by omega) = Mnext := by
                  simp [pref', hplen]
                rw [hget]; exact ⟨hMcard, hMent⟩
            · apply isChain_append_of_rel hpch (by simp)
              intro x hx y hy
              rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega)), Option.some.injEq] at hx
              rw [List.getLast_eq_getElem] at hx
              have hx_eq : x = Mprev := by simpa [Mprev, hplen] using hx.symm
              simp only [List.head?_cons, Option.some.injEq] at hy
              subst hx_eq; subst hy; exact hMstep
            · intro i hi
              by_cases hilt : i + 1 < k' + 1
              · have h1 : pref'[i]' (by omega) = pref[i]' (by omega) := List.getElem_append_left (by omega)
                have h2 : pref'[i + 1]' (by omega) = pref[i + 1]' (by omega) := List.getElem_append_left (by omega)
                rw [h1, h2]; exact hpprime i hilt
              · have hieq : i = k' := by omega
                subst i
                have h1 : pref'[k']' (by omega) = Mprev := List.getElem_append_left (by omega)
                have h2 : pref'[k' + 1]' (by omega) = Mnext := by simp [pref', hplen]
                rw [h1, h2]; exact hMprop
  rcases hbuild seq.length (by omega) le_rfl with hshort | ⟨pref, hplen, hphead, hpinv, hpch, hpprime⟩
  · exact Or.inl hshort
  · refine Or.inr ⟨pref, hplen, ⟨hphead, ⟨pref[seq.length - 1]' (by omega), ?_, ?_⟩, ?_, hpch⟩, ?_⟩
    · rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos (by omega))]
      congr 1; rw [List.getLast_eq_getElem]; congr 1; omega
    · exact isUnsat_of_entails (hpinv (seq.length - 1) (by omega)).2 (hunsat_last (by omega))
    · intro M hM
      rcases List.mem_iff_getElem.mp hM with ⟨i, hi, rfl⟩
      exact le_trans (hpinv i (by omega)).1 (hcard i (by omega))
    · intro i hi; exact hpprime i (by omega)

/-- **Step 1 Complete Normalization (`PROOF.md` §5, L242–255):**
Every `HasSemSpaceLe F 3` yields a normalized semantic 3-sequence where every inference step
satisfies `H ⊆ primec₀(G)`, `¬ H ⊆ G`, and `H.card ≤ 2`. -/
private lemma normalize_semSeq3_prime {V : Type*} [DecidableEq V] {F : ClauseSet V}
    (hsem : HasSemSpaceLe F 3) :
    ∃ seq : List (ClauseSet V),
      seq.length ≥ 2 ∧
      seq.head? = some ∅ ∧
      (∀ i (hi : i < seq.length), (seq[i]'hi).card ≤ 3) ∧
      (∀ i (hi : i + 1 < seq.length), IsSat (seq[i]' (by omega))) ∧
      (∀ (hpos : 0 < seq.length), IsUnsat (seq[seq.length - 1]' (by omega))) ∧
      (∀ i (hi : i + 1 < seq.length),
        (∃ C ∈ F, C ∉ seq[i]' (by omega) ∧ seq[i + 1]'hi = insert C (seq[i]' (by omega))) ∨
        (¬ (seq[i + 1]'hi ⊆ seq[i]' (by omega)) ∧
         (seq[i + 1]'hi).card ≤ 2 ∧
         ∀ D ∈ seq[i + 1]'hi, IsPrimeImplicate (seq[i]' (by omega)) D)) := by
  suffices ∀ n : ℕ, ∀ seq : List (ClauseSet V), seq.length ≤ n → IsCompleteSemSeq F 3 seq →
      ∃ seq' : List (ClauseSet V),
        seq'.length ≥ 2 ∧
        seq'.head? = some ∅ ∧
        (∀ i (hi : i < seq'.length), (seq'[i]'hi).card ≤ 3) ∧
        (∀ i (hi : i + 1 < seq'.length), IsSat (seq'[i]' (by omega))) ∧
        (∀ (hpos : 0 < seq'.length), IsUnsat (seq'[seq'.length - 1]' (by omega))) ∧
        (∀ i (hi : i + 1 < seq'.length),
          (∃ C ∈ F, C ∉ seq'[i]' (by omega) ∧ seq'[i + 1]'hi = insert C (seq'[i]' (by omega))) ∨
          (¬ (seq'[i + 1]'hi ⊆ seq'[i]' (by omega)) ∧
           (seq'[i + 1]'hi).card ≤ 2 ∧
           ∀ D ∈ seq'[i + 1]'hi, IsPrimeImplicate (seq'[i]' (by omega)) D)) by
    rcases hsem with ⟨seq, hseq⟩
    exact this seq.length seq le_rfl hseq
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro seq hlen hcomp
    rcases tryShrink_semSeq3 seq hcomp with ⟨seq₁, hlt₁, hcomp₁⟩ | ⟨hge2, hhead, hcard, _, hunsat_last, hstrict, _⟩
    · exact ih seq₁.length (by omega) seq₁ le_rfl hcomp₁
    · rcases primePass_semSeq3 seq hge2 hhead hcard hunsat_last hstrict with
        ⟨seq₁, hlt₁, hcomp₁⟩ | ⟨seq', hlen', hcomp', hprime'⟩
      · exact ih seq₁.length (by omega) seq₁ le_rfl hcomp₁
      · rcases tryShrink_semSeq3 seq' hcomp' with
          ⟨seq₂, hlt₂, hcomp₂⟩ | ⟨hge2', hhead', hcard', hsat', hunsat', hstrict', hnoconsec'⟩
        · exact ih seq₂.length (by omega) seq₂ le_rfl hcomp₂
        · refine ⟨seq', hge2', hhead', hcard', hsat', hunsat', fun i hi => ?_⟩
          rcases hprime' i hi with ⟨C, hCF, hEq⟩ | hDprime
          · left
            refine ⟨C, hCF, fun hCin => ?_, hEq⟩
            have hsame : seq'[i + 1]'hi = seq'[i]' (by omega) := by
              rw [hEq, Finset.insert_eq_of_mem hCin]
            rcases hstrict' i hi with ⟨_, hnsub⟩ | ⟨_, _, hCnot, hEq'⟩
            · exact hnsub (hsame ▸ Finset.Subset.rfl)
            · have hcard_inc : (seq'[i + 1]'hi).card = (seq'[i]' (by omega)).card + 1 := by
                rw [hEq', Finset.card_insert_of_notMem hCnot]
              rw [hsame] at hcard_inc; omega
          · by_cases hdl : ∃ C ∈ F, C ∉ seq'[i]' (by omega) ∧
                seq'[i + 1]'hi = insert C (seq'[i]' (by omega))
            · exact Or.inl hdl
            · right
              have hinf : Entails (seq'[i]' (by omega)) (seq'[i + 1]'hi) ∧
                  ¬ (seq'[i + 1]'hi ⊆ seq'[i]' (by omega)) := by
                rcases hstrict' i hi with h | h
                · exact h
                · exact (hdl h).elim
              have hi2 : i + 2 < seq'.length := by
                by_contra hge
                have heq : i + 1 = seq'.length - 1 := by omega
                have hu : IsUnsat (seq'[i + 1]'hi) := by simpa [heq] using hunsat' (by omega)
                exact isUnsat_of_entails hinf.1 hu (hsat' i hi)
              have hnext_dl : ∃ C ∈ F, C ∉ seq'[i + 1]'hi ∧
                  seq'[i + 2]'hi2 = insert C (seq'[i + 1]'hi) := by
                rcases hnoconsec' i hi2 with hdl1 | hdl2
                · exact (hdl hdl1).elim
                · exact hdl2
              rcases hnext_dl with ⟨C, _, hCnot, hEq2⟩
              have hcard2 : (seq'[i + 1]'hi).card ≤ 2 := by
                have h1 := hcard' (i + 2) hi2
                rw [hEq2, Finset.card_insert_of_notMem hCnot] at h1
                omega
              exact ⟨hinf.2, hcard2, hDprime⟩

/-! ### Step 2 of Theorem 3: Exact Local `≤ 3`-Step Strict Resolution Simulation -/

/-- **Step 2 (`PROOF.md` §5, L257–285):**
Every normalized semantic inference `G → H` (`G ∈ SAT`, `G.card ≤ 3`, `H.card ≤ 2`, `¬ H ⊆ G`,
`∀ D ∈ H, IsPrimeImplicate G D`) compiles into `1`, `2`, or `3` `StrictResStep F` transitions
(zero pure deletions, zero axiom downloads) staying in clause-space `≤ 3`. -/
private lemma simulate_inference3_strict {V : Type*} [DecidableEq V] (F : ClauseSet V)
    {G H : ClauseSet V} (hGcard : G.card ≤ 3) (hHcard : H.card ≤ 2)
    (hnsub : ¬ H ⊆ G) (hprime : ∀ D ∈ H, IsPrimeImplicate G D) :
    ∃ steps : List (ClauseSet V),
      steps.head? = some G ∧
      steps.getLast? = some H ∧
      (∀ M ∈ steps, M.card ≤ 3) ∧
      steps.IsChain (StrictResStep F) := by
  -- Helper: single strict resolution step M → M'
  have h1step : ∀ {M M' : ClauseSet V}, M.card ≤ 3 → M'.card ≤ 3 →
      StrictResStep F M M' →
      ∃ steps : List (ClauseSet V),
        steps.head? = some M ∧ steps.getLast? = some M' ∧
        (∀ S ∈ steps, S.card ≤ 3) ∧ steps.IsChain (StrictResStep F) := by
    intro M M' hM hM' hst
    refine ⟨[M, M'], rfl, rfl, fun S hS => ?_, ?_⟩
    · simp only [List.mem_cons, List.not_mem_nil, or_false] at hS
      rcases hS with rfl | rfl; exact hM; exact hM'
    · simp only [List.isChain_cons_cons, List.isChain_singleton, and_true]; exact hst
  -- Helper: 2-step strict resolution M → M1 → M2
  have h2step : ∀ {M M1 M2 : ClauseSet V}, M.card ≤ 3 → M1.card ≤ 3 → M2.card ≤ 3 →
      StrictResStep F M M1 → StrictResStep F M1 M2 →
      ∃ steps : List (ClauseSet V),
        steps.head? = some M ∧ steps.getLast? = some M2 ∧
        (∀ S ∈ steps, S.card ≤ 3) ∧ steps.IsChain (StrictResStep F) := by
    intro M M1 M2 hM hM1 hM2 hst1 hst2
    refine ⟨[M, M1, M2], rfl, rfl, fun S hS => ?_, ?_⟩
    · simp only [List.mem_cons, List.not_mem_nil, or_false] at hS
      rcases hS with rfl | rfl | rfl; exact hM; exact hM1; exact hM2
    · simp only [List.isChain_cons_cons, List.isChain_singleton, and_true]; exact ⟨hst1, hst2⟩
  -- Helper: 3-step strict resolution M → M1 → M2 → M3
  have h3step : ∀ {M M1 M2 M3 : ClauseSet V}, M.card ≤ 3 → M1.card ≤ 3 → M2.card ≤ 3 → M3.card ≤ 3 →
      StrictResStep F M M1 → StrictResStep F M1 M2 → StrictResStep F M2 M3 →
      ∃ steps : List (ClauseSet V),
        steps.head? = some M ∧ steps.getLast? = some M3 ∧
        (∀ S ∈ steps, S.card ≤ 3) ∧ steps.IsChain (StrictResStep F) := by
    intro M M1 M2 M3 hM hM1 hM2 hM3 hst1 hst2 hst3
    refine ⟨[M, M1, M2, M3], rfl, rfl, fun S hS => ?_, ?_⟩
    · simp only [List.mem_cons, List.not_mem_nil, or_false] at hS
      rcases hS with rfl | rfl | rfl | rfl; exact hM; exact hM1; exact hM2; exact hM3
    · simp only [List.isChain_cons_cons, List.isChain_singleton, and_true]; exact ⟨hst1, hst2, hst3⟩
  -- Note H cannot be empty (since ¬ H ⊆ G)
  have hHne : H.Nonempty := by
    rw [Finset.nonempty_iff_ne_empty]; intro he; exact hnsub (he ▸ Finset.empty_subset G)
  have hHpos : 1 ≤ H.card := Finset.card_pos.mpr hHne
  by_cases hH1 : H.card = 1
  · -- Case H = {D} (with D ∉ G)
    rcases Finset.card_eq_one.mp hH1 with ⟨D, rfl⟩
    have hDnotG : D ∉ G := fun h => hnsub (Finset.singleton_subset_iff.mpr h)
    rcases lemma52_prime_implicate_three hGcard (hprime D (Finset.mem_singleton_self D)) with
      hIn | ⟨_, C₁, hC₁G, C₂, hC₂G, _, hres⟩ | ⟨_, _, _, Ca, Cb, Cc, R, _, _, _, hGeq, hR1, hRnotG, hR2, hDnotIns, _⟩
    · exact (hDnotG hIn).elim
    · -- s(D) = 2: 1 step G → {D}
      exact h1step hGcard (by simp) (Or.inl ⟨C₁, hC₁G, C₂, hC₂G, D, hres, hDnotG,
        Finset.mem_singleton_self D, Finset.singleton_subset_iff.mpr (Finset.mem_insert_self D G)⟩)
    · -- s(D) = 3: 2 steps G → {R, Cc} → {D}
      have hCaG : Ca ∈ G := hGeq.symm ▸ Finset.mem_insert_self _ _
      have hCbG : Cb ∈ G := hGeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_insert_self _ _)
      have hCcG : Cc ∈ G := hGeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self _))
      let M1 : ClauseSet V := {R, Cc}
      have hM1card : M1.card ≤ 3 := le_trans (Finset.card_insert_le R {Cc}) (by simp)
      have hDnotM1 : D ∉ M1 := fun h => hDnotIns (by
        simp only [M1, Finset.mem_insert, Finset.mem_singleton] at h ⊢
        rcases h with rfl | rfl; exact Or.inl rfl; exact Or.inr hCcG)
      refine h2step hGcard hM1card (by simp) ?_ ?_
      · exact Or.inl ⟨Ca, hCaG, Cb, hCbG, R, hR1, hRnotG, Finset.mem_insert_self R {Cc},
          Finset.insert_subset_insert R (Finset.singleton_subset_iff.mpr hCcG)⟩
      · exact Or.inl ⟨R, Finset.mem_insert_self R {Cc}, Cc,
          Finset.mem_insert_of_mem (Finset.mem_singleton_self Cc), D, hR2, hDnotM1,
          Finset.mem_singleton_self D, Finset.singleton_subset_iff.mpr (Finset.mem_insert_self D M1)⟩
  · -- Case H.card = 2, say H = {D₁, D₂} with D₁ ≠ D₂
    have hH2 : H.card = 2 := by omega
    rcases Finset.card_eq_two.mp hH2 with ⟨D₁, D₂, hD12, rfl⟩
    -- Helper handling an ordered pair (A, B) with A ≠ B, B ∉ G, H = {A, B}
    have hpair : ∀ (A B : Clause V), A ≠ B → B ∉ G →
        IsPrimeImplicate G A → IsPrimeImplicate G B →
        (A ∈ G ∨ (∃ C₁ ∈ G, ∃ C₂ ∈ G, C₁ ≠ C₂ ∧ IsResolvent C₁ C₂ A)) →
        ∃ steps : List (ClauseSet V),
          steps.head? = some G ∧ steps.getLast? = some ({A, B} : ClauseSet V) ∧
          (∀ M ∈ steps, M.card ≤ 3) ∧ steps.IsChain (StrictResStep F) := by
      intro A B hAB hBnotG hAp hBp hAcase
      have hABcard : ({A, B} : ClauseSet V).card ≤ 3 :=
        le_trans (Finset.card_insert_le A {B}) (by simp)
      rcases lemma52_prime_implicate_three hGcard hBp with
        hBin | ⟨_, P₁, hP₁G, P₂, hP₂G, hP12, hBres⟩ |
        ⟨_, _, _, Ca, Cb, Cc, R, hCaCb, hCaCc, hCbCc, hGeq, hR1, hRnotG, hR2, hBnotIns, _⟩
      · exact (hBnotG hBin).elim
      · -- B has s(B) = 2: B = P₁ ⋄ P₂ ∉ G
        rcases hAcase with hAinG | ⟨Q₁, hQ₁G, Q₂, hQ₂G, _, hAres⟩
        · -- Case (1, 2): 1 step G → {A, B}
          exact h1step hGcard hABcard (Or.inl ⟨P₁, hP₁G, P₂, hP₂G, B, hBres, hBnotG,
            Finset.mem_insert_of_mem (Finset.mem_singleton_self B),
            Finset.insert_subset (Finset.mem_insert_of_mem hAinG)
              (Finset.singleton_subset_iff.mpr (Finset.mem_insert_self B G))⟩)
        · -- Case (2, 2) or (1, 2) if A ∈ G
          by_cases hAinG : A ∈ G
          · exact h1step hGcard hABcard (Or.inl ⟨P₁, hP₁G, P₂, hP₂G, B, hBres, hBnotG,
              Finset.mem_insert_of_mem (Finset.mem_singleton_self B),
              Finset.insert_subset (Finset.mem_insert_of_mem hAinG)
                (Finset.singleton_subset_iff.mpr (Finset.mem_insert_self B G))⟩)
          · -- True Case (2, 2): G → {A, P₁, P₂} → {A, B} (2 steps, max size 3!)
            let M1 : ClauseSet V := {A, P₁, P₂}
            have hM1card : M1.card ≤ 3 :=
              le_trans (Finset.card_insert_le A {P₁, P₂}) (Nat.add_le_add_right (le_trans (Finset.card_insert_le P₁ {P₂}) (by simp)) 1)
            have hBnotM1 : B ∉ M1 := by
              simp only [M1, Finset.mem_insert, Finset.mem_singleton, not_or]
              exact ⟨Ne.symm hAB, fun h => hBnotG (h ▸ hP₁G), fun h => hBnotG (h ▸ hP₂G)⟩
            refine h2step hGcard hM1card hABcard ?_ ?_
            · exact Or.inl ⟨Q₁, hQ₁G, Q₂, hQ₂G, A, hAres, hAinG, Finset.mem_insert_self A _,
                Finset.insert_subset_insert A (Finset.insert_subset hP₁G (Finset.singleton_subset_iff.mpr hP₂G))⟩
            · exact Or.inl ⟨P₁, Finset.mem_insert_of_mem (Finset.mem_insert_self P₁ {P₂}),
                P₂, Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self P₂)),
                B, hBres, hBnotM1, Finset.mem_insert_of_mem (Finset.mem_singleton_self B),
                Finset.insert_subset (Finset.mem_insert_of_mem (Finset.mem_insert_self A _))
                  (Finset.singleton_subset_iff.mpr (Finset.mem_insert_self B M1))⟩
      · -- B has s(B) = 3: G = {Ca, Cb, Cc}, R = Ca ⋄ Cb ∉ G, B = R ⋄ Cc ∉ insert R G
        have hCaG : Ca ∈ G := hGeq.symm ▸ Finset.mem_insert_self _ _
        have hCbG : Cb ∈ G := hGeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_insert_self _ _)
        have hCcG : Cc ∈ G := hGeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self _))
        rcases hAcase with hAinG | ⟨Q₁, hQ₁G, Q₂, hQ₂G, hQ12, hAres⟩
        · -- Case (1, 3): A ∈ G = {Ca, Cb, Cc} -> G → {A, R, Cc} → {A, B}
          let M1 : ClauseSet V := {A, R, Cc}
          have hM1card : M1.card ≤ 3 :=
            le_trans (Finset.card_insert_le A {R, Cc}) (Nat.add_le_add_right (le_trans (Finset.card_insert_le R {Cc}) (by simp)) 1)
          have hBnotM1 : B ∉ M1 := fun h => hBnotIns (by
            simp only [M1, Finset.mem_insert, Finset.mem_singleton] at h ⊢
            rcases h with rfl | rfl | rfl; exact Or.inr hAinG; exact Or.inl rfl; exact Or.inr hCcG)
          refine h2step hGcard hM1card hABcard ?_ ?_
          · exact Or.inl ⟨Ca, hCaG, Cb, hCbG, R, hR1, hRnotG,
              Finset.mem_insert_of_mem (Finset.mem_insert_self R {Cc}),
              Finset.insert_subset (Finset.mem_insert_of_mem hAinG)
                (Finset.insert_subset_insert R (Finset.singleton_subset_iff.mpr hCcG))⟩
          · exact Or.inl ⟨R, Finset.mem_insert_of_mem (Finset.mem_insert_self R {Cc}),
              Cc, Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self Cc)),
              B, hR2, hBnotM1, Finset.mem_insert_of_mem (Finset.mem_singleton_self B),
              Finset.insert_subset (Finset.mem_insert_of_mem (Finset.mem_insert_self A _))
                (Finset.singleton_subset_iff.mpr (Finset.mem_insert_self B M1))⟩
        · -- Case (2, 3) (or (1, 3) if A ∈ G): A = Q₁ ⋄ Q₂
          by_cases hAinG : A ∈ G
          · -- Subsumed by Case (1, 3): repeat with M1 = {A, R, Cc} (valid for ANY A ∈ G!)
            let M1 : ClauseSet V := {A, R, Cc}
            have hM1card : M1.card ≤ 3 :=
              le_trans (Finset.card_insert_le A {R, Cc}) (Nat.add_le_add_right (le_trans (Finset.card_insert_le R {Cc}) (by simp)) 1)
            have hBnotM1 : B ∉ M1 := fun h => hBnotIns (by
              simp only [M1, Finset.mem_insert, Finset.mem_singleton] at h ⊢
              rcases h with rfl | rfl | rfl; exact Or.inr hAinG; exact Or.inl rfl; exact Or.inr hCcG)
            refine h2step hGcard hM1card hABcard ?_ ?_
            · exact Or.inl ⟨Ca, hCaG, Cb, hCbG, R, hR1, hRnotG,
                Finset.mem_insert_of_mem (Finset.mem_insert_self R {Cc}),
                Finset.insert_subset (Finset.mem_insert_of_mem hAinG)
                  (Finset.insert_subset_insert R (Finset.singleton_subset_iff.mpr hCcG))⟩
            · exact Or.inl ⟨R, Finset.mem_insert_of_mem (Finset.mem_insert_self R {Cc}),
                Cc, Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self Cc)),
                B, hR2, hBnotM1, Finset.mem_insert_of_mem (Finset.mem_singleton_self B),
                Finset.insert_subset (Finset.mem_insert_of_mem (Finset.mem_insert_self A _))
                  (Finset.singleton_subset_iff.mpr (Finset.mem_insert_self B M1))⟩
          · -- True Case (2, 3): either A = R (2 steps) or {Q₁, Q₂} = {Cother, Cc} (3 steps)!
            by_cases hAR : A = R
            · subst hAR
              let M1 : ClauseSet V := {A, Cc}
              have hM1card : M1.card ≤ 3 := le_trans (Finset.card_insert_le A {Cc}) (by simp)
              have hBnotM1 : B ∉ M1 := fun h => hBnotIns (by
                simp only [M1, Finset.mem_insert, Finset.mem_singleton] at h ⊢
                rcases h with rfl | rfl; exact Or.inl rfl; exact Or.inr hCcG)
              refine h2step hGcard hM1card hABcard ?_ ?_
              · exact Or.inl ⟨Ca, hCaG, Cb, hCbG, A, hR1, hRnotG, Finset.mem_insert_self A {Cc},
                  Finset.insert_subset_insert A (Finset.singleton_subset_iff.mpr hCcG)⟩
              · exact Or.inl ⟨A, Finset.mem_insert_self A {Cc},
                  Cc, Finset.mem_insert_of_mem (Finset.mem_singleton_self Cc),
                  B, hR2, hBnotM1, Finset.mem_insert_of_mem (Finset.mem_singleton_self B),
                  Finset.insert_subset (Finset.mem_insert_of_mem (Finset.mem_insert_self A {Cc}))
                    (Finset.singleton_subset_iff.mpr (Finset.mem_insert_self B M1))⟩
            · -- Since A ≠ R and R = Ca ⋄ Cb, {Q₁, Q₂} ≠ {Ca, Cb}, so Cc ∈ {Q₁, Q₂} and other is Cother ∈ {Ca, Cb}!
              have hother : ∃ Cother ∈ G, IsResolvent Cother Cc A := by
                have hQ₁' := hQ₁G; have hQ₂' := hQ₂G
                rw [hGeq, Finset.mem_insert, Finset.mem_insert, Finset.mem_singleton] at hQ₁' hQ₂'
                rcases hQ₁' with h1 | h1 | h1 <;> rcases hQ₂' with h2 | h2 | h2
                · exact (hQ12 (h1.trans h2.symm)).elim
                · rw [h1, h2] at hAres; exact (hAR (isResolvent_unique hAres hR1)).elim
                · rw [h2] at hAres; exact ⟨Q₁, hQ₁G, hAres⟩
                · rw [h1, h2] at hAres; exact (hAR (isResolvent_unique (isResolvent_comm hAres) hR1)).elim
                · exact (hQ12 (h1.trans h2.symm)).elim
                · rw [h2] at hAres; exact ⟨Q₁, hQ₁G, hAres⟩
                · rw [h1] at hAres; exact ⟨Q₂, hQ₂G, isResolvent_comm hAres⟩
                · rw [h1] at hAres; exact ⟨Q₂, hQ₂G, isResolvent_comm hAres⟩
                · exact (hQ12 (h1.trans h2.symm)).elim
              rcases hother with ⟨Cother, hCotherG, hAres'⟩
              -- 3 steps: G → {Cother, R, Cc} → {Cother, B, Cc} → {A, B}
              let M1 : ClauseSet V := {Cother, R, Cc}
              let M2 : ClauseSet V := {Cother, B, Cc}
              have hM1card : M1.card ≤ 3 :=
                le_trans (Finset.card_insert_le Cother {R, Cc}) (Nat.add_le_add_right (le_trans (Finset.card_insert_le R {Cc}) (by simp)) 1)
              have hM2card : M2.card ≤ 3 :=
                le_trans (Finset.card_insert_le Cother {B, Cc}) (Nat.add_le_add_right (le_trans (Finset.card_insert_le B {Cc}) (by simp)) 1)
              have hBnotM1 : B ∉ M1 := fun h => hBnotIns (by
                simp only [M1, Finset.mem_insert, Finset.mem_singleton] at h ⊢
                rcases h with rfl | rfl | rfl; exact Or.inr hCotherG; exact Or.inl rfl; exact Or.inr hCcG)
              have hAnotM2 : A ∉ M2 := by
                simp only [M2, Finset.mem_insert, Finset.mem_singleton, not_or]
                exact ⟨fun h => hAinG (h ▸ hCotherG), hAB, fun h => hAinG (h ▸ hCcG)⟩
              refine h3step hGcard hM1card hM2card hABcard ?_ ?_ ?_
              · exact Or.inl ⟨Ca, hCaG, Cb, hCbG, R, hR1, hRnotG,
                  Finset.mem_insert_of_mem (Finset.mem_insert_self R {Cc}),
                  Finset.insert_subset (Finset.mem_insert_of_mem hCotherG)
                    (Finset.insert_subset_insert R (Finset.singleton_subset_iff.mpr hCcG))⟩
              · exact Or.inl ⟨R, Finset.mem_insert_of_mem (Finset.mem_insert_self R {Cc}),
                  Cc, Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self Cc)),
                  B, hR2, hBnotM1, Finset.mem_insert_of_mem (Finset.mem_insert_self B {Cc}),
                  Finset.insert_subset (Finset.mem_insert_of_mem (Finset.mem_insert_self Cother _))
                    (Finset.insert_subset (Finset.mem_insert_self B M1)
                      (Finset.singleton_subset_iff.mpr (Finset.mem_insert_of_mem
                        (Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self Cc))))))⟩
              · exact Or.inl ⟨Cother, Finset.mem_insert_self Cother _,
                  Cc, Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self Cc)),
                  A, hAres', hAnotM2, Finset.mem_insert_self A {B},
                  Finset.insert_subset (Finset.mem_insert_self A M2)
                    (Finset.singleton_subset_iff.mpr (Finset.mem_insert_of_mem
                      (Finset.mem_insert_of_mem (Finset.mem_insert_self B {Cc}))))⟩
    -- Now classify (D₁, D₂) via Lemma 5.2 and dispatch to hpair (noting (3, 3) is impossible by uniqueness!)
    have hD1p : IsPrimeImplicate G D₁ := hprime D₁ (Finset.mem_insert_self D₁ {D₂})
    have hD2p : IsPrimeImplicate G D₂ := hprime D₂ (Finset.mem_insert_of_mem (Finset.mem_singleton_self D₂))
    rcases lemma52_prime_implicate_three hGcard hD1p with
      h1in | ⟨h1not, C₁, hC₁, C₂, hC₂, h12c, h1res⟩ | ⟨_, h1not, _, _, _, _, _, _, _, _, _, _, _, _, _, h1form⟩
    · have h2not : D₂ ∉ G := fun h2in => hnsub (Finset.insert_subset h1in (Finset.singleton_subset_iff.mpr h2in))
      exact hpair D₁ D₂ hD12 h2not hD1p hD2p (Or.inl h1in)
    · by_cases h2in : D₂ ∈ G
      · have hswap : ({D₂, D₁} : ClauseSet V) = {D₁, D₂} := Finset.pair_comm D₂ D₁
        simpa [hswap] using hpair D₂ D₁ (Ne.symm hD12) h1not hD2p hD1p (Or.inl h2in)
      · exact hpair D₁ D₂ hD12 h2in hD1p hD2p (Or.inr ⟨C₁, hC₁, C₂, hC₂, h12c, h1res⟩)
    · -- D₁ has s(D₁) = 3: then D₂ MUST have s(D₂) ≤ 2 (else D₁ = D₂ by Lemma 5.2 uniqueness!)
      have hswap : ({D₂, D₁} : ClauseSet V) = {D₁, D₂} := Finset.pair_comm D₂ D₁
      rcases lemma52_prime_implicate_three hGcard hD2p with
        h2in | ⟨_, C₁, hC₁, C₂, hC₂, h12c, h2res⟩ | ⟨_, _, _, _, _, _, _, _, _, _, _, _, _, _, _, h2form⟩
      · simpa [hswap] using hpair D₂ D₁ (Ne.symm hD12) h1not hD2p hD1p (Or.inl h2in)
      · simpa [hswap] using hpair D₂ D₁ (Ne.symm hD12) h1not hD2p hD1p (Or.inr ⟨C₁, hC₁, C₂, hC₂, h12c, h2res⟩)
      · exact (hD12 (Clause.ext (h1form.trans h2form.symm))).elim

/-! ### Step 3 of Theorem 3: Final Strict Refutation of `M_end ∈ USAT` (`M_end.card ≤ 3`) -/

private lemma refute_unsat3_strict {V : Type*} [DecidableEq V] (F : ClauseSet V)
    {M : ClauseSet V} (hunsat : IsUnsat M) (hcard : M.card ≤ 3) :
    ∃ steps : List (ClauseSet V),
      steps.head? = some M ∧
      (∃ Mend, steps.getLast? = some Mend ∧ emptyClause ∈ Mend) ∧
      (∀ S ∈ steps, S.card ≤ 3) ∧
      steps.IsChain (StrictResStep F) := by
  by_cases hemp : emptyClause ∈ M
  · exact ⟨[M], rfl, ⟨M, rfl, hemp⟩, fun S hS => by
      simp only [List.mem_singleton] at hS; subst hS; exact hcard, by simp⟩
  · rcases exists_isMUS_subset hunsat with ⟨H, hHM, hHmus⟩
    have hHcard : H.card ≤ 3 := le_trans (Finset.card_le_card hHM) hcard
    have h51 := lemma51_mus_le_three hHmus hHcard
    have hHnot0 : H.card ≠ 0 := by
      intro h0; exact hHmus.1 (Finset.card_eq_zero.mp h0 ▸ isSat_empty)
    have hHnot1 : H.card ≠ 1 := by
      intro h1; have := h51.1 h1
      exact hemp (hHM (this.symm ▸ Finset.mem_singleton_self emptyClause))
    by_cases hH2 : H.card = 2
    · -- 1 strict resolution step M → {emptyClause}
      rcases h51.2.1 hH2 with ⟨l, hHeq⟩
      have h1M : unitClause l ∈ M := hHM (hHeq.symm ▸ Finset.mem_insert_self _ _)
      have h2M : unitClause l.neg ∈ M := hHM (hHeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_singleton_self _))
      have hres : IsResolvent (unitClause l) (unitClause l.neg) emptyClause := by
        refine ⟨l, ?_, ?_⟩
        · ext y; simp only [unitClause, Finset.mem_filter, Finset.mem_singleton]
          constructor
          · exact And.left
          · rintro rfl; exact ⟨rfl, rfl⟩
        · ext y; simp [unitClause, emptyClause]
      refine ⟨[M, {emptyClause}], rfl, ⟨{emptyClause}, rfl, Finset.mem_singleton_self _⟩,
        fun S hS => ?_, ?_⟩
      · simp only [List.mem_cons, List.not_mem_nil, or_false] at hS
        rcases hS with rfl | rfl; exact hcard; simp
      · simp only [List.isChain_cons_cons, List.isChain_singleton, and_true]
        exact Or.inl ⟨unitClause l, h1M, unitClause l.neg, h2M, emptyClause, hres, hemp,
          Finset.mem_singleton_self _, Finset.singleton_subset_iff.mpr (Finset.mem_insert_self _ M)⟩
    · -- H.card = 3, so H = M: 2 strict resolution steps M → {unitClause lu, unitClause lu.neg} → {emptyClause}
      have hH3 : H.card = 3 := by omega
      have hHM_eq : H = M := Finset.eq_of_subset_of_card_le hHM (by omega)
      subst hHM_eq
      rcases h51.2.2 hH3 with ⟨lu, _, H2, H3, _, hHeq, _, _, _, _, _, hres1, hres2⟩
      have h1H : unitClause lu ∈ H := hHeq.symm ▸ Finset.mem_insert_self _ _
      have h2H : H2 ∈ H := hHeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_insert_self _ _)
      have h3H : H3 ∈ H := hHeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_insert_of_mem (Finset.mem_singleton_self _))
      have hnot_lun : unitClause lu.neg ∉ H := by
        intro hmem
        -- If both {lu} and {lu.neg} were in H (of size 3), deleting the 3rd clause leaves an UNSAT 2-set!
        have hgt : 2 < H.card := by omega
        have hex3 : ∃ C ∈ H, C ≠ unitClause lu ∧ C ≠ unitClause lu.neg := by
          by_contra hno; push Not at hno
          have hsub : H ⊆ {unitClause lu, unitClause lu.neg} := by
            intro C hCH; simp only [Finset.mem_insert, Finset.mem_singleton]
            by_cases h : C = unitClause lu; exact Or.inl h; exact Or.inr (hno C hCH h)
          have := le_trans (Finset.card_le_card hsub) (Finset.card_insert_le (unitClause lu) {unitClause lu.neg})
          simp at this; omega
        rcases hex3 with ⟨C, hCH, hC1, hC2⟩
        rcases hHmus.2 C hCH with ⟨τ, hτ⟩
        have hsat1 := hτ (unitClause lu) (Finset.mem_erase.mpr ⟨Ne.symm hC1, h1H⟩)
        have hsat2 := hτ (unitClause lu.neg) (Finset.mem_erase.mpr ⟨Ne.symm hC2, hmem⟩)
        rcases hsat1 with ⟨y₁, hy₁, hye₁⟩
        rcases hsat2 with ⟨y₂, hy₂, hye₂⟩
        rw [show y₁ = lu from Finset.mem_singleton.mp hy₁] at hye₁
        rw [show y₂ = lu.neg from Finset.mem_singleton.mp hy₂] at hye₂
        rw [Lit.eval_neg, hye₁] at hye₂; exact absurd hye₂ (by decide)
      let M1 : ClauseSet V := {unitClause lu, unitClause lu.neg}
      have hM1card : M1.card ≤ 3 := le_trans (Finset.card_insert_le _ _) (by simp)
      have hemp_not_M1 : emptyClause ∉ M1 := by
        simp only [M1, Finset.mem_insert, Finset.mem_singleton, not_or]
        constructor <;> intro h
        · have := congrArg (fun C : Clause V => C.lits.card) h; simp [emptyClause, unitClause] at this
        · have := congrArg (fun C : Clause V => C.lits.card) h; simp [emptyClause, unitClause] at this
      refine ⟨[H, M1, {emptyClause}], rfl, ⟨{emptyClause}, rfl, Finset.mem_singleton_self _⟩,
        fun S hS => ?_, ?_⟩
      · simp only [List.mem_cons, List.not_mem_nil, or_false] at hS
        rcases hS with rfl | rfl | rfl; exact hcard; exact hM1card; simp
      · simp only [List.isChain_cons_cons, List.isChain_singleton, and_true]
        refine ⟨Or.inl ⟨H2, h2H, H3, h3H, unitClause lu.neg, hres1, hnot_lun,
          Finset.mem_insert_of_mem (Finset.mem_singleton_self _),
          Finset.insert_subset (Finset.mem_insert_of_mem h1H)
            (Finset.singleton_subset_iff.mpr (Finset.mem_insert_self _ H))⟩,
          Or.inl ⟨unitClause lu, Finset.mem_insert_self _ _,
            unitClause lu.neg, Finset.mem_insert_of_mem (Finset.mem_singleton_self _),
            emptyClause, hres2, hemp_not_M1, Finset.mem_singleton_self _,
            Finset.singleton_subset_iff.mpr (Finset.mem_insert_self _ M1)⟩⟩

/-! ### Assembly of Theorem 3 (`con:ss3` on `USAT` & `CLS`) -/

/-- **Theorem 3 (Constructive Compilation):**
Every complete semantic `3`-sequence for `F` compiles into a complete **strict** resolution
`3`-sequence for `F` (zero pure deletions). -/
theorem hasSemSpaceLe_three_imp_strictResSpaceLe_three {V : Type*} [DecidableEq V]
    {F : ClauseSet V} (hsem : HasSemSpaceLe F 3) :
    ∃ seq : List (ClauseSet V), IsCompleteStrictResSeq F 3 seq := by
  -- Helper: glue two StrictResStep sequences meeting at a common endpoint
  have hglue : ∀ {A B D : ClauseSet V} (s₁ s₂ : List (ClauseSet V)),
      s₁.head? = some A → s₁.getLast? = some B →
      (∀ S ∈ s₁, S.card ≤ 3) → s₁.IsChain (StrictResStep F) →
      s₂.head? = some B → s₂.getLast? = some D →
      (∀ S ∈ s₂, S.card ≤ 3) → s₂.IsChain (StrictResStep F) →
      ∃ s : List (ClauseSet V),
        s.head? = some A ∧ s.getLast? = some D ∧
        (∀ S ∈ s, S.card ≤ 3) ∧ s.IsChain (StrictResStep F) := by
    intro A B D s₁ s₂ h1h h1l h1c h1ch h2h h2l h2c h2ch
    cases s₂ with
    | nil => simp at h2h
    | cons b₂ rest =>
      simp only [List.head?_cons, Option.some.injEq] at h2h; subst h2h
      refine ⟨s₁ ++ rest, ?_, ?_, ?_, ?_⟩
      · cases s₁ with | nil => simp at h1h | cons a₁ r₁ => exact h1h
      · cases rest with
        | nil => simpa using h1l.trans h2l
        | cons r₀ rs =>
          rw [List.getLast?_append_of_ne_nil _ (List.cons_ne_nil r₀ rs)]
          simpa using h2l
      · intro S hS
        rcases List.mem_append.mp hS with h | h
        · exact h1c S h
        · exact h2c S (List.mem_cons_of_mem _ h)
      · cases s₁ with
        | nil => simp at h1h
        | cons a₁ r₁ =>
          rw [List.isChain_append]
          refine ⟨h1ch, h2ch.tail, ?_⟩
          intro x hx y hy
          rw [h1l, Option.mem_def, Option.some.injEq] at hx; subst hx
          cases rest with
          | nil => simp at hy
          | cons r₀ rs =>
            rw [List.head?_cons, Option.mem_def, Option.some.injEq] at hy; subst hy
            exact (List.isChain_cons_cons.mp h2ch).1
  rcases normalize_semSeq3_prime hsem with
    ⟨seq, hge2, hhead, hcard, _, hunsat, hsteps⟩
  -- Build a StrictResStep chain from seq[0] = ∅ to seq[k] for every k < seq.length
  have hprefix : ∀ k (hk : k < seq.length),
      ∃ out : List (ClauseSet V),
        out.head? = some ∅ ∧
        out.getLast? = some (seq[k]'hk) ∧
        (∀ S ∈ out, S.card ≤ 3) ∧
        out.IsChain (StrictResStep F) := by
    intro k
    induction k with
    | zero =>
      intro hk
      have h0eq : seq[0]'hk = ∅ := by
        cases seq with | nil => simp at hhead | cons a r => simpa using hhead
      exact ⟨[∅], rfl, by simp [h0eq], fun S hS => by
        simp only [List.mem_singleton] at hS; subst hS; simp, by simp⟩
    | succ k ih =>
      intro hk
      rcases ih (by omega) with ⟨out₁, h1h, h1l, h1c, h1ch⟩
      rcases hsteps k hk with ⟨C, hCF, hCnot, hEq⟩ | ⟨hnsub, hcard2, hprime⟩
      · -- Strict axiom download step
        have hstep_dl : StrictResStep F (seq[k]' (by omega)) (seq[k + 1]'hk) :=
          Or.inr ⟨C, hCF, hCnot, hEq⟩
        have hch2 : [seq[k]' (by omega), seq[k + 1]'hk].IsChain (StrictResStep F) := by
          simp only [List.isChain_cons_cons, List.isChain_singleton, and_true]; exact hstep_dl
        exact hglue out₁ [seq[k]' (by omega), seq[k + 1]'hk] h1h h1l h1c h1ch rfl rfl
          (fun S hS => by
            simp only [List.mem_cons, List.not_mem_nil, or_false] at hS
            rcases hS with rfl | rfl; exact hcard k (by omega); exact hcard (k + 1) hk) hch2
      · -- Prime-implicate inference step: compile via Step 2!
        rcases simulate_inference3_strict F (hcard k (by omega)) hcard2 hnsub hprime with
          ⟨steps, hsh, hsl, hsc, hsch⟩
        exact hglue out₁ steps h1h h1l h1c h1ch hsh hsl hsc hsch
  rcases hprefix (seq.length - 1) (by omega) with ⟨out₁, h1h, h1l, h1c, h1ch⟩
  rcases refute_unsat3_strict F (hunsat (by omega)) (hcard (seq.length - 1) (by omega)) with
    ⟨out₂, h2h, ⟨Mend, h2l, hemp⟩, h2c, h2ch⟩
  rcases hglue out₁ out₂ h1h h1l h1c h1ch h2h h2l h2c h2ch with ⟨out, hh, hl, hc, hch⟩
  exact ⟨out, hh, ⟨Mend, hl, hemp⟩, hc, hch⟩

/-- Helper: `ss(F) ≤ 2 ↔ rs(F) ≤ 2` (`lem:resspspc`, `2013_PHP_arxiv2.tex` L2228–2234). -/
lemma ss_le_two_iff_rs_le_two {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    ss F ≤ 2 ↔ rs F ≤ 2 := by
  constructor
  · intro hss
    have hwhd : whd F ≤ 1 := (whd_le_one_iff_ss_le_two hF).mpr hss
    have hts : ts F ≤ 2 := (ts_le_iff hF).mpr (hasWhdLe_one_imp_hasTsLe_two ((whd_le_iff hF).mp hwhd))
    exact le_trans (rs_le_ts hF) hts
  · intro hrs; exact le_trans (ss_le_rs hF) hrs

/-- **Theorem 3(1) (`PROOF.md` §5 — Complete Resolution of Conjecture `con:ss3` on `USAT`):**
For EVERY unsatisfiable clause-set `F ∈ USAT`,
`ss(F) = 3 → rs(F) = 3` (and in fact `ss(F) = 3 ↔ rs(F) = 3`). -/
theorem theorem3_ss3_imp_rs3 {V : Type*} [DecidableEq V] {F : ClauseSet V} (hF : IsUnsat F) :
    (ss F = 3 → rs F = 3) ∧ (ss F = 3 ↔ rs F = 3) := by
  have hiff : ss F = 3 ↔ rs F = 3 := by
    have hle := ss_le_rs hF
    have h2 := ss_le_two_iff_rs_le_two hF
    constructor
    · intro hss
      have hrs3 : rs F ≤ 3 :=
        (rs_le_iff hF).mpr (hasStrictRes_imp_hasResSpaceLe
          (hasSemSpaceLe_three_imp_strictResSpaceLe_three ((ss_le_iff hF).mp (le_of_eq hss))).choose_spec)
      omega
    · intro hrs
      have hgt2 : ¬ ss F ≤ 2 := fun h => by have := h2.mp h; omega
      omega
  exact ⟨hiff.mp, hiff⟩

/-- **Theorem 3(2) (`PROOF.md` §5 — Extension to ALL Clause-Sets `F ∈ CLS`):**
Under the §2.3 extension (`sec:extmeasures`, L1973–1978), `extSs F = 3 ↔ extRs F = 3` holds
for EVERY clause-set `F ∈ CLS` (both satisfiable and unsatisfiable). -/
theorem theorem3_ext_ss3_iff_rs3 {V : Type*} [DecidableEq V] (F : ClauseSet V) :
    extSs F = 3 ↔ extRs F = 3 := by
  have hpt_le2 : ∀ G : ClauseSet V, IsUnsat G → (ss G ≤ 2 ↔ rs G ≤ 2) :=
    fun _ hG => ss_le_two_iff_rs_le_two hG
  have hpt_le3 : ∀ G : ClauseSet V, IsUnsat G → (ss G ≤ 3 ↔ rs G ≤ 3) := by
    intro G hG
    have hle := ss_le_rs hG
    have h3 := (theorem3_ss3_imp_rs3 hG).2
    have h2 := ss_le_two_iff_rs_le_two hG
    constructor
    · intro hss
      by_cases h : ss G ≤ 2
      · have := h2.mp h; omega
      · have : ss G = 3 := by omega
        have := h3.mp this; omega
    · intro hrs; omega
  unfold extSs extRs extMeasure
  split_ifs with hF
  · simp
  · let Sss := { m : ℕ | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧ IsUnsat (applyPartial φ F) ∧
        m = ss (applyPartial φ F) }
    let Srs := { m : ℕ | ∃ φ : PartialAssign V, φ.vars ⊆ F.vars ∧ IsUnsat (applyPartial φ F) ∧
        m = rs (applyPartial φ F) }
    have hne_ss : Sss.Nonempty := nonempty_extMeasure_set ss hF
    have hne_rs : Srs.Nonempty := nonempty_extMeasure_set rs hF
    have hbdd_ss : BddAbove Sss := (finite_extMeasure_set ss F).bddAbove
    have hbdd_rs : BddAbove Srs := (finite_extMeasure_set rs F).bddAbove
    have hle2 : sSup Sss ≤ 2 ↔ sSup Srs ≤ 2 := by
      constructor
      · intro h; apply csSup_le hne_rs
        rintro _ ⟨φ, hφv, hunsat, rfl⟩
        exact (hpt_le2 _ hunsat).mp (le_trans (le_csSup hbdd_ss ⟨φ, hφv, hunsat, rfl⟩) h)
      · intro h; apply csSup_le hne_ss
        rintro _ ⟨φ, hφv, hunsat, rfl⟩
        exact (hpt_le2 _ hunsat).mpr (le_trans (le_csSup hbdd_rs ⟨φ, hφv, hunsat, rfl⟩) h)
    have hle3 : sSup Sss ≤ 3 ↔ sSup Srs ≤ 3 := by
      constructor
      · intro h; apply csSup_le hne_rs
        rintro _ ⟨φ, hφv, hunsat, rfl⟩
        exact (hpt_le3 _ hunsat).mp (le_trans (le_csSup hbdd_ss ⟨φ, hφv, hunsat, rfl⟩) h)
      · intro h; apply csSup_le hne_ss
        rintro _ ⟨φ, hφv, hunsat, rfl⟩
        exact (hpt_le3 _ hunsat).mpr (le_trans (le_csSup hbdd_rs ⟨φ, hφv, hunsat, rfl⟩) h)
    change sSup Sss = 3 ↔ sSup Srs = 3
    omega

/-! ### Proposition 4: Explicit `k = 4` Local Obstruction Without vs With Axiom Re-Download -/

/-- Variables `0..5` correspond to `1..6` in `PROOF.md` Proposition 4 (`L298–306`). -/
def p4C1 : Clause (Fin 6) := ⟨{⟨1, false⟩, ⟨3, false⟩, ⟨4, false⟩}, by decide⟩
def p4C2 : Clause (Fin 6) := ⟨{⟨0, false⟩, ⟨3, true⟩, ⟨5, true⟩}, by decide⟩
def p4C3 : Clause (Fin 6) := ⟨{⟨0, true⟩, ⟨1, false⟩, ⟨3, true⟩}, by decide⟩
def p4C4 : Clause (Fin 6) := ⟨{⟨1, true⟩, ⟨3, true⟩, ⟨5, false⟩}, by decide⟩

def p4D1 : Clause (Fin 6) := ⟨{⟨0, false⟩, ⟨1, true⟩, ⟨3, true⟩}, by decide⟩
def p4D2 : Clause (Fin 6) := ⟨{⟨0, true⟩, ⟨3, true⟩, ⟨5, false⟩}, by decide⟩
def p4D3 : Clause (Fin 6) := ⟨{⟨1, false⟩, ⟨4, false⟩, ⟨5, true⟩}, by decide⟩

def p4R12 : Clause (Fin 6) := ⟨{⟨0, false⟩, ⟨1, false⟩, ⟨4, false⟩, ⟨5, true⟩}, by decide⟩
def p4R13 : Clause (Fin 6) := ⟨{⟨0, true⟩, ⟨1, false⟩, ⟨4, false⟩}, by decide⟩
def p4R23 : Clause (Fin 6) := ⟨{⟨1, false⟩, ⟨3, true⟩, ⟨5, true⟩}, by decide⟩

def p4G : ClauseSet (Fin 6) := {p4C1, p4C2, p4C3, p4C4}
def p4H : ClauseSet (Fin 6) := {p4D1, p4D2, p4D3}

private lemma p4_res_C2_C3 : IsResolvent p4C2 p4C3 p4R23 :=
  ⟨⟨0, false⟩, by decide, by decide⟩

private lemma p4_res_R23_C1 : IsResolvent p4R23 p4C1 p4D3 :=
  ⟨⟨3, true⟩, by decide, by decide⟩

private lemma p4_res_C2_C4 : IsResolvent p4C2 p4C4 p4D1 :=
  ⟨⟨5, true⟩, by decide, by decide⟩

private lemma p4_res_C3_C4 : IsResolvent p4C3 p4C4 p4D2 :=
  ⟨⟨1, false⟩, by decide, by decide⟩

private lemma p4_res_C1_C2 : IsResolvent p4C1 p4C2 p4R12 :=
  ⟨⟨3, false⟩, by decide, by decide⟩

private lemma p4_res_C1_C3 : IsResolvent p4C1 p4C3 p4R13 :=
  ⟨⟨3, false⟩, by decide, by decide⟩

/-- Every resolvent of two clauses in `p4G` is one of the 5 clauses `p4R12, p4R13, p4R23, p4D1, p4D2`. -/
private lemma p4_resolvent_mem_five {A B R : Clause (Fin 6)} (hA : A ∈ p4G) (hB : B ∈ p4G)
    (hR : IsResolvent A B R) :
    R = p4R12 ∨ R = p4R13 ∨ R = p4R23 ∨ R = p4D1 ∨ R = p4D2 := by
  have hno_self : ∀ X : Clause (Fin 6), ¬ IsResolvent X X R := by
    rintro X ⟨x, hpiv, _⟩
    have hm : x ∈ X.lits.filter (fun l => l.neg ∈ X.lits) := by rw [hpiv]; simp
    rcases Finset.mem_filter.mp hm with ⟨h1, h2⟩
    exact X.nontaut x h1 h2
  have hno_14 : ¬ IsResolvent p4C1 p4C4 R := by
    rintro ⟨x, hpiv, _⟩
    have hcard : (p4C1.lits.filter (fun l => l.neg ∈ p4C4.lits)).card = 1 := by
      rw [hpiv]; simp
    have h2 : (p4C1.lits.filter (fun l => l.neg ∈ p4C4.lits)).card = 2 := by decide
    omega
  simp only [p4G, Finset.mem_insert, Finset.mem_singleton] at hA hB
  rcases hA with rfl | rfl | rfl | rfl <;> rcases hB with rfl | rfl | rfl | rfl
  · exact (hno_self _ hR).elim
  · exact Or.inl (isResolvent_unique hR p4_res_C1_C2)
  · exact Or.inr (Or.inl (isResolvent_unique hR p4_res_C1_C3))
  · exact (hno_14 hR).elim
  · exact Or.inl (isResolvent_unique (isResolvent_comm hR) p4_res_C1_C2)
  · exact (hno_self _ hR).elim
  · exact Or.inr (Or.inr (Or.inl (isResolvent_unique hR p4_res_C2_C3)))
  · exact Or.inr (Or.inr (Or.inr (Or.inl (isResolvent_unique hR p4_res_C2_C4))))
  · exact Or.inr (Or.inl (isResolvent_unique (isResolvent_comm hR) p4_res_C1_C3))
  · exact Or.inr (Or.inr (Or.inl (isResolvent_unique (isResolvent_comm hR) p4_res_C2_C3)))
  · exact (hno_self _ hR).elim
  · exact Or.inr (Or.inr (Or.inr (Or.inr (isResolvent_unique hR p4_res_C3_C4))))
  · exact (hno_14 (isResolvent_comm hR)).elim
  · exact Or.inr (Or.inr (Or.inr (Or.inl (isResolvent_unique (isResolvent_comm hR) p4_res_C2_C4))))
  · exact Or.inr (Or.inr (Or.inr (Or.inr (isResolvent_unique (isResolvent_comm hR) p4_res_C3_C4))))
  · exact (hno_self _ hR).elim

/-- Helper: concrete 6-variable truth assignment from 6 booleans. -/
private def mkAssign6 (b0 b1 b2 b3 b4 b5 : Bool) : Fin 6 → Bool
  | ⟨0, _⟩ => b0
  | ⟨1, _⟩ => b1
  | ⟨2, _⟩ => b2
  | ⟨3, _⟩ => b3
  | ⟨4, _⟩ => b4
  | ⟨5, _⟩ => b5

/-- Decidable check for `Clause.satBy` on concrete clauses. -/
private instance Clause.instDecidableSatBy {V : Type*} [DecidableEq V] (τ : V → Bool)
    (C : Clause V) : Decidable (C.satBy τ) := by
  unfold Clause.satBy; infer_instance

private instance ClauseSet.instDecidableSatBy {V : Type*} [DecidableEq V] (τ : V → Bool)
    (F : ClauseSet V) : Decidable (F.satBy τ) := by
  unfold ClauseSet.satBy; infer_instance

/-- **Proposition 4 (`PROOF.md` §5, L295–307 — Local Obstruction at `k = 4`):**
For the satisfiable `4`-clause set `p4G` and its `3`-clause prime-implicate subset `p4H`:
1. `IsSat p4G` and `∀ D ∈ p4H, IsPrimeImplicate p4G D`;
2. **Impossibility without axiom re-downloads:** NO sequence `seq` of resolution and deletion steps
   (`ResStep ∅`) of clause-space `≤ 4` starting from `p4G` reaches any state `Mend ⊇ p4H`;
3. **Reachability with single re-downloadable clause `p4C4`:** there exists an explicit 5-step
   strict resolution sequence (`StrictResStep {p4C4}`, hence `ResStep {p4C4}`) of clause-space `≤ 4`
   from `p4G` to `p4H`. -/
theorem prop4_k4_local_obstruction :
    IsSat p4G ∧
    (∀ D ∈ p4H, IsPrimeImplicate p4G D) ∧
    (∀ seq : List (ClauseSet (Fin 6)),
      seq.head? = some p4G →
      (∀ M ∈ seq, M.card ≤ 4) →
      seq.IsChain (ResStep ∅) →
      ∀ Mend, seq.getLast? = some Mend → ¬ (p4H ⊆ Mend)) ∧
    (∃ seq : List (ClauseSet (Fin 6)),
      seq.head? = some p4G ∧
      seq.getLast? = some p4H ∧
      (∀ M ∈ seq, M.card ≤ 4) ∧
      seq.IsChain (StrictResStep {p4C4})) := by
  -- Part 1a: IsSat p4G
  have hGsat : IsSat p4G := ⟨mkAssign6 false false false true false false, by decide⟩
  -- Part 1b: ∀ D ∈ p4H, IsPrimeImplicate p4G D
  have hD1_ent : Entails p4G {p4D1} :=
    entails_trans (entails_of_subset (by decide : ({p4C2, p4C4} : ClauseSet (Fin 6)) ⊆ p4G))
      (isResolvent_sound p4_res_C2_C4)
  have hD2_ent : Entails p4G {p4D2} :=
    entails_trans (entails_of_subset (by decide : ({p4C3, p4C4} : ClauseSet (Fin 6)) ⊆ p4G))
      (isResolvent_sound p4_res_C3_C4)
  have hR23_ent : Entails p4G {p4R23} :=
    entails_trans (entails_of_subset (by decide : ({p4C2, p4C3} : ClauseSet (Fin 6)) ⊆ p4G))
      (isResolvent_sound p4_res_C2_C3)
  have hD3_ent : Entails p4G {p4D3} := by
    intro τ hτ
    refine isResolvent_sound p4_res_R23_C1 τ (fun E hE => ?_)
    simp only [Finset.mem_insert, Finset.mem_singleton] at hE
    rcases hE with rfl | rfl
    · exact hR23_ent τ hτ p4R23 (Finset.mem_singleton_self _)
    · exact hτ p4C1 (by decide)
  have hprime_helper : ∀ (D : Clause (Fin 6)), Entails p4G {D} →
      (∀ l ∈ D.lits, ∃ τ : Fin 6 → Bool, p4G.satBy τ ∧ ¬ (D.filter (fun x => x ≠ l)).satBy τ) →
      IsPrimeImplicate p4G D := by
    intro D hDent hcounter
    refine ⟨hDent, fun D' hss hD'ent => ?_⟩
    have hex : ∃ l ∈ D.lits, l ∉ D'.lits := by
      by_contra hno; push Not at hno
      exact hss.ne (Finset.Subset.antisymm hss.subset hno)
    rcases hex with ⟨l, hlD, hlnotD'⟩
    rcases hcounter l hlD with ⟨τ, hτG, hτns⟩
    rcases hD'ent τ hτG D' (Finset.mem_singleton_self D') with ⟨y, hyD', hye⟩
    exact hτns ⟨y, Finset.mem_filter.mpr ⟨hss.subset hyD', fun h => hlnotD' (h ▸ hyD')⟩, hye⟩
  have hHprime : ∀ D ∈ p4H, IsPrimeImplicate p4G D := by
    intro D hD
    simp only [p4H, Finset.mem_insert, Finset.mem_singleton] at hD
    rcases hD with rfl | rfl | rfl
    · apply hprime_helper p4D1 hD1_ent
      intro l hl
      simp only [p4D1, Finset.mem_insert, Finset.mem_singleton] at hl
      rcases hl with rfl | rfl | rfl
      · exact ⟨mkAssign6 false false false false false false, by decide, by decide⟩
      · exact ⟨mkAssign6 true true false false false true, by decide, by decide⟩
      · exact ⟨mkAssign6 true false false true false true, by decide, by decide⟩
    · apply hprime_helper p4D2 hD2_ent
      intro l hl
      simp only [p4D2, Finset.mem_insert, Finset.mem_singleton] at hl
      rcases hl with rfl | rfl | rfl
      · exact ⟨mkAssign6 true true false false false true, by decide, by decide⟩
      · exact ⟨mkAssign6 false false false true false true, by decide, by decide⟩
      · exact ⟨mkAssign6 false false false false false false, by decide, by decide⟩
    · apply hprime_helper p4D3 hD3_ent
      intro l hl
      simp only [p4D3, Finset.mem_insert, Finset.mem_singleton] at hl
      rcases hl with rfl | rfl | rfl
      · exact ⟨mkAssign6 false false false true true false, by decide, by decide⟩
      · exact ⟨mkAssign6 false true false true false false, by decide, by decide⟩
      · exact ⟨mkAssign6 true true false false true true, by decide, by decide⟩
  -- Part 2: Impossibility without re-downloads (via the 8 explicit counterexample assignments!)
  have hno_1step : ∀ C ∈ p4G, ¬ Entails (p4G.erase C) p4H ∧
      ∀ R, (R = p4R12 ∨ R = p4R13 ∨ R = p4R23 ∨ R = p4D1 ∨ R = p4D2) →
        ¬ Entails (insert R (p4G.erase C)) p4H := by
    have hkill : ∀ (S : ClauseSet (Fin 6)) (τ : Fin 6 → Bool),
        S.satBy τ → ¬ p4H.satBy τ → ¬ Entails S p4H :=
      fun S τ h1 h2 hent => h2 (hent τ h1)
    intro C hC
    simp only [p4G, Finset.mem_insert, Finset.mem_singleton] at hC
    rcases hC with rfl | rfl | rfl | rfl
    · refine ⟨hkill _ (mkAssign6 false true false true true false) (by decide) (by decide), ?_⟩
      rintro R (rfl | rfl | rfl | rfl | rfl)
      · exact hkill _ (mkAssign6 false true false true true false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 true true false true true false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false true false true true false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false true false true true false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false true false true true false) (by decide) (by decide)
    · refine ⟨hkill _ (mkAssign6 true false false false false false) (by decide) (by decide), ?_⟩
      rintro R (rfl | rfl | rfl | rfl | rfl)
      · exact hkill _ (mkAssign6 true false false false false false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 true false false false false false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 true false false false false false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 true true false false true false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 true false false false false false) (by decide) (by decide)
    · refine ⟨hkill _ (mkAssign6 false true false false true false) (by decide) (by decide), ?_⟩
      rintro R (rfl | rfl | rfl | rfl | rfl)
      · exact hkill _ (mkAssign6 false true false false true false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false true false false false true) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false true false false false true) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false true false false true false) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false true false false true false) (by decide) (by decide)
    · refine ⟨hkill _ (mkAssign6 false false false false false true) (by decide) (by decide), ?_⟩
      rintro R (rfl | rfl | rfl | rfl | rfl)
      · exact hkill _ (mkAssign6 false false false false false true) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false false false false false true) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false false false false false true) (by decide) (by decide)
      · exact hkill _ (mkAssign6 false false false false false true) (by decide) (by decide)
      · exact hkill _ (mkAssign6 true false false false false true) (by decide) (by decide)
  have hpart2 : ∀ seq : List (ClauseSet (Fin 6)),
      seq.head? = some p4G →
      (∀ M ∈ seq, M.card ≤ 4) →
      seq.IsChain (ResStep ∅) →
      ∀ Mend, seq.getLast? = some Mend → ¬ (p4H ⊆ Mend) := by
    intro seq hhead hcard hchain Mend hlast hHsub
    have hpos : 0 < seq.length := by cases seq <;> simp at hhead ⊢
    -- Every ResStep ∅ preserves entailment
    have hstep_ent : ∀ i (hi : i + 1 < seq.length), Entails (seq[i]' (by omega)) (seq[i + 1]'hi) := by
      intro i hi
      have hs := List.isChain_iff_getElem.mp hchain i hi
      rcases resStep_imp_semStep hs with hent | ⟨C, hC, _⟩
      · exact hent
      · exact (Finset.notMem_empty C hC).elim
    -- Backward induction: every state on seq entails Mend, hence entails p4H!
    have hall_ent : ∀ i (hi : i < seq.length), Entails (seq[i]'hi) p4H := by
      suffices ∀ d, ∀ i (hi : i < seq.length), seq.length - 1 - i ≤ d → Entails (seq[i]'hi) p4H from
        fun i hi => this (seq.length - 1 - i) i hi le_rfl
      intro d
      induction d with
      | zero =>
        intro i hi hd
        have heq : i = seq.length - 1 := by omega
        subst heq
        have hMend_eq : seq[seq.length - 1]'hi = Mend := by
          rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos hpos), Option.some.injEq] at hlast
          rw [List.getLast_eq_getElem] at hlast; exact hlast
        rw [hMend_eq]; exact entails_of_subset hHsub
      | succ d ih =>
        intro i hi hd
        by_cases hlast_i : i = seq.length - 1
        · exact ih i hi (by omega)
        · exact entails_trans (hstep_ent i (by omega)) (ih (i + 1) (by omega) (by omega))
    -- Find first index t where seq[t] = p4G and seq[t+1] ≠ p4G (must exist since ¬ p4H ⊆ p4G!)
    have hnot_sub_G : ¬ (p4H ⊆ p4G) := by decide
    have hex_leave : ∃ t, ∃ ht : t + 1 < seq.length, seq[t]' (by omega) = p4G ∧ seq[t + 1]'ht ≠ p4G := by
      by_contra hno
      push Not at hno
      have hallG : ∀ k (hk : k < seq.length), seq[k]'hk = p4G := by
        intro k; induction k with
        | zero =>
          intro hk; cases seq with | nil => simp at hhead | cons a r => simpa using hhead
        | succ k ih =>
          intro hk; exact hno k hk (ih (by omega))
      have hMend_eq : Mend = p4G := by
        rw [List.getLast?_eq_some_getLast (List.ne_nil_of_length_pos hpos), Option.some.injEq] at hlast
        rw [List.getLast_eq_getElem] at hlast
        exact hlast.symm.trans (hallG (seq.length - 1) (by omega))
      exact hnot_sub_G (hMend_eq ▸ hHsub)
    rcases hex_leave with ⟨t, ht, hGt, hne_next⟩
    have hstep := List.isChain_iff_getElem.mp hchain t ht
    rw [hGt] at hstep
    have hM_ent : Entails (seq[t + 1]'ht) p4H := hall_ent (t + 1) ht
    have hM_card : (seq[t + 1]'ht).card ≤ 4 := hcard _ (List.getElem_mem ht)
    have hG_card4 : p4G.card = 4 := by decide
    rcases hstep with ⟨A, hAG, B, hBG, R, hR, hsubR⟩ | hsubG | ⟨C, hC, _⟩
    · -- Resolution step seq[t+1] ⊆ insert R p4G with |seq[t+1]| ≤ 4 and seq[t+1] ≠ p4G
      have hRfive := p4_resolvent_mem_five hAG hBG hR
      have hRnotG : R ∉ p4G := by
        rcases hRfive with rfl | rfl | rfl | rfl | rfl <;> decide
      have hnot_G_sub : ¬ (p4G ⊆ seq[t + 1]'ht) := by
        intro hGsub
        have heq : p4G = seq[t + 1]'ht := Finset.eq_of_subset_of_card_le hGsub (by omega)
        exact hne_next heq.symm
      rcases Finset.not_subset.mp hnot_G_sub with ⟨C, hCG, hCnot⟩
      have hsub_er : seq[t + 1]'ht ⊆ insert R (p4G.erase C) := by
        intro D hD
        have hD' := hsubR hD
        simp only [Finset.mem_insert, Finset.mem_erase] at hD' ⊢
        rcases hD' with rfl | hDG
        · exact Or.inl rfl
        · exact Or.inr ⟨fun h => hCnot (h ▸ hD), hDG⟩
      exact (hno_1step C hCG).2 R hRfive (entails_trans (entails_of_subset hsub_er) hM_ent)
    · -- Pure deletion seq[t+1] ⊂ p4G
      have hnot_G_sub : ¬ (p4G ⊆ seq[t + 1]'ht) := fun h => hne_next (Finset.Subset.antisymm hsubG h)
      rcases Finset.not_subset.mp hnot_G_sub with ⟨C, hCG, hCnot⟩
      have hsub_er : seq[t + 1]'ht ⊆ p4G.erase C := fun D hD =>
        Finset.mem_erase.mpr ⟨fun h => hCnot (h ▸ hD), hsubG hD⟩
      exact (hno_1step C hCG).1 (entails_trans (entails_of_subset hsub_er) hM_ent)
    · exact (Finset.notMem_empty C hC).elim
  -- Part 3: Explicit 5-step strict resolution sequence with single re-downloadable clause p4C4
  let S1 : ClauseSet (Fin 6) := {p4C1, p4C2, p4C3, p4R23}
  let S2 : ClauseSet (Fin 6) := {p4D3, p4C2, p4C3}
  let S3 : ClauseSet (Fin 6) := {p4D3, p4C2, p4C3, p4C4}
  let S4 : ClauseSet (Fin 6) := {p4D3, p4D1, p4C3, p4C4}
  have hpart3 : ∃ seq : List (ClauseSet (Fin 6)),
      seq.head? = some p4G ∧ seq.getLast? = some p4H ∧
      (∀ M ∈ seq, M.card ≤ 4) ∧ seq.IsChain (StrictResStep {p4C4}) := by
    refine ⟨[p4G, S1, S2, S3, S4, p4H], rfl, rfl, ?_, ?_⟩
    · intro M hM
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hM
      rcases hM with rfl | rfl | rfl | rfl | rfl | rfl <;> decide
    · simp only [List.isChain_cons_cons, List.isChain_singleton, and_true]
      refine ⟨?_, ?_, ?_, ?_, ?_⟩
      · exact Or.inl ⟨p4C2, by decide, p4C3, by decide, p4R23, p4_res_C2_C3, by decide, by decide, by decide⟩
      · exact Or.inl ⟨p4R23, by decide, p4C1, by decide, p4D3, p4_res_R23_C1, by decide, by decide, by decide⟩
      · exact Or.inr ⟨p4C4, by decide, by decide, by decide⟩
      · exact Or.inl ⟨p4C2, by decide, p4C4, by decide, p4D1, p4_res_C2_C4, by decide, by decide, by decide⟩
      · exact Or.inl ⟨p4C3, by decide, p4C4, by decide, p4D2, p4_res_C3_C4, by decide, by decide, by decide⟩
  exact ⟨hGsat, hHprime, hpart2, hpart3⟩

end Theorem3AndProp4

/-! ## Section 5: Axiom Verification (`#print axioms`) -/

#print axioms exists_resTree_of_isUnsat
#print axioms hasTsLe_imp_hasResSpaceLe
#print axioms hasWhdLe_one_imp_hasTsLe_two
#print axioms lemma32_kConsistent_of_whd_gt
#print axioms lemma33_no_semSeq_of_kConsistent
#print axioms theorem1_whd_add_one_le_ss
#print axioms theorem1_ext_all_cls
#print axioms theorem1_ss3_imp_whd2
#print axioms php_hasHdLe
#print axioms php_hasTsLe
#print axioms ofphp_not_hasSemSpaceLe
#print axioms theorem2_php_exact_space
#print axioms lemma51_mus_le_three
#print axioms lemma52_prime_implicate_three
#print axioms hasSemSpaceLe_three_imp_strictResSpaceLe_three
#print axioms theorem3_ss3_imp_rs3
#print axioms theorem3_ext_ss3_iff_rs3
#print axioms prop4_k4_local_obstruction

end OpenMath.Beyersdorff2013SemSpaceWHardness

