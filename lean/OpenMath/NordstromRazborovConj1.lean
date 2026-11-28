import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max
import Mathlib.Tactic

/-!
# Proof of Nordström–Razborov Conjecture 1 (2009 / 2011):
`O(|𝒟|^k)` Variables in Minimally Unsatisfiable `k`-DNF Sets

Primary source:
Jakob Nordström and Alexander Razborov,
*"On Minimal Unsatisfiability and Time-Space Trade-offs for `k`-DNF Resolution"*,
`arXiv:0910.3127v2` (2009) / ICALP 2011 (`MinUnsatAndTimeSpaceTradeoffs.tex`,
§2 Definition 2.1 ll. 332–345 and §5 Conjecture 1 ll. 1484–1494).

> **Definition 2.1:** A set of `k`-DNF formulas `𝒟` is *minimally unsatisfiable* if it is
> unsatisfiable and replacing any single term `T` appearing in a single DNF formula `D ∈ 𝒟`
> with any proper subterm `T' ⊂ T` makes the resulting set satisfiable.
> (Following Ben-Sasson–Nordström `arXiv:1008.1789` §3.1, every term is consistent/nontrivial,
> containing no complementary pair `{v, ¬v}`, and has size at most `k`.)
>
> **Conjecture 1:** For any fixed positive integer `k`, every minimally unsatisfiable `k`-DNF
> set `𝒟` contains at most `O(|𝒟|^k)` distinct variables.

## Main Results

* `OpenMath.NordstromRazborovConj1.lemma1_hitting_tree_split`:
  Truncated depth-`(k - 1)` hitting trees partition `V = Vars(𝒟) = U ⊔ Y` with a frontier
  `P ⊆ 𝒟 × LitSet V` satisfying `|U| ≤ m * ∑_{j=1}^{k-1} B^j`, `|P| ≤ m * B^{k-1}`
  (`B = k(m - 1)`), `Vars(S) ⊆ U` for `(D, S) ∈ P`, and every term touching `Y` splits
  uniquely as `T = S ∪ {ℓ_y}` with `(D, S) ∈ P`.
* `OpenMath.NordstromRazborovConj1.lemma2_tarsi_hall_elimination`:
  Generalized Tarsi–Hall elimination via Hall's Marriage Theorem proves `|Y| ≤ |P| - 1`
  (i.e. `|Y| ≤ max(0, |P| - 1)`).
* `OpenMath.NordstromRazborovConj1.theorem1_exact_bound`:
  `|Vars(𝒟)| ≤ m * ∑_{j=1}^{k-1} B^j + (m * B^{k-1} - 1)` for all `k ≥ 1`.
* All four corollaries (`corollary_m_eq_one`, `corollary_tarsi_k_eq_one`,
  `corollary_k_eq_two`, `corollary_general_bound`) and the unconditional settlement
  `nordstrom_razborov_conjecture_1`: `|Vars(𝒟)| < 3 * k^(k-1) * |𝒟|^k` for all `k ≥ 1`.
-/

namespace OpenMath.NordstromRazborovConj1

open scoped Classical

/-! ### 1. Literals, Terms, `k`-DNFs, and Verbatim Minimal Unsatisfiability -/

/-- A Boolean literal over variable type `V`: positive (`pol = true`) or negative (`pol = false`). -/
@[ext]
structure Lit (V : Type*) where
  var : V
  pol : Bool
deriving DecidableEq

/-- Complementary literal `¬ℓ`. -/
def Lit.neg {V : Type*} (ℓ : Lit V) : Lit V :=
  ⟨ℓ.var, !ℓ.pol⟩

@[simp] lemma Lit.neg_neg {V : Type*} (ℓ : Lit V) : ℓ.neg.neg = ℓ := by
  cases ℓ with | mk v p => cases p <;> rfl

@[simp] lemma Lit.var_neg {V : Type*} (ℓ : Lit V) : ℓ.neg.var = ℓ.var := rfl

lemma Lit.neg_ne_self {V : Type*} (ℓ : Lit V) : ℓ.neg ≠ ℓ := by
  cases ℓ with | mk v p => cases p <;> simp [Lit.neg]

lemma Lit.neg_injective {V : Type*} : Function.Injective (@Lit.neg V) :=
  Function.LeftInverse.injective Lit.neg_neg

lemma Lit.eq_or_eq_neg_of_var_eq {V : Type*} {ℓ₁ ℓ₂ : Lit V} (h : ℓ₁.var = ℓ₂.var) :
    ℓ₁ = ℓ₂ ∨ ℓ₁ = ℓ₂.neg := by
  cases ℓ₁ with | mk v₁ p₁ =>
  cases ℓ₂ with | mk v₂ p₂ =>
  dsimp at h
  subst h
  cases p₁ <;> cases p₂ <;> simp [Lit.neg]

/-- A finite set of literals (term or restriction). -/
abbrev LitSet (V : Type*) := Finset (Lit V)

/-- Variables occurring in a literal set `L`. -/
def litSetVars {V : Type*} [DecidableEq V] (L : LitSet V) : Finset V :=
  L.image Lit.var

/-- Complementary literal set `¬L = { ℓ.neg | ℓ ∈ L }`. -/
def negLitSet {V : Type*} [DecidableEq V] (L : LitSet V) : LitSet V :=
  L.image Lit.neg

/-- A literal set `L` is consistent (nontrivial) if it contains no complementary pair `{ℓ, ¬ℓ}`. -/
def Consistent {V : Type*} [DecidableEq V] (L : LitSet V) : Prop :=
  ∀ ℓ ∈ L, ℓ.neg ∉ L

/-- Truth assignment `α : V → Bool` satisfies literal `ℓ`. -/
def Lit.eval {V : Type*} (α : V → Bool) (ℓ : Lit V) : Prop :=
  α ℓ.var = ℓ.pol

/-- Truth assignment `α` satisfies term (or restriction) `T`. -/
def TermSat {V : Type*} (α : V → Bool) (T : LitSet V) : Prop :=
  ∀ ℓ ∈ T, ℓ.eval α

/-- A DNF formula is a finite set of terms (interpreted as their disjunction). -/
abbrev DNF (V : Type*) := Finset (LitSet V)

/-- Truth assignment `α` satisfies DNF formula `D`. -/
def DNFSat {V : Type*} (α : V → Bool) (D : DNF V) : Prop :=
  ∃ T ∈ D, TermSat α T

/-- Variables occurring in a DNF formula `D`. -/
def dnfVars {V : Type*} [DecidableEq V] (D : DNF V) : Finset V :=
  D.biUnion litSetVars

/-- A `k`-DNF formula (nontrivial/consistent term convention): every term `T ∈ D` is consistent
and has at most `k` literals. -/
def IsKDNF {V : Type*} [DecidableEq V] (k : ℕ) (D : DNF V) : Prop :=
  ∀ T ∈ D, Consistent T ∧ T.card ≤ k

/-- Variables occurring in a DNF set `𝒟`. -/
def dnfSetVars {V : Type*} [DecidableEq V] (𝒟 : Finset (DNF V)) : Finset V :=
  𝒟.biUnion dnfVars

/-- Truth assignment `α` satisfies DNF set `𝒟`. -/
def DNFSetSat {V : Type*} (α : V → Bool) (𝒟 : Finset (DNF V)) : Prop :=
  ∀ D ∈ 𝒟, DNFSat α D

/-- A DNF set `𝒟` is satisfiable. -/
def Satisfiable {V : Type*} (𝒟 : Finset (DNF V)) : Prop :=
  ∃ α : V → Bool, DNFSetSat α 𝒟

/-- **Verbatim Definition 2.1 (Nordström–Razborov `arXiv:0910.3127v2` §2, ll. 338–345):**
A finite set of `k`-DNF formulas `𝒟` is *minimally unsatisfiable* if:
1. every `D ∈ 𝒟` is a nontrivial `k`-DNF (`IsKDNF k D`),
2. `𝒟` is unsatisfiable (`¬ Satisfiable 𝒟`), and
3. replacing any single term `T ∈ D` in any single formula `D ∈ 𝒟` with any proper subterm
   `T' ⊂ T` makes the resulting set satisfiable. -/
def IsMinUnsatKDNF {V : Type*} [DecidableEq V] (k : ℕ) (𝒟 : Finset (DNF V)) : Prop :=
  (∀ D ∈ 𝒟, IsKDNF k D) ∧
  ¬ Satisfiable 𝒟 ∧
  ∀ D ∈ 𝒟, ∀ T ∈ D, ∀ T' : LitSet V, T' ⊂ T →
    Satisfiable (insert (insert T' (D.erase T)) (𝒟.erase D))

/-! ### 2. Basic Consistency and Satisfiability Lemmas -/

lemma consistent_of_termSat {V : Type*} [DecidableEq V] {α : V → Bool} {L : LitSet V}
    (h : TermSat α L) : Consistent L := by
  intro ℓ hℓ hneg
  have h1 : α ℓ.var = ℓ.pol := h ℓ hℓ
  have h2 : α ℓ.var = !ℓ.pol := h ℓ.neg hneg
  rw [h1] at h2
  cases ℓ.pol <;> simp at h2

lemma exists_termSat_of_consistent {V : Type*} [DecidableEq V] {L : LitSet V}
    (hL : Consistent L) : ∃ α : V → Bool, TermSat α L := by
  refine ⟨fun v => decide (Lit.mk v true ∈ L), ?_⟩
  intro ⟨v, p⟩ hmem
  cases p
  · simp only [Lit.eval, decide_eq_false_iff_not]
    exact hL ⟨v, false⟩ hmem
  · simp only [Lit.eval, decide_eq_true_eq]
    exact hmem

lemma consistent_union {V : Type*} [DecidableEq V] {L₁ L₂ : LitSet V}
    (h₁ : Consistent L₁) (h₂ : Consistent L₂) (hdisj : Disjoint L₁ (negLitSet L₂)) :
    Consistent (L₁ ∪ L₂) := by
  intro ℓ hℓ hneg
  rcases Finset.mem_union.mp hℓ with hℓ1 | hℓ2 <;>
    rcases Finset.mem_union.mp hneg with hn1 | hn2
  · exact h₁ ℓ hℓ1 hn1
  · have hmem : ℓ ∈ negLitSet L₂ := Finset.mem_image.mpr ⟨ℓ.neg, hn2, Lit.neg_neg ℓ⟩
    exact Finset.disjoint_left.mp hdisj hℓ1 hmem
  · have hmem : ℓ.neg ∈ negLitSet L₂ := Finset.mem_image.mpr ⟨ℓ, hℓ2, rfl⟩
    exact Finset.disjoint_left.mp hdisj hn1 hmem
  · exact h₂ ℓ hℓ2 hn2

lemma consistent_insert_of_not_mem_vars {V : Type*} [DecidableEq V] {S : LitSet V} {a : Lit V}
    (hS : Consistent S) (hnot : a.var ∉ litSetVars S) :
    Consistent (insert a S) ∧ a ∉ S := by
  have haS : a ∉ S := fun h => hnot (Finset.mem_image.mpr ⟨a, h, rfl⟩)
  have hanegS : a.neg ∉ S := fun h => hnot (Finset.mem_image.mpr ⟨a.neg, h, rfl⟩)
  refine ⟨?_, haS⟩
  intro ℓ hℓ hneg
  rcases Finset.mem_insert.mp hℓ with rfl | hℓS <;>
    rcases Finset.mem_insert.mp hneg with hn | hnS
  · exact Lit.neg_ne_self ℓ hn
  · exact hanegS hnS
  · rw [← Lit.neg_neg ℓ, hn] at hℓS
    exact hanegS hℓS
  · exact hS ℓ hℓS hnS

lemma one_le_card_of_minUnsat {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) : 1 ≤ 𝒟.card := by
  by_contra h
  have h0 : 𝒟.card = 0 := by omega
  have hemp : 𝒟 = ∅ := Finset.card_eq_zero.mp h0
  apply h𝒟.2.1
  refine ⟨fun _ => false, ?_⟩
  intro D hD
  rw [hemp] at hD
  exact absurd hD (Finset.notMem_empty D)

/-! ### 3. Lemma 1: Truncated Depth-`(k - 1)` Hitting Trees and Variable Split `V = U ⊔ Y` -/

/-- Single hitting-tree step: whenever `D ∈ 𝒟` has a term strictly extending `S`, there exists
a consistent restriction `ρ ⊇ S` with `|ρ \ S| ≤ k * (|𝒟| - 1)`, `Vars(ρ \ S) ⊆ Vars(𝒟)`,
hitting every `T' ∈ D` with `S ⊆ T'`, and introducing only fresh variables outside `Vars(S)`. -/
private lemma exists_step_restr {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) {D : DNF V} (hD : D ∈ 𝒟) {S : LitSet V}
    (hex : ∃ T ∈ D, S ⊂ T) :
    ∃ ρ : LitSet V,
      S ⊆ ρ ∧
      Consistent ρ ∧
      (ρ \ S).card ≤ k * (𝒟.card - 1) ∧
      litSetVars (ρ \ S) ⊆ dnfSetVars 𝒟 ∧
      (∀ T' ∈ D, S ⊆ T' → (T' ∩ negLitSet (ρ \ S)).Nonempty) ∧
      (∀ a' ∈ negLitSet (ρ \ S), a'.var ∉ litSetVars S) := by
  rcases hex with ⟨T, hTD, hST⟩
  rcases Finset.exists_of_ssubset hST with ⟨a, haT, haS⟩
  have hsub_erase : S ⊆ T.erase a := Finset.subset_erase.mpr ⟨hST.subset, haS⟩
  have hssub_erase : T.erase a ⊂ T := Finset.erase_ssubset haT
  obtain ⟨α, hα⟩ := h𝒟.2.2 D hD T hTD (T.erase a) hssub_erase
  have hα_other : ∀ D' ∈ 𝒟.erase D, DNFSat α D' := fun D' hD' =>
    hα D' (Finset.mem_insert_of_mem hD')
  have hα_D : DNFSat α (insert (T.erase a) (D.erase T)) :=
    hα _ (Finset.mem_insert_self _ _)
  have hα_Terase : TermSat α (T.erase a) := by
    rcases hα_D with ⟨T₁, hT₁, hsat₁⟩
    rcases Finset.mem_insert.mp hT₁ with rfl | hT₁_er
    · exact hsat₁
    · exfalso
      apply h𝒟.2.1
      refine ⟨α, fun D' hD' => ?_⟩
      by_cases hEq : D' = D
      · subst hEq
        exact ⟨T₁, Finset.mem_of_mem_erase hT₁_er, hsat₁⟩
      · exact hα_other D' (Finset.mem_erase.mpr ⟨hEq, hD'⟩)
  have hα_S : TermSat α S := fun ℓ hℓ => hα_Terase ℓ (hsub_erase hℓ)
  let pickTerm : DNF V → LitSet V := fun D' =>
    if h : D' ∈ 𝒟.erase D then Classical.choose (hα_other D' h) else ∅
  have hpick_mem : ∀ D' ∈ 𝒟.erase D, pickTerm D' ∈ D' := fun D' h => by
    simp only [pickTerm, h, ↓reduceDIte]
    exact (Classical.choose_spec (hα_other D' h)).1
  have hpick_sat : ∀ D' ∈ 𝒟.erase D, TermSat α (pickTerm D') := fun D' h => by
    simp only [pickTerm, h, ↓reduceDIte]
    exact (Classical.choose_spec (hα_other D' h)).2
  let E : LitSet V := (𝒟.erase D).biUnion pickTerm
  let ρ : LitSet V := S ∪ E
  have hα_ρ : TermSat α ρ := by
    intro ℓ hℓ
    rcases Finset.mem_union.mp hℓ with hℓS | hℓE
    · exact hα_S ℓ hℓS
    · rcases Finset.mem_biUnion.mp hℓE with ⟨D', hD', hℓD'⟩
      exact hpick_sat D' hD' ℓ hℓD'
  have hρ_cons : Consistent ρ := consistent_of_termSat hα_ρ
  have hsdiff_sub : ρ \ S ⊆ E := by
    intro ℓ hℓ
    rcases Finset.mem_sdiff.mp hℓ with ⟨hℓρ, hℓS⟩
    rcases Finset.mem_union.mp hℓρ with h1 | h2
    · exact absurd h1 hℓS
    · exact h2
  have hcard : (ρ \ S).card ≤ k * (𝒟.card - 1) := by
    calc
      (ρ \ S).card ≤ E.card := Finset.card_le_card hsdiff_sub
      _ ≤ ∑ D' ∈ 𝒟.erase D, (pickTerm D').card := Finset.card_biUnion_le
      _ ≤ ∑ _D' ∈ 𝒟.erase D, k := by
            refine Finset.sum_le_sum fun D' hD' => ?_
            exact (h𝒟.1 D' (Finset.mem_of_mem_erase hD') (pickTerm D') (hpick_mem D' hD')).2
      _ = (𝒟.erase D).card * k := by simp
      _ = k * (𝒟.card - 1) := by rw [Finset.card_erase_of_mem hD, mul_comm]
  have hvars : litSetVars (ρ \ S) ⊆ dnfSetVars 𝒟 := by
    intro v hv
    rcases Finset.mem_image.mp hv with ⟨ℓ, hℓ, rfl⟩
    rcases Finset.mem_biUnion.mp (hsdiff_sub hℓ) with ⟨D', hD', hℓD'⟩
    refine Finset.mem_biUnion.mpr ⟨D', Finset.mem_of_mem_erase hD', ?_⟩
    refine Finset.mem_biUnion.mpr ⟨pickTerm D', hpick_mem D' hD', ?_⟩
    exact Finset.mem_image.mpr ⟨ℓ, hℓD', rfl⟩
  have hhit : ∀ T' ∈ D, S ⊆ T' → (T' ∩ negLitSet (ρ \ S)).Nonempty := by
    intro T' hT'D hST'
    have hT'_cons : Consistent T' := (h𝒟.1 D hD T' hT'D).1
    have hhit_all : (T' ∩ negLitSet ρ).Nonempty := by
      by_contra hno
      have hdisj : Disjoint T' (negLitSet ρ) :=
        Finset.disjoint_iff_inter_eq_empty.mpr (Finset.not_nonempty_iff_eq_empty.mp hno)
      have hunion_cons : Consistent (T' ∪ ρ) := consistent_union hT'_cons hρ_cons hdisj
      obtain ⟨β, hβ⟩ := exists_termSat_of_consistent hunion_cons
      apply h𝒟.2.1
      refine ⟨β, fun D' hD' => ?_⟩
      by_cases hEq : D' = D
      · subst hEq
        exact ⟨T', hT'D, fun ℓ hℓ => hβ ℓ (Finset.mem_union_left ρ hℓ)⟩
      · have hD'er : D' ∈ 𝒟.erase D := Finset.mem_erase.mpr ⟨hEq, hD'⟩
        refine ⟨pickTerm D', hpick_mem D' hD'er, fun ℓ hℓ => ?_⟩
        exact hβ ℓ (Finset.mem_union_right T'
          (Finset.mem_union_right S (Finset.mem_biUnion.mpr ⟨D', hD'er, hℓ⟩)))
    rcases hhit_all with ⟨a', ha'⟩
    rcases Finset.mem_inter.mp ha' with ⟨ha'T', ha'neg⟩
    rcases Finset.mem_image.mp ha'neg with ⟨b, hbρ, rfl⟩
    have hbS : b ∉ S := fun h => hT'_cons b (hST' h) ha'T'
    refine ⟨b.neg, Finset.mem_inter.mpr ⟨ha'T', ?_⟩⟩
    exact Finset.mem_image.mpr ⟨b, Finset.mem_sdiff.mpr ⟨hbρ, hbS⟩, rfl⟩
  have hfresh : ∀ a' ∈ negLitSet (ρ \ S), a'.var ∉ litSetVars S := by
    intro a' ha' hmem
    rcases Finset.mem_image.mp ha' with ⟨b, hb, rfl⟩
    rcases Finset.mem_sdiff.mp hb with ⟨hbρ, hbS⟩
    rcases Finset.mem_image.mp hmem with ⟨c, hcS, hcvar⟩
    have hcvar' : c.var = b.var := by simpa using hcvar
    rcases Lit.eq_or_eq_neg_of_var_eq hcvar' with rfl | rfl
    · exact hbS hcS
    · exact hρ_cons b hbρ (Finset.mem_union_left E hcS)
  exact ⟨ρ, Finset.subset_union_left, hρ_cons, hcard, hvars, hhit, hfresh⟩

/-- The increment `ρ_{D, S} \ S` (or `∅` when no term in `D` strictly extends `S`). -/
private noncomputable def stepDiff {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) (D : DNF V) (S : LitSet V) : LitSet V :=
  if h : D ∈ 𝒟 ∧ ∃ T ∈ D, S ⊂ T then
    Classical.choose (exists_step_restr h𝒟 h.1 h.2) \ S
  else ∅

private lemma stepDiff_card_le {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) (D : DNF V) (S : LitSet V) :
    (stepDiff h𝒟 D S).card ≤ k * (𝒟.card - 1) := by
  unfold stepDiff
  split_ifs with h
  · exact (Classical.choose_spec (exists_step_restr h𝒟 h.1 h.2)).2.2.1
  · simp

private lemma stepDiff_vars_subset {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) (D : DNF V) (S : LitSet V) :
    litSetVars (stepDiff h𝒟 D S) ⊆ dnfSetVars 𝒟 := by
  unfold stepDiff
  split_ifs with h
  · exact (Classical.choose_spec (exists_step_restr h𝒟 h.1 h.2)).2.2.2.1
  · simp [litSetVars]

private lemma stepDiff_hit {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) {D : DNF V} (hD : D ∈ 𝒟) {S : LitSet V}
    (hex : ∃ T ∈ D, S ⊂ T) {T' : LitSet V} (hT' : T' ∈ D) (hST' : S ⊆ T') :
    (T' ∩ negLitSet (stepDiff h𝒟 D S)).Nonempty := by
  unfold stepDiff
  split_ifs with h
  · exact (Classical.choose_spec (exists_step_restr h𝒟 h.1 h.2)).2.2.2.2.1 T' hT' hST'
  · exact absurd ⟨hD, hex⟩ h

private lemma stepDiff_fresh {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) (D : DNF V) (S : LitSet V) :
    ∀ a' ∈ negLitSet (stepDiff h𝒟 D S), a'.var ∉ litSetVars S := by
  unfold stepDiff
  split_ifs with h
  · exact (Classical.choose_spec (exists_step_restr h𝒟 h.1 h.2)).2.2.2.2.2
  · simp [negLitSet]

/-- Recursive hitting-tree levels `𝒩_{D, d}` (`0 ≤ d ≤ k - 1`). -/
private noncomputable def treeLevel {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) (D : DNF V) : ℕ → Finset (LitSet V)
  | 0 => {∅}
  | d + 1 => (treeLevel h𝒟 D d).biUnion fun S =>
      (negLitSet (stepDiff h𝒟 D S)).image (fun a' => insert a' S)

private lemma treeLevel_mem_props {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) (D : DNF V) :
    ∀ d : ℕ, ∀ S ∈ treeLevel h𝒟 D d, Consistent S ∧ S.card = d
  | 0, S, hS => by
      simp only [treeLevel, Finset.mem_singleton] at hS
      subst hS
      exact ⟨fun _ h => absurd h (Finset.notMem_empty _), Finset.card_empty⟩
  | d + 1, S, hS => by
      simp only [treeLevel, Finset.mem_biUnion, Finset.mem_image] at hS
      rcases hS with ⟨S', hS', a', ha', rfl⟩
      obtain ⟨hcons', hcard'⟩ := treeLevel_mem_props h𝒟 D d S' hS'
      have hfresh := stepDiff_fresh h𝒟 D S' a' ha'
      obtain ⟨hcons, ha'S'⟩ := consistent_insert_of_not_mem_vars hcons' hfresh
      exact ⟨hcons, by rw [Finset.card_insert_of_notMem ha'S', hcard']⟩

private lemma treeLevel_card_le {V : Type*} [DecidableEq V] {k : ℕ} {𝒟 : Finset (DNF V)}
    (h𝒟 : IsMinUnsatKDNF k 𝒟) (D : DNF V) :
    ∀ d : ℕ, (treeLevel h𝒟 D d).card ≤ (k * (𝒟.card - 1)) ^ d
  | 0 => by simp [treeLevel]
  | d + 1 => by
      have ih := treeLevel_card_le h𝒟 D d
      let B := k * (𝒟.card - 1)
      calc
        (treeLevel h𝒟 D (d + 1)).card
            ≤ ∑ S ∈ treeLevel h𝒟 D d,
                ((negLitSet (stepDiff h𝒟 D S)).image (fun a' => insert a' S)).card :=
              Finset.card_biUnion_le
        _ ≤ ∑ S ∈ treeLevel h𝒟 D d, B := by
              refine Finset.sum_le_sum fun S _ => ?_
              calc
                ((negLitSet (stepDiff h𝒟 D S)).image (fun a' => insert a' S)).card
                    ≤ (negLitSet (stepDiff h𝒟 D S)).card := Finset.card_image_le
                _ ≤ (stepDiff h𝒟 D S).card := Finset.card_image_le
                _ ≤ B := stepDiff_card_le h𝒟 D S
        _ = (treeLevel h𝒟 D d).card * B := by simp
        _ ≤ B ^ d * B := Nat.mul_le_mul_right B ih
        _ = B ^ (d + 1) := (pow_succ B d).symm

private lemma sum_range_pow_succ_eq_Ico (k B : ℕ) (hk : 1 ≤ k) :
    ∑ d ∈ Finset.range (k - 1), B ^ (d + 1) = ∑ j ∈ Finset.Ico 1 k, B ^ j := by
  induction k with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => simp
    | succ k' =>
      have hk1 : 1 ≤ k' + 1 := by omega
      rw [show k' + 1 + 1 - 1 = (k' + 1 - 1) + 1 by omega, Finset.sum_range_succ, ih hk1,
        Finset.sum_Ico_succ_top hk1, Nat.add_sub_cancel]

/-- **Lemma 1 (Truncated Depth-`(k - 1)` Hitting Trees & Variable Split `V = U ⊔ Y`):**
For any minimally unsatisfiable `k`-DNF set `𝒟` (`k ≥ 1`), with `m = |𝒟|` and `B = k(m - 1)`,
there exist `U ⊆ Vars(𝒟)` and frontier pairs `P ⊆ 𝒟 × LitSet V` such that, with
`Y = Vars(𝒟) \ U`:
1. `|U| ≤ m * ∑ j ∈ Ico 1 k, B ^ j`,
2. every `(D, S) ∈ P` has `D ∈ 𝒟`, `Consistent S`, `|S| = k - 1`, `Vars(S) ⊆ U`, and
   `∃ y ∈ Y, insert ⟨y, true⟩ S ∈ D ∨ insert ⟨y, false⟩ S ∈ D`,
3. `|P| ≤ m * B ^ (k - 1)`, and
4. every term `T ∈ D` (`D ∈ 𝒟`) touching `Y` has size `|T| = k`, contains a unique literal
   `ℓ_y` with `ℓ_y.var ∈ Y`, and satisfies `(D, T.erase ℓ_y) ∈ P` (with `Vars(T.erase ℓ_y) ⊆ U`). -/
theorem lemma1_hitting_tree_split {V : Type*} [DecidableEq V] {k : ℕ} (hk : 1 ≤ k)
    {𝒟 : Finset (DNF V)} (h𝒟 : IsMinUnsatKDNF k 𝒟) :
    let m := 𝒟.card
    let B := k * (m - 1)
    ∃ (U : Finset V) (P : Finset (DNF V × LitSet V)),
      let Y := dnfSetVars 𝒟 \ U
      U ⊆ dnfSetVars 𝒟 ∧
      U.card ≤ m * ∑ j ∈ Finset.Ico 1 k, B ^ j ∧
      (∀ p ∈ P, p.1 ∈ 𝒟 ∧ Consistent p.2 ∧ p.2.card = k - 1 ∧ litSetVars p.2 ⊆ U ∧
        ∃ y ∈ Y, insert ⟨y, true⟩ p.2 ∈ p.1 ∨ insert ⟨y, false⟩ p.2 ∈ p.1) ∧
      P.card ≤ m * B ^ (k - 1) ∧
      (∀ D ∈ 𝒟, ∀ T ∈ D, ∀ y ∈ Y, y ∈ litSetVars T →
        T.card = k ∧
        ∃ ℓ ∈ T, ℓ.var = y ∧
          (∀ ℓ' ∈ T, ℓ'.var ∈ Y → ℓ' = ℓ) ∧
          (D, T.erase ℓ) ∈ P ∧
          litSetVars (T.erase ℓ) ⊆ U) := by
  intro m B
  let U : Finset V :=
    𝒟.biUnion fun D =>
      (Finset.range (k - 1)).biUnion fun d =>
        (treeLevel h𝒟 D d).biUnion fun S => litSetVars (stepDiff h𝒟 D S)
  let Y : Finset V := dnfSetVars 𝒟 \ U
  let allFront : Finset (DNF V × LitSet V) :=
    𝒟.biUnion fun D => (treeLevel h𝒟 D (k - 1)).image (D, ·)
  let P : Finset (DNF V × LitSet V) :=
    allFront.filter fun p => ∃ y ∈ Y, insert ⟨y, true⟩ p.2 ∈ p.1 ∨ insert ⟨y, false⟩ p.2 ∈ p.1
  have hU_sub : U ⊆ dnfSetVars 𝒟 := by
    intro v hv
    simp only [U, Finset.mem_biUnion] at hv
    rcases hv with ⟨D, _, d, _, S, _, hvS⟩
    exact stepDiff_vars_subset h𝒟 D S hvS
  have hU_card : U.card ≤ m * ∑ j ∈ Finset.Ico 1 k, B ^ j := by
    rw [← sum_range_pow_succ_eq_Ico k B hk]
    calc
      U.card ≤ ∑ D ∈ 𝒟, ((Finset.range (k - 1)).biUnion fun d =>
          (treeLevel h𝒟 D d).biUnion fun S => litSetVars (stepDiff h𝒟 D S)).card :=
            Finset.card_biUnion_le
      _ ≤ ∑ _D ∈ 𝒟, ∑ d ∈ Finset.range (k - 1), B ^ (d + 1) := by
            refine Finset.sum_le_sum fun D _ => ?_
            calc
              ((Finset.range (k - 1)).biUnion fun d =>
                  (treeLevel h𝒟 D d).biUnion fun S => litSetVars (stepDiff h𝒟 D S)).card
                  ≤ ∑ d ∈ Finset.range (k - 1),
                      ((treeLevel h𝒟 D d).biUnion fun S => litSetVars (stepDiff h𝒟 D S)).card :=
                    Finset.card_biUnion_le
              _ ≤ ∑ d ∈ Finset.range (k - 1), B ^ (d + 1) := by
                    refine Finset.sum_le_sum fun d _ => ?_
                    calc
                      ((treeLevel h𝒟 D d).biUnion fun S => litSetVars (stepDiff h𝒟 D S)).card
                          ≤ ∑ S ∈ treeLevel h𝒟 D d, (litSetVars (stepDiff h𝒟 D S)).card :=
                            Finset.card_biUnion_le
                      _ ≤ ∑ _S ∈ treeLevel h𝒟 D d, B := by
                            refine Finset.sum_le_sum fun S _ => ?_
                            exact le_trans Finset.card_image_le (stepDiff_card_le h𝒟 D S)
                      _ = (treeLevel h𝒟 D d).card * B := by simp
                      _ ≤ B ^ d * B := Nat.mul_le_mul_right B (treeLevel_card_le h𝒟 D d)
                      _ = B ^ (d + 1) := (pow_succ B d).symm
      _ = m * ∑ d ∈ Finset.range (k - 1), B ^ (d + 1) := by simp [m]
  have htree_vars : ∀ D ∈ 𝒟, ∀ d : ℕ, d ≤ k - 1 → ∀ S ∈ treeLevel h𝒟 D d, litSetVars S ⊆ U := by
    intro D hD d
    induction d with
    | zero =>
      intro _ S hS
      simp only [treeLevel, Finset.mem_singleton] at hS
      subst hS
      simp [litSetVars]
    | succ d ih =>
      intro hd S hS
      simp only [treeLevel, Finset.mem_biUnion, Finset.mem_image] at hS
      rcases hS with ⟨S', hS', a', ha', rfl⟩
      intro v hv
      rcases Finset.mem_image.mp hv with ⟨ℓ, hℓ, rfl⟩
      rcases Finset.mem_insert.mp hℓ with rfl | hℓS'
      · rcases Finset.mem_image.mp ha' with ⟨b, hb, rfl⟩
        simp only [Lit.var_neg, U, Finset.mem_biUnion, Finset.mem_range]
        exact ⟨D, hD, d, by omega, S', hS', Finset.mem_image.mpr ⟨b, hb, rfl⟩⟩
      · exact ih (by omega) S' hS' (Finset.mem_image.mpr ⟨ℓ, hℓS', rfl⟩)
  have hP_props : ∀ p ∈ P, p.1 ∈ 𝒟 ∧ Consistent p.2 ∧ p.2.card = k - 1 ∧ litSetVars p.2 ⊆ U ∧
      ∃ y ∈ Y, insert ⟨y, true⟩ p.2 ∈ p.1 ∨ insert ⟨y, false⟩ p.2 ∈ p.1 := by
    intro p hp
    rcases Finset.mem_filter.mp hp with ⟨hp_all, hp_ex⟩
    simp only [allFront, Finset.mem_biUnion, Finset.mem_image] at hp_all
    rcases hp_all with ⟨D, hD, S, hS, rfl⟩
    obtain ⟨hcons, hcard⟩ := treeLevel_mem_props h𝒟 D (k - 1) S hS
    exact ⟨hD, hcons, hcard, htree_vars D hD (k - 1) le_rfl S hS, hp_ex⟩
  have hP_card : P.card ≤ m * B ^ (k - 1) := by
    calc
      P.card ≤ allFront.card := Finset.card_filter_le _ _
      _ ≤ ∑ D ∈ 𝒟, ((treeLevel h𝒟 D (k - 1)).image (D, ·)).card := Finset.card_biUnion_le
      _ ≤ ∑ _D ∈ 𝒟, B ^ (k - 1) := by
            refine Finset.sum_le_sum fun D _ => ?_
            exact le_trans Finset.card_image_le (treeLevel_card_le h𝒟 D (k - 1))
      _ = m * B ^ (k - 1) := by simp [m]
  have hprop4 : ∀ D ∈ 𝒟, ∀ T ∈ D, ∀ y ∈ Y, y ∈ litSetVars T →
      T.card = k ∧
      ∃ ℓ ∈ T, ℓ.var = y ∧
        (∀ ℓ' ∈ T, ℓ'.var ∈ Y → ℓ' = ℓ) ∧
        (D, T.erase ℓ) ∈ P ∧
        litSetVars (T.erase ℓ) ⊆ U := by
    intro D hD T hTD y hyY hyT
    have hyU : y ∉ U := (Finset.mem_sdiff.mp hyY).2
    have hex_level : ∀ d : ℕ, d ≤ k - 1 → ∃ S ∈ treeLevel h𝒟 D d, S ⊆ T := by
      intro d
      induction d with
      | zero =>
        intro _
        exact ⟨∅, by simp [treeLevel], Finset.empty_subset T⟩
      | succ d ih =>
        intro hd
        rcases ih (by omega) with ⟨S, hS, hST⟩
        have hSvars : litSetVars S ⊆ U := htree_vars D hD d (by omega) S hS
        have hne : S ≠ T := by
          intro hEq
          subst hEq
          exact hyU (hSvars hyT)
        have hssub : S ⊂ T := Finset.ssubset_iff_subset_ne.mpr ⟨hST, hne⟩
        rcases stepDiff_hit h𝒟 hD ⟨T, hTD, hssub⟩ hTD hST with ⟨a', ha'⟩
        rcases Finset.mem_inter.mp ha' with ⟨ha'T, ha'neg⟩
        refine ⟨insert a' S, ?_, Finset.insert_subset ha'T hST⟩
        simp only [treeLevel, Finset.mem_biUnion, Finset.mem_image]
        exact ⟨S, hS, a', ha'neg, rfl⟩
    rcases hex_level (k - 1) le_rfl with ⟨S, hS, hST⟩
    have hSvars : litSetVars S ⊆ U := htree_vars D hD (k - 1) le_rfl S hS
    have hScard : S.card = k - 1 := (treeLevel_mem_props h𝒟 D (k - 1) S hS).2
    rcases Finset.mem_image.mp hyT with ⟨ℓ, hℓT, hℓvar⟩
    have hℓS : ℓ ∉ S := fun h => hyU (hSvars (Finset.mem_image.mpr ⟨ℓ, h, hℓvar⟩))
    have hins_sub : insert ℓ S ⊆ T := Finset.insert_subset hℓT hST
    have hins_card : (insert ℓ S).card = k := by
      rw [Finset.card_insert_of_notMem hℓS, hScard]
      omega
    have hTcard_le : T.card ≤ k := (h𝒟.1 D hD T hTD).2
    have hTeq : insert ℓ S = T :=
      Finset.eq_of_subset_of_card_le hins_sub (by omega)
    have hTcard : T.card = k := by rw [← hTeq, hins_card]
    have herase : T.erase ℓ = S := by
      rw [← hTeq, Finset.erase_insert hℓS]
    have hDS_mem : (D, S) ∈ P := by
      refine Finset.mem_filter.mpr ⟨?_, ?_⟩
      · simp only [allFront, Finset.mem_biUnion, Finset.mem_image]
        exact ⟨D, hD, S, hS, rfl⟩
      · refine ⟨y, hyY, ?_⟩
        cases hpol : ℓ.pol
        · right
          have hℓeq : ℓ = ⟨y, false⟩ := Lit.ext hℓvar hpol
          rw [← hℓeq, hTeq]
          exact hTD
        · left
          have hℓeq : ℓ = ⟨y, true⟩ := Lit.ext hℓvar hpol
          rw [← hℓeq, hTeq]
          exact hTD
    refine ⟨hTcard, ℓ, hℓT, hℓvar, ?_, herase ▸ hDS_mem, herase ▸ hSvars⟩
    intro ℓ' hℓ'T hℓ'Y
    rw [← hTeq] at hℓ'T
    rcases Finset.mem_insert.mp hℓ'T with rfl | hℓ'S
    · rfl
    · exfalso
      exact (Finset.mem_sdiff.mp hℓ'Y).2 (hSvars (Finset.mem_image.mpr ⟨ℓ', hℓ'S, rfl⟩))
  exact ⟨U, P, hU_sub, hU_card, hP_props, hP_card, hprop4⟩

/-! ### 4. Lemma 2: Generalized Tarsi–Hall Elimination on the Frontier Graph -/

/-- Bipartite neighborhood of a frontier pair `(D, S) ∈ P` in `Y`. -/
private def frontierNbr {V : Type*} [DecidableEq V] (Y : Finset V) (p : DNF V × LitSet V) :
    Finset V :=
  Y.filter fun y => insert ⟨y, true⟩ p.2 ∈ p.1 ∨ insert ⟨y, false⟩ p.2 ∈ p.1

/-- **Lemma 2 (Generalized Tarsi–Hall Elimination):**
Given any variable split `V = U ⊔ Y` and frontier `P` satisfying Lemma 1(2) and Lemma 1(4),
we have `|Y| ≤ |P| - 1` (in `ℕ`, i.e., `|Y| ≤ max(0, |P| - 1)`). -/
theorem lemma2_tarsi_hall_elimination {V : Type*} [DecidableEq V] {k : ℕ}
    {𝒟 : Finset (DNF V)} (h𝒟 : IsMinUnsatKDNF k 𝒟)
    {U : Finset V} {P : Finset (DNF V × LitSet V)}
    (hP_props : ∀ p ∈ P, p.1 ∈ 𝒟 ∧ Consistent p.2 ∧ p.2.card = k - 1 ∧ litSetVars p.2 ⊆ U ∧
      ∃ y ∈ dnfSetVars 𝒟 \ U, insert ⟨y, true⟩ p.2 ∈ p.1 ∨ insert ⟨y, false⟩ p.2 ∈ p.1)
    (hprop4 : ∀ D ∈ 𝒟, ∀ T ∈ D, ∀ y ∈ dnfSetVars 𝒟 \ U, y ∈ litSetVars T →
      T.card = k ∧
      ∃ ℓ ∈ T, ℓ.var = y ∧
        (∀ ℓ' ∈ T, ℓ'.var ∈ dnfSetVars 𝒟 \ U → ℓ' = ℓ) ∧
        (D, T.erase ℓ) ∈ P ∧
        litSetVars (T.erase ℓ) ⊆ U) :
    (dnfSetVars 𝒟 \ U).card ≤ P.card - 1 := by
  let Y : Finset V := dnfSetVars 𝒟 \ U
  -- Every `y ∈ Y` has at least one neighbor in `P`, so `N_G(P) = Y`.
  have hNbr_all : P.biUnion (frontierNbr Y) = Y := by
    apply Finset.Subset.antisymm
    · intro y hy
      rcases Finset.mem_biUnion.mp hy with ⟨p, _, hyp⟩
      exact (Finset.mem_filter.mp hyp).1
    · intro y hyY
      have hyV : y ∈ dnfSetVars 𝒟 := (Finset.mem_sdiff.mp hyY).1
      rcases Finset.mem_biUnion.mp hyV with ⟨D, hD, hyD⟩
      rcases Finset.mem_biUnion.mp hyD with ⟨T, hTD, hyT⟩
      rcases (hprop4 D hD T hTD y hyY hyT).2 with ⟨ℓ, hℓT, hℓvar, _, hDS_mem, _⟩
      refine Finset.mem_biUnion.mpr ⟨(D, T.erase ℓ), hDS_mem, ?_⟩
      refine Finset.mem_filter.mpr ⟨hyY, ?_⟩
      have hins : insert ℓ (T.erase ℓ) = T := Finset.insert_erase hℓT
      cases hpol : ℓ.pol
      · right
        have hℓeq : ℓ = ⟨y, false⟩ := Lit.ext hℓvar hpol
        rw [← hℓeq, hins]
        exact hTD
      · left
        have hℓeq : ℓ = ⟨y, true⟩ := Lit.ext hℓvar hpol
        rw [← hℓeq, hins]
        exact hTD
  -- Case `|P| = 0`: then `Y = ∅` and `0 ≤ 0 - 1`.
  by_cases hP0 : P.card = 0
  · have hP_emp : P = ∅ := Finset.card_eq_zero.mp hP0
    have hY_emp : Y = ∅ := by rw [← hNbr_all, hP_emp, Finset.biUnion_empty]
    simp [Y, hY_emp]
  -- Assume `|P| ≥ 1` and suppose for contradiction `|Y| ≥ |P|`.
  have hP_pos : 1 ≤ P.card := by omega
  by_contra hlt
  have hY_ge : P.card ≤ Y.card := by
    change ¬ Y.card ≤ P.card - 1 at hlt
    omega
  -- Integer deficiency `δ(Q) = |Q| - |N_G(Q)|`.
  let defic : Finset (DNF V × LitSet V) → ℤ := fun Q =>
    (Q.card : ℤ) - ((Q.biUnion (frontierNbr Y)).card : ℤ)
  have hdef_empty : defic ∅ = 0 := by simp [defic]
  have hdef_all : defic P ≤ 0 := by
    dsimp [defic]
    rw [hNbr_all]
    omega
  let proper : Finset (Finset (DNF V × LitSet V)) := P.powerset.filter (· ≠ P)
  have hproper_ne : proper.Nonempty := by
    refine ⟨∅, Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (Finset.empty_subset P), ?_⟩⟩
    intro hemp
    have : P.card = 0 := by rw [← hemp, Finset.card_empty]
    omega
  obtain ⟨Q, hQ_mem, hQ_max⟩ := Finset.exists_max_image proper defic hproper_ne
  rcases Finset.mem_filter.mp hQ_mem with ⟨hQ_pow, hQ_ne⟩
  have hQ_sub : Q ⊆ P := Finset.mem_powerset.mp hQ_pow
  have hQ_max_all : ∀ Q' ⊆ P, defic Q' ≤ defic Q := by
    intro Q' hQ'
    by_cases hEq : Q' = P
    · rw [hEq]
      have h0_mem : ∅ ∈ proper :=
        Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (Finset.empty_subset P), fun h => by
          have : P.card = 0 := by rw [← h, Finset.card_empty]
          omega⟩
      have h0_le : defic ∅ ≤ defic Q := hQ_max ∅ h0_mem
      linarith
    · exact hQ_max Q' (Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hQ', hEq⟩)
  let YQ : Finset V := Q.biUnion (frontierNbr Y)
  let PQ : Finset (DNF V × LitSet V) := P \ Q
  let resNbr : (DNF V × LitSet V) → Finset V := fun p => frontierNbr Y p \ YQ
  -- Verify Hall's condition on `(PQ, resNbr)`.
  have hHall : ∀ s : Finset { p // p ∈ PQ },
      s.card ≤ (s.biUnion fun p => resNbr p.1).card := by
    intro s
    let R : Finset (DNF V × LitSet V) := s.image Subtype.val
    have hR_sub : R ⊆ PQ := by
      intro p hp
      rcases Finset.mem_image.mp hp with ⟨p', _, rfl⟩
      exact p'.2
    have hR_card : R.card = s.card := Finset.card_image_of_injective s Subtype.coe_injective
    have hR_biUnion : R.biUnion resNbr = s.biUnion (fun p => resNbr p.1) := by
      ext y
      simp [R]
    have hQR_sub : Q ∪ R ⊆ P := Finset.union_subset hQ_sub (hR_sub.trans Finset.sdiff_subset)
    have hQR_disj : Disjoint Q R :=
      Finset.disjoint_left.mpr fun p hpQ hpR => (Finset.mem_sdiff.mp (hR_sub hpR)).2 hpQ
    have hQR_card : (Q ∪ R).card = Q.card + R.card := Finset.card_union_of_disjoint hQR_disj
    have hNbr_split : (Q ∪ R).biUnion (frontierNbr Y) = YQ ∪ R.biUnion resNbr := by
      ext y
      simp only [Finset.mem_union, Finset.mem_biUnion, YQ, resNbr, Finset.mem_sdiff]
      constructor
      · rintro ⟨p, hpQ | hpR, hyp⟩
        · left; exact ⟨p, hpQ, hyp⟩
        · by_cases hyQ : ∃ q ∈ Q, y ∈ frontierNbr Y q
          · left; exact hyQ
          · right; exact ⟨p, hpR, hyp, hyQ⟩
      · rintro (⟨p, hpQ, hyp⟩ | ⟨p, hpR, hyp, _⟩)
        · exact ⟨p, Or.inl hpQ, hyp⟩
        · exact ⟨p, Or.inr hpR, hyp⟩
    have hNbr_disj : Disjoint YQ (R.biUnion resNbr) := by
      rw [Finset.disjoint_left]
      intro y hyQ hyR
      rcases Finset.mem_biUnion.mp hyR with ⟨p, _, hyp⟩
      exact (Finset.mem_sdiff.mp hyp).2 hyQ
    have hNbr_card : ((Q ∪ R).biUnion (frontierNbr Y)).card = YQ.card + (R.biUnion resNbr).card := by
      rw [hNbr_split, Finset.card_union_of_disjoint hNbr_disj]
    have hle : defic (Q ∪ R) ≤ defic Q := hQ_max_all (Q ∪ R) hQR_sub
    dsimp [defic] at hle
    rw [hQR_card, hNbr_card] at hle
    change ((Q.card + R.card : ℕ) : ℤ) - ((YQ.card + (R.biUnion resNbr).card : ℕ) : ℤ) ≤
      (Q.card : ℤ) - (YQ.card : ℤ) at hle
    rw [← hR_card, ← hR_biUnion]
    omega
  -- Apply Mathlib's Hall's Marriage Theorem on `{ p // p ∈ PQ }`.
  obtain ⟨f, hf_inj, hf_mem⟩ :=
    (Finset.all_card_le_biUnion_card_iff_existsInjective'
      (fun p : { p // p ∈ PQ } => resNbr p.1)).mp hHall
  -- For each `p : { p // p ∈ PQ }`, choose polarity `pol p` so `insert ⟨f p, pol p⟩ p.1.2 ∈ p.1.1`.
  let pol : { p // p ∈ PQ } → Bool := fun p => decide (insert ⟨f p, true⟩ p.1.2 ∈ p.1.1)
  have hpol_mem : ∀ p : { p // p ∈ PQ }, insert ⟨f p, pol p⟩ p.1.2 ∈ p.1.1 := by
    intro p
    have hfn : f p ∈ frontierNbr Y p.1 := (Finset.mem_sdiff.mp (hf_mem p)).1
    have hor := (Finset.mem_filter.mp hfn).2
    by_cases ht : insert ⟨f p, true⟩ p.1.2 ∈ p.1.1
    · simp only [pol, decide_eq_true ht]
      exact ht
    · simp only [pol, decide_eq_false ht]
      exact hor.resolve_left ht
  -- Claim 1: `PQ` is nonempty; pick `p₀ ∈ PQ` and apply minimal unsatisfiability.
  have hPQ_ne : PQ.Nonempty := by
    by_contra hemp
    have hPQ0 : PQ = ∅ := Finset.not_nonempty_iff_eq_empty.mp hemp
    have hsub : P ⊆ Q := Finset.sdiff_eq_empty_iff_subset.mp hPQ0
    exact hQ_ne (Finset.Subset.antisymm hQ_sub hsub)
  rcases hPQ_ne with ⟨p₀_val, hp₀_mem⟩
  let p₀ : { p // p ∈ PQ } := ⟨p₀_val, hp₀_mem⟩
  have hp₀_P : p₀.1 ∈ P := (Finset.mem_sdiff.mp p₀.2).1
  have hp₀_D : p₀.1.1 ∈ 𝒟 := (hP_props p₀.1 hp₀_P).1
  have hp₀_vars : litSetVars p₀.1.2 ⊆ U := (hP_props p₀.1 hp₀_P).2.2.2.1
  have hfp₀_Y : f p₀ ∈ Y := (Finset.mem_filter.mp (Finset.mem_sdiff.mp (hf_mem p₀)).1).1
  have hℓ₀_not_mem : Lit.mk (f p₀) (pol p₀) ∉ p₀.1.2 := fun h =>
    (Finset.mem_sdiff.mp hfp₀_Y).2 (hp₀_vars (Finset.mem_image.mpr ⟨_, h, rfl⟩))
  let T₀ : LitSet V := insert ⟨f p₀, pol p₀⟩ p₀.1.2
  have hT₀_mem : T₀ ∈ p₀.1.1 := hpol_mem p₀
  have hS₀_ssub : p₀.1.2 ⊂ T₀ := Finset.ssubset_insert hℓ₀_not_mem
  obtain ⟨α, hα⟩ := h𝒟.2.2 p₀.1.1 hp₀_D T₀ hT₀_mem p₀.1.2 hS₀_ssub
  -- Verify `α` satisfies the auxiliary condition `𝒟'` for every `D ∈ 𝒟`.
  have hclaim1 : ∀ D ∈ 𝒟,
      (∃ T ∈ D, litSetVars T ⊆ U ∪ YQ ∧ TermSat α T) ∨
      (∃ S, (D, S) ∈ PQ ∧ TermSat α S) := by
    have hcommon : ∀ D ∈ 𝒟, ∀ T' ∈ D, TermSat α T' →
        (∃ T ∈ D, litSetVars T ⊆ U ∪ YQ ∧ TermSat α T) ∨
        (∃ S, (D, S) ∈ PQ ∧ TermSat α S) := by
      intro D hD T' hT'D hsatT'
      by_cases hsub : litSetVars T' ⊆ U ∪ YQ
      · exact Or.inl ⟨T', hT'D, hsub, hsatT'⟩
      · right
        rcases Finset.not_subset.mp hsub with ⟨y, hyT', hy_not⟩
        have hyV : y ∈ dnfSetVars 𝒟 :=
          Finset.mem_biUnion.mpr ⟨D, hD, Finset.mem_biUnion.mpr ⟨T', hT'D, hyT'⟩⟩
        have hyU : y ∉ U := fun h => hy_not (Finset.mem_union_left YQ h)
        have hyYQ : y ∉ YQ := fun h => hy_not (Finset.mem_union_right U h)
        have hyY : y ∈ Y := Finset.mem_sdiff.mpr ⟨hyV, hyU⟩
        rcases (hprop4 D hD T' hT'D y hyY hyT').2 with ⟨ℓ, hℓT', hℓvar, _, hDS_P, _⟩
        have hDS_notQ : (D, T'.erase ℓ) ∉ Q := by
          intro hmemQ
          apply hyYQ
          refine Finset.mem_biUnion.mpr ⟨(D, T'.erase ℓ), hmemQ, ?_⟩
          refine Finset.mem_filter.mpr ⟨hyY, ?_⟩
          have hins : insert ℓ (T'.erase ℓ) = T' := Finset.insert_erase hℓT'
          cases hpol : ℓ.pol
          · right
            have hℓeq : ℓ = ⟨y, false⟩ := Lit.ext hℓvar hpol
            rw [← hℓeq, hins]
            exact hT'D
          · left
            have hℓeq : ℓ = ⟨y, true⟩ := Lit.ext hℓvar hpol
            rw [← hℓeq, hins]
            exact hT'D
        refine ⟨T'.erase ℓ, Finset.mem_sdiff.mpr ⟨hDS_P, hDS_notQ⟩, ?_⟩
        intro ℓ' hℓ'
        exact hsatT' ℓ' (Finset.mem_of_mem_erase hℓ')
    intro D hD
    by_cases hEq : D = p₀.1.1
    · subst hEq
      rcases hα _ (Finset.mem_insert_self _ _) with ⟨T', hT', hsatT'⟩
      rcases Finset.mem_insert.mp hT' with rfl | hT'_er
      · exact Or.inr ⟨p₀.1.2, p₀.2, hsatT'⟩
      · exact hcommon p₀.1.1 hD T' (Finset.mem_of_mem_erase hT'_er) hsatT'
    · rcases hα D (Finset.mem_insert_of_mem (Finset.mem_erase.mpr ⟨hEq, hD⟩)) with ⟨T', hT'D, hsatT'⟩
      exact hcommon D hD T' hT'D hsatT'
  -- Claim 2: Modify `α` on `Y_free = Y \ YQ` along `f` to satisfy `𝒟` (contradiction!).
  let α' : V → Bool := fun v =>
    if hv : ∃ p : { p // p ∈ PQ }, f p = v then pol (Classical.choose hv) else α v
  have hα'_agree : ∀ v ∈ U ∪ YQ, α' v = α v := by
    intro v hv
    have hno : ¬ ∃ p : { p // p ∈ PQ }, f p = v := by
      rintro ⟨p, rfl⟩
      rcases Finset.mem_sdiff.mp (hf_mem p) with ⟨hfn, hnotYQ⟩
      have hfpY : f p ∈ Y := (Finset.mem_filter.mp hfn).1
      rcases Finset.mem_union.mp hv with hvU | hvYQ
      · exact (Finset.mem_sdiff.mp hfpY).2 hvU
      · exact hnotYQ hvYQ
    simp only [α', hno, ↓reduceDIte]
  have hα'_match : ∀ p : { p // p ∈ PQ }, α' (f p) = pol p := by
    intro p
    have hex : ∃ q : { p // p ∈ PQ }, f q = f p := ⟨p, rfl⟩
    simp only [α', hex, ↓reduceDIte]
    have hq : Classical.choose hex = p := hf_inj (Classical.choose_spec hex)
    rw [hq]
  apply h𝒟.2.1
  refine ⟨α', fun D hD => ?_⟩
  rcases hclaim1 D hD with ⟨T, hTD, hTvars, hsatT⟩ | ⟨S, hDS_PQ, hsatS⟩
  · refine ⟨T, hTD, fun ℓ hℓ => ?_⟩
    have hvar : ℓ.var ∈ U ∪ YQ := hTvars (Finset.mem_image.mpr ⟨ℓ, hℓ, rfl⟩)
    show α' ℓ.var = ℓ.pol
    rw [hα'_agree ℓ.var hvar]
    exact hsatT ℓ hℓ
  · let p : { p // p ∈ PQ } := ⟨(D, S), hDS_PQ⟩
    have hSvars : litSetVars S ⊆ U := (hP_props (D, S) (Finset.mem_sdiff.mp hDS_PQ).1).2.2.2.1
    refine ⟨insert ⟨f p, pol p⟩ S, hpol_mem p, fun ℓ hℓ => ?_⟩
    rcases Finset.mem_insert.mp hℓ with rfl | hℓS
    · exact hα'_match p
    · have hvar : ℓ.var ∈ U ∪ YQ :=
        Finset.mem_union_left YQ (hSvars (Finset.mem_image.mpr ⟨ℓ, hℓS, rfl⟩))
      show α' ℓ.var = ℓ.pol
      rw [hα'_agree ℓ.var hvar]
      exact hsatS ℓ hℓS

/-! ### 5. Theorem 1, All Four Corollaries, and Settlement of Nordström–Razborov Conjecture 1 -/

/-- **Theorem 1 (Exact Bound):** For every minimally unsatisfiable `k`-DNF set `𝒟` (`k ≥ 1`),
with `m = |𝒟|` and `B = k(m - 1)`,
`|Vars(𝒟)| ≤ m * ∑_{j=1}^{k-1} B^j + (m * B^{k-1} - 1)`
(using `ℕ` subtraction `x - 1 = max(0, x - 1)` and `0^0 = 1`). -/
theorem theorem1_exact_bound {V : Type*} [DecidableEq V] {k : ℕ} (hk : 1 ≤ k)
    {𝒟 : Finset (DNF V)} (h𝒟 : IsMinUnsatKDNF k 𝒟) :
    let m := 𝒟.card
    let B := k * (m - 1)
    (dnfSetVars 𝒟).card ≤ (m * ∑ j ∈ Finset.Ico 1 k, B ^ j) + (m * B ^ (k - 1) - 1) := by
  intro m B
  obtain ⟨U, P, hU_sub, hU_card, hP_props, hP_card, hprop4⟩ :=
    lemma1_hitting_tree_split hk h𝒟
  have hY_card : (dnfSetVars 𝒟 \ U).card ≤ P.card - 1 :=
    lemma2_tarsi_hall_elimination h𝒟 hP_props hprop4
  have hsplit : (dnfSetVars 𝒟).card = U.card + (dnfSetVars 𝒟 \ U).card := by
    have hs := Finset.card_sdiff_of_subset hU_sub
    have hle : U.card ≤ (dnfSetVars 𝒟).card := Finset.card_le_card hU_sub
    omega
  change U.card ≤ m * ∑ j ∈ Finset.Ico 1 k, B ^ j at hU_card
  change P.card ≤ m * B ^ (k - 1) at hP_card
  omega

/-- **Corollary 1 (`m = 1`):** Any minimally unsatisfiable `k`-DNF set of size `1` has `0`
variables (`D₁ = ∅`). -/
theorem corollary_m_eq_one {V : Type*} [DecidableEq V] {k : ℕ} (hk : 1 ≤ k)
    {𝒟 : Finset (DNF V)} (h𝒟 : IsMinUnsatKDNF k 𝒟) (hm : 𝒟.card = 1) :
    (dnfSetVars 𝒟).card = 0 := by
  have h := theorem1_exact_bound hk h𝒟
  dsimp only at h
  rw [hm] at h
  simp only [Nat.sub_self, mul_zero, one_mul] at h
  have hsum0 : ∑ j ∈ Finset.Ico 1 k, (0 : ℕ) ^ j = 0 := by
    refine Finset.sum_eq_zero fun j hj => ?_
    have hj1 : 1 ≤ j := (Finset.mem_Ico.mp hj).1
    exact zero_pow (by omega)
  have hpow : (0 : ℕ) ^ (k - 1) ≤ 1 := by
    cases hkm : k - 1 with
    | zero => simp
    | succ r => simp [zero_pow (Nat.succ_ne_zero r)]
  rw [hsum0] at h
  omega

/-- **Corollary 2 (`k = 1`, Tarsi's 1986 Lemma):** Every minimally unsatisfiable `1`-DNF (CNF
clause) set `𝒟` satisfies `|Vars(𝒟)| ≤ |𝒟| - 1`. -/
theorem corollary_tarsi_k_eq_one {V : Type*} [DecidableEq V]
    {𝒟 : Finset (DNF V)} (h𝒟 : IsMinUnsatKDNF 1 𝒟) :
    (dnfSetVars 𝒟).card ≤ 𝒟.card - 1 := by
  have h := theorem1_exact_bound (le_refl 1) h𝒟
  simpa using h

/-- **Corollary 3 (`k = 2, m ≥ 2`):** Every minimally unsatisfiable `2`-DNF set `𝒟` of size
`m ≥ 2` satisfies `|Vars(𝒟)| ≤ 4m(m - 1) - 1 < 4m^2`. -/
theorem corollary_k_eq_two {V : Type*} [DecidableEq V]
    {𝒟 : Finset (DNF V)} (h𝒟 : IsMinUnsatKDNF 2 𝒟) (hm : 2 ≤ 𝒟.card) :
    (dnfSetVars 𝒟).card ≤ 4 * 𝒟.card * (𝒟.card - 1) - 1 ∧
    (dnfSetVars 𝒟).card < 4 * 𝒟.card ^ 2 := by
  have h := theorem1_exact_bound (by omega : 1 ≤ 2) h𝒟
  dsimp only at h
  have hIco : ∑ j ∈ Finset.Ico 1 2, (2 * (𝒟.card - 1)) ^ j = 2 * (𝒟.card - 1) := by
    have : Finset.Ico 1 2 = {1} := by decide
    rw [this, Finset.sum_singleton, pow_one]
  rw [hIco, show (2 : ℕ) - 1 = 1 by omega, pow_one] at h
  have hpos : 1 ≤ 𝒟.card * (2 * (𝒟.card - 1)) := by
    have : 2 * (𝒟.card - 1) ≥ 2 := by omega
    nlinarith
  have hle : (dnfSetVars 𝒟).card ≤ 4 * 𝒟.card * (𝒟.card - 1) - 1 := by
    have heq : 𝒟.card * (2 * (𝒟.card - 1)) + (𝒟.card * (2 * (𝒟.card - 1)) - 1) =
        4 * 𝒟.card * (𝒟.card - 1) - 1 := by
      have : 𝒟.card * (2 * (𝒟.card - 1)) + 𝒟.card * (2 * (𝒟.card - 1)) =
          4 * 𝒟.card * (𝒟.card - 1) := by ring
      omega
    omega
  have hlt : (dnfSetVars 𝒟).card < 4 * 𝒟.card ^ 2 := by
    have hstep : 4 * 𝒟.card * (𝒟.card - 1) ≤ 4 * 𝒟.card ^ 2 := by
      rw [sq]
      have : 𝒟.card - 1 ≤ 𝒟.card := Nat.sub_le _ _
      nlinarith
    have hpos4 : 1 ≤ 4 * 𝒟.card * (𝒟.card - 1) := by nlinarith
    omega
  exact ⟨hle, hlt⟩

private lemma geometric_sum_le_two_pow_sub_two {B : ℕ} (hB : 2 ≤ B) :
    ∀ k : ℕ, 2 ≤ k → ∑ j ∈ Finset.Ico 1 k, B ^ j ≤ 2 * B ^ (k - 1) - 2 := by
  intro k hk
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases hk1 : k = 1
    · subst hk1
      have : Finset.Ico 1 (1 + 1) = {1} := by decide
      rw [this, Finset.sum_singleton, pow_one]
      omega
    · have hk2 : 2 ≤ k := by omega
      have hih := ih hk2
      rw [Finset.sum_Ico_succ_top (by omega : 1 ≤ k)]
      have hpow_ge : 2 * B ^ (k - 1) ≤ B ^ k := by
        have hsucc : B ^ k = B * B ^ (k - 1) := by
          rw [← pow_succ', Nat.sub_add_cancel (by omega : 1 ≤ k)]
        rw [hsucc]
        exact Nat.mul_le_mul_right _ hB
      have hpow_pos : 2 ≤ 2 * B ^ (k - 1) := by
        have : 1 ≤ B ^ (k - 1) := Nat.one_le_pow _ _ (by omega)
        omega
      rw [show k + 1 - 1 = k by omega]
      omega

/-- **Corollary 4 (`k ≥ 2, m ≥ 2`):** Every minimally unsatisfiable `k`-DNF set `𝒟` with
`k ≥ 2` and `m = |𝒟| ≥ 2` satisfies
`|Vars(𝒟)| ≤ 3 k^{k-1} m (m - 1)^{k-1} - 2m - 1 < 3 k^{k-1} m^k`. -/
theorem corollary_general_bound {V : Type*} [DecidableEq V] {k : ℕ} (hk : 2 ≤ k)
    {𝒟 : Finset (DNF V)} (h𝒟 : IsMinUnsatKDNF k 𝒟) (hm : 2 ≤ 𝒟.card) :
    (dnfSetVars 𝒟).card ≤ 3 * k ^ (k - 1) * 𝒟.card * (𝒟.card - 1) ^ (k - 1) - 2 * 𝒟.card - 1 ∧
    (dnfSetVars 𝒟).card < 3 * k ^ (k - 1) * 𝒟.card ^ k := by
  set m := 𝒟.card
  set B := k * (m - 1)
  have hB : 2 ≤ B := by
    dsimp [B]
    exact le_trans (by omega : 2 ≤ 2 * 1) (Nat.mul_le_mul hk (by omega : 1 ≤ m - 1))
  have hmain : (dnfSetVars 𝒟).card ≤ (m * ∑ j ∈ Finset.Ico 1 k, B ^ j) + (m * B ^ (k - 1) - 1) :=
    theorem1_exact_bound (by omega : 1 ≤ k) h𝒟
  have hgeom : ∑ j ∈ Finset.Ico 1 k, B ^ j ≤ 2 * B ^ (k - 1) - 2 :=
    geometric_sum_le_two_pow_sub_two hB k hk
  have hBpow_ge : 1 ≤ B ^ (k - 1) := Nat.one_le_pow _ _ (by omega)
  have hBpow_eq : B ^ (k - 1) = k ^ (k - 1) * (m - 1) ^ (k - 1) := Nat.mul_pow k (m - 1) (k - 1)
  have hle : (dnfSetVars 𝒟).card ≤ 3 * k ^ (k - 1) * m * (m - 1) ^ (k - 1) - 2 * m - 1 := by
    set X := m * B ^ (k - 1)
    have hmul : m * ∑ j ∈ Finset.Ico 1 k, B ^ j ≤ m * (2 * B ^ (k - 1) - 2) :=
      Nat.mul_le_mul_left m hgeom
    have hsub1 : m * (2 * B ^ (k - 1) - 2) = 2 * X - 2 * m := by
      rw [Nat.mul_sub_left_distrib]
      dsimp [X]
      ring_nf
    have hX_ge : m ≤ X := by
      dsimp [X]
      exact le_trans (by omega : m ≤ m * 1) (Nat.mul_le_mul_left m hBpow_ge)
    have hcomb : (2 * X - 2 * m) + (X - 1) = 3 * X - 2 * m - 1 := by omega
    have hrew : 3 * X = 3 * k ^ (k - 1) * m * (m - 1) ^ (k - 1) := by
      dsimp [X]
      rw [hBpow_eq]
      ring
    rw [← hrew]
    omega
  have hlt : (dnfSetVars 𝒟).card < 3 * k ^ (k - 1) * m ^ k := by
    have hpow_le : (m - 1) ^ (k - 1) ≤ m ^ (k - 1) := Nat.pow_le_pow_left (Nat.sub_le m 1) (k - 1)
    have hmk : m * m ^ (k - 1) = m ^ k := by
      rw [← pow_succ', Nat.sub_add_cancel (by omega : 1 ≤ k)]
    have hprod_le : 3 * k ^ (k - 1) * m * (m - 1) ^ (k - 1) ≤ 3 * k ^ (k - 1) * m ^ k := by
      calc
        3 * k ^ (k - 1) * m * (m - 1) ^ (k - 1)
            ≤ 3 * k ^ (k - 1) * m * m ^ (k - 1) := Nat.mul_le_mul_left _ hpow_le
        _ = 3 * k ^ (k - 1) * (m * m ^ (k - 1)) := by ring
        _ = 3 * k ^ (k - 1) * m ^ k := by rw [hmk]
    have hpos : 1 ≤ 3 * k ^ (k - 1) * m ^ k := by
      have h1 : 1 ≤ k ^ (k - 1) := Nat.one_le_pow _ _ (by omega)
      have h2 : 1 ≤ m ^ k := Nat.one_le_pow _ _ (by omega)
      nlinarith
    omega
  exact ⟨hle, hlt⟩

/-- **Nordström–Razborov Conjecture 1 (2009 / 2011, `arXiv:0910.3127v2` §5):**
For every positive integer `k ≥ 1`, every minimally unsatisfiable `k`-DNF set `𝒟` satisfies
`|Vars(𝒟)| < 3 * k^(k - 1) * |𝒟|^k` (hence `O_k(|𝒟|^k)` variables). -/
theorem nordstrom_razborov_conjecture_1 {V : Type*} [DecidableEq V] {k : ℕ} (hk : 1 ≤ k)
    {𝒟 : Finset (DNF V)} (h𝒟 : IsMinUnsatKDNF k 𝒟) :
    (dnfSetVars 𝒟).card < 3 * k ^ (k - 1) * 𝒟.card ^ k := by
  have hm1 : 1 ≤ 𝒟.card := one_le_card_of_minUnsat h𝒟
  by_cases hm : 𝒟.card = 1
  · rw [corollary_m_eq_one hk h𝒟 hm, hm, one_pow, mul_one]
    have : 1 ≤ k ^ (k - 1) := Nat.one_le_pow _ _ (by omega)
    omega
  · have hm2 : 2 ≤ 𝒟.card := by omega
    by_cases hk1 : k = 1
    · subst hk1
      have ht := corollary_tarsi_k_eq_one h𝒟
      simp only [Nat.sub_self, pow_zero, mul_one, pow_one]
      omega
    · exact (corollary_general_bound (by omega : 2 ≤ k) h𝒟 hm2).2

#print axioms lemma1_hitting_tree_split
#print axioms lemma2_tarsi_hall_elimination
#print axioms theorem1_exact_bound
#print axioms corollary_m_eq_one
#print axioms corollary_tarsi_k_eq_one
#print axioms corollary_k_eq_two
#print axioms corollary_general_bound
#print axioms nordstrom_razborov_conjecture_1

end OpenMath.NordstromRazborovConj1
