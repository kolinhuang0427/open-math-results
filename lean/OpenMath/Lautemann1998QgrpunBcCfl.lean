import Mathlib.Computability.ContextFreeGrammar
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Sigma
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-!
# Separation of `BC(CFL)` and `FO(QGrp^{un})` (Lautemann–McKenzie–Schwentick–Vollmer 1998)

This file provides a complete, self-contained, axiom-free Lean 4 formalization resolving the
open question from Clemens Lautemann, Pierre McKenzie, Thomas Schwentick, and Heribert Vollmer,
*"The Descriptive Complexity Approach to LOGCFL"*, `arXiv:cs/9809114v1` (1998;
*J. Comput. System Sci.* 62(4):629–652, 2001), Section 5 (`a.tex`, ll. 1880–1896):

> *"We have several good candidates for membership in `FO(QGrp^{un}) \ BC(CFL)`,
> but so far have been unable to prove these two classes different."*

## Main Results

1. **Exact Definitions (`§1`):**
   - Ordered alphabet `Sigma3 = {0, 1, $}` and FIFO inner-product parity language `L_xor`.
   - Finite groupoids `FinGroupoid`, parenthesization evaluation `GroupoidEval` / `InW`,
     and first-order logic with unary groupoidal quantifiers `FOQGrpFormula` (without `BIT`,
     exact signature `{P_a, =, <, min, max, ¬, ∧, ∨, ∃, ∀, Q^{un}_{W(S,G)}}`), defining
     `InFOQGrpUn`.
   - Context-free languages using Mathlib's `Language.IsContextFree`, positive CFLs `InCFLPos`,
     and their finite Boolean closure `InBCCFL` (and `InBCCFLStar`).

2. **Upper Bound (`§2`):**
   - Explicit 6-element groupoid `G1` (`lemma1_G1`) and 2-element parity groupoid `G2`.
   - Explicit closed sentence `phiXor : FOQGrpFormula Sigma3` (`theorem1_L_xor_in_FOQGrpUn`:
     `InFOQGrpUn L_xor`).

3. **Full Chomsky Normal Form Theorem & `BC(CFL) ⊆ FO(QGrp^{un})` (`§3`):**
   - `exists_cnf_of_isContextFree`: every Mathlib `Language.IsContextFree` language over a
     finite alphabet agrees on nonempty words with a finite `CNFGrammar`.
   - `inBCCFL_subset_inFOQGrpUn`: every language in `BC(CFL)` belongs to `FO(QGrp^{un})`
     (formalizing Theorem `cfl` of Lautemann–McKenzie–Schwentick–Vollmer via the powerset
     groupoid on `Finset G.NT`).

4. **Lower Bound (`§4`):**
   - `lemma2_parse_tree_separator`: Planar Parse-Tree Separator Lemma (`|T| ≤ 2 |V|³ n³`,
     `|B(τ)| ≤ 3`, exact decomposition, slice combinatorial-rectangle property).
   - `lemma3_lindsey`: Walsh–Hadamard Lindsey's Lemma over `ℤ`.
   - `theorem2_L_xor_not_in_BCCFL`: `¬ InBCCFL L_xor` (and `theorem2_L_xor_not_bool_comb_CFL`
     for arbitrary Boolean combinations of Mathlib CFLs without `ε`-restrictions).
   - `corollary_BCCFL_strict_subset_FOQGrpUn`: `BC(CFL) ⊂neq FO(QGrp^{un})`.
-/

namespace OpenMath.Lautemann1998QgrpunBcCfl

open Classical

/-! ## §1. Alphabet, Separating Language `L_xor`, Groupoidal Logic `FO(QGrp^{un})`, and `BC(CFL)` -/

/-- The 3-letter linearly ordered alphabet `Σ = (0, 1, $)`. -/
inductive Sigma3 : Type
  | zero
  | one
  | dollar
  deriving DecidableEq, Repr

instance : Fintype Sigma3 where
  elems := {.zero, .one, .dollar}
  complete x := by cases x <;> simp

/-- Bit value of a letter (`1` for `.one`, `0` otherwise). -/
def bitVal : Sigma3 → ℕ
  | .one => 1
  | _ => 0

/-- Predicate holding on binary digits `{0, 1}`. -/
def isBit : Sigma3 → Prop
  | .zero => True
  | .one => True
  | .dollar => False

/-- The FIFO inner-product parity language over `{0, 1, $}⁺`:
`L_xor = { x $ y : |x| = |y| = m ≥ 1, x, y ∈ {0, 1}^m, ∑_{i=1}^m x_i y_i ≡ 1 (mod 2) }`. -/
def L_xor : Language Sigma3 :=
  { w : List Sigma3 |
    ∃ (x y : List Sigma3) (hxy : x.length = y.length),
      w = x ++ [.dollar] ++ y ∧
      1 ≤ x.length ∧
      (∀ c ∈ x, isBit c) ∧
      (∀ c ∈ y, isBit c) ∧
      (∑ i : Fin x.length, bitVal (x[i.val]'i.isLt) * bitVal (y[i.val]'(hxy ▸ i.isLt))) % 2 = 1 }

lemma L_xor_ne_nil {w : List Sigma3} (hw : w ∈ L_xor) : w ≠ [] := by
  rcases hw with ⟨x, y, _, rfl, _, _, _, _⟩
  simp

/-- A finite groupoid `(G, ·)` equipped with a linear order `Fin G.size` (`size ≥ 1`). -/
structure FinGroupoid where
  size : ℕ
  hsize : 1 ≤ size
  mul : Fin size → Fin size → Fin size

/-- `GroupoidEval G u g` holds iff the nonempty word `u` over `G` admits at least one
full parenthesization evaluating to `g`. -/
inductive GroupoidEval (G : FinGroupoid) : List (Fin G.size) → Fin G.size → Prop
  | single (g : Fin G.size) : GroupoidEval G [g] g
  | mul {u₁ u₂ : List (Fin G.size)} {g₁ g₂ : Fin G.size} :
      GroupoidEval G u₁ g₁ → GroupoidEval G u₂ g₂ →
      GroupoidEval G (u₁ ++ u₂) (G.mul g₁ g₂)

lemma GroupoidEval.length_pos {G : FinGroupoid} {u : List (Fin G.size)} {g : Fin G.size}
    (h : GroupoidEval G u g) : 0 < u.length := by
  induction h with
  | single _ => simp
  | mul _ _ ih₁ _ => simp; omega

lemma GroupoidEval.ne_nil {G : FinGroupoid} {u : List (Fin G.size)} {g : Fin G.size}
    (h : GroupoidEval G u g) : u ≠ [] :=
  List.ne_nil_of_length_pos h.length_pos

lemma groupoidEval_singleton {G : FinGroupoid} {a g : Fin G.size} :
    GroupoidEval G [a] g ↔ g = a := by
  constructor
  · intro h
    generalize hu : [a] = u at h
    cases h with
    | single x => exact (List.cons.inj hu).1.symm
    | @mul u₁ u₂ _ _ h₁ h₂ =>
      have l1 := h₁.length_pos
      have l2 := h₂.length_pos
      have hl : 1 = u₁.length + u₂.length := by
        simpa [List.length_append] using congrArg List.length hu
      omega
  · rintro rfl; exact GroupoidEval.single _

lemma groupoidEval_of_two_le {G : FinGroupoid} {u : List (Fin G.size)} {g : Fin G.size}
    (hu : 2 ≤ u.length) :
    GroupoidEval G u g ↔
      ∃ u₁ u₂ g₁ g₂, u = u₁ ++ u₂ ∧ u₁ ≠ [] ∧ u₂ ≠ [] ∧
        GroupoidEval G u₁ g₁ ∧ GroupoidEval G u₂ g₂ ∧ g = G.mul g₁ g₂ := by
  constructor
  · intro h
    cases h with
    | single _ => simp at hu
    | mul h₁ h₂ => exact ⟨_, _, _, _, rfl, h₁.ne_nil, h₂.ne_nil, h₁, h₂, rfl⟩
  · rintro ⟨u₁, u₂, g₁, g₂, rfl, _, _, h₁, h₂, rfl⟩
    exact GroupoidEval.mul h₁ h₂

/-- The groupoid word problem language `W(S, G) ⊆ G⁺`. -/
def InW (G : FinGroupoid) (S : Finset (Fin G.size)) (u : List (Fin G.size)) : Prop :=
  ∃ g ∈ S, GroupoidEval G u g

/-- First-order terms over word positions `{0, ..., n - 1}` with built-in constants `min`, `max`. -/
inductive Term : Type
  | var (v : ℕ)
  | minPos
  | maxPos

def Term.freeVars : Term → Finset ℕ
  | .var v => {v}
  | .minPos => ∅
  | .maxPos => ∅

def evalTerm {n : ℕ} (hn : 0 < n) (ρ : ℕ → Fin n) : Term → Fin n
  | .var v => ρ v
  | .minPos => ⟨0, hn⟩
  | .maxPos => ⟨n - 1, by omega⟩

lemma evalTerm_congr {n : ℕ} (hn : 0 < n) {ρ₁ ρ₂ : ℕ → Fin n} {t : Term}
    (h : ∀ v ∈ t.freeVars, ρ₁ v = ρ₂ v) :
    evalTerm hn ρ₁ t = evalTerm hn ρ₂ t := by
  cases t with
  | var v => exact h v (by simp [Term.freeVars])
  | minPos => rfl
  | maxPos => rfl

/-- Formulas of `FO(QGrp^{un})` over alphabet `α` (without `BIT`, `+`, or `×`):
letter predicates `P_a`, built-in `=`, `<`, constants `min`, `max`, Boolean connectives,
first-order quantifiers, and arbitrarily nested unary groupoidal quantifiers `Q^{un}_{W(S,G)}`. -/
inductive FOQGrpFormula (α : Type) : Type
  | letter (a : α) (t : Term)
  | eq (t₁ t₂ : Term)
  | lt (t₁ t₂ : Term)
  | not (φ : FOQGrpFormula α)
  | and (φ ψ : FOQGrpFormula α)
  | or (φ ψ : FOQGrpFormula α)
  | ex (v : ℕ) (φ : FOQGrpFormula α)
  | all (v : ℕ) (φ : FOQGrpFormula α)
  | qgrp (G : FinGroupoid) (S : Finset (Fin G.size))
      (v : ℕ) (phis : Fin (G.size - 1) → FOQGrpFormula α)

def FOQGrpFormula.freeVars {α : Type} : FOQGrpFormula α → Finset ℕ
  | .letter _ t => t.freeVars
  | .eq t₁ t₂ => t₁.freeVars ∪ t₂.freeVars
  | .lt t₁ t₂ => t₁.freeVars ∪ t₂.freeVars
  | .not φ => φ.freeVars
  | .and φ ψ => φ.freeVars ∪ ψ.freeVars
  | .or φ ψ => φ.freeVars ∪ ψ.freeVars
  | .ex v φ => φ.freeVars.erase v
  | .all v φ => φ.freeVars.erase v
  | .qgrp _ _ v phis => (Finset.univ.biUnion fun m => (phis m).freeVars).erase v

/-- Emits the least index `m ∈ {0, ..., s - 2}` with `P m`, or the default index `s - 1` if none. -/
noncomputable def firstTrue (s : ℕ) (hs : 1 ≤ s) (P : Fin (s - 1) → Prop) : Fin s :=
  if h : ∃ m : Fin (s - 1), P m then
    let hex : ∃ k : ℕ, ∃ hk : k < s - 1, P ⟨k, hk⟩ :=
      let ⟨m, hm⟩ := h; ⟨m.val, m.isLt, hm⟩
    ⟨Nat.find hex, by have := (Nat.find_spec hex).1; omega⟩
  else
    ⟨s - 1, by omega⟩

lemma firstTrue_congr {s : ℕ} (hs : 1 ≤ s) {P Q : Fin (s - 1) → Prop}
    (h : ∀ m, P m ↔ Q m) : firstTrue s hs P = firstTrue s hs Q := by
  have hPQ : P = Q := funext fun m => propext (h m)
  rw [hPQ]

lemma firstTrue_eq_of_first {s : ℕ} (hs : 1 ≤ s) {P : Fin (s - 1) → Prop}
    (m : Fin (s - 1)) (hm : P m) (hmin : ∀ m' : Fin (s - 1), m'.val < m.val → ¬ P m') :
    firstTrue s hs P = ⟨m.val, by omega⟩ := by
  have hex : ∃ m' : Fin (s - 1), P m' := ⟨m, hm⟩
  simp only [firstTrue, hex, ↓reduceDIte]
  apply Fin.ext
  dsimp only
  set hexN : ∃ k : ℕ, ∃ hk : k < s - 1, P ⟨k, hk⟩ := ⟨m.val, m.isLt, hm⟩
  have hle : Nat.find hexN ≤ m.val := Nat.find_min' hexN ⟨m.isLt, hm⟩
  have hge : m.val ≤ Nat.find hexN := by
    by_contra hlt
    push Not at hlt
    obtain ⟨hk, hPk⟩ := Nat.find_spec hexN
    exact hmin ⟨Nat.find hexN, hk⟩ hlt hPk
  omega

lemma firstTrue_eq_last {s : ℕ} (hs : 1 ≤ s) {P : Fin (s - 1) → Prop}
    (hnone : ∀ m : Fin (s - 1), ¬ P m) :
    firstTrue s hs P = ⟨s - 1, by omega⟩ := by
  have hnot : ¬ ∃ m : Fin (s - 1), P m := by push Not; exact hnone
  simp only [firstTrue, hnot, ↓reduceDIte]

/-- Exact semantics of `FO(QGrp^{un})` on a nonempty word `w : List α`. -/
noncomputable def evalFormula {α : Type} (w : List α) (hw : w ≠ [])
    (ρ : ℕ → Fin w.length) : FOQGrpFormula α → Prop
  | .letter a t =>
      let p := evalTerm (List.length_pos_of_ne_nil hw) ρ t
      w[p.val]'p.isLt = a
  | .eq t₁ t₂ =>
      evalTerm (List.length_pos_of_ne_nil hw) ρ t₁ =
      evalTerm (List.length_pos_of_ne_nil hw) ρ t₂
  | .lt t₁ t₂ =>
      evalTerm (List.length_pos_of_ne_nil hw) ρ t₁ <
      evalTerm (List.length_pos_of_ne_nil hw) ρ t₂
  | .not φ => ¬ evalFormula w hw ρ φ
  | .and φ ψ => evalFormula w hw ρ φ ∧ evalFormula w hw ρ ψ
  | .or φ ψ => evalFormula w hw ρ φ ∨ evalFormula w hw ρ ψ
  | .ex v φ => ∃ p : Fin w.length, evalFormula w hw (Function.update ρ v p) φ
  | .all v φ => ∀ p : Fin w.length, evalFormula w hw (Function.update ρ v p) φ
  | .qgrp G S v phis =>
      InW G S ((List.finRange w.length).map fun p =>
        firstTrue G.size G.hsize (fun m => evalFormula w hw (Function.update ρ v p) (phis m)))

lemma evalFormula_congr {α : Type} {w : List α} (hw : w ≠ [])
    {ρ₁ ρ₂ : ℕ → Fin w.length} {φ : FOQGrpFormula α}
    (h : ∀ v ∈ φ.freeVars, ρ₁ v = ρ₂ v) :
    evalFormula w hw ρ₁ φ ↔ evalFormula w hw ρ₂ φ := by
  induction φ generalizing ρ₁ ρ₂ with
  | letter a t =>
    simp only [evalFormula]
    have ht := evalTerm_congr (List.length_pos_of_ne_nil hw) h
    simp only [ht]
  | eq t₁ t₂ =>
    simp only [evalFormula]
    have h1 := evalTerm_congr (List.length_pos_of_ne_nil hw)
      (fun v hv => h v (Finset.mem_union_left _ hv))
    have h2 := evalTerm_congr (List.length_pos_of_ne_nil hw)
      (fun v hv => h v (Finset.mem_union_right _ hv))
    rw [h1, h2]
  | lt t₁ t₂ =>
    simp only [evalFormula]
    have h1 := evalTerm_congr (List.length_pos_of_ne_nil hw)
      (fun v hv => h v (Finset.mem_union_left _ hv))
    have h2 := evalTerm_congr (List.length_pos_of_ne_nil hw)
      (fun v hv => h v (Finset.mem_union_right _ hv))
    rw [h1, h2]
  | not φ ih =>
    simp only [evalFormula]
    exact not_congr (ih h)
  | and φ ψ ih₁ ih₂ =>
    simp only [evalFormula]
    exact and_congr
      (ih₁ fun v hv => h v (Finset.mem_union_left _ hv))
      (ih₂ fun v hv => h v (Finset.mem_union_right _ hv))
  | or φ ψ ih₁ ih₂ =>
    simp only [evalFormula]
    exact or_congr
      (ih₁ fun v hv => h v (Finset.mem_union_left _ hv))
      (ih₂ fun v hv => h v (Finset.mem_union_right _ hv))
  | ex v φ ih =>
    simp only [evalFormula]
    refine exists_congr fun p => ih fun u hu => ?_
    by_cases huv : u = v
    · subst huv; simp
    · simp only [Function.update_of_ne huv]
      exact h u (Finset.mem_erase.mpr ⟨huv, hu⟩)
  | all v φ ih =>
    simp only [evalFormula]
    refine forall_congr' fun p => ih fun u hu => ?_
    by_cases huv : u = v
    · subst huv; simp
    · simp only [Function.update_of_ne huv]
      exact h u (Finset.mem_erase.mpr ⟨huv, hu⟩)
  | qgrp G S v phis ih =>
    simp only [evalFormula]
    have hlist :
        ((List.finRange w.length).map fun p =>
          firstTrue G.size G.hsize (fun m => evalFormula w hw (Function.update ρ₁ v p) (phis m))) =
        ((List.finRange w.length).map fun p =>
          firstTrue G.size G.hsize (fun m => evalFormula w hw (Function.update ρ₂ v p) (phis m))) := by
      congr 1; funext p
      refine firstTrue_congr G.hsize fun m => ih m fun u hu => ?_
      by_cases huv : u = v
      · subst huv; simp
      · simp only [Function.update_of_ne huv]
        exact h u (Finset.mem_erase.mpr ⟨huv, Finset.mem_biUnion.mpr ⟨m, Finset.mem_univ m, hu⟩⟩)
    rw [hlist]

/-- Membership in `FO(QGrp^{un})` (without `BIT`) over `α⁺`. -/
def InFOQGrpUn {α : Type} (L : Language α) : Prop :=
  (∀ w ∈ L, w ≠ []) ∧
  ∃ φ : FOQGrpFormula α, φ.freeVars = ∅ ∧
    ∀ (w : List α) (hw : w ≠ []),
      w ∈ L ↔ evalFormula w hw (fun _ => ⟨0, List.length_pos_of_ne_nil hw⟩) φ

/-- Positive (`ε`-free) context-free languages, using Mathlib's `Language.IsContextFree`. -/
def InCFLPos {α : Type} (L : Language α) : Prop :=
  (∀ w ∈ L, w ≠ []) ∧ L.IsContextFree

def langUnion {α : Type} (L₁ L₂ : Language α) : Language α := { w | w ∈ L₁ ∨ w ∈ L₂ }
def langInter {α : Type} (L₁ L₂ : Language α) : Language α := { w | w ∈ L₁ ∧ w ∈ L₂ }
def langDiff {α : Type} (L₁ L₂ : Language α) : Language α := { w | w ∈ L₁ ∧ w ∉ L₂ }
def langCompl {α : Type} (L : Language α) : Language α := { w | w ∉ L }

@[simp] lemma mem_langUnion {α : Type} {L₁ L₂ : Language α} {w : List α} :
    w ∈ langUnion L₁ L₂ ↔ w ∈ L₁ ∨ w ∈ L₂ := Iff.rfl
@[simp] lemma mem_langInter {α : Type} {L₁ L₂ : Language α} {w : List α} :
    w ∈ langInter L₁ L₂ ↔ w ∈ L₁ ∧ w ∈ L₂ := Iff.rfl
@[simp] lemma mem_langDiff {α : Type} {L₁ L₂ : Language α} {w : List α} :
    w ∈ langDiff L₁ L₂ ↔ w ∈ L₁ ∧ w ∉ L₂ := Iff.rfl
@[simp] lemma mem_langCompl {α : Type} {L : Language α} {w : List α} :
    w ∈ langCompl L ↔ w ∉ L := Iff.rfl

/-- The Boolean closure `BC(CFL)` over nonempty words `α⁺` (`arXiv:cs/9809114v1`, §2). -/
inductive InBCCFL {α : Type} : Language α → Prop
  | base {L : Language α} : InCFLPos L → InBCCFL L
  | union {L₁ L₂ : Language α} : InBCCFL L₁ → InBCCFL L₂ → InBCCFL (langUnion L₁ L₂)
  | inter {L₁ L₂ : Language α} : InBCCFL L₁ → InBCCFL L₂ → InBCCFL (langInter L₁ L₂)
  | compl {L : Language α} : InBCCFL L → InBCCFL (langDiff { w : List α | w ≠ [] } L)

/-- The Boolean closure of all Mathlib CFLs in `α*` (without `ε`-free restriction). -/
inductive InBCCFLStar {α : Type} : Language α → Prop
  | base {L : Language α} : L.IsContextFree → InBCCFLStar L
  | union {L₁ L₂ : Language α} : InBCCFLStar L₁ → InBCCFLStar L₂ → InBCCFLStar (langUnion L₁ L₂)
  | inter {L₁ L₂ : Language α} : InBCCFLStar L₁ → InBCCFLStar L₂ → InBCCFLStar (langInter L₁ L₂)
  | compl {L : Language α} : InBCCFLStar L → InBCCFLStar (langCompl L)

lemma InBCCFL.exists_bool_comb {α : Type} {L : Language α} (hL : InBCCFL L) :
    (∀ w ∈ L, w ≠ []) ∧
    ∃ (k : ℕ) (Ls : Fin k → Language α) (B : (Fin k → Bool) → Bool),
      (∀ s, (Ls s).IsContextFree) ∧
      ∀ w : List α, w ≠ [] → (w ∈ L ↔ B (fun s => decide (w ∈ Ls s)) = true) := by
  induction hL with
  | base h =>
    refine ⟨h.1, 1, fun _ => _, fun v => v 0, fun _ => h.2, fun w _ => by simp⟩
  | @union L₁ L₂ _ _ ih₁ ih₂ =>
    rcases ih₁ with ⟨hne₁, k₁, Ls₁, B₁, hcf₁, hB₁⟩
    rcases ih₂ with ⟨hne₂, k₂, Ls₂, B₂, hcf₂, hB₂⟩
    refine ⟨fun w hw => hw.elim (hne₁ w) (hne₂ w), k₁ + k₂,
      fun s => if h : s.val < k₁ then Ls₁ ⟨s.val, h⟩ else Ls₂ ⟨s.val - k₁, by omega⟩,
      fun v => B₁ (fun i => v ⟨i.val, by omega⟩) || B₂ (fun j => v ⟨k₁ + j.val, by omega⟩),
      fun s => by dsimp only; split_ifs with h; exact hcf₁ _; exact hcf₂ _,
      fun w hw => ?_⟩
    simp only [mem_langUnion, Bool.or_eq_true, hB₁ w hw, hB₂ w hw]
    have h1 : (fun i : Fin k₁ =>
        decide (w ∈ if h : i.val < k₁ then Ls₁ ⟨i.val, h⟩ else Ls₂ ⟨i.val - k₁, by omega⟩)) =
        (fun i : Fin k₁ => decide (w ∈ Ls₁ i)) := by
      funext i; simp [i.isLt]
    have h2 : (fun j : Fin k₂ =>
        decide (w ∈ if h : k₁ + j.val < k₁ then Ls₁ ⟨k₁ + j.val, h⟩
          else Ls₂ ⟨k₁ + j.val - k₁, by omega⟩)) =
        (fun j : Fin k₂ => decide (w ∈ Ls₂ j)) := by
      funext j
      have hnot : ¬ (k₁ + j.val < k₁) := by omega
      simp [hnot]
    rw [h1, h2]
  | @inter L₁ L₂ _ _ ih₁ ih₂ =>
    rcases ih₁ with ⟨hne₁, k₁, Ls₁, B₁, hcf₁, hB₁⟩
    rcases ih₂ with ⟨_, k₂, Ls₂, B₂, hcf₂, hB₂⟩
    refine ⟨fun w hw => hne₁ w hw.1, k₁ + k₂,
      fun s => if h : s.val < k₁ then Ls₁ ⟨s.val, h⟩ else Ls₂ ⟨s.val - k₁, by omega⟩,
      fun v => B₁ (fun i => v ⟨i.val, by omega⟩) && B₂ (fun j => v ⟨k₁ + j.val, by omega⟩),
      fun s => by dsimp only; split_ifs with h; exact hcf₁ _; exact hcf₂ _,
      fun w hw => ?_⟩
    simp only [mem_langInter, Bool.and_eq_true, hB₁ w hw, hB₂ w hw]
    have h1 : (fun i : Fin k₁ =>
        decide (w ∈ if h : i.val < k₁ then Ls₁ ⟨i.val, h⟩ else Ls₂ ⟨i.val - k₁, by omega⟩)) =
        (fun i : Fin k₁ => decide (w ∈ Ls₁ i)) := by
      funext i; simp [i.isLt]
    have h2 : (fun j : Fin k₂ =>
        decide (w ∈ if h : k₁ + j.val < k₁ then Ls₁ ⟨k₁ + j.val, h⟩
          else Ls₂ ⟨k₁ + j.val - k₁, by omega⟩)) =
        (fun j : Fin k₂ => decide (w ∈ Ls₂ j)) := by
      funext j
      have hnot : ¬ (k₁ + j.val < k₁) := by omega
      simp [hnot]
    rw [h1, h2]
  | @compl L₁ _ ih =>
    rcases ih with ⟨_, k, Ls, B, hcf, hB⟩
    refine ⟨fun w hw => hw.1, k, Ls, fun v => !(B v), hcf, fun w hw => ?_⟩
    change (w ≠ [] ∧ w ∉ L₁) ↔ _
    simp only [hB w hw, eq_true hw, true_and]
    cases B (fun s => decide (w ∈ Ls s)) <;> simp

lemma InBCCFLStar.exists_bool_comb {α : Type} {L : Language α} (hL : InBCCFLStar L) :
    ∃ (k : ℕ) (Ls : Fin k → Language α) (B : (Fin k → Bool) → Bool),
      (∀ s, (Ls s).IsContextFree) ∧
      ∀ w : List α, w ≠ [] → (w ∈ L ↔ B (fun s => decide (w ∈ Ls s)) = true) := by
  induction hL with
  | base h =>
    exact ⟨1, fun _ => _, fun v => v 0, fun _ => h, fun w _ => by simp⟩
  | @union L₁ L₂ _ _ ih₁ ih₂ =>
    rcases ih₁ with ⟨k₁, Ls₁, B₁, hcf₁, hB₁⟩
    rcases ih₂ with ⟨k₂, Ls₂, B₂, hcf₂, hB₂⟩
    refine ⟨k₁ + k₂,
      fun s => if h : s.val < k₁ then Ls₁ ⟨s.val, h⟩ else Ls₂ ⟨s.val - k₁, by omega⟩,
      fun v => B₁ (fun i => v ⟨i.val, by omega⟩) || B₂ (fun j => v ⟨k₁ + j.val, by omega⟩),
      fun s => by dsimp only; split_ifs with h; exact hcf₁ _; exact hcf₂ _,
      fun w hw => ?_⟩
    simp only [mem_langUnion, Bool.or_eq_true, hB₁ w hw, hB₂ w hw]
    have h1 : (fun i : Fin k₁ =>
        decide (w ∈ if h : i.val < k₁ then Ls₁ ⟨i.val, h⟩ else Ls₂ ⟨i.val - k₁, by omega⟩)) =
        (fun i : Fin k₁ => decide (w ∈ Ls₁ i)) := by
      funext i; simp [i.isLt]
    have h2 : (fun j : Fin k₂ =>
        decide (w ∈ if h : k₁ + j.val < k₁ then Ls₁ ⟨k₁ + j.val, h⟩
          else Ls₂ ⟨k₁ + j.val - k₁, by omega⟩)) =
        (fun j : Fin k₂ => decide (w ∈ Ls₂ j)) := by
      funext j
      have hnot : ¬ (k₁ + j.val < k₁) := by omega
      simp [hnot]
    rw [h1, h2]
  | @inter L₁ L₂ _ _ ih₁ ih₂ =>
    rcases ih₁ with ⟨k₁, Ls₁, B₁, hcf₁, hB₁⟩
    rcases ih₂ with ⟨k₂, Ls₂, B₂, hcf₂, hB₂⟩
    refine ⟨k₁ + k₂,
      fun s => if h : s.val < k₁ then Ls₁ ⟨s.val, h⟩ else Ls₂ ⟨s.val - k₁, by omega⟩,
      fun v => B₁ (fun i => v ⟨i.val, by omega⟩) && B₂ (fun j => v ⟨k₁ + j.val, by omega⟩),
      fun s => by dsimp only; split_ifs with h; exact hcf₁ _; exact hcf₂ _,
      fun w hw => ?_⟩
    simp only [mem_langInter, Bool.and_eq_true, hB₁ w hw, hB₂ w hw]
    have h1 : (fun i : Fin k₁ =>
        decide (w ∈ if h : i.val < k₁ then Ls₁ ⟨i.val, h⟩ else Ls₂ ⟨i.val - k₁, by omega⟩)) =
        (fun i : Fin k₁ => decide (w ∈ Ls₁ i)) := by
      funext i; simp [i.isLt]
    have h2 : (fun j : Fin k₂ =>
        decide (w ∈ if h : k₁ + j.val < k₁ then Ls₁ ⟨k₁ + j.val, h⟩
          else Ls₂ ⟨k₁ + j.val - k₁, by omega⟩)) =
        (fun j : Fin k₂ => decide (w ∈ Ls₂ j)) := by
      funext j
      have hnot : ¬ (k₁ + j.val < k₁) := by omega
      simp [hnot]
    rw [h1, h2]
  | @compl L₁ _ ih =>
    rcases ih with ⟨k, Ls, B, hcf, hB⟩
    refine ⟨k, Ls, fun v => !(B v), hcf, fun w hw => ?_⟩
    simp only [mem_langCompl, hB w hw]
    cases B (fun s => decide (w ∈ Ls s)) <;> simp


/-! ## §2. Upper Bound: `L_xor ∈ FO(QGrp^{un})` (Lemma 1 & Theorem 1) -/

/-- The 6-element groupoid `G₁ = (a=0, b=1, e=2, p=3, q=4, ⊥=5)` for padded `{a^k b^k : k ≥ 1}`. -/
def g1Mul : Fin 6 → Fin 6 → Fin 6
  | 2, x => x
  | x, 2 => x
  | 0, 1 => 3
  | 3, 1 => 4
  | 0, 4 => 3
  | _, _ => 5

abbrev G1 : FinGroupoid where
  size := 6
  hsize := by omega
  mul := g1Mul

lemma g1Mul_e_left (x : Fin 6) : G1.mul 2 x = x := by revert x; decide
lemma g1Mul_e_right (x : Fin 6) : G1.mul x 2 = x := by revert x; decide
lemma g1Mul_ne_e (x y : Fin 6) (hx : x ≠ 2) (hy : y ≠ 2) : G1.mul x y ≠ 2 := by
  revert x y hx hy; decide
lemma g1Mul_ne_a (x y : Fin 6) (hx : x ≠ 2) (hy : y ≠ 2) : G1.mul x y ≠ 0 := by
  revert x y hx hy; decide
lemma g1Mul_ne_b (x y : Fin 6) (hx : x ≠ 2) (hy : y ≠ 2) : G1.mul x y ≠ 1 := by
  revert x y hx hy; decide
lemma g1Mul_eq_p_iff (x y : Fin 6) (hx : x ≠ 2) (hy : y ≠ 2) :
    G1.mul x y = 3 ↔ (x = 0 ∧ y = 1) ∨ (x = 0 ∧ y = 4) := by
  revert x y hx hy; decide
lemma g1Mul_eq_q_iff (x y : Fin 6) (hx : x ≠ 2) (hy : y ≠ 2) :
    G1.mul x y = 4 ↔ x = 3 ∧ y = 1 := by
  revert x y hx hy; decide

lemma list_replicate_cons {α : Type} (k : ℕ) (a : α) :
    a :: List.replicate k a = List.replicate (k + 1) a := rfl

lemma list_replicate_append_singleton {α : Type} (k : ℕ) (a : α) :
    List.replicate k a ++ [a] = List.replicate (k + 1) a := by
  induction k with
  | zero => rfl
  | succ k ih => simp [List.replicate_succ, ih]

/-- Strong inductive characterization of `G1` on `{a, b}⁺` (`PROOF.md` Lemma 1, Part 1). -/
lemma lemma1_ab (u : List (Fin 6)) (hne : u ≠ []) (hab : ∀ x ∈ u, x = 0 ∨ x = 1) :
    (¬ GroupoidEval G1 u 2) ∧
    (GroupoidEval G1 u 0 ↔ u = [0]) ∧
    (GroupoidEval G1 u 1 ↔ u = [1]) ∧
    (GroupoidEval G1 u 3 ↔ ∃ k ≥ 1, u = List.replicate k 0 ++ List.replicate k 1) ∧
    (GroupoidEval G1 u 4 ↔ ∃ k ≥ 1, u = List.replicate k 0 ++ List.replicate (k + 1) 1) := by
  suffices h : ∀ n, ∀ u : List (Fin 6), u.length = n → u ≠ [] → (∀ x ∈ u, x = 0 ∨ x = 1) →
      (¬ GroupoidEval G1 u 2) ∧
      (GroupoidEval G1 u 0 ↔ u = [0]) ∧
      (GroupoidEval G1 u 1 ↔ u = [1]) ∧
      (GroupoidEval G1 u 3 ↔ ∃ k ≥ 1, u = List.replicate k 0 ++ List.replicate k 1) ∧
      (GroupoidEval G1 u 4 ↔ ∃ k ≥ 1, u = List.replicate k 0 ++ List.replicate (k + 1) 1) from
    h u.length u rfl hne hab
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    intro u hlen hne hab
    by_cases h1 : n = 1
    · rcases u with _ | ⟨x, _ | _⟩
      · exact (hne rfl).elim
      · have hx := hab x (by simp)
        refine ⟨?_, ?_, ?_, ?_, ?_⟩
        · intro hev; rw [groupoidEval_singleton] at hev; rcases hx with rfl | rfl <;> exact absurd hev (by decide)
        · rw [groupoidEval_singleton]
          constructor
          · rintro rfl; rfl
          · intro h; exact (List.cons.inj h).1.symm
        · rw [groupoidEval_singleton]
          constructor
          · rintro rfl; rfl
          · intro h; exact (List.cons.inj h).1.symm
        · rw [groupoidEval_singleton]
          constructor
          · intro hx3; rcases hx with rfl | rfl <;> exact absurd hx3 (by decide)
          · rintro ⟨k, hk, heq⟩; have := congrArg List.length heq; simp at this; omega
        · rw [groupoidEval_singleton]
          constructor
          · intro hx4; rcases hx with rfl | rfl <;> exact absurd hx4 (by decide)
          · rintro ⟨k, hk, heq⟩; have := congrArg List.length heq; simp at this; omega
      · simp at hlen; omega
    · have hge2 : 2 ≤ u.length := by
        have := List.length_pos_of_ne_nil hne; omega
      have ih_sub : ∀ {v : List (Fin 6)}, v.length < n → v ≠ [] → (∀ x ∈ v, x = 0 ∨ x = 1) →
          (¬ GroupoidEval G1 v 2) ∧
          (GroupoidEval G1 v 0 ↔ v = [0]) ∧
          (GroupoidEval G1 v 1 ↔ v = [1]) ∧
          (GroupoidEval G1 v 3 ↔ ∃ k ≥ 1, v = List.replicate k 0 ++ List.replicate k 1) ∧
          (GroupoidEval G1 v 4 ↔ ∃ k ≥ 1, v = List.replicate k 0 ++ List.replicate (k + 1) 1) :=
        fun hv_lt => ih _ hv_lt _ rfl
      have hne_e : ¬ GroupoidEval G1 u 2 := by
        rw [groupoidEval_of_two_le hge2]
        rintro ⟨u₁, u₂, g₁, g₂, rfl, hne₁, hne₂, hev₁, hev₂, hmul⟩
        have l1 : u₁.length < n := by
          have := List.length_pos_of_ne_nil hne₂; simp at hlen; omega
        have l2 : u₂.length < n := by
          have := List.length_pos_of_ne_nil hne₁; simp at hlen; omega
        have h1_ih := ih_sub l1 hne₁ (fun x hx => hab x (List.mem_append_left _ hx))
        have h2_ih := ih_sub l2 hne₂ (fun x hx => hab x (List.mem_append_right _ hx))
        have hg1 : g₁ ≠ 2 := fun h => h1_ih.1 (h ▸ hev₁)
        have hg2 : g₂ ≠ 2 := fun h => h2_ih.1 (h ▸ hev₂)
        exact g1Mul_ne_e g₁ g₂ hg1 hg2 hmul.symm
      have ha : GroupoidEval G1 u 0 ↔ u = [0] := by
        constructor
        · rw [groupoidEval_of_two_le hge2]
          rintro ⟨u₁, u₂, g₁, g₂, rfl, hne₁, hne₂, hev₁, hev₂, hmul⟩
          have l1 : u₁.length < n := by
            have := List.length_pos_of_ne_nil hne₂; simp at hlen; omega
          have l2 : u₂.length < n := by
            have := List.length_pos_of_ne_nil hne₁; simp at hlen; omega
          have hg1 : g₁ ≠ 2 := fun h =>
            (ih_sub l1 hne₁ (fun x hx => hab x (List.mem_append_left _ hx))).1 (h ▸ hev₁)
          have hg2 : g₂ ≠ 2 := fun h =>
            (ih_sub l2 hne₂ (fun x hx => hab x (List.mem_append_right _ hx))).1 (h ▸ hev₂)
          exact absurd hmul.symm (g1Mul_ne_a g₁ g₂ hg1 hg2)
        · rintro rfl; simp at hge2
      have hb : GroupoidEval G1 u 1 ↔ u = [1] := by
        constructor
        · rw [groupoidEval_of_two_le hge2]
          rintro ⟨u₁, u₂, g₁, g₂, rfl, hne₁, hne₂, hev₁, hev₂, hmul⟩
          have l1 : u₁.length < n := by
            have := List.length_pos_of_ne_nil hne₂; simp at hlen; omega
          have l2 : u₂.length < n := by
            have := List.length_pos_of_ne_nil hne₁; simp at hlen; omega
          have hg1 : g₁ ≠ 2 := fun h =>
            (ih_sub l1 hne₁ (fun x hx => hab x (List.mem_append_left _ hx))).1 (h ▸ hev₁)
          have hg2 : g₂ ≠ 2 := fun h =>
            (ih_sub l2 hne₂ (fun x hx => hab x (List.mem_append_right _ hx))).1 (h ▸ hev₂)
          exact absurd hmul.symm (g1Mul_ne_b g₁ g₂ hg1 hg2)
        · rintro rfl; simp at hge2
      have hp : GroupoidEval G1 u 3 ↔ ∃ k ≥ 1, u = List.replicate k 0 ++ List.replicate k 1 := by
        rw [groupoidEval_of_two_le hge2]
        constructor
        · rintro ⟨u₁, u₂, g₁, g₂, rfl, hne₁, hne₂, hev₁, hev₂, hmul⟩
          have l1 : u₁.length < n := by
            have := List.length_pos_of_ne_nil hne₂; simp at hlen; omega
          have l2 : u₂.length < n := by
            have := List.length_pos_of_ne_nil hne₁; simp at hlen; omega
          have h1_ih := ih_sub l1 hne₁ (fun x hx => hab x (List.mem_append_left _ hx))
          have h2_ih := ih_sub l2 hne₂ (fun x hx => hab x (List.mem_append_right _ hx))
          have hg1 : g₁ ≠ 2 := fun h => h1_ih.1 (h ▸ hev₁)
          have hg2 : g₂ ≠ 2 := fun h => h2_ih.1 (h ▸ hev₂)
          rcases (g1Mul_eq_p_iff g₁ g₂ hg1 hg2).mp hmul.symm with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
          · have hu1 := h1_ih.2.1.mp hev₁
            have hu2 := h2_ih.2.2.1.mp hev₂
            exact ⟨1, le_rfl, by simp [hu1, hu2]⟩
          · have hu1 := h1_ih.2.1.mp hev₁
            rcases h2_ih.2.2.2.2.mp hev₂ with ⟨k, hk, hu2⟩
            refine ⟨k + 1, by omega, ?_⟩
            rw [hu1, hu2]
            simp [List.replicate_succ]
        · rintro ⟨k, hk, rfl⟩
          rcases k with _ | k
          · omega
          · by_cases hk0 : k = 0
            · subst hk0
              exact ⟨[0], [1], 0, 1, by simp, by simp, by simp,
                GroupoidEval.single 0, GroupoidEval.single 1, by decide⟩
            · have hk1 : 1 ≤ k := by omega
              let u₂ : List (Fin 6) := List.replicate k 0 ++ List.replicate (k + 1) 1
              have hu_eq : List.replicate (k + 1) 0 ++ List.replicate (k + 1) 1 = [0] ++ u₂ := by
                simp [u₂, List.replicate_succ]
              have l2 : u₂.length < n := by
                simp [u₂] at *; omega
              have hne₂ : u₂ ≠ [] := by intro h; have := congrArg List.length h; simp [u₂] at this
              have hab₂ : ∀ x ∈ u₂, x = 0 ∨ x = 1 := fun x hx =>
                hab x (by rw [hu_eq]; exact List.mem_append_right _ hx)
              have hev₂ : GroupoidEval G1 u₂ 4 :=
                (ih_sub l2 hne₂ hab₂).2.2.2.2.mpr ⟨k, hk1, rfl⟩
              exact ⟨[0], u₂, 0, 4, hu_eq, by simp, hne₂,
                GroupoidEval.single 0, hev₂, by decide⟩
      have hq : GroupoidEval G1 u 4 ↔
          ∃ k ≥ 1, u = List.replicate k 0 ++ List.replicate (k + 1) 1 := by
        rw [groupoidEval_of_two_le hge2]
        constructor
        · rintro ⟨u₁, u₂, g₁, g₂, rfl, hne₁, hne₂, hev₁, hev₂, hmul⟩
          have l1 : u₁.length < n := by
            have := List.length_pos_of_ne_nil hne₂; simp at hlen; omega
          have l2 : u₂.length < n := by
            have := List.length_pos_of_ne_nil hne₁; simp at hlen; omega
          have h1_ih := ih_sub l1 hne₁ (fun x hx => hab x (List.mem_append_left _ hx))
          have h2_ih := ih_sub l2 hne₂ (fun x hx => hab x (List.mem_append_right _ hx))
          have hg1 : g₁ ≠ 2 := fun h => h1_ih.1 (h ▸ hev₁)
          have hg2 : g₂ ≠ 2 := fun h => h2_ih.1 (h ▸ hev₂)
          rcases (g1Mul_eq_q_iff g₁ g₂ hg1 hg2).mp hmul.symm with ⟨rfl, rfl⟩
          rcases h1_ih.2.2.2.1.mp hev₁ with ⟨k, hk, hu1⟩
          have hu2 := h2_ih.2.2.1.mp hev₂
          refine ⟨k, hk, ?_⟩
          rw [hu1, hu2, List.append_assoc, list_replicate_append_singleton]
        · rintro ⟨k, hk, rfl⟩
          let u₁ : List (Fin 6) := List.replicate k 0 ++ List.replicate k 1
          have hu_eq : List.replicate k 0 ++ List.replicate (k + 1) 1 = u₁ ++ [1] := by
            rw [← list_replicate_append_singleton, ← List.append_assoc]
          have l1 : u₁.length < n := by
            simp [u₁] at *; omega
          have hne₁ : u₁ ≠ [] := by intro h; have := congrArg List.length h; simp [u₁] at this; omega
          have hab₁ : ∀ x ∈ u₁, x = 0 ∨ x = 1 := fun x hx =>
            hab x (by rw [hu_eq]; exact List.mem_append_left _ hx)
          have hev₁ : GroupoidEval G1 u₁ 3 :=
            (ih_sub l1 hne₁ hab₁).2.2.2.1.mpr ⟨k, hk, rfl⟩
          exact ⟨u₁, [1], 3, 1, hu_eq, hne₁, by simp, hev₁, GroupoidEval.single 1, by decide⟩
      exact ⟨hne_e, ha, hb, hp, hq⟩

/-- Erase all occurrences of the identity `e = 2` from a word over `G1`. -/
def eraseE (w : List (Fin 6)) : List (Fin 6) := w.filter (fun x => decide (x ≠ 2))

lemma eraseE_append (w₁ w₂ : List (Fin 6)) : eraseE (w₁ ++ w₂) = eraseE w₁ ++ eraseE w₂ := by
  simp [eraseE, List.filter_append]

lemma eraseE_split {w u₁ u₂ : List (Fin 6)} (h : eraseE w = u₁ ++ u₂)
    (h1 : u₁ ≠ []) (h2 : u₂ ≠ []) :
    ∃ w₁ w₂, w = w₁ ++ w₂ ∧ w₁ ≠ [] ∧ w₂ ≠ [] ∧ eraseE w₁ = u₁ ∧ eraseE w₂ = u₂ := by
  induction w generalizing u₁ with
  | nil => simp [eraseE] at h; exact (h1 h.1).elim
  | cons x xs ih =>
    by_cases hx : x = 2
    · subst hx
      have h' : eraseE xs = u₁ ++ u₂ := by simpa [eraseE] using h
      obtain ⟨w₁, w₂, rfl, hw1, hw2, he1, he2⟩ := ih h' h1
      exact ⟨2 :: w₁, w₂, rfl, by simp, hw2, by simpa [eraseE] using he1, he2⟩
    · have h' : x :: eraseE xs = u₁ ++ u₂ := by simpa [eraseE, hx] using h
      rcases u₁ with _ | ⟨a, as⟩
      · exact (h1 rfl).elim
      · simp only [List.cons_append, List.cons.injEq] at h'
        rcases h' with ⟨rfl, htail⟩
        by_cases has : as = []
        · subst has
          have hxs_ne : xs ≠ [] := by
            intro hnil; subst hnil; simp [eraseE] at htail; exact h2 htail
          exact ⟨[x], xs, rfl, by simp, hxs_ne, by simp [eraseE, hx], by simpa using htail⟩
        · obtain ⟨w₁, w₂, rfl, _, hw2, he1, he2⟩ := ih htail has
          exact ⟨x :: w₁, w₂, rfl, by simp, hw2, by simpa [eraseE, hx] using he1, he2⟩

/-- Erasure invariance of `G1` (`PROOF.md` Lemma 1, Part 2). -/
lemma lemma1_erase (w : List (Fin 6)) (hne : w ≠ []) (hdom : ∀ x ∈ w, x = 0 ∨ x = 1 ∨ x = 2) :
    (eraseE w = [] → ∀ g, GroupoidEval G1 w g ↔ g = 2) ∧
    (eraseE w ≠ [] → ∀ g, GroupoidEval G1 w g ↔ GroupoidEval G1 (eraseE w) g) := by
  suffices h : ∀ n, ∀ w : List (Fin 6), w.length = n → w ≠ [] →
      (∀ x ∈ w, x = 0 ∨ x = 1 ∨ x = 2) →
      (eraseE w = [] → ∀ g, GroupoidEval G1 w g ↔ g = 2) ∧
      (eraseE w ≠ [] → ∀ g, GroupoidEval G1 w g ↔ GroupoidEval G1 (eraseE w) g) from
    h w.length w rfl hne hdom
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    intro w hlen hne hdom
    by_cases h1 : n = 1
    · rcases w with _ | ⟨x, _ | _⟩
      · exact (hne rfl).elim
      · constructor
        · intro he g
          have hx : x = 2 := by
            by_contra hne2; simp [eraseE, hne2] at he
          subst hx; exact groupoidEval_singleton
        · intro hneE g
          have hx : x ≠ 2 := by
            intro h2; subst h2; simp [eraseE] at hneE
          simp [eraseE, hx]
      · simp at hlen; omega
    · have hge2 : 2 ≤ w.length := by
        have := List.length_pos_of_ne_nil hne; omega
      have ih_sub : ∀ {v : List (Fin 6)}, v.length < n → v ≠ [] →
          (∀ x ∈ v, x = 0 ∨ x = 1 ∨ x = 2) →
          (eraseE v = [] → ∀ g, GroupoidEval G1 v g ↔ g = 2) ∧
          (eraseE v ≠ [] → ∀ g, GroupoidEval G1 v g ↔ GroupoidEval G1 (eraseE v) g) :=
        fun hv_lt => ih _ hv_lt _ rfl
      constructor
      · intro he g
        rw [groupoidEval_of_two_le hge2]
        constructor
        · rintro ⟨w₁, w₂, g₁, g₂, rfl, hne₁, hne₂, hev₁, hev₂, rfl⟩
          have l1 : w₁.length < n := by
            have := List.length_pos_of_ne_nil hne₂; simp at hlen; omega
          have l2 : w₂.length < n := by
            have := List.length_pos_of_ne_nil hne₁; simp at hlen; omega
          rw [eraseE_append, List.append_eq_nil_iff] at he
          have hg1 := (ih_sub l1 hne₁ (fun x hx => hdom x (List.mem_append_left _ hx))).1 he.1 g₁ |>.mp hev₁
          have hg2 := (ih_sub l2 hne₂ (fun x hx => hdom x (List.mem_append_right _ hx))).1 he.2 g₂ |>.mp hev₂
          subst hg1; subst hg2; decide
        · rintro rfl
          rcases w with _ | ⟨x, xs⟩
          · exact (hne rfl).elim
          · have hxs_ne : xs ≠ [] := by
              intro hnil; subst hnil; simp at hge2
            have he' : eraseE [x] = [] ∧ eraseE xs = [] := by
              have : [x] ++ xs = x :: xs := rfl
              rw [← this, eraseE_append, List.append_eq_nil_iff] at he
              exact he
            have l1 : ([x] : List (Fin 6)).length < n := by simp at *; omega
            have l2 : xs.length < n := by simp at *; omega
            have hev₁ := (ih_sub l1 (by simp) (fun y hy => hdom y (by
              have : y = x := by simpa using hy
              subst this; exact List.mem_cons_self))).1 he'.1 2 |>.mpr rfl
            have hev₂ := (ih_sub l2 hxs_ne (fun y hy => hdom y (List.mem_cons_of_mem _ hy))).1 he'.2 2 |>.mpr rfl
            exact ⟨[x], xs, 2, 2, rfl, by simp, hxs_ne, hev₁, hev₂, by decide⟩
      · intro hneE g
        constructor
        · intro hev
          rw [groupoidEval_of_two_le hge2] at hev
          rcases hev with ⟨w₁, w₂, g₁, g₂, rfl, hne₁, hne₂, hev₁, hev₂, rfl⟩
          have l1 : w₁.length < n := by
            have := List.length_pos_of_ne_nil hne₂; simp at hlen; omega
          have l2 : w₂.length < n := by
            have := List.length_pos_of_ne_nil hne₁; simp at hlen; omega
          have h1_ih := ih_sub l1 hne₁ (fun x hx => hdom x (List.mem_append_left _ hx))
          have h2_ih := ih_sub l2 hne₂ (fun x hx => hdom x (List.mem_append_right _ hx))
          rw [eraseE_append] at hneE ⊢
          by_cases he1 : eraseE w₁ = []
          · have hg1 : g₁ = 2 := (h1_ih.1 he1 g₁).mp hev₁
            have he2 : eraseE w₂ ≠ [] := by simpa [he1] using hneE
            have hev2' := (h2_ih.2 he2 g₂).mp hev₂
            rw [he1, hg1, List.nil_append, g1Mul_e_left]; exact hev2'
          · by_cases he2 : eraseE w₂ = []
            · have hg2 : g₂ = 2 := (h2_ih.1 he2 g₂).mp hev₂
              have hev1' := (h1_ih.2 he1 g₁).mp hev₁
              rw [he2, hg2, List.append_nil, g1Mul_e_right]; exact hev1'
            · exact GroupoidEval.mul ((h1_ih.2 he1 g₁).mp hev₁) ((h2_ih.2 he2 g₂).mp hev₂)
        · intro hev
          by_cases hlenE : (eraseE w).length = 1
          · rcases hE : eraseE w with _ | ⟨x, _ | _⟩
            · exact (hneE hE).elim
            · rw [hE, groupoidEval_singleton] at hev; subst g
              rcases w with _ | ⟨y, ys⟩
              · exact (hne rfl).elim
              · have hys_ne : ys ≠ [] := by intro hnil; subst hnil; simp at hge2
                have l1 : ([y] : List (Fin 6)).length < n := by simp at *; omega
                have l2 : ys.length < n := by simp at *; omega
                have h1_ih := ih_sub l1 (by simp) (fun z hz => hdom z (by
                  have : z = y := by simpa using hz
                  subst this; exact List.mem_cons_self))
                have h2_ih := ih_sub l2 hys_ne (fun z hz => hdom z (List.mem_cons_of_mem _ hz))
                by_cases hy2 : y = 2
                · subst hy2
                  have hysE : eraseE ys = [x] := by simpa [eraseE] using hE
                  have hev₁ : GroupoidEval G1 [2] 2 := GroupoidEval.single 2
                  have hev₂ : GroupoidEval G1 ys x :=
                    (h2_ih.2 (by rw [hysE]; simp) x).mpr (by rw [hysE]; exact GroupoidEval.single (G := G1) x)
                  have hm := GroupoidEval.mul hev₁ hev₂
                  rw [g1Mul_e_left] at hm; exact hm
                · have hE' : y :: eraseE ys = [x] := by simpa [eraseE, hy2] using hE
                  simp only [List.cons.injEq] at hE'
                  rcases hE' with ⟨hyx, hysE⟩
                  subst hyx
                  have hev₁ : GroupoidEval G1 [y] y := GroupoidEval.single (G := G1) y
                  have hev₂ : GroupoidEval G1 ys 2 := (h2_ih.1 hysE 2).mpr rfl
                  have hm := GroupoidEval.mul hev₁ hev₂
                  rw [g1Mul_e_right] at hm; exact hm
            · simp [hE] at hlenE
          · have hge2E : 2 ≤ (eraseE w).length := by
              have := List.length_pos_of_ne_nil hneE; omega
            rw [groupoidEval_of_two_le hge2E] at hev
            rcases hev with ⟨u₁, u₂, g₁, g₂, hu_eq, hu1_ne, hu2_ne, hev₁, hev₂, rfl⟩
            obtain ⟨w₁, w₂, rfl, hw1_ne, hw2_ne, he1, he2⟩ := eraseE_split hu_eq hu1_ne hu2_ne
            have l1 : w₁.length < n := by
              have := List.length_pos_of_ne_nil hw2_ne; simp at hlen; omega
            have l2 : w₂.length < n := by
              have := List.length_pos_of_ne_nil hw1_ne; simp at hlen; omega
            have h1_ih := ih_sub l1 hw1_ne (fun x hx => hdom x (List.mem_append_left _ hx))
            have h2_ih := ih_sub l2 hw2_ne (fun x hx => hdom x (List.mem_append_right _ hx))
            exact GroupoidEval.mul
              ((h1_ih.2 (by rw [he1]; exact hu1_ne) g₁).mpr (by rw [he1]; exact hev₁))
              ((h2_ih.2 (by rw [he2]; exact hu2_ne) g₂).mpr (by rw [he2]; exact hev₂))

/-- **Lemma 1 (`PROOF.md` §2.1):** For every nonempty word `w ∈ {a, b, e}⁺`,
`w ∈ W({p}, G₁)` iff `eraseE w ∈ {a^k b^k : k ≥ 1}`. -/
theorem lemma1_G1 (w : List (Fin 6)) (hne : w ≠ []) (hdom : ∀ x ∈ w, x = 0 ∨ x = 1 ∨ x = 2) :
    InW G1 {3} w ↔ ∃ k ≥ 1, eraseE w = List.replicate k 0 ++ List.replicate k 1 := by
  have he := lemma1_erase w hne hdom
  simp only [InW, Finset.mem_singleton, exists_eq_left]
  by_cases hE : eraseE w = []
  · rw [he.1 hE]
    constructor
    · intro h; exact absurd h (by decide)
    · rintro ⟨k, hk, heq⟩; rw [hE] at heq
      have := congrArg List.length heq; simp at this; omega
  · rw [he.2 hE]
    have hab : ∀ x ∈ eraseE w, x = 0 ∨ x = 1 := by
      intro x hx
      simp only [eraseE, List.mem_filter, decide_eq_true_eq] at hx
      rcases hdom x hx.1 with h0 | h1 | h2
      · exact Or.inl h0
      · exact Or.inr h1
      · exact (hx.2 h2).elim
    exact (lemma1_ab (eraseE w) hE hab).2.2.2.1

/-- The 2-element parity groupoid `G₂ = (1, 0)` under addition mod 2 (`0` = bit `1`, `1` = bit `0`). -/
def g2Mul : Fin 2 → Fin 2 → Fin 2 := fun x y => if x = y then 1 else 0

abbrev G2 : FinGroupoid where
  size := 2
  hsize := by omega
  mul := g2Mul

def g2Bit : Fin 2 → ℕ
  | 0 => 1
  | 1 => 0

lemma g2Bit_mul (x y : Fin 2) : g2Bit (G2.mul x y) = (g2Bit x + g2Bit y) % 2 := by
  revert x y; decide

lemma groupoidEval_G2_sound {u : List (Fin G2.size)} {g : Fin G2.size} (h : GroupoidEval G2 u g) :
    g2Bit g = (u.map g2Bit).sum % 2 := by
  induction h with
  | single x =>
    have : g2Bit x < 2 := by revert x; decide
    simp [Nat.mod_eq_of_lt this]
  | mul _ _ ih₁ ih₂ =>
    rw [g2Bit_mul, List.map_append, List.sum_append, ih₁, ih₂, Nat.add_mod, Nat.mod_mod, Nat.mod_mod, ← Nat.add_mod]

lemma groupoidEval_G2_complete (u : List (Fin 2)) (hne : u ≠ []) :
    GroupoidEval G2 u (if (u.map g2Bit).sum % 2 = 1 then 0 else 1) := by
  induction u with
  | nil => exact (hne rfl).elim
  | cons x xs ih =>
    cases xs with
    | nil =>
      fin_cases x <;> simpa [g2Bit] using GroupoidEval.single _
    | cons y ys =>
      have hsub := ih (by simp)
      have hm := GroupoidEval.mul (GroupoidEval.single x) hsub
      have hbit := groupoidEval_G2_sound hm
      simp only [List.singleton_append] at hbit hm
      have hgoal : g2Mul x (if ((y :: ys).map g2Bit).sum % 2 = 1 then 0 else 1) =
          if ((x :: y :: ys).map g2Bit).sum % 2 = 1 then 0 else 1 := by
        set a : Fin 2 := g2Mul x (if ((y :: ys).map g2Bit).sum % 2 = 1 then 0 else 1)
        change g2Bit a = ((x :: y :: ys).map g2Bit).sum % 2 at hbit
        have hbmod : ((x :: y :: ys).map g2Bit).sum % 2 = 0 ∨ ((x :: y :: ys).map g2Bit).sum % 2 = 1 := by
          omega
        have ha0 : ∀ z : Fin 2, g2Bit z = 0 → z = 1 := by decide
        have ha1 : ∀ z : Fin 2, g2Bit z = 1 → z = 0 := by decide
        rcases hbmod with h0 | h1
        · rw [h0] at hbit; simp only [h0, show (0 : ℕ) ≠ 1 by omega, ↓reduceIte]
          exact ha0 a hbit
        · rw [h1] at hbit; simp only [h1, ↓reduceIte]
          exact ha1 a hbit
      rw [hgoal] at hm; exact hm

lemma inW_G2_iff (u : List (Fin 2)) (hne : u ≠ []) :
    InW G2 {0} u ↔ (u.map g2Bit).sum % 2 = 1 := by
  simp only [InW, Finset.mem_singleton, exists_eq_left]
  constructor
  · intro h; have := groupoidEval_G2_sound h; simpa [g2Bit] using this.symm
  · intro h; simpa [h] using groupoidEval_G2_complete u hne

/-! ### Explicit `FO(QGrp^{un})` Sentence `phiXor` -/

-- Fixed variable names (no shadowing): d = 0, i0 = 1, i = 2, j = 3, z = 4.
private abbrev vD : ℕ := 0
private abbrev vI0 : ℕ := 1
private abbrev vI : ℕ := 2
private abbrev vJ : ℕ := 3
private abbrev vZ : ℕ := 4

def fLe (t₁ t₂ : Term) : FOQGrpFormula Sigma3 := .or (.lt t₁ t₂) (.eq t₁ t₂)
def fTrue : FOQGrpFormula Sigma3 := .eq (.var vZ) (.var vZ)
def fFalse : FOQGrpFormula Sigma3 := .not fTrue
def fPred (t₁ t₂ : Term) : FOQGrpFormula Sigma3 :=
  .and (.lt t₁ t₂) (.not (.ex vZ (.and (.lt t₁ (.var vZ)) (.lt (.var vZ) t₂))))

/-- `same_offset(tI, tJ, tD)` using the 6-element groupoid `G1` with `S₁ = {p}`. -/
def fSameOffset (tI tJ tD : Term) : FOQGrpFormula Sigma3 :=
  .qgrp G1 {3} vZ fun m =>
    match m.val with
    | 0 => fLe (.var vZ) tI
    | 1 => .and (.lt tD (.var vZ)) (fLe (.var vZ) tJ)
    | 2 => fTrue
    | _ => fFalse

def fFmt : FOQGrpFormula Sigma3 :=
  .and (.letter .dollar (.var vD))
    (.and
      (.all vZ (.or (.and (.letter .dollar (.var vZ)) (.eq (.var vZ) (.var vD)))
                    (.and (.not (.letter .dollar (.var vZ))) (.not (.eq (.var vZ) (.var vD))))))
      (.all vZ (.or (.eq (.var vZ) (.var vD))
                    (.or (.letter .zero (.var vZ)) (.letter .one (.var vZ))))))

def fMatch : FOQGrpFormula Sigma3 :=
  .and (.lt (.var vI) (.var vD))
    (.and (.letter .one (.var vI))
      (.ex vJ (.and (.lt (.var vD) (.var vJ))
                (.and (.letter .one (.var vJ))
                  (fSameOffset (.var vI) (.var vJ) (.var vD))))))

def fOdd : FOQGrpFormula Sigma3 :=
  .qgrp G2 {0} vI (fun _ => fMatch)

/-- The explicit closed `FO(QGrp^{un})` sentence recognizing `L_xor` (`PROOF.md` §2.2). -/
def phiXor : FOQGrpFormula Sigma3 :=
  .ex vD
    (.and fFmt
      (.and (.lt .minPos (.var vD))
        (.and (.lt (.var vD) .maxPos)
          (.and (.ex vI0 (.and (fPred (.var vI0) (.var vD))
                               (fSameOffset (.var vI0) .maxPos (.var vD))))
                fOdd))))

lemma phiXor_closed : phiXor.freeVars = ∅ := by
  have hso : ∀ tI tJ tD,
      (fSameOffset tI tJ tD).freeVars ⊆ tI.freeVars ∪ tJ.freeVars ∪ tD.freeVars := by
    intro tI tJ tD v hv
    simp only [fSameOffset, FOQGrpFormula.freeVars, Finset.mem_erase, Finset.mem_biUnion,
      Finset.mem_univ, true_and] at hv
    rcases hv with ⟨hvZ, m, hm⟩
    fin_cases m <;>
      simp [fLe, fTrue, fFalse, FOQGrpFormula.freeVars, Term.freeVars, hvZ] at hm ⊢ <;>
      tauto
  have hfmt : fFmt.freeVars ⊆ {vD} := by
    intro v hv
    simp [fFmt, FOQGrpFormula.freeVars, Term.freeVars] at hv ⊢
    tauto
  have hpred : ∀ t₁ t₂, (fPred t₁ t₂).freeVars ⊆ t₁.freeVars ∪ t₂.freeVars := by
    intro t₁ t₂ v hv
    simp [fPred, FOQGrpFormula.freeVars, Term.freeVars] at hv ⊢
    tauto
  have hmatch : fMatch.freeVars ⊆ {vI, vD} := by
    intro v hv
    simp only [fMatch, FOQGrpFormula.freeVars, Term.freeVars, Finset.mem_union,
      Finset.mem_erase, Finset.mem_singleton, Finset.mem_insert] at hv ⊢
    rcases hv with (rfl | rfl) | rfl | ⟨hvJ, (rfl | rfl) | rfl | hso'⟩
    · exact Or.inl rfl
    · exact Or.inr rfl
    · exact Or.inl rfl
    · exact Or.inr rfl
    · exact (hvJ rfl).elim
    · exact (hvJ rfl).elim
    · have hsub := hso _ _ _ hso'
      simp [Term.freeVars, hvJ] at hsub
      tauto
  have hodd : fOdd.freeVars ⊆ {vD} := by
    intro v hv
    simp only [fOdd, FOQGrpFormula.freeVars, Finset.mem_erase, Finset.mem_biUnion,
      Finset.mem_univ, true_and] at hv
    rcases hv with ⟨hvI, _, hm⟩
    have := hmatch hm
    simp [hvI] at this ⊢
    exact this
  ext v
  simp only [phiXor, FOQGrpFormula.freeVars, Term.freeVars, Finset.mem_erase, Finset.mem_union,
    Finset.notMem_empty, Finset.empty_union, Finset.union_empty, Finset.mem_singleton, iff_false]
  rintro ⟨hvD, h1 | h2 | h3 | ⟨hvI0, hp | hso'⟩ | h5⟩
  · exact hvD (Finset.mem_singleton.mp (hfmt h1))
  · exact hvD h2
  · exact hvD h3
  · have := hpred _ _ hp
    simp [Term.freeVars, hvI0, hvD] at this
  · have := hso _ _ _ hso'
    simp [Term.freeVars, hvI0, hvD] at this
  · exact hvD (Finset.mem_singleton.mp (hodd h5))

lemma eraseE_sameOffset_word {n : ℕ} (i d j : Fin n) (hid : i < d) (hdj : d < j) :
    eraseE ((List.finRange n).map fun p : Fin n =>
      if p ≤ i then (0 : Fin 6)
      else if d < p ∧ p ≤ j then (1 : Fin 6)
      else (2 : Fin 6)) =
    List.replicate (i.val + 1) 0 ++ List.replicate (j.val - d.val) 1 := by
  have haux : ∀ k (hk : k ≤ n),
      eraseE ((List.finRange n).take k |>.map fun p : Fin n =>
        if p ≤ i then (0 : Fin 6)
        else if d < p ∧ p ≤ j then (1 : Fin 6)
        else (2 : Fin 6)) =
      List.replicate (min k (i.val + 1)) 0 ++
      List.replicate (min k (j.val + 1) - min k (d.val + 1)) 1 := by
    intro k
    induction k with
    | zero => intro _; simp [eraseE]
    | succ k ih =>
      intro hk
      have htake : (List.finRange n).take (k + 1) =
          (List.finRange n).take k ++ [⟨k, by omega⟩] := by
        rw [List.take_succ_eq_append_getElem (by simp; omega)]
        simp
      rw [htake, List.map_append, eraseE_append, ih (by omega)]
      simp only [List.map_singleton]
      have hidv : i.val < d.val := hid
      have hdjv : d.val < j.val := hdj
      by_cases hki : k ≤ i.val
      · have hle : (⟨k, by omega⟩ : Fin n) ≤ i := hki
        have hm1 : min (k + 1) (i.val + 1) = k + 1 := by omega
        have hm2 : min k (i.val + 1) = k := by omega
        have hm3 : min (k + 1) (j.val + 1) - min (k + 1) (d.val + 1) = 0 := by omega
        have hm4 : min k (j.val + 1) - min k (d.val + 1) = 0 := by omega
        have h0 : eraseE [(0 : Fin 6)] = [0] := by decide
        simp only [hle, ↓reduceIte, h0, hm1, hm2, hm3, hm4, List.replicate_zero, List.append_nil,
          list_replicate_append_singleton]
      · have hnotle : ¬ ((⟨k, by omega⟩ : Fin n) ≤ i) := hki
        by_cases hkdj : d.val < k ∧ k ≤ j.val
        · have hcond : d < (⟨k, by omega⟩ : Fin n) ∧ (⟨k, by omega⟩ : Fin n) ≤ j := hkdj
          have hm1 : min (k + 1) (i.val + 1) = i.val + 1 := by omega
          have hm2 : min k (i.val + 1) = i.val + 1 := by omega
          have hm3 : min (k + 1) (j.val + 1) - min (k + 1) (d.val + 1) =
              (min k (j.val + 1) - min k (d.val + 1)) + 1 := by omega
          have h1 : eraseE [(1 : Fin 6)] = [1] := by decide
          simp only [hnotle, hcond, and_self, ↓reduceIte, h1, hm1, hm2, hm3, List.append_assoc,
            list_replicate_append_singleton]
        · have hnotcond : ¬ (d < (⟨k, by omega⟩ : Fin n) ∧ (⟨k, by omega⟩ : Fin n) ≤ j) := hkdj
          have hm1 : min (k + 1) (i.val + 1) = min k (i.val + 1) := by omega
          have hm2 : min (k + 1) (j.val + 1) - min (k + 1) (d.val + 1) =
              min k (j.val + 1) - min k (d.val + 1) := by omega
          have h2 : eraseE [(2 : Fin 6)] = [] := by decide
          simp only [hnotle, hnotcond, ↓reduceIte, h2, List.append_nil, hm1, hm2]
  have hfull := haux n le_rfl
  rw [List.take_of_length_le (by simp)] at hfull
  rw [hfull]
  have h1 : min n (i.val + 1) = i.val + 1 := by omega
  have h2 : min n (j.val + 1) - min n (d.val + 1) = j.val - d.val := by omega
  rw [h1, h2]

lemma eval_fSameOffset {w : List Sigma3} (hw : w ≠ []) (ρ : ℕ → Fin w.length)
    (tI tJ tD : Term) (hZI : vZ ∉ tI.freeVars) (hZJ : vZ ∉ tJ.freeVars) (hZD : vZ ∉ tD.freeVars)
    (hid : evalTerm (List.length_pos_of_ne_nil hw) ρ tI < evalTerm (List.length_pos_of_ne_nil hw) ρ tD)
    (hdj : evalTerm (List.length_pos_of_ne_nil hw) ρ tD < evalTerm (List.length_pos_of_ne_nil hw) ρ tJ) :
    evalFormula w hw ρ (fSameOffset tI tJ tD) ↔
      (evalTerm (List.length_pos_of_ne_nil hw) ρ tI).val +
      (evalTerm (List.length_pos_of_ne_nil hw) ρ tD).val + 1 =
      (evalTerm (List.length_pos_of_ne_nil hw) ρ tJ).val := by
  set hn := List.length_pos_of_ne_nil hw
  set i := evalTerm hn ρ tI
  set d := evalTerm hn ρ tD
  set j := evalTerm hn ρ tJ
  have hupd : ∀ (p : Fin w.length) (t : Term), vZ ∉ t.freeVars →
      evalTerm hn (Function.update ρ vZ p) t = evalTerm hn ρ t := by
    intro p t ht
    refine evalTerm_congr hn fun v hv =>
      Function.update_of_ne (fun h => ht (by rw [← h]; exact hv)) ..
  simp only [fSameOffset, evalFormula]
  have hword :
      ((List.finRange w.length).map fun p =>
        firstTrue G1.size G1.hsize (fun m =>
          evalFormula w hw (Function.update ρ vZ p)
            (match m.val with
             | 0 => fLe (.var vZ) tI
             | 1 => .and (.lt tD (.var vZ)) (fLe (.var vZ) tJ)
             | 2 => fTrue
             | _ => fFalse))) =
      ((List.finRange w.length).map fun p =>
        if p ≤ i then (0 : Fin 6)
        else if d < p ∧ p ≤ j then (1 : Fin 6)
        else (2 : Fin 6)) := by
    congr 1; funext p
    have hi' : evalTerm hn (Function.update ρ vZ p) tI = i := hupd p tI hZI
    have hj' : evalTerm hn (Function.update ρ vZ p) tJ = j := hupd p tJ hZJ
    have hd' : evalTerm hn (Function.update ρ vZ p) tD = d := hupd p tD hZD
    by_cases hp1 : p ≤ i
    · simp only [hp1, ↓reduceIte]
      exact firstTrue_eq_of_first G1.hsize ⟨0, by decide⟩
        (by simp only [fLe, evalFormula, hi']; simp [evalTerm, le_iff_lt_or_eq.mp hp1])
        (fun m' hm' => by dsimp only at hm'; omega)
    · by_cases hp2 : d < p ∧ p ≤ j
      · simp only [hp1, hp2, ↓reduceIte]
        exact firstTrue_eq_of_first G1.hsize ⟨1, by decide⟩
          (by simp only [fLe, evalFormula, hd', hj']; simp [evalTerm, hp2.1, le_iff_lt_or_eq.mp hp2.2])
          (fun m' hm' => by
            dsimp only at hm'
            have hm0 : m'.val = 0 := by omega
            simp only [hm0, fLe, evalFormula, hi']
            simp [evalTerm, ← le_iff_lt_or_eq, hp1])
      · simp only [hp1, hp2, ↓reduceIte]
        exact firstTrue_eq_of_first G1.hsize ⟨2, by decide⟩
          (by simp [fTrue, evalFormula, evalTerm])
          (fun m' hm' => by
            dsimp only at hm'
            have hm01 : m'.val = 0 ∨ m'.val = 1 := by omega
            rcases hm01 with hm0 | hm1
            · simp only [hm0, fLe, evalFormula, hi']
              simp [evalTerm, ← le_iff_lt_or_eq, hp1]
            · simp only [hm1, fLe, evalFormula, hd', hj']
              simp [evalTerm, ← le_iff_lt_or_eq, hp2])
  rw [hword]
  set u := (List.finRange w.length).map fun p =>
    if p ≤ i then (0 : Fin 6) else if d < p ∧ p ≤ j then (1 : Fin 6) else (2 : Fin 6)
  have hu_ne : u ≠ [] := by
    intro h; have hlen := congrArg List.length h
    simp [u] at hlen; exact hw hlen
  have hu_dom : ∀ x ∈ u, x = 0 ∨ x = 1 ∨ x = 2 := by
    intro x hx
    simp only [u, List.mem_map, List.mem_finRange, true_and] at hx
    rcases hx with ⟨p, rfl⟩
    split_ifs <;> simp
  rw [lemma1_G1 u hu_ne hu_dom, eraseE_sameOffset_word i d j hid hdj]
  constructor
  · rintro ⟨k, hk, heq⟩
    have hcnt0 := congrArg (List.count (0 : Fin 6)) heq
    have hcnt1 := congrArg (List.count (1 : Fin 6)) heq
    simp [List.count_append, List.count_replicate] at hcnt0 hcnt1
    have hidv : i.val < d.val := hid
    have hdjv : d.val < j.val := hdj
    omega
  · intro heq
    have hidv : i.val < d.val := hid
    have hdjv : d.val < j.val := hdj
    refine ⟨i.val + 1, by omega, ?_⟩
    have hjd : j.val - d.val = i.val + 1 := by omega
    rw [hjd]

lemma list_sum_map_finRange (n : ℕ) (f : Fin n → ℕ) :
    ((List.finRange n).map f).sum = ∑ i : Fin n, f i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.finRange_succ, List.map_cons, List.sum_cons, List.map_map, Fin.sum_univ_succ, ih]
    rfl

/-- **Theorem 1 (Upper Bound, `PROOF.md` §2.2):** `L_xor ∈ FO(QGrp^{un})`. -/
theorem theorem1_L_xor_in_FOQGrpUn : InFOQGrpUn L_xor := by
  refine ⟨fun w hw => L_xor_ne_nil hw, phiXor, phiXor_closed, fun w hw => ?_⟩
  set hn := List.length_pos_of_ne_nil hw
  set ρ₀ : ℕ → Fin w.length := fun _ => ⟨0, hn⟩
  constructor
  · -- `w ∈ L_xor → w ⊨ phiXor`
    rintro ⟨x, y, hlen_xy, rfl, hx_pos, hx_bit, hy_bit, hparity⟩
    have hw_len : (x ++ [Sigma3.dollar] ++ y).length = x.length + 1 + y.length := by simp; omega
    let d : Fin (x ++ [Sigma3.dollar] ++ y).length := ⟨x.length, by omega⟩
    have hd_val : d.val = x.length := rfl
    let ρ₁ := Function.update ρ₀ vD d
    have hρ₁D : ρ₁ vD = d := Function.update_self vD d ρ₀
    have hget_lt : ∀ p : Fin (x ++ [Sigma3.dollar] ++ y).length, (hp : p.val < x.length) →
        (x ++ [Sigma3.dollar] ++ y)[p.val]'p.isLt = x[p.val]'hp := by
      intro p hp
      simp only [List.append_assoc]
      rw [List.getElem_append_left hp]
    have hget_d : (x ++ [Sigma3.dollar] ++ y)[d.val]'d.isLt = .dollar := by
      simp only [List.append_assoc]
      rw [List.getElem_append_right (by rw [hd_val])]
      simp [hd_val]
    have hget_gt : ∀ p : Fin (x ++ [Sigma3.dollar] ++ y).length, (hp : d.val < p.val) →
        (x ++ [Sigma3.dollar] ++ y)[p.val]'p.isLt = y[p.val - (d.val + 1)]'(by have := p.isLt; omega) := by
      intro p hp
      simp only [List.append_assoc]
      rw [List.getElem_append_right (by omega)]
      have hsub : p.val - x.length = (p.val - (d.val + 1)) + 1 := by omega
      simp [hsub]
    simp only [phiXor, evalFormula]
    refine ⟨d, ?_, ?_, ?_, ?_, ?_⟩
    · -- `fFmt`
      simp only [fFmt, evalFormula, evalTerm, hρ₁D]
      refine ⟨hget_d, fun p => ?_, fun p => ?_⟩
      · simp only [Function.update_self, Function.update_of_ne (show vD ≠ vZ by decide), hρ₁D]
        by_cases hpd : p = d
        · exact Or.inl ⟨hpd ▸ hget_d, hpd⟩
        · right; refine ⟨?_, hpd⟩
          by_cases hlt : p.val < x.length
          · rw [hget_lt p hlt]
            have hb := hx_bit _ (List.getElem_mem hlt)
            cases hx' : x[p.val]'hlt <;> simp [hx', isBit] at hb ⊢
          · have hgt : d.val < p.val := by
              have : p.val ≠ d.val := fun h => hpd (Fin.ext h)
              omega
            rw [hget_gt p hgt]
            have hy_lt : p.val - (d.val + 1) < y.length := by have := p.isLt; omega
            have hb := hy_bit _ (List.getElem_mem hy_lt)
            cases hy' : y[p.val - (d.val + 1)]'hy_lt <;> simp [hy', isBit] at hb ⊢
      · simp only [Function.update_self, Function.update_of_ne (show vD ≠ vZ by decide), hρ₁D]
        by_cases hpd : p = d
        · exact Or.inl hpd
        · right
          by_cases hlt : p.val < x.length
          · rw [hget_lt p hlt]
            have hb := hx_bit _ (List.getElem_mem hlt)
            cases hx' : x[p.val]'hlt <;> simp [hx', isBit] at hb ⊢
          · have hgt : d.val < p.val := by
              have : p.val ≠ d.val := fun h => hpd (Fin.ext h)
              omega
            rw [hget_gt p hgt]
            have hy_lt : p.val - (d.val + 1) < y.length := by have := p.isLt; omega
            have hb := hy_bit _ (List.getElem_mem hy_lt)
            cases hy' : y[p.val - (d.val + 1)]'hy_lt <;> simp [hy', isBit] at hb ⊢
    · -- `min < d`
      simp only [evalFormula, evalTerm, hρ₁D]; exact hx_pos
    · -- `d < max`
      simp only [evalFormula, evalTerm, hρ₁D]
      change d.val < (x ++ [Sigma3.dollar] ++ y).length - 1
      omega
    · -- `∃ i₀, pred(i₀, d) ∧ same_offset(i₀, max, d)`
      let i0 : Fin (x ++ [Sigma3.dollar] ++ y).length := ⟨x.length - 1, by omega⟩
      have hi0_val : i0.val = x.length - 1 := rfl
      refine ⟨i0, ?_, ?_⟩
      · simp only [fPred, evalFormula, evalTerm, Function.update_self,
          Function.update_of_ne (show vD ≠ vI0 by decide),
          Function.update_of_ne (show vI0 ≠ vZ by decide),
          Function.update_of_ne (show vD ≠ vZ by decide), hρ₁D]
        refine ⟨by change i0.val < d.val; omega, ?_⟩
        rintro ⟨p, hp1, hp2⟩
        change i0.val < p.val at hp1; change p.val < d.val at hp2
        omega
      · rw [eval_fSameOffset hw (Function.update ρ₁ vI0 i0) (.var vI0) .maxPos (.var vD)
          (by decide) (by decide) (by decide)
          (by simp only [evalTerm, Function.update_self, Function.update_of_ne (show vD ≠ vI0 by decide), hρ₁D]
              change i0.val < d.val; omega)
          (by simp only [evalTerm, Function.update_of_ne (show vD ≠ vI0 by decide), hρ₁D]
              change d.val < (x ++ [Sigma3.dollar] ++ y).length - 1; omega)]
        simp only [evalTerm, Function.update_self, Function.update_of_ne (show vD ≠ vI0 by decide), hρ₁D]
        omega
    · -- `fOdd`
      simp only [fOdd, evalFormula]
      set uG2 : List (Fin 2) := (List.finRange (x ++ [Sigma3.dollar] ++ y).length).map fun p =>
        firstTrue G2.size G2.hsize (fun _ => evalFormula (x ++ [Sigma3.dollar] ++ y) hw (Function.update ρ₁ vI p) fMatch)
      have huG2_ne : uG2 ≠ [] := by
        intro h; have hlen := congrArg List.length h; simp [uG2] at hlen
      rw [inW_G2_iff uG2 huG2_ne]
      have hmatch_iff : ∀ p : Fin (x ++ [Sigma3.dollar] ++ y).length,
          evalFormula (x ++ [Sigma3.dollar] ++ y) hw (Function.update ρ₁ vI p) fMatch ↔
          ∃ hp : p.val < x.length, x[p.val]'hp = .one ∧ y[p.val]'(hlen_xy ▸ hp) = .one := by
        intro p
        simp only [fMatch, evalFormula, evalTerm, Function.update_self,
          Function.update_of_ne (show vD ≠ vI by decide), hρ₁D]
        constructor
        · rintro ⟨hp_lt, hp_one, j, hj_gt, hj_one, hso⟩
          have hp_lt' : p.val < x.length := hp_lt
          have hso' := (eval_fSameOffset hw (Function.update (Function.update ρ₁ vI p) vJ j)
            (.var vI) (.var vJ) (.var vD) (by decide) (by decide) (by decide)
            (by simpa [evalTerm, Function.update_of_ne (show vI ≠ vJ by decide),
              Function.update_of_ne (show vD ≠ vJ by decide),
              Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] using hp_lt)
            (by simpa [evalTerm, Function.update_of_ne (show vD ≠ vJ by decide),
              Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] using hj_gt)).mp hso
          simp only [evalTerm, Function.update_self, Function.update_of_ne (show vI ≠ vJ by decide),
            Function.update_of_ne (show vD ≠ vJ by decide),
            Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] at hso'
          refine ⟨hp_lt', ?_, ?_⟩
          · rw [← hget_lt p hp_lt']; exact hp_one
          · have hsub : j.val - (d.val + 1) = p.val := by omega
            have := hget_gt j hj_gt
            simp only [hsub] at this
            rw [← this]; exact hj_one
        · rintro ⟨hp_lt, hx1, hy1⟩
          let j : Fin (x ++ [Sigma3.dollar] ++ y).length := ⟨p.val + d.val + 1, by omega⟩
          have hj_gt : d < j := by change d.val < j.val; simp [j]; omega
          refine ⟨hp_lt, by rw [hget_lt p hp_lt]; exact hx1, j, hj_gt, ?_, ?_⟩
          · rw [hget_gt j hj_gt]
            have hsub : j.val - (d.val + 1) = p.val := by simp [j]
            simpa [hsub] using hy1
          · rw [eval_fSameOffset hw (Function.update (Function.update ρ₁ vI p) vJ j)
              (.var vI) (.var vJ) (.var vD) (by decide) (by decide) (by decide)
              (by simpa [evalTerm, Function.update_of_ne (show vI ≠ vJ by decide),
                Function.update_of_ne (show vD ≠ vJ by decide),
                Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] using
                (show p < d from by change p.val < d.val; simp [d]; exact hp_lt))
              (by simpa [evalTerm, Function.update_of_ne (show vD ≠ vJ by decide),
                Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] using hj_gt)]
            simp [evalTerm, hρ₁D, j]
      have hsum_eq : (uG2.map g2Bit).sum =
          ∑ i : Fin x.length, bitVal (x[i.val]'i.isLt) * bitVal (y[i.val]'(hlen_xy ▸ i.isLt)) := by
        simp only [uG2, List.map_map]
        rw [list_sum_map_finRange]
        have hterm : ∀ p : Fin (x ++ [Sigma3.dollar] ++ y).length,
            (g2Bit ∘ fun p => firstTrue G2.size G2.hsize (fun _ =>
              evalFormula (x ++ [Sigma3.dollar] ++ y) hw (Function.update ρ₁ vI p) fMatch)) p =
            if hp : p.val < x.length then
              bitVal (x[p.val]'hp) * bitVal (y[p.val]'(hlen_xy ▸ hp))
            else 0 := by
          intro p
          simp only [Function.comp_apply]
          by_cases hm : evalFormula (x ++ [Sigma3.dollar] ++ y) hw (Function.update ρ₁ vI p) fMatch
          · have hft : firstTrue G2.size G2.hsize (fun _ =>
                evalFormula (x ++ [Sigma3.dollar] ++ y) hw (Function.update ρ₁ vI p) fMatch) = 0 :=
              firstTrue_eq_of_first G2.hsize ⟨0, by decide⟩ hm (fun m' hm' => by dsimp only at hm'; omega)
            rw [hft]
            obtain ⟨hp, hx1, hy1⟩ := (hmatch_iff p).mp hm
            simp [hp, hx1, hy1, bitVal, g2Bit]
          · have hft : firstTrue G2.size G2.hsize (fun _ =>
                evalFormula (x ++ [Sigma3.dollar] ++ y) hw (Function.update ρ₁ vI p) fMatch) = 1 :=
              firstTrue_eq_last G2.hsize (fun _ => hm)
            rw [hft]
            simp only [g2Bit]
            split_ifs with hp
            · have hnot : ¬ (x[p.val]'hp = .one ∧ y[p.val]'(hlen_xy ▸ hp) = .one) :=
                fun h => hm ((hmatch_iff p).mpr ⟨hp, h.1, h.2⟩)
              cases hx' : x[p.val]'hp <;> cases hy' : y[p.val]'(hlen_xy ▸ hp) <;> simp_all [bitVal]
            · rfl
        simp_rw [hterm]
        rw [← Finset.sum_filter_ne_zero]
        symm
        rw [← Finset.sum_filter_ne_zero]
        refine Finset.sum_bij (fun i _ => ⟨i.val, by omega⟩) ?_ ?_ ?_ ?_
        · intro i hi
          simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
          simpa [i.isLt] using hi
        · intro i₁ _ i₂ _ heq
          exact Fin.ext (by simpa using congrArg Fin.val heq)
        · intro p hp
          simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hp
          by_cases hlt : p.val < x.length
          · refine ⟨⟨p.val, hlt⟩, ?_, Fin.ext rfl⟩
            simp only [Finset.mem_filter, Finset.mem_univ, true_and]
            simpa [hlt] using hp
          · simp [hlt] at hp
        · intro i _
          simp [i.isLt]
      rw [hsum_eq]
      exact hparity
  · -- `w ⊨ phiXor → w ∈ L_xor`
    simp only [phiXor, evalFormula]
    rintro ⟨d, hfmt, hmin_d, hd_max, ⟨i0, hpred, hso_max⟩, hodd⟩
    set ρ₁ := Function.update ρ₀ vD d
    have hρ₁D : ρ₁ vD = d := Function.update_self vD d ρ₀
    simp only [fFmt, evalFormula, evalTerm, hρ₁D] at hfmt
    rcases hfmt with ⟨hd_dollar, huniq_dollar, hall_bits⟩
    simp only [evalFormula, evalTerm, hρ₁D] at hmin_d hd_max
    change 0 < d.val at hmin_d
    change d.val < w.length - 1 at hd_max
    -- Determine `i0.val = d.val - 1` from `fPred`
    simp only [fPred, evalFormula, evalTerm, Function.update_self,
      Function.update_of_ne (show vD ≠ vI0 by decide),
      Function.update_of_ne (show vI0 ≠ vZ by decide),
      Function.update_of_ne (show vD ≠ vZ by decide), hρ₁D] at hpred
    rcases hpred with ⟨hi0_lt, hno_between⟩
    change i0.val < d.val at hi0_lt
    have hi0_eq : i0.val = d.val - 1 := by
      by_contra hne
      have hlt : i0.val + 1 < d.val := by omega
      apply hno_between
      refine ⟨⟨i0.val + 1, by omega⟩, by change i0.val < i0.val + 1; omega,
        by change i0.val + 1 < d.val; omega⟩
    -- Determine `2 * d.val + 1 = w.length` from `hso_max`
    have hso_max' := (eval_fSameOffset hw (Function.update ρ₁ vI0 i0) (.var vI0) .maxPos (.var vD)
      (by decide) (by decide) (by decide)
      (by simp [evalTerm, Function.update_of_ne (show vD ≠ vI0 by decide), hρ₁D]; exact hi0_lt)
      (by simp [evalTerm, Function.update_of_ne (show vD ≠ vI0 by decide), hρ₁D]; exact hd_max)).mp hso_max
    simp only [evalTerm, Function.update_self,
      Function.update_of_ne (show vD ≠ vI0 by decide), hρ₁D] at hso_max'
    have hlen_w : w.length = 2 * d.val + 1 := by omega
    -- Split `w = x ++ [.dollar] ++ y`
    let x := w.take d.val
    let y := w.drop (d.val + 1)
    have hx_len : x.length = d.val := by simp [x, Nat.min_eq_left (le_of_lt d.isLt)]
    have hy_len : y.length = d.val := by simp [y]; omega
    have hw_split : w = x ++ [.dollar] ++ y := by
      apply List.ext_getElem (by simp [hx_len, hy_len, hlen_w]; omega)
      intro k hk₁ hk₂
      by_cases hk_lt : k < d.val
      · simp only [List.append_assoc]
        rw [List.getElem_append_left (by omega)]
        simp [x]
      · by_cases hk_eq : k = d.val
        · subst hk_eq
          simp only [List.append_assoc]
          rw [List.getElem_append_right (by omega)]
          simp [hx_len, hd_dollar]
        · simp only [List.append_assoc]
          rw [List.getElem_append_right (by omega)]
          have hsub : k - x.length = (k - (d.val + 1)) + 1 := by omega
          simp [hsub, y]
          congr 1; omega
    have hx_bit : ∀ c ∈ x, isBit c := by
      intro c hc
      rw [List.mem_iff_getElem] at hc
      rcases hc with ⟨k, hk, rfl⟩
      have hk' : k < w.length := by omega
      have hne_d : (⟨k, hk'⟩ : Fin w.length) ≠ d := fun h => by
        have := congrArg Fin.val h; simp at this; omega
      have hbit := hall_bits ⟨k, hk'⟩
      simp only [Function.update_self, Function.update_of_ne (show vD ≠ vZ by decide), hρ₁D] at hbit
      rcases hbit with heq | h0 | h1
      · exact (hne_d heq).elim
      · have : x[k]'hk = .zero := by simpa [x] using h0
        rw [this]; trivial
      · have : x[k]'hk = .one := by simpa [x] using h1
        rw [this]; trivial
    have hy_bit : ∀ c ∈ y, isBit c := by
      intro c hc
      rw [List.mem_iff_getElem] at hc
      rcases hc with ⟨k, hk, rfl⟩
      have hk' : d.val + 1 + k < w.length := by omega
      have hne_d : (⟨d.val + 1 + k, hk'⟩ : Fin w.length) ≠ d := fun h => by
        have := congrArg Fin.val h; simp at this; omega
      have hbit := hall_bits ⟨d.val + 1 + k, hk'⟩
      simp only [Function.update_self, Function.update_of_ne (show vD ≠ vZ by decide), hρ₁D] at hbit
      rcases hbit with heq | h0 | h1
      · exact (hne_d heq).elim
      · have : y[k]'hk = .zero := by simpa [y] using h0
        rw [this]; trivial
      · have : y[k]'hk = .one := by simpa [y] using h1
        rw [this]; trivial
    -- Extract parity from `hodd`
    simp only [fOdd, evalFormula] at hodd
    set uG2 : List (Fin 2) := (List.finRange w.length).map fun p =>
      firstTrue G2.size G2.hsize (fun _ => evalFormula w hw (Function.update ρ₁ vI p) fMatch)
    have huG2_ne : uG2 ≠ [] := by
      intro h; have hlen := congrArg List.length h
      simp [uG2] at hlen; exact hw hlen
    rw [inW_G2_iff uG2 huG2_ne] at hodd
    have hxy_eq : x.length = y.length := by omega
    have hmatch_iff : ∀ p : Fin w.length,
        evalFormula w hw (Function.update ρ₁ vI p) fMatch ↔
        ∃ hp : p.val < x.length, x[p.val]'hp = .one ∧ y[p.val]'(hxy_eq ▸ hp) = .one := by
      intro p
      simp only [fMatch, evalFormula, evalTerm, Function.update_self,
        Function.update_of_ne (show vD ≠ vI by decide), hρ₁D]
      constructor
      · rintro ⟨hp_lt, hp_one, j, hj_gt, hj_one, hso⟩
        have hp_lt' : p.val < x.length := by omega
        have hso' := (eval_fSameOffset hw (Function.update (Function.update ρ₁ vI p) vJ j)
          (.var vI) (.var vJ) (.var vD) (by decide) (by decide) (by decide)
          (by simpa [evalTerm, Function.update_of_ne (show vI ≠ vJ by decide),
            Function.update_of_ne (show vD ≠ vJ by decide),
            Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] using hp_lt)
          (by simpa [evalTerm, Function.update_of_ne (show vD ≠ vJ by decide),
            Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] using hj_gt)).mp hso
        simp only [evalTerm, Function.update_self, Function.update_of_ne (show vI ≠ vJ by decide),
          Function.update_of_ne (show vD ≠ vJ by decide),
          Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] at hso'
        refine ⟨hp_lt', by simpa [x] using hp_one, ?_⟩
        have heq : d.val + 1 + p.val = j.val := by omega
        have hyj : y[p.val]'(hxy_eq ▸ hp_lt') = w[j.val]'j.isLt := by
          simp only [y, List.getElem_drop, heq]
        rw [hyj]; exact hj_one
      · rintro ⟨hp_lt, hx1, hy1⟩
        let j : Fin w.length := ⟨p.val + d.val + 1, by omega⟩
        have hj_gt : d < j := by change d.val < j.val; simp [j]; omega
        refine ⟨by change p.val < d.val; omega, by simpa [x] using hx1, j, hj_gt, ?_, ?_⟩
        · have heq : d.val + 1 + p.val = j.val := by simp [j]; omega
          have hyj : y[p.val]'(hxy_eq ▸ hp_lt) = w[j.val]'j.isLt := by
            simp only [y, List.getElem_drop, heq]
          rw [← hyj]; exact hy1
        · rw [eval_fSameOffset hw (Function.update (Function.update ρ₁ vI p) vJ j)
            (.var vI) (.var vJ) (.var vD) (by decide) (by decide) (by decide)
            (by simpa [evalTerm, Function.update_of_ne (show vI ≠ vJ by decide),
              Function.update_of_ne (show vD ≠ vJ by decide),
              Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] using (show p < d from by change p.val < d.val; omega))
            (by simpa [evalTerm, Function.update_of_ne (show vD ≠ vJ by decide),
              Function.update_of_ne (show vD ≠ vI by decide), hρ₁D] using hj_gt)]
          simp [evalTerm, hρ₁D, j]
    have hsum_eq : (uG2.map g2Bit).sum =
        ∑ i : Fin x.length, bitVal (x[i.val]'i.isLt) * bitVal (y[i.val]'(hxy_eq ▸ i.isLt)) := by
      simp only [uG2, List.map_map]
      rw [list_sum_map_finRange]
      have hterm : ∀ p : Fin w.length,
          (g2Bit ∘ fun p => firstTrue G2.size G2.hsize (fun _ =>
            evalFormula w hw (Function.update ρ₁ vI p) fMatch)) p =
          if hp : p.val < x.length then
            bitVal (x[p.val]'hp) * bitVal (y[p.val]'(hxy_eq ▸ hp))
          else 0 := by
        intro p
        simp only [Function.comp_apply]
        by_cases hm : evalFormula w hw (Function.update ρ₁ vI p) fMatch
        · have hft : firstTrue G2.size G2.hsize (fun _ =>
              evalFormula w hw (Function.update ρ₁ vI p) fMatch) = 0 :=
            firstTrue_eq_of_first G2.hsize ⟨0, by decide⟩ hm (fun m' hm' => by dsimp only at hm'; omega)
          rw [hft]
          obtain ⟨hp, hx1, hy1⟩ := (hmatch_iff p).mp hm
          simp [hp, hx1, hy1, bitVal, g2Bit]
        · have hft : firstTrue G2.size G2.hsize (fun _ =>
              evalFormula w hw (Function.update ρ₁ vI p) fMatch) = 1 :=
            firstTrue_eq_last G2.hsize (fun _ => hm)
          rw [hft]
          simp only [g2Bit]
          split_ifs with hp
          · have hnot : ¬ (x[p.val]'hp = .one ∧ y[p.val]'(hxy_eq ▸ hp) = .one) :=
              fun h => hm ((hmatch_iff p).mpr ⟨hp, h.1, h.2⟩)
            cases hx' : x[p.val]'hp <;> cases hy' : y[p.val]'(hxy_eq ▸ hp) <;> simp_all [bitVal]
          · rfl
      simp_rw [hterm]
      rw [← Finset.sum_filter_ne_zero]
      symm
      rw [← Finset.sum_filter_ne_zero]
      refine Finset.sum_bij (fun i _ => ⟨i.val, by omega⟩) ?_ ?_ ?_ ?_
      · intro i hi
        simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
        simpa [i.isLt] using hi
      · intro i₁ _ i₂ _ heq
        exact Fin.ext (by simpa using congrArg Fin.val heq)
      · intro p hp
        simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hp
        by_cases hlt : p.val < x.length
        · refine ⟨⟨p.val, hlt⟩, ?_, Fin.ext rfl⟩
          simp only [Finset.mem_filter, Finset.mem_univ, true_and]
          simpa [hlt] using hp
        · simp [hlt] at hp
      · intro i _
        simp [i.isLt]
    rw [hsum_eq] at hodd
    exact ⟨x, y, by omega, hw_split, by omega, hx_bit, hy_bit, hodd⟩


/-! ## §3. Full Chomsky Normal Form Theorem & `BC(CFL) ⊆ FO(QGrp^{un})` -/

/-- A Chomsky Normal Form (CNF) grammar with finite nonterminal type. -/
structure CNFGrammar (α : Type) where
  NT : Type
  [fintypeNT : Fintype NT]
  [decEqNT : DecidableEq NT]
  initial : NT
  termRules : Finset (NT × α)
  binRules : Finset (NT × NT × NT)

attribute [instance] CNFGrammar.fintypeNT CNFGrammar.decEqNT

/-- Inductive derivation trees for a CNF grammar. -/
inductive CNFDerives {α : Type} (G : CNFGrammar α) : G.NT → List α → Prop
  | term {A : G.NT} {a : α} : (A, a) ∈ G.termRules → CNFDerives G A [a]
  | bin {A B₁ B₂ : G.NT} {w₁ w₂ : List α} :
      (A, B₁, B₂) ∈ G.binRules →
      CNFDerives G B₁ w₁ → CNFDerives G B₂ w₂ →
      CNFDerives G A (w₁ ++ w₂)

lemma CNFDerives.length_pos {α : Type} {G : CNFGrammar α} {A : G.NT} {w : List α}
    (h : CNFDerives G A w) : 0 < w.length := by
  induction h with
  | term _ => simp
  | bin _ _ _ ih₁ _ => simp; omega

lemma CNFDerives.ne_nil {α : Type} {G : CNFGrammar α} {A : G.NT} {w : List α}
    (h : CNFDerives G A w) : w ≠ [] :=
  List.ne_nil_of_length_pos h.length_pos

def CNFGrammar.language {α : Type} (G : CNFGrammar α) : Language α :=
  { w : List α | CNFDerives G G.initial w }

/-- Tree-structured sentential derivation for Mathlib's `ContextFreeGrammar`. -/
inductive CFDerivesList {α : Type} (g : ContextFreeGrammar α) :
    List (Symbol α g.NT) → List α → Prop
  | nil : CFDerivesList g [] []
  | term (a : α) {s : List (Symbol α g.NT)} {w : List α} :
      CFDerivesList g s w → CFDerivesList g (.terminal a :: s) (a :: w)
  | nonterm {A : g.NT} {r : ContextFreeRule α g.NT} {s : List (Symbol α g.NT)} {w₁ w₂ : List α} :
      r ∈ g.rules → r.input = A →
      CFDerivesList g r.output w₁ → CFDerivesList g s w₂ →
      CFDerivesList g (.nonterminal A :: s) (w₁ ++ w₂)

lemma cfDerivesList_append {α : Type} {g : ContextFreeGrammar α}
    {s₁ s₂ : List (Symbol α g.NT)} {w : List α} :
    CFDerivesList g (s₁ ++ s₂) w ↔
      ∃ w₁ w₂, w = w₁ ++ w₂ ∧ CFDerivesList g s₁ w₁ ∧ CFDerivesList g s₂ w₂ := by
  induction s₁ generalizing w with
  | nil =>
    constructor
    · intro h; exact ⟨[], w, rfl, .nil, h⟩
    · rintro ⟨w₁, w₂, rfl, h₁, h₂⟩; cases h₁; simpa using h₂
  | cons x xs ih =>
    constructor
    · intro h
      cases h with
      | term a hrest =>
        obtain ⟨w₁, w₂, rfl, h₁, h₂⟩ := ih.mp hrest
        exact ⟨a :: w₁, w₂, rfl, .term a h₁, h₂⟩
      | nonterm hr hin hout hrest =>
        obtain ⟨w₁', w₂', rfl, h₁', h₂'⟩ := ih.mp hrest
        exact ⟨_ ++ w₁', w₂', by simp [List.append_assoc], .nonterm hr hin hout h₁', h₂'⟩
    · rintro ⟨w₁, w₂, rfl, h₁, h₂⟩
      cases h₁ with
      | term a hrest =>
        simpa [List.cons_append] using CFDerivesList.term a (ih.mpr ⟨_, w₂, rfl, hrest, h₂⟩)
      | nonterm hr hin hout hrest =>
        simpa [List.append_assoc] using
          CFDerivesList.nonterm hr hin hout (ih.mpr ⟨_, w₂, rfl, hrest, h₂⟩)

lemma cfDerivesList_terminals {α : Type} (g : ContextFreeGrammar α) (w : List α) :
    CFDerivesList g (w.map Symbol.terminal) w := by
  induction w with
  | nil => exact .nil
  | cons a as ih => exact .term a ih

lemma cfDerivesList_iff_derives {α : Type} {g : ContextFreeGrammar α}
    {s : List (Symbol α g.NT)} {w : List α} :
    CFDerivesList g s w ↔ g.Derives s (w.map Symbol.terminal) := by
  constructor
  · intro h
    induction h with
    | nil => rfl
    | term a _ ih =>
      simpa using ih.append_left [Symbol.terminal a]
    | @nonterm A r s' w₁ w₂ hr hin _ _ ih₁ ih₂ =>
      have hstep : g.Produces (Symbol.nonterminal A :: s') (r.output ++ s') :=
        ⟨r, hr, hin ▸ ContextFreeRule.Rewrites.head s'⟩
      have h1 : g.Derives (r.output ++ s') (w₁.map Symbol.terminal ++ s') :=
        ih₁.append_right s'
      have h2 : g.Derives (w₁.map Symbol.terminal ++ s')
          (w₁.map Symbol.terminal ++ w₂.map Symbol.terminal) :=
        ih₂.append_left (w₁.map Symbol.terminal)
      simpa [List.map_append] using hstep.trans_derives (h1.trans h2)
  · intro h
    induction h using Relation.ReflTransGen.head_induction_on with
    | refl => exact cfDerivesList_terminals g w
    | head hprod _ ih =>
      rcases hprod with ⟨r, hr, hrew⟩
      obtain ⟨p, q, rfl, rfl⟩ := hrew.exists_parts
      rw [List.append_assoc] at ih ⊢
      obtain ⟨wp, wrq, rfl, hwp, hwrq⟩ := cfDerivesList_append.mp ih
      obtain ⟨wr, wq, rfl, hwr, hwq⟩ := cfDerivesList_append.mp hwrq
      refine cfDerivesList_append.mpr ⟨wp, wr ++ wq, rfl, hwp, ?_⟩
      exact .nonterm hr rfl hwr hwq

/-- Intermediate grammar with finite nonterminals and only `ε`, terminal, unit, and binary rules. -/
structure PreCNFGrammar (α : Type) where
  NT : Type
  [fintypeNT : Fintype NT]
  [decEqNT : DecidableEq NT]
  initial : NT
  epsRules : Finset NT
  termRules : Finset (NT × α)
  unitRules : Finset (NT × NT)
  binRules : Finset (NT × NT × NT)

attribute [instance] PreCNFGrammar.fintypeNT PreCNFGrammar.decEqNT

inductive PreCNFDerives {α : Type} (G : PreCNFGrammar α) : G.NT → List α → Prop
  | eps {A : G.NT} : A ∈ G.epsRules → PreCNFDerives G A []
  | term {A : G.NT} {a : α} : (A, a) ∈ G.termRules → PreCNFDerives G A [a]
  | unit {A B : G.NT} {w : List α} : (A, B) ∈ G.unitRules → PreCNFDerives G B w → PreCNFDerives G A w
  | bin {A B₁ B₂ : G.NT} {w₁ w₂ : List α} :
      (A, B₁, B₂) ∈ G.binRules →
      PreCNFDerives G B₁ w₁ → PreCNFDerives G B₂ w₂ →
      PreCNFDerives G A (w₁ ++ w₂)

/-- Active nonterminals occurring in `g.initial` or in any rule of `g`. -/
noncomputable def activeNT {α : Type} (g : ContextFreeGrammar α) : Finset g.NT :=
  insert g.initial <| g.rules.biUnion fun r =>
    insert r.input <| (r.output.filterMap fun s =>
      match s with | .nonterminal B => some B | .terminal _ => none).toFinset

lemma mem_activeNT_initial {α : Type} (g : ContextFreeGrammar α) :
    g.initial ∈ activeNT g := Finset.mem_insert_self ..

lemma mem_activeNT_input {α : Type} {g : ContextFreeGrammar α} {r : ContextFreeRule α g.NT}
    (hr : r ∈ g.rules) : r.input ∈ activeNT g :=
  Finset.mem_insert_of_mem <| Finset.mem_biUnion.mpr ⟨r, hr, Finset.mem_insert_self ..⟩

lemma mem_activeNT_output {α : Type} {g : ContextFreeGrammar α} {r : ContextFreeRule α g.NT}
    (hr : r ∈ g.rules) {B : g.NT} (hB : Symbol.nonterminal B ∈ r.output) :
    B ∈ activeNT g := by
  refine Finset.mem_insert_of_mem <| Finset.mem_biUnion.mpr ⟨r, hr, Finset.mem_insert_of_mem ?_⟩
  simp only [List.mem_toFinset, List.mem_filterMap]
  exact ⟨.nonterminal B, hB, rfl⟩

/-- Step 1–2 (TERM + BIN combined): convert any Mathlib `ContextFreeGrammar` over a finite
alphabet to an equivalent `PreCNFGrammar`. -/
noncomputable def toPreCNF {α : Type} [Fintype α] [DecidableEq α]
    (g : ContextFreeGrammar α) : PreCNFGrammar α where
  NT := ↥(activeNT g) ⊕ α ⊕ (Σ r : ↥g.rules, Fin (r.val.output.length + 1))
  initial := Sum.inl ⟨g.initial, mem_activeNT_initial g⟩
  epsRules := Finset.univ.filter fun X =>
    match X with
    | Sum.inr (Sum.inr ⟨r, k⟩) => k.val = r.val.output.length
    | _ => False
  termRules := Finset.univ.filter fun p =>
    match p.1 with
    | Sum.inr (Sum.inl a) => a = p.2
    | _ => False
  unitRules := Finset.univ.filter fun p =>
    match p.1, p.2 with
    | Sum.inl A, Sum.inr (Sum.inr ⟨r, k⟩) => r.val.input = A.val ∧ k.val = 0
    | _, _ => False
  binRules := Finset.univ.filter fun t =>
    match t.1, t.2.1, t.2.2 with
    | Sum.inr (Sum.inr ⟨r, k⟩), X, Sum.inr (Sum.inr ⟨r', k'⟩) =>
        r' = r ∧ k'.val = k.val + 1 ∧
        ∃ hk : k.val < r.val.output.length,
          (∃ B, r.val.output[k.val]'hk = .nonterminal B ∧
            ∃ hB : B ∈ activeNT g, X = Sum.inl ⟨B, hB⟩) ∨
          (∃ a, r.val.output[k.val]'hk = .terminal a ∧ X = Sum.inr (Sum.inl a))
    | _, _, _ => False

lemma preCNFDerives_toPreCNF_iff {α : Type} [Fintype α] [DecidableEq α]
    (g : ContextFreeGrammar α) :
    (∀ (A : ↥(activeNT g)) (w : List α),
      PreCNFDerives (toPreCNF g) (Sum.inl A) w → CFDerivesList g [.nonterminal A.val] w) ∧
    (∀ (w : List α) (s : List (Symbol α g.NT)),
      CFDerivesList g s w →
      (∀ B, Symbol.nonterminal B ∈ s → B ∈ activeNT g) →
      ∀ (r : ↥g.rules) (k : Fin (r.val.output.length + 1)),
        s = r.val.output.drop k.val →
        PreCNFDerives (toPreCNF g) (Sum.inr (Sum.inr ⟨r, k⟩)) w) := by
  -- Soundness for all `X : (toPreCNF g).NT`
  have hsound : ∀ (X : (toPreCNF g).NT) (w : List α),
      PreCNFDerives (toPreCNF g) X w →
      match X with
      | Sum.inl A => CFDerivesList g [.nonterminal A.val] w
      | Sum.inr (Sum.inl a) => w = [a]
      | Sum.inr (Sum.inr ⟨r, k⟩) => CFDerivesList g (r.val.output.drop k.val) w := by
    intro X w h
    induction h with
    | @eps X heps =>
      have heps' := (Finset.mem_filter.mp heps).2
      rcases X with A | a | ⟨r, k⟩
      · exact False.elim heps'
      · exact False.elim heps'
      · dsimp only at heps'
        simp [heps', CFDerivesList.nil]
    | @term X a hterm =>
      have hterm' := (Finset.mem_filter.mp hterm).2
      rcases X with A | b | ⟨r, k⟩
      · exact False.elim hterm'
      · dsimp only at hterm'; subst hterm'; rfl
      · exact False.elim hterm'
    | @unit X Y w hunit _ ih =>
      have hunit' := (Finset.mem_filter.mp hunit).2
      rcases X with A | a | ⟨r, k⟩ <;> rcases Y with B | b | ⟨r', k'⟩
      all_goals try exact False.elim hunit'
      dsimp only at hunit'
      rcases hunit' with ⟨hin, hk0⟩
      simp only [hk0, List.drop_zero] at ih
      simpa using CFDerivesList.nonterm r'.property hin ih .nil
    | @bin X Y Z w₁ w₂ hbin _ _ ih₁ ih₂ =>
      have hbin' := (Finset.mem_filter.mp hbin).2
      rcases X with A | a | ⟨r, k⟩ <;> rcases Z with C | c | ⟨r', k'⟩
      all_goals try exact False.elim hbin'
      dsimp only at hbin'
      rcases hbin' with ⟨hr_eq, hk', hk, hX⟩
      subst r'
      have hdrop : r.val.output.drop k.val =
          (r.val.output[k.val]'hk) :: r.val.output.drop k'.val := by
        rw [hk', List.drop_eq_getElem_cons hk]
      dsimp only at ih₂ ⊢
      rw [hdrop]
      rcases hX with ⟨B, hsym, hB, rfl⟩ | ⟨a, hsym, rfl⟩
      · rw [hsym]
        have hcons : [Symbol.nonterminal B] ++ r.val.output.drop k'.val =
            Symbol.nonterminal B :: r.val.output.drop k'.val := rfl
        rw [← hcons]
        exact cfDerivesList_append.mpr ⟨_, _, rfl, ih₁, ih₂⟩
      · rw [hsym]
        simp only at ih₁
        subst ih₁
        exact CFDerivesList.term a ih₂
  -- Completeness: by induction on `CFDerivesList g s w`
  have hcomp_single : ∀ (s : List (Symbol α g.NT)) (w : List α),
      CFDerivesList g s w →
      (∀ (A : ↥(activeNT g)), s = [.nonterminal A.val] →
        PreCNFDerives (toPreCNF g) (Sum.inl A) w) ∧
      (∀ (r : ↥g.rules) (k : Fin (r.val.output.length + 1)),
        s = r.val.output.drop k.val →
        PreCNFDerives (toPreCNF g) (Sum.inr (Sum.inr ⟨r, k⟩)) w) := by
    intro s w h
    induction h with
    | nil =>
      refine ⟨fun A hA => by simp at hA, fun r k hk => ?_⟩
      have hk_eq : k.val = r.val.output.length := by
        have := congrArg List.length hk.symm
        simp at this; omega
      exact PreCNFDerives.eps (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hk_eq⟩)
    | term a hrest ih =>
      refine ⟨fun A hA => by simp at hA, fun r k hk => ?_⟩
      have hlt : k.val < r.val.output.length := by
        by_contra hge
        have : r.val.output.drop k.val = [] := List.drop_eq_nil_of_le (by omega)
        rw [this] at hk; simp at hk
      have hdrop : r.val.output.drop k.val =
          (r.val.output[k.val]'hlt) :: r.val.output.drop (k.val + 1) :=
        List.drop_eq_getElem_cons hlt
      rw [hdrop] at hk
      simp only [List.cons.injEq] at hk
      rcases hk with ⟨hhead, htail⟩
      let k' : Fin (r.val.output.length + 1) := ⟨k.val + 1, by omega⟩
      have hbin : (Sum.inr (Sum.inr ⟨r, k⟩), Sum.inr (Sum.inl a), Sum.inr (Sum.inr ⟨r, k'⟩)) ∈
          (toPreCNF g).binRules :=
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl, rfl, hlt, Or.inr ⟨a, hhead.symm, rfl⟩⟩
      have hterm : PreCNFDerives (toPreCNF g) (Sum.inr (Sum.inl a)) [a] :=
        PreCNFDerives.term (Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl⟩)
      simpa using PreCNFDerives.bin hbin hterm (ih.2 r k' htail)
    | @nonterm A₀ r₀ s₀ w₁ w₂ hr hin hout hrest ih₁ ih₂ =>
      have hA_pre : ∀ (A : ↥(activeNT g)), A.val = A₀ →
          PreCNFDerives (toPreCNF g) (Sum.inl A) w₁ := by
        intro A hA
        let r' : ↥g.rules := ⟨r₀, hr⟩
        let k0 : Fin (r'.val.output.length + 1) := ⟨0, by omega⟩
        have hunit : (Sum.inl A, Sum.inr (Sum.inr ⟨r', k0⟩)) ∈ (toPreCNF g).unitRules :=
          Finset.mem_filter.mpr ⟨Finset.mem_univ _, hin.trans hA.symm, rfl⟩
        exact PreCNFDerives.unit hunit (ih₁.2 r' k0 (by simp [r', k0]))
      refine ⟨fun A hA => ?_, fun r k hk => ?_⟩
      · simp only [List.cons.injEq, Symbol.nonterminal.injEq] at hA
        rcases hA with ⟨hAeq, rfl⟩
        cases hrest
        simpa using hA_pre A hAeq.symm
      · have hlt : k.val < r.val.output.length := by
          by_contra hge
          have : r.val.output.drop k.val = [] := List.drop_eq_nil_of_le (by omega)
          rw [this] at hk; simp at hk
        have hdrop : r.val.output.drop k.val =
            (r.val.output[k.val]'hlt) :: r.val.output.drop (k.val + 1) :=
          List.drop_eq_getElem_cons hlt
        rw [hdrop] at hk
        simp only [List.cons.injEq] at hk
        rcases hk with ⟨hhead, htail⟩
        let k' : Fin (r.val.output.length + 1) := ⟨k.val + 1, by omega⟩
        have hA_mem : A₀ ∈ activeNT g :=
          mem_activeNT_output r.property (hhead ▸ List.getElem_mem hlt)
        have hbin : (Sum.inr (Sum.inr ⟨r, k⟩), Sum.inl ⟨A₀, hA_mem⟩, Sum.inr (Sum.inr ⟨r, k'⟩)) ∈
            (toPreCNF g).binRules :=
          Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl, rfl, hlt, Or.inl ⟨A₀, hhead.symm, hA_mem, rfl⟩⟩
        exact PreCNFDerives.bin hbin (hA_pre ⟨A₀, hA_mem⟩ rfl) (ih₂.2 r k' htail)
  exact ⟨fun A w h => hsound (Sum.inl A) w h, fun w s h _ r k hk => (hcomp_single s w h).2 r k hk⟩

lemma toPreCNF_language {α : Type} [Fintype α] [DecidableEq α]
    (g : ContextFreeGrammar α) (w : List α) :
    PreCNFDerives (toPreCNF g) (toPreCNF g).initial w ↔ w ∈ g.language := by
  rw [ContextFreeGrammar.mem_language_iff, ← cfDerivesList_iff_derives]
  constructor
  · intro h; exact (preCNFDerives_toPreCNF_iff g).1 ⟨g.initial, mem_activeNT_initial g⟩ w h
  · intro h
    cases h with
    | nonterm hr hin hout hnil =>
      cases hnil
      rename_i r w₁
      simp only [List.append_nil]
      let r' : ↥g.rules := ⟨r, hr⟩
      let k0 : Fin (r'.val.output.length + 1) := ⟨0, by omega⟩
      have hunit : ((toPreCNF g).initial, Sum.inr (Sum.inr ⟨r', k0⟩)) ∈ (toPreCNF g).unitRules :=
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, hin, rfl⟩
      exact PreCNFDerives.unit hunit
        ((preCNFDerives_toPreCNF_iff g).2 w₁ r.output hout
          (fun B hB => mem_activeNT_output hr hB) r' k0 (by simp [r', k0]))

/-- Step 3 (DEL): eliminate `ε`-rules from a `PreCNFGrammar`. -/
noncomputable def elimEps {α : Type} (G : PreCNFGrammar α) : PreCNFGrammar α where
  NT := G.NT
  initial := G.initial
  epsRules := ∅
  termRules := G.termRules
  unitRules := G.unitRules ∪
    (Finset.univ.filter fun p : G.NT × G.NT =>
      (∃ B : G.NT, (p.1, B, p.2) ∈ G.binRules ∧ PreCNFDerives G B []) ∨
      (∃ C : G.NT, (p.1, p.2, C) ∈ G.binRules ∧ PreCNFDerives G C []))
  binRules := G.binRules

lemma elimEps_derives_iff {α : Type} (G : PreCNFGrammar α) (A : G.NT) (w : List α) :
    PreCNFDerives (elimEps G) A w ↔ w ≠ [] ∧ PreCNFDerives G A w := by
  constructor
  · have hfwd : ∀ (A' : (elimEps G).NT) (w' : List α),
        PreCNFDerives (elimEps G) A' w' → w' ≠ [] ∧ PreCNFDerives G A' w' := by
      intro A' w' h
      induction h with
      | eps he => exact (Finset.notMem_empty _ he).elim
      | term ht => exact ⟨by simp, PreCNFDerives.term ht⟩
      | unit hu _ ih =>
        dsimp only [elimEps] at hu
        rcases Finset.mem_union.mp hu with hu | hfilt
        · exact ⟨ih.1, PreCNFDerives.unit hu ih.2⟩
        · rcases (Finset.mem_filter.mp hfilt).2 with ⟨B, hbin, hnull⟩ | ⟨C, hbin, hnull⟩
          · exact ⟨ih.1, by simpa using PreCNFDerives.bin hbin hnull ih.2⟩
          · exact ⟨ih.1, by simpa using PreCNFDerives.bin hbin ih.2 hnull⟩
      | bin hb _ _ ih₁ ih₂ =>
        exact ⟨by intro heq; simp at heq; exact ih₁.1 heq.1, PreCNFDerives.bin hb ih₁.2 ih₂.2⟩
    exact hfwd A w
  · rintro ⟨hne, h⟩
    induction h with
    | eps _ => exact (hne rfl).elim
    | term ht => exact PreCNFDerives.term ht
    | unit hu _ ih =>
      exact PreCNFDerives.unit (Finset.mem_union_left _ hu) (ih hne)
    | bin hb h₁ h₂ ih₁ ih₂ =>
      rename_i A₀ B₁ B₂ w₁ w₂
      by_cases hw1 : w₁ = []
      · subst hw1
        have hw2 : w₂ ≠ [] := by simpa using hne
        have hu : (A₀, B₂) ∈ (elimEps G).unitRules :=
          Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _, Or.inl ⟨B₁, hb, h₁⟩⟩)
        simpa using PreCNFDerives.unit hu (ih₂ hw2)
      · by_cases hw2 : w₂ = []
        · subst hw2
          have hu : (A₀, B₁) ∈ (elimEps G).unitRules :=
            Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _, Or.inr ⟨B₂, hb, h₂⟩⟩)
          simpa using PreCNFDerives.unit hu (ih₁ hw1)
        · exact PreCNFDerives.bin hb (ih₁ hw1) (ih₂ hw2)

/-- Step 4 (UNIT): eliminate unit rules from an `ε`-free `PreCNFGrammar`, producing a `CNFGrammar`. -/
def unitReach {α : Type} (G : PreCNFGrammar α) : G.NT → G.NT → Prop :=
  Relation.ReflTransGen (fun A B => (A, B) ∈ G.unitRules)

noncomputable def elimUnit {α : Type} [Fintype α] [DecidableEq α]
    (G : PreCNFGrammar α) : CNFGrammar α where
  NT := G.NT
  initial := G.initial
  termRules := Finset.univ.filter fun p : G.NT × α =>
    ∃ B : G.NT, unitReach G p.1 B ∧ (B, p.2) ∈ G.termRules
  binRules := Finset.univ.filter fun t : G.NT × G.NT × G.NT =>
    ∃ B : G.NT, unitReach G t.1 B ∧ (B, t.2.1, t.2.2) ∈ G.binRules

lemma preCNFDerives_of_unitReach {α : Type} {G : PreCNFGrammar α} {A B : G.NT} {w : List α}
    (hreach : unitReach G A B) (hder : PreCNFDerives G B w) : PreCNFDerives G A w := by
  induction hreach using Relation.ReflTransGen.head_induction_on with
  | refl => exact hder
  | head hstep _ ih => exact PreCNFDerives.unit hstep ih

lemma cnfDerives_elimUnit_of_unitReach {α : Type} [Fintype α] [DecidableEq α]
    {G : PreCNFGrammar α} {A B : G.NT} {w : List α}
    (hreach : unitReach G A B) (hder : CNFDerives (elimUnit G) B w) :
    CNFDerives (elimUnit G) A w := by
  suffices h : ∀ (B' : (elimUnit G).NT) (w' : List α),
      CNFDerives (elimUnit G) B' w' → unitReach G A B' → CNFDerives (elimUnit G) A w' from
    h B w hder hreach
  intro B' w' h hr
  cases h with
  | term ht =>
    dsimp only [elimUnit] at ht
    rcases (Finset.mem_filter.mp ht).2 with ⟨C, hBC, hCt⟩
    exact CNFDerives.term (Finset.mem_filter.mpr ⟨Finset.mem_univ _, C, hr.trans hBC, hCt⟩)
  | bin hb h₁ h₂ =>
    dsimp only [elimUnit] at hb
    rcases (Finset.mem_filter.mp hb).2 with ⟨C, hBC, hCb⟩
    exact CNFDerives.bin (Finset.mem_filter.mpr ⟨Finset.mem_univ _, C, hr.trans hBC, hCb⟩) h₁ h₂

lemma elimUnit_derives_iff {α : Type} [Fintype α] [DecidableEq α]
    (G : PreCNFGrammar α) (heps : G.epsRules = ∅) (A : G.NT) (w : List α) :
    CNFDerives (elimUnit G) A w ↔ PreCNFDerives G A w := by
  constructor
  · have hfwd : ∀ (A' : (elimUnit G).NT) (w' : List α),
        CNFDerives (elimUnit G) A' w' → PreCNFDerives G A' w' := by
      intro A' w' h
      induction h with
      | term ht =>
        dsimp only [elimUnit] at ht
        rcases (Finset.mem_filter.mp ht).2 with ⟨B, hAB, hBt⟩
        exact preCNFDerives_of_unitReach hAB (PreCNFDerives.term hBt)
      | bin hb _ _ ih₁ ih₂ =>
        dsimp only [elimUnit] at hb
        rcases (Finset.mem_filter.mp hb).2 with ⟨B, hAB, hBb⟩
        exact preCNFDerives_of_unitReach hAB (PreCNFDerives.bin hBb ih₁ ih₂)
    exact hfwd A w
  · intro h
    induction h with
    | eps he => rw [heps] at he; simp at he
    | term ht =>
      exact CNFDerives.term (Finset.mem_filter.mpr ⟨Finset.mem_univ _, _, Relation.ReflTransGen.refl, ht⟩)
    | unit hu _ ih =>
      exact cnfDerives_elimUnit_of_unitReach (Relation.ReflTransGen.single hu) ih
    | bin hb _ _ ih₁ ih₂ =>
      exact CNFDerives.bin (Finset.mem_filter.mpr ⟨Finset.mem_univ _, _, Relation.ReflTransGen.refl, hb⟩) ih₁ ih₂

/-- **Full Chomsky Normal Form Theorem for Mathlib's `Language.IsContextFree`:**
Every context-free language over a finite alphabet agrees on nonempty words with a finite
Chomsky Normal Form grammar. -/
theorem exists_cnf_of_isContextFree {α : Type} [Fintype α] [DecidableEq α]
    {L : Language α} (hL : L.IsContextFree) :
    ∃ G : CNFGrammar α, ∀ w : List α, w ≠ [] → (w ∈ L ↔ w ∈ G.language) := by
  rcases hL with ⟨g, rfl⟩
  let G := elimUnit (elimEps (toPreCNF g))
  refine ⟨G, fun w hw => ?_⟩
  have h1 := elimUnit_derives_iff (elimEps (toPreCNF g)) rfl (toPreCNF g).initial w
  have h2 := elimEps_derives_iff (toPreCNF g) (toPreCNF g).initial w
  have h3 := toPreCNF_language g w
  exact (h3.symm.trans ⟨fun h => ⟨hw, h⟩, fun h => h.2⟩).trans (h2.symm.trans h1.symm)

/-! ### Inclusion `BC(CFL) ⊆ FO(QGrp^{un})` (Theorem `cfl` via Powerset Groupoid) -/

/-- Disjunction of a finite list of formulas. -/
def fBigOr {α : Type} : List (FOQGrpFormula α) → FOQGrpFormula α
  | [] => .not (.eq .minPos .minPos)
  | φ :: φs => .or φ (fBigOr φs)

lemma fBigOr_freeVars {α : Type} (φs : List (FOQGrpFormula α)) :
    (fBigOr φs).freeVars ⊆ φs.foldr (fun φ acc => φ.freeVars ∪ acc) ∅ := by
  induction φs with
  | nil => simp [fBigOr, FOQGrpFormula.freeVars, Term.freeVars]
  | cons φ φs ih =>
    intro v hv
    simp only [fBigOr, FOQGrpFormula.freeVars, Finset.mem_union] at hv
    simp only [List.foldr_cons, Finset.mem_union]
    exact hv.imp_right (fun h => ih h)

lemma eval_fBigOr {α : Type} {w : List α} (hw : w ≠ []) (ρ : ℕ → Fin w.length)
    (φs : List (FOQGrpFormula α)) :
    evalFormula w hw ρ (fBigOr φs) ↔ ∃ φ ∈ φs, evalFormula w hw ρ φ := by
  induction φs with
  | nil => simp [fBigOr, evalFormula]
  | cons φ φs ih => simp [fBigOr, evalFormula, ih]

/-- Every CNF grammar language belongs to `FO(QGrp^{un})` via the powerset groupoid on `Finset G.NT`
(formalizing Lautemann–McKenzie–Schwentick–Vollmer Theorem `cfl`). -/
theorem cnf_in_FOQGrpUn {α : Type} [Fintype α] [DecidableEq α] (G : CNFGrammar α) :
    InFOQGrpUn G.language := by
  let s := Fintype.card (Finset G.NT)
  have hs : 1 ≤ s := Fintype.card_pos_iff.mpr ⟨∅⟩
  let e : Finset G.NT ≃ Fin s := Fintype.equivFin (Finset G.NT)
  let powMul : Finset G.NT → Finset G.NT → Finset G.NT := fun X Y =>
    Finset.univ.filter fun A => ∃ B ∈ X, ∃ C ∈ Y, (A, B, C) ∈ G.binRules
  let Gpow : FinGroupoid := {
    size := s
    hsize := hs
    mul := fun x y => e (powMul (e.symm x) (e.symm y))
  }
  let termSet : α → Finset G.NT := fun a =>
    Finset.univ.filter fun A => (A, a) ∈ G.termRules
  let S : Finset (Fin s) := Finset.univ.filter fun x => G.initial ∈ e.symm x
  -- Key CYK-groupoid equivalence
  have hpow_equiv : ∀ (w : List α) (hw : w ≠ []) (A : G.NT),
      CNFDerives G A w ↔ ∃ x : Fin s, GroupoidEval Gpow (w.map (fun a => e (termSet a))) x ∧ A ∈ e.symm x := by
    intro w hw A
    constructor
    · intro hder
      induction hder with
      | term ht =>
        rename_i A₀ a
        refine ⟨e (termSet a), GroupoidEval.single _, ?_⟩
        simpa [termSet] using ht
      | bin hb h₁ h₂ ih₁ ih₂ =>
        rename_i A₀ B₁ B₂ w₁ w₂
        obtain ⟨x₁, hev₁, hB₁⟩ := ih₁ h₁.ne_nil
        obtain ⟨x₂, hev₂, hB₂⟩ := ih₂ h₂.ne_nil
        refine ⟨Gpow.mul x₁ x₂, ?_, ?_⟩
        · simpa [List.map_append] using GroupoidEval.mul hev₁ hev₂
        · simp only [Gpow, Equiv.symm_apply_apply, powMul, Finset.mem_filter, Finset.mem_univ, true_and]
          exact ⟨B₁, hB₁, B₂, hB₂, hb⟩
    · rintro ⟨x, hev, hA⟩
      -- Generalize `u = w.map ...`
      suffices h : ∀ (u : List (Fin Gpow.size)) (x : Fin Gpow.size), GroupoidEval Gpow u x →
          ∀ (w : List α), u = w.map (fun a => e (termSet a)) →
          ∀ A ∈ e.symm x, CNFDerives G A w from
        h _ x hev w rfl A hA
      intro u x hev
      induction hev with
      | single g =>
        intro w hu A hA
        rcases w with _ | ⟨a, _ | _⟩
        · simp at hu
        · simp only [List.map_singleton, List.cons.injEq, and_true] at hu
          subst hu
          simp only [Equiv.symm_apply_apply, termSet, Finset.mem_filter, Finset.mem_univ, true_and] at hA
          exact CNFDerives.term hA
        · simp at hu
      | mul h₁ h₂ ih₁ ih₂ =>
        rename_i u₁ u₂ g₁ g₂
        intro w hu A hA
        have hsplit : ∃ w₁ w₂, w = w₁ ++ w₂ ∧
            u₁ = w₁.map (fun a => e (termSet a)) ∧ u₂ = w₂.map (fun a => e (termSet a)) := by
          refine ⟨w.take u₁.length, w.drop u₁.length, (List.take_append_drop ..).symm, ?_, ?_⟩
          · have := congrArg (List.take u₁.length) hu
            simpa [List.map_take] using this
          · have := congrArg (List.drop u₁.length) hu
            simpa [List.map_drop] using this
        rcases hsplit with ⟨w₁, w₂, rfl, hu₁, hu₂⟩
        simp only [Gpow, Equiv.symm_apply_apply, powMul, Finset.mem_filter, Finset.mem_univ, true_and] at hA
        rcases hA with ⟨B, hB, C, hC, hbin⟩
        exact CNFDerives.bin hbin (ih₁ w₁ hu₁ B hB) (ih₂ w₂ hu₂ C hC)
  -- Build the unary groupoidal sentence for `Gpow`
  let phis : Fin (s - 1) → FOQGrpFormula α := fun m =>
    fBigOr ((Finset.univ.filter fun a : α => (e (termSet a)).val = m.val).toList.map
      fun a => .letter a (.var 0))
  let φ : FOQGrpFormula α := .qgrp Gpow S 0 phis
  refine ⟨fun w hw => hw.ne_nil, φ, ?_, fun w hw => ?_⟩
  · -- `φ.freeVars = ∅`
    ext v
    simp only [φ, FOQGrpFormula.freeVars, Finset.mem_erase, Finset.mem_biUnion, Finset.mem_univ,
      true_and, Finset.notMem_empty, iff_false]
    rintro ⟨hv0, m, hvm⟩
    have hsub := fBigOr_freeVars _ hvm
    have hfold : ∀ (L : List α), List.foldr (fun (ψ : FOQGrpFormula α) (acc : Finset ℕ) => ψ.freeVars ∪ acc) (∅ : Finset ℕ)
        (L.map (fun a => FOQGrpFormula.letter a (.var 0))) ⊆ ({0} : Finset ℕ) := by
      intro L; induction L with
      | nil => simp
      | cons a as ihL =>
        intro u hu
        simp only [List.map_cons, List.foldr_cons, Finset.mem_union, FOQGrpFormula.freeVars,
          Term.freeVars] at hu
        exact hu.elim id (fun h => ihL h)
    have hv' : v ∈ ({0} : Finset ℕ) := hfold _ hsub
    exact hv0 (Finset.mem_singleton.mp hv')
  · -- Semantic equivalence
    simp only [φ, evalFormula, InW, S, Finset.mem_filter, Finset.mem_univ, true_and]
    have hword :
        ((List.finRange w.length).map fun p =>
          firstTrue Gpow.size Gpow.hsize (fun m =>
            evalFormula w hw (Function.update (fun _ => ⟨0, List.length_pos_of_ne_nil hw⟩) 0 p) (phis m))) =
        w.map (fun a => e (termSet a)) := by
      apply List.ext_getElem (by simp)
      intro k hk₁ hk₂
      simp only [List.getElem_map, List.getElem_finRange, Fin.cast_mk]
      let p : Fin w.length := ⟨k, by simpa using hk₂⟩
      let a := w[k]'(by simpa using hk₂)
      have hpred_iff : ∀ m : Fin (Gpow.size - 1),
          evalFormula w hw (Function.update (fun _ => ⟨0, List.length_pos_of_ne_nil hw⟩) 0 p) (phis m) ↔
          (e (termSet a)).val = m.val := by
        intro m
        simp only [phis, eval_fBigOr, List.mem_map, Finset.mem_toList, Finset.mem_filter,
          Finset.mem_univ, true_and]
        constructor
        · rintro ⟨_, ⟨b, hb, rfl⟩, heval⟩
          simp only [evalFormula, evalTerm, Function.update_self] at heval
          change a = b at heval
          rw [heval]; exact hb
        · intro heq
          refine ⟨.letter a (.var 0), ⟨a, heq, rfl⟩, ?_⟩
          simp [evalFormula, evalTerm, a, p]
      change firstTrue Gpow.size Gpow.hsize
          (fun m => evalFormula w hw (Function.update (fun _ => ⟨0, List.length_pos_of_ne_nil hw⟩) 0 p) (phis m)) =
        e (termSet a)
      by_cases hlt : (e (termSet a)).val < Gpow.size - 1
      · let m₀ : Fin (Gpow.size - 1) := ⟨(e (termSet a)).val, hlt⟩
        have hft := firstTrue_eq_of_first Gpow.hsize m₀ ((hpred_iff m₀).mpr rfl)
          (fun m' hm' h => by have := (hpred_iff m').mp h; dsimp only [m₀] at hm'; omega)
        rw [hft]
      · have hft := firstTrue_eq_last Gpow.hsize (fun m h => by
          have := (hpred_iff m).mp h; have := m.isLt; omega)
        rw [hft]; apply Fin.ext; dsimp only
        have hsz : Gpow.size = Fintype.card (Finset G.NT) := rfl
        have := (e (termSet a)).isLt; omega
    rw [hword]
    exact (hpow_equiv w hw G.initial).trans
      ⟨fun ⟨x, h1, h2⟩ => ⟨x, h2, h1⟩, fun ⟨x, h1, h2⟩ => ⟨x, h2, h1⟩⟩

/-- **Inclusion `BC(CFL) ⊆ FO(QGrp^{un})` (`PROOF.md` §1, §4):**
Every language in `BC(CFL)` is definable in `FO(QGrp^{un})`. -/
theorem inBCCFL_subset_inFOQGrpUn {α : Type} [Fintype α] [DecidableEq α]
    {L : Language α} (hL : InBCCFL L) : InFOQGrpUn L := by
  induction hL with
  | base h =>
    obtain ⟨G, hG⟩ := exists_cnf_of_isContextFree h.2
    obtain ⟨_, φ, hcl, hφ⟩ := cnf_in_FOQGrpUn G
    refine ⟨h.1, φ, hcl, fun w hw => (hG w hw).trans (hφ w hw)⟩
  | @union L₁ L₂ _ _ ih₁ ih₂ =>
    rcases ih₁ with ⟨hne₁, φ₁, hcl₁, hφ₁⟩
    rcases ih₂ with ⟨hne₂, φ₂, hcl₂, hφ₂⟩
    refine ⟨fun w hw => hw.elim (hne₁ w) (hne₂ w), .or φ₁ φ₂,
      by simp [FOQGrpFormula.freeVars, hcl₁, hcl₂],
      fun w hw => by simp only [mem_langUnion, evalFormula, hφ₁ w hw, hφ₂ w hw]⟩
  | @inter L₁ L₂ _ _ ih₁ ih₂ =>
    rcases ih₁ with ⟨hne₁, φ₁, hcl₁, hφ₁⟩
    rcases ih₂ with ⟨_, φ₂, hcl₂, hφ₂⟩
    refine ⟨fun w hw => hne₁ w hw.1, .and φ₁ φ₂,
      by simp [FOQGrpFormula.freeVars, hcl₁, hcl₂],
      fun w hw => by simp only [mem_langInter, evalFormula, hφ₁ w hw, hφ₂ w hw]⟩
  | @compl L₁ _ ih =>
    rcases ih with ⟨_, φ, hcl, hφ⟩
    refine ⟨fun w hw => hw.1, .not φ,
      by simp [FOQGrpFormula.freeVars, hcl],
      fun w hw => by
        change (w ≠ [] ∧ w ∉ L₁) ↔ _
        simp only [evalFormula, hφ w hw, eq_true hw, true_and]⟩


/-! ## §4. Lower Bound: `L_xor ∉ BC(CFL)` (Lemmas 2–3, Theorem 2, and Corollary) -/

/-- Block-structured inputs `W_{r, b}`: `r` left blocks and `r` right blocks of `b` bits each. -/
abbrev BlockInput (r b : ℕ) := (Fin r → Fin b → Bool) × (Fin r → Fin b → Bool)

def boolToSigma : Bool → Sigma3
  | false => .zero
  | true => .one

/-- Encoding `w(u, v) = u₁ ⋯ u_r $ v₁ ⋯ v_r` of length `2rb + 1` (`PROOF.md` §3.1). -/
def encodeWord (r b : ℕ) (hb : 0 < b) (w : BlockInput r b) : List Sigma3 :=
  (List.finRange (2 * r * b + 1)).map fun idx =>
    if h1 : idx.val < r * b then
      boolToSigma (w.1 ⟨idx.val / b, Nat.div_lt_of_lt_mul (by simpa [mul_comm] using h1)⟩
                       ⟨idx.val % b, Nat.mod_lt _ hb⟩)
    else if h2 : idx.val = r * b then
      .dollar
    else
      let off := idx.val - (r * b + 1)
      boolToSigma (w.2 ⟨off / b, Nat.div_lt_of_lt_mul (by
          dsimp only [off]; have := idx.isLt
          have h2rb : 2 * r * b = r * b + r * b := by ring
          have hmul : b * r = r * b := mul_comm b r
          omega)⟩
                       ⟨off % b, Nat.mod_lt _ hb⟩)

lemma encodeWord_length (r b : ℕ) (hb : 0 < b) (w : BlockInput r b) :
    (encodeWord r b hb w).length = 2 * r * b + 1 := by
  simp [encodeWord]

lemma encodeWord_ne_nil (r b : ℕ) (hb : 0 < b) (w : BlockInput r b) :
    encodeWord r b hb w ≠ [] := by
  intro h; have := congrArg List.length h; simp [encodeWord_length] at this

lemma card_blockInput (r b : ℕ) : Fintype.card (BlockInput r b) = 2 ^ (2 * r * b) := by
  simp only [BlockInput, Fintype.card_prod, Fintype.card_pi, Fintype.card_bool,
    Finset.prod_const, Finset.card_univ, Fintype.card_fin]
  rw [← pow_mul, ← pow_add]
  congr 1; ring

/-- Inner product of two `b`-bit vectors in `ℕ`. -/
def innerProd {b : ℕ} (x y : Fin b → Bool) : ℕ :=
  ∑ t : Fin b, if x t && y t then 1 else 0

/-- Total inner product across all `r` block pairs of `w : BlockInput r b`. -/
def blockInnerProd {r b : ℕ} (w : BlockInput r b) : ℕ :=
  ∑ j : Fin r, innerProd (w.1 j) (w.2 j)

lemma encodeWord_mem_L_xor_iff {r b : ℕ} (hr : 1 ≤ r) (hb : 0 < b) (w : BlockInput r b) :
    encodeWord r b hb w ∈ L_xor ↔ blockInnerProd w % 2 = 1 := by
  set W := encodeWord r b hb w
  have h2rb : 2 * r * b = r * b + r * b := by ring
  have hWlen : W.length = r * b + r * b + 1 := by rw [← h2rb]; exact encodeWord_length r b hb w
  have hrb_pos : 1 ≤ r * b := Nat.mul_pos hr hb
  let x := W.take (r * b)
  let y := W.drop (r * b + 1)
  have hx_len : x.length = r * b := by simp only [x, List.length_take, hWlen]; omega
  have hy_len : y.length = r * b := by simp only [y, List.length_drop, hWlen]; omega
  have hget_lt : ∀ k (hk : k < r * b),
      W[k]'(by omega) =
      boolToSigma (w.1 ⟨k / b, Nat.div_lt_of_lt_mul (by simpa [mul_comm] using hk)⟩
                       ⟨k % b, Nat.mod_lt _ hb⟩) := by
    intro k hk
    simp only [W, encodeWord, List.getElem_map, List.getElem_finRange, Fin.val_cast, hk, ↓reduceDIte]
  have hget_d : W[r * b]'(by omega) = .dollar := by
    simp only [W, encodeWord, List.getElem_map, List.getElem_finRange, Fin.val_cast]
    simp
  have hget_gt : ∀ k (hk : k < r * b),
      W[r * b + 1 + k]'(by omega) =
      boolToSigma (w.2 ⟨k / b, Nat.div_lt_of_lt_mul (by simpa [mul_comm] using hk)⟩
                       ⟨k % b, Nat.mod_lt _ hb⟩) := by
    intro k hk
    simp only [W, encodeWord, List.getElem_map, List.getElem_finRange, Fin.val_cast]
    have h1 : ¬ (r * b + 1 + k < r * b) := by omega
    have h2 : ¬ (r * b + 1 + k = r * b) := by omega
    simp only [h1, ↓reduceDIte, h2]
    have hoff : r * b + 1 + k - (r * b + 1) = k := by omega
    simp only [hoff]
  have hW_split : W = x ++ [Sigma3.dollar] ++ y := by
    apply List.ext_getElem (by simp [hx_len, hy_len, hWlen]; omega)
    intro k hk₁ hk₂
    by_cases hk_lt : k < r * b
    · simp only [List.append_assoc]
      rw [List.getElem_append_left (by omega)]
      simp [x]
    · by_cases hk_eq : k = r * b
      · subst hk_eq
        simp only [List.append_assoc]
        rw [List.getElem_append_right (by omega)]
        simp [hx_len, hget_d]
      · simp only [List.append_assoc]
        rw [List.getElem_append_right (by omega)]
        have hsub : k - x.length = (k - (r * b + 1)) + 1 := by omega
        simp [hsub, y]
        congr 1; omega
  have hx_bit : ∀ c ∈ x, isBit c := by
    intro c hc
    rw [List.mem_iff_getElem] at hc
    rcases hc with ⟨k, hk, rfl⟩
    have hkx : x[k]'hk = W[k]'(by omega) := by simp [x]
    rw [hkx, hget_lt k (by omega)]
    cases w.1 _ _ <;> trivial
  have hy_bit : ∀ c ∈ y, isBit c := by
    intro c hc
    rw [List.mem_iff_getElem] at hc
    rcases hc with ⟨k, hk, rfl⟩
    have hky : y[k]'hk = W[r * b + 1 + k]'(by omega) := by simp [y]
    rw [hky, hget_gt k (by omega)]
    cases w.2 _ _ <;> trivial
  have hxy_eq : x.length = y.length := by omega
  have hsum_eq :
      (∑ i : Fin x.length, bitVal (x[i.val]'i.isLt) * bitVal (y[i.val]'(hxy_eq ▸ i.isLt))) =
      blockInnerProd w := by
    rw [blockInnerProd]
    simp only [innerProd]
    rw [← Fintype.sum_prod_type']
    let eIdx : Fin x.length ≃ Fin r × Fin b :=
      { toFun := fun i => (⟨i.val / b, Nat.div_lt_of_lt_mul (by
                             have hi : i.val < r * b := hx_len ▸ i.isLt
                             rw [mul_comm]; exact hi)⟩,
                           ⟨i.val % b, Nat.mod_lt _ hb⟩)
        invFun := fun jt => ⟨jt.1.val * b + jt.2.val, by
          rw [hx_len]
          have h1 : (jt.1.val + 1) * b ≤ r * b := Nat.mul_le_mul_right b jt.1.isLt
          rw [Nat.succ_mul] at h1
          have h2 : jt.2.val < b := jt.2.isLt
          omega⟩
        left_inv := fun i => by
          apply Fin.ext; dsimp only
          rw [mul_comm]; exact Nat.div_add_mod i.val b
        right_inv := fun ⟨j, t⟩ => by
          ext <;> dsimp only
          · rw [mul_comm, Nat.mul_add_div hb, Nat.div_eq_of_lt t.isLt, add_zero]
          · rw [mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt t.isLt] }
    refine Fintype.sum_equiv eIdx _ _ fun i => ?_
    have hi_lt : i.val < r * b := by rw [← hx_len]; exact i.isLt
    have hxi : x[i.val]'i.isLt = W[i.val]'(by omega) := by simp [x]
    have hyi : y[i.val]'(hxy_eq ▸ i.isLt) = W[r * b + 1 + i.val]'(by omega) := by simp [y]
    rw [hxi, hyi, hget_lt i.val hi_lt, hget_gt i.val hi_lt]
    cases w.1 _ _ <;> cases w.2 _ _ <;> rfl
  constructor
  · rintro ⟨x', y', hlen', hsplit', _, hx'bit, _, hpar'⟩
    have hx'len : x'.length = r * b := by
      have hlen_tot : W.length = x'.length + 1 + y'.length := by
        have := congrArg List.length hsplit'; simp at this; omega
      omega
    have hxx : x' = x := by
      have := congrArg (List.take (r * b)) hsplit'
      simpa [x, hx'len, List.append_assoc] using this.symm
    have hyy : y' = y := by
      have h1 := congrArg (List.drop (r * b + 1)) hsplit'
      rw [List.append_assoc, List.drop_append] at h1
      have hdx : x'.drop (r * b + 1) = [] := List.drop_eq_nil_of_le (by omega)
      have hsub : r * b + 1 - x'.length = 1 := by omega
      rw [hdx, hsub] at h1
      simpa [y] using h1.symm
    subst hxx; subst hyy
    rw [← hsum_eq]; exact hpar'
  · intro hpar
    exact ⟨x, y, hxy_eq, hW_split, by omega, hx_bit, hy_bit, by rw [hsum_eq]; exact hpar⟩

/-! ### Splitting a Single Block Pair `j : Fin r` and Combinatorial Rectangles -/

abbrev RestInput (r b : ℕ) (j : Fin r) :=
  ({ℓ : Fin r // ℓ ≠ j} → Fin b → Bool) × ({ℓ : Fin r // ℓ ≠ j} → Fin b → Bool)

def combineBlock {r b : ℕ} (j : Fin r) (x y : Fin b → Bool) (z : RestInput r b j) :
    BlockInput r b :=
  (fun ℓ => if h : ℓ = j then x else z.1 ⟨ℓ, h⟩,
   fun ℓ => if h : ℓ = j then y else z.2 ⟨ℓ, h⟩)

def splitBlockEquiv (r b : ℕ) (j : Fin r) :
    BlockInput r b ≃ ((Fin b → Bool) × (Fin b → Bool)) × RestInput r b j where
  toFun w := ((w.1 j, w.2 j), (fun ℓ => w.1 ℓ.val, fun ℓ => w.2 ℓ.val))
  invFun p := combineBlock j p.1.1 p.1.2 p.2
  left_inv w := by
    ext ℓ t <;> dsimp [combineBlock] <;> split_ifs with h <;> simp [h]
  right_inv p := by
    rcases p with ⟨⟨x, y⟩, ⟨z₁, z₂⟩⟩
    ext <;> simp [combineBlock]
    · rename_i ℓ t; simp [ℓ.property]
    · rename_i ℓ t; simp [ℓ.property]

lemma card_restInput {r b : ℕ} (_hr : 1 ≤ r) (j : Fin r) :
    Fintype.card (RestInput r b j) = 2 ^ (2 * (r - 1) * b) := by
  have hsub : Fintype.card {ℓ : Fin r // ℓ ≠ j} = r - 1 := by
    rw [Fintype.card_subtype_compl, Fintype.card_fin, Fintype.card_unique]
  simp only [RestInput, Fintype.card_prod, Fintype.card_pi, Fintype.card_bool,
    Finset.prod_const, Finset.card_univ, Fintype.card_fin, hsub]
  rw [← pow_mul, ← pow_add]
  congr 1; ring

/-- Slice combinatorial-rectangle property at block index `j`. -/
def IsSliceRect {r b : ℕ} (S : Finset (BlockInput r b)) (j : Fin r) : Prop :=
  ∀ z : RestInput r b j, ∃ A B : Finset (Fin b → Bool),
    ∀ x y : Fin b → Bool, combineBlock j x y z ∈ S ↔ x ∈ A ∧ y ∈ B

lemma isSliceRect_univ {r b : ℕ} (j : Fin r) :
    IsSliceRect (Finset.univ : Finset (BlockInput r b)) j :=
  fun _ => ⟨Finset.univ, Finset.univ, fun _ _ => by simp⟩

lemma isSliceRect_inter {r b : ℕ} {S₁ S₂ : Finset (BlockInput r b)} {j : Fin r}
    (h₁ : IsSliceRect S₁ j) (h₂ : IsSliceRect S₂ j) :
    IsSliceRect (S₁ ∩ S₂) j := by
  intro z
  obtain ⟨A₁, B₁, hAB₁⟩ := h₁ z
  obtain ⟨A₂, B₂, hAB₂⟩ := h₂ z
  refine ⟨A₁ ∩ A₂, B₁ ∩ B₂, fun x y => ?_⟩
  simp only [Finset.mem_inter, hAB₁, hAB₂]
  tauto

/-- Three predicates that each depend on at most one of `x, y` form a combinatorial rectangle. -/
lemma rect_of_three_indep {X Y : Type} [Fintype X] [Fintype Y] [Inhabited X] [Inhabited Y]
    (P₁ P₂ P₃ : X → Y → Prop)
    (h₁ : (∀ x y₁ y₂, P₁ x y₁ ↔ P₁ x y₂) ∨ (∀ x₁ x₂ y, P₁ x₁ y ↔ P₁ x₂ y))
    (h₂ : (∀ x y₁ y₂, P₂ x y₁ ↔ P₂ x y₂) ∨ (∀ x₁ x₂ y, P₂ x₁ y ↔ P₂ x₂ y))
    (h₃ : (∀ x y₁ y₂, P₃ x y₁ ↔ P₃ x y₂) ∨ (∀ x₁ x₂ y, P₃ x₁ y ↔ P₃ x₂ y)) :
    ∃ A : Finset X, ∃ B : Finset Y, ∀ x y, (P₁ x y ∧ P₂ x y ∧ P₃ x y) ↔ x ∈ A ∧ y ∈ B := by
  have single : ∀ (P : X → Y → Prop),
      ((∀ x y₁ y₂, P x y₁ ↔ P x y₂) ∨ (∀ x₁ x₂ y, P x₁ y ↔ P x₂ y)) →
      ∃ A : Finset X, ∃ B : Finset Y, ∀ x y, P x y ↔ x ∈ A ∧ y ∈ B := by
    intro P hP
    rcases hP with hx | hy
    · refine ⟨Finset.univ.filter (fun x => P x default), Finset.univ, fun x y => ?_⟩
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, and_true]
      exact hx x y default
    · refine ⟨Finset.univ, Finset.univ.filter (fun y => P default y), fun x y => ?_⟩
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      exact hy x default y
  obtain ⟨A₁, B₁, hAB₁⟩ := single P₁ h₁
  obtain ⟨A₂, B₂, hAB₂⟩ := single P₂ h₂
  obtain ⟨A₃, B₃, hAB₃⟩ := single P₃ h₃
  refine ⟨A₁ ∩ A₂ ∩ A₃, B₁ ∩ B₂ ∩ B₃, fun x y => ?_⟩
  simp only [Finset.mem_inter, hAB₁, hAB₂, hAB₃]
  tauto

/-! ### §4.1. Planar Parse-Tree Separator Lemma (Lemma 2) -/

/-- Context derivation `S ⇒* pre ++ [A] ++ suf` in a CNF grammar (`PROOF.md` Lemma 2 condition (iii)). -/
inductive CNFContext {α : Type} (G : CNFGrammar α) : G.NT → G.NT → List α → List α → Prop
  | refl (A : G.NT) : CNFContext G A A [] []
  | left {S A B₁ B₂ : G.NT} {pre suf w₂ : List α} :
      CNFContext G S A pre suf →
      (A, B₁, B₂) ∈ G.binRules →
      CNFDerives G B₂ w₂ →
      CNFContext G S B₁ pre (w₂ ++ suf)
  | right {S A B₁ B₂ : G.NT} {pre suf w₁ : List α} :
      CNFContext G S A pre suf →
      (A, B₁, B₂) ∈ G.binRules →
      CNFDerives G B₁ w₁ →
      CNFContext G S B₂ (pre ++ w₁) suf

lemma CNFContext.plug {α : Type} {G : CNFGrammar α} {S A : G.NT} {pre mid suf : List α}
    (hctx : CNFContext G S A pre suf) (hmid : CNFDerives G A mid) :
    CNFDerives G S (pre ++ mid ++ suf) := by
  induction hctx generalizing mid with
  | refl => simpa using hmid
  | left _ hb hw₂ ih =>
    have h := ih (CNFDerives.bin hb hmid hw₂)
    simpa [List.append_assoc] using h
  | right _ hb hw₁ ih =>
    have h := ih (CNFDerives.bin hb hw₁ hmid)
    simpa [List.append_assoc] using h

/-- Side tag `L` or `R` for parse-tree separator descriptors. -/
inductive Side : Type
  | L
  | R
  deriving DecidableEq

instance : Fintype Side where
  elems := {.L, .R}
  complete s := by cases s <;> simp

/-- 1-indexed block-index maps `p(x) ∈ {1, ..., r + 1}` and `q(y) ∈ {0, ..., r}` (`PROOF.md` §3.1). -/
def pBlock (r b x : ℕ) : ℕ := if x = r * b then r + 1 else x / b + 1
def qBlock (r b y : ℕ) : ℕ := if y = r * b then 0 else (y - (r * b + 1)) / b + 1

/-- Raw separator descriptor tuple `(side, a, c, e, A, B₁, B₂)`. -/
abbrev RawDesc (G : CNFGrammar Sigma3) (n : ℕ) :=
  Side × Fin n × Fin n × Fin n × G.NT × G.NT × G.NT

lemma card_rawDesc (G : CNFGrammar Sigma3) (n : ℕ) :
    Fintype.card (RawDesc G n) = 2 * (Fintype.card G.NT) ^ 3 * n ^ 3 := by
  have hS : Fintype.card Side = 2 := rfl
  simp only [RawDesc, Fintype.card_prod, hS, Fintype.card_fin]
  ring

/-- Validity predicate for separator descriptors (`PROOF.md` Lemma 2). -/
def isValidDesc (G : CNFGrammar Sigma3) (r b : ℕ) (τ : RawDesc G (2 * r * b + 1)) : Prop :=
  let (side, a, c, e, A, B₁, B₂) := τ
  let d := r * b
  (A, B₁, B₂) ∈ G.binRules ∧
  match side with
  | .L => a.val < c.val ∧ c.val ≤ d ∧ d < e.val ∧
          pBlock r b a.val ≤ qBlock r b e.val ∧ qBlock r b e.val < pBlock r b c.val
  | .R => a.val < d ∧ d ≤ c.val ∧ c.val < e.val ∧
          qBlock r b c.val < pBlock r b a.val ∧ pBlock r b a.val ≤ qBlock r b e.val

noncomputable def validDescSet (G : CNFGrammar Sigma3) (r b : ℕ) :
    Finset (RawDesc G (2 * r * b + 1)) :=
  Finset.univ.filter (isValidDesc G r b)

lemma card_validDescSet_le (G : CNFGrammar Sigma3) (r b : ℕ) :
    (validDescSet G r b).card ≤ 2 * (Fintype.card G.NT) ^ 3 * (2 * r * b + 1) ^ 3 := by
  calc (validDescSet G r b).card
      ≤ Fintype.card (RawDesc G (2 * r * b + 1)) := Finset.card_le_univ _
    _ = 2 * (Fintype.card G.NT) ^ 3 * (2 * r * b + 1) ^ 3 := card_rawDesc G (2 * r * b + 1)

/-- The bad block set `B(τ) ⊆ Fin r` (`|B(τ)| ≤ 3`). -/
noncomputable def badBlocks {G : CNFGrammar Sigma3} {r b : ℕ}
    (τ : RawDesc G (2 * r * b + 1)) : Finset (Fin r) :=
  let (side, a, c, e, _, _, _) := τ
  match side with
  | .L => Finset.univ.filter fun j : Fin r =>
      j.val + 1 = pBlock r b a.val ∨ j.val + 1 = pBlock r b c.val ∨ j.val + 1 = qBlock r b e.val
  | .R => Finset.univ.filter fun j : Fin r =>
      j.val + 1 = qBlock r b c.val ∨ j.val + 1 = pBlock r b a.val ∨ j.val + 1 = qBlock r b e.val

lemma card_badBlocks_le_three {G : CNFGrammar Sigma3} {r b : ℕ}
    (τ : RawDesc G (2 * r * b + 1)) :
    (badBlocks τ).card ≤ 3 := by
  have haux : ∀ (x₁ x₂ x₃ : ℕ),
      (Finset.univ.filter fun j : Fin r =>
        j.val + 1 = x₁ ∨ j.val + 1 = x₂ ∨ j.val + 1 = x₃).card ≤ 3 := by
    intro x₁ x₂ x₃
    let S := Finset.univ.filter fun j : Fin r =>
      j.val + 1 = x₁ ∨ j.val + 1 = x₂ ∨ j.val + 1 = x₃
    have hinj : Set.InjOn (fun j : Fin r => j.val + 1) (S : Set (Fin r)) := by
      intro j₁ _ j₂ _ h; dsimp only at h; exact Fin.ext (by omega)
    have hsub : S.image (fun j : Fin r => j.val + 1) ⊆ ({x₁, x₂, x₃} : Finset ℕ) := by
      intro y hy
      rcases Finset.mem_image.mp hy with ⟨j, hj, rfl⟩
      have hcond := (Finset.mem_filter.mp hj).2
      simp only [Finset.mem_insert, Finset.mem_singleton]
      exact hcond
    calc S.card
        = (S.image (fun j : Fin r => j.val + 1)).card := (Finset.card_image_of_injOn hinj).symm
      _ ≤ ({x₁, x₂, x₃} : Finset ℕ).card := Finset.card_le_card hsub
      _ ≤ 3 := by
          calc ({x₁, x₂, x₃} : Finset ℕ).card
              ≤ ({x₂, x₃} : Finset ℕ).card + 1 := Finset.card_insert_le _ _
            _ ≤ ({x₃} : Finset ℕ).card + 1 + 1 := by
                have := Finset.card_insert_le x₂ ({x₃} : Finset ℕ); omega
            _ = 3 := by simp
  rcases τ with ⟨side, a, c, e, A, B₁, B₂⟩
  cases side <;> exact haux ..

/-- The three subword conditions (i), (ii), (iii) defining `E_τ ⊆ BlockInput r b`. -/
def descMem (G : CNFGrammar Sigma3) (r b : ℕ) (hb : 0 < b)
    (τ : RawDesc G (2 * r * b + 1)) (w : BlockInput r b) : Prop :=
  let (side, a, c, e, A, B₁, B₂) := τ
  let W := encodeWord r b hb w
  let splitPt := match side with | .L => c.val | .R => c.val + 1
  CNFDerives G B₁ (W.extract a.val splitPt) ∧
  CNFDerives G B₂ (W.extract splitPt (e.val + 1)) ∧
  CNFContext G G.initial A (W.take a.val) (W.drop (e.val + 1))

noncomputable def descEvent (G : CNFGrammar Sigma3) (r b : ℕ) (hb : 0 < b)
    (τ : RawDesc G (2 * r * b + 1)) : Finset (BlockInput r b) :=
  Finset.univ.filter (descMem G r b hb τ)

lemma list_extract_append_extract {α : Type} (W : List α) {i j k : ℕ}
    (hij : i ≤ j) (hjk : j ≤ k) :
    W.extract i j ++ W.extract j k = W.extract i k := by
  simp only [List.extract_eq_take_drop]
  have hdrop : (W.drop i).drop (j - i) = W.drop j := by
    rw [List.drop_drop]; congr 1; omega
  have h1 : (W.drop i).take (k - i) =
      ((W.drop i).take (j - i)) ++ (((W.drop i).drop (j - i)).take (k - j)) := by
    have := List.take_append_drop (j - i) ((W.drop i).take (k - i))
    rw [List.take_take, min_eq_left (by omega), List.drop_take] at this
    have heq : k - i - (j - i) = k - j := by omega
    rw [heq] at this
    exact this.symm
  rw [hdrop] at h1
  exact h1.symm

lemma list_take_extract_drop {α : Type} (W : List α) {a b : ℕ} (hab : a ≤ b) :
    W.take a ++ W.extract a b ++ W.drop b = W := by
  simp only [List.extract_eq_take_drop]
  have h1 : W.take a ++ (W.drop a).take (b - a) = W.take b := by
    have := List.take_append_drop a (W.take b)
    rw [List.take_take, min_eq_left hab, List.drop_take] at this
    exact this
  rw [h1, List.take_append_drop]

/-- Top-down separator extraction along the `$`-spine of a CNF derivation (`PROOF.md` Lemma 2 (1) `⊆`). -/
lemma cnf_extract_separator {G : CNFGrammar Sigma3} {r b : ℕ} (hr : 1 ≤ r) (hb : 0 < b)
    (w : BlockInput r b) {A : G.NT} {pre mid suf : List Sigma3}
    (hW : encodeWord r b hb w = pre ++ mid ++ suf)
    (hctx : CNFContext G G.initial A pre suf)
    (hder : CNFDerives G A mid)
    (ha_le : pre.length ≤ r * b)
    (he_ge : r * b ≤ pre.length + mid.length - 1)
    (hpq : pBlock r b pre.length ≤ qBlock r b (pre.length + mid.length - 1)) :
    ∃ τ ∈ validDescSet G r b, descMem G r b hb τ w := by
  induction hder generalizing pre suf with
  | term ht =>
    simp only [List.length_singleton] at he_ge hpq
    have heq : pre.length = r * b := by omega
    have hpe : pBlock r b pre.length = r + 1 := by simp [pBlock, heq]
    have hqe : qBlock r b (pre.length + 1 - 1) = 0 := by simp [qBlock, heq]
    rw [hpe, hqe] at hpq
    omega
  | bin hrule hder₁ hder₂ ih₁ ih₂ =>
    rename_i A₀ B₁ B₂ w₁ w₂
    simp only [List.length_append] at he_ge hpq
    have hw1_pos : 0 < w₁.length := hder₁.length_pos
    have hw2_pos : 0 < w₂.length := hder₂.length_pos
    have hWlen : (encodeWord r b hb w).length = 2 * r * b + 1 := encodeWord_length r b hb w
    have h2rb : 2 * r * b = r * b + r * b := by ring
    have hlen_sum : pre.length + w₁.length + w₂.length + suf.length = 2 * r * b + 1 := by
      have := congrArg List.length hW; simp [hWlen] at this; omega
    set a := pre.length with ha_def
    set m := pre.length + w₁.length with hm_def
    set e := pre.length + (w₁.length + w₂.length) - 1 with he_def
    have he_lt : e < 2 * r * b + 1 := by omega
    have ha_lt : a < 2 * r * b + 1 := by omega
    have hm_lt : m < 2 * r * b + 1 := by omega
    have hpre_eq : pre = (encodeWord r b hb w).take a := by
      rw [hW, List.append_assoc, List.take_append]
      simp [a]
    have hsuf_eq : suf = (encodeWord r b hb w).drop (e + 1) := by
      rw [hW, List.drop_append]
      have hlen_pm : (pre ++ (w₁ ++ w₂)).length = e + 1 := by simp [e]; omega
      rw [List.drop_eq_nil_of_le (by omega : (pre ++ (w₁ ++ w₂)).length ≤ e + 1), hlen_pm]
      simp
    have hw1_eq : w₁ = (encodeWord r b hb w).extract a m := by
      rw [List.extract_eq_take_drop, hW, List.append_assoc, List.drop_append]
      simp only [a, List.drop_length, Nat.sub_self, List.drop_zero, List.nil_append]
      rw [List.append_assoc, List.take_append]
      have hsub : m - pre.length = w₁.length := by omega
      simp [hsub]
    have hw2_eq : w₂ = (encodeWord r b hb w).extract m (e + 1) := by
      rw [List.extract_eq_take_drop, hW]
      have hW1 : pre ++ (w₁ ++ w₂) ++ suf = (pre ++ w₁) ++ (w₂ ++ suf) := by
        simp [List.append_assoc]
      rw [hW1, List.drop_append]
      have hlen1 : (pre ++ w₁).length = m := by simp [m]
      rw [List.drop_eq_nil_of_le (by omega : (pre ++ w₁).length ≤ m), hlen1,
        Nat.sub_self, List.drop_zero, List.nil_append, List.take_append]
      have hsub : e + 1 - m = w₂.length := by omega
      simp [hsub]
    by_cases hside : r * b < m
    · -- `$` lies in left child `w₁`, spanning `[a, m - 1]`
      by_cases hrec : pBlock r b a ≤ qBlock r b (m - 1)
      · exact ih₁ (by simpa [List.append_assoc] using hW)
          (CNFContext.left hctx hrule hder₂) ha_le (by omega) (by simpa [a, m] using hrec)
      · -- Separator found: Case `R` with `(a, c = m - 1, e)`
        push Not at hrec
        have hpa_le_r : pBlock r b a ≤ r := by
          have hqe_le_r : qBlock r b e ≤ r := by
            unfold qBlock
            split_ifs with h
            · omega
            · have : e - (r * b + 1) < r * b := by omega
              have hdiv : (e - (r * b + 1)) / b < r :=
                Nat.div_lt_of_lt_mul (by simpa [mul_comm] using this)
              omega
          omega
        have ha_lt_d : a < r * b := by
          by_contra hge
          have heq : a = r * b := by omega
          have : pBlock r b a = r + 1 := by simp [pBlock, heq]
          omega
        have hm_ge : r * b ≤ m - 1 := by omega
        have hm_lt_e : m - 1 < e := by omega
        let τ : RawDesc G (2 * r * b + 1) :=
          (.R, ⟨a, ha_lt⟩, ⟨m - 1, by omega⟩, ⟨e, he_lt⟩, A₀, B₁, B₂)
        refine ⟨τ, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hrule, ha_lt_d, hm_ge, hm_lt_e, hrec, hpq⟩, ?_⟩
        simp only [descMem, τ]
        have hm_eq : m - 1 + 1 = m := by omega
        rw [hm_eq, ← hw1_eq, ← hw2_eq, ← hpre_eq, ← hsuf_eq]
        exact ⟨hder₁, hder₂, hctx⟩
    · -- `$` lies in right child `w₂`, spanning `[m, e]`
      push Not at hside
      by_cases hrec : pBlock r b m ≤ qBlock r b e
      · have hW' : encodeWord r b hb w = (pre ++ w₁) ++ w₂ ++ suf := by
          simpa [List.append_assoc] using hW
        have hlen_m : (pre ++ w₁).length = m := by simp [m]
        have hlen_e : (pre ++ w₁).length + w₂.length - 1 = e := by simp [e]; omega
        exact ih₂ hW' (CNFContext.right hctx hrule hder₁)
          (by rw [hlen_m]; omega) (by rw [hlen_e]; omega) (by rw [hlen_e, hlen_m]; exact hrec)
      · -- Separator found: Case `L` with `(a, c = m, e)`
        push Not at hrec
        have hqe_pos : 1 ≤ qBlock r b e := by
          have hpa_pos : 1 ≤ pBlock r b a := by
            unfold pBlock; split_ifs
            · omega
            · exact Nat.succ_le_succ (Nat.zero_le _)
          omega
        have hd_lt_e : r * b < e := by
          by_contra hle
          have heq : e = r * b := by omega
          have : qBlock r b e = 0 := by simp [qBlock, heq]
          omega
        have ha_lt_m : a < m := by omega
        let τ : RawDesc G (2 * r * b + 1) :=
          (.L, ⟨a, ha_lt⟩, ⟨m, hm_lt⟩, ⟨e, he_lt⟩, A₀, B₁, B₂)
        refine ⟨τ, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hrule, ha_lt_m, hside, hd_lt_e, hpq, hrec⟩, ?_⟩
        simp only [descMem, τ]
        rw [← hw1_eq, ← hw2_eq, ← hpre_eq, ← hsuf_eq]
        exact ⟨hder₁, hder₂, hctx⟩

/-- Changing `u_j` does not affect any index outside `I_j = [j*b, (j+1)*b)`. -/
lemma encodeWord_combineBlock_getElem_eq_x {r b : ℕ} (hb : 0 < b) (j : Fin r)
    (x₁ x₂ y : Fin b → Bool) (z : RestInput r b j) (k : ℕ) (hk : k < 2 * r * b + 1)
    (hout : k < j.val * b ∨ (j.val + 1) * b ≤ k) :
    (encodeWord r b hb (combineBlock j x₁ y z))[k]'(by rw [encodeWord_length]; exact hk) =
    (encodeWord r b hb (combineBlock j x₂ y z))[k]'(by rw [encodeWord_length]; exact hk) := by
  simp only [encodeWord, List.getElem_map, List.getElem_finRange, Fin.val_cast]
  split_ifs with h1 h2
  · simp only [combineBlock]
    have hne : (⟨k / b, Nat.div_lt_of_lt_mul (by simpa [mul_comm] using h1)⟩ : Fin r) ≠ j := by
      intro heq
      have hdiv : k / b = j.val := congrArg Fin.val heq
      have hdm := Nat.div_add_mod k b
      rw [mul_comm b, hdiv] at hdm
      have hmod := Nat.mod_lt k hb
      rw [Nat.succ_mul] at hout
      omega
    simp [hne]
  · rfl
  · rfl

/-- Changing `v_j` does not affect any index outside `J_j = [rb+1+j*b, rb+1+(j+1)*b)`. -/
lemma encodeWord_combineBlock_getElem_eq_y {r b : ℕ} (hb : 0 < b) (j : Fin r)
    (x y₁ y₂ : Fin b → Bool) (z : RestInput r b j) (k : ℕ) (hk : k < 2 * r * b + 1)
    (hout : k < r * b + 1 + j.val * b ∨ r * b + 1 + (j.val + 1) * b ≤ k) :
    (encodeWord r b hb (combineBlock j x y₁ z))[k]'(by rw [encodeWord_length]; exact hk) =
    (encodeWord r b hb (combineBlock j x y₂ z))[k]'(by rw [encodeWord_length]; exact hk) := by
  simp only [encodeWord, List.getElem_map, List.getElem_finRange, Fin.val_cast]
  split_ifs with h1 h2
  · rfl
  · rfl
  · simp only [combineBlock]
    have h2rb : 2 * r * b = r * b + r * b := by ring
    have hmul : b * r = r * b := mul_comm b r
    have hoff_lt : k - (r * b + 1) < b * r := by omega
    have hne : (⟨(k - (r * b + 1)) / b, Nat.div_lt_of_lt_mul hoff_lt⟩ : Fin r) ≠ j := by
      intro heq
      have hdiv : (k - (r * b + 1)) / b = j.val := congrArg Fin.val heq
      have hdm := Nat.div_add_mod (k - (r * b + 1)) b
      rw [mul_comm b, hdiv] at hdm
      have hmod := Nat.mod_lt (k - (r * b + 1)) hb
      rw [Nat.succ_mul] at hout
      omega
    simp only [hne, ↓reduceDIte]

lemma encodeWord_extract_indep_x {r b : ℕ} (hb : 0 < b) (j : Fin r)
    (x₁ x₂ y : Fin b → Bool) (z : RestInput r b j) {lo hi : ℕ}
    (hdisj : hi ≤ j.val * b ∨ (j.val + 1) * b ≤ lo) :
    (encodeWord r b hb (combineBlock j x₁ y z)).extract lo hi =
    (encodeWord r b hb (combineBlock j x₂ y z)).extract lo hi := by
  apply List.ext_getElem (by simp [List.extract_eq_take_drop, encodeWord_length])
  intro k hk₁ hk₂
  simp only [List.extract_eq_take_drop, List.getElem_take, List.getElem_drop]
  have hk_lt : lo + k < 2 * r * b + 1 := by
    have hlen := encodeWord_length r b hb (combineBlock j x₁ y z)
    simp only [List.extract_eq_take_drop, List.length_take, List.length_drop, hlen] at hk₁
    omega
  have hk_hi : lo + k < hi := by
    simp only [List.extract_eq_take_drop, List.length_take, List.length_drop] at hk₁
    omega
  exact encodeWord_combineBlock_getElem_eq_x hb j x₁ x₂ y z (lo + k) hk_lt
    (by rcases hdisj with h | h <;> [left; right] <;> omega)

lemma encodeWord_extract_indep_y {r b : ℕ} (hb : 0 < b) (j : Fin r)
    (x y₁ y₂ : Fin b → Bool) (z : RestInput r b j) {lo hi : ℕ}
    (hdisj : hi ≤ r * b + 1 + j.val * b ∨ r * b + 1 + (j.val + 1) * b ≤ lo) :
    (encodeWord r b hb (combineBlock j x y₁ z)).extract lo hi =
    (encodeWord r b hb (combineBlock j x y₂ z)).extract lo hi := by
  apply List.ext_getElem (by simp [List.extract_eq_take_drop, encodeWord_length])
  intro k hk₁ hk₂
  simp only [List.extract_eq_take_drop, List.getElem_take, List.getElem_drop]
  have hk_lt : lo + k < 2 * r * b + 1 := by
    have hlen := encodeWord_length r b hb (combineBlock j x y₁ z)
    simp only [List.extract_eq_take_drop, List.length_take, List.length_drop, hlen] at hk₁
    omega
  have hk_hi : lo + k < hi := by
    simp only [List.extract_eq_take_drop, List.length_take, List.length_drop] at hk₁
    omega
  exact encodeWord_combineBlock_getElem_eq_y hb j x y₁ y₂ z (lo + k) hk_lt
    (by rcases hdisj with h | h <;> [left; right] <;> omega)

lemma encodeWord_take_indep_x {r b : ℕ} (hb : 0 < b) (j : Fin r)
    (x₁ x₂ y : Fin b → Bool) (z : RestInput r b j) {a : ℕ}
    (hdisj : a ≤ j.val * b) :
    (encodeWord r b hb (combineBlock j x₁ y z)).take a =
    (encodeWord r b hb (combineBlock j x₂ y z)).take a := by
  have := encodeWord_extract_indep_x hb j x₁ x₂ y z (lo := 0) (hi := a) (Or.inl hdisj)
  simpa [List.extract_eq_take_drop] using this

lemma encodeWord_drop_indep_x {r b : ℕ} (hb : 0 < b) (j : Fin r)
    (x₁ x₂ y : Fin b → Bool) (z : RestInput r b j) {e : ℕ}
    (hdisj : (j.val + 1) * b ≤ e) :
    (encodeWord r b hb (combineBlock j x₁ y z)).drop e =
    (encodeWord r b hb (combineBlock j x₂ y z)).drop e := by
  apply List.ext_getElem (by simp [encodeWord_length])
  intro k hk₁ hk₂
  simp only [List.getElem_drop]
  have hk_lt : e + k < 2 * r * b + 1 := by
    simp only [List.length_drop, encodeWord_length] at hk₁; omega
  exact encodeWord_combineBlock_getElem_eq_x hb j x₁ x₂ y z (e + k) hk_lt (Or.inr (by omega))

lemma encodeWord_take_indep_y {r b : ℕ} (hb : 0 < b) (j : Fin r)
    (x y₁ y₂ : Fin b → Bool) (z : RestInput r b j) {a : ℕ}
    (hdisj : a ≤ r * b + 1 + j.val * b) :
    (encodeWord r b hb (combineBlock j x y₁ z)).take a =
    (encodeWord r b hb (combineBlock j x y₂ z)).take a := by
  have := encodeWord_extract_indep_y hb j x y₁ y₂ z (lo := 0) (hi := a) (Or.inl hdisj)
  simpa [List.extract_eq_take_drop] using this

lemma encodeWord_drop_indep_y {r b : ℕ} (hb : 0 < b) (j : Fin r)
    (x y₁ y₂ : Fin b → Bool) (z : RestInput r b j) {e : ℕ}
    (hdisj : r * b + 1 + (j.val + 1) * b ≤ e) :
    (encodeWord r b hb (combineBlock j x y₁ z)).drop e =
    (encodeWord r b hb (combineBlock j x y₂ z)).drop e := by
  apply List.ext_getElem (by simp [encodeWord_length])
  intro k hk₁ hk₂
  simp only [List.getElem_drop]
  have hk_lt : e + k < 2 * r * b + 1 := by
    simp only [List.length_drop, encodeWord_length] at hk₁; omega
  exact encodeWord_combineBlock_getElem_eq_y hb j x y₁ y₂ z (e + k) hk_lt (Or.inr (by omega))

-- Interval comparison lemmas for `pBlock` and `qBlock`
lemma lt_of_succ_lt_pBlock {r b x j : ℕ} (hb : 0 < b) (hx : x ≤ r * b) (hj : j < r)
    (h : j + 1 < pBlock r b x) : (j + 1) * b ≤ x := by
  unfold pBlock at h
  split_ifs at h with hxd
  · subst hxd; exact Nat.mul_le_mul_right b hj
  · have hdiv : j + 1 ≤ x / b := by omega
    have hdm := Nat.div_add_mod x b
    rw [mul_comm b] at hdm
    have hmul : (j + 1) * b ≤ (x / b) * b := Nat.mul_le_mul_right b hdiv
    omega

lemma lt_of_pBlock_lt_succ {r b x j : ℕ} (hb : 0 < b) (hx : x ≤ r * b) (hj : j < r)
    (h : pBlock r b x < j + 1) : x < j * b := by
  unfold pBlock at h
  split_ifs at h with hxd
  · omega
  · have hdiv : x / b + 1 ≤ j := by omega
    have hdm := Nat.div_add_mod x b
    rw [mul_comm b] at hdm
    have hmod := Nat.mod_lt x hb
    have hmul : (x / b + 1) * b ≤ j * b := Nat.mul_le_mul_right b hdiv
    rw [Nat.succ_mul] at hmul
    omega

lemma lt_of_succ_lt_qBlock {r b y j : ℕ} (hb : 0 < b) (hy : r * b ≤ y)
    (h : j + 1 < qBlock r b y) : r * b + 1 + (j + 1) * b ≤ y := by
  unfold qBlock at h
  split_ifs at h with hyd
  · omega
  · have hdiv : j + 1 ≤ (y - (r * b + 1)) / b := by omega
    have hdm := Nat.div_add_mod (y - (r * b + 1)) b
    rw [mul_comm b] at hdm
    have hmul : (j + 1) * b ≤ ((y - (r * b + 1)) / b) * b := Nat.mul_le_mul_right b hdiv
    omega

lemma le_of_qBlock_lt_succ {r b y j : ℕ} (hb : 0 < b) (hy : r * b ≤ y)
    (h : qBlock r b y < j + 1) : y < r * b + 1 + j * b := by
  unfold qBlock at h
  split_ifs at h with hyd
  · subst hyd; omega
  · have hdiv : (y - (r * b + 1)) / b + 1 ≤ j := by omega
    have hdm := Nat.div_add_mod (y - (r * b + 1)) b
    rw [mul_comm b] at hdm
    have hmod := Nat.mod_lt (y - (r * b + 1)) hb
    have hmul : ((y - (r * b + 1)) / b + 1) * b ≤ j * b := Nat.mul_le_mul_right b hdiv
    rw [Nat.succ_mul] at hmul
    omega

/-- **Lemma 2 (Planar Parse-Tree Separator Lemma, `PROOF.md` §3.2):**
For every CNF grammar `G` and `r, b ≥ 1`, `L(G) ∩ W_{r, b} = ⋃_{τ ∈ validDescSet} descEvent τ`,
`|validDescSet| ≤ 2 |V|³ (2rb + 1)³`, `|badBlocks τ| ≤ 3`, and every `descEvent τ` is a slice
combinatorial rectangle outside `badBlocks τ`. -/
theorem lemma2_parse_tree_separator (G : CNFGrammar Sigma3) {r b : ℕ} (hr : 1 ≤ r) (hb : 0 < b) :
    (validDescSet G r b).card ≤ 2 * (Fintype.card G.NT) ^ 3 * (2 * r * b + 1) ^ 3 ∧
    (∀ τ ∈ validDescSet G r b, (badBlocks τ).card ≤ 3) ∧
    (∀ w : BlockInput r b,
      encodeWord r b hb w ∈ G.language ↔ ∃ τ ∈ validDescSet G r b, w ∈ descEvent G r b hb τ) ∧
    (∀ τ ∈ validDescSet G r b, ∀ j : Fin r, j ∉ badBlocks τ →
      IsSliceRect (descEvent G r b hb τ) j) := by
  refine ⟨card_validDescSet_le G r b, fun τ _ => card_badBlocks_le_three τ, ?_, ?_⟩
  · -- Part (1): exact decomposition
    intro w
    constructor
    · intro hw
      have hWlen : (encodeWord r b hb w).length = 2 * r * b + 1 := encodeWord_length r b hb w
      have h2rb : 2 * r * b = r * b + r * b := by ring
      have hp0 : pBlock r b 0 = 1 := by
        have hrb : 0 ≠ r * b := by have := Nat.mul_pos hr hb; omega
        simp [pBlock, hrb]
      have hqn : qBlock r b (2 * r * b) = r := by
        have hne : 2 * r * b ≠ r * b := by have := Nat.mul_pos hr hb; omega
        simp only [qBlock, hne, ↓reduceIte]
        have hsub : 2 * r * b - (r * b + 1) = (r - 1) * b + (b - 1) := by
          have : r * b = (r - 1) * b + b := by
            cases r with | zero => omega | succ r' => simp [Nat.succ_mul]
          omega
        rw [hsub, mul_comm (r - 1) b, Nat.mul_add_div hb, Nat.div_eq_of_lt (by omega : b - 1 < b)]
        omega
      obtain ⟨τ, hτ, hmem⟩ := cnf_extract_separator hr hb w (pre := []) (suf := [])
        (by simp) (CNFContext.refl G.initial) hw (by simp)
        (by simp [hWlen]; omega) (by simp [hWlen, hp0, hqn, hr])
      exact ⟨τ, hτ, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hmem⟩⟩
    · rintro ⟨τ, hτ, hmem⟩
      have hv := (Finset.mem_filter.mp hτ).2
      have hm := (Finset.mem_filter.mp hmem).2
      rcases τ with ⟨side, a, c, e, A, B₁, B₂⟩
      rcases hv with ⟨hrule, hbounds⟩
      cases side with
      | L =>
        rcases hbounds with ⟨hac, hcd, hde, _, _⟩
        dsimp only [descMem] at hm
        rcases hm with ⟨h1, h2, h3⟩
        have hmid := CNFDerives.bin hrule h1 h2
        rw [list_extract_append_extract _ (by omega) (by omega)] at hmid
        have hfull := h3.plug hmid
        rw [list_take_extract_drop _ (by omega)] at hfull
        exact hfull
      | R =>
        rcases hbounds with ⟨had, hdc, hce, _, _⟩
        dsimp only [descMem] at hm
        rcases hm with ⟨h1, h2, h3⟩
        have hmid := CNFDerives.bin hrule h1 h2
        rw [list_extract_append_extract _ (by omega) (by omega)] at hmid
        have hfull := h3.plug hmid
        rw [list_take_extract_drop _ (by omega)] at hfull
        exact hfull
  · -- Part (2): slice rectangle property
    intro τ hτ j hj z
    have hv := (Finset.mem_filter.mp hτ).2
    simp only [descEvent, Finset.mem_filter, Finset.mem_univ, true_and, descMem]
    rcases τ with ⟨side, a, c, e, A, B₁, B₂⟩
    rcases hv with ⟨_, hbounds⟩
    -- Helper: extract predicate independence from subword invariance
    have indep_of_eq_x : ∀ (f : (Fin b → Bool) → (Fin b → Bool) → Prop),
        (∀ x₁ x₂ y, f x₁ y ↔ f x₂ y) →
        (∀ x y₁ y₂, f x y₁ ↔ f x y₂) ∨ (∀ x₁ x₂ y, f x₁ y ↔ f x₂ y) := fun _ h => Or.inr h
    have indep_of_eq_y : ∀ (f : (Fin b → Bool) → (Fin b → Bool) → Prop),
        (∀ x y₁ y₂, f x y₁ ↔ f x y₂) →
        (∀ x y₁ y₂, f x y₁ ↔ f x y₂) ∨ (∀ x₁ x₂ y, f x₁ y ↔ f x₂ y) := fun _ h => Or.inl h
    cases side with
    | L =>
      rcases hbounds with ⟨hac, hcd, hde, hpa_qe, hqe_pc⟩
      simp only [badBlocks, Finset.mem_filter, Finset.mem_univ, true_and, not_or] at hj
      rcases hj with ⟨hj_pa, hj_pc, hj_qe⟩
      -- Show `I_j` and `J_j` land in distinct regions among `[a, c)`, `[c, e+1)`, `[0,a) ∪ [e+1,n)`
      have hleft_indep :
          (∀ x y₁ y₂, CNFDerives G B₁ ((encodeWord r b hb (combineBlock j x y₁ z)).extract a.val c.val) ↔
                      CNFDerives G B₁ ((encodeWord r b hb (combineBlock j x y₂ z)).extract a.val c.val)) := by
        intro x y₁ y₂
        rw [encodeWord_extract_indep_y hb j x y₁ y₂ z (Or.inl (by omega))]
      -- `J_j` never overlaps `[a, c)` because `c ≤ r * b`!
      -- Now for `[c, e+1)` and `Out = [0, a) ∪ [e+1, n)`:
      have hright_indep :
          (∀ x y₁ y₂, CNFDerives G B₂ ((encodeWord r b hb (combineBlock j x y₁ z)).extract c.val (e.val + 1)) ↔
                      CNFDerives G B₂ ((encodeWord r b hb (combineBlock j x y₂ z)).extract c.val (e.val + 1))) ∨
          (∀ x₁ x₂ y, CNFDerives G B₂ ((encodeWord r b hb (combineBlock j x₁ y z)).extract c.val (e.val + 1)) ↔
                      CNFDerives G B₂ ((encodeWord r b hb (combineBlock j x₂ y z)).extract c.val (e.val + 1))) := by
        by_cases hj_lt_pc : j.val + 1 < pBlock r b c.val
        · -- `I_j` is before `c`: `(j+1)*b ≤ c`, so `[c, e+1)` is independent of `x`!
          right; intro x₁ x₂ y
          have hdisj := lt_of_succ_lt_pBlock hb hcd j.isLt hj_lt_pc
          rw [encodeWord_extract_indep_x hb j x₁ x₂ y z (Or.inr hdisj)]
        · -- `j + 1 > p(c) > q(e)`: so `e < rb + 1 + j*b`, hence `[c, e+1)` is independent of `y`!
          left; intro x y₁ y₂
          have hqe_lt : qBlock r b e.val < j.val + 1 := by omega
          have hdisj := le_of_qBlock_lt_succ hb (by omega) hqe_lt
          rw [encodeWord_extract_indep_y hb j x y₁ y₂ z (Or.inl (by omega))]
      have hout_indep :
          (∀ x y₁ y₂, CNFContext G G.initial A ((encodeWord r b hb (combineBlock j x y₁ z)).take a.val)
                        ((encodeWord r b hb (combineBlock j x y₁ z)).drop (e.val + 1)) ↔
                      CNFContext G G.initial A ((encodeWord r b hb (combineBlock j x y₂ z)).take a.val)
                        ((encodeWord r b hb (combineBlock j x y₂ z)).drop (e.val + 1))) ∨
          (∀ x₁ x₂ y, CNFContext G G.initial A ((encodeWord r b hb (combineBlock j x₁ y z)).take a.val)
                        ((encodeWord r b hb (combineBlock j x₁ y z)).drop (e.val + 1)) ↔
                      CNFContext G G.initial A ((encodeWord r b hb (combineBlock j x₂ y z)).take a.val)
                        ((encodeWord r b hb (combineBlock j x₂ y z)).drop (e.val + 1))) := by
        by_cases hj_lt_pa : j.val + 1 < pBlock r b a.val
        · -- `j + 1 < p(a) ≤ q(e)`: `J_j ⊆ [c, e]`, so `Out` is independent of `y`!
          left; intro x y₁ y₂
          have hqe_gt : j.val + 1 < qBlock r b e.val := by omega
          have hye := lt_of_succ_lt_qBlock hb (by omega) hqe_gt
          rw [encodeWord_take_indep_y hb j x y₁ y₂ z (by omega),
              encodeWord_drop_indep_y hb j x y₁ y₂ z (by omega)]
        · -- `p(a) < j + 1`: `a < j * b` and `(j+1)*b ≤ rb < e+1`, so `Out` is independent of `x`!
          right; intro x₁ x₂ y
          have hpa_lt : pBlock r b a.val < j.val + 1 := by omega
          have hax := lt_of_pBlock_lt_succ hb (by omega) j.isLt hpa_lt
          have hxe : (j.val + 1) * b ≤ e.val + 1 := by
            have : (j.val + 1) * b ≤ r * b := Nat.mul_le_mul_right b j.isLt
            omega
          rw [encodeWord_take_indep_x hb j x₁ x₂ y z (by omega),
              encodeWord_drop_indep_x hb j x₁ x₂ y z hxe]
      exact rect_of_three_indep _ _ _ (Or.inl hleft_indep) hright_indep hout_indep
    | R =>
      rcases hbounds with ⟨had, hdc, hce, hqc_pa, hpa_qe⟩
      simp only [badBlocks, Finset.mem_filter, Finset.mem_univ, true_and, not_or] at hj
      rcases hj with ⟨hj_qc, hj_pa, hj_qe⟩
      -- `[c+1, e+1)` never overlaps `I_j` because `(j+1)*b ≤ r*b ≤ c < c+1`!
      have hright_indep :
          (∀ x₁ x₂ y, CNFDerives G B₂ ((encodeWord r b hb (combineBlock j x₁ y z)).extract (c.val + 1) (e.val + 1)) ↔
                      CNFDerives G B₂ ((encodeWord r b hb (combineBlock j x₂ y z)).extract (c.val + 1) (e.val + 1))) := by
        intro x₁ x₂ y
        have hdisj : (j.val + 1) * b ≤ c.val + 1 := by
          have : (j.val + 1) * b ≤ r * b := Nat.mul_le_mul_right b j.isLt
          omega
        rw [encodeWord_extract_indep_x hb j x₁ x₂ y z (Or.inr hdisj)]
      have hleft_indep :
          (∀ x y₁ y₂, CNFDerives G B₁ ((encodeWord r b hb (combineBlock j x y₁ z)).extract a.val (c.val + 1)) ↔
                      CNFDerives G B₁ ((encodeWord r b hb (combineBlock j x y₂ z)).extract a.val (c.val + 1))) ∨
          (∀ x₁ x₂ y, CNFDerives G B₁ ((encodeWord r b hb (combineBlock j x₁ y z)).extract a.val (c.val + 1)) ↔
                      CNFDerives G B₁ ((encodeWord r b hb (combineBlock j x₂ y z)).extract a.val (c.val + 1))) := by
        by_cases hj_lt_qc : j.val + 1 < qBlock r b c.val
        · -- `j + 1 < q(c) < p(a)`: `(j+1)*b ≤ a`, so `[a, c+1)` is independent of `x`!
          right; intro x₁ x₂ y
          have hdisj := lt_of_succ_lt_pBlock (r := r) (x := a.val) (j := j.val) hb (by omega) j.isLt (by omega)
          rw [encodeWord_extract_indep_x hb j x₁ x₂ y z (Or.inr hdisj)]
        · -- `q(c) < j + 1`: `c + 1 ≤ r*b + 1 + j*b`, so `[a, c+1)` is independent of `y`!
          left; intro x y₁ y₂
          have hqc_lt : qBlock r b c.val < j.val + 1 := by omega
          have hdisj := le_of_qBlock_lt_succ hb hdc hqc_lt
          rw [encodeWord_extract_indep_y hb j x y₁ y₂ z (Or.inl (by omega))]
      have hout_indep :
          (∀ x y₁ y₂, CNFContext G G.initial A ((encodeWord r b hb (combineBlock j x y₁ z)).take a.val)
                        ((encodeWord r b hb (combineBlock j x y₁ z)).drop (e.val + 1)) ↔
                      CNFContext G G.initial A ((encodeWord r b hb (combineBlock j x y₂ z)).take a.val)
                        ((encodeWord r b hb (combineBlock j x y₂ z)).drop (e.val + 1))) ∨
          (∀ x₁ x₂ y, CNFContext G G.initial A ((encodeWord r b hb (combineBlock j x₁ y z)).take a.val)
                        ((encodeWord r b hb (combineBlock j x₁ y z)).drop (e.val + 1)) ↔
                      CNFContext G G.initial A ((encodeWord r b hb (combineBlock j x₂ y z)).take a.val)
                        ((encodeWord r b hb (combineBlock j x₂ y z)).drop (e.val + 1))) := by
        by_cases hj_lt_pa : j.val + 1 < pBlock r b a.val
        · -- `j + 1 < p(a) ≤ q(e)`: `Out` is independent of `y`!
          left; intro x y₁ y₂
          have hye := lt_of_succ_lt_qBlock (r := r) (y := e.val) (j := j.val) hb (by omega) (by omega)
          rw [encodeWord_take_indep_y hb j x y₁ y₂ z (by omega),
              encodeWord_drop_indep_y hb j x y₁ y₂ z (by omega)]
        · -- `p(a) < j + 1`: `Out` is independent of `x`!
          right; intro x₁ x₂ y
          have hax := lt_of_pBlock_lt_succ (r := r) (x := a.val) (j := j.val) hb (by omega) j.isLt (by omega)
          have hxe : (j.val + 1) * b ≤ e.val + 1 := by
            have : (j.val + 1) * b ≤ r * b := Nat.mul_le_mul_right b j.isLt
            omega
          rw [encodeWord_take_indep_x hb j x₁ x₂ y z (by omega),
              encodeWord_drop_indep_x hb j x₁ x₂ y z hxe]
      exact rect_of_three_indep _ _ _ hleft_indep (Or.inr hright_indep) hout_indep

/-! ### §4.2. Integer Cauchy–Schwarz and Walsh–Hadamard Lindsey's Lemma (Lemma 3) -/

lemma int_cauchy_schwarz {ι : Type*} (s : Finset ι) (a b : ι → ℤ) :
    (∑ i ∈ s, a i * b i) ^ 2 ≤ (∑ i ∈ s, a i ^ 2) * (∑ i ∈ s, b i ^ 2) := by
  have hnn : (0 : ℤ) ≤ ∑ i ∈ s, ∑ j ∈ s, (a i * b j - a j * b i) ^ 2 :=
    Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _
  have hid : (∑ i ∈ s, ∑ j ∈ s, (a i * b j - a j * b i) ^ 2) =
      2 * ((∑ i ∈ s, a i ^ 2) * (∑ j ∈ s, b j ^ 2) - (∑ i ∈ s, a i * b i) ^ 2) := by
    have hexp : ∀ i j, (a i * b j - a j * b i) ^ 2 =
        a i ^ 2 * b j ^ 2 + a j ^ 2 * b i ^ 2 - 2 * (a i * b i) * (a j * b j) := fun i j => by ring
    simp_rw [hexp, Finset.sum_sub_distrib, Finset.sum_add_distrib]
    have h1 : (∑ i ∈ s, ∑ j ∈ s, a i ^ 2 * b j ^ 2) =
        (∑ i ∈ s, a i ^ 2) * (∑ j ∈ s, b j ^ 2) := by
      simp_rw [← Finset.mul_sum, ← Finset.sum_mul]
    have h2 : (∑ i ∈ s, ∑ j ∈ s, a j ^ 2 * b i ^ 2) =
        (∑ i ∈ s, a i ^ 2) * (∑ j ∈ s, b j ^ 2) := by
      rw [Finset.sum_comm]
      simp_rw [← Finset.mul_sum, ← Finset.sum_mul]
    have h3 : (∑ i ∈ s, ∑ j ∈ s, 2 * (a i * b i) * (a j * b j)) =
        2 * (∑ i ∈ s, a i * b i) ^ 2 := by
      have : ∀ i, (∑ j ∈ s, 2 * (a i * b i) * (a j * b j)) =
          2 * (a i * b i) * ∑ j ∈ s, a j * b j := fun i => by rw [Finset.mul_sum]
      simp_rw [this, ← Finset.sum_mul, ← Finset.mul_sum]
      ring
    rw [h1, h2, h3]; ring
  linarith

def chi {b : ℕ} (x y : Fin b → Bool) : ℤ := (-1 : ℤ) ^ innerProd x y

lemma chi_comm {b : ℕ} (x y : Fin b → Bool) : chi x y = chi y x := by
  simp only [chi, innerProd]
  congr 1; refine Finset.sum_congr rfl fun t _ => by simp [Bool.and_comm]

lemma neg_one_pow_eq_of_mod_two {m n : ℕ} (h : m % 2 = n % 2) :
    (-1 : ℤ) ^ m = (-1 : ℤ) ^ n := by
  have hm : m = 2 * (m / 2) + m % 2 := (Nat.div_add_mod m 2).symm
  have hn : n = 2 * (n / 2) + n % 2 := (Nat.div_add_mod n 2).symm
  rw [hm, hn, h, pow_add, pow_add, pow_mul, pow_mul]
  norm_num

lemma chi_mul_left {b : ℕ} (x₁ x₂ y : Fin b → Bool) :
    chi x₁ y * chi x₂ y = chi (fun t => xor (x₁ t) (x₂ t)) y := by
  simp only [chi, ← pow_add]
  apply neg_one_pow_eq_of_mod_two
  simp only [innerProd, ← Finset.sum_add_distrib]
  have hmod : ∀ (S : Finset (Fin b)),
      (∑ t ∈ S, ((if x₁ t && y t then 1 else 0) + (if x₂ t && y t then 1 else 0))) % 2 =
      (∑ t ∈ S, if xor (x₁ t) (x₂ t) && y t then 1 else 0) % 2 := by
    intro S
    induction S using Finset.cons_induction with
    | empty => simp
    | cons t S ht ih =>
      rw [Finset.sum_cons, Finset.sum_cons, Nat.add_mod, ih, ← Nat.add_mod]
      have hpt : ((if x₁ t && y t then 1 else 0) + (if x₂ t && y t then 1 else 0)) % 2 =
          (if xor (x₁ t) (x₂ t) && y t then 1 else 0) % 2 := by
        cases x₁ t <;> cases x₂ t <;> cases y t <;> decide
      rw [Nat.add_mod, hpt, ← Nat.add_mod]
  exact hmod Finset.univ

lemma sum_chi_orthog {b : ℕ} (d : Fin b → Bool) :
    (∑ y : Fin b → Bool, chi d y) = if d = (fun _ => false) then (2 : ℤ) ^ b else 0 := by
  by_cases hd : d = fun _ => false
  · subst hd
    simp only [↓reduceIte, chi, innerProd]
    have h0 : ∀ y : Fin b → Bool, (-1 : ℤ) ^ (∑ t : Fin b, if false && y t then 1 else 0) = 1 :=
      fun y => by simp
    simp_rw [h0]
    simp [Fintype.card_pi]
  · simp only [hd, ↓reduceIte]
    have hex : ∃ t₀ : Fin b, d t₀ = true := by
      by_contra hall
      push Not at hall
      apply hd; funext t; exact Bool.eq_false_iff.mpr (hall t)
    obtain ⟨t₀, ht₀⟩ := hex
    let flip : (Fin b → Bool) → (Fin b → Bool) := fun y => Function.update y t₀ (!y t₀)
    have hflip_inv : ∀ y, flip (flip y) = y := fun y => by
      funext t; by_cases h : t = t₀
      · subst h; simp [flip]
      · simp [flip, h]
    have hchi_flip : ∀ y, chi d (flip y) = -chi d y := fun y => by
      simp only [chi]
      have hdiff : (innerProd d (flip y)) % 2 = (innerProd d y + 1) % 2 := by
        simp only [innerProd]
        rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ t₀),
            ← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ t₀)]
        have hrest : (∑ t ∈ Finset.univ.erase t₀, if d t && flip y t then 1 else 0) =
            ∑ t ∈ Finset.univ.erase t₀, if d t && y t then 1 else 0 := by
          refine Finset.sum_congr rfl fun t ht => ?_
          have hne : t ≠ t₀ := (Finset.mem_erase.mp ht).1
          simp [flip, hne]
        rw [hrest]
        have hpt : (if d t₀ && flip y t₀ then 1 else 0) % 2 =
            ((if d t₀ && y t₀ then 1 else 0) + 1) % 2 := by
          simp only [ht₀, flip, Function.update_self, Bool.true_and]
          cases y t₀ <;> decide
        omega
      rw [neg_one_pow_eq_of_mod_two hdiff, pow_succ]; ring
    set S := ∑ y : Fin b → Bool, chi d y
    have hshift : S = -S := by
      calc S = ∑ y : Fin b → Bool, chi d (flip y) := by
              refine (Finset.sum_bij (fun y _ => flip y) (fun _ _ => Finset.mem_univ _) ?_ ?_ (fun _ _ => rfl)).symm
              · intro y₁ _ y₂ _ h; have := congrArg flip h; simpa [hflip_inv] using this
              · intro y _; exact ⟨flip y, Finset.mem_univ _, hflip_inv y⟩
        _ = ∑ y : Fin b → Bool, -chi d y := Finset.sum_congr rfl fun y _ => hchi_flip y
        _ = -S := by rw [Finset.sum_neg_distrib]
    linarith

/-- **Lemma 3 (Lindsey's Lemma over `ℤ`, `PROOF.md` §3.3):**
For any `b` and subsets `A, B ⊆ {0, 1}^b`,
`(∑_{x ∈ A, y ∈ B} (-1)^{⟨x, y⟩})² ≤ 2^b |A| |B|`. -/
theorem lemma3_lindsey {b : ℕ} (A B : Finset (Fin b → Bool)) :
    (∑ x ∈ A, ∑ y ∈ B, chi x y) ^ 2 ≤ (2 : ℤ) ^ b * (A.card : ℤ) * (B.card : ℤ) := by
  have hcs := int_cauchy_schwarz A (fun _ => (1 : ℤ)) (fun x => ∑ y ∈ B, chi x y)
  simp only [one_mul, one_pow, Finset.sum_const, nsmul_eq_mul, mul_one] at hcs
  have hle_univ : (∑ x ∈ A, (∑ y ∈ B, chi x y) ^ 2) ≤
      ∑ x : Fin b → Bool, (∑ y ∈ B, chi x y) ^ 2 :=
    Finset.sum_le_univ_sum_of_nonneg fun _ => sq_nonneg _
  have huniv_eq : (∑ x : Fin b → Bool, (∑ y ∈ B, chi x y) ^ 2) = (2 : ℤ) ^ b * (B.card : ℤ) := by
    have hsq : ∀ x : Fin b → Bool,
        (∑ y ∈ B, chi x y) ^ 2 = ∑ y₁ ∈ B, ∑ y₂ ∈ B, chi (fun t => xor (y₁ t) (y₂ t)) x := by
      intro x
      rw [sq, Finset.sum_mul]
      refine Finset.sum_congr rfl fun y₁ _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun y₂ _ => ?_
      rw [chi_comm x y₁, chi_comm x y₂, chi_mul_left]
    simp_rw [hsq]
    rw [Finset.sum_comm]
    have hswap : (∑ y₁ ∈ B, ∑ x : Fin b → Bool, ∑ y₂ ∈ B, chi (fun t => xor (y₁ t) (y₂ t)) x) =
        ∑ y₁ ∈ B, ∑ y₂ ∈ B, ∑ x : Fin b → Bool, chi (fun t => xor (y₁ t) (y₂ t)) x :=
      Finset.sum_congr rfl fun _ _ => Finset.sum_comm
    rw [hswap]
    simp_rw [sum_chi_orthog]
    have hxor_eq : ∀ y₁ y₂ : Fin b → Bool, ((fun t => xor (y₁ t) (y₂ t)) = fun _ => false) ↔ y₁ = y₂ := by
      intro y₁ y₂
      constructor
      · intro h; funext t; have := congrFun h t; cases hy1 : y₁ t <;> cases hy2 : y₂ t <;> simp_all
      · rintro rfl; funext t; cases y₁ t <;> rfl
    have hinner : ∀ y₁ ∈ B, (∑ y₂ ∈ B, if (fun t => xor (y₁ t) (y₂ t)) = (fun _ => false) then (2 : ℤ) ^ b else 0) =
        (2 : ℤ) ^ b := by
      intro y₁ hy₁
      rw [Finset.sum_eq_single y₁]
      · simp [(hxor_eq y₁ y₁).mpr rfl]
      · intro y₂ _ hne; simp [(hxor_eq y₁ y₂).not.mpr hne.symm]
      · intro h; exact (h hy₁).elim
    rw [Finset.sum_congr rfl hinner, Finset.sum_const, nsmul_eq_mul, mul_comm]
  calc (∑ x ∈ A, ∑ y ∈ B, chi x y) ^ 2
      ≤ (A.card : ℤ) * ∑ x ∈ A, (∑ y ∈ B, chi x y) ^ 2 := hcs
    _ ≤ (A.card : ℤ) * ∑ x : Fin b → Bool, (∑ y ∈ B, chi x y) ^ 2 :=
        mul_le_mul_of_nonneg_left hle_univ (Nat.cast_nonneg _)
    _ = (A.card : ℤ) * ((2 : ℤ) ^ b * (B.card : ℤ)) := by rw [huniv_eq]
    _ = (2 : ℤ) ^ b * (A.card : ℤ) * (B.card : ℤ) := by ring

/-! ### §4.3. Main Lower Bound (Theorem 2) and Strict Separation Corollary -/

lemma nat_lt_two_pow (m : ℕ) : m < 2 ^ m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [pow_succ]; omega

/-- Pure-integer averaging / pigeonhole over a nonempty finite cover. -/
lemma exists_mem_card_mul_ge {α β : Type*} [DecidableEq α]
    (T : Finset β) (E : β → Finset α) (S : Finset α)
    (hcov : S ⊆ T.biUnion E) (hSne : S.Nonempty) :
    ∃ τ ∈ T, S.card ≤ T.card * (S ∩ E τ).card := by
  have hTne : T.Nonempty := by
    by_contra hempty
    rw [Finset.not_nonempty_iff_eq_empty] at hempty
    subst hempty
    simp only [Finset.biUnion_empty, Finset.subset_empty] at hcov
    exact hSne.ne_empty hcov
  by_contra hall
  push Not at hall
  have hsum_lt : ∑ τ ∈ T, T.card * (S ∩ E τ).card < ∑ _τ ∈ T, S.card := by
    refine Finset.sum_lt_sum_of_nonempty hTne (fun τ hτ => hall τ hτ)
  rw [← Finset.mul_sum, Finset.sum_const, smul_eq_mul] at hsum_lt
  have hsub_union : S ⊆ T.biUnion (fun τ => S ∩ E τ) := by
    intro x hx
    obtain ⟨τ, hτ, hxE⟩ := Finset.mem_biUnion.mp (hcov hx)
    exact Finset.mem_biUnion.mpr ⟨τ, hτ, Finset.mem_inter.mpr ⟨hx, hxE⟩⟩
  have hcard_le : S.card ≤ ∑ τ ∈ T, (S ∩ E τ).card :=
    le_trans (Finset.card_le_card hsub_union) Finset.card_biUnion_le
  have hmul_le : T.card * S.card ≤ T.card * ∑ τ ∈ T, (S ∩ E τ).card :=
    Nat.mul_le_mul_left T.card hcard_le
  omega

/-- **Theorem 2 (General Lower Bound, `PROOF.md` §3.4):**
`L_xor` is not any finite Boolean combination of Mathlib context-free languages over nonempty words. -/
theorem theorem2_L_xor_not_bool_comb_CFL
    (k : ℕ) (Ls : Fin k → Language Sigma3) (B : (Fin k → Bool) → Bool)
    (hcf : ∀ s, (Ls s).IsContextFree)
    (hB : ∀ w : List Sigma3, w ≠ [] → (w ∈ L_xor ↔ B (fun s => decide (w ∈ Ls s)) = true)) :
    False := by
  -- Rule out `k = 0` via `0 $ 0 ∉ L_xor` and `1 $ 1 ∈ L_xor`
  by_cases hk0 : k = 0
  · subst hk0
    have h00 : [.zero, .dollar, .zero] ∉ L_xor := by
      rintro ⟨x, y, hlen, heq, hx1, hxbit, _, hpar⟩
      have htot : 3 = x.length + 1 + y.length := by
        have := congrArg List.length heq; simp at this; omega
      have hx_len : x.length = 1 := by omega
      have hy_len : y.length = 1 := by omega
      rcases x with _ | ⟨a, _ | _⟩ <;> try (simp at hx_len)
      rcases y with _ | ⟨b, _ | _⟩ <;> try (simp at hy_len)
      simp only [List.cons_append, List.nil_append, List.cons.injEq, and_true] at heq
      rcases heq with ⟨rfl, _, rfl⟩
      simp [bitVal] at hpar
    have h11 : [.one, .dollar, .one] ∈ L_xor :=
      ⟨[.one], [.one], rfl, rfl, le_rfl, fun c hc => by simp at hc; subst hc; trivial,
        fun c hc => by simp at hc; subst hc; trivial, by simp [bitVal]⟩
    have h0 := (hB [.zero, .dollar, .zero] (by simp)).not.mp h00
    have h1 := (hB [.one, .dollar, .one] (by simp)).mp h11
    have hfun : (fun s : Fin 0 => decide ([.zero, .dollar, .zero] ∈ Ls s)) =
        (fun s : Fin 0 => decide ([.one, .dollar, .one] ∈ Ls s)) := funext fun s => s.elim0
    rw [hfun] at h0
    exact h0 h1
  have hk_pos : 1 ≤ k := by omega
  -- Convert each `Ls s` to a finite CNF grammar `Gs s` agreeing on nonempty words
  choose Gs hGs using fun s => exists_cnf_of_isContextFree (hcf s)
  -- Set parameters `Vmax, r, C, T, b, n, N, M` (`PROOF.md` §3.4)
  let Vmax : ℕ := max 1 (Finset.univ.sup fun s : Fin k => Fintype.card (Gs s).NT)
  have hVmax_pos : 1 ≤ Vmax := le_max_left ..
  have hVmax_ge : ∀ s : Fin k, Fintype.card (Gs s).NT ≤ Vmax := fun s =>
    le_trans (Finset.le_sup (f := fun s : Fin k => Fintype.card (Gs s).NT) (Finset.mem_univ s)) (le_max_right ..)
  let r : ℕ := 3 * k + 1
  have hr_pos : 1 ≤ r := by omega
  let C : ℕ := 8 * k * Vmax ^ 3 * (6 * k + 3) ^ 3
  let T : ℕ := max (6 * k + 2) (4 * C ^ k)
  let b : ℕ := (6 * k + 2) * T
  have hb_pos : 0 < b := by
    have hT : 1 ≤ T := le_trans (by omega) (le_max_left ..)
    have : 1 ≤ 6 * k + 2 := by omega
    exact Nat.mul_pos this hT
  let n : ℕ := 2 * r * b + 1
  let N : ℕ := Fintype.card (BlockInput r b)
  let M : ℕ := 2 * Vmax ^ 3 * n ^ 3
  have hN_eq : N = 2 ^ (2 * r * b) := card_blockInput r b
  have hN_pos : 0 < N := by rw [hN_eq]; exact Nat.two_pow_pos _
  have hM_pos : 1 ≤ M := by
    have h1 : 1 ≤ Vmax ^ 3 := Nat.one_le_pow 3 Vmax hVmax_pos
    have h2 : 1 ≤ n ^ 3 := Nat.one_le_pow 3 n (by omega)
    dsimp only [M]
    nlinarith
  have h4kM_pos : 1 ≤ 4 * k * M := by nlinarith
  -- Pull back each `Ls s` onto `BlockInput r b`
  let Lset : Fin k → Finset (BlockInput r b) := fun s =>
    Finset.univ.filter fun w => encodeWord r b hb_pos w ∈ Ls s
  have hLset_decomp : ∀ s : Fin k,
      (validDescSet (Gs s) r b).card ≤ M ∧
      (∀ τ ∈ validDescSet (Gs s) r b, (badBlocks τ).card ≤ 3) ∧
      (∀ w : BlockInput r b,
        w ∈ Lset s ↔ ∃ τ ∈ validDescSet (Gs s) r b, w ∈ descEvent (Gs s) r b hb_pos τ) ∧
      (∀ τ ∈ validDescSet (Gs s) r b, ∀ j : Fin r, j ∉ badBlocks τ →
        IsSliceRect (descEvent (Gs s) r b hb_pos τ) j) := by
    intro s
    have hlem := lemma2_parse_tree_separator (Gs s) hr_pos hb_pos
    refine ⟨?_, hlem.2.1, ?_, hlem.2.2.2⟩
    · calc (validDescSet (Gs s) r b).card
          ≤ 2 * (Fintype.card (Gs s).NT) ^ 3 * n ^ 3 := hlem.1
        _ ≤ 2 * Vmax ^ 3 * n ^ 3 := by
            have hpow := Nat.pow_le_pow_left (hVmax_ge s) 3
            exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 2 hpow)
    · intro w
      simp only [Lset, Finset.mem_filter, Finset.mem_univ, true_and]
      rw [hGs s (encodeWord r b hb_pos w) (encodeWord_ne_nil r b hb_pos w)]
      exact hlem.2.2.1 w
  -- **Step 1: `k`-step adaptive greedy elimination loop**
  let OutputProp : Prop :=
    ∃ (S Sstar : Finset (BlockInput r b)) (c0 : ℕ) (jstar : Fin r),
      Sstar ⊆ S ∧
      N ≤ (4 * k * M) ^ k * S.card ∧
      0 < S.card ∧
      3 * S.card ≤ 4 * Sstar.card ∧
      (∀ w ∈ Sstar, blockInnerProd w % 2 = c0 % 2) ∧
      IsSliceRect S jstar
  have hloop : ∀ t ≤ k,
      OutputProp ∨
      ∃ (St : Finset (BlockInput r b)) (Dt : Finset (Fin k)) (Ft : Finset (Fin r)),
        Dt.card = t ∧
        (∀ s ∈ Dt, St ⊆ Lset s) ∧
        3 * (k - t) + 1 ≤ Ft.card ∧
        N ≤ (4 * k * M) ^ t * St.card ∧
        0 < St.card ∧
        (∀ j ∈ Ft, IsSliceRect St j) := by
    intro t
    induction t with
    | zero =>
      intro _
      right
      refine ⟨Finset.univ, ∅, Finset.univ, rfl, by simp, ?_, ?_, ?_, fun j _ => isSliceRect_univ j⟩
      · simp [r]
      · simp [N]
      · simp
    | succ t ih =>
      intro ht_le
      rcases ih (by omega) with hout | ⟨St, Dt, Ft, hDt_card, hSt_sub, hFt_card, hSt_size, hSt_pos, hSt_rect⟩
      · exact Or.inl hout
      · let Ut := Finset.univ \ Dt
        have hUt_card : Ut.card = k - t := by
          rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, Fintype.card_fin, hDt_card]
        by_cases hcase1 : ∀ s ∈ Ut, 4 * k * (St ∩ Lset s).card < St.card
        · -- Case 1 (early termination)
          left
          let Sstar := St \ Ut.biUnion Lset
          have hSstar_sub : Sstar ⊆ St := Finset.sdiff_subset
          have hSstar_card : 3 * St.card ≤ 4 * Sstar.card := by
            have hdiff : St.card ≤ Sstar.card + (St ∩ Ut.biUnion Lset).card := by
              have hu : St ⊆ Sstar ∪ (St ∩ Ut.biUnion Lset) := by
                intro w hw
                by_cases hm : w ∈ Ut.biUnion Lset
                · exact Finset.mem_union_right _ (Finset.mem_inter.mpr ⟨hw, hm⟩)
                · exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨hw, hm⟩)
              exact le_trans (Finset.card_le_card hu) (Finset.card_union_le _ _)
            have hinter_le : (St ∩ Ut.biUnion Lset).card ≤ ∑ s ∈ Ut, (St ∩ Lset s).card := by
              have hsub : St ∩ Ut.biUnion Lset ⊆ Ut.biUnion (fun s => St ∩ Lset s) := by
                intro w hw
                rcases Finset.mem_inter.mp hw with ⟨hwS, hwU⟩
                rcases Finset.mem_biUnion.mp hwU with ⟨s, hs, hwL⟩
                exact Finset.mem_biUnion.mpr ⟨s, hs, Finset.mem_inter.mpr ⟨hwS, hwL⟩⟩
              exact le_trans (Finset.card_le_card hsub) Finset.card_biUnion_le
            have hsum_le : 4 * k * ∑ s ∈ Ut, (St ∩ Lset s).card ≤ Ut.card * St.card := by
              rw [Finset.mul_sum]
              calc ∑ s ∈ Ut, 4 * k * (St ∩ Lset s).card
                  ≤ ∑ _s ∈ Ut, St.card := Finset.sum_le_sum fun s hs => le_of_lt (hcase1 s hs)
                _ = Ut.card * St.card := by simp
            have hUt_le_k : Ut.card ≤ k := by omega
            have hmul_le : 4 * k * (St ∩ Ut.biUnion Lset).card ≤ k * St.card := by
              calc 4 * k * (St ∩ Ut.biUnion Lset).card
                  ≤ 4 * k * ∑ s ∈ Ut, (St ∩ Lset s).card := Nat.mul_le_mul_left _ hinter_le
                _ ≤ Ut.card * St.card := hsum_le
                _ ≤ k * St.card := Nat.mul_le_mul_right _ hUt_le_k
            have h4 : 4 * (St ∩ Ut.biUnion Lset).card ≤ St.card := by
              have : k * (4 * (St ∩ Ut.biUnion Lset).card) ≤ k * St.card := by
                linarith
              exact Nat.le_of_mul_le_mul_left this hk_pos
            omega
          -- On `Sstar`, membership vector `s ↦ decide (w ∈ Ls s)` is constant = `s ↦ decide (s ∈ Dt)`
          let c0 : ℕ := if B (fun s => decide (s ∈ Dt)) = true then 1 else 0
          have hconst : ∀ w ∈ Sstar, blockInnerProd w % 2 = c0 % 2 := by
            intro w hw
            rcases Finset.mem_sdiff.mp hw with ⟨hwSt, hwNotU⟩
            have hvec : (fun s : Fin k => decide (encodeWord r b hb_pos w ∈ Ls s)) =
                (fun s : Fin k => decide (s ∈ Dt)) := by
              funext s
              by_cases hs : s ∈ Dt
              · have hwL : encodeWord r b hb_pos w ∈ Ls s :=
                  (Finset.mem_filter.mp (hSt_sub s hs hwSt)).2
                simp [hs, hwL]
              · have hsU : s ∈ Ut := Finset.mem_sdiff.mpr ⟨Finset.mem_univ _, hs⟩
                have hwNotL : encodeWord r b hb_pos w ∉ Ls s := fun h =>
                  hwNotU (Finset.mem_biUnion.mpr ⟨s, hsU, Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩⟩)
                simp [hs, hwNotL]
            have hiff : blockInnerProd w % 2 = 1 ↔ B (fun s => decide (s ∈ Dt)) = true := by
              rw [← encodeWord_mem_L_xor_iff hr_pos hb_pos w,
                  hB (encodeWord r b hb_pos w) (encodeWord_ne_nil r b hb_pos w), hvec]
            by_cases hBv : B (fun s => decide (s ∈ Dt)) = true
            · simp only [c0, if_pos hBv]; exact hiff.mpr hBv
            · simp only [c0, if_neg hBv]
              have hne1 : blockInnerProd w % 2 ≠ 1 := fun h => hBv (hiff.mp h)
              omega
          have hFne : Ft.Nonempty := Finset.card_pos.mp (by omega)
          obtain ⟨jstar, hjstar⟩ := hFne
          have hpow_mono : (4 * k * M) ^ t ≤ (4 * k * M) ^ k :=
            Nat.pow_le_pow_right h4kM_pos (by omega)
          have hS_bound : N ≤ (4 * k * M) ^ k * St.card :=
            le_trans hSt_size (Nat.mul_le_mul_right _ hpow_mono)
          exact ⟨St, Sstar, c0, jstar, hSstar_sub, hS_bound, hSt_pos, hSstar_card, hconst,
            hSt_rect jstar hjstar⟩
        · -- Case 2 (refinement)
          right
          push Not at hcase1
          obtain ⟨sstar, hsstar_U, hsstar_card⟩ := hcase1
          have hsstar_notD : sstar ∉ Dt := (Finset.mem_sdiff.mp hsstar_U).2
          have hS_inter_pos : 0 < (St ∩ Lset sstar).card := by
            by_contra h0
            have hz : (St ∩ Lset sstar).card = 0 := by omega
            rw [hz] at hsstar_card; omega
          have hcov : St ∩ Lset sstar ⊆
              (validDescSet (Gs sstar) r b).biUnion (descEvent (Gs sstar) r b hb_pos) := by
            intro w hw
            have hwL := (Finset.mem_inter.mp hw).2
            obtain ⟨τ, hτ, hwE⟩ := (hLset_decomp sstar).2.2.1 w |>.mp hwL
            exact Finset.mem_biUnion.mpr ⟨τ, hτ, hwE⟩
          obtain ⟨τstar, hτstar, hτcard⟩ :=
            exists_mem_card_mul_ge (validDescSet (Gs sstar) r b)
              (descEvent (Gs sstar) r b hb_pos) (St ∩ Lset sstar)
              hcov (Finset.card_pos.mp hS_inter_pos)
          have hEsubL : descEvent (Gs sstar) r b hb_pos τstar ⊆ Lset sstar := by
            intro w hw
            exact ((hLset_decomp sstar).2.2.1 w).mpr ⟨τstar, hτstar, hw⟩
          have hinter_eq : (St ∩ Lset sstar) ∩ descEvent (Gs sstar) r b hb_pos τstar =
              St ∩ descEvent (Gs sstar) r b hb_pos τstar := by
            ext w; simp only [Finset.mem_inter]
            exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h => ⟨⟨h.1, hEsubL h.2⟩, h.2⟩⟩
          rw [hinter_eq] at hτcard
          let St1 := St ∩ descEvent (Gs sstar) r b hb_pos τstar
          let Dt1 := insert sstar Dt
          let Ft1 := Ft \ badBlocks τstar
          have hTcard_le : (validDescSet (Gs sstar) r b).card ≤ M := (hLset_decomp sstar).1
          have hstep_card : St.card ≤ 4 * k * M * St1.card := by
            calc St.card
                ≤ 4 * k * (St ∩ Lset sstar).card := hsstar_card
              _ ≤ 4 * k * ((validDescSet (Gs sstar) r b).card * St1.card) :=
                  Nat.mul_le_mul_left _ hτcard
              _ ≤ 4 * k * (M * St1.card) :=
                  Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hTcard_le)
              _ = 4 * k * M * St1.card := by ring
          have hSt1_size : N ≤ (4 * k * M) ^ (t + 1) * St1.card := by
            calc N ≤ (4 * k * M) ^ t * St.card := hSt_size
              _ ≤ (4 * k * M) ^ t * (4 * k * M * St1.card) :=
                  Nat.mul_le_mul_left _ hstep_card
              _ = (4 * k * M) ^ (t + 1) * St1.card := by rw [pow_succ]; ring
          have hSt1_pos : 0 < St1.card := by
            by_contra h0
            have hz : St1.card = 0 := by omega
            rw [hz, mul_zero] at hSt1_size; omega
          have hFt1_card : 3 * (k - (t + 1)) + 1 ≤ Ft1.card := by
            have hbad := (hLset_decomp sstar).2.1 τstar hτstar
            have hsdiff := Finset.le_card_sdiff (badBlocks τstar) Ft
            dsimp only [Ft1]
            omega
          refine ⟨St1, Dt1, Ft1, ?_, ?_, hFt1_card, hSt1_size, hSt1_pos, ?_⟩
          · rw [Finset.card_insert_of_notMem hsstar_notD, hDt_card]
          · intro s hs
            rcases Finset.mem_insert.mp hs with rfl | hsD
            · exact Finset.inter_subset_right.trans hEsubL
            · exact Finset.inter_subset_left.trans (hSt_sub s hsD)
          · intro j hj
            rcases Finset.mem_sdiff.mp hj with ⟨hjF, hjNotB⟩
            exact isSliceRect_inter (hSt_rect j hjF)
              ((hLset_decomp sstar).2.2.2 τstar hτstar j hjNotB)
  -- Extract `(S, Sstar, c0, jstar)` from `hloop k le_rfl`
  have hout : OutputProp := by
    rcases hloop k le_rfl with hout | ⟨Sk, Dk, Fk, hDk_card, hSk_sub, hFk_card, hSk_size, hSk_pos, hSk_rect⟩
    · exact hout
    · have hDk_univ : Dk = Finset.univ :=
        Finset.eq_univ_of_card Dk (by rw [hDk_card, Fintype.card_fin])
      let c0 : ℕ := if B (fun _ => true) = true then 1 else 0
      have hconst : ∀ w ∈ Sk, blockInnerProd w % 2 = c0 % 2 := by
        intro w hw
        have hvec : (fun s : Fin k => decide (encodeWord r b hb_pos w ∈ Ls s)) = fun _ => true := by
          funext s
          have hsD : s ∈ Dk := hDk_univ ▸ Finset.mem_univ s
          have hwL := (Finset.mem_filter.mp (hSk_sub s hsD hw)).2
          simp [hwL]
        have hiff : blockInnerProd w % 2 = 1 ↔ B (fun _ => true) = true := by
          rw [← encodeWord_mem_L_xor_iff hr_pos hb_pos w,
              hB (encodeWord r b hb_pos w) (encodeWord_ne_nil r b hb_pos w), hvec]
        by_cases hBv : B (fun _ => true) = true
        · simp only [c0, if_pos hBv]; exact hiff.mpr hBv
        · simp only [c0, if_neg hBv]
          have hne1 : blockInnerProd w % 2 ≠ 1 := fun h => hBv (hiff.mp h)
          omega
      obtain ⟨jstar, hjstar⟩ := Finset.card_pos.mp (by omega : 0 < Fk.card)
      exact ⟨Sk, Sk, c0, jstar, Finset.Subset.refl _, hSk_size, hSk_pos, by omega, hconst,
        hSk_rect jstar hjstar⟩
  rcases hout with ⟨S, Sstar, c0, jstar, hSstar_sub, hS_bound, hS_pos, hSstar_card, hconst, hS_rect⟩
  -- **Step 2: Correlation lower bound vs. Lindsey–Cauchy–Schwarz upper bound (pure `ℤ`)**
  let f : BlockInput r b → ℤ := fun w => (-1 : ℤ) ^ (c0 + blockInnerProd w)
  have hcorr_lb : (S.card : ℤ) ≤ 2 * ∑ w ∈ S, f w := by
    have hsplit : ∑ w ∈ S, f w = (∑ w ∈ Sstar, f w) + ∑ w ∈ S \ Sstar, f w := by
      rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset hSstar_sub]
    have h1 : ∑ w ∈ Sstar, f w = (Sstar.card : ℤ) := by
      have hpt : ∀ w ∈ Sstar, f w = 1 := fun w hw => by
        simp only [f]
        have hmod : (c0 + blockInnerProd w) % 2 = 0 := by
          have := hconst w hw; omega
        rw [neg_one_pow_eq_of_mod_two (n := 0) hmod]; rfl
      rw [Finset.sum_congr rfl hpt, Finset.sum_const, nsmul_eq_mul, mul_one]
    have h2 : -((S \ Sstar).card : ℤ) ≤ ∑ w ∈ S \ Sstar, f w := by
      calc -((S \ Sstar).card : ℤ)
          = ∑ _w ∈ S \ Sstar, (-1 : ℤ) := by simp
        _ ≤ ∑ w ∈ S \ Sstar, f w := Finset.sum_le_sum fun w _ => by
            simp only [f]
            have hmod : (c0 + blockInnerProd w) % 2 = 0 ∨ (c0 + blockInnerProd w) % 2 = 1 := by omega
            rcases hmod with hm | hm
            · rw [neg_one_pow_eq_of_mod_two (n := 0) hm]; norm_num
            · rw [neg_one_pow_eq_of_mod_two (n := 1) hm]; norm_num
    have hdiff_card : ((S \ Sstar).card : ℤ) = (S.card : ℤ) - (Sstar.card : ℤ) := by
      rw [Finset.card_sdiff, Finset.inter_eq_left.mpr hSstar_sub, Nat.cast_sub (Finset.card_le_card hSstar_sub)]
    have h34 : (3 : ℤ) * (S.card : ℤ) ≤ 4 * (Sstar.card : ℤ) := by exact_mod_cast hSstar_card
    linarith
  -- Choose rectangles `A z × B z` for every `z : RestInput r b jstar`
  choose Az Bz hABz using hS_rect
  -- Express `∑ w ∈ S, f w` grouped by `z : RestInput r b jstar`
  let σ : RestInput r b jstar → ℤ := fun z =>
    (-1 : ℤ) ^ (c0 + ∑ ℓ : {ℓ : Fin r // ℓ ≠ jstar}, innerProd (z.1 ℓ) (z.2 ℓ))
  have hf_factor : ∀ (z : RestInput r b jstar) (x y : Fin b → Bool),
      f (combineBlock jstar x y z) = σ z * chi x y := by
    intro z x y
    simp only [f, σ, chi, ← pow_add]
    congr 1
    simp only [blockInnerProd, combineBlock]
    rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ jstar)]
    have hrest : (∑ ℓ ∈ Finset.univ.erase jstar,
        innerProd (if h : ℓ = jstar then x else z.1 ⟨ℓ, h⟩)
                  (if h : ℓ = jstar then y else z.2 ⟨ℓ, h⟩)) =
        ∑ ℓ : {ℓ : Fin r // ℓ ≠ jstar}, innerProd (z.1 ℓ) (z.2 ℓ) := by
      symm
      refine Finset.sum_bij (fun ℓ _ => ℓ.val) ?_ ?_ ?_ ?_
      · intro ℓ _; exact Finset.mem_erase.mpr ⟨ℓ.property, Finset.mem_univ _⟩
      · intro ℓ₁ _ ℓ₂ _ h; exact Subtype.ext h
      · intro ℓ hℓ
        have hne := (Finset.mem_erase.mp hℓ).1
        exact ⟨⟨ℓ, hne⟩, Finset.mem_univ _, rfl⟩
      · intro ℓ _; simp [ℓ.property]
    simp only [↓reduceDIte, hrest]
    ring
  have hsum_group : (∑ w ∈ S, f w) =
      ∑ z : RestInput r b jstar, σ z * (∑ x ∈ Az z, ∑ y ∈ Bz z, chi x y) := by
    have h1 : (∑ w ∈ S, f w) = ∑ w : BlockInput r b, if w ∈ S then f w else 0 := by
      rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.univ_inter]
    rw [h1]
    rw [← Equiv.sum_comp (splitBlockEquiv r b jstar).symm]
    rw [Fintype.sum_prod_type_right]
    refine Finset.sum_congr rfl fun z _ => ?_
    rw [Fintype.sum_prod_type]
    have hpt : ∀ x : Fin b → Bool,
        (∑ y : Fin b → Bool,
          if (splitBlockEquiv r b jstar).symm ((x, y), z) ∈ S then
            f ((splitBlockEquiv r b jstar).symm ((x, y), z)) else 0) =
        if x ∈ Az z then ∑ y ∈ Bz z, σ z * chi x y else 0 := by
      intro x
      by_cases hx : x ∈ Az z
      · simp only [hx, ↓reduceIte]
        have hinner : ∀ y : Fin b → Bool,
            (if (splitBlockEquiv r b jstar).symm ((x, y), z) ∈ S then
              f ((splitBlockEquiv r b jstar).symm ((x, y), z)) else 0) =
            if y ∈ Bz z then σ z * chi x y else 0 := by
          intro y
          change (if combineBlock jstar x y z ∈ S then f (combineBlock jstar x y z) else 0) = _
          by_cases hy : y ∈ Bz z <;> simp [hABz z x y, hf_factor z x y, hx, hy]
        simp_rw [hinner]
        rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.univ_inter]
      · simp only [hx, ↓reduceIte]
        refine Finset.sum_eq_zero fun y _ => ?_
        change (if combineBlock jstar x y z ∈ S then f (combineBlock jstar x y z) else 0) = 0
        simp [hABz z x y, hx]
    simp_rw [hpt]
    rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.univ_inter]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun x _ => by rw [Finset.mul_sum]
  have hcard_group : (S.card : ℤ) =
      ∑ z : RestInput r b jstar, ((Az z).card : ℤ) * ((Bz z).card : ℤ) := by
    have h1 : (S.card : ℤ) = ∑ w : BlockInput r b, if w ∈ S then (1 : ℤ) else 0 := by
      rw [← Finset.sum_filter]; simp
    rw [h1, ← Equiv.sum_comp (splitBlockEquiv r b jstar).symm, Fintype.sum_prod_type_right]
    refine Finset.sum_congr rfl fun z _ => ?_
    rw [Fintype.sum_prod_type]
    have hpt : ∀ x : Fin b → Bool,
        (∑ y : Fin b → Bool,
          if (splitBlockEquiv r b jstar).symm ((x, y), z) ∈ S then (1 : ℤ) else 0) =
        if x ∈ Az z then ((Bz z).card : ℤ) else 0 := by
      intro x
      by_cases hx : x ∈ Az z
      · simp only [hx, ↓reduceIte]
        have hinner : ∀ y : Fin b → Bool,
            (if (splitBlockEquiv r b jstar).symm ((x, y), z) ∈ S then (1 : ℤ) else 0) =
            if y ∈ Bz z then (1 : ℤ) else 0 := by
          intro y
          change (if combineBlock jstar x y z ∈ S then (1 : ℤ) else 0) = _
          by_cases hy : y ∈ Bz z <;> simp [hABz z x y, hx, hy]
        simp_rw [hinner]
        rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.univ_inter]
        simp
      · simp only [hx, ↓reduceIte]
        refine Finset.sum_eq_zero fun y _ => ?_
        change (if combineBlock jstar x y z ∈ S then (1 : ℤ) else 0) = 0
        simp [hABz z x y, hx]
    simp_rw [hpt]
    rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.univ_inter]
    simp
  -- Square correlation bound, apply Cauchy–Schwarz across `Z`, then Lindsey on each `Az z × Bz z`
  have hsq_chain : (S.card : ℤ) ^ 2 ≤
      4 * (Fintype.card (RestInput r b jstar) : ℤ) * (2 : ℤ) ^ b * (S.card : ℤ) := by
    have hsq1 : (S.card : ℤ) ^ 2 ≤ 4 * (∑ w ∈ S, f w) ^ 2 := by
      have h0 : (0 : ℤ) ≤ (S.card : ℤ) := Nat.cast_nonneg _
      nlinarith
    have hcsZ := int_cauchy_schwarz (Finset.univ : Finset (RestInput r b jstar))
      σ (fun z => ∑ x ∈ Az z, ∑ y ∈ Bz z, chi x y)
    have hσsq : ∀ z : RestInput r b jstar, σ z ^ 2 = 1 := fun z => by
      dsimp only [σ]
      rw [← pow_mul, mul_comm _ 2, pow_mul]
      norm_num
    simp_rw [hσsq] at hcsZ
    simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one] at hcsZ
    have hlindsey_sum :
        (∑ z : RestInput r b jstar, (∑ x ∈ Az z, ∑ y ∈ Bz z, chi x y) ^ 2) ≤
        (2 : ℤ) ^ b * (S.card : ℤ) := by
      rw [hcard_group, Finset.mul_sum]
      refine Finset.sum_le_sum fun z _ => ?_
      have hl := lemma3_lindsey (Az z) (Bz z)
      linarith
    have hZnn : (0 : ℤ) ≤ (Fintype.card (RestInput r b jstar) : ℤ) := Nat.cast_nonneg _
    rw [hsum_group] at hsq1
    calc (S.card : ℤ) ^ 2
        ≤ 4 * (∑ z : RestInput r b jstar, σ z * ∑ x ∈ Az z, ∑ y ∈ Bz z, chi x y) ^ 2 := hsq1
      _ ≤ 4 * ((Fintype.card (RestInput r b jstar) : ℤ) *
            ∑ z : RestInput r b jstar, (∑ x ∈ Az z, ∑ y ∈ Bz z, chi x y) ^ 2) :=
          mul_le_mul_of_nonneg_left hcsZ (by norm_num)
      _ ≤ 4 * ((Fintype.card (RestInput r b jstar) : ℤ) * ((2 : ℤ) ^ b * (S.card : ℤ))) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hlindsey_sum hZnn) (by norm_num)
      _ = 4 * (Fintype.card (RestInput r b jstar) : ℤ) * (2 : ℤ) ^ b * (S.card : ℤ) := by ring
  have hS_le_Z : S.card ≤ 4 * Fintype.card (RestInput r b jstar) * 2 ^ b := by
    have hZ_int : (S.card : ℤ) ≤ 4 * (Fintype.card (RestInput r b jstar) : ℤ) * (2 : ℤ) ^ b := by
      have hSp : (0 : ℤ) < (S.card : ℤ) := by exact_mod_cast hS_pos
      nlinarith
    exact_mod_cast hZ_int
  -- Derive `2^b ≤ 4 * (4 * k * M)^k` in pure `ℕ`
  have hZ_card : Fintype.card (RestInput r b jstar) = 2 ^ (2 * (r - 1) * b) :=
    card_restInput hr_pos jstar
  have hN_factor : N = 2 ^ (2 * b) * Fintype.card (RestInput r b jstar) := by
    rw [hN_eq, hZ_card, ← pow_add]
    congr 1
    have : 2 * b + 2 * (r - 1) * b = 2 * ((r - 1) + 1) * b := by ring
    rw [this, Nat.sub_add_cancel hr_pos]
  have h2b_le : 2 ^ b ≤ 4 * (4 * k * M) ^ k := by
    have hmul : 2 ^ b * (2 ^ b * Fintype.card (RestInput r b jstar)) ≤
        4 * (4 * k * M) ^ k * (2 ^ b * Fintype.card (RestInput r b jstar)) := by
      calc 2 ^ b * (2 ^ b * Fintype.card (RestInput r b jstar))
          = 2 ^ (2 * b) * Fintype.card (RestInput r b jstar) := by
              rw [← mul_assoc, ← pow_add, two_mul]
        _ = N := hN_factor.symm
        _ ≤ (4 * k * M) ^ k * S.card := hS_bound
        _ ≤ (4 * k * M) ^ k * (4 * Fintype.card (RestInput r b jstar) * 2 ^ b) :=
            Nat.mul_le_mul_left _ hS_le_Z
        _ = 4 * (4 * k * M) ^ k * (2 ^ b * Fintype.card (RestInput r b jstar)) := by ring
    have hpos : 0 < 2 ^ b * Fintype.card (RestInput r b jstar) := by
      rw [hZ_card]; exact Nat.mul_pos (Nat.two_pow_pos _) (Nat.two_pow_pos _)
    exact Nat.le_of_mul_le_mul_right hmul hpos
  -- **Step 3: Pure-integer arithmetic contradiction `4 * (4 * k * M)^k < 2^b`**
  have hn_le : n ≤ (6 * k + 3) * b := by
    have : n = (6 * k + 2) * b + 1 := by dsimp only [n, r]; ring
    nlinarith
  have h4kM_le : 4 * k * M ≤ C * b ^ 3 := by
    have h1 : n ^ 3 ≤ ((6 * k + 3) * b) ^ 3 := Nat.pow_le_pow_left hn_le 3
    calc 4 * k * M
        = 8 * k * Vmax ^ 3 * n ^ 3 := by dsimp only [M]; ring
      _ ≤ 8 * k * Vmax ^ 3 * ((6 * k + 3) * b) ^ 3 := Nat.mul_le_mul_left _ h1
      _ = C * b ^ 3 := by dsimp only [C]; rw [mul_pow]; ring
  have hRHS_le : 4 * (4 * k * M) ^ k ≤ (4 * C ^ k) * b ^ (3 * k) := by
    calc 4 * (4 * k * M) ^ k
        ≤ 4 * (C * b ^ 3) ^ k := Nat.mul_le_mul_left 4 (Nat.pow_le_pow_left h4kM_le k)
      _ = (4 * C ^ k) * b ^ (3 * k) := by rw [mul_pow, ← pow_mul]; ring
  have hT_lt_2T : T < 2 ^ T := nat_lt_two_pow T
  have h6k2_lt_2T : 6 * k + 2 < 2 ^ T := lt_of_le_of_lt (le_max_left _ _) hT_lt_2T
  have hb_lt_2_2T : b < 2 ^ (2 * T) := by
    calc b = (6 * k + 2) * T := rfl
      _ < 2 ^ T * 2 ^ T := Nat.mul_lt_mul_of_lt_of_lt h6k2_lt_2T hT_lt_2T
      _ = 2 ^ (2 * T) := by rw [← pow_add, two_mul]
  have h4Ck_lt_2_2T : 4 * C ^ k < 2 ^ (2 * T) := by
    have h1 : 4 * C ^ k ≤ T := le_max_right _ _
    have h2 : 2 ^ T ≤ 2 ^ (2 * T) := Nat.pow_le_pow_right (by omega) (by omega)
    exact lt_of_le_of_lt h1 (lt_of_lt_of_le hT_lt_2T h2)
  have h2b_gt : (4 * C ^ k) * b ^ (3 * k) < 2 ^ b := by
    have hb_split : b = 2 * T + 3 * k * (2 * T) := by dsimp only [b]; ring
    have hpow_lt : b ^ (3 * k) < (2 ^ (2 * T)) ^ (3 * k) :=
      Nat.pow_lt_pow_left hb_lt_2_2T (by omega)
    calc (4 * C ^ k) * b ^ (3 * k)
        < 2 ^ (2 * T) * (2 ^ (2 * T)) ^ (3 * k) :=
          Nat.mul_lt_mul_of_lt_of_lt h4Ck_lt_2_2T hpow_lt
      _ = 2 ^ (2 * T + 2 * T * (3 * k)) := by rw [← pow_mul, ← pow_add]
      _ = 2 ^ b := by congr 1; rw [hb_split]; ring
  omega

/-- **Theorem 2 (`BC(CFL)` Lower Bound, `PROOF.md` §3.4):** `L_xor ∉ BC(CFL)`. -/
theorem theorem2_L_xor_not_in_BCCFL : ¬ InBCCFL L_xor := by
  intro h
  rcases h.exists_bool_comb with ⟨_, k, Ls, B, hcf, hB⟩
  exact theorem2_L_xor_not_bool_comb_CFL k Ls B hcf hB

/-- Also `L_xor ∉ BC^*(CFL)` (unrestricted Boolean closure in `Σ*`). -/
theorem theorem2_L_xor_not_in_BCCFLStar : ¬ InBCCFLStar L_xor := by
  intro h
  rcases h.exists_bool_comb with ⟨k, Ls, B, hcf, hB⟩
  exact theorem2_L_xor_not_bool_comb_CFL k Ls B hcf hB

/-- **Main Corollary (`PROOF.md` §4, settling Lautemann–McKenzie–Schwentick–Vollmer 1998 §5):**
`BC(CFL)` is a strict subset of `FO(QGrp^{un})` (without `BIT`), witnessed by `L_xor`. -/
theorem corollary_BCCFL_strict_subset_FOQGrpUn :
    (∀ L : Language Sigma3, InBCCFL L → InFOQGrpUn L) ∧
    ∃ L : Language Sigma3, InFOQGrpUn L ∧ ¬ InBCCFL L :=
  ⟨fun _ hL => inBCCFL_subset_inFOQGrpUn hL, L_xor, theorem1_L_xor_in_FOQGrpUn,
    theorem2_L_xor_not_in_BCCFL⟩

#print axioms lemma1_G1
#print axioms theorem1_L_xor_in_FOQGrpUn
#print axioms exists_cnf_of_isContextFree
#print axioms inBCCFL_subset_inFOQGrpUn
#print axioms lemma2_parse_tree_separator
#print axioms lemma3_lindsey
#print axioms theorem2_L_xor_not_bool_comb_CFL
#print axioms theorem2_L_xor_not_in_BCCFL
#print axioms theorem2_L_xor_not_in_BCCFLStar
#print axioms corollary_BCCFL_strict_subset_FOQGrpUn

end OpenMath.Lautemann1998QgrpunBcCfl
