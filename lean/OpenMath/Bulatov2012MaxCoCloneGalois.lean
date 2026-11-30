import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Logic.Relation
import Mathlib.Tactic

/-!
# Galois Correspondence for Max-Implementation and Max-Quantification (`Bulatov–Hedayaty 2012`)

This module formalizes the complete settlement in
`targets/bulatov-1210.3344-max-co-clone-galois/PROOF.md` of the open problems posed by
Andrei A. Bulatov and Amir Hedayaty, *"Galois correspondence for counting quantifiers"*,
`arXiv:1210.3344v1` (`size-mon-journ.tex`, §2, L616–621 & L653–658; *J. Multiple-Valued Logic &
Soft Computing* **24**(5–6):405–424, 2015).

## Main Formalized Results

1. **Theorem 1 (`bulatov_hedayaty_problem2_impossible`) — Complete Negative Settlement of Problem 2
   (`pro:max-quantification`) for Every Finite Domain `|D| ≥ 3`:**
   For every finite type `D` with `3 ≤ Fintype.card D` and under BOTH empty-relation conventions
   (`posOnly = false` literal max-count and `posOnly = true` positive-count), there does NOT exist
   any class `ℱ : Set (PartialOp D)` such that
   `MaxExistCoClone posOnly Γ = Inv (ℱ ∩ pPol Γ)` for every set of relations `Γ : Set (Rel D)`.
2. **Proposition 3(a) (`prop3a_refute_max_clones_implementations`) — Counterexample to Lemma
   `lem:max-clones-implementations` (`size-mon-journ.tex`, L540–610):**
   On `D = Fin 4` with `Q = {(0,0)} ∪ ({1,2,3}² \ {(1,3)})`, the unary relation `U₁₂₃ = {1,2,3}`
   belongs to `MaxExistCoClone posOnly {Q}` (hence `MaxCoClone posOnly {Q}`), yet NO single-block
   max-implementation `∃_max(y₁,...,y_q) Φ(x, y₁,...,y_q)` over `{Q, =_D}` equals `{1,2,3}`.
3. **Proposition 3(b) (`prop3b_nonregular_maxCoClone`) — Non-Regular Max-Co-Clones for `|D| ≥ 6`:**
   For every finite type `D` with `6 ≤ Fintype.card D`, the binary relation
   `B = ({d₀} × {d₃}) ∪ ({d₁,d₂} × {d₄,d₅})` satisfies
   `MaxCoClone posOnly {B} = ⟨{=_D, B, {d₁,d₂}, {d₄,d₅}}⟩_plain`, while its ordinary projection
   `∃ y B(x, y) = {d₀, d₁, d₂}` does NOT belong to `MaxCoClone posOnly {B}`.
4. **Theorem 2 (Boolean Domain `D = Bool` Positive Settlement of Problem 1 `pro:max-implementation`):**
   Unconditional Geiger's theorem (`pol_inv_eq_opClone`), unconditional second Galois identity
   `[C] = ℱ₂ ∩ pPol (Inv C)`, unconditional forward inclusion
   `MaxCoClone posOnly Γ ⊆ Inv (ℱ₂ ∩ pPol Γ)`, and complete clone-generation proofs for all 22
   families of Table `tab:max-post` (including all 4 infinite chains `S₀^k, S₀₂^k, S₁^k, S₁₂^k`).
-/

namespace OpenMath.Bulatov2012MaxCoCloneGalois

/-! ## Section 1: Relations, Partial Operations, Preservation, and Max-(Existential)-Co-Clones -/

/-- A finitary relation of positive arity `r ≥ 1` on domain `D`. -/
structure Rel (D : Type*) where
  arity : ℕ
  arity_pos : 1 ≤ arity
  tuples : Set (Fin arity → D)

/-- A finitary partial operation of arity `n ≥ 0` on domain `D` (`dom(f) = {x | (f.fn x).isSome}`). -/
structure PartialOp (D : Type*) where
  arity : ℕ
  fn : (Fin arity → D) → Option D

/-- A partial operation `f` preserves a relation `R` (`f ∈ pPol({R})`, `R ∈ Inv({f})`).
Matches `PROOF.md` §2 verbatim for all arities `n ≥ 0`, including nullary and empty-domain ops. -/
def Preserves {D : Type*} (f : PartialOp D) (R : Rel D) : Prop :=
  ∀ (M : Fin R.arity → Fin f.arity → D) (out : Fin R.arity → D),
    (∀ j : Fin f.arity, (fun i => M i j) ∈ R.tuples) →
    (∀ i : Fin R.arity, f.fn (M i) = some (out i)) →
    out ∈ R.tuples

/-- The set of partial polymorphisms of a set of relations `Γ`. -/
def pPol {D : Type*} (Γ : Set (Rel D)) : Set (PartialOp D) :=
  { f | ∀ R ∈ Γ, Preserves f R }

/-- The set of invariant relations of a set of partial operations `C`. -/
def Inv {D : Type*} (C : Set (PartialOp D)) : Set (Rel D) :=
  { R | ∀ f ∈ C, Preserves f R }

/-- The binary equality relation `=_D = {(d, d) | d ∈ D}`. -/
abbrev eqRel (D : Type*) : Rel D :=
  ⟨2, by omega, { t | t 0 = t 1 }⟩

/-- Variable manipulation (permuting, identifying, and adding dummy coordinates):
`(reindexRel R hr' σ).tuples = { t : Fin r' → D | t ∘ σ ∈ R.tuples }`. -/
abbrev reindexRel {D : Type*} (R : Rel D) {r' : ℕ} (hr' : 1 ≤ r')
    (σ : Fin R.arity → Fin r') : Rel D :=
  ⟨r', hr', { t | (fun i => t (σ i)) ∈ R.tuples }⟩

/-- Conjunction (intersection) of two relations of equal arity. -/
abbrev conjRel {D : Type*} (R₁ R₂ : Rel D) (h : R₁.arity = R₂.arity) : Rel D :=
  ⟨R₁.arity, R₁.arity_pos, R₁.tuples ∩ { t | (fun i => t (i.cast h.symm)) ∈ R₂.tuples }⟩

@[simp] private lemma snoc_zero {D : Type*} (x : Fin 1 → D) (b : D) :
    Fin.snoc (α := fun _ => D) x b (0 : Fin 2) = x 0 := by
  simp [Fin.snoc]

@[simp] private lemma snoc_one {D : Type*} (x : Fin 1 → D) (b : D) :
    Fin.snoc (α := fun _ => D) x b (1 : Fin 2) = b := by
  simp [Fin.snoc]

private lemma Rel.mk_eq {D : Type*} {n : ℕ} {hn : 1 ≤ n} {S₁ S₂ : Set (Fin n → D)}
    (h : S₁ = S₂) : (⟨n, hn, S₁⟩ : Rel D) = ⟨n, hn, S₂⟩ := by
  rw [h]

private lemma card_eq_zero_of_not {α : Type*} {inst : Fintype α} (h : α → False) :
    @Fintype.card α inst = 0 :=
  (@Fintype.card_eq_zero_iff α inst).mpr ⟨h⟩

private lemma card_eq_one_of_unique {α : Type*} {inst : Fintype α} (a : α) (h : ∀ x, x = a) :
    @Fintype.card α inst = 1 :=
  (@Fintype.card_eq_one_iff α inst).mpr ⟨a, h⟩

private lemma card_eq_of_equiv {α β : Type*} {instA : Fintype α} [Fintype β] (e : α ≃ β)
    {k : ℕ} (hk : Fintype.card β = k) : @Fintype.card α instA = k :=
  (@Fintype.card_congr α β instA _ e).trans hk

section MaxQuantification
open scoped Classical

/-- Fiber cardinality `N_Φ(a) = |{b ∈ D | (a, b) ∈ Φ}|` for single-variable max-quantification. -/
noncomputable def fiberCardOne {D : Type*} [Fintype D] {n : ℕ}
    (Φ : Set (Fin (n + 1) → D)) (a : Fin n → D) : ℕ :=
  Fintype.card { b : D // Fin.snoc a b ∈ Φ }

/-- Maximum fiber cardinality `M_Φ = max_{a ∈ D^n} N_Φ(a)`. -/
noncomputable def maxFiberOne {D : Type*} [Fintype D] {n : ℕ}
    (Φ : Set (Fin (n + 1) → D)) : ℕ :=
  Finset.univ.sup (fiberCardOne Φ)

/-- Single-variable max-quantification `∃_max y Φ(x, y)` under both conventions (`PROOF.md` §2):
- `posOnly = false`: literal `{ a | N_Φ(a) = M_Φ }` (giving `D^n` when `Φ = ∅`);
- `posOnly = true`: positive-count `{ a | N_Φ(a) = M_Φ ∧ M_Φ > 0 }` (giving `∅` when `Φ = ∅`). -/
noncomputable def existsMaxOneSet {D : Type*} [Fintype D] (posOnly : Bool) {n : ℕ}
    (Φ : Set (Fin (n + 1) → D)) : Set (Fin n → D) :=
  { a | fiberCardOne Φ a = maxFiberOne Φ ∧ (posOnly = true → 0 < maxFiberOne Φ) }

/-- Fiber cardinality `N_Φ(a) = |{b ∈ D^m | (a, b) ∈ Φ}|` for block max-quantification. -/
noncomputable def fiberCardBlock {D : Type*} [Fintype D] {n m : ℕ}
    (Φ : Set (Fin (n + m) → D)) (a : Fin n → D) : ℕ :=
  Fintype.card { b : Fin m → D // Fin.append a b ∈ Φ }

/-- Maximum block fiber cardinality `M_Φ = max_{a ∈ D^n} |{b ∈ D^m | (a, b) ∈ Φ}|`. -/
noncomputable def maxFiberBlock {D : Type*} [Fintype D] {n m : ℕ}
    (Φ : Set (Fin (n + m) → D)) : ℕ :=
  Finset.univ.sup (fiberCardBlock Φ)

/-- Multi-variable block max-quantification `∃_max(y₁,...,y_m) Φ(x, y)`. -/
noncomputable def existsMaxBlockSet {D : Type*} [Fintype D] (posOnly : Bool) {n m : ℕ}
    (Φ : Set (Fin (n + m) → D)) : Set (Fin n → D) :=
  { a | fiberCardBlock Φ a = maxFiberBlock Φ ∧ (posOnly = true → 0 < maxFiberBlock Φ) }

lemma fiberCardOne_le_max {D : Type*} [Fintype D] {n : ℕ}
    (Φ : Set (Fin (n + 1) → D)) (a : Fin n → D) :
    fiberCardOne Φ a ≤ maxFiberOne Φ :=
  Finset.le_sup (f := fiberCardOne Φ) (Finset.mem_univ a)

lemma maxFiberOne_le_iff {D : Type*} [Fintype D] {n : ℕ}
    (Φ : Set (Fin (n + 1) → D)) (k : ℕ) :
    maxFiberOne Φ ≤ k ↔ ∀ a : Fin n → D, fiberCardOne Φ a ≤ k := by
  simp [maxFiberOne]

lemma exists_attaining_maxFiberOne {D : Type*} [Fintype D] [Nonempty D] {n : ℕ}
    (Φ : Set (Fin (n + 1) → D)) :
    ∃ a : Fin n → D, fiberCardOne Φ a = maxFiberOne Φ := by
  have hne : (Finset.univ : Finset (Fin n → D)).Nonempty := Finset.univ_nonempty
  obtain ⟨a, _, ha⟩ := Finset.exists_mem_eq_sup Finset.univ hne (fiberCardOne Φ)
  exact ⟨a, ha.symm⟩

lemma fiberCardBlock_le_max {D : Type*} [Fintype D] {n m : ℕ}
    (Φ : Set (Fin (n + m) → D)) (a : Fin n → D) :
    fiberCardBlock Φ a ≤ maxFiberBlock Φ :=
  Finset.le_sup (f := fiberCardBlock Φ) (Finset.mem_univ a)

lemma maxFiberBlock_le_iff {D : Type*} [Fintype D] {n m : ℕ}
    (Φ : Set (Fin (n + m) → D)) (k : ℕ) :
    maxFiberBlock Φ ≤ k ↔ ∀ a : Fin n → D, fiberCardBlock Φ a ≤ k := by
  simp [maxFiberBlock]

lemma exists_attaining_maxFiberBlock {D : Type*} [Fintype D] [Nonempty D] {n m : ℕ}
    (Φ : Set (Fin (n + m) → D)) :
    ∃ a : Fin n → D, fiberCardBlock Φ a = maxFiberBlock Φ := by
  have hne : (Finset.univ : Finset (Fin n → D)).Nonempty := Finset.univ_nonempty
  obtain ⟨a, _, ha⟩ := Finset.exists_mem_eq_sup Finset.univ hne (fiberCardBlock Φ)
  exact ⟨a, ha.symm⟩

lemma fin_append_one_eq_snoc {D : Type*} {n : ℕ} (a : Fin n → D) (b : Fin 1 → D) :
    Fin.append a b = Fin.snoc a (b 0) := by
  funext i
  refine Fin.lastCases ?_ ?_ i
  · have hlast : Fin.last n = Fin.natAdd n (0 : Fin 1) := Fin.ext (by simp)
    rw [hlast, Fin.append_right, ← hlast, Fin.snoc_last]
  · intro j
    have hcast : j.castSucc = Fin.castAdd 1 j := Fin.ext (by simp)
    rw [hcast, Fin.append_left, ← hcast, Fin.snoc_castSucc]

lemma fiberCardBlock_one_eq {D : Type*} [Fintype D] {n : ℕ}
    (Φ : Set (Fin (n + 1) → D)) (a : Fin n → D) :
    fiberCardBlock (m := 1) Φ a = fiberCardOne Φ a := by
  unfold fiberCardBlock fiberCardOne
  refine Fintype.card_congr ?_
  exact
    { toFun := fun ⟨b, hb⟩ => ⟨b 0, by rwa [fin_append_one_eq_snoc] at hb⟩
      invFun := fun ⟨d, hd⟩ => ⟨fun _ => d, by rwa [fin_append_one_eq_snoc]⟩
      left_inv := fun ⟨b, _⟩ => by
        apply Subtype.ext; funext i; exact congrArg b (Subsingleton.elim _ _)
      right_inv := fun ⟨_, _⟩ => rfl }

lemma existsMaxBlockSet_one_eq {D : Type*} [Fintype D] (posOnly : Bool) {n : ℕ}
    (Φ : Set (Fin (n + 1) → D)) :
    existsMaxBlockSet posOnly (m := 1) Φ = existsMaxOneSet posOnly Φ := by
  have hfun : fiberCardBlock (m := 1) Φ = fiberCardOne Φ :=
    funext (fiberCardBlock_one_eq Φ)
  have hmax : maxFiberBlock (m := 1) Φ = maxFiberOne Φ := by
    unfold maxFiberBlock maxFiberOne
    rw [hfun]
  ext a
  simp [existsMaxBlockSet, existsMaxOneSet, hfun, hmax]

/-- Predicate characterizing when a set of relations `Λ` is a max-existential co-clone. -/
def IsMaxExistCoClone {D : Type*} [Fintype D] (posOnly : Bool) (Λ : Set (Rel D)) : Prop :=
  eqRel D ∈ Λ ∧
  (∀ {R} {r' : ℕ} (hr' : 1 ≤ r') (σ : Fin R.arity → Fin r'),
    R ∈ Λ → reindexRel R hr' σ ∈ Λ) ∧
  (∀ {R₁ R₂} (h : R₁.arity = R₂.arity), R₁ ∈ Λ → R₂ ∈ Λ → conjRel R₁ R₂ h ∈ Λ) ∧
  (∀ {n : ℕ} (hn : 1 ≤ n) {Φ : Set (Fin (n + 1) → D)},
    ⟨n + 1, by omega, Φ⟩ ∈ Λ → ⟨n, hn, existsMaxOneSet posOnly Φ⟩ ∈ Λ)

/-- Predicate characterizing when a set of relations `Λ` is a max-co-clone. -/
def IsMaxCoClone {D : Type*} [Fintype D] (posOnly : Bool) (Λ : Set (Rel D)) : Prop :=
  eqRel D ∈ Λ ∧
  (∀ {R} {r' : ℕ} (hr' : 1 ≤ r') (σ : Fin R.arity → Fin r'),
    R ∈ Λ → reindexRel R hr' σ ∈ Λ) ∧
  (∀ {R₁ R₂} (h : R₁.arity = R₂.arity), R₁ ∈ Λ → R₂ ∈ Λ → conjRel R₁ R₂ h ∈ Λ) ∧
  (∀ {n m : ℕ} (hn : 1 ≤ n) (hm : 1 ≤ m) {Φ : Set (Fin (n + m) → D)},
    ⟨n + m, by omega, Φ⟩ ∈ Λ → ⟨n, hn, existsMaxBlockSet posOnly Φ⟩ ∈ Λ)

/-- The max-existential co-clone `⟨Γ⟩_{max-∃}` generated by `Γ`. -/
inductive MaxExistCoClone {D : Type*} [Fintype D] (posOnly : Bool) (Γ : Set (Rel D)) :
    Rel D → Prop
  | base {R} : R ∈ Γ → MaxExistCoClone posOnly Γ R
  | eq : MaxExistCoClone posOnly Γ (eqRel D)
  | reindex {R} {r' : ℕ} (hr' : 1 ≤ r') (σ : Fin R.arity → Fin r') :
      MaxExistCoClone posOnly Γ R →
      MaxExistCoClone posOnly Γ (reindexRel R hr' σ)
  | conj {R₁ R₂} (h : R₁.arity = R₂.arity) :
      MaxExistCoClone posOnly Γ R₁ → MaxExistCoClone posOnly Γ R₂ →
      MaxExistCoClone posOnly Γ (conjRel R₁ R₂ h)
  | existsMax {n : ℕ} (hn : 1 ≤ n) {Φ : Set (Fin (n + 1) → D)} :
      MaxExistCoClone posOnly Γ ⟨n + 1, by omega, Φ⟩ →
      MaxExistCoClone posOnly Γ ⟨n, hn, existsMaxOneSet posOnly Φ⟩

/-- The max-co-clone `⟨Γ⟩_{max}` generated by `Γ`. -/
inductive MaxCoClone {D : Type*} [Fintype D] (posOnly : Bool) (Γ : Set (Rel D)) :
    Rel D → Prop
  | base {R} : R ∈ Γ → MaxCoClone posOnly Γ R
  | eq : MaxCoClone posOnly Γ (eqRel D)
  | reindex {R} {r' : ℕ} (hr' : 1 ≤ r') (σ : Fin R.arity → Fin r') :
      MaxCoClone posOnly Γ R →
      MaxCoClone posOnly Γ (reindexRel R hr' σ)
  | conj {R₁ R₂} (h : R₁.arity = R₂.arity) :
      MaxCoClone posOnly Γ R₁ → MaxCoClone posOnly Γ R₂ →
      MaxCoClone posOnly Γ (conjRel R₁ R₂ h)
  | existsMaxBlock {n m : ℕ} (hn : 1 ≤ n) (hm : 1 ≤ m) {Φ : Set (Fin (n + m) → D)} :
      MaxCoClone posOnly Γ ⟨n + m, by omega, Φ⟩ →
      MaxCoClone posOnly Γ ⟨n, hn, existsMaxBlockSet posOnly Φ⟩

/-- `⟨Γ⟩_{max-∃}` is a max-existential co-clone. -/
lemma isMaxExistCoClone_maxExistCoClone {D : Type*} [Fintype D] (posOnly : Bool)
    (Γ : Set (Rel D)) :
    IsMaxExistCoClone posOnly { R | MaxExistCoClone posOnly Γ R } :=
  ⟨MaxExistCoClone.eq, fun hr' σ h => MaxExistCoClone.reindex hr' σ h,
   fun h h₁ h₂ => MaxExistCoClone.conj h h₁ h₂, fun {_} hn {_} h => MaxExistCoClone.existsMax hn h⟩

/-- `⟨Γ⟩_{max-∃}` is the smallest max-existential co-clone containing `Γ`. -/
lemma maxExistCoClone_subset_of_isMaxExistCoClone {D : Type*} [Fintype D] (posOnly : Bool)
    {Γ Λ : Set (Rel D)} (hsub : Γ ⊆ Λ) (hΛ : IsMaxExistCoClone posOnly Λ) :
    { R | MaxExistCoClone posOnly Γ R } ⊆ Λ := by
  intro R hR
  induction hR with
  | base h => exact hsub h
  | eq => exact hΛ.1
  | reindex hr' σ _ ih => exact hΛ.2.1 hr' σ ih
  | conj h _ _ ih₁ ih₂ => exact hΛ.2.2.1 h ih₁ ih₂
  | existsMax hn _ ih => exact hΛ.2.2.2 hn ih

/-- `⟨Γ⟩_{max}` is the smallest max-co-clone containing `Γ`. -/
lemma maxCoClone_subset_of_isMaxCoClone {D : Type*} [Fintype D] (posOnly : Bool)
    {Γ Λ : Set (Rel D)} (hsub : Γ ⊆ Λ) (hΛ : IsMaxCoClone posOnly Λ) :
    { R | MaxCoClone posOnly Γ R } ⊆ Λ := by
  intro R hR
  induction hR with
  | base h => exact hsub h
  | eq => exact hΛ.1
  | reindex hr' σ _ ih => exact hΛ.2.1 hr' σ ih
  | conj h _ _ ih₁ ih₂ => exact hΛ.2.2.1 h ih₁ ih₂
  | existsMaxBlock hn hm _ ih => exact hΛ.2.2.2 hn hm ih

/-- Inclusion `⟨Γ⟩_{max-∃} ⊆ ⟨Γ⟩_{max}` for every `Γ`. -/
theorem maxExistCoClone_subset_maxCoClone {D : Type*} [Fintype D] (posOnly : Bool)
    (Γ : Set (Rel D)) :
    { R | MaxExistCoClone posOnly Γ R } ⊆ { R | MaxCoClone posOnly Γ R } := by
  intro R hR
  induction hR with
  | base h => exact MaxCoClone.base h
  | eq => exact MaxCoClone.eq
  | reindex hr' σ _ ih => exact MaxCoClone.reindex hr' σ ih
  | conj h _ _ ih₁ ih₂ => exact MaxCoClone.conj h ih₁ ih₂
  | existsMax hn _ ih =>
    rw [← existsMaxBlockSet_one_eq]
    exact MaxCoClone.existsMaxBlock hn (by omega) ih

end MaxQuantification

/-! ## Section 2: Theorem 1 — Impossibility of Problem 2 (`pro:max-quantification`) for `|D| ≥ 3` -/

section Theorem1
open scoped Classical

/-- Order predicate on three distinct elements `d0 < d1 < d2`: `LE3 d0 d1 d2 x y` means
`x, y ∈ {d0, d1, d2}` and `y ≤ x`. -/
def LE3 {D : Type*} (d0 d1 d2 : D) (x y : D) : Prop :=
  (x = d0 ∧ y = d0) ∨
  (x = d1 ∧ (y = d0 ∨ y = d1)) ∨
  (x = d2 ∧ (y = d0 ∨ y = d1 ∨ y = d2))

/-- Membership predicate `d ∈ {d0, d1, d2}`. -/
def In012 {D : Type*} (d0 d1 d2 : D) (x : D) : Prop :=
  x = d0 ∨ x = d1 ∨ x = d2

/-- The binary relation `LE_D = {(x, y) ∈ {d0, d1, d2}² | y ≤ x}`. -/
abbrev leRel {D : Type*} (d0 d1 d2 : D) : Rel D :=
  ⟨2, by omega, { t | LE3 d0 d1 d2 (t 0) (t 1) }⟩

/-- The unary relation `U = {d1, d2}`. -/
abbrev uRel {D : Type*} (d1 d2 : D) : Rel D :=
  ⟨1, by omega, { t | t 0 = d1 ∨ t 0 = d2 }⟩

/-- Endomorphism `g0`: sends `d1 ↦ d0` and fixes all other elements of `D`. -/
noncomputable def g0 {D : Type*} (d0 d1 : D) (x : D) : D :=
  if x = d1 then d0 else x

/-- Endomorphism `g2`: sends `d1 ↦ d2` and fixes all other elements of `D`. -/
noncomputable def g2 {D : Type*} (d1 d2 : D) (x : D) : D :=
  if x = d1 then d2 else x

/-- Atomic formulas over `Σ = {=_D, LE_D, {d0}, {d2}, {d0, d1, d2}}`. -/
inductive KAtom (n : ℕ)
  | eq (i j : Fin n)
  | le (i j : Fin n)
  | is0 (i : Fin n)
  | is2 (i : Fin n)
  | in012 (i : Fin n)

/-- Semantics of a `Σ`-atom on a tuple `t : Fin n → D`. -/
def evalKAtom {D : Type*} (d0 d1 d2 : D) {n : ℕ} : KAtom n → (Fin n → D) → Prop
  | KAtom.eq i j, t => t i = t j
  | KAtom.le i j, t => LE3 d0 d1 d2 (t i) (t j)
  | KAtom.is0 i, t => t i = d0
  | KAtom.is2 i, t => t i = d2
  | KAtom.in012 i, t => In012 d0 d1 d2 (t i)

/-- Semantics of a finite conjunction of `Σ`-atoms. -/
def evalKAtoms {D : Type*} (d0 d1 d2 : D) {n : ℕ} (atoms : List (KAtom n)) : Set (Fin n → D) :=
  { t | ∀ a ∈ atoms, evalKAtom d0 d1 d2 a t }

/-- The plain co-clone `𝒦 = ⟨Σ⟩_plain`: empty relations and finite conjunctions of `Σ`-atoms. -/
def KPlain {D : Type*} (d0 d1 d2 : D) : Set (Rel D) :=
  { R | R.tuples = ∅ ∨ ∃ atoms : List (KAtom R.arity), R.tuples = evalKAtoms d0 d1 d2 atoms }

/-- Remap variable indices in a `Σ`-atom along `σ : Fin m → Fin n`. -/
def mapKAtom {m n : ℕ} (σ : Fin m → Fin n) : KAtom m → KAtom n
  | KAtom.eq i j => KAtom.eq (σ i) (σ j)
  | KAtom.le i j => KAtom.le (σ i) (σ j)
  | KAtom.is0 i => KAtom.is0 (σ i)
  | KAtom.is2 i => KAtom.is2 (σ i)
  | KAtom.in012 i => KAtom.in012 (σ i)

private lemma evalKAtom_map {D : Type*} (d0 d1 d2 : D) {m n : ℕ} (σ : Fin m → Fin n)
    (a : KAtom m) (t : Fin n → D) :
    evalKAtom d0 d1 d2 (mapKAtom σ a) t ↔ evalKAtom d0 d1 d2 a (fun i => t (σ i)) := by
  cases a <;> rfl

/-- Lemma 1.2(1): Both `g0` and `g2` preserve every `Σ`-atom. -/
private lemma evalKAtom_g0 {D : Type*} {d0 d1 d2 : D} (h01 : d0 ≠ d1) (h12 : d1 ≠ d2)
    {n : ℕ} (a : KAtom n) {t : Fin n → D} (ht : evalKAtom d0 d1 d2 a t) :
    evalKAtom d0 d1 d2 a (fun i => g0 d0 d1 (t i)) := by
  cases a with
  | eq i j =>
    dsimp [evalKAtom] at ht ⊢
    rw [ht]
  | le i j =>
    dsimp [evalKAtom, LE3, g0] at ht ⊢
    rcases ht with ⟨h1, h2⟩ | ⟨h1, h2 | h2⟩ | ⟨h1, h2 | h2 | h2⟩ <;>
      simp [h1, h2, h01, h12.symm]
  | is0 i =>
    dsimp [evalKAtom, g0] at ht ⊢
    simp [ht, h01]
  | is2 i =>
    dsimp [evalKAtom, g0] at ht ⊢
    simp [ht, h12.symm]
  | in012 i =>
    dsimp [evalKAtom, In012, g0] at ht ⊢
    rcases ht with h | h | h <;> simp [h, h01, h12.symm]

private lemma evalKAtom_g2 {D : Type*} {d0 d1 d2 : D} (h01 : d0 ≠ d1) (h12 : d1 ≠ d2)
    {n : ℕ} (a : KAtom n) {t : Fin n → D} (ht : evalKAtom d0 d1 d2 a t) :
    evalKAtom d0 d1 d2 a (fun i => g2 d1 d2 (t i)) := by
  cases a with
  | eq i j =>
    dsimp [evalKAtom] at ht ⊢
    rw [ht]
  | le i j =>
    dsimp [evalKAtom, LE3, g2] at ht ⊢
    rcases ht with ⟨h1, h2⟩ | ⟨h1, h2 | h2⟩ | ⟨h1, h2 | h2 | h2⟩ <;>
      simp [h1, h2, h01, h12.symm]
  | is0 i =>
    dsimp [evalKAtom, g2] at ht ⊢
    simp [ht, h01]
  | is2 i =>
    dsimp [evalKAtom, g2] at ht ⊢
    simp [ht, h12.symm]
  | in012 i =>
    dsimp [evalKAtom, In012, g2] at ht ⊢
    rcases ht with h | h | h <;> simp [h, h01, h12.symm]

private lemma evalKAtoms_g0 {D : Type*} {d0 d1 d2 : D} (h01 : d0 ≠ d1) (h12 : d1 ≠ d2)
    {n : ℕ} {atoms : List (KAtom n)} {t : Fin n → D} (ht : t ∈ evalKAtoms d0 d1 d2 atoms) :
    (fun i => g0 d0 d1 (t i)) ∈ evalKAtoms d0 d1 d2 atoms :=
  fun a ha => evalKAtom_g0 h01 h12 a (ht a ha)

private lemma evalKAtoms_g2 {D : Type*} {d0 d1 d2 : D} (h01 : d0 ≠ d1) (h12 : d1 ≠ d2)
    {n : ℕ} {atoms : List (KAtom n)} {t : Fin n → D} (ht : t ∈ evalKAtoms d0 d1 d2 atoms) :
    (fun i => g2 d1 d2 (t i)) ∈ evalKAtoms d0 d1 d2 atoms :=
  fun a ha => evalKAtom_g2 h01 h12 a (ht a ha)

/-- Extract the coordinate `i : Fin n` if `k ≠ Fin.last n`, or `none` if `k = Fin.last n`. -/
private def unlast {n : ℕ} (k : Fin (n + 1)) : Option (Fin n) :=
  Fin.lastCases none some k

private lemma unlast_last {n : ℕ} : unlast (Fin.last n) = none := by
  simp [unlast]

private lemma unlast_castSucc {n : ℕ} (i : Fin n) : unlast i.castSucc = some i := by
  simp [unlast]

/-- Substitute `Fin.last n ↦ i₀.castSucc` inside an atom on `Fin (n + 1)` to get an atom on `Fin n`. -/
private def substYVar {n : ℕ} (i₀ : Fin n) (a : KAtom (n + 1)) : KAtom n :=
  mapKAtom (Fin.lastCases i₀ id) a

private lemma evalKAtom_substYVar {D : Type*} (d0 d1 d2 : D) {n : ℕ} (i₀ : Fin n)
    (a : KAtom (n + 1)) (t : Fin n → D) :
    evalKAtom d0 d1 d2 (substYVar i₀ a) t ↔ evalKAtom d0 d1 d2 a (Fin.snoc t (t i₀)) := by
  rw [substYVar, evalKAtom_map]
  have hfun : (fun k : Fin (n + 1) => t (Fin.lastCases i₀ id k)) = Fin.snoc t (t i₀) := by
    funext k
    refine Fin.lastCases ?_ ?_ k
    · simp
    · intro j; simp
  rw [hfun]

/-- Substitute `y = d0` into a `Σ`-atom on `Fin (n + 1)`, returning `Option (List (KAtom n))`
(`none` when the atom becomes unsatisfiable, e.g., `y = d2`). -/
private def substY0 {n : ℕ} : KAtom (n + 1) → Option (List (KAtom n))
  | KAtom.eq u v =>
    match unlast u, unlast v with
    | none, none => some []
    | none, some j => some [KAtom.is0 j]
    | some i, none => some [KAtom.is0 i]
    | some i, some j => some [KAtom.eq i j]
  | KAtom.le u v =>
    match unlast u, unlast v with
    | none, none => some []
    | none, some j => some [KAtom.is0 j]
    | some i, none => some [KAtom.in012 i]
    | some i, some j => some [KAtom.le i j]
  | KAtom.is0 u =>
    match unlast u with
    | none => some []
    | some i => some [KAtom.is0 i]
  | KAtom.is2 u =>
    match unlast u with
    | none => none
    | some i => some [KAtom.is2 i]
  | KAtom.in012 u =>
    match unlast u with
    | none => some []
    | some i => some [KAtom.in012 i]

/-- Substitute `y = d2` into a `Σ`-atom on `Fin (n + 1)`. -/
private def substY2 {n : ℕ} : KAtom (n + 1) → Option (List (KAtom n))
  | KAtom.eq u v =>
    match unlast u, unlast v with
    | none, none => some []
    | none, some j => some [KAtom.is2 j]
    | some i, none => some [KAtom.is2 i]
    | some i, some j => some [KAtom.eq i j]
  | KAtom.le u v =>
    match unlast u, unlast v with
    | none, none => some []
    | none, some j => some [KAtom.in012 j]
    | some i, none => some [KAtom.is2 i]
    | some i, some j => some [KAtom.le i j]
  | KAtom.is0 u =>
    match unlast u with
    | none => none
    | some i => some [KAtom.is0 i]
  | KAtom.is2 u =>
    match unlast u with
    | none => some []
    | some i => some [KAtom.is2 i]
  | KAtom.in012 u =>
    match unlast u with
    | none => some []
    | some i => some [KAtom.in012 i]

private lemma substY0_spec {D : Type*} {d0 d1 d2 : D} (h01 : d0 ≠ d1) (h02 : d0 ≠ d2)
    {n : ℕ} (a : KAtom (n + 1)) (t : Fin n → D) :
    match substY0 a with
    | none => ¬ evalKAtom d0 d1 d2 a (Fin.snoc t d0)
    | some ls => (∀ a' ∈ ls, evalKAtom d0 d1 d2 a' t) ↔ evalKAtom d0 d1 d2 a (Fin.snoc t d0) := by
  cases a with
  | eq u v =>
    induction u using Fin.lastCases with
    | last =>
      induction v using Fin.lastCases with
      | last => simp [substY0, unlast_last, evalKAtom]
      | cast j => simp [substY0, unlast_last, unlast_castSucc, evalKAtom, eq_comm]
    | cast i =>
      induction v using Fin.lastCases with
      | last => simp [substY0, unlast_last, unlast_castSucc, evalKAtom]
      | cast j => simp [substY0, unlast_castSucc, evalKAtom]
  | le u v =>
    induction u using Fin.lastCases with
    | last =>
      induction v using Fin.lastCases with
      | last => simp [substY0, unlast_last, evalKAtom, LE3]
      | cast j =>
        simp only [substY0, unlast_last, unlast_castSucc, List.mem_singleton, forall_eq,
          evalKAtom, Fin.snoc_last, Fin.snoc_castSucc, LE3]
        constructor
        · intro h; simp [h]
        · intro h
          rcases h with ⟨_, h⟩ | ⟨h, _⟩ | ⟨h, _⟩
          · exact h
          · exact (h01 h).elim
          · exact (h02 h).elim
    | cast i =>
      induction v using Fin.lastCases with
      | last =>
        simp only [substY0, unlast_last, unlast_castSucc, List.mem_singleton, forall_eq,
          evalKAtom, Fin.snoc_last, Fin.snoc_castSucc, In012, LE3]
        constructor
        · rintro (h | h | h) <;> simp [h]
        · rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩)
          · exact Or.inl h
          · exact Or.inr (Or.inl h)
          · exact Or.inr (Or.inr h)
      | cast j => simp [substY0, unlast_castSucc, evalKAtom]
  | is0 u =>
    induction u using Fin.lastCases with
    | last => simp [substY0, unlast_last, evalKAtom]
    | cast i => simp [substY0, unlast_castSucc, evalKAtom]
  | is2 u =>
    induction u using Fin.lastCases with
    | last => simp [substY0, unlast_last, evalKAtom, h02]
    | cast i => simp [substY0, unlast_castSucc, evalKAtom]
  | in012 u =>
    induction u using Fin.lastCases with
    | last => simp [substY0, unlast_last, evalKAtom, In012]
    | cast i => simp [substY0, unlast_castSucc, evalKAtom]

private lemma substY2_spec {D : Type*} {d0 d1 d2 : D} (h02 : d0 ≠ d2) (h12 : d1 ≠ d2)
    {n : ℕ} (a : KAtom (n + 1)) (t : Fin n → D) :
    match substY2 a with
    | none => ¬ evalKAtom d0 d1 d2 a (Fin.snoc t d2)
    | some ls => (∀ a' ∈ ls, evalKAtom d0 d1 d2 a' t) ↔ evalKAtom d0 d1 d2 a (Fin.snoc t d2) := by
  cases a with
  | eq u v =>
    induction u using Fin.lastCases with
    | last =>
      induction v using Fin.lastCases with
      | last => simp [substY2, unlast_last, evalKAtom]
      | cast j => simp [substY2, unlast_last, unlast_castSucc, evalKAtom, eq_comm]
    | cast i =>
      induction v using Fin.lastCases with
      | last => simp [substY2, unlast_last, unlast_castSucc, evalKAtom]
      | cast j => simp [substY2, unlast_castSucc, evalKAtom]
  | le u v =>
    induction u using Fin.lastCases with
    | last =>
      induction v using Fin.lastCases with
      | last => simp [substY2, unlast_last, evalKAtom, LE3]
      | cast j =>
        simp only [substY2, unlast_last, unlast_castSucc, List.mem_singleton, forall_eq,
          evalKAtom, Fin.snoc_last, Fin.snoc_castSucc, In012, LE3]
        constructor
        · rintro (h | h | h) <;> simp [h]
        · rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨_, h⟩)
          · exact (h02.symm h).elim
          · exact (h12.symm h).elim
          · exact h
    | cast i =>
      induction v using Fin.lastCases with
      | last =>
        simp only [substY2, unlast_last, unlast_castSucc, List.mem_singleton, forall_eq,
          evalKAtom, Fin.snoc_last, Fin.snoc_castSucc, LE3]
        constructor
        · intro h; simp [h]
        · rintro (⟨_, h⟩ | ⟨_, h | h⟩ | ⟨h, _⟩)
          · exact (h02.symm h).elim
          · exact (h02.symm h).elim
          · exact (h12.symm h).elim
          · exact h
      | cast j => simp [substY2, unlast_castSucc, evalKAtom]
  | is0 u =>
    induction u using Fin.lastCases with
    | last => simp [substY2, unlast_last, evalKAtom, h02.symm]
    | cast i => simp [substY2, unlast_castSucc, evalKAtom]
  | is2 u =>
    induction u using Fin.lastCases with
    | last => simp [substY2, unlast_last, evalKAtom]
    | cast i => simp [substY2, unlast_castSucc, evalKAtom]
  | in012 u =>
    induction u using Fin.lastCases with
    | last => simp [substY2, unlast_last, evalKAtom, In012]
    | cast i => simp [substY2, unlast_castSucc, evalKAtom]

/-- Helper: substituting `y = d0` into a list of atoms either yields `∅` or a list of `KAtom n`. -/
private lemma kplain_of_snoc_d0 {D : Type*} {d0 d1 d2 : D} (h01 : d0 ≠ d1) (h02 : d0 ≠ d2)
    {n : ℕ} (atoms : List (KAtom (n + 1))) :
    ({ t : Fin n → D | Fin.snoc t d0 ∈ evalKAtoms d0 d1 d2 atoms } = ∅) ∨
    ∃ atoms' : List (KAtom n),
      { t : Fin n → D | Fin.snoc t d0 ∈ evalKAtoms d0 d1 d2 atoms } = evalKAtoms d0 d1 d2 atoms' := by
  by_cases hnone : ∃ a ∈ atoms, substY0 a = none
  · left
    ext t
    simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
    intro ht
    rcases hnone with ⟨a, ha, hsub⟩
    have hsp := substY0_spec h01 h02 a t
    rw [hsub] at hsp
    exact hsp (ht a ha)
  · right
    push Not at hnone
    refine ⟨atoms.flatMap (fun a => (substY0 a).getD []), ?_⟩
    ext t
    simp only [Set.mem_ofPred_eq, evalKAtoms, List.mem_flatMap]
    constructor
    · intro ht a' ⟨a, ha, ha'⟩
      have hsp := substY0_spec h01 h02 a t
      cases hsub : substY0 a with
      | none => exact (hnone a ha hsub).elim
      | some ls =>
        rw [hsub] at hsp ha'
        exact hsp.mpr (ht a ha) a' ha'
    · intro ht a ha
      have hsp := substY0_spec h01 h02 a t
      cases hsub : substY0 a with
      | none => exact (hnone a ha hsub).elim
      | some ls =>
        rw [hsub] at hsp
        refine hsp.mp fun a' ha' => ht a' ⟨a, ha, ?_⟩
        simpa [hsub] using ha'

/-- Helper: substituting `y = d2` into a list of atoms either yields `∅` or a list of `KAtom n`. -/
private lemma kplain_of_snoc_d2 {D : Type*} {d0 d1 d2 : D} (h02 : d0 ≠ d2) (h12 : d1 ≠ d2)
    {n : ℕ} (atoms : List (KAtom (n + 1))) :
    ({ t : Fin n → D | Fin.snoc t d2 ∈ evalKAtoms d0 d1 d2 atoms } = ∅) ∨
    ∃ atoms' : List (KAtom n),
      { t : Fin n → D | Fin.snoc t d2 ∈ evalKAtoms d0 d1 d2 atoms } = evalKAtoms d0 d1 d2 atoms' := by
  by_cases hnone : ∃ a ∈ atoms, substY2 a = none
  · left
    ext t
    simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
    intro ht
    rcases hnone with ⟨a, ha, hsub⟩
    have hsp := substY2_spec h02 h12 a t
    rw [hsub] at hsp
    exact hsp (ht a ha)
  · right
    push Not at hnone
    refine ⟨atoms.flatMap (fun a => (substY2 a).getD []), ?_⟩
    ext t
    simp only [Set.mem_ofPred_eq, evalKAtoms, List.mem_flatMap]
    constructor
    · intro ht a' ⟨a, ha, ha'⟩
      have hsp := substY2_spec h02 h12 a t
      cases hsub : substY2 a with
      | none => exact (hnone a ha hsub).elim
      | some ls =>
        rw [hsub] at hsp ha'
        exact hsp.mpr (ht a ha) a' ha'
    · intro ht a ha
      have hsp := substY2_spec h02 h12 a t
      cases hsub : substY2 a with
      | none => exact (hnone a ha hsub).elim
      | some ls =>
        rw [hsub] at hsp
        refine hsp.mp fun a' ha' => ht a' ⟨a, ha, ?_⟩
        simpa [hsub] using ha'

/-- Extract the atoms not mentioning `Fin.last n`. -/
private def withoutYAtom {n : ℕ} : KAtom (n + 1) → Option (KAtom n)
  | KAtom.eq u v =>
    match unlast u, unlast v with
    | some i, some j => some (KAtom.eq i j)
    | _, _ => none
  | KAtom.le u v =>
    match unlast u, unlast v with
    | some i, some j => some (KAtom.le i j)
    | _, _ => none
  | KAtom.is0 u => (unlast u).map KAtom.is0
  | KAtom.is2 u => (unlast u).map KAtom.is2
  | KAtom.in012 u => (unlast u).map KAtom.in012

private lemma withoutYAtom_sound {D : Type*} (d0 d1 d2 : D) {n : ℕ}
    (a : KAtom (n + 1)) (a' : KAtom n) (h : withoutYAtom a = some a')
    (t : Fin n → D) (b : D) :
    evalKAtom d0 d1 d2 a (Fin.snoc t b) ↔ evalKAtom d0 d1 d2 a' t := by
  cases a with
  | eq u v =>
    induction u using Fin.lastCases with
    | last => simp [withoutYAtom, unlast_last] at h
    | cast i =>
      induction v using Fin.lastCases with
      | last => simp [withoutYAtom, unlast_last, unlast_castSucc] at h
      | cast j =>
        simp [withoutYAtom, unlast_castSucc] at h
        subst h
        simp [evalKAtom]
  | le u v =>
    induction u using Fin.lastCases with
    | last => simp [withoutYAtom, unlast_last] at h
    | cast i =>
      induction v using Fin.lastCases with
      | last => simp [withoutYAtom, unlast_last, unlast_castSucc] at h
      | cast j =>
        simp [withoutYAtom, unlast_castSucc] at h
        subst h
        simp [evalKAtom]
  | is0 u =>
    induction u using Fin.lastCases with
    | last => simp [withoutYAtom, unlast_last] at h
    | cast i =>
      simp [withoutYAtom, unlast_castSucc] at h
      subst h
      simp [evalKAtom]
  | is2 u =>
    induction u using Fin.lastCases with
    | last => simp [withoutYAtom, unlast_last] at h
    | cast i =>
      simp [withoutYAtom, unlast_castSucc] at h
      subst h
      simp [evalKAtom]
  | in012 u =>
    induction u using Fin.lastCases with
    | last => simp [withoutYAtom, unlast_last] at h
    | cast i =>
      simp [withoutYAtom, unlast_castSucc] at h
      subst h
      simp [evalKAtom]

/-- Helper for Subcase 1a: if every fiber has at most one element `b₀(t)` and `Φ ≠ ∅`, then
`existsMaxOneSet posOnly Φ = { t | Fin.snoc t (b₀ t) ∈ Φ }`. -/
private lemma existsMaxOneSet_of_unique_candidate {D : Type*} [Fintype D]
    (posOnly : Bool) {n : ℕ} {Φ : Set (Fin (n + 1) → D)} (hne : Φ.Nonempty)
    (b₀ : (Fin n → D) → D)
    (huniq : ∀ t b, Fin.snoc t b ∈ Φ → b = b₀ t) :
    existsMaxOneSet posOnly Φ = { t | Fin.snoc t (b₀ t) ∈ Φ } := by
  have hcard : ∀ t, fiberCardOne Φ t = if Fin.snoc t (b₀ t) ∈ Φ then 1 else 0 := by
    intro t
    unfold fiberCardOne
    by_cases ht : Fin.snoc t (b₀ t) ∈ Φ
    · simp only [ht, ↓reduceIte]
      refine Fintype.card_eq_one_iff.mpr ⟨⟨b₀ t, ht⟩, fun ⟨b, hb⟩ => Subtype.ext (huniq t b hb)⟩
    · simp only [ht, ↓reduceIte]
      refine Fintype.card_eq_zero_iff.mpr ⟨fun ⟨b, hb⟩ => ht (huniq t b hb ▸ hb)⟩
  have hmax : maxFiberOne Φ = 1 := by
    apply le_antisymm
    · rw [maxFiberOne_le_iff]
      intro t; rw [hcard t]; split_ifs <;> omega
    · rcases hne with ⟨w, hw⟩
      have hsnoc : Fin.snoc (Fin.init w) (w (Fin.last n)) = w := Fin.snoc_init_self w
      have hb : w (Fin.last n) = b₀ (Fin.init w) := huniq _ _ (hsnoc.symm ▸ hw)
      have hmem : Fin.snoc (Fin.init w) (b₀ (Fin.init w)) ∈ Φ := by rwa [← hb, hsnoc]
      have h1 : fiberCardOne Φ (Fin.init w) = 1 := by rw [hcard]; simp [hmem]
      calc 1 = fiberCardOne Φ (Fin.init w) := h1.symm
        _ ≤ maxFiberOne Φ := fiberCardOne_le_max Φ _
  ext t
  simp only [existsMaxOneSet, Set.mem_ofPred_eq, hcard t, hmax]
  by_cases ht : Fin.snoc t (b₀ t) ∈ Φ <;> simp [ht]

/-- Cardinality of a subset `S ⊆ {d0, d1, d2}` for pairwise distinct `d0, d1, d2`. -/
private lemma card_subset_three {D : Type*} [Fintype D] {d0 d1 d2 : D}
    (h01 : d0 ≠ d1) (h02 : d0 ≠ d2) (h12 : d1 ≠ d2)
    (P : D → Prop) (hsub : ∀ b, P b → In012 d0 d1 d2 b) :
    Fintype.card { b : D // P b } =
      (if P d0 then 1 else 0) + (if P d1 then 1 else 0) + (if P d2 then 1 else 0) := by
  have heq : Finset.univ.filter (fun b : D => P b) =
      ({d0, d1, d2} : Finset D).filter (fun b => P b) := by
    ext b
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
      Finset.mem_singleton]
    exact ⟨fun hp => ⟨hsub b hp, hp⟩, fun ⟨_, hp⟩ => hp⟩
  rw [Fintype.card_subtype, heq]
  have hnot0 : d0 ∉ ({d1, d2} : Finset D) := by simp [h01, h02]
  have hnot1 : d1 ∉ ({d2} : Finset D) := by simp [h12]
  rw [Finset.filter_insert, Finset.filter_insert, Finset.filter_singleton]
  split_ifs with h0 h1 h2
  all_goals
    simp [hnot0, hnot1, h01, h02]

/-- **Lemma 1.2(2) (`PROOF.md`, §3):**
`𝒦 = KPlain d0 d1 d2` is a max-existential co-clone under both conventions (`posOnly : Bool`). -/
theorem isMaxExistCoClone_KPlain {D : Type*} [Fintype D] (posOnly : Bool)
    {d0 d1 d2 : D} (h01 : d0 ≠ d1) (h02 : d0 ≠ d2) (h12 : d1 ≠ d2) :
    IsMaxExistCoClone posOnly (KPlain d0 d1 d2) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- `eqRel D ∈ KPlain`
    right
    refine ⟨[KAtom.eq 0 1], ?_⟩
    ext t
    simp [eqRel, evalKAtoms, evalKAtom]
  · -- `reindexRel`
    intro R r' hr' σ hR
    rcases hR with hemp | ⟨atoms, hat⟩
    · left
      ext t
      simp [hemp]
    · right
      refine ⟨atoms.map (mapKAtom σ), ?_⟩
      ext t
      simp only [hat, evalKAtoms, Set.mem_ofPred_eq, List.mem_map]
      constructor
      · rintro h a' ⟨a, ha, rfl⟩
        exact (evalKAtom_map d0 d1 d2 σ a t).mpr (h a ha)
      · intro h a ha
        exact (evalKAtom_map d0 d1 d2 σ a t).mp (h (mapKAtom σ a) ⟨a, ha, rfl⟩)
  · -- `conjRel`
    intro R₁ R₂ h hR₁ hR₂
    rcases hR₁ with hemp₁ | ⟨at₁, hat₁⟩
    · left
      ext t; simp [hemp₁]
    · rcases hR₂ with hemp₂ | ⟨at₂, hat₂⟩
      · left
        ext t; simp [hemp₂]
      · right
        refine ⟨at₁ ++ at₂.map (mapKAtom (Fin.cast h.symm)), ?_⟩
        ext t
        simp only [hat₁, hat₂, Set.mem_inter_iff, evalKAtoms, Set.mem_ofPred_eq,
          List.mem_append, List.mem_map]
        constructor
        · rintro ⟨h₁, h₂⟩ a (ha | ⟨a₂, ha₂, rfl⟩)
          · exact h₁ a ha
          · exact (evalKAtom_map d0 d1 d2 (Fin.cast h.symm) a₂ t).mpr (h₂ a₂ ha₂)
        · intro hall
          refine ⟨fun a ha => hall a (Or.inl ha), fun a₂ ha₂ => ?_⟩
          exact (evalKAtom_map d0 d1 d2 (Fin.cast h.symm) a₂ t).mp
            (hall _ (Or.inr ⟨a₂, ha₂, rfl⟩))
  · -- `existsMaxOne`
    intro n hn Φ hΦ
    -- Case 0: Φ = ∅
    by_cases hne : Φ.Nonempty
    swap
    · have hemp : Φ = ∅ := Set.not_nonempty_iff_eq_empty.mp hne
      subst hemp
      have hcard0 : ∀ t : Fin n → D, fiberCardOne (∅ : Set (Fin (n + 1) → D)) t = 0 := by
        intro t
        unfold fiberCardOne
        exact card_eq_zero_of_not (fun ⟨_, hb⟩ => hb)
      have hmax0 : maxFiberOne (∅ : Set (Fin (n + 1) → D)) = 0 := by
        apply Nat.le_zero.mp
        rw [maxFiberOne_le_iff]
        intro t; rw [hcard0 t]
      cases posOnly
      · right
        refine ⟨[], ?_⟩
        ext t
        simp [existsMaxOneSet, hcard0, hmax0, evalKAtoms]
      · left
        ext t
        simp [existsMaxOneSet, hmax0]
    -- Case 1: Φ ≠ ∅
    rcases hΦ with hemp | ⟨atoms, hΦeq⟩
    · dsimp only at hemp
      exfalso
      rcases hne with ⟨w, hw⟩
      rw [hemp] at hw
      exact hw
    dsimp only at hΦeq
    -- Subcase 1a: y appears in eq (last n) (castSucc i) / eq (castSucc i) (last n) / is0 (last n) / is2 (last n)
    by_cases hEqVar : ∃ i₀ : Fin n,
        KAtom.eq (Fin.last n) i₀.castSucc ∈ atoms ∨ KAtom.eq i₀.castSucc (Fin.last n) ∈ atoms
    · rcases hEqVar with ⟨i₀, hi₀⟩
      have huniq : ∀ t b, Fin.snoc t b ∈ Φ → b = t i₀ := by
        intro t b hb
        rw [hΦeq] at hb
        rcases hi₀ with h | h
        · simpa [evalKAtom] using hb _ h
        · simpa [evalKAtom] using (hb _ h).symm
      rw [existsMaxOneSet_of_unique_candidate posOnly hne (fun t => t i₀) huniq]
      right
      refine ⟨atoms.map (substYVar i₀), ?_⟩
      ext t
      simp only [Set.mem_ofPred_eq, hΦeq, evalKAtoms, List.mem_map]
      constructor
      · rintro ht a' ⟨a, ha, rfl⟩
        exact (evalKAtom_substYVar d0 d1 d2 i₀ a t).mpr (ht a ha)
      · intro ht a ha
        exact (evalKAtom_substYVar d0 d1 d2 i₀ a t).mp (ht _ ⟨a, ha, rfl⟩)
    by_cases hIs0 : KAtom.is0 (Fin.last n) ∈ atoms
    · have huniq : ∀ t b, Fin.snoc t b ∈ Φ → b = d0 := by
        intro t b hb
        rw [hΦeq] at hb
        simpa [evalKAtom] using hb _ hIs0
      rw [existsMaxOneSet_of_unique_candidate posOnly hne (fun _ => d0) huniq, hΦeq]
      exact kplain_of_snoc_d0 h01 h02 atoms
    by_cases hIs2 : KAtom.is2 (Fin.last n) ∈ atoms
    · have huniq : ∀ t b, Fin.snoc t b ∈ Φ → b = d2 := by
        intro t b hb
        rw [hΦeq] at hb
        simpa [evalKAtom] using hb _ hIs2
      rw [existsMaxOneSet_of_unique_candidate posOnly hne (fun _ => d2) huniq, hΦeq]
      exact kplain_of_snoc_d2 h02 h12 atoms
    -- Extract Φ₀ = atoms not mentioning y
    set atoms0 : List (KAtom n) := atoms.filterMap withoutYAtom
    -- Subcase 1b vs 1c: does y appear in LE(y, x_i) or LE(x_j, y)?
    by_cases hHasLE : (∃ i : Fin n, KAtom.le (Fin.last n) i.castSucc ∈ atoms) ∨
                      (∃ j : Fin n, KAtom.le j.castSucc (Fin.last n) ∈ atoms)
    swap
    · -- Subcase 1b: no LE(y, x_i) or LE(x_j, y); only atoms touching y are eq(y,y), in012(y), le(y,y).
      push Not at hHasLE hEqVar
      have hRestr := KAtom.in012 (Fin.last n) ∈ atoms ∨ KAtom.le (Fin.last n) (Fin.last n) ∈ atoms
      have hsnoc_iff : ∀ (t : Fin n → D) (b : D),
          Fin.snoc t b ∈ Φ ↔
            t ∈ evalKAtoms d0 d1 d2 atoms0 ∧
            ((KAtom.in012 (Fin.last n) ∈ atoms ∨ KAtom.le (Fin.last n) (Fin.last n) ∈ atoms) →
              In012 d0 d1 d2 b) := by
        intro t b
        rw [hΦeq]
        constructor
        · intro ht
          refine ⟨fun a' ha' => ?_, fun h012 => ?_⟩
          · simp only [atoms0, List.mem_filterMap] at ha'
            rcases ha' with ⟨a, ha, hw⟩
            exact (withoutYAtom_sound d0 d1 d2 a a' hw t b).mp (ht a ha)
          · rcases h012 with h | h
            · simpa [evalKAtom] using ht _ h
            · have hle := ht _ h
              simp only [evalKAtom, Fin.snoc_last, LE3] at hle
              rcases hle with ⟨hb, _⟩ | ⟨hb, _⟩ | ⟨hb, _⟩
              · exact Or.inl hb
              · exact Or.inr (Or.inl hb)
              · exact Or.inr (Or.inr hb)
        · rintro ⟨ht0, hb012⟩ a ha
          cases a with
          | eq u v =>
            induction u using Fin.lastCases with
            | last =>
              induction v using Fin.lastCases with
              | last => simp [evalKAtom]
              | cast j => exact ((hEqVar j).1 ha).elim
            | cast i =>
              induction v using Fin.lastCases with
              | last => exact ((hEqVar i).2 ha).elim
              | cast j =>
                have hmem : KAtom.eq i j ∈ atoms0 := by
                  simp only [atoms0, List.mem_filterMap]
                  exact ⟨KAtom.eq i.castSucc j.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
                simpa [evalKAtom] using ht0 _ hmem
          | le u v =>
            induction u using Fin.lastCases with
            | last =>
              induction v using Fin.lastCases with
              | last =>
                have h := hb012 (Or.inr ha)
                simp only [evalKAtom, Fin.snoc_last, LE3]
                rcases h with rfl | rfl | rfl <;> simp
              | cast j => exact (hHasLE.1 j ha).elim
            | cast i =>
              induction v using Fin.lastCases with
              | last => exact (hHasLE.2 i ha).elim
              | cast j =>
                have hmem : KAtom.le i j ∈ atoms0 := by
                  simp only [atoms0, List.mem_filterMap]
                  exact ⟨KAtom.le i.castSucc j.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
                simpa [evalKAtom] using ht0 _ hmem
          | is0 u =>
            induction u using Fin.lastCases with
            | last => exact (hIs0 ha).elim
            | cast i =>
              have hmem : KAtom.is0 i ∈ atoms0 := by
                simp only [atoms0, List.mem_filterMap]
                exact ⟨KAtom.is0 i.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
              simpa [evalKAtom] using ht0 _ hmem
          | is2 u =>
            induction u using Fin.lastCases with
            | last => exact (hIs2 ha).elim
            | cast i =>
              have hmem : KAtom.is2 i ∈ atoms0 := by
                simp only [atoms0, List.mem_filterMap]
                exact ⟨KAtom.is2 i.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
              simpa [evalKAtom] using ht0 _ hmem
          | in012 u =>
            induction u using Fin.lastCases with
            | last =>
              simpa [evalKAtom] using hb012 (Or.inl ha)
            | cast i =>
              have hmem : KAtom.in012 i ∈ atoms0 := by
                simp only [atoms0, List.mem_filterMap]
                exact ⟨KAtom.in012 i.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
              simpa [evalKAtom] using ht0 _ hmem
      set c := Fintype.card { b : D //
        (KAtom.in012 (Fin.last n) ∈ atoms ∨ KAtom.le (Fin.last n) (Fin.last n) ∈ atoms) →
          In012 d0 d1 d2 b }
      have hc_pos : 0 < c := by
        exact Fintype.card_pos_iff.mpr ⟨⟨d0, fun _ => Or.inl rfl⟩⟩
      have hcard : ∀ t, fiberCardOne Φ t = if t ∈ evalKAtoms d0 d1 d2 atoms0 then c else 0 := by
        intro t
        unfold fiberCardOne
        by_cases ht : t ∈ evalKAtoms d0 d1 d2 atoms0
        · simp only [ht, ↓reduceIte]
          refine Fintype.card_congr ?_
          exact
            { toFun := fun ⟨b, hb⟩ => ⟨b, ((hsnoc_iff t b).mp hb).2⟩
              invFun := fun ⟨b, hb⟩ => ⟨b, (hsnoc_iff t b).mpr ⟨ht, hb⟩⟩
              left_inv := fun _ => rfl
              right_inv := fun _ => rfl }
        · simp only [ht, ↓reduceIte]
          refine Fintype.card_eq_zero_iff.mpr ⟨fun ⟨b, hb⟩ => ht ((hsnoc_iff t b).mp hb).1⟩
      have hne0 : ∃ t₀, t₀ ∈ evalKAtoms d0 d1 d2 atoms0 := by
        rcases hne with ⟨w, hw⟩
        have hsnoc : Fin.snoc (Fin.init w) (w (Fin.last n)) = w := Fin.snoc_init_self w
        exact ⟨Fin.init w, ((hsnoc_iff _ _).mp (hsnoc.symm ▸ hw)).1⟩
      have hmax : maxFiberOne Φ = c := by
        apply le_antisymm
        · rw [maxFiberOne_le_iff]
          intro t; rw [hcard t]; split_ifs <;> omega
        · rcases hne0 with ⟨t₀, ht₀⟩
          calc c = fiberCardOne Φ t₀ := by rw [hcard t₀]; simp [ht₀]
            _ ≤ maxFiberOne Φ := fiberCardOne_le_max Φ t₀
      right
      refine ⟨atoms0, ?_⟩
      ext t
      simp only [existsMaxOneSet, Set.mem_ofPred_eq, hcard t, hmax]
      by_cases ht : t ∈ evalKAtoms d0 d1 d2 atoms0
      · simp [ht, hc_pos]
      · simp [ht, hc_pos.ne]
    -- Subcase 1c: y appears in at least one LE(y, x_i) or LE(x_j, y)
    · push Not at hEqVar
      set IL : List (Fin n) := (List.finRange n).filter (fun i => decide (KAtom.le (Fin.last n) i.castSucc ∈ atoms))
      set IU : List (Fin n) := (List.finRange n).filter (fun j => decide (KAtom.le j.castSucc (Fin.last n) ∈ atoms))
      have hmemIL : ∀ i : Fin n, i ∈ IL ↔ KAtom.le (Fin.last n) i.castSucc ∈ atoms := by
        intro i; simp [IL]
      have hmemIU : ∀ j : Fin n, j ∈ IU ↔ KAtom.le j.castSucc (Fin.last n) ∈ atoms := by
        intro j; simp [IU]
      set atomsEx : List (KAtom n) :=
        atoms0 ++ (IL ++ IU).map KAtom.in012 ++
          (IL.flatMap fun i => IU.map fun j => KAtom.le j i)
      have hEx_iff : ∀ t : Fin n → D,
          t ∈ evalKAtoms d0 d1 d2 atomsEx ↔
            t ∈ evalKAtoms d0 d1 d2 atoms0 ∧
            (∀ i ∈ IL, In012 d0 d1 d2 (t i)) ∧
            (∀ j ∈ IU, In012 d0 d1 d2 (t j)) ∧
            (∀ i ∈ IL, ∀ j ∈ IU, LE3 d0 d1 d2 (t j) (t i)) := by
        intro t
        simp only [atomsEx, evalKAtoms, Set.mem_ofPred_eq, List.mem_append, List.mem_map,
          List.mem_flatMap]
        constructor
        · intro h
          refine ⟨fun a ha => h a (Or.inl (Or.inl ha)),
            fun i hi => by simpa [evalKAtom] using h _ (Or.inl (Or.inr ⟨i, Or.inl hi, rfl⟩)),
            fun j hj => by simpa [evalKAtom] using h _ (Or.inl (Or.inr ⟨j, Or.inr hj, rfl⟩)),
            fun i hi j hj => by simpa [evalKAtom] using h _ (Or.inr ⟨i, hi, j, hj, rfl⟩)⟩
        · rintro ⟨h0, hL, hU, hLU⟩ a ((ha | ⟨k, hk | hk, rfl⟩) | ⟨i, hi, j, hj, rfl⟩)
          · exact h0 a ha
          · exact hL k hk
          · exact hU k hk
          · exact hLU i hi j hj
      have hsnoc_iff : ∀ (t : Fin n → D) (b : D),
          Fin.snoc t b ∈ Φ ↔
            t ∈ evalKAtoms d0 d1 d2 atoms0 ∧
            In012 d0 d1 d2 b ∧
            (∀ i ∈ IL, LE3 d0 d1 d2 b (t i)) ∧
            (∀ j ∈ IU, LE3 d0 d1 d2 (t j) b) := by
        intro t b
        rw [hΦeq]
        constructor
        · intro ht
          refine ⟨fun a' ha' => ?_, ?_, fun i hi => ?_, fun j hj => ?_⟩
          · simp only [atoms0, List.mem_filterMap] at ha'
            rcases ha' with ⟨a, ha, hw⟩
            exact (withoutYAtom_sound d0 d1 d2 a a' hw t b).mp (ht a ha)
          · rcases hHasLE with ⟨i, hi⟩ | ⟨j, hj⟩
            · have h := ht _ hi
              simp only [evalKAtom, Fin.snoc_last, Fin.snoc_castSucc, LE3] at h
              rcases h with ⟨hb, _⟩ | ⟨hb, _⟩ | ⟨hb, _⟩ <;> simp [In012, hb]
            · have h := ht _ hj
              simp only [evalKAtom, Fin.snoc_last, Fin.snoc_castSucc, LE3] at h
              rcases h with ⟨_, hb⟩ | ⟨_, hb | hb⟩ | ⟨_, hb | hb | hb⟩ <;> simp [In012, hb]
          · simpa [evalKAtom] using ht _ ((hmemIL i).mp hi)
          · simpa [evalKAtom] using ht _ ((hmemIU j).mp hj)
        · rintro ⟨ht0, hb012, hL, hU⟩ a ha
          cases a with
          | eq u v =>
            induction u using Fin.lastCases with
            | last =>
              induction v using Fin.lastCases with
              | last => simp [evalKAtom]
              | cast j => exact ((hEqVar j).1 ha).elim
            | cast i =>
              induction v using Fin.lastCases with
              | last => exact ((hEqVar i).2 ha).elim
              | cast j =>
                have hmem : KAtom.eq i j ∈ atoms0 := by
                  simp only [atoms0, List.mem_filterMap]
                  exact ⟨KAtom.eq i.castSucc j.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
                simpa [evalKAtom] using ht0 _ hmem
          | le u v =>
            induction u using Fin.lastCases with
            | last =>
              induction v using Fin.lastCases with
              | last =>
                simp only [evalKAtom, Fin.snoc_last, LE3]
                rcases hb012 with rfl | rfl | rfl <;> simp
              | cast j =>
                simpa [evalKAtom] using hL j ((hmemIL j).mpr ha)
            | cast i =>
              induction v using Fin.lastCases with
              | last =>
                simpa [evalKAtom] using hU i ((hmemIU i).mpr ha)
              | cast j =>
                have hmem : KAtom.le i j ∈ atoms0 := by
                  simp only [atoms0, List.mem_filterMap]
                  exact ⟨KAtom.le i.castSucc j.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
                simpa [evalKAtom] using ht0 _ hmem
          | is0 u =>
            induction u using Fin.lastCases with
            | last => exact (hIs0 ha).elim
            | cast i =>
              have hmem : KAtom.is0 i ∈ atoms0 := by
                simp only [atoms0, List.mem_filterMap]
                exact ⟨KAtom.is0 i.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
              simpa [evalKAtom] using ht0 _ hmem
          | is2 u =>
            induction u using Fin.lastCases with
            | last => exact (hIs2 ha).elim
            | cast i =>
              have hmem : KAtom.is2 i ∈ atoms0 := by
                simp only [atoms0, List.mem_filterMap]
                exact ⟨KAtom.is2 i.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
              simpa [evalKAtom] using ht0 _ hmem
          | in012 u =>
            induction u using Fin.lastCases with
            | last => simpa [evalKAtom] using hb012
            | cast i =>
              have hmem : KAtom.in012 i ∈ atoms0 := by
                simp only [atoms0, List.mem_filterMap]
                exact ⟨KAtom.in012 i.castSucc, ha, by simp [withoutYAtom, unlast_castSucc]⟩
              simpa [evalKAtom] using ht0 _ hmem
      -- Transitivity of LE3
      have hLE_trans : ∀ {x y z : D}, LE3 d0 d1 d2 x y → LE3 d0 d1 d2 y z → LE3 d0 d1 d2 x z := by
        intro x y z hxy hyz
        rcases hxy with ⟨rfl, rfl⟩ | ⟨rfl, rfl | rfl⟩ | ⟨rfl, rfl | rfl | rfl⟩ <;>
        rcases hyz with ⟨h1, rfl⟩ | ⟨h1, rfl | rfl⟩ | ⟨h1, rfl | rfl | rfl⟩
        all_goals
          first | (simp [LE3]; done) | exact (h01 h1).elim |
                  exact (h02 h1).elim | exact (h12 h1).elim
      -- If a ∉ Φ_ex, fiberCardOne Φ a = 0
      have hnotEx_zero : ∀ t, t ∉ evalKAtoms d0 d1 d2 atomsEx → fiberCardOne Φ t = 0 := by
        intro t ht
        unfold fiberCardOne
        refine Fintype.card_eq_zero_iff.mpr ⟨fun ⟨b, hb⟩ => ?_⟩
        rcases (hsnoc_iff t b).mp hb with ⟨ht0, _, hL, hU⟩
        apply ht
        rw [hEx_iff]
        refine ⟨ht0, fun i hi => ?_, fun j hj => ?_, fun i hi j hj => hLE_trans (hU j hj) (hL i hi)⟩
        · rcases hL i hi with ⟨_, h⟩ | ⟨_, h | h⟩ | ⟨_, h | h | h⟩ <;> simp [In012, h]
        · rcases hU j hj with ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ <;> simp [In012, h]
      -- Characterize d0, d1, d2 membership in fiber for t ∈ Φ_ex
      have hd0_mem : ∀ t, t ∈ evalKAtoms d0 d1 d2 atomsEx →
          (Fin.snoc t d0 ∈ Φ ↔ ∀ i ∈ IL, t i = d0) := by
        intro t ht
        rcases (hEx_iff t).mp ht with ⟨ht0, _, hU, _⟩
        rw [hsnoc_iff]
        constructor
        · rintro ⟨_, _, hL, _⟩ i hi
          rcases hL i hi with ⟨_, h⟩ | ⟨h, _⟩ | ⟨h, _⟩
          · exact h
          · exact (h01 h).elim
          · exact (h02 h).elim
        · intro hall
          refine ⟨ht0, Or.inl rfl, fun i hi => Or.inl ⟨rfl, hall i hi⟩, fun j hj => ?_⟩
          rcases hU j hj with h | h | h <;> simp [LE3, h]
      have hd2_mem : ∀ t, t ∈ evalKAtoms d0 d1 d2 atomsEx →
          (Fin.snoc t d2 ∈ Φ ↔ ∀ j ∈ IU, t j = d2) := by
        intro t ht
        rcases (hEx_iff t).mp ht with ⟨ht0, hL, _, _⟩
        rw [hsnoc_iff]
        constructor
        · rintro ⟨_, _, _, hU⟩ j hj
          rcases hU j hj with ⟨_, h⟩ | ⟨_, h | h⟩ | ⟨h, _⟩
          · exact (h02.symm h).elim
          · exact (h02.symm h).elim
          · exact (h12.symm h).elim
          · exact h
        · intro hall
          refine ⟨ht0, Or.inr (Or.inr rfl), fun i hi => ?_,
            fun j hj => Or.inr (Or.inr ⟨hall j hj, Or.inr (Or.inr rfl)⟩)⟩
          rcases hL i hi with h | h | h <;> simp [LE3, h]
      have hd1_mem : ∀ t, t ∈ evalKAtoms d0 d1 d2 atomsEx →
          (Fin.snoc t d1 ∈ Φ ↔
            (∀ i ∈ IL, t i = d0 ∨ t i = d1) ∧ (∀ j ∈ IU, t j = d1 ∨ t j = d2)) := by
        intro t ht
        rcases (hEx_iff t).mp ht with ⟨ht0, _, _, _⟩
        rw [hsnoc_iff]
        constructor
        · rintro ⟨_, _, hL, hU⟩
          refine ⟨fun i hi => ?_, fun j hj => ?_⟩
          · rcases hL i hi with ⟨h, _⟩ | ⟨_, h⟩ | ⟨h, _⟩
            · exact (h01.symm h).elim
            · exact h
            · exact (h12 h).elim
          · rcases hU j hj with ⟨_, h⟩ | ⟨h, _⟩ | ⟨h, _⟩
            · exact (h01.symm h).elim
            · exact Or.inl h
            · exact Or.inr h
        · rintro ⟨hL, hU⟩
          refine ⟨ht0, Or.inr (Or.inl rfl), fun i hi => Or.inr (Or.inl ⟨rfl, hL i hi⟩),
            fun j hj => ?_⟩
          rcases hU j hj with h | h <;> simp [LE3, h]
      -- For t ∈ Φ_ex, fiberCardOne Φ t ∈ {1, 2, 3}
      have hcard_formula : ∀ t,
          fiberCardOne Φ t =
            (if Fin.snoc t d0 ∈ Φ then 1 else 0) +
            (if Fin.snoc t d1 ∈ Φ then 1 else 0) +
            (if Fin.snoc t d2 ∈ Φ then 1 else 0) := by
        intro t
        unfold fiberCardOne
        exact card_subset_three h01 h02 h12 _ (fun b hb => ((hsnoc_iff t b).mp hb).2.1)
      have hEx_pos : ∀ t, t ∈ evalKAtoms d0 d1 d2 atomsEx → 1 ≤ fiberCardOne Φ t := by
        intro t ht
        rw [hcard_formula t]
        by_cases h0 : Fin.snoc t d0 ∈ Φ
        · simp only [h0, ↓reduceIte]; omega
        · by_cases h2 : Fin.snoc t d2 ∈ Φ
          · simp only [h2, ↓reduceIte]; omega
          · have h1 : Fin.snoc t d1 ∈ Φ := by
              rw [hd1_mem t ht]
              rcases (hEx_iff t).mp ht with ⟨_, hL, hU, hLU⟩
              rw [hd0_mem t ht] at h0
              rw [hd2_mem t ht] at h2
              push Not at h0 h2
              rcases h0 with ⟨i₀, hi₀, hti₀⟩
              rcases h2 with ⟨j₀, hj₀, htj₀⟩
              constructor
              · intro i hi
                rcases hL i hi with h | h | h
                · exact Or.inl h
                · exact Or.inr h
                · exfalso
                  have hle := hLU i hi j₀ hj₀
                  rw [h] at hle
                  rcases hle with ⟨_, hc⟩ | ⟨_, hc | hc⟩ | ⟨hj2, _⟩
                  · exact h02.symm hc
                  · exact h02.symm hc
                  · exact h12.symm hc
                  · exact htj₀ hj2
              · intro j hj
                rcases hU j hj with h | h | h
                · exfalso
                  have hle := hLU i₀ hi₀ j hj
                  rw [h] at hle
                  rcases hle with ⟨_, hi0⟩ | ⟨hc, _⟩ | ⟨hc, _⟩
                  · exact hti₀ hi0
                  · exact h01 hc
                  · exact h02 hc
                · exact Or.inl h
                · exact Or.inr h
            simp only [h1, ↓reduceIte]; omega
      -- Key claim: maxFiberOne Φ ≠ 2!
      have hmax_ne_2 : maxFiberOne Φ ≠ 2 := by
        intro hmax2
        have : Nonempty D := ⟨d0⟩
        obtain ⟨t, ht_eq⟩ := exists_attaining_maxFiberOne Φ
        rw [hmax2] at ht_eq
        have htEx : t ∈ evalKAtoms d0 d1 d2 atomsEx := by
          by_contra hnot
          have := hnotEx_zero t hnot
          omega
        rw [hcard_formula t] at ht_eq
        have h02_imp_1 : Fin.snoc t d0 ∈ Φ → Fin.snoc t d2 ∈ Φ → Fin.snoc t d1 ∈ Φ := by
          intro h0 h2
          rw [hd1_mem t htEx]
          exact ⟨fun i hi => Or.inl ((hd0_mem t htEx).mp h0 i hi),
                 fun j hj => Or.inr ((hd2_mem t htEx).mp h2 j hj)⟩
        by_cases h0 : Fin.snoc t d0 ∈ Φ
        · by_cases h2 : Fin.snoc t d2 ∈ Φ
          · have h1 := h02_imp_1 h0 h2
            simp [h0, h1, h2] at ht_eq
          · have h1 : Fin.snoc t d1 ∈ Φ := by
              by_contra h1
              simp [h0, h1, h2] at ht_eq
            -- [0, 1] case: apply g2 to get fiber size 3!
            let t' : Fin n → D := fun k => g2 d1 d2 (t k)
            have ht'Ex : t' ∈ evalKAtoms d0 d1 d2 atomsEx := evalKAtoms_g2 h01 h12 htEx
            have ht'0 : Fin.snoc t' d0 ∈ Φ := by
              rw [hd0_mem t' ht'Ex]
              intro i hi
              have hti := (hd0_mem t htEx).mp h0 i hi
              simp [t', g2, hti, h01]
            have ht'2 : Fin.snoc t' d2 ∈ Φ := by
              rw [hd2_mem t' ht'Ex]
              intro j hj
              rcases ((hd1_mem t htEx).mp h1).2 j hj with htj | htj <;> simp [t', g2, htj, h12.symm]
            have ht'1 : Fin.snoc t' d1 ∈ Φ := by
              rw [hd1_mem t' ht'Ex]
              exact ⟨fun i hi => Or.inl ((hd0_mem t' ht'Ex).mp ht'0 i hi),
                     fun j hj => Or.inr ((hd2_mem t' ht'Ex).mp ht'2 j hj)⟩
            have hcard3 : fiberCardOne Φ t' = 3 := by
              rw [hcard_formula t']; simp [ht'0, ht'1, ht'2]
            have hle := fiberCardOne_le_max Φ t'
            omega
        · have h1 : Fin.snoc t d1 ∈ Φ := by
            by_contra h1
            by_cases h2 : Fin.snoc t d2 ∈ Φ <;> simp [h0, h1, h2] at ht_eq
          have h2 : Fin.snoc t d2 ∈ Φ := by
            by_contra h2
            simp [h0, h1, h2] at ht_eq
          -- [1, 2] case: apply g0 to get fiber size 3!
          let t' : Fin n → D := fun k => g0 d0 d1 (t k)
          have ht'Ex : t' ∈ evalKAtoms d0 d1 d2 atomsEx := evalKAtoms_g0 h01 h12 htEx
          have ht'0 : Fin.snoc t' d0 ∈ Φ := by
            rw [hd0_mem t' ht'Ex]
            intro i hi
            rcases ((hd1_mem t htEx).mp h1).1 i hi with hti | hti <;> simp [t', g0, hti, h01]
          have ht'2 : Fin.snoc t' d2 ∈ Φ := by
            rw [hd2_mem t' ht'Ex]
            intro j hj
            have htj := (hd2_mem t htEx).mp h2 j hj
            simp [t', g0, htj, h12.symm]
          have ht'1 : Fin.snoc t' d1 ∈ Φ := by
            rw [hd1_mem t' ht'Ex]
            exact ⟨fun i hi => Or.inl ((hd0_mem t' ht'Ex).mp ht'0 i hi),
                   fun j hj => Or.inr ((hd2_mem t' ht'Ex).mp ht'2 j hj)⟩
          have hcard3 : fiberCardOne Φ t' = 3 := by
            rw [hcard_formula t']; simp [ht'0, ht'1, ht'2]
          have hle := fiberCardOne_le_max Φ t'
          omega
      -- Establish maxFiberOne Φ ∈ {1, 3}
      have hmax_le_3 : maxFiberOne Φ ≤ 3 := by
        rw [maxFiberOne_le_iff]
        intro t; rw [hcard_formula t]; split_ifs <;> omega
      have hmax_pos : 1 ≤ maxFiberOne Φ := by
        rcases hne with ⟨w, hw⟩
        have hsnoc : Fin.snoc (Fin.init w) (w (Fin.last n)) = w := Fin.snoc_init_self w
        have h1 : 1 ≤ fiberCardOne Φ (Fin.init w) :=
          Fintype.card_pos_iff.mpr ⟨⟨w (Fin.last n), hsnoc.symm ▸ hw⟩⟩
        exact le_trans h1 (fiberCardOne_le_max Φ _)
      have h13 : maxFiberOne Φ = 1 ∨ maxFiberOne Φ = 3 := by omega
      rcases h13 with hmax1 | hmax3
      · -- M_Φ = 1: existsMaxOneSet = Φ_ex
        right
        refine ⟨atomsEx, ?_⟩
        ext t
        simp only [existsMaxOneSet, Set.mem_ofPred_eq, hmax1]
        constructor
        · rintro ⟨hfc, _⟩
          by_contra hnot
          have := hnotEx_zero t hnot
          omega
        · intro ht
          have h1 := hEx_pos t ht
          have hle := fiberCardOne_le_max Φ t
          rw [hmax1] at hle
          exact ⟨by omega, fun _ => by omega⟩
      · -- M_Φ = 3: existsMaxOneSet = Φ_ex ∧ (∀ i ∈ IL, x_i = d0) ∧ (∀ j ∈ IU, x_j = d2)
        right
        refine ⟨atomsEx ++ IL.map KAtom.is0 ++ IU.map KAtom.is2, ?_⟩
        ext t
        simp only [existsMaxOneSet, Set.mem_ofPred_eq, hmax3, evalKAtoms, List.mem_append,
          List.mem_map]
        constructor
        · rintro ⟨hfc, _⟩
          have htEx : t ∈ evalKAtoms d0 d1 d2 atomsEx := by
            by_contra hnot
            have := hnotEx_zero t hnot
            omega
          rw [hcard_formula t] at hfc
          have h0 : Fin.snoc t d0 ∈ Φ := by
            by_contra h0; split_ifs at hfc <;> omega
          have h2 : Fin.snoc t d2 ∈ Φ := by
            by_contra h2; split_ifs at hfc <;> omega
          rintro a ((ha | ⟨i, hi, rfl⟩) | ⟨j, hj, rfl⟩)
          · exact htEx a ha
          · exact (hd0_mem t htEx).mp h0 i hi
          · exact (hd2_mem t htEx).mp h2 j hj
        · intro hall
          have htEx : t ∈ evalKAtoms d0 d1 d2 atomsEx :=
            fun a ha => hall a (Or.inl (Or.inl ha))
          have h0 : Fin.snoc t d0 ∈ Φ :=
            (hd0_mem t htEx).mpr fun i hi => hall _ (Or.inl (Or.inr ⟨i, hi, rfl⟩))
          have h2 : Fin.snoc t d2 ∈ Φ :=
            (hd2_mem t htEx).mpr fun j hj => hall _ (Or.inr ⟨j, hj, rfl⟩)
          have h1 : Fin.snoc t d1 ∈ Φ :=
            (hd1_mem t htEx).mpr ⟨fun i hi => Or.inl ((hd0_mem t htEx).mp h0 i hi),
                                   fun j hj => Or.inr ((hd2_mem t htEx).mp h2 j hj)⟩
          refine ⟨?_, fun _ => by omega⟩
          rw [hcard_formula t]
          simp [h0, h1, h2]

/-- **Lemma 1.2(3) (`PROOF.md`, §3):**
`U = {d1, d2} ∉ ⟨{LE_D}⟩_{max-∃}`. -/
theorem uRel_not_mem_maxExistCoClone_leRel {D : Type*} [Fintype D] (posOnly : Bool)
    {d0 d1 d2 : D} (h01 : d0 ≠ d1) (h02 : d0 ≠ d2) (h12 : d1 ≠ d2) :
    ¬ MaxExistCoClone posOnly {leRel d0 d1 d2} (uRel d1 d2) := by
  intro hmem
  have hle_in_K : leRel d0 d1 d2 ∈ KPlain d0 d1 d2 := by
    right
    refine ⟨[KAtom.le 0 1], ?_⟩
    ext t
    simp [leRel, evalKAtoms, evalKAtom]
  have hu_in_K : uRel d1 d2 ∈ KPlain d0 d1 d2 :=
    maxExistCoClone_subset_of_isMaxExistCoClone posOnly
      (Set.singleton_subset_iff.mpr hle_in_K)
      (isMaxExistCoClone_KPlain posOnly h01 h02 h12)
      hmem
  rcases hu_in_K with hemp | ⟨atoms, hat⟩
  · have h1 : (fun _ : Fin 1 => d1) ∈ (uRel d1 d2).tuples := Or.inl rfl
    rw [hemp] at h1
    exact h1
  · have h1 : (fun _ : Fin 1 => d1) ∈ evalKAtoms d0 d1 d2 atoms := by
      rw [← hat]
      exact Or.inl rfl
    have hg0 : (fun i : Fin 1 => g0 d0 d1 ((fun _ : Fin 1 => d1) i)) ∈ evalKAtoms d0 d1 d2 atoms :=
      evalKAtoms_g0 h01 h12 h1
    rw [← hat] at hg0
    simp only [uRel, g0, ↓reduceIte, Set.mem_ofPred_eq] at hg0
    rcases hg0 with h | h
    · exact h01 h
    · exact h02 h

/-- **Lemma 1.1 (`PROOF.md`, §3):**
If `ℱ ⊆ pOp(D)` gives a Galois correspondence for `MaxExistCoClone`, then `Inv({f})` is a
max-existential co-clone for every `f ∈ ℱ`. -/
theorem inv_is_maxExistCoClone_of_galois {D : Type*} [Fintype D] (posOnly : Bool)
    {ℱ : Set (PartialOp D)}
    (hGal : ∀ Γ : Set (Rel D), { R | MaxExistCoClone posOnly Γ R } = Inv (ℱ ∩ pPol Γ))
    {f : PartialOp D} (hf : f ∈ ℱ) :
    IsMaxExistCoClone posOnly (Inv {f}) := by
  set Γ := Inv {f}
  have hf_pol : f ∈ pPol Γ := fun R hR => hR f (Set.mem_singleton f)
  have hEq : { R | MaxExistCoClone posOnly Γ R } = Γ := by
    apply Set.Subset.antisymm
    · rw [hGal Γ]
      intro R hR g hg
      rw [Set.mem_singleton_iff.mp hg]
      exact hR f ⟨hf, hf_pol⟩
    · intro R hR
      exact MaxExistCoClone.base hR
  rw [← hEq]
  exact isMaxExistCoClone_maxExistCoClone posOnly Γ

/-- **Lemma 1.3 (`PROOF.md`, §3):**
Every `f ∈ pPol({LE_D})` (of ANY arity `n ≥ 0`) violating `U = {d1, d2}` fails closure of
`Inv({f})` under `∃_max y`. -/
theorem not_isMaxExistCoClone_of_violates_uRel {D : Type*} [Fintype D] (posOnly : Bool)
    {d0 d1 d2 : D} (h01 : d0 ≠ d1) (h02 : d0 ≠ d2) (h12 : d1 ≠ d2)
    {f : PartialOp D} (hfLE : Preserves f (leRel d0 d1 d2))
    (hfU : ¬ Preserves f (uRel d1 d2)) :
    ¬ IsMaxExistCoClone posOnly (Inv {f}) := by
  intro hclosed
  -- Extract witness a ∈ {d1, d2}^n ∩ dom(f) with f(a) ∉ {d1, d2}
  unfold Preserves at hfU
  push Not at hfU
  rcases hfU with ⟨M, out, hM, hout, houtNot⟩
  let a : Fin f.arity → D := M 0
  let c : D := out 0
  have ha : ∀ j : Fin f.arity, a j = d1 ∨ a j = d2 := fun j => hM j
  have hfa : f.fn a = some c := hout 0
  have hcNot : c ≠ d1 ∧ c ≠ d2 := by
    simp only [uRel, Set.mem_ofPred_eq, not_or] at houtNot
    exact houtNot
  -- Since f preserves LE_D, (c, c) ∈ LE_D, forcing c = d0
  have hcc : (fun _ : Fin 2 => c) ∈ (leRel d0 d1 d2).tuples := by
    refine hfLE (fun _ => a) (fun _ => c) ?_ (fun _ => hfa)
    intro j
    simp only [leRel, Set.mem_ofPred_eq, LE3]
    rcases ha j with h | h
    · right; left; exact ⟨h, Or.inr h⟩
    · right; right; exact ⟨h, Or.inr (Or.inr h)⟩
  have hc0 : c = d0 := by
    simp only [leRel, Set.mem_ofPred_eq, LE3] at hcc
    rcases hcc with ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩
    · exact h
    · exact (hcNot.1 h).elim
    · exact (hcNot.2 h).elim
  -- Define R = (D × {d0}) ∪ ({d1, d2} × {d0, d1})
  let R : Rel D := ⟨2, by omega, { t | t 1 = d0 ∨ ((t 0 = d1 ∨ t 0 = d2) ∧ t 1 = d1) }⟩
  -- Claim 1: R ∈ Inv({f})
  have hR_inv : R ∈ Inv {f} := by
    intro g hg
    rw [Set.mem_singleton_iff.mp hg]
    intro N gout hN hgout
    -- Every y_j = N 1 j ∈ {d0, d1}, while a_j ∈ {d1, d2}, so (a_j, y_j) ∈ LE_D
    have hLE_ay : (fun i : Fin 2 => if i = 0 then c else gout 1) ∈ (leRel d0 d1 d2).tuples := by
      refine hfLE (fun i => if i = 0 then a else N 1) (fun i => if i = 0 then c else gout 1) ?_ ?_
      · intro j
        simp only [leRel, Set.mem_ofPred_eq, LE3]
        have hy : N 1 j = d0 ∨ N 1 j = d1 := by
          rcases hN j with h | ⟨_, h⟩
          · exact Or.inl h
          · exact Or.inr h
        rcases ha j with ha' | ha' <;> rcases hy with hy' | hy' <;> simp [ha', hy']
      · intro i
        fin_cases i
        · simp [hfa]
        · simp [hgout 1]
    have hgout1 : gout 1 = d0 := by
      simp only [leRel, Set.mem_ofPred_eq, LE3, hc0] at hLE_ay
      rcases hLE_ay with ⟨_, h⟩ | ⟨h, _⟩ | ⟨h, _⟩
      · exact h
      · exact (h01 h).elim
      · exact (h02 h).elim
    exact Or.inl hgout1
  -- Claim 2: ∃_max y R(x, y) = U
  have hcardR : ∀ x : Fin 1 → D,
      fiberCardOne R.tuples x = if x 0 = d1 ∨ x 0 = d2 then 2 else 1 := by
    intro x
    unfold fiberCardOne
    by_cases hx : x 0 = d1 ∨ x 0 = d2
    · simp only [hx, ↓reduceIte]
      have heq : { b : D // Fin.snoc x b ∈ R.tuples } ≃ Bool :=
        { toFun := fun ⟨b, _⟩ => decide (b = d0)
          invFun := fun flag =>
            if flag then ⟨d0, Or.inl (by simp)⟩
            else ⟨d1, Or.inr ⟨by simpa using hx, by simp⟩⟩
          left_inv := fun ⟨b, hb⟩ => by
            apply Subtype.ext
            have hb' : b = d0 ∨ b = d1 := by
              rcases hb with h | ⟨_, h⟩
              · exact Or.inl (by simpa using h)
              · exact Or.inr (by simpa using h)
            rcases hb' with rfl | rfl
            · simp
            · simp [h01.symm]
          right_inv := fun flag => by
            cases flag <;> simp [h01.symm] }
      exact card_eq_of_equiv heq (by decide : Fintype.card Bool = 2)
    · simp only [hx, ↓reduceIte]
      refine card_eq_one_of_unique ⟨d0, Or.inl (by simp)⟩ ?_
      rintro ⟨b, hb⟩
      apply Subtype.ext
      rcases hb with h | ⟨hx', _⟩
      · simpa using h
      · exact (hx (by simpa using hx')).elim
  have hmaxR : maxFiberOne R.tuples = 2 := by
    apply le_antisymm
    · rw [maxFiberOne_le_iff]
      intro x; rw [hcardR x]; split_ifs <;> omega
    · calc 2 = fiberCardOne R.tuples (fun _ => d1) := by rw [hcardR]; simp
        _ ≤ maxFiberOne R.tuples := fiberCardOne_le_max R.tuples _
  have hEM_eq_U : (⟨1, by omega, existsMaxOneSet posOnly R.tuples⟩ : Rel D) = uRel d1 d2 := by
    refine Rel.mk_eq ?_
    ext x
    simp only [existsMaxOneSet, Set.mem_ofPred_eq, hcardR x, hmaxR]
    by_cases hx : x 0 = d1 ∨ x 0 = d2 <;> simp [hx]
  -- Contradiction: R ∈ Inv({f}) implies U = ∃_max y R ∈ Inv({f})
  have hU_inv : uRel d1 d2 ∈ Inv {f} := by
    rw [← hEM_eq_U]
    exact hclosed.2.2.2 (by omega) hR_inv
  exact houtNot (hU_inv f (Set.mem_singleton f) M out hM hout)

/-- Helper: extract 3 distinct elements from any `Fintype D` with `3 ≤ Fintype.card D`. -/
private lemma exists_three_distinct {D : Type*} [Fintype D] (hD : 3 ≤ Fintype.card D) :
    ∃ d0 d1 d2 : D, d0 ≠ d1 ∧ d0 ≠ d2 ∧ d1 ≠ d2 := by
  have he : Fin 3 ↪ D := by
    let e := Fintype.equivFin D
    exact ⟨fun i => e.symm ⟨i.val, by omega⟩, fun i j h => by
      have := e.symm.injective h
      exact Fin.ext (by simpa using congrArg Fin.val this)⟩
  exact ⟨he 0, he 1, he 2,
    fun h => by have := he.injective h; omega,
    fun h => by have := he.injective h; omega,
    fun h => by have := he.injective h; omega⟩

/-- **Theorem 1 (`PROOF.md`, §3 — Complete Negative Resolution of Problem 2 `pro:max-quantification`):**
For EVERY finite domain `D` with `|D| ≥ 3` and under BOTH empty-relation conventions (`posOnly : Bool`),
there does NOT exist any class `ℱ ⊆ pOp(D)` satisfying
`⟨Γ⟩_{max-∃} = Inv(ℱ ∩ pPol(Γ))` for every set of relations `Γ` on `D`. -/
theorem bulatov_hedayaty_problem2_impossible {D : Type*} [Fintype D] (hD : 3 ≤ Fintype.card D)
    (posOnly : Bool) :
    ¬ ∃ ℱ : Set (PartialOp D),
        ∀ Γ : Set (Rel D), { R | MaxExistCoClone posOnly Γ R } = Inv (ℱ ∩ pPol Γ) := by
  rintro ⟨ℱ, hGal⟩
  obtain ⟨d0, d1, d2, h01, h02, h12⟩ := exists_three_distinct hD
  have hnotU : uRel d1 d2 ∉ Inv (ℱ ∩ pPol {leRel d0 d1 d2}) := by
    rw [← hGal {leRel d0 d1 d2}]
    exact uRel_not_mem_maxExistCoClone_leRel posOnly h01 h02 h12
  simp only [Inv, Set.mem_ofPred_eq, not_forall] at hnotU
  rcases hnotU with ⟨f, ⟨hfF, hfPol⟩, hfNotU⟩
  have hfLE : Preserves f (leRel d0 d1 d2) := hfPol (leRel d0 d1 d2) (Set.mem_singleton _)
  exact not_isMaxExistCoClone_of_violates_uRel posOnly h01 h02 h12 hfLE hfNotU
    (inv_is_maxExistCoClone_of_galois posOnly hGal hfF)

end Theorem1

/-! ## Section 3: Proposition 3(a) — Counterexample to Lemma `lem:max-clones-implementations` -/

section Proposition3a
open scoped Classical

/-- The binary relation `Q = {(0,0)} ∪ ({1,2,3}² \ {(1,3)})` on `Fin 4`. -/
def QPair (x y : Fin 4) : Prop :=
  (x = 0 ∧ y = 0) ∨ (x ≠ 0 ∧ y ≠ 0 ∧ ¬ (x = 1 ∧ y = 3))

abbrev QRel : Rel (Fin 4) :=
  ⟨2, by omega, { t | QPair (t 0) (t 1) }⟩

/-- The unary relation `U₁₂₃ = {1, 2, 3} ⊆ Fin 4`. -/
abbrev U123Rel : Rel (Fin 4) :=
  ⟨1, by omega, { t | t 0 ≠ 0 }⟩

/-- Atomic formulas allowed in a single-block max-implementation over `{Q, =_D}`
on `1` free variable (`0`) and `q` auxiliary variables (`1, ..., q`). -/
inductive QAtom (q : ℕ)
  | eq (u v : Fin (1 + q))
  | qrel (u v : Fin (1 + q))

/-- Conjunction of `{Q, =_D}` atoms evaluated on `Fin (1 + q) → Fin 4`. -/
def evalQAtoms {q : ℕ} (atoms : List (QAtom q)) : Set (Fin (1 + q) → Fin 4) :=
  { t | ∀ a ∈ atoms, match a with
      | QAtom.eq u v => t u = t v
      | QAtom.qrel u v => QPair (t u) (t v) }

/-- Step 1 of Proposition 3(a): `{1, 2, 3} ∈ ⟨{Q}⟩_{max-∃} ⊆ ⟨{Q}⟩_{max}`. -/
theorem u123_mem_maxExistCoClone_Q (posOnly : Bool) :
    MaxExistCoClone posOnly {QRel} U123Rel := by
  -- 1. R23 = ∃_max y Q(x, y) = {2, 3}
  have hQ : MaxExistCoClone posOnly {QRel} QRel := MaxExistCoClone.base (Set.mem_singleton _)
  have hEM1 := MaxExistCoClone.existsMax (posOnly := posOnly) (n := 1) (by omega) hQ
  have hcard1 : ∀ x : Fin 1 → Fin 4,
      fiberCardOne QRel.tuples x = if x 0 = 0 then 1 else if x 0 = 1 then 2 else 3 := by
    intro x
    unfold fiberCardOne
    have hx : x 0 = 0 ∨ x 0 = 1 ∨ x 0 = 2 ∨ x 0 = 3 := by have := (x 0).isLt; omega
    rcases hx with h | h | h | h
    · simp only [h, ↓reduceIte]
      refine card_eq_one_of_unique ⟨0, by simp [QPair, h]⟩ ?_
      rintro ⟨b, hb⟩; apply Subtype.ext; simp [QPair, h] at hb; exact hb
    · simp only [h, ↓reduceIte]; norm_num
      have e : { b : Fin 4 // Fin.snoc x b ∈ QRel.tuples } ≃ Bool :=
        { toFun := fun ⟨b, _⟩ => decide (b = 1)
          invFun := fun fl =>
            if fl then ⟨1, by simp [QPair, h]⟩
            else ⟨2, by simp [QPair, h]⟩
          left_inv := fun ⟨b, hb⟩ => by
            apply Subtype.ext; simp [QPair, h] at hb
            have hb' : b = 1 ∨ b = 2 := by have := b.isLt; omega
            rcases hb' with rfl | rfl <;> simp
          right_inv := fun fl => by cases fl <;> simp }
      exact card_eq_of_equiv e (by decide : Fintype.card Bool = 2)
    · simp only [h]; norm_num
      have e : { b : Fin 4 // Fin.snoc x b ∈ QRel.tuples } ≃ Fin 3 :=
        { toFun := fun ⟨b, hb⟩ => ⟨b.val - 1, by
            simp [QPair, h] at hb; have := b.isLt; omega⟩
          invFun := fun k => ⟨⟨k.val + 1, by have := k.isLt; omega⟩, by
            simp only [QPair, Set.mem_ofPred_eq, snoc_zero, snoc_one, h]
            right; exact ⟨by decide, by intro h0; have := congrArg Fin.val h0; simp at this,
              by intro ⟨h1, _⟩; exact absurd h1 (by decide)⟩⟩
          left_inv := fun ⟨b, hb⟩ => by
            apply Subtype.ext; simp [QPair, h] at hb
            have hbp : 0 < b.val := by
              by_contra h0; exact hb (Fin.ext (by omega))
            exact Fin.ext (by dsimp; omega)
          right_inv := fun k => Fin.ext (by simp) }
      exact card_eq_of_equiv e (by decide : Fintype.card (Fin 3) = 3)
    · simp only [h]; norm_num
      have e : { b : Fin 4 // Fin.snoc x b ∈ QRel.tuples } ≃ Fin 3 :=
        { toFun := fun ⟨b, hb⟩ => ⟨b.val - 1, by
            simp [QPair, h] at hb; have := b.isLt; omega⟩
          invFun := fun k => ⟨⟨k.val + 1, by have := k.isLt; omega⟩, by
            simp only [QPair, Set.mem_ofPred_eq, snoc_zero, snoc_one, h]
            right; exact ⟨by decide, by intro h0; have := congrArg Fin.val h0; simp at this,
              by intro ⟨h1, _⟩; exact absurd h1 (by decide)⟩⟩
          left_inv := fun ⟨b, hb⟩ => by
            apply Subtype.ext; simp [QPair, h] at hb
            have hbp : 0 < b.val := by
              by_contra h0; exact hb (Fin.ext (by omega))
            exact Fin.ext (by dsimp; omega)
          right_inv := fun k => Fin.ext (by simp) }
      exact card_eq_of_equiv e (by decide : Fintype.card (Fin 3) = 3)
  have hmax1 : maxFiberOne QRel.tuples = 3 := by
    apply le_antisymm
    · rw [maxFiberOne_le_iff]; intro x; rw [hcard1 x]; split_ifs <;> omega
    · calc 3 = fiberCardOne QRel.tuples (fun _ => 2) := by rw [hcard1]; decide
        _ ≤ maxFiberOne QRel.tuples := fiberCardOne_le_max _ _
  let R23 : Rel (Fin 4) := ⟨1, by omega, { t | t 0 = 2 ∨ t 0 = 3 }⟩
  have hR23 : MaxExistCoClone posOnly {QRel} R23 := by
    have heq : (⟨1, by omega, existsMaxOneSet posOnly QRel.tuples⟩ : Rel (Fin 4)) = R23 := by
      refine Rel.mk_eq ?_; ext x
      simp only [existsMaxOneSet, Set.mem_ofPred_eq, hcard1 x, hmax1]
      have hx : x 0 = 0 ∨ x 0 = 1 ∨ x 0 = 2 ∨ x 0 = 3 := by have := (x 0).isLt; omega
      rcases hx with h | h | h | h <;> simp [h]
    rwa [← heq]
  -- 2. R12 = ∃_max y Q(y, x) = {1, 2}
  let QSwap : Rel (Fin 4) := reindexRel QRel (r' := 2) (by omega) (fun i => if i.val = 0 then 1 else 0)
  have hQSwap : MaxExistCoClone posOnly {QRel} QSwap := MaxExistCoClone.reindex (by omega) _ hQ
  have hEM2 := MaxExistCoClone.existsMax (posOnly := posOnly) (n := 1) (by omega) hQSwap
  have hcard2 : ∀ x : Fin 1 → Fin 4,
      fiberCardOne QSwap.tuples x = if x 0 = 0 then 1 else if x 0 = 3 then 2 else 3 := by
    intro x
    unfold fiberCardOne
    have hx : x 0 = 0 ∨ x 0 = 1 ∨ x 0 = 2 ∨ x 0 = 3 := by have := (x 0).isLt; omega
    rcases hx with h | h | h | h
    · simp only [h, ↓reduceIte]
      refine card_eq_one_of_unique ⟨0, by simp [QSwap, QPair, h]⟩ ?_
      rintro ⟨b, hb⟩; apply Subtype.ext; simp [QSwap, QPair, h] at hb; exact hb
    · simp only [h]; norm_num
      have e : { b : Fin 4 // Fin.snoc x b ∈ QSwap.tuples } ≃ Fin 3 :=
        { toFun := fun ⟨b, hb⟩ => ⟨b.val - 1, by
            simp [QSwap, QPair, h] at hb; have := b.isLt; omega⟩
          invFun := fun k => ⟨⟨k.val + 1, by have := k.isLt; omega⟩, by
            change QPair (Fin.snoc (α := fun _ => Fin 4) x ⟨k.val + 1, by have := k.isLt; omega⟩ 1)
                         (Fin.snoc (α := fun _ => Fin 4) x ⟨k.val + 1, by have := k.isLt; omega⟩ 0)
            simp only [snoc_zero, snoc_one, h, QPair]
            right; exact ⟨by intro h0; have := congrArg Fin.val h0; simp at this, by decide,
              by intro ⟨_, h3⟩; exact absurd h3 (by decide)⟩⟩
          left_inv := fun ⟨b, hb⟩ => by
            apply Subtype.ext; simp [QSwap, QPair, h] at hb
            have hbp : 0 < b.val := by
              by_contra h0; exact hb (Fin.ext (by omega))
            exact Fin.ext (by dsimp; omega)
          right_inv := fun k => Fin.ext (by simp) }
      exact card_eq_of_equiv e (by decide : Fintype.card (Fin 3) = 3)
    · simp only [h]; norm_num
      have e : { b : Fin 4 // Fin.snoc x b ∈ QSwap.tuples } ≃ Fin 3 :=
        { toFun := fun ⟨b, hb⟩ => ⟨b.val - 1, by
            simp [QSwap, QPair, h] at hb; have := b.isLt; omega⟩
          invFun := fun k => ⟨⟨k.val + 1, by have := k.isLt; omega⟩, by
            change QPair (Fin.snoc (α := fun _ => Fin 4) x ⟨k.val + 1, by have := k.isLt; omega⟩ 1)
                         (Fin.snoc (α := fun _ => Fin 4) x ⟨k.val + 1, by have := k.isLt; omega⟩ 0)
            simp only [snoc_zero, snoc_one, h, QPair]
            right; exact ⟨by intro h0; have := congrArg Fin.val h0; simp at this, by decide,
              by intro ⟨_, h3⟩; exact absurd h3 (by decide)⟩⟩
          left_inv := fun ⟨b, hb⟩ => by
            apply Subtype.ext; simp [QSwap, QPair, h] at hb
            have hbp : 0 < b.val := by
              by_contra h0; exact hb (Fin.ext (by omega))
            exact Fin.ext (by dsimp; omega)
          right_inv := fun k => Fin.ext (by simp) }
      exact card_eq_of_equiv e (by decide : Fintype.card (Fin 3) = 3)
    · simp only [h, ↓reduceIte]; norm_num
      have e : { b : Fin 4 // Fin.snoc x b ∈ QSwap.tuples } ≃ Bool :=
        { toFun := fun ⟨b, _⟩ => decide (b = 2)
          invFun := fun fl =>
            if fl then ⟨2, by simp [QSwap, QPair, h]⟩
            else ⟨3, by simp [QSwap, QPair, h]⟩
          left_inv := fun ⟨b, hb⟩ => by
            apply Subtype.ext; simp [QSwap, QPair, h] at hb
            have hb' : b = 2 ∨ b = 3 := by have := b.isLt; omega
            rcases hb' with rfl | rfl <;> simp
          right_inv := fun fl => by cases fl <;> simp }
      exact card_eq_of_equiv e (by decide : Fintype.card Bool = 2)
  have hmax2 : maxFiberOne QSwap.tuples = 3 := by
    apply le_antisymm
    · rw [maxFiberOne_le_iff]; intro x; rw [hcard2 x]; split_ifs <;> omega
    · calc 3 = fiberCardOne QSwap.tuples (fun _ => 2) := by rw [hcard2]; decide
        _ ≤ maxFiberOne QSwap.tuples := fiberCardOne_le_max _ _
  let R12 : Rel (Fin 4) := ⟨1, by omega, { t | t 0 = 1 ∨ t 0 = 2 }⟩
  have hR12 : MaxExistCoClone posOnly {QRel} R12 := by
    have heq : (⟨1, by omega, existsMaxOneSet posOnly QSwap.tuples⟩ : Rel (Fin 4)) = R12 := by
      refine Rel.mk_eq ?_; ext x
      simp only [existsMaxOneSet, Set.mem_ofPred_eq, hcard2 x, hmax2]
      have hx : x 0 = 0 ∨ x 0 = 1 ∨ x 0 = 2 ∨ x 0 = 3 := by have := (x 0).isLt; omega
      rcases hx with h | h | h | h <;> simp [h]
    rwa [← heq]
  -- 3. R2 = {2} = R23 ∩ R12
  let R2 : Rel (Fin 4) := ⟨1, by omega, { t | t 0 = 2 }⟩
  have hR2 : MaxExistCoClone posOnly {QRel} R2 := by
    have hc := MaxExistCoClone.conj (R₁ := R23) (R₂ := R12) rfl hR23 hR12
    have heq : conjRel R23 R12 rfl = R2 := by
      refine Rel.mk_eq ?_; ext x
      simp only [R23, R12, Set.mem_inter_iff, Set.mem_ofPred_eq, Fin.cast_refl, id_eq]
      have hx : x 0 = 0 ∨ x 0 = 1 ∨ x 0 = 2 ∨ x 0 = 3 := by have := (x 0).isLt; omega
      rcases hx with h | h | h | h <;> simp [h]
    rwa [← heq]
  -- 4. Φ₁(x, y) = Q(x, y) ∧ (y = 2), then ∃_max y Φ₁(x, y) = {1, 2, 3}
  let R2y : Rel (Fin 4) := reindexRel R2 (r' := 2) (by omega) (fun _ => 1)
  have hR2y : MaxExistCoClone posOnly {QRel} R2y := MaxExistCoClone.reindex (by omega) _ hR2
  let Phi1 : Rel (Fin 4) := conjRel QRel R2y rfl
  have hPhi1 : MaxExistCoClone posOnly {QRel} Phi1 :=
    MaxExistCoClone.conj (R₁ := QRel) (R₂ := R2y) rfl hQ hR2y
  have hEM3 := MaxExistCoClone.existsMax (posOnly := posOnly) (n := 1) (by omega) hPhi1
  have hcard3 : ∀ x : Fin 1 → Fin 4, fiberCardOne Phi1.tuples x = if x 0 = 0 then 0 else 1 := by
    intro x
    unfold fiberCardOne
    by_cases hx0 : x 0 = 0
    · simp only [hx0, ↓reduceIte]
      apply card_eq_zero_of_not
      rintro ⟨b, ⟨hbQ, hb2⟩⟩
      have hb : b = 2 := by simpa [R2y, R2] using hb2
      simp [QPair, hx0, hb] at hbQ
    · simp only [hx0, ↓reduceIte]
      have h2mem : Fin.snoc x (2 : Fin 4) ∈ Phi1.tuples := by
        refine ⟨?_, by simp [R2y, R2]⟩
        simp only [QPair, Set.mem_ofPred_eq, snoc_zero, snoc_one]
        right; exact ⟨hx0, by decide, by intro ⟨_, h3⟩; exact absurd h3 (by decide)⟩
      refine card_eq_one_of_unique ⟨2, h2mem⟩ ?_
      rintro ⟨b, ⟨_, hb2⟩⟩
      apply Subtype.ext
      simpa [R2y, R2] using hb2
  have hmax3 : maxFiberOne Phi1.tuples = 1 := by
    apply le_antisymm
    · rw [maxFiberOne_le_iff]; intro x; rw [hcard3 x]; split_ifs <;> omega
    · calc 1 = fiberCardOne Phi1.tuples (fun _ => 1) := by rw [hcard3]; decide
        _ ≤ maxFiberOne Phi1.tuples := fiberCardOne_le_max _ _
  have heq : (⟨1, by omega, existsMaxOneSet posOnly Phi1.tuples⟩ : Rel (Fin 4)) = U123Rel := by
    refine Rel.mk_eq ?_; ext x
    simp only [existsMaxOneSet, Set.mem_ofPred_eq, hcard3 x, hmax3]
    by_cases hx0 : x 0 = 0 <;> simp [hx0]
  rwa [← heq]

/-- Step 2 of Proposition 3(a): NO single-block max-implementation over `{Q, =_D}` equals `{1, 2, 3}`
(for ANY number of auxiliary variables `q ≥ 1` and ANY finite list of `{Q, =_D}` atoms). -/
theorem u123_no_single_block_max_impl (posOnly : Bool) {q : ℕ} (_hq : 1 ≤ q)
    (atoms : List (QAtom q)) :
    existsMaxBlockSet posOnly (n := 1) (m := q) (evalQAtoms atoms) ≠ U123Rel.tuples := by
  intro heq
  let sameEq : Fin (1 + q) → Fin (1 + q) → Prop :=
    Relation.EqvGen (fun u v => QAtom.eq u v ∈ atoms)
  let sameComp : Fin (1 + q) → Fin (1 + q) → Prop :=
    Relation.EqvGen (fun u v => QAtom.eq u v ∈ atoms ∨ QAtom.qrel u v ∈ atoms)
  have hsameEq_imp_eq : ∀ {t : Fin (1 + q) → Fin 4}, t ∈ evalQAtoms atoms →
      ∀ {u v}, sameEq u v → t u = t v := by
    intro t ht u v huv
    induction huv with
    | rel a b h => exact ht (QAtom.eq a b) h
    | refl _ => rfl
    | symm _ _ _ ih => exact ih.symm
    | trans _ _ _ _ _ ih1 ih2 => exact ih1.trans ih2
  have hsameComp_zero_iff : ∀ {t : Fin (1 + q) → Fin 4}, t ∈ evalQAtoms atoms →
      ∀ {u v}, sameComp u v → (t u = 0 ↔ t v = 0) := by
    intro t ht u v huv
    induction huv with
    | rel a b h =>
      rcases h with he | hq'
      · rw [ht (QAtom.eq a b) he]
      · have hpair := ht (QAtom.qrel a b) hq'
        rcases hpair with ⟨ha, hb⟩ | ⟨ha, hb, _⟩ <;> simp [ha, hb]
    | refl _ => rfl
    | symm _ _ _ ih => exact ih.symm
    | trans _ _ _ _ _ ih1 ih2 => exact ih1.trans ih2
  have hsameEq_imp_comp : ∀ {u v}, sameEq u v → sameComp u v := by
    intro u v huv
    induction huv with
    | rel a b h => exact Relation.EqvGen.rel a b (Or.inl h)
    | refl a => exact Relation.EqvGen.refl a
    | symm _ _ _ ih => exact Relation.EqvGen.symm _ _ ih
    | trans _ _ _ _ _ ih1 ih2 => exact Relation.EqvGen.trans _ _ _ ih1 ih2
  -- Helper: Fin.append (fun _ => c) b at 0 is c
  have happ0 : ∀ (c : Fin 4) (b : Fin q → Fin 4), Fin.append (fun _ : Fin 1 => c) b 0 = c := by
    intro c b
    simp [Fin.append, Fin.addCases]
  have hrefl0 : sameEq 0 0 := Relation.EqvGen.refl 0
  -- Case split on whether an outgoing or incoming Q-edge leaves the equality class of 0
  by_cases hOut : ∃ u w : Fin (1 + q), QAtom.qrel u w ∈ atoms ∧ sameEq 0 u ∧ ¬ sameEq 0 w
  · -- Case 2: Outgoing edge (u, w) from [0]. Inject ext(1) into ext(2) and miss t*!
    rcases hOut with ⟨u₀, w₀, hq0, hu0, hw0⟩
    let injMap : { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 1) b ∈ evalQAtoms atoms } →
                 { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 2) b ∈ evalQAtoms atoms } :=
      fun ⟨b, hb⟩ =>
        let t := Fin.append (fun _ : Fin 1 => (1 : Fin 4)) b
        let t' : Fin (1 + q) → Fin 4 := fun z => if sameEq 0 z then 2 else t z
        ⟨fun j => t' (Fin.natAdd 1 j), by
          have ht'_eq : Fin.append (fun _ : Fin 1 => (2 : Fin 4)) (fun j => t' (Fin.natAdd 1 j)) = t' := by
            funext z
            refine Fin.addCases (fun i => ?_) (fun j => ?_) z
            · simp only [Fin.append, Fin.addCases_left, t']
              have hi : Fin.castAdd q i = 0 := Fin.ext (by have := i.isLt; dsimp; omega)
              simp [hi, hrefl0]
            · simp [Fin.append, t']
          rw [ht'_eq]
          intro a ha
          cases a with
          | eq u v =>
            have heqv : sameEq 0 u ↔ sameEq 0 v :=
              ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v ha),
               fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v ha))⟩
            by_cases hu : sameEq 0 u
            · simp [t', hu, heqv.mp hu]
            · have hv : ¬ sameEq 0 v := fun h => hu (heqv.mpr h)
              simp only [t', hu, hv, ↓reduceIte]
              exact hb (QAtom.eq u v) ha
          | qrel u v =>
            by_cases hu : sameEq 0 u
            · by_cases hv : sameEq 0 v
              · simp [t', hu, hv, QPair]
              · have hvc : sameComp 0 v :=
                  Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hu) (Relation.EqvGen.rel u v (Or.inr ha))
                have htv0 : t v ≠ 0 := by
                  intro h0
                  have ht0 := (hsameComp_zero_iff hb hvc).mpr h0
                  rw [happ0 1 b] at ht0
                  exact absurd ht0 (by decide)
                simp only [t', hu, hv, ↓reduceIte, QPair]
                right; exact ⟨by decide, htv0, by intro ⟨h1, _⟩; exact absurd h1 (by decide)⟩
            · by_cases hv : sameEq 0 v
              · have huc : sameComp 0 u :=
                  Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hv)
                    (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v (Or.inr ha)))
                have htu0 : t u ≠ 0 := by
                  intro h0
                  have ht0 := (hsameComp_zero_iff hb huc).mpr h0
                  rw [happ0 1 b] at ht0
                  exact absurd ht0 (by decide)
                simp only [t', hu, hv, ↓reduceIte, QPair]
                right; exact ⟨htu0, by decide, by intro ⟨_, h3⟩; exact absurd h3 (by decide)⟩
              · simp only [t', hu, hv, ↓reduceIte]
                exact hb (QAtom.qrel u v) ha⟩
    have hinj : Function.Injective injMap := by
      rintro ⟨b₁, hb₁⟩ ⟨b₂, hb₂⟩ hEq
      apply Subtype.ext
      funext j
      have hj := congrFun (congrArg Subtype.val hEq) j
      dsimp only [injMap] at hj
      by_cases h0j : sameEq 0 (Fin.natAdd 1 j)
      · have h1 := hsameEq_imp_eq hb₁ h0j
        have h2 := hsameEq_imp_eq hb₂ h0j
        simp only [Fin.append_right, happ0] at h1 h2
        exact h1.symm.trans h2
      · simp only [h0j, ↓reduceIte, Fin.append_right] at hj
        exact hj
    -- Missed witness b*
    let tStar : Fin (1 + q) → Fin 4 := fun z =>
      if sameEq 0 z then 2 else if sameComp 0 z then 3 else 0
    have htStar_mem : Fin.append (fun _ : Fin 1 => (2 : Fin 4)) (fun j => tStar (Fin.natAdd 1 j)) ∈
        evalQAtoms atoms := by
      have heqt : Fin.append (fun _ : Fin 1 => (2 : Fin 4)) (fun j => tStar (Fin.natAdd 1 j)) = tStar := by
        funext z
        refine Fin.addCases (fun i => ?_) (fun j => ?_) z
        · simp only [Fin.append, Fin.addCases_left, tStar]
          have hi : Fin.castAdd q i = 0 := Fin.ext (by have := i.isLt; dsimp; omega)
          simp [hi, hrefl0]
        · simp [Fin.append, tStar]
      rw [heqt]
      intro a ha
      cases a with
      | eq u v =>
        have he1 : sameEq 0 u ↔ sameEq 0 v :=
          ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v ha),
           fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v ha))⟩
        have he2 : sameComp 0 u ↔ sameComp 0 v :=
          ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v (Or.inl ha)),
           fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v (Or.inl ha)))⟩
        simp [tStar, he1, he2]
      | qrel u v =>
        have he2 : sameComp 0 u ↔ sameComp 0 v :=
          ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v (Or.inr ha)),
           fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v (Or.inr ha)))⟩
        by_cases hcu : sameComp 0 u
        · have hcv : sameComp 0 v := he2.mp hcu
          simp only [tStar, hcu, hcv, ↓reduceIte, QPair]
          split_ifs <;> decide
        · have hcv : ¬ sameComp 0 v := fun h => hcu (he2.mpr h)
          have heu : ¬ sameEq 0 u := fun h => hcu (hsameEq_imp_comp h)
          have hev : ¬ sameEq 0 v := fun h => hcv (hsameEq_imp_comp h)
          simp [tStar, hcu, hcv, heu, hev, QPair]
    let bStar : { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 2) b ∈ evalQAtoms atoms } :=
      ⟨fun j => tStar (Fin.natAdd 1 j), htStar_mem⟩
    have hnotMem : bStar ∉ Set.range injMap := by
      rintro ⟨⟨b, hb⟩, hEq⟩
      have hw0_pos : 0 < w₀.val := by
        by_contra h0
        have hw00 : w₀ = 0 := Fin.ext (by change w₀.val = 0; omega)
        rw [hw00] at hw0; exact hw0 hrefl0
      let j₀ : Fin q := ⟨w₀.val - 1, by have := w₀.isLt; omega⟩
      have hj0_eq : Fin.natAdd 1 j₀ = w₀ := Fin.ext (by dsimp [j₀]; omega)
      have hj := congrFun (congrArg Subtype.val hEq) j₀
      dsimp only [injMap, bStar] at hj
      rw [hj0_eq] at hj
      have hw0c : sameComp 0 w₀ :=
        Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hu0) (Relation.EqvGen.rel u₀ w₀ (Or.inr hq0))
      simp only [hw0, ↓reduceIte, tStar, hw0c] at hj
      have htu : Fin.append (fun _ : Fin 1 => (1 : Fin 4)) b u₀ = 1 := by
        rw [← hsameEq_imp_eq hb hu0, happ0]
      have hpair : QPair (Fin.append (fun _ : Fin 1 => (1 : Fin 4)) b u₀)
                         (Fin.append (fun _ : Fin 1 => (1 : Fin 4)) b w₀) :=
        hb (QAtom.qrel u₀ w₀) hq0
      rw [htu, hj] at hpair
      simp [QPair] at hpair
    have hlt : fiberCardBlock (evalQAtoms atoms) (fun _ => 1) <
               fiberCardBlock (evalQAtoms atoms) (fun _ => 2) := by
      unfold fiberCardBlock
      have hcard_range : (Finset.univ.image injMap).card =
          Fintype.card { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 1) b ∈ evalQAtoms atoms } := by
        rw [Finset.card_image_of_injective _ hinj, Finset.card_univ]
      have hssub : Finset.univ.image injMap ⊂ Finset.univ := by
        rw [Finset.ssubset_iff_subset_ne]
        refine ⟨Finset.subset_univ _, fun hEq => hnotMem ?_⟩
        have hmem : bStar ∈ Finset.univ.image injMap := by rw [hEq]; exact Finset.mem_univ _
        rcases Finset.mem_image.mp hmem with ⟨x, _, hx⟩
        exact ⟨x, hx⟩
      calc Fintype.card { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 1) b ∈ evalQAtoms atoms }
          = (Finset.univ.image injMap).card := hcard_range.symm
        _ < (Finset.univ : Finset { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 2) b ∈ evalQAtoms atoms }).card :=
          Finset.card_lt_card hssub
        _ = Fintype.card { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 2) b ∈ evalQAtoms atoms } :=
          Finset.card_univ
    have h1in : (fun _ : Fin 1 => (1 : Fin 4)) ∈ existsMaxBlockSet posOnly (evalQAtoms atoms) := by
      rw [heq]; simp
    have hle := fiberCardBlock_le_max (evalQAtoms atoms) (fun _ => 2)
    have h1eq := h1in.1
    omega
  -- Case 3: Incoming edge (w, u) into [0]
  by_cases hIn : ∃ w u : Fin (1 + q), QAtom.qrel w u ∈ atoms ∧ sameEq 0 u ∧ ¬ sameEq 0 w
  · rcases hIn with ⟨w₀, u₀, hq0, hu0, hw0⟩
    let injMap : { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 3) b ∈ evalQAtoms atoms } →
                 { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 2) b ∈ evalQAtoms atoms } :=
      fun ⟨b, hb⟩ =>
        let t := Fin.append (fun _ : Fin 1 => (3 : Fin 4)) b
        let t' : Fin (1 + q) → Fin 4 := fun z => if sameEq 0 z then 2 else t z
        ⟨fun j => t' (Fin.natAdd 1 j), by
          have ht'_eq : Fin.append (fun _ : Fin 1 => (2 : Fin 4)) (fun j => t' (Fin.natAdd 1 j)) = t' := by
            funext z
            refine Fin.addCases (fun i => ?_) (fun j => ?_) z
            · simp only [Fin.append, Fin.addCases_left, t']
              have hi : Fin.castAdd q i = 0 := Fin.ext (by have := i.isLt; dsimp; omega)
              simp [hi, hrefl0]
            · simp [Fin.append, t']
          rw [ht'_eq]
          intro a ha
          cases a with
          | eq u v =>
            have heqv : sameEq 0 u ↔ sameEq 0 v :=
              ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v ha),
               fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v ha))⟩
            by_cases hu : sameEq 0 u
            · simp [t', hu, heqv.mp hu]
            · have hv : ¬ sameEq 0 v := fun h => hu (heqv.mpr h)
              simp only [t', hu, hv, ↓reduceIte]
              exact hb (QAtom.eq u v) ha
          | qrel u v =>
            by_cases hu : sameEq 0 u
            · by_cases hv : sameEq 0 v
              · simp [t', hu, hv, QPair]
              · have hvc : sameComp 0 v :=
                  Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hu) (Relation.EqvGen.rel u v (Or.inr ha))
                have htv0 : t v ≠ 0 := by
                  intro h0
                  have ht0 := (hsameComp_zero_iff hb hvc).mpr h0
                  rw [happ0 3 b] at ht0
                  exact absurd ht0 (by decide)
                simp only [t', hu, hv, ↓reduceIte, QPair]
                right; exact ⟨by decide, htv0, by intro ⟨h1, _⟩; exact absurd h1 (by decide)⟩
            · by_cases hv : sameEq 0 v
              · have huc : sameComp 0 u :=
                  Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hv)
                    (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v (Or.inr ha)))
                have htu0 : t u ≠ 0 := by
                  intro h0
                  have ht0 := (hsameComp_zero_iff hb huc).mpr h0
                  rw [happ0 3 b] at ht0
                  exact absurd ht0 (by decide)
                simp only [t', hu, hv, ↓reduceIte, QPair]
                right; exact ⟨htu0, by decide, by intro ⟨_, h3⟩; exact absurd h3 (by decide)⟩
              · simp only [t', hu, hv, ↓reduceIte]
                exact hb (QAtom.qrel u v) ha⟩
    have hinj : Function.Injective injMap := by
      rintro ⟨b₁, hb₁⟩ ⟨b₂, hb₂⟩ hEq
      apply Subtype.ext
      funext j
      have hj := congrFun (congrArg Subtype.val hEq) j
      dsimp only [injMap] at hj
      by_cases h0j : sameEq 0 (Fin.natAdd 1 j)
      · have h1 := hsameEq_imp_eq hb₁ h0j
        have h2 := hsameEq_imp_eq hb₂ h0j
        simp only [Fin.append_right, happ0] at h1 h2
        exact h1.symm.trans h2
      · simp only [h0j, ↓reduceIte, Fin.append_right] at hj
        exact hj
    let tStar : Fin (1 + q) → Fin 4 := fun z =>
      if sameEq 0 z then 2 else if sameComp 0 z then 1 else 0
    have htStar_mem : Fin.append (fun _ : Fin 1 => (2 : Fin 4)) (fun j => tStar (Fin.natAdd 1 j)) ∈
        evalQAtoms atoms := by
      have heqt : Fin.append (fun _ : Fin 1 => (2 : Fin 4)) (fun j => tStar (Fin.natAdd 1 j)) = tStar := by
        funext z
        refine Fin.addCases (fun i => ?_) (fun j => ?_) z
        · simp only [Fin.append, Fin.addCases_left, tStar]
          have hi : Fin.castAdd q i = 0 := Fin.ext (by have := i.isLt; dsimp; omega)
          simp [hi, hrefl0]
        · simp [Fin.append, tStar]
      rw [heqt]
      intro a ha
      cases a with
      | eq u v =>
        have he1 : sameEq 0 u ↔ sameEq 0 v :=
          ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v ha),
           fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v ha))⟩
        have he2 : sameComp 0 u ↔ sameComp 0 v :=
          ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v (Or.inl ha)),
           fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v (Or.inl ha)))⟩
        simp [tStar, he1, he2]
      | qrel u v =>
        have he2 : sameComp 0 u ↔ sameComp 0 v :=
          ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v (Or.inr ha)),
           fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v (Or.inr ha)))⟩
        by_cases hcu : sameComp 0 u
        · have hcv : sameComp 0 v := he2.mp hcu
          simp only [tStar, hcu, hcv, ↓reduceIte, QPair]
          split_ifs <;> decide
        · have hcv : ¬ sameComp 0 v := fun h => hcu (he2.mpr h)
          have heu : ¬ sameEq 0 u := fun h => hcu (hsameEq_imp_comp h)
          have hev : ¬ sameEq 0 v := fun h => hcv (hsameEq_imp_comp h)
          simp [tStar, hcu, hcv, heu, hev, QPair]
    let bStar : { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 2) b ∈ evalQAtoms atoms } :=
      ⟨fun j => tStar (Fin.natAdd 1 j), htStar_mem⟩
    have hnotMem : bStar ∉ Set.range injMap := by
      rintro ⟨⟨b, hb⟩, hEq⟩
      have hw0_pos : 0 < w₀.val := by
        by_contra h0
        have hw00 : w₀ = 0 := Fin.ext (by change w₀.val = 0; omega)
        rw [hw00] at hw0; exact hw0 hrefl0
      let j₀ : Fin q := ⟨w₀.val - 1, by have := w₀.isLt; omega⟩
      have hj0_eq : Fin.natAdd 1 j₀ = w₀ := Fin.ext (by dsimp [j₀]; omega)
      have hj := congrFun (congrArg Subtype.val hEq) j₀
      dsimp only [injMap, bStar] at hj
      rw [hj0_eq] at hj
      have hw0c : sameComp 0 w₀ :=
        Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hu0)
          (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel w₀ u₀ (Or.inr hq0)))
      simp only [hw0, ↓reduceIte, tStar, hw0c] at hj
      have htu : Fin.append (fun _ : Fin 1 => (3 : Fin 4)) b u₀ = 3 := by
        rw [← hsameEq_imp_eq hb hu0, happ0]
      have hpair : QPair (Fin.append (fun _ : Fin 1 => (3 : Fin 4)) b w₀)
                         (Fin.append (fun _ : Fin 1 => (3 : Fin 4)) b u₀) :=
        hb (QAtom.qrel w₀ u₀) hq0
      rw [htu, hj] at hpair
      simp [QPair] at hpair
    have hlt : fiberCardBlock (evalQAtoms atoms) (fun _ => 3) <
               fiberCardBlock (evalQAtoms atoms) (fun _ => 2) := by
      unfold fiberCardBlock
      have hcard_range : (Finset.univ.image injMap).card =
          Fintype.card { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 3) b ∈ evalQAtoms atoms } := by
        rw [Finset.card_image_of_injective _ hinj, Finset.card_univ]
      have hssub : Finset.univ.image injMap ⊂ Finset.univ := by
        rw [Finset.ssubset_iff_subset_ne]
        refine ⟨Finset.subset_univ _, fun hEq => hnotMem ?_⟩
        have hmem : bStar ∈ Finset.univ.image injMap := by rw [hEq]; exact Finset.mem_univ _
        rcases Finset.mem_image.mp hmem with ⟨x, _, hx⟩
        exact ⟨x, hx⟩
      calc Fintype.card { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 3) b ∈ evalQAtoms atoms }
          = (Finset.univ.image injMap).card := hcard_range.symm
        _ < (Finset.univ : Finset { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 2) b ∈ evalQAtoms atoms }).card :=
          Finset.card_lt_card hssub
        _ = Fintype.card { b : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => 2) b ∈ evalQAtoms atoms } :=
          Finset.card_univ
    have h3in : (fun _ : Fin 1 => (3 : Fin 4)) ∈ existsMaxBlockSet posOnly (evalQAtoms atoms) := by
      rw [heq]; simp
    have hle := fiberCardBlock_le_max (evalQAtoms atoms) (fun _ => 2)
    have h3eq := h3in.1
    omega
  -- Case 1: No Q-edge connects [0] to anything outside [0], so fiberCard(0) = fiberCard(1)
  push Not at hOut hIn
  have hrecolor : ∀ (c₁ c₂ : Fin 4),
      fiberCardBlock (evalQAtoms atoms) (fun _ => c₁) =
      fiberCardBlock (evalQAtoms atoms) (fun _ => c₂) := by
    intro c₁ c₂
    unfold fiberCardBlock
    let shift : ∀ (a b : Fin 4),
        { f : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => a) f ∈ evalQAtoms atoms } →
        { f : Fin q → Fin 4 // Fin.append (fun _ : Fin 1 => b) f ∈ evalQAtoms atoms } :=
      fun a b ⟨f, hf⟩ =>
        let t := Fin.append (fun _ : Fin 1 => a) f
        let t' : Fin (1 + q) → Fin 4 := fun z => if sameEq 0 z then b else t z
        ⟨fun j => t' (Fin.natAdd 1 j), by
          have ht'_eq : Fin.append (fun _ : Fin 1 => b) (fun j => t' (Fin.natAdd 1 j)) = t' := by
            funext z
            refine Fin.addCases (fun i => ?_) (fun j => ?_) z
            · simp only [Fin.append, Fin.addCases_left, t']
              have hi : Fin.castAdd q i = 0 := Fin.ext (by have := i.isLt; dsimp; omega)
              simp [hi, hrefl0]
            · simp [Fin.append, t']
          rw [ht'_eq]
          intro at' hat'
          cases at' with
          | eq u v =>
            have heqv : sameEq 0 u ↔ sameEq 0 v :=
              ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v hat'),
               fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v hat'))⟩
            by_cases hu : sameEq 0 u
            · simp [t', hu, heqv.mp hu]
            · have hv : ¬ sameEq 0 v := fun h => hu (heqv.mpr h)
              simp only [t', hu, hv, ↓reduceIte]
              exact hf (QAtom.eq u v) hat'
          | qrel u v =>
            by_cases hu : sameEq 0 u
            · have hv : sameEq 0 v := hOut u v hat' hu
              simp only [t', hu, hv, ↓reduceIte, QPair]
              have hb : b = 0 ∨ b = 1 ∨ b = 2 ∨ b = 3 := by have := b.isLt; omega
              rcases hb with rfl | rfl | rfl | rfl <;> decide
            · have hv : ¬ sameEq 0 v := fun hv => hu (hIn u v hat' hv)
              simp only [t', hu, hv, ↓reduceIte]
              exact hf (QAtom.qrel u v) hat'⟩
    refine Fintype.card_congr
      { toFun := shift c₁ c₂
        invFun := shift c₂ c₁
        left_inv := fun ⟨f, hf⟩ => by
          apply Subtype.ext; funext j
          dsimp only [shift]
          by_cases h0j : sameEq 0 (Fin.natAdd 1 j)
          · simp only [h0j, ↓reduceIte]
            have h := hsameEq_imp_eq hf h0j
            simpa [happ0] using h
          · simp [h0j]
        right_inv := fun ⟨f, hf⟩ => by
          apply Subtype.ext; funext j
          dsimp only [shift]
          by_cases h0j : sameEq 0 (Fin.natAdd 1 j)
          · simp only [h0j, ↓reduceIte]
            have h := hsameEq_imp_eq hf h0j
            simpa [happ0] using h
          · simp [h0j] }
  have h1in : (fun _ : Fin 1 => (1 : Fin 4)) ∈ existsMaxBlockSet posOnly (evalQAtoms atoms) := by
    rw [heq]; simp
  have h0in : (fun _ : Fin 1 => (0 : Fin 4)) ∈ existsMaxBlockSet posOnly (evalQAtoms atoms) := by
    refine ⟨?_, h1in.2⟩
    rw [hrecolor 0 1]
    exact h1in.1
  rw [heq] at h0in
  simp at h0in

/-- **Proposition 3(a) (`PROOF.md`, §5 — Refutation of Lemma `lem:max-clones-implementations`):**
`{1, 2, 3}` belongs to `⟨{Q}⟩_{max-∃}` and `⟨{Q}⟩_{max}`, yet has NO single-block
max-implementation over `{Q, =_D}`. -/
theorem prop3a_refute_max_clones_implementations (posOnly : Bool) :
    MaxExistCoClone posOnly {QRel} U123Rel ∧
    MaxCoClone posOnly {QRel} U123Rel ∧
    (∀ {q : ℕ}, 1 ≤ q → ∀ atoms : List (QAtom q),
      existsMaxBlockSet posOnly (n := 1) (m := q) (evalQAtoms atoms) ≠ U123Rel.tuples) :=
  ⟨u123_mem_maxExistCoClone_Q posOnly,
   maxExistCoClone_subset_maxCoClone posOnly {QRel} (u123_mem_maxExistCoClone_Q posOnly),
   fun hq atoms => u123_no_single_block_max_impl posOnly hq atoms⟩

end Proposition3a

/-! ## Section 4: Proposition 3(b) — Non-Regular Max-Co-Clone for Every `|D| ≥ 6` -/

section Proposition3b
open scoped Classical

/-- The binary relation `B = ({d0} × {d3}) ∪ ({d1, d2} × {d4, d5})` on `D`. -/
def BPair {D : Type*} (d0 d1 d2 d3 d4 d5 : D) (x y : D) : Prop :=
  (x = d0 ∧ y = d3) ∨ ((x = d1 ∨ x = d2) ∧ (y = d4 ∨ y = d5))

abbrev BRel {D : Type*} (d0 d1 d2 d3 d4 d5 : D) : Rel D :=
  ⟨2, by omega, { t | BPair d0 d1 d2 d3 d4 d5 (t 0) (t 1) }⟩

abbrev S12Rel {D : Type*} (d1 d2 : D) : Rel D :=
  ⟨1, by omega, { t | t 0 = d1 ∨ t 0 = d2 }⟩

abbrev S45Rel {D : Type*} (d4 d5 : D) : Rel D :=
  ⟨1, by omega, { t | t 0 = d4 ∨ t 0 = d5 }⟩

abbrev ProjBRel {D : Type*} (d0 d1 d2 : D) : Rel D :=
  ⟨1, by omega, { t | t 0 = d0 ∨ t 0 = d1 ∨ t 0 = d2 }⟩

/-- Atomic formulas over `{=_D, B, {d1, d2}, {d4, d5}}`. -/
inductive BAtom (n : ℕ)
  | eq (i j : Fin n)
  | brel (i j : Fin n)
  | s12 (i : Fin n)
  | s45 (i : Fin n)

def evalBAtom {D : Type*} (d0 d1 d2 d3 d4 d5 : D) {n : ℕ} : BAtom n → (Fin n → D) → Prop
  | BAtom.eq i j, t => t i = t j
  | BAtom.brel i j, t => BPair d0 d1 d2 d3 d4 d5 (t i) (t j)
  | BAtom.s12 i, t => t i = d1 ∨ t i = d2
  | BAtom.s45 i, t => t i = d4 ∨ t i = d5

def evalBAtoms {D : Type*} (d0 d1 d2 d3 d4 d5 : D) {n : ℕ} (atoms : List (BAtom n)) :
    Set (Fin n → D) :=
  { t | ∀ a ∈ atoms, evalBAtom d0 d1 d2 d3 d4 d5 a t }

/-- The plain co-clone `ℳ_B = ⟨{=_D, B, {d1, d2}, {d4, d5}}⟩_plain`. -/
def MBPlain {D : Type*} (d0 d1 d2 d3 d4 d5 : D) : Set (Rel D) :=
  { R | R.tuples = ∅ ∨
        ∃ atoms : List (BAtom R.arity), R.tuples = evalBAtoms d0 d1 d2 d3 d4 d5 atoms }

def mapBAtom {m n : ℕ} (σ : Fin m → Fin n) : BAtom m → BAtom n
  | BAtom.eq i j => BAtom.eq (σ i) (σ j)
  | BAtom.brel i j => BAtom.brel (σ i) (σ j)
  | BAtom.s12 i => BAtom.s12 (σ i)
  | BAtom.s45 i => BAtom.s45 (σ i)

private lemma evalBAtom_map {D : Type*} (d0 d1 d2 d3 d4 d5 : D) {m n : ℕ}
    (σ : Fin m → Fin n) (a : BAtom m) (t : Fin n → D) :
    evalBAtom d0 d1 d2 d3 d4 d5 (mapBAtom σ a) t ↔
    evalBAtom d0 d1 d2 d3 d4 d5 a (fun i => t (σ i)) := by
  cases a <;> rfl

/-- Promotion endomorphism: sends `d0 ↦ d1`, `d3 ↦ d4`, and fixes all other elements of `D`. -/
noncomputable def promoteB {D : Type*} (d0 d1 d3 d4 : D) (x : D) : D :=
  if x = d0 then d1 else if x = d3 then d4 else x

/-- Six pairwise distinct elements of `D`. -/
structure SixDistinct (D : Type*) where
  d : Fin 6 → D
  inj : Function.Injective d

private lemma exists_sixDistinct {D : Type*} [Fintype D] (hD : 6 ≤ Fintype.card D) :
    Nonempty (SixDistinct D) := by
  let e := Fintype.equivFin D
  refine ⟨⟨fun i => e.symm ⟨i.val, by omega⟩, fun i j h => ?_⟩⟩
  have := e.symm.injective h
  exact Fin.ext (by simpa using congrArg Fin.val this)

private lemma SixDistinct.ne_of_ne {D : Type*} (s : SixDistinct D) {i j : Fin 6} (h : i ≠ j) :
    s.d i ≠ s.d j :=
  fun heq => h (s.inj heq)

/-- `ℳ_B` is closed under arbitrary multi-variable block max-quantification `∃_max(y)`. -/
theorem isMaxCoClone_MBPlain {D : Type*} [Fintype D] (posOnly : Bool) (s : SixDistinct D) :
    IsMaxCoClone posOnly (MBPlain (s.d 0) (s.d 1) (s.d 2) (s.d 3) (s.d 4) (s.d 5)) := by
  set d0 := s.d 0; set d1 := s.d 1; set d2 := s.d 2
  set d3 := s.d 3; set d4 := s.d 4; set d5 := s.d 5
  have hne : ∀ {i j : Fin 6}, i ≠ j → s.d i ≠ s.d j := fun h => s.ne_of_ne h
  have h01 : d0 ≠ d1 := hne (by decide); have h02 : d0 ≠ d2 := hne (by decide)
  have h03 : d0 ≠ d3 := hne (by decide); have h04 : d0 ≠ d4 := hne (by decide)
  have h05 : d0 ≠ d5 := hne (by decide); have h12 : d1 ≠ d2 := hne (by decide)
  have h13 : d1 ≠ d3 := hne (by decide); have h14 : d1 ≠ d4 := hne (by decide)
  have h15 : d1 ≠ d5 := hne (by decide); have h23 : d2 ≠ d3 := hne (by decide)
  have h24 : d2 ≠ d4 := hne (by decide); have h25 : d2 ≠ d5 := hne (by decide)
  have h34 : d3 ≠ d4 := hne (by decide); have h35 : d3 ≠ d5 := hne (by decide)
  have h45 : d4 ≠ d5 := hne (by decide)
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- eqRel
    right; refine ⟨[BAtom.eq 0 1], ?_⟩; ext t; simp [eqRel, evalBAtoms, evalBAtom]
  · -- reindexRel
    intro R r' hr' σ hR
    rcases hR with hemp | ⟨atoms, hat⟩
    · left; ext t; simp [hemp]
    · right
      refine ⟨atoms.map (mapBAtom σ), ?_⟩
      ext t
      simp only [hat, evalBAtoms, Set.mem_ofPred_eq, List.mem_map]
      constructor
      · rintro h a' ⟨a, ha, rfl⟩; exact (evalBAtom_map d0 d1 d2 d3 d4 d5 σ a t).mpr (h a ha)
      · intro h a ha; exact (evalBAtom_map d0 d1 d2 d3 d4 d5 σ a t).mp (h _ ⟨a, ha, rfl⟩)
  · -- conjRel
    intro R₁ R₂ h hR₁ hR₂
    rcases hR₁ with hemp₁ | ⟨at₁, hat₁⟩
    · left; ext t; simp [hemp₁]
    · rcases hR₂ with hemp₂ | ⟨at₂, hat₂⟩
      · left; ext t; simp [hemp₂]
      · right
        refine ⟨at₁ ++ at₂.map (mapBAtom (Fin.cast h.symm)), ?_⟩
        ext t
        simp only [hat₁, hat₂, Set.mem_inter_iff, evalBAtoms, Set.mem_ofPred_eq,
          List.mem_append, List.mem_map]
        constructor
        · rintro ⟨h₁, h₂⟩ a (ha | ⟨a₂, ha₂, rfl⟩)
          · exact h₁ a ha
          · exact (evalBAtom_map d0 d1 d2 d3 d4 d5 (Fin.cast h.symm) a₂ t).mpr (h₂ a₂ ha₂)
        · intro hall
          refine ⟨fun a ha => hall a (Or.inl ha), fun a₂ ha₂ => ?_⟩
          exact (evalBAtom_map d0 d1 d2 d3 d4 d5 (Fin.cast h.symm) a₂ t).mp
            (hall _ (Or.inr ⟨a₂, ha₂, rfl⟩))
  · -- existsMaxBlock
    intro n m hn hm Φ hΦ
    by_cases hneΦ : Φ.Nonempty
    swap
    · have hemp : Φ = ∅ := Set.not_nonempty_iff_eq_empty.mp hneΦ
      subst hemp
      have hcard0 : ∀ a : Fin n → D, fiberCardBlock (m := m) (∅ : Set (Fin (n + m) → D)) a = 0 := by
        intro a; unfold fiberCardBlock
        exact card_eq_zero_of_not (fun ⟨_, hb⟩ => hb)
      have hmax0 : maxFiberBlock (m := m) (∅ : Set (Fin (n + m) → D)) = 0 := by
        apply Nat.le_zero.mp; rw [maxFiberBlock_le_iff]; intro a; rw [hcard0 a]
      cases posOnly
      · right; refine ⟨[], ?_⟩; ext a; simp [existsMaxBlockSet, hcard0, hmax0, evalBAtoms]
      · left; ext a; simp [existsMaxBlockSet, hmax0]
    rcases hΦ with hemp | ⟨atoms, hΦeq⟩
    · dsimp only at hemp; exfalso; rcases hneΦ with ⟨w, hw⟩; rw [hemp] at hw; exact hw
    dsimp only at hΦeq
    rcases hneΦ with ⟨t₀, ht₀⟩
    rw [hΦeq] at ht₀
    -- Equality closure and component closure on V = Fin (n + m)
    let sameEq : Fin (n + m) → Fin (n + m) → Prop :=
      Relation.EqvGen (fun u v => BAtom.eq u v ∈ atoms)
    let sameComp : Fin (n + m) → Fin (n + m) → Prop :=
      Relation.EqvGen (fun u v => BAtom.eq u v ∈ atoms ∨ BAtom.brel u v ∈ atoms)
    have hsameEq_imp_eq : ∀ {t}, t ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms →
        ∀ {u v}, sameEq u v → t u = t v := by
      intro t ht u v huv
      induction huv with
      | rel a b h => exact ht (BAtom.eq a b) h
      | refl _ => rfl
      | symm _ _ _ ih => exact ih.symm
      | trans _ _ _ _ _ ih1 ih2 => exact ih1.trans ih2
    have hsameEq_imp_comp : ∀ {u v}, sameEq u v → sameComp u v := by
      intro u v huv
      induction huv with
      | rel a b h => exact Relation.EqvGen.rel a b (Or.inl h)
      | refl a => exact Relation.EqvGen.refl a
      | symm _ _ _ ih => exact Relation.EqvGen.symm _ _ ih
      | trans _ _ _ _ _ ih1 ih2 => exact Relation.EqvGen.trans _ _ _ ih1 ih2
    -- Type-0 vs Type-1 propagation across sameComp
    let isT0 : D → Prop := fun x => x = d0 ∨ x = d3
    let isT1 : D → Prop := fun x => x = d1 ∨ x = d2 ∨ x = d4 ∨ x = d5
    let isLeft : D → Prop := fun x => x = d0 ∨ x = d1 ∨ x = d2
    let isRight : D → Prop := fun x => x = d3 ∨ x = d4 ∨ x = d5
    have hcomp_T0 : ∀ {t}, t ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms →
        ∀ {u v}, sameComp u v → (isT0 (t u) ↔ isT0 (t v)) := by
      intro t ht u v huv
      induction huv with
      | rel a b h =>
        rcases h with he | hb
        · rw [ht (BAtom.eq a b) he]
        · have hp := ht (BAtom.brel a b) hb
          rcases hp with ⟨ha, hb'⟩ | ⟨ha | ha, hb' | hb'⟩ <;>
            simp [isT0, ha, hb', h01.symm, h02.symm, h04.symm, h05.symm, h13, h23, h34.symm, h35.symm]
      | refl _ => rfl
      | symm _ _ _ ih => exact ih.symm
      | trans _ _ _ _ _ ih1 ih2 => exact ih1.trans ih2
    have hcomp_T1 : ∀ {t}, t ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms →
        ∀ {u v}, sameComp u v → (isT1 (t u) ↔ isT1 (t v)) := by
      intro t ht u v huv
      induction huv with
      | rel a b h =>
        rcases h with he | hb
        · rw [ht (BAtom.eq a b) he]
        · have hp := ht (BAtom.brel a b) hb
          rcases hp with ⟨ha, hb'⟩ | ⟨ha | ha, hb' | hb'⟩ <;>
            simp [isT1, ha, hb', h01, h02, h04, h05, h13.symm, h23.symm, h34, h35]
      | refl _ => rfl
      | symm _ _ _ ih => exact ih.symm
      | trans _ _ _ _ _ ih1 ih2 => exact ih1.trans ih2
    -- Any two valid assignments on a component agree on Left/Right polarity across B-edges
    have hcomp_LR_iff : ∀ {t₁ t₂}, t₁ ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms →
        t₂ ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms →
        ∀ {u v}, sameComp u v →
          ((isLeft (t₁ u) ↔ isLeft (t₂ u)) ↔ (isLeft (t₁ v) ↔ isLeft (t₂ v))) := by
      intro t₁ t₂ ht₁ ht₂ u v huv
      induction huv with
      | rel a b h =>
        rcases h with he | hb
        · rw [ht₁ (BAtom.eq a b) he, ht₂ (BAtom.eq a b) he]
        · have hp1 := ht₁ (BAtom.brel a b) hb
          have hp2 := ht₂ (BAtom.brel a b) hb
          have ha1 : isLeft (t₁ a) := by
            rcases hp1 with ⟨h', _⟩ | ⟨h' | h', _⟩ <;> simp [isLeft, h']
          have ha2 : isLeft (t₂ a) := by
            rcases hp2 with ⟨h', _⟩ | ⟨h' | h', _⟩ <;> simp [isLeft, h']
          have hb1 : ¬ isLeft (t₁ b) := by
            rcases hp1 with ⟨_, h'⟩ | ⟨_, h' | h'⟩ <;>
              simp [isLeft, h', h03.symm, h13.symm, h23.symm, h04.symm, h14.symm, h24.symm,
                    h05.symm, h15.symm, h25.symm]
          have hb2 : ¬ isLeft (t₂ b) := by
            rcases hp2 with ⟨_, h'⟩ | ⟨_, h' | h'⟩ <;>
              simp [isLeft, h', h03.symm, h13.symm, h23.symm, h04.symm, h14.symm, h24.symm,
                    h05.symm, h15.symm, h25.symm]
          simp [ha1, ha2, hb1, hb2]
      | refl _ => rfl
      | symm _ _ _ ih => exact ih.symm
      | trans _ _ _ _ _ ih1 ih2 => exact ih1.trans ih2
    have hcomp_inB_iff : ∀ {t}, t ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms →
        ∀ {u v}, sameComp u v →
          ((isLeft (t u) ∨ isRight (t u)) ↔ (isLeft (t v) ∨ isRight (t v))) := by
      intro t ht u v huv
      induction huv with
      | rel a b h =>
        rcases h with he | hb
        · rw [ht (BAtom.eq a b) he]
        · have hp := ht (BAtom.brel a b) hb
          have ha : isLeft (t a) := by
            rcases hp with ⟨h', _⟩ | ⟨h' | h', _⟩ <;> simp [isLeft, h']
          have hb' : isRight (t b) := by
            rcases hp with ⟨_, h'⟩ | ⟨_, h' | h'⟩ <;> simp [isRight, h']
          simp [ha, hb']
      | refl _ => rfl
      | symm _ _ _ ih => exact ih.symm
      | trans _ _ _ _ _ ih1 ih2 => exact ih1.trans ih2
    have hnot_LR : ∀ x : D, ¬ (isLeft x ∧ isRight x) := by
      rintro x ⟨hL, hR⟩
      rcases hL with rfl | rfl | rfl <;> rcases hR with h | h | h
      all_goals
        first | exact h03 h | exact h04 h | exact h05 h
              | exact h13 h | exact h14 h | exact h15 h
              | exact h23 h | exact h24 h | exact h25 h
    -- If sameComp u v and ¬ sameEq u v, then u's component contains a B-edge!
    have hex_B_edge_of_comp_ne_eq : ∀ {u v}, sameComp u v → ¬ sameEq u v →
        ∃ a b, BAtom.brel a b ∈ atoms ∧ sameComp u a := by
      intro u v huv
      induction huv with
      | rel a b h =>
        intro hne
        rcases h with he | hb
        · exact (hne (Relation.EqvGen.rel a b he)).elim
        · exact ⟨a, b, hb, Relation.EqvGen.refl a⟩
      | refl a => intro hne; exact (hne (Relation.EqvGen.refl a)).elim
      | symm a b h ih =>
        intro hne
        rcases ih (fun he => hne (Relation.EqvGen.symm _ _ he)) with ⟨x, y, hxy, hax⟩
        exact ⟨x, y, hxy, Relation.EqvGen.trans _ _ _ (Relation.EqvGen.symm _ _ h) hax⟩
      | trans a b c h1 h2 ih1 ih2 =>
        intro hne
        by_cases hab : sameEq a b
        · have hbc : ¬ sameEq b c := fun h => hne (Relation.EqvGen.trans _ _ _ hab h)
          rcases ih2 hbc with ⟨x, y, hxy, hbx⟩
          exact ⟨x, y, hxy, Relation.EqvGen.trans _ _ _ h1 hbx⟩
        · exact ih1 hab
    -- Consequence: on any vertex u connected to a B-edge, t u ∈ {d0..d5} and Left/Right matches t₀!
    have hBComp_props : ∀ {u a b}, BAtom.brel a b ∈ atoms → sameComp u a →
        ∀ {t}, t ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms →
          (isLeft (t u) ∨ isRight (t u)) ∧
          (isLeft (t u) ↔ isLeft (t₀ u)) ∧
          (isRight (t u) ↔ isRight (t₀ u)) := by
      intro u a b hab hua t ht
      have hpa := ht (BAtom.brel a b) hab
      have hpa0 := ht₀ (BAtom.brel a b) hab
      have ha : isLeft (t a) := by rcases hpa with ⟨h', _⟩ | ⟨h' | h', _⟩ <;> simp [isLeft, h']
      have ha0 : isLeft (t₀ a) := by rcases hpa0 with ⟨h', _⟩ | ⟨h' | h', _⟩ <;> simp [isLeft, h']
      have hin : isLeft (t u) ∨ isRight (t u) := (hcomp_inB_iff ht hua).mpr (Or.inl ha)
      have hin0 : isLeft (t₀ u) ∨ isRight (t₀ u) := (hcomp_inB_iff ht₀ hua).mpr (Or.inl ha0)
      have hL : isLeft (t u) ↔ isLeft (t₀ u) := (hcomp_LR_iff ht ht₀ hua).mpr (by simp [ha, ha0])
      have hR : isRight (t u) ↔ isRight (t₀ u) := by
        constructor
        · intro hru
          rcases hin0 with hl0 | hr0
          · exact (hnot_LR (t u) ⟨hL.mpr hl0, hru⟩).elim
          · exact hr0
        · intro hr0
          rcases hin with hl | hr
          · exact (hnot_LR (t₀ u) ⟨hL.mp hl, hr0⟩).elim
          · exact hr
      exact ⟨hin, hL, hR⟩
    -- Promotion preserves every B-atom!
    have hprom_atom : ∀ {t}, t ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms →
        (fun z => promoteB d0 d1 d3 d4 (t z)) ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms := by
      intro t ht a ha
      cases a with
      | eq u v =>
        dsimp [evalBAtom]; rw [ht (BAtom.eq u v) ha]
      | brel u v =>
        have hp := ht (BAtom.brel u v) ha
        dsimp [evalBAtom, BPair, promoteB] at hp ⊢
        rcases hp with ⟨hu, hv⟩ | ⟨hu | hu, hv | hv⟩ <;>
          simp [hu, hv, h01.symm, h02.symm, h03.symm, h04.symm, h05.symm, h13, h23, h34.symm, h35.symm]
      | s12 u =>
        have hp := ht (BAtom.s12 u) ha
        dsimp [evalBAtom, promoteB] at hp ⊢
        rcases hp with hu | hu <;> simp [hu, h01.symm, h02.symm, h13, h23]
      | s45 u =>
        have hp := ht (BAtom.s45 u) ha
        dsimp [evalBAtom, promoteB] at hp ⊢
        rcases hp with hu | hu <;> simp [hu, h04.symm, h05.symm, h34.symm, h35.symm]
    -- Define mixed vertex: sameComp to an aux vertex j that is NOT sameEq to any free variable
    let isFreeAux (j : Fin m) : Prop := ∃ i : Fin n, sameEq (Fin.castAdd m i) (Fin.natAdd n j)
    let isMixed (u : Fin (n + m)) : Prop :=
      ∃ j : Fin m, sameComp u (Fin.natAdd n j) ∧ ¬ isFreeAux j
    have hmixed_has_B : ∀ {i : Fin n}, isMixed (Fin.castAdd m i) →
        ∃ a b, BAtom.brel a b ∈ atoms ∧ sameComp (Fin.castAdd m i) a := by
      rintro i ⟨j, hcomp, hnotfree⟩
      exact hex_B_edge_of_comp_ne_eq hcomp (fun heq => hnotfree ⟨i, heq⟩)
    -- Construct the free-variable BAtom list characterizing optimal assignments
    let freeAtoms : List (BAtom n) :=
      ((List.finRange n).flatMap fun i₁ =>
        ((List.finRange n).filter fun i₂ =>
          decide (sameEq (Fin.castAdd m i₁) (Fin.castAdd m i₂))).map fun i₂ => BAtom.eq i₁ i₂) ++
      ((List.finRange n).flatMap fun i₁ =>
        ((List.finRange n).filter fun i₂ =>
          decide (∃ u v, BAtom.brel u v ∈ atoms ∧
            sameEq u (Fin.castAdd m i₁) ∧ sameEq v (Fin.castAdd m i₂))).map fun i₂ => BAtom.brel i₁ i₂) ++
      (((List.finRange n).filter fun i =>
          decide (∃ u, BAtom.s12 u ∈ atoms ∧ sameEq u (Fin.castAdd m i))).map BAtom.s12) ++
      (((List.finRange n).filter fun i =>
          decide (∃ u, BAtom.s45 u ∈ atoms ∧ sameEq u (Fin.castAdd m i))).map BAtom.s45) ++
      (((List.finRange n).filter fun i =>
          decide (isMixed (Fin.castAdd m i) ∧ isLeft (t₀ (Fin.castAdd m i)))).map BAtom.s12) ++
      (((List.finRange n).filter fun i =>
          decide (isMixed (Fin.castAdd m i) ∧ isRight (t₀ (Fin.castAdd m i)))).map BAtom.s45)
    have hFree_iff : ∀ a : Fin n → D,
        a ∈ evalBAtoms d0 d1 d2 d3 d4 d5 freeAtoms ↔
          (∀ i₁ i₂, sameEq (Fin.castAdd m i₁) (Fin.castAdd m i₂) → a i₁ = a i₂) ∧
          (∀ i₁ i₂ u v, BAtom.brel u v ∈ atoms →
            sameEq u (Fin.castAdd m i₁) → sameEq v (Fin.castAdd m i₂) →
            BPair d0 d1 d2 d3 d4 d5 (a i₁) (a i₂)) ∧
          (∀ i u, BAtom.s12 u ∈ atoms → sameEq u (Fin.castAdd m i) → a i = d1 ∨ a i = d2) ∧
          (∀ i u, BAtom.s45 u ∈ atoms → sameEq u (Fin.castAdd m i) → a i = d4 ∨ a i = d5) ∧
          (∀ i, isMixed (Fin.castAdd m i) → isLeft (t₀ (Fin.castAdd m i)) → a i = d1 ∨ a i = d2) ∧
          (∀ i, isMixed (Fin.castAdd m i) → isRight (t₀ (Fin.castAdd m i)) → a i = d4 ∨ a i = d5) := by
      intro a
      simp only [freeAtoms, evalBAtoms, Set.mem_ofPred_eq, List.mem_append, List.mem_flatMap,
        List.mem_map, List.mem_filter, List.mem_finRange, true_and, decide_eq_true_eq]
      constructor
      · intro h
        refine ⟨fun i₁ i₂ heq => ?_, fun i₁ i₂ u v hb hu hv => ?_, fun i u hs hu => ?_,
          fun i u hs hu => ?_, fun i hm hl => ?_, fun i hm hr => ?_⟩
        · exact h (BAtom.eq i₁ i₂) (Or.inl (Or.inl (Or.inl (Or.inl (Or.inl ⟨i₁, i₂, heq, rfl⟩)))))
        · exact h (BAtom.brel i₁ i₂)
            (Or.inl (Or.inl (Or.inl (Or.inl (Or.inr ⟨i₁, i₂, ⟨u, v, hb, hu, hv⟩, rfl⟩)))))
        · exact h (BAtom.s12 i) (Or.inl (Or.inl (Or.inl (Or.inr ⟨i, ⟨u, hs, hu⟩, rfl⟩))))
        · exact h (BAtom.s45 i) (Or.inl (Or.inl (Or.inr ⟨i, ⟨u, hs, hu⟩, rfl⟩)))
        · exact h (BAtom.s12 i) (Or.inl (Or.inr ⟨i, ⟨hm, hl⟩, rfl⟩))
        · exact h (BAtom.s45 i) (Or.inr ⟨i, ⟨hm, hr⟩, rfl⟩)
      · rintro ⟨h1, h2, h3, h4, h5, h6⟩ at' hat'
        rcases hat' with (((((⟨i₁, i₂, heq, rfl⟩ | ⟨i₁, i₂, ⟨u, v, hb, hu, hv⟩, rfl⟩) |
          ⟨i, ⟨u, hs, hu⟩, rfl⟩) | ⟨i, ⟨u, hs, hu⟩, rfl⟩) | ⟨i, ⟨hm, hl⟩, rfl⟩) |
          ⟨i, ⟨hm, hr⟩, rfl⟩)
        · exact h1 i₁ i₂ heq
        · exact h2 i₁ i₂ u v hb hu hv
        · exact h3 i u hs hu
        · exact h4 i u hs hu
        · exact h5 i hm hl
        · exact h6 i hm hr
    -- Step A: Every a ∈ evalBAtoms freeAtoms is satisfiable (has an extension b)!
    have hFree_sat : ∀ a, a ∈ evalBAtoms d0 d1 d2 d3 d4 d5 freeAtoms →
        ∃ b : Fin m → D, Fin.append a b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms := by
      intro a ha
      rcases (hFree_iff a).mp ha with ⟨hEq, hB, h12a, h45a, hMixL, hMixR⟩
      let t : Fin (n + m) → D := fun z =>
        if hz : ∃ i : Fin n, sameEq (Fin.castAdd m i) z then
          a (Classical.choose hz)
        else
          promoteB d0 d1 d3 d4 (t₀ z)
      have ht_free : ∀ i : Fin n, t (Fin.castAdd m i) = a i := by
        intro i
        have hex : ∃ i' : Fin n, sameEq (Fin.castAdd m i') (Fin.castAdd m i) :=
          ⟨i, Relation.EqvGen.refl _⟩
        simp only [t, hex, ↓reduceDIte]
        exact hEq _ i (Classical.choose_spec hex)
      have ht_append : Fin.append a (fun j => t (Fin.natAdd n j)) = t := by
        funext z
        refine Fin.addCases (fun i => ?_) (fun j => ?_) z
        · simp [Fin.append, ht_free]
        · simp [Fin.append]
      refine ⟨fun j => t (Fin.natAdd n j), ?_⟩
      rw [ht_append]
      intro at' hat'
      cases at' with
      | eq u v =>
        dsimp [evalBAtom]
        have heq_uv : sameEq u v := Relation.EqvGen.rel u v hat'
        by_cases hu : ∃ i : Fin n, sameEq (Fin.castAdd m i) u
        · have hv : ∃ i : Fin n, sameEq (Fin.castAdd m i) v :=
            let ⟨i, hi⟩ := hu; ⟨i, Relation.EqvGen.trans _ _ _ hi heq_uv⟩
          simp only [t, hu, hv, ↓reduceDIte]
          exact hEq _ _ (Relation.EqvGen.trans _ _ _ (Classical.choose_spec hu)
            (Relation.EqvGen.trans _ _ _ heq_uv (Relation.EqvGen.symm _ _ (Classical.choose_spec hv))))
        · have hv : ¬ ∃ i : Fin n, sameEq (Fin.castAdd m i) v := fun ⟨i, hi⟩ =>
            hu ⟨i, Relation.EqvGen.trans _ _ _ hi (Relation.EqvGen.symm _ _ heq_uv)⟩
          simp only [t, hu, hv, ↓reduceDIte]
          rw [ht₀ (BAtom.eq u v) hat']
      | brel u v =>
        dsimp [evalBAtom]
        by_cases hu : ∃ i : Fin n, sameEq (Fin.castAdd m i) u
        · by_cases hv : ∃ i : Fin n, sameEq (Fin.castAdd m i) v
          · simp only [t, hu, hv, ↓reduceDIte]
            exact hB _ _ u v hat' (Relation.EqvGen.symm _ _ (Classical.choose_spec hu))
              (Relation.EqvGen.symm _ _ (Classical.choose_spec hv))
          · simp only [t, hu, hv, ↓reduceDIte]
            set i₁ := Classical.choose hu
            have hi₁ : sameEq (Fin.castAdd m i₁) u := Classical.choose_spec hu
            -- v is not sameEq to any free var, so v = Fin.natAdd n j for some non-free j
            have hv_aux : ∃ j : Fin m, v = Fin.natAdd n j ∧ ¬ isFreeAux j := by
              induction v using Fin.addCases with
              | left i => exact (hv ⟨i, Relation.EqvGen.refl _⟩).elim
              | right j => exact ⟨j, rfl, hv⟩
            rcases hv_aux with ⟨j, rfl, hnotfree⟩
            have hmix : isMixed (Fin.castAdd m i₁) :=
              ⟨j, Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hi₁)
                (Relation.EqvGen.rel u _ (Or.inr hat')), hnotfree⟩
            have hpt0 := ht₀ (BAtom.brel u (Fin.natAdd n j)) hat'
            have hl_u : isLeft (t₀ (Fin.castAdd m i₁)) := by
              rw [hsameEq_imp_eq ht₀ hi₁]
              rcases hpt0 with ⟨h', _⟩ | ⟨h' | h', _⟩ <;> simp [isLeft, h']
            have ha12 : a i₁ = d1 ∨ a i₁ = d2 := hMixL i₁ hmix hl_u
            have hv45 : promoteB d0 d1 d3 d4 (t₀ (Fin.natAdd n j)) = d4 ∨
                        promoteB d0 d1 d3 d4 (t₀ (Fin.natAdd n j)) = d5 := by
              rcases hpt0 with ⟨_, h'⟩ | ⟨_, h' | h'⟩ <;>
                simp [promoteB, h', h03.symm, h04.symm, h05.symm, h34.symm, h35.symm]
            exact Or.inr ⟨ha12, hv45⟩
        · by_cases hv : ∃ i : Fin n, sameEq (Fin.castAdd m i) v
          · simp only [t, hu, hv, ↓reduceDIte]
            set i₂ := Classical.choose hv
            have hi₂ : sameEq (Fin.castAdd m i₂) v := Classical.choose_spec hv
            have hu_aux : ∃ j : Fin m, u = Fin.natAdd n j ∧ ¬ isFreeAux j := by
              induction u using Fin.addCases with
              | left i => exact (hu ⟨i, Relation.EqvGen.refl _⟩).elim
              | right j => exact ⟨j, rfl, hu⟩
            rcases hu_aux with ⟨j, rfl, hnotfree⟩
            have hmix : isMixed (Fin.castAdd m i₂) :=
              ⟨j, Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hi₂)
                (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel _ v (Or.inr hat'))), hnotfree⟩
            have hpt0 := ht₀ (BAtom.brel (Fin.natAdd n j) v) hat'
            have hr_v : isRight (t₀ (Fin.castAdd m i₂)) := by
              rw [hsameEq_imp_eq ht₀ hi₂]
              rcases hpt0 with ⟨_, h'⟩ | ⟨_, h' | h'⟩ <;> simp [isRight, h']
            have ha45 : a i₂ = d4 ∨ a i₂ = d5 := hMixR i₂ hmix hr_v
            have hu12 : promoteB d0 d1 d3 d4 (t₀ (Fin.natAdd n j)) = d1 ∨
                        promoteB d0 d1 d3 d4 (t₀ (Fin.natAdd n j)) = d2 := by
              rcases hpt0 with ⟨h', _⟩ | ⟨h' | h', _⟩ <;>
                simp [promoteB, h', h01.symm, h02.symm, h13, h23]
            exact Or.inr ⟨hu12, ha45⟩
          · simp only [t, hu, hv, ↓reduceDIte]
            exact hprom_atom ht₀ (BAtom.brel u v) hat'
      | s12 u =>
        dsimp [evalBAtom]
        by_cases hu : ∃ i : Fin n, sameEq (Fin.castAdd m i) u
        · simp only [t, hu, ↓reduceDIte]
          exact h12a _ u hat' (Relation.EqvGen.symm _ _ (Classical.choose_spec hu))
        · simp only [t, hu, ↓reduceDIte]
          exact hprom_atom ht₀ (BAtom.s12 u) hat'
      | s45 u =>
        dsimp [evalBAtom]
        by_cases hu : ∃ i : Fin n, sameEq (Fin.castAdd m i) u
        · simp only [t, hu, ↓reduceDIte]
          exact h45a _ u hat' (Relation.EqvGen.symm _ _ (Classical.choose_spec hu))
        · simp only [t, hu, ↓reduceDIte]
          exact hprom_atom ht₀ (BAtom.s45 u) hat'
    -- Note promoteB ∘ (Fin.init_block t₀) ∈ evalBAtoms freeAtoms, so freeAtoms is nonempty!
    let aStar : Fin n → D := fun i => promoteB d0 d1 d3 d4 (t₀ (Fin.castAdd m i))
    have haStar_mem : aStar ∈ evalBAtoms d0 d1 d2 d3 d4 d5 freeAtoms := by
      have ht0p := hprom_atom ht₀
      rw [hFree_iff]
      refine ⟨fun i₁ i₂ heq => by dsimp [aStar]; rw [hsameEq_imp_eq ht₀ heq],
        fun i₁ i₂ u v hb hu hv => by
          have hp := ht0p (BAtom.brel u v) hb
          dsimp [evalBAtom, aStar] at hp ⊢
          rw [← hsameEq_imp_eq ht₀ hu, ← hsameEq_imp_eq ht₀ hv]; exact hp,
        fun i u hs hu => by
          have hp := ht0p (BAtom.s12 u) hs
          dsimp [evalBAtom, aStar] at hp ⊢
          rw [← hsameEq_imp_eq ht₀ hu]; exact hp,
        fun i u hs hu => by
          have hp := ht0p (BAtom.s45 u) hs
          dsimp [evalBAtom, aStar] at hp ⊢
          rw [← hsameEq_imp_eq ht₀ hu]; exact hp,
        fun i _ hl => by
          rcases hl with h | h | h <;> simp [aStar, promoteB, h, h01.symm, h02.symm, h13, h23],
        fun i _ hr => by
          rcases hr with h | h | h <;> simp [aStar, promoteB, h, h03.symm, h04.symm, h05.symm, h34.symm, h35.symm]⟩
    -- Step B: All a₁, a₂ ∈ evalBAtoms freeAtoms have the EXACT SAME fiberCardBlock!
    have hFree_eq_card : ∀ a₁ a₂,
        a₁ ∈ evalBAtoms d0 d1 d2 d3 d4 d5 freeAtoms →
        a₂ ∈ evalBAtoms d0 d1 d2 d3 d4 d5 freeAtoms →
        fiberCardBlock Φ a₁ = fiberCardBlock Φ a₂ := by
      intro a₁ a₂ ha₁ ha₂
      rw [hΦeq]
      unfold fiberCardBlock
      let swap : ∀ (x y : Fin n → D),
          x ∈ evalBAtoms d0 d1 d2 d3 d4 d5 freeAtoms →
          y ∈ evalBAtoms d0 d1 d2 d3 d4 d5 freeAtoms →
          { b : Fin m → D // Fin.append x b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms } →
          { b : Fin m → D // Fin.append y b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms } :=
        fun x y hx hy ⟨b, hb⟩ =>
          let t := Fin.append x b
          let t' : Fin (n + m) → D := fun z =>
            if hz : ∃ i : Fin n, sameEq (Fin.castAdd m i) z then y (Classical.choose hz) else t z
          ⟨fun j => t' (Fin.natAdd n j), by
            rcases (hFree_iff y).mp hy with ⟨hyEq, hyB, hy12, hy45, hyMixL, hyMixR⟩
            have ht'_free : ∀ i : Fin n, t' (Fin.castAdd m i) = y i := by
              intro i
              have hex : ∃ i', sameEq (Fin.castAdd m i') (Fin.castAdd m i) := ⟨i, Relation.EqvGen.refl _⟩
              simp only [t', hex, ↓reduceDIte]
              exact hyEq _ i (Classical.choose_spec hex)
            have ht'_app : Fin.append y (fun j => t' (Fin.natAdd n j)) = t' := by
              funext z
              refine Fin.addCases (fun i => ?_) (fun j => ?_) z
              · simp [Fin.append, ht'_free]
              · simp [Fin.append]
            rw [ht'_app]
            intro at' hat'
            cases at' with
            | eq u v =>
              dsimp [evalBAtom]
              have heq_uv : sameEq u v := Relation.EqvGen.rel u v hat'
              by_cases hu : ∃ i : Fin n, sameEq (Fin.castAdd m i) u
              · have hv : ∃ i : Fin n, sameEq (Fin.castAdd m i) v :=
                  let ⟨i, hi⟩ := hu; ⟨i, Relation.EqvGen.trans _ _ _ hi heq_uv⟩
                simp only [t', hu, hv, ↓reduceDIte]
                exact hyEq _ _ (Relation.EqvGen.trans _ _ _ (Classical.choose_spec hu)
                  (Relation.EqvGen.trans _ _ _ heq_uv (Relation.EqvGen.symm _ _ (Classical.choose_spec hv))))
              · have hv : ¬ ∃ i : Fin n, sameEq (Fin.castAdd m i) v := fun ⟨i, hi⟩ =>
                  hu ⟨i, Relation.EqvGen.trans _ _ _ hi (Relation.EqvGen.symm _ _ heq_uv)⟩
                simp only [t', hu, hv, ↓reduceDIte]
                exact hb (BAtom.eq u v) hat'
            | brel u v =>
              dsimp [evalBAtom]
              by_cases hu : ∃ i : Fin n, sameEq (Fin.castAdd m i) u
              · by_cases hv : ∃ i : Fin n, sameEq (Fin.castAdd m i) v
                · simp only [t', hu, hv, ↓reduceDIte]
                  exact hyB _ _ u v hat' (Relation.EqvGen.symm _ _ (Classical.choose_spec hu))
                    (Relation.EqvGen.symm _ _ (Classical.choose_spec hv))
                · simp only [t', hu, hv, ↓reduceDIte]
                  set i₁ := Classical.choose hu
                  have hi₁ : sameEq (Fin.castAdd m i₁) u := Classical.choose_spec hu
                  have hv_aux : ∃ j : Fin m, v = Fin.natAdd n j ∧ ¬ isFreeAux j := by
                    induction v using Fin.addCases with
                    | left i => exact (hv ⟨i, Relation.EqvGen.refl _⟩).elim
                    | right j => exact ⟨j, rfl, hv⟩
                  rcases hv_aux with ⟨j, rfl, hnotfree⟩
                  have hmix : isMixed (Fin.castAdd m i₁) :=
                    ⟨j, Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hi₁)
                      (Relation.EqvGen.rel u _ (Or.inr hat')), hnotfree⟩
                  have hpt0 := ht₀ (BAtom.brel u (Fin.natAdd n j)) hat'
                  have hl_u : isLeft (t₀ (Fin.castAdd m i₁)) := by
                    rw [hsameEq_imp_eq ht₀ hi₁]
                    rcases hpt0 with ⟨h', _⟩ | ⟨h' | h', _⟩ <;> simp [isLeft, h']
                  have hy12' : y i₁ = d1 ∨ y i₁ = d2 := hyMixL i₁ hmix hl_u
                  -- Also x i₁ ∈ {d1, d2}, so t u = x i₁ ∈ {d1, d2}, forcing t (natAdd n j) ∈ {d4, d5}!
                  have hx12' : x i₁ = d1 ∨ x i₁ = d2 := ((hFree_iff x).mp hx).2.2.2.2.1 i₁ hmix hl_u
                  have htu : t u = x i₁ := by
                    dsimp only [t]; rw [← hsameEq_imp_eq hb hi₁]; simp
                  have hpt : BPair d0 d1 d2 d3 d4 d5 (t u) (t (Fin.natAdd n j)) :=
                    hb (BAtom.brel u (Fin.natAdd n j)) hat'
                  rw [htu] at hpt
                  have htv45 : t (Fin.natAdd n j) = d4 ∨ t (Fin.natAdd n j) = d5 := by
                    rcases hpt with ⟨h0, _⟩ | ⟨_, h45⟩
                    · rcases hx12' with h1 | h2
                      · exact (h01 (h0.symm.trans h1)).elim
                      · exact (h02 (h0.symm.trans h2)).elim
                    · exact h45
                  exact Or.inr ⟨hy12', htv45⟩
              · by_cases hv : ∃ i : Fin n, sameEq (Fin.castAdd m i) v
                · simp only [t', hu, hv, ↓reduceDIte]
                  set i₂ := Classical.choose hv
                  have hi₂ : sameEq (Fin.castAdd m i₂) v := Classical.choose_spec hv
                  have hu_aux : ∃ j : Fin m, u = Fin.natAdd n j ∧ ¬ isFreeAux j := by
                    induction u using Fin.addCases with
                    | left i => exact (hu ⟨i, Relation.EqvGen.refl _⟩).elim
                    | right j => exact ⟨j, rfl, hu⟩
                  rcases hu_aux with ⟨j, rfl, hnotfree⟩
                  have hmix : isMixed (Fin.castAdd m i₂) :=
                    ⟨j, Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hi₂)
                      (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel _ v (Or.inr hat'))), hnotfree⟩
                  have hpt0 := ht₀ (BAtom.brel (Fin.natAdd n j) v) hat'
                  have hr_v : isRight (t₀ (Fin.castAdd m i₂)) := by
                    rw [hsameEq_imp_eq ht₀ hi₂]
                    rcases hpt0 with ⟨_, h'⟩ | ⟨_, h' | h'⟩ <;> simp [isRight, h']
                  have hy45' : y i₂ = d4 ∨ y i₂ = d5 := hyMixR i₂ hmix hr_v
                  have hx45' : x i₂ = d4 ∨ x i₂ = d5 := ((hFree_iff x).mp hx).2.2.2.2.2 i₂ hmix hr_v
                  have htv : t v = x i₂ := by
                    dsimp only [t]; rw [← hsameEq_imp_eq hb hi₂]; simp
                  have hpt : BPair d0 d1 d2 d3 d4 d5 (t (Fin.natAdd n j)) (t v) :=
                    hb (BAtom.brel (Fin.natAdd n j) v) hat'
                  rw [htv] at hpt
                  have htu12 : t (Fin.natAdd n j) = d1 ∨ t (Fin.natAdd n j) = d2 := by
                    rcases hpt with ⟨_, h3⟩ | ⟨h12', _⟩
                    · rcases hx45' with h4 | h5
                      · exact (h34 (h3.symm.trans h4)).elim
                      · exact (h35 (h3.symm.trans h5)).elim
                    · exact h12'
                  exact Or.inr ⟨htu12, hy45'⟩
                · simp only [t', hu, hv, ↓reduceDIte]
                  exact hb (BAtom.brel u v) hat'
            | s12 u =>
              dsimp [evalBAtom]
              by_cases hu : ∃ i : Fin n, sameEq (Fin.castAdd m i) u
              · simp only [t', hu, ↓reduceDIte]
                exact hy12 _ u hat' (Relation.EqvGen.symm _ _ (Classical.choose_spec hu))
              · simp only [t', hu, ↓reduceDIte]
                exact hb (BAtom.s12 u) hat'
            | s45 u =>
              dsimp [evalBAtom]
              by_cases hu : ∃ i : Fin n, sameEq (Fin.castAdd m i) u
              · simp only [t', hu, ↓reduceDIte]
                exact hy45 _ u hat' (Relation.EqvGen.symm _ _ (Classical.choose_spec hu))
              · simp only [t', hu, ↓reduceDIte]
                exact hb (BAtom.s45 u) hat'⟩
      refine Fintype.card_congr
        { toFun := swap a₁ a₂ ha₁ ha₂
          invFun := swap a₂ a₁ ha₂ ha₁
          left_inv := fun ⟨b, hb⟩ => by
            apply Subtype.ext; funext j
            dsimp only [swap]
            by_cases hj : ∃ i : Fin n, sameEq (Fin.castAdd m i) (Fin.natAdd n j)
            · simp only [hj, ↓reduceDIte]
              have h := hsameEq_imp_eq hb (Classical.choose_spec hj)
              simpa using h
            · simp [hj]
          right_inv := fun ⟨b, hb⟩ => by
            apply Subtype.ext; funext j
            dsimp only [swap]
            by_cases hj : ∃ i : Fin n, sameEq (Fin.castAdd m i) (Fin.natAdd n j)
            · simp only [hj, ↓reduceDIte]
              have h := hsameEq_imp_eq hb (Classical.choose_spec hj)
              simpa using h
            · simp [hj] }
    -- Step C: Any a ∉ evalBAtoms freeAtoms is strictly suboptimal (fiberCardBlock Φ a < maxFiberBlock Φ)!
    have hNotFree_lt : ∀ a, a ∉ evalBAtoms d0 d1 d2 d3 d4 d5 freeAtoms →
        fiberCardBlock Φ a < maxFiberBlock Φ := by
      intro a haNot
      -- If a is unsatisfiable, fiberCardBlock Φ a = 0 < fiberCardBlock Φ aStar ≤ maxFiberBlock Φ
      by_cases hsat : ∃ b : Fin m → D, Fin.append a b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms
      swap
      · have h0 : fiberCardBlock Φ a = 0 := by
          rw [hΦeq]; unfold fiberCardBlock
          exact Fintype.card_eq_zero_iff.mpr ⟨fun ⟨b, hb⟩ => hsat ⟨b, hb⟩⟩
        rcases hFree_sat aStar haStar_mem with ⟨bStar, hbStar⟩
        have hpos : 0 < fiberCardBlock Φ aStar := by
          rw [hΦeq]; unfold fiberCardBlock
          exact Fintype.card_pos_iff.mpr ⟨⟨bStar, hbStar⟩⟩
        have hle := fiberCardBlock_le_max Φ aStar
        omega
      -- Otherwise a is satisfiable (with witness b₀), so it must satisfy #1-#4 and fail #5 (a mixed Type-0 component!)
      rcases hsat with ⟨b₀, hb₀⟩
      have hCond14 :
          (∀ i₁ i₂, sameEq (Fin.castAdd m i₁) (Fin.castAdd m i₂) → a i₁ = a i₂) ∧
          (∀ i₁ i₂ u v, BAtom.brel u v ∈ atoms →
            sameEq u (Fin.castAdd m i₁) → sameEq v (Fin.castAdd m i₂) →
            BPair d0 d1 d2 d3 d4 d5 (a i₁) (a i₂)) ∧
          (∀ i u, BAtom.s12 u ∈ atoms → sameEq u (Fin.castAdd m i) → a i = d1 ∨ a i = d2) ∧
          (∀ i u, BAtom.s45 u ∈ atoms → sameEq u (Fin.castAdd m i) → a i = d4 ∨ a i = d5) := by
        refine ⟨fun i₁ i₂ heq => by simpa using hsameEq_imp_eq hb₀ heq,
          fun i₁ i₂ u v hb hu hv => by
            have hp := hb₀ (BAtom.brel u v) hb
            dsimp [evalBAtom] at hp
            rw [hsameEq_imp_eq hb₀ hu, hsameEq_imp_eq hb₀ hv] at hp
            simpa using hp,
          fun i u hs hu => by
            have hp := hb₀ (BAtom.s12 u) hs
            dsimp [evalBAtom] at hp
            rw [hsameEq_imp_eq hb₀ hu] at hp
            simpa using hp,
          fun i u hs hu => by
            have hp := hb₀ (BAtom.s45 u) hs
            dsimp [evalBAtom] at hp
            rw [hsameEq_imp_eq hb₀ hu] at hp
            simpa using hp⟩
      -- Hence there is a mixed free variable i₀ with isT0 (a i₀)!
      have hfail_mix : ∃ i₀ : Fin n, isMixed (Fin.castAdd m i₀) ∧ isT0 (a i₀) := by
        by_contra hno
        push Not at hno
        apply haNot
        rw [hFree_iff]
        refine ⟨hCond14.1, hCond14.2.1, hCond14.2.2.1, hCond14.2.2.2, ?_, ?_⟩
        · intro i hmix hl0
          rcases hmixed_has_B hmix with ⟨uB, vB, hBedge, hcomp⟩
          have hprops := hBComp_props hBedge hcomp hb₀
          have hl : isLeft (a i) := by simpa using hprops.2.1.mpr hl0
          have hnot0 : ¬ isT0 (a i) := hno i hmix
          rcases hl with h0 | h1 | h2
          · exact (hnot0 (Or.inl h0)).elim
          · exact Or.inl h1
          · exact Or.inr h2
        · intro i hmix hr0
          rcases hmixed_has_B hmix with ⟨uB, vB, hBedge, hcomp⟩
          have hprops := hBComp_props hBedge hcomp hb₀
          have hr : isRight (a i) := by simpa using hprops.2.2.mpr hr0
          have hnot0 : ¬ isT0 (a i) := hno i hmix
          rcases hr with h3 | h4 | h5
          · exact (hnot0 (Or.inr h3)).elim
          · exact Or.inl h4
          · exact Or.inr h5
      rcases hfail_mix with ⟨i₀, hmix0, hT0_i0⟩
      rcases hmix0 with ⟨j₀, hcomp0, hnotfree0⟩
      rcases hmixed_has_B ⟨j₀, hcomp0, hnotfree0⟩ with ⟨uB0, vB0, hBedge0, hcompB0⟩
      -- Promote ONLY the component of i₀: a' has strictly more extensions than a!
      let inC0 (z : Fin (n + m)) : Prop := sameComp (Fin.castAdd m i₀) z
      let a' : Fin n → D := fun i =>
        if inC0 (Fin.castAdd m i) then promoteB d0 d1 d3 d4 (a i) else a i
      -- Every valid extension b of a is UNIQUELY fixed on inC0 (Type-0)!
      have huniq_C0 : ∀ {b : Fin m → D}, Fin.append a b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms →
          ∀ {z : Fin (n + m)}, inC0 z →
            Fin.append a b z = if isLeft (t₀ z) then d0 else d3 := by
        intro b hb z hz
        have hT0z : isT0 (Fin.append a b z) :=
          (hcomp_T0 hb hz).mp (by simpa using hT0_i0)
        have hprops := hBComp_props hBedge0 (Relation.EqvGen.trans _ _ _ (Relation.EqvGen.symm _ _ hz) hcompB0) hb
        by_cases hl : isLeft (t₀ z)
        · simp only [hl, ↓reduceIte]
          have hlz : isLeft (Fin.append a b z) := hprops.2.1.mpr hl
          rcases hT0z with h0 | h3
          · exact h0
          · exfalso
            rcases hlz with h' | h' | h'
            · exact h03 (h'.symm.trans h3)
            · exact h13 (h'.symm.trans h3)
            · exact h23 (h'.symm.trans h3)
        · simp only [hl, ↓reduceIte]
          have hrz : isRight (Fin.append a b z) := by
            rcases hprops.1 with hlz | hrz
            · exact (hl (hprops.2.1.mp hlz)).elim
            · exact hrz
          rcases hT0z with h0 | h3
          · exfalso
            rcases hrz with h' | h' | h'
            · exact h03 (h0.symm.trans h')
            · exact h04 (h0.symm.trans h')
            · exact h05 (h0.symm.trans h')
          · exact h3
      -- Construct injection ext(a) ↪ ext(a')
      let injMap : { b : Fin m → D // Fin.append a b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms } →
                   { b : Fin m → D // Fin.append a' b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms } :=
        fun ⟨b, hb⟩ =>
          let t := Fin.append a b
          let t' : Fin (n + m) → D := fun z => if inC0 z then promoteB d0 d1 d3 d4 (t z) else t z
          ⟨fun j => t' (Fin.natAdd n j), by
            have ht'_app : Fin.append a' (fun j => t' (Fin.natAdd n j)) = t' := by
              funext z
              refine Fin.addCases (fun i => ?_) (fun j => ?_) z
              · simp [Fin.append, a', t', t]
              · simp [Fin.append, t']
            rw [ht'_app]
            intro at' hat'
            cases at' with
            | eq u v =>
              have hiff : inC0 u ↔ inC0 v :=
                ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v (Or.inl hat')),
                 fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v (Or.inl hat')))⟩
              dsimp [evalBAtom]
              by_cases hu : inC0 u
              · simp only [t', hu, hiff.mp hu, ↓reduceIte]
                dsimp only [t]; rw [hb (BAtom.eq u v) hat']
              · have hv : ¬ inC0 v := fun h => hu (hiff.mpr h)
                simp only [t', hu, hv, ↓reduceIte]
                exact hb (BAtom.eq u v) hat'
            | brel u v =>
              have hiff : inC0 u ↔ inC0 v :=
                ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v (Or.inr hat')),
                 fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v (Or.inr hat')))⟩
              dsimp [evalBAtom]
              by_cases hu : inC0 u
              · simp only [t', hu, hiff.mp hu, ↓reduceIte]
                exact hprom_atom hb (BAtom.brel u v) hat'
              · have hv : ¬ inC0 v := fun h => hu (hiff.mpr h)
                simp only [t', hu, hv, ↓reduceIte]
                exact hb (BAtom.brel u v) hat'
            | s12 u =>
              dsimp [evalBAtom]
              by_cases hu : inC0 u
              · simp only [t', hu, ↓reduceIte]
                exact hprom_atom hb (BAtom.s12 u) hat'
              · simp only [t', hu, ↓reduceIte]
                exact hb (BAtom.s12 u) hat'
            | s45 u =>
              dsimp [evalBAtom]
              by_cases hu : inC0 u
              · simp only [t', hu, ↓reduceIte]
                exact hprom_atom hb (BAtom.s45 u) hat'
              · simp only [t', hu, ↓reduceIte]
                exact hb (BAtom.s45 u) hat'⟩
      have hinj : Function.Injective injMap := by
        rintro ⟨b₁, hb₁⟩ ⟨b₂, hb₂⟩ hEq
        apply Subtype.ext; funext j
        by_cases hj : inC0 (Fin.natAdd n j)
        · have h1 := huniq_C0 hb₁ hj
          have h2 := huniq_C0 hb₂ hj
          simp only [Fin.append_right] at h1 h2
          exact h1.trans h2.symm
        · have h := congrFun (congrArg Subtype.val hEq) j
          simpa [injMap, hj] using h
      -- Construct missed witness bStar ∈ ext(a') by flipping j₀'s sameEq class from d1↦d2 or d4↦d5!
      let b0' := (injMap ⟨b₀, hb₀⟩).1
      let t0' := Fin.append a' b0'
      have ht0'_val : ∀ {z}, inC0 z → t0' z = if isLeft (t₀ z) then d1 else d4 := by
        intro z hz
        have ht0'_eq : t0' z = promoteB d0 d1 d3 d4 (Fin.append a b₀ z) := by
          induction z using Fin.addCases with
          | left i => simp [t0', a', hz]
          | right j => simp [t0', b0', injMap, hz]
        rw [ht0'_eq, huniq_C0 hb₀ hz]
        split_ifs <;> simp [promoteB, h03.symm]
      let flipVal : D := if isLeft (t₀ (Fin.natAdd n j₀)) then d2 else d5
      let tStar : Fin (n + m) → D := fun z =>
        if sameEq (Fin.natAdd n j₀) z then flipVal else t0' z
      have htStar_app : Fin.append a' (fun j => tStar (Fin.natAdd n j)) = tStar := by
        funext z
        refine Fin.addCases (fun i => ?_) (fun j => ?_) z
        · have hnot : ¬ sameEq (Fin.natAdd n j₀) (Fin.castAdd m i) := fun h =>
            hnotfree0 ⟨i, Relation.EqvGen.symm _ _ h⟩
          simp [Fin.append, tStar, hnot, t0']
        · simp [Fin.append, tStar]
      have htStar_mem : Fin.append a' (fun j => tStar (Fin.natAdd n j)) ∈
          evalBAtoms d0 d1 d2 d3 d4 d5 atoms := by
        rw [htStar_app]
        have ht0'_mem : t0' ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms := (injMap ⟨b₀, hb₀⟩).2
        intro at' hat'
        cases at' with
        | eq u v =>
          have hiff : sameEq (Fin.natAdd n j₀) u ↔ sameEq (Fin.natAdd n j₀) v :=
            ⟨fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.rel u v hat'),
             fun h => Relation.EqvGen.trans _ _ _ h (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v hat'))⟩
          dsimp [evalBAtom]
          by_cases hu : sameEq (Fin.natAdd n j₀) u
          · simp [tStar, hu, hiff.mp hu]
          · have hv : ¬ sameEq (Fin.natAdd n j₀) v := fun h => hu (hiff.mpr h)
            simp only [tStar, hu, hv, ↓reduceIte]
            exact ht0'_mem (BAtom.eq u v) hat'
        | brel u v =>
          dsimp [evalBAtom]
          have hpt0 := ht₀ (BAtom.brel u v) hat'
          have hlu : isLeft (t₀ u) := by rcases hpt0 with ⟨h', _⟩ | ⟨h' | h', _⟩ <;> simp [isLeft, h']
          have hrv : isRight (t₀ v) := by rcases hpt0 with ⟨_, h'⟩ | ⟨_, h' | h'⟩ <;> simp [isRight, h']
          have hnlv : ¬ isLeft (t₀ v) := fun h => hnot_LR (t₀ v) ⟨h, hrv⟩
          by_cases hu : sameEq (Fin.natAdd n j₀) u
          · have hlj0 : isLeft (t₀ (Fin.natAdd n j₀)) := by rw [hsameEq_imp_eq ht₀ hu]; exact hlu
            have hvnot : ¬ sameEq (Fin.natAdd n j₀) v := fun hv => by
              have := hsameEq_imp_eq ht₀ hv; rw [← this] at hnlv; exact hnlv hlj0
            have hvC : inC0 v := Relation.EqvGen.trans _ _ _ hcomp0
              (Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hu) (Relation.EqvGen.rel u v (Or.inr hat')))
            simp only [tStar, hu, hvnot, ↓reduceIte, flipVal, hlj0, ht0'_val hvC, hnlv]
            exact Or.inr ⟨Or.inr rfl, Or.inl rfl⟩
          · by_cases hv : sameEq (Fin.natAdd n j₀) v
            · have hnlj0 : ¬ isLeft (t₀ (Fin.natAdd n j₀)) := by
                rw [hsameEq_imp_eq ht₀ hv]; exact hnlv
              have huC : inC0 u := Relation.EqvGen.trans _ _ _ hcomp0
                (Relation.EqvGen.trans _ _ _ (hsameEq_imp_comp hv)
                  (Relation.EqvGen.symm _ _ (Relation.EqvGen.rel u v (Or.inr hat'))))
              simp only [tStar, hu, hv, ↓reduceIte, flipVal, hnlj0, ht0'_val huC, hlu]
              exact Or.inr ⟨Or.inl rfl, Or.inr rfl⟩
            · simp only [tStar, hu, hv, ↓reduceIte]
              exact ht0'_mem (BAtom.brel u v) hat'
        | s12 u =>
          dsimp [evalBAtom]
          by_cases hu : sameEq (Fin.natAdd n j₀) u
          · have hlj0 : isLeft (t₀ (Fin.natAdd n j₀)) := by
              rw [hsameEq_imp_eq ht₀ hu]
              rcases ht₀ (BAtom.s12 u) hat' with h' | h' <;> simp [isLeft, h']
            simp [tStar, hu, flipVal, hlj0]
          · simp only [tStar, hu, ↓reduceIte]
            exact ht0'_mem (BAtom.s12 u) hat'
        | s45 u =>
          dsimp [evalBAtom]
          by_cases hu : sameEq (Fin.natAdd n j₀) u
          · have hnlj0 : ¬ isLeft (t₀ (Fin.natAdd n j₀)) := by
              rw [hsameEq_imp_eq ht₀ hu]
              rcases ht₀ (BAtom.s45 u) hat' with h' | h' <;>
                simp [isLeft, h', h04.symm, h14.symm, h24.symm, h05.symm, h15.symm, h25.symm]
            simp [tStar, hu, flipVal, hnlj0]
          · simp only [tStar, hu, ↓reduceIte]
            exact ht0'_mem (BAtom.s45 u) hat'
      let bStar : { b : Fin m → D // Fin.append a' b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms } :=
        ⟨fun j => tStar (Fin.natAdd n j), htStar_mem⟩
      have hnotMem : bStar ∉ Set.range injMap := by
        rintro ⟨⟨b, hb⟩, hEq⟩
        have hj := congrFun (congrArg Subtype.val hEq) j₀
        dsimp only [injMap, bStar, tStar] at hj
        simp only [show inC0 (Fin.natAdd n j₀) from hcomp0,
          show sameEq (Fin.natAdd n j₀) (Fin.natAdd n j₀) from Relation.EqvGen.refl _, ↓reduceIte] at hj
        rw [huniq_C0 hb hcomp0] at hj
        dsimp only [flipVal] at hj
        split_ifs at hj
        · simp [promoteB] at hj; exact h12 hj
        · simp [promoteB, h03.symm] at hj; exact h45 hj
      have hlt_a' : fiberCardBlock Φ a < fiberCardBlock Φ a' := by
        rw [hΦeq]; unfold fiberCardBlock
        have hcard_img : (Finset.univ.image injMap).card =
            Fintype.card { b : Fin m → D // Fin.append a b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms } := by
          rw [Finset.card_image_of_injective _ hinj, Finset.card_univ]
        have hssub : Finset.univ.image injMap ⊂ Finset.univ := by
          rw [Finset.ssubset_iff_subset_ne]
          refine ⟨Finset.subset_univ _, fun hEq => hnotMem ?_⟩
          have hmem : bStar ∈ Finset.univ.image injMap := by rw [hEq]; exact Finset.mem_univ _
          rcases Finset.mem_image.mp hmem with ⟨x, _, hx⟩
          exact ⟨x, hx⟩
        calc Fintype.card { b : Fin m → D // Fin.append a b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms }
            = (Finset.univ.image injMap).card := hcard_img.symm
          _ < (Finset.univ : Finset { b : Fin m → D // Fin.append a' b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms }).card :=
            Finset.card_lt_card hssub
          _ = Fintype.card { b : Fin m → D // Fin.append a' b ∈ evalBAtoms d0 d1 d2 d3 d4 d5 atoms } :=
            Finset.card_univ
      exact lt_of_lt_of_le hlt_a' (fiberCardBlock_le_max Φ a')
    -- Combine Steps A, B, C: existsMaxBlockSet posOnly Φ = evalBAtoms freeAtoms!
    have hmax_eq : maxFiberBlock Φ = fiberCardBlock Φ aStar := by
      have : Nonempty D := ⟨d0⟩
      obtain ⟨aMax, haMax⟩ := exists_attaining_maxFiberBlock Φ
      by_cases hmem : aMax ∈ evalBAtoms d0 d1 d2 d3 d4 d5 freeAtoms
      · rw [← haMax, hFree_eq_card aMax aStar hmem haStar_mem]
      · exfalso
        have hlt := hNotFree_lt aMax hmem
        omega
    have hmax_pos : 0 < maxFiberBlock Φ := by
      rw [hmax_eq, hΦeq]; unfold fiberCardBlock
      rcases hFree_sat aStar haStar_mem with ⟨bStar, hbStar⟩
      exact Fintype.card_pos_iff.mpr ⟨⟨bStar, hbStar⟩⟩
    right
    refine ⟨freeAtoms, ?_⟩
    ext a
    simp only [existsMaxBlockSet, Set.mem_ofPred_eq]
    constructor
    · rintro ⟨hfc, _⟩
      by_contra hnot
      have hlt := hNotFree_lt a hnot
      omega
    · intro ha
      exact ⟨by rw [hmax_eq, hFree_eq_card a aStar ha haStar_mem], fun _ => hmax_pos⟩

/-- **Proposition 3(b) (`PROOF.md`, §5 — Non-Regular Max-Co-Clone for Every `|D| ≥ 6`):**
For every finite domain `D` with `|D| ≥ 6` and both conventions `posOnly : Bool`, there exist six
distinct elements `d0..d5` such that for `B = ({d0}×{d3}) ∪ ({d1,d2}×{d4,d5})`:
1. `MaxCoClone posOnly {B} = MBPlain d0 d1 d2 d3 d4 d5`;
2. `∃ y B(x, y) = {d0, d1, d2} ∉ MaxCoClone posOnly {B}`. -/
theorem prop3b_nonregular_maxCoClone {D : Type*} [Fintype D] (hD : 6 ≤ Fintype.card D)
    (posOnly : Bool) :
    ∃ (s : SixDistinct D),
      let B := BRel (s.d 0) (s.d 1) (s.d 2) (s.d 3) (s.d 4) (s.d 5)
      { R | MaxCoClone posOnly {B} R } =
        MBPlain (s.d 0) (s.d 1) (s.d 2) (s.d 3) (s.d 4) (s.d 5) ∧
      ProjBRel (s.d 0) (s.d 1) (s.d 2) ∉ { R | MaxCoClone posOnly {B} R } := by
  obtain ⟨s⟩ := exists_sixDistinct hD
  refine ⟨s, ?_, ?_⟩
  · set d0 := s.d 0; set d1 := s.d 1; set d2 := s.d 2
    set d3 := s.d 3; set d4 := s.d 4; set d5 := s.d 5
    have hne : ∀ {i j : Fin 6}, i ≠ j → s.d i ≠ s.d j := fun h => s.ne_of_ne h
    have h01 : d0 ≠ d1 := hne (by decide); have h02 : d0 ≠ d2 := hne (by decide)
    have h03 : d0 ≠ d3 := hne (by decide); have h04 : d0 ≠ d4 := hne (by decide)
    have h05 : d0 ≠ d5 := hne (by decide); have h12 : d1 ≠ d2 := hne (by decide)
    have h13 : d1 ≠ d3 := hne (by decide); have h14 : d1 ≠ d4 := hne (by decide)
    have h15 : d1 ≠ d5 := hne (by decide); have h23 : d2 ≠ d3 := hne (by decide)
    have h24 : d2 ≠ d4 := hne (by decide); have h25 : d2 ≠ d5 := hne (by decide)
    have h34 : d3 ≠ d4 := hne (by decide); have h35 : d3 ≠ d5 := hne (by decide)
    have h45 : d4 ≠ d5 := hne (by decide)
    set B := BRel d0 d1 d2 d3 d4 d5
    apply Set.Subset.antisymm
    · -- ⟨{B}⟩_max ⊆ ℳ_B
      refine maxCoClone_subset_of_isMaxCoClone posOnly ?_ (isMaxCoClone_MBPlain posOnly s)
      rw [Set.singleton_subset_iff]
      right; refine ⟨[BAtom.brel 0 1], ?_⟩; ext t; simp [B, BRel, evalBAtoms, evalBAtom]
    · -- ℳ_B ⊆ ⟨{B}⟩_max
      have hB_in : MaxCoClone posOnly {B} B := MaxCoClone.base (Set.mem_singleton _)
      -- Derive S12 = ∃_max y B(x, y)
      have hS12_in : MaxCoClone posOnly {B} (S12Rel d1 d2) := by
        have hEM := maxExistCoClone_subset_maxCoClone posOnly {B}
          (MaxExistCoClone.existsMax (posOnly := posOnly) (n := 1) (by omega)
            (MaxExistCoClone.base (Set.mem_singleton B)))
        have hcard : ∀ x : Fin 1 → D,
            fiberCardOne B.tuples x = if x 0 = d1 ∨ x 0 = d2 then 2 else if x 0 = d0 then 1 else 0 := by
          intro x; unfold fiberCardOne
          by_cases hx12 : x 0 = d1 ∨ x 0 = d2
          · simp only [hx12, ↓reduceIte]
            have e : { b : D // Fin.snoc x b ∈ B.tuples } ≃ Bool :=
              { toFun := fun ⟨b, _⟩ => decide (b = d4)
                invFun := fun fl =>
                  if fl then ⟨d4, show BPair d0 d1 d2 d3 d4 d5 _ _ by simp [BPair, hx12]⟩
                  else ⟨d5, show BPair d0 d1 d2 d3 d4 d5 _ _ by simp [BPair, hx12]⟩
                left_inv := fun ⟨b, hb⟩ => by
                  apply Subtype.ext
                  have hb' : BPair d0 d1 d2 d3 d4 d5 (x 0) b := by simpa [B, BRel] using hb
                  rcases hb' with ⟨hx0, _⟩ | ⟨_, hb45⟩
                  · rcases hx12 with h1 | h2
                    · exact (h01 (hx0.symm.trans h1)).elim
                    · exact (h02 (hx0.symm.trans h2)).elim
                  · rcases hb45 with rfl | rfl
                    · simp
                    · simp [h45.symm]
                right_inv := fun fl => by cases fl <;> simp [h45.symm] }
            exact card_eq_of_equiv e (by decide : Fintype.card Bool = 2)
          · simp only [hx12, ↓reduceIte]
            by_cases hx0 : x 0 = d0
            · simp only [hx0, ↓reduceIte]
              refine card_eq_one_of_unique
                ⟨d3, show BPair d0 d1 d2 d3 d4 d5 _ _ by simp [BPair, hx0]⟩ ?_
              rintro ⟨b, hb⟩; apply Subtype.ext
              have hb' : BPair d0 d1 d2 d3 d4 d5 (x 0) b := by simpa [B, BRel] using hb
              rcases hb' with ⟨_, h3⟩ | ⟨h12', _⟩
              · exact h3
              · exact (hx12 h12').elim
            · simp only [hx0, ↓reduceIte]
              refine card_eq_zero_of_not (fun ⟨b, hb⟩ => ?_)
              have hb' : BPair d0 d1 d2 d3 d4 d5 (x 0) b := by simpa [B, BRel] using hb
              rcases hb' with ⟨h0', _⟩ | ⟨h12', _⟩
              · exact hx0 h0'
              · exact hx12 h12'
        have hmax : maxFiberOne B.tuples = 2 := by
          apply le_antisymm
          · rw [maxFiberOne_le_iff]; intro x; rw [hcard x]; split_ifs <;> omega
          · calc 2 = fiberCardOne B.tuples (fun _ => d1) := by rw [hcard]; simp
              _ ≤ maxFiberOne B.tuples := fiberCardOne_le_max _ _
        have heq : (⟨1, by omega, existsMaxOneSet posOnly B.tuples⟩ : Rel D) = S12Rel d1 d2 := by
          refine Rel.mk_eq ?_; ext x
          simp only [existsMaxOneSet, Set.mem_ofPred_eq, hcard x, hmax]
          by_cases hx12 : x 0 = d1 ∨ x 0 = d2
          · simp [hx12]
          · by_cases hx0 : x 0 = d0 <;> simp [hx12, hx0, h01, h02]
        rwa [← heq]
      -- Derive S45 = ∃_max x B(x, y)
      have hS45_in : MaxCoClone posOnly {B} (S45Rel d4 d5) := by
        let BSwap : Rel D := reindexRel B (r' := 2) (by omega) (fun i => if i.val = 0 then 1 else 0)
        have hBSwap : MaxExistCoClone posOnly {B} BSwap :=
          MaxExistCoClone.reindex (by omega) _ (MaxExistCoClone.base (Set.mem_singleton B))
        have hEM := maxExistCoClone_subset_maxCoClone posOnly {B}
          (MaxExistCoClone.existsMax (posOnly := posOnly) (n := 1) (by omega) hBSwap)
        have hcard : ∀ y : Fin 1 → D,
            fiberCardOne BSwap.tuples y = if y 0 = d4 ∨ y 0 = d5 then 2 else if y 0 = d3 then 1 else 0 := by
          intro y; unfold fiberCardOne
          by_cases hy45 : y 0 = d4 ∨ y 0 = d5
          · simp only [hy45, ↓reduceIte]
            have hd1 : Fin.snoc y d1 ∈ BSwap.tuples := by
              change BPair d0 d1 d2 d3 d4 d5
                (Fin.snoc (α := fun _ => D) y d1 1) (Fin.snoc (α := fun _ => D) y d1 0)
              simp [BPair, hy45]
            have hd2 : Fin.snoc y d2 ∈ BSwap.tuples := by
              change BPair d0 d1 d2 d3 d4 d5
                (Fin.snoc (α := fun _ => D) y d2 1) (Fin.snoc (α := fun _ => D) y d2 0)
              simp [BPair, hy45]
            have e : { a : D // Fin.snoc y a ∈ BSwap.tuples } ≃ Bool :=
              { toFun := fun ⟨a, _⟩ => decide (a = d1)
                invFun := fun fl => if fl then ⟨d1, hd1⟩ else ⟨d2, hd2⟩
                left_inv := fun ⟨a, ha⟩ => by
                  apply Subtype.ext
                  have ha' : BPair d0 d1 d2 d3 d4 d5 a (y 0) := by simpa [BSwap, B, BRel] using ha
                  rcases ha' with ⟨_, hy3⟩ | ⟨ha12, _⟩
                  · rcases hy45 with h4 | h5
                    · exact (h34 (hy3.symm.trans h4)).elim
                    · exact (h35 (hy3.symm.trans h5)).elim
                  · rcases ha12 with rfl | rfl
                    · simp
                    · simp [h12.symm]
                right_inv := fun fl => by cases fl <;> simp [h12.symm] }
            exact card_eq_of_equiv e (by decide : Fintype.card Bool = 2)
          · simp only [hy45, ↓reduceIte]
            by_cases hy3 : y 0 = d3
            · simp only [hy3, ↓reduceIte]
              have hd0 : Fin.snoc y d0 ∈ BSwap.tuples := by
                change BPair d0 d1 d2 d3 d4 d5
                  (Fin.snoc (α := fun _ => D) y d0 1) (Fin.snoc (α := fun _ => D) y d0 0)
                simp [BPair, hy3]
              refine card_eq_one_of_unique ⟨d0, hd0⟩ ?_
              rintro ⟨a, ha⟩; apply Subtype.ext
              have ha' : BPair d0 d1 d2 d3 d4 d5 a (y 0) := by simpa [BSwap, B, BRel] using ha
              rcases ha' with ⟨h0', _⟩ | ⟨_, h45'⟩
              · exact h0'
              · exact (hy45 h45').elim
            · simp only [hy3, ↓reduceIte]
              apply card_eq_zero_of_not
              rintro ⟨a, ha⟩
              have ha' : BPair d0 d1 d2 d3 d4 d5 a (y 0) := by simpa [BSwap, B, BRel] using ha
              rcases ha' with ⟨_, h3'⟩ | ⟨_, h45'⟩
              · exact hy3 h3'
              · exact hy45 h45'
        have hmax : maxFiberOne BSwap.tuples = 2 := by
          apply le_antisymm
          · rw [maxFiberOne_le_iff]; intro y; rw [hcard y]; split_ifs <;> omega
          · calc 2 = fiberCardOne BSwap.tuples (fun _ => d4) := by rw [hcard]; simp
              _ ≤ maxFiberOne BSwap.tuples := fiberCardOne_le_max _ _
        have heq : (⟨1, by omega, existsMaxOneSet posOnly BSwap.tuples⟩ : Rel D) = S45Rel d4 d5 := by
          refine Rel.mk_eq ?_; ext y
          simp only [existsMaxOneSet, Set.mem_ofPred_eq, hcard y, hmax]
          by_cases hy45 : y 0 = d4 ∨ y 0 = d5
          · simp [hy45]
          · by_cases hy3 : y 0 = d3 <;> simp [hy45, hy3, h34, h35]
        rwa [← heq]
      -- Empty relation ∅_n = S12(x_0) ∧ S45(x_0) ∈ ⟨{B}⟩_max
      have hemp_in : ∀ (n : ℕ) (hn : 1 ≤ n), MaxCoClone posOnly {B} ⟨n, hn, ∅⟩ := by
        intro n hn
        let r1 : Rel D := reindexRel (S12Rel d1 d2) hn (fun _ => ⟨0, hn⟩)
        let r2 : Rel D := reindexRel (S45Rel d4 d5) hn (fun _ => ⟨0, hn⟩)
        have hc := MaxCoClone.conj (R₁ := r1) (R₂ := r2) rfl
          (MaxCoClone.reindex hn _ hS12_in) (MaxCoClone.reindex hn _ hS45_in)
        have heq : conjRel r1 r2 rfl = ⟨n, hn, ∅⟩ := by
          refine Rel.mk_eq ?_; ext t
          simp only [r1, r2, reindexRel, S12Rel, S45Rel, Set.mem_inter_iff,
            Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false, not_and]
          rintro (h1 | h2) (h4 | h5)
          · exact h14 (h1.symm.trans h4)
          · exact h15 (h1.symm.trans h5)
          · exact h24 (h2.symm.trans h4)
          · exact h25 (h2.symm.trans h5)
        rwa [← heq]
      -- Every finite conjunction of BAtoms lies in ⟨{B}⟩_max
      have hatoms_in : ∀ (r : ℕ) (hr : 1 ≤ r) (atoms : List (BAtom r)),
          MaxCoClone posOnly {B} ⟨r, hr, evalBAtoms d0 d1 d2 d3 d4 d5 atoms⟩ := by
        intro r hr atoms
        induction atoms with
        | nil =>
          have htop : reindexRel (eqRel D) hr (fun _ => ⟨0, hr⟩) =
              ⟨r, hr, evalBAtoms d0 d1 d2 d3 d4 d5 []⟩ := by
            refine Rel.mk_eq ?_; ext t; simp [eqRel, evalBAtoms]
          rw [← htop]
          exact MaxCoClone.reindex hr _ MaxCoClone.eq
        | cons a rest ih =>
          have ha_in : MaxCoClone posOnly {B} ⟨r, hr, { t | evalBAtom d0 d1 d2 d3 d4 d5 a t }⟩ := by
            cases a with
            | eq i j =>
              have hEq : reindexRel (eqRel D) hr (fun k => if k = 0 then i else j) =
                  ⟨r, hr, { t | evalBAtom d0 d1 d2 d3 d4 d5 (BAtom.eq i j) t }⟩ := by
                refine Rel.mk_eq ?_; ext t; simp [eqRel, evalBAtom]
              rw [← hEq]; exact MaxCoClone.reindex hr _ MaxCoClone.eq
            | brel i j =>
              have hEq : reindexRel B hr (fun k => if k = 0 then i else j) =
                  ⟨r, hr, { t | evalBAtom d0 d1 d2 d3 d4 d5 (BAtom.brel i j) t }⟩ := by
                refine Rel.mk_eq ?_; ext t; simp [B, BRel, evalBAtom]
              rw [← hEq]; exact MaxCoClone.reindex hr _ hB_in
            | s12 i =>
              have hEq : reindexRel (S12Rel d1 d2) hr (fun _ => i) =
                  ⟨r, hr, { t | evalBAtom d0 d1 d2 d3 d4 d5 (BAtom.s12 i) t }⟩ := by
                refine Rel.mk_eq ?_; ext t; simp [S12Rel, evalBAtom]
              rw [← hEq]; exact MaxCoClone.reindex hr _ hS12_in
            | s45 i =>
              have hEq : reindexRel (S45Rel d4 d5) hr (fun _ => i) =
                  ⟨r, hr, { t | evalBAtom d0 d1 d2 d3 d4 d5 (BAtom.s45 i) t }⟩ := by
                refine Rel.mk_eq ?_; ext t; simp [S45Rel, evalBAtom]
              rw [← hEq]; exact MaxCoClone.reindex hr _ hS45_in
          have hcons : conjRel ⟨r, hr, { t | evalBAtom d0 d1 d2 d3 d4 d5 a t }⟩
              ⟨r, hr, evalBAtoms d0 d1 d2 d3 d4 d5 rest⟩ rfl =
              ⟨r, hr, evalBAtoms d0 d1 d2 d3 d4 d5 (a :: rest)⟩ := by
            refine Rel.mk_eq ?_; ext t; simp [evalBAtoms]
          rw [← hcons]
          exact MaxCoClone.conj
            (R₁ := ⟨r, hr, { t | evalBAtom d0 d1 d2 d3 d4 d5 a t }⟩)
            (R₂ := ⟨r, hr, evalBAtoms d0 d1 d2 d3 d4 d5 rest⟩) rfl ha_in ih
      intro R hR
      rcases R with ⟨r, hr, tuples⟩
      rcases hR with hemp | ⟨atoms, hat⟩
      · dsimp only at hemp; rw [hemp]; exact hemp_in r hr
      · dsimp only at hat; rw [hat]; exact hatoms_in r hr atoms
  · -- ProjBRel = {d0, d1, d2} ∉ ⟨{B}⟩_max (separated by unary partial op u: d3 ↦ none, d0 ↦ some d3, else id)
    set d0 := s.d 0; set d1 := s.d 1; set d2 := s.d 2
    set d3 := s.d 3; set d4 := s.d 4; set d5 := s.d 5
    have hne : ∀ {i j : Fin 6}, i ≠ j → s.d i ≠ s.d j := fun h => s.ne_of_ne h
    have h01 : d0 ≠ d1 := hne (by decide); have h02 : d0 ≠ d2 := hne (by decide)
    have h03 : d0 ≠ d3 := hne (by decide); have h04 : d0 ≠ d4 := hne (by decide)
    have h05 : d0 ≠ d5 := hne (by decide); have h13 : d1 ≠ d3 := hne (by decide)
    have h23 : d2 ≠ d3 := hne (by decide); have h34 : d3 ≠ d4 := hne (by decide)
    have h35 : d3 ≠ d5 := hne (by decide)
    intro hmem
    have hMB : ProjBRel d0 d1 d2 ∈ MBPlain d0 d1 d2 d3 d4 d5 :=
      maxCoClone_subset_of_isMaxCoClone posOnly
        (Set.singleton_subset_iff.mpr (Or.inr ⟨[BAtom.brel 0 1], by ext t; simp [BRel, evalBAtoms, evalBAtom]; rfl⟩))
        (isMaxCoClone_MBPlain posOnly s) hmem
    -- Partial unary map u: d3 ↦ none, d0 ↦ some d3, else some d
    let u : PartialOp D := ⟨1, fun x =>
      if x 0 = d3 then none else if x 0 = d0 then some d3 else some (x 0)⟩
    have hu_pres : ∀ (R : Rel D), R ∈ MBPlain d0 d1 d2 d3 d4 d5 → Preserves u R := by
      intro R hR M out hM hout
      rcases hR with hemp | ⟨atoms, hat⟩
      · have h0 := hM 0; rw [hemp] at h0; exact h0.elim
      · rw [hat] at hM ⊢
        intro a ha
        have ha0 := hM 0 a ha
        cases a with
        | eq i j =>
          dsimp [evalBAtom] at ha0 ⊢
          have hi := hout i; have hj := hout j
          have hMij : M i 0 = M j 0 := ha0
          dsimp [u] at hi hj
          rw [hMij] at hi
          have heq := hi.symm.trans hj
          exact Option.some.inj heq
        | brel i j =>
          dsimp [evalBAtom, BPair] at ha0 ⊢
          have hi := hout i; have hj := hout j
          dsimp [u] at hi hj
          rcases ha0 with ⟨h0, h3⟩ | ⟨h12', h45'⟩
          · rw [h3] at hj; simp at hj
          · rcases h12' with h1 | h2 <;> rcases h45' with h4 | h5
            · rw [h1] at hi; rw [h4] at hj
              simp [h13, h01.symm, h34.symm, h04.symm] at hi hj
              exact Or.inr ⟨Or.inl hi.symm, Or.inl hj.symm⟩
            · rw [h1] at hi; rw [h5] at hj
              simp [h13, h01.symm, h35.symm, h05.symm] at hi hj
              exact Or.inr ⟨Or.inl hi.symm, Or.inr hj.symm⟩
            · rw [h2] at hi; rw [h4] at hj
              simp [h23, h02.symm, h34.symm, h04.symm] at hi hj
              exact Or.inr ⟨Or.inr hi.symm, Or.inl hj.symm⟩
            · rw [h2] at hi; rw [h5] at hj
              simp [h23, h02.symm, h35.symm, h05.symm] at hi hj
              exact Or.inr ⟨Or.inr hi.symm, Or.inr hj.symm⟩
        | s12 i =>
          dsimp [evalBAtom] at ha0 ⊢
          have hi := hout i; dsimp [u] at hi
          rcases ha0 with h1 | h2
          · rw [h1] at hi; simp [h13, h01.symm] at hi; exact Or.inl hi.symm
          · rw [h2] at hi; simp [h23, h02.symm] at hi; exact Or.inr hi.symm
        | s45 i =>
          dsimp [evalBAtom] at ha0 ⊢
          have hi := hout i; dsimp [u] at hi
          rcases ha0 with h4 | h5
          · rw [h4] at hi; simp [h34.symm, h04.symm] at hi; exact Or.inl hi.symm
          · rw [h5] at hi; simp [h35.symm, h05.symm] at hi; exact Or.inr hi.symm
    have hpresP := hu_pres (ProjBRel d0 d1 d2) hMB
    have hd3_in : (fun _ : Fin 1 => d3) ∈ (ProjBRel d0 d1 d2).tuples :=
      hpresP (fun _ _ => d0) (fun _ => d3) (fun _ => Or.inl rfl)
        (fun _ => by simp [u, h03])
    rcases hd3_in with h | h | h
    · exact h03.symm h
    · exact h13.symm h
    · exact h23.symm h

end Proposition3b

/-! ## Section 5: Theorem 2 — Positive Solution to Problem 1 on the Boolean Domain `D = Bool` -/

section Theorem2Boolean
open scoped Classical

/-- A total finitary operation of positive arity `n ≥ 1` on domain `D`. -/
structure TotalOpPos (D : Type*) where
  arity : ℕ
  arity_pos : 1 ≤ arity
  eval : (Fin arity → D) → D

/-- Embed a positive-arity total operation as an everywhere-defined partial operation. -/
def TotalOpPos.toPartial {D : Type*} (f : TotalOpPos D) : PartialOp D :=
  ⟨f.arity, fun x => some (f.eval x)⟩

/-- Preservation of `R` by a total operation `f.toPartial` simplifies to closure under row-wise `f.eval`. -/
lemma preserves_toPartial_iff {D : Type*} (f : TotalOpPos D) (R : Rel D) :
    Preserves f.toPartial R ↔
    ∀ (M : Fin R.arity → Fin f.arity → D),
      (∀ j : Fin f.arity, (fun i => M i j) ∈ R.tuples) →
      (fun i => f.eval (M i)) ∈ R.tuples := by
  constructor
  · intro h M hM
    exact h M (fun i => f.eval (M i)) hM (fun _ => rfl)
  · intro h M out hM hout
    have hEq : out = fun i => f.eval (M i) := by
      funext i; exact (Option.some.inj (hout i)).symm
    rw [hEq]; exact h M hM

/-- The Post clone `⟨C⟩_clone` of positive-arity total operations generated by `C`
(closure under projections and functional composition). -/
inductive OpClone {D : Type*} (C : Set (TotalOpPos D)) : TotalOpPos D → Prop
  | base {f : TotalOpPos D} (hf : f ∈ C) : OpClone C f
  | proj {n : ℕ} (hn : 1 ≤ n) (i : Fin n) : OpClone C ⟨n, hn, fun x => x i⟩
  | comp {m n : ℕ} {hm : 1 ≤ m} {hn : 1 ≤ n} {f : (Fin m → D) → D}
      (hf : OpClone C ⟨m, hm, f⟩) (g : Fin m → (Fin n → D) → D)
      (hg : ∀ i : Fin m, OpClone C ⟨n, hn, g i⟩) :
      OpClone C ⟨n, hn, fun x => f (fun i => g i x)⟩

private lemma opClone_of_eq {D : Type*} {C : Set (TotalOpPos D)} {n : ℕ} {hn : 1 ≤ n}
    {f₁ f₂ : (Fin n → D) → D} (hf : OpClone C ⟨n, hn, f₁⟩) (heq : ∀ x, f₁ x = f₂ x) :
    OpClone C ⟨n, hn, f₂⟩ := by
  have : f₁ = f₂ := funext heq
  rwa [← this]

private lemma opClone_mono {D : Type*} {C₁ C₂ : Set (TotalOpPos D)} (hsub : C₁ ⊆ C₂)
    {f : TotalOpPos D} (hf : OpClone C₁ f) : OpClone C₂ f := by
  induction hf with
  | base h => exact OpClone.base (hsub h)
  | proj hn i => exact OpClone.proj hn i
  | comp _ g _ ihf ihg => exact OpClone.comp ihf g ihg

private lemma opClone_idempotent {D : Type*} {C₁ C₂ : Set (TotalOpPos D)}
    (hsub : ∀ f ∈ C₁, OpClone C₂ f) {f : TotalOpPos D} (hf : OpClone C₁ f) :
    OpClone C₂ f := by
  induction hf with
  | base h => exact hsub _ h
  | proj hn i => exact OpClone.proj hn i
  | comp _ g _ ihf ihg => exact OpClone.comp ihf g ihg

private lemma opClone_comp1 {D : Type*} {C : Set (TotalOpPos D)} {n : ℕ} {hn : 1 ≤ n}
    {f : (Fin 1 → D) → D} (hf : OpClone C ⟨1, by omega, f⟩)
    {g : (Fin n → D) → D} (hg : OpClone C ⟨n, hn, g⟩) :
    OpClone C ⟨n, hn, fun x => f (fun _ => g x)⟩ :=
  OpClone.comp hf (fun _ => g) (fun _ => hg)

private lemma opClone_comp2 {D : Type*} {C : Set (TotalOpPos D)} {n : ℕ} {hn : 1 ≤ n}
    {f : (Fin 2 → D) → D} (hf : OpClone C ⟨2, by omega, f⟩)
    {g₀ g₁ : (Fin n → D) → D} (hg₀ : OpClone C ⟨n, hn, g₀⟩) (hg₁ : OpClone C ⟨n, hn, g₁⟩) :
    OpClone C ⟨n, hn, fun x => f (fun i => if i = 0 then g₀ x else g₁ x)⟩ := by
  have hc : OpClone C ⟨n, hn, fun x => f (fun i => (if i = 0 then g₀ else g₁) x)⟩ := by
    refine OpClone.comp hf (fun i => if i = 0 then g₀ else g₁) (fun i => ?_)
    fin_cases i
    · simpa using hg₀
    · simpa using hg₁
  exact opClone_of_eq hc (fun x => by congr 1; funext i; split_ifs <;> rfl)

private lemma opClone_comp3 {D : Type*} {C : Set (TotalOpPos D)} {n : ℕ} {hn : 1 ≤ n}
    {f : (Fin 3 → D) → D} (hf : OpClone C ⟨3, by omega, f⟩)
    {g₀ g₁ g₂ : (Fin n → D) → D}
    (hg₀ : OpClone C ⟨n, hn, g₀⟩) (hg₁ : OpClone C ⟨n, hn, g₁⟩) (hg₂ : OpClone C ⟨n, hn, g₂⟩) :
    OpClone C ⟨n, hn, fun x => f (fun i => if i = 0 then g₀ x else if i = 1 then g₁ x else g₂ x)⟩ := by
  have hc : OpClone C ⟨n, hn, fun x => f (fun i => (if i = 0 then g₀ else if i = 1 then g₁ else g₂) x)⟩ := by
    refine OpClone.comp hf (fun i => if i = 0 then g₀ else if i = 1 then g₁ else g₂) (fun i => ?_)
    fin_cases i
    · simpa using hg₀
    · simpa using hg₁
    · simpa using hg₂
  exact opClone_of_eq hc (fun x => by congr 1; funext i; split_ifs <;> rfl)

private lemma opClone_comp4 {D : Type*} {C : Set (TotalOpPos D)} {n : ℕ} {hn : 1 ≤ n}
    {f : (Fin 4 → D) → D} (hf : OpClone C ⟨4, by omega, f⟩)
    {g₀ g₁ g₂ g₃ : (Fin n → D) → D}
    (hg₀ : OpClone C ⟨n, hn, g₀⟩) (hg₁ : OpClone C ⟨n, hn, g₁⟩)
    (hg₂ : OpClone C ⟨n, hn, g₂⟩) (hg₃ : OpClone C ⟨n, hn, g₃⟩) :
    OpClone C ⟨n, hn, fun x =>
      f (fun i => if i = 0 then g₀ x else if i = 1 then g₁ x else if i = 2 then g₂ x else g₃ x)⟩ := by
  have hc : OpClone C ⟨n, hn, fun x =>
      f (fun i => (if i = 0 then g₀ else if i = 1 then g₁ else if i = 2 then g₂ else g₃) x)⟩ := by
    refine OpClone.comp hf
      (fun i => if i = 0 then g₀ else if i = 1 then g₁ else if i = 2 then g₂ else g₃) (fun i => ?_)
    fin_cases i
    · simpa using hg₀
    · simpa using hg₁
    · simpa using hg₂
    · simpa using hg₃
  exact opClone_of_eq hc (fun x => by congr 1; funext i; split_ifs <;> rfl)

private lemma opClone_preserves {D : Type*} {C : Set (TotalOpPos D)} {R : Rel D}
    (hC : ∀ g ∈ C, Preserves g.toPartial R) {f : TotalOpPos D} (hf : OpClone C f) :
    Preserves f.toPartial R := by
  induction hf with
  | base h => exact hC _ h
  | proj hn i =>
    rw [preserves_toPartial_iff]
    intro M hM; exact hM i
  | comp _ g _ ihf ihg =>
    rw [preserves_toPartial_iff] at ihf ⊢
    intro M hM
    have hcols : ∀ k, (fun r => g k (M r)) ∈ R.tuples := fun k =>
      (preserves_toPartial_iff _ _).mp (ihg k) M hM
    exact ihf (fun r k => g k (M r)) hcols

/-- **Geiger's Theorem (1968) / Bodnarchuk–Kaluzhnin–Kotov–Romov (1969):**
On every finite nonempty domain `D` and for every set `C` of positive-arity total operations,
`Pol(Inv(C)) = ⟨C⟩_clone` (equivalently `f.toPartial ∈ pPol (Inv (toPartial '' C)) ↔ OpClone C f`). -/
theorem pol_inv_eq_opClone {D : Type*} [Fintype D] [Nonempty D]
    (C : Set (TotalOpPos D)) (f : TotalOpPos D) :
    f.toPartial ∈ pPol (Inv (TotalOpPos.toPartial '' C)) ↔ OpClone C f := by
  constructor
  · intro hfPol
    rcases f with ⟨n, hn, eval⟩
    let N := Fintype.card (Fin n → D)
    have hN : 1 ≤ N := Fintype.card_pos_iff.mpr ⟨fun _ => Classical.arbitrary D⟩
    let e : Fin N ≃ (Fin n → D) := (Fintype.equivFin (Fin n → D)).symm
    let Rn : Rel D :=
      ⟨N, hN, { t : Fin N → D | ∃ h : (Fin n → D) → D, OpClone C ⟨n, hn, h⟩ ∧ ∀ a, t a = h (e a) }⟩
    have hRn_inv : Rn ∈ Inv (TotalOpPos.toPartial '' C) := by
      rintro _ ⟨c, hc, rfl⟩
      rw [preserves_toPartial_iff]
      intro M hM
      have hcol : ∀ j : Fin c.arity, ∃ h : (Fin n → D) → D, OpClone C ⟨n, hn, h⟩ ∧ ∀ a, M a j = h (e a) :=
        fun j => hM j
      choose g hgC hgEq using hcol
      refine ⟨fun x => c.eval (fun j => g j x), ?_, ?_⟩
      · rcases c with ⟨m, hm, ceval⟩
        exact OpClone.comp (OpClone.base hc) g hgC
      · intro a
        dsimp only; congr 1; funext j; exact hgEq j a
    have hpres : Preserves (⟨n, hn, eval⟩ : TotalOpPos D).toPartial Rn := hfPol Rn hRn_inv
    rw [preserves_toPartial_iff] at hpres
    have hproj_cols : ∀ j : Fin n, (fun a : Fin N => e a j) ∈ Rn.tuples := fun j =>
      ⟨fun x => x j, OpClone.proj hn j, fun _ => rfl⟩
    rcases hpres (fun a j => e a j) hproj_cols with ⟨h, hhC, hhEq⟩
    refine opClone_of_eq hhC (fun x => ?_)
    have hx := hhEq (e.symm x)
    simpa using hx.symm
  · intro hfC R hR
    exact opClone_preserves (fun g hg => hR g.toPartial ⟨g, hg, rfl⟩) hfC

lemma inv_opClone_eq_inv {D : Type*} [Fintype D] [Nonempty D] (C : Set (TotalOpPos D)) :
    Inv (TotalOpPos.toPartial '' { f | OpClone C f }) = Inv (TotalOpPos.toPartial '' C) := by
  ext R; constructor
  · rintro hR _ ⟨f, hf, rfl⟩
    exact hR f.toPartial ⟨f, OpClone.base hf, rfl⟩
  · rintro hR _ ⟨f, hf, rfl⟩
    exact (pol_inv_eq_opClone C f).mpr hf R hR

/-- The class `ℱ₂` of total Boolean operations whose invariant relations form a max-co-clone
(`PROOF.md` §4, Theorem 2). -/
def F2 (posOnly : Bool) : Set (TotalOpPos Bool) :=
  { f | IsMaxCoClone posOnly (Inv {f.toPartial}) }

/-- The closure operator `[C] := ℱ₂ ∩ ⟨C⟩_clone` on subsets `C ⊆ ℱ₂` (`PROOF.md` §4, Theorem 2). -/
def closureF2 (posOnly : Bool) (C : Set (TotalOpPos Bool)) : Set (TotalOpPos Bool) :=
  F2 posOnly ∩ { f | OpClone C f }

/-- **Theorem 2, Part (2) — Second Galois Identity (Unconditional):**
For every set `C` of total Boolean operations and both empty-relation conventions `posOnly`,
`[C] = ℱ₂ ∩ pPol(Inv(C))`. -/
theorem boolean_galois_second_identity (posOnly : Bool) (C : Set (TotalOpPos Bool)) :
    closureF2 posOnly C =
    F2 posOnly ∩ { f | f.toPartial ∈ pPol (Inv (TotalOpPos.toPartial '' C)) } := by
  ext f
  simp [closureF2, pol_inv_eq_opClone]

/-- **Theorem 2, Part (2) — Forward Inclusion of First Galois Identity (Unconditional):**
For every set `Γ` of Boolean relations and both empty-relation conventions `posOnly`,
`⟨Γ⟩_max ⊆ Inv(ℱ₂ ∩ pPol(Γ))`. -/
theorem boolean_galois_first_subset (posOnly : Bool) (Γ : Set (Rel Bool)) :
    { R | MaxCoClone posOnly Γ R } ⊆
    Inv (TotalOpPos.toPartial '' (F2 posOnly ∩ { f | f.toPartial ∈ pPol Γ })) := by
  intro R hR
  rintro _ ⟨f, ⟨hfF2, hfPol⟩, rfl⟩
  have hsub : Γ ⊆ Inv {f.toPartial} := by
    intro S hS _ hf'
    rcases Set.mem_singleton_iff.mp hf' with rfl
    exact hfPol S hS
  have hmem : R ∈ Inv {f.toPartial} := maxCoClone_subset_of_isMaxCoClone posOnly hsub hfF2 hR
  exact hmem f.toPartial (Set.mem_singleton _)

/-! ### Boolean Duality, Parity Sums, and Algebraic Normal Form (Möbius Inversion) -/

/-- Boolean dual `f*(x₁,...,xₙ) := ¬ f(¬x₁,...,¬xₙ)`. -/
def dualOp (f : TotalOpPos Bool) : TotalOpPos Bool :=
  ⟨f.arity, f.arity_pos, fun x => !(f.eval (fun i => !(x i)))⟩

lemma dualOp_dualOp (f : TotalOpPos Bool) : dualOp (dualOp f) = f := by
  rcases f with ⟨n, hn, eval⟩
  simp only [dualOp, Bool.not_not]

lemma opClone_dual (C : Set (TotalOpPos Bool)) {f : TotalOpPos Bool} (hf : OpClone C f) :
    OpClone (dualOp '' C) (dualOp f) := by
  induction hf with
  | base h => exact OpClone.base ⟨_, h, rfl⟩
  | proj hn i =>
    refine opClone_of_eq (OpClone.proj hn i) (fun x => ?_)
    simp
  | @comp m n hm hn f' _ g _ ihf ihg =>
    dsimp only [dualOp] at ihf ihg ⊢
    have hc := OpClone.comp (hm := hm) (hn := hn) ihf (fun i x => !(g i (fun j => !(x j)))) ihg
    refine opClone_of_eq hc (fun x => ?_)
    simp

lemma opClone_dual_iff (C : Set (TotalOpPos Bool)) (f : TotalOpPos Bool) :
    OpClone (dualOp '' C) f ↔ OpClone C (dualOp f) := by
  constructor
  · intro h
    have hd := opClone_dual (dualOp '' C) h
    have hsub : dualOp '' (dualOp '' C) ⊆ C := by
      rintro _ ⟨_, ⟨c, hc, rfl⟩, rfl⟩
      rw [dualOp_dualOp]; exact hc
    exact opClone_mono hsub hd
  · intro h
    have hd := opClone_dual C h
    rwa [dualOp_dualOp] at hd

/-- Parity (XOR sum) over a finite set: `true` iff an odd number of elements satisfy `P a = true`. -/
def parityFinset {α : Type*} (S : Finset α) (P : α → Bool) : Bool :=
  decide ((S.filter (fun a => P a = true)).card % 2 = 1)

lemma parityFinset_empty {α : Type*} (P : α → Bool) : parityFinset (∅ : Finset α) P = false := by
  simp [parityFinset]

lemma parityFinset_insert {α : Type*} {a : α} {S : Finset α} (ha : a ∉ S) (P : α → Bool) :
    parityFinset (insert a S) P = Bool.xor (P a) (parityFinset S P) := by
  unfold parityFinset
  rw [Finset.filter_insert]
  cases hPa : P a
  · simp
  · simp only [↓reduceIte, Bool.true_xor]
    have hnot : a ∉ S.filter (fun b => P b = true) := fun h => ha (Finset.mem_of_mem_filter a h)
    rw [Finset.card_insert_of_notMem hnot]
    cases hmod : (S.filter (fun b => P b = true)).card % 2 with
    | zero => simp [Nat.add_mod, hmod]
    | succ k =>
      have hk : k = 0 := by
        have hlt : (S.filter (fun b => P b = true)).card % 2 < 2 := Nat.mod_lt _ (by omega)
        omega
      subst hk
      simp [Nat.add_mod, hmod]

lemma parityFinset_singleton {α : Type*} (a : α) (P : α → Bool) :
    parityFinset ({a} : Finset α) P = P a := by
  rw [show ({a} : Finset α) = insert a ∅ from rfl,
    parityFinset_insert (Finset.notMem_empty a), parityFinset_empty]
  simp

lemma parityFinset_congr {α : Type*} {S : Finset α} {P Q : α → Bool}
    (h : ∀ a ∈ S, P a = Q a) : parityFinset S P = parityFinset S Q := by
  have hfilt : S.filter (fun a => P a = true) = S.filter (fun a => Q a = true) :=
    Finset.filter_congr (fun a ha => by rw [h a ha])
  unfold parityFinset
  rw [hfilt]

lemma parityFinset_xor {α : Type*} (S : Finset α) (P Q : α → Bool) :
    parityFinset S (fun a => Bool.xor (P a) (Q a)) =
    Bool.xor (parityFinset S P) (parityFinset S Q) := by
  induction S using Finset.induction_on with
  | empty => simp [parityFinset_empty]
  | insert a s ha ih =>
    rw [parityFinset_insert ha, parityFinset_insert ha, parityFinset_insert ha, ih]
    cases P a <;> cases Q a <;> cases parityFinset s P <;> cases parityFinset s Q <;> rfl

lemma parityFinset_and_const_left {α : Type*} (S : Finset α) (c : Bool) (P : α → Bool) :
    parityFinset S (fun a => c && P a) = (c && parityFinset S P) := by
  cases c
  · simp [parityFinset]
  · simp [parityFinset]

lemma parityFinset_and_const_right {α : Type*} (S : Finset α) (P : α → Bool) (c : Bool) :
    parityFinset S (fun a => P a && c) = (parityFinset S P && c) := by
  cases c
  · simp [parityFinset]
  · simp [parityFinset]

lemma parityFinset_const_true {α : Type*} (S : Finset α) :
    parityFinset S (fun _ => true) = decide (S.card % 2 = 1) := by
  simp [parityFinset]

lemma parityFinset_swap {α β : Type*} (A : Finset α) (B : Finset β) (f : α → β → Bool) :
    parityFinset A (fun a => parityFinset B (fun b => f a b)) =
    parityFinset B (fun b => parityFinset A (fun a => f a b)) := by
  induction A using Finset.induction_on with
  | empty =>
    rw [parityFinset_empty]
    symm
    have h0 : ∀ b ∈ B, parityFinset (∅ : Finset α) (fun a => f a b) = false :=
      fun _ _ => parityFinset_empty _
    rw [parityFinset_congr h0]
    simp [parityFinset]
  | insert a s ha ih =>
    rw [parityFinset_insert ha, ih]
    have hfun : ∀ b ∈ B, parityFinset (insert a s) (fun u => f u b) =
        Bool.xor (f a b) (parityFinset s (fun u => f u b)) :=
      fun b _ => parityFinset_insert ha _
    rw [parityFinset_congr hfun, parityFinset_xor]

lemma parityFinset_filter_true {α : Type*} (S : Finset α) (P : α → Bool) :
    parityFinset (S.filter (fun a => P a = true)) (fun _ => true) = parityFinset S P := by
  simp [parityFinset]

lemma parityFinset_indicator {α : Type*} [Fintype α] (a₀ : α) (P : α → Bool)
    {dec : ∀ a, Decidable (a = a₀)} :
    parityFinset Finset.univ (fun a => P a && @decide (a = a₀) (dec a)) = P a₀ := by
  have hsub : (Finset.univ.filter (fun a => (P a && @decide (a = a₀) (dec a)) = true)) =
      if P a₀ = true then {a₀} else ∅ := by
    ext a
    cases hP : P a₀
    · simp only [Bool.false_eq_true, ↓reduceIte, Finset.mem_filter, Finset.mem_univ, true_and,
        Finset.notMem_empty, iff_false, Bool.and_eq_true, decide_eq_true_eq]
      rintro ⟨h1, rfl⟩; rw [hP] at h1; exact Bool.false_ne_true h1
    · simp only [↓reduceIte, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton,
        Bool.and_eq_true, decide_eq_true_eq]
      constructor
      · exact And.right
      · rintro rfl; exact ⟨hP, rfl⟩
  unfold parityFinset
  rw [hsub]
  cases hP : P a₀ <;> simp

/-- Boolean monomial `∏_{i ∈ S} x_i`. -/
def boolMonomial {n : ℕ} (S : Finset (Fin n)) (x : Fin n → Bool) : Bool :=
  decide (∀ i ∈ S, x i = true)

/-- Characteristic vector of a `Finset (Fin n)`. -/
def finsetChar {n : ℕ} (T : Finset (Fin n)) : Fin n → Bool :=
  fun i => decide (i ∈ T)

/-- Algebraic Normal Form (ANF) Möbius coefficient on `S : Finset (Fin n)`. -/
def anfCoeff {n : ℕ} (f : (Fin n → Bool) → Bool) (S : Finset (Fin n)) : Bool :=
  parityFinset Finset.univ (fun T : Finset (Fin n) => decide (T ⊆ S) && f (finsetChar T))

/-- Key parity cancellation for Möbius inversion on the Boolean cube `2^n`:
`|{S | T ⊆ S ⊆ X}|` is odd iff `T = X`. -/
private lemma parity_interval_eq {n : ℕ} (T X : Finset (Fin n)) :
    parityFinset Finset.univ (fun S : Finset (Fin n) => decide (T ⊆ S ∧ S ⊆ X)) = decide (T = X) := by
  by_cases hTX : T = X
  · subst hTX
    have hfilt : (Finset.univ.filter (fun S : Finset (Fin n) => decide (T ⊆ S ∧ S ⊆ T) = true)) = {T} := by
      ext S
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, decide_eq_true_eq, Finset.mem_singleton]
      exact ⟨fun ⟨h1, h2⟩ => Finset.Subset.antisymm h2 h1, fun h => h ▸ ⟨Finset.Subset.rfl, Finset.Subset.rfl⟩⟩
    unfold parityFinset
    rw [hfilt]; simp
  · simp only [hTX, decide_false]
    by_cases hsub : T ⊆ X
    · -- T ⊂ X, so pick i₀ ∈ X \ T and pair S ↦ insert i₀ S
      have hne : (X \ T).Nonempty := Finset.sdiff_nonempty.mpr (fun h => hTX (Finset.Subset.antisymm hsub h))
      rcases hne with ⟨i₀, hi₀⟩
      rw [Finset.mem_sdiff] at hi₀
      rcases hi₀ with ⟨hi₀X, hi₀T⟩
      let I := Finset.univ.filter (fun S : Finset (Fin n) => decide (T ⊆ S ∧ S ⊆ X) = true)
      let I0 := I.filter (fun S => i₀ ∉ S)
      let I1 := I.filter (fun S => i₀ ∈ S)
      have hcard_split : I.card = I0.card + I1.card := by
        have hdisj : Disjoint I0 I1 := Finset.disjoint_filter.mpr (fun _ _ h1 h2 => h1 h2)
        have hunion : I0 ∪ I1 = I := by
          ext S; simp only [I0, I1, Finset.mem_union, Finset.mem_filter]
          by_cases h : i₀ ∈ S <;> simp [h]
        rw [← hunion, Finset.card_union_of_disjoint hdisj]
      have hbij : I0.card = I1.card := by
        refine Finset.card_bij (fun S _ => insert i₀ S) ?_ ?_ ?_
        · intro S hS
          simp only [I0, I1, I, Finset.mem_filter, Finset.mem_univ, true_and, decide_eq_true_eq] at hS ⊢
          refine ⟨⟨Finset.Subset.trans hS.1.1 (Finset.subset_insert _ _),
            Finset.insert_subset hi₀X hS.1.2⟩, Finset.mem_insert_self _ _⟩
        · intro S₁ hS₁ S₂ hS₂ hEq
          simp only [I0, Finset.mem_filter] at hS₁ hS₂
          have := congrArg (fun S => S.erase i₀) hEq
          simpa [Finset.erase_insert hS₁.2, Finset.erase_insert hS₂.2] using this
        · intro S hS
          simp only [I1, I0, I, Finset.mem_filter, Finset.mem_univ, true_and, decide_eq_true_eq] at hS ⊢
          refine ⟨S.erase i₀, ⟨⟨?_, Finset.Subset.trans (Finset.erase_subset _ _) hS.1.2⟩,
            Finset.notMem_erase _ _⟩, Finset.insert_erase hS.2⟩
          intro j hj
          exact Finset.mem_erase.mpr ⟨fun hji => hi₀T (hji ▸ hj), hS.1.1 hj⟩
      unfold parityFinset
      change decide (I.card % 2 = 1) = false
      rw [hcard_split, hbij]
      simp only [decide_eq_false_iff_not]; omega
    · have hfilt : (Finset.univ.filter (fun S : Finset (Fin n) => decide (T ⊆ S ∧ S ⊆ X) = true)) = ∅ := by
        ext S
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, decide_eq_true_eq, Finset.notMem_empty, iff_false]
        rintro ⟨h1, h2⟩; exact hsub (Finset.Subset.trans h1 h2)
      unfold parityFinset
      rw [hfilt]; simp

/-- **Algebraic Normal Form (ANF) Expansion Theorem on `Bool^n`:**
Every Boolean function `f : (Fin n → Bool) → Bool` equals the XOR over all `S` with `anfCoeff f S = true`
of the monomial `boolMonomial S`. -/
theorem anf_expansion {n : ℕ} (f : (Fin n → Bool) → Bool) (x : Fin n → Bool) :
    parityFinset (Finset.univ.filter (fun S : Finset (Fin n) => anfCoeff f S = true))
      (fun S => boolMonomial S x) = f x := by
  let X : Finset (Fin n) := Finset.univ.filter (fun i => x i = true)
  have hcharX : finsetChar X = x := by
    funext i; simp [finsetChar, X]
  have hmon : ∀ S : Finset (Fin n), boolMonomial S x = decide (S ⊆ X) := by
    intro S
    simp only [boolMonomial, X, Finset.subset_iff, Finset.mem_filter, Finset.mem_univ, true_and]
  have h1 : parityFinset (Finset.univ.filter (fun S : Finset (Fin n) => anfCoeff f S = true))
      (fun S => boolMonomial S x) =
      parityFinset Finset.univ (fun S : Finset (Fin n) => anfCoeff f S && decide (S ⊆ X)) := by
    have hfilt : (Finset.univ.filter (fun S : Finset (Fin n) => anfCoeff f S = true)).filter
        (fun S => boolMonomial S x = true) =
        Finset.univ.filter (fun S : Finset (Fin n) => (anfCoeff f S && decide (S ⊆ X)) = true) := by
      ext S; simp [hmon S]
    unfold parityFinset; rw [hfilt]
  rw [h1]
  have h2 : ∀ S : Finset (Fin n),
      (anfCoeff f S && decide (S ⊆ X)) =
      parityFinset Finset.univ (fun T : Finset (Fin n) =>
        (decide (T ⊆ S) && f (finsetChar T)) && decide (S ⊆ X)) := by
    intro S
    rw [anfCoeff, parityFinset_and_const_right]
  rw [parityFinset_congr (fun S _ => h2 S), parityFinset_swap]
  have h3 : ∀ T : Finset (Fin n),
      parityFinset Finset.univ (fun S : Finset (Fin n) =>
        (decide (T ⊆ S) && f (finsetChar T)) && decide (S ⊆ X)) =
      (f (finsetChar T) && decide (T = X)) := by
    intro T
    have hre : ∀ S : Finset (Fin n),
        ((decide (T ⊆ S) && f (finsetChar T)) && decide (S ⊆ X)) =
        (f (finsetChar T) && decide (T ⊆ S ∧ S ⊆ X)) := by
      intro S
      by_cases h1' : T ⊆ S <;> by_cases h2' : S ⊆ X <;> cases f (finsetChar T) <;> simp [h1', h2']
    rw [parityFinset_congr (fun S _ => hre S), parityFinset_and_const_left, parity_interval_eq]
  rw [parityFinset_congr (fun T _ => h3 T), parityFinset_indicator, hcharX]

lemma anfCoeff_empty {n : ℕ} (f : (Fin n → Bool) → Bool) :
    anfCoeff f ∅ = f (fun _ => false) := by
  have hsub : ∀ T : Finset (Fin n),
      (decide (T ⊆ (∅ : Finset (Fin n))) && f (finsetChar T)) =
      (f (finsetChar T) && decide (T = ∅)) := by
    intro T
    by_cases hT : T = ∅
    · subst hT; simp
    · simp [hT, Finset.subset_empty]
  unfold anfCoeff
  rw [parityFinset_congr (fun T _ => hsub T), parityFinset_indicator]
  rw [show finsetChar (∅ : Finset (Fin n)) = fun _ => false from funext (fun _ => by simp [finsetChar])]

lemma anf_support_card_parity {n : ℕ} (f : (Fin n → Bool) → Bool) :
    decide ((Finset.univ.filter (fun S : Finset (Fin n) => anfCoeff f S = true)).card % 2 = 1) =
    f (fun _ => true) := by
  have h := anf_expansion f (fun _ => true)
  have hmon : ∀ S : Finset (Fin n), boolMonomial S (fun _ => true) = true := fun _ => by
    simp [boolMonomial]
  rw [parityFinset_congr (fun S _ => hmon S), parityFinset_const_true] at h
  exact h

/-! ### Reusable `OpClone` Folding Lemmas (AND, OR, XOR, Odd-XOR) -/

private lemma opClone_and_finset {C : Set (TotalOpPos Bool)} {n : ℕ} {hn : 1 ≤ n}
    (hand : OpClone C ⟨2, by omega, fun x => x 0 && x 1⟩)
    (S : Finset (Fin n)) (hS : S.Nonempty) :
    OpClone C ⟨n, hn, boolMonomial S⟩ := by
  induction hS using Finset.Nonempty.cons_induction with
  | singleton i =>
    refine opClone_of_eq (OpClone.proj hn i) (fun x => ?_)
    simp [boolMonomial]
  | cons i s hi hs ih =>
    have hc := opClone_comp2 hand (OpClone.proj hn i) ih
    refine opClone_of_eq hc (fun x => ?_)
    simp [boolMonomial]

private lemma opClone_or_finset {α : Type*} {C : Set (TotalOpPos Bool)} {n : ℕ} {hn : 1 ≤ n}
    (hor : OpClone C ⟨2, by omega, fun x => x 0 || x 1⟩)
    (U : Finset α) (hU : U.Nonempty) (g : α → (Fin n → Bool) → Bool)
    (hg : ∀ a ∈ U, OpClone C ⟨n, hn, g a⟩) :
    OpClone C ⟨n, hn, fun x => decide (∃ a ∈ U, g a x = true)⟩ := by
  induction hU using Finset.Nonempty.cons_induction with
  | singleton a =>
    refine opClone_of_eq (hg a (Finset.mem_singleton_self a)) (fun x => ?_)
    simp
  | cons a s ha hs ih =>
    have hga := hg a (Finset.mem_cons_self a s)
    have hgs := ih (fun b hb => hg b (Finset.mem_cons.mpr (Or.inr hb)))
    have hc := opClone_comp2 hor hga hgs
    refine opClone_of_eq hc (fun x => ?_)
    by_cases h1 : g a x = true <;> by_cases h2 : ∃ b ∈ s, g b x = true <;> simp [h1, h2]

private lemma opClone_parity_finset {α : Type*} {C : Set (TotalOpPos Bool)} {n : ℕ} {hn : 1 ≤ n}
    (h0 : OpClone C ⟨n, hn, fun _ => false⟩)
    (hxor : OpClone C ⟨2, by omega, fun x => Bool.xor (x 0) (x 1)⟩)
    (U : Finset α) (g : α → (Fin n → Bool) → Bool)
    (hg : ∀ a ∈ U, OpClone C ⟨n, hn, g a⟩) :
    OpClone C ⟨n, hn, fun x => parityFinset U (fun a => g a x)⟩ := by
  induction U using Finset.induction_on with
  | empty =>
    refine opClone_of_eq h0 (fun x => ?_)
    rw [parityFinset_empty]
  | insert a s ha ih =>
    have hga := hg a (Finset.mem_insert_self a s)
    have hgs := ih (fun b hb => hg b (Finset.mem_insert_of_mem hb))
    have hc := opClone_comp2 hxor hga hgs
    refine opClone_of_eq hc (fun x => ?_)
    simp [parityFinset_insert ha]

private lemma opClone_parity_odd_finset {α : Type*} {C : Set (TotalOpPos Bool)} {n : ℕ} {hn : 1 ≤ n}
    (hxor3 : OpClone C ⟨3, by omega, fun x => Bool.xor (x 0) (Bool.xor (x 1) (x 2))⟩) :
    ∀ (k : ℕ) (U : Finset α), U.card = k → k % 2 = 1 →
    ∀ (g : α → (Fin n → Bool) → Bool), (∀ a ∈ U, OpClone C ⟨n, hn, g a⟩) →
    OpClone C ⟨n, hn, fun x => parityFinset U (fun a => g a x)⟩ := by
  intro k
  induction k using Nat.strongRecOn with
  | ind k ih =>
    intro U hcard hodd g hg
    by_cases hk1 : k = 1
    · rw [hk1] at hcard
      rcases Finset.card_eq_one.mp hcard with ⟨a, rfl⟩
      refine opClone_of_eq (hg a (Finset.mem_singleton_self a)) (fun x => ?_)
      rw [parityFinset_singleton]
    · have hk3 : 3 ≤ k := by omega
      have hne1 : U.Nonempty := Finset.card_pos.mp (by omega)
      rcases hne1 with ⟨a, haU⟩
      let U1 := U.erase a
      have hcard1 : U1.card = k - 1 := by rw [Finset.card_erase_of_mem haU, hcard]
      have hne2 : U1.Nonempty := Finset.card_pos.mp (by omega)
      rcases hne2 with ⟨b, hbU1⟩
      have hba : b ≠ a := (Finset.mem_erase.mp hbU1).1
      have hbU : b ∈ U := (Finset.mem_erase.mp hbU1).2
      let U2 := U1.erase b
      have hcard2 : U2.card = k - 2 := by rw [Finset.card_erase_of_mem hbU1, hcard1]; omega
      have hU2_sub : U2 ⊆ U :=
        Finset.Subset.trans (Finset.erase_subset _ _) (Finset.erase_subset _ _)
      have hIH := ih (k - 2) (by omega) U2 hcard2 (by omega) g (fun c hc => hg c (hU2_sub hc))
      have hc := opClone_comp3 hxor3 (hg a haU) (hg b hbU) hIH
      have hU_eq : insert a (insert b U2) = U := by
        rw [Finset.insert_erase hbU1, Finset.insert_erase haU]
      have ha_not : a ∉ insert b U2 := by
        simp only [Finset.mem_insert, not_or]
        exact ⟨hba.symm, fun h => (Finset.notMem_erase a U) (Finset.erase_subset b U1 h)⟩
      have hb_not : b ∉ U2 := Finset.notMem_erase b U1
      refine opClone_of_eq hc (fun x => ?_)
      dsimp only
      rw [← hU_eq, parityFinset_insert ha_not, parityFinset_insert hb_not]
      simp

/-! ### Boolean Relations, Generators, and Post Clones of Table `tab:max-post` (All 22 Families) -/

/-- `OR^ℓ = {0, 1}^ℓ \ {(0, ..., 0)}` (`ℓ ≥ 1`). -/
abbrev orRel (ℓ : ℕ) (hℓ : 1 ≤ ℓ) : Rel Bool :=
  ⟨ℓ, hℓ, { t | ∃ i, t i = true }⟩

/-- `NAND^ℓ = {0, 1}^ℓ \ {(1, ..., 1)}` (`ℓ ≥ 1`). -/
abbrev nandRel (ℓ : ℕ) (hℓ : 1 ≤ ℓ) : Rel Bool :=
  ⟨ℓ, hℓ, { t | ∃ i, t i = false }⟩

/-- `IMP = {(0,0), (0,1), (1,1)}`. -/
abbrev impRel : Rel Bool :=
  ⟨2, by omega, { t | t 0 = true → t 1 = true }⟩

/-- `NEQ = {(0,1), (1,0)}`. -/
abbrev neqRel : Rel Bool :=
  ⟨2, by omega, { t | t 0 ≠ t 1 }⟩

/-- Duality between `orRel` and `nandRel`. -/
lemma preserves_dualOp_orRel_iff (f : TotalOpPos Bool) {ℓ : ℕ} (hℓ : 1 ≤ ℓ) :
    Preserves (dualOp f).toPartial (orRel ℓ hℓ) ↔ Preserves f.toPartial (nandRel ℓ hℓ) := by
  rw [preserves_toPartial_iff, preserves_toPartial_iff]
  constructor
  · intro h M hM
    have hM' : ∀ j : Fin f.arity, (fun i => !(M i j)) ∈ (orRel ℓ hℓ).tuples := by
      intro j; rcases hM j with ⟨i, hi⟩; exact ⟨i, by simp [hi]⟩
    rcases h (fun i j => !(M i j)) hM' with ⟨i, hi⟩
    refine ⟨i, ?_⟩
    simp only [dualOp, Bool.not_not, Bool.not_eq_true'] at hi
    exact hi
  · intro h M hM
    have hM' : ∀ j : Fin f.arity, (fun i => !(M i j)) ∈ (nandRel ℓ hℓ).tuples := by
      intro j; rcases hM j with ⟨i, hi⟩; exact ⟨i, by simp [hi]⟩
    rcases h (fun i j => !(M i j)) hM' with ⟨i, hi⟩
    refine ⟨i, ?_⟩
    simp only [dualOp, hi, Bool.not_false]

/-- Majority `maj(x, y, z) = (x ∧ y) ∨ (x ∧ z) ∨ (y ∧ z)`. -/
def majFn (x y z : Bool) : Bool := (x && y) || (x && z) || (y && z)

/-- Threshold-2 function `th_2^{k+1}(x₁, ..., x_{k+1}) = 1` iff at least two inputs equal `1`. -/
def th2Fn (k : ℕ) (x : Fin (k + 1) → Bool) : Bool :=
  decide (2 ≤ (Finset.univ.filter (fun i : Fin (k + 1) => x i = true)).card)

/-- Dual threshold-k function `th_k^{k+1}(x₁, ..., x_{k+1}) = ¬ th_2^{k+1}(¬x₁, ..., ¬x_{k+1})`. -/
def thkFn (k : ℕ) (x : Fin (k + 1) → Bool) : Bool :=
  !(th2Fn k (fun i => !(x i)))

/-- Confirm `thkFn k x = ⋀_{i ≠ j} (x_i ∨ x_j)`. -/
lemma thkFn_eq_true_iff (k : ℕ) (x : Fin (k + 1) → Bool) :
    thkFn k x = true ↔ ∀ i j : Fin (k + 1), i ≠ j → x i = true ∨ x j = true := by
  unfold thkFn th2Fn
  simp only [Bool.not_eq_true', decide_eq_false_iff_not, not_le]
  let Z := Finset.univ.filter (fun i : Fin (k + 1) => (!x i) = true)
  change Z.card < 2 ↔ _
  constructor
  · intro hlt i j hij
    by_contra hboth
    push Not at hboth
    have h1 : x i = false := Bool.eq_false_iff.mpr hboth.1
    have h2 : x j = false := Bool.eq_false_iff.mpr hboth.2
    have hi : i ∈ Z := by simp [Z, h1]
    have hj : j ∈ Z := by simp [Z, h2]
    have h2 : 2 ≤ Z.card := by
      calc 2 = ({i, j} : Finset (Fin (k + 1))).card := (Finset.card_pair hij).symm
        _ ≤ Z.card := Finset.card_le_card (Finset.insert_subset hi (Finset.singleton_subset_iff.mpr hj))
    omega
  · intro hall
    by_contra hge
    have h2 : 1 < Z.card := by omega
    rcases Finset.one_lt_card.mp h2 with ⟨i, hi, j, hj, hij⟩
    simp only [Z, Finset.mem_filter, Finset.mem_univ, true_and, Bool.not_eq_true'] at hi hj
    rcases hall i j hij with h | h
    · rw [h] at hi; exact Bool.false_ne_true hi.symm
    · rw [h] at hj; exact Bool.false_ne_true hj.symm

/-- Affine (linear over `𝔽₂`) Boolean function predicate. -/
def IsAffineBool {n : ℕ} (f : (Fin n → Bool) → Bool) : Prop :=
  ∃ (c : Bool) (S : Finset (Fin n)), ∀ x, f x = Bool.xor c (parityFinset S (fun i => x i))

/-- Monotone Boolean function predicate. -/
def IsMonotoneBool {n : ℕ} (f : (Fin n → Bool) → Bool) : Prop :=
  ∀ x y : Fin n → Bool, (∀ i, x i = true → y i = true) → f x = true → f y = true

/-- Self-dual Boolean function predicate. -/
def IsSelfDualBool {n : ℕ} (f : (Fin n → Bool) → Bool) : Prop :=
  ∀ x : Fin n → Bool, f (fun i => !(x i)) = !(f x)

/-- Preservation of `impRel` is equivalent to `IsMonotoneBool`. -/
lemma preserves_impRel_iff (f : TotalOpPos Bool) :
    Preserves f.toPartial impRel ↔ IsMonotoneBool f.eval := by
  rw [preserves_toPartial_iff]
  constructor
  · intro h x y hxy hx
    let M : Fin 2 → Fin f.arity → Bool := fun r j => if r = 0 then x j else y j
    have hM : ∀ j, (fun r => M r j) ∈ impRel.tuples := by
      intro j; simp only [M, impRel, Set.mem_ofPred_eq]; simpa using hxy j
    have hout := h M hM
    simp only [M, impRel, Set.mem_ofPred_eq] at hout
    exact hout (by simpa using hx)
  · intro h M hM hx
    exact h (M 0) (M 1) (fun j hj => hM j hj) hx

/-- Preservation of `neqRel` is equivalent to `IsSelfDualBool`. -/
lemma preserves_neqRel_iff (f : TotalOpPos Bool) :
    Preserves f.toPartial neqRel ↔ IsSelfDualBool f.eval := by
  rw [preserves_toPartial_iff]
  constructor
  · intro h x
    let M : Fin 2 → Fin f.arity → Bool := fun r j => if r = 0 then x j else !(x j)
    have hM : ∀ j, (fun r => M r j) ∈ neqRel.tuples := by
      intro j; simp [M, neqRel]
    have hout := h M hM
    simp only [M, neqRel, Set.mem_ofPred_eq] at hout
    have h0 : (fun j => if (0 : Fin 2) = 0 then x j else !(x j)) = x := by funext j; simp
    have h1 : (fun j => if (1 : Fin 2) = 0 then x j else !(x j)) = fun j => !(x j) := by
      funext j; simp
    have hout' : f.eval x ≠ f.eval (fun j => !(x j)) := by
      simpa [M] using hout
    cases hfx : f.eval x <;> cases hfnx : f.eval (fun j => !(x j)) <;> simp_all
  · intro h M hM
    have hM1 : M 1 = fun j => !(M 0 j) := by
      funext j
      have hj := hM j
      simp only [neqRel, Set.mem_ofPred_eq] at hj
      cases h0 : M 0 j <;> cases h1 : M 1 j <;> simp_all
    simp only [neqRel, Set.mem_ofPred_eq]
    rw [hM1, h]
    cases f.eval (M 0) <;> decide

/-- Explicit indexing of all 22 families in Bulatov–Hedayaty Table `tab:max-post`
(`PROOF.md` §4, lines 167–190), including all 4 infinite chains (`k ≥ 2`). -/
inductive BoolMaxPostFamily
  | BF | R0 | R1 | R2 | M2
  | S0 | S0k (k : ℕ) (hk : 2 ≤ k) | S02 | S02k (k : ℕ) (hk : 2 ≤ k)
  | S1 | S1k (k : ℕ) (hk : 2 ≤ k) | S12 | S12k (k : ℕ) (hk : 2 ≤ k)
  | D | D1
  | L | L0 | L1 | L2 | L3
  | N2 | I2

/-- The exact Post clone `C_Λ` of total positive-arity Boolean operations for each row `Λ`
of Table `tab:max-post` (`PROOF.md` §4). -/
def postClonePred : BoolMaxPostFamily → Set (TotalOpPos Bool)
  | .BF => Set.univ
  | .R0 => { f | f.eval (fun _ => false) = false }
  | .R1 => { f | f.eval (fun _ => true) = true }
  | .R2 => { f | f.eval (fun _ => false) = false ∧ f.eval (fun _ => true) = true }
  | .M2 => { f | IsMonotoneBool f.eval ∧ f.eval (fun _ => false) = false ∧ f.eval (fun _ => true) = true }
  | .S0 => { f | ∀ (ℓ : ℕ) (hℓ : 1 ≤ ℓ), Preserves f.toPartial (orRel ℓ hℓ) }
  | .S0k k hk => { f | Preserves f.toPartial (orRel k (by omega)) }
  | .S02 => { f | (∀ (ℓ : ℕ) (hℓ : 1 ≤ ℓ), Preserves f.toPartial (orRel ℓ hℓ)) ∧
                  f.eval (fun _ => false) = false }
  | .S02k k hk => { f | Preserves f.toPartial (orRel k (by omega)) ∧ f.eval (fun _ => false) = false }
  | .S1 => { f | ∀ (ℓ : ℕ) (hℓ : 1 ≤ ℓ), Preserves f.toPartial (nandRel ℓ hℓ) }
  | .S1k k hk => { f | Preserves f.toPartial (nandRel k (by omega)) }
  | .S12 => { f | (∀ (ℓ : ℕ) (hℓ : 1 ≤ ℓ), Preserves f.toPartial (nandRel ℓ hℓ)) ∧
                  f.eval (fun _ => true) = true }
  | .S12k k hk => { f | Preserves f.toPartial (nandRel k (by omega)) ∧ f.eval (fun _ => true) = true }
  | .D => { f | IsSelfDualBool f.eval }
  | .D1 => { f | IsSelfDualBool f.eval ∧ f.eval (fun _ => false) = false }
  | .L => { f | IsAffineBool f.eval }
  | .L0 => { f | IsAffineBool f.eval ∧ f.eval (fun _ => false) = false }
  | .L1 => { f | IsAffineBool f.eval ∧ f.eval (fun _ => true) = true }
  | .L2 => { f | IsAffineBool f.eval ∧ f.eval (fun _ => false) = false ∧ f.eval (fun _ => true) = true }
  | .L3 => { f | IsAffineBool f.eval ∧ IsSelfDualBool f.eval }
  | .N2 => { f | ∃ i : Fin f.arity, (∀ x, f.eval x = x i) ∨ (∀ x, f.eval x = !(x i)) }
  | .I2 => { f | ∃ i : Fin f.arity, ∀ x, f.eval x = x i }

/-! #### Explicit Generators from `PROOF.md` §4 Table (lines 167–190) -/

abbrev bfGen : TotalOpPos Bool := ⟨2, by omega, fun x => !(x 0 && x 1)⟩
abbrev r0Gen : TotalOpPos Bool := ⟨3, by omega, fun x => Bool.xor (x 0 && x 1) (x 2)⟩
abbrev r1Gen : TotalOpPos Bool := ⟨3, by omega, fun x => Bool.xor (Bool.xor (x 0 || x 1) (x 2)) true⟩
abbrev r2Gen : TotalOpPos Bool := ⟨3, by omega, fun x => Bool.xor (x 0) (x 1 && !(x 2))⟩
abbrev m2Gen : TotalOpPos Bool := ⟨4, by omega, fun x => (x 0 && x 1) || (x 2 && x 3)⟩
abbrev s0Gen : TotalOpPos Bool := ⟨2, by omega, fun x => x 0 || !(x 1)⟩
abbrev s0kGen (k : ℕ) : TotalOpPos Bool :=
  ⟨k + 2, by omega, fun x => th2Fn k (fun i => x ⟨i.val, by omega⟩) || !(x ⟨k + 1, by omega⟩)⟩
abbrev s02Gen : TotalOpPos Bool := ⟨3, by omega, fun x => x 0 || (x 1 && !(x 2))⟩
abbrev s02kGen (k : ℕ) : TotalOpPos Bool :=
  ⟨k + 3, by omega, fun x =>
    th2Fn k (fun i => x ⟨i.val, by omega⟩) || (x ⟨k + 1, by omega⟩ && !(x ⟨k + 2, by omega⟩))⟩
abbrev s1Gen : TotalOpPos Bool := ⟨2, by omega, fun x => x 0 && !(x 1)⟩
abbrev s1kGen (k : ℕ) : TotalOpPos Bool :=
  ⟨k + 2, by omega, fun x => thkFn k (fun i => x ⟨i.val, by omega⟩) && !(x ⟨k + 1, by omega⟩)⟩
abbrev s12Gen : TotalOpPos Bool := ⟨3, by omega, fun x => x 0 && (x 1 || !(x 2))⟩
abbrev s12kGen (k : ℕ) : TotalOpPos Bool :=
  ⟨k + 3, by omega, fun x =>
    thkFn k (fun i => x ⟨i.val, by omega⟩) && (x ⟨k + 1, by omega⟩ || !(x ⟨k + 2, by omega⟩))⟩
abbrev dGen : TotalOpPos Bool := ⟨3, by omega, fun x => !(majFn (x 0) (x 1) (x 2))⟩
abbrev d1Gen : TotalOpPos Bool := ⟨3, by omega, fun x => majFn (x 0) (x 1) (!(x 2))⟩
abbrev l0Gen : TotalOpPos Bool := ⟨2, by omega, fun x => Bool.xor (x 0) (x 1)⟩
abbrev l1Gen : TotalOpPos Bool := ⟨2, by omega, fun x => Bool.xor (Bool.xor (x 0) (x 1)) true⟩
abbrev l2Gen : TotalOpPos Bool := ⟨3, by omega, fun x => Bool.xor (x 0) (Bool.xor (x 1) (x 2))⟩
abbrev l3Gen : TotalOpPos Bool := ⟨3, by omega, fun x => Bool.xor (Bool.xor (x 0) (Bool.xor (x 1) (x 2))) true⟩
abbrev n2Gen : TotalOpPos Bool := ⟨1, by omega, fun x => !(x 0)⟩
abbrev i2Gen : TotalOpPos Bool := ⟨1, by omega, fun x => x 0⟩

/-- Explicit generating set `G_Λ` for each of the 22 families in Table `tab:max-post`
(`PROOF.md` §4, lines 167–190). -/
def postGenSet : BoolMaxPostFamily → Set (TotalOpPos Bool)
  | .BF => {bfGen}
  | .R0 => {r0Gen}
  | .R1 => {r1Gen}
  | .R2 => {r2Gen}
  | .M2 => {m2Gen}
  | .S0 => {s0Gen}
  | .S0k k _ => {s0kGen k}
  | .S02 => {s02Gen}
  | .S02k k _ => {s02kGen k}
  | .S1 => {s1Gen}
  | .S1k k _ => {s1kGen k}
  | .S12 => {s12Gen}
  | .S12k k _ => {s12kGen k}
  | .D => {dGen}
  | .D1 => {d1Gen}
  | .L => {l0Gen, l1Gen}
  | .L0 => {l0Gen}
  | .L1 => {l1Gen}
  | .L2 => {l2Gen}
  | .L3 => {l3Gen}
  | .N2 => {n2Gen}
  | .I2 => {i2Gen}

/-! #### Exact Dualities Among Generators -/

private lemma dualOp_r0Gen : dualOp r0Gen = r1Gen := by
  simp only [dualOp, r0Gen, r1Gen]; congr 1; funext x
  cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl

private lemma dualOp_s0Gen : dualOp s0Gen = s1Gen := by
  simp only [dualOp, s0Gen, s1Gen]; congr 1; funext x
  cases x 0 <;> cases x 1 <;> rfl

private lemma dualOp_s02Gen : dualOp s02Gen = s12Gen := by
  simp only [dualOp, s02Gen, s12Gen]; congr 1; funext x
  cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl

private lemma dualOp_s0kGen (k : ℕ) : dualOp (s0kGen k) = s1kGen k := by
  simp only [dualOp, s0kGen, s1kGen, thkFn]; congr 1; funext x
  simp [Bool.not_or]

private lemma dualOp_s02kGen (k : ℕ) : dualOp (s02kGen k) = s12kGen k := by
  simp only [dualOp, s02kGen, s12kGen, thkFn]; congr 1; funext x
  simp [Bool.not_or, Bool.not_and]

private lemma dualOp_l0Gen : dualOp l0Gen = l1Gen := by
  simp only [dualOp, l0Gen, l1Gen]; congr 1; funext x
  cases x 0 <;> cases x 1 <;> rfl

/-! #### Closure of Clone Predicates Under `OpClone` -/

private lemma opClone_R0_closed {C : Set (TotalOpPos Bool)}
    (hC : ∀ g ∈ C, g.eval (fun _ => false) = false) {f : TotalOpPos Bool} (hf : OpClone C f) :
    f.eval (fun _ => false) = false := by
  induction hf with
  | base h => exact hC _ h
  | proj _ _ => rfl
  | comp _ g _ ihf ihg =>
    dsimp only
    have hfun : (fun i => g i (fun _ => false)) = fun _ => false := funext ihg
    rw [hfun]; exact ihf

private lemma opClone_R1_closed {C : Set (TotalOpPos Bool)}
    (hC : ∀ g ∈ C, g.eval (fun _ => true) = true) {f : TotalOpPos Bool} (hf : OpClone C f) :
    f.eval (fun _ => true) = true := by
  induction hf with
  | base h => exact hC _ h
  | proj _ _ => rfl
  | comp _ g _ ihf ihg =>
    dsimp only
    have hfun : (fun i => g i (fun _ => true)) = fun _ => true := funext ihg
    rw [hfun]; exact ihf

private lemma opClone_affine_closed {C : Set (TotalOpPos Bool)}
    (hC : ∀ g ∈ C, IsAffineBool g.eval) {f : TotalOpPos Bool} (hf : OpClone C f) :
    IsAffineBool f.eval := by
  induction hf with
  | base h => exact hC _ h
  | proj _ i =>
    refine ⟨false, {i}, fun x => ?_⟩
    rw [parityFinset_singleton]; simp
  | @comp m n hm hn f' _ g _ ihf ihg =>
    rcases ihf with ⟨cf, Sf, hfeq⟩
    choose cg Sg hgeq using ihg
    dsimp only at hfeq hgeq
    change Finset (Fin m) at Sf
    change (i : Fin m) → Finset (Fin n) at Sg
    refine ⟨Bool.xor cf (parityFinset Sf cg),
      Finset.univ.filter (fun j : Fin n => parityFinset Sf (fun i => decide (j ∈ Sg i)) = true), fun x => ?_⟩
    dsimp only
    rw [hfeq]
    have hstep1 : parityFinset Sf (fun i => g i x) =
        Bool.xor (parityFinset Sf cg) (parityFinset Sf (fun i => parityFinset (Sg i) (fun j => x j))) := by
      rw [← parityFinset_xor]
      exact parityFinset_congr (fun i _ => hgeq i x)
    rw [hstep1]
    have hstep2 : ∀ i : Fin m, parityFinset (Sg i) (fun j => x j) =
        parityFinset (Finset.univ : Finset (Fin n)) (fun j => decide (j ∈ Sg i) && x j) := by
      intro i
      have hfilt : (Sg i).filter (fun j => x j = true) =
          Finset.univ.filter (fun j => (decide (j ∈ Sg i) && x j) = true) := by ext j; simp
      unfold parityFinset; rw [hfilt]
    rw [parityFinset_congr (fun i _ => hstep2 i),
        parityFinset_swap Sf (Finset.univ : Finset (Fin n)) (fun i j => decide (j ∈ Sg i) && x j)]
    have hstep3 : ∀ j : Fin n, parityFinset Sf (fun i => decide (j ∈ Sg i) && x j) =
        (parityFinset Sf (fun i => decide (j ∈ Sg i)) && x j) :=
      fun j => parityFinset_and_const_right Sf (fun i => decide (j ∈ Sg i)) (x j)
    rw [parityFinset_congr (fun j _ => hstep3 j)]
    have hstep4 : parityFinset (Finset.univ : Finset (Fin n))
          (fun j => parityFinset Sf (fun i => decide (j ∈ Sg i)) && x j) =
        parityFinset (Finset.univ.filter (fun j : Fin n => parityFinset Sf (fun i => decide (j ∈ Sg i)) = true))
          (fun j => x j) := by
      have hfilt : (Finset.univ : Finset (Fin n)).filter
            (fun j => (parityFinset Sf (fun i => decide (j ∈ Sg i)) && x j) = true) =
          (Finset.univ.filter (fun j : Fin n => parityFinset Sf (fun i => decide (j ∈ Sg i)) = true)).filter
            (fun j => x j = true) := by ext j; simp
      change decide (((Finset.univ : Finset (Fin n)).filter
            (fun j => (parityFinset Sf (fun i => decide (j ∈ Sg i)) && x j) = true)).card % 2 = 1) =
          decide (((Finset.univ.filter (fun j : Fin n => parityFinset Sf (fun i => decide (j ∈ Sg i)) = true)).filter
            (fun j => x j = true)).card % 2 = 1)
      rw [hfilt]
    rw [hstep4]
    cases cf <;> cases parityFinset Sf cg <;>
      cases parityFinset (Finset.univ.filter (fun j : Fin n => parityFinset Sf (fun i => decide (j ∈ Sg i)) = true))
        (fun j => x j) <;> rfl

private lemma isAffineBool_dualOp_iff (f : TotalOpPos Bool) :
    IsAffineBool (dualOp f).eval ↔ IsAffineBool f.eval := by
  have hdir : ∀ g : TotalOpPos Bool, IsAffineBool g.eval → IsAffineBool (dualOp g).eval := by
    rintro g ⟨c, S, hg⟩
    refine ⟨!(Bool.xor c (decide (S.card % 2 = 1))), S, fun x => ?_⟩
    simp only [dualOp, hg]
    have hneg : parityFinset S (fun i => !(x i)) =
        Bool.xor (decide (S.card % 2 = 1)) (parityFinset S (fun i => x i)) := by
      rw [← parityFinset_const_true, ← parityFinset_xor]
      exact parityFinset_congr (fun i _ => by cases x i <;> rfl)
    rw [hneg]
    cases c <;> cases decide (S.card % 2 = 1) <;> cases parityFinset S (fun i => x i) <;> rfl
  exact ⟨fun h => by have h' := hdir (dualOp f) h; rwa [dualOp_dualOp] at h', hdir f⟩

/-! #### Individual Clone-Generation Proofs for All 22 Families (`PROOF.md` §4 Step 1) -/

/-- 1. `R0 = ⟨(x ∧ y) ⊕ z⟩_clone`. -/
private lemma opClone_R0 : { f | OpClone {r0Gen} f } = postClonePred .R0 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · exact opClone_R0_closed (by rintro _ rfl; decide)
  · intro hf0
    rcases f with ⟨n, hn, eval⟩
    dsimp only at hf0
    have hbase : OpClone {r0Gen} r0Gen := OpClone.base (Set.mem_singleton _)
    have h0_1 : OpClone {r0Gen} ⟨n, hn, fun _ => false⟩ := by
      have i0 : Fin n := ⟨0, hn⟩
      refine opClone_of_eq (opClone_comp3 hbase (OpClone.proj hn i0) (OpClone.proj hn i0) (OpClone.proj hn i0)) (fun x => ?_)
      simp
    have h0_2 : OpClone {r0Gen} ⟨2, by omega, fun _ => false⟩ := by
      refine opClone_of_eq (opClone_comp3 hbase (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0)) (fun x => ?_)
      simp
    have hand : OpClone {r0Gen} ⟨2, by omega, fun x => x 0 && x 1⟩ := by
      refine opClone_of_eq (opClone_comp3 hbase (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 1) h0_2) (fun x => ?_)
      simp
    have hxor : OpClone {r0Gen} ⟨2, by omega, fun x => Bool.xor (x 0) (x 1)⟩ := by
      refine opClone_of_eq (opClone_comp3 hbase (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 1)) (fun x => ?_)
      simp
    let supp := Finset.univ.filter (fun S : Finset (Fin n) => anfCoeff eval S = true)
    have hgen : OpClone {r0Gen} ⟨n, hn, fun x => parityFinset supp (fun S => boolMonomial S x)⟩ := by
      refine opClone_parity_finset h0_1 hxor supp (fun S => boolMonomial S) (fun S hS => ?_)
      have hSne : S.Nonempty := by
        rw [Finset.nonempty_iff_ne_empty]
        rintro rfl
        simp only [supp, Finset.mem_filter, Finset.mem_univ, true_and, anfCoeff_empty, hf0] at hS
        exact Bool.false_ne_true hS
      exact opClone_and_finset hand S hSne
    exact opClone_of_eq hgen (anf_expansion eval)

/-- 2. `R1 = ⟨(x ∨ y) ⊕ z ⊕ 1⟩_clone` (exact Boolean dual of `R0`). -/
private lemma opClone_R1 : { f | OpClone {r1Gen} f } = postClonePred .R1 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  have hset : ({r1Gen} : Set (TotalOpPos Bool)) = dualOp '' {r0Gen} := by
    rw [Set.image_singleton, dualOp_r0Gen]
  rw [hset, opClone_dual_iff]
  have hR0 := congrFun (congrArg Membership.mem opClone_R0) (dualOp f)
  simp only [Set.mem_ofPred_eq, postClonePred, eq_iff_iff] at hR0
  rw [hR0]
  simp [dualOp]

/-- 3. `BF = ⟨¬(x ∧ y)⟩_clone`. -/
private lemma opClone_BF : { f | OpClone {bfGen} f } = postClonePred .BF := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred, Set.mem_univ, iff_true]
  rcases f with ⟨n, hn, eval⟩
  have hbase : OpClone {bfGen} bfGen := OpClone.base (Set.mem_singleton _)
  have hnot : OpClone {bfGen} ⟨1, by omega, fun x => !(x 0)⟩ := by
    refine opClone_of_eq (opClone_comp2 hbase (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0)) (fun x => ?_)
    simp
  have hand : OpClone {bfGen} ⟨2, by omega, fun x => x 0 && x 1⟩ := by
    refine opClone_of_eq (opClone_comp1 hnot hbase) (fun x => ?_)
    simp
  have hor : OpClone {bfGen} ⟨2, by omega, fun x => x 0 || x 1⟩ := by
    have hn0 := opClone_comp1 hnot (OpClone.proj (n := 2) (by omega) 0)
    have hn1 := opClone_comp1 hnot (OpClone.proj (n := 2) (by omega) 1)
    refine opClone_of_eq (opClone_comp2 hbase hn0 hn1) (fun x => ?_)
    cases x 0 <;> cases x 1 <;> rfl
  have hxor : OpClone {bfGen} ⟨2, by omega, fun x => Bool.xor (x 0) (x 1)⟩ := by
    refine opClone_of_eq (opClone_comp2 hand hor hbase) (fun x => ?_)
    cases x 0 <;> cases x 1 <;> rfl
  have h0 : OpClone {bfGen} ⟨n, hn, fun _ => false⟩ := by
    have i0 : Fin n := ⟨0, hn⟩
    refine opClone_of_eq (opClone_comp2 hand (OpClone.proj hn i0) (opClone_comp1 hnot (OpClone.proj hn i0))) (fun x => ?_)
    cases x i0 <;> rfl
  have h1 : OpClone {bfGen} ⟨n, hn, fun _ => true⟩ := by
    refine opClone_of_eq (opClone_comp1 hnot h0) (fun _ => rfl)
  let supp := Finset.univ.filter (fun S : Finset (Fin n) => anfCoeff eval S = true)
  have hgen : OpClone {bfGen} ⟨n, hn, fun x => parityFinset supp (fun S => boolMonomial S x)⟩ := by
    refine opClone_parity_finset h0 hxor supp (fun S => boolMonomial S) (fun S _ => ?_)
    by_cases hS : S.Nonempty
    · exact opClone_and_finset hand S hS
    · rw [Finset.not_nonempty_iff_eq_empty.mp hS]
      exact opClone_of_eq h1 (fun x => by simp [boolMonomial])
  exact opClone_of_eq hgen (anf_expansion eval)

/-- 4. `R2 = ⟨x ⊕ (y ∧ ¬z)⟩_clone`. -/
private lemma opClone_R2 : { f | OpClone {r2Gen} f } = postClonePred .R2 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    exact ⟨opClone_R0_closed (by rintro _ rfl; decide) hf,
           opClone_R1_closed (by rintro _ rfl; decide) hf⟩
  · rintro ⟨hf0, hf1⟩
    rcases f with ⟨n, hn, eval⟩
    dsimp only at hf0 hf1
    have hbase : OpClone {r2Gen} r2Gen := OpClone.base (Set.mem_singleton _)
    have hand : OpClone {r2Gen} ⟨2, by omega, fun x => x 0 && x 1⟩ := by
      refine opClone_of_eq (opClone_comp3 hbase (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 1)) (fun x => ?_)
      cases x 0 <;> cases x 1 <;> rfl
    have hor : OpClone {r2Gen} ⟨2, by omega, fun x => x 0 || x 1⟩ := by
      refine opClone_of_eq (opClone_comp3 hbase (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 1) (OpClone.proj (by omega) 0)) (fun x => ?_)
      cases x 0 <;> cases x 1 <;> rfl
    have hxor3 : OpClone {r2Gen} ⟨3, by omega, fun x => Bool.xor (x 0) (Bool.xor (x 1) (x 2))⟩ := by
      have hyz_or := opClone_comp2 hor (OpClone.proj (n := 3) (by omega) 1) (OpClone.proj (n := 3) (by omega) 2)
      have hyz_and := opClone_comp2 hand (OpClone.proj (n := 3) (by omega) 1) (OpClone.proj (n := 3) (by omega) 2)
      refine opClone_of_eq (opClone_comp3 hbase (OpClone.proj (by omega) 0) hyz_or hyz_and) (fun x => ?_)
      cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl
    let supp := Finset.univ.filter (fun S : Finset (Fin n) => anfCoeff eval S = true)
    have hodd : supp.card % 2 = 1 := by
      have h := anf_support_card_parity eval
      rw [hf1] at h
      exact of_decide_eq_true h
    have hgen : OpClone {r2Gen} ⟨n, hn, fun x => parityFinset supp (fun S => boolMonomial S x)⟩ := by
      refine opClone_parity_odd_finset hxor3 supp.card supp rfl hodd (fun S => boolMonomial S) (fun S hS => ?_)
      have hSne : S.Nonempty := by
        rw [Finset.nonempty_iff_ne_empty]
        rintro rfl
        simp only [supp, Finset.mem_filter, Finset.mem_univ, true_and, anfCoeff_empty, hf0] at hS
        exact Bool.false_ne_true hS
      exact opClone_and_finset hand S hSne
    exact opClone_of_eq hgen (anf_expansion eval)

/-- 5. `M2 = ⟨(x ∧ y) ∨ (z ∧ w)⟩_clone`. -/
private lemma opClone_M2 : { f | OpClone {m2Gen} f } = postClonePred .M2 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    refine ⟨?_, opClone_R0_closed (by rintro _ rfl; decide) hf,
               opClone_R1_closed (by rintro _ rfl; decide) hf⟩
    rw [← preserves_impRel_iff]
    refine opClone_preserves (fun g hg => ?_) hf
    rcases Set.mem_singleton_iff.mp hg with rfl
    rw [preserves_impRel_iff]
    intro x y hxy hx
    simp only [Bool.or_eq_true, Bool.and_eq_true] at hx ⊢
    rcases hx with ⟨h0, h1⟩ | ⟨h2, h3⟩
    · exact Or.inl ⟨hxy 0 h0, hxy 1 h1⟩
    · exact Or.inr ⟨hxy 2 h2, hxy 3 h3⟩
  · rintro ⟨hmon, hf0, hf1⟩
    rcases f with ⟨n, hn, eval⟩
    dsimp only at hmon hf0 hf1
    have hbase : OpClone {m2Gen} m2Gen := OpClone.base (Set.mem_singleton _)
    have hand : OpClone {m2Gen} ⟨2, by omega, fun x => x 0 && x 1⟩ := by
      refine opClone_of_eq (opClone_comp4 hbase
        (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 1)
        (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 1)) (fun x => ?_)
      cases x 0 <;> cases x 1 <;> rfl
    have hor : OpClone {m2Gen} ⟨2, by omega, fun x => x 0 || x 1⟩ := by
      refine opClone_of_eq (opClone_comp4 hbase
        (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0)
        (OpClone.proj (by omega) 1) (OpClone.proj (by omega) 1)) (fun x => ?_)
      cases x 0 <;> cases x 1 <;> rfl
    let ones := Finset.univ.filter (fun a : Fin n → Bool => eval a = true)
    have hne : ones.Nonempty := ⟨fun _ => true, by simp [ones, hf1]⟩
    have hgen : OpClone {m2Gen} ⟨n, hn, fun x =>
        decide (∃ a ∈ ones, boolMonomial (Finset.univ.filter (fun i => a i = true)) x = true)⟩ := by
      refine opClone_or_finset hor ones hne _ (fun a ha => ?_)
      have ha1 : eval a = true := (Finset.mem_filter.mp ha).2
      have hSa : (Finset.univ.filter (fun i : Fin n => a i = true)).Nonempty := by
        by_contra hemp
        have ha0 : a = fun _ => false := by
          funext i
          by_contra hi
          have hit : a i = true := by cases h : a i <;> simp_all
          exact hemp ⟨i, by simp [hit]⟩
        rw [ha0, hf0] at ha1; exact Bool.false_ne_true ha1
      exact opClone_and_finset hand _ hSa
    refine opClone_of_eq hgen (fun x => ?_)
    cases hx : eval x
    · simp only [decide_eq_false_iff_not, not_exists, not_and]
      intro a ha hmon_a
      have ha1 : eval a = true := (Finset.mem_filter.mp ha).2
      have hle : ∀ i, a i = true → x i = true := fun i hi => by
        simp only [boolMonomial, decide_eq_true_eq, Finset.mem_filter, Finset.mem_univ, true_and] at hmon_a
        exact hmon_a i hi
      have hxt := hmon a x hle ha1
      rw [hx] at hxt; exact Bool.false_ne_true hxt
    · simp only [decide_eq_true_eq]
      refine ⟨x, by simp [ones, hx], ?_⟩
      simp [boolMonomial]

/-- 6. `D1 = ⟨maj(x, y, ¬z)⟩_clone` (`PROOF.md` §4, L200). -/
private lemma opClone_D1 : { f | OpClone {d1Gen} f } = postClonePred .D1 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    refine ⟨?_, opClone_R0_closed (by rintro _ rfl; decide) hf⟩
    rw [← preserves_neqRel_iff]
    refine opClone_preserves (fun g hg => ?_) hf
    rcases Set.mem_singleton_iff.mp hg with rfl
    rw [preserves_neqRel_iff]
    intro x; simp only [majFn]; cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl
  · rintro ⟨hsd, hf0⟩
    rcases f with ⟨n, hn, eval⟩
    dsimp only at hsd hf0
    have hbase : OpClone {d1Gen} d1Gen := OpClone.base (Set.mem_singleton _)
    have hmaj : OpClone {d1Gen} ⟨3, by omega, fun x => majFn (x 0) (x 1) (x 2)⟩ := by
      have inner := opClone_comp3 hbase
        (OpClone.proj (n := 3) (by omega) 0) (OpClone.proj (n := 3) (by omega) 1) (OpClone.proj (n := 3) (by omega) 2)
      refine opClone_of_eq (opClone_comp3 hbase
        (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 1) inner) (fun x => ?_)
      simp only [majFn]; cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl
    let i0 : Fin n := ⟨0, hn⟩
    -- Build F ∈ OpClone {d1Gen} agreeing with eval whenever x i0 = false
    let U := Finset.univ.filter (fun a : Fin n → Bool => a i0 = false ∧ eval a = true)
    by_cases hU : U.Nonempty
    swap
    · refine opClone_of_eq (OpClone.proj hn i0) (fun x => ?_)
      cases hx0 : x i0
      · symm
        by_contra h1
        have hxt : eval x = true := by
          cases h : eval x
          · exact absurd h h1
          · rfl
        exact hU ⟨x, by simp [U, hx0, hxt]⟩
      · have hnx0 : (fun i => !(x i)) i0 = false := by simp [hx0]
        have hnf : eval (fun i => !(x i)) = false := by
          by_contra h1
          have hnt : eval (fun i => !(x i)) = true := by
            cases h : eval (fun i => !(x i))
            · exact absurd h h1
            · rfl
          exact hU ⟨fun i => !(x i), by simp [U, hnx0, hnt]⟩
        have hs := hsd x
        rw [hnf] at hs
        cases hfx : eval x
        · rw [hfx] at hs; exact absurd hs (by decide)
        · rfl
    · -- For each a ∈ U, build Fa ∈ OpClone {d1Gen} with x i0 = false → Fa x = decide (x = a)
      have hminterm : ∀ a ∈ U, ∃ Fa : (Fin n → Bool) → Bool,
          OpClone {d1Gen} ⟨n, hn, Fa⟩ ∧ ∀ x, x i0 = false → Fa x = decide (x = a) := by
        intro a ha
        simp only [U, Finset.mem_filter, Finset.mem_univ, true_and] at ha
        have hex_pos : ∃ j : Fin n, a j = true := by
          by_contra hno; push Not at hno
          have ha0 : a = fun _ => false := funext (fun j => Bool.eq_false_iff.mpr (hno j))
          rw [ha0, hf0] at ha; exact Bool.false_ne_true ha.2
        rcases hex_pos with ⟨j₀, hj₀⟩
        have hstep : ∀ S : Finset (Fin n), ∃ Fs : (Fin n → Bool) → Bool,
            OpClone {d1Gen} ⟨n, hn, Fs⟩ ∧
            ∀ x, x i0 = false → Fs x = (x j₀ && decide (∀ k ∈ S, x k = a k)) := by
          intro S
          induction S using Finset.induction_on with
          | empty =>
            exact ⟨fun x => x j₀, OpClone.proj hn j₀, fun x _ => by simp⟩
          | insert k s hk ih =>
            rcases ih with ⟨Fs, hFsC, hFseq⟩
            cases hak : a k
            · refine ⟨fun x => d1Gen.eval (fun r => if r = 0 then x i0 else if r = 1 then Fs x else x k),
                opClone_comp3 hbase (OpClone.proj hn i0) hFsC (OpClone.proj hn k), fun x hx0 => ?_⟩
              dsimp only [d1Gen, majFn]
              rw [hx0, hFseq x hx0]
              cases x j₀ <;> cases hxk : x k <;> by_cases hs : ∀ m ∈ s, x m = a m <;>
                simp [hak, hxk, hs]
            · refine ⟨fun x => majFn (Fs x) (x k) (x i0),
                opClone_comp3 hmaj hFsC (OpClone.proj hn k) (OpClone.proj hn i0), fun x hx0 => ?_⟩
              dsimp only [majFn]
              rw [hx0, hFseq x hx0]
              cases x j₀ <;> cases hxk : x k <;> by_cases hs : ∀ m ∈ s, x m = a m <;>
                simp [hak, hxk, hs]
        rcases hstep Finset.univ with ⟨Fa, hFaC, hFaeq⟩
        refine ⟨Fa, hFaC, fun x hx0 => ?_⟩
        rw [hFaeq x hx0]
        by_cases hxa : x = a
        · subst hxa; simp [hj₀]
        · simp only [hxa, decide_false, Bool.and_eq_false_iff, decide_eq_false_iff_not]
          right; intro hall; exact hxa (funext (fun k => hall k (Finset.mem_univ k)))
      -- Fold U using d1Gen A B (x i0) (which is A || B when x i0 = false)
      have hfold : ∀ (V : Finset (Fin n → Bool)), V.Nonempty → V ⊆ U →
          ∃ F : (Fin n → Bool) → Bool, OpClone {d1Gen} ⟨n, hn, F⟩ ∧
            ∀ x, x i0 = false → F x = decide (∃ a ∈ V, x = a) := by
        intro V hVne hVsub
        induction hVne using Finset.Nonempty.cons_induction with
        | singleton a =>
          rcases hminterm a (hVsub (Finset.mem_singleton_self a)) with ⟨Fa, hFaC, hFaeq⟩
          exact ⟨Fa, hFaC, fun x hx0 => by rw [hFaeq x hx0]; simp⟩
        | cons a s ha hs ih =>
          rcases hminterm a (hVsub (Finset.mem_cons_self a s)) with ⟨Fa, hFaC, hFaeq⟩
          rcases ih (Finset.Subset.trans (Finset.subset_cons _) hVsub) with ⟨Fs, hFsC, hFseq⟩
          refine ⟨fun x => d1Gen.eval (fun r => if r = 0 then Fa x else if r = 1 then Fs x else x i0),
            opClone_comp3 hbase hFaC hFsC (OpClone.proj hn i0), fun x hx0 => ?_⟩
          dsimp only [d1Gen, majFn]
          rw [hx0, hFaeq x hx0, hFseq x hx0]
          by_cases h1 : x = a <;> simp [h1]
      rcases hfold U hU Finset.Subset.rfl with ⟨F, hFC, hFeq⟩
      have hFsd : IsSelfDualBool F := by
        rw [← preserves_neqRel_iff (f := ⟨n, hn, F⟩)]
        refine opClone_preserves (fun g hg => ?_) hFC
        rcases Set.mem_singleton_iff.mp hg with rfl
        rw [preserves_neqRel_iff]
        intro x; simp only [majFn]; cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl
      refine opClone_of_eq hFC (fun x => ?_)
      have hagree0 : ∀ y : Fin n → Bool, y i0 = false → F y = eval y := by
        intro y hy0
        rw [hFeq y hy0]
        cases hy : eval y
        · simp only [decide_eq_false_iff_not, not_exists, not_and]
          rintro a ha rfl
          simp only [U, Finset.mem_filter, Finset.mem_univ, true_and, hy] at ha
          exact Bool.false_ne_true ha.2
        · simp only [decide_eq_true_eq]
          exact ⟨y, by simp [U, hy0, hy], rfl⟩
      cases hx0 : x i0
      · exact hagree0 x hx0
      · have hnx0 : (fun i => !(x i)) i0 = false := by simp [hx0]
        have h1 := hFsd x
        have h2 := hsd x
        have h3 := hagree0 (fun i => !(x i)) hnx0
        rw [h1, h2] at h3
        cases hFx : F x <;> cases hfx : eval x <;> simp_all

/-- 7. `D = ⟨¬maj(x, y, z)⟩_clone` (`PROOF.md` §4, L201). -/
private lemma opClone_D : { f | OpClone {dGen} f } = postClonePred .D := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    rw [← preserves_neqRel_iff]
    refine opClone_preserves (fun g hg => ?_) hf
    rcases Set.mem_singleton_iff.mp hg with rfl
    rw [preserves_neqRel_iff]
    intro x; simp only [majFn]; cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl
  · intro hsd
    have hbase : OpClone {dGen} dGen := OpClone.base (Set.mem_singleton _)
    have hnot : OpClone {dGen} ⟨1, by omega, fun x => !(x 0)⟩ := by
      refine opClone_of_eq (opClone_comp3 hbase
        (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0)) (fun x => ?_)
      simp only [majFn]; cases x 0 <;> rfl
    have hmaj : OpClone {dGen} ⟨3, by omega, fun x => majFn (x 0) (x 1) (x 2)⟩ := by
      refine opClone_of_eq (opClone_comp1 hnot hbase) (fun x => ?_)
      simp
    have hd1 : OpClone {dGen} d1Gen := by
      refine opClone_of_eq (opClone_comp3 hmaj
        (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 1)
        (opClone_comp1 hnot (OpClone.proj (by omega) 2))) (fun x => ?_)
      simp
    have hD1_sub : ∀ g : TotalOpPos Bool, g ∈ postClonePred .D1 → OpClone {dGen} g := by
      intro g hg
      have hg' : g ∈ { f | OpClone {d1Gen} f } := by rw [opClone_D1]; exact hg
      exact opClone_idempotent (fun c hc => by rcases Set.mem_singleton_iff.mp hc with rfl; exact hd1) hg'
    cases hf0 : f.eval (fun _ => false)
    · exact hD1_sub f ⟨hsd, hf0⟩
    · rcases f with ⟨n, hn, eval⟩
      dsimp only at hsd hf0
      let g : TotalOpPos Bool := ⟨n, hn, fun x => !(eval x)⟩
      have hgD1 : g ∈ postClonePred .D1 :=
        ⟨fun x => by dsimp only [g]; rw [hsd], by simp [g, hf0]⟩
      have hgC : OpClone {dGen} g := hD1_sub g hgD1
      exact opClone_of_eq (opClone_comp1 hnot hgC) (fun x => by simp)

private lemma parityFinset_fin2 (P : Fin 2 → Bool) :
    parityFinset Finset.univ P = Bool.xor (P 0) (P 1) := by
  have hP : P = fun i => if i = 0 then P 0 else P 1 := by
    funext i; fin_cases i <;> rfl
  rw [hP]
  cases P 0 <;> cases P 1 <;> decide

private lemma parityFinset_fin3 (P : Fin 3 → Bool) :
    parityFinset Finset.univ P = Bool.xor (P 0) (Bool.xor (P 1) (P 2)) := by
  have hP : P = fun i => if i = 0 then P 0 else if i = 1 then P 1 else P 2 := by
    funext i; fin_cases i <;> rfl
  rw [hP]
  cases P 0 <;> cases P 1 <;> cases P 2 <;> decide

/-- 8. `L0 = ⟨x ⊕ y⟩_clone`. -/
private lemma opClone_L0 : { f | OpClone {l0Gen} f } = postClonePred .L0 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    refine ⟨opClone_affine_closed (fun g hg => ?_) hf,
            opClone_R0_closed (by rintro _ rfl; decide) hf⟩
    rcases Set.mem_singleton_iff.mp hg with rfl
    refine ⟨false, Finset.univ, fun x => ?_⟩
    rw [parityFinset_fin2]; simp
  · rintro ⟨⟨c, S, hfeq⟩, hf0⟩
    rcases f with ⟨n, hn, eval⟩
    dsimp only at hfeq hf0
    have hc : c = false := by
      have h := hfeq (fun _ => false)
      rw [hf0] at h
      have hp0 : parityFinset S (fun _ => false) = false := by simp [parityFinset]
      rw [hp0, Bool.xor_false] at h
      exact h.symm
    subst hc
    have hbase : OpClone {l0Gen} l0Gen := OpClone.base (Set.mem_singleton _)
    have h0 : OpClone {l0Gen} ⟨n, hn, fun _ => false⟩ := by
      have i0 : Fin n := ⟨0, hn⟩
      refine opClone_of_eq (opClone_comp2 hbase (OpClone.proj hn i0) (OpClone.proj hn i0)) (fun x => ?_)
      simp
    have hgen := opClone_parity_finset h0 hbase S (fun i x => x i) (fun i _ => OpClone.proj hn i)
    exact opClone_of_eq hgen (fun x => by simpa using (hfeq x).symm)

/-- 9. `L1 = ⟨x ⊕ y ⊕ 1⟩_clone` (exact Boolean dual of `L0`). -/
private lemma opClone_L1 : { f | OpClone {l1Gen} f } = postClonePred .L1 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  have hset : ({l1Gen} : Set (TotalOpPos Bool)) = dualOp '' {l0Gen} := by
    rw [Set.image_singleton, dualOp_l0Gen]
  rw [hset, opClone_dual_iff]
  have hL0 := congrFun (congrArg Membership.mem opClone_L0) (dualOp f)
  simp only [Set.mem_ofPred_eq, postClonePred, eq_iff_iff] at hL0
  rw [hL0, isAffineBool_dualOp_iff]
  simp [dualOp]

/-- 10. `L2 = ⟨x ⊕ y ⊕ z⟩_clone`. -/
private lemma opClone_L2 : { f | OpClone {l2Gen} f } = postClonePred .L2 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    refine ⟨opClone_affine_closed (fun g hg => ?_) hf,
            opClone_R0_closed (by rintro _ rfl; decide) hf,
            opClone_R1_closed (by rintro _ rfl; decide) hf⟩
    rcases Set.mem_singleton_iff.mp hg with rfl
    refine ⟨false, Finset.univ, fun x => ?_⟩
    rw [parityFinset_fin3]; simp
  · rintro ⟨⟨c, S, hfeq⟩, hf0, hf1⟩
    rcases f with ⟨n, hn, eval⟩
    dsimp only at hfeq hf0 hf1
    have hc : c = false := by
      have h := hfeq (fun _ => false)
      rw [hf0] at h
      have hp0 : parityFinset S (fun _ => false) = false := by simp [parityFinset]
      rw [hp0, Bool.xor_false] at h
      exact h.symm
    subst hc
    have hodd : S.card % 2 = 1 := by
      have h := hfeq (fun _ => true)
      rw [hf1, Bool.false_xor, parityFinset_const_true] at h
      exact of_decide_eq_true h.symm
    have hbase : OpClone {l2Gen} l2Gen := OpClone.base (Set.mem_singleton _)
    have hgen := opClone_parity_odd_finset hbase S.card S rfl hodd (fun i x => x i)
      (fun i _ => OpClone.proj hn i)
    exact opClone_of_eq hgen (fun x => by simpa using (hfeq x).symm)

/-- 11. `L3 = ⟨x ⊕ y ⊕ z ⊕ 1⟩_clone`. -/
private lemma opClone_L3 : { f | OpClone {l3Gen} f } = postClonePred .L3 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    refine ⟨opClone_affine_closed (fun g hg => ?_) hf, ?_⟩
    · rcases Set.mem_singleton_iff.mp hg with rfl
      refine ⟨true, Finset.univ, fun x => ?_⟩
      rw [parityFinset_fin3]
      dsimp only; cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl
    · rw [← preserves_neqRel_iff]
      refine opClone_preserves (fun g hg => ?_) hf
      rcases Set.mem_singleton_iff.mp hg with rfl
      rw [preserves_neqRel_iff]
      intro x; dsimp only; cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl
  · rintro ⟨⟨c, S, hfeq⟩, hsd⟩
    rcases f with ⟨n, hn, eval⟩
    dsimp only at hfeq hsd
    have hbase : OpClone {l3Gen} l3Gen := OpClone.base (Set.mem_singleton _)
    have hnot : OpClone {l3Gen} ⟨1, by omega, fun x => !(x 0)⟩ := by
      refine opClone_of_eq (opClone_comp3 hbase
        (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0)) (fun x => ?_)
      cases x 0 <;> rfl
    have hl2 : OpClone {l3Gen} l2Gen := by
      refine opClone_of_eq (opClone_comp1 hnot hbase) (fun x => ?_)
      cases x 0 <;> cases x 1 <;> cases x 2 <;> rfl
    have hodd : S.card % 2 = 1 := by
      have h1 := hsd (fun _ => false)
      have h0 : eval (fun _ => false) = c := by
        rw [hfeq]; have hp0 : parityFinset S (fun _ => false) = false := by simp [parityFinset]
        rw [hp0, Bool.xor_false]
      have h1' : eval (fun _ => true) = Bool.xor c (decide (S.card % 2 = 1)) := by
        rw [hfeq, parityFinset_const_true]
      simp only [Bool.not_false] at h1
      rw [h0, h1'] at h1
      cases c <;> cases hp : decide (S.card % 2 = 1) <;> simp_all
    have hgen := opClone_parity_odd_finset hl2 S.card S rfl hodd (fun i x => x i)
      (fun i _ => OpClone.proj hn i)
    cases c
    · exact opClone_of_eq hgen (fun x => by simpa using (hfeq x).symm)
    · exact opClone_of_eq (opClone_comp1 hnot hgen) (fun x => by
        rw [hfeq x]; cases parityFinset S (fun i => x i) <;> rfl)

/-- 12. `L = ⟨x ⊕ y, x ⊕ y ⊕ 1⟩_clone`. -/
private lemma opClone_L : { f | OpClone {l0Gen, l1Gen} f } = postClonePred .L := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    refine opClone_affine_closed (fun g hg => ?_) hf
    rcases hg with rfl | rfl
    · refine ⟨false, Finset.univ, fun x => ?_⟩
      rw [parityFinset_fin2]; simp
    · refine ⟨true, Finset.univ, fun x => ?_⟩
      rw [parityFinset_fin2]; dsimp only; cases x 0 <;> cases x 1 <;> rfl
  · rintro ⟨c, S, hfeq⟩
    rcases f with ⟨n, hn, eval⟩
    dsimp only at hfeq
    have hl0 : OpClone {l0Gen, l1Gen} l0Gen := OpClone.base (Or.inl rfl)
    have hl1 : OpClone {l0Gen, l1Gen} l1Gen := OpClone.base (Or.inr rfl)
    have h0 : OpClone {l0Gen, l1Gen} ⟨n, hn, fun _ => false⟩ := by
      have i0 : Fin n := ⟨0, hn⟩
      refine opClone_of_eq (opClone_comp2 hl0 (OpClone.proj hn i0) (OpClone.proj hn i0)) (fun x => ?_)
      simp
    have h1 : OpClone {l0Gen, l1Gen} ⟨1, by omega, fun _ => true⟩ := by
      refine opClone_of_eq (opClone_comp2 hl1 (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 0)) (fun x => ?_)
      simp
    have hnot : OpClone {l0Gen, l1Gen} ⟨1, by omega, fun x => !(x 0)⟩ := by
      refine opClone_of_eq (opClone_comp2 hl0 (OpClone.proj (by omega) 0) h1) (fun x => ?_)
      cases x 0 <;> rfl
    have hgen := opClone_parity_finset h0 hl0 S (fun i x => x i) (fun i _ => OpClone.proj hn i)
    cases c
    · exact opClone_of_eq hgen (fun x => by simpa using (hfeq x).symm)
    · exact opClone_of_eq (opClone_comp1 hnot hgen) (fun x => by
        rw [hfeq x]; cases parityFinset S (fun i => x i) <;> rfl)

/-- 13. `I2 = ⟨x⟩_clone`. -/
private lemma opClone_I2 : { f | OpClone {i2Gen} f } = postClonePred .I2 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    induction hf with
    | base h => rcases Set.mem_singleton_iff.mp h with rfl; exact ⟨0, fun _ => rfl⟩
    | proj _ i => exact ⟨i, fun _ => rfl⟩
    | comp _ g _ ihf ihg =>
      rcases ihf with ⟨k, hk⟩
      rcases ihg k with ⟨j, hj⟩
      exact ⟨j, fun x => (hk _).trans (hj x)⟩
  · rintro ⟨i, hi⟩
    rcases f with ⟨n, hn, eval⟩
    dsimp only at hi
    exact opClone_of_eq (OpClone.proj hn i) (fun x => (hi x).symm)

/-- 14. `N2 = ⟨¬x⟩_clone`. -/
private lemma opClone_N2 : { f | OpClone {n2Gen} f } = postClonePred .N2 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    induction hf with
    | base h => rcases Set.mem_singleton_iff.mp h with rfl; exact ⟨0, Or.inr (fun _ => rfl)⟩
    | proj _ i => exact ⟨i, Or.inl (fun _ => rfl)⟩
    | comp _ g _ ihf ihg =>
      rcases ihf with ⟨k, hk | hk⟩ <;> rcases ihg k with ⟨j, hj | hj⟩
      · exact ⟨j, Or.inl (fun x => (hk _).trans (hj x))⟩
      · exact ⟨j, Or.inr (fun x => (hk _).trans (hj x))⟩
      · exact ⟨j, Or.inr (fun x => (hk _).trans (by dsimp only at hj; rw [hj x]))⟩
      · exact ⟨j, Or.inl (fun x => (hk _).trans (by dsimp only at hj; rw [hj x, Bool.not_not]))⟩
  · rintro ⟨i, hi | hi⟩
    · rcases f with ⟨n, hn, eval⟩; dsimp only at hi
      exact opClone_of_eq (OpClone.proj hn i) (fun x => (hi x).symm)
    · rcases f with ⟨n, hn, eval⟩; dsimp only at hi
      exact opClone_of_eq (opClone_comp1 (OpClone.base (Set.mem_singleton _)) (OpClone.proj hn i))
        (fun x => (hi x).symm)

/-- Helper for `S0`: `f ∈ S0` iff `∃ i, ∀ x, x i = true → f x = true` (or `f ≡ true`). -/
private lemma mem_S0_iff (f : TotalOpPos Bool) :
    f ∈ postClonePred .S0 ↔
    (∀ x, f.eval x = true) ∨ ∃ i : Fin f.arity, ∀ x, x i = true → f.eval x = true := by
  simp only [postClonePred, Set.mem_ofPred_eq]
  constructor
  · intro hS0
    by_cases hall : ∀ x, f.eval x = true
    · exact Or.inl hall
    · right
      by_contra hno
      push Not at hno
      choose r hri hr0 using hno
      have hpres := hS0 f.arity f.arity_pos
      rw [preserves_toPartial_iff] at hpres
      let M : Fin f.arity → Fin f.arity → Bool := fun row col => r row col
      have hM : ∀ col, (fun row => M row col) ∈ (orRel f.arity f.arity_pos).tuples := fun col =>
        ⟨col, hri col⟩
      rcases hpres M hM with ⟨row, hrow⟩
      have hf0 : f.eval (r row) = false := by cases h : f.eval (r row) <;> simp_all
      exact Bool.false_ne_true (hf0.symm.trans hrow)
  · rintro (hall | ⟨i0, hi0⟩) ℓ hℓ
    · rw [preserves_toPartial_iff]
      intro M _; exact ⟨⟨0, hℓ⟩, hall _⟩
    · rw [preserves_toPartial_iff]
      intro M hM
      rcases hM i0 with ⟨r, hr⟩
      exact ⟨r, hi0 (M r) hr⟩

/-- 15. `S0 = ⟨x ∨ ¬y⟩_clone` (`PROOF.md` §4, L210–214). -/
private lemma opClone_S0 : { f | OpClone {s0Gen} f } = postClonePred .S0 := by
  ext f; simp only [Set.mem_ofPred_eq]
  constructor
  · intro hf ℓ hℓ
    refine opClone_preserves (fun g hg => ?_) hf
    rcases Set.mem_singleton_iff.mp hg with rfl
    exact ((mem_S0_iff s0Gen).mpr (Or.inr ⟨0, fun x hx => by simp [hx]⟩)) ℓ hℓ
  · intro hfS0
    have hbase : OpClone {s0Gen} s0Gen := OpClone.base (Set.mem_singleton _)
    have hor : OpClone {s0Gen} ⟨2, by omega, fun x => x 0 || x 1⟩ := by
      refine opClone_of_eq (opClone_comp2 hbase (OpClone.proj (by omega) 0) hbase) (fun x => ?_)
      cases x 0 <;> cases x 1 <;> rfl
    rcases (mem_S0_iff f).mp hfS0 with hall | ⟨i0, hi0⟩
    · rcases f with ⟨n, hn, eval⟩; dsimp only at hall
      have j0 : Fin n := ⟨0, hn⟩
      refine opClone_of_eq (opClone_comp2 hbase (OpClone.proj hn j0) (OpClone.proj hn j0)) (fun x => ?_)
      rw [hall x]; cases x j0 <;> rfl
    · rcases f with ⟨n, hn, eval⟩; dsimp only at hi0
      -- For any A, B with x_i0 || A and x_i0 || B in OpClone {s0Gen}, x_i0 || (A && B) is in OpClone {s0Gen}
      have hcomb_and : ∀ {A B : (Fin n → Bool) → Bool},
          OpClone {s0Gen} ⟨n, hn, fun x => x i0 || A x⟩ →
          OpClone {s0Gen} ⟨n, hn, fun x => x i0 || B x⟩ →
          OpClone {s0Gen} ⟨n, hn, fun x => x i0 || (A x && B x)⟩ := by
        intro A B hA hB
        have hnA := opClone_comp2 hbase (OpClone.proj hn i0) hA
        have hnB := opClone_comp2 hbase (OpClone.proj hn i0) hB
        have horAB := opClone_comp2 hor hnA hnB
        refine opClone_of_eq (opClone_comp2 hbase (OpClone.proj hn i0) horAB) (fun x => ?_)
        cases x i0 <;> cases A x <;> cases B x <;> rfl
      -- Build x i0 || decide (x = a) for every a
      have hminterm : ∀ a : Fin n → Bool,
          OpClone {s0Gen} ⟨n, hn, fun x => x i0 || decide (x = a)⟩ := by
        intro a
        have hstep : ∀ S : Finset (Fin n),
            OpClone {s0Gen} ⟨n, hn, fun x => x i0 || decide (∀ k ∈ S, x k = a k)⟩ := by
          intro S
          induction S using Finset.induction_on with
          | empty =>
            refine opClone_of_eq (opClone_comp2 hbase (OpClone.proj hn i0) (OpClone.proj hn i0)) (fun x => ?_)
            cases x i0 <;> simp
          | insert k s hk ih =>
            have hlit : OpClone {s0Gen} ⟨n, hn, fun x => x i0 || decide (x k = a k)⟩ := by
              cases hak : a k
              · refine opClone_of_eq (opClone_comp2 hbase (OpClone.proj hn i0) (OpClone.proj hn k)) (fun x => ?_)
                cases x i0 <;> cases x k <;> rfl
              · refine opClone_of_eq (opClone_comp2 hor (OpClone.proj hn i0) (OpClone.proj hn k)) (fun x => ?_)
                cases x i0 <;> cases x k <;> rfl
            refine opClone_of_eq (hcomb_and hlit ih) (fun x => ?_)
            by_cases h1 : x k = a k <;> by_cases h2 : ∀ m ∈ s, x m = a m <;> simp [h1, h2]
        refine opClone_of_eq (hstep Finset.univ) (fun x => ?_)
        congr 1; simp [funext_iff]
      let U := Finset.univ.filter (fun a : Fin n → Bool => eval a = true)
      have hUne : U.Nonempty := ⟨fun _ => true, by simp [U, hi0]⟩
      have hgen := opClone_or_finset hor U hUne (fun a x => x i0 || decide (x = a))
        (fun a _ => hminterm a)
      refine opClone_of_eq hgen (fun x => ?_)
      cases hx0 : x i0
      · cases hfx : eval x
        · simp only [Bool.false_or, decide_eq_false_iff_not, not_exists, not_and]
          intro a ha hxa
          rw [decide_eq_true_eq] at hxa; subst hxa
          simp only [U, Finset.mem_filter, Finset.mem_univ, true_and, hfx] at ha
          exact Bool.false_ne_true ha
        · simp only [Bool.false_or, decide_eq_true_eq]
          exact ⟨x, by simp [U, hfx], rfl⟩
      · rw [hi0 x hx0]
        rcases hUne with ⟨a₀, ha₀⟩
        simp only [Bool.true_or, decide_eq_true_eq]
        exact ⟨a₀, ha₀, trivial⟩

/-- 16. `S02 = ⟨x ∨ (y ∧ ¬z)⟩_clone` (`PROOF.md` §4, L215). -/
private lemma opClone_S02 : { f | OpClone {s02Gen} f } = postClonePred .S02 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    refine ⟨fun ℓ hℓ => ?_, opClone_R0_closed (by rintro _ rfl; decide) hf⟩
    refine opClone_preserves (fun g hg => ?_) hf
    rcases Set.mem_singleton_iff.mp hg with rfl
    exact ((mem_S0_iff s02Gen).mpr (Or.inr ⟨0, fun x hx => by simp [hx]⟩)) ℓ hℓ
  · rintro ⟨hfS0, hf0⟩
    have hbase : OpClone {s02Gen} s02Gen := OpClone.base (Set.mem_singleton _)
    have hor : OpClone {s02Gen} ⟨2, by omega, fun x => x 0 || x 1⟩ := by
      refine opClone_of_eq (opClone_comp3 hbase
        (OpClone.proj (by omega) 0) (OpClone.proj (by omega) 1) (OpClone.proj (by omega) 0)) (fun x => ?_)
      cases x 0 <;> cases x 1 <;> rfl
    have hi0_ex : ∃ i0 : Fin f.arity, ∀ x, x i0 = true → f.eval x = true := by
      rcases (mem_S0_iff f).mp hfS0 with hall | h
      · exfalso; have := hall (fun _ => false); rw [hf0] at this; exact Bool.false_ne_true this
      · exact h
    rcases hi0_ex with ⟨i0, hi0⟩
    rcases f with ⟨n, hn, eval⟩; dsimp only at hf0 hi0
    let U := Finset.univ.filter (fun a : Fin n → Bool => a i0 = false ∧ eval a = true)
    by_cases hU : U.Nonempty
    swap
    · refine opClone_of_eq (OpClone.proj hn i0) (fun x => ?_)
      cases hx0 : x i0
      · symm; by_contra h1
        have hxt : eval x = true := by
          cases h : eval x
          · exact absurd h h1
          · rfl
        exact hU ⟨x, by simp [U, hx0, hxt]⟩
      · exact (hi0 x hx0).symm
    · have hminterm : ∀ a ∈ U, OpClone {s02Gen} ⟨n, hn, fun x => x i0 || decide (x = a)⟩ := by
        intro a ha
        simp only [U, Finset.mem_filter, Finset.mem_univ, true_and] at ha
        have hex_pos : ∃ j : Fin n, a j = true := by
          by_contra hno; push Not at hno
          have ha0 : a = fun _ => false := funext (fun j => Bool.eq_false_iff.mpr (hno j))
          rw [ha0, hf0] at ha; exact Bool.false_ne_true ha.2
        rcases hex_pos with ⟨j₀, hj₀⟩
        have hstep : ∀ S : Finset (Fin n),
            OpClone {s02Gen} ⟨n, hn, fun x => x i0 || (x j₀ && decide (∀ k ∈ S, x k = a k))⟩ := by
          intro S
          induction S using Finset.induction_on with
          | empty =>
            refine opClone_of_eq (opClone_comp2 hor (OpClone.proj hn i0) (OpClone.proj hn j₀)) (fun x => ?_)
            simp
          | insert k s hk ih =>
            cases hak : a k
            · refine opClone_of_eq (opClone_comp3 hbase (OpClone.proj hn i0) ih (OpClone.proj hn k)) (fun x => ?_)
              cases x i0 <;> cases x j₀ <;> cases hxk : x k <;>
                by_cases hs : ∀ m ∈ s, x m = a m <;> simp [hak, hxk, hs]
            · have inner := opClone_comp3 hbase (OpClone.proj hn i0) ih (OpClone.proj hn k)
              refine opClone_of_eq (opClone_comp3 hbase (OpClone.proj hn i0) ih inner) (fun x => ?_)
              cases x i0 <;> cases x j₀ <;> cases hxk : x k <;>
                by_cases hs : ∀ m ∈ s, x m = a m <;> simp [hak, hxk, hs]
        refine opClone_of_eq (hstep Finset.univ) (fun x => ?_)
        by_cases hxa : x = a
        · subst hxa; simp [hj₀]
        · simp only [hxa, decide_false, Bool.or_false]
          cases hx0 : x i0
          · simp only [Bool.false_or, Bool.and_eq_false_iff, decide_eq_false_iff_not]
            right; intro hall; exact hxa (funext (fun k => hall k (Finset.mem_univ k)))
          · simp
      have hgen := opClone_or_finset hor U hU (fun a x => x i0 || decide (x = a)) hminterm
      refine opClone_of_eq hgen (fun x => ?_)
      cases hx0 : x i0
      · cases hfx : eval x
        · simp only [Bool.false_or, decide_eq_false_iff_not, not_exists, not_and]
          intro a ha hxa
          rw [decide_eq_true_eq] at hxa; subst hxa
          simp only [U, Finset.mem_filter, Finset.mem_univ, true_and, hfx] at ha
          exact Bool.false_ne_true ha.2
        · simp only [Bool.false_or, decide_eq_true_eq]
          exact ⟨x, by simp [U, hx0, hfx], rfl⟩
      · rw [hi0 x hx0]
        rcases hU with ⟨a₀, ha₀⟩
        simp only [Bool.true_or, decide_eq_true_eq]
        exact ⟨a₀, ha₀, trivial⟩

/-- Shared pigeonhole lemma: any `f` whose output `false` implies `th2Fn k` on its first `k+1` args
is `false` preserves `orRel k` (`PROOF.md` §4, L217–218). -/
private lemma preserves_orRel_of_th2_prefix {k : ℕ} (hk : 2 ≤ k) (f : TotalOpPos Bool)
    (hpre : k + 1 ≤ f.arity)
    (himp : ∀ x, f.eval x = false → th2Fn k (fun i : Fin (k + 1) => x ⟨i.val, by omega⟩) = false) :
    Preserves f.toPartial (orRel k (by omega)) := by
  rw [preserves_toPartial_iff]
  intro M hM
  by_contra hno
  have hall0 : ∀ r : Fin k, f.eval (M r) = false := by
    intro r; by_contra hr
    have hrt : f.eval (M r) = true := by cases h : f.eval (M r) <;> simp_all
    exact hno ⟨r, hrt⟩
  have hrow_le : ∀ r : Fin k,
      (Finset.univ.filter (fun j : Fin (k + 1) => M r ⟨j.val, by omega⟩ = true)).card ≤ 1 := by
    intro r
    have hth := himp (M r) (hall0 r)
    unfold th2Fn at hth
    simp only [decide_eq_false_iff_not, not_le] at hth
    omega
  -- Union over all k rows covers all k+1 columns, contradiction!
  have hcov : (Finset.univ : Finset (Fin (k + 1))) ⊆
      Finset.univ.biUnion (fun r : Fin k => Finset.univ.filter (fun j : Fin (k + 1) => M r ⟨j.val, by omega⟩ = true)) := by
    intro j _
    rcases hM ⟨j.val, by omega⟩ with ⟨r, hr⟩
    exact Finset.mem_biUnion.mpr ⟨r, Finset.mem_univ r, by simp [hr]⟩
  have hcard_le : k + 1 ≤ k := by
    calc k + 1 = (Finset.univ : Finset (Fin (k + 1))).card := by simp
      _ ≤ (Finset.univ.biUnion (fun r : Fin k =>
            Finset.univ.filter (fun j : Fin (k + 1) => M r ⟨j.val, by omega⟩ = true))).card :=
          Finset.card_le_card hcov
      _ ≤ ∑ r : Fin k, (Finset.univ.filter (fun j : Fin (k + 1) => M r ⟨j.val, by omega⟩ = true)).card :=
          Finset.card_biUnion_le
      _ ≤ ∑ _r : Fin k, 1 := Finset.sum_le_sum (fun r _ => hrow_le r)
      _ = k := by simp
  omega

/-- Shared induction for `S0^k` and `S02^k` (`PROOF.md` §4, L219–223):
Any clone containing `th2Fn k` and all `S0` (resp. `S02`) functions contains every `S0^k` (resp. `S02^k`) function. -/
private lemma opClone_of_th2_and_base {k : ℕ} (hk : 2 ≤ k) {C : Set (TotalOpPos Bool)}
    (hth2 : OpClone C ⟨k + 1, by omega, th2Fn k⟩)
    (needZero : Bool)
    (hS0_sub : ∀ h : TotalOpPos Bool, h ∈ postClonePred .S0 →
      (needZero = true → h.eval (fun _ => false) = false) → OpClone C h) :
    ∀ (f : TotalOpPos Bool),
      Preserves f.toPartial (orRel k (by omega)) →
      (needZero = true → f.eval (fun _ => false) = false) →
      OpClone C f := by
  intro f
  rcases f with ⟨n, hn, eval⟩
  -- Strong induction on m = |{a ≠ 0 | eval a = false}|
  have hind : ∀ (m : ℕ) (h : (Fin n → Bool) → Bool),
      (Finset.univ.filter (fun a : Fin n → Bool => h a = false ∧ a ≠ fun _ => false)).card = m →
      Preserves (⟨n, hn, h⟩ : TotalOpPos Bool).toPartial (orRel k (by omega)) →
      (needZero = true → h (fun _ => false) = false) →
      OpClone C ⟨n, hn, h⟩ := by
    intro m
    induction m using Nat.strongRecOn with
    | ind m ih =>
      intro h hm hpres hzero
      let Z := Finset.univ.filter (fun a : Fin n → Bool => h a = false ∧ a ≠ fun _ => false)
      have hZcard : Z.card = m := hm
      by_cases hle : m ≤ k
      · -- Base case m ≤ k: show h ∈ S0
        have hS0 : (⟨n, hn, h⟩ : TotalOpPos Bool) ∈ postClonePred .S0 := by
          rw [mem_S0_iff]
          by_cases hZne : Z.Nonempty
          swap
          · -- No nonzero zeros, so every nonzero x has h x = true
            by_cases h0 : h (fun _ => false) = true
            · left; intro x
              by_cases hx0 : x = fun _ => false
              · rw [hx0]; exact h0
              · by_contra hf
                have hxf : h x = false := Bool.eq_false_iff.mpr hf
                exact hZne ⟨x, by simp [Z, hxf, hx0]⟩
            · right; refine ⟨⟨0, hn⟩, fun x hx => ?_⟩
              have hxne : x ≠ fun _ => false := fun heq => by
                have := congrFun heq ⟨0, hn⟩; rw [hx] at this; exact Bool.false_ne_true this.symm
              by_contra hf
              have hxf : h x = false := Bool.eq_false_iff.mpr hf
              exact hZne ⟨x, by simp [Z, hxf, hxne]⟩
          · -- 1 ≤ Z.card ≤ k: surject Fin k onto Z, apply Preserves (orRel k) to get common 0-coord!
            right
            rcases hZne with ⟨z₀, hz₀⟩
            let eZ : Fin Z.card ≃ { a // a ∈ Z } := (Fintype.equivFinOfCardEq (by simp)).symm
            let M : Fin k → Fin n → Bool := fun r =>
              if hr : r.val < Z.card then (eZ ⟨r.val, hr⟩).1 else z₀
            have hM0 : ∀ r : Fin k, h (M r) = false := by
              intro r; dsimp only [M]; split_ifs with hr
              · exact (Finset.mem_filter.mp (eZ ⟨r.val, hr⟩).2).2.1
              · exact (Finset.mem_filter.mp hz₀).2.1
            have hex_col : ∃ i : Fin n, ∀ r : Fin k, M r i = false := by
              by_contra hno; push Not at hno
              have hM_or : ∀ col : Fin n, (fun r => M r col) ∈ (orRel k (by omega)).tuples := by
                intro col; rcases hno col with ⟨r, hr⟩
                refine ⟨r, ?_⟩
                cases hv : M r col
                · exact absurd hv hr
                · exact hv
              rw [preserves_toPartial_iff] at hpres
              rcases hpres M hM_or with ⟨r, hr⟩
              exact Bool.false_ne_true ((hM0 r).symm.trans hr)
            rcases hex_col with ⟨i0, hi0⟩
            refine ⟨i0, fun x hxi0 => ?_⟩
            by_contra hnf
            have hxf : h x = false := Bool.eq_false_iff.mpr hnf
            have hxne : x ≠ fun _ => false := fun heq => by
              have := congrFun heq i0; rw [hxi0] at this; exact Bool.false_ne_true this.symm
            have hxZ : x ∈ Z := by simp [Z, hxf, hxne]
            let idx : Fin Z.card := eZ.symm ⟨x, hxZ⟩
            have hlt : idx.val < k := by have := idx.isLt; omega
            have hval := hi0 ⟨idx.val, hlt⟩
            dsimp only [M] at hval
            have hltZ : idx.val < Z.card := idx.isLt
            simp only [hltZ, ↓reduceDIte] at hval
            have heq_x : (eZ ⟨idx.val, hltZ⟩).1 = x := by
              change (eZ idx).1 = x
              simp [idx]
            rw [heq_x, hxi0] at hval
            exact Bool.false_ne_true hval.symm
        exact hS0_sub ⟨n, hn, h⟩ hS0 hzero
      · -- Inductive step: k + 1 ≤ m, pick k + 1 distinct nonzero zeros r_0, ..., r_k ∈ Z
        have hk1_le : k + 1 ≤ Z.card := by omega
        rcases Finset.exists_subset_card_eq hk1_le with ⟨T, hTsub, hTcard⟩
        let eT : Fin (k + 1) ≃ { a // a ∈ T } := (Fintype.equivFinOfCardEq (by simp [hTcard])).symm
        let r : Fin (k + 1) → (Fin n → Bool) := fun s => (eT s).1
        have hr_inj : Function.Injective r := fun s₁ s₂ hEq =>
          eT.injective (Subtype.ext hEq)
        have hrZ : ∀ s, r s ∈ Z := fun s => hTsub (eT s).2
        let hs : Fin (k + 1) → (Fin n → Bool) → Bool := fun s x =>
          if x = r s then true else h x
        have hhs_in : ∀ s : Fin (k + 1), OpClone C ⟨n, hn, hs s⟩ := by
          intro s
          have hcard_s : (Finset.univ.filter (fun a : Fin n → Bool => hs s a = false ∧ a ≠ fun _ => false)).card = m - 1 := by
            have hfilt : Finset.univ.filter (fun a : Fin n → Bool => hs s a = false ∧ a ≠ fun _ => false) =
                Z.erase (r s) := by
              ext a; simp only [Z, hs, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_erase]
              by_cases ha : a = r s <;> simp [ha]
            rw [hfilt, Finset.card_erase_of_mem (hrZ s), hm]
          have hpres_s : Preserves (⟨n, hn, hs s⟩ : TotalOpPos Bool).toPartial (orRel k (by omega)) := by
            rw [preserves_toPartial_iff] at hpres ⊢
            intro M hM
            rcases hpres M hM with ⟨row, hrow⟩
            refine ⟨row, ?_⟩
            dsimp only [hs]; split_ifs
            · rfl
            · exact hrow
          have hzero_s : needZero = true → hs s (fun _ => false) = false := by
            intro hnz
            have hne0 : (fun _ : Fin n => false) ≠ r s := (Finset.mem_filter.mp (hrZ s)).2.2.symm
            simp only [hs, hne0, ↓reduceIte]
            exact hzero hnz
          exact ih (m - 1) (by omega) (hs s) hcard_s hpres_s hzero_s
        have hcomp := OpClone.comp hth2 hs hhs_in
        refine opClone_of_eq hcomp (fun x => ?_)
        dsimp only [th2Fn]
        cases hx : h x
        · by_cases hex : ∃ s₀ : Fin (k + 1), x = r s₀
          · rcases hex with ⟨s₀, rfl⟩
            have hfilt : Finset.univ.filter (fun s : Fin (k + 1) => hs s (r s₀) = true) = {s₀} := by
              ext s; simp only [hs, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
              by_cases hss : s = s₀
              · subst hss; simp
              · have hne : r s₀ ≠ r s := fun heq => hss (hr_inj heq).symm
                simp [hne, hss, hx]
            rw [hfilt]; simp
          · push Not at hex
            have hfilt : Finset.univ.filter (fun s : Fin (k + 1) => hs s x = true) = ∅ := by
              ext s; simp [hs, hex s, hx]
            rw [hfilt]; simp
        · have hfilt : Finset.univ.filter (fun s : Fin (k + 1) => hs s x = true) = Finset.univ := by
            ext s; simp only [hs, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
            split_ifs
            · rfl
            · exact hx
          rw [hfilt, Finset.card_univ, Fintype.card_fin]
          simp only [decide_eq_true_eq]; omega
  exact hind _ eval rfl

/-- 17. `S0^k = ⟨th_2^{k+1}(x₁,...,x_{k+1}) ∨ ¬w⟩_clone` for every `k ≥ 2`. -/
private lemma opClone_S0k (k : ℕ) (hk : 2 ≤ k) :
    { f | OpClone {s0kGen k} f } = postClonePred (.S0k k hk) := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    refine opClone_preserves (fun g hg => ?_) hf
    rcases Set.mem_singleton_iff.mp hg with rfl
    refine preserves_orRel_of_th2_prefix hk (s0kGen k) (by dsimp [s0kGen]; omega) (fun x hx => ?_)
    simp only [Bool.or_eq_false_iff] at hx
    exact hx.1
  · intro hfpres
    have hbase : OpClone {s0kGen k} (s0kGen k) := OpClone.base (Set.mem_singleton _)
    have hs0 : OpClone {s0kGen k} s0Gen := by
      let args : Fin (k + 2) → (Fin 2 → Bool) → Bool := fun i x =>
        if i.val < k + 1 then x 0 else x 1
      have hargs : ∀ i : Fin (k + 2), OpClone {s0kGen k} ⟨2, by omega, args i⟩ := by
        intro i; dsimp only [args]; split_ifs
        · exact OpClone.proj (by omega) 0
        · exact OpClone.proj (by omega) 1
      refine opClone_of_eq (OpClone.comp hbase args hargs) (fun x => ?_)
      dsimp only [s0kGen, args, s0Gen]
      have hlast : ¬ (k + 1 < k + 1) := Nat.lt_irrefl _
      simp only [hlast, ↓reduceIte]
      have hth : th2Fn k (fun i : Fin (k + 1) => if i.val < k + 1 then x 0 else x 1) = x 0 := by
        unfold th2Fn
        have hlt : ∀ i : Fin (k + 1), i.val < k + 1 := fun i => i.isLt
        simp only [hlt, ↓reduceIte]
        cases h0 : x 0
        · simp
        · simp; omega
      rw [hth]
    have hS0_sub : ∀ h : TotalOpPos Bool, h ∈ postClonePred .S0 → OpClone {s0kGen k} h := by
      intro h hh
      have hh' : h ∈ { f | OpClone {s0Gen} f } := by rw [opClone_S0]; exact hh
      exact opClone_idempotent (fun c hc => by rcases Set.mem_singleton_iff.mp hc with rfl; exact hs0) hh'
    have h1 : OpClone {s0kGen k} ⟨k + 1, by omega, fun _ => true⟩ :=
      hS0_sub ⟨k + 1, by omega, fun _ => true⟩ ((mem_S0_iff _).mpr (Or.inl (fun _ => rfl)))
    have hth2 : OpClone {s0kGen k} ⟨k + 1, by omega, th2Fn k⟩ := by
      let args : Fin (k + 2) → (Fin (k + 1) → Bool) → Bool := fun i x =>
        if hi : i.val < k + 1 then x ⟨i.val, hi⟩ else true
      have hargs : ∀ i : Fin (k + 2), OpClone {s0kGen k} ⟨k + 1, by omega, args i⟩ := by
        intro i; dsimp only [args]; split_ifs with hi
        · exact OpClone.proj (by omega) ⟨i.val, hi⟩
        · exact h1
      refine opClone_of_eq (OpClone.comp hbase args hargs) (fun x => ?_)
      dsimp only [s0kGen, args]
      have hlast : ¬ (k + 1 < k + 1) := Nat.lt_irrefl _
      simp only [hlast, ↓reduceDIte, Bool.not_true, Bool.or_false]
      congr 1; funext i; simp [i.isLt]
    exact opClone_of_th2_and_base hk hth2 false
      (fun h hh _ => hS0_sub h hh) f hfpres (fun h => absurd h (by decide))

/-- 18. `S02^k = ⟨th_2^{k+1}(x₁,...,x_{k+1}) ∨ (u ∧ ¬v)⟩_clone` for every `k ≥ 2`. -/
private lemma opClone_S02k (k : ℕ) (hk : 2 ≤ k) :
    { f | OpClone {s02kGen k} f } = postClonePred (.S02k k hk) := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  constructor
  · intro hf
    refine ⟨?_, opClone_R0_closed (fun g hg => ?_) hf⟩
    · refine opClone_preserves (fun g hg => ?_) hf
      rcases Set.mem_singleton_iff.mp hg with rfl
      refine preserves_orRel_of_th2_prefix hk (s02kGen k) (by dsimp [s02kGen]; omega) (fun x hx => ?_)
      simp only [Bool.or_eq_false_iff] at hx
      exact hx.1
    · rcases Set.mem_singleton_iff.mp hg with rfl
      simp [th2Fn]
  · rintro ⟨hfpres, hf0⟩
    have hbase : OpClone {s02kGen k} (s02kGen k) := OpClone.base (Set.mem_singleton _)
    have hs02 : OpClone {s02kGen k} s02Gen := by
      let args : Fin (k + 3) → (Fin 3 → Bool) → Bool := fun i x =>
        if i.val < k + 1 then x 0 else if i.val = k + 1 then x 1 else x 2
      have hargs : ∀ i : Fin (k + 3), OpClone {s02kGen k} ⟨3, by omega, args i⟩ := by
        intro i; dsimp only [args]; split_ifs
        · exact OpClone.proj (by omega) 0
        · exact OpClone.proj (by omega) 1
        · exact OpClone.proj (by omega) 2
      refine opClone_of_eq (OpClone.comp hbase args hargs) (fun x => ?_)
      dsimp only [s02kGen, args, s02Gen]
      have h1 : ¬ (k + 1 < k + 1) := Nat.lt_irrefl _
      have h2 : ¬ (k + 2 < k + 1) := by omega
      have h3 : ¬ (k + 2 = k + 1) := by omega
      simp only [h1, h2, h3, ↓reduceIte]
      have hth : th2Fn k (fun i : Fin (k + 1) =>
          if i.val < k + 1 then x 0 else if i.val = k + 1 then x 1 else x 2) = x 0 := by
        unfold th2Fn
        have hlt : ∀ i : Fin (k + 1), i.val < k + 1 := fun i => i.isLt
        simp only [hlt, ↓reduceIte]
        cases h0 : x 0
        · simp
        · simp; omega
      rw [hth]
    have hS02_sub : ∀ h : TotalOpPos Bool, h ∈ postClonePred .S02 → OpClone {s02kGen k} h := by
      intro h hh
      have hh' : h ∈ { f | OpClone {s02Gen} f } := by rw [opClone_S02]; exact hh
      exact opClone_idempotent (fun c hc => by rcases Set.mem_singleton_iff.mp hc with rfl; exact hs02) hh'
    have hth2 : OpClone {s02kGen k} ⟨k + 1, by omega, th2Fn k⟩ := by
      let args : Fin (k + 3) → (Fin (k + 1) → Bool) → Bool := fun i x =>
        if hi : i.val < k + 1 then x ⟨i.val, hi⟩ else x 0
      have hargs : ∀ i : Fin (k + 3), OpClone {s02kGen k} ⟨k + 1, by omega, args i⟩ := by
        intro i; dsimp only [args]; split_ifs with hi
        · exact OpClone.proj (by omega) ⟨i.val, hi⟩
        · exact OpClone.proj (by omega) 0
      refine opClone_of_eq (OpClone.comp hbase args hargs) (fun x => ?_)
      dsimp only [s02kGen, args]
      have h1 : ¬ (k + 1 < k + 1) := Nat.lt_irrefl _
      have h2 : ¬ (k + 2 < k + 1) := by omega
      simp only [h1, h2, ↓reduceDIte, Bool.and_not_self, Bool.or_false]
      congr 1; funext i; simp [i.isLt]
    exact opClone_of_th2_and_base hk hth2 true
      (fun h hh h0 => hS02_sub h ⟨hh, h0 rfl⟩) f hfpres (fun _ => hf0)

/-- 19. `S1 = ⟨x ∧ ¬y⟩_clone` (exact Boolean dual of `S0`). -/
private lemma opClone_S1 : { f | OpClone {s1Gen} f } = postClonePred .S1 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  have hset : ({s1Gen} : Set (TotalOpPos Bool)) = dualOp '' {s0Gen} := by
    rw [Set.image_singleton, dualOp_s0Gen]
  rw [hset, opClone_dual_iff]
  have hS0 := congrFun (congrArg Membership.mem opClone_S0) (dualOp f)
  simp only [Set.mem_ofPred_eq, postClonePred, eq_iff_iff] at hS0
  rw [hS0]
  exact forall₂_congr (fun ℓ hℓ => preserves_dualOp_orRel_iff f hℓ)

/-- 20. `S1^k = ⟨th_k^{k+1}(x₁,...,x_{k+1}) ∧ ¬w⟩_clone` (exact Boolean dual of `S0^k`). -/
private lemma opClone_S1k (k : ℕ) (hk : 2 ≤ k) :
    { f | OpClone {s1kGen k} f } = postClonePred (.S1k k hk) := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  have hset : ({s1kGen k} : Set (TotalOpPos Bool)) = dualOp '' {s0kGen k} := by
    rw [Set.image_singleton, dualOp_s0kGen]
  rw [hset, opClone_dual_iff]
  have hS0k := congrFun (congrArg Membership.mem (opClone_S0k k hk)) (dualOp f)
  simp only [Set.mem_ofPred_eq, postClonePred, eq_iff_iff] at hS0k
  rw [hS0k, preserves_dualOp_orRel_iff]

/-- 21. `S12 = ⟨x ∧ (y ∨ ¬z)⟩_clone` (exact Boolean dual of `S02`). -/
private lemma opClone_S12 : { f | OpClone {s12Gen} f } = postClonePred .S12 := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  have hset : ({s12Gen} : Set (TotalOpPos Bool)) = dualOp '' {s02Gen} := by
    rw [Set.image_singleton, dualOp_s02Gen]
  rw [hset, opClone_dual_iff]
  have hS02 := congrFun (congrArg Membership.mem opClone_S02) (dualOp f)
  simp only [Set.mem_ofPred_eq, postClonePred, eq_iff_iff] at hS02
  rw [hS02]
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨fun ℓ hℓ => (preserves_dualOp_orRel_iff f hℓ).mp (h1 ℓ hℓ), ?_⟩
    simpa [dualOp] using h2
  · rintro ⟨h1, h2⟩
    refine ⟨fun ℓ hℓ => (preserves_dualOp_orRel_iff f hℓ).mpr (h1 ℓ hℓ), ?_⟩
    simpa [dualOp] using h2

/-- 22. `S12^k = ⟨th_k^{k+1}(x₁,...,x_{k+1}) ∧ (u ∨ ¬v)⟩_clone` (exact Boolean dual of `S02^k`). -/
private lemma opClone_S12k (k : ℕ) (hk : 2 ≤ k) :
    { f | OpClone {s12kGen k} f } = postClonePred (.S12k k hk) := by
  ext f; simp only [Set.mem_ofPred_eq, postClonePred]
  have hset : ({s12kGen k} : Set (TotalOpPos Bool)) = dualOp '' {s02kGen k} := by
    rw [Set.image_singleton, dualOp_s02kGen]
  rw [hset, opClone_dual_iff]
  have hS02k := congrFun (congrArg Membership.mem (opClone_S02k k hk)) (dualOp f)
  simp only [Set.mem_ofPred_eq, postClonePred, eq_iff_iff] at hS02k
  rw [hS02k, preserves_dualOp_orRel_iff]
  simp [dualOp]

/-- **Master Clone-Generation Theorem (`PROOF.md` §4, Step 1 — All 22 Families Unconditionally):**
For EVERY one of the 22 families `Λ` in Bulatov–Hedayaty's Table `tab:max-post`
(including all 4 infinite chains `S₀^k, S₀₂^k, S₁^k, S₁₂^k` for `k ≥ 2`),
`⟨G_Λ⟩_clone = C_Λ`. -/
theorem opClone_postGenSet_eq_postClonePred (Λ : BoolMaxPostFamily) :
    { f | OpClone (postGenSet Λ) f } = postClonePred Λ := by
  cases Λ with
  | BF => exact opClone_BF
  | R0 => exact opClone_R0
  | R1 => exact opClone_R1
  | R2 => exact opClone_R2
  | M2 => exact opClone_M2
  | S0 => exact opClone_S0
  | S0k k hk => exact opClone_S0k k hk
  | S02 => exact opClone_S02
  | S02k k hk => exact opClone_S02k k hk
  | S1 => exact opClone_S1
  | S1k k hk => exact opClone_S1k k hk
  | S12 => exact opClone_S12
  | S12k k hk => exact opClone_S12k k hk
  | D => exact opClone_D
  | D1 => exact opClone_D1
  | L => exact opClone_L
  | L0 => exact opClone_L0
  | L1 => exact opClone_L1
  | L2 => exact opClone_L2
  | L3 => exact opClone_L3
  | N2 => exact opClone_N2
  | I2 => exact opClone_I2

/-- Consequence via Geiger's theorem: `Inv(G_Λ) = Inv(C_Λ)` for all 22 families `Λ`. -/
lemma inv_postGenSet_eq_inv_postClonePred (Λ : BoolMaxPostFamily) :
    Inv (TotalOpPos.toPartial '' postGenSet Λ) = Inv (TotalOpPos.toPartial '' postClonePred Λ) := by
  rw [← opClone_postGenSet_eq_postClonePred Λ, inv_opClone_eq_inv]

/-- **Theorem 2, Part (2) — Complete Positive Solution to Problem 1 on `D = Bool`:**
Given Bulatov–Hedayaty's published Boolean max-co-clone classification (`the:max-post`,
Table `tab:max-post` of `arXiv:1210.3344v1`, passed explicitly as hypotheses with zero axioms,
stated over nonempty relations matching the standard clone-theory / positive-arity `Op(D)`
convention where every `TotalOpPos Bool` vacuously preserves empty relations):
1. Every explicit generator in `G_Λ` belongs to `ℱ₂`;
2. Every set of Boolean relations `Γ` satisfies the exact first Galois identity on nonempty
   relations:
   `{ R | R.tuples.Nonempty ∧ MaxCoClone posOnly Γ R } =`
   `{ R | R.tuples.Nonempty ∧ R ∈ Inv (TotalOpPos.toPartial '' (F2 posOnly ∩ { f | f.toPartial ∈ pPol Γ })) }`;
3. Every `C ⊆ ℱ₂` satisfies the exact second Galois identity
   `[C] = ℱ₂ ∩ pPol(Inv(C))`. -/
theorem boolean_galois_first_identity_of_table (posOnly : Bool)
    (hTable_closed : ∀ Λ : BoolMaxPostFamily,
      IsMaxCoClone posOnly (Inv (TotalOpPos.toPartial '' postClonePred Λ)))
    (hTable_complete : ∀ Γ : Set (Rel Bool),
      ∃ Λ : BoolMaxPostFamily,
        { R | R.tuples.Nonempty ∧ MaxCoClone posOnly Γ R } =
        { R | R.tuples.Nonempty ∧ R ∈ Inv (TotalOpPos.toPartial '' postClonePred Λ) }) :
    (∀ Λ : BoolMaxPostFamily, postGenSet Λ ⊆ F2 posOnly) ∧
    (∀ Γ : Set (Rel Bool),
      { R | R.tuples.Nonempty ∧ MaxCoClone posOnly Γ R } =
      { R | R.tuples.Nonempty ∧
            R ∈ Inv (TotalOpPos.toPartial '' (F2 posOnly ∩ { f | f.toPartial ∈ pPol Γ })) }) ∧
    (∀ C : Set (TotalOpPos Bool),
      closureF2 posOnly C =
      F2 posOnly ∩ { f | f.toPartial ∈ pPol (Inv (TotalOpPos.toPartial '' C)) }) := by
  have hgenF2 : ∀ Λ : BoolMaxPostFamily, postGenSet Λ ⊆ F2 posOnly := by
    have hsingleton : ∀ (Λ : BoolMaxPostFamily) (g : TotalOpPos Bool),
        postGenSet Λ = {g} → g ∈ F2 posOnly := by
      intro Λ g hEq
      have hInv : Inv {g.toPartial} = Inv (TotalOpPos.toPartial '' postClonePred Λ) := by
        rw [← Set.image_singleton, ← hEq, inv_postGenSet_eq_inv_postClonePred]
      simp only [F2, Set.mem_ofPred_eq, hInv]
      exact hTable_closed Λ
    intro Λ
    cases Λ with
    | L =>
      intro g hg
      rcases hg with rfl | rfl
      · exact hsingleton .L0 l0Gen rfl
      · exact hsingleton .L1 l1Gen rfl
    | BF => exact Set.singleton_subset_iff.mpr (hsingleton .BF bfGen rfl)
    | R0 => exact Set.singleton_subset_iff.mpr (hsingleton .R0 r0Gen rfl)
    | R1 => exact Set.singleton_subset_iff.mpr (hsingleton .R1 r1Gen rfl)
    | R2 => exact Set.singleton_subset_iff.mpr (hsingleton .R2 r2Gen rfl)
    | M2 => exact Set.singleton_subset_iff.mpr (hsingleton .M2 m2Gen rfl)
    | S0 => exact Set.singleton_subset_iff.mpr (hsingleton .S0 s0Gen rfl)
    | S0k k hk => exact Set.singleton_subset_iff.mpr (hsingleton (.S0k k hk) (s0kGen k) rfl)
    | S02 => exact Set.singleton_subset_iff.mpr (hsingleton .S02 s02Gen rfl)
    | S02k k hk => exact Set.singleton_subset_iff.mpr (hsingleton (.S02k k hk) (s02kGen k) rfl)
    | S1 => exact Set.singleton_subset_iff.mpr (hsingleton .S1 s1Gen rfl)
    | S1k k hk => exact Set.singleton_subset_iff.mpr (hsingleton (.S1k k hk) (s1kGen k) rfl)
    | S12 => exact Set.singleton_subset_iff.mpr (hsingleton .S12 s12Gen rfl)
    | S12k k hk => exact Set.singleton_subset_iff.mpr (hsingleton (.S12k k hk) (s12kGen k) rfl)
    | D => exact Set.singleton_subset_iff.mpr (hsingleton .D dGen rfl)
    | D1 => exact Set.singleton_subset_iff.mpr (hsingleton .D1 d1Gen rfl)
    | L0 => exact Set.singleton_subset_iff.mpr (hsingleton .L0 l0Gen rfl)
    | L1 => exact Set.singleton_subset_iff.mpr (hsingleton .L1 l1Gen rfl)
    | L2 => exact Set.singleton_subset_iff.mpr (hsingleton .L2 l2Gen rfl)
    | L3 => exact Set.singleton_subset_iff.mpr (hsingleton .L3 l3Gen rfl)
    | N2 => exact Set.singleton_subset_iff.mpr (hsingleton .N2 n2Gen rfl)
    | I2 => exact Set.singleton_subset_iff.mpr (hsingleton .I2 i2Gen rfl)
  refine ⟨hgenF2, ?_, boolean_galois_second_identity posOnly⟩
  intro Γ
  apply Set.Subset.antisymm
  · rintro R ⟨hRne, hRmax⟩
    exact ⟨hRne, boolean_galois_first_subset posOnly Γ hRmax⟩
  · rcases hTable_complete Γ with ⟨Λ, hΛ⟩
    rintro R ⟨hRne, hRinv⟩
    have hR_post : R ∈ { S | S.tuples.Nonempty ∧ S ∈ Inv (TotalOpPos.toPartial '' postClonePred Λ) } := by
      refine ⟨hRne, ?_⟩
      rw [← inv_postGenSet_eq_inv_postClonePred Λ]
      rintro _ ⟨g, hg, rfl⟩
      have hgPol : g.toPartial ∈ pPol Γ := by
        intro S hS
        by_cases hSne : S.tuples.Nonempty
        · have hS_max : S ∈ { T | T.tuples.Nonempty ∧ MaxCoClone posOnly Γ T } :=
            ⟨hSne, MaxCoClone.base hS⟩
          rw [hΛ] at hS_max
          have hS_inv : S ∈ Inv (TotalOpPos.toPartial '' postGenSet Λ) := by
            rw [inv_postGenSet_eq_inv_postClonePred Λ]; exact hS_max.2
          exact hS_inv g.toPartial ⟨g, hg, rfl⟩
        · intro M out hM _
          exact (hSne ⟨fun i => M i ⟨0, g.arity_pos⟩, hM ⟨0, g.arity_pos⟩⟩).elim
      exact hRinv g.toPartial ⟨g, ⟨hgenF2 Λ hg, hgPol⟩, rfl⟩
    rw [← hΛ] at hR_post
    exact hR_post

/-- **Unconditional Anti-Vacuity Check (1/3):** `Inv(BF)` is a Boolean max-co-clone for both
`posOnly = false` and `posOnly = true` (proved directly via the `𝔽₂`-linear involution
`b ↦ b ⊕ b₁ ⊕ b₂` preserved by `xor3 ∈ BF`). -/
theorem isMaxCoClone_inv_BF (posOnly : Bool) :
    IsMaxCoClone posOnly (Inv (TotalOpPos.toPartial '' postClonePred .BF)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rintro _ ⟨f, _, rfl⟩
    rw [preserves_toPartial_iff]
    intro M hM
    simp only [eqRel, Set.mem_ofPred_eq] at hM ⊢
    congr 1; funext j; exact hM j
  · intro R r' hr' σ hR
    rintro _ ⟨f, _, rfl⟩
    rw [preserves_toPartial_iff]
    intro M hM
    exact (preserves_toPartial_iff f R).mp (hR f.toPartial ⟨f, trivial, rfl⟩) (fun i j => M (σ i) j) hM
  · intro R₁ R₂ h h₁ h₂
    rintro _ ⟨f, _, rfl⟩
    rw [preserves_toPartial_iff]
    intro M hM
    exact ⟨(preserves_toPartial_iff f R₁).mp (h₁ f.toPartial ⟨f, trivial, rfl⟩) M (fun j => (hM j).1),
      (preserves_toPartial_iff f R₂).mp (h₂ f.toPartial ⟨f, trivial, rfl⟩)
        (fun i j => M (i.cast h.symm) j) (fun j => (hM j).2)⟩
  · intro n m hn hm Φ hΦ
    let xor3 : TotalOpPos Bool :=
      ⟨3, by omega, fun x => Bool.xor (Bool.xor (x 0) (x 1)) (x 2)⟩
    have hΦ_xor3 := (preserves_toPartial_iff xor3 ⟨n + m, by omega, Φ⟩).mp
      (hΦ xor3.toPartial ⟨xor3, trivial, rfl⟩)
    by_cases hne : Φ.Nonempty
    · -- Every two fibers that are nonempty have identical cardinality via `b ↦ b ⊕ b₁ ⊕ b₂`
      have hcard_eq : ∀ (a₁ a₂ : Fin n → Bool) (b₁ b₂ : Fin m → Bool),
          Fin.append a₁ b₁ ∈ Φ → Fin.append a₂ b₂ ∈ Φ →
          fiberCardBlock Φ a₁ = fiberCardBlock Φ a₂ := by
        intro a₁ a₂ b₁ b₂ hb₁ hb₂
        have hstep : ∀ (x₁ x₂ : Fin n → Bool) (y₁ y₂ y : Fin m → Bool),
            Fin.append x₁ y₁ ∈ Φ → Fin.append x₂ y₂ ∈ Φ → Fin.append x₁ y ∈ Φ →
            Fin.append x₂ (fun j => Bool.xor (Bool.xor (y j) (y₁ j)) (y₂ j)) ∈ Φ := by
          intro x₁ x₂ y₁ y₂ y hy₁ hy₂ hy
          let M : Fin (n + m) → Fin 3 → Bool := fun r k =>
            if k = 0 then Fin.append x₁ y r
            else if k = 1 then Fin.append x₁ y₁ r
            else Fin.append x₂ y₂ r
          have hM : ∀ k : Fin 3, (fun r => M r k) ∈ Φ := by
            intro k; fin_cases k
            · simpa [M] using hy
            · simpa [M] using hy₁
            · simpa [M] using hy₂
          have hout := hΦ_xor3 M hM
          have heq : (fun r => xor3.eval (M r)) =
              Fin.append x₂ (fun j => Bool.xor (Bool.xor (y j) (y₁ j)) (y₂ j)) := by
            funext r
            refine Fin.addCases (fun i => ?_) (fun j => ?_) r
            · simp only [xor3, M, Fin.append_left, ↓reduceIte,
                show (1 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 0 by decide,
                show (2 : Fin 3) ≠ 1 by decide]
              cases x₁ i <;> cases x₂ i <;> rfl
            · simp only [xor3, M, Fin.append_right, ↓reduceIte,
                show (1 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 0 by decide,
                show (2 : Fin 3) ≠ 1 by decide]
          rwa [heq] at hout
        unfold fiberCardBlock
        refine Fintype.card_congr
          { toFun := fun ⟨b, hb⟩ => ⟨fun j => Bool.xor (Bool.xor (b j) (b₁ j)) (b₂ j),
              hstep a₁ a₂ b₁ b₂ b hb₁ hb₂ hb⟩
            invFun := fun ⟨b, hb⟩ => ⟨fun j => Bool.xor (Bool.xor (b j) (b₂ j)) (b₁ j),
              hstep a₂ a₁ b₂ b₁ b hb₂ hb₁ hb⟩
            left_inv := fun ⟨b, _⟩ => by
              apply Subtype.ext; funext j; dsimp only; cases b j <;> cases b₁ j <;> cases b₂ j <;> rfl
            right_inv := fun ⟨b, _⟩ => by
              apply Subtype.ext; funext j; dsimp only; cases b j <;> cases b₁ j <;> cases b₂ j <;> rfl }
      rcases hne with ⟨u₀, hu₀⟩
      let a₀ : Fin n → Bool := fun i => u₀ (Fin.castAdd m i)
      let b₀ : Fin m → Bool := fun j => u₀ (Fin.natAdd n j)
      have hu₀_eq : Fin.append a₀ b₀ = u₀ := by
        funext r; refine Fin.addCases (fun i => by simp [a₀]) (fun j => by simp [b₀]) r
      have ha₀b₀ : Fin.append a₀ b₀ ∈ Φ := hu₀_eq.symm ▸ hu₀
      have hpos : 0 < fiberCardBlock Φ a₀ :=
        Fintype.card_pos_iff.mpr ⟨⟨b₀, ha₀b₀⟩⟩
      have hmax_eq : maxFiberBlock Φ = fiberCardBlock Φ a₀ := by
        apply le_antisymm
        · rw [maxFiberBlock_le_iff]
          intro a
          by_cases ha : ∃ b : Fin m → Bool, Fin.append a b ∈ Φ
          · rcases ha with ⟨b, hb⟩
            exact le_of_eq (hcard_eq a a₀ b b₀ hb ha₀b₀)
          · have h0 : fiberCardBlock Φ a = 0 :=
              card_eq_zero_of_not (fun ⟨b, hb⟩ => ha ⟨b, hb⟩)
            omega
        · exact fiberCardBlock_le_max Φ a₀
      have hexists_eq : existsMaxBlockSet posOnly Φ = { a | ∃ b : Fin m → Bool, Fin.append a b ∈ Φ } := by
        ext a
        simp only [existsMaxBlockSet, Set.mem_ofPred_eq, hmax_eq]
        constructor
        · rintro ⟨hEq, _⟩
          have hposa : 0 < fiberCardBlock Φ a := by omega
          rcases Fintype.card_pos_iff.mp hposa with ⟨⟨b, hb⟩⟩
          exact ⟨b, hb⟩
        · rintro ⟨b, hb⟩
          exact ⟨hcard_eq a a₀ b b₀ hb ha₀b₀, fun _ => hpos⟩
      rintro _ ⟨f, _, rfl⟩
      rw [preserves_toPartial_iff]
      intro M hM
      simp only [hexists_eq, Set.mem_ofPred_eq] at hM ⊢
      choose B hB using hM
      let M' : Fin (n + m) → Fin f.arity → Bool := fun r j => Fin.append (fun i => M i j) (B j) r
      have hM' : ∀ j : Fin f.arity, (fun r => M' r j) ∈ Φ := hB
      have hout := (preserves_toPartial_iff f ⟨n + m, by omega, Φ⟩).mp (hΦ f.toPartial ⟨f, trivial, rfl⟩) M' hM'
      refine ⟨fun k => f.eval (fun j => B j k), ?_⟩
      have heq : Fin.append (fun i => f.eval (M i)) (fun k => f.eval (fun j => B j k)) =
          fun r => f.eval (M' r) := by
        funext r
        refine Fin.addCases (fun i => ?_) (fun k => ?_) r
        · simp [M']
        · simp [M']
      rwa [heq]
    · -- Φ = ∅: `existsMaxBlockSet` is either `Set.univ` (`posOnly = false`) or `∅` (`posOnly = true`)
      have hf0 : ∀ a : Fin n → Bool, fiberCardBlock Φ a = 0 := fun a =>
        card_eq_zero_of_not (fun ⟨b, hb⟩ => hne ⟨Fin.append a b, hb⟩)
      have hmax0 : maxFiberBlock Φ = 0 :=
        Nat.le_zero.mp ((maxFiberBlock_le_iff Φ 0).mpr (fun a => le_of_eq (hf0 a)))
      rintro _ ⟨f, _, rfl⟩
      rw [preserves_toPartial_iff]
      intro M hM
      cases posOnly
      · simp [existsMaxBlockSet, hf0, hmax0]
      · have h0 := hM ⟨0, f.arity_pos⟩
        simp [existsMaxBlockSet, hmax0] at h0

/-- **Unconditional Anti-Vacuity Check (2/3):** At `Γ = ∅`, the nonempty-relation hypothesis
`hTable_complete ∅` of `boolean_galois_first_identity_of_table` holds unconditionally with
`Λ = .BF` for both `posOnly = false` and `posOnly = true`. -/
theorem nonempty_maxCoClone_empty_eq_inv_BF (posOnly : Bool) :
    { R | R.tuples.Nonempty ∧ MaxCoClone posOnly (∅ : Set (Rel Bool)) R } =
    { R | R.tuples.Nonempty ∧ R ∈ Inv (TotalOpPos.toPartial '' postClonePred .BF) } := by
  open scoped Classical in
  apply Set.Subset.antisymm
  · rintro R ⟨hRne, hRmax⟩
    exact ⟨hRne, maxCoClone_subset_of_isMaxCoClone posOnly (Set.empty_subset _)
      (isMaxCoClone_inv_BF posOnly) hRmax⟩
  · rintro R ⟨hRne, hRinv⟩
    refine ⟨hRne, ?_⟩
    -- Step 1: Every nonempty `R ∈ Inv(BF)` is defined by the coordinate equalities satisfied on `R.tuples`
    have hR_eq : R.tuples = { t | ∀ i j : Fin R.arity, (∀ s ∈ R.tuples, s i = s j) → t i = t j } := by
      ext t; constructor
      · intro ht i j hij; exact hij t ht
      · intro ht
        let T := { s : Fin R.arity → Bool // s ∈ R.tuples }
        let k := Fintype.card T
        have hk : 1 ≤ k := by
          rcases hRne with ⟨s₀, hs₀⟩
          exact Fintype.card_pos_iff.mpr ⟨⟨s₀, hs₀⟩⟩
        let e : Fin k ≃ T := (Fintype.equivFin T).symm
        let M : Fin R.arity → Fin k → Bool := fun i j => (e j).1 i
        have hM : ∀ j : Fin k, (fun i => M i j) ∈ R.tuples := fun j => (e j).2
        let f : TotalOpPos Bool :=
          ⟨k, hk, fun col => if h : ∃ i : Fin R.arity, M i = col then t h.choose else false⟩
        have hout := (preserves_toPartial_iff f R).mp (hRinv f.toPartial ⟨f, trivial, rfl⟩) M hM
        have heq : (fun i => f.eval (M i)) = t := by
          funext i
          have hex : ∃ i' : Fin R.arity, M i' = M i := ⟨i, rfl⟩
          simp only [f, hex, ↓reduceDIte]
          apply ht hex.choose i
          intro s hs
          have hcol : M hex.choose = M i := hex.choose_spec
          have hj := congrFun hcol (e.symm ⟨s, hs⟩)
          simpa [M] using hj
        rwa [heq] at hout
    -- Step 2: Every finite conjunction of coordinate equalities lies in `MaxCoClone posOnly ∅`
    have hconj_eqs : ∀ S : Finset (Fin R.arity × Fin R.arity),
        MaxCoClone posOnly (∅ : Set (Rel Bool))
          ⟨R.arity, R.arity_pos, { t | ∀ p ∈ S, t p.1 = t p.2 }⟩ := by
      intro S
      induction S using Finset.induction_on with
      | empty =>
        have hfull : (⟨R.arity, R.arity_pos, { t | ∀ p ∈ (∅ : Finset (Fin R.arity × Fin R.arity)), t p.1 = t p.2 }⟩ : Rel Bool) =
            reindexRel (eqRel Bool) R.arity_pos (fun _ => ⟨0, R.arity_pos⟩) := by
          apply Rel.mk_eq; ext t; simp [eqRel]
        rw [hfull]
        exact MaxCoClone.reindex R.arity_pos _ MaxCoClone.eq
      | insert p s _ ih =>
        let σ : Fin 2 → Fin R.arity := fun k => if k = 0 then p.1 else p.2
        have hpair : MaxCoClone posOnly (∅ : Set (Rel Bool)) (reindexRel (eqRel Bool) R.arity_pos σ) :=
          MaxCoClone.reindex R.arity_pos σ MaxCoClone.eq
        have hc := MaxCoClone.conj (R₁ := reindexRel (eqRel Bool) R.arity_pos σ)
          (R₂ := ⟨R.arity, R.arity_pos, { t | ∀ q ∈ s, t q.1 = t q.2 }⟩) rfl hpair ih
        have hEq : conjRel (reindexRel (eqRel Bool) R.arity_pos σ)
            ⟨R.arity, R.arity_pos, { t | ∀ q ∈ s, t q.1 = t q.2 }⟩ rfl =
            ⟨R.arity, R.arity_pos, { t | ∀ q ∈ insert p s, t q.1 = t q.2 }⟩ := by
          apply Rel.mk_eq; ext t
          simp only [reindexRel, eqRel, σ, Set.mem_inter_iff, Set.mem_ofPred_eq,
            Fin.cast_refl, id_eq, Finset.mem_insert, forall_eq_or_imp, ↓reduceIte,
            show (1 : Fin 2) ≠ 0 by decide]
        rwa [hEq] at hc
    let S : Finset (Fin R.arity × Fin R.arity) :=
      Finset.univ.filter (fun p => ∀ s ∈ R.tuples, s p.1 = s p.2)
    have hR_as_S : R = ⟨R.arity, R.arity_pos, { t | ∀ p ∈ S, t p.1 = t p.2 }⟩ := by
      rcases R with ⟨r, hr, tuples⟩
      apply Rel.mk_eq
      dsimp only at hR_eq ⊢
      rw [hR_eq]
      ext t; simp [S]
    rw [hR_as_S]
    exact hconj_eqs S

/-- **Unconditional Anti-Vacuity Check (3/3):** At `Γ = ∅`, the exact nonempty-relation first Galois
identity concluded by `boolean_galois_first_identity_of_table` holds unconditionally for both
`posOnly = false` and `posOnly = true` (machine-ruling-out vacuity). -/
theorem nonempty_galois_empty_nonvacuous (posOnly : Bool) :
    { R | R.tuples.Nonempty ∧ MaxCoClone posOnly (∅ : Set (Rel Bool)) R } =
    { R | R.tuples.Nonempty ∧
          R ∈ Inv (TotalOpPos.toPartial '' (F2 posOnly ∩ { f | f.toPartial ∈ pPol (∅ : Set (Rel Bool)) })) } := by
  have hbfF2 : bfGen ∈ F2 posOnly := by
    have hInv : Inv {bfGen.toPartial} = Inv (TotalOpPos.toPartial '' postClonePred .BF) := by
      rw [← Set.image_singleton]
      exact inv_postGenSet_eq_inv_postClonePred .BF
    simp only [F2, Set.mem_ofPred_eq, hInv]
    exact isMaxCoClone_inv_BF posOnly
  apply Set.Subset.antisymm
  · rintro R ⟨hRne, hRmax⟩
    exact ⟨hRne, boolean_galois_first_subset posOnly ∅ hRmax⟩
  · rintro R ⟨hRne, hRinv⟩
    rw [nonempty_maxCoClone_empty_eq_inv_BF posOnly]
    refine ⟨hRne, ?_⟩
    rw [← inv_postGenSet_eq_inv_postClonePred .BF]
    rintro _ ⟨g, hg, rfl⟩
    have hgEq : g = bfGen := Set.mem_singleton_iff.mp hg
    subst hgEq
    exact hRinv bfGen.toPartial ⟨bfGen, ⟨hbfF2, fun _ hS => hS.elim⟩, rfl⟩

/-- **Theorem 2, Part (1) — Key Non-Monotone Lemma (`PROOF.md` §4, Step 3, L241):**
Every essentially unary Boolean function `f ∈ N` (`0`, `1`, `x_i`, or `¬x_i`) generates only a
constant clone or `I₂` or `N₂` — NEVER the full clone `N = ⟨¬x, 0⟩` (because `f` is either constant,
hence monotone, or in `N₂`). -/
theorem essentially_unary_nonmonotone_generates_N2 (f : TotalOpPos Bool)
    (hN : (∀ x, f.eval x = false) ∨ (∀ x, f.eval x = true) ∨
          ∃ i : Fin f.arity, (∀ x, f.eval x = x i) ∨ (∀ x, f.eval x = !(x i)))
    (hnonmon : ¬ IsMonotoneBool f.eval) :
    { g | OpClone {f} g } = postClonePred .N2 := by
  rcases hN with h0 | h1 | ⟨i, hi | hni⟩
  · exfalso; exact hnonmon (fun x y _ hx => by rw [h0] at hx; exact absurd hx (by decide))
  · exfalso; exact hnonmon (fun x y _ _ => h1 y)
  · exfalso; exact hnonmon (fun x y hxy hx => by rw [hi] at hx ⊢; exact hxy i hx)
  · rw [← opClone_N2]
    ext g; simp only [Set.mem_ofPred_eq]
    constructor
    · refine opClone_idempotent (fun c hc => ?_)
      rcases Set.mem_singleton_iff.mp hc with rfl
      show c ∈ { h | OpClone {n2Gen} h }
      rw [opClone_N2]
      exact ⟨i, Or.inr hni⟩
    · refine opClone_idempotent (fun c hc => ?_)
      rcases Set.mem_singleton_iff.mp hc with rfl
      rcases f with ⟨n, hn, eval⟩; dsimp only at hni
      have hbase_f : OpClone {⟨n, hn, eval⟩} ⟨n, hn, eval⟩ := OpClone.base (Set.mem_singleton _)
      have hc : OpClone {⟨n, hn, eval⟩} ⟨1, by omega, fun x => eval (fun _ => x 0)⟩ :=
        OpClone.comp hbase_f (fun (_ : Fin n) (x : Fin 1 → Bool) => x 0)
          (fun _ => OpClone.proj (n := 1) (by omega) 0)
      exact opClone_of_eq hc (fun x => hni (fun _ => x 0))

/-- Unconditional verification that the ONLY monotone families among all 22 families of Table
`tab:max-post` are `I₂` and `M₂` (every other family contains its explicit non-monotone generator!). -/
theorem postClonePred_monotone_only_I2_M2 (Λ : BoolMaxPostFamily)
    (hmon : ∀ f ∈ postClonePred Λ, IsMonotoneBool f.eval) :
    Λ = .I2 ∨ Λ = .M2 := by
  have hgen_mon : ∀ g ∈ postGenSet Λ, IsMonotoneBool g.eval := fun g hg =>
    hmon g (by rw [← opClone_postGenSet_eq_postClonePred Λ]; exact OpClone.base hg)
  cases Λ with
  | I2 => exact Or.inl rfl
  | M2 => exact Or.inr rfl
  | BF =>
    exfalso; have h := hgen_mon bfGen (Set.mem_singleton _) (fun _ => false) (fun _ => true)
      (fun _ h => absurd h (by decide)) (by decide); exact absurd h (by decide)
  | R0 =>
    exfalso; have h := hgen_mon r0Gen (Set.mem_singleton _)
      (fun i => if i = 2 then true else false) (fun _ => true)
      (fun i hi => by rfl) (by decide); exact absurd h (by decide)
  | R1 =>
    exfalso; have h := hgen_mon r1Gen (Set.mem_singleton _)
      (fun _ => false) (fun i => if i = 2 then true else false)
      (fun _ h => absurd h (by decide)) (by decide); exact absurd h (by decide)
  | R2 =>
    exfalso; have h := hgen_mon r2Gen (Set.mem_singleton _)
      (fun i => if i = 1 then true else false) (fun i => if i = 0 then false else true)
      (fun i hi => by fin_cases i <;> simp_all) (by decide); exact absurd h (by decide)
  | S0 =>
    exfalso; have h := hgen_mon s0Gen (Set.mem_singleton _)
      (fun _ => false) (fun i => if i = 1 then true else false)
      (fun _ h => absurd h (by decide)) (by decide); exact absurd h (by decide)
  | S0k k hk =>
    exfalso
    have h := hgen_mon (s0kGen k) (Set.mem_singleton _)
      (fun _ => false) (fun i => decide (i.val = k + 1))
      (fun _ h => absurd h (by decide))
      (by dsimp [s0kGen]; simp)
    dsimp [s0kGen, th2Fn] at h
    have hfilt : (Finset.univ.filter (fun i : Fin (k + 1) => decide (i.val = k + 1) = true)) = ∅ := by
      ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, decide_eq_true_eq,
        Finset.notMem_empty, iff_false]
      have := i.isLt; omega
    rw [hfilt] at h; simp at h
  | S02 =>
    exfalso; have h := hgen_mon s02Gen (Set.mem_singleton _)
      (fun i => if i = 1 then true else false) (fun i => if i = 0 then false else true)
      (fun i hi => by fin_cases i <;> simp_all) (by decide); exact absurd h (by decide)
  | S02k k hk =>
    exfalso
    have h := hgen_mon (s02kGen k) (Set.mem_singleton _)
      (fun i => decide (i.val = k + 1)) (fun i => decide (i.val = k + 1 ∨ i.val = k + 2))
      (fun i hi => by simp only [decide_eq_true_eq] at hi ⊢; exact Or.inl hi)
      (by dsimp [s02kGen]; simp)
    dsimp [s02kGen, th2Fn] at h
    have hfilt : (Finset.univ.filter (fun i : Fin (k + 1) => decide (i.val = k + 1 ∨ i.val = k + 2) = true)) = ∅ := by
      ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, decide_eq_true_eq,
        Finset.notMem_empty, iff_false]
      have := i.isLt; omega
    rw [hfilt] at h; simp at h
  | S1 =>
    exfalso; have h := hgen_mon s1Gen (Set.mem_singleton _)
      (fun i => if i = 0 then true else false) (fun _ => true)
      (fun _ _ => rfl) (by decide); exact absurd h (by decide)
  | S1k k hk =>
    exfalso
    have h := hgen_mon (s1kGen k) (Set.mem_singleton _)
      (fun i => decide (i.val < k + 1)) (fun _ => true)
      (fun _ _ => rfl)
      (by
        dsimp [s1kGen, thkFn, th2Fn]
        have hlt : ∀ i : Fin (k + 1), i.val < k + 1 := fun i => i.isLt
        simp [hlt])
    dsimp [s1kGen] at h; simp at h
  | S12 =>
    exfalso; have h := hgen_mon s12Gen (Set.mem_singleton _)
      (fun i => if i = 0 then true else false) (fun i => if i = 1 then false else true)
      (fun i hi => by fin_cases i <;> simp_all) (by decide); exact absurd h (by decide)
  | S12k k hk =>
    exfalso
    have h := hgen_mon (s12kGen k) (Set.mem_singleton _)
      (fun i => decide (i.val < k + 1)) (fun i => decide (i.val ≠ k + 1))
      (fun i hi => by simp only [decide_eq_true_eq] at hi ⊢; omega)
      (by
        dsimp [s12kGen, thkFn, th2Fn]
        have hlt : ∀ i : Fin (k + 1), i.val < k + 1 := fun i => i.isLt
        simp [hlt, show ¬ (k + 2 < k + 1) by omega])
    dsimp [s12kGen] at h
    simp at h
  | D =>
    exfalso; have h := hgen_mon dGen (Set.mem_singleton _)
      (fun _ => false) (fun _ => true)
      (fun _ h => absurd h (by decide)) (by decide); exact absurd h (by decide)
  | D1 =>
    exfalso; have h := hgen_mon d1Gen (Set.mem_singleton _)
      (fun i => if i = 0 then true else false) (fun i => if i = 1 then false else true)
      (fun i hi => by fin_cases i <;> simp_all) (by decide); exact absurd h (by decide)
  | L =>
    exfalso; have h := hgen_mon l0Gen (Or.inl rfl)
      (fun i => if i = 0 then true else false) (fun _ => true)
      (fun _ _ => rfl) (by decide); exact absurd h (by decide)
  | L0 =>
    exfalso; have h := hgen_mon l0Gen (Set.mem_singleton _)
      (fun i => if i = 0 then true else false) (fun _ => true)
      (fun _ _ => rfl) (by decide); exact absurd h (by decide)
  | L1 =>
    exfalso; have h := hgen_mon l1Gen (Set.mem_singleton _)
      (fun _ => false) (fun i => if i = 0 then true else false)
      (fun _ h => absurd h (by decide)) (by decide); exact absurd h (by decide)
  | L2 =>
    exfalso; have h := hgen_mon l2Gen (Set.mem_singleton _)
      (fun i => if i = 0 then true else false) (fun i => if i = 2 then false else true)
      (fun i hi => by fin_cases i <;> simp_all) (by decide); exact absurd h (by decide)
  | L3 =>
    exfalso; have h := hgen_mon l3Gen (Set.mem_singleton _)
      (fun _ => false) (fun i => if i = 0 then true else false)
      (fun _ h => absurd h (by decide)) (by decide); exact absurd h (by decide)
  | N2 =>
    exfalso; have h := hgen_mon n2Gen (Set.mem_singleton _)
      (fun _ => false) (fun _ => true)
      (fun _ h => absurd h (by decide)) (by decide); exact absurd h (by decide)

/-- **Theorem 2, Part (1) — Intrinsic Characterization of `ℱ₂` (`PROOF.md` §4, Step 3):**
Under Post's lattice classification of Boolean clones and Bulatov–Hedayaty's Table `tab:max-post`
classification (passed explicitly as hypotheses, zero custom axioms), a total Boolean function `f`
belongs to `ℱ₂` iff `f` is a projection, non-monotone, or monotone idempotent violating `OR²`,
`NAND²`, and `NEQ`. -/
theorem boolean_F2_intrinsic_of_post_lattice (posOnly : Bool)
    (hTable_iff : ∀ C : Set (TotalOpPos Bool),
      IsMaxCoClone posOnly (Inv (TotalOpPos.toPartial '' C)) ↔
      ∃ Λ : BoolMaxPostFamily, { g | OpClone C g } = postClonePred Λ)
    (hPost_nonmon : ∀ f : TotalOpPos Bool, ¬ IsMonotoneBool f.eval →
      (∃ Λ : BoolMaxPostFamily, { g | OpClone {f} g } = postClonePred Λ) ∨
      ((∀ x, f.eval x = false) ∨ (∀ x, f.eval x = true) ∨
       ∃ i : Fin f.arity, (∀ x, f.eval x = x i) ∨ (∀ x, f.eval x = !(x i))))
    (hPost_mon_M2 : ∀ f : TotalOpPos Bool,
      IsMonotoneBool f.eval →
      ({ g | OpClone {f} g } = postClonePred .M2 ↔
        f.eval (fun _ => false) = false ∧ f.eval (fun _ => true) = true ∧
        ¬ Preserves f.toPartial (orRel 2 (by omega)) ∧
        ¬ Preserves f.toPartial (nandRel 2 (by omega)) ∧
        ¬ Preserves f.toPartial neqRel)) :
    ∀ f : TotalOpPos Bool,
      f ∈ F2 posOnly ↔
        (∃ i : Fin f.arity, ∀ x, f.eval x = x i) ∨
        ¬ IsMonotoneBool f.eval ∨
        (IsMonotoneBool f.eval ∧
          f.eval (fun _ => false) = false ∧ f.eval (fun _ => true) = true ∧
          ¬ Preserves f.toPartial (orRel 2 (by omega)) ∧
          ¬ Preserves f.toPartial (nandRel 2 (by omega)) ∧
          ¬ Preserves f.toPartial neqRel) := by
  intro f
  have hF2_iff : f ∈ F2 posOnly ↔ ∃ Λ : BoolMaxPostFamily, { g | OpClone {f} g } = postClonePred Λ := by
    simp only [F2, Set.mem_ofPred_eq]
    rw [← Set.image_singleton]
    exact hTable_iff {f}
  rw [hF2_iff]
  by_cases hmon : IsMonotoneBool f.eval
  · constructor
    · rintro ⟨Λ, hΛ⟩
      have hΛmon : ∀ g ∈ postClonePred Λ, IsMonotoneBool g.eval := by
        intro g hg
        have hgC : g ∈ { h | OpClone {f} h } := by rw [hΛ]; exact hg
        rw [← preserves_impRel_iff]
        refine opClone_preserves (fun c hc => ?_) hgC
        rw [Set.mem_singleton_iff.mp hc]
        exact (preserves_impRel_iff f).mpr hmon
      rcases postClonePred_monotone_only_I2_M2 Λ hΛmon with rfl | rfl
      · left
        have hfI2 : f ∈ postClonePred .I2 := by rw [← hΛ]; exact OpClone.base (Set.mem_singleton _)
        exact hfI2
      · right; right
        exact ⟨hmon, (hPost_mon_M2 f hmon).mp hΛ⟩
    · rintro (hproj | hnm | ⟨_, hcond⟩)
      · refine ⟨.I2, ?_⟩
        rw [← opClone_I2]
        ext g; simp only [Set.mem_ofPred_eq]
        constructor
        · refine opClone_idempotent (fun c hc => ?_)
          rw [Set.mem_singleton_iff.mp hc]
          show f ∈ { h | OpClone {i2Gen} h }
          rw [opClone_I2]; exact hproj
        · intro hgI2
          have hgP : g ∈ postClonePred .I2 := by rw [← opClone_I2]; exact hgI2
          rcases hgP with ⟨i, hi⟩
          rcases g with ⟨m, hm, geval⟩; dsimp only at hi
          exact opClone_of_eq (OpClone.proj hm i) (fun x => (hi x).symm)
      · exact (hnm hmon).elim
      · exact ⟨.M2, (hPost_mon_M2 f hmon).mpr hcond⟩
  · constructor
    · intro _; exact Or.inr (Or.inl hmon)
    · intro _
      rcases hPost_nonmon f hmon with h | hN
      · exact h
      · exact ⟨.N2, essentially_unary_nonmonotone_generates_N2 f hN hmon⟩

end Theorem2Boolean

/-! ## Section 6: Axiom Verification (`#print axioms`) -/

#print axioms isMaxExistCoClone_KPlain
#print axioms uRel_not_mem_maxExistCoClone_leRel
#print axioms inv_is_maxExistCoClone_of_galois
#print axioms not_isMaxExistCoClone_of_violates_uRel
#print axioms bulatov_hedayaty_problem2_impossible
#print axioms u123_mem_maxExistCoClone_Q
#print axioms u123_no_single_block_max_impl
#print axioms prop3a_refute_max_clones_implementations
#print axioms isMaxCoClone_MBPlain
#print axioms prop3b_nonregular_maxCoClone
#print axioms pol_inv_eq_opClone
#print axioms boolean_galois_second_identity
#print axioms boolean_galois_first_subset
#print axioms anf_expansion
#print axioms opClone_postGenSet_eq_postClonePred
#print axioms boolean_galois_first_identity_of_table
#print axioms isMaxCoClone_inv_BF
#print axioms nonempty_maxCoClone_empty_eq_inv_BF
#print axioms nonempty_galois_empty_nonvacuous
#print axioms essentially_unary_nonmonotone_generates_N2
#print axioms postClonePred_monotone_only_I2_M2
#print axioms boolean_F2_intrinsic_of_post_lattice

end OpenMath.Bulatov2012MaxCoCloneGalois

