import Mathlib.Combinatorics.SimpleGraph.Basic
import Mathlib.Combinatorics.SimpleGraph.Metric
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Kullmann (`ECCC TR07-055 Rev. 1` Conjecture 8.3 / `arXiv:1103.3693v1` Conjecture 2.7.3)
# Disproof: An Exact Clause-Set Whose Conflict Matrix Is `D(K_{2,3})` Need Not Be Matching Lean

This file formalizes the complete disproof from
`targets/kullmann-tr07-055-conj83-matching-lean/PROOF.md` (Report #201), refuting:

> Oliver Kullmann, *"Constraint satisfaction problems in clausal form: Autarkies, deficiency and
> minimal unsatisfiability"*, `ECCC TR07-055` Revision 1 (Nov 16, 2008), §8 Conjecture 8.3 (p. 73) /
> `arXiv:1103.3693v1` §2.7 Conjecture 2.7.3 / *Fundamenta Informaticae* 109 (2011, Part II,
> `doi:10.3233/FI-2011-429`):
> *"Consider an exact clause-set $F$, whose conflict matrix is the distance matrix of some connected
> graph. Then $F$ is matching lean."*

## Main Results Formalized

1. **Connected Graph `K_{2,3}` and Its Exact Distance Matrix (`K23_connected`, `K23_dist_eq`):**
   `K23 : SimpleGraph (Fin 5)` (bipartition `{0, 1} ⊔ {2, 3, 4}`) is connected and its graph
   distance `K23.dist i j` matches the exact `5 × 5` matrix `D_K23 i j`.
2. **Generalised Clause-Sets (`GenClauseSet`):** Arbitrary finite variable index set `V`,
   arbitrary finite domain sizes `dom : V → ℕ` (`dom v ≥ 2`), clauses assigning each variable at
   most one forbidden value (`clause : Fin c → (v : V) → Option (Fin (dom v))`), conflict matrix
   `CM(F) i j = #{v : V | clause i v = some a ∧ clause j v = some b ∧ a ≠ b}`, weighted variable
   count `wn(F) = ∑_{v : V} (dom v - 1)`, deficiency `δ(F) = (c : ℤ) - wn(F)`, exactness over
   **all** generalised clause-sets with the same conflict matrix, matching autarkies, and
   matching leanness.
3. **Counterexample `F_K23` (`kullmann_conj83_disproof`):**
   An explicit 5-clause, 4-variable **Boolean** (`dom v = 2`) clause-set `F_K23` that is:
   - clause-distinct, hitting, and pure-variable-free (every variable takes both values `0` and `1`),
   - has conflict matrix `CM(F_K23) i j = K23.dist i j` for all `i, j : Fin 5`,
   - has deficiency `δ(F_K23) = 1`,
   - is **exact** among **all** generalised clause-sets `F'` (arbitrary finite variable set & finite
     domain sizes!) with `CM(F') = CM(F_K23)` (`F_K23_exact`), via the self-contained Turán /
     triangle / `(2, 2, 2)` lower bound `wn(F') ≥ 4`,
   - is **not matching lean** (`F_K23_not_matchingLean`), witnessed both by an explicit nonempty
     matching autarky `φ = ⟨v₃ ↦ 1, v₄ ↦ 0⟩` matching `{(v₃, C₂), (v₄, C₃)}` AND by the strict
     nonempty tight sub-clause-set `S = {C₀, C₁, C₄}` with `δ(S) = 3 - 2 = 1 = δ(F_K23)`.
-/

namespace OpenMath.Kullmann2008MatchingLean

/-! ### 1. The Connected Graph `K_{2,3}` and Its Graph Distance Matrix -/

/-- Complete bipartite graph `K_{2,3}` on `Fin 5` with bipartition `{0, 1} ⊔ {2, 3, 4}`. -/
def K23 : SimpleGraph (Fin 5) where
  Adj i j := (i.val < 2 ∧ 2 ≤ j.val) ∨ (2 ≤ i.val ∧ j.val < 2)
  symm := ⟨fun _ _ h => by rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> [exact Or.inr ⟨h2, h1⟩; exact Or.inl ⟨h2, h1⟩]⟩
  loopless := ⟨fun _ h => by rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> omega⟩

/-- Closed-form distance matrix `D(K_{2,3})`. -/
def distK23 (i j : Fin 5) : ℕ :=
  if i = j then 0
  else if (i.val < 2 ∧ 2 ≤ j.val) ∨ (2 ≤ i.val ∧ j.val < 2) then 1
  else 2

lemma K23_reachable (i j : Fin 5) : K23.Reachable i j := by
  by_cases hij : i = j
  · subst hij; exact SimpleGraph.Reachable.refl _
  · by_cases hadj : K23.Adj i j
    · exact hadj.reachable
    · by_cases hi : i.val < 2
      · have hj : j.val < 2 := by
          by_contra hj2; exact hadj (Or.inl ⟨hi, by omega⟩)
        have h1 : K23.Adj i 2 := Or.inl ⟨hi, by decide⟩
        have h2 : K23.Adj 2 j := Or.inr ⟨by decide, hj⟩
        exact h1.reachable.trans h2.reachable
      · have hj : 2 ≤ j.val := by
          by_contra hj2; exact hadj (Or.inr ⟨by omega, by omega⟩)
        have h1 : K23.Adj i 0 := Or.inr ⟨by omega, by decide⟩
        have h2 : K23.Adj 0 j := Or.inl ⟨by decide, hj⟩
        exact h1.reachable.trans h2.reachable

theorem K23_connected : K23.Connected :=
  ⟨K23_reachable⟩

theorem K23_dist_eq (i j : Fin 5) : K23.dist i j = distK23 i j := by
  unfold distK23
  by_cases hij : i = j
  · subst hij; simp
  · simp only [hij, ↓reduceIte]
    by_cases hadj : (i.val < 2 ∧ 2 ≤ j.val) ∨ (2 ≤ i.val ∧ j.val < 2)
    · simp only [hadj, ↓reduceIte]
      exact SimpleGraph.dist_eq_one_iff_adj.mpr hadj
    · simp only [hadj, ↓reduceIte]
      have hge2 : 2 ≤ K23.dist i j := by
        have hne0 : K23.dist i j ≠ 0 := by
          intro h0
          exact hij ((SimpleGraph.dist_eq_zero_iff_eq_or_not_reachable.mp h0).resolve_right
            (not_not.mpr (K23_reachable i j)))
        have hne1 : K23.dist i j ≠ 1 := by
          intro h1; exact hadj (SimpleGraph.dist_eq_one_iff_adj.mp h1)
        omega
      have hle2 : K23.dist i j ≤ 2 := by
        by_cases hi : i.val < 2
        · have hj : j.val < 2 := by
            by_contra hj2; exact hadj (Or.inl ⟨hi, by omega⟩)
          have h1 : K23.Adj i 2 := Or.inl ⟨hi, by decide⟩
          have h2 : K23.Adj 2 j := Or.inr ⟨by decide, hj⟩
          exact SimpleGraph.dist_le (SimpleGraph.Walk.cons h1 (SimpleGraph.Walk.cons h2 .nil))
        · have hj : 2 ≤ j.val := by
            by_contra hj2; exact hadj (Or.inr ⟨by omega, by omega⟩)
          have h1 : K23.Adj i 0 := Or.inr ⟨by omega, by decide⟩
          have h2 : K23.Adj 0 j := Or.inl ⟨by decide, hj⟩
          exact SimpleGraph.dist_le (SimpleGraph.Walk.cons h1 (SimpleGraph.Walk.cons h2 .nil))
      omega

/-! ### 2. Generalised Clause-Sets, Exactness, and Matching Leanness (`TR07-055` Rev. 1 / `1103.3693v1`) -/

/-- A generalised clause-set `F` with `c` clauses indexed by `Fin c` over a finite variable set
`V` where each variable `v : V` has finite domain `Fin (dom v)` of size `dom v ≥ 2`, and each
clause `i : Fin c` assigns each variable `v` at most one excluded value `clause i v : Option (Fin (dom v))`
(following `TR07-055` Rev. 1 §3.1 / `1103.3693v1` §1.2). -/
structure GenClauseSet (c : ℕ) where
  V : Type
  [fintypeV : Fintype V]
  [decEqV : DecidableEq V]
  dom : V → ℕ
  dom_ge_two : ∀ v, 2 ≤ dom v
  clause : Fin c → (v : V) → Option (Fin (dom v))

attribute [instance] GenClauseSet.fintypeV GenClauseSet.decEqV

namespace GenClauseSet

variable {c : ℕ} (F : GenClauseSet c)

/-- Weighted number of variables `wn(F) = ∑_{v : V} (dom v - 1)`. -/
def wn : ℕ :=
  ∑ v : F.V, (F.dom v - 1)

/-- Deficiency `δ(F) = c - wn(F) ∈ ℤ`. -/
def deficiency : ℤ :=
  (c : ℤ) - (F.wn : ℤ)

/-- Conflict predicate: clauses `i, j` clash on variable `v` iff both mention `v` with distinct
excluded values. -/
def clashesOn (v : F.V) (i j : Fin c) : Prop :=
  match F.clause i v, F.clause j v with
  | some a, some b => a ≠ b
  | _, _ => False

instance (v : F.V) (i j : Fin c) : Decidable (F.clashesOn v i j) := by
  unfold clashesOn
  cases F.clause i v <;> cases F.clause j v <;> infer_instance

/-- Conflict matrix `CM(F) i j`: number of variables on which clauses `i` and `j` clash. -/
def conflictMatrix (i j : Fin c) : ℕ :=
  (Finset.univ.filter fun v : F.V => F.clashesOn v i j).card

/-- A clause-set is **Boolean** if every variable has domain size `2`. -/
def isBoolean : Prop :=
  ∀ v : F.V, F.dom v = 2

/-- Clause-distinctness: distinct indices correspond to distinct clauses. -/
def clauseDistinct : Prop :=
  ∀ i j : Fin c, (∀ v : F.V, F.clause i v = F.clause j v) → i = j

/-- Hitting: every pair of distinct clauses conflicts at least once. -/
def isHitting : Prop :=
  ∀ i j : Fin c, i ≠ j → 1 ≤ F.conflictMatrix i j

/-- Pure-variable-free: every variable occurs with at least two distinct values across `F`. -/
def noPureVars : Prop :=
  ∀ v : F.V, ∃ i j : Fin c, F.clashesOn v i j

/-- `F` is **exact** if its deficiency is maximal (equivalently, `wn` is minimal) among ALL
generalised clause-sets `F'` with the same conflict matrix (`TR07-055` Rev. 1 §8 / `1103.3693v1` §2.7). -/
def isExact : Prop :=
  ∀ F' : GenClauseSet c, (∀ i j, F'.conflictMatrix i j = F.conflictMatrix i j) →
    F'.deficiency ≤ F.deficiency

/-- A **nonempty matching autarky** for `F` (`1103.3693v1` §1.9 / `TR07-055` Rev. 1 §4):
- a partial assignment `φ : (v : F.V) → Option (Fin (F.dom v))` with at least one assigned variable,
- a matching assignment choosing for every clause `i` touched by `φ` (`∃ v, φ v ≠ none ∧ F.clause i v ≠ none`)
  a variable `matchVar i` such that `φ (matchVar i) = some val` and `F.clause i (matchVar i) = some forbid`
  with `val ≠ forbid` (so `φ` satisfies clause `i` via `matchVar i`),
- and each variable `v` is chosen as `matchVar i` for at most `dom v - 1` touched clauses. -/
structure NonemptyMatchingAutarky where
  assign : (v : F.V) → Option (Fin (F.dom v))
  nonempty : ∃ v : F.V, (assign v).isSome
  matchVar : Fin c → F.V
  sat_touched : ∀ i : Fin c,
    (∃ v : F.V, (assign v).isSome ∧ (F.clause i v).isSome) →
    ∃ val forbid : Fin (F.dom (matchVar i)),
      assign (matchVar i) = some val ∧ F.clause i (matchVar i) = some forbid ∧ val ≠ forbid
  cap_bound : ∀ v : F.V,
    (Finset.univ.filter fun i : Fin c =>
      (∃ u : F.V, (assign u).isSome ∧ (F.clause i u).isSome) ∧ matchVar i = v).card ≤
      F.dom v - 1

/-- `F` is **matching lean** if it admits no nonempty matching autarky. -/
def isMatchingLean : Prop :=
  IsEmpty (NonemptyMatchingAutarky F)

/-- Deficiency of a sub-clause-set `S ⊆ Fin c`: `|S| - ∑_{v ∈ var(S)} (dom v - 1)`. -/
def subDeficiency (S : Finset (Fin c)) : ℤ :=
  (S.card : ℤ) -
    (∑ v ∈ Finset.univ.filter (fun v : F.V => ∃ i ∈ S, (F.clause i v).isSome), (F.dom v - 1) : ℕ)

end GenClauseSet

/-! ### 3. Counterexample `F_K23` on `5` Clauses and `4` Boolean Variables -/

/-- The 5-clause, 4-variable Boolean clause-set `F_K23` (`PROOF.md` Counterexample 1):
- `C₀ = {v₁ ≠ 0, v₂ ≠ 0}`
- `C₁ = {v₁ ≠ 1, v₂ ≠ 1}`
- `C₂ = {v₁ ≠ 0, v₂ ≠ 1, v₃ ≠ 0, v₄ ≠ 0}`
- `C₃ = {v₁ ≠ 0, v₂ ≠ 1, v₃ ≠ 1, v₄ ≠ 1}`
- `C₄ = {v₁ ≠ 1, v₂ ≠ 0}` -/
def F_K23 : GenClauseSet 5 where
  V := Fin 4
  dom := fun _ => 2
  dom_ge_two := fun _ => le_rfl
  clause := fun i v =>
    match i.val, v.val with
    | 0, 0 => some 0
    | 0, 1 => some 0
    | 1, 0 => some 1
    | 1, 1 => some 1
    | 2, 0 => some 0
    | 2, 1 => some 1
    | 2, 2 => some 0
    | 2, 3 => some 0
    | 3, 0 => some 0
    | 3, 1 => some 1
    | 3, 2 => some 1
    | 3, 3 => some 1
    | 4, 0 => some 1
    | 4, 1 => some 0
    | _, _ => none

lemma F_K23_isBoolean : F_K23.isBoolean := fun _ => rfl

lemma F_K23_wn : F_K23.wn = 4 := by decide

lemma F_K23_deficiency : F_K23.deficiency = 1 := by decide

lemma F_K23_conflictMatrix_eq_distK23 (i j : Fin 5) :
    F_K23.conflictMatrix i j = distK23 i j := by
  revert i j; decide

theorem F_K23_conflictMatrix_eq_K23_dist (i j : Fin 5) :
    F_K23.conflictMatrix i j = K23.dist i j := by
  rw [F_K23_conflictMatrix_eq_distK23, K23_dist_eq]

lemma F_K23_clauseDistinct : F_K23.clauseDistinct := by
  intro i j h
  have h0 := h (0 : Fin 4); have h1 := h (1 : Fin 4)
  have h2 := h (2 : Fin 4); have h3 := h (3 : Fin 4)
  fin_cases i <;> fin_cases j <;> simp [F_K23] at h0 h1 h2 h3 ⊢

lemma F_K23_isHitting : F_K23.isHitting := by
  intro i j hij
  rw [F_K23_conflictMatrix_eq_distK23]
  revert i j hij; decide

lemma F_K23_noPureVars : F_K23.noPureVars := by
  intro (v : Fin 4)
  fin_cases v
  · exact ⟨0, 1, by simp [F_K23, GenClauseSet.clashesOn]⟩
  · exact ⟨0, 1, by simp [F_K23, GenClauseSet.clashesOn]⟩
  · exact ⟨2, 3, by simp [F_K23, GenClauseSet.clashesOn]⟩
  · exact ⟨2, 3, by simp [F_K23, GenClauseSet.clashesOn]⟩

/-! ### 4. Step 2: Exactness of `F_K23` Over ALL Generalised Clause-Sets (6-Line Turán + Triangle Proof) -/

section ExactnessProof

/-- Boolean clash predicate on two optional values in `Fin k`. -/
private def optClash {k : ℕ} : Option (Fin k) → Option (Fin k) → Bool
  | some a, some b => decide (a ≠ b)
  | _, _ => false

/-- Number of unordered edges (`i < j`) on `Fin 5` covered by a single variable `v` of `F'`. -/
private def varEdgeCount (F' : GenClauseSet 5) (v : F'.V) : ℕ :=
  (Finset.univ.filter fun p : Fin 5 × Fin 5 => p.1 < p.2 ∧ F'.clashesOn v p.1 p.2).card

/-- Turán's bound on `Fin 5`: a variable with domain size `d ≥ 2` covers at most
`6` edges if `d = 2`, `8` if `d = 3`, `9` if `d = 4`, and `10` for any `d ≥ 5`. -/
private lemma varEdgeCount_le_turan (F' : GenClauseSet 5) (v : F'.V) :
    (F'.dom v = 2 → varEdgeCount F' v ≤ 6) ∧
    (F'.dom v = 3 → varEdgeCount F' v ≤ 8) ∧
    (F'.dom v = 4 → varEdgeCount F' v ≤ 9) ∧
    varEdgeCount F' v ≤ 10 := by
  have hle10 : varEdgeCount F' v ≤ 10 := by
    calc varEdgeCount F' v
        ≤ (Finset.univ.filter fun p : Fin 5 × Fin 5 => p.1 < p.2).card :=
          Finset.card_le_card fun p hp => Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hp).2.1⟩
      _ = 10 := by decide
  have hbound : ∀ (k : ℕ) (g : Fin 5 → Option (Fin k)),
      (k = 2 → (Finset.univ.filter fun p : Fin 5 × Fin 5 =>
        p.1 < p.2 ∧ optClash (g p.1) (g p.2) = true).card ≤ 6) ∧
      (k = 3 → (Finset.univ.filter fun p : Fin 5 × Fin 5 =>
        p.1 < p.2 ∧ optClash (g p.1) (g p.2) = true).card ≤ 8) ∧
      (k = 4 → (Finset.univ.filter fun p : Fin 5 × Fin 5 =>
        p.1 < p.2 ∧ optClash (g p.1) (g p.2) = true).card ≤ 9) := by
    intro k g
    let S : Finset (Fin 5) := Finset.univ.filter fun i => (g i).isSome
    let c : Fin k → ℕ := fun a => (Finset.univ.filter fun i : Fin 5 => g i = some a).card
    have hsum_c : ∑ a : Fin k, c a = S.card := by
      have hbi : S = Finset.univ.biUnion (fun a : Fin k => Finset.univ.filter fun i : Fin 5 => g i = some a) := by
        ext i; simp only [S, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_biUnion]
        cases hgi : g i with
        | none => simp
        | some a => exact ⟨fun _ => ⟨a, rfl⟩, fun _ => rfl⟩
      rw [hbi, Finset.card_biUnion]
      intro a _ b _ hab
      change Disjoint _ _
      rw [Finset.disjoint_filter]
      intro i _ ha hb; rw [ha] at hb; exact hab (Option.some.inj hb)
    have hS_le5 : S.card ≤ 5 := by
      calc S.card ≤ (Finset.univ : Finset (Fin 5)).card := Finset.card_le_univ S
        _ = 5 := by simp
    let E_all := Finset.univ.filter fun p : Fin 5 × Fin 5 => p.1 < p.2 ∧ p.1 ∈ S ∧ p.2 ∈ S
    let E_clash := Finset.univ.filter fun p : Fin 5 × Fin 5 =>
      p.1 < p.2 ∧ optClash (g p.1) (g p.2) = true
    let E_same := Finset.univ.filter fun p : Fin 5 × Fin 5 =>
      p.1 < p.2 ∧ ∃ a : Fin k, g p.1 = some a ∧ g p.2 = some a
    have hpart : E_all = E_clash ∪ E_same := by
      ext ⟨i, j⟩
      simp only [E_all, E_clash, E_same, S, Finset.mem_union, Finset.mem_filter, Finset.mem_univ,
        true_and]
      cases hgi : g i <;> cases hgj : g j <;> simp [optClash]
      rename_i a b
      by_cases hab : a = b
      · exact ⟨fun h => Or.inr ⟨h, hab.symm⟩, fun _ => by rcases ‹_› with ⟨h, _⟩ | ⟨h, _⟩ <;> exact h⟩
      · exact ⟨fun h => Or.inl ⟨h, hab⟩, fun _ => by rcases ‹_› with ⟨h, _⟩ | ⟨h, _⟩ <;> exact h⟩
    have hdisj : Disjoint E_clash E_same := by
      rw [Finset.disjoint_filter]
      rintro ⟨i, j⟩ _ ⟨_, hcl⟩ ⟨_, a, ha, hb⟩
      rw [ha, hb] at hcl; simp [optClash] at hcl
    have hcard_pairs : ∀ T : Finset (Fin 5),
        (Finset.univ.filter fun p : Fin 5 × Fin 5 => p.1 < p.2 ∧ p.1 ∈ T ∧ p.2 ∈ T).card =
        T.card * (T.card - 1) / 2 := by
      intro T
      have h2 : 2 * (Finset.univ.filter fun p : Fin 5 × Fin 5 => p.1 < p.2 ∧ p.1 ∈ T ∧ p.2 ∈ T).card =
          (T.offDiag).card := by
        let A := Finset.univ.filter fun p : Fin 5 × Fin 5 => p.1 < p.2 ∧ p.1 ∈ T ∧ p.2 ∈ T
        let B := Finset.univ.filter fun p : Fin 5 × Fin 5 => p.2 < p.1 ∧ p.1 ∈ T ∧ p.2 ∈ T
        have hU : T.offDiag = A ∪ B := by
          ext ⟨i, j⟩
          simp only [Finset.mem_offDiag, Finset.mem_union, A, B, Finset.mem_filter, Finset.mem_univ,
            true_and]
          constructor
          · rintro ⟨hi, hj, hne⟩
            rcases lt_or_gt_of_ne hne with h | h <;> [exact Or.inl ⟨h, hi, hj⟩; exact Or.inr ⟨h, hi, hj⟩]
          · rintro (⟨h, hi, hj⟩ | ⟨h, hi, hj⟩) <;> exact ⟨hi, hj, by omega⟩
        have hD : Disjoint A B := by
          rw [Finset.disjoint_filter]; rintro ⟨i, j⟩ _ ⟨h1, _⟩ ⟨h2, _⟩; exact lt_asymm h1 h2
        have hAB : A.card = B.card := by
          refine Finset.card_bij (fun p _ => (p.2, p.1)) ?_ ?_ ?_
          · rintro ⟨i, j⟩ h; simp only [A, B, Finset.mem_filter, Finset.mem_univ, true_and] at h ⊢; exact ⟨h.1, h.2.2, h.2.1⟩
          · rintro ⟨i1, j1⟩ _ ⟨i2, j2⟩ _ h; exact Prod.ext (congrArg Prod.snd h) (congrArg Prod.fst h)
          · rintro ⟨i, j⟩ h; simp only [A, B, Finset.mem_filter, Finset.mem_univ, true_and] at h ⊢
            exact ⟨(j, i), ⟨h.1, h.2.2, h.2.1⟩, rfl⟩
        rw [hU, Finset.card_union_of_disjoint hD, hAB]; omega
      rw [Finset.offDiag_card] at h2
      have hsq : T.card * T.card - T.card = T.card * (T.card - 1) := by
        rw [Nat.mul_sub_left_distrib, mul_one]
      omega
    have hE_all_card : E_all.card = S.card * (S.card - 1) / 2 := hcard_pairs S
    have hE_same_card : E_same.card = ∑ a : Fin k, c a * (c a - 1) / 2 := by
      have hbi : E_same = Finset.univ.biUnion (fun a : Fin k =>
          Finset.univ.filter fun p : Fin 5 × Fin 5 =>
            p.1 < p.2 ∧ p.1 ∈ Finset.univ.filter (fun i : Fin 5 => g i = some a) ∧
            p.2 ∈ Finset.univ.filter (fun i : Fin 5 => g i = some a)) := by
        ext ⟨i, j⟩
        simp only [E_same, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_biUnion]
        constructor
        · rintro ⟨hlt, a, ha, hb⟩; exact ⟨a, hlt, ha, hb⟩
        · rintro ⟨a, hlt, ha, hb⟩; exact ⟨hlt, a, ha, hb⟩
      rw [hbi, Finset.card_biUnion]
      · refine Finset.sum_congr rfl fun a _ => hcard_pairs _
      · intro a _ b _ hab
        change Disjoint _ _
        rw [Finset.disjoint_filter]
        rintro ⟨i, j⟩ _ ⟨_, hi1, _⟩ ⟨_, hi2, _⟩
        simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi1 hi2
        rw [hi1] at hi2; exact hab (Option.some.inj hi2)
    have htot : E_clash.card + E_same.card = E_all.card := by
      rw [hpart, Finset.card_union_of_disjoint hdisj]
    have hsum_le5 : ∑ a : Fin k, c a ≤ 5 := hsum_c ▸ hS_le5
    have ht2 : ∀ c0 c1 : ℕ, c0 + c1 ≤ 5 →
        (c0 + c1) * (c0 + c1 - 1) / 2 ≤ c0 * (c0 - 1) / 2 + c1 * (c1 - 1) / 2 + 6 := by
      intro c0 c1 hle
      have h0 : c0 ≤ 5 := by omega
      have h1 : c1 ≤ 5 := by omega
      interval_cases c0 <;> interval_cases c1 <;> omega
    have ht3 : ∀ c0 c1 c2 : ℕ, c0 + c1 + c2 ≤ 5 →
        (c0 + c1 + c2) * (c0 + c1 + c2 - 1) / 2 ≤
          c0 * (c0 - 1) / 2 + c1 * (c1 - 1) / 2 + c2 * (c2 - 1) / 2 + 8 := by
      intro c0 c1 c2 hle
      have h0 : c0 ≤ 5 := by omega
      have h1 : c1 ≤ 5 := by omega
      have h2 : c2 ≤ 5 := by omega
      interval_cases c0 <;> interval_cases c1 <;> interval_cases c2 <;> omega
    have ht4 : ∀ c0 c1 c2 c3 : ℕ, c0 + c1 + c2 + c3 ≤ 5 →
        (c0 + c1 + c2 + c3) * (c0 + c1 + c2 + c3 - 1) / 2 ≤
          c0 * (c0 - 1) / 2 + c1 * (c1 - 1) / 2 + c2 * (c2 - 1) / 2 + c3 * (c3 - 1) / 2 + 9 := by
      intro c0 c1 c2 c3 hle
      have h0 : c0 ≤ 5 := by omega
      have h1 : c1 ≤ 5 := by omega
      have h2 : c2 ≤ 5 := by omega
      have h3 : c3 ≤ 5 := by omega
      interval_cases c0 <;> interval_cases c1 <;> interval_cases c2 <;> interval_cases c3 <;> omega
    rw [hE_all_card, hE_same_card, ← hsum_c] at htot
    refine ⟨?_, ?_, ?_⟩
    · rintro rfl
      change E_clash.card ≤ 6
      have h := ht2 (c 0) (c 1) (by simpa [Fin.sum_univ_two] using hsum_le5)
      simp only [Fin.sum_univ_two] at htot
      dsimp only [c] at h htot
      omega
    · rintro rfl
      change E_clash.card ≤ 8
      have h := ht3 (c 0) (c 1) (c 2) (by simpa [Fin.sum_univ_three] using hsum_le5)
      simp only [Fin.sum_univ_three] at htot
      dsimp only [c] at h htot
      omega
    · rintro rfl
      change E_clash.card ≤ 9
      have h := ht4 (c 0) (c 1) (c 2) (c 3) (by simpa [Fin.sum_univ_four] using hsum_le5)
      simp only [Fin.sum_univ_four] at htot
      dsimp only [c] at h htot
      omega
  have heq_cnt : varEdgeCount F' v = (Finset.univ.filter fun p : Fin 5 × Fin 5 =>
      p.1 < p.2 ∧ optClash (F'.clause p.1 v) (F'.clause p.2 v) = true).card := by
    unfold varEdgeCount
    apply congrArg Finset.card
    ext ⟨i, j⟩
    rw [Finset.mem_filter, Finset.mem_filter]
    simp only [Finset.mem_univ, true_and, GenClauseSet.clashesOn]
    refine and_congr_right fun _ => ?_
    cases F'.clause i v <;> cases F'.clause j v <;> simp [optClash]
  rw [heq_cnt]
  have hb := hbound (F'.dom v) (fun i => F'.clause i v)
  exact ⟨hb.1, hb.2.1, hb.2.2, by rw [← heq_cnt]; exact hle10⟩

/-- A Boolean (`dom v = 2`) variable is bipartite: it can cover at most 2 edges of `{2, 3, 4}`. -/
private lemma optClash_triangle_le_two (a b c : Option (Fin 2)) :
    (if optClash a b = true then 1 else 0) +
    (if optClash a c = true then 1 else 0) +
    (if optClash b c = true then 1 else 0) ≤ 2 := by
  revert a b c; decide

private lemma bool_var_triangle_le_two (F' : GenClauseSet 5) (v : F'.V) (h2 : F'.dom v = 2) :
    (if F'.clashesOn v 2 3 then 1 else 0) +
    (if F'.clashesOn v 2 4 then 1 else 0) +
    (if F'.clashesOn v 3 4 then 1 else 0) ≤ 2 := by
  have hcl : ∀ i j : Fin 5, F'.clashesOn v i j ↔
      optClash ((F'.clause i v).map (Fin.cast h2)) ((F'.clause j v).map (Fin.cast h2)) = true := by
    intro i j; unfold GenClauseSet.clashesOn
    cases F'.clause i v <;> cases F'.clause j v <;> simp [optClash, Fin.ext_iff]
  simp only [hcl]
  exact optClash_triangle_le_two _ _ _

/-- **Exactness of `F_K23` (`PROOF.md` Step 2):** Every generalised clause-set `F'` (over arbitrary
finite variable set `V` and arbitrary finite domain sizes `dom v ≥ 2`) with
`CM(F') = D(K_{2,3})` satisfies `wn(F') ≥ 4`, hence `δ(F') ≤ 1 = δ(F_K23)`. -/
theorem F_K23_exact : F_K23.isExact := by
  intro F' hCM
  have hCM_dist : ∀ i j : Fin 5, F'.conflictMatrix i j = distK23 i j := fun i j =>
    (hCM i j).trans (F_K23_conflictMatrix_eq_distK23 i j)
  suffices hwn : 4 ≤ F'.wn by
    unfold GenClauseSet.deficiency
    rw [F_K23_wn]
    omega
  by_contra hlt
  have hwn_le3 : F'.wn ≤ 3 := by omega
  have hsum_edges : ∑ v : F'.V, varEdgeCount F' v = 14 := by
    have h1 : ∑ p ∈ Finset.univ.filter (fun p : Fin 5 × Fin 5 => p.1 < p.2), F'.conflictMatrix p.1 p.2 = 14 := by
      have heq : ∑ p ∈ Finset.univ.filter (fun p : Fin 5 × Fin 5 => p.1 < p.2), F'.conflictMatrix p.1 p.2 =
          ∑ p ∈ Finset.univ.filter (fun p : Fin 5 × Fin 5 => p.1 < p.2), distK23 p.1 p.2 :=
        Finset.sum_congr rfl fun p _ => hCM_dist p.1 p.2
      rw [heq]; decide
    rw [← h1]
    unfold varEdgeCount GenClauseSet.conflictMatrix
    simp_rw [Finset.card_eq_sum_ones, Finset.sum_filter]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun p _ => ?_
    by_cases hltp : p.1 < p.2 <;> simp [hltp]
  have hcard_V : Fintype.card F'.V ≤ 3 := by
    have hle : Fintype.card F'.V ≤ F'.wn := by
      calc Fintype.card F'.V = ∑ _v : F'.V, 1 := by simp
        _ ≤ ∑ v : F'.V, (F'.dom v - 1) := Finset.sum_le_sum fun v _ => by
            have := F'.dom_ge_two v; omega
    omega
  have hcases : Fintype.card F'.V = 0 ∨ Fintype.card F'.V = 1 ∨
      Fintype.card F'.V = 2 ∨ Fintype.card F'.V = 3 := by omega
  rcases hcases with h0 | h1 | h2 | h3
  · have hemp : (Finset.univ : Finset F'.V) = ∅ := Finset.card_eq_zero.mp h0
    rw [hemp, Finset.sum_empty] at hsum_edges; omega
  · obtain ⟨v, hv⟩ := Finset.card_eq_one.mp h1
    have hdom_le : F'.dom v ≤ 4 := by
      have : F'.wn = F'.dom v - 1 := by unfold GenClauseSet.wn; rw [hv, Finset.sum_singleton]
      omega
    have hed : varEdgeCount F' v = 14 := by rwa [hv, Finset.sum_singleton] at hsum_edges
    have hT := varEdgeCount_le_turan F' v
    have hge2 := F'.dom_ge_two v
    rcases (show F'.dom v = 2 ∨ F'.dom v = 3 ∨ F'.dom v = 4 by omega) with d2 | d3 | d4
    · have := hT.1 d2; omega
    · have := hT.2.1 d3; omega
    · have := hT.2.2.1 d4; omega
  · obtain ⟨u, v, huv, huv_eq⟩ := Finset.card_eq_two.mp h2
    have hwn2 : (F'.dom u - 1) + (F'.dom v - 1) ≤ 3 := by
      have : F'.wn = (F'.dom u - 1) + (F'.dom v - 1) := by
        unfold GenClauseSet.wn; rw [huv_eq, Finset.sum_pair huv]
      omega
    have hu2 := F'.dom_ge_two u; have hv2 := F'.dom_ge_two v
    have hbool_or : F'.dom u = 2 ∨ F'.dom v = 2 := by omega
    have hall_clash_tri : ∀ (x y : Fin 5), F'.conflictMatrix x y = 2 →
        F'.clashesOn u x y ∧ F'.clashesOn v x y := by
      intro x y h2c
      unfold GenClauseSet.conflictMatrix at h2c
      have hsub : (Finset.univ.filter fun w : F'.V => F'.clashesOn w x y) ⊆ {u, v} := by
        rw [← huv_eq]; exact Finset.filter_subset _ _
      have heq : (Finset.univ.filter fun w : F'.V => F'.clashesOn w x y) = {u, v} :=
        Finset.eq_of_subset_of_card_le hsub (by rw [Finset.card_pair huv, h2c])
      have hu_m : u ∈ Finset.univ.filter fun w : F'.V => F'.clashesOn w x y := by rw [heq]; simp
      have hv_m : v ∈ Finset.univ.filter fun w : F'.V => F'.clashesOn w x y := by rw [heq]; simp
      exact ⟨(Finset.mem_filter.mp hu_m).2, (Finset.mem_filter.mp hv_m).2⟩
    have h23 := hall_clash_tri 2 3 (by rw [hCM_dist]; decide)
    have h24 := hall_clash_tri 2 4 (by rw [hCM_dist]; decide)
    have h34 := hall_clash_tri 3 4 (by rw [hCM_dist]; decide)
    rcases hbool_or with hu_eq2 | hv_eq2
    · have htri := bool_var_triangle_le_two F' u hu_eq2
      simp [h23.1, h24.1, h34.1] at htri
    · have htri := bool_var_triangle_le_two F' v hv_eq2
      simp [h23.2, h24.2, h34.2] at htri
  · obtain ⟨u, v, w, huv, huw, hvw, huvw_eq⟩ := Finset.card_eq_three.mp h3
    have hwn3 : (F'.dom u - 1) + (F'.dom v - 1) + (F'.dom w - 1) ≤ 3 := by
      have : F'.wn = (F'.dom u - 1) + (F'.dom v - 1) + (F'.dom w - 1) := by
        unfold GenClauseSet.wn
        rw [huvw_eq, Finset.sum_insert (by simp [huv, huw]), Finset.sum_pair hvw]; omega
      omega
    have hu_dom : F'.dom u = 2 := by have := F'.dom_ge_two u; have := F'.dom_ge_two v; have := F'.dom_ge_two w; omega
    have hv_dom : F'.dom v = 2 := by have := F'.dom_ge_two u; have := F'.dom_ge_two v; have := F'.dom_ge_two w; omega
    have hw_dom : F'.dom w = 2 := by have := F'.dom_ge_two u; have := F'.dom_ge_two v; have := F'.dom_ge_two w; omega
    let cu : Fin 5 → Option (Fin 2) := fun i => (F'.clause i u).map (Fin.cast hu_dom)
    let cv : Fin 5 → Option (Fin 2) := fun i => (F'.clause i v).map (Fin.cast hv_dom)
    let cw : Fin 5 → Option (Fin 2) := fun i => (F'.clause i w).map (Fin.cast hw_dom)
    have hcl_eq : ∀ (z : F'.V) (hz : F'.dom z = 2) (i j : Fin 5),
        F'.clashesOn z i j ↔ optClash ((F'.clause i z).map (Fin.cast hz)) ((F'.clause j z).map (Fin.cast hz)) = true := by
      intro z hz i j
      unfold GenClauseSet.clashesOn
      cases F'.clause i z <;> cases F'.clause j z <;> simp [optClash, Fin.ext_iff]
    have hpair : ∀ i j : Fin 5,
        (if optClash (cu i) (cu j) = true then 1 else 0) +
        (if optClash (cv i) (cv j) = true then 1 else 0) +
        (if optClash (cw i) (cw j) = true then 1 else 0) = distK23 i j := by
      intro i j
      rw [← hCM_dist i j]
      unfold GenClauseSet.conflictMatrix
      rw [Finset.card_eq_sum_ones, Finset.sum_filter, huvw_eq,
        Finset.sum_insert (by simp [huv, huw]), Finset.sum_pair hvw]
      simp only [hcl_eq u hu_dom i j, hcl_eq v hv_dom i j, hcl_eq w hw_dom i j]
      dsimp only [cu, cv, cw]; omega
    -- Core 1-line kernel check for ANY two Boolean variables `f, g : Fin 5 → Option (Fin 2)`
    -- separating `{0, 1}` and omitting distinct edges of `{2, 3, 4}`!
    have htwo_contrad : ∀ (f0 f1 f2 f3 f4 g0 g1 g2 g3 g4 : Option (Fin 2)),
        optClash f0 f1 = true → optClash g0 g1 = true →
        ((if optClash f2 f3 = true then 1 else 0) + (if optClash f2 f4 = true then 1 else 0) +
          (if optClash f3 f4 = true then 1 else 0) = 2) →
        ((if optClash g2 g3 = true then 1 else 0) + (if optClash g2 g4 = true then 1 else 0) +
          (if optClash g3 g4 = true then 1 else 0) = 2) →
        (optClash f2 f3 = false → optClash g2 g3 = true) →
        (optClash f2 f4 = false → optClash g2 g4 = true) →
        (optClash f3 f4 = false → optClash g3 g4 = true) →
        (optClash f0 f2 = true ∧ optClash g0 g2 = true) ∨
        (optClash f0 f3 = true ∧ optClash g0 g3 = true) ∨
        (optClash f0 f4 = true ∧ optClash g0 g4 = true) ∨
        (optClash f1 f2 = true ∧ optClash g1 g2 = true) ∨
        (optClash f1 f3 = true ∧ optClash g1 g3 = true) ∨
        (optClash f1 f4 = true ∧ optClash g1 g4 = true) := by
      intro f0 f1 f2 f3 f4 g0 g1 g2 g3 g4 hf01 hg01 hft hgt h23 h24 h34
      have hcore : ∀ (a0 a1 a2 a3 a4 b0 b1 b2 b3 b4 : Fin 2),
          a0 ≠ a1 → b0 ≠ b1 →
          ((if a2 ≠ a3 then 1 else 0) + (if a2 ≠ a4 then 1 else 0) + (if a3 ≠ a4 then 1 else 0) = 2) →
          ((if b2 ≠ b3 then 1 else 0) + (if b2 ≠ b4 then 1 else 0) + (if b3 ≠ b4 then 1 else 0) = 2) →
          (a2 = a3 → b2 ≠ b3) → (a2 = a4 → b2 ≠ b4) → (a3 = a4 → b3 ≠ b4) →
          (a0 ≠ a2 ∧ b0 ≠ b2) ∨ (a0 ≠ a3 ∧ b0 ≠ b3) ∨ (a0 ≠ a4 ∧ b0 ≠ b4) ∨
          (a1 ≠ a2 ∧ b1 ≠ b2) ∨ (a1 ≠ a3 ∧ b1 ≠ b3) ∨ (a1 ≠ a4 ∧ b1 ≠ b4) := by decide
      cases f0 with | none => simp [optClash] at hf01 | some a0 =>
      cases f1 with | none => simp [optClash] at hf01 | some a1 =>
      cases g0 with | none => simp [optClash] at hg01 | some b0 =>
      cases g1 with | none => simp [optClash] at hg01 | some b1 =>
      cases f2 with | none => (simp [optClash] at hft; split_ifs at hft <;> omega) | some a2 =>
      cases f3 with | none => (simp [optClash] at hft; split_ifs at hft <;> omega) | some a3 =>
      cases f4 with | none => (simp [optClash] at hft; split_ifs at hft <;> omega) | some a4 =>
      cases g2 with | none => (simp [optClash] at hgt; split_ifs at hgt <;> omega) | some b2 =>
      cases g3 with | none => (simp [optClash] at hgt; split_ifs at hgt <;> omega) | some b3 =>
      cases g4 with | none => (simp [optClash] at hgt; split_ifs at hgt <;> omega) | some b4 =>
      simp only [optClash, decide_eq_true_eq, decide_eq_false_iff_not, not_not] at *
      exact hcore a0 a1 a2 a3 a4 b0 b1 b2 b3 b4 hf01 hg01 hft hgt h23 h24 h34
    have htri_u := optClash_triangle_le_two (cu 2) (cu 3) (cu 4)
    have htri_v := optClash_triangle_le_two (cv 2) (cv 3) (cv 4)
    have htri_w := optClash_triangle_le_two (cw 2) (cw 3) (cw 4)
    have hp23 : (if optClash (cu 2) (cu 3) = true then 1 else 0) +
        (if optClash (cv 2) (cv 3) = true then 1 else 0) +
        (if optClash (cw 2) (cw 3) = true then 1 else 0) = 2 := by simpa [distK23] using hpair 2 3
    have hp24 : (if optClash (cu 2) (cu 4) = true then 1 else 0) +
        (if optClash (cv 2) (cv 4) = true then 1 else 0) +
        (if optClash (cw 2) (cw 4) = true then 1 else 0) = 2 := by simpa [distK23] using hpair 2 4
    have hp34 : (if optClash (cu 3) (cu 4) = true then 1 else 0) +
        (if optClash (cv 3) (cv 4) = true then 1 else 0) +
        (if optClash (cw 3) (cw 4) = true then 1 else 0) = 2 := by simpa [distK23] using hpair 3 4
    have hp01 : (if optClash (cu 0) (cu 1) = true then 1 else 0) +
        (if optClash (cv 0) (cv 1) = true then 1 else 0) +
        (if optClash (cw 0) (cw 1) = true then 1 else 0) = 2 := by simpa [distK23] using hpair 0 1
    have hut : (if optClash (cu 2) (cu 3) = true then 1 else 0) +
        (if optClash (cu 2) (cu 4) = true then 1 else 0) +
        (if optClash (cu 3) (cu 4) = true then 1 else 0) = 2 := by omega
    have hvt : (if optClash (cv 2) (cv 3) = true then 1 else 0) +
        (if optClash (cv 2) (cv 4) = true then 1 else 0) +
        (if optClash (cv 3) (cv 4) = true then 1 else 0) = 2 := by omega
    have hwt : (if optClash (cw 2) (cw 3) = true then 1 else 0) +
        (if optClash (cw 2) (cw 4) = true then 1 else 0) +
        (if optClash (cw 3) (cw 4) = true then 1 else 0) = 2 := by omega
    have hcross_eq1 : ∀ (i j : Fin 5), i.val < 2 → 2 ≤ j.val →
        (if optClash (cu i) (cu j) = true then 1 else 0) +
        (if optClash (cv i) (cv j) = true then 1 else 0) +
        (if optClash (cw i) (cw j) = true then 1 else 0) = 1 := by
      intro i j hi hj
      have hne : i ≠ j := fun h => by subst h; omega
      simpa [distK23, hne, hi, hj] using hpair i j
    have hkill : ∀ (f g : Fin 5 → Option (Fin 2)),
        ((f = cu ∧ g = cv) ∨ (f = cu ∧ g = cw) ∨ (f = cv ∧ g = cw)) →
        ((optClash (f 0) (f 2) = true ∧ optClash (g 0) (g 2) = true) ∨
         (optClash (f 0) (f 3) = true ∧ optClash (g 0) (g 3) = true) ∨
         (optClash (f 0) (f 4) = true ∧ optClash (g 0) (g 4) = true) ∨
         (optClash (f 1) (f 2) = true ∧ optClash (g 1) (g 2) = true) ∨
         (optClash (f 1) (f 3) = true ∧ optClash (g 1) (g 3) = true) ∨
         (optClash (f 1) (f 4) = true ∧ optClash (g 1) (g 4) = true)) → False := by
      rintro f g (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
        (⟨a, b⟩ | ⟨a, b⟩ | ⟨a, b⟩ | ⟨a, b⟩ | ⟨a, b⟩ | ⟨a, b⟩)
      · have h := hcross_eq1 0 2 (by decide) (by decide); simp [a, b] at h; split_ifs at h <;> omega
      · have h := hcross_eq1 0 3 (by decide) (by decide); simp [a, b] at h; split_ifs at h <;> omega
      · have h := hcross_eq1 0 4 (by decide) (by decide); simp [a, b] at h; split_ifs at h <;> omega
      · have h := hcross_eq1 1 2 (by decide) (by decide); simp [a, b] at h; split_ifs at h <;> omega
      · have h := hcross_eq1 1 3 (by decide) (by decide); simp [a, b] at h; split_ifs at h <;> omega
      · have h := hcross_eq1 1 4 (by decide) (by decide); simp [a, b] at h; split_ifs at h <;> omega
      · have h := hcross_eq1 0 2 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 0 3 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 0 4 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 1 2 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 1 3 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 1 4 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 0 2 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 0 3 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 0 4 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 1 2 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 1 3 (by decide) (by decide); simp [a, b] at h
      · have h := hcross_eq1 1 4 (by decide) (by decide); simp [a, b] at h
    cases hu01 : optClash (cu 0) (cu 1) <;> cases hv01 : optClash (cv 0) (cv 1) <;>
      cases hw01 : optClash (cw 0) (cw 1)
    all_goals try (simp [hu01, hv01, hw01] at hp01; done)
    · exact hkill cv cw (Or.inr (Or.inr ⟨rfl, rfl⟩))
        (htwo_contrad _ _ _ _ _ _ _ _ _ _ hv01 hw01 hvt hwt
          (fun h => by cases h' : optClash (cw 2) (cw 3) with | false => (simp [h, h'] at hp23; split_ifs at hp23 <;> omega) | true => rfl)
          (fun h => by cases h' : optClash (cw 2) (cw 4) with | false => (simp [h, h'] at hp24; split_ifs at hp24 <;> omega) | true => rfl)
          (fun h => by cases h' : optClash (cw 3) (cw 4) with | false => (simp [h, h'] at hp34; split_ifs at hp34 <;> omega) | true => rfl))
    · exact hkill cu cw (Or.inr (Or.inl ⟨rfl, rfl⟩))
        (htwo_contrad _ _ _ _ _ _ _ _ _ _ hu01 hw01 hut hwt
          (fun h => by cases h' : optClash (cw 2) (cw 3) with | false => (simp [h, h'] at hp23; split_ifs at hp23 <;> omega) | true => rfl)
          (fun h => by cases h' : optClash (cw 2) (cw 4) with | false => (simp [h, h'] at hp24; split_ifs at hp24 <;> omega) | true => rfl)
          (fun h => by cases h' : optClash (cw 3) (cw 4) with | false => (simp [h, h'] at hp34; split_ifs at hp34 <;> omega) | true => rfl))
    · exact hkill cu cv (Or.inl ⟨rfl, rfl⟩)
        (htwo_contrad _ _ _ _ _ _ _ _ _ _ hu01 hv01 hut hvt
          (fun h => by cases h' : optClash (cv 2) (cv 3) with | false => (simp [h, h'] at hp23; split_ifs at hp23 <;> omega) | true => rfl)
          (fun h => by cases h' : optClash (cv 2) (cv 4) with | false => (simp [h, h'] at hp24; split_ifs at hp24 <;> omega) | true => rfl)
          (fun h => by cases h' : optClash (cv 3) (cv 4) with | false => (simp [h, h'] at hp34; split_ifs at hp34 <;> omega) | true => rfl))

end ExactnessProof

/-! ### 5. Step 3: `F_K23` Is NOT Matching Lean (Explicit Matching Autarky & Strict Tight Subset) -/

/-- Explicit nonempty matching autarky `φ = ⟨v₃ ↦ 1, v₄ ↦ 0⟩` matching `{(v₃, C₂), (v₄, C₃)}`. -/
def F_K23_matchingAutarky : F_K23.NonemptyMatchingAutarky where
  assign := fun (v : Fin 4) =>
    match v.val with
    | 2 => some (1 : Fin 2)
    | 3 => some (0 : Fin 2)
    | _ => none
  nonempty := ⟨(2 : Fin 4), rfl⟩
  matchVar := fun i =>
    if i = 2 then (2 : Fin 4) else (3 : Fin 4)
  sat_touched := by
    intro i ⟨(v : Fin 4), hv1, hv2⟩
    fin_cases i
    · fin_cases v <;> simp [F_K23] at hv1 hv2
    · fin_cases v <;> simp [F_K23] at hv1 hv2
    · exact ⟨(1 : Fin 2), (0 : Fin 2), rfl, rfl, by intro h; cases h⟩
    · exact ⟨(0 : Fin 2), (1 : Fin 2), rfl, rfl, by intro h; cases h⟩
    · fin_cases v <;> simp [F_K23] at hv1 hv2
  cap_bound := by
    intro (v : Fin 4)
    fin_cases v <;> decide

theorem F_K23_not_matchingLean : ¬ F_K23.isMatchingLean :=
  fun h => h.false F_K23_matchingAutarky

/-- Strict nonempty tight sub-clause-set `S = {C₀, C₁, C₄}` with `δ(S) = 3 - 2 = 1 = δ(F_K23)`. -/
theorem F_K23_strict_tight_subset :
    let S : Finset (Fin 5) := {0, 1, 4}
    S.Nonempty ∧ S ⊂ Finset.univ ∧ F_K23.subDeficiency S = F_K23.deficiency := by
  refine ⟨by decide, ?_, by decide⟩
  rw [Finset.ssubset_iff_subset_ne]
  exact ⟨Finset.subset_univ _, by decide⟩

/-! ### 6. Main Theorem: Disproof of Kullmann Conjecture 8.3 / Conjecture 2.7.3 -/

/-- **Main Theorem (`PROOF.md` — Disproof of Kullmann `TR07-055` Rev. 1 Conjecture 8.3 /
`arXiv:1103.3693v1` Conjecture 2.7.3):**
There exists a connected finite graph `G` (`K_{2,3}` on 5 vertices) and an **exact** Boolean
clause-set `F` (`F_K23`, clause-distinct, hitting, pure-variable-free, `δ(F) = 1`) whose conflict
matrix equals the graph distance matrix `D(G)` (`CM(F) = G.dist`), yet `F` is **not** matching lean
(witnessed both by an explicit nonempty matching autarky and by a strict nonempty tight
sub-clause-set `S ⊂ F` with `δ(S) = δ(F)`). -/
theorem kullmann_conj83_disproof :
    K23.Connected ∧
    F_K23.isBoolean ∧
    F_K23.clauseDistinct ∧
    F_K23.isHitting ∧
    F_K23.noPureVars ∧
    (∀ i j : Fin 5, F_K23.conflictMatrix i j = K23.dist i j) ∧
    F_K23.deficiency = 1 ∧
    F_K23.isExact ∧
    ¬ F_K23.isMatchingLean :=
  ⟨K23_connected, F_K23_isBoolean, F_K23_clauseDistinct, F_K23_isHitting, F_K23_noPureVars,
   F_K23_conflictMatrix_eq_K23_dist, F_K23_deficiency, F_K23_exact, F_K23_not_matchingLean⟩

end OpenMath.Kullmann2008MatchingLean
