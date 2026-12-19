import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

/-!
# Polynomial-Size s-Linear Resolution Refutations of `Ord_n`, `GGT_n`, and `GT'_{n,ρ}`

Formalization of `targets/buss-johannsen-2017-s-linear-ord/PROOF.md`, resolving in the negative
two open problems of Sam Buss and Jan Johannsen, *"On Linear Resolution"*, Journal on
Satisfiability, Boolean Modeling and Computation 10(1):23–35 (2016/2017), `DOI:10.3233/SAT190112`,
Section 3 (p. 10):
- *"Does tree-like resolution simulate s-linear resolution?"* (**NO**, via Theorem 1 + Bonet–Galesi 2001)
- *"Does regular resolution simulate s-linear resolution?"* (**NO**, via Theorem 3 + `AJPU07` Theorem 3.10)

## Primary-Source Definitions & Main Theorems

1. **s-Linear Resolution (`SLinearDerivation`, `SLinearRefutation`, Buss–Johannsen Def. 2, p. 3):**
   Non-tautological clauses as `Finset (Lit V)`; resolution `IsResolvent` (unique complementary
   pivot, non-tautological resolvent); derivations `C₀, …, C_L` with `C₀ ∈ Γ`, `C_L = target`,
   and each step either an input resolution with `D ∈ Γ` or a backarc to `C_k` (`k < i`) with
   subsumption `C_{i+1} ⊆ C_i` (or strict subsumption `C_{i+1} ⊂ C_i` when `strict = true`).
   Includes soundness (`SLinearRefutation.unsat`).
2. **Ordering Principle `Ord_n` (`ordAxioms`, Buss–Johannsen Def. 13, p. 8):**
   Variables `x_{i,j}` for `i < j` with `x_{j,i} ≡ ¬x_{i,j}`; maximality clauses `M_i^{(n)}` and
   transitivity clauses `T_{i,j,k}`.
   - **`theorem1_ord_sLinearRefutation`:** For every `n ≥ 4`, constructs a strict s-linear
     refutation of `Ord_n` with exact inference count
     `4/3 * n^3 - 6 * n^2 + 29/3 * n + 1` (i.e., `3 * L + 18 * n^2 = 4 * n^3 + 29 * n + 3`).
3. **Guarded Ordering Principle `GGT_n` (`ggtAxioms`, Buss–Johannsen §3, p. 10):**
   Cyclic-invariant disjoint guards `(r(i,j,k), s(i,j,k))` replacing each `T_{i,j,k}` by
   `T_{i,j,k} ∨ x_{r,s}` and `T_{i,j,k} ∨ ¬x_{r,s}`.
   - **`lift_ord_to_ggt`** and **`theorem2_ggt_sLinearRefutation`:** For every `n ≥ 5` and every
     legal guard `G : BJGuard n`, constructs a strict s-linear refutation of `GGT_n` with at most
     `4 * n^3 - 18 * n^2 + 29 * n + 3` inferences (plus `nonempty_bjGuard`).
4. **`AJPU07` Guarded Ordering Principle `GT'_{n,ρ}` (`ajpuAxioms`, Alekhnovich–Johannsen–
   Pitassi–Urquhart 2007, Def. 3.3, p. 85):**
   All `n(n-1)` separate variables `x_{i,j}` (`i ≠ j`), equivalence axioms `x_{i,j} ∨ x_{j,i}` and
   `¬x_{i,j} ∨ ¬x_{j,i}`, maximality axioms `⋁_{k ≠ j} x_{k,j}`, and guarded transitivity axioms
   for completely arbitrary cyclically-invariant guard function `ρ : T → X` (allowing arbitrary
   overlaps between `ρ(i₁,i₂,i₃)` and `{i₁,i₂,i₃}`).
   - **`lift_ord_to_ajpu`** and **`theorem3_ajpu_sLinearRefutation`:** For every `n ≥ 4` and every
     `ρ : AJPUGuard n`, constructs a strict s-linear refutation of `GT'_{n,ρ}` with at most
     `8 * n^3 - 34 * n^2 + 60 * n + 4 ≤ 8 * n^3` inferences.
-/

namespace OpenMath.BussJohannsen2017SLinearOrd

/-! ## Section 1: Literals, Clauses, Resolution, and s-Linear Resolution (Buss–Johannsen Def. 2) -/

/-- A propositional literal over variable type `V`. -/
inductive Lit (V : Type*) where
  | pos : V → Lit V
  | neg : V → Lit V
  deriving DecidableEq, Repr

namespace Lit

/-- Underlying variable of a literal. -/
def var {V : Type*} : Lit V → V
  | pos v => v
  | neg v => v

/-- Complementary literal. -/
def negate {V : Type*} : Lit V → Lit V
  | pos v => neg v
  | neg v => pos v

@[simp] lemma var_pos {V : Type*} (v : V) : (pos v).var = v := rfl
@[simp] lemma var_neg {V : Type*} (v : V) : (neg v).var = v := rfl
@[simp] lemma negate_pos {V : Type*} (v : V) : (pos v).negate = neg v := rfl
@[simp] lemma negate_neg {V : Type*} (v : V) : (neg v).negate = pos v := rfl

@[simp] lemma negate_negate {V : Type*} (l : Lit V) : l.negate.negate = l := by
  cases l <;> rfl

@[simp] lemma var_negate {V : Type*} (l : Lit V) : l.negate.var = l.var := by
  cases l <;> rfl

lemma negate_ne_self {V : Type*} (l : Lit V) : l.negate ≠ l := by
  cases l <;> simp

lemma negate_injective {V : Type*} : Function.Injective (negate (V := V)) := by
  intro a b h
  have := congrArg negate h
  simpa using this

@[simp] lemma negate_inj {V : Type*} {a b : Lit V} : a.negate = b.negate ↔ a = b :=
  negate_injective.eq_iff

lemma eq_negate_iff {V : Type*} {a b : Lit V} : a = b.negate ↔ a.negate = b := by
  constructor <;> (rintro rfl; simp)

/-- Boolean evaluation of a literal under a truth assignment `α : V → Bool`. -/
def eval {V : Type*} (α : V → Bool) : Lit V → Bool
  | pos v => α v
  | neg v => !(α v)

@[simp] lemma eval_negate {V : Type*} (α : V → Bool) (l : Lit V) :
    l.negate.eval α = !(l.eval α) := by
  cases l <;> simp [eval]

end Lit

/-- A propositional clause represented as a finite set of literals. -/
abbrev Clause (V : Type*) := Finset (Lit V)

/-- Non-tautology condition (Buss–Johannsen p. 2): no complementary literal pair occurs. -/
def IsNonTaut {V : Type*} (C : Clause V) : Prop :=
  ∀ l ∈ C, l.negate ∉ C

lemma isNonTaut_empty {V : Type*} : IsNonTaut (∅ : Clause V) := by
  intro l hl
  exact absurd hl (Finset.notMem_empty l)

lemma IsNonTaut.subset {V : Type*} {C₁ C₂ : Clause V} (h : IsNonTaut C₂) (hsub : C₁ ⊆ C₂) :
    IsNonTaut C₁ :=
  fun l hl hl' => h l (hsub hl) (hsub hl')

lemma IsNonTaut.erase {V : Type*} [DecidableEq V] {C : Clause V} (h : IsNonTaut C) (l : Lit V) :
    IsNonTaut (C.erase l) :=
  h.subset (Finset.erase_subset l C)

lemma IsNonTaut.insert {V : Type*} [DecidableEq V] {C : Clause V} (h : IsNonTaut C)
    {l : Lit V} (hl : l.negate ∉ C) : IsNonTaut (insert l C) := by
  intro x hx hx'
  rcases Finset.mem_insert.mp hx with rfl | hxC
  · rcases Finset.mem_insert.mp hx' with hEq | hC
    · exact Lit.negate_ne_self x hEq
    · exact hl hC
  · rcases Finset.mem_insert.mp hx' with hEq | hC
    · have : x = l.negate := Lit.eq_negate_iff.mpr hEq
      exact hl (this ▸ hxC)
    · exact h x hxC hC

lemma IsNonTaut.union {V : Type*} [DecidableEq V] {C₁ C₂ : Clause V}
    (h₁ : IsNonTaut C₁) (h₂ : IsNonTaut C₂)
    (hcross : ∀ l ∈ C₁, l.negate ∉ C₂) : IsNonTaut (C₁ ∪ C₂) := by
  intro l hl hl'
  rcases Finset.mem_union.mp hl with hl1 | hl2 <;>
  rcases Finset.mem_union.mp hl' with hl'1 | hl'2
  · exact h₁ l hl1 hl'1
  · exact hcross l hl1 hl'2
  · exact hcross l.negate hl'1 (by simpa using hl2)
  · exact h₂ l hl2 hl'2

/-- Truth evaluation of a clause under an assignment `α : V → Bool`. -/
def Clause.eval {V : Type*} (α : V → Bool) (C : Clause V) : Prop :=
  ∃ l ∈ C, l.eval α = true

/-- Resolution rule: `R` is the non-tautological resolvent of `C₁` and `C₂` on some pivot `l`. -/
def IsResolvent {V : Type*} [DecidableEq V] (C₁ C₂ R : Clause V) : Prop :=
  ∃ l : Lit V, l ∈ C₁ ∧ l.negate ∈ C₂ ∧ R = (C₁.erase l) ∪ (C₂.erase l.negate) ∧ IsNonTaut R

lemma IsResolvent.nonTaut {V : Type*} [DecidableEq V] {C₁ C₂ R : Clause V}
    (h : IsResolvent C₁ C₂ R) : IsNonTaut R := by
  rcases h with ⟨_, _, _, _, hNT⟩
  exact hNT

/-- Whenever `R` is a non-tautological resolvent of `C₁` and `C₂` on `l`,
    the complementary pivot `l ∈ C₁` with `l.negate ∈ C₂` is unique. -/
lemma IsResolvent.unique_pivot {V : Type*} [DecidableEq V] {C₁ C₂ R : Clause V}
    {l l' : Lit V} (hR : R = (C₁.erase l) ∪ (C₂.erase l.negate)) (hNT : IsNonTaut R)
    (hl'1 : l' ∈ C₁) (hl'2 : l'.negate ∈ C₂) : l' = l := by
  by_contra hne
  have h1 : l' ∈ R := by
    rw [hR]
    exact Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨hne, hl'1⟩)
  have h2 : l'.negate ∈ R := by
    rw [hR]
    exact Finset.mem_union_right _
      (Finset.mem_erase.mpr ⟨fun h => hne (Lit.negate_inj.mp h), hl'2⟩)
  exact hNT l' h1 h2

lemma IsResolvent.sound {V : Type*} [DecidableEq V] {C₁ C₂ R : Clause V}
    {α : V → Bool} (h : IsResolvent C₁ C₂ R) (h₁ : C₁.eval α) (h₂ : C₂.eval α) : R.eval α := by
  rcases h with ⟨l, _, _, rfl, _⟩
  rcases h₁ with ⟨l₁, hl₁, he₁⟩
  rcases h₂ with ⟨l₂, hl₂, he₂⟩
  by_cases h1 : l₁ = l
  · subst h1
    have h2 : l₂ ≠ l₁.negate := by
      rintro rfl
      rw [Lit.eval_negate, he₁] at he₂
      simp at he₂
    exact ⟨l₂, Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨h2, hl₂⟩), he₂⟩
  · exact ⟨l₁, Finset.mem_union_left _ (Finset.mem_erase.mpr ⟨h1, hl₁⟩), he₁⟩

lemma IsResolvent.image {V W : Type*} [DecidableEq V] [DecidableEq W]
    {f : Lit V → Lit W} (hf_inj : Function.Injective f)
    (hf_neg : ∀ l, f l.negate = (f l).negate)
    {C₁ C₂ R : Clause V} (h : IsResolvent C₁ C₂ R) :
    IsResolvent (C₁.image f) (C₂.image f) (R.image f) := by
  rcases h with ⟨l, hl1, hl2, rfl, hNT⟩
  refine ⟨f l, Finset.mem_image_of_mem f hl1, ?_, ?_, ?_⟩
  · rw [← hf_neg]
    exact Finset.mem_image_of_mem f hl2
  · rw [Finset.image_union, Finset.image_erase hf_inj, ← hf_neg, Finset.image_erase hf_inj]
  · intro x hx hx'
    rcases Finset.mem_image.mp hx with ⟨a, ha, rfl⟩
    rcases Finset.mem_image.mp hx' with ⟨b, hb, hb_eq⟩
    rw [← hf_neg] at hb_eq
    have : b = a.negate := hf_inj hb_eq
    exact hNT a ha (this ▸ hb)

/-- **Definition 2 (Buss–Johannsen 2016/2017, p. 3):**
    An s-linear resolution derivation from `Γ` is a nonempty sequence of non-tautological
    clauses `C₀, …, C_L` with `C₀ ∈ Γ`, deriving `target := C_L`, where for each `i < L`,
    `C_{i+1}` is either the resolvent of `C_i` with an axiom `D ∈ Γ` or the resolvent of `C_i`
    with an earlier clause `C_k` (`k < i`) satisfying subsumption `C_{i+1} ⊆ C_i`.
    When `strict = true`, every backarc satisfies **strict** subsumption `C_{i+1} ⊂ C_i`. -/
structure SLinearDerivation {V : Type*} [DecidableEq V]
    (Γ : Set (Clause V)) (strict : Bool := false) where
  clauses : List (Clause V)
  nonempty : clauses ≠ []
  start_mem : clauses.head nonempty ∈ Γ
  start_nonTaut : IsNonTaut (clauses.head nonempty)
  valid_step : ∀ (i : ℕ) (hi : i + 1 < clauses.length),
    (∃ D ∈ Γ, IsNonTaut D ∧ IsResolvent clauses[i] D clauses[i + 1]) ∨
    (∃ (k : ℕ) (hk : k < i),
      IsResolvent clauses[i] clauses[k] clauses[i + 1] ∧
      (if strict then clauses[i + 1] ⊂ clauses[i] else clauses[i + 1] ⊆ clauses[i]))

/-- An s-linear resolution refutation of `Γ` (an s-linear derivation ending at `∅`). -/
structure SLinearRefutation {V : Type*} [DecidableEq V]
    (Γ : Set (Clause V)) (strict : Bool := false) extends SLinearDerivation Γ strict where
  end_empty : clauses.getLast nonempty = ∅

namespace SLinearDerivation

/-- The derived (final) clause `C_L` of an s-linear derivation. -/
def target {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    (d : SLinearDerivation Γ strict) : Clause V :=
  d.clauses.getLast d.nonempty

/-- Number of resolution inferences in an s-linear derivation (`L` for sequence `C₀, …, C_L`). -/
def inferences {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    (d : SLinearDerivation Γ strict) : ℕ :=
  d.clauses.length - 1

/-- Every strict s-linear derivation is a standard Definition 2 s-linear derivation. -/
def toStandard {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) : SLinearDerivation Γ false where
  clauses := d.clauses
  nonempty := d.nonempty
  start_mem := d.start_mem
  start_nonTaut := d.start_nonTaut
  valid_step i hi := by
    rcases d.valid_step i hi with hIn | ⟨k, hk, hRes, hSub⟩
    · exact Or.inl hIn
    · exact Or.inr ⟨k, hk, hRes, hSub.subset⟩

@[simp] lemma toStandard_inferences {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) : d.toStandard.inferences = d.inferences := rfl

@[simp] lemma toStandard_target {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) : d.toStandard.target = d.target := rfl

lemma length_pos {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    (d : SLinearDerivation Γ strict) : 0 < d.clauses.length :=
  List.length_pos_of_ne_nil d.nonempty

lemma length_eq_inferences_add_one {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    {strict : Bool} (d : SLinearDerivation Γ strict) :
    d.clauses.length = d.inferences + 1 := by
  have := d.length_pos
  unfold inferences
  omega

lemma getElem_inferences_eq_target {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    {strict : Bool} (d : SLinearDerivation Γ strict) :
    d.clauses[d.inferences]'(by have := d.length_eq_inferences_add_one; omega) = d.target := by
  unfold target inferences
  exact (List.getLast_eq_getElem d.nonempty).symm

lemma all_nonTaut {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    (d : SLinearDerivation Γ strict) :
    ∀ (i : ℕ) (hi : i < d.clauses.length), IsNonTaut d.clauses[i] := by
  intro i hi
  cases i with
  | zero =>
    simpa [List.head_eq_getElem_zero] using d.start_nonTaut
  | succ j =>
    rcases d.valid_step j hi with ⟨_, _, _, hRes⟩ | ⟨_, _, hRes, _⟩
    · exact hRes.nonTaut
    · exact hRes.nonTaut

/-- Soundness of s-linear resolution: any assignment satisfying `Γ` satisfies every clause
    in any s-linear derivation from `Γ`. -/
theorem sound {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    (d : SLinearDerivation Γ strict)
    {α : V → Bool} (hα : ∀ C ∈ Γ, C.eval α) :
    ∀ (i : ℕ) (hi : i < d.clauses.length), d.clauses[i].eval α := by
  intro i
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    intro hi
    cases i with
    | zero =>
      have h0 : d.clauses[0] = d.clauses.head d.nonempty :=
        (List.head_eq_getElem_zero d.nonempty).symm
      rw [h0]
      exact hα _ d.start_mem
    | succ j =>
      have hj : j < d.clauses.length := Nat.lt_of_succ_lt hi
      have hej := ih j (Nat.lt_succ_self j) hj
      rcases d.valid_step j hi with ⟨D, hD, _, hRes⟩ | ⟨k, hk, hRes, _⟩
      · exact hRes.sound hej (hα D hD)
      · exact hRes.sound hej (ih k (Nat.lt_trans hk (Nat.lt_succ_self j)) (Nat.lt_trans hk hj))

/-- Clause `C` appears somewhere in `d`. -/
def HasClause {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    (d : SLinearDerivation Γ strict) (C : Clause V) : Prop :=
  C ∈ d.clauses

/-- Clause `C` appears strictly before the last clause of `d` (eligible as a backarc). -/
def HasStrictHistory {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    (d : SLinearDerivation Γ strict) (C : Clause V) : Prop :=
  ∃ (k : ℕ) (hk : k + 1 < d.clauses.length), d.clauses[k] = C

lemma hasClause_target {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    (d : SLinearDerivation Γ strict) : d.HasClause d.target :=
  List.getLast_mem d.nonempty

lemma HasClause.of_prefix {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    {d₁ d₂ : SLinearDerivation Γ strict}
    (hpre : d₁.clauses <+: d₂.clauses) {C : Clause V} (h : d₁.HasClause C) : d₂.HasClause C :=
  hpre.subset h

lemma HasStrictHistory.of_prefix {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    {d₁ d₂ : SLinearDerivation Γ strict}
    (hpre : d₁.clauses <+: d₂.clauses) {C : Clause V} (h : d₁.HasStrictHistory C) :
    d₂.HasStrictHistory C := by
  rcases h with ⟨k, hk, hEq⟩
  rcases hpre with ⟨ext, hext⟩
  refine ⟨k, by rw [← hext, List.length_append]; omega, ?_⟩
  simp [← hext, List.getElem_append_left (Nat.lt_of_succ_lt hk), hEq]

lemma HasClause.toStrictHistory_of_lt {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    {strict : Bool} {d₁ d₂ : SLinearDerivation Γ strict}
    (hpre : d₁.clauses <+: d₂.clauses) (hlt : d₁.clauses.length < d₂.clauses.length)
    {C : Clause V} (h : d₁.HasClause C) : d₂.HasStrictHistory C := by
  rcases List.mem_iff_getElem.mp h with ⟨k, hk, hEq⟩
  rcases hpre with ⟨ext, hext⟩
  refine ⟨k, by omega, ?_⟩
  simp [← hext, List.getElem_append_left hk, hEq]

lemma head_eq_of_prefix {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    {d₁ d₂ : SLinearDerivation Γ strict} (hpre : d₁.clauses <+: d₂.clauses) :
    d₂.clauses.head d₂.nonempty = d₁.clauses.head d₁.nonempty := by
  rcases hpre with ⟨ext, hext⟩
  have h1 : d₂.clauses.head d₂.nonempty =
      (d₁.clauses ++ ext).head (by rw [hext]; exact d₂.nonempty) := by
    congr 1; exact hext.symm
  rw [h1, List.head_append_of_ne_nil d₁.nonempty]

/-- Start a strict s-linear derivation with a single axiom `C ∈ Γ`. -/
def singleton {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (C : Clause V) (hC : C ∈ Γ) (hNT : IsNonTaut C) : SLinearDerivation Γ true where
  clauses := [C]
  nonempty := List.cons_ne_nil C []
  start_mem := hC
  start_nonTaut := hNT
  valid_step i hi := by simp at hi

@[simp] lemma singleton_clauses {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (C : Clause V) (hC : C ∈ Γ) (hNT : IsNonTaut C) :
    (singleton C hC hNT).clauses = [C] := rfl

@[simp] lemma singleton_target {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (C : Clause V) (hC : C ∈ Γ) (hNT : IsNonTaut C) :
    (singleton C hC hNT).target = C := rfl

@[simp] lemma singleton_inferences {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (C : Clause V) (hC : C ∈ Γ) (hNT : IsNonTaut C) :
    (singleton C hC hNT).inferences = 0 := rfl

/-- Append one input resolution step to a strict s-linear derivation. -/
def snocIn {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true)
    (D : Clause V) (hD : D ∈ Γ) (hNT : IsNonTaut D)
    (next : Clause V) (hRes : IsResolvent d.target D next) : SLinearDerivation Γ true where
  clauses := d.clauses ++ [next]
  nonempty := List.append_ne_nil_of_right_ne_nil _ (List.cons_ne_nil next [])
  start_mem := by
    rw [List.head_append_of_ne_nil d.nonempty]
    exact d.start_mem
  start_nonTaut := by
    rw [List.head_append_of_ne_nil d.nonempty]
    exact d.start_nonTaut
  valid_step i hi := by
    rw [List.length_append, List.length_singleton] at hi
    by_cases hlt : i + 1 < d.clauses.length
    · have hi' : i < d.clauses.length := Nat.lt_of_succ_lt hlt
      simp only [List.getElem_append_left hi', List.getElem_append_left hlt]
      rcases d.valid_step i hlt with hIn | ⟨k, hk, hR, hSub⟩
      · exact Or.inl hIn
      · exact Or.inr ⟨k, hk,
          by simpa [List.getElem_append_left (Nat.lt_trans hk hi')] using hR, hSub⟩
    · have hlen := d.length_pos
      have hi_eq : i = d.clauses.length - 1 := by omega
      have hi' : i < d.clauses.length := by omega
      have hcur : (d.clauses ++ [next])[i]'(by simp; omega) = d.target := by
        rw [List.getElem_append_left hi']
        simpa [hi_eq, target] using (List.getLast_eq_getElem d.nonempty).symm
      have hnext : (d.clauses ++ [next])[i + 1]'(by simp; omega) = next := by
        rw [List.getElem_append_right (by omega)]
        have hidx : i + 1 - d.clauses.length = 0 := by omega
        simp [hidx]
      rw [hcur, hnext]
      exact Or.inl ⟨D, hD, hNT, hRes⟩

@[simp] lemma snocIn_clauses {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) (D : Clause V) (hD : D ∈ Γ) (hNT : IsNonTaut D)
    (next : Clause V) (hRes : IsResolvent d.target D next) :
    (d.snocIn D hD hNT next hRes).clauses = d.clauses ++ [next] := rfl

@[simp] lemma snocIn_target {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) (D : Clause V) (hD : D ∈ Γ) (hNT : IsNonTaut D)
    (next : Clause V) (hRes : IsResolvent d.target D next) :
    (d.snocIn D hD hNT next hRes).target = next :=
  List.getLast_concat

lemma snocIn_prefix {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) (D : Clause V) (hD : D ∈ Γ) (hNT : IsNonTaut D)
    (next : Clause V) (hRes : IsResolvent d.target D next) :
    d.clauses <+: (d.snocIn D hD hNT next hRes).clauses :=
  List.prefix_append d.clauses [next]

@[simp] lemma snocIn_inferences {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) (D : Clause V) (hD : D ∈ Γ) (hNT : IsNonTaut D)
    (next : Clause V) (hRes : IsResolvent d.target D next) :
    (d.snocIn D hD hNT next hRes).inferences = d.inferences + 1 := by
  have := d.length_pos
  unfold inferences
  simp
  omega

/-- Append one strictly-subsumed backarc resolution step to a strict s-linear derivation. -/
def snocBack {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true)
    (C_prev : Clause V) (hHist : d.HasStrictHistory C_prev)
    (next : Clause V) (hRes : IsResolvent d.target C_prev next) (hSub : next ⊂ d.target) :
    SLinearDerivation Γ true where
  clauses := d.clauses ++ [next]
  nonempty := List.append_ne_nil_of_right_ne_nil _ (List.cons_ne_nil next [])
  start_mem := by
    rw [List.head_append_of_ne_nil d.nonempty]
    exact d.start_mem
  start_nonTaut := by
    rw [List.head_append_of_ne_nil d.nonempty]
    exact d.start_nonTaut
  valid_step i hi := by
    rw [List.length_append, List.length_singleton] at hi
    by_cases hlt : i + 1 < d.clauses.length
    · have hi' : i < d.clauses.length := Nat.lt_of_succ_lt hlt
      simp only [List.getElem_append_left hi', List.getElem_append_left hlt]
      rcases d.valid_step i hlt with hIn | ⟨k, hk, hR, hS⟩
      · exact Or.inl hIn
      · exact Or.inr ⟨k, hk,
          by simpa [List.getElem_append_left (Nat.lt_trans hk hi')] using hR, hS⟩
    · have hlen := d.length_pos
      have hi_eq : i = d.clauses.length - 1 := by omega
      have hi' : i < d.clauses.length := by omega
      have hcur : (d.clauses ++ [next])[i]'(by simp; omega) = d.target := by
        rw [List.getElem_append_left hi']
        simpa [hi_eq, target] using (List.getLast_eq_getElem d.nonempty).symm
      have hnext : (d.clauses ++ [next])[i + 1]'(by simp; omega) = next := by
        rw [List.getElem_append_right (by omega)]
        have hidx : i + 1 - d.clauses.length = 0 := by omega
        simp [hidx]
      rcases hHist with ⟨k, hk, hEq⟩
      have hk_lt_i : k < i := by omega
      have hCk : (d.clauses ++ [next])[k]'(by simp; omega) = C_prev := by
        rw [List.getElem_append_left (Nat.lt_of_succ_lt hk)]
        exact hEq
      exact Or.inr ⟨k, hk_lt_i, by simpa [hcur, hnext, hCk] using hRes,
        by simpa [hcur, hnext] using hSub⟩

@[simp] lemma snocBack_clauses {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) (C_prev : Clause V) (hHist : d.HasStrictHistory C_prev)
    (next : Clause V) (hRes : IsResolvent d.target C_prev next) (hSub : next ⊂ d.target) :
    (d.snocBack C_prev hHist next hRes hSub).clauses = d.clauses ++ [next] := rfl

@[simp] lemma snocBack_target {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) (C_prev : Clause V) (hHist : d.HasStrictHistory C_prev)
    (next : Clause V) (hRes : IsResolvent d.target C_prev next) (hSub : next ⊂ d.target) :
    (d.snocBack C_prev hHist next hRes hSub).target = next :=
  List.getLast_concat

lemma snocBack_prefix {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) (C_prev : Clause V) (hHist : d.HasStrictHistory C_prev)
    (next : Clause V) (hRes : IsResolvent d.target C_prev next) (hSub : next ⊂ d.target) :
    d.clauses <+: (d.snocBack C_prev hHist next hRes hSub).clauses :=
  List.prefix_append d.clauses [next]

@[simp] lemma snocBack_inferences {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearDerivation Γ true) (C_prev : Clause V) (hHist : d.HasStrictHistory C_prev)
    (next : Clause V) (hRes : IsResolvent d.target C_prev next) (hSub : next ⊂ d.target) :
    (d.snocBack C_prev hHist next hRes hSub).inferences = d.inferences + 1 := by
  have := d.length_pos
  unfold inferences
  simp
  omega

end SLinearDerivation

namespace SLinearRefutation

/-- Every strict s-linear refutation is a standard Definition 2 s-linear refutation. -/
def toStandard {V : Type*} [DecidableEq V] {Γ : Set (Clause V)}
    (d : SLinearRefutation Γ true) : SLinearRefutation Γ false :=
  { d.toSLinearDerivation.toStandard with end_empty := d.end_empty }

/-- Soundness for refutations: no satisfiable clause set `Γ` admits an s-linear refutation. -/
theorem unsat {V : Type*} [DecidableEq V] {Γ : Set (Clause V)} {strict : Bool}
    (d : SLinearRefutation Γ strict) : ¬ ∃ α : V → Bool, ∀ C ∈ Γ, C.eval α := by
  rintro ⟨α, hα⟩
  have hlen := d.length_pos
  have hlast := d.sound hα (d.clauses.length - 1) (by omega)
  have hEq : d.clauses[d.clauses.length - 1] = ∅ := by
    rw [← List.getLast_eq_getElem d.nonempty]
    exact d.end_empty
  rw [hEq] at hlast
  rcases hlast with ⟨l, hl, _⟩
  exact Finset.notMem_empty l hl

end SLinearRefutation

/-! ## Section 2: Ordering Principle `Ord_n` (Buss–Johannsen Definition 13, p. 8) -/

/-- Variables `x_{i,j}` (`i < j`) of `Ord_n` (and `GGT_n`), with `x_{j,i} ≡ ¬x_{i,j}`. -/
abbrev OrdVar (n : ℕ) := { p : Fin n × Fin n // p.1 < p.2 }

/-- Directed literal `x_{i,j}` for distinct `i, j : Fin n`: `pos (i, j)` if `i < j`,
    and `neg (j, i)` if `j < i`. -/
def ordLit {n : ℕ} (i j : Fin n) (h : i ≠ j) : Lit (OrdVar n) :=
  if hij : i < j then Lit.pos ⟨(i, j), hij⟩
  else Lit.neg ⟨(j, i), lt_of_le_of_ne (not_lt.mp hij) h.symm⟩

@[simp] lemma ordLit_negate {n : ℕ} (i j : Fin n) (h : i ≠ j) :
    (ordLit i j h).negate = ordLit j i h.symm := by
  unfold ordLit
  by_cases hij : i < j
  · have hji : ¬ (j < i) := not_lt_of_gt hij
    simp [hij, hji]
  · have hji : j < i := lt_of_le_of_ne (not_lt.mp hij) h.symm
    simp [hij, hji]

lemma ordLit_eq_iff {n : ℕ} {i j a b : Fin n} (hij : i ≠ j) (hab : a ≠ b) :
    ordLit i j hij = ordLit a b hab ↔ i = a ∧ j = b := by
  constructor
  · intro h
    by_cases h1 : i < j <;> by_cases h2 : a < b
    · simp only [ordLit, h1, h2, ↓reduceDIte, Lit.pos.injEq, Subtype.mk.injEq, Prod.mk.injEq] at h
      exact h
    · simp only [ordLit, h1, h2, ↓reduceDIte, reduceCtorEq] at h
    · simp only [ordLit, h1, h2, ↓reduceDIte, reduceCtorEq] at h
    · simp only [ordLit, h1, h2, ↓reduceDIte, Lit.neg.injEq, Subtype.mk.injEq, Prod.mk.injEq] at h
      exact ⟨h.2, h.1⟩
  · rintro ⟨rfl, rfl⟩
    rfl

lemma ordLit_eq_negate_iff {n : ℕ} {i j a b : Fin n} (hij : i ≠ j) (hab : a ≠ b) :
    ordLit i j hij = (ordLit a b hab).negate ↔ i = b ∧ j = a := by
  rw [ordLit_negate, ordLit_eq_iff]

lemma ordLit_var_mem {n : ℕ} (i j : Fin n) (hij : i ≠ j) :
    ((ordLit i j hij).var.1.1 = i ∧ (ordLit i j hij).var.1.2 = j) ∨
    ((ordLit i j hij).var.1.1 = j ∧ (ordLit i j hij).var.1.2 = i) := by
  unfold ordLit
  split_ifs
  · exact Or.inl ⟨rfl, rfl⟩
  · exact Or.inr ⟨rfl, rfl⟩

lemma ordLit_var_eq_iff {n : ℕ} {i j a b : Fin n} (hij : i ≠ j) (hab : a ≠ b) :
    (ordLit i j hij).var = (ordLit a b hab).var ↔ (i = a ∧ j = b) ∨ (i = b ∧ j = a) := by
  constructor
  · intro h
    rcases ordLit_var_mem i j hij with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;>
    rcases ordLit_var_mem a b hab with ⟨h3, h4⟩ | ⟨h3, h4⟩
    · exact Or.inl ⟨by rw [← h1, h, h3], by rw [← h2, h, h4]⟩
    · exact Or.inr ⟨by rw [← h1, h, h3], by rw [← h2, h, h4]⟩
    · exact Or.inr ⟨by rw [← h2, h, h4], by rw [← h1, h, h3]⟩
    · exact Or.inl ⟨by rw [← h2, h, h4], by rw [← h1, h, h3]⟩
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · rfl
    · rw [← ordLit_negate i j hij, Lit.var_negate]

/-- Every literal over `OrdVar n` is `ordLit i j hij` for unique distinct `i, j : Fin n`. -/
lemma lit_eq_ordLit {n : ℕ} (l : Lit (OrdVar n)) :
    ∃ (i j : Fin n) (hij : i ≠ j), l = ordLit i j hij := by
  cases l with
  | pos v =>
    refine ⟨v.1.1, v.1.2, ne_of_lt v.2, ?_⟩
    simp [ordLit, v.2]
  | neg v =>
    refine ⟨v.1.2, v.1.1, ne_of_gt v.2, ?_⟩
    have hnot : ¬ (v.1.2 < v.1.1) := not_lt_of_gt v.2
    simp [ordLit, hnot]

/-- Helper: `starClause i S = { x_{i, j} | j ∈ S \ {i} }`. -/
def starClause {n : ℕ} (i : Fin n) (S : Finset (Fin n)) : Clause (OrdVar n) :=
  (S.erase i).attach.image (fun j => ordLit i j.1 (Finset.ne_of_mem_erase j.2).symm)

lemma mem_starClause {n : ℕ} {i : Fin n} {S : Finset (Fin n)} {l : Lit (OrdVar n)} :
    l ∈ starClause i S ↔ ∃ j ∈ S, ∃ h : i ≠ j, l = ordLit i j h := by
  unfold starClause
  simp only [Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists, Finset.mem_erase]
  constructor
  · rintro ⟨j, ⟨hji, hjS⟩, rfl⟩
    exact ⟨j, hjS, hji.symm, rfl⟩
  · rintro ⟨j, hjS, hij, rfl⟩
    exact ⟨j, ⟨hij.symm, hjS⟩, rfl⟩

lemma ordLit_mem_starClause {n : ℕ} {i a b : Fin n} {S : Finset (Fin n)} (hab : a ≠ b) :
    ordLit a b hab ∈ starClause i S ↔ a = i ∧ b ∈ S := by
  rw [mem_starClause]
  constructor
  · rintro ⟨j, hjS, hij, hEq⟩
    rcases (ordLit_eq_iff hab hij).mp hEq with ⟨rfl, rfl⟩
    exact ⟨rfl, hjS⟩
  · rintro ⟨rfl, hbS⟩
    exact ⟨b, hbS, hab, rfl⟩

lemma starClause_empty {n : ℕ} (i : Fin n) : starClause i ∅ = ∅ := by
  ext l
  simp [mem_starClause]

lemma starClause_insert {n : ℕ} {i r : Fin n} {S : Finset (Fin n)} (hir : i ≠ r) :
    starClause i (insert r S) = insert (ordLit i r hir) (starClause i S) := by
  ext l
  simp only [mem_starClause, Finset.mem_insert]
  constructor
  · rintro ⟨j, rfl | hjS, hij, rfl⟩
    · exact Or.inl rfl
    · exact Or.inr ⟨j, hjS, hij, rfl⟩
  · rintro (rfl | ⟨j, hjS, hij, rfl⟩)
    · exact ⟨r, Or.inl rfl, hir, rfl⟩
    · exact ⟨j, Or.inr hjS, hij, rfl⟩

lemma starClause_erase_self_eq {n : ℕ} (i : Fin n) (S : Finset (Fin n)) :
    starClause i (S.erase i) = starClause i S := by
  ext l
  simp only [mem_starClause, Finset.mem_erase]
  constructor
  · rintro ⟨j, ⟨_, hjS⟩, hij, rfl⟩
    exact ⟨j, hjS, hij, rfl⟩
  · rintro ⟨j, hjS, hij, rfl⟩
    exact ⟨j, ⟨hij.symm, hjS⟩, hij, rfl⟩

lemma starClause_nonTaut {n : ℕ} (i : Fin n) (S : Finset (Fin n)) :
    IsNonTaut (starClause i S) := by
  intro l hl hl'
  rcases mem_starClause.mp hl with ⟨j, _, hij, rfl⟩
  rw [ordLit_negate, ordLit_mem_starClause] at hl'
  exact hij hl'.1.symm

/-- Prefix set `{0, …, m - 1} ⊆ Fin n`. -/
def prefixSet (n m : ℕ) : Finset (Fin n) :=
  Finset.univ.filter (fun j : Fin n => j.val < m)

/-- Maximality clause `M_i^{(m)} = ⋁_{j < m, j ≠ i} x_{i,j}` (0-indexed).
    When `m = n`, this is Buss–Johannsen's Definition 13 maximality axiom `M_i^{(n)}`. -/
def ordMax (n m : ℕ) (i : Fin n) : Clause (OrdVar n) :=
  starClause i (prefixSet n m)

lemma ordMax_top_eq (n : ℕ) (i : Fin n) : ordMax n n i = starClause i Finset.univ := by
  unfold ordMax prefixSet
  congr 1
  ext j
  simp

lemma ordMax_nonTaut (n m : ℕ) (i : Fin n) : IsNonTaut (ordMax n m i) :=
  starClause_nonTaut i _

/-- Transitivity axiom `T_{i,j,k} = ¬x_{i,j} ∨ ¬x_{j,k} ∨ ¬x_{k,i} = x_{j,i} ∨ x_{k,j} ∨ x_{i,k}`
    (Buss–Johannsen Definition 13, p. 8). -/
def ordTrans {n : ℕ} (i j k : Fin n) (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i) :
    Clause (OrdVar n) :=
  {ordLit j i hij.symm, ordLit k j hjk.symm, ordLit i k hki.symm}

lemma ordTrans_nonTaut {n : ℕ} (i j k : Fin n) (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i) :
    IsNonTaut (ordTrans i j k hij hjk hki) := by
  intro l hl hl'
  unfold ordTrans at hl hl'
  simp only [Finset.mem_insert, Finset.mem_singleton] at hl hl'
  rcases hl with rfl | rfl | rfl <;>
  rcases hl' with h | h | h <;>
  rw [ordLit_negate, ordLit_eq_iff] at h <;>
  first
  | exact hij h.1
  | exact hij h.1.symm
  | exact hjk h.1
  | exact hjk h.1.symm
  | exact hki h.1
  | exact hki h.1.symm
  | exact hij h.2
  | exact hjk h.2
  | exact hki h.2

lemma ordTrans_cyclic {n : ℕ} (i j k : Fin n) (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i) :
    ordTrans i j k hij hjk hki = ordTrans j k i hjk hki hij := by
  ext l
  simp only [ordTrans, Finset.mem_insert, Finset.mem_singleton]
  tauto

/-- **Definition 13 (Buss–Johannsen 2016/2017, p. 8):** The ordering principle `Ord_n`. -/
def ordAxioms (n : ℕ) : Set (Clause (OrdVar n)) :=
  { C | (∃ i : Fin n, C = ordMax n n i) ∨
        (∃ (i j k : Fin n) (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i),
          C = ordTrans i j k hij hjk hki) }

lemma ordMax_mem_ordAxioms (n : ℕ) (i : Fin n) : ordMax n n i ∈ ordAxioms n :=
  Or.inl ⟨i, rfl⟩

lemma ordTrans_mem_ordAxioms {n : ℕ} (i j k : Fin n) (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i) :
    ordTrans i j k hij hjk hki ∈ ordAxioms n :=
  Or.inr ⟨i, j, k, hij, hjk, hki, rfl⟩

/-- A step in an `Ord_n` derivation that is either a transitivity input step or a strict backarc
    (i.e. NOT an input step using a maximality axiom `M_i^{(n)}`). -/
def IsOrdNonMaxStep {n : ℕ} (clauses : List (Clause (OrdVar n))) (i : ℕ)
    (hi : i + 1 < clauses.length) : Prop :=
  (∃ (a b c : Fin n) (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a),
    IsResolvent clauses[i] (ordTrans a b c hab hbc hca) clauses[i + 1]) ∨
  (∃ (k : ℕ) (hk : k < i),
    IsResolvent clauses[i] clauses[k] clauses[i + 1] ∧ clauses[i + 1] ⊂ clauses[i])

/-- A tracked set `maxSteps` of inference indices covering every maximality-axiom input step
    in a strict `Ord_n` derivation. -/
def MaxStepCover {n : ℕ} (d : SLinearDerivation (ordAxioms n) true) (maxSteps : Finset ℕ) : Prop :=
  ∀ (i : ℕ) (hi : i + 1 < d.clauses.length), i ∉ maxSteps → IsOrdNonMaxStep d.clauses i hi

lemma maxStepCover_singleton {n : ℕ} (C : Clause (OrdVar n))
    (hC : C ∈ ordAxioms n) (hNT : IsNonTaut C) :
    MaxStepCover (SLinearDerivation.singleton C hC hNT) ∅ := by
  intro i hi
  simp at hi

lemma maxStepCover_snocTrans {n : ℕ} (d : SLinearDerivation (ordAxioms n) true)
    {maxSteps : Finset ℕ} (hcov : MaxStepCover d maxSteps)
    (a b c : Fin n) (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a)
    (next : Clause (OrdVar n)) (hRes : IsResolvent d.target (ordTrans a b c hab hbc hca) next) :
    MaxStepCover
      (d.snocIn (ordTrans a b c hab hbc hca)
        (ordTrans_mem_ordAxioms a b c hab hbc hca)
        (ordTrans_nonTaut a b c hab hbc hca) next hRes)
      maxSteps := by
  intro i hi hni
  change IsOrdNonMaxStep (d.clauses ++ [next]) i (by simpa using hi)
  have hi_len : i + 1 < d.clauses.length + 1 := by simpa using hi
  by_cases hlt : i + 1 < d.clauses.length
  · have hi' : i < d.clauses.length := Nat.lt_of_succ_lt hlt
    rcases hcov i hlt hni with ⟨x, y, z, hxy, hyz, hzx, hR⟩ | ⟨k, hk, hR, hSub⟩
    · left
      refine ⟨x, y, z, hxy, hyz, hzx, ?_⟩
      simpa [List.getElem_append_left hi', List.getElem_append_left hlt] using hR
    · right
      refine ⟨k, hk, ?_, ?_⟩
      · simpa [List.getElem_append_left hi', List.getElem_append_left hlt,
               List.getElem_append_left (Nat.lt_trans hk hi')] using hR
      · simpa [List.getElem_append_left hi', List.getElem_append_left hlt] using hSub
  · left
    have hlen := d.length_pos
    have hi_eq : i = d.clauses.length - 1 := by omega
    have hi' : i < d.clauses.length := by omega
    have hcur : (d.clauses ++ [next])[i]'(by simp; omega) = d.target := by
      rw [List.getElem_append_left hi']
      simpa [hi_eq, SLinearDerivation.target] using (List.getLast_eq_getElem d.nonempty).symm
    have hnext : (d.clauses ++ [next])[i + 1]'(by simp; omega) = next := by
      rw [List.getElem_append_right (by omega)]
      have hidx : i + 1 - d.clauses.length = 0 := by omega
      simp [hidx]
    refine ⟨a, b, c, hab, hbc, hca, ?_⟩
    simpa [hcur, hnext] using hRes

lemma maxStepCover_snocBack {n : ℕ} (d : SLinearDerivation (ordAxioms n) true)
    {maxSteps : Finset ℕ} (hcov : MaxStepCover d maxSteps)
    (C_prev : Clause (OrdVar n)) (hHist : d.HasStrictHistory C_prev)
    (next : Clause (OrdVar n)) (hRes : IsResolvent d.target C_prev next) (hSub : next ⊂ d.target) :
    MaxStepCover (d.snocBack C_prev hHist next hRes hSub) maxSteps := by
  intro i hi hni
  change IsOrdNonMaxStep (d.clauses ++ [next]) i (by simpa using hi)
  have hi_len : i + 1 < d.clauses.length + 1 := by simpa using hi
  by_cases hlt : i + 1 < d.clauses.length
  · have hi' : i < d.clauses.length := Nat.lt_of_succ_lt hlt
    rcases hcov i hlt hni with ⟨x, y, z, hxy, hyz, hzx, hR⟩ | ⟨k, hk, hR, hS⟩
    · left
      refine ⟨x, y, z, hxy, hyz, hzx, ?_⟩
      simpa [List.getElem_append_left hi', List.getElem_append_left hlt] using hR
    · right
      refine ⟨k, hk, ?_, ?_⟩
      · simpa [List.getElem_append_left hi', List.getElem_append_left hlt,
               List.getElem_append_left (Nat.lt_trans hk hi')] using hR
      · simpa [List.getElem_append_left hi', List.getElem_append_left hlt] using hS
  · right
    have hlen := d.length_pos
    have hi_eq : i = d.clauses.length - 1 := by omega
    have hi' : i < d.clauses.length := by omega
    have hcur : (d.clauses ++ [next])[i]'(by simp; omega) = d.target := by
      rw [List.getElem_append_left hi']
      simpa [hi_eq, SLinearDerivation.target] using (List.getLast_eq_getElem d.nonempty).symm
    have hnext : (d.clauses ++ [next])[i + 1]'(by simp; omega) = next := by
      rw [List.getElem_append_right (by omega)]
      have hidx : i + 1 - d.clauses.length = 0 := by omega
      simp [hidx]
    rcases hHist with ⟨k, hk, hEq⟩
    have hk_lt : k < i := by omega
    have hCk : (d.clauses ++ [next])[k]'(by simp; omega) = C_prev := by
      rw [List.getElem_append_left (Nat.lt_of_succ_lt hk)]
      exact hEq
    refine ⟨k, hk_lt, ?_, ?_⟩
    · simpa [hcur, hnext, hCk] using hRes
    · simpa [hcur, hnext] using hSub

lemma maxStepCover_snocMax {n : ℕ} (d : SLinearDerivation (ordAxioms n) true)
    {maxSteps : Finset ℕ} (hcov : MaxStepCover d maxSteps)
    (j : Fin n) (next : Clause (OrdVar n)) (hRes : IsResolvent d.target (ordMax n n j) next) :
    MaxStepCover
      (d.snocIn (ordMax n n j) (ordMax_mem_ordAxioms n j) (ordMax_nonTaut n n j) next hRes)
      (insert d.inferences maxSteps) := by
  intro i hi hni
  change IsOrdNonMaxStep (d.clauses ++ [next]) i (by simpa using hi)
  have hi_len : i + 1 < d.clauses.length + 1 := by simpa using hi
  have hne : i ≠ d.inferences := fun h => hni (Finset.mem_insert.mpr (Or.inl h))
  have hni' : i ∉ maxSteps := fun h => hni (Finset.mem_insert.mpr (Or.inr h))
  have hlen := d.length_eq_inferences_add_one
  have hlt : i + 1 < d.clauses.length := by omega
  have hi' : i < d.clauses.length := Nat.lt_of_succ_lt hlt
  rcases hcov i hlt hni' with ⟨x, y, z, hxy, hyz, hzx, hR⟩ | ⟨k, hk, hR, hS⟩
  · left
    refine ⟨x, y, z, hxy, hyz, hzx, ?_⟩
    simpa [List.getElem_append_left hi', List.getElem_append_left hlt] using hR
  · right
    refine ⟨k, hk, ?_, ?_⟩
    · simpa [List.getElem_append_left hi', List.getElem_append_left hlt,
             List.getElem_append_left (Nat.lt_trans hk hi')] using hR
    · simpa [List.getElem_append_left hi', List.getElem_append_left hlt] using hS

/-! ## Section 3: Generic Star-Shift Lemma, Lemma A, Lemma B, Stages, and Theorem 1 (`Ord_n`) -/

/-- A clause `F` avoids a vertex set `S` if no literal of `F` mentions any endpoint in `S`. -/
def ClauseAvoids {n : ℕ} (F : Clause (OrdVar n)) (S : Finset (Fin n)) : Prop :=
  ∀ l ∈ F, l.var.1.1 ∉ S ∧ l.var.1.2 ∉ S

lemma clauseAvoids_subset {n : ℕ} {F : Clause (OrdVar n)} {S₁ S₂ : Finset (Fin n)}
    (h : ClauseAvoids F S₂) (hsub : S₁ ⊆ S₂) : ClauseAvoids F S₁ :=
  fun l hl => ⟨fun h1 => (h l hl).1 (hsub h1), fun h2 => (h l hl).2 (hsub h2)⟩

lemma clauseAvoids_insert_lit {n : ℕ} {F : Clause (OrdVar n)} {S : Finset (Fin n)}
    {u v : Fin n} (huv : u ≠ v) (hF : ClauseAvoids F S) (hu : u ∉ S) (hv : v ∉ S) :
    ClauseAvoids (insert (ordLit u v huv) F) S := by
  intro l hl
  rcases Finset.mem_insert.mp hl with rfl | hlF
  · rcases ordLit_var_mem u v huv with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> simp [h1, h2, hu, hv]
  · exact hF l hlF

lemma ordLit_not_mem_of_avoids {n : ℕ} {F : Clause (OrdVar n)} {S : Finset (Fin n)}
    (hF : ClauseAvoids F S) {a b : Fin n} (hab : a ≠ b) (hmem : a ∈ S ∨ b ∈ S) :
    ordLit a b hab ∉ F := by
  intro hl
  have ⟨h1, h2⟩ := hF _ hl
  rcases ordLit_var_mem a b hab with ⟨e1, e2⟩ | ⟨e1, e2⟩
  · rw [e1] at h1; rw [e2] at h2; rcases hmem with ha | hb <;> contradiction
  · rw [e1] at h1; rw [e2] at h2; rcases hmem with ha | hb <;> contradiction

lemma frame_star_star_nonTaut {n : ℕ} {F : Clause (OrdVar n)}
    {u v : Fin n} {S₁ S₂ : Finset (Fin n)}
    (hFNT : IsNonTaut F) (hF : ClauseAvoids F (S₁ ∪ S₂))
    (hv1 : v ∉ S₁) :
    IsNonTaut (F ∪ starClause u S₁ ∪ starClause v S₂) := by
  have h12 : IsNonTaut (F ∪ starClause u S₁) := by
    apply IsNonTaut.union hFNT (starClause_nonTaut u S₁)
    intro l hl hl'
    rcases mem_starClause.mp hl' with ⟨r, hr, hur, hEq⟩
    have hl_eq : l = ordLit r u hur.symm := by
      have := congrArg Lit.negate hEq
      simpa using this
    rw [hl_eq] at hl
    exact ordLit_not_mem_of_avoids hF hur.symm (Or.inl (Finset.mem_union_left _ hr)) hl
  apply IsNonTaut.union h12 (starClause_nonTaut v S₂)
  intro l hl hl'
  rcases mem_starClause.mp hl' with ⟨r, hr, hvr, hEq⟩
  have hl_eq : l = ordLit r v hvr.symm := by
    have := congrArg Lit.negate hEq
    simpa using this
  rw [hl_eq] at hl
  rcases Finset.mem_union.mp hl with hlF | hlS1
  · exact ordLit_not_mem_of_avoids hF hvr.symm (Or.inl (Finset.mem_union_right _ hr)) hlF
  · rcases (ordLit_mem_starClause hvr.symm).mp hlS1 with ⟨rfl, hvS1⟩
    exact hv1 hvS1

/-- Single star-shift step: resolve `F ∪ starClause u (insert r S₁) ∪ starClause v S₂` with
    `T_{u, r, v}` on pivot `x_{u, r}`, yielding
    `(insert x_{u, v} F) ∪ starClause u S₁ ∪ starClause v (insert r S₂)`. -/
lemma starShift_step_resolvent {n : ℕ} {F : Clause (OrdVar n)}
    {u v r : Fin n} (huv : u ≠ v) (hur : u ≠ r) (hvr : v ≠ r)
    {S₁ S₂ : Finset (Fin n)}
    (hr1 : r ∉ S₁)
    (hFNT : IsNonTaut F) (hFvu : ordLit v u huv.symm ∉ F)
    (hF : ClauseAvoids F (insert r (S₁ ∪ S₂)))
    (hu1 : u ∉ S₁) (hu2 : u ∉ S₂) (hv1 : v ∉ S₁) (hv2 : v ∉ S₂) :
    IsResolvent
      (F ∪ starClause u (insert r S₁) ∪ starClause v S₂)
      (ordTrans u r v hur hvr.symm huv.symm)
      (insert (ordLit u v huv) F ∪ starClause u S₁ ∪ starClause v (insert r S₂)) := by
  refine ⟨ordLit u r hur, ?_, ?_, ?_, ?_⟩
  · exact Finset.mem_union_left _ (Finset.mem_union_right _
      ((ordLit_mem_starClause hur).mpr ⟨rfl, Finset.mem_insert_self r S₁⟩))
  · simp [ordTrans]
  · have h_not_F : ordLit u r hur ∉ F :=
      ordLit_not_mem_of_avoids hF hur (Or.inr (Finset.mem_insert_self r _))
    have h_not_S1 : ordLit u r hur ∉ starClause u S₁ := by
      rw [ordLit_mem_starClause]; exact fun h => hr1 h.2
    have h_not_S2 : ordLit u r hur ∉ starClause v S₂ := by
      rw [ordLit_mem_starClause]; exact fun h => huv h.1
    have h_er_L :
        (F ∪ starClause u (insert r S₁) ∪ starClause v S₂).erase (ordLit u r hur) =
        F ∪ starClause u S₁ ∪ starClause v S₂ := by
      rw [starClause_insert hur]
      ext x
      simp only [Finset.mem_erase, Finset.mem_union, Finset.mem_insert]
      constructor
      · rintro ⟨hne, (hxF | rfl | hx1) | hx2⟩
        · exact Or.inl (Or.inl hxF)
        · exact absurd rfl hne
        · exact Or.inl (Or.inr hx1)
        · exact Or.inr hx2
      · rintro ((hxF | hx1) | hx2)
        · exact ⟨fun h => h_not_F (h ▸ hxF), Or.inl (Or.inl hxF)⟩
        · exact ⟨fun h => h_not_S1 (h ▸ hx1), Or.inl (Or.inr (Or.inr hx1))⟩
        · exact ⟨fun h => h_not_S2 (h ▸ hx2), Or.inr hx2⟩
    have h_er_T :
        (ordTrans u r v hur hvr.symm huv.symm).erase (ordLit u r hur).negate =
        {ordLit v r hvr, ordLit u v huv} := by
      rw [ordLit_negate]
      unfold ordTrans
      ext x
      simp only [Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro ⟨hne, rfl | rfl | rfl⟩
        · exact absurd rfl hne
        · exact Or.inl rfl
        · exact Or.inr rfl
      · rintro (rfl | rfl)
        · refine ⟨?_, Or.inr (Or.inl rfl)⟩
          intro h
          exact hvr ((ordLit_eq_iff hvr hur.symm).mp h).1
        · refine ⟨?_, Or.inr (Or.inr rfl)⟩
          intro h
          exact hur ((ordLit_eq_iff huv hur.symm).mp h).1
    rw [h_er_L, h_er_T, starClause_insert hvr]
    ext x
    simp only [Finset.mem_union, Finset.mem_insert, Finset.mem_singleton]
    tauto
  · have hNT' : IsNonTaut (insert (ordLit u v huv) F) :=
      hFNT.insert (by simpa using hFvu)
    have hsub : S₁ ∪ insert r S₂ ⊆ insert r (S₁ ∪ S₂) := by
      intro x hx
      simp only [Finset.mem_union, Finset.mem_insert] at hx ⊢
      tauto
    have hF' : ClauseAvoids (insert (ordLit u v huv) F) (S₁ ∪ insert r S₂) := by
      refine clauseAvoids_insert_lit huv (clauseAvoids_subset hF hsub) ?_ ?_
      · simp [hu1, hu2, hur]
      · simp [hv1, hv2, hvr]
    exact frame_star_star_nonTaut hNT' hF' hv1

/-- **Generic Star-Shift Lemma (Variant 1, `x_{u,v} ∈ F`):**
    Shifts `starClause u S₁` to `starClause v S₁` in exactly `S₁.card` transitivity input steps,
    preserving `maxSteps`. -/
lemma shiftStar_of_mem {n : ℕ} {F : Clause (OrdVar n)}
    {u v : Fin n} (huv : u ≠ v) (hFuv : ordLit u v huv ∈ F)
    (hFNT : IsNonTaut F)
    (S₁ S₂ : Finset (Fin n))
    (hF : ClauseAvoids F (S₁ ∪ S₂))
    (hu1 : u ∉ S₁) (hu2 : u ∉ S₂) (hv1 : v ∉ S₁) (hv2 : v ∉ S₂)
    {maxSteps : Finset ℕ}
    (d : SLinearDerivation (ordAxioms n) true)
    (ht : d.target = F ∪ starClause u S₁ ∪ starClause v S₂)
    (hcov : MaxStepCover d maxSteps) :
    ∃ d' : SLinearDerivation (ordAxioms n) true,
      d'.target = F ∪ starClause v (S₁ ∪ S₂) ∧
      d.clauses <+: d'.clauses ∧
      d'.inferences = d.inferences + S₁.card ∧
      MaxStepCover d' maxSteps := by
  induction S₁ using Finset.induction generalizing S₂ d with
  | empty =>
    refine ⟨d, ?_, List.prefix_refl _, by simp, hcov⟩
    rw [ht, starClause_empty, Finset.union_empty, Finset.empty_union]
  | insert r S₁ hr ih =>
    have hur : u ≠ r := fun h => hu1 (h ▸ Finset.mem_insert_self r S₁)
    have hvr : v ≠ r := fun h => hv1 (h ▸ Finset.mem_insert_self r S₁)
    have hu1' : u ∉ S₁ := fun h => hu1 (Finset.mem_insert_of_mem h)
    have hv1' : v ∉ S₁ := fun h => hv1 (Finset.mem_insert_of_mem h)
    have hFvu : ordLit v u huv.symm ∉ F := by
      have := hFNT (ordLit u v huv) hFuv
      simpa using this
    have hF' : ClauseAvoids F (insert r (S₁ ∪ S₂)) := by
      simpa [Finset.insert_union] using hF
    have hRes := starShift_step_resolvent huv hur hvr hr hFNT hFvu hF' hu1' hu2 hv1' hv2
    rw [Finset.insert_eq_of_mem hFuv, ← ht] at hRes
    let d1 := d.snocIn (ordTrans u r v hur hvr.symm huv.symm)
      (ordTrans_mem_ordAxioms u r v hur hvr.symm huv.symm)
      (ordTrans_nonTaut u r v hur hvr.symm huv.symm)
      (F ∪ starClause u S₁ ∪ starClause v (insert r S₂)) hRes
    have hcov1 : MaxStepCover d1 maxSteps :=
      maxStepCover_snocTrans d hcov u r v hur hvr.symm huv.symm _ hRes
    have hF'' : ClauseAvoids F (S₁ ∪ insert r S₂) := by
      refine clauseAvoids_subset hF' ?_
      intro x hx; simp only [Finset.mem_union, Finset.mem_insert] at hx ⊢; tauto
    rcases ih (insert r S₂) hF'' hu1' (by simp [hu2, hur]) hv1' (by simp [hv2, hvr])
      d1 (SLinearDerivation.snocIn_target _ _ _ _ _ _) hcov1 with ⟨d', ht', hpre, hinf, hcov'⟩
    have hEqU : S₁ ∪ insert r S₂ = insert r S₁ ∪ S₂ := by
      ext x; simp only [Finset.mem_union, Finset.mem_insert]; tauto
    refine ⟨d', ?_, (d.snocIn_prefix _ _ _ _ _).trans hpre, ?_, hcov'⟩
    · rw [ht', hEqU]
    · rw [hinf, SLinearDerivation.snocIn_inferences, Finset.card_insert_of_notMem hr]
      omega

/-- **Generic Star-Shift Lemma (Variant 2, `x_{u,v} ∉ F` and `S.Nonempty`):**
    Shifts `starClause u S` to `starClause v S` while inserting `x_{u,v}` into `F`,
    in exactly `S.card` transitivity input steps, preserving `maxSteps`. -/
lemma shiftStar_insert {n : ℕ} {F : Clause (OrdVar n)}
    {u v : Fin n} (huv : u ≠ v) (hFvu : ordLit v u huv.symm ∉ F)
    (hFNT : IsNonTaut F)
    (S : Finset (Fin n)) (hSne : S.Nonempty)
    (hF : ClauseAvoids F S)
    (hu : u ∉ S) (hv : v ∉ S)
    {maxSteps : Finset ℕ}
    (d : SLinearDerivation (ordAxioms n) true)
    (ht : d.target = F ∪ starClause u S)
    (hcov : MaxStepCover d maxSteps) :
    ∃ d' : SLinearDerivation (ordAxioms n) true,
      d'.target = insert (ordLit u v huv) F ∪ starClause v S ∧
      d.clauses <+: d'.clauses ∧
      d'.inferences = d.inferences + S.card ∧
      MaxStepCover d' maxSteps := by
  rcases hSne with ⟨r, hrS⟩
  let S₁ := S.erase r
  have hr1 : r ∉ S₁ := Finset.notMem_erase r S
  have hS_eq : insert r S₁ = S := Finset.insert_erase hrS
  have hur : u ≠ r := fun h => hu (h ▸ hrS)
  have hvr : v ≠ r := fun h => hv (h ▸ hrS)
  have hu1 : u ∉ S₁ := fun h => hu (Finset.mem_of_mem_erase h)
  have hv1 : v ∉ S₁ := fun h => hv (Finset.mem_of_mem_erase h)
  have hF' : ClauseAvoids F (insert r (S₁ ∪ ∅)) := by
    simpa [hS_eq] using hF
  have hRes := starShift_step_resolvent huv hur hvr hr1 hFNT hFvu hF'
    hu1 (Finset.notMem_empty u) hv1 (Finset.notMem_empty v)
  have hStart : F ∪ starClause u (insert r S₁) ∪ starClause v ∅ = d.target := by
    rw [hS_eq, starClause_empty, Finset.union_empty, ht]
  rw [hStart] at hRes
  let F' := insert (ordLit u v huv) F
  let d1 := d.snocIn (ordTrans u r v hur hvr.symm huv.symm)
    (ordTrans_mem_ordAxioms u r v hur hvr.symm huv.symm)
    (ordTrans_nonTaut u r v hur hvr.symm huv.symm)
    (F' ∪ starClause u S₁ ∪ starClause v {r}) hRes
  have hcov1 : MaxStepCover d1 maxSteps :=
    maxStepCover_snocTrans d hcov u r v hur hvr.symm huv.symm _ hRes
  have hU : S₁ ∪ {r} = S := by
    ext x
    simp only [S₁, Finset.mem_union, Finset.mem_erase, Finset.mem_singleton]
    by_cases hxr : x = r
    · subst hxr; simp [hrS]
    · simp [hxr]
  have hF'NT : IsNonTaut F' := hFNT.insert (by simpa using hFvu)
  have hF'av : ClauseAvoids F' (S₁ ∪ {r}) := by
    rw [hU]
    exact clauseAvoids_insert_lit huv hF hu hv
  rcases shiftStar_of_mem huv (Finset.mem_insert_self _ F) hF'NT S₁ {r} hF'av
    hu1 (by simp [hur]) hv1 (by simp [hvr]) d1 (SLinearDerivation.snocIn_target _ _ _ _ _ _) hcov1 with
    ⟨d', ht', hpre, hinf, hcov'⟩
  refine ⟨d', ?_, (d.snocIn_prefix _ _ _ _ _).trans hpre, ?_, hcov'⟩
  · rw [ht', hU]
  · have h1 : d1.inferences = d.inferences + 1 := SLinearDerivation.snocIn_inferences _ _ _ _ _ _
    have hcard : S₁.card + 1 = S.card := Finset.card_erase_add_one hrS
    omega

/-- Helper: resolving `insert l R` with `insert l.negate R` yields `R` with strict subsumption. -/
lemma resolvent_drop_head {V : Type*} [DecidableEq V] {l : Lit V} {R : Clause V}
    (hl : l ∉ R) (hnl : l.negate ∉ R) (hNT : IsNonTaut R) :
    IsResolvent (insert l R) (insert l.negate R) R ∧ R ⊂ insert l R := by
  refine ⟨⟨l, Finset.mem_insert_self l R, Finset.mem_insert_self l.negate R, ?_, hNT⟩, ?_⟩
  · rw [Finset.erase_insert hl, Finset.erase_insert hnl, Finset.union_idempotent]
  · exact Finset.ssubset_insert hl

/-- Helper: resolving `insert l C` with `insert l.negate D'` (`D' ⊆ C`) yields `C` strictly. -/
lemma resolvent_drop_sub {V : Type*} [DecidableEq V] {l : Lit V} {C D' : Clause V}
    (hl : l ∉ C) (hnl : l.negate ∉ D') (hsub : D' ⊆ C) (hNT : IsNonTaut C) :
    IsResolvent (insert l C) (insert l.negate D') C ∧ C ⊂ insert l C := by
  refine ⟨⟨l, Finset.mem_insert_self l C, Finset.mem_insert_self l.negate D', ?_, hNT⟩, ?_⟩
  · rw [Finset.erase_insert hl, Finset.erase_insert hnl, Finset.union_eq_left.mpr hsub]
  · exact Finset.ssubset_insert hl

/-- Helper: cardinality of `prefixSet n m` is `m` whenever `m ≤ n`. -/
lemma card_prefixSet {n m : ℕ} (hm : m ≤ n) : (prefixSet n m).card = m := by
  unfold prefixSet
  have hbij : (Finset.univ.filter (fun j : Fin n => j.val < m)).card = (Finset.range m).card := by
    apply Finset.card_bij (fun (j : Fin n) _ => j.val)
    · intro j hj
      exact Finset.mem_range.mpr (Finset.mem_filter.mp hj).2
    · intro a _ b _ h
      exact Fin.ext h
    · intro k hk
      have hkm : k < m := Finset.mem_range.mp hk
      exact ⟨⟨k, lt_of_lt_of_le hkm hm⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hkm⟩, rfl⟩
  rw [hbij, Finset.card_range]

/-- **Lemma A (`PROOF.md` L30–40):**
    For `3 ≤ m ≤ n`, extends a strict s-linear derivation ending at `M_{m-1}^{(m)}` (0-indexed)
    to `M_0^{(m-1)}` in exactly `m - 1` inferences. -/
lemma lemmaA_ord {n m : ℕ} (hm3 : 3 ≤ m) (hmn : m ≤ n)
    {maxSteps : Finset ℕ}
    (d : SLinearDerivation (ordAxioms n) true)
    (ht : d.target = ordMax n m ⟨m - 1, by omega⟩)
    (hcov : MaxStepCover d maxSteps)
    (hM0 : m = n ∨ d.HasClause (ordMax n m ⟨0, by omega⟩)) :
    ∃ (d' : SLinearDerivation (ordAxioms n) true) (maxSteps' : Finset ℕ),
      d'.target = ordMax n (m - 1) ⟨0, by omega⟩ ∧
      d.clauses <+: d'.clauses ∧
      d'.inferences = d.inferences + (m - 1) ∧
      MaxStepCover d' maxSteps' ∧
      maxSteps'.card ≤ maxSteps.card + (if m = n then 1 else 0) := by
  let v0 : Fin n := ⟨0, by omega⟩
  let vm : Fin n := ⟨m - 1, by omega⟩
  have hvm0 : vm ≠ v0 := by intro h; have := congrArg Fin.val h; dsimp [vm, v0] at this; omega
  let S : Finset (Fin n) := (prefixSet n (m - 1)).erase v0
  have hv0_mem : v0 ∈ prefixSet n (m - 1) := by simp [prefixSet, v0]; omega
  have hS_card : S.card = m - 2 := by
    rw [Finset.card_erase_of_mem hv0_mem, card_prefixSet (by omega)]
    omega
  have hv0_notS : v0 ∉ S := Finset.notMem_erase v0 _
  have hvm_notS : vm ∉ S := by
    simp only [S, Finset.mem_erase, prefixSet, Finset.mem_filter, Finset.mem_univ, true_and, vm]
    dsimp; omega
  have hStart : d.target = {ordLit vm v0 hvm0} ∪ starClause vm S ∪ starClause v0 ∅ := by
    rw [ht, starClause_empty, Finset.union_empty]
    unfold ordMax
    have hP : (prefixSet n m).erase vm = insert v0 S := by
      ext j
      simp only [Finset.mem_erase, Finset.mem_insert, S, prefixSet, Finset.mem_filter,
                 Finset.mem_univ, true_and, v0, vm]
      constructor
      · rintro ⟨hne, hlt⟩
        have hne' : j.val ≠ m - 1 := fun h => hne (Fin.ext h)
        by_cases h0 : j.val = 0
        · exact Or.inl (Fin.ext h0)
        · exact Or.inr ⟨fun h => h0 (congrArg Fin.val h), by omega⟩
      · rintro (rfl | ⟨hne0, hlt⟩)
        · exact ⟨hvm0.symm, by dsimp; omega⟩
        · exact ⟨fun h => by have := congrArg Fin.val h; dsimp at this; omega, by omega⟩
    rw [← starClause_erase_self_eq vm (prefixSet n m), hP, starClause_insert hvm0]
    simp
  have hFNT : IsNonTaut ({ordLit vm v0 hvm0} : Clause (OrdVar n)) := by
    intro l hl hl'
    simp only [Finset.mem_singleton] at hl hl'
    subst hl
    exact Lit.negate_ne_self _ hl'
  have hFAv : ClauseAvoids ({ordLit vm v0 hvm0} : Clause (OrdVar n)) (S ∪ ∅) := by
    rw [Finset.union_empty]
    intro l hl
    rw [Finset.mem_singleton.mp hl]
    rcases ordLit_var_mem vm v0 hvm0 with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> simp [h1, h2, hvm_notS, hv0_notS]
  rcases shiftStar_of_mem hvm0 (Finset.mem_singleton_self _) hFNT S ∅ hFAv
    hvm_notS (Finset.notMem_empty _) hv0_notS (Finset.notMem_empty _)
    d hStart hcov with ⟨d1, ht1, hpre1, hinf1, hcov1⟩
  have hd1_target : d1.target = insert (ordLit vm v0 hvm0) (ordMax n (m - 1) v0) := by
    rw [ht1, Finset.union_empty, Finset.singleton_union]
    congr 1
    unfold ordMax
    rw [← starClause_erase_self_eq v0 (prefixSet n (m - 1))]
  have hM0_eq : ordMax n m v0 = insert (ordLit vm v0 hvm0).negate (ordMax n (m - 1) v0) := by
    rw [ordLit_negate]
    unfold ordMax
    have hP : (prefixSet n m).erase v0 = insert vm S := by
      ext j
      simp only [Finset.mem_erase, Finset.mem_insert, S, prefixSet, Finset.mem_filter,
                 Finset.mem_univ, true_and, v0, vm]
      constructor
      · rintro ⟨hne0, hlt⟩
        by_cases hjm : j.val = m - 1
        · exact Or.inl (Fin.ext hjm)
        · exact Or.inr ⟨hne0, by omega⟩
      · rintro (rfl | ⟨hne0, hlt⟩)
        · exact ⟨hvm0, by dsimp; omega⟩
        · exact ⟨hne0, by omega⟩
    rw [← starClause_erase_self_eq v0 (prefixSet n m), hP, starClause_insert hvm0.symm,
        ← starClause_erase_self_eq v0 (prefixSet n (m - 1))]
  have hnot_in : ordLit vm v0 hvm0 ∉ ordMax n (m - 1) v0 := by
    unfold ordMax
    rw [ordLit_mem_starClause]
    exact fun h => hvm0 h.1
  have hneg_not_in : (ordLit vm v0 hvm0).negate ∉ ordMax n (m - 1) v0 := by
    rw [ordLit_negate]
    unfold ordMax
    rw [ordLit_mem_starClause]
    simp [prefixSet, vm]
  have ⟨hRes, hSub⟩ := resolvent_drop_head hnot_in hneg_not_in (ordMax_nonTaut n (m - 1) v0)
  rw [← hd1_target, ← hM0_eq] at hRes
  rw [← hd1_target] at hSub
  by_cases hmn_eq : m = n
  · subst hmn_eq
    let d2 := d1.snocIn (ordMax m m v0) (ordMax_mem_ordAxioms m v0)
      (ordMax_nonTaut m m v0) (ordMax m (m - 1) v0) hRes
    refine ⟨d2, insert d1.inferences maxSteps, SLinearDerivation.snocIn_target _ _ _ _ _ _,
      hpre1.trans (d1.snocIn_prefix _ _ _ _ _), ?_,
      maxStepCover_snocMax d1 hcov1 v0 _ hRes, ?_⟩
    · rw [SLinearDerivation.snocIn_inferences, hinf1, hS_card]; omega
    · simp only [ite_true]
      exact Finset.card_insert_le _ _
  · have hM0_has : d.HasClause (ordMax n m v0) := hM0.resolve_left hmn_eq
    have hlen_lt : d.clauses.length < d1.clauses.length := by
      have h1 := d.length_eq_inferences_add_one
      have h2 := d1.length_eq_inferences_add_one
      omega
    have hHist : d1.HasStrictHistory (ordMax n m v0) :=
      hM0_has.toStrictHistory_of_lt hpre1 hlen_lt
    let d2 := d1.snocBack (ordMax n m v0) hHist (ordMax n (m - 1) v0) hRes hSub
    refine ⟨d2, maxSteps, SLinearDerivation.snocBack_target _ _ _ _ _ _,
      hpre1.trans (d1.snocBack_prefix _ _ _ _ _), ?_,
      maxStepCover_snocBack d1 hcov1 _ hHist _ hRes hSub, ?_⟩
    · rw [SLinearDerivation.snocBack_inferences, hinf1, hS_card]; omega
    · simp [hmn_eq]

/-- **Lemma B (`PROOF.md` L42–65):**
    For `4 ≤ m ≤ n` and distinct `a, b < m - 1`, extends a strict s-linear derivation ending at
    `M_a^{(m-1)}` to `M_b^{(m-1)}` in exactly `4 * m - 9` inferences. -/
lemma lemmaB_ord {n m : ℕ} (hm4 : 4 ≤ m) (hmn : m ≤ n)
    {a b : Fin n} (ha : a.val < m - 1) (hb : b.val < m - 1) (hab : a ≠ b)
    {maxSteps : Finset ℕ}
    (d : SLinearDerivation (ordAxioms n) true)
    (ht : d.target = ordMax n (m - 1) a)
    (hcov : MaxStepCover d maxSteps)
    (hPrev : m = n ∨ (d.HasClause (ordMax n m ⟨m - 1, by omega⟩) ∧ d.HasClause (ordMax n m b))) :
    ∃ (d' : SLinearDerivation (ordAxioms n) true) (maxSteps' : Finset ℕ),
      d'.target = ordMax n (m - 1) b ∧
      d.clauses <+: d'.clauses ∧
      d'.inferences = d.inferences + (4 * m - 9) ∧
      MaxStepCover d' maxSteps' ∧
      maxSteps'.card ≤ maxSteps.card + (if m = n then 2 else 0) := by
  let vm : Fin n := ⟨m - 1, by omega⟩
  have ham : a ≠ vm := by intro h; have := congrArg Fin.val h; dsimp [vm] at this; omega
  have hbm : b ≠ vm := by intro h; have := congrArg Fin.val h; dsimp [vm] at this; omega
  let S : Finset (Fin n) := ((prefixSet n (m - 1)).erase a).erase b
  have ha_mem : a ∈ prefixSet n (m - 1) := by simp [prefixSet, ha]
  have hb_mem : b ∈ (prefixSet n (m - 1)).erase a :=
    Finset.mem_erase.mpr ⟨hab.symm, by simp [prefixSet, hb]⟩
  have hS_card : S.card = m - 3 := by
    rw [Finset.card_erase_of_mem hb_mem, Finset.card_erase_of_mem ha_mem, card_prefixSet (by omega)]
    omega
  have hSne : S.Nonempty := Finset.card_pos.mp (by omega)
  have ha_notS : a ∉ S := fun h => (Finset.notMem_erase a _) (Finset.mem_of_mem_erase h)
  have hb_notS : b ∉ S := Finset.notMem_erase b _
  have hm_notS : vm ∉ S := by
    simp only [S, Finset.mem_erase, prefixSet, Finset.mem_filter, Finset.mem_univ, true_and, vm]
    dsimp; omega

  have hMa_eq : ordMax n (m - 1) a = {ordLit a b hab} ∪ starClause a S := by
    unfold ordMax
    have hP : (prefixSet n (m - 1)).erase a = insert b S := (Finset.insert_erase hb_mem).symm
    rw [← starClause_erase_self_eq a (prefixSet n (m - 1)), hP, starClause_insert hab]
    simp
  have hMb_eq : ordMax n (m - 1) b = {ordLit b a hab.symm} ∪ starClause b S := by
    unfold ordMax
    have hP : (prefixSet n (m - 1)).erase b = insert a S := by
      ext j
      simp only [S, Finset.mem_erase, Finset.mem_insert]
      by_cases hja : j = a
      · subst hja; simp [hab, ha_mem]
      · simp [hja]
    rw [← starClause_erase_self_eq b (prefixSet n (m - 1)), hP, starClause_insert hab.symm]
    simp
  have hMm_eq : ordMax n m vm =
      insert (ordLit a vm ham).negate ({ordLit vm b hbm.symm} ∪ starClause vm S) := by
    rw [ordLit_negate]
    unfold ordMax
    have hP : (prefixSet n m).erase vm = insert a (insert b S) := by
      ext j
      simp only [S, Finset.mem_erase, Finset.mem_insert, prefixSet, Finset.mem_filter,
                 Finset.mem_univ, true_and, vm]
      constructor
      · rintro ⟨hne, hlt⟩
        have hjm : j.val ≠ m - 1 := fun h => hne (Fin.ext h)
        by_cases hja : j = a
        · exact Or.inl hja
        · by_cases hjb : j = b
          · exact Or.inr (Or.inl hjb)
          · exact Or.inr (Or.inr ⟨hjb, hja, by omega⟩)
      · rintro (rfl | rfl | ⟨_, _, hlt⟩)
        · exact ⟨ham, by omega⟩
        · exact ⟨hbm, by omega⟩
        · exact ⟨fun h => by have := congrArg Fin.val h; dsimp at this; omega, by omega⟩
    rw [← starClause_erase_self_eq vm (prefixSet n m), hP,
        starClause_insert ham.symm, starClause_insert hbm.symm]
    simp
  have hMbm_eq : ordMax n m b =
      insert (ordLit vm b hbm.symm).negate (ordMax n (m - 1) b) := by
    rw [ordLit_negate, hMb_eq]
    unfold ordMax
    have hP : (prefixSet n m).erase b = insert vm (insert a S) := by
      ext j
      simp only [S, Finset.mem_erase, Finset.mem_insert, prefixSet, Finset.mem_filter,
                 Finset.mem_univ, true_and, vm]
      constructor
      · rintro ⟨hjb, hlt⟩
        by_cases hjm : j.val = m - 1
        · exact Or.inl (Fin.ext hjm)
        · by_cases hja : j = a
          · exact Or.inr (Or.inl hja)
          · exact Or.inr (Or.inr ⟨hjb, hja, by omega⟩)
      · rintro (rfl | rfl | ⟨hjb, _, hlt⟩)
        · exact ⟨hbm.symm, by dsimp; omega⟩
        · exact ⟨hab, by omega⟩
        · exact ⟨hjb, by omega⟩
    rw [← starClause_erase_self_eq b (prefixSet n m), hP,
        starClause_insert hbm, starClause_insert hab.symm]
    simp

  -- Step 1 (`d` input steps): `{x_{a,b}} ∪ star a S` ⇝ `{x_{a,b}} ∪ star b S`
  have hF1_NT : IsNonTaut ({ordLit a b hab} : Clause (OrdVar n)) := by
    intro l hl hl'; simp only [Finset.mem_singleton] at hl hl'; subst hl; exact Lit.negate_ne_self _ hl'
  have hF1_av : ClauseAvoids ({ordLit a b hab} : Clause (OrdVar n)) (S ∪ ∅) := by
    rw [Finset.union_empty]
    intro l hl; rw [Finset.mem_singleton.mp hl]
    rcases ordLit_var_mem a b hab with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> simp [h1, h2, ha_notS, hb_notS]
  have ht0 : d.target = {ordLit a b hab} ∪ starClause a S ∪ starClause b ∅ := by
    rw [ht, hMa_eq, starClause_empty, Finset.union_empty]
  rcases shiftStar_of_mem hab (Finset.mem_singleton_self _) hF1_NT S ∅ hF1_av
    ha_notS (Finset.notMem_empty _) hb_notS (Finset.notMem_empty _)
    d ht0 hcov with ⟨d1, ht1, hpre01, hinf01, hcov1⟩
  rw [Finset.union_empty] at ht1

  -- Step 2 (1 input step with `T_{a, b, vm}`):
  let F2 : Clause (OrdVar n) := {ordLit a vm ham, ordLit vm b hbm.symm}
  have hF2_NT : IsNonTaut F2 := by
    intro l hl hl'
    simp only [F2, Finset.mem_insert, Finset.mem_singleton] at hl hl'
    rcases hl with rfl | rfl <;> rcases hl' with h | h <;>
      rw [ordLit_negate, ordLit_eq_iff] at h
    · exact ham h.1.symm
    · exact hab h.2
    · exact hab h.1.symm
    · exact hbm h.1
  have hF2_av : ClauseAvoids F2 S := by
    intro l hl
    simp only [F2, Finset.mem_insert, Finset.mem_singleton] at hl
    rcases hl with rfl | rfl
    · rcases ordLit_var_mem a vm ham with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> simp [h1, h2, ha_notS, hm_notS]
    · rcases ordLit_var_mem vm b hbm.symm with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> simp [h1, h2, hm_notS, hb_notS]
  have hRes2 : IsResolvent d1.target (ordTrans a b vm hab hbm ham.symm) (F2 ∪ starClause b S) := by
    rw [ht1]
    refine ⟨ordLit a b hab, by simp, by simp [ordTrans], ?_, ?_⟩
    · have h_not_Sb : ordLit a b hab ∉ starClause b S := by
        rw [ordLit_mem_starClause]; exact fun h => hab h.1
      have h_er_L : ({ordLit a b hab} ∪ starClause b S).erase (ordLit a b hab) = starClause b S := by
        rw [Finset.singleton_union, Finset.erase_insert h_not_Sb]
      have h_er_T : (ordTrans a b vm hab hbm ham.symm).erase (ordLit a b hab).negate = F2 := by
        rw [ordLit_negate]
        ext x
        simp only [ordTrans, F2, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
        constructor
        · rintro ⟨hne, rfl | rfl | rfl⟩
          · exact absurd rfl hne
          · exact Or.inr rfl
          · exact Or.inl rfl
        · rintro (rfl | rfl)
          · exact ⟨fun h => hab ((ordLit_eq_iff ham hab.symm).mp h).1, Or.inr (Or.inr rfl)⟩
          · exact ⟨fun h => hbm ((ordLit_eq_iff hbm.symm hab.symm).mp h).1.symm, Or.inr (Or.inl rfl)⟩
      rw [h_er_L, h_er_T, Finset.union_comm]
    · have hNT2 := frame_star_star_nonTaut (u := a) (v := b) (S₁ := ∅) (S₂ := S)
        hF2_NT (by simpa using hF2_av) (Finset.notMem_empty _)
      simpa [starClause_empty] using hNT2
  let d2 := d1.snocIn (ordTrans a b vm hab hbm ham.symm)
    (ordTrans_mem_ordAxioms a b vm hab hbm ham.symm)
    (ordTrans_nonTaut a b vm hab hbm ham.symm) (F2 ∪ starClause b S) hRes2
  have hcov2 := maxStepCover_snocTrans d1 hcov1 a b vm hab hbm ham.symm _ hRes2

  -- Step 3 (`d` input steps, Variant 2):
  have hF2_no_ab : ordLit a b hab ∉ F2 := by
    simp only [F2, Finset.mem_insert, Finset.mem_singleton, not_or]
    exact ⟨fun h => hbm ((ordLit_eq_iff hab ham).mp h).2,
           fun h => ham ((ordLit_eq_iff hab hbm.symm).mp h).1⟩
  rcases shiftStar_insert hab.symm hF2_no_ab hF2_NT S hSne hF2_av hb_notS ha_notS
    d2 (SLinearDerivation.snocIn_target _ _ _ _ _ _) hcov2 with ⟨d3, ht3, hpre23, hinf23, hcov3⟩

  -- Step 4 (`d` input steps, Variant 1):
  let F3 : Clause (OrdVar n) := insert (ordLit b a hab.symm) F2
  have hF3_NT : IsNonTaut F3 := hF2_NT.insert (by simpa using hF2_no_ab)
  have hF3_av : ClauseAvoids F3 (S ∪ ∅) := by
    rw [Finset.union_empty]
    exact clauseAvoids_insert_lit hab.symm hF2_av hb_notS ha_notS
  have hF3_am : ordLit a vm ham ∈ F3 := by simp [F3, F2]
  have ht3' : d3.target = F3 ∪ starClause a S ∪ starClause vm ∅ := by
    rw [ht3, starClause_empty, Finset.union_empty]
  rcases shiftStar_of_mem ham hF3_am hF3_NT S ∅ hF3_av
    ha_notS (Finset.notMem_empty _) hm_notS (Finset.notMem_empty _)
    d3 ht3' hcov3 with ⟨d4, ht4, hpre34, hinf34, hcov4⟩
  let F5 : Clause (OrdVar n) := {ordLit b a hab.symm, ordLit vm b hbm.symm}
  have hd4_target : d4.target = insert (ordLit a vm ham) (F5 ∪ starClause vm S) := by
    rw [ht4, Finset.union_empty]
    ext x
    simp only [F3, F2, F5, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ((rfl | rfl | rfl) | hx)
      · exact Or.inr (Or.inl (Or.inl rfl))
      · exact Or.inl rfl
      · exact Or.inr (Or.inl (Or.inr rfl))
      · exact Or.inr (Or.inr hx)
    · rintro (rfl | (rfl | rfl) | hx)
      · exact Or.inl (Or.inr (Or.inl rfl))
      · exact Or.inl (Or.inl rfl)
      · exact Or.inl (Or.inr (Or.inr rfl))
      · exact Or.inr hx

  -- Step 5 (1 step with `M_{m-1}^{(m)}`): drops `x_{a, vm}`
  have hF5_sub : F5 ⊆ F3 := by
    intro x hx
    simp only [F5, F3, F2, Finset.mem_insert, Finset.mem_singleton] at hx ⊢
    rcases hx with rfl | rfl
    · exact Or.inl rfl
    · exact Or.inr (Or.inr rfl)
  have hF5_NT : IsNonTaut F5 := hF3_NT.subset hF5_sub
  have hF5_av : ClauseAvoids F5 (S ∪ ∅) := fun l hl => hF3_av l (hF5_sub hl)
  have hC5_NT : IsNonTaut (F5 ∪ starClause vm S) := by
    have := frame_star_star_nonTaut (u := vm) (v := b) (S₁ := S) (S₂ := ∅)
      hF5_NT hF5_av hb_notS
    simpa [starClause_empty] using this
  have h_am_not_C5 : ordLit a vm ham ∉ F5 ∪ starClause vm S := by
    simp only [Finset.mem_union, F5, Finset.mem_insert, Finset.mem_singleton, not_or]
    refine ⟨⟨fun h => hab ((ordLit_eq_iff ham hab.symm).mp h).1,
             fun h => ham ((ordLit_eq_iff ham hbm.symm).mp h).1⟩, ?_⟩
    rw [ordLit_mem_starClause]; exact fun h => ham h.1
  have h_ma_not_Mm : (ordLit a vm ham).negate ∉ ({ordLit vm b hbm.symm} ∪ starClause vm S) := by
    rw [ordLit_negate]
    simp only [Finset.mem_union, Finset.mem_singleton, not_or]
    refine ⟨fun h => hab ((ordLit_eq_iff ham.symm hbm.symm).mp h).2, ?_⟩
    rw [ordLit_mem_starClause]; exact fun h => ha_notS h.2
  have hMm_sub : ({ordLit vm b hbm.symm} ∪ starClause vm S) ⊆ (F5 ∪ starClause vm S) := by
    intro x hx
    simp only [Finset.mem_union, Finset.mem_singleton, F5, Finset.mem_insert] at hx ⊢
    rcases hx with rfl | hx
    · exact Or.inl (Or.inr rfl)
    · exact Or.inr hx
  have ⟨hRes5, hSub5⟩ := resolvent_drop_sub h_am_not_C5 h_ma_not_Mm hMm_sub hC5_NT
  rw [← hd4_target, ← hMm_eq] at hRes5
  rw [← hd4_target] at hSub5

  have hpre04 : d.clauses <+: d4.clauses :=
    hpre01.trans ((d1.snocIn_prefix _ _ _ _ _).trans (hpre23.trans hpre34))
  have hinf04 : d4.inferences = d.inferences + 3 * (m - 3) + 1 := by
    rw [hinf34, hinf23, SLinearDerivation.snocIn_inferences, hinf01, hS_card]
    omega

  have hStep5 : ∃ (d5 : SLinearDerivation (ordAxioms n) true) (maxSteps5 : Finset ℕ),
      d5.target = F5 ∪ starClause vm S ∧
      d4.clauses <+: d5.clauses ∧
      d5.inferences = d4.inferences + 1 ∧
      MaxStepCover d5 maxSteps5 ∧
      maxSteps5.card ≤ maxSteps.card + (if m = n then 1 else 0) := by
    by_cases hmn_eq : m = n
    · subst hmn_eq
      refine ⟨d4.snocIn (ordMax m m vm) (ordMax_mem_ordAxioms m vm)
        (ordMax_nonTaut m m vm) (F5 ∪ starClause vm S) hRes5,
        insert d4.inferences maxSteps, SLinearDerivation.snocIn_target _ _ _ _ _ _,
        d4.snocIn_prefix _ _ _ _ _,
        SLinearDerivation.snocIn_inferences _ _ _ _ _ _,
        maxStepCover_snocMax d4 hcov4 vm _ hRes5, ?_⟩
      simp only [ite_true]
      exact Finset.card_insert_le _ _
    · have hMm_has : d.HasClause (ordMax n m vm) := (hPrev.resolve_left hmn_eq).1
      have hlen_lt : d.clauses.length < d4.clauses.length := by
        have h1 := d.length_eq_inferences_add_one
        have h2 := d4.length_eq_inferences_add_one
        omega
      have hHist5 : d4.HasStrictHistory (ordMax n m vm) :=
        hMm_has.toStrictHistory_of_lt hpre04 hlen_lt
      refine ⟨d4.snocBack (ordMax n m vm) hHist5 (F5 ∪ starClause vm S) hRes5 hSub5,
        maxSteps, SLinearDerivation.snocBack_target _ _ _ _ _ _,
        d4.snocBack_prefix _ _ _ _ _,
        SLinearDerivation.snocBack_inferences _ _ _ _ _ _,
        maxStepCover_snocBack d4 hcov4 _ hHist5 _ hRes5 hSub5, ?_⟩
      simp [hmn_eq]
  rcases hStep5 with ⟨d5, maxSteps5, ht5, hpre45, hinf45, hcov5, hcard5⟩

  -- Step 6 (`d` input steps, Variant 1): `F5 ∪ star vm S` ⇝ `F5 ∪ star b S`
  have hF5_mb : ordLit vm b hbm.symm ∈ F5 := by simp [F5]
  have ht5' : d5.target = F5 ∪ starClause vm S ∪ starClause b ∅ := by
    rw [ht5, starClause_empty, Finset.union_empty]
  rcases shiftStar_of_mem hbm.symm hF5_mb hF5_NT S ∅ hF5_av
    hm_notS (Finset.notMem_empty _) hb_notS (Finset.notMem_empty _)
    d5 ht5' hcov5 with ⟨d6, ht6, hpre56, hinf56, hcov6⟩
  have hd6_target : d6.target = insert (ordLit vm b hbm.symm) (ordMax n (m - 1) b) := by
    rw [ht6, Finset.union_empty, hMb_eq]
    ext x
    simp only [F5, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ((rfl | rfl) | hx)
      · exact Or.inr (Or.inl rfl)
      · exact Or.inl rfl
      · exact Or.inr (Or.inr hx)
    · rintro (rfl | (rfl | hx))
      · exact Or.inl (Or.inr rfl)
      · exact Or.inl (Or.inl rfl)
      · exact Or.inr hx

  -- Step 7 (1 step with `M_b^{(m)}`): drops `x_{vm, b}`, arriving at `M_b^{(m-1)}`
  have h_mb_not_Mb : ordLit vm b hbm.symm ∉ ordMax n (m - 1) b := by
    unfold ordMax
    rw [ordLit_mem_starClause]
    exact fun h => hbm h.1.symm
  have h_bm_not_Mb : (ordLit vm b hbm.symm).negate ∉ ordMax n (m - 1) b := by
    rw [ordLit_negate]
    unfold ordMax
    rw [ordLit_mem_starClause]
    simp [prefixSet, vm]
  have ⟨hRes7, hSub7⟩ := resolvent_drop_head h_mb_not_Mb h_bm_not_Mb (ordMax_nonTaut n (m - 1) b)
  rw [← hd6_target, ← hMbm_eq] at hRes7
  rw [← hd6_target] at hSub7

  have hpre06 : d.clauses <+: d6.clauses := hpre04.trans (hpre45.trans hpre56)
  have hinf06 : d6.inferences = d.inferences + 4 * (m - 3) + 2 := by
    rw [hinf56, hinf45, hinf04, hS_card]
    omega

  by_cases hmn_eq : m = n
  · subst hmn_eq
    let d7 := d6.snocIn (ordMax m m b) (ordMax_mem_ordAxioms m b)
      (ordMax_nonTaut m m b) (ordMax m (m - 1) b) hRes7
    refine ⟨d7, insert d6.inferences maxSteps5, SLinearDerivation.snocIn_target _ _ _ _ _ _,
      hpre06.trans (d6.snocIn_prefix _ _ _ _ _), ?_,
      maxStepCover_snocMax d6 hcov6 b _ hRes7, ?_⟩
    · rw [SLinearDerivation.snocIn_inferences, hinf06]; omega
    · simp only [ite_true] at hcard5 ⊢
      exact (Finset.card_insert_le _ _).trans (by omega)
  · have hMbm_has : d.HasClause (ordMax n m b) := (hPrev.resolve_left hmn_eq).2
    have hlen_lt : d.clauses.length < d6.clauses.length := by
      have h1 := d.length_eq_inferences_add_one
      have h2 := d6.length_eq_inferences_add_one
      omega
    have hHist7 : d6.HasStrictHistory (ordMax n m b) :=
      hMbm_has.toStrictHistory_of_lt hpre06 hlen_lt
    let d7 := d6.snocBack (ordMax n m b) hHist7 (ordMax n (m - 1) b) hRes7 hSub7
    refine ⟨d7, maxSteps5, SLinearDerivation.snocBack_target _ _ _ _ _ _,
      hpre06.trans (d6.snocBack_prefix _ _ _ _ _), ?_,
      maxStepCover_snocBack d6 hcov6 _ hHist7 _ hRes7 hSub7, ?_⟩
    · rw [SLinearDerivation.snocBack_inferences, hinf06]; omega
    · simpa [hmn_eq] using hcard5

/-- **Stage `m` (`4 ≤ m ≤ n`, `PROOF.md` L71):**
    From `M_{m-1}^{(m)}`, derives all `M_0^{(m-1)}, …, M_{m-2}^{(m-1)}` and ends at
    `M_{m-2}^{(m-1)}` in exactly `4 * m^2 - 16 * m + 17` inferences. -/
lemma stage_ord {n m : ℕ} (hm4 : 4 ≤ m) (hmn : m ≤ n)
    {maxSteps : Finset ℕ}
    (d : SLinearDerivation (ordAxioms n) true)
    (ht : d.target = ordMax n m ⟨m - 1, by omega⟩)
    (hcov : MaxStepCover d maxSteps)
    (hPrev : m = n ∨ ∀ (i : Fin n), i.val < m → d.HasClause (ordMax n m i)) :
    ∃ (d' : SLinearDerivation (ordAxioms n) true) (maxSteps' : Finset ℕ),
      d'.target = ordMax n (m - 1) ⟨m - 2, by omega⟩ ∧
      d.clauses <+: d'.clauses ∧
      d'.inferences = d.inferences + (4 * m ^ 2 - 16 * m + 17) ∧
      (∀ (i : Fin n), i.val < m - 1 → d'.HasClause (ordMax n (m - 1) i)) ∧
      MaxStepCover d' maxSteps' ∧
      maxSteps'.card ≤ maxSteps.card + (if m = n then 2 * m - 3 else 0) := by
  have hM0 : m = n ∨ d.HasClause (ordMax n m ⟨0, by omega⟩) :=
    hPrev.imp id (fun h => h ⟨0, by omega⟩ (by dsimp; omega))
  rcases lemmaA_ord (by omega) hmn d ht hcov hM0 with ⟨d0, ms0, ht0, hpre0, hinf0, hcov0, hcard0⟩
  suffices hloop : ∀ (k : ℕ) (hk : k ≤ m - 2),
      ∃ (dk : SLinearDerivation (ordAxioms n) true) (msk : Finset ℕ),
        dk.target = ordMax n (m - 1) ⟨k, by omega⟩ ∧
        d0.clauses <+: dk.clauses ∧
        dk.inferences = d0.inferences + k * (4 * m - 9) ∧
        (∀ (i : Fin n), i.val ≤ k → dk.HasClause (ordMax n (m - 1) i)) ∧
        MaxStepCover dk msk ∧
        msk.card ≤ ms0.card + (if m = n then 2 * k else 0) by
    rcases hloop (m - 2) le_rfl with ⟨df, msf, htf, hpref, hinff, hhasf, hcovf, hcardf⟩
    refine ⟨df, msf, htf, hpre0.trans hpref, ?_, ?_, hcovf, ?_⟩
    · rw [hinff, hinf0]
      have h_alg : (m - 1) + (m - 2) * (4 * m - 9) = 4 * m ^ 2 - 16 * m + 17 := by
        zify [show 1 ≤ m by omega, show 2 ≤ m by omega, show 9 ≤ 4 * m by omega,
              show 16 * m ≤ 4 * m ^ 2 by nlinarith]
        ring
      omega
    · intro i hi
      exact hhasf i (by omega)
    · split_ifs at hcard0 hcardf ⊢ <;> omega
  intro k
  induction k with
  | zero =>
    intro _
    refine ⟨d0, ms0, ht0, List.prefix_refl _, by simp, ?_, hcov0, by simp⟩
    intro i hi
    have hi0 : i = ⟨0, by omega⟩ := Fin.ext (by dsimp; omega)
    rw [hi0, ← ht0]
    exact d0.hasClause_target
  | succ k ih =>
    intro hk
    rcases ih (by omega) with ⟨dk, msk, htk, hprek, hinfk, hhask, hcovk, hcardk⟩
    have hPrevk : m = n ∨
        (dk.HasClause (ordMax n m ⟨m - 1, by omega⟩) ∧
         dk.HasClause (ordMax n m ⟨k + 1, by omega⟩)) := by
      rcases hPrev with rfl | hAll
      · exact Or.inl rfl
      · exact Or.inr ⟨(hAll ⟨m - 1, by omega⟩ (by dsimp; omega)).of_prefix (hpre0.trans hprek),
                      (hAll ⟨k + 1, by omega⟩ (by dsimp; omega)).of_prefix (hpre0.trans hprek)⟩
    have hne : (⟨k, by omega⟩ : Fin n) ≠ ⟨k + 1, by omega⟩ := by
      intro h; have := congrArg Fin.val h; dsimp at this; omega
    rcases lemmaB_ord hm4 hmn (a := ⟨k, by omega⟩) (b := ⟨k + 1, by omega⟩)
      (by dsimp; omega) (by dsimp; omega) hne dk htk hcovk hPrevk with
      ⟨dk1, msk1, htk1, hpre1, hinf1, hcov1, hcard1⟩
    refine ⟨dk1, msk1, htk1, hprek.trans hpre1, ?_, ?_, hcov1, ?_⟩
    · rw [hinf1, hinfk, Nat.add_mul, one_mul, add_assoc]
    · intro i hi
      by_cases hle : i.val ≤ k
      · exact (hhask i hle).of_prefix hpre1
      · have heq : i = ⟨k + 1, by omega⟩ := Fin.ext (by dsimp; omega)
        rw [heq, ← htk1]
        exact dk1.hasClause_target
    · split_ifs at hcardk hcard1 ⊢ <;> omega

/-- **Descending stages `m = n, n - 1, …, 4`:**
    Starts at `M_{n-1}^{(n)} ∈ Ord_n` and descends to `M_2^{(3)}`, deriving all `M_i^{(3)}`
    (and all `M_i^{(4)}` when `n ≥ 5`). -/
lemma stages_down_to_3 (n : ℕ) (hn : 4 ≤ n) :
    ∃ (d : SLinearDerivation (ordAxioms n) true) (maxSteps : Finset ℕ),
      d.target = ordMax n 3 ⟨2, by omega⟩ ∧
      d.clauses.head d.nonempty = ordMax n n ⟨n - 1, by omega⟩ ∧
      3 * d.inferences + 18 * n ^ 2 + 36 = 4 * n ^ 3 + 29 * n + 3 ∧
      (∀ (i : Fin n), i.val < 3 → d.HasClause (ordMax n 3 i)) ∧
      (n = 4 ∨ ∀ (i : Fin n), i.val < 4 → d.HasClause (ordMax n 4 i)) ∧
      MaxStepCover d maxSteps ∧
      maxSteps.card ≤ 2 * n - 3 := by
  suffices hdesc : ∀ (r : ℕ) (hr : r ≤ n - 3),
      ∃ (d : SLinearDerivation (ordAxioms n) true) (maxSteps : Finset ℕ),
        d.target = ordMax n (n - r) ⟨n - r - 1, by omega⟩ ∧
        d.clauses.head d.nonempty = ordMax n n ⟨n - 1, by omega⟩ ∧
        3 * d.inferences + 4 * (n - r) ^ 3 + 29 * (n - r) + 18 * n ^ 2 =
          4 * n ^ 3 + 29 * n + 18 * (n - r) ^ 2 ∧
        (r = 0 ∨ ∀ (i : Fin n), i.val < n - r → d.HasClause (ordMax n (n - r) i)) ∧
        (r ≤ 1 ∨ ∀ (i : Fin n), i.val < n - r + 1 → d.HasClause (ordMax n (n - r + 1) i)) ∧
        MaxStepCover d maxSteps ∧
        maxSteps.card ≤ (if r = 0 then 0 else 2 * n - 3) by
    rcases hdesc (n - 3) le_rfl with ⟨d, ms, ht, hhead, hcnt, hhas3, hhas4, hcov, hcard⟩
    have hsub3 : n - (n - 3) = 3 := by omega
    have hsub4 : n - (n - 3) + 1 = 4 := by omega
    have hr0 : n - 3 ≠ 0 := by omega
    refine ⟨d, ms, ?_, hhead, ?_, ?_, ?_, hcov, ?_⟩
    · rw [ht]
      exact congrArg₂ (ordMax n) hsub3 (Fin.ext (by dsimp; omega))
    · rw [hsub3] at hcnt
      omega
    · intro i hi
      have := (hhas3.resolve_left hr0) i (by omega)
      rwa [hsub3] at this
    · by_cases hn4 : n = 4
      · exact Or.inl hn4
      · right
        have hr1 : ¬ (n - 3 ≤ 1) := by omega
        intro i hi
        have := (hhas4.resolve_left hr1) i (by omega)
        rwa [hsub4] at this
    · simp only [hr0, ↓reduceIte] at hcard; exact hcard
  intro r
  induction r with
  | zero =>
    intro _
    let d0 := SLinearDerivation.singleton (ordMax n n ⟨n - 1, by omega⟩)
      (ordMax_mem_ordAxioms n _) (ordMax_nonTaut n n _)
    refine ⟨d0, ∅, by simp [d0], rfl, by simp [d0], Or.inl rfl, Or.inl (by omega),
      maxStepCover_singleton _ _ _, by simp⟩
  | succ r ih =>
    intro hr
    rcases ih (by omega) with ⟨d, ms, ht, hhead, hcnt, hhas, _, hcov, hcard⟩
    let m := n - r
    have hm4 : 4 ≤ m := by omega
    have hmn : m ≤ n := by omega
    have hPrev : m = n ∨ ∀ (i : Fin n), i.val < m → d.HasClause (ordMax n m i) := by
      rcases hhas with rfl | hAll
      · exact Or.inl (by simp [m])
      · exact Or.inr hAll
    rcases stage_ord hm4 hmn d ht hcov hPrev with ⟨d', ms', ht', hpre, hinf, hhas', hcov', hcard'⟩
    have hm1 : n - (r + 1) = m - 1 := by omega
    have hm1' : n - (r + 1) + 1 = m := by omega
    refine ⟨d', ms', ?_, ?_, ?_, ?_, ?_, hcov', ?_⟩
    · rw [ht']
      exact congrArg₂ (ordMax n) hm1.symm (Fin.ext (by dsimp; omega))
    · rw [d.head_eq_of_prefix hpre, hhead]
    · rw [hinf, hm1]
      have h_step : 3 * (4 * m ^ 2 - 16 * m + 17) + 4 * (m - 1) ^ 3 + 29 * (m - 1) + 18 * m ^ 2 =
          4 * m ^ 3 + 29 * m + 18 * (m - 1) ^ 2 := by
        zify [show 1 ≤ m by omega, show 16 * m ≤ 4 * m ^ 2 by nlinarith]
        ring
      have hcnt' : 3 * d.inferences + 4 * m ^ 3 + 29 * m + 18 * n ^ 2 =
          4 * n ^ 3 + 29 * n + 18 * m ^ 2 := hcnt
      omega
    · right
      rw [hm1]
      exact hhas'
    · by_cases hr0 : r = 0
      · exact Or.inl (by omega)
      · right
        rw [hm1']
        intro i hi
        exact ((hhas.resolve_left hr0) i hi).of_prefix hpre
    · by_cases hr0 : r = 0
      · subst hr0
        have hmn' : m = n := by simp [m]
        simp only [↓reduceIte, hmn', Nat.add_eq_zero_iff, one_ne_zero, and_false] at hcard hcard' ⊢
        omega
      · have hmn' : m ≠ n := by omega
        simp only [hr0, hmn', ↓reduceIte, Nat.add_eq_zero_iff, one_ne_zero, and_false] at hcard hcard' ⊢
        omega

private lemma finset_step1 {α : Type*} [DecidableEq α] {a b c d : α}
    (h1 : a ≠ b) (h2 : d ≠ c) (h3 : a ≠ c) :
    ({a, d} : Finset α) = ({a, b} : Finset α).erase b ∪ ({c, d, a} : Finset α).erase c := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step2 {α : Type*} [DecidableEq α] {a b c : α}
    (h1 : b ≠ a) (h2 : b ≠ c) :
    ({b} : Finset α) = ({a, b} : Finset α).erase a ∪ ({b, c} : Finset α).erase c := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step3 {α : Type*} [DecidableEq α] {a b c d : α}
    (h1 : c ≠ b) (h2 : d ≠ b) :
    ({d, c} : Finset α) = ({a} : Finset α).erase a ∪ ({b, c, d} : Finset α).erase b := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step4 {α : Type*} [DecidableEq α] {a b c d e : α}
    (h1 : b ≠ a) (h2 : d ≠ c) (h3 : e ≠ c) :
    ({e, b, d} : Finset α) = ({a, b} : Finset α).erase a ∪ ({c, d, e} : Finset α).erase c := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step5 {α : Type*} [DecidableEq α] {a b c d e f : α}
    (h1 : a ≠ b) (h2 : c ≠ b) (h3 : e ≠ d) (h4 : f ≠ d) :
    ({e, f, a, c} : Finset α) =
      ({a, b, c} : Finset α).erase b ∪ ({d, e, f} : Finset α).erase d := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step6 {α : Type*} [DecidableEq α] {a b c d e f : α}
    (h1 : b ≠ a) (h2 : c ≠ a) (h3 : d ≠ a) (h4 : f ≠ e) (h5 : c ≠ e) :
    ({b, c, f, d} : Finset α) =
      ({a, b, c, d} : Finset α).erase a ∪ ({e, f, c} : Finset α).erase e := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step7 {α : Type*} [DecidableEq α] {a b c d e : α}
    (h1 : a ≠ b) (h2 : c ≠ b) (h3 : d ≠ b) (h4 : c ≠ e) (h5 : d ≠ e) :
    ({a, c, d} : Finset α) =
      ({a, b, c, d} : Finset α).erase b ∪ ({e, c, d} : Finset α).erase e := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step8 {α : Type*} [DecidableEq α] {a b c d e : α}
    (h1 : a ≠ b) (h2 : c ≠ b) (h3 : e ≠ d) (h4 : c ≠ d) :
    ({a, e, c} : Finset α) =
      ({a, b, c} : Finset α).erase b ∪ ({d, e, c} : Finset α).erase d := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step9 {α : Type*} [DecidableEq α] {a b c d : α}
    (h1 : a ≠ c) (h2 : b ≠ c) (h3 : a ≠ d) (h4 : b ≠ d) :
    ({a, b} : Finset α) =
      ({a, b, c} : Finset α).erase c ∪ ({a, b, d} : Finset α).erase d := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step10 {α : Type*} [DecidableEq α] {a b c d : α}
    (h1 : b ≠ a) (h2 : d ≠ c) (h3 : b ≠ c) :
    ({d, b} : Finset α) = ({a, b} : Finset α).erase a ∪ ({c, d, b} : Finset α).erase c := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

private lemma finset_step11 {α : Type*} [DecidableEq α] {a b c : α}
    (h1 : a ≠ b) (h2 : a ≠ c) :
    ({a} : Finset α) = ({a, b} : Finset α).erase b ∪ ({a, c} : Finset α).erase c := by
  ext x; simp only [Finset.mem_union, Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
  aesop

/-- **Finale (`m = 3`, `n ≥ 4`, `PROOF.md` L73–85):**
    Extends from `M_2^{(3)}` to `∅` in exactly 12 strict s-linear inferences. -/
lemma finale_ord {n : ℕ} (hn : 4 ≤ n)
    {maxSteps : Finset ℕ}
    (d0 : SLinearDerivation (ordAxioms n) true)
    (ht0 : d0.target = ordMax n 3 ⟨2, by omega⟩)
    (hcov0 : MaxStepCover d0 maxSteps)
    (hhas3 : ∀ (i : Fin n), i.val < 3 → d0.HasClause (ordMax n 3 i))
    (hhas4 : n = 4 ∨ ∀ (i : Fin n), i.val < 4 → d0.HasClause (ordMax n 4 i)) :
    ∃ (df : SLinearDerivation (ordAxioms n) true) (maxSteps' : Finset ℕ),
      df.target = ∅ ∧
      d0.clauses <+: df.clauses ∧
      df.inferences = d0.inferences + 12 ∧
      MaxStepCover df maxSteps' ∧
      maxSteps'.card ≤ maxSteps.card + (if n = 4 then 2 else 0) := by
  let v0 : Fin n := ⟨0, by omega⟩
  let v1 : Fin n := ⟨1, by omega⟩
  let v2 : Fin n := ⟨2, by omega⟩
  let v3 : Fin n := ⟨3, by omega⟩
  have d01 : v0 ≠ v1 := fun h => by have := congrArg Fin.val h; dsimp [v0, v1] at this; omega
  have d02 : v0 ≠ v2 := fun h => by have := congrArg Fin.val h; dsimp [v0, v2] at this; omega
  have d03 : v0 ≠ v3 := fun h => by have := congrArg Fin.val h; dsimp [v0, v3] at this; omega
  have d12 : v1 ≠ v2 := fun h => by have := congrArg Fin.val h; dsimp [v1, v2] at this; omega
  have d13 : v1 ≠ v3 := fun h => by have := congrArg Fin.val h; dsimp [v1, v3] at this; omega
  have d23 : v2 ≠ v3 := fun h => by have := congrArg Fin.val h; dsimp [v2, v3] at this; omega

  have hM2_3 : ordMax n 3 v2 = {ordLit v2 v0 d02.symm, ordLit v2 v1 d12.symm} := by
    ext l
    simp only [ordMax, mem_starClause, prefixSet, Finset.mem_filter, Finset.mem_univ, true_and,
               Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨j, hj, h2j, rfl⟩
      have hne : j.val ≠ 2 := fun h => h2j (Fin.ext (by dsimp [v2]; omega))
      by_cases h0 : j.val = 0
      · have : j = v0 := Fin.ext (by dsimp [v0]; omega); subst this; exact Or.inl rfl
      · have : j = v1 := Fin.ext (by dsimp [v1]; omega); subst this; exact Or.inr rfl
    · rintro (rfl | rfl)
      · exact ⟨v0, by dsimp [v0]; omega, d02.symm, rfl⟩
      · exact ⟨v1, by dsimp [v1]; omega, d12.symm, rfl⟩
  have hM0_3 : ordMax n 3 v0 = {ordLit v0 v1 d01, ordLit v0 v2 d02} := by
    ext l
    simp only [ordMax, mem_starClause, prefixSet, Finset.mem_filter, Finset.mem_univ, true_and,
               Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨j, hj, h0j, rfl⟩
      have hne : j.val ≠ 0 := fun h => h0j (Fin.ext (by dsimp [v0]; omega))
      by_cases h1 : j.val = 1
      · have : j = v1 := Fin.ext (by dsimp [v1]; omega); subst this; exact Or.inl rfl
      · have : j = v2 := Fin.ext (by dsimp [v2]; omega); subst this; exact Or.inr rfl
    · rintro (rfl | rfl)
      · exact ⟨v1, by dsimp [v1]; omega, d01, rfl⟩
      · exact ⟨v2, by dsimp [v2]; omega, d02, rfl⟩
  have hM1_3 : ordMax n 3 v1 = {ordLit v1 v0 d01.symm, ordLit v1 v2 d12} := by
    ext l
    simp only [ordMax, mem_starClause, prefixSet, Finset.mem_filter, Finset.mem_univ, true_and,
               Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨j, hj, h1j, rfl⟩
      have hne : j.val ≠ 1 := fun h => h1j (Fin.ext (by dsimp [v1]; omega))
      by_cases h0 : j.val = 0
      · have : j = v0 := Fin.ext (by dsimp [v0]; omega); subst this; exact Or.inl rfl
      · have : j = v2 := Fin.ext (by dsimp [v2]; omega); subst this; exact Or.inr rfl
    · rintro (rfl | rfl)
      · exact ⟨v0, by dsimp [v0]; omega, d01.symm, rfl⟩
      · exact ⟨v2, by dsimp [v2]; omega, d12, rfl⟩
  have hM3_4 : ordMax n 4 v3 =
      {ordLit v3 v0 d03.symm, ordLit v3 v1 d13.symm, ordLit v3 v2 d23.symm} := by
    ext l
    simp only [ordMax, mem_starClause, prefixSet, Finset.mem_filter, Finset.mem_univ, true_and,
               Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨j, hj, h3j, rfl⟩
      have hne : j.val ≠ 3 := fun h => h3j (Fin.ext (by dsimp [v3]; omega))
      by_cases h0 : j.val = 0
      · have : j = v0 := Fin.ext (by dsimp [v0]; omega); subst this; exact Or.inl rfl
      · by_cases h1 : j.val = 1
        · have : j = v1 := Fin.ext (by dsimp [v1]; omega); subst this; exact Or.inr (Or.inl rfl)
        · have : j = v2 := Fin.ext (by dsimp [v2]; omega); subst this; exact Or.inr (Or.inr rfl)
    · rintro (rfl | rfl | rfl)
      · exact ⟨v0, by dsimp [v0]; omega, d03.symm, rfl⟩
      · exact ⟨v1, by dsimp [v1]; omega, d13.symm, rfl⟩
      · exact ⟨v2, by dsimp [v2]; omega, d23.symm, rfl⟩
  have hM2_4 : ordMax n 4 v2 =
      {ordLit v2 v0 d02.symm, ordLit v2 v1 d12.symm, ordLit v2 v3 d23} := by
    ext l
    simp only [ordMax, mem_starClause, prefixSet, Finset.mem_filter, Finset.mem_univ, true_and,
               Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨j, hj, h2j, rfl⟩
      have hne : j.val ≠ 2 := fun h => h2j (Fin.ext (by dsimp [v2]; omega))
      by_cases h0 : j.val = 0
      · have : j = v0 := Fin.ext (by dsimp [v0]; omega); subst this; exact Or.inl rfl
      · by_cases h1 : j.val = 1
        · have : j = v1 := Fin.ext (by dsimp [v1]; omega); subst this; exact Or.inr (Or.inl rfl)
        · have : j = v3 := Fin.ext (by dsimp [v3]; omega); subst this; exact Or.inr (Or.inr rfl)
    · rintro (rfl | rfl | rfl)
      · exact ⟨v0, by dsimp [v0]; omega, d02.symm, rfl⟩
      · exact ⟨v1, by dsimp [v1]; omega, d12.symm, rfl⟩
      · exact ⟨v3, by dsimp [v3]; omega, d23, rfl⟩

  -- Non-tautology & inequality helpers (keeping `ordLit` opaque in Finset proofs to avoid `whnf`).
  have lit_ne : ∀ {a₁ b₁ a₂ b₂ : Fin n} (h₁ : a₁ ≠ b₁) (h₂ : a₂ ≠ b₂),
      (a₁ ≠ a₂ ∨ b₁ ≠ b₂) → ordLit a₁ b₁ h₁ ≠ ordLit a₂ b₂ h₂ := by
    intro a₁ b₁ a₂ b₂ h₁ h₂ hne hEq
    rcases (ordLit_eq_iff h₁ h₂).mp hEq with ⟨rfl, rfl⟩
    rcases hne with c | c <;> exact c rfl
  have nt_pair : ∀ {a₁ b₁ a₂ b₂ : Fin n} (h₁ : a₁ ≠ b₁) (h₂ : a₂ ≠ b₂),
      (a₁ ≠ b₂ ∨ b₁ ≠ a₂) → IsNonTaut ({ordLit a₁ b₁ h₁, ordLit a₂ b₂ h₂} : Clause (OrdVar n)) := by
    intro a₁ b₁ a₂ b₂ h₁ h₂ hne l hl hl'
    simp only [Finset.mem_insert, Finset.mem_singleton] at hl hl'
    rcases hl with rfl | rfl <;> rcases hl' with h | h <;> rw [ordLit_negate, ordLit_eq_iff] at h
    · exact h₁ h.1.symm
    · rcases hne with hne | hne; exact hne h.2; exact hne h.1
    · rcases hne with hne | hne; exact hne h.1.symm; exact hne h.2.symm
    · exact h₂ h.1.symm
  have nt_triple : ∀ {a₁ b₁ a₂ b₂ a₃ b₃ : Fin n} (h₁ : a₁ ≠ b₁) (h₂ : a₂ ≠ b₂) (h₃ : a₃ ≠ b₃),
      (a₁ ≠ b₂ ∨ b₁ ≠ a₂) → (a₁ ≠ b₃ ∨ b₁ ≠ a₃) → (a₂ ≠ b₃ ∨ b₂ ≠ a₃) →
      IsNonTaut ({ordLit a₁ b₁ h₁, ordLit a₂ b₂ h₂, ordLit a₃ b₃ h₃} : Clause (OrdVar n)) := by
    intro a₁ b₁ a₂ b₂ a₃ b₃ h₁ h₂ h₃ h12 h13 h23
    apply IsNonTaut.insert (nt_pair h₂ h₃ h23)
    rw [ordLit_negate]
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
    constructor
    · intro h; rcases (ordLit_eq_iff h₁.symm h₂).mp h with ⟨e1, e2⟩
      rcases h12 with c | c; exact c e2; exact c e1
    · intro h; rcases (ordLit_eq_iff h₁.symm h₃).mp h with ⟨e1, e2⟩
      rcases h13 with c | c; exact c e2; exact c e1
  have nt_quad : ∀ {a₁ b₁ a₂ b₂ a₃ b₃ a₄ b₄ : Fin n}
      (h₁ : a₁ ≠ b₁) (h₂ : a₂ ≠ b₂) (h₃ : a₃ ≠ b₃) (h₄ : a₄ ≠ b₄),
      (a₁ ≠ b₂ ∨ b₁ ≠ a₂) → (a₁ ≠ b₃ ∨ b₁ ≠ a₃) → (a₁ ≠ b₄ ∨ b₁ ≠ a₄) →
      (a₂ ≠ b₃ ∨ b₂ ≠ a₃) → (a₂ ≠ b₄ ∨ b₂ ≠ a₄) → (a₃ ≠ b₄ ∨ b₃ ≠ a₄) →
      IsNonTaut ({ordLit a₁ b₁ h₁, ordLit a₂ b₂ h₂, ordLit a₃ b₃ h₃, ordLit a₄ b₄ h₄} :
        Clause (OrdVar n)) := by
    intro a₁ b₁ a₂ b₂ a₃ b₃ a₄ b₄ h₁ h₂ h₃ h₄ h12 h13 h14 h23 h24 h34
    apply IsNonTaut.insert (nt_triple h₂ h₃ h₄ h23 h24 h34)
    rw [ordLit_negate]
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
    refine ⟨?_, ?_, ?_⟩
    · intro h; rcases (ordLit_eq_iff h₁.symm h₂).mp h with ⟨e1, e2⟩
      rcases h12 with c | c; exact c e2; exact c e1
    · intro h; rcases (ordLit_eq_iff h₁.symm h₃).mp h with ⟨e1, e2⟩
      rcases h13 with c | c; exact c e2; exact c e1
    · intro h; rcases (ordLit_eq_iff h₁.symm h₄).mp h with ⟨e1, e2⟩
      rcases h14 with c | c; exact c e2; exact c e1
  have nt_single : ∀ (l : Lit (OrdVar n)), IsNonTaut ({l} : Clause (OrdVar n)) := by
    intro l x hx hx'
    simp only [Finset.mem_singleton] at hx hx'
    subst hx
    exact Lit.negate_ne_self _ hx'

  -- Keep opaque shorthand bindings via `set` with explicit negation equations!
  let x01 := ordLit v0 v1 d01
  let x10 := ordLit v1 v0 d01.symm
  let x02 := ordLit v0 v2 d02
  let x20 := ordLit v2 v0 d02.symm
  let x03 := ordLit v0 v3 d03
  let x30 := ordLit v3 v0 d03.symm
  let x12 := ordLit v1 v2 d12
  let x21 := ordLit v2 v1 d12.symm
  let x13 := ordLit v1 v3 d13
  let x31 := ordLit v3 v1 d13.symm
  let x23 := ordLit v2 v3 d23
  let x32 := ordLit v3 v2 d23.symm

  have ht0' : d0.target = {x20, x21} := by rw [ht0, hM2_3]

  -- Step 1: `IN T(2, 1, 0) = {x12, x01, x20}` on pivot `x21` -> `{x20, x01}`
  have hRes1 : IsResolvent d0.target (ordTrans v2 v1 v0 d12.symm d01.symm d02) {x20, x01} := by
    rw [ht0']
    have hT : ordTrans v2 v1 v0 d12.symm d01.symm d02 = {x12, x01, x20} := rfl
    have hneg : x21.negate = x12 := ordLit_negate v2 v1 d12.symm
    rw [hT]
    refine ⟨x21, by simp, by rw [hneg]; simp, ?_, nt_pair d02.symm d01 (Or.inl d12.symm)⟩
    rw [hneg]
    exact finset_step1 (lit_ne _ _ (Or.inr d01)) (lit_ne _ _ (Or.inl d01))
      (lit_ne _ _ (Or.inl d12.symm))
  let d1 := d0.snocIn (ordTrans v2 v1 v0 d12.symm d01.symm d02)
    (ordTrans_mem_ordAxioms _ _ _ _ _ _) (ordTrans_nonTaut _ _ _ _ _ _) {x20, x01} hRes1
  have hcov1 := maxStepCover_snocTrans d0 hcov0 v2 v1 v0 d12.symm d01.symm d02 _ hRes1

  -- Step 2: `BACK M_0^{(3)} = {x01, x02}` on pivot `x20` -> `{x01}`
  have hRes2 : IsResolvent d1.target (ordMax n 3 v0) {x01} := by
    rw [SLinearDerivation.snocIn_target, hM0_3]
    have hneg : x20.negate = x02 := ordLit_negate v2 v0 d02.symm
    refine ⟨x20, by simp, by rw [hneg]; simp [x02], ?_, nt_single x01⟩
    rw [hneg]
    exact finset_step2 (lit_ne _ _ (Or.inl d02)) (lit_ne _ _ (Or.inr d12))
  have hSub2 : ({x01} : Clause (OrdVar n)) ⊂ d1.target := by
    rw [SLinearDerivation.snocIn_target]
    apply Finset.ssubset_insert
    simp only [Finset.mem_singleton]
    exact lit_ne _ _ (Or.inl d02.symm)
  have hHistM0_3 : d1.HasStrictHistory (ordMax n 3 v0) :=
    (hhas3 v0 (by dsimp [v0]; omega)).toStrictHistory_of_lt (d0.snocIn_prefix _ _ _ _ _) (by
      have := d0.length_eq_inferences_add_one; have := d1.length_eq_inferences_add_one
      simp only [d1, SLinearDerivation.snocIn_inferences] at *; omega)
  let d2 := d1.snocBack (ordMax n 3 v0) hHistM0_3 {x01} hRes2 hSub2
  have hcov2 := maxStepCover_snocBack d1 hcov1 _ hHistM0_3 _ hRes2 hSub2

  -- Step 3: `IN T(0, 1, 2) = {x10, x21, x02}` on pivot `x01` -> `{x02, x21}`
  have hRes3 : IsResolvent d2.target (ordTrans v0 v1 v2 d01 d12 d02.symm) {x02, x21} := by
    rw [SLinearDerivation.snocBack_target]
    have hT : ordTrans v0 v1 v2 d01 d12 d02.symm = {x10, x21, x02} := rfl
    have hneg : x01.negate = x10 := ordLit_negate v0 v1 d01
    rw [hT]
    refine ⟨x01, by simp, by rw [hneg]; simp, ?_, nt_pair d02 d12.symm (Or.inl d01)⟩
    rw [hneg]
    exact finset_step3 (lit_ne _ _ (Or.inl d12.symm)) (lit_ne _ _ (Or.inl d01))
  let d3 := d2.snocIn (ordTrans v0 v1 v2 d01 d12 d02.symm)
    (ordTrans_mem_ordAxioms _ _ _ _ _ _) (ordTrans_nonTaut _ _ _ _ _ _) {x02, x21} hRes3
  have hcov3 := maxStepCover_snocTrans d2 hcov2 v0 v1 v2 d01 d12 d02.symm _ hRes3

  -- Step 4: `IN T(0, 2, 3) = {x20, x32, x03}` on pivot `x02` -> `{x03, x21, x32}`
  have hRes4 : IsResolvent d3.target (ordTrans v0 v2 v3 d02 d23 d03.symm) {x03, x21, x32} := by
    rw [SLinearDerivation.snocIn_target]
    have hT : ordTrans v0 v2 v3 d02 d23 d03.symm = {x20, x32, x03} := rfl
    have hneg : x02.negate = x20 := ordLit_negate v0 v2 d02
    rw [hT]
    refine ⟨x02, by simp, by rw [hneg]; simp, ?_,
      nt_triple d03 d12.symm d23.symm (Or.inl d01) (Or.inl d02) (Or.inr d13)⟩
    rw [hneg]
    exact finset_step4 (lit_ne _ _ (Or.inl d02.symm)) (lit_ne _ _ (Or.inl d23.symm))
      (lit_ne _ _ (Or.inl d02))
  let d4 := d3.snocIn (ordTrans v0 v2 v3 d02 d23 d03.symm)
    (ordTrans_mem_ordAxioms _ _ _ _ _ _) (ordTrans_nonTaut _ _ _ _ _ _) {x03, x21, x32} hRes4
  have hcov4 := maxStepCover_snocTrans d3 hcov3 v0 v2 v3 d02 d23 d03.symm _ hRes4

  -- Step 5: `IN T(2, 1, 0) = {x12, x01, x20}` on pivot `x21` -> `{x01, x20, x03, x32}`
  have hRes5 : IsResolvent d4.target (ordTrans v2 v1 v0 d12.symm d01.symm d02)
      {x01, x20, x03, x32} := by
    rw [SLinearDerivation.snocIn_target]
    have hT : ordTrans v2 v1 v0 d12.symm d01.symm d02 = {x12, x01, x20} := rfl
    have hneg : x21.negate = x12 := ordLit_negate v2 v1 d12.symm
    rw [hT]
    refine ⟨x21, by simp, by rw [hneg]; simp, ?_,
      nt_quad d01 d02.symm d03 d23.symm
        (Or.inr d12) (Or.inl d03) (Or.inl d02) (Or.inl d23) (Or.inr d03) (Or.inl d02)⟩
    rw [hneg]
    exact finset_step5 (lit_ne _ _ (Or.inl d02)) (lit_ne _ _ (Or.inl d23.symm))
      (lit_ne _ _ (Or.inl d01)) (lit_ne _ _ (Or.inl d12.symm))
  let d5 := d4.snocIn (ordTrans v2 v1 v0 d12.symm d01.symm d02)
    (ordTrans_mem_ordAxioms _ _ _ _ _ _) (ordTrans_nonTaut _ _ _ _ _ _) {x01, x20, x03, x32} hRes5
  have hcov5 := maxStepCover_snocTrans d4 hcov4 v2 v1 v0 d12.symm d01.symm d02 _ hRes5

  -- Step 6: `IN T(0, 1, 3) = {x10, x31, x03}` on pivot `x01` -> `{x20, x03, x31, x32}`
  have hRes6 : IsResolvent d5.target (ordTrans v0 v1 v3 d01 d13 d03.symm)
      {x20, x03, x31, x32} := by
    rw [SLinearDerivation.snocIn_target]
    have hT : ordTrans v0 v1 v3 d01 d13 d03.symm = {x10, x31, x03} := rfl
    have hneg : x01.negate = x10 := ordLit_negate v0 v1 d01
    rw [hT]
    refine ⟨x01, by simp, by rw [hneg]; simp, ?_,
      nt_quad d02.symm d03 d13.symm d23.symm
        (Or.inl d23) (Or.inl d12.symm) (Or.inr d03) (Or.inl d01) (Or.inl d02) (Or.inr d13)⟩
    rw [hneg]
    exact finset_step6 (lit_ne _ _ (Or.inl d02.symm)) (lit_ne _ _ (Or.inr d13.symm))
      (lit_ne _ _ (Or.inl d03.symm)) (lit_ne _ _ (Or.inl d13.symm)) (lit_ne _ _ (Or.inl d01))
  let d6 := d5.snocIn (ordTrans v0 v1 v3 d01 d13 d03.symm)
    (ordTrans_mem_ordAxioms _ _ _ _ _ _) (ordTrans_nonTaut _ _ _ _ _ _) {x20, x03, x31, x32} hRes6
  have hcov6 := maxStepCover_snocTrans d5 hcov5 v0 v1 v3 d01 d13 d03.symm _ hRes6

  -- Step 7: `IN/BACK M_3^{(4)} = {x30, x31, x32}` on pivot `x03` -> `{x20, x31, x32}`
  have hRes7 : IsResolvent d6.target (ordMax n 4 v3) {x20, x31, x32} := by
    rw [SLinearDerivation.snocIn_target, hM3_4]
    have hneg : x03.negate = x30 := ordLit_negate v0 v3 d03
    refine ⟨x03, by simp, by rw [hneg]; simp [x30], ?_,
      nt_triple d02.symm d13.symm d23.symm (Or.inl d12.symm) (Or.inr d03) (Or.inr d13)⟩
    rw [hneg]
    exact finset_step7 (lit_ne _ _ (Or.inl d02.symm)) (lit_ne _ _ (Or.inl d03.symm))
      (lit_ne _ _ (Or.inl d03.symm)) (lit_ne _ _ (Or.inr d01.symm)) (lit_ne _ _ (Or.inr d02.symm))
  have hSub7 : ({x20, x31, x32} : Clause (OrdVar n)) ⊂ d6.target := by
    rw [SLinearDerivation.snocIn_target]
    rw [Finset.insert_comm x20 x03 {x31, x32}]
    apply Finset.ssubset_insert
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
    exact ⟨lit_ne _ _ (Or.inl d02), lit_ne _ _ (Or.inl d03), lit_ne _ _ (Or.inl d03)⟩
  have hpre06 : d0.clauses <+: d6.clauses :=
    (d0.snocIn_prefix _ _ _ _ _).trans ((d1.snocBack_prefix _ _ _ _ _).trans
      ((d2.snocIn_prefix _ _ _ _ _).trans ((d3.snocIn_prefix _ _ _ _ _).trans
        ((d4.snocIn_prefix _ _ _ _ _).trans (d5.snocIn_prefix _ _ _ _ _)))))
  have hinf06 : d6.inferences = d0.inferences + 6 := by
    simp only [d6, d5, d4, d3, d2, d1, SLinearDerivation.snocIn_inferences,
               SLinearDerivation.snocBack_inferences]
  have hStep7 : ∃ (d7 : SLinearDerivation (ordAxioms n) true) (ms7 : Finset ℕ),
      d7.target = {x20, x31, x32} ∧
      d6.clauses <+: d7.clauses ∧
      d7.inferences = d6.inferences + 1 ∧
      MaxStepCover d7 ms7 ∧
      ms7.card ≤ maxSteps.card + (if n = 4 then 1 else 0) := by
    by_cases hn4 : n = 4
    · subst hn4
      refine ⟨d6.snocIn (ordMax 4 4 v3) (ordMax_mem_ordAxioms 4 v3)
        (ordMax_nonTaut 4 4 v3) {x20, x31, x32} hRes7,
        insert d6.inferences maxSteps, SLinearDerivation.snocIn_target _ _ _ _ _ _,
        d6.snocIn_prefix _ _ _ _ _,
        SLinearDerivation.snocIn_inferences _ _ _ _ _ _,
        maxStepCover_snocMax d6 hcov6 v3 _ hRes7, ?_⟩
      simp only [ite_true]; exact Finset.card_insert_le _ _
    · have hM34_has := (hhas4.resolve_left hn4) v3 (by dsimp [v3]; omega)
      have hHist7 : d6.HasStrictHistory (ordMax n 4 v3) :=
        hM34_has.toStrictHistory_of_lt hpre06 (by
          have := d0.length_eq_inferences_add_one; have := d6.length_eq_inferences_add_one; omega)
      refine ⟨d6.snocBack (ordMax n 4 v3) hHist7 {x20, x31, x32} hRes7 hSub7,
        maxSteps, SLinearDerivation.snocBack_target _ _ _ _ _ _,
        d6.snocBack_prefix _ _ _ _ _,
        SLinearDerivation.snocBack_inferences _ _ _ _ _ _,
        maxStepCover_snocBack d6 hcov6 _ hHist7 _ hRes7 hSub7, ?_⟩
      simp [hn4]
  rcases hStep7 with ⟨d7, ms7, ht7, hpre67, hinf67, hcov7, hcard7⟩

  -- Step 8: `IN T(3, 1, 2) = {x13, x21, x32}` on pivot `x31` -> `{x20, x21, x32}`
  have hRes8 : IsResolvent d7.target (ordTrans v3 v1 v2 d13.symm d12 d23) {x20, x21, x32} := by
    rw [ht7]
    have hT : ordTrans v3 v1 v2 d13.symm d12 d23 = {x13, x21, x32} := rfl
    have hneg : x31.negate = x13 := ordLit_negate v3 v1 d13.symm
    rw [hT]
    refine ⟨x31, by simp, by rw [hneg]; simp, ?_,
      nt_triple d02.symm d12.symm d23.symm (Or.inr d02) (Or.inr d03) (Or.inr d13)⟩
    rw [hneg]
    exact finset_step8 (lit_ne _ _ (Or.inl d23)) (lit_ne _ _ (Or.inr d12.symm))
      (lit_ne _ _ (Or.inl d12.symm)) (lit_ne _ _ (Or.inl d13.symm))
  let d8 := d7.snocIn (ordTrans v3 v1 v2 d13.symm d12 d23)
    (ordTrans_mem_ordAxioms _ _ _ _ _ _) (ordTrans_nonTaut _ _ _ _ _ _) {x20, x21, x32} hRes8
  have hcov8 := maxStepCover_snocTrans d7 hcov7 v3 v1 v2 d13.symm d12 d23 _ hRes8

  -- Step 9: `IN/BACK M_2^{(4)} = {x20, x21, x23}` on pivot `x32` -> `{x20, x21}`
  have hRes9 : IsResolvent d8.target (ordMax n 4 v2) {x20, x21} := by
    rw [SLinearDerivation.snocIn_target, hM2_4]
    have hneg : x32.negate = x23 := ordLit_negate v3 v2 d23.symm
    refine ⟨x32, by simp, by rw [hneg]; simp [x23], ?_, nt_pair d02.symm d12.symm (Or.inr d02)⟩
    rw [hneg]
    exact finset_step9 (lit_ne _ _ (Or.inl d23)) (lit_ne _ _ (Or.inl d23))
      (lit_ne _ _ (Or.inr d03)) (lit_ne _ _ (Or.inr d13))
  have hSub9 : ({x20, x21} : Clause (OrdVar n)) ⊂ d8.target := by
    rw [SLinearDerivation.snocIn_target]
    rw [Finset.pair_comm x21 x32, Finset.insert_comm x20 x32 {x21}]
    apply Finset.ssubset_insert
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
    exact ⟨lit_ne _ _ (Or.inl d23.symm), lit_ne _ _ (Or.inl d23.symm)⟩
  have hpre08 : d0.clauses <+: d8.clauses :=
    hpre06.trans (hpre67.trans (d7.snocIn_prefix _ _ _ _ _))
  have hinf08 : d8.inferences = d0.inferences + 8 := by
    rw [SLinearDerivation.snocIn_inferences, hinf67, hinf06]
  have hStep9 : ∃ (d9 : SLinearDerivation (ordAxioms n) true) (ms9 : Finset ℕ),
      d9.target = {x20, x21} ∧
      d8.clauses <+: d9.clauses ∧
      d9.inferences = d8.inferences + 1 ∧
      MaxStepCover d9 ms9 ∧
      ms9.card ≤ maxSteps.card + (if n = 4 then 2 else 0) := by
    by_cases hn4 : n = 4
    · subst hn4
      refine ⟨d8.snocIn (ordMax 4 4 v2) (ordMax_mem_ordAxioms 4 v2)
        (ordMax_nonTaut 4 4 v2) {x20, x21} hRes9,
        insert d8.inferences ms7, SLinearDerivation.snocIn_target _ _ _ _ _ _,
        d8.snocIn_prefix _ _ _ _ _,
        SLinearDerivation.snocIn_inferences _ _ _ _ _ _,
        maxStepCover_snocMax d8 hcov8 v2 _ hRes9, ?_⟩
      simp only [ite_true] at hcard7 ⊢
      exact (Finset.card_insert_le _ _).trans (by omega)
    · have hM24_has := (hhas4.resolve_left hn4) v2 (by dsimp [v2]; omega)
      have hHist9 : d8.HasStrictHistory (ordMax n 4 v2) :=
        hM24_has.toStrictHistory_of_lt hpre08 (by
          have := d0.length_eq_inferences_add_one; have := d8.length_eq_inferences_add_one; omega)
      refine ⟨d8.snocBack (ordMax n 4 v2) hHist9 {x20, x21} hRes9 hSub9,
        ms7, SLinearDerivation.snocBack_target _ _ _ _ _ _,
        d8.snocBack_prefix _ _ _ _ _,
        SLinearDerivation.snocBack_inferences _ _ _ _ _ _,
        maxStepCover_snocBack d8 hcov8 _ hHist9 _ hRes9 hSub9, ?_⟩
      simpa [hn4] using hcard7
  rcases hStep9 with ⟨d9, ms9, ht9, hpre89, hinf89, hcov9, hcard9⟩

  -- Step 10: `IN T(2, 0, 1) = {x02, x10, x21}` on pivot `x20` -> `{x10, x21}`
  have hRes10 : IsResolvent d9.target (ordTrans v2 v0 v1 d02.symm d01 d12) {x10, x21} := by
    rw [ht9]
    have hT : ordTrans v2 v0 v1 d02.symm d01 d12 = {x02, x10, x21} := rfl
    have hneg : x20.negate = x02 := ordLit_negate v2 v0 d02.symm
    rw [hT]
    refine ⟨x20, by simp, by rw [hneg]; simp, ?_, nt_pair d01.symm d12.symm (Or.inr d02)⟩
    rw [hneg]
    exact finset_step10 (lit_ne _ _ (Or.inr d01.symm)) (lit_ne _ _ (Or.inl d01.symm))
      (lit_ne _ _ (Or.inl d02.symm))
  let d10 := d9.snocIn (ordTrans v2 v0 v1 d02.symm d01 d12)
    (ordTrans_mem_ordAxioms _ _ _ _ _ _) (ordTrans_nonTaut _ _ _ _ _ _) {x10, x21} hRes10
  have hcov10 := maxStepCover_snocTrans d9 hcov9 v2 v0 v1 d02.symm d01 d12 _ hRes10

  -- Step 11: `BACK M_1^{(3)} = {x10, x12}` on pivot `x21` -> `{x10}`
  have hRes11 : IsResolvent d10.target (ordMax n 3 v1) {x10} := by
    rw [SLinearDerivation.snocIn_target, hM1_3]
    have hneg : x21.negate = x12 := ordLit_negate v2 v1 d12.symm
    refine ⟨x21, by simp, by rw [hneg]; simp [x12], ?_, nt_single x10⟩
    rw [hneg]
    exact finset_step11 (lit_ne _ _ (Or.inl d12)) (lit_ne _ _ (Or.inr d02))
  have hSub11 : ({x10} : Clause (OrdVar n)) ⊂ d10.target := by
    rw [SLinearDerivation.snocIn_target, Finset.pair_comm x10 x21]
    apply Finset.ssubset_insert
    simp only [Finset.mem_singleton]
    exact lit_ne _ _ (Or.inl d12.symm)
  have hpre010 : d0.clauses <+: d10.clauses :=
    hpre08.trans (hpre89.trans (d9.snocIn_prefix _ _ _ _ _))
  have hinf010 : d10.inferences = d0.inferences + 10 := by
    rw [SLinearDerivation.snocIn_inferences, hinf89, hinf08]
  have hHistM1_3 : d10.HasStrictHistory (ordMax n 3 v1) :=
    (hhas3 v1 (by dsimp [v1]; omega)).toStrictHistory_of_lt hpre010 (by
      have := d0.length_eq_inferences_add_one; have := d10.length_eq_inferences_add_one; omega)
  let d11 := d10.snocBack (ordMax n 3 v1) hHistM1_3 {x10} hRes11 hSub11
  have hcov11 := maxStepCover_snocBack d10 hcov10 _ hHistM1_3 _ hRes11 hSub11

  -- Step 12: `BACK M_0^{(2)} = {x01}` (from `d2`) on pivot `x10` -> `∅`
  have hRes12 : IsResolvent d11.target ({x01} : Clause (OrdVar n)) ∅ := by
    rw [SLinearDerivation.snocBack_target]
    have hneg : x10.negate = x01 := ordLit_negate v1 v0 d01.symm
    refine ⟨x10, by simp, by rw [hneg]; simp, ?_, isNonTaut_empty⟩
    rw [hneg]; simp
  have hSub12 : (∅ : Clause (OrdVar n)) ⊂ d11.target := by
    rw [SLinearDerivation.snocBack_target]
    exact Finset.empty_ssubset.mpr (Finset.singleton_nonempty _)
  have hpre2_11 : d2.clauses <+: d11.clauses :=
    (d2.snocIn_prefix _ _ _ _ _).trans ((d3.snocIn_prefix _ _ _ _ _).trans
      ((d4.snocIn_prefix _ _ _ _ _).trans ((d5.snocIn_prefix _ _ _ _ _).trans
        (hpre67.trans ((d7.snocIn_prefix _ _ _ _ _).trans
          (hpre89.trans ((d9.snocIn_prefix _ _ _ _ _).trans (d10.snocBack_prefix _ _ _ _ _))))))))
  have hHistM0_2 : d11.HasStrictHistory ({x01} : Clause (OrdVar n)) := by
    have h2_has : d2.HasClause ({x01} : Clause (OrdVar n)) := by
      simpa [d2, SLinearDerivation.snocBack_target] using d2.hasClause_target
    exact h2_has.toStrictHistory_of_lt hpre2_11 (by
      have h2 : d2.inferences = d0.inferences + 2 := by
        simp only [d2, d1, SLinearDerivation.snocIn_inferences,
                   SLinearDerivation.snocBack_inferences]
      have h11 : d11.inferences = d0.inferences + 11 := by
        simp only [d11, SLinearDerivation.snocBack_inferences]; omega
      have := d2.length_eq_inferences_add_one; have := d11.length_eq_inferences_add_one; omega)
  let d12 := d11.snocBack {x01} hHistM0_2 ∅ hRes12 hSub12
  have hcov12 := maxStepCover_snocBack d11 hcov11 _ hHistM0_2 _ hRes12 hSub12

  refine ⟨d12, ms9, SLinearDerivation.snocBack_target _ _ _ _ _ _,
    hpre010.trans ((d10.snocBack_prefix _ _ _ _ _).trans (d11.snocBack_prefix _ _ _ _ _)),
    ?_, hcov12, hcard9⟩
  simp only [d12, d11, SLinearDerivation.snocBack_inferences]
  omega

/-- Full construction for Theorem 1 (retaining head clause and maximality-input count for
    Theorems 2 and 3). -/
lemma theorem1_ord_detailed (n : ℕ) (hn : 4 ≤ n) :
    ∃ (d : SLinearRefutation (ordAxioms n) true) (maxSteps : Finset ℕ),
      d.clauses.head d.nonempty = ordMax n n ⟨n - 1, by omega⟩ ∧
      3 * d.inferences + 18 * n ^ 2 = 4 * n ^ 3 + 29 * n + 3 ∧
      MaxStepCover d.toSLinearDerivation maxSteps ∧
      maxSteps.card ≤ 2 * n - 1 := by
  rcases stages_down_to_3 n hn with ⟨d3, ms3, ht3, hhead3, hcnt3, hhas3, hhas4, hcov3, hcard3⟩
  rcases finale_ord hn d3 ht3 hcov3 hhas3 hhas4 with ⟨df, msf, htf, hpref, hinff, hcovf, hcardf⟩
  refine ⟨{ df with end_empty := htf }, msf, ?_, ?_, hcovf, ?_⟩
  · rw [d3.head_eq_of_prefix hpref, hhead3]
  · change 3 * df.inferences + 18 * n ^ 2 = 4 * n ^ 3 + 29 * n + 3
    omega
  · split_ifs at hcardf <;> omega

/-- **Theorem 1 (`Ord_n`, Buss–Johannsen Definition 13):**
    For every integer `n ≥ 4`, the ordering principle `Ord_n` has a strict s-linear resolution
    refutation (every backarc satisfies `C_{i+1} ⊂ C_i`) of exact length
    `4/3 * n^3 - 6 * n^2 + 29/3 * n + 1` inferences. -/
theorem theorem1_ord_sLinearRefutation (n : ℕ) (hn : 4 ≤ n) :
    ∃ d : SLinearRefutation (ordAxioms n) true,
      3 * d.inferences + 18 * n ^ 2 = 4 * n ^ 3 + 29 * n + 3 ∧
      (d.inferences : ℚ) =
        (4 / 3 : ℚ) * (n : ℚ) ^ 3 - 6 * (n : ℚ) ^ 2 + (29 / 3 : ℚ) * (n : ℚ) + 1 := by
  rcases theorem1_ord_detailed n hn with ⟨d, _, _, hcnt, _, _⟩
  refine ⟨d, hcnt, ?_⟩
  have hq : (3 : ℚ) * (d.inferences : ℚ) + 18 * (n : ℚ) ^ 2 =
      4 * (n : ℚ) ^ 3 + 29 * (n : ℚ) + 3 := by
    exact_mod_cast hcnt
  linarith

/-! ## Section 4: Guarded Ordering Principle `GGT_n` (Buss–Johannsen §3, p. 10) & Theorem 2 -/

/-- A legal guard assignment `(r, s)` for Buss–Johannsen's guarded ordering principle `GGT_n`
    (`linres.pdf`, Section 3, p. 10): distinct values `r(i,j,k), s(i,j,k)` disjoint from
    `{i, j, k}` and invariant under cyclic permutation `(i, j, k) ↦ (j, k, i)`. -/
structure BJGuard (n : ℕ) where
  r : Fin n → Fin n → Fin n → Fin n
  s : Fin n → Fin n → Fin n → Fin n
  rs_ne : ∀ i j k, i ≠ j → j ≠ k → k ≠ i → r i j k ≠ s i j k
  r_disjoint : ∀ i j k, i ≠ j → j ≠ k → k ≠ i → r i j k ≠ i ∧ r i j k ≠ j ∧ r i j k ≠ k
  s_disjoint : ∀ i j k, i ≠ j → j ≠ k → k ≠ i → s i j k ≠ i ∧ s i j k ≠ j ∧ s i j k ≠ k
  r_cyclic : ∀ i j k, i ≠ j → j ≠ k → k ≠ i → r i j k = r j k i
  s_cyclic : ∀ i j k, i ≠ j → j ≠ k → k ≠ i → s i j k = s j k i

/-- For every `n ≥ 5`, legal Buss–Johannsen guard assignments exist. -/
theorem nonempty_bjGuard (n : ℕ) (hn : 5 ≤ n) : Nonempty (BJGuard n) := by
  have avail_card : ∀ (i j k : Fin n), 2 ≤ (Finset.univ \ ({i, j, k} : Finset (Fin n))).card := by
    intro i j k
    rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, Fintype.card_fin]
    have h3 : ({i, j, k} : Finset (Fin n)).card ≤ 3 :=
      (Finset.card_insert_le _ _).trans (Nat.succ_le_succ ((Finset.card_insert_le _ _).trans
        (Nat.succ_le_succ (by simp))))
    omega
  let avail (i j k : Fin n) : Finset (Fin n) := Finset.univ \ {i, j, k}
  have avail_ne : ∀ i j k, (avail i j k).Nonempty := fun i j k =>
    Finset.card_pos.mp (by dsimp only [avail]; have := avail_card i j k; omega)
  let rFn (i j k : Fin n) : Fin n := (avail i j k).min' (avail_ne i j k)
  have avail2_ne : ∀ i j k, ((avail i j k).erase (rFn i j k)).Nonempty := by
    intro i j k
    apply Finset.card_pos.mp
    rw [Finset.card_erase_of_mem (Finset.min'_mem _ _)]
    dsimp only [avail]; have := avail_card i j k; omega
  let sFn (i j k : Fin n) : Fin n := ((avail i j k).erase (rFn i j k)).min' (avail2_ne i j k)
  have avail_cyc : ∀ i j k, avail i j k = avail j k i := by
    intro i j k
    dsimp [avail]
    congr 1
    ext x; simp only [Finset.mem_insert, Finset.mem_singleton]; aesop
  refine ⟨⟨rFn, sFn, ?_, ?_, ?_, ?_, ?_⟩⟩
  · intro i j k _ _ _
    have hs := Finset.min'_mem ((avail i j k).erase (rFn i j k)) (avail2_ne i j k)
    exact (Finset.mem_erase.mp hs).1.symm
  · intro i j k _ _ _
    have hr := Finset.min'_mem (avail i j k) (avail_ne i j k)
    have hnot : rFn i j k ∉ ({i, j, k} : Finset (Fin n)) := (Finset.mem_sdiff.mp hr).2
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hnot
    exact hnot
  · intro i j k _ _ _
    have hs := Finset.min'_mem ((avail i j k).erase (rFn i j k)) (avail2_ne i j k)
    have hs' := (Finset.mem_erase.mp hs).2
    have hnot : sFn i j k ∉ ({i, j, k} : Finset (Fin n)) := (Finset.mem_sdiff.mp hs').2
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hnot
    exact hnot
  · intro i j k _ _ _
    dsimp [rFn]
    congr 1
    exact avail_cyc i j k
  · intro i j k _ _ _
    have hr_cyc : rFn i j k = rFn j k i := by dsimp [rFn]; congr 1; exact avail_cyc i j k
    dsimp [sFn]
    congr 1
    rw [avail_cyc i j k, hr_cyc]

/-- **Guarded Ordering Principle `GGT_n` (Buss–Johannsen §3, p. 10):**
    Maximality axioms `M_i^{(n)}` plus guarded transitivity pairs `T_{i,j,k} ∨ x_{r,s}` and
    `T_{i,j,k} ∨ ¬x_{r,s}`. -/
def ggtAxioms (n : ℕ) (G : BJGuard n) : Set (Clause (OrdVar n)) :=
  { C | (∃ i : Fin n, C = ordMax n n i) ∨
        (∃ (i j k : Fin n) (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i) (b : Bool),
          let g := ordLit (G.r i j k) (G.s i j k) (G.rs_ne i j k hij hjk hki)
          C = insert (if b then g else g.negate) (ordTrans i j k hij hjk hki)) }

lemma ordMax_mem_ggtAxioms (n : ℕ) (G : BJGuard n) (i : Fin n) :
    ordMax n n i ∈ ggtAxioms n G := Or.inl ⟨i, rfl⟩

lemma ggtTrans_mem_ggtAxioms {n : ℕ} (G : BJGuard n)
    {i j k : Fin n} (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i) (b : Bool) :
    insert (if b then ordLit (G.r i j k) (G.s i j k) (G.rs_ne i j k hij hjk hki)
            else (ordLit (G.r i j k) (G.s i j k) (G.rs_ne i j k hij hjk hki)).negate)
           (ordTrans i j k hij hjk hki) ∈ ggtAxioms n G :=
  Or.inr ⟨i, j, k, hij, hjk, hki, b, rfl⟩

lemma guard_not_mem_ordTrans {n : ℕ} (G : BJGuard n)
    {i j k : Fin n} (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i) :
    let g := ordLit (G.r i j k) (G.s i j k) (G.rs_ne i j k hij hjk hki)
    g ∉ ordTrans i j k hij hjk hki ∧ g.negate ∉ ordTrans i j k hij hjk hki := by
  have ⟨hri, hrj, hrk⟩ := G.r_disjoint i j k hij hjk hki
  have ⟨hsi, hsj, hsk⟩ := G.s_disjoint i j k hij hjk hki
  constructor
  · simp only [ordTrans, Finset.mem_insert, Finset.mem_singleton, not_or]
    refine ⟨?_, ?_, ?_⟩
    · intro h; exact hrj ((ordLit_eq_iff _ _).mp h).1
    · intro h; exact hrk ((ordLit_eq_iff _ _).mp h).1
    · intro h; exact hri ((ordLit_eq_iff _ _).mp h).1
  · rw [ordLit_negate]
    simp only [ordTrans, Finset.mem_insert, Finset.mem_singleton, not_or]
    refine ⟨?_, ?_, ?_⟩
    · intro h; exact hsj ((ordLit_eq_iff _ _).mp h).1
    · intro h; exact hsk ((ordLit_eq_iff _ _).mp h).1
    · intro h; exact hsi ((ordLit_eq_iff _ _).mp h).1

/-- Helper: simulating a single `T_{i,j,k}` input step in `GGT_n` via 1 input step (if `g` or
    `¬g` already lies in `C`) or the 3-step Figure-2 gadget (strictly subsumed backarc). -/
lemma ggt_sim_trans_step {n : ℕ} (G : BJGuard n)
    {i j k : Fin n} (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i)
    (d : SLinearDerivation (ggtAxioms n G) true)
    (next : Clause (OrdVar n))
    (hRes : IsResolvent d.target (ordTrans i j k hij hjk hki) next) :
    ∃ d' : SLinearDerivation (ggtAxioms n G) true,
      d'.target = next ∧
      d.clauses <+: d'.clauses ∧
      d.clauses.length < d'.clauses.length ∧
      d'.inferences ≤ d.inferences + 3 := by
  let T := ordTrans i j k hij hjk hki
  let g := ordLit (G.r i j k) (G.s i j k) (G.rs_ne i j k hij hjk hki)
  have hT_NT : IsNonTaut T := ordTrans_nonTaut i j k hij hjk hki
  have hg_notT : g ∉ T := (guard_not_mem_ordTrans G hij hjk hki).1
  have hgn_notT : g.negate ∉ T := (guard_not_mem_ordTrans G hij hjk hki).2
  have hTg_mem : insert g T ∈ ggtAxioms n G := by
    simpa [T, g] using ggtTrans_mem_ggtAxioms G hij hjk hki true
  have hTgn_mem : insert g.negate T ∈ ggtAxioms n G := by
    simpa [T, g] using ggtTrans_mem_ggtAxioms G hij hjk hki false
  have hTg_NT : IsNonTaut (insert g T) := hT_NT.insert hgn_notT
  have hTgn_NT : IsNonTaut (insert g.negate T) := hT_NT.insert (by simpa using hg_notT)
  rcases hRes with ⟨l, hlC, hnlT, hnext_eq, hnext_NT⟩
  have hnlT' : l.negate ∈ T := hnlT
  have hC_NT : IsNonTaut d.target := by
    have hlast := d.all_nonTaut (d.clauses.length - 1) (by have := d.length_pos; omega)
    rwa [← List.getLast_eq_getElem d.nonempty] at hlast
  have hl_ne_g : l ≠ g := fun h => hgn_notT (h ▸ hnlT')
  have hl_ne_gn : l ≠ g.negate := fun h => hg_notT (by rw [← Lit.negate_negate g, ← h]; exact hnlT')
  have hnl_ne_g : l.negate ≠ g := fun h => hl_ne_gn (Lit.eq_negate_iff.mp h.symm).symm
  have hnl_ne_gn : l.negate ≠ g.negate := fun h => hl_ne_g (Lit.negate_inj.mp h)
  -- Case 1: `g ∈ d.target` (1 input step with `T ∪ {g}`)
  by_cases hgC : g ∈ d.target
  · have hRes1 : IsResolvent d.target (insert g T) next := by
      refine ⟨l, hlC, Finset.mem_insert_of_mem hnlT', ?_, hnext_NT⟩
      rw [hnext_eq, Finset.erase_insert_of_ne hnl_ne_g.symm, Finset.union_insert]
      exact (Finset.insert_eq_of_mem (Finset.mem_union_left _
        (Finset.mem_erase.mpr ⟨hl_ne_g.symm, hgC⟩))).symm
    let d1 := d.snocIn (insert g T) hTg_mem hTg_NT next hRes1
    exact ⟨d1, SLinearDerivation.snocIn_target _ _ _ _ _ _, d.snocIn_prefix _ _ _ _ _,
      by simp [d1], by simp [d1]⟩
  -- Case 2: `g.negate ∈ d.target` (1 input step with `T ∪ {¬g}`)
  · by_cases hgnC : g.negate ∈ d.target
    · have hRes1 : IsResolvent d.target (insert g.negate T) next := by
        refine ⟨l, hlC, Finset.mem_insert_of_mem hnlT', ?_, hnext_NT⟩
        rw [hnext_eq, Finset.erase_insert_of_ne hnl_ne_gn.symm, Finset.union_insert]
        exact (Finset.insert_eq_of_mem (Finset.mem_union_left _
          (Finset.mem_erase.mpr ⟨hl_ne_gn.symm, hgnC⟩))).symm
      let d1 := d.snocIn (insert g.negate T) hTgn_mem hTgn_NT next hRes1
      exact ⟨d1, SLinearDerivation.snocIn_target _ _ _ _ _ _, d.snocIn_prefix _ _ _ _ _,
        by simp [d1], by simp [d1]⟩
    -- Case 3: neither `g` nor `¬g` in `d.target` (3-step Figure-2 gadget)
    · have hg_not_next : g ∉ next := by
        rw [hnext_eq, Finset.mem_union, not_or]
        exact ⟨fun h => hgC (Finset.mem_of_mem_erase h), fun h => hg_notT (Finset.mem_of_mem_erase h)⟩
      have hgn_not_next : g.negate ∉ next := by
        rw [hnext_eq, Finset.mem_union, not_or]
        exact ⟨fun h => hgnC (Finset.mem_of_mem_erase h),
               fun h => hgn_notT (Finset.mem_of_mem_erase h)⟩
      have hl_not_next : l ∉ next := by
        rw [hnext_eq, Finset.mem_union, not_or]
        refine ⟨Finset.notMem_erase l _, fun h => ?_⟩
        exact hT_NT l.negate hnlT' (by simpa using Finset.mem_of_mem_erase h)
      have hnl_not_next : l.negate ∉ next := by
        rw [hnext_eq, Finset.mem_union, not_or]
        exact ⟨fun h => hC_NT l hlC (Finset.mem_of_mem_erase h), Finset.notMem_erase l.negate _⟩
      -- Step 1: resolve `d.target` with `insert g T` on `l` -> `insert g next`
      have hRes1 : IsResolvent d.target (insert g T) (insert g next) := by
        refine ⟨l, hlC, Finset.mem_insert_of_mem hnlT', ?_, hnext_NT.insert hgn_not_next⟩
        rw [hnext_eq, Finset.erase_insert_of_ne hnl_ne_g.symm, Finset.union_insert]
      let d1 := d.snocIn (insert g T) hTg_mem hTg_NT (insert g next) hRes1
      -- Step 2: resolve `insert g next` with `insert g.negate T` on `g` -> `insert l.negate next`
      have hRes2 : IsResolvent d1.target (insert g.negate T) (insert l.negate next) := by
        rw [SLinearDerivation.snocIn_target]
        refine ⟨g, Finset.mem_insert_self g next, Finset.mem_insert_self g.negate T, ?_,
          hnext_NT.insert (by simpa using hl_not_next)⟩
        rw [Finset.erase_insert hg_not_next, Finset.erase_insert hgn_notT]
        ext x
        simp only [Finset.mem_insert, Finset.mem_union]
        constructor
        · rintro (rfl | hx)
          · exact Or.inr hnlT'
          · exact Or.inl hx
        · rintro (hx | hxT)
          · exact Or.inr hx
          · by_cases hxl : x = l.negate
            · exact Or.inl hxl
            · right
              rw [hnext_eq]
              exact Finset.mem_union_right _ (Finset.mem_erase.mpr ⟨hxl, hxT⟩)
      let d2 := d1.snocIn (insert g.negate T) hTgn_mem hTgn_NT (insert l.negate next) hRes2
      -- Step 3: backarc to `d.target` on `l.negate` -> `next ⊂ insert l.negate next`
      have hRes3 : IsResolvent d2.target d.target next := by
        rw [SLinearDerivation.snocIn_target]
        refine ⟨l.negate, Finset.mem_insert_self l.negate next, by simpa using hlC, ?_, hnext_NT⟩
        rw [Finset.erase_insert hnl_not_next, Lit.negate_negate]
        have hsub : d.target.erase l ⊆ next := by rw [hnext_eq]; exact Finset.subset_union_left
        exact (Finset.union_eq_left.mpr hsub).symm
      have hSub3 : next ⊂ d2.target := by
        rw [SLinearDerivation.snocIn_target]
        exact Finset.ssubset_insert hnl_not_next
      have hpre02 : d.clauses <+: d2.clauses :=
        (d.snocIn_prefix _ _ _ _ _).trans (d1.snocIn_prefix _ _ _ _ _)
      have hHist : d2.HasStrictHistory d.target :=
        d.hasClause_target.toStrictHistory_of_lt hpre02 (by simp [d2, d1])
      let d3 := d2.snocBack d.target hHist next hRes3 hSub3
      refine ⟨d3, SLinearDerivation.snocBack_target _ _ _ _ _ _,
        hpre02.trans (d2.snocBack_prefix _ _ _ _ _), by simp [d3, d2, d1], ?_⟩
      simp only [d3, d2, d1, SLinearDerivation.snocBack_inferences,
                 SLinearDerivation.snocIn_inferences]
      omega

/-- **General Simulation Theorem (`Ord_n` → `GGT_n`):**
    Any strict s-linear derivation from `Ord_n` starting at a maximality axiom lifts to a strict
    s-linear derivation of the same target clause from `GGT_n` with at most `3 * d.inferences`
    inferences. -/
theorem lift_ord_to_ggt {n : ℕ} (G : BJGuard n)
    (d : SLinearDerivation (ordAxioms n) true)
    (hstart : ∃ i₀ : Fin n, d.clauses.head d.nonempty = ordMax n n i₀) :
    ∃ d' : SLinearDerivation (ggtAxioms n G) true,
      d'.target = d.target ∧
      d'.inferences ≤ 3 * d.inferences := by
  suffices hind : ∀ (k : ℕ) (hk : k < d.clauses.length),
      ∃ d' : SLinearDerivation (ggtAxioms n G) true,
        d'.target = d.clauses[k] ∧
        d'.inferences ≤ 3 * k ∧
        (∀ (j : ℕ) (hj : j < k), d'.HasStrictHistory (d.clauses[j]'(Nat.lt_trans hj hk))) by
    have hlen := d.length_pos
    rcases hind (d.clauses.length - 1) (by omega) with ⟨d', ht', hinf', _⟩
    refine ⟨d', ?_, hinf'⟩
    rw [ht', ← List.getLast_eq_getElem d.nonempty]
    rfl
  intro k
  induction k with
  | zero =>
    intro hk
    rcases hstart with ⟨i₀, hi₀⟩
    let d0 := SLinearDerivation.singleton (ordMax n n i₀)
      (ordMax_mem_ggtAxioms n G i₀) (ordMax_nonTaut n n i₀)
    refine ⟨d0, ?_, by simp [d0], fun j hj => by omega⟩
    simp only [d0, SLinearDerivation.singleton_target, ← hi₀, List.head_eq_getElem_zero]
  | succ k ih =>
    intro hk1
    have hk : k < d.clauses.length := Nat.lt_of_succ_lt hk1
    rcases ih hk with ⟨d', ht', hinf', hhist'⟩
    have hstep_lift : ∃ d'' : SLinearDerivation (ggtAxioms n G) true,
        d''.target = d.clauses[k + 1] ∧
        d'.clauses <+: d''.clauses ∧
        d'.clauses.length < d''.clauses.length ∧
        d''.inferences ≤ d'.inferences + 3 := by
      rcases d.valid_step k hk1 with ⟨D, hD, hDNT, hRes⟩ | ⟨m, hm, hRes, hSub⟩
      · rcases hD with ⟨j, rfl⟩ | ⟨a, b, c, hab, hbc, hca, rfl⟩
        · rw [← ht'] at hRes
          let d1 := d'.snocIn (ordMax n n j) (ordMax_mem_ggtAxioms n G j) hDNT
            d.clauses[k + 1] hRes
          exact ⟨d1, SLinearDerivation.snocIn_target _ _ _ _ _ _, d'.snocIn_prefix _ _ _ _ _,
            by simp [d1], by simp [d1]⟩
        · rw [← ht'] at hRes
          exact ggt_sim_trans_step G hab hbc hca d' d.clauses[k + 1] hRes
      · rw [← ht'] at hRes hSub
        have hHist_m : d'.HasStrictHistory d.clauses[m] := hhist' m hm
        let d1 := d'.snocBack d.clauses[m] hHist_m d.clauses[k + 1] hRes hSub
        exact ⟨d1, SLinearDerivation.snocBack_target _ _ _ _ _ _, d'.snocBack_prefix _ _ _ _ _,
          by simp [d1], by simp [d1]⟩
    rcases hstep_lift with ⟨d'', ht'', hpre, hlt, hinf''⟩
    refine ⟨d'', ht'', by omega, ?_⟩
    intro j hj
    by_cases hjk : j < k
    · exact (hhist' j hjk).of_prefix hpre
    · have hjeq : j = k := by omega
      subst hjeq
      have hhas : d'.HasClause d.clauses[j] := by rw [← ht']; exact d'.hasClause_target
      exact hhas.toStrictHistory_of_lt hpre hlt

/-- **Theorem 2 (`GGT_n`, Buss–Johannsen §3, p. 10):**
    For every integer `n ≥ 5` and every legal guard assignment `G : BJGuard n`,
    there is a strict s-linear resolution refutation of `GGT_n` with at most
    `4 * n^3 - 18 * n^2 + 29 * n + 3` inferences. -/
theorem theorem2_ggt_sLinearRefutation (n : ℕ) (hn : 5 ≤ n) (G : BJGuard n) :
    ∃ d : SLinearRefutation (ggtAxioms n G) true,
      d.inferences ≤ 4 * n ^ 3 - 18 * n ^ 2 + 29 * n + 3 := by
  rcases theorem1_ord_detailed n (by omega) with ⟨dOrd, _, hhead, hcnt, _, _⟩
  rcases lift_ord_to_ggt G dOrd.toSLinearDerivation ⟨⟨n - 1, by omega⟩, hhead⟩ with
    ⟨dGgt, htGgt, hinfGgt⟩
  refine ⟨{ dGgt with end_empty := htGgt.trans dOrd.end_empty }, ?_⟩
  change dGgt.inferences ≤ 4 * n ^ 3 - 18 * n ^ 2 + 29 * n + 3
  have hdom : 18 * n ^ 2 ≤ 4 * n ^ 3 := by nlinarith
  have hord : 3 * dOrd.inferences = 4 * n ^ 3 - 18 * n ^ 2 + 29 * n + 3 := by
    have : 3 * dOrd.inferences + 18 * n ^ 2 = 4 * n ^ 3 + 29 * n + 3 := hcnt
    omega
  omega

/-! ## Section 5: `AJPU07` Definition 3.3 `GT'_{n,ρ}` & Theorem 3 -/

/-- Separate variables `x_{i,j}` (`i ≠ j`) of `AJPU07` Definition 3.3 (all `n(n - 1)` variables). -/
abbrev AJPUVar (n : ℕ) := { p : Fin n × Fin n // p.1 ≠ p.2 }

/-- Relabeled variable `y_{i,j} := x_{j,i}` matching `PROOF.md` L116. -/
def ajpuY {n : ℕ} (i j : Fin n) (h : i ≠ j) : AJPUVar n := ⟨(j, i), h.symm⟩

/-- Equivalence axiom `x_{i,j} ∨ x_{j,i}` (`= y_{j,i} ∨ y_{i,j}`). -/
def ajpuEquivPos {n : ℕ} (i j : Fin n) (hij : i ≠ j) : Clause (AJPUVar n) :=
  {Lit.pos ⟨(i, j), hij⟩, Lit.pos ⟨(j, i), hij.symm⟩}

/-- Equivalence axiom `¬x_{i,j} ∨ ¬x_{j,i}` (`= ¬y_{j,i} ∨ ¬y_{i,j}`). -/
def ajpuEquivNeg {n : ℕ} (i j : Fin n) (hij : i ≠ j) : Clause (AJPUVar n) :=
  {Lit.neg ⟨(i, j), hij⟩, Lit.neg ⟨(j, i), hij.symm⟩}

/-- Maximality axiom `⋁_{k ≠ j} x_{k,j}` (`= ⋁_{k ≠ j} y_{j,k}`) of `AJPU07` Def. 3.3. -/
def ajpuMax (n : ℕ) (j : Fin n) : Clause (AJPUVar n) :=
  (Finset.univ.erase j).attach.image (fun k => Lit.pos ⟨(k.1, j), Finset.ne_of_mem_erase k.2⟩)

/-- Raw transitivity clause `¬x_{i₁,i₂} ∨ ¬x_{i₂,i₃} ∨ ¬x_{i₃,i₁}` of `AJPU07` Def. 3.3. -/
def ajpuTransRaw {n : ℕ} (i₁ i₂ i₃ : Fin n) (h₁₂ : i₁ ≠ i₂) (h₂₃ : i₂ ≠ i₃) (h₃₁ : i₃ ≠ i₁) :
    Clause (AJPUVar n) :=
  {Lit.neg ⟨(i₁, i₂), h₁₂⟩, Lit.neg ⟨(i₂, i₃), h₂₃⟩, Lit.neg ⟨(i₃, i₁), h₃₁⟩}

/-- Completely arbitrary cyclically-invariant guard function `ρ : T → X` in `AJPU07` Def. 3.3.
    No disjointness condition is assumed between `ρ(i₁,i₂,i₃)` and `{i₁,i₂,i₃}`! -/
structure AJPUGuard (n : ℕ) where
  val : (i₁ i₂ i₃ : Fin n) → i₁ ≠ i₂ → i₂ ≠ i₃ → i₃ ≠ i₁ → AJPUVar n
  cyclic : ∀ i₁ i₂ i₃ h₁₂ h₂₃ h₃₁, val i₁ i₂ i₃ h₁₂ h₂₃ h₃₁ = val i₂ i₃ i₁ h₂₃ h₃₁ h₁₂

/-- **`AJPU07` Definition 3.3 (p. 85) `GT'_{n,ρ}`:**
    Non-tautological clauses among:
    1. Equivalence axioms `x_{i,j} ∨ x_{j,i}` and `¬x_{i,j} ∨ ¬x_{j,i}` (`i < j`),
    2. Maximality axioms `⋁_{k ≠ j} x_{k,j}`,
    3. Guarded transitivity pairs `T^{raw}_{i₁,i₂,i₃} ∨ ρ(i₁,i₂,i₃)` and
       `T^{raw}_{i₁,i₂,i₃} ∨ ¬ρ(i₁,i₂,i₃)`. -/
def ajpuAxioms (n : ℕ) (ρ : AJPUGuard n) : Set (Clause (AJPUVar n)) :=
  { C | IsNonTaut C ∧
        ((∃ (i j : Fin n) (hij : i < j),
            C = ajpuEquivPos i j (ne_of_lt hij) ∨ C = ajpuEquivNeg i j (ne_of_lt hij)) ∨
         (∃ j : Fin n, C = ajpuMax n j) ∨
         (∃ (i₁ i₂ i₃ : Fin n) (h₁₂ : i₁ ≠ i₂) (h₂₃ : i₂ ≠ i₃) (h₃₁ : i₃ ≠ i₁) (b : Bool),
            let v := ρ.val i₁ i₂ i₃ h₁₂ h₂₃ h₃₁
            C = insert (if b then Lit.pos v else Lit.neg v)
                       (ajpuTransRaw i₁ i₂ i₃ h₁₂ h₂₃ h₃₁))) }

lemma ajpuEquivPos_nonTaut {n : ℕ} (i j : Fin n) (hij : i ≠ j) :
    IsNonTaut (ajpuEquivPos i j hij) := by
  intro l hl hl'
  simp only [ajpuEquivPos, Finset.mem_insert, Finset.mem_singleton] at hl hl'
  rcases hl with rfl | rfl <;> rcases hl' with h | h <;> cases h

lemma ajpuEquivNeg_nonTaut {n : ℕ} (i j : Fin n) (hij : i ≠ j) :
    IsNonTaut (ajpuEquivNeg i j hij) := by
  intro l hl hl'
  simp only [ajpuEquivNeg, Finset.mem_insert, Finset.mem_singleton] at hl hl'
  rcases hl with rfl | rfl <;> rcases hl' with h | h <;> cases h

lemma ajpuEquivPos_mem {n : ℕ} (ρ : AJPUGuard n) (i j : Fin n) (hij : i ≠ j) :
    ajpuEquivPos i j hij ∈ ajpuAxioms n ρ := by
  refine ⟨ajpuEquivPos_nonTaut i j hij, Or.inl ?_⟩
  rcases lt_or_gt_of_ne hij with hlt | hgt
  · exact ⟨i, j, hlt, Or.inl rfl⟩
  · refine ⟨j, i, hgt, Or.inl ?_⟩
    unfold ajpuEquivPos; exact Finset.pair_comm _ _

lemma ajpuEquivNeg_mem {n : ℕ} (ρ : AJPUGuard n) (i j : Fin n) (hij : i ≠ j) :
    ajpuEquivNeg i j hij ∈ ajpuAxioms n ρ := by
  refine ⟨ajpuEquivNeg_nonTaut i j hij, Or.inl ?_⟩
  rcases lt_or_gt_of_ne hij with hlt | hgt
  · exact ⟨i, j, hlt, Or.inr rfl⟩
  · refine ⟨j, i, hgt, Or.inr ?_⟩
    unfold ajpuEquivNeg; exact Finset.pair_comm _ _

lemma ajpuMax_nonTaut (n : ℕ) (j : Fin n) : IsNonTaut (ajpuMax n j) := by
  intro l hl hl'
  unfold ajpuMax at hl hl'
  simp only [Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists] at hl hl'
  rcases hl with ⟨k, _, rfl⟩
  rcases hl' with ⟨k', _, hEq⟩
  cases hEq

lemma ajpuMax_mem (n : ℕ) (ρ : AJPUGuard n) (j : Fin n) :
    ajpuMax n j ∈ ajpuAxioms n ρ :=
  ⟨ajpuMax_nonTaut n j, Or.inr (Or.inl ⟨j, rfl⟩)⟩

lemma ajpuTransRaw_nonTaut {n : ℕ} (i₁ i₂ i₃ : Fin n)
    (h₁₂ : i₁ ≠ i₂) (h₂₃ : i₂ ≠ i₃) (h₃₁ : i₃ ≠ i₁) :
    IsNonTaut (ajpuTransRaw i₁ i₂ i₃ h₁₂ h₂₃ h₃₁) := by
  intro l hl hl'
  simp only [ajpuTransRaw, Finset.mem_insert, Finset.mem_singleton] at hl hl'
  rcases hl with rfl | rfl | rfl <;> rcases hl' with h | h | h <;> cases h

lemma ajpuTrans_neg_nonTaut {n : ℕ} (v : AJPUVar n) (i₁ i₂ i₃ : Fin n)
    (h₁₂ : i₁ ≠ i₂) (h₂₃ : i₂ ≠ i₃) (h₃₁ : i₃ ≠ i₁) :
    IsNonTaut (insert (Lit.neg v) (ajpuTransRaw i₁ i₂ i₃ h₁₂ h₂₃ h₃₁)) := by
  apply (ajpuTransRaw_nonTaut i₁ i₂ i₃ h₁₂ h₂₃ h₃₁).insert
  simp [ajpuTransRaw]

lemma ajpuTrans_neg_mem {n : ℕ} (ρ : AJPUGuard n) (i₁ i₂ i₃ : Fin n)
    (h₁₂ : i₁ ≠ i₂) (h₂₃ : i₂ ≠ i₃) (h₃₁ : i₃ ≠ i₁) :
    insert (Lit.neg (ρ.val i₁ i₂ i₃ h₁₂ h₂₃ h₃₁)) (ajpuTransRaw i₁ i₂ i₃ h₁₂ h₂₃ h₃₁) ∈
      ajpuAxioms n ρ :=
  ⟨ajpuTrans_neg_nonTaut _ _ _ _ _ _ _,
   Or.inr (Or.inr ⟨i₁, i₂, i₃, h₁₂, h₂₃, h₃₁, false, rfl⟩)⟩

lemma ajpuTrans_pos_mem {n : ℕ} (ρ : AJPUGuard n) (i₁ i₂ i₃ : Fin n)
    (h₁₂ : i₁ ≠ i₂) (h₂₃ : i₂ ≠ i₃) (h₃₁ : i₃ ≠ i₁)
    (hnot : Lit.neg (ρ.val i₁ i₂ i₃ h₁₂ h₂₃ h₃₁) ∉ ajpuTransRaw i₁ i₂ i₃ h₁₂ h₂₃ h₃₁) :
    insert (Lit.pos (ρ.val i₁ i₂ i₃ h₁₂ h₂₃ h₃₁)) (ajpuTransRaw i₁ i₂ i₃ h₁₂ h₂₃ h₃₁) ∈
      ajpuAxioms n ρ :=
  ⟨(ajpuTransRaw_nonTaut _ _ _ _ _ _).insert (by simpa using hnot),
   Or.inr (Or.inr ⟨i₁, i₂, i₃, h₁₂, h₂₃, h₃₁, true, rfl⟩)⟩

/-- Canonical embedding of `Ord_n` variables `x_{u,w}` (`u < w`) into `AJPU07` variables
    `y_{u,w} = x_{w,u}` (`w > u`). -/
def canonVar {n : ℕ} (v : OrdVar n) : AJPUVar n := ⟨(v.1.2, v.1.1), ne_of_gt v.2⟩

def canonLit {n : ℕ} : Lit (OrdVar n) → Lit (AJPUVar n)
  | Lit.pos v => Lit.pos (canonVar v)
  | Lit.neg v => Lit.neg (canonVar v)

def canonClause {n : ℕ} (C : Clause (OrdVar n)) : Clause (AJPUVar n) :=
  C.image canonLit

lemma canonVar_injective {n : ℕ} : Function.Injective (canonVar (n := n)) := by
  intro a b h
  have hp := Prod.mk.inj (congrArg Subtype.val h)
  exact Subtype.ext (Prod.ext hp.2 hp.1)

lemma canonLit_injective {n : ℕ} : Function.Injective (canonLit (n := n)) := by
  intro a b h
  cases a <;> cases b <;> simp only [canonLit, Lit.pos.injEq, Lit.neg.injEq, reduceCtorEq] at h
  · exact congrArg Lit.pos (canonVar_injective h)
  · exact congrArg Lit.neg (canonVar_injective h)

lemma canonLit_negate {n : ℕ} (l : Lit (OrdVar n)) :
    canonLit l.negate = (canonLit l).negate := by
  cases l <;> rfl

lemma canonLit_var_lt {n : ℕ} (l : Lit (OrdVar n)) :
    (canonLit l).var.1.2 < (canonLit l).var.1.1 := by
  cases l with
  | pos v => exact v.2
  | neg v => exact v.2

lemma canonLit_ordLit_of_lt {n : ℕ} {a b : Fin n} (hab : a < b) :
    canonLit (ordLit a b (ne_of_lt hab)) = Lit.pos (ajpuY a b (ne_of_lt hab)) := by
  simp [ordLit, hab, canonLit, canonVar, ajpuY]

lemma canonLit_ordLit_of_gt {n : ℕ} {a b : Fin n} (hba : b < a) :
    canonLit (ordLit a b (ne_of_gt hba)) = Lit.neg (ajpuY b a (ne_of_lt hba)) := by
  have hnot : ¬ (a < b) := not_lt_of_gt hba
  simp [ordLit, hnot, canonLit, canonVar, ajpuY]

lemma noncanon_not_mem_canonClause {n : ℕ} {C : Clause (OrdVar n)} {l : Lit (AJPUVar n)}
    (hl : l.var.1.1 < l.var.1.2) : l ∉ canonClause C := by
  intro hmem
  rcases Finset.mem_image.mp hmem with ⟨a, _, rfl⟩
  exact absurd hl (not_lt_of_gt (canonLit_var_lt a))

lemma canonClause_nonTaut {n : ℕ} {C : Clause (OrdVar n)} (hNT : IsNonTaut C) :
    IsNonTaut (canonClause C) := by
  intro l hl hl'
  rcases Finset.mem_image.mp hl with ⟨a, ha, rfl⟩
  rcases Finset.mem_image.mp hl' with ⟨b, hb, hbEq⟩
  rw [← canonLit_negate] at hbEq
  exact hNT a ha (canonLit_injective hbEq ▸ hb)

/-- Flip a positive literal `+y_{u,v}` to `¬y_{v,u}` via equivalence axiom `N_{u,v}`. -/
lemma ajpu_flip_pos_resolvent {n : ℕ} {C : Clause (AJPUVar n)} {u v : Fin n} (huv : u ≠ v)
    (hNT : IsNonTaut C) (hmem : Lit.pos (ajpuY u v huv) ∈ C)
    (hnot : Lit.pos (ajpuY v u huv.symm) ∉ C) :
    IsResolvent C (ajpuEquivNeg v u huv.symm)
      (insert (Lit.neg (ajpuY v u huv.symm)) (C.erase (Lit.pos (ajpuY u v huv)))) := by
  have hne_var : ajpuY u v huv ≠ ajpuY v u huv.symm := fun h =>
    huv (Prod.mk.inj (congrArg Subtype.val h)).2
  refine ⟨Lit.pos (ajpuY u v huv), hmem, ?_, ?_, ?_⟩
  · simp [ajpuEquivNeg, ajpuY]
  · have hEr : (ajpuEquivNeg v u huv.symm).erase (Lit.pos (ajpuY u v huv)).negate =
        {Lit.neg (ajpuY v u huv.symm)} := by
      change ({Lit.neg (ajpuY u v huv), Lit.neg (ajpuY v u huv.symm)} : Clause (AJPUVar n)).erase
        (Lit.neg (ajpuY u v huv)) = {Lit.neg (ajpuY v u huv.symm)}
      rw [Finset.erase_insert (by simp [hne_var])]
    rw [hEr, Finset.union_singleton]
  · apply (hNT.erase _).insert
    intro h
    rw [Lit.negate_neg] at h
    exact hnot (Finset.mem_of_mem_erase h)

/-- Flip a negative literal `¬y_{u,v}` to `+y_{v,u}` via equivalence axiom `P_{u,v}`. -/
lemma ajpu_flip_neg_resolvent {n : ℕ} {C : Clause (AJPUVar n)} {u v : Fin n} (huv : u ≠ v)
    (hNT : IsNonTaut C) (hmem : Lit.neg (ajpuY u v huv) ∈ C)
    (hnot : Lit.neg (ajpuY v u huv.symm) ∉ C) :
    IsResolvent C (ajpuEquivPos v u huv.symm)
      (insert (Lit.pos (ajpuY v u huv.symm)) (C.erase (Lit.neg (ajpuY u v huv)))) := by
  have hne_var : ajpuY u v huv ≠ ajpuY v u huv.symm := fun h =>
    huv (Prod.mk.inj (congrArg Subtype.val h)).2
  refine ⟨Lit.neg (ajpuY u v huv), hmem, ?_, ?_, ?_⟩
  · simp [ajpuEquivPos, ajpuY]
  · have hEr : (ajpuEquivPos v u huv.symm).erase (Lit.neg (ajpuY u v huv)).negate =
        {Lit.pos (ajpuY v u huv.symm)} := by
      change ({Lit.pos (ajpuY u v huv), Lit.pos (ajpuY v u huv.symm)} : Clause (AJPUVar n)).erase
        (Lit.pos (ajpuY u v huv)) = {Lit.pos (ajpuY v u huv.symm)}
      rw [Finset.erase_insert (by simp [hne_var])]
    rw [hEr, Finset.union_singleton]
  · apply (hNT.erase _).insert
    intro h
    rw [Lit.negate_pos] at h
    exact hnot (Finset.mem_of_mem_erase h)

/-- Helper: canonicalize a batch of non-canonical positive literals `{ +y_{j,k} | k ∈ S }`
    (where every `k ∈ S` satisfies `k < j`) inside `F ∪ raw(S)`, where `F` contains only
    canonical literals and avoids `+y_{k,j}` for every `k ∈ S`. Takes `S.card` steps. -/
lemma ajpu_canon_pos_batch {n : ℕ} (ρ : AJPUGuard n) (j : Fin n)
    (F : Clause (AJPUVar n)) (hFNT : IsNonTaut F)
    (hFcanon : ∀ l ∈ F, l.var.1.2 < l.var.1.1)
    (S : Finset (Fin n)) (hSlt : ∀ k ∈ S, k < j)
    (hFav : ∀ k (hk : k ∈ S), Lit.pos (ajpuY k j (ne_of_lt (hSlt k hk))) ∉ F)
    (d : SLinearDerivation (ajpuAxioms n ρ) true)
    (ht : d.target = F ∪ S.attach.image (fun k => Lit.pos (ajpuY j k.1 (ne_of_gt (hSlt k.1 k.2))))) :
    ∃ d' : SLinearDerivation (ajpuAxioms n ρ) true,
      d'.target =
        F ∪ S.attach.image (fun k => Lit.neg (ajpuY k.1 j (ne_of_lt (hSlt k.1 k.2)))) ∧
      d.clauses <+: d'.clauses ∧
      d'.inferences = d.inferences + S.card := by
  induction S using Finset.induction generalizing F d with
  | empty =>
    refine ⟨d, ?_, List.prefix_refl _, by simp⟩
    simpa using ht
  | insert k S hk ih =>
    have hkj : k < j := hSlt k (Finset.mem_insert_self k S)
    have hSlt' : ∀ r ∈ S, r < j := fun r hr => hSlt r (Finset.mem_insert_of_mem hr)
    have hFav' : ∀ r (hr : r ∈ S), Lit.pos (ajpuY r j (ne_of_lt (hSlt' r hr))) ∉ F :=
      fun r hr => hFav r (Finset.mem_insert_of_mem hr)
    let rawS : Clause (AJPUVar n) :=
      S.attach.image (fun r => Lit.pos (ajpuY j r.1 (ne_of_gt (hSlt' r.1 r.2))))
    let litRaw := Lit.pos (ajpuY j k (ne_of_gt hkj))
    let litCan := Lit.neg (ajpuY k j (ne_of_lt hkj))
    have ht_split : d.target = insert litRaw (F ∪ rawS) := by
      rw [ht]
      ext x
      simp only [rawS, litRaw, Finset.mem_union, Finset.mem_insert, Finset.mem_image,
                 Finset.mem_attach, true_and, Subtype.exists]
      constructor
      · rintro (hxF | ⟨r, rfl | hrS, rfl⟩)
        · exact Or.inr (Or.inl hxF)
        · exact Or.inl rfl
        · exact Or.inr (Or.inr ⟨r, hrS, rfl⟩)
      · rintro (rfl | hxF | ⟨r, hrS, rfl⟩)
        · exact Or.inr ⟨k, Or.inl rfl, rfl⟩
        · exact Or.inl hxF
        · exact Or.inr ⟨r, Or.inr hrS, rfl⟩
    have hraw_not_F : litRaw ∉ F := by
      intro hmem
      have := hFcanon _ hmem
      simp only [litRaw, Lit.var_pos, ajpuY] at this
      exact absurd hkj (not_lt_of_gt this)
    have hraw_not_rawS : litRaw ∉ rawS := by
      simp only [rawS, litRaw, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists,
                 Lit.pos.injEq, ajpuY, Subtype.mk.injEq, Prod.mk.injEq, not_exists]
      intro r hr hEq
      exact hk (hEq.1 ▸ hr)
    have hpos_not_target : Lit.pos (ajpuY k j (ne_of_lt hkj)) ∉ d.target := by
      rw [ht_split, Finset.mem_insert, Finset.mem_union, not_or, not_or]
      refine ⟨?_, hFav k (Finset.mem_insert_self k S), ?_⟩
      · intro h
        have hp := Prod.mk.inj (congrArg Subtype.val (Lit.pos.inj h))
        exact (ne_of_lt hkj) hp.1.symm
      · simp only [rawS, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists,
                   Lit.pos.injEq, ajpuY, Subtype.mk.injEq, Prod.mk.injEq, not_exists]
        intro r hr hEq
        exact (ne_of_lt (hSlt' r hr)) hEq.1
    have hNT_d : IsNonTaut d.target := by
      have hlast := d.all_nonTaut (d.clauses.length - 1) (by have := d.length_pos; omega)
      rwa [← List.getLast_eq_getElem d.nonempty] at hlast
    have hRes := ajpu_flip_pos_resolvent (ne_of_gt hkj) hNT_d
      (by rw [ht_split]; exact Finset.mem_insert_self _ _) hpos_not_target
    have hEr : insert litCan (d.target.erase litRaw) = insert litCan F ∪ rawS := by
      rw [ht_split, Finset.erase_insert (by simp [hraw_not_F, hraw_not_rawS]), Finset.insert_union]
    rw [hEr] at hRes
    let d1 := d.snocIn (ajpuEquivNeg k j (ne_of_lt hkj))
      (ajpuEquivNeg_mem ρ k j (ne_of_lt hkj)) (ajpuEquivNeg_nonTaut k j (ne_of_lt hkj))
      (insert litCan F ∪ rawS) hRes
    have hF1_NT : IsNonTaut (insert litCan F) := by
      apply hFNT.insert
      simpa [litCan] using hFav k (Finset.mem_insert_self k S)
    have hF1_canon : ∀ l ∈ insert litCan F, l.var.1.2 < l.var.1.1 := by
      intro l hl
      rcases Finset.mem_insert.mp hl with rfl | hlF
      · simpa [litCan, ajpuY] using hkj
      · exact hFcanon l hlF
    have hF1_av : ∀ r (hr : r ∈ S), Lit.pos (ajpuY r j (ne_of_lt (hSlt' r hr))) ∉ insert litCan F := by
      intro r hr
      simp only [Finset.mem_insert, not_or]
      exact ⟨by simp [litCan], hFav' r hr⟩
    rcases ih (insert litCan F) hF1_NT hF1_canon hSlt' hF1_av d1
      (SLinearDerivation.snocIn_target _ _ _ _ _ _) with ⟨d', ht', hpre, hinf⟩
    refine ⟨d', ?_, (d.snocIn_prefix _ _ _ _ _).trans hpre, ?_⟩
    · rw [ht']
      ext x
      simp only [litCan, Finset.mem_union, Finset.mem_insert, Finset.mem_image,
                 Finset.mem_attach, true_and, Subtype.exists]
      constructor
      · rintro ((rfl | hxF) | ⟨r, hrS, rfl⟩)
        · exact Or.inr ⟨k, Or.inl rfl, rfl⟩
        · exact Or.inl hxF
        · exact Or.inr ⟨r, Or.inr hrS, rfl⟩
      · rintro (hxF | ⟨r, rfl | hrS, rfl⟩)
        · exact Or.inl (Or.inr hxF)
        · exact Or.inl (Or.inl rfl)
        · exact Or.inr ⟨r, hrS, rfl⟩
    · rw [hinf, SLinearDerivation.snocIn_inferences, Finset.card_insert_of_notMem hk]
      omega

/-- Helper: initialize a strict s-linear derivation in `GT'_{n,ρ}` from `ajpuMax n i₀` to
    `canonClause (ordMax n n i₀)` in at most `n - 1` input steps. -/
lemma ajpu_init_max {n : ℕ} (ρ : AJPUGuard n) (i₀ : Fin n) :
    ∃ d : SLinearDerivation (ajpuAxioms n ρ) true,
      d.target = canonClause (ordMax n n i₀) ∧
      d.inferences ≤ n - 1 := by
  let d0 := SLinearDerivation.singleton (ajpuMax n i₀)
    (ajpuMax_mem n ρ i₀) (ajpuMax_nonTaut n i₀)
  let S_hi : Finset (Fin n) := (Finset.univ.erase i₀).filter (fun k => i₀ < k)
  let S_lo : Finset (Fin n) := (Finset.univ.erase i₀).filter (fun k => k < i₀)
  have hSlo_lt : ∀ k ∈ S_lo, k < i₀ := fun k hk => (Finset.mem_filter.mp hk).2
  have hShi_gt : ∀ k ∈ S_hi, i₀ < k := fun k hk => (Finset.mem_filter.mp hk).2
  let F : Clause (AJPUVar n) :=
    S_hi.attach.image (fun k => Lit.pos (ajpuY i₀ k.1 (ne_of_lt (hShi_gt k.1 k.2))))
  have hFNT : IsNonTaut F := by
    intro l hl hl'
    simp only [F, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists] at hl hl'
    rcases hl with ⟨_, _, rfl⟩
    rcases hl' with ⟨_, _, h⟩
    cases h
  have hFcanon : ∀ l ∈ F, l.var.1.2 < l.var.1.1 := by
    intro l hl
    simp only [F, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists] at hl
    rcases hl with ⟨k, hk, rfl⟩
    simpa [ajpuY] using hShi_gt k hk
  have hFav : ∀ k (hk : k ∈ S_lo), Lit.pos (ajpuY k i₀ (ne_of_lt (hSlo_lt k hk))) ∉ F := by
    intro k hk
    simp only [F, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists,
               Lit.pos.injEq, ajpuY, Subtype.mk.injEq, Prod.mk.injEq, not_exists]
    intro r hr hEq
    exact (ne_of_lt (hShi_gt r hr)) hEq.1.symm
  have ht0 : d0.target = F ∪ S_lo.attach.image
      (fun k => Lit.pos (ajpuY i₀ k.1 (ne_of_gt (hSlo_lt k.1 k.2)))) := by
    simp only [d0, SLinearDerivation.singleton_target, ajpuMax, F, S_hi, S_lo, ajpuY]
    ext l
    simp only [Finset.mem_union, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists,
               Finset.mem_erase, Finset.mem_univ, and_true, Finset.mem_filter]
    constructor
    · rintro ⟨k, hne, rfl⟩
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · exact Or.inr ⟨k, ⟨hne, hlt⟩, rfl⟩
      · exact Or.inl ⟨k, ⟨hne, hgt⟩, rfl⟩
    · rintro (⟨k, ⟨hne, _⟩, rfl⟩ | ⟨k, ⟨hne, _⟩, rfl⟩)
      · exact ⟨k, hne, rfl⟩
      · exact ⟨k, hne, rfl⟩
  rcases ajpu_canon_pos_batch ρ i₀ F hFNT hFcanon S_lo hSlo_lt hFav d0 ht0 with
    ⟨d', ht', _, hinf⟩
  refine ⟨d', ?_, ?_⟩
  · rw [ht', ordMax_top_eq]
    ext l
    simp only [canonClause, Finset.mem_union, Finset.mem_image, Finset.mem_attach, true_and,
               Subtype.exists, mem_starClause, Finset.mem_univ, F, S_hi, S_lo, Finset.mem_filter,
               Finset.mem_erase, and_true]
    constructor
    · rintro (⟨k, ⟨_, hgt⟩, rfl⟩ | ⟨k, ⟨_, hlt⟩, rfl⟩)
      · exact ⟨ordLit i₀ k (ne_of_lt hgt), ⟨k, ne_of_lt hgt, rfl⟩, canonLit_ordLit_of_lt hgt⟩
      · exact ⟨ordLit i₀ k (ne_of_gt hlt), ⟨k, ne_of_gt hlt, rfl⟩, canonLit_ordLit_of_gt hlt⟩
    · rintro ⟨_, ⟨k, hne, rfl⟩, rfl⟩
      rcases lt_or_gt_of_ne hne with hgt | hlt
      · exact Or.inl ⟨k, ⟨hne.symm, hgt⟩, (canonLit_ordLit_of_lt hgt).symm⟩
      · exact Or.inr ⟨k, ⟨hne.symm, hlt⟩, (canonLit_ordLit_of_gt hlt).symm⟩
  · rw [hinf, SLinearDerivation.singleton_inferences, zero_add]
    have hsub : S_lo ⊆ Finset.univ.erase i₀ := Finset.filter_subset _ _
    have hcard := Finset.card_le_card hsub
    rw [Finset.card_erase_of_mem (Finset.mem_univ i₀), Finset.card_univ, Fintype.card_fin] at hcard
    exact hcard

/-- Helper: simulate one `Ord_n` input step with maximality axiom `ordMax n n j` in `GT'_{n,ρ}`
    in at most `n + 1` input steps. -/
lemma ajpu_sim_max_step {n : ℕ} (ρ : AJPUGuard n) (j : Fin n)
    {C next : Clause (OrdVar n)} (hCNT : IsNonTaut C)
    (hRes : IsResolvent C (ordMax n n j) next)
    (d : SLinearDerivation (ajpuAxioms n ρ) true)
    (ht : d.target = canonClause C) :
    ∃ d' : SLinearDerivation (ajpuAxioms n ρ) true,
      d'.target = canonClause next ∧
      d.clauses <+: d'.clauses ∧
      d.clauses.length < d'.clauses.length ∧
      d'.inferences ≤ d.inferences + (n + 1) := by
  rcases hRes with ⟨l, hlC, hnlM, hnext_eq, hnext_NT⟩
  rw [ordMax_top_eq] at hnlM hnext_eq
  rcases mem_starClause.mp hnlM with ⟨p, _, hjp, hnl_eq⟩
  have hl_eq : l = ordLit p j hjp.symm := by
    have := congrArg Lit.negate hnl_eq; simpa using this
  subst hl_eq
  let C' : Clause (AJPUVar n) := canonClause (C.erase (ordLit p j hjp.symm))
  have hC'_canon : ∀ x ∈ C', x.var.1.2 < x.var.1.1 := by
    intro x hx; rcases Finset.mem_image.mp hx with ⟨a, _, rfl⟩; exact canonLit_var_lt a
  have hC'_NT : IsNonTaut C' := canonClause_nonTaut (hCNT.erase _)
  have hC'_eq : C' = (canonClause C).erase (canonLit (ordLit p j hjp.symm)) :=
    Finset.image_erase canonLit_injective C _
  have hC_split : canonClause C = insert (canonLit (ordLit p j hjp.symm)) C' := by
    rw [hC'_eq]
    exact (Finset.insert_erase (Finset.mem_image_of_mem canonLit hlC)).symm
  -- Step 1 (≤ 1 step): reach `d1` with target `insert (Lit.neg (ajpuY j p hjp)) C'`.
  have hStep1 : ∃ d1 : SLinearDerivation (ajpuAxioms n ρ) true,
      d1.target = insert (Lit.neg (ajpuY j p hjp)) C' ∧
      d.clauses <+: d1.clauses ∧
      d1.inferences ≤ d.inferences + 1 := by
    rcases lt_or_gt_of_ne hjp with hj_lt_p | hp_lt_j
    · refine ⟨d, ?_, List.prefix_refl _, by omega⟩
      rw [ht, hC_split, canonLit_ordLit_of_gt hj_lt_p]
    · have hcl : canonLit (ordLit p j hjp.symm) = Lit.pos (ajpuY p j hjp.symm) :=
        canonLit_ordLit_of_lt hp_lt_j
      have hNT_d : IsNonTaut d.target := by rw [ht]; exact canonClause_nonTaut hCNT
      have hmem : Lit.pos (ajpuY p j hjp.symm) ∈ d.target := by
        rw [ht, hC_split, hcl]; exact Finset.mem_insert_self _ _
      have hnot : Lit.pos (ajpuY j p hjp) ∉ d.target := by
        rw [ht]; exact noncanon_not_mem_canonClause (by simpa [ajpuY] using hp_lt_j)
      have hR1 := ajpu_flip_pos_resolvent hjp.symm hNT_d hmem hnot
      have hEr1 : d.target.erase (Lit.pos (ajpuY p j hjp.symm)) = C' := by
        rw [ht, ← hcl, ← hC'_eq]
      rw [hEr1] at hR1
      let d1 := d.snocIn (ajpuEquivNeg j p hjp) (ajpuEquivNeg_mem ρ j p hjp)
        (ajpuEquivNeg_nonTaut j p hjp) (insert (Lit.neg (ajpuY j p hjp)) C') hR1
      exact ⟨d1, SLinearDerivation.snocIn_target _ _ _ _ _ _, d.snocIn_prefix _ _ _ _ _,
        by simp [d1]⟩
  rcases hStep1 with ⟨d1, ht1, hpre01, hinf01⟩

  -- Step 2 (1 input step): resolve with `ajpuMax n j` on `Lit.neg (ajpuY j p hjp)`.
  let S_hi : Finset (Fin n) := ((Finset.univ.erase j).erase p).filter (fun k => j < k)
  let S_lo : Finset (Fin n) := ((Finset.univ.erase j).erase p).filter (fun k => k < j)
  have hShi_gt : ∀ k ∈ S_hi, j < k := fun k hk => (Finset.mem_filter.mp hk).2
  have hSlo_lt : ∀ k ∈ S_lo, k < j := fun k hk => (Finset.mem_filter.mp hk).2
  let M_hi : Clause (AJPUVar n) :=
    S_hi.attach.image (fun k => Lit.pos (ajpuY j k.1 (ne_of_lt (hShi_gt k.1 k.2))))
  let M_lo : Clause (AJPUVar n) :=
    S_lo.attach.image (fun k => Lit.pos (ajpuY j k.1 (ne_of_gt (hSlo_lt k.1 k.2))))
  have hM_er : (ajpuMax n j).erase (Lit.pos (ajpuY j p hjp)) = M_hi ∪ M_lo := by
    ext x
    simp only [ajpuMax, M_hi, M_lo, S_hi, S_lo, ajpuY, Finset.mem_erase, Finset.mem_union,
               Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists, Finset.mem_filter,
               Finset.mem_univ, and_true]
    constructor
    · rintro ⟨hne_lit, k, hkj, rfl⟩
      have hkp : k ≠ p := fun h => hne_lit (by subst h; rfl)
      rcases lt_or_gt_of_ne hkj with hlt | hgt
      · exact Or.inr ⟨k, ⟨⟨hkp, hkj⟩, hlt⟩, rfl⟩
      · exact Or.inl ⟨k, ⟨⟨hkp, hkj⟩, hgt⟩, rfl⟩
    · rintro (⟨k, ⟨⟨hkp, hkj⟩, _⟩, rfl⟩ | ⟨k, ⟨⟨hkp, hkj⟩, _⟩, rfl⟩)
      · exact ⟨fun h => hkp (Prod.mk.inj (congrArg Subtype.val (Lit.pos.inj h))).1, k, hkj, rfl⟩
      · exact ⟨fun h => hkp (Prod.mk.inj (congrArg Subtype.val (Lit.pos.inj h))).1, k, hkj, rfl⟩
  -- Non-clashing between `C'` and `M_hi`, `M_lo`:
  have hC'_no_neg_hi : ∀ k (hk : k ∈ S_hi), Lit.neg (ajpuY j k (ne_of_lt (hShi_gt k hk))) ∉ C' := by
    intro k hk hmem
    have hkj : k ≠ j := ne_of_gt (hShi_gt k hk)
    have hkp : k ≠ p := (Finset.mem_erase.mp (Finset.mem_filter.mp hk).1).1
    have heq : Lit.neg (ajpuY j k hkj.symm) = canonLit (ordLit k j hkj) :=
      (canonLit_ordLit_of_gt (hShi_gt k hk)).symm
    rw [heq] at hmem
    rcases Finset.mem_image.mp hmem with ⟨a, ha, haEq⟩
    have ha_eq : a = ordLit k j hkj := canonLit_injective haEq
    have h1 : ordLit k j hkj ∈ next := by
      rw [hnext_eq]; exact Finset.mem_union_left _ (ha_eq ▸ ha)
    have h2 : (ordLit k j hkj).negate ∈ next := by
      rw [ordLit_negate, hnext_eq]
      apply Finset.mem_union_right
      apply Finset.mem_erase.mpr
      refine ⟨?_, (ordLit_mem_starClause hkj.symm).mpr ⟨rfl, Finset.mem_univ k⟩⟩
      rw [hnl_eq]
      intro h; exact hkp ((ordLit_eq_iff hkj.symm hjp).mp h).2
    exact hnext_NT _ h1 h2
  have hC'_no_pos_lo : ∀ k (hk : k ∈ S_lo), Lit.pos (ajpuY k j (ne_of_lt (hSlo_lt k hk))) ∉ C' := by
    intro k hk hmem
    have hkj : k ≠ j := ne_of_lt (hSlo_lt k hk)
    have hkp : k ≠ p := (Finset.mem_erase.mp (Finset.mem_filter.mp hk).1).1
    have heq : Lit.pos (ajpuY k j hkj) = canonLit (ordLit k j hkj) :=
      (canonLit_ordLit_of_lt (hSlo_lt k hk)).symm
    rw [heq] at hmem
    rcases Finset.mem_image.mp hmem with ⟨a, ha, haEq⟩
    have ha_eq : a = ordLit k j hkj := canonLit_injective haEq
    have h1 : ordLit k j hkj ∈ next := by
      rw [hnext_eq]; exact Finset.mem_union_left _ (ha_eq ▸ ha)
    have h2 : (ordLit k j hkj).negate ∈ next := by
      rw [ordLit_negate, hnext_eq]
      apply Finset.mem_union_right
      apply Finset.mem_erase.mpr
      refine ⟨?_, (ordLit_mem_starClause hkj.symm).mpr ⟨rfl, Finset.mem_univ k⟩⟩
      rw [hnl_eq]
      intro h; exact hkp ((ordLit_eq_iff hkj.symm hjp).mp h).2
    exact hnext_NT _ h1 h2
  have hF2_NT : IsNonTaut (C' ∪ M_hi) := by
    apply IsNonTaut.union hC'_NT
    · intro l hl hl'
      simp only [M_hi, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists] at hl hl'
      rcases hl with ⟨_, _, rfl⟩; rcases hl' with ⟨_, _, h⟩; cases h
    · intro l hl hl'
      simp only [M_hi, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists] at hl'
      rcases hl' with ⟨k, hk, hEq⟩
      have hl_eq : l = Lit.neg (ajpuY j k (ne_of_lt (hShi_gt k hk))) := by
        have := congrArg Lit.negate hEq; simpa using this.symm
      exact hC'_no_neg_hi k hk (hl_eq ▸ hl)
  have hF2_canon : ∀ x ∈ C' ∪ M_hi, x.var.1.2 < x.var.1.1 := by
    intro x hx
    rcases Finset.mem_union.mp hx with hxC' | hxM
    · exact hC'_canon x hxC'
    · simp only [M_hi, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists] at hxM
      rcases hxM with ⟨k, hk, rfl⟩
      simpa [ajpuY] using hShi_gt k hk
  have hM2_NT : IsNonTaut (C' ∪ M_hi ∪ M_lo) := by
    apply IsNonTaut.union hF2_NT
    · intro l hl hl'
      simp only [M_lo, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists] at hl hl'
      rcases hl with ⟨_, _, rfl⟩; rcases hl' with ⟨_, _, h⟩; cases h
    · intro l hl hl'
      simp only [M_lo, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists] at hl'
      rcases hl' with ⟨k, hk, hEq⟩
      have hl_eq : l = Lit.neg (ajpuY j k (ne_of_gt (hSlo_lt k hk))) := by
        have := congrArg Lit.negate hEq; simpa using this.symm
      have hlt := hF2_canon l hl
      rw [hl_eq] at hlt
      simp only [Lit.var_neg, ajpuY] at hlt
      exact absurd (hSlo_lt k hk) (not_lt_of_gt hlt)
  have h_not_in_C' : Lit.neg (ajpuY j p hjp) ∉ C' := by
    rcases lt_or_gt_of_ne hjp with hj_lt_p | hp_lt_j
    · have : Lit.neg (ajpuY j p hjp) = canonLit (ordLit p j hjp.symm) :=
        (canonLit_ordLit_of_gt hj_lt_p).symm
      rw [this, hC'_eq]
      exact Finset.notMem_erase _ _
    · intro hmem
      have := hC'_canon _ hmem
      simp only [Lit.var_neg, ajpuY] at this
      exact absurd hp_lt_j (not_lt_of_gt this)
  have hRes2 : IsResolvent d1.target (ajpuMax n j) (C' ∪ M_hi ∪ M_lo) := by
    rw [ht1]
    refine ⟨Lit.neg (ajpuY j p hjp), Finset.mem_insert_self _ _, ?_, ?_, hM2_NT⟩
    · simp only [Lit.negate_neg, ajpuMax, ajpuY, Finset.mem_image, Finset.mem_attach, true_and,
                 Subtype.exists, Finset.mem_erase, Finset.mem_univ, and_true]
      exact ⟨p, hjp.symm, rfl⟩
    · rw [Finset.erase_insert h_not_in_C', Lit.negate_neg, hM_er, Finset.union_assoc]
  let d2 := d1.snocIn (ajpuMax n j) (ajpuMax_mem n ρ j) (ajpuMax_nonTaut n j)
    (C' ∪ M_hi ∪ M_lo) hRes2

  -- Step 3 (≤ `n - 1` steps): canonicalize `M_lo` using `ajpu_canon_pos_batch`.
  have hF2_av : ∀ k (hk : k ∈ S_lo), Lit.pos (ajpuY k j (ne_of_lt (hSlo_lt k hk))) ∉ C' ∪ M_hi := by
    intro k hk
    rw [Finset.mem_union, not_or]
    refine ⟨hC'_no_pos_lo k hk, ?_⟩
    simp only [M_hi, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists,
               Lit.pos.injEq, ajpuY, Subtype.mk.injEq, Prod.mk.injEq, not_exists]
    intro r hr hEq
    exact (ne_of_lt (hShi_gt r hr)) hEq.1.symm
  rcases ajpu_canon_pos_batch ρ j (C' ∪ M_hi) hF2_NT hF2_canon S_lo hSlo_lt hF2_av d2
    (SLinearDerivation.snocIn_target _ _ _ _ _ _) with ⟨d3, ht3, hpre23, hinf23⟩
  have hpre03 : d.clauses <+: d3.clauses :=
    hpre01.trans ((d1.snocIn_prefix _ _ _ _ _).trans hpre23)
  have hSlo_card : S_lo.card ≤ n - 1 := by
    have hsub : S_lo ⊆ Finset.univ.erase j :=
      (Finset.filter_subset _ _).trans (Finset.erase_subset p _)
    have hc := Finset.card_le_card hsub
    rw [Finset.card_erase_of_mem (Finset.mem_univ j), Finset.card_univ, Fintype.card_fin] at hc
    exact hc
  refine ⟨d3, ?_, hpre03, ?_, ?_⟩
  · rw [ht3, hnext_eq, canonClause, Finset.image_union]
    ext x
    simp only [C', M_hi, S_hi, S_lo, canonClause, Finset.mem_union, Finset.mem_image,
               Finset.mem_attach, true_and, Subtype.exists, Finset.mem_erase, mem_starClause,
               Finset.mem_univ, Finset.mem_filter, and_true]
    constructor
    · rintro ((⟨a, ha, rfl⟩ | ⟨k, ⟨⟨hkp, hkj⟩, hgt⟩, rfl⟩) | ⟨k, ⟨⟨hkp, hkj⟩, hlt⟩, rfl⟩)
      · exact Or.inl ⟨a, ha, rfl⟩
      · refine Or.inr ⟨ordLit j k hkj.symm, ⟨?_, ⟨k, hkj.symm, rfl⟩⟩, canonLit_ordLit_of_lt hgt⟩
        rw [hnl_eq]; intro h; exact hkp ((ordLit_eq_iff hkj.symm hjp).mp h).2
      · refine Or.inr ⟨ordLit j k hkj.symm, ⟨?_, ⟨k, hkj.symm, rfl⟩⟩, canonLit_ordLit_of_gt hlt⟩
        rw [hnl_eq]; intro h; exact hkp ((ordLit_eq_iff hkj.symm hjp).mp h).2
    · rintro (⟨a, ha, rfl⟩ | ⟨_, ⟨hne, ⟨k, hjk, rfl⟩⟩, rfl⟩)
      · exact Or.inl (Or.inl ⟨a, ha, rfl⟩)
      · have hkp : k ≠ p := by
          intro h; subst h; exact hne hnl_eq.symm
        rcases lt_or_gt_of_ne hjk with hgt | hlt
        · exact Or.inl (Or.inr ⟨k, ⟨⟨hkp, hjk.symm⟩, hgt⟩, (canonLit_ordLit_of_lt hgt).symm⟩)
        · exact Or.inr ⟨k, ⟨⟨hkp, hjk.symm⟩, hlt⟩, (canonLit_ordLit_of_gt hlt).symm⟩
  · have hlen0 := d.length_eq_inferences_add_one
    have hlen1 := d1.length_eq_inferences_add_one
    have hlen2 := d2.length_eq_inferences_add_one
    have hlen3 := d3.length_eq_inferences_add_one
    have hle01 : d.clauses.length ≤ d1.clauses.length := hpre01.length_le
    simp only [d2, SLinearDerivation.snocIn_inferences] at hlen2 hinf23
    omega
  · rw [hinf23]
    simp only [d2, SLinearDerivation.snocIn_inferences]
    omega

/-- Helper: simulate one `Ord_n` transitivity step `C, T_{a,b,c} ⊢ next` in `GT'_{n,ρ}`
    (WLOG pivot `ordLit a b hab`) in at most `6` input/backarc steps. -/
lemma ajpu_sim_trans_pivot {n : ℕ} (ρ : AJPUGuard n)
    {a b c : Fin n} (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a)
    {C next : Clause (OrdVar n)} (hCNT : IsNonTaut C)
    (hlC : ordLit a b hab ∈ C)
    (hnext_eq : next = (C.erase (ordLit a b hab)) ∪ {ordLit c b hbc.symm, ordLit a c hca.symm})
    (hnext_NT : IsNonTaut next)
    (d : SLinearDerivation (ajpuAxioms n ρ) true)
    (ht : d.target = canonClause C) :
    ∃ d' : SLinearDerivation (ajpuAxioms n ρ) true,
      d'.target = canonClause next ∧
      d.clauses <+: d'.clauses ∧
      d.clauses.length < d'.clauses.length ∧
      d'.inferences ≤ d.inferences + 6 := by
  let C' : Clause (AJPUVar n) := canonClause (C.erase (ordLit a b hab))
  have hC'_canon : ∀ x ∈ C', x.var.1.2 < x.var.1.1 := by
    intro x hx; rcases Finset.mem_image.mp hx with ⟨z, _, rfl⟩; exact canonLit_var_lt z
  have hC'_NT : IsNonTaut C' := canonClause_nonTaut (hCNT.erase _)
  have hC'_eq : C' = (canonClause C).erase (canonLit (ordLit a b hab)) :=
    Finset.image_erase canonLit_injective C _
  have hC_split : canonClause C = insert (canonLit (ordLit a b hab)) C' := by
    rw [hC'_eq]
    exact (Finset.insert_erase (Finset.mem_image_of_mem canonLit hlC)).symm
  -- `C'` contains NO literal on unordered pair `{a, b}` (since `ordLit a b ∈ C` and `IsNonTaut C`)!
  have hC'_no_ab : ∀ x ∈ C', x.var ≠ ajpuY a b hab ∧ x.var ≠ ajpuY b a hab.symm := by
    intro x hx
    rcases Finset.mem_image.mp hx with ⟨z, hz, rfl⟩
    have hz_ne : z ≠ ordLit a b hab := (Finset.mem_erase.mp hz).1
    have hz_ne_neg : z ≠ ordLit b a hab.symm := by
      intro h; exact hCNT (ordLit a b hab) hlC (by rw [ordLit_negate, ← h]; exact Finset.mem_of_mem_erase hz)
    rcases lit_eq_ordLit z with ⟨u, v, huv, rfl⟩
    constructor
    · intro hvar
      rcases lt_or_gt_of_ne huv with hlt | hgt
      · rw [canonLit_ordLit_of_lt hlt, Lit.var_pos] at hvar
        have hp := Prod.mk.inj (congrArg Subtype.val hvar)
        exact hz_ne ((ordLit_eq_iff huv hab).mpr ⟨hp.2, hp.1⟩)
      · rw [canonLit_ordLit_of_gt hgt, Lit.var_neg] at hvar
        have hp := Prod.mk.inj (congrArg Subtype.val hvar)
        exact hz_ne_neg ((ordLit_eq_iff huv hab.symm).mpr ⟨hp.1, hp.2⟩)
    · intro hvar
      rcases lt_or_gt_of_ne huv with hlt | hgt
      · rw [canonLit_ordLit_of_lt hlt, Lit.var_pos] at hvar
        have hp := Prod.mk.inj (congrArg Subtype.val hvar)
        exact hz_ne_neg ((ordLit_eq_iff huv hab.symm).mpr ⟨hp.2, hp.1⟩)
      · rw [canonLit_ordLit_of_gt hgt, Lit.var_neg] at hvar
        have hp := Prod.mk.inj (congrArg Subtype.val hvar)
        exact hz_ne ((ordLit_eq_iff huv hab).mpr ⟨hp.1, hp.2⟩)
  -- `C'` does not contain the negation of `canonLit (ordLit c b)` or `canonLit (ordLit a c)`!
  have hC'_no_bc_clash : (canonLit (ordLit c b hbc.symm)).negate ∉ C' := by
    rw [← canonLit_negate, ordLit_negate]
    intro hmem
    rcases Finset.mem_image.mp hmem with ⟨z, hz, hzEq⟩
    have hz_eq := canonLit_injective hzEq
    have h1 : ordLit b c hbc ∈ next := by rw [hnext_eq]; exact Finset.mem_union_left _ (hz_eq ▸ hz)
    have h2 : (ordLit b c hbc).negate ∈ next := by rw [ordLit_negate, hnext_eq]; simp
    exact hnext_NT _ h1 h2
  have hC'_no_ca_clash : (canonLit (ordLit a c hca.symm)).negate ∉ C' := by
    rw [← canonLit_negate, ordLit_negate]
    intro hmem
    rcases Finset.mem_image.mp hmem with ⟨z, hz, hzEq⟩
    have hz_eq := canonLit_injective hzEq
    have h1 : ordLit c a hca ∈ next := by rw [hnext_eq]; exact Finset.mem_union_left _ (hz_eq ▸ hz)
    have h2 : (ordLit c a hca).negate ∈ next := by rw [ordLit_negate, hnext_eq]; simp
    exact hnext_NT _ h1 h2

  -- Step 4a (≤ 1 step): reach `C₀ = insert (Lit.pos (ajpuY a b hab)) C'`.
  let piv := Lit.pos (ajpuY a b hab)
  have hStep4a : ∃ d0 : SLinearDerivation (ajpuAxioms n ρ) true,
      d0.target = insert piv C' ∧
      d.clauses <+: d0.clauses ∧
      d0.inferences ≤ d.inferences + 1 := by
    rcases lt_or_gt_of_ne hab with ha_lt_b | hb_lt_a
    · refine ⟨d, ?_, List.prefix_refl _, by omega⟩
      rw [ht, hC_split, canonLit_ordLit_of_lt ha_lt_b]
    · have hcl : canonLit (ordLit a b hab) = Lit.neg (ajpuY b a hab.symm) :=
        canonLit_ordLit_of_gt hb_lt_a
      have hNT_d : IsNonTaut d.target := by rw [ht]; exact canonClause_nonTaut hCNT
      have hmem : Lit.neg (ajpuY b a hab.symm) ∈ d.target := by
        rw [ht, hC_split, hcl]; exact Finset.mem_insert_self _ _
      have hnot : Lit.neg (ajpuY a b hab) ∉ d.target := by
        rw [ht]; exact noncanon_not_mem_canonClause (by simpa [ajpuY] using hb_lt_a)
      have hR := ajpu_flip_neg_resolvent hab.symm hNT_d hmem hnot
      have hEr : d.target.erase (Lit.neg (ajpuY b a hab.symm)) = C' := by
        rw [ht, ← hcl, ← hC'_eq]
      rw [hEr] at hR
      let d0 := d.snocIn (ajpuEquivPos a b hab) (ajpuEquivPos_mem ρ a b hab)
        (ajpuEquivPos_nonTaut a b hab) (insert piv C') hR
      exact ⟨d0, SLinearDerivation.snocIn_target _ _ _ _ _ _, d.snocIn_prefix _ _ _ _ _,
        by simp [d0]⟩
  rcases hStep4a with ⟨d0, ht0, hpre_d0, hinf_d0⟩

  -- Define `T_raw`, `R`, and prove `IsNonTaut (C' ∪ R)` once and for all!
  let T_raw : Clause (AJPUVar n) := ajpuTransRaw c b a hbc.symm hab.symm hca.symm
  let litBC := Lit.neg (ajpuY b c hbc)
  let litCA := Lit.neg (ajpuY c a hca)
  let R : Clause (AJPUVar n) := {litBC, litCA}
  have hT_eq : T_raw = insert piv.negate R := by
    have h1 : T_raw = {litBC, piv.negate, litCA} := rfl
    rw [h1, Finset.insert_comm litBC piv.negate {litCA}]
  have hpiv_not_C' : piv ∉ C' := fun h => (hC'_no_ab piv h).1 rfl
  have hpivn_not_C' : piv.negate ∉ C' := fun h => (hC'_no_ab piv.negate h).1 rfl
  have hpiv_not_R : piv ∉ R := by simp [R, litBC, litCA, piv]
  have hpivn_not_R : piv.negate ∉ R := by
    simp only [R, litBC, litCA, piv, Lit.negate_pos, Finset.mem_insert, Finset.mem_singleton,
               Lit.neg.injEq, ajpuY, Subtype.mk.injEq, Prod.mk.injEq, not_or]
    exact ⟨fun h => hab h.2, fun h => hab h.1.symm⟩
  have hC'R_NT : IsNonTaut (C' ∪ R) := by
    apply IsNonTaut.union hC'_NT
    · intro l hl hl'
      simp only [R, litBC, litCA, Finset.mem_insert, Finset.mem_singleton] at hl hl'
      rcases hl with rfl | rfl <;> rcases hl' with h | h <;> cases h
    · intro l hl hl'
      simp only [R, litBC, litCA, Finset.mem_insert, Finset.mem_singleton] at hl'
      rcases hl' with hEq | hEq
      · have hl_eq : l = Lit.pos (ajpuY b c hbc) := by
          have := congrArg Lit.negate hEq; simpa using this
        rcases lt_or_gt_of_ne hbc with hb_lt_c | hc_lt_b
        · have hcl : Lit.pos (ajpuY b c hbc) = (canonLit (ordLit c b hbc.symm)).negate := by
            rw [canonLit_ordLit_of_gt hb_lt_c]; rfl
          exact hC'_no_bc_clash (hcl ▸ hl_eq ▸ hl)
        · have hlt := hC'_canon l hl
          rw [hl_eq] at hlt; simp only [Lit.var_pos, ajpuY] at hlt
          exact absurd hc_lt_b (not_lt_of_gt hlt)
      · have hl_eq : l = Lit.pos (ajpuY c a hca) := by
          have := congrArg Lit.negate hEq; simpa using this
        rcases lt_or_gt_of_ne hca with hc_lt_a | ha_lt_c
        · have hcl : Lit.pos (ajpuY c a hca) = (canonLit (ordLit a c hca.symm)).negate := by
            rw [canonLit_ordLit_of_gt hc_lt_a]; rfl
          exact hC'_no_ca_clash (hcl ▸ hl_eq ▸ hl)
        · have hlt := hC'_canon l hl
          rw [hl_eq] at hlt; simp only [Lit.var_pos, ajpuY] at hlt
          exact absurd ha_lt_c (not_lt_of_gt hlt)
  have hC0_NT : IsNonTaut (insert piv C') := hC'_NT.insert hpivn_not_C'

  -- Step 4b (1 to 3 steps): eliminate the guard `g := ρ.val c b a` to reach `C' ∪ R`!
  let gv : AJPUVar n := ρ.val c b a hbc.symm hab.symm hca.symm
  have hStep4b : ∃ d1 : SLinearDerivation (ajpuAxioms n ρ) true,
      d1.target = C' ∪ R ∧
      d0.clauses <+: d1.clauses ∧
      d0.clauses.length < d1.clauses.length ∧
      d1.inferences ≤ d0.inferences + 3 := by
    -- Case 1: `Lit.neg gv ∈ T_raw` -> `T_raw = insert (Lit.neg gv) T_raw ∈ ajpuAxioms n ρ`!
    by_cases hgn_in_T : Lit.neg gv ∈ T_raw
    · have hT_mem : T_raw ∈ ajpuAxioms n ρ := by
        have hm := ajpuTrans_neg_mem ρ c b a hbc.symm hab.symm hca.symm
        rwa [Finset.insert_eq_of_mem hgn_in_T] at hm
      have hRes : IsResolvent d0.target T_raw (C' ∪ R) := by
        rw [ht0, hT_eq]
        refine ⟨piv, Finset.mem_insert_self _ _, Finset.mem_insert_self _ _, ?_, hC'R_NT⟩
        rw [Finset.erase_insert hpiv_not_C', Finset.erase_insert hpivn_not_R]
      let d1 := d0.snocIn T_raw hT_mem (ajpuTransRaw_nonTaut _ _ _ _ _ _) (C' ∪ R) hRes
      exact ⟨d1, SLinearDerivation.snocIn_target _ _ _ _ _ _, d0.snocIn_prefix _ _ _ _ _,
        by simp [d1], by simp [d1]⟩
    -- From here on, BOTH `insert (Lit.pos gv) T_raw` and `insert (Lit.neg gv) T_raw` are axioms!
    have hTpos_mem := ajpuTrans_pos_mem ρ c b a hbc.symm hab.symm hca.symm hgn_in_T
    have hTneg_mem := ajpuTrans_neg_mem ρ c b a hbc.symm hab.symm hca.symm
    have hTpos_NT : IsNonTaut (insert (Lit.pos gv) T_raw) := hTpos_mem.1
    have hTneg_NT : IsNonTaut (insert (Lit.neg gv) T_raw) := hTneg_mem.1
    have hgv_ne_ab : gv ≠ ajpuY a b hab := fun h =>
      hgn_in_T (by rw [hT_eq, h]; exact Finset.mem_insert_self _ _)
    have hpos_ne_pivn : Lit.pos gv ≠ piv.negate := by simp [piv]
    have hneg_ne_pivn : Lit.neg gv ≠ piv.negate := by
      simp only [piv, Lit.negate_pos, ne_eq, Lit.neg.injEq]; exact hgv_ne_ab
    have hgn_not_R : Lit.neg gv ∉ R := fun h => hgn_in_T (by rw [hT_eq]; exact Finset.mem_insert_of_mem h)
    have hgp_not_R : Lit.pos gv ∉ R := by simp [R, litBC, litCA]
    -- Helper: 3-step Figure-2 gadget when neither `Lit.pos gv` nor `Lit.neg gv` is in `C'`.
    have fig2_gadget : Lit.pos gv ∉ C' → Lit.neg gv ∉ C' →
        ∃ d1 : SLinearDerivation (ajpuAxioms n ρ) true,
          d1.target = C' ∪ R ∧ d0.clauses <+: d1.clauses ∧
          d0.clauses.length < d1.clauses.length ∧ d1.inferences ≤ d0.inferences + 3 := by
      intro hgpC' hgnC'
      have hgp_not_C'R : Lit.pos gv ∉ C' ∪ R := by simp [hgpC', hgp_not_R]
      have hgn_not_C'R : Lit.neg gv ∉ C' ∪ R := by simp [hgnC', hgn_not_R]
      have hRes1 : IsResolvent d0.target (insert (Lit.pos gv) T_raw) (insert (Lit.pos gv) (C' ∪ R)) := by
        rw [ht0, hT_eq]
        refine ⟨piv, Finset.mem_insert_self _ _, Finset.mem_insert_of_mem (Finset.mem_insert_self _ _),
          ?_, hC'R_NT.insert hgn_not_C'R⟩
        rw [Finset.erase_insert hpiv_not_C', Finset.erase_insert_of_ne hpos_ne_pivn,
            Finset.erase_insert hpivn_not_R, Finset.union_comm C' (insert (Lit.pos gv) R),
            Finset.insert_union, Finset.union_comm R C']
      let da := d0.snocIn (insert (Lit.pos gv) T_raw) hTpos_mem hTpos_NT
        (insert (Lit.pos gv) (C' ∪ R)) hRes1
      have hRes2 : IsResolvent da.target (insert (Lit.neg gv) T_raw) (insert piv.negate (C' ∪ R)) := by
        rw [SLinearDerivation.snocIn_target]
        refine ⟨Lit.pos gv, Finset.mem_insert_self _ _, Finset.mem_insert_self _ _, ?_,
          hC'R_NT.insert (by simpa using (show piv ∉ C' ∪ R by simp [hpiv_not_C', hpiv_not_R]))⟩
        rw [Lit.negate_pos gv, Finset.erase_insert hgp_not_C'R, Finset.erase_insert hgn_in_T, hT_eq,
            Finset.union_comm (C' ∪ R) (insert piv.negate R), Finset.insert_union,
            Finset.union_comm R (C' ∪ R)]
        ext x
        simp only [Finset.mem_insert, Finset.mem_union]
        constructor
        · rintro (rfl | hx)
          · exact Or.inl rfl
          · exact Or.inr (Or.inl hx)
        · rintro (rfl | (hx | hxR))
          · exact Or.inl rfl
          · exact Or.inr hx
          · exact Or.inr (Or.inr hxR)
      let db := da.snocIn (insert (Lit.neg gv) T_raw) hTneg_mem hTneg_NT
        (insert piv.negate (C' ∪ R)) hRes2
      have hpivn_not_C'R : piv.negate ∉ C' ∪ R := by simp [hpivn_not_C', hpivn_not_R]
      have hRes3 : IsResolvent db.target d0.target (C' ∪ R) := by
        rw [SLinearDerivation.snocIn_target, ht0]
        refine ⟨piv.negate, Finset.mem_insert_self _ _, by simp, ?_, hC'R_NT⟩
        rw [Finset.erase_insert hpivn_not_C'R, Lit.negate_negate, Finset.erase_insert hpiv_not_C']
        exact (Finset.union_eq_left.mpr Finset.subset_union_left).symm
      have hSub3 : C' ∪ R ⊂ db.target := by
        rw [SLinearDerivation.snocIn_target]
        exact Finset.ssubset_insert hpivn_not_C'R
      have hpre0b : d0.clauses <+: db.clauses :=
        (d0.snocIn_prefix _ _ _ _ _).trans (da.snocIn_prefix _ _ _ _ _)
      have hHist : db.HasStrictHistory d0.target :=
        d0.hasClause_target.toStrictHistory_of_lt hpre0b (by simp [db, da])
      let dc := db.snocBack d0.target hHist (C' ∪ R) hRes3 hSub3
      exact ⟨dc, SLinearDerivation.snocBack_target _ _ _ _ _ _,
        hpre0b.trans (db.snocBack_prefix _ _ _ _ _), by simp [dc, db, da],
        by simp [dc, db, da]⟩
    -- Case 2: `gv = ajpuY b a hab.symm` (reverse of pivot!) -> 3 steps via `ajpuEquivNeg a b`
    by_cases hgv_rev : gv = ajpuY b a hab.symm
    · have hgpC' : Lit.pos gv ∉ C' := fun h => (hC'_no_ab _ h).2 hgv_rev
      have hgnC' : Lit.neg gv ∉ C' := fun h => (hC'_no_ab _ h).2 hgv_rev
      have hgp_not_C'R : Lit.pos gv ∉ C' ∪ R := by simp [hgpC', hgp_not_R]
      have hgn_not_C'R : Lit.neg gv ∉ C' ∪ R := by simp [hgnC', hgn_not_R]
      have hRes1 : IsResolvent d0.target (insert (Lit.pos gv) T_raw) (insert (Lit.pos gv) (C' ∪ R)) := by
        rw [ht0, hT_eq]
        refine ⟨piv, Finset.mem_insert_self _ _, Finset.mem_insert_of_mem (Finset.mem_insert_self _ _),
          ?_, hC'R_NT.insert hgn_not_C'R⟩
        rw [Finset.erase_insert hpiv_not_C', Finset.erase_insert_of_ne hpos_ne_pivn,
            Finset.erase_insert hpivn_not_R, Finset.union_comm C' (insert (Lit.pos gv) R),
            Finset.insert_union, Finset.union_comm R C']
      let da := d0.snocIn (insert (Lit.pos gv) T_raw) hTpos_mem hTpos_NT
        (insert (Lit.pos gv) (C' ∪ R)) hRes1
      have hRes2 : IsResolvent da.target (ajpuEquivNeg a b hab) (insert piv.negate (C' ∪ R)) := by
        rw [SLinearDerivation.snocIn_target]
        have hNT_da : IsNonTaut (insert (Lit.pos gv) (C' ∪ R)) := hC'R_NT.insert hgn_not_C'R
        have hne_ab_ba : ajpuY a b hab ≠ ajpuY b a hab.symm := fun h =>
          hab (Prod.mk.inj (congrArg Subtype.val h)).2
        have hflip := ajpu_flip_pos_resolvent hab.symm hNT_da
          (by rw [← hgv_rev]; exact Finset.mem_insert_self _ _)
          (by simp [hpiv_not_C', hpiv_not_R, hgv_rev, piv, hne_ab_ba])
        rw [← hgv_rev, Finset.erase_insert hgp_not_C'R] at hflip
        exact hflip
      let db := da.snocIn (ajpuEquivNeg a b hab) (ajpuEquivNeg_mem ρ a b hab)
        (ajpuEquivNeg_nonTaut a b hab) (insert piv.negate (C' ∪ R)) hRes2
      have hpivn_not_C'R : piv.negate ∉ C' ∪ R := by simp [hpivn_not_C', hpivn_not_R]
      have hRes3 : IsResolvent db.target d0.target (C' ∪ R) := by
        rw [SLinearDerivation.snocIn_target, ht0]
        refine ⟨piv.negate, Finset.mem_insert_self _ _, by simp, ?_, hC'R_NT⟩
        rw [Finset.erase_insert hpivn_not_C'R, Lit.negate_negate, Finset.erase_insert hpiv_not_C']
        exact (Finset.union_eq_left.mpr Finset.subset_union_left).symm
      have hSub3 : C' ∪ R ⊂ db.target := by
        rw [SLinearDerivation.snocIn_target]
        exact Finset.ssubset_insert hpivn_not_C'R
      have hpre0b : d0.clauses <+: db.clauses :=
        (d0.snocIn_prefix _ _ _ _ _).trans (da.snocIn_prefix _ _ _ _ _)
      have hHist : db.HasStrictHistory d0.target :=
        d0.hasClause_target.toStrictHistory_of_lt hpre0b (by simp [db, da])
      let dc := db.snocBack d0.target hHist (C' ∪ R) hRes3 hSub3
      exact ⟨dc, SLinearDerivation.snocBack_target _ _ _ _ _ _,
        hpre0b.trans (db.snocBack_prefix _ _ _ _ _), by simp [dc, db, da],
        by simp [dc, db, da]⟩
    -- Case 3: `Lit.pos gv ∈ C'` -> 1 input step with `T_raw ∪ {+gv}`
    · by_cases hgpC' : Lit.pos gv ∈ C'
      · have hRes : IsResolvent d0.target (insert (Lit.pos gv) T_raw) (C' ∪ R) := by
          rw [ht0, hT_eq]
          refine ⟨piv, Finset.mem_insert_self _ _,
            Finset.mem_insert_of_mem (Finset.mem_insert_self _ _), ?_, hC'R_NT⟩
          rw [Finset.erase_insert hpiv_not_C', Finset.erase_insert_of_ne hpos_ne_pivn,
              Finset.erase_insert hpivn_not_R, Finset.union_comm C' (insert (Lit.pos gv) R),
              Finset.insert_union, Finset.union_comm R C']
          exact (Finset.insert_eq_of_mem (Finset.mem_union_left R hgpC')).symm
        let d1 := d0.snocIn (insert (Lit.pos gv) T_raw) hTpos_mem hTpos_NT (C' ∪ R) hRes
        exact ⟨d1, SLinearDerivation.snocIn_target _ _ _ _ _ _, d0.snocIn_prefix _ _ _ _ _,
          by simp [d1], by simp [d1]⟩
      -- Case 4: `Lit.neg gv ∈ C'` -> 1 input step with `T_raw ∪ {-gv}`
      · by_cases hgnC' : Lit.neg gv ∈ C'
        · have hRes : IsResolvent d0.target (insert (Lit.neg gv) T_raw) (C' ∪ R) := by
            rw [ht0, hT_eq]
            refine ⟨piv, Finset.mem_insert_self _ _,
              Finset.mem_insert_of_mem (Finset.mem_insert_self _ _), ?_, hC'R_NT⟩
            rw [Finset.erase_insert hpiv_not_C', Finset.erase_insert_of_ne hneg_ne_pivn,
                Finset.erase_insert hpivn_not_R, Finset.union_comm C' (insert (Lit.neg gv) R),
                Finset.insert_union, Finset.union_comm R C']
            exact (Finset.insert_eq_of_mem (Finset.mem_union_left R hgnC')).symm
          let d1 := d0.snocIn (insert (Lit.neg gv) T_raw) hTneg_mem hTneg_NT (C' ∪ R) hRes
          exact ⟨d1, SLinearDerivation.snocIn_target _ _ _ _ _ _, d0.snocIn_prefix _ _ _ _ _,
            by simp [d1], by simp [d1]⟩
        -- Case 5: neither `Lit.pos gv` nor `Lit.neg gv` is in `C'`!
        · exact fig2_gadget hgpC' hgnC'
  rcases hStep4b with ⟨d1, ht1, hpre_01, hlt_01, hinf_01⟩

  -- Step 4c (≤ 2 steps): canonicalize `R = {Lit.neg (ajpuY b c), Lit.neg (ajpuY c a)}`!
  let canBC := canonLit (ordLit c b hbc.symm)
  let canCA := canonLit (ordLit a c hca.symm)
  have hStep4c1 : ∃ d2 : SLinearDerivation (ajpuAxioms n ρ) true,
      d2.target = insert canBC (C' ∪ {litCA}) ∧
      d1.clauses <+: d2.clauses ∧
      d2.inferences ≤ d1.inferences + 1 := by
    rcases lt_or_gt_of_ne hbc with hb_lt_c | hc_lt_b
    · refine ⟨d1, ?_, List.prefix_refl _, by omega⟩
      rw [ht1]
      have hEq : canBC = litBC := canonLit_ordLit_of_gt hb_lt_c
      rw [hEq]
      ext x
      simp only [R, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro (hxC' | rfl | rfl)
        · exact Or.inr (Or.inl hxC')
        · exact Or.inl rfl
        · exact Or.inr (Or.inr rfl)
      · rintro (rfl | hxC' | rfl)
        · exact Or.inr (Or.inl rfl)
        · exact Or.inl hxC'
        · exact Or.inr (Or.inr rfl)
    · have hcanBC : canBC = Lit.pos (ajpuY c b hbc.symm) := canonLit_ordLit_of_lt hc_lt_b
      have hBC_not_C' : litBC ∉ C' := by
        intro hmem; have := hC'_canon _ hmem; simp only [litBC, Lit.var_neg, ajpuY] at this
        exact absurd hc_lt_b (not_lt_of_gt this)
      have hBC_ne_CA : litBC ≠ litCA := by
        simp only [litBC, litCA, ne_eq, Lit.neg.injEq, ajpuY, Subtype.mk.injEq, Prod.mk.injEq]
        intro h; exact hca h.1
      have hnot_neg_cb : Lit.neg (ajpuY c b hbc.symm) ∉ C' ∪ R := by
        rw [Finset.mem_union, not_or]
        refine ⟨?_, ?_⟩
        · have : Lit.neg (ajpuY c b hbc.symm) = canBC.negate := by rw [hcanBC]; rfl
          rw [this]; exact hC'_no_bc_clash
        · simp only [R, litBC, litCA, Finset.mem_insert, Finset.mem_singleton, Lit.neg.injEq,
                     ajpuY, Subtype.mk.injEq, Prod.mk.injEq, not_or]
          exact ⟨fun h => hbc h.1, fun h => hab h.1.symm⟩
      have hRes := ajpu_flip_neg_resolvent hbc hC'R_NT (by simp [R, litBC]) hnot_neg_cb
      rw [← ht1] at hRes
      have hEr : insert (Lit.pos (ajpuY c b hbc.symm)) (d1.target.erase litBC) =
          insert canBC (C' ∪ {litCA}) := by
        rw [ht1, ← hcanBC]
        ext x
        simp only [R, Finset.mem_insert, Finset.mem_erase, Finset.mem_union, Finset.mem_singleton]
        constructor
        · rintro (rfl | ⟨hne, hxC' | rfl | rfl⟩)
          · exact Or.inl rfl
          · exact Or.inr (Or.inl hxC')
          · exact absurd rfl hne
          · exact Or.inr (Or.inr rfl)
        · rintro (rfl | hxC' | rfl)
          · exact Or.inl rfl
          · exact Or.inr ⟨fun h => hBC_not_C' (h ▸ hxC'), Or.inl hxC'⟩
          · exact Or.inr ⟨hBC_ne_CA.symm, Or.inr (Or.inr rfl)⟩
      rw [hEr] at hRes
      let d2 := d1.snocIn (ajpuEquivPos c b hbc.symm) (ajpuEquivPos_mem ρ c b hbc.symm)
        (ajpuEquivPos_nonTaut c b hbc.symm) (insert canBC (C' ∪ {litCA})) hRes
      exact ⟨d2, SLinearDerivation.snocIn_target _ _ _ _ _ _, d1.snocIn_prefix _ _ _ _ _,
        by simp [d2]⟩
  rcases hStep4c1 with ⟨d2, ht2, hpre_12, hinf_12⟩

  have hStep4c2 : ∃ d3 : SLinearDerivation (ajpuAxioms n ρ) true,
      d3.target = insert canCA (insert canBC C') ∧
      d2.clauses <+: d3.clauses ∧
      d3.inferences ≤ d2.inferences + 1 := by
    rcases lt_or_gt_of_ne hca with hc_lt_a | ha_lt_c
    · refine ⟨d2, ?_, List.prefix_refl _, by omega⟩
      rw [ht2]
      have hEq : canCA = litCA := canonLit_ordLit_of_gt hc_lt_a
      rw [hEq]
      ext x
      simp only [Finset.mem_insert, Finset.mem_union, Finset.mem_singleton]
      constructor
      · rintro (rfl | hxC' | rfl)
        · exact Or.inr (Or.inl rfl)
        · exact Or.inr (Or.inr hxC')
        · exact Or.inl rfl
      · rintro (rfl | rfl | hxC')
        · exact Or.inr (Or.inr rfl)
        · exact Or.inl rfl
        · exact Or.inr (Or.inl hxC')
    · have hcanCA : canCA = Lit.pos (ajpuY a c hca.symm) := canonLit_ordLit_of_lt ha_lt_c
      have hCA_not_C' : litCA ∉ C' := by
        intro hmem; have := hC'_canon _ hmem; simp only [litCA, Lit.var_neg, ajpuY] at this
        exact absurd ha_lt_c (not_lt_of_gt this)
      have hCA_ne_canBC : litCA ≠ canBC := by
        intro h
        have hlt : canBC.var.1.2 < canBC.var.1.1 := canonLit_var_lt (ordLit c b hbc.symm)
        rw [← h] at hlt
        simp only [litCA, Lit.var_neg, ajpuY] at hlt
        exact absurd ha_lt_c (not_lt_of_gt hlt)
      have hNT_d2 : IsNonTaut d2.target := by
        have hlast := d2.all_nonTaut (d2.clauses.length - 1) (by have := d2.length_pos; omega)
        rwa [← List.getLast_eq_getElem d2.nonempty] at hlast
      have hnot_neg_ac : Lit.neg (ajpuY a c hca.symm) ∉ d2.target := by
        rw [ht2, Finset.mem_insert, Finset.mem_union, Finset.mem_singleton, not_or, not_or]
        have hneg_eq : Lit.neg (ajpuY a c hca.symm) = canCA.negate := by rw [hcanCA]; rfl
        refine ⟨?_, hneg_eq ▸ hC'_no_ca_clash, ?_⟩
        · rw [hneg_eq, ← canonLit_negate, ordLit_negate]
          intro hEq
          exact hab ((ordLit_eq_iff hca hbc.symm).mp (canonLit_injective hEq)).2
        · simp only [litCA, Lit.neg.injEq, ajpuY, Subtype.mk.injEq, Prod.mk.injEq]
          intro h; exact hca h.1
      have hRes := ajpu_flip_neg_resolvent hca hNT_d2
        (by rw [ht2]; exact Finset.mem_insert_of_mem (Finset.mem_union_right _ (Finset.mem_singleton_self litCA)))
        hnot_neg_ac
      have hEr : insert (Lit.pos (ajpuY a c hca.symm)) (d2.target.erase litCA) =
          insert canCA (insert canBC C') := by
        rw [ht2, ← hcanCA]
        ext x
        simp only [Finset.mem_insert, Finset.mem_erase, Finset.mem_union, Finset.mem_singleton]
        constructor
        · rintro (rfl | ⟨hne, rfl | hxC' | rfl⟩)
          · exact Or.inl rfl
          · exact Or.inr (Or.inl rfl)
          · exact Or.inr (Or.inr hxC')
          · exact absurd rfl hne
        · rintro (rfl | rfl | hxC')
          · exact Or.inl rfl
          · exact Or.inr ⟨hCA_ne_canBC.symm, Or.inl rfl⟩
          · exact Or.inr ⟨fun h => hCA_not_C' (h ▸ hxC'), Or.inr (Or.inl hxC')⟩
      rw [hEr] at hRes
      let d3 := d2.snocIn (ajpuEquivPos a c hca.symm) (ajpuEquivPos_mem ρ a c hca.symm)
        (ajpuEquivPos_nonTaut a c hca.symm) (insert canCA (insert canBC C')) hRes
      exact ⟨d3, SLinearDerivation.snocIn_target _ _ _ _ _ _, d2.snocIn_prefix _ _ _ _ _,
        by simp [d3]⟩
  rcases hStep4c2 with ⟨d3, ht3, hpre_23, hinf_23⟩

  refine ⟨d3, ?_, hpre_d0.trans (hpre_01.trans (hpre_12.trans hpre_23)), ?_, ?_⟩
  · rw [ht3, hnext_eq, canonClause, Finset.image_union]
    ext x
    simp only [C', canCA, canBC, canonClause, Finset.mem_insert, Finset.mem_union,
               Finset.mem_image, Finset.mem_singleton]
    constructor
    · rintro (rfl | rfl | hx)
      · exact Or.inr ⟨ordLit a c hca.symm, Or.inr rfl, rfl⟩
      · exact Or.inr ⟨ordLit c b hbc.symm, Or.inl rfl, rfl⟩
      · exact Or.inl hx
    · rintro (hx | ⟨_, rfl | rfl, rfl⟩)
      · exact Or.inr (Or.inr hx)
      · exact Or.inr (Or.inl rfl)
      · exact Or.inl rfl
  · exact lt_of_le_of_lt hpre_d0.length_le (lt_of_lt_of_le hlt_01
      ((hpre_12.trans hpre_23).length_le))
  · omega

/-- Helper: simulate any `Ord_n` transitivity input step in `GT'_{n,ρ}` by rotating the triple so
    the pivot is `ordLit a b hab`. -/
lemma ajpu_sim_trans_step {n : ℕ} (ρ : AJPUGuard n)
    {a b c : Fin n} (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a)
    {C next : Clause (OrdVar n)} (hCNT : IsNonTaut C)
    (hRes : IsResolvent C (ordTrans a b c hab hbc hca) next)
    (d : SLinearDerivation (ajpuAxioms n ρ) true)
    (ht : d.target = canonClause C) :
    ∃ d' : SLinearDerivation (ajpuAxioms n ρ) true,
      d'.target = canonClause next ∧
      d.clauses <+: d'.clauses ∧
      d.clauses.length < d'.clauses.length ∧
      d'.inferences ≤ d.inferences + 6 := by
  have er_trans : ∀ {x y z : Fin n} (hxy : x ≠ y) (hyz : y ≠ z) (hzx : z ≠ x),
      (ordTrans x y z hxy hyz hzx).erase (ordLit y x hxy.symm) =
      {ordLit z y hyz.symm, ordLit x z hzx.symm} := by
    intro x y z hxy hyz hzx
    unfold ordTrans
    rw [Finset.erase_insert]
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
    exact ⟨fun h => hyz ((ordLit_eq_iff hxy.symm hyz.symm).mp h).1,
           fun h => hxy ((ordLit_eq_iff hxy.symm hzx.symm).mp h).1.symm⟩
  rcases hRes with ⟨l, hlC, hnlT, hnext_eq, hnext_NT⟩
  simp only [ordTrans, Finset.mem_insert, Finset.mem_singleton] at hnlT
  rcases hnlT with h1 | h2 | h3
  · have hl_eq : l = ordLit a b hab := by have := congrArg Lit.negate h1; simpa using this
    subst hl_eq
    rw [ordLit_negate, er_trans hab hbc hca] at hnext_eq
    exact ajpu_sim_trans_pivot ρ hab hbc hca hCNT hlC hnext_eq hnext_NT d ht
  · have hl_eq : l = ordLit b c hbc := by have := congrArg Lit.negate h2; simpa using this
    subst hl_eq
    rw [ordTrans_cyclic a b c hab hbc hca, ordLit_negate, er_trans hbc hca hab] at hnext_eq
    exact ajpu_sim_trans_pivot ρ hbc hca hab hCNT hlC hnext_eq hnext_NT d ht
  · have hl_eq : l = ordLit c a hca := by have := congrArg Lit.negate h3; simpa using this
    subst hl_eq
    rw [ordTrans_cyclic a b c hab hbc hca, ordTrans_cyclic b c a hbc hca hab,
        ordLit_negate, er_trans hca hab hbc] at hnext_eq
    exact ajpu_sim_trans_pivot ρ hca hab hbc hCNT hlC hnext_eq hnext_NT d ht

/-- **General Simulation Theorem (`Ord_n` → `AJPU07 GT'_{n,ρ}`):**
    Any strict s-linear derivation `d` from `Ord_n` starting at a maximality axiom and having
    maximality-input steps covered by `maxSteps` lifts to a strict s-linear derivation of
    `canonClause d.target` from `GT'_{n,ρ}` with at most
    `(n - 1) + (n + 1) * maxSteps.card + 6 * d.inferences` inferences. -/
theorem lift_ord_to_ajpu {n : ℕ} (ρ : AJPUGuard n)
    (d : SLinearDerivation (ordAxioms n) true)
    (hstart : ∃ i₀ : Fin n, d.clauses.head d.nonempty = ordMax n n i₀)
    {maxSteps : Finset ℕ} (hcov : MaxStepCover d maxSteps) :
    ∃ d' : SLinearDerivation (ajpuAxioms n ρ) true,
      d'.target = canonClause d.target ∧
      d'.inferences ≤ (n - 1) + (n + 1) * maxSteps.card + 6 * d.inferences := by
  suffices hind : ∀ (k : ℕ) (hk : k < d.clauses.length),
      ∃ d' : SLinearDerivation (ajpuAxioms n ρ) true,
        d'.target = canonClause d.clauses[k] ∧
        d'.inferences ≤ (n - 1) + (n + 1) * (maxSteps.filter (· < k)).card + 6 * k ∧
        (∀ (j : ℕ) (hj : j < k),
          d'.HasStrictHistory (canonClause (d.clauses[j]'(Nat.lt_trans hj hk)))) by
    have hlen := d.length_pos
    rcases hind (d.clauses.length - 1) (by omega) with ⟨d', ht', hinf', _⟩
    refine ⟨d', ?_, ?_⟩
    · rw [ht', ← List.getLast_eq_getElem d.nonempty]; rfl
    · have hcard : (maxSteps.filter (· < d.clauses.length - 1)).card ≤ maxSteps.card :=
        Finset.card_le_card (Finset.filter_subset _ _)
      have hmul : (n + 1) * (maxSteps.filter (· < d.clauses.length - 1)).card ≤
          (n + 1) * maxSteps.card := Nat.mul_le_mul_left _ hcard
      change d'.inferences ≤ (n - 1) + (n + 1) * maxSteps.card + 6 * (d.clauses.length - 1)
      omega
  intro k
  induction k with
  | zero =>
    intro hk
    rcases hstart with ⟨i₀, hi₀⟩
    rcases ajpu_init_max ρ i₀ with ⟨d0, ht0, hinf0⟩
    refine ⟨d0, ?_, by simp; exact hinf0, fun j hj => by omega⟩
    rw [ht0, ← hi₀, List.head_eq_getElem_zero]
  | succ k ih =>
    intro hk1
    have hk : k < d.clauses.length := Nat.lt_of_succ_lt hk1
    rcases ih hk with ⟨d', ht', hinf', hhist'⟩
    have hCNT : IsNonTaut d.clauses[k] := d.all_nonTaut k hk
    by_cases hk_ms : k ∈ maxSteps
    · -- `k ∈ maxSteps`: could be any valid `Ord_n` step (cost `≤ n + 1` or `≤ 6`, both `≤ (n + 1) + 6`)
      have hcard_inc : (maxSteps.filter (· < k + 1)).card = (maxSteps.filter (· < k)).card + 1 := by
        have hEq : maxSteps.filter (· < k + 1) = insert k (maxSteps.filter (· < k)) := by
          ext x
          simp only [Finset.mem_filter, Finset.mem_insert]
          constructor
          · rintro ⟨hx, hlt⟩
            by_cases hxk : x = k
            · exact Or.inl hxk
            · exact Or.inr ⟨hx, by omega⟩
          · rintro (rfl | ⟨hx, hlt⟩)
            · exact ⟨hk_ms, by omega⟩
            · exact ⟨hx, by omega⟩
        rw [hEq, Finset.card_insert_of_notMem (by simp)]
      have hstep : ∃ d'' : SLinearDerivation (ajpuAxioms n ρ) true,
          d''.target = canonClause d.clauses[k + 1] ∧
          d'.clauses <+: d''.clauses ∧
          d'.clauses.length < d''.clauses.length ∧
          d''.inferences ≤ d'.inferences + (n + 1) + 6 := by
        rcases d.valid_step k hk1 with ⟨D, hD, _, hRes⟩ | ⟨m, hm, hRes, hSub⟩
        · rcases hD with ⟨j, rfl⟩ | ⟨a, b, c, hab, hbc, hca, rfl⟩
          · rcases ajpu_sim_max_step ρ j hCNT hRes d' ht' with ⟨d'', ht'', hpre, hlt, hinf''⟩
            exact ⟨d'', ht'', hpre, hlt, by omega⟩
          · rcases ajpu_sim_trans_step ρ hab hbc hca hCNT hRes d' ht' with
              ⟨d'', ht'', hpre, hlt, hinf''⟩
            exact ⟨d'', ht'', hpre, hlt, by omega⟩
        · have hResC : IsResolvent d'.target (canonClause d.clauses[m])
              (canonClause d.clauses[k + 1]) := by
            rw [ht']; exact hRes.image canonLit_injective canonLit_negate
          have hSubC : canonClause d.clauses[k + 1] ⊂ d'.target := by
            rw [ht']; exact (Finset.image_ssubset_image canonLit_injective).mpr hSub
          let d1 := d'.snocBack (canonClause d.clauses[m]) (hhist' m hm)
            (canonClause d.clauses[k + 1]) hResC hSubC
          exact ⟨d1, SLinearDerivation.snocBack_target _ _ _ _ _ _, d'.snocBack_prefix _ _ _ _ _,
            by simp [d1], by simp only [d1, SLinearDerivation.snocBack_inferences]; omega⟩
      rcases hstep with ⟨d'', ht'', hpre, hlt, hinf''⟩
      refine ⟨d'', ht'', ?_, ?_⟩
      · rw [hcard_inc, Nat.mul_add, mul_one]; omega
      · intro j hj
        by_cases hjk : j < k
        · exact (hhist' j hjk).of_prefix hpre
        · have hjeq : j = k := by omega
          subst hjeq
          have hhas : d'.HasClause (canonClause d.clauses[j]) := by
            rw [← ht']; exact d'.hasClause_target
          exact hhas.toStrictHistory_of_lt hpre hlt
    · -- `k ∉ maxSteps`: guaranteed transitivity input step or backarc (cost `≤ 6`)!
      have hcard_eq : (maxSteps.filter (· < k + 1)).card = (maxSteps.filter (· < k)).card := by
        congr 1
        ext x
        simp only [Finset.mem_filter]
        constructor
        · rintro ⟨hx, hlt⟩
          have hne : x ≠ k := fun h => hk_ms (h ▸ hx)
          exact ⟨hx, by omega⟩
        · rintro ⟨hx, hlt⟩
          exact ⟨hx, by omega⟩
      have hstep : ∃ d'' : SLinearDerivation (ajpuAxioms n ρ) true,
          d''.target = canonClause d.clauses[k + 1] ∧
          d'.clauses <+: d''.clauses ∧
          d'.clauses.length < d''.clauses.length ∧
          d''.inferences ≤ d'.inferences + 6 := by
        rcases hcov k hk1 hk_ms with ⟨a, b, c, hab, hbc, hca, hRes⟩ | ⟨m, hm, hRes, hSub⟩
        · exact ajpu_sim_trans_step ρ hab hbc hca hCNT hRes d' ht'
        · have hResC : IsResolvent d'.target (canonClause d.clauses[m])
              (canonClause d.clauses[k + 1]) := by
            rw [ht']; exact hRes.image canonLit_injective canonLit_negate
          have hSubC : canonClause d.clauses[k + 1] ⊂ d'.target := by
            rw [ht']; exact (Finset.image_ssubset_image canonLit_injective).mpr hSub
          let d1 := d'.snocBack (canonClause d.clauses[m]) (hhist' m hm)
            (canonClause d.clauses[k + 1]) hResC hSubC
          exact ⟨d1, SLinearDerivation.snocBack_target _ _ _ _ _ _, d'.snocBack_prefix _ _ _ _ _,
            by simp [d1], by simp only [d1, SLinearDerivation.snocBack_inferences]; omega⟩
      rcases hstep with ⟨d'', ht'', hpre, hlt, hinf''⟩
      refine ⟨d'', ht'', ?_, ?_⟩
      · rw [hcard_eq]; omega
      · intro j hj
        by_cases hjk : j < k
        · exact (hhist' j hjk).of_prefix hpre
        · have hjeq : j = k := by omega
          subst hjeq
          have hhas : d'.HasClause (canonClause d.clauses[j]) := by
            rw [← ht']; exact d'.hasClause_target
          exact hhas.toStrictHistory_of_lt hpre hlt

/-- **Theorem 3 (`GT'_{n,ρ}` of `AJPU07` Definition 3.3):**
    For every integer `n ≥ 4` and **every** guard function `ρ : AJPUGuard n` (allowing arbitrary
    overlaps between `ρ(i₁,i₂,i₃)` and `{i₁,i₂,i₃}`, with all `n(n-1)` separate variables
    `x_{i,j}` and equivalence axioms `x_{i,j} ↔ ¬x_{j,i}`), there is a strict s-linear resolution
    refutation of `GT'_{n,ρ}` with at most `8 * n^3 - 34 * n^2 + 60 * n + 4` (and `≤ 8 * n^3`)
    inferences. -/
theorem theorem3_ajpu_sLinearRefutation (n : ℕ) (hn : 4 ≤ n) (ρ : AJPUGuard n) :
    ∃ d : SLinearRefutation (ajpuAxioms n ρ) true,
      (d.inferences : ℤ) ≤ 8 * (n : ℤ) ^ 3 - 34 * (n : ℤ) ^ 2 + 60 * (n : ℤ) + 4 ∧
      d.inferences ≤ 8 * n ^ 3 := by
  rcases theorem1_ord_detailed n hn with ⟨dOrd, ms, hhead, hcnt, hcov, hcard⟩
  rcases lift_ord_to_ajpu ρ dOrd.toSLinearDerivation ⟨⟨n - 1, by omega⟩, hhead⟩ hcov with
    ⟨dAjpu, htAjpu, hinfAjpu⟩
  have hempty : dAjpu.target = ∅ := by
    rw [htAjpu]
    change canonClause (dOrd.clauses.getLast dOrd.nonempty) = ∅
    rw [dOrd.end_empty]
    simp [canonClause]
  refine ⟨{ dAjpu with end_empty := hempty }, ?_, ?_⟩
  · change (dAjpu.inferences : ℤ) ≤ 8 * (n : ℤ) ^ 3 - 34 * (n : ℤ) ^ 2 + 60 * (n : ℤ) + 4
    have hmul : (n + 1) * ms.card ≤ (n + 1) * (2 * n - 1) := Nat.mul_le_mul_left _ hcard
    have h1 : dAjpu.inferences ≤ (n - 1) + (n + 1) * (2 * n - 1) + 6 * dOrd.inferences := by
      omega
    have h1z : (dAjpu.inferences : ℤ) ≤
        ((n : ℤ) - 1) + ((n : ℤ) + 1) * (2 * (n : ℤ) - 1) + 6 * (dOrd.inferences : ℤ) := by
      zify [show 1 ≤ n by omega, show 1 ≤ 2 * n by omega] at h1
      exact h1
    have hcntz : 3 * (dOrd.inferences : ℤ) + 18 * (n : ℤ) ^ 2 =
        4 * (n : ℤ) ^ 3 + 29 * (n : ℤ) + 3 := by
      exact_mod_cast hcnt
    linarith
  · change dAjpu.inferences ≤ 8 * n ^ 3
    have hmul : (n + 1) * ms.card ≤ (n + 1) * (2 * n - 1) := Nat.mul_le_mul_left _ hcard
    have h1 : dAjpu.inferences ≤ (n - 1) + (n + 1) * (2 * n - 1) + 6 * dOrd.inferences := by
      omega
    have h1z : (dAjpu.inferences : ℤ) ≤
        ((n : ℤ) - 1) + ((n : ℤ) + 1) * (2 * (n : ℤ) - 1) + 6 * (dOrd.inferences : ℤ) := by
      zify [show 1 ≤ n by omega, show 1 ≤ 2 * n by omega] at h1
      exact h1
    have hcntz : 3 * (dOrd.inferences : ℤ) + 18 * (n : ℤ) ^ 2 =
        4 * (n : ℤ) ^ 3 + 29 * (n : ℤ) + 3 := by
      exact_mod_cast hcnt
    have hnz : (4 : ℤ) ≤ (n : ℤ) := by exact_mod_cast hn
    have hbound : (dAjpu.inferences : ℤ) ≤ 8 * (n : ℤ) ^ 3 := by nlinarith
    exact_mod_cast hbound

end OpenMath.BussJohannsen2017SLinearOrd

