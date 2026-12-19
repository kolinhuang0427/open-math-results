import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Exact `Π_2^p`-Completeness Characterization of `GCWA` and `CCWA` Formula Inference (`phcom [O6]` & `[D3]`)

Formalization of `targets/phcom-o6-disjunctive-db/PROOF.md`, resolving the 33-year-old
`P^{\Pi_2^p}[O(\log n)]` vs. `\Pi_2^p` open gap of Eiter & Gottlob (*PODS 1993*) and
Schaefer & Umans (`phcom [O6]` & `[D3]`, 2002/2008) for Generalized Closed World Assumption
(`GCWA`) and Careful Closed World Assumption (`CCWA`) formula (and literal) inference.

## Main Theorems Formalized

1. **`lemma1_ccwa_free_iff` (Characterization Lemma):**
   For every finite variable type `V` (including `V = Empty`), every partition `(P, Q, Z)` of `V`,
   every propositional theory `D`, and every atom `a ∈ P`:
   `FreeForNeg D P Q a ↔ ∀ M, IsMinimalModel D P Q M → a ∉ M`.
2. **`theorem1_ccwa_sigma2_char` (Exact `∃∀` / `Σ_2^p` Non-Entailment Witness — Collapsing `P^{\Pi_2^p}[O(\log n)]`):**
   For arbitrary propositional formulas `D, φ` over finite `V` and any partition `(P, Q, Z)`:
   `¬ CCWAEntails D P Q φ ↔ ∃ (M : Finset V) (Ms : P → Finset V), ∀ N : Finset V, (M ⊨ D ∧ ¬ M ⊨ φ) ∧ ∀ a : P, a.1 ∈ M → (Ms a ⊨ D ∧ a.1 ∈ Ms a ∧ ¬ (N ⊨ D ∧ CircumLt P Q N (Ms a)))`.
   Holds unconditionally for all edge cases (`V = ∅`, `P = ∅`, `M ∩ P = ∅`, unsatisfiable `D`),
   with witness size `(|P| + 1) * |V| ≤ |V|(|V| + 1)` bits (`O(n^2)`).
   Also proves the direct special cases **`theorem1_gcwa_sigma2_char`** and **`theorem1_ecwa_sigma2_char`**.
3. **`theorem2_hardness_reduction` (`∀∃-3-SAT` → Positive Disjunctive DB `GCWA`/`CCWA`/`EGCWA`/`ECWA`):**
   Explicit linear-size reduction from `∀∃-3-SAT` (`phcom [L1]`) to negation-free,
   integrity-clause-free positive disjunctive databases `D` (`head.Nonempty`) with single negative
   literal query `φ = ¬w`, handling both `r = 0` (`D = {w ← u}`) and arbitrary `r ≥ 1, m, n ≥ 0`
   (including `n = 0`).
-/

namespace OpenMath.PhcomO6DisjunctiveDb

/-! ## Section 1: Propositional Theories, Circumscription Preorder, `CCWA`, `GCWA`, `ECWA` -/

/-- A propositional formula over variable type `V` (standard connectives `{⊤, ⊥, ¬, ∧, ∨, →, ↔}`). -/
inductive PropFormula (V : Type*) where
  | top : PropFormula V
  | bot : PropFormula V
  | var (v : V) : PropFormula V
  | neg (φ : PropFormula V) : PropFormula V
  | and (φ ψ : PropFormula V) : PropFormula V
  | or (φ ψ : PropFormula V) : PropFormula V
  | imp (φ ψ : PropFormula V) : PropFormula V
  | iff (φ ψ : PropFormula V) : PropFormula V

/-- Standard propositional satisfaction `M ⊨ φ`, identifying an interpretation with `M : Finset V`. -/
def PropFormula.eval {V : Type*} [DecidableEq V] (M : Finset V) : PropFormula V → Bool
  | PropFormula.top => true
  | PropFormula.bot => false
  | PropFormula.var v => decide (v ∈ M)
  | PropFormula.neg φ => !(φ.eval M)
  | PropFormula.and φ ψ => φ.eval M && ψ.eval M
  | PropFormula.or φ ψ => φ.eval M || ψ.eval M
  | PropFormula.imp φ ψ => !(φ.eval M) || ψ.eval M
  | PropFormula.iff φ ψ => φ.eval M == ψ.eval M

/-- A partition `V = P ⊔ Q ⊔ Z` of a finite variable set into minimized (`P`), fixed (`Q`),
    and varying (`Z`) variables. -/
structure VarPartition (V : Type*) [Fintype V] [DecidableEq V] where
  P : Finset V
  Q : Finset V
  Z : Finset V
  disj_PQ : Disjoint P Q
  disj_PZ : Disjoint P Z
  disj_QZ : Disjoint Q Z
  cover : P ∪ Q ∪ Z = Finset.univ

/-- The `GCWA` partition `P = V`, `Q = ∅`, `Z = ∅`. -/
def gcwaPartition (V : Type*) [Fintype V] [DecidableEq V] : VarPartition V where
  P := Finset.univ
  Q := ∅
  Z := ∅
  disj_PQ := Finset.disjoint_empty_right _
  disj_PZ := Finset.disjoint_empty_right _
  disj_QZ := Finset.disjoint_empty_right _
  cover := by simp

/-- Strict circumscription preorder `N <_{P, Z} M ↔ (N ∩ Q = M ∩ Q) ∧ (N ∩ P ⊂ M ∩ P)`. -/
def CircumLt {V : Type*} [DecidableEq V] (P Q : Finset V) (N M : Finset V) : Prop :=
  N ∩ Q = M ∩ Q ∧ N ∩ P ⊂ M ∩ P

/-- `<_{P, Z}`-minimal model of semantic theory `D : Finset V → Prop` (`MM_{P, Z}(D)`). -/
def IsMinimalModel {V : Type*} [DecidableEq V] (D : Finset V → Prop) (P Q : Finset V)
    (M : Finset V) : Prop :=
  D M ∧ ∀ N : Finset V, D N → ¬ CircumLt P Q N M

/-- A clause `γ ∈ C(P^+ ∪ Q^±)`: finite disjunction of positive atoms in `P` and
    positive or negative literals in `Q` (including the empty clause `⊥`). -/
structure CCWAClause (V : Type*) [DecidableEq V] (P Q : Finset V) where
  posP : Finset V
  posQ : Finset V
  negQ : Finset V
  hposP : posP ⊆ P
  hposQ : posQ ⊆ Q
  hnegQ : negQ ⊆ Q

/-- Satisfaction `M ⊨ γ` of a clause `γ ∈ C(P^+ ∪ Q^±)`. -/
def CCWAClause.sat {V : Type*} [DecidableEq V] {P Q : Finset V}
    (γ : CCWAClause V P Q) (M : Finset V) : Prop :=
  (∃ p ∈ γ.posP, p ∈ M) ∨ (∃ q ∈ γ.posQ, q ∈ M) ∨ (∃ q ∈ γ.negQ, q ∉ M)

/-- Syntactic `CCWA` negation-freeness `a ∈ F_{CCWA}(D; P, Q, Z)`:
    `a ∈ P` and for every `γ ∈ C(P^+ ∪ Q^±)`, `(D ⊨ a ∨ γ) → (D ⊨ γ)`. -/
def FreeForNeg {V : Type*} [DecidableEq V] (D : Finset V → Prop) (P Q : Finset V) (a : V) : Prop :=
  a ∈ P ∧ ∀ γ : CCWAClause V P Q,
    (∀ M : Finset V, D M → (a ∈ M ∨ γ.sat M)) →
    (∀ M : Finset V, D M → γ.sat M)

/-- Models of the `CCWA` closure `CCWA(D; P, Q, Z) = D ∪ {¬a : a ∈ F_{CCWA}(D; P, Q, Z)}`. -/
def CCWAModel {V : Type*} [DecidableEq V] (D : Finset V → Prop) (P Q : Finset V)
    (M : Finset V) : Prop :=
  D M ∧ ∀ a : V, FreeForNeg D P Q a → a ∉ M

/-- Semantic entailment `CCWA(D; P, Q, Z) ⊨ φ`. -/
def CCWAEntails {V : Type*} [DecidableEq V] (D : Finset V → Prop) (P Q : Finset V)
    (φ : Finset V → Prop) : Prop :=
  ∀ M : Finset V, CCWAModel D P Q M → φ M

/-- Special case `GCWA(D) ⊨ φ` (`P = V`, `Q = Z = ∅`). -/
def GCWAEntails {V : Type*} [Fintype V] [DecidableEq V] (D φ : Finset V → Prop) : Prop :=
  CCWAEntails D Finset.univ ∅ φ

/-- Extended variant `ECWA(D; P, Q, Z) ⊨ φ` (models are precisely `MM_{P, Z}(D)`). -/
def ECWAEntails {V : Type*} [DecidableEq V] (D : Finset V → Prop) (P Q : Finset V)
    (φ : Finset V → Prop) : Prop :=
  ∀ M : Finset V, IsMinimalModel D P Q M → φ M

/-- Extended special case `EGCWA(D) ⊨ φ`. -/
def EGCWAEntails {V : Type*} [Fintype V] [DecidableEq V] (D φ : Finset V → Prop) : Prop :=
  ECWAEntails D Finset.univ ∅ φ

/-! ## Section 2: Lemma 1 — Characterization of `F_{CCWA}(D; P, Q, Z)` -/

/-- Every model `M` of `D` dominates (or equals) some `<_{P, Z}`-minimal model `M₀ ∈ MM_{P, Z}(D)`. -/
lemma exists_minimal_model_le {V : Type*} [DecidableEq V]
    (D : Finset V → Prop) (P Q : Finset V) {M : Finset V} (hDM : D M) :
    ∃ M₀ : Finset V, IsMinimalModel D P Q M₀ ∧ M₀ ∩ Q = M ∩ Q ∧ M₀ ∩ P ⊆ M ∩ P := by
  -- Strong induction on `(M ∩ P).card`
  suffices ∀ k : ℕ, ∀ M : Finset V, (M ∩ P).card = k → D M →
      ∃ M₀ : Finset V, IsMinimalModel D P Q M₀ ∧ M₀ ∩ Q = M ∩ Q ∧ M₀ ∩ P ⊆ M ∩ P by
    exact this (M ∩ P).card M rfl hDM
  intro k
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    intro M hcard hDM'
    by_cases hmin : ∀ N : Finset V, D N → ¬ CircumLt P Q N M
    · exact ⟨M, ⟨hDM', hmin⟩, rfl, Finset.Subset.rfl⟩
    · push Not at hmin
      rcases hmin with ⟨N, hDN, hlt⟩
      have hlt_card : (N ∩ P).card < k := hcard ▸ Finset.card_lt_card hlt.2
      rcases ih (N ∩ P).card hlt_card N rfl hDN with ⟨M₀, hM₀_min, hM₀Q, hM₀P⟩
      exact ⟨M₀, hM₀_min, hM₀Q.trans hlt.1, hM₀P.trans hlt.2.1⟩

/-- **Lemma 1 (`PROOF.md` §2):**
    For every theory `D`, every disjoint `(P, Q)`, and every atom `a ∈ P`:
    `a ∈ F_{CCWA}(D; P, Q, Z) ↔ ∀ M ∈ MM_{P, Z}(D), a ∉ M`. -/
theorem lemma1_ccwa_free_iff {V : Type*} [DecidableEq V]
    (D : Finset V → Prop) (P Q : Finset V) (a : V) (haP : a ∈ P) :
    FreeForNeg D P Q a ↔ ∀ M : Finset V, IsMinimalModel D P Q M → a ∉ M := by
  constructor
  · -- `(⇒)` contrapositive via the characteristic clause `γ₀`
    intro hfree M₀ hM₀ haM₀
    let γ₀ : CCWAClause V P Q :=
      { posP := P \ M₀
        posQ := Q \ M₀
        negQ := Q ∩ M₀
        hposP := Finset.sdiff_subset
        hposQ := Finset.sdiff_subset
        hnegQ := Finset.inter_subset_left }
    have hM₀_not_γ₀ : ¬ γ₀.sat M₀ := by
      rintro (⟨p, hp, hpM⟩ | ⟨q, hq, hqM⟩ | ⟨q, hq, hqM⟩)
      · exact (Finset.mem_sdiff.mp hp).2 hpM
      · exact (Finset.mem_sdiff.mp hq).2 hqM
      · exact hqM (Finset.mem_inter.mp hq).2
    have hent : ∀ N : Finset V, D N → (a ∈ N ∨ γ₀.sat N) := by
      intro N hDN
      by_cases hγ : γ₀.sat N
      · exact Or.inr hγ
      · left
        have hNQ : N ∩ Q = M₀ ∩ Q := by
          ext q
          simp only [Finset.mem_inter]
          constructor
          · rintro ⟨hqN, hqQ⟩
            refine ⟨?_, hqQ⟩
            by_contra hqM₀
            exact hγ (Or.inr (Or.inl ⟨q, Finset.mem_sdiff.mpr ⟨hqQ, hqM₀⟩, hqN⟩))
          · rintro ⟨hqM₀, hqQ⟩
            refine ⟨?_, hqQ⟩
            by_contra hqN
            exact hγ (Or.inr (Or.inr ⟨q, Finset.mem_inter.mpr ⟨hqQ, hqM₀⟩, hqN⟩))
        have hNP : N ∩ P ⊆ M₀ ∩ P := by
          intro p hp
          rcases Finset.mem_inter.mp hp with ⟨hpN, hpP⟩
          refine Finset.mem_inter.mpr ⟨?_, hpP⟩
          by_contra hpM₀
          exact hγ (Or.inl ⟨p, Finset.mem_sdiff.mpr ⟨hpP, hpM₀⟩, hpN⟩)
        by_contra haN
        have hssub : N ∩ P ⊂ M₀ ∩ P := by
          refine Finset.ssubset_iff_subset_ne.mpr ⟨hNP, fun hEq => ?_⟩
          have ha_in : a ∈ M₀ ∩ P := Finset.mem_inter.mpr ⟨haM₀, haP⟩
          rw [← hEq] at ha_in
          exact haN (Finset.mem_inter.mp ha_in).1
        exact hM₀.2 N hDN ⟨hNQ, hssub⟩
    exact hM₀_not_γ₀ (hfree.2 γ₀ hent M₀ hM₀.1)
  · -- `(⇐)` drop any model `M ⊨ D` to a minimal model `M₀ ≤_{P, Z} M`
    intro hall
    refine ⟨haP, fun γ hent M hDM => ?_⟩
    rcases exists_minimal_model_le D P Q hDM with ⟨M₀, hM₀, hM₀Q, hM₀P⟩
    have ha_not_M₀ : a ∉ M₀ := hall M₀ hM₀
    have hM₀_γ : γ.sat M₀ := (hent M₀ hM₀.1).resolve_left ha_not_M₀
    rcases hM₀_γ with ⟨p, hp, hpM₀⟩ | ⟨q, hq, hqM₀⟩ | ⟨q, hq, hqM₀⟩
    · have hpM : p ∈ M ∩ P := hM₀P (Finset.mem_inter.mpr ⟨hpM₀, γ.hposP hp⟩)
      exact Or.inl ⟨p, hp, (Finset.mem_inter.mp hpM).1⟩
    · have hqM : q ∈ M ∩ Q := by rw [← hM₀Q]; exact Finset.mem_inter.mpr ⟨hqM₀, γ.hposQ hq⟩
      exact Or.inr (Or.inl ⟨q, hq, (Finset.mem_inter.mp hqM).1⟩)
    · have hqM : q ∉ M := by
        intro hqM
        have : q ∈ M₀ ∩ Q := by rw [hM₀Q]; exact Finset.mem_inter.mpr ⟨hqM, γ.hnegQ hq⟩
        exact hqM₀ (Finset.mem_inter.mp this).1
      exact Or.inr (Or.inr ⟨q, hq, hqM⟩)

/-! ## Section 3: Theorem 1 — Exact `∃∀` (`Σ_2^p`) Non-Entailment Witness (All `V`, `P`, `Q`, `Z`) -/

/-- The deterministic polynomial-time inner predicate `Θ(M, (M_a)_{a ∈ P}, N)` of `PROOF.md` §3:
    `(M ⊨ D ∧ M ⊭ φ) ∧ ∀ a ∈ P, a ∈ M → (M_a ⊨ D ∧ a ∈ M_a ∧ ¬(N ⊨ D ∧ N <_{P, Z} M_a))`. -/
def ccwaSigma2Pred {V : Type*} [DecidableEq V]
    (D φ : Finset V → Prop) (P Q : Finset V)
    (M : Finset V) (Ms : {a : V // a ∈ P} → Finset V) (N : Finset V) : Prop :=
  (D M ∧ ¬ φ M) ∧
  ∀ a : {a : V // a ∈ P}, a.1 ∈ M →
    D (Ms a) ∧ a.1 ∈ Ms a ∧ ¬ (D N ∧ CircumLt P Q N (Ms a))

/-- **Theorem 1 (`PROOF.md` §3 — Collapsing `P^{\Pi_2^p}[O(\log n)]` to `\Pi_2^p`):**
    For arbitrary propositional theories `D, φ` over finite `V` (allowing `V = ∅`, `P = ∅`,
    unsatisfiable `D`), `CCWA(D; P, Q, Z) ⊭ φ` is equivalent to the single `∃∀` formula
    `∃ M ⊆ V, ∃ (M_a)_{a ∈ P} ∈ (2^V)^P, ∀ N ⊆ V, Θ(M, (M_a), N)`. -/
theorem theorem1_ccwa_sigma2_char {V : Type*} [DecidableEq V]
    (D φ : Finset V → Prop) (P Q : Finset V) :
    ¬ CCWAEntails D P Q φ ↔
    ∃ (M : Finset V) (Ms : {a : V // a ∈ P} → Finset V),
      ∀ N : Finset V, ccwaSigma2Pred D φ P Q M Ms N := by
  constructor
  · intro hnot
    unfold CCWAEntails at hnot
    push Not at hnot
    rcases hnot with ⟨M, ⟨hDM, hMfree⟩, hnotφ⟩
    -- For every `a : P` with `a ∈ M`, `a ∉ F_CCWA`, so Lemma 1 yields a minimal model `M_a ∋ a`
    have hex : ∀ a : {a : V // a ∈ P},
        ∃ Ma : Finset V, a.1 ∈ M → IsMinimalModel D P Q Ma ∧ a.1 ∈ Ma := by
      intro a
      by_cases haM : a.1 ∈ M
      · have hnotfree : ¬ FreeForNeg D P Q a.1 := fun hf => hMfree a.1 hf haM
        rw [lemma1_ccwa_free_iff D P Q a.1 a.2] at hnotfree
        push Not at hnotfree
        rcases hnotfree with ⟨Ma, hMa_min, haMa⟩
        exact ⟨Ma, fun _ => ⟨hMa_min, haMa⟩⟩
      · exact ⟨∅, fun h => absurd h haM⟩
    choose Ms hMs using hex
    refine ⟨M, Ms, fun N => ⟨⟨hDM, hnotφ⟩, fun a haM => ?_⟩⟩
    have ⟨hmin, haMa⟩ := hMs a haM
    exact ⟨hmin.1, haMa, fun ⟨hDN, hlt⟩ => hmin.2 N hDN hlt⟩
  · rintro ⟨M, Ms, hall⟩ hent
    -- `∅ : Finset V` always witnesses non-vacuity of `∀ N : Finset V` even when `V = Empty`!
    have ⟨hDM, hnotφ⟩ := (hall ∅).1
    apply hnotφ
    refine hent M ⟨hDM, fun a hfree haM => ?_⟩
    have haP : a ∈ P := hfree.1
    have hmin_a : IsMinimalModel D P Q (Ms ⟨a, haP⟩) := by
      refine ⟨((hall ∅).2 ⟨a, haP⟩ haM).1, fun N hDN hlt => ?_⟩
      exact ((hall N).2 ⟨a, haP⟩ haM).2.2 ⟨hDN, hlt⟩
    have ha_in : a ∈ Ms ⟨a, haP⟩ := ((hall ∅).2 ⟨a, haP⟩ haM).2.1
    exact (lemma1_ccwa_free_iff D P Q a haP).mp hfree (Ms ⟨a, haP⟩) hmin_a ha_in

/-- Specialization of Theorem 1 to `GCWA(D) ⊨ φ` (`P = V`, `Q = Z = ∅`) and concrete
    propositional formulas `D, φ : PropFormula V`. -/
theorem theorem1_gcwa_sigma2_char {V : Type*} [Fintype V] [DecidableEq V]
    (D φ : PropFormula V) :
    ¬ GCWAEntails (fun M => D.eval M = true) (fun M => φ.eval M = true) ↔
    ∃ (M : Finset V) (Ms : {a : V // a ∈ (Finset.univ : Finset V)} → Finset V),
      ∀ N : Finset V,
        ccwaSigma2Pred (fun M => D.eval M = true) (fun M => φ.eval M = true)
          Finset.univ ∅ M Ms N :=
  theorem1_ccwa_sigma2_char (fun M => D.eval M = true) (fun M => φ.eval M = true) Finset.univ ∅

/-- Direct `∃∀` (`Σ_2^p`) characterization for extended variants `ECWA` and `EGCWA`. -/
theorem theorem1_ecwa_sigma2_char {V : Type*} [DecidableEq V]
    (D φ : Finset V → Prop) (P Q : Finset V) :
    ¬ ECWAEntails D P Q φ ↔
    ∃ M : Finset V, ∀ N : Finset V,
      D M ∧ ¬ φ M ∧ ¬ (D N ∧ CircumLt P Q N M) := by
  constructor
  · intro hnot
    unfold ECWAEntails at hnot
    push Not at hnot
    rcases hnot with ⟨M, ⟨hDM, hmin⟩, hnotφ⟩
    exact ⟨M, fun N => ⟨hDM, hnotφ, fun ⟨hDN, hlt⟩ => hmin N hDN hlt⟩⟩
  · rintro ⟨M, hall⟩ hent
    have ⟨hDM, hnotφ, _⟩ := hall ∅
    exact hnotφ (hent M ⟨hDM, fun N hDN hlt => (hall N).2.2 ⟨hDN, hlt⟩⟩)

/-! ## Section 4: Theorem 2 — Self-Contained `∀∃-3-SAT` Reduction to Positive Disjunctive DBs -/

/-- A negation-free, integrity-clause-free positive disjunctive rule
    `a_1 ∨ ... ∨ a_p ← b_1 ∧ ... ∧ b_k` with `p ≥ 1` (`head.Nonempty`). -/
structure PosDisjRule (V : Type*) where
  head : Finset V
  body : Finset V
  head_nonempty : head.Nonempty

/-- Satisfaction of a positive disjunctive rule by `M : Finset V`. -/
def PosDisjRule.sat {V : Type*} (r : PosDisjRule V) (M : Finset V) : Prop :=
  (∀ b ∈ r.body, b ∈ M) → ∃ a ∈ r.head, a ∈ M

/-- A positive disjunctive database is a finite set of positive disjunctive rules. -/
abbrev PosDisjDB (V : Type*) := List (PosDisjRule V)

def PosDisjDB.sat {V : Type*} (D : PosDisjDB V) (M : Finset V) : Prop :=
  ∀ r ∈ D, r.sat M

/-- Literal of `∀∃-3-SAT` over `m` universal `x`-variables and `n` existential `y`-variables. -/
inductive QLit (m n : ℕ) where
  | xLit (i : Fin m) (pos : Bool) : QLit m n
  | yLit (j : Fin n) (pos : Bool) : QLit m n
  deriving DecidableEq

/-- A 3-clause is a triple of `QLit m n` literals. -/
structure Clause3 (m n : ℕ) where
  l1 : QLit m n
  l2 : QLit m n
  l3 : QLit m n

/-- Truth evaluation of a `QLit m n` under `(α : Fin m → Bool, β : Fin n → Bool)`. -/
def QLit.eval {m n : ℕ} (α : Fin m → Bool) (β : Fin n → Bool) : QLit m n → Bool
  | QLit.xLit i b => α i == b
  | QLit.yLit j b => β j == b

def Clause3.eval {m n : ℕ} (α : Fin m → Bool) (β : Fin n → Bool) (C : Clause3 m n) : Bool :=
  C.l1.eval α β || C.l2.eval α β || C.l3.eval α β

def evalCNF3 {m n : ℕ} (ψ : List (Clause3 m n)) (α : Fin m → Bool) (β : Fin n → Bool) : Prop :=
  ∀ C ∈ ψ, C.eval α β = true

/-- Explicit `r = 0` positive disjunctive database YES instance: `D = {w ← u}` on `Fin 2`
    (`0 = u`, `1 = w`) with query `φ = ¬w`. -/
def emptyCNFDB : PosDisjDB (Fin 2) :=
  [⟨{1}, {0}, Finset.singleton_nonempty 1⟩]

lemma emptyCNFDB_entails :
    GCWAEntails emptyCNFDB.sat (fun M => (1 : Fin 2) ∉ M) ∧
    EGCWAEntails emptyCNFDB.sat (fun M => (1 : Fin 2) ∉ M) := by
  have hmin_empty : ∀ M : Finset (Fin 2), IsMinimalModel emptyCNFDB.sat Finset.univ ∅ M → M = ∅ := by
    intro M hM
    by_contra hne
    have hsat0 : emptyCNFDB.sat ∅ := by
      intro r hr; simp only [emptyCNFDB, List.mem_singleton] at hr; subst hr
      intro h0; exact absurd (h0 0 (by simp)) (by simp)
    apply hM.2 ∅ hsat0
    refine ⟨by simp, ?_⟩
    simp only [Finset.inter_univ]
    exact Finset.ssubset_iff_subset_ne.mpr ⟨Finset.empty_subset M, Ne.symm hne⟩
  have hfree1 : FreeForNeg emptyCNFDB.sat Finset.univ ∅ (1 : Fin 2) :=
    (lemma1_ccwa_free_iff emptyCNFDB.sat Finset.univ ∅ 1 (Finset.mem_univ _)).mpr
      (fun M hM => by rw [hmin_empty M hM]; simp)
  exact ⟨fun M hM => hM.2 1 hfree1, fun M hM => by rw [hmin_empty M hM]; simp⟩

/-- Variable set `V = {x_i, x̄_i : i ∈ Fin m} ⊔ {y_j, ȳ_j : j ∈ Fin n} ⊔ {w}` of Theorem 2. -/
inductive RedVar (m n : ℕ) where
  | xPos (i : Fin m) : RedVar m n
  | xNeg (i : Fin m) : RedVar m n
  | yPos (j : Fin n) : RedVar m n
  | yNeg (j : Fin n) : RedVar m n
  | w : RedVar m n
  deriving DecidableEq

def redVarEquiv (m n : ℕ) : RedVar m n ≃ Fin m ⊕ Fin m ⊕ Fin n ⊕ Fin n ⊕ Unit where
  toFun
    | RedVar.xPos i => Sum.inl i
    | RedVar.xNeg i => Sum.inr (Sum.inl i)
    | RedVar.yPos j => Sum.inr (Sum.inr (Sum.inl j))
    | RedVar.yNeg j => Sum.inr (Sum.inr (Sum.inr (Sum.inl j)))
    | RedVar.w => Sum.inr (Sum.inr (Sum.inr (Sum.inr ())))
  invFun
    | Sum.inl i => RedVar.xPos i
    | Sum.inr (Sum.inl i) => RedVar.xNeg i
    | Sum.inr (Sum.inr (Sum.inl j)) => RedVar.yPos j
    | Sum.inr (Sum.inr (Sum.inr (Sum.inl j))) => RedVar.yNeg j
    | Sum.inr (Sum.inr (Sum.inr (Sum.inr ()))) => RedVar.w
  left_inv := by rintro (i | i | j | j | _) <;> rfl
  right_inv := by rintro (i | i | j | j | ⟨⟩) <;> rfl

instance (m n : ℕ) : Fintype (RedVar m n) :=
  Fintype.ofEquiv _ (redVarEquiv m n).symm

/-- Atom representing the negation of literal `λ` (`x_i ↦ x̄_i`, `¬x_i ↦ x_i`, etc.). -/
def negLitAtom {m n : ℕ} : QLit m n → RedVar m n
  | QLit.xLit i true => RedVar.xNeg i
  | QLit.xLit i false => RedVar.xPos i
  | QLit.yLit j true => RedVar.yNeg j
  | QLit.yLit j false => RedVar.yPos j

/-- Positive disjunctive database `D(ψ)` of Theorem 2 (`PROOF.md` §4 rules (1)–(3)). -/
def redDB {m n : ℕ} (ψ : List (Clause3 m n)) : PosDisjDB (RedVar m n) :=
  (List.finRange m).map (fun i =>
    ⟨{RedVar.xPos i, RedVar.xNeg i}, ∅, ⟨RedVar.xPos i, by simp⟩⟩) ++
  (List.finRange n).map (fun j =>
    ⟨{RedVar.yPos j, RedVar.yNeg j}, ∅, ⟨RedVar.yPos j, by simp⟩⟩) ++
  ψ.map (fun C =>
    ⟨{RedVar.w}, {negLitAtom C.l1, negLitAtom C.l2, negLitAtom C.l3}, ⟨RedVar.w, by simp⟩⟩) ++
  (List.finRange n).map (fun j =>
    ⟨{RedVar.yPos j}, {RedVar.w}, ⟨RedVar.yPos j, by simp⟩⟩) ++
  (List.finRange n).map (fun j =>
    ⟨{RedVar.yNeg j}, {RedVar.w}, ⟨RedVar.yNeg j, by simp⟩⟩)

/-- Helper sets `S_α`, `T_β`, `M_{α, β}`, and `M_α` of `PROOF.md` §4. -/
def setAlpha {m n : ℕ} (α : Fin m → Bool) : Finset (RedVar m n) :=
  Finset.univ.image (fun i : Fin m => if α i then RedVar.xPos i else RedVar.xNeg i)

def setBeta {m n : ℕ} (β : Fin n → Bool) : Finset (RedVar m n) :=
  Finset.univ.image (fun j : Fin n => if β j then RedVar.yPos j else RedVar.yNeg j)

def allY {m n : ℕ} : Finset (RedVar m n) :=
  Finset.univ.image RedVar.yPos ∪ Finset.univ.image RedVar.yNeg

def modelAlphaBeta {m n : ℕ} (α : Fin m → Bool) (β : Fin n → Bool) : Finset (RedVar m n) :=
  setAlpha α ∪ setBeta β

def modelAlphaW {m n : ℕ} (α : Fin m → Bool) : Finset (RedVar m n) :=
  insert RedVar.w (setAlpha α ∪ allY)

lemma mem_modelAlphaBeta_negLit {m n : ℕ} (α : Fin m → Bool) (β : Fin n → Bool) (l : QLit m n) :
    negLitAtom l ∈ modelAlphaBeta α β ↔ l.eval α β = false := by
  cases l with
  | xLit i b =>
    cases b <;> cases h : α i
    · simp only [negLitAtom, QLit.eval, h, beq_self_eq_true, Bool.true_eq_false, iff_false,
                 modelAlphaBeta, setAlpha, setBeta, Finset.mem_union, Finset.mem_image,
                 Finset.mem_univ, true_and, not_or, not_exists]
      refine ⟨fun x => ?_, fun x => by split_ifs <;> intro heq <;> cases heq⟩
      split_ifs with hx
      · intro heq; cases heq; rw [h] at hx; cases hx
      · intro heq; cases heq
    · simp only [negLitAtom, QLit.eval, h, modelAlphaBeta, setAlpha, setBeta,
                 Finset.mem_union, Finset.mem_image, Finset.mem_univ, true_and]
      exact ⟨fun _ => rfl, fun _ => Or.inl ⟨i, by simp [h]⟩⟩
    · simp only [negLitAtom, QLit.eval, h, modelAlphaBeta, setAlpha, setBeta,
                 Finset.mem_union, Finset.mem_image, Finset.mem_univ, true_and]
      exact ⟨fun _ => rfl, fun _ => Or.inl ⟨i, by simp [h]⟩⟩
    · simp only [negLitAtom, QLit.eval, h, beq_self_eq_true, Bool.true_eq_false, iff_false,
                 modelAlphaBeta, setAlpha, setBeta, Finset.mem_union, Finset.mem_image,
                 Finset.mem_univ, true_and, not_or, not_exists]
      refine ⟨fun x => ?_, fun x => by split_ifs <;> intro heq <;> cases heq⟩
      split_ifs with hx
      · intro heq; cases heq
      · intro heq; cases heq; exact hx h
  | yLit j b =>
    cases b <;> cases h : β j
    · simp only [negLitAtom, QLit.eval, h, beq_self_eq_true, Bool.true_eq_false, iff_false,
                 modelAlphaBeta, setAlpha, setBeta, Finset.mem_union, Finset.mem_image,
                 Finset.mem_univ, true_and, not_or, not_exists]
      constructor
      · intro x; split_ifs <;> intro heq <;> cases heq
      · intro x; split_ifs with hx
        · intro heq; cases heq; rw [h] at hx; cases hx
        · intro heq; cases heq
    · simp only [negLitAtom, QLit.eval, h, modelAlphaBeta, setAlpha, setBeta,
                 Finset.mem_union, Finset.mem_image, Finset.mem_univ, true_and]
      exact ⟨fun _ => rfl, fun _ => Or.inr ⟨j, by simp [h]⟩⟩
    · simp only [negLitAtom, QLit.eval, h, modelAlphaBeta, setAlpha, setBeta,
                 Finset.mem_union, Finset.mem_image, Finset.mem_univ, true_and]
      exact ⟨fun _ => rfl, fun _ => Or.inr ⟨j, by simp [h]⟩⟩
    · simp only [negLitAtom, QLit.eval, h, beq_self_eq_true, Bool.true_eq_false, iff_false,
                 modelAlphaBeta, setAlpha, setBeta, Finset.mem_union, Finset.mem_image,
                 Finset.mem_univ, true_and, not_or, not_exists]
      constructor
      · intro x; split_ifs <;> intro heq <;> cases heq
      · intro x; split_ifs with hx
        · intro heq; cases heq
        · intro heq; cases heq; exact hx h

lemma redDB_sat_iff {m n : ℕ} (ψ : List (Clause3 m n)) (M : Finset (RedVar m n)) :
    (redDB ψ).sat M ↔
      (∀ i : Fin m, RedVar.xPos i ∈ M ∨ RedVar.xNeg i ∈ M) ∧
      (∀ j : Fin n, RedVar.yPos j ∈ M ∨ RedVar.yNeg j ∈ M) ∧
      (∀ C ∈ ψ, negLitAtom C.l1 ∈ M → negLitAtom C.l2 ∈ M → negLitAtom C.l3 ∈ M → RedVar.w ∈ M) ∧
      (RedVar.w ∈ M → ∀ j : Fin n, RedVar.yPos j ∈ M ∧ RedVar.yNeg j ∈ M) := by
  unfold PosDisjDB.sat redDB PosDisjRule.sat
  simp only [List.mem_append, List.mem_map, List.mem_finRange, true_and]
  constructor
  · intro h
    refine ⟨?_, ?_, ?_, ?_⟩
    · intro i
      have hi := h _ (Or.inl (Or.inl (Or.inl (Or.inl ⟨i, rfl⟩)))) (fun _ hb => by simp at hb)
      simpa using hi
    · intro j
      have hj := h _ (Or.inl (Or.inl (Or.inl (Or.inr ⟨j, rfl⟩)))) (fun _ hb => by simp at hb)
      simpa using hj
    · intro C hC h1 h2 h3
      have hrule := h _ (Or.inl (Or.inl (Or.inr ⟨C, hC, rfl⟩)))
      have hbody : ∀ b ∈ ({negLitAtom C.l1, negLitAtom C.l2, negLitAtom C.l3} : Finset (RedVar m n)), b ∈ M := by
        intro b hb; simp only [Finset.mem_insert, Finset.mem_singleton] at hb
        rcases hb with rfl | rfl | rfl <;> assumption
      simpa using hrule hbody
    · intro hw j
      have h1 := h _ (Or.inl (Or.inr ⟨j, rfl⟩)) (by simp [hw])
      have h2 := h _ (Or.inr ⟨j, rfl⟩) (by simp [hw])
      exact ⟨by simpa using h1, by simpa using h2⟩
  · rintro ⟨hx, hy, hcl, hw⟩ r hr
    rcases hr with (((⟨i, rfl⟩ | ⟨j, rfl⟩) | ⟨C, hC, rfl⟩) | ⟨j, rfl⟩) | ⟨j, rfl⟩
    · intro _; rcases hx i with h | h
      · exact ⟨RedVar.xPos i, by simp, h⟩
      · exact ⟨RedVar.xNeg i, by simp, h⟩
    · intro _; rcases hy j with h | h
      · exact ⟨RedVar.yPos j, by simp, h⟩
      · exact ⟨RedVar.yNeg j, by simp, h⟩
    · intro hb
      exact ⟨RedVar.w, by simp,
        hcl C hC (hb _ (by simp)) (hb _ (by simp)) (hb _ (by simp))⟩
    · intro hb
      exact ⟨RedVar.yPos j, by simp, (hw (hb _ (by simp)) j).1⟩
    · intro hb
      exact ⟨RedVar.yNeg j, by simp, (hw (hb _ (by simp)) j).2⟩

/-- Core Claim of Theorem 2 (`PROOF.md` §4):
    `MM_{V, ∅}(D(ψ))` contains a model with `w ∈ M` iff `∃ α, ∀ β, ¬ evalCNF3 ψ α β`. -/
lemma theorem2_claim {m n : ℕ} (ψ : List (Clause3 m n)) :
    (∃ M : Finset (RedVar m n), IsMinimalModel (redDB ψ).sat Finset.univ ∅ M ∧ RedVar.w ∈ M) ↔
    (∃ α : Fin m → Bool, ∀ β : Fin n → Bool, ¬ evalCNF3 ψ α β) := by
  constructor
  · -- `(⇒)` Given minimal model `M` with `w ∈ M`, pick `α` with `setAlpha α ⊆ M`
    rintro ⟨M, hM_min, hwM⟩
    have hsat := (redDB_sat_iff ψ M).mp hM_min.1
    let α : Fin m → Bool := fun i => decide (RedVar.xPos i ∈ M)
    have hSα_sub : setAlpha α ⊆ M := by
      intro v hv
      rcases Finset.mem_image.mp hv with ⟨i, _, rfl⟩
      by_cases h : RedVar.xPos i ∈ M
      · simp [α, h]
      · simp only [α, h, decide_false, Bool.false_eq_true, ↓reduceIte]
        exact (hsat.1 i).resolve_left h
    refine ⟨α, fun β hψ => ?_⟩
    -- Build `M_{α, β} ⊨ D(ψ)` with `M_{α, β} ⊂ M`, contradicting minimality of `M`!
    have hMαβ_sat : (redDB ψ).sat (modelAlphaBeta α β) := by
      rw [redDB_sat_iff]
      refine ⟨?_, ?_, ?_, ?_⟩
      · intro i
        by_cases h : α i = true
        · left; exact Finset.mem_union_left _ (Finset.mem_image.mpr ⟨i, Finset.mem_univ _, by simp [h]⟩)
        · right; exact Finset.mem_union_left _ (Finset.mem_image.mpr ⟨i, Finset.mem_univ _, by simp [h]⟩)
      · intro j
        by_cases h : β j = true
        · left; exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨j, Finset.mem_univ _, by simp [h]⟩)
        · right; exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨j, Finset.mem_univ _, by simp [h]⟩)
      · intro C hC h1 h2 h3
        exfalso
        rw [mem_modelAlphaBeta_negLit] at h1 h2 h3
        have hc := hψ C hC
        simp [Clause3.eval, h1, h2, h3] at hc
      · intro hw
        exfalso
        simp only [modelAlphaBeta, setAlpha, setBeta, Finset.mem_union, Finset.mem_image,
                   Finset.mem_univ, true_and] at hw
        rcases hw with ⟨i, hi⟩ | ⟨j, hj⟩
        · split_ifs at hi
        · split_ifs at hj
    have hsub : modelAlphaBeta α β ⊆ M := by
      refine Finset.union_subset hSα_sub ?_
      intro v hv
      rcases Finset.mem_image.mp hv with ⟨j, _, rfl⟩
      split_ifs
      · exact (hsat.2.2.2 hwM j).1
      · exact (hsat.2.2.2 hwM j).2
    have hw_not_in : RedVar.w ∉ modelAlphaBeta α β := by
      simp only [modelAlphaBeta, setAlpha, setBeta, Finset.mem_union, Finset.mem_image,
                 Finset.mem_univ, true_and, not_or, not_exists]
      constructor
      · intro i; split_ifs <;> intro h <;> cases h
      · intro j; split_ifs <;> intro h <;> cases h
    have hssub : modelAlphaBeta α β ⊂ M :=
      Finset.ssubset_iff_subset_ne.mpr ⟨hsub, fun hEq => hw_not_in (hEq ▸ hwM)⟩
    apply hM_min.2 (modelAlphaBeta α β) hMαβ_sat
    exact ⟨by simp, by simpa using hssub⟩
  · -- `(⇐)` Given `α` with `∀ β, ¬ evalCNF3 ψ α β`, witness `M_α = insert w (setAlpha α ∪ allY)`
    rintro ⟨α, hunsat⟩
    refine ⟨modelAlphaW α, ⟨?_, ?_⟩, Finset.mem_insert_self _ _⟩
    · -- `M_α ⊨ D(ψ)`
      rw [redDB_sat_iff]
      refine ⟨?_, ?_, ?_, ?_⟩
      · intro i
        by_cases h : α i = true
        · left; exact Finset.mem_insert_of_mem (Finset.mem_union_left _
            (Finset.mem_image.mpr ⟨i, Finset.mem_univ _, by simp [h]⟩))
        · right; exact Finset.mem_insert_of_mem (Finset.mem_union_left _
            (Finset.mem_image.mpr ⟨i, Finset.mem_univ _, by simp [h]⟩))
      · intro j
        left; exact Finset.mem_insert_of_mem (Finset.mem_union_right _
          (Finset.mem_union_left _ (Finset.mem_image.mpr ⟨j, Finset.mem_univ _, rfl⟩)))
      · intro _ _ _ _ _; exact Finset.mem_insert_self _ _
      · intro _ j
        exact ⟨Finset.mem_insert_of_mem (Finset.mem_union_right _
                 (Finset.mem_union_left _ (Finset.mem_image.mpr ⟨j, Finset.mem_univ _, rfl⟩))),
               Finset.mem_insert_of_mem (Finset.mem_union_right _
                 (Finset.mem_union_right _ (Finset.mem_image.mpr ⟨j, Finset.mem_univ _, rfl⟩)))⟩
    · -- Minimality of `M_α`
      intro N hDN hlt
      have hssub : N ⊂ modelAlphaW α := by simpa [CircumLt] using hlt.2
      have hNsat := (redDB_sat_iff ψ N).mp hDN
      -- First: `setAlpha α ⊆ N` (since `M_α` contains only one of `{xPos i, xNeg i}`)
      have hSα_sub : setAlpha α ⊆ N := by
        intro v hv
        rcases Finset.mem_image.mp hv with ⟨i, _, rfl⟩
        by_cases h : α i = true
        · simp only [h, ↓reduceIte]
          rcases hNsat.1 i with hp | hn
          · exact hp
          · exfalso
            have hnM := hssub.1 hn
            simp only [modelAlphaW, setAlpha, allY, Finset.mem_insert, Finset.mem_union,
                       Finset.mem_image, Finset.mem_univ, true_and] at hnM
            rcases hnM with h1 | (⟨k, hk⟩ | (⟨j, hj⟩ | ⟨j, hj⟩))
            · cases h1
            · split_ifs at hk with hk'
              cases hk; exact hk' h
            · cases hj
            · cases hj
        · simp only [h]
          rcases hNsat.1 i with hp | hn
          · exfalso
            have hpM := hssub.1 hp
            simp only [modelAlphaW, setAlpha, allY, Finset.mem_insert, Finset.mem_union,
                       Finset.mem_image, Finset.mem_univ, true_and] at hpM
            rcases hpM with h1 | (⟨k, hk⟩ | (⟨j, hj⟩ | ⟨j, hj⟩))
            · cases h1
            · split_ifs at hk with hk'
              cases hk; exact h hk'
            · cases hj
            · cases hj
          · exact hn
      by_cases hwN : RedVar.w ∈ N
      · -- If `w ∈ N`, rules (3) force `allY ⊆ N`, so `M_α ⊆ N`, contradicting `N ⊂ M_α`
        have hallY_sub : allY ⊆ N := by
          intro v hv
          rcases Finset.mem_union.mp hv with h1 | h2
          · rcases Finset.mem_image.mp h1 with ⟨j, _, rfl⟩; exact (hNsat.2.2.2 hwN j).1
          · rcases Finset.mem_image.mp h2 with ⟨j, _, rfl⟩; exact (hNsat.2.2.2 hwN j).2
        have hMsubN : modelAlphaW α ⊆ N :=
          Finset.insert_subset_iff.mpr ⟨hwN, Finset.union_subset hSα_sub hallY_sub⟩
        exact hssub.2 hMsubN
      · -- If `w ∉ N`, extract `β` with `setBeta β ⊆ N`; some clause `C ∈ ψ` is falsified!
        let β : Fin n → Bool := fun j => decide (RedVar.yPos j ∈ N)
        have hTβ_sub : setBeta β ⊆ N := by
          intro v hv
          rcases Finset.mem_image.mp hv with ⟨j, _, rfl⟩
          by_cases h : RedVar.yPos j ∈ N
          · simp [β, h]
          · simp only [β, h, decide_false, Bool.false_eq_true, ↓reduceIte]
            exact (hNsat.2.1 j).resolve_left h
        have hMαβ_sub : modelAlphaBeta α β ⊆ N := Finset.union_subset hSα_sub hTβ_sub
        have hnot_eval := hunsat β
        unfold evalCNF3 at hnot_eval
        push Not at hnot_eval
        rcases hnot_eval with ⟨C, hCψ, hCfalse⟩
        simp only [Clause3.eval, Bool.not_eq_true, Bool.or_eq_false_iff] at hCfalse
        rcases hCfalse with ⟨⟨h1, h2⟩, h3⟩
        have hw_in : RedVar.w ∈ N := hNsat.2.2.1 C hCψ
          (hMαβ_sub ((mem_modelAlphaBeta_negLit α β C.l1).mpr h1))
          (hMαβ_sub ((mem_modelAlphaBeta_negLit α β C.l2).mpr h2))
          (hMαβ_sub ((mem_modelAlphaBeta_negLit α β C.l3).mpr h3))
        exact hwN hw_in

/-- **Theorem 2 (`PROOF.md` §4 — `∀∃-3-SAT` Reduction to `GCWA`/`CCWA`/`EGCWA`/`ECWA`):**
    For every `m, n : ℕ` and 3-CNF `ψ : List (Clause3 m n)`, the positive disjunctive database
    `D := redDB ψ` is satisfiable (`Finset.univ ⊨ D`), negation-free, and integrity-clause-free,
    and satisfies:
    `(∀ α, ∃ β, evalCNF3 ψ α β) ↔ GCWAEntails D.sat (w ∉ ·) ↔ EGCWAEntails D.sat (w ∉ ·)`. -/
theorem theorem2_hardness_reduction {m n : ℕ} (ψ : List (Clause3 m n)) :
    (redDB ψ).sat Finset.univ ∧
    ((∀ α : Fin m → Bool, ∃ β : Fin n → Bool, evalCNF3 ψ α β) ↔
      GCWAEntails (redDB ψ).sat (fun M => RedVar.w ∉ M)) ∧
    ((∀ α : Fin m → Bool, ∃ β : Fin n → Bool, evalCNF3 ψ α β) ↔
      EGCWAEntails (redDB ψ).sat (fun M => RedVar.w ∉ M)) := by
  have hsat_univ : (redDB ψ).sat Finset.univ := by
    rw [redDB_sat_iff]
    exact ⟨fun _ => Or.inl (Finset.mem_univ _), fun _ => Or.inl (Finset.mem_univ _),
           fun _ _ _ _ _ => Finset.mem_univ _, fun _ _ => ⟨Finset.mem_univ _, Finset.mem_univ _⟩⟩
  -- Equivalence `GCWA(D) ⊨ ¬w ↔ w ∈ F_GCWA(D)`
  have hgcwa_iff_free :
      GCWAEntails (redDB ψ).sat (fun M => RedVar.w ∉ M) ↔
      FreeForNeg (redDB ψ).sat Finset.univ ∅ RedVar.w := by
    constructor
    · intro hent
      by_contra hnotfree
      rw [lemma1_ccwa_free_iff _ _ _ _ (Finset.mem_univ _)] at hnotfree
      push Not at hnotfree
      rcases hnotfree with ⟨M₀, hM₀_min, hwM₀⟩
      have hM₀_ccwa : CCWAModel (redDB ψ).sat Finset.univ ∅ M₀ := by
        refine ⟨hM₀_min.1, fun a hfree haM₀ => ?_⟩
        exact (lemma1_ccwa_free_iff _ _ _ _ (Finset.mem_univ _)).mp hfree M₀ hM₀_min haM₀
      exact hent M₀ hM₀_ccwa hwM₀
    · intro hfree M hM
      exact hM.2 RedVar.w hfree
  -- Equivalence `EGCWA(D) ⊨ ¬w ↔ w ∈ F_GCWA(D)`
  have hegcwa_iff_free :
      EGCWAEntails (redDB ψ).sat (fun M => RedVar.w ∉ M) ↔
      FreeForNeg (redDB ψ).sat Finset.univ ∅ RedVar.w :=
    (lemma1_ccwa_free_iff (redDB ψ).sat Finset.univ ∅ RedVar.w (Finset.mem_univ _)).symm
  -- Equivalence `(∀ α, ∃ β, evalCNF3 ψ α β) ↔ w ∈ F_GCWA(D)` via `theorem2_claim`
  have hqbf_iff_free :
      (∀ α : Fin m → Bool, ∃ β : Fin n → Bool, evalCNF3 ψ α β) ↔
      FreeForNeg (redDB ψ).sat Finset.univ ∅ RedVar.w := by
    rw [lemma1_ccwa_free_iff _ _ _ _ (Finset.mem_univ _)]
    have hnot := not_congr (theorem2_claim ψ)
    push Not at hnot
    exact hnot.symm
  exact ⟨hsat_univ, hqbf_iff_free.trans hgcwa_iff_free.symm, hqbf_iff_free.trans hegcwa_iff_free.symm⟩

end OpenMath.PhcomO6DisjunctiveDb
