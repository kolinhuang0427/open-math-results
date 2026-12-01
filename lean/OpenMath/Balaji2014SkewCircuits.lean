import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.GroupTheory.Index
import Mathlib.GroupTheory.Solvable
import Mathlib.GroupTheory.Perm.Sign
import Mathlib.Tactic.Choose
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Group
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push
import Mathlib.Tactic.Ring
import Mathlib.Tactic.SplitIfs
import Mathlib.Tactic.Tauto

/-!
# Balaji–Krebs–Limaye (2014/2020): Bounded-Width Skew Circuits (`SK^4`, `SK^5`, `SK^6`)

Lean 4 formalization of the algebraic and circuit-theoretic results in
`targets/balaji-tr14-183-skew-circuits/PROOF.md`, resolving Section 6 Conjecture 1 and
locating `SK^4`, `SK^5`, `SK^6` for:

> Nikhil Balaji, Andreas Krebs, and Nutan Limaye,
> *"Skew Circuits of Small Width"*, `ECCC TR14-183` (Dec 2014) / *COCOON 2015* (LNCS 9198:199–210)
> / *Theoretical Computer Science* **821**:111–123 (2020).

Note on formalization scope: Lemmas 1–4 (including exact cardinalities, the all-`m` Antichain
Idempotent Lemma, subgroup classifications for `N_3`/`ℐ_3^1`/`N_5`/`ℐ_5^1` with sharp witnesses,
and depth-`7` quadratic-size pure `AC^0` run-collapse compilation), unconditional Barrington–Thérien
cascade simulation, and Theorem 2 (explicit constant-free, fan-in-`≤ 2`, length-`(4n - 2)` width-`5`
skew circuit for `MOD_{3,n}`) are proved unconditionally in Lean. The full circuit-collapse
theorems (`theorem1_sk4_in_ac02_of_cascade` and `theorem3_sk5_sk6_in_acc06_of_cascade`) take the
Krohn–Rhodes cascades for `ℐ_3^1` and `ℐ_5^1` as explicit hypotheses; existence of those cascades
from Lemma 3 (Krohn–Rhodes 1965 / Zeiger 1967) and the Razborov–Smolensky (1987) exponential lower
bounds (`Majority_n, MOD_{3,n} ∉ AC^0[2]`) remain in the audited written `PROOF.md`.

## Structure of this formalization
- **Section 1:** Boolean vectors (`BVec m`), Boolean matrices (`BMat m`), permutation matrices
  (`permMat`, `IsPermMat`, monotone permutation uniqueness), and the affine Boolean matrix monoid
  `AffBMat m` (`ℳ_aff(B_m)`), including its row-vector action and affine list-product expansion.
- **Section 2 (Lemma 2):** `B_m \ S_m` is a two-sided ideal of `B_m` (`A * B ∈ S_m ↔ A, B ∈ S_m`),
  `ℐ_m` is a two-sided ideal of `ℳ_aff(B_m)`, `N_m = (B_m \ S_m)^1` and `ℐ_m^1` are finite monoids
  whose identity `ℋ`-class is `{1}`, plus exact cardinalities `|B_3| = 512`, `|S_3| = 6`,
  `|N_3| = 507`, `|ℐ_3^1| = 4049`.
- **Section 3 (Lemma 3):** Subgroup theory of monoids (`MonoidSubgroup`), injectivity of the
  projection `π|_G : G → B_m`, faithful order-automorphism action on join-irreducible row-space
  elements `J(R(E))`, the **all-`m` Antichain Idempotent Lemma** (`lemma3_3_antichain_idempotent`),
  the exact subgroup classifications for `ℐ_3^1` / `N_3` (every subgroup is a `2`-group of order
  `1` or `2`) and `ℐ_5^1` / `N_5` (every subgroup is solvable of order dividing `24` or `12`,
  prime divisors `⊆ {2, 3}`), plus sharp anti-vacuity subgroup witnesses of orders `2`, `24`, `12`.
- **Section 4 (Lemma 1):** Exact layered skew circuit model (`TR14-183` Definition 4: `SkewCircuit n w`,
  no `NOT` gates, negations only on inputs, skew fan-in-2 `AND` gates, unbounded-fan-in `OR` gates,
  every gate counting toward width `w`), width monotonicity (`SK^w ⊆ SK^{w+1}`), and **Lemma 1**
  (`lemma1_affine_representation`: exact affine transition compilation, local `≤ w`-variable
  dependence, and monotone permutation uniqueness).
- **Section 5 (Lemma 4, Barrington–Thérien Cascade Simulation, Theorems 1 & 3):**
  Concrete layered unbounded-fan-in `ACC^0[q]` circuit model (`MultiACC n q`), **Lemma 4**
  (`lemma4_run_collapse_eq` and explicit constant-depth `O(L^2)`-size pure `AC^0` circuit
  `lemma4_ac0_circuit`), unconditional **Barrington–Thérien Cascade Simulation** compiling any
  length-`K` cascade over reset-identity (`U_2`) and cyclic (`ZMod p`, `p ∣ q`) factors into an
  `ACC^0[q]` circuit of depth `O(K)` and size `O(K * L^2)`, **Theorem 1** (`SK^4` exact depth-`7`
  quadratic-size `AC^0` reduction to `ℐ_3^1` + `AC^0[2]` compilation from a `U_2`/`ℤ_2` cascade
  for `ℐ_3^1`), and **Theorem 3** (`SK^5 ⊆ SK^6` + exact depth-`7` quadratic-size `AC^0` reduction
  to `ℐ_5^1` + `ACC^0[6]` compilation from a solvable `{2, 3}` cascade for `ℐ_5^1`).
- **Section 6 (Theorem 2 & Anti-Vacuity Checks):** Explicit constant-free, fan-in `≤ 2`,
  length-`(4n - 2)` width-`5` skew circuit `mod3SkewCircuit n hn` computing `MOD_{3,n}` for
  **every** `n ≥ 1`, explicit `XOR_2` width-`4` skew circuit witness, concrete `MOD_{3,n}`
  verification for `n = 1..4`, and `#print axioms` verification on every main theorem.
-/

namespace OpenMath.Balaji2014SkewCircuits

/-! ## Section 1: Boolean Vectors, Boolean Matrices, Permutation Matrices, and `ℳ_aff(B_m)` -/

section BooleanMatrices

/-- Boolean row vector of length `m` over `({0, 1}, ∨, ∧)`. -/
abbrev BVec (m : ℕ) := Fin m → Bool

/-- Zero Boolean vector. -/
def bvecZero {m : ℕ} : BVec m := fun _ => false

/-- Standard unit basis vector `e_j ∈ {0, 1}^m`. -/
def basisVec {m : ℕ} (j : Fin m) : BVec m := fun k => decide (k = j)

/-- Pointwise OR of Boolean vectors. -/
def bvecOr {m : ℕ} (u v : BVec m) : BVec m := fun k => u k || v k

/-- Entrywise partial order on Boolean vectors (`u ≤ v ↔ ∀ k, u k = true → v k = true`). -/
def bvecLe {m : ℕ} (u v : BVec m) : Prop := ∀ k : Fin m, u k = true → v k = true

instance instDecidableBvecLe {m : ℕ} (u v : BVec m) : Decidable (bvecLe u v) := by
  unfold bvecLe; infer_instance

lemma bvecLe_refl {m : ℕ} (u : BVec m) : bvecLe u u := fun _ h => h

lemma bvecLe_trans {m : ℕ} {u v w : BVec m} (h₁ : bvecLe u v) (h₂ : bvecLe v w) : bvecLe u w :=
  fun k hk => h₂ k (h₁ k hk)

lemma bvecLe_antisymm {m : ℕ} {u v : BVec m} (h₁ : bvecLe u v) (h₂ : bvecLe v u) : u = v := by
  funext k
  cases hu : u k <;> cases hv : v k
  · rfl
  · exact absurd (h₂ k hv) (by simp [hu])
  · exact absurd (h₁ k hu) (by simp [hv])
  · rfl

@[simp] lemma bvecOr_apply {m : ℕ} (u v : BVec m) (k : Fin m) :
    bvecOr u v k = (u k || v k) := rfl

lemma bvecOr_comm {m : ℕ} (u v : BVec m) : bvecOr u v = bvecOr v u := by
  funext k; simp [bvecOr, Bool.or_comm]

lemma bvecOr_assoc {m : ℕ} (u v w : BVec m) : bvecOr (bvecOr u v) w = bvecOr u (bvecOr v w) := by
  funext k; simp [bvecOr, Bool.or_assoc]

@[simp] lemma bvecOr_zero_left {m : ℕ} (u : BVec m) : bvecOr bvecZero u = u := by
  funext k; simp [bvecOr, bvecZero]

@[simp] lemma bvecOr_zero_right {m : ℕ} (u : BVec m) : bvecOr u bvecZero = u := by
  funext k; simp [bvecOr, bvecZero]

@[simp] lemma bvecOr_self {m : ℕ} (u : BVec m) : bvecOr u u = u := by
  funext k; simp [bvecOr]

lemma bvecLe_or_left {m : ℕ} (u v : BVec m) : bvecLe u (bvecOr u v) := by
  intro k hk; simp [bvecOr, hk]

lemma bvecLe_or_right {m : ℕ} (u v : BVec m) : bvecLe v (bvecOr u v) := by
  intro k hk; simp [bvecOr, hk]

lemma bvecOr_eq_left_of_le {m : ℕ} {u v : BVec m} (h : bvecLe v u) : bvecOr u v = u := by
  apply bvecLe_antisymm
  · intro k hk
    simp only [bvecOr, Bool.or_eq_true] at hk
    rcases hk with h1 | h2
    · exact h1
    · exact h k h2
  · exact bvecLe_or_left u v

lemma bvecOr_eq_right_of_le {m : ℕ} {u v : BVec m} (h : bvecLe u v) : bvecOr u v = v := by
  rw [bvecOr_comm]; exact bvecOr_eq_left_of_le h

/-- Finite OR (`⋁_{x ∈ S} f x`) of a family of Boolean vectors. -/
def bvecFinsetOr {α : Type*} {m : ℕ} (S : Finset α) (f : α → BVec m) : BVec m :=
  fun k => decide (∃ x ∈ S, f x k = true)

lemma bvecFinsetOr_apply {α : Type*} {m : ℕ} (S : Finset α) (f : α → BVec m) (k : Fin m) :
    bvecFinsetOr S f k = true ↔ ∃ x ∈ S, f x k = true := by
  simp [bvecFinsetOr]

@[simp] lemma bvecFinsetOr_empty {α : Type*} {m : ℕ} (f : α → BVec m) :
    bvecFinsetOr (∅ : Finset α) f = bvecZero := by
  funext k; simp [bvecFinsetOr, bvecZero]

lemma bvecFinsetOr_insert {α : Type*} [DecidableEq α] {m : ℕ} (a : α) (S : Finset α)
    (f : α → BVec m) :
    bvecFinsetOr (insert a S) f = bvecOr (f a) (bvecFinsetOr S f) := by
  funext k
  apply Bool.eq_iff_iff.mpr
  simp only [bvecFinsetOr_apply, bvecOr_apply, Bool.or_eq_true, Finset.mem_insert]
  constructor
  · rintro ⟨x, rfl | hx, hfx⟩
    · exact Or.inl hfx
    · exact Or.inr ⟨x, hx, hfx⟩
  · rintro (h | ⟨x, hx, hfx⟩)
    · exact ⟨a, Or.inl rfl, h⟩
    · exact ⟨x, Or.inr hx, hfx⟩

/-- Hamming weight of a Boolean vector. -/
def bvecWeight {m : ℕ} (u : BVec m) : ℕ :=
  (Finset.univ.filter (fun k : Fin m => u k = true)).card

lemma bvecWeight_lt_of_le_ne {m : ℕ} {u v : BVec m} (hle : bvecLe u v) (hne : u ≠ v) :
    bvecWeight u < bvecWeight v := by
  apply Finset.card_lt_card
  rw [Finset.ssubset_iff_subset_ne]
  refine ⟨fun k hk => ?_, fun heq => hne ?_⟩
  · simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hk ⊢
    exact hle k hk
  · funext k
    apply Bool.eq_iff_iff.mpr
    have hmem : k ∈ Finset.univ.filter (fun j : Fin m => u j = true) ↔
        k ∈ Finset.univ.filter (fun j : Fin m => v j = true) := by rw [heq]
    simpa using hmem

/-- `m × m` Boolean matrices `B_m` over the Boolean semiring `({0, 1}, ∨, ∧)`. -/
abbrev BMat (m : ℕ) := Fin m → Fin m → Bool

/-- Identity Boolean matrix `I_m`. -/
def bmatOne {m : ℕ} : BMat m := fun i j => decide (i = j)

/-- Zero Boolean matrix `0_m`. -/
def bmatZero {m : ℕ} : BMat m := fun _ _ => false

/-- Boolean matrix multiplication `(A * B)_{i,j} = ⋁_k (A_{i,k} ∧ B_{k,j})`. -/
def bmatMul {m : ℕ} (A B : BMat m) : BMat m :=
  fun i j => decide (∃ k : Fin m, A i k = true ∧ B k j = true)

/-- Entrywise partial order on `BMat m`. -/
def bmatLe {m : ℕ} (A B : BMat m) : Prop :=
  ∀ i j : Fin m, A i j = true → B i j = true

/-- Row-vector right multiplication `v · A` (`(v A)_j = ⋁_i (v_i ∧ A_{i,j})`). -/
def bvecMul {m : ℕ} (v : BVec m) (A : BMat m) : BVec m :=
  fun j => decide (∃ i : Fin m, v i = true ∧ A i j = true)

lemma bmatMul_apply {m : ℕ} (A B : BMat m) (i j : Fin m) :
    bmatMul A B i j = true ↔ ∃ k : Fin m, A i k = true ∧ B k j = true := by
  simp [bmatMul]

lemma bvecMul_apply {m : ℕ} (v : BVec m) (A : BMat m) (j : Fin m) :
    bvecMul v A j = true ↔ ∃ i : Fin m, v i = true ∧ A i j = true := by
  simp [bvecMul]

lemma bmatMul_assoc {m : ℕ} (A B C : BMat m) :
    bmatMul (bmatMul A B) C = bmatMul A (bmatMul B C) := by
  funext i j
  apply Bool.eq_iff_iff.mpr
  simp only [bmatMul_apply]
  constructor
  · rintro ⟨k, ⟨r, har, hbk⟩, hcj⟩; exact ⟨r, har, k, hbk, hcj⟩
  · rintro ⟨r, har, k, hbk, hcj⟩; exact ⟨k, ⟨r, har, hbk⟩, hcj⟩

lemma bmatOne_mul {m : ℕ} (A : BMat m) : bmatMul bmatOne A = A := by
  funext i j
  apply Bool.eq_iff_iff.mpr
  simp only [bmatMul_apply, bmatOne, decide_eq_true_eq]
  constructor
  · rintro ⟨k, rfl, h⟩; exact h
  · intro h; exact ⟨i, rfl, h⟩

lemma bmatMul_one {m : ℕ} (A : BMat m) : bmatMul A bmatOne = A := by
  funext i j
  apply Bool.eq_iff_iff.mpr
  simp only [bmatMul_apply, bmatOne, decide_eq_true_eq]
  constructor
  · rintro ⟨k, h, rfl⟩; exact h
  · intro h; exact ⟨j, h, rfl⟩

/-- `BMat m` wrapped as a dedicated `Monoid` type to avoid clashing with function `Monoid` instances. -/
structure BMatM (m : ℕ) where
  val : BMat m
  deriving DecidableEq

@[ext] lemma BMatM.ext {m : ℕ} {A B : BMatM m} (h : A.val = B.val) : A = B := by
  cases A; cases B; cases h; rfl

instance instFintypeBMatM (m : ℕ) : Fintype (BMatM m) :=
  Fintype.ofEquiv (BMat m) ⟨BMatM.mk, BMatM.val, fun _ => rfl, fun _ => rfl⟩

instance instMonoidBMatM (m : ℕ) : Monoid (BMatM m) where
  mul A B := ⟨bmatMul A.val B.val⟩
  one := ⟨bmatOne⟩
  mul_assoc A B C := BMatM.ext (bmatMul_assoc A.val B.val C.val)
  one_mul A := BMatM.ext (bmatOne_mul A.val)
  mul_one A := BMatM.ext (bmatMul_one A.val)

@[simp] lemma BMatM.one_val {m : ℕ} : (1 : BMatM m).val = bmatOne := rfl
@[simp] lemma BMatM.mul_val {m : ℕ} (A B : BMatM m) : (A * B).val = bmatMul A.val B.val := rfl

lemma bvecMul_one {m : ℕ} (v : BVec m) : bvecMul v bmatOne = v := by
  funext j
  apply Bool.eq_iff_iff.mpr
  simp only [bvecMul_apply, bmatOne, decide_eq_true_eq]
  constructor
  · rintro ⟨i, hi, rfl⟩; exact hi
  · intro h; exact ⟨j, h, rfl⟩

lemma bvecMul_mul {m : ℕ} (v : BVec m) (A B : BMat m) :
    bvecMul (bvecMul v A) B = bvecMul v (bmatMul A B) := by
  funext j
  apply Bool.eq_iff_iff.mpr
  simp only [bvecMul_apply, bmatMul_apply]
  constructor
  · rintro ⟨k, ⟨i, hi, hik⟩, hkj⟩; exact ⟨i, hi, k, hik, hkj⟩
  · rintro ⟨i, hi, k, hik, hkj⟩; exact ⟨k, ⟨i, hi, hik⟩, hkj⟩

@[simp] lemma bvecMul_zero_vec {m : ℕ} (A : BMat m) : bvecMul bvecZero A = bvecZero := by
  funext j; simp [bvecMul, bvecZero]

lemma bvecMul_or {m : ℕ} (u v : BVec m) (A : BMat m) :
    bvecMul (bvecOr u v) A = bvecOr (bvecMul u A) (bvecMul v A) := by
  funext j
  apply Bool.eq_iff_iff.mpr
  simp only [bvecMul_apply, bvecOr_apply, Bool.or_eq_true]
  constructor
  · rintro ⟨i, hu | hv, hij⟩
    · exact Or.inl ⟨i, hu, hij⟩
    · exact Or.inr ⟨i, hv, hij⟩
  · rintro (⟨i, hu, hij⟩ | ⟨i, hv, hij⟩)
    · exact ⟨i, Or.inl hu, hij⟩
    · exact ⟨i, Or.inr hv, hij⟩

lemma bvecMul_finsetOr {α : Type*} {m : ℕ} (S : Finset α) (f : α → BVec m) (A : BMat m) :
    bvecMul (bvecFinsetOr S f) A = bvecFinsetOr S (fun x => bvecMul (f x) A) := by
  funext j
  apply Bool.eq_iff_iff.mpr
  simp only [bvecMul_apply, bvecFinsetOr_apply]
  constructor
  · rintro ⟨i, ⟨x, hx, hfx⟩, hij⟩; exact ⟨x, hx, i, hfx, hij⟩
  · rintro ⟨x, hx, i, hfx, hij⟩; exact ⟨i, ⟨x, hx, hfx⟩, hij⟩

lemma bvecMul_basisVec {m : ℕ} (i : Fin m) (A : BMat m) :
    bvecMul (basisVec i) A = A i := by
  funext j
  apply Bool.eq_iff_iff.mpr
  simp only [bvecMul_apply, basisVec, decide_eq_true_eq]
  constructor
  · rintro ⟨k, rfl, h⟩; exact h
  · intro h; exact ⟨i, rfl, h⟩

lemma bvecMul_mono_vec {m : ℕ} {u v : BVec m} (h : bvecLe u v) (A : BMat m) :
    bvecLe (bvecMul u A) (bvecMul v A) := by
  intro j hj
  rw [bvecMul_apply] at hj ⊢
  rcases hj with ⟨i, hi, hij⟩
  exact ⟨i, h i hi, hij⟩

lemma bmatMul_row {m : ℕ} (A B : BMat m) (i : Fin m) :
    (bmatMul A B) i = bvecMul (A i) B := by
  funext j; rfl

/-- Permutation matrix `P_σ ∈ B_m` with `(P_σ)_{i, j} = 1 ↔ σ(i) = j`. -/
def permMat {m : ℕ} (σ : Equiv.Perm (Fin m)) : BMat m :=
  fun i j => decide (σ i = j)

/-- `P ∈ S_m` iff `P` is a permutation matrix. -/
def IsPermMat {m : ℕ} (P : BMat m) : Prop :=
  ∃ σ : Equiv.Perm (Fin m), P = permMat σ

instance instDecidableIsPermMat {m : ℕ} (P : BMat m) : Decidable (IsPermMat P) := by
  unfold IsPermMat; infer_instance

lemma permMat_one {m : ℕ} : permMat (1 : Equiv.Perm (Fin m)) = bmatOne := by
  funext i j; rfl

lemma permMat_mul {m : ℕ} (σ τ : Equiv.Perm (Fin m)) :
    bmatMul (permMat σ) (permMat τ) = permMat (τ * σ) := by
  funext i j
  apply Bool.eq_iff_iff.mpr
  simp only [bmatMul_apply, permMat, decide_eq_true_eq]
  simp only [Equiv.Perm.mul_apply]
  constructor
  · rintro ⟨k, rfl, rfl⟩; rfl
  · rintro rfl; exact ⟨σ i, rfl, rfl⟩

lemma permMat_injective {m : ℕ} : Function.Injective (@permMat m) := by
  intro σ τ h
  ext i
  have hi := congrFun (congrFun h i) (σ i)
  simp only [permMat, decide_true] at hi
  exact congrArg Fin.val (of_decide_eq_true hi.symm).symm

lemma isPermMat_one {m : ℕ} : IsPermMat (@bmatOne m) :=
  ⟨1, permMat_one.symm⟩

lemma isPermMat_mul {m : ℕ} {P Q : BMat m} (hP : IsPermMat P) (hQ : IsPermMat Q) :
    IsPermMat (bmatMul P Q) := by
  rcases hP with ⟨σ, rfl⟩
  rcases hQ with ⟨τ, rfl⟩
  exact ⟨τ * σ, permMat_mul σ τ⟩

/-- **Monotone Permutation Uniqueness** (core of Lemma 1(3)):
if two permutation matrices satisfy `A ≤ B` entrywise, they are equal. -/
lemma permMat_eq_of_le {m : ℕ} {A B : BMat m} (hA : IsPermMat A) (hB : IsPermMat B)
    (hle : bmatLe A B) : A = B := by
  rcases hA with ⟨σ, rfl⟩
  rcases hB with ⟨τ, rfl⟩
  congr 1
  ext i
  have h1 : permMat σ i (σ i) = true := by simp [permMat]
  have h2 : permMat τ i (σ i) = true := hle i (σ i) h1
  exact congrArg Fin.val (of_decide_eq_true h2).symm

/-- The affine Boolean matrix monoid `ℳ_aff(B_m)` (`PROOF.md` §1):
`(c, A)` represents the block matrix `[[1, c^T], [0, A]] ∈ B_{m+1}`. -/
structure AffBMat (m : ℕ) where
  c : BVec m
  A : BMat m
  deriving DecidableEq

@[ext] lemma AffBMat.ext {m : ℕ} {M₁ M₂ : AffBMat m} (hc : M₁.c = M₂.c) (hA : M₁.A = M₂.A) :
    M₁ = M₂ := by
  cases M₁; cases M₂; cases hc; cases hA; rfl

instance instFintypeAffBMat (m : ℕ) : Fintype (AffBMat m) :=
  Fintype.ofEquiv (BVec m × BMat m)
    ⟨fun p => ⟨p.1, p.2⟩, fun M => (M.c, M.A), fun _ => rfl, fun _ => rfl⟩

instance instMonoidAffBMat (m : ℕ) : Monoid (AffBMat m) where
  mul M₁ M₂ := ⟨bvecOr M₂.c (bvecMul M₁.c M₂.A), bmatMul M₁.A M₂.A⟩
  one := ⟨bvecZero, bmatOne⟩
  mul_assoc M₁ M₂ M₃ := by
    apply AffBMat.ext
    · change bvecOr M₃.c (bvecMul (bvecOr M₂.c (bvecMul M₁.c M₂.A)) M₃.A) =
        bvecOr (bvecOr M₃.c (bvecMul M₂.c M₃.A)) (bvecMul M₁.c (bmatMul M₂.A M₃.A))
      rw [bvecMul_or, bvecMul_mul, bvecOr_assoc]
    · exact bmatMul_assoc M₁.A M₂.A M₃.A
  one_mul M := by
    apply AffBMat.ext
    · change bvecOr M.c (bvecMul bvecZero M.A) = M.c
      rw [bvecMul_zero_vec, bvecOr_zero_right]
    · exact bmatOne_mul M.A
  mul_one M := by
    apply AffBMat.ext
    · change bvecOr bvecZero (bvecMul M.c bmatOne) = M.c
      rw [bvecMul_one, bvecOr_zero_left]
    · exact bmatMul_one M.A

@[simp] lemma AffBMat.one_c {m : ℕ} : (1 : AffBMat m).c = bvecZero := rfl
@[simp] lemma AffBMat.one_A {m : ℕ} : (1 : AffBMat m).A = bmatOne := rfl
@[simp] lemma AffBMat.mul_c {m : ℕ} (M₁ M₂ : AffBMat m) :
    (M₁ * M₂).c = bvecOr M₂.c (bvecMul M₁.c M₂.A) := rfl
@[simp] lemma AffBMat.mul_A {m : ℕ} (M₁ M₂ : AffBMat m) :
    (M₁ * M₂).A = bmatMul M₁.A M₂.A := rfl

/-- Right affine action on row vectors: `(1, v^T) · [[1, c^T], [0, A]] = (1, c^T ∨ v^T A)`. -/
def AffBMat.act {m : ℕ} (v : BVec m) (M : AffBMat m) : BVec m :=
  bvecOr M.c (bvecMul v M.A)

@[simp] lemma AffBMat.act_one {m : ℕ} (v : BVec m) :
    AffBMat.act v (1 : AffBMat m) = v := by
  simp [AffBMat.act, bvecMul_one]

lemma AffBMat.act_mul {m : ℕ} (v : BVec m) (M₁ M₂ : AffBMat m) :
    AffBMat.act (AffBMat.act v M₁) M₂ = AffBMat.act v (M₁ * M₂) := by
  simp [AffBMat.act, bvecMul_or, bvecMul_mul, bvecOr_assoc]

lemma AffBMat.act_listProd {m : ℕ} (v : BVec m) (Ms : List (AffBMat m)) :
    Ms.foldl AffBMat.act v = AffBMat.act v Ms.prod := by
  induction Ms generalizing v with
  | nil => simp
  | cons M rest ih =>
    simp only [List.foldl_cons, List.prod_cons, ih, AffBMat.act_mul]

/-- Monoid homomorphism `π : ℳ_aff(B_m) → B_m`, projecting onto the linear block `A`. -/
def AffBMat.projHom (m : ℕ) : AffBMat m →* BMatM m where
  toFun M := ⟨M.A⟩
  map_one' := rfl
  map_mul' _ _ := rfl

lemma affBMat_listProd_A {m : ℕ} (Ms : List (AffBMat m)) :
    (Ms.prod).A = ((Ms.map (fun M => BMatM.mk M.A)).prod).val := by
  induction Ms with
  | nil => rfl
  | cons M rest ih => simp [ih]

/-- **Affine Product Expansion (`PROOF.md` §4, L95):**
`(∏_{t} [[1, c_t^T], [0, A_t]]).c = ⋁_{t} c_t^T · (∏_{s > t} A_s)`. -/
lemma affBMat_listProd_c {m : ℕ} (Ms : List (AffBMat m)) (j : Fin m) :
    (Ms.prod).c j = true ↔
      ∃ t : Fin Ms.length,
        bvecMul (Ms[t.1]'t.2).c (((Ms.drop (t.1 + 1)).map (fun M => BMatM.mk M.A)).prod).val j = true := by
  induction Ms with
  | nil => simp [bvecZero]
  | cons M rest ih =>
    simp only [List.prod_cons, AffBMat.mul_c, bvecOr_apply, Bool.or_eq_true, ih,
      affBMat_listProd_A]
    constructor
    · rintro (⟨t, ht⟩ | hM)
      · exact ⟨⟨t.1 + 1, Nat.succ_lt_succ t.2⟩, by simpa using ht⟩
      · exact ⟨⟨0, Nat.succ_pos _⟩, by simpa using hM⟩
    · rintro ⟨⟨t, ht⟩, hval⟩
      cases t with
      | zero => exact Or.inr (by simpa using hval)
      | succ t' => exact Or.inl ⟨⟨t', Nat.lt_of_succ_lt_succ ht⟩, by simpa using hval⟩

end BooleanMatrices

/-! ## Section 2: Lemma 2 — Two-Sided Ideal `B_m \ S_m`, `ℐ_m`, and Finite Monoids `N_m`, `ℐ_m^1` -/

section Lemma2Ideal

/-- **Lemma 2 (`PROOF.md` §2):** For every `m`, `A * B ∈ S_m ↔ A ∈ S_m ∧ B ∈ S_m`.
Equivalently, `B_m \ S_m` is a two-sided ideal of `B_m`. -/
theorem lemma2_mul_isPermMat_iff {m : ℕ} (A B : BMat m) :
    IsPermMat (bmatMul A B) ↔ IsPermMat A ∧ IsPermMat B := by
  constructor
  · rintro ⟨σ, hAB⟩
    -- Every unit basis vector `e_j` is join-irreducible, so it must already appear as a row of `B`.
    have hrow : ∀ j : Fin m, ∃ r : Fin m, ∀ k : Fin m, B r k = decide (j = k) := by
      intro j
      have h1 : bmatMul A B (σ.symm j) j = true := by
        rw [hAB]; simp [permMat]
      rw [bmatMul_apply] at h1
      rcases h1 with ⟨r, har, hbrj⟩
      refine ⟨r, fun k => ?_⟩
      by_cases hjk : j = k
      · subst hjk; simpa using hbrj
      · simp only [decide_eq_false hjk]
        cases hbrk : B r k
        · rfl
        · exfalso
          have h2 : bmatMul A B (σ.symm j) k = true := (bmatMul_apply A B _ _).mpr ⟨r, har, hbrk⟩
          rw [hAB] at h2
          simp only [permMat, Equiv.apply_symm_apply, decide_eq_true_eq] at h2
          exact hjk h2
    choose f hf using hrow
    have hf_inj : Function.Injective f := by
      intro j₁ j₂ hEq
      have h1 : B (f j₁) j₁ = true := by rw [hf j₁]; simp
      rw [hEq, hf j₂] at h1
      exact (of_decide_eq_true h1).symm
    have hf_bij : Function.Bijective f := (Finite.injective_iff_bijective).mp hf_inj
    let τ : Equiv.Perm (Fin m) := (Equiv.ofBijective f hf_bij).symm
    have hB_eq : B = permMat τ := by
      funext i k
      have hfi : f (τ i) = i := (Equiv.ofBijective f hf_bij).apply_symm_apply i
      calc B i k = B (f (τ i)) k := by rw [hfi]
        _ = decide (τ i = k) := hf (τ i) k
        _ = permMat τ i k := rfl
    have hA_eq : A = permMat (τ⁻¹ * σ) := by
      calc A = bmatMul A bmatOne := (bmatMul_one A).symm
        _ = bmatMul A (bmatMul (permMat τ) (permMat τ⁻¹)) := by
            rw [permMat_mul, inv_mul_cancel, permMat_one]
        _ = bmatMul (bmatMul A B) (permMat τ⁻¹) := by rw [← hB_eq, bmatMul_assoc]
        _ = bmatMul (permMat σ) (permMat τ⁻¹) := by rw [hAB]
        _ = permMat (τ⁻¹ * σ) := permMat_mul σ τ⁻¹
    exact ⟨⟨τ⁻¹ * σ, hA_eq⟩, ⟨τ, hB_eq⟩⟩
  · rintro ⟨hA, hB⟩; exact isPermMat_mul hA hB

/-- `B_m \ S_m` is closed under left and right multiplication by arbitrary matrices in `B_m`. -/
lemma idealBMat_twoSided {m : ℕ} {A : BMat m} (hA : ¬ IsPermMat A) (X : BMat m) :
    ¬ IsPermMat (bmatMul A X) ∧ ¬ IsPermMat (bmatMul X A) :=
  ⟨fun h => hA ((lemma2_mul_isPermMat_iff A X).mp h).1,
   fun h => hA ((lemma2_mul_isPermMat_iff X A).mp h).2⟩

/-- `ℐ_m = {(c, A) : A ∈ B_m \ S_m}` is a two-sided ideal of `ℳ_aff(B_m)`. -/
lemma affIdeal_twoSided {m : ℕ} {M : AffBMat m} (hM : ¬ IsPermMat M.A) (X : AffBMat m) :
    ¬ IsPermMat (M * X).A ∧ ¬ IsPermMat (X * M).A :=
  idealBMat_twoSided hM X.A

/-- The finite monoid `N_m := (B_m \ S_m)^1` (`PROOF.md` §4). -/
def NMonoid (m : ℕ) := { A : BMatM m // ¬ IsPermMat A.val ∨ A = 1 }

instance instDecidableEqNMonoid (m : ℕ) : DecidableEq (NMonoid m) :=
  Subtype.instDecidableEq

instance instFintypeNMonoid (m : ℕ) : Fintype (NMonoid m) := by
  unfold NMonoid; infer_instance

instance instMonoidNMonoid (m : ℕ) : Monoid (NMonoid m) where
  mul A B := ⟨A.1 * B.1, by
    rcases A.2 with hA | hA1
    · exact Or.inl (idealBMat_twoSided hA B.1.val).1
    · rw [hA1, one_mul]; exact B.2⟩
  one := ⟨1, Or.inr rfl⟩
  mul_assoc A B C := Subtype.ext (mul_assoc A.1 B.1 C.1)
  one_mul A := Subtype.ext (one_mul A.1)
  mul_one A := Subtype.ext (mul_one A.1)

/-- The finite monoid `ℐ_m^1 := ℐ_m ∪ {I_{m+1}}` (`PROOF.md` §2). -/
def AffIdealOne (m : ℕ) := { M : AffBMat m // ¬ IsPermMat M.A ∨ M = 1 }

instance instDecidableEqAffIdealOne (m : ℕ) : DecidableEq (AffIdealOne m) :=
  Subtype.instDecidableEq

instance instFintypeAffIdealOne (m : ℕ) : Fintype (AffIdealOne m) := by
  unfold AffIdealOne; infer_instance

instance instMonoidAffIdealOne (m : ℕ) : Monoid (AffIdealOne m) where
  mul M₁ M₂ := ⟨M₁.1 * M₂.1, by
    rcases M₁.2 with h1 | h1
    · exact Or.inl (affIdeal_twoSided h1 M₂.1).1
    · rw [h1, one_mul]; exact M₂.2⟩
  one := ⟨1, Or.inr rfl⟩
  mul_assoc M₁ M₂ M₃ := Subtype.ext (mul_assoc M₁.1 M₂.1 M₃.1)
  one_mul M := Subtype.ext (one_mul M.1)
  mul_one M := Subtype.ext (mul_one M.1)

/-- Monoid projection `ℐ_m^1 →* N_m`. -/
def AffIdealOne.projHom (m : ℕ) : AffIdealOne m →* NMonoid m where
  toFun M := ⟨⟨M.1.A⟩, by
    rcases M.2 with h | h
    · exact Or.inl h
    · rw [h]; exact Or.inr rfl⟩
  map_one' := rfl
  map_mul' _ _ := rfl

/-- The `ℋ`-class (unit group) of the identity `1` in `ℐ_m^1` is the trivial singleton `{1}`. -/
lemma affIdealOne_one_hClass {m : ℕ} {M N : AffIdealOne m} (hMN : M * N = 1) : M = 1 := by
  rcases M.2 with hM | h1
  · exfalso
    have hA : bmatMul M.1.A N.1.A = bmatOne := congrArg (fun X : AffIdealOne m => X.1.A) hMN
    exact (idealBMat_twoSided hM N.1.A).1 (hA.symm ▸ isPermMat_one)
  · exact Subtype.ext h1

/-- The `ℋ`-class (unit group) of the identity `1` in `N_m` is `{1}`. -/
lemma nMonoid_one_hClass {m : ℕ} {A B : NMonoid m} (hAB : A * B = 1) : A = 1 := by
  rcases A.2 with hA | h1
  · exfalso
    have hval : bmatMul A.1.val B.1.val = bmatOne := congrArg (fun X : NMonoid m => X.1.val) hAB
    exact (idealBMat_twoSided hA B.1.val).1 (hval.symm ▸ isPermMat_one)
  · exact Subtype.ext h1

/-- Exact cardinality sanity checks at `m = 3` (`|B_3| = 512`, `|S_3| = 6`, `|N_3| = 507`, `|ℐ_3^1| = 4049`). -/
lemma card_bmat3 : Fintype.card (BMatM 3) = 512 := by
  have h1 : Fintype.card (BMatM 3) = Fintype.card (BMat 3) :=
    Fintype.card_congr ⟨BMatM.val, BMatM.mk, fun _ => rfl, fun _ => rfl⟩
  rw [h1]; simp

lemma card_perm3 : Fintype.card (Equiv.Perm (Fin 3)) = 6 := by
  rw [Fintype.card_perm, Fintype.card_fin]; decide

lemma card_NMonoid3 : Fintype.card (NMonoid 3) = 507 := by
  -- Count elements of `BMatM 3` NOT in `NMonoid 3`: exactly the 5 non-identity permutations in `S_3`.
  let P : BMatM 3 → Prop := fun A => ¬ IsPermMat A.val ∨ A = 1
  have hsplit := Fintype.card_subtype_compl P
  have hnotP : Fintype.card { A : BMatM 3 // ¬ P A } = 5 := by
    let e : { σ : Equiv.Perm (Fin 3) // σ ≠ 1 } ≃ { A : BMatM 3 // ¬ P A } :=
      { toFun := fun ⟨σ, hσ⟩ => ⟨⟨permMat σ⟩, by
          simp only [P, not_or, not_not]
          refine ⟨⟨σ, rfl⟩, fun h => hσ (permMat_injective ?_)⟩
          have hv := congrArg BMatM.val h
          exact hv.trans permMat_one.symm⟩
        invFun := fun ⟨A, hA⟩ =>
          have hP' : IsPermMat A.val ∧ A ≠ 1 := by simpa [P, not_or] using hA
          ⟨Classical.choose hP'.1, fun hσ => hP'.2 (BMatM.ext (by
            rw [Classical.choose_spec hP'.1, hσ, permMat_one]; rfl))⟩
        left_inv := fun ⟨σ, hσ⟩ => by
          apply Subtype.ext
          have hP' : IsPermMat (permMat σ) ∧ BMatM.mk (permMat σ) ≠ 1 := by
            refine ⟨⟨σ, rfl⟩, fun h => hσ (permMat_injective ?_)⟩
            exact (congrArg BMatM.val h).trans permMat_one.symm
          exact permMat_injective (Classical.choose_spec hP'.1).symm
        right_inv := fun ⟨A, hA⟩ => by
          apply Subtype.ext; apply BMatM.ext
          have hP' : IsPermMat A.val ∧ A ≠ 1 := by simpa [P, not_or] using hA
          exact (Classical.choose_spec hP'.1).symm }
    rw [← Fintype.card_congr e]
    have hcomp := Fintype.card_subtype_compl (fun σ : Equiv.Perm (Fin 3) => σ = 1)
    have h1 : Fintype.card { σ : Equiv.Perm (Fin 3) // σ = 1 } = 1 := Fintype.card_unique
    rw [card_perm3] at hcomp
    have h2 : Fintype.card { σ : Equiv.Perm (Fin 3) // ¬ (σ = 1) } = 5 := by omega
    exact h2
  have htot := card_bmat3
  change Fintype.card { A : BMatM 3 // P A } = 507
  omega

lemma card_AffIdealOne3 : Fintype.card (AffIdealOne 3) = 4049 := by
  -- `AffIdealOne 3 ≃ ({A : BMatM 3 // ¬ IsPermMat A.val} × BVec 3) ⊕ Unit`
  let e : ({ A : BMatM 3 // ¬ IsPermMat A.val } × BVec 3) ⊕ Unit ≃ AffIdealOne 3 :=
    { toFun := fun x => match x with
        | Sum.inl (⟨A, hA⟩, c) => ⟨⟨c, A.val⟩, Or.inl hA⟩
        | Sum.inr () => ⟨1, Or.inr rfl⟩
      invFun := fun ⟨M, hM⟩ =>
        if h : IsPermMat M.A then Sum.inr ()
        else Sum.inl (⟨⟨M.A⟩, h⟩, M.c)
      left_inv := fun x => by
        rcases x with ⟨⟨A, hA⟩, c⟩ | ⟨⟩
        · simp [hA]
        · simp [isPermMat_one]
      right_inv := fun ⟨M, hM⟩ => by
        by_cases h : IsPermMat M.A
        · rcases hM with hnot | rfl
          · exact (hnot h).elim
          · simp only [h, ↓reduceDIte]; rfl
        · simp only [h, ↓reduceDIte]; rfl }
  rw [← Fintype.card_congr e, Fintype.card_sum, Fintype.card_prod, Fintype.card_unit]
  have hvec : Fintype.card (BVec 3) = 8 := by simp
  have hideal : Fintype.card { A : BMatM 3 // ¬ IsPermMat A.val } = 506 := by
    let eS : Equiv.Perm (Fin 3) ≃ { A : BMatM 3 // IsPermMat A.val } :=
      { toFun := fun σ => ⟨⟨permMat σ⟩, ⟨σ, rfl⟩⟩
        invFun := fun ⟨A, hA⟩ => Classical.choose hA
        left_inv := fun σ => permMat_injective (Classical.choose_spec (⟨σ, rfl⟩ : IsPermMat (permMat σ))).symm
        right_inv := fun ⟨A, hA⟩ => Subtype.ext (BMatM.ext (Classical.choose_spec hA).symm) }
    have hS : Fintype.card { A : BMatM 3 // IsPermMat A.val } = 6 := by
      rw [← Fintype.card_congr eS, card_perm3]
    have hcomp := Fintype.card_subtype_compl (fun A : BMatM 3 => IsPermMat A.val)
    rw [card_bmat3] at hcomp
    omega
  rw [hideal, hvec]

end Lemma2Ideal

/-! ## Section 3: Lemma 3 — Antichain Idempotent Theorem and Subgroup Classifications -/

section Lemma3Subgroups

/-- A subgroup `G` of a semigroup/monoid `S` (in the Krohn–Rhodes / Green's `ℋ`-class sense):
a nonempty subset `carrier ⊆ S` with an idempotent identity `e ∈ carrier` forming a group
under `S`'s multiplication. Note `e` need NOT equal `1_S`. -/
structure MonoidSubgroup (S : Type*) [Semigroup S] where
  carrier : Set S
  e : S
  e_mem : e ∈ carrier
  mul_mem : ∀ {a b}, a ∈ carrier → b ∈ carrier → a * b ∈ carrier
  e_mul : ∀ {a}, a ∈ carrier → e * a = a
  mul_e : ∀ {a}, a ∈ carrier → a * e = a
  exists_inv : ∀ {a}, a ∈ carrier → ∃ b ∈ carrier, a * b = e ∧ b * a = e

namespace MonoidSubgroup

variable {S : Type*} [Semigroup S] (G : MonoidSubgroup S)

lemma e_idem : G.e * G.e = G.e := G.e_mul G.e_mem

noncomputable instance instGroupCarrier : Group G.carrier where
  mul a b := ⟨a.1 * b.1, G.mul_mem a.2 b.2⟩
  one := ⟨G.e, G.e_mem⟩
  inv a := ⟨Classical.choose (G.exists_inv a.2), (Classical.choose_spec (G.exists_inv a.2)).1⟩
  mul_assoc a b c := Subtype.ext (mul_assoc a.1 b.1 c.1)
  one_mul a := Subtype.ext (G.e_mul a.2)
  mul_one a := Subtype.ext (G.mul_e a.2)
  inv_mul_cancel a := Subtype.ext (Classical.choose_spec (G.exists_inv a.2)).2.2

noncomputable instance instFintypeCarrier [Fintype S] : Fintype G.carrier := by
  classical exact Fintype.ofFinite G.carrier

@[simp] lemma carrier_one_val : (1 : G.carrier).1 = G.e := rfl
@[simp] lemma carrier_mul_val (a b : G.carrier) : (a * b).1 = a.1 * b.1 := rfl

lemma eq_e_of_idem {a : S} (ha : a ∈ G.carrier) (hidem : a * a = a) : a = G.e := by
  have h1 : (⟨a, ha⟩ : G.carrier) * ⟨a, ha⟩ = ⟨a, ha⟩ * 1 := by
    rw [mul_one]; exact Subtype.ext hidem
  exact congrArg Subtype.val (mul_left_cancel h1)

end MonoidSubgroup

namespace MonoidSubgroup

/-- Push a `MonoidSubgroup` forward along a monoid homomorphism `f : S →* T`. -/
def map {S T : Type*} [Monoid S] [Monoid T] (f : S →* T) (G : MonoidSubgroup S) :
    MonoidSubgroup T where
  carrier := f '' G.carrier
  e := f G.e
  e_mem := ⟨G.e, G.e_mem, rfl⟩
  mul_mem := by
    rintro _ _ ⟨a, ha, rfl⟩ ⟨b, hb, rfl⟩
    exact ⟨a * b, G.mul_mem ha hb, map_mul f a b⟩
  e_mul := by
    rintro _ ⟨a, ha, rfl⟩
    rw [← map_mul, G.e_mul ha]
  mul_e := by
    rintro _ ⟨a, ha, rfl⟩
    rw [← map_mul, G.mul_e ha]
  exists_inv := by
    rintro _ ⟨a, ha, rfl⟩
    rcases G.exists_inv ha with ⟨b, hb, hab, hba⟩
    exact ⟨f b, ⟨b, hb, rfl⟩, by rw [← map_mul, hab], by rw [← map_mul, hba]⟩

/-- Induced group homomorphism `G.carrier →* (G.map f).carrier`. -/
def mapHom {S T : Type*} [Monoid S] [Monoid T] (f : S →* T) (G : MonoidSubgroup S) :
    G.carrier →* (G.map f).carrier where
  toFun a := ⟨f a.1, ⟨a.1, a.2, rfl⟩⟩
  map_one' := rfl
  map_mul' a b := Subtype.ext (map_mul f a.1 b.1)

end MonoidSubgroup

/-- **Lemma 3(1) (`PROOF.md` §2):** For every `m` and every subgroup `G` of `ℳ_aff(B_m)`,
the linear projection `π|_G : G → B_m` is injective. -/
theorem lemma3_1_proj_injective {m : ℕ} (G : MonoidSubgroup (AffBMat m)) :
    Function.Injective (fun a : G.carrier => a.1.A) := by
  intro a b hAB
  dsimp only at hAB
  -- Let `g = a * b⁻¹ ∈ G`; then `g.A = G.e.A`, so `g` is idempotent and hence `g = 1`.
  let g : G.carrier := a * b⁻¹
  have hgA : g.1.A = G.e.A := by
    have hbb : (b * b⁻¹).1.A = G.e.A := by rw [mul_inv_cancel]; rfl
    change bmatMul a.1.A (b⁻¹).1.A = G.e.A
    rw [hAB]
    exact hbb
  -- From `G.e * G.e = G.e`, we get `G.e.c * G.e.A ≤ G.e.c`.
  have he_le : bvecLe (bvecMul G.e.c G.e.A) G.e.c := by
    have he2 : (G.e * G.e).c = G.e.c := congrArg AffBMat.c G.e_idem
    rw [AffBMat.mul_c] at he2
    intro k hk
    rw [← he2]
    exact bvecLe_or_right G.e.c (bvecMul G.e.c G.e.A) k hk
  -- From `g = G.e * g * G.e`, we get `g.c = G.e.c ∨ g.c * G.e.A`.
  have hg_c : g.1.c = bvecOr G.e.c (bvecMul g.1.c G.e.A) := by
    have hege : G.e * g.1 * G.e = g.1 := by rw [G.e_mul g.2, G.mul_e g.2]
    have hc := congrArg AffBMat.c hege
    simp only [AffBMat.mul_c, hgA, bvecMul_or, bvecMul_mul] at hc
    have heA2 : bmatMul G.e.A G.e.A = G.e.A := congrArg AffBMat.A G.e_idem
    rw [heA2] at hc
    -- `G.e.c ∨ (g.c * G.e.A ∨ G.e.c * G.e.A) = G.e.c ∨ g.c * G.e.A` since `G.e.c * G.e.A ≤ G.e.c`
    have hsimp : bvecOr G.e.c (bvecOr (bvecMul g.1.c G.e.A) (bvecMul G.e.c G.e.A)) =
        bvecOr G.e.c (bvecMul g.1.c G.e.A) := by
      rw [bvecOr_comm (bvecMul g.1.c G.e.A), ← bvecOr_assoc, bvecOr_eq_left_of_le he_le]
    rw [hsimp] at hc
    exact hc.symm
  -- Hence `g * g = g`!
  have hg_idem : g.1 * g.1 = g.1 := by
    apply AffBMat.ext
    · simp only [AffBMat.mul_c, hgA]
      calc bvecOr g.1.c (bvecMul g.1.c G.e.A)
          = bvecOr (bvecOr G.e.c (bvecMul g.1.c G.e.A)) (bvecMul g.1.c G.e.A) := by rw [← hg_c]
        _ = bvecOr G.e.c (bvecOr (bvecMul g.1.c G.e.A) (bvecMul g.1.c G.e.A)) := bvecOr_assoc ..
        _ = bvecOr G.e.c (bvecMul g.1.c G.e.A) := by rw [bvecOr_self]
        _ = g.1.c := hg_c.symm
    · simp only [AffBMat.mul_A, hgA]
      exact congrArg AffBMat.A G.e_idem
  have hg_one : g = 1 := Subtype.ext (G.eq_e_of_idem g.2 hg_idem)
  exact mul_inv_eq_one.mp hg_one

/-- Boolean row-space `R(E) = {u · E : u ∈ {0, 1}^m}` of a matrix `E ∈ B_m`. -/
def rowSpace {m : ℕ} (E : BMat m) : Set (BVec m) :=
  { v | ∃ u : BVec m, v = bvecMul u E }

lemma mem_rowSpace_iff_of_idem {m : ℕ} {E : BMat m} (hE : bmatMul E E = E) (v : BVec m) :
    v ∈ rowSpace E ↔ bvecMul v E = v := by
  constructor
  · rintro ⟨u, rfl⟩; rw [bvecMul_mul, hE]
  · intro hv; exact ⟨v, hv.symm⟩

lemma row_mem_rowSpace {m : ℕ} (E : BMat m) (i : Fin m) : E i ∈ rowSpace E :=
  ⟨basisVec i, (bvecMul_basisVec i E).symm⟩

lemma bvecOr_mem_rowSpace {m : ℕ} {E : BMat m} {u v : BVec m}
    (hu : u ∈ rowSpace E) (hv : v ∈ rowSpace E) : bvecOr u v ∈ rowSpace E := by
  rcases hu with ⟨a, rfl⟩
  rcases hv with ⟨b, rfl⟩
  exact ⟨bvecOr a b, (bvecMul_or a b E).symm⟩

lemma bvecZero_mem_rowSpace {m : ℕ} (E : BMat m) : bvecZero ∈ rowSpace E :=
  ⟨bvecZero, (bvecMul_zero_vec E).symm⟩

lemma bvecFinsetOr_mem_rowSpace {α : Type*} {m : ℕ} {E : BMat m} (S : Finset α)
    (f : α → BVec m) (hf : ∀ x ∈ S, f x ∈ rowSpace E) : bvecFinsetOr S f ∈ rowSpace E := by
  classical
  induction S using Finset.induction_on with
  | empty => simp [bvecZero_mem_rowSpace]
  | insert a s has ih =>
    rw [bvecFinsetOr_insert]
    exact bvecOr_mem_rowSpace (hf a (Finset.mem_insert_self a s))
      (ih (fun x hx => hf x (Finset.mem_insert_of_mem hx)))

/-- Non-zero join-irreducible elements `J(R(E))` of the row-space `(R(E), ∨)`. -/
def IsJoinIrred {m : ℕ} (E : BMat m) (x : BVec m) : Prop :=
  x ∈ rowSpace E ∧ x ≠ bvecZero ∧
  ∀ a b : BVec m, a ∈ rowSpace E → b ∈ rowSpace E → bvecOr a b = x → a = x ∨ b = x

noncomputable def joinIrred {m : ℕ} (E : BMat m) : Finset (BVec m) := by
  classical exact Finset.univ.filter (fun x => IsJoinIrred E x)

lemma mem_joinIrred {m : ℕ} {E : BMat m} {x : BVec m} :
    x ∈ joinIrred E ↔ IsJoinIrred E x := by
  classical simp [joinIrred]

/-- If a join-irreducible `x ∈ J(R(E))` equals a finite OR of elements in `R(E)`,
then `x` equals one of the summands. -/
lemma eq_of_bvecFinsetOr_eq_joinIrred {α : Type*} {m : ℕ} {E : BMat m} {x : BVec m}
    (hx : IsJoinIrred E x) (S : Finset α) (f : α → BVec m)
    (hf : ∀ a ∈ S, f a ∈ rowSpace E) (hEq : bvecFinsetOr S f = x) :
    ∃ a ∈ S, f a = x := by
  classical
  induction S using Finset.induction_on with
  | empty =>
    rw [bvecFinsetOr_empty] at hEq
    exact (hx.2.1 hEq.symm).elim
  | insert a s has ih =>
    rw [bvecFinsetOr_insert] at hEq
    have hfa : f a ∈ rowSpace E := hf a (Finset.mem_insert_self a s)
    have hfs : bvecFinsetOr s f ∈ rowSpace E :=
      bvecFinsetOr_mem_rowSpace s f (fun y hy => hf y (Finset.mem_insert_of_mem hy))
    rcases hx.2.2 (f a) (bvecFinsetOr s f) hfa hfs hEq with h1 | h2
    · exact ⟨a, Finset.mem_insert_self a s, h1⟩
    · rcases ih (fun y hy => hf y (Finset.mem_insert_of_mem hy)) h2 with ⟨b, hbs, hfb⟩
      exact ⟨b, Finset.mem_insert_of_mem hbs, hfb⟩

/-- Every join-irreducible element of `R(E)` is one of the rows of `E`. -/
lemma joinIrred_subset_rows {m : ℕ} (E : BMat m) {x : BVec m} (hx : IsJoinIrred E x) :
    ∃ i : Fin m, E i = x := by
  rcases hx.1 with ⟨u, rfl⟩
  let S : Finset (Fin m) := Finset.univ.filter (fun i => u i = true)
  have hEq : bvecFinsetOr S (fun i => E i) = bvecMul u E := by
    funext j
    apply Bool.eq_iff_iff.mpr
    simp only [bvecFinsetOr_apply, bvecMul_apply, S, Finset.mem_filter, Finset.mem_univ, true_and]
  rcases eq_of_bvecFinsetOr_eq_joinIrred hx S (fun i => E i) (fun i _ => row_mem_rowSpace E i) hEq
    with ⟨i, _, hi⟩
  exact ⟨i, hi⟩

lemma card_joinIrred_le {m : ℕ} (E : BMat m) : (joinIrred E).card ≤ m := by
  have hsub : joinIrred E ⊆ Finset.univ.image (fun i : Fin m => E i) := by
    intro x hx
    rcases joinIrred_subset_rows E (mem_joinIrred.mp hx) with ⟨i, hi⟩
    exact Finset.mem_image.mpr ⟨i, Finset.mem_univ i, hi⟩
  calc (joinIrred E).card ≤ (Finset.univ.image (fun i : Fin m => E i)).card := Finset.card_le_card hsub
    _ ≤ (Finset.univ : Finset (Fin m)).card := Finset.card_image_le
    _ = m := Fintype.card_fin m

/-- Every element `v ∈ R(E)` is the OR of all join-irreducible elements `x ∈ J(R(E))` with `x ≤ v`. -/
lemma rowSpace_eq_finsetOr_joinIrred {m : ℕ} (E : BMat m) :
    ∀ v : BVec m, v ∈ rowSpace E →
      v = bvecFinsetOr ((joinIrred E).filter (fun x => bvecLe x v)) id := by
  suffices ∀ w : ℕ, ∀ v : BVec m, bvecWeight v ≤ w → v ∈ rowSpace E →
      v = bvecFinsetOr ((joinIrred E).filter (fun x => bvecLe x v)) id by
    intro v hv; exact this (bvecWeight v) v le_rfl hv
  intro w
  induction w with
  | zero =>
    intro v hw _
    have hv0 : v = bvecZero := by
      funext k
      cases hvk : v k
      · rfl
      · exfalso
        have hpos : 0 < bvecWeight v := Finset.card_pos.mpr ⟨k, by simp [hvk]⟩
        omega
    subst hv0
    funext k
    symm
    simp only [bvecZero, bvecFinsetOr, decide_eq_false_iff_not, not_exists, not_and]
    intro x hx hxk
    rw [Finset.mem_filter] at hx
    exact absurd (hx.2 k hxk) (by simp [bvecZero])
  | succ w ih =>
    intro v hw hv
    by_cases hv0 : v = bvecZero
    · subst hv0
      exact ih bvecZero (by simp [bvecWeight, bvecZero]) hv
    · by_cases hj : IsJoinIrred E v
      · apply bvecLe_antisymm
        · intro k hk
          rw [bvecFinsetOr_apply]
          exact ⟨v, Finset.mem_filter.mpr ⟨mem_joinIrred.mpr hj, bvecLe_refl v⟩, hk⟩
        · intro k hk
          rw [bvecFinsetOr_apply] at hk
          rcases hk with ⟨x, hx, hxk⟩
          exact (Finset.mem_filter.mp hx).2 k hxk
      · -- `v ≠ 0` is reducible in `R(E)`, so `v = a ∨ b` with strictly smaller weights
        have hred : ∃ a b : BVec m, a ∈ rowSpace E ∧ b ∈ rowSpace E ∧
            bvecOr a b = v ∧ a ≠ v ∧ b ≠ v := by
          unfold IsJoinIrred at hj
          push Not at hj
          exact hj hv hv0
        rcases hred with ⟨a, b, ha, hb, hab, hane, hbne⟩
        have hale : bvecLe a v := hab ▸ bvecLe_or_left a b
        have hble : bvecLe b v := hab ▸ bvecLe_or_right a b
        have hwa : bvecWeight a ≤ w := Nat.lt_succ_iff.mp (lt_of_lt_of_le (bvecWeight_lt_of_le_ne hale hane) hw)
        have hwb : bvecWeight b ≤ w := Nat.lt_succ_iff.mp (lt_of_lt_of_le (bvecWeight_lt_of_le_ne hble hbne) hw)
        have iha := ih a hwa ha
        have ihb := ih b hwb hb
        apply bvecLe_antisymm
        · intro k hk
          rw [← hab, bvecOr_apply, Bool.or_eq_true] at hk
          rcases hk with hka | hkb
          · rw [iha, bvecFinsetOr_apply] at hka
            rcases hka with ⟨x, hx, hxk⟩
            rw [Finset.mem_filter] at hx
            rw [bvecFinsetOr_apply]
            exact ⟨x, Finset.mem_filter.mpr ⟨hx.1, bvecLe_trans hx.2 hale⟩, hxk⟩
          · rw [ihb, bvecFinsetOr_apply] at hkb
            rcases hkb with ⟨x, hx, hxk⟩
            rw [Finset.mem_filter] at hx
            rw [bvecFinsetOr_apply]
            exact ⟨x, Finset.mem_filter.mpr ⟨hx.1, bvecLe_trans hx.2 hble⟩, hxk⟩
        · intro k hk
          rw [bvecFinsetOr_apply] at hk
          rcases hk with ⟨x, hx, hxk⟩
          exact (Finset.mem_filter.mp hx).2 k hxk

/-- Right-multiplication by an element `g` of a subgroup `H ≤ B_m` with identity `E`
preserves `J(R(E))` and its partial order `≤`. -/
lemma bvecMul_mem_joinIrred {m : ℕ} (H : MonoidSubgroup (BMatM m)) (g : H.carrier)
    {x : BVec m} (hx : IsJoinIrred H.e.val x) : IsJoinIrred H.e.val (bvecMul x g.1.val) := by
  have hgE : bmatMul g.1.val H.e.val = g.1.val := congrArg BMatM.val (H.mul_e g.2)
  have hEg : bmatMul H.e.val g.1.val = g.1.val := congrArg BMatM.val (H.e_mul g.2)
  have hgginv : bmatMul g.1.val (g⁻¹).1.val = H.e.val := by
    have h : (g * g⁻¹).1.val = H.e.val := by rw [mul_inv_cancel]; rfl
    exact h
  have hginvg : bmatMul (g⁻¹).1.val g.1.val = H.e.val := by
    have h : (g⁻¹ * g).1.val = H.e.val := by rw [inv_mul_cancel]; rfl
    exact h
  have hE2 : bmatMul H.e.val H.e.val = H.e.val := congrArg BMatM.val H.e_idem
  have hxE : bvecMul x H.e.val = x := (mem_rowSpace_iff_of_idem hE2 x).mp hx.1
  have hback : bvecMul (bvecMul x g.1.val) (g⁻¹).1.val = x := by
    rw [bvecMul_mul, hgginv, hxE]
  refine ⟨?_, ?_, ?_⟩
  · exact (mem_rowSpace_iff_of_idem hE2 _).mpr (by rw [bvecMul_mul, hgE])
  · intro h0; rw [h0, bvecMul_zero_vec] at hback; exact hx.2.1 hback.symm
  · intro a b ha hb hab
    have haE : bvecMul a H.e.val = a := (mem_rowSpace_iff_of_idem hE2 a).mp ha
    have hbE : bvecMul b H.e.val = b := (mem_rowSpace_iff_of_idem hE2 b).mp hb
    have ha' : bvecMul a (g⁻¹).1.val ∈ rowSpace H.e.val :=
      (mem_rowSpace_iff_of_idem hE2 _).mpr (by rw [bvecMul_mul]; exact congrArg (bvecMul a) (congrArg BMatM.val (H.mul_e (g⁻¹).2)))
    have hb' : bvecMul b (g⁻¹).1.val ∈ rowSpace H.e.val :=
      (mem_rowSpace_iff_of_idem hE2 _).mpr (by rw [bvecMul_mul]; exact congrArg (bvecMul b) (congrArg BMatM.val (H.mul_e (g⁻¹).2)))
    have hab' : bvecOr (bvecMul a (g⁻¹).1.val) (bvecMul b (g⁻¹).1.val) = x := by
      rw [← bvecMul_or, hab, hback]
    rcases hx.2.2 _ _ ha' hb' hab' with h1 | h2
    · left
      calc a = bvecMul a H.e.val := haE.symm
        _ = bvecMul (bvecMul a (g⁻¹).1.val) g.1.val := by rw [bvecMul_mul, hginvg]
        _ = bvecMul x g.1.val := by rw [h1]
    · right
      calc b = bvecMul b H.e.val := hbE.symm
        _ = bvecMul (bvecMul b (g⁻¹).1.val) g.1.val := by rw [bvecMul_mul, hginvg]
        _ = bvecMul x g.1.val := by rw [h2]

/-- The permutation of `J(R(E))` induced by right-multiplication by `g⁻¹` (chosen as `g⁻¹` so
that `g ↦ perm(g)` is a genuine covariant group homomorphism `H →* Equiv.Perm J(R(E))`). -/
noncomputable def subgroupPermOnJoinIrred {m : ℕ} (H : MonoidSubgroup (BMatM m)) (g : H.carrier) :
    Equiv.Perm { x : BVec m // x ∈ joinIrred H.e.val } where
  toFun x := ⟨bvecMul x.1 (g⁻¹).1.val, mem_joinIrred.mpr (bvecMul_mem_joinIrred H g⁻¹ (mem_joinIrred.mp x.2))⟩
  invFun x := ⟨bvecMul x.1 g.1.val, mem_joinIrred.mpr (bvecMul_mem_joinIrred H g (mem_joinIrred.mp x.2))⟩
  left_inv x := by
    apply Subtype.ext; dsimp only
    have hE2 : bmatMul H.e.val H.e.val = H.e.val := congrArg BMatM.val H.e_idem
    have hginvg : bmatMul (g⁻¹).1.val g.1.val = H.e.val := by
      have h : (g⁻¹ * g).1.val = H.e.val := by rw [inv_mul_cancel]; rfl
      exact h
    rw [bvecMul_mul, hginvg]
    exact (mem_rowSpace_iff_of_idem hE2 x.1).mp (mem_joinIrred.mp x.2).1
  right_inv x := by
    apply Subtype.ext; dsimp only
    have hE2 : bmatMul H.e.val H.e.val = H.e.val := congrArg BMatM.val H.e_idem
    have hgginv : bmatMul g.1.val (g⁻¹).1.val = H.e.val := by
      have h : (g * g⁻¹).1.val = H.e.val := by rw [mul_inv_cancel]; rfl
      exact h
    rw [bvecMul_mul, hgginv]
    exact (mem_rowSpace_iff_of_idem hE2 x.1).mp (mem_joinIrred.mp x.2).1

/-- Group homomorphism `H →* Equiv.Perm J(R(E))`. -/
noncomputable def subgroupActionHom {m : ℕ} (H : MonoidSubgroup (BMatM m)) :
    H.carrier →* Equiv.Perm { x : BVec m // x ∈ joinIrred H.e.val } where
  toFun := subgroupPermOnJoinIrred H
  map_one' := by
    ext x k
    have hE2 : bmatMul H.e.val H.e.val = H.e.val := congrArg BMatM.val H.e_idem
    have h1 : (1⁻¹ : H.carrier).1.val = H.e.val := by simp
    change bvecMul x.1 (1⁻¹ : H.carrier).1.val k = x.1 k
    rw [h1, (mem_rowSpace_iff_of_idem hE2 x.1).mp (mem_joinIrred.mp x.2).1]
  map_mul' a b := by
    ext x k
    change bvecMul x.1 ((a * b)⁻¹).1.val k = bvecMul (bvecMul x.1 (b⁻¹).1.val) (a⁻¹).1.val k
    rw [mul_inv_rev, bvecMul_mul]; rfl

/-- **Lemma 3(2) (`PROOF.md` §2):** Every subgroup `H ≤ B_m` with identity `E` embeds faithfully
into `Aut(J(R(E)), ≤) ≤ Sym(J(R(E)))`. -/
theorem lemma3_2_faithful_action_on_joinIrred {m : ℕ} (H : MonoidSubgroup (BMatM m)) :
    Function.Injective (subgroupActionHom H) ∧
    ∀ (g : H.carrier) (x y : { x : BVec m // x ∈ joinIrred H.e.val }),
      bvecLe x.1 y.1 ↔ bvecLe (subgroupActionHom H g x).1 (subgroupActionHom H g y).1 := by
  constructor
  · intro a b hab
    -- Show `a⁻¹ * b` fixes every `x ∈ J(R(E))`, hence every row of `E`, hence equals `E`.
    have hfix : ∀ x ∈ joinIrred H.e.val, bvecMul x (a⁻¹).1.val = bvecMul x (b⁻¹).1.val := by
      intro x hx
      have h := congrArg (fun p : Equiv.Perm { x // x ∈ joinIrred H.e.val } => (p ⟨x, hx⟩).1) hab
      exact h
    have hrows : ∀ i : Fin m, bvecMul (H.e.val i) (a⁻¹).1.val = bvecMul (H.e.val i) (b⁻¹).1.val := by
      intro i
      have hrow := rowSpace_eq_finsetOr_joinIrred H.e.val (H.e.val i) (row_mem_rowSpace H.e.val i)
      conv_lhs => rw [hrow, bvecMul_finsetOr]
      conv_rhs => rw [hrow, bvecMul_finsetOr]
      funext k
      apply Bool.eq_iff_iff.mpr
      simp only [bvecFinsetOr_apply, id_eq]
      constructor
      · rintro ⟨x, hx, hxk⟩
        exact ⟨x, hx, by rw [← hfix x (Finset.mem_filter.mp hx).1]; exact hxk⟩
      · rintro ⟨x, hx, hxk⟩
        exact ⟨x, hx, by rw [hfix x (Finset.mem_filter.mp hx).1]; exact hxk⟩
    have hEqInv : a⁻¹ = b⁻¹ := by
      apply Subtype.ext; apply BMatM.ext; funext i
      have haE : bmatMul H.e.val (a⁻¹).1.val = (a⁻¹).1.val := congrArg BMatM.val (H.e_mul (a⁻¹).2)
      have hbE : bmatMul H.e.val (b⁻¹).1.val = (b⁻¹).1.val := congrArg BMatM.val (H.e_mul (b⁻¹).2)
      calc (a⁻¹).1.val i = (bmatMul H.e.val (a⁻¹).1.val) i := by rw [haE]
        _ = bvecMul (H.e.val i) (a⁻¹).1.val := rfl
        _ = bvecMul (H.e.val i) (b⁻¹).1.val := hrows i
        _ = (bmatMul H.e.val (b⁻¹).1.val) i := rfl
        _ = (b⁻¹).1.val i := by rw [hbE]
    exact inv_injective hEqInv
  · intro g x y
    constructor
    · intro hle; exact bvecMul_mono_vec hle (g⁻¹).1.val
    · intro hle
      have hback := bvecMul_mono_vec hle g.1.val
      have hE2 : bmatMul H.e.val H.e.val = H.e.val := congrArg BMatM.val H.e_idem
      have hginvg : bmatMul (g⁻¹).1.val g.1.val = H.e.val := by
        have h : (g⁻¹ * g).1.val = H.e.val := by rw [inv_mul_cancel]; rfl
        exact h
      change bvecLe (bvecMul (bvecMul x.1 (g⁻¹).1.val) g.1.val)
        (bvecMul (bvecMul y.1 (g⁻¹).1.val) g.1.val) at hback
      rw [bvecMul_mul, bvecMul_mul, hginvg,
          (mem_rowSpace_iff_of_idem hE2 x.1).mp (mem_joinIrred.mp x.2).1,
          (mem_rowSpace_iff_of_idem hE2 y.1).mp (mem_joinIrred.mp y.2).1] at hback
      exact hback

/-- **Lemma 3(3) (All-`m` Antichain Idempotent Lemma, `PROOF.md` §2):**
If a subgroup `H ≤ B_m` with identity idempotent `E` has `|J(R(E))| = m` and acts transitively
on `J(R(E))`, then `E = I_m` (hence `E ∈ S_m`). -/
theorem lemma3_3_antichain_idempotent {m : ℕ} (H : MonoidSubgroup (BMatM m))
    (hcard : (joinIrred H.e.val).card = m)
    (htrans : ∀ x y : { x : BVec m // x ∈ joinIrred H.e.val },
      ∃ g : H.carrier, subgroupActionHom H g x = y) :
    H.e = 1 := by
  let E := H.e.val
  let J := { x : BVec m // x ∈ joinIrred E }
  -- Step 1: `(J, ≤)` is an antichain (if `x < y`, transitivity maps `y` to `x`, shrinking `|downset|`).
  have hantichain : ∀ x y : J, bvecLe x.1 y.1 → x = y := by
    intro x y hxy
    by_contra hne
    rcases htrans y x with ⟨g, hg⟩
    let down : J → Finset J := fun z => Finset.univ.filter (fun w : J => bvecLe w.1 z.1)
    have hcard_eq : (down x).card = (down y).card := by
      rw [← hg]
      have hbij : down (subgroupActionHom H g y) = (down y).image (subgroupActionHom H g) := by
        ext z
        simp only [down, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
        constructor
        · intro hz
          refine ⟨(subgroupActionHom H g).symm z, ?_, Equiv.apply_symm_apply _ z⟩
          exact ((lemma3_2_faithful_action_on_joinIrred H).2 g _ y).mpr (by simpa using hz)
        · rintro ⟨w, hw, rfl⟩
          exact ((lemma3_2_faithful_action_on_joinIrred H).2 g w y).mp hw
      rw [hbij, Finset.card_image_of_injective _ (subgroupActionHom H g).injective]
    have hcard_lt : (down x).card < (down y).card := by
      apply Finset.card_lt_card
      rw [Finset.ssubset_iff_subset_ne]
      refine ⟨fun w hw => ?_, fun hEq => ?_⟩
      · simp only [down, Finset.mem_filter, Finset.mem_univ, true_and] at hw ⊢
        exact bvecLe_trans hw hxy
      · have hy_in : y ∈ down x := by rw [hEq]; simp [down, bvecLe_refl]
        simp only [down, Finset.mem_filter, Finset.mem_univ, true_and] at hy_in
        exact hne (Subtype.ext (bvecLe_antisymm hxy hy_in))
    omega
  -- Step 2: Every row of `E` is in `J(R(E))`, and the `m` rows of `E` are pairwise distinct!
  have hsub_rows : joinIrred E ⊆ Finset.univ.image (fun i : Fin m => E i) := by
    intro x hx
    rcases joinIrred_subset_rows E (mem_joinIrred.mp hx) with ⟨i, hi⟩
    exact Finset.mem_image.mpr ⟨i, Finset.mem_univ i, hi⟩
  have himg_card : (Finset.univ.image (fun i : Fin m => E i)).card = m := by
    have h1 : m ≤ (Finset.univ.image (fun i : Fin m => E i)).card :=
      calc m = (joinIrred E).card := hcard.symm
        _ ≤ (Finset.univ.image (fun i : Fin m => E i)).card := Finset.card_le_card hsub_rows
    have h2 : (Finset.univ.image (fun i : Fin m => E i)).card ≤ m := by
      calc (Finset.univ.image (fun i : Fin m => E i)).card ≤ (Finset.univ : Finset (Fin m)).card :=
            Finset.card_image_le
        _ = m := Fintype.card_fin m
    omega
  have heq_rows : joinIrred E = Finset.univ.image (fun i : Fin m => E i) :=
    Finset.eq_of_subset_of_card_le hsub_rows (by rw [himg_card]; exact hcard.symm.le)
  have hrow_in_J : ∀ i : Fin m, E i ∈ joinIrred E := fun i =>
    heq_rows ▸ Finset.mem_image.mpr ⟨i, Finset.mem_univ i, rfl⟩
  have hrow_inj : Function.Injective (fun i : Fin m => E i) := by
    have hcard_fin : (Finset.univ.image (fun i : Fin m => E i)).card = (Finset.univ : Finset (Fin m)).card := by
      rw [himg_card, Finset.card_univ, Fintype.card_fin]
    have hinjOn := Finset.injOn_of_card_image_eq hcard_fin
    intro i j hij
    exact hinjOn (Finset.mem_univ i) (Finset.mem_univ j) hij
  -- Step 3: `E * E = E` + antichain forces `E i j = true ↔ i = j`, i.e., `E = I_m`!
  have hE2 : bmatMul E E = E := congrArg BMatM.val H.e_idem
  apply BMatM.ext
  funext i j
  apply Bool.eq_iff_iff.mpr
  simp only [BMatM.one_val, bmatOne, decide_eq_true_eq]
  constructor
  · intro hij
    have hle : bvecLe (E j) (E i) := by
      intro k hjk
      have hmem : bmatMul E E i k = true := (bmatMul_apply E E i k).mpr ⟨j, hij, hjk⟩
      rw [hE2] at hmem; exact hmem
    have hEqJ : (⟨E j, hrow_in_J j⟩ : J) = ⟨E i, hrow_in_J i⟩ := hantichain _ _ hle
    exact (hrow_inj (congrArg Subtype.val hEqJ)).symm
  · rintro rfl
    have hne0 : E i ≠ bvecZero := (mem_joinIrred.mp (hrow_in_J i)).2.1
    have hex_k : ∃ k : Fin m, E i k = true := by
      by_contra hno; push Not at hno
      apply hne0; funext k
      cases h : E i k
      · rfl
      · exact (hno k h).elim
    rcases hex_k with ⟨k, hik⟩
    rw [← hE2, bmatMul_apply] at hik
    rcases hik with ⟨r, hir, hrk⟩
    have hle : bvecLe (E r) (E i) := by
      intro l hrl
      have hmem : bmatMul E E i l = true := (bmatMul_apply E E i l).mpr ⟨r, hir, hrl⟩
      rw [hE2] at hmem; exact hmem
    have hri : r = i := hrow_inj (congrArg Subtype.val (hantichain ⟨E r, hrow_in_J r⟩ ⟨E i, hrow_in_J i⟩ hle))
    rwa [hri] at hir

/-- **Lemma 3(4) (General-`m` Non-Transitive Embedding):**
Every subgroup `H ≤ B_m` whose identity `E ∉ S_m` either embeds into `Sym(Fin k)` with `k < m`,
or embeds into `Sym(Fin k) × Sym(Fin (m - k))` with `1 ≤ k < m`. -/
theorem lemma3_4_ideal_subgroup_embeds_nonTransitive {m : ℕ} (H : MonoidSubgroup (BMatM m))
    (hnotPerm : ¬ IsPermMat H.e.val) :
    (∃ k : ℕ, k < m ∧ ∃ φ : H.carrier →* Equiv.Perm (Fin k), Function.Injective φ) ∨
    (∃ k : ℕ, 1 ≤ k ∧ k < m ∧
      ∃ φ : H.carrier →* Equiv.Perm (Fin k) × Equiv.Perm (Fin (m - k)), Function.Injective φ) := by
  let J := { x : BVec m // x ∈ joinIrred H.e.val }
  have hcard_le : (joinIrred H.e.val).card ≤ m := card_joinIrred_le H.e.val
  have hcardJ : Fintype.card J = (joinIrred H.e.val).card := Fintype.card_coe (joinIrred H.e.val)
  by_cases hlt : (joinIrred H.e.val).card < m
  · left
    refine ⟨(joinIrred H.e.val).card, hlt, ?_⟩
    let eJ : J ≃ Fin (joinIrred H.e.val).card := Fintype.equivFinOfCardEq hcardJ
    let conjHom : Equiv.Perm J →* Equiv.Perm (Fin (joinIrred H.e.val).card) :=
      { toFun := fun σ => eJ.symm.trans (σ.trans eJ)
        map_one' := by ext i; simp
        map_mul' := fun σ τ => by ext i; simp }
    refine ⟨conjHom.comp (subgroupActionHom H), ?_⟩
    intro a b hab
    apply (lemma3_2_faithful_action_on_joinIrred H).1
    apply Equiv.ext; intro x
    have h := congrArg (fun p : Equiv.Perm (Fin (joinIrred H.e.val).card) => eJ.symm (p (eJ x))) hab
    simpa [conjHom] using h
  · right
    have hcard_eq : (joinIrred H.e.val).card = m := by omega
    -- By Lemma 3(3), the action on `J` CANNOT be transitive (else `H.e = 1 ∈ S_m`!).
    have hnotTrans : ¬ ∀ x y : J, ∃ g : H.carrier, subgroupActionHom H g x = y := by
      intro htr
      have he1 := lemma3_3_antichain_idempotent H hcard_eq htr
      exact hnotPerm (he1.symm ▸ isPermMat_one)
    push Not at hnotTrans
    rcases hnotTrans with ⟨x₀, y₀, hno⟩
    -- Partition `J` into the `H`-orbit `O` of `x₀` and its nonempty complement `Oᶜ`!
    classical
    let inOrb : J → Prop := fun z => ∃ g : H.carrier, subgroupActionHom H g x₀ = z
    let O : Finset J := Finset.univ.filter inOrb
    let Oc : Finset J := Finset.univ.filter (fun z => ¬ inOrb z)
    have hx0O : x₀ ∈ O := Finset.mem_filter.mpr ⟨Finset.mem_univ x₀, ⟨1, by simp⟩⟩
    have hy0Oc : y₀ ∈ Oc := Finset.mem_filter.mpr ⟨Finset.mem_univ y₀, fun ⟨g, hg⟩ => hno g hg⟩
    have hO_pos : 1 ≤ O.card := Finset.card_pos.mpr ⟨x₀, hx0O⟩
    have hOc_pos : 1 ≤ Oc.card := Finset.card_pos.mpr ⟨y₀, hy0Oc⟩
    have hsum : O.card + Oc.card = m := by
      have hdisj : Disjoint O Oc := Finset.disjoint_filter.mpr (fun _ _ h1 h2 => h2 h1)
      have hunion : O ∪ Oc = Finset.univ := by
        ext z; simp only [O, Oc, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
        exact em (inOrb z)
      have h1 : (O ∪ Oc).card = O.card + Oc.card := Finset.card_union_of_disjoint hdisj
      rw [hunion, Finset.card_univ, hcardJ, hcard_eq] at h1
      exact h1.symm
    have hO_lt : O.card < m := by omega
    have hOc_eq : Oc.card = m - O.card := by omega
    have hinv_O : ∀ (g : H.carrier) (z : J), z ∈ O ↔ subgroupActionHom H g z ∈ O := by
      intro g z
      simp only [O, Finset.mem_filter, Finset.mem_univ, true_and, inOrb]
      constructor
      · rintro ⟨h, rfl⟩; exact ⟨g * h, by rw [map_mul]; rfl⟩
      · rintro ⟨h, hh⟩
        refine ⟨g⁻¹ * h, ?_⟩
        rw [map_mul, Equiv.Perm.mul_apply, hh, ← Equiv.Perm.mul_apply, ← map_mul, inv_mul_cancel, map_one]; rfl
    have hinv_Oc : ∀ (g : H.carrier) (z : J), z ∈ Oc ↔ subgroupActionHom H g z ∈ Oc := by
      intro g z
      have h := hinv_O g z
      simp only [O, Oc, Finset.mem_filter, Finset.mem_univ, true_and] at h ⊢
      tauto
    -- Restrict the permutation action to `O` and `Oc`, then transport to `Fin O.card × Fin (m - O.card)`.
    let eO : { z : J // z ∈ O } ≃ Fin O.card := Fintype.equivFinOfCardEq (Fintype.card_coe O)
    let eOc : { z : J // z ∈ Oc } ≃ Fin (m - O.card) :=
      Fintype.equivFinOfCardEq (by rw [Fintype.card_coe, hOc_eq])
    let actO : H.carrier →* Equiv.Perm { z : J // z ∈ O } :=
      { toFun := fun g =>
          { toFun := fun z => ⟨subgroupActionHom H g z.1, (hinv_O g z.1).mp z.2⟩
            invFun := fun z => ⟨subgroupActionHom H g⁻¹ z.1, (hinv_O g⁻¹ z.1).mp z.2⟩
            left_inv := fun z => Subtype.ext (by
              change subgroupActionHom H g⁻¹ (subgroupActionHom H g z.1) = z.1
              rw [← Equiv.Perm.mul_apply, ← map_mul, inv_mul_cancel, map_one]; rfl)
            right_inv := fun z => Subtype.ext (by
              change subgroupActionHom H g (subgroupActionHom H g⁻¹ z.1) = z.1
              rw [← Equiv.Perm.mul_apply, ← map_mul, mul_inv_cancel, map_one]; rfl) }
        map_one' := by ext z; simp
        map_mul' := fun a b => by ext z; simp }
    let actOc : H.carrier →* Equiv.Perm { z : J // z ∈ Oc } :=
      { toFun := fun g =>
          { toFun := fun z => ⟨subgroupActionHom H g z.1, (hinv_Oc g z.1).mp z.2⟩
            invFun := fun z => ⟨subgroupActionHom H g⁻¹ z.1, (hinv_Oc g⁻¹ z.1).mp z.2⟩
            left_inv := fun z => Subtype.ext (by
              change subgroupActionHom H g⁻¹ (subgroupActionHom H g z.1) = z.1
              rw [← Equiv.Perm.mul_apply, ← map_mul, inv_mul_cancel, map_one]; rfl)
            right_inv := fun z => Subtype.ext (by
              change subgroupActionHom H g (subgroupActionHom H g⁻¹ z.1) = z.1
              rw [← Equiv.Perm.mul_apply, ← map_mul, mul_inv_cancel, map_one]; rfl) }
        map_one' := by ext z; simp
        map_mul' := fun a b => by ext z; simp }
    let conjO : Equiv.Perm { z : J // z ∈ O } →* Equiv.Perm (Fin O.card) :=
      { toFun := fun σ => eO.symm.trans (σ.trans eO)
        map_one' := by ext i; simp
        map_mul' := fun σ τ => by ext i; simp }
    let conjOc : Equiv.Perm { z : J // z ∈ Oc } →* Equiv.Perm (Fin (m - O.card)) :=
      { toFun := fun σ => eOc.symm.trans (σ.trans eOc)
        map_one' := by ext i; simp
        map_mul' := fun σ τ => by ext i; simp }
    let φ : H.carrier →* Equiv.Perm (Fin O.card) × Equiv.Perm (Fin (m - O.card)) :=
      MonoidHom.prod (conjO.comp actO) (conjOc.comp actOc)
    refine ⟨O.card, hO_pos, hO_lt, φ, ?_⟩
    intro a b hab
    apply (lemma3_2_faithful_action_on_joinIrred H).1
    apply Equiv.ext; intro z
    by_cases hz : z ∈ O
    · have h1 := congrArg (fun p : Equiv.Perm (Fin O.card) × Equiv.Perm (Fin (m - O.card)) =>
        (eO.symm (p.1 (eO ⟨z, hz⟩))).1) hab
      simpa [φ, conjO, actO] using h1
    · have hz' : z ∈ Oc := by
        simp only [O, Oc, Finset.mem_filter, Finset.mem_univ, true_and] at hz ⊢; exact hz
      have h2 := congrArg (fun p : Equiv.Perm (Fin O.card) × Equiv.Perm (Fin (m - O.card)) =>
        (eOc.symm (p.2 (eOc ⟨z, hz'⟩))).1) hab
      simpa [φ, conjOc, actOc] using h2

/-! ### Helper: Lagrange Divisibility & Solvability for `S_2`, `S_3`, `S_4` and Subgroups -/

private lemma card_dvd_of_injective_hom {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]
    (φ : G →* H) (hinj : Function.Injective φ) : Fintype.card G ∣ Fintype.card H := by
  classical
  have hbij : Function.Bijective φ.rangeRestrict :=
    ⟨fun a b h => hinj (congrArg Subtype.val h), fun ⟨y, x, hx⟩ => ⟨x, Subtype.ext hx⟩⟩
  have hcard : Fintype.card G = Fintype.card φ.range := Fintype.card_of_bijective hbij
  rw [hcard, ← Nat.card_eq_fintype_card, ← Nat.card_eq_fintype_card]
  exact Subgroup.card_subgroup_dvd_card φ.range

private lemma isSolvable_of_comm_mul {G : Type*} [Group G] (hcomm : ∀ a b : G, a * b = b * a) :
    Group.IsSolvable G := by
  let _ : CommGroup G := { (inferInstance : Group G) with mul_comm := hcomm }
  exact inferInstance

private lemma isSolvable_of_injective_hom {G H : Type*} [Group G] [Group H] [Group.IsSolvable H]
    (φ : G →* H) (hinj : Function.Injective φ) : Group.IsSolvable G := by
  have hker_comm : ∀ a b : φ.ker, a * b = b * a := by
    rintro ⟨a, ha⟩ ⟨b, hb⟩
    rw [MonoidHom.mem_ker] at ha hb
    have ha1 : a = 1 := hinj (ha.trans (map_one φ).symm)
    have hb1 : b = 1 := hinj (hb.trans (map_one φ).symm)
    exact Subtype.ext (by simp [ha1, hb1])
  have : Group.IsSolvable φ.ker := isSolvable_of_comm_mul hker_comm
  exact Group.isSolvable_of_ker_le_range φ.ker.subtype φ (fun x hx => ⟨⟨x, hx⟩, rfl⟩)

private lemma isSolvable_prod {G H : Type*} [Group G] [Group H]
    [Group.IsSolvable G] [Group.IsSolvable H] : Group.IsSolvable (G × H) := by
  have hker : (MonoidHom.snd G H).ker ≤ (MonoidHom.inl G H).range := by
    rintro ⟨a, b⟩ h
    rw [MonoidHom.mem_ker] at h
    change b = 1 at h; subst h
    exact ⟨a, rfl⟩
  exact Group.isSolvable_of_ker_le_range (MonoidHom.inl G H) (MonoidHom.snd G H) hker

private lemma isSolvable_perm_fin0 : Group.IsSolvable (Equiv.Perm (Fin 0)) :=
  isSolvable_of_comm_mul (fun a b => by ext i; exact Fin.elim0 i)

private lemma isSolvable_perm_fin1 : Group.IsSolvable (Equiv.Perm (Fin 1)) :=
  isSolvable_of_comm_mul (fun _ _ => Subsingleton.elim _ _)

private lemma isSolvable_perm_fin2 : Group.IsSolvable (Equiv.Perm (Fin 2)) :=
  isSolvable_of_comm_mul (by decide)

private lemma isSolvable_perm_fin3 : Group.IsSolvable (Equiv.Perm (Fin 3)) := by
  have hA3_comm : ∀ a b : (Equiv.Perm.sign : Equiv.Perm (Fin 3) →* ℤˣ).ker, a * b = b * a := by
    rintro ⟨a, ha⟩ ⟨b, hb⟩
    apply Subtype.ext
    rw [MonoidHom.mem_ker] at ha hb
    revert a b ha hb
    decide
  have : Group.IsSolvable (Equiv.Perm.sign : Equiv.Perm (Fin 3) →* ℤˣ).ker :=
    isSolvable_of_comm_mul hA3_comm
  exact Group.isSolvable_of_ker_le_range (Equiv.Perm.sign : Equiv.Perm (Fin 3) →* ℤˣ).ker.subtype
    Equiv.Perm.sign (by simp)

/-- Conjugation action of `S_4` on the 3 fixed-point-free involutions `v₀ = (01)(23)`,
`v₁ = (02)(13)`, `v₂ = (03)(12)`, yielding a homomorphism `S_4 →* S_3` whose kernel is `V_4`. -/
private def v4Elem : Fin 3 → Equiv.Perm (Fin 4)
  | ⟨0, _⟩ => Equiv.swap 0 1 * Equiv.swap 2 3
  | ⟨1, _⟩ => Equiv.swap 0 2 * Equiv.swap 1 3
  | ⟨2, _⟩ => Equiv.swap 0 3 * Equiv.swap 1 2

private def s4ToS3Fun (σ : Equiv.Perm (Fin 4)) (p : Fin 3) : Fin 3 :=
  if σ * v4Elem p * σ⁻¹ = v4Elem 0 then 0
  else if σ * v4Elem p * σ⁻¹ = v4Elem 1 then 1
  else 2

private lemma s4_conj_v4_spec (σ : Equiv.Perm (Fin 4)) (p : Fin 3) :
    σ * v4Elem p * σ⁻¹ = v4Elem (s4ToS3Fun σ p) := by
  revert σ p; decide

private lemma v4Elem_injective : Function.Injective v4Elem := by decide

private def s4ToS3Hom : Equiv.Perm (Fin 4) →* Equiv.Perm (Fin 3) where
  toFun σ :=
    { toFun := s4ToS3Fun σ
      invFun := s4ToS3Fun σ⁻¹
      left_inv := fun p => v4Elem_injective (by
        rw [← s4_conj_v4_spec, ← s4_conj_v4_spec]; group)
      right_inv := fun p => v4Elem_injective (by
        rw [← s4_conj_v4_spec, ← s4_conj_v4_spec]; group) }
  map_one' := by
    ext p; exact congrArg Fin.val (v4Elem_injective (by
      change v4Elem (s4ToS3Fun 1 p) = v4Elem p
      rw [← s4_conj_v4_spec]; group))
  map_mul' σ τ := by
    ext p; exact congrArg Fin.val (v4Elem_injective (by
      change v4Elem (s4ToS3Fun (σ * τ) p) = v4Elem (s4ToS3Fun σ (s4ToS3Fun τ p))
      rw [← s4_conj_v4_spec, ← s4_conj_v4_spec, ← s4_conj_v4_spec]; group))

private lemma isSolvable_perm_fin4 : Group.IsSolvable (Equiv.Perm (Fin 4)) := by
  have : Group.IsSolvable (Equiv.Perm (Fin 3)) := isSolvable_perm_fin3
  have hV4_comm : ∀ a b : s4ToS3Hom.ker, a * b = b * a := by
    rintro ⟨a, ha⟩ ⟨b, hb⟩
    apply Subtype.ext
    rw [MonoidHom.mem_ker] at ha hb
    have ha' : ∀ p : Fin 3, s4ToS3Fun a p = p := fun p =>
      congrArg (fun f : Equiv.Perm (Fin 3) => f p) ha
    have hb' : ∀ p : Fin 3, s4ToS3Fun b p = p := fun p =>
      congrArg (fun f : Equiv.Perm (Fin 3) => f p) hb
    revert a b ha' hb'
    decide
  have : Group.IsSolvable s4ToS3Hom.ker := isSolvable_of_comm_mul hV4_comm
  exact Group.isSolvable_of_ker_le_range s4ToS3Hom.ker.subtype s4ToS3Hom (by simp)

/-- Helper: Explicit inclusion monoid homomorphisms from `NMonoid m` and `AffIdealOne m`. -/
private def nMonoidValHom (m : ℕ) : NMonoid m →* BMatM m where
  toFun A := A.1
  map_one' := rfl
  map_mul' _ _ := rfl

private def affIdealOneValHom (m : ℕ) : AffIdealOne m →* AffBMat m where
  toFun M := M.1
  map_one' := rfl
  map_mul' _ _ := rfl

private def nMonoidSubgroupToBMatM {m : ℕ} (G : MonoidSubgroup (NMonoid m)) :
    MonoidSubgroup (BMatM m) :=
  G.map (nMonoidValHom m)

private lemma nMonoidSubgroupToBMatM_inj {m : ℕ} (G : MonoidSubgroup (NMonoid m)) :
    Function.Injective (G.mapHom (nMonoidValHom m)) := fun a b h => by
  have hv : a.1.1 = b.1.1 := congrArg (fun x : (G.map (nMonoidValHom m)).carrier => x.1) h
  exact Subtype.ext (Subtype.ext hv)

private def affIdealOneSubgroupToAffBMat {m : ℕ} (G : MonoidSubgroup (AffIdealOne m)) :
    MonoidSubgroup (AffBMat m) :=
  G.map (affIdealOneValHom m)

/-- **Lemma 3(4a) (`PROOF.md` §2 — `N_3` Subgroup Classification):**
Every subgroup of `N_3 = (B_3 \ S_3)^1` has order `1` or `2` (hence embeds in `ℤ_2`, is abelian
and solvable, and is a pure `2`-group). -/
theorem lemma3_N3_subgroups_order_le_two (G : MonoidSubgroup (NMonoid 3)) :
    (Fintype.card G.carrier = 1 ∨ Fintype.card G.carrier = 2) ∧
    (∀ p : ℕ, Nat.Prime p → p ∣ Fintype.card G.carrier → p = 2) ∧
    Group.IsSolvable G.carrier := by
  classical
  have hdvd2 : Fintype.card G.carrier ∣ 2 ∧ Group.IsSolvable G.carrier := by
    rcases G.e.2 with hnotPerm | he1
    · let H := nMonoidSubgroupToBMatM G
      let ι := G.mapHom (nMonoidValHom 3)
      have hι : Function.Injective ι := nMonoidSubgroupToBMatM_inj G
      rcases lemma3_4_ideal_subgroup_embeds_nonTransitive H hnotPerm with
        ⟨k, hk, φ, hφ⟩ | ⟨k, hk1, hk3, φ, hφ⟩
      · have hcomp : Function.Injective (φ.comp ι) := hφ.comp hι
        have hdvd := card_dvd_of_injective_hom (φ.comp ι) hcomp
        rw [Fintype.card_perm, Fintype.card_fin] at hdvd
        have hkf : k = 0 ∨ k = 1 ∨ k = 2 := by omega
        rcases hkf with rfl | rfl | rfl
        · have : Group.IsSolvable (Equiv.Perm (Fin 0)) := isSolvable_perm_fin0
          exact ⟨dvd_trans hdvd (by decide), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 1)) := isSolvable_perm_fin1
          exact ⟨dvd_trans hdvd (by decide), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 2)) := isSolvable_perm_fin2
          exact ⟨hdvd, isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
      · have hcomp : Function.Injective (φ.comp ι) := hφ.comp hι
        have hdvd := card_dvd_of_injective_hom (φ.comp ι) hcomp
        rw [Fintype.card_prod, Fintype.card_perm, Fintype.card_perm, Fintype.card_fin, Fintype.card_fin] at hdvd
        have hkf : k = 1 ∨ k = 2 := by omega
        rcases hkf with rfl | rfl
        · have : Group.IsSolvable (Equiv.Perm (Fin 1)) := isSolvable_perm_fin1
          have : Group.IsSolvable (Equiv.Perm (Fin 2)) := isSolvable_perm_fin2
          have : Group.IsSolvable (Equiv.Perm (Fin 1) × Equiv.Perm (Fin 2)) := isSolvable_prod
          exact ⟨by simpa using hdvd, isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 2)) := isSolvable_perm_fin2
          have : Group.IsSolvable (Equiv.Perm (Fin 1)) := isSolvable_perm_fin1
          have : Group.IsSolvable (Equiv.Perm (Fin 2) × Equiv.Perm (Fin 1)) := isSolvable_prod
          exact ⟨by simpa using hdvd, isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
    · -- `G.e = 1`, so every element of `G` is invertible in `N_3` and therefore equals `1`!
      have he : G.e = 1 := Subtype.ext he1
      have htriv : ∀ a : G.carrier, a = 1 := by
        intro a
        rcases G.exists_inv a.2 with ⟨b, hb, hab, _⟩
        rw [he] at hab
        exact Subtype.ext (by rw [MonoidSubgroup.carrier_one_val, he]; exact nMonoid_one_hClass hab)
      have hcard1 : Fintype.card G.carrier = 1 := by
        rw [Fintype.card_eq_one_iff]
        exact ⟨1, htriv⟩
      exact ⟨by rw [hcard1]; exact one_dvd 2, isSolvable_of_comm_mul (fun a b => by rw [htriv a, htriv b])⟩
  have hpos : 0 < Fintype.card G.carrier := Fintype.card_pos_iff.mpr ⟨1⟩
  have hle : Fintype.card G.carrier ≤ 2 := Nat.le_of_dvd (by decide) hdvd2.1
  refine ⟨by omega, fun p hp hpdvd => ?_, hdvd2.2⟩
  have hp2 : p ∣ 2 := dvd_trans hpdvd hdvd2.1
  have hp_le : p ≤ 2 := Nat.le_of_dvd (by decide) hp2
  have hp_ge := hp.two_le
  omega

/-- **Lemma 3(4a') (`PROOF.md` §2 — `ℐ_3^1` Subgroup Classification):**
Every subgroup of `ℐ_3^1` embeds in `ℤ_2` (order `1` or `2`, pure `2`-group, solvable). -/
theorem lemma3_I3_subgroups_order_le_two (G : MonoidSubgroup (AffIdealOne 3)) :
    (Fintype.card G.carrier = 1 ∨ Fintype.card G.carrier = 2) ∧
    (∀ p : ℕ, Nat.Prime p → p ∣ Fintype.card G.carrier → p = 2) ∧
    Group.IsSolvable G.carrier := by
  classical
  let G' := G.map (AffIdealOne.projHom 3)
  let φ := G.mapHom (AffIdealOne.projHom 3)
  have hφ : Function.Injective φ := by
    intro a b hab
    have hA : (a.1.1 : AffBMat 3).A = (b.1.1 : AffBMat 3).A := congrArg (fun x => x.1.1.val) hab
    have h2 := lemma3_1_proj_injective (affIdealOneSubgroupToAffBMat G)
      (a₁ := ⟨a.1.1, ⟨a.1, a.2, rfl⟩⟩) (a₂ := ⟨b.1.1, ⟨b.1, b.2, rfl⟩⟩) hA
    have hv : a.1.1 = b.1.1 := congrArg (fun x : (affIdealOneSubgroupToAffBMat G).carrier => x.1) h2
    exact Subtype.ext (Subtype.ext hv)
  have hN3 := lemma3_N3_subgroups_order_le_two G'
  have hdvd := card_dvd_of_injective_hom φ hφ
  have hpos : 0 < Fintype.card G.carrier := Fintype.card_pos_iff.mpr ⟨1⟩
  have hdvd2 : Fintype.card G.carrier ∣ 2 := by
    rcases hN3.1 with h1 | h2
    · rw [h1] at hdvd; exact dvd_trans hdvd (one_dvd 2)
    · rwa [h2] at hdvd
  have hle : Fintype.card G.carrier ≤ 2 := Nat.le_of_dvd (by decide) hdvd2
  have : Group.IsSolvable G'.carrier := hN3.2.2
  refine ⟨by omega, fun p hp hpdvd => ?_, isSolvable_of_injective_hom φ hφ⟩
  have hp2 : p ∣ 2 := dvd_trans hpdvd hdvd2
  have hp_le : p ≤ 2 := Nat.le_of_dvd (by decide) hp2
  have hp_ge := hp.two_le
  omega

/-- **Lemma 3(4b) (`PROOF.md` §2 — `N_5` Subgroup Classification):**
Every subgroup of `N_5 = (B_5 \ S_5)^1` embeds in `S_4 × S_1` or `S_3 × S_2`, hence is solvable,
has order dividing `24` or `12`, and has prime divisors `⊆ {2, 3}`. -/
theorem lemma3_N5_subgroups_solvable_2_3 (G : MonoidSubgroup (NMonoid 5)) :
    (Fintype.card G.carrier ∣ 24 ∨ Fintype.card G.carrier ∣ 12) ∧
    (∀ p : ℕ, Nat.Prime p → p ∣ Fintype.card G.carrier → p = 2 ∨ p = 3) ∧
    Group.IsSolvable G.carrier := by
  classical
  have hmain : (Fintype.card G.carrier ∣ 24 ∨ Fintype.card G.carrier ∣ 12) ∧ Group.IsSolvable G.carrier := by
    rcases G.e.2 with hnotPerm | he1
    · let H := nMonoidSubgroupToBMatM G
      let ι := G.mapHom (nMonoidValHom 5)
      have hι : Function.Injective ι := nMonoidSubgroupToBMatM_inj G
      rcases lemma3_4_ideal_subgroup_embeds_nonTransitive H hnotPerm with
        ⟨k, hk, φ, hφ⟩ | ⟨k, hk1, hk5, φ, hφ⟩
      · have hcomp : Function.Injective (φ.comp ι) := hφ.comp hι
        have hdvd := card_dvd_of_injective_hom (φ.comp ι) hcomp
        rw [Fintype.card_perm, Fintype.card_fin] at hdvd
        have hkf : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 := by omega
        rcases hkf with rfl | rfl | rfl | rfl | rfl
        · have : Group.IsSolvable (Equiv.Perm (Fin 0)) := isSolvable_perm_fin0
          exact ⟨Or.inl (dvd_trans hdvd (by decide)), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 1)) := isSolvable_perm_fin1
          exact ⟨Or.inl (dvd_trans hdvd (by decide)), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 2)) := isSolvable_perm_fin2
          exact ⟨Or.inl (dvd_trans hdvd (by decide)), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 3)) := isSolvable_perm_fin3
          exact ⟨Or.inl (dvd_trans hdvd (by decide)), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 4)) := isSolvable_perm_fin4
          exact ⟨Or.inl hdvd, isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
      · have hcomp : Function.Injective (φ.comp ι) := hφ.comp hι
        have hdvd := card_dvd_of_injective_hom (φ.comp ι) hcomp
        rw [Fintype.card_prod, Fintype.card_perm, Fintype.card_perm, Fintype.card_fin, Fintype.card_fin] at hdvd
        have hkf : k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 := by omega
        rcases hkf with rfl | rfl | rfl | rfl
        · have : Group.IsSolvable (Equiv.Perm (Fin 1)) := isSolvable_perm_fin1
          have : Group.IsSolvable (Equiv.Perm (Fin 4)) := isSolvable_perm_fin4
          have : Group.IsSolvable (Equiv.Perm (Fin 1) × Equiv.Perm (Fin 4)) := isSolvable_prod
          exact ⟨Or.inl (dvd_trans hdvd (by decide)), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 2)) := isSolvable_perm_fin2
          have : Group.IsSolvable (Equiv.Perm (Fin 3)) := isSolvable_perm_fin3
          have : Group.IsSolvable (Equiv.Perm (Fin 2) × Equiv.Perm (Fin 3)) := isSolvable_prod
          exact ⟨Or.inr (dvd_trans hdvd (by decide)), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 3)) := isSolvable_perm_fin3
          have : Group.IsSolvable (Equiv.Perm (Fin 2)) := isSolvable_perm_fin2
          have : Group.IsSolvable (Equiv.Perm (Fin 3) × Equiv.Perm (Fin 2)) := isSolvable_prod
          exact ⟨Or.inr (dvd_trans hdvd (by decide)), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
        · have : Group.IsSolvable (Equiv.Perm (Fin 4)) := isSolvable_perm_fin4
          have : Group.IsSolvable (Equiv.Perm (Fin 1)) := isSolvable_perm_fin1
          have : Group.IsSolvable (Equiv.Perm (Fin 4) × Equiv.Perm (Fin 1)) := isSolvable_prod
          exact ⟨Or.inl (dvd_trans hdvd (by decide)), isSolvable_of_injective_hom (φ.comp ι) hcomp⟩
    · have he : G.e = 1 := Subtype.ext he1
      have htriv : ∀ a : G.carrier, a = 1 := by
        intro a
        rcases G.exists_inv a.2 with ⟨b, hb, hab, _⟩
        rw [he] at hab
        exact Subtype.ext (by rw [MonoidSubgroup.carrier_one_val, he]; exact nMonoid_one_hClass hab)
      have hcard1 : Fintype.card G.carrier = 1 := by
        rw [Fintype.card_eq_one_iff]; exact ⟨1, htriv⟩
      exact ⟨Or.inl (by rw [hcard1]; exact one_dvd 24),
        isSolvable_of_comm_mul (fun a b => by rw [htriv a, htriv b])⟩
  refine ⟨hmain.1, fun p hp hpdvd => ?_, hmain.2⟩
  have hp24 : p ∣ 2 * (2 * (2 * 3)) := by
    rcases hmain.1 with h24 | h12
    · exact dvd_trans hpdvd h24
    · exact dvd_trans hpdvd (dvd_trans h12 (by decide))
  rcases hp.dvd_mul.mp hp24 with h | h
  · exact Or.inl ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h)
  · rcases hp.dvd_mul.mp h with h | h
    · exact Or.inl ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h)
    · rcases hp.dvd_mul.mp h with h | h
      · exact Or.inl ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h)
      · exact Or.inr ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_three).mp h)

/-- **Lemma 3(4b') (`PROOF.md` §2 — `ℐ_5^1` Subgroup Classification):**
Every subgroup of `ℐ_5^1` is solvable, has order dividing `24` or `12`, and has prime divisors `⊆ {2, 3}`. -/
theorem lemma3_I5_subgroups_solvable_2_3 (G : MonoidSubgroup (AffIdealOne 5)) :
    (Fintype.card G.carrier ∣ 24 ∨ Fintype.card G.carrier ∣ 12) ∧
    (∀ p : ℕ, Nat.Prime p → p ∣ Fintype.card G.carrier → p = 2 ∨ p = 3) ∧
    Group.IsSolvable G.carrier := by
  classical
  let G' := G.map (AffIdealOne.projHom 5)
  let φ := G.mapHom (AffIdealOne.projHom 5)
  have hφ : Function.Injective φ := by
    intro a b hab
    have hA : (a.1.1 : AffBMat 5).A = (b.1.1 : AffBMat 5).A := congrArg (fun x => x.1.1.val) hab
    have h2 := lemma3_1_proj_injective (affIdealOneSubgroupToAffBMat G)
      (a₁ := ⟨a.1.1, ⟨a.1, a.2, rfl⟩⟩) (a₂ := ⟨b.1.1, ⟨b.1, b.2, rfl⟩⟩) hA
    have hv : a.1.1 = b.1.1 := congrArg (fun x : (affIdealOneSubgroupToAffBMat G).carrier => x.1) h2
    exact Subtype.ext (Subtype.ext hv)
  have hN5 := lemma3_N5_subgroups_solvable_2_3 G'
  have hdvd := card_dvd_of_injective_hom φ hφ
  have : Group.IsSolvable G'.carrier := hN5.2.2
  have hdvd_both : Fintype.card G.carrier ∣ 24 ∨ Fintype.card G.carrier ∣ 12 := by
    rcases hN5.1 with h24 | h12
    · exact Or.inl (dvd_trans hdvd h24)
    · exact Or.inr (dvd_trans hdvd h12)
  refine ⟨hdvd_both, fun p hp hpdvd => hN5.2.1 p hp (dvd_trans hpdvd hdvd),
    isSolvable_of_injective_hom φ hφ⟩

/-! ### Anti-Vacuity Sharpness Witnesses for Lemma 3 (`ℤ_2 ≤ ℐ_3^1`, `S_4 ≤ ℐ_5^1`, `S_3 × S_2 ≤ ℐ_5^1`) -/

/-- Block-diagonal zero-padded permutation matrix: acts by `σ : Sym(Fin k)` on the first `k`
coordinates and maps the remaining `m - k` coordinates to `0` (`k < m` puts it in `B_m \ S_m`). -/
def blockZeroPermMat {k m : ℕ} (_hkm : k < m) (σ : Equiv.Perm (Fin k)) : BMat m :=
  fun i j =>
    if hi : i.1 < k then
      if hj : j.1 < k then decide (σ ⟨i.1, hi⟩ = ⟨j.1, hj⟩) else false
    else false

private lemma blockZeroPermMat_not_isPermMat {k m : ℕ} (hkm : k < m) (σ : Equiv.Perm (Fin k)) :
    ¬ IsPermMat (blockZeroPermMat hkm σ) := by
  rintro ⟨τ, hτ⟩
  have h1 := congrFun (congrFun hτ ⟨k, hkm⟩) (τ ⟨k, hkm⟩)
  simp [blockZeroPermMat, permMat] at h1

private lemma blockZeroPermMat_mul {k m : ℕ} (hkm : k < m) (σ τ : Equiv.Perm (Fin k)) :
    bmatMul (blockZeroPermMat hkm σ) (blockZeroPermMat hkm τ) =
      blockZeroPermMat hkm (τ * σ) := by
  funext i j
  apply Bool.eq_iff_iff.mpr
  simp only [bmatMul_apply, blockZeroPermMat]
  by_cases hi : i.1 < k <;> by_cases hj : j.1 < k
  · simp only [hi, hj, ↓reduceDIte, decide_eq_true_eq]
    simp only [Equiv.Perm.mul_apply]
    constructor
    · rintro ⟨r, hr, hrj⟩
      by_cases hrk : r.1 < k
      · simp only [hrk, ↓reduceDIte, decide_eq_true_eq] at hr hrj
        rw [hr]; exact hrj
      · simp [hrk] at hr
    · intro h
      let r : Fin m := ⟨(σ ⟨i.1, hi⟩).1, Nat.lt_trans (σ ⟨i.1, hi⟩).2 hkm⟩
      refine ⟨r, ?_, ?_⟩
      · simp [r]
      · simp [r, h]
  · simp only [hi, hj, ↓reduceDIte, Bool.false_eq_true, iff_false, not_exists, not_and]
    intro r _ hrj; by_cases hrk : r.1 < k <;> simp [hrk] at hrj
  · simp only [hi, ↓reduceDIte, Bool.false_eq_true, iff_false, not_exists, not_and]
    intro r hr; simp at hr
  · simp only [hi, ↓reduceDIte, Bool.false_eq_true, iff_false, not_exists, not_and]
    intro r hr; simp at hr

private lemma blockZeroPermMat_injective {k m : ℕ} (hkm : k < m) :
    Function.Injective (blockZeroPermMat hkm) := by
  intro σ τ h
  ext ⟨i, hi⟩
  have h1 := congrFun (congrFun h ⟨i, Nat.lt_trans hi hkm⟩)
    ⟨(σ ⟨i, hi⟩).1, Nat.lt_trans (σ ⟨i, hi⟩).2 hkm⟩
  simp only [blockZeroPermMat, hi, (σ ⟨i, hi⟩).2, ↓reduceDIte, decide_true] at h1
  exact congrArg Fin.val (of_decide_eq_true h1.symm).symm

/-- Sharp witness: `ℐ_m^1` contains an explicit subgroup of order `k!` (isomorphic to `S_k`)
for every `k < m`. In particular `ℐ_3^1` has an order-`2` subgroup (`k = 2`), and `ℐ_5^1` has
an order-`24` subgroup (`k = 4`, isomorphic to `S_4`). -/
theorem exists_subgroup_card_factorial_in_AffIdealOne {k m : ℕ} (hkm : k < m) :
    ∃ G : MonoidSubgroup (AffIdealOne m), Fintype.card G.carrier = k.factorial := by
  classical
  let emb : Equiv.Perm (Fin k) → AffIdealOne m := fun σ =>
    ⟨⟨bvecZero, blockZeroPermMat hkm σ⟩, Or.inl (blockZeroPermMat_not_isPermMat hkm σ)⟩
  have hemb_mul : ∀ σ τ, emb σ * emb τ = emb (τ * σ) := fun σ τ =>
    Subtype.ext (AffBMat.ext (by
      change bvecOr bvecZero (bvecMul bvecZero _) = bvecZero
      rw [bvecMul_zero_vec, bvecOr_zero_right]) (blockZeroPermMat_mul hkm σ τ))
  have hemb_inj : Function.Injective emb := fun σ τ h =>
    blockZeroPermMat_injective hkm (congrArg (fun x : AffIdealOne m => x.1.A) h)
  let G : MonoidSubgroup (AffIdealOne m) :=
    { carrier := Set.range emb
      e := emb 1
      e_mem := ⟨1, rfl⟩
      mul_mem := by rintro _ _ ⟨σ, rfl⟩ ⟨τ, rfl⟩; exact ⟨τ * σ, (hemb_mul σ τ).symm⟩
      e_mul := by rintro _ ⟨σ, rfl⟩; rw [hemb_mul, mul_one]
      mul_e := by rintro _ ⟨σ, rfl⟩; rw [hemb_mul, one_mul]
      exists_inv := by
        rintro _ ⟨σ, rfl⟩
        exact ⟨emb σ⁻¹, ⟨σ⁻¹, rfl⟩, by rw [hemb_mul, inv_mul_cancel], by rw [hemb_mul, mul_inv_cancel]⟩ }
  refine ⟨G, ?_⟩
  let eG : Equiv.Perm (Fin k) ≃ G.carrier :=
    Equiv.ofBijective (fun σ => ⟨emb σ, ⟨σ, rfl⟩⟩)
      ⟨fun σ τ h => hemb_inj (congrArg Subtype.val h), fun ⟨_, σ, hσ⟩ => ⟨σ, Subtype.ext hσ⟩⟩
  have hcard := @Fintype.card_congr _ _ _ G.instFintypeCarrier eG
  exact hcard.symm.trans (by rw [Fintype.card_perm, Fintype.card_fin])

/-- Block-upper-triangular `S_3 × S_2` witness inside `ℐ_5^1`: acts by `σ ∈ S_3` on `{0, 1, 2}`,
by `τ ∈ S_2` on `{3, 4}`, and maps rows `{0, 1, 2}` to ALSO include columns `{3, 4}` (upper-right
all-`1` block `3 × 2`), so it is NOT a permutation matrix (`∉ S_5`), yet forms an idempotent-based
subgroup of order `12 = |S_3 × S_2|` in `ℐ_5^1`! -/
def blockS3S2Mat (p : Equiv.Perm (Fin 3) × Equiv.Perm (Fin 2)) : BMat 5 :=
  fun i j =>
    if hi : i.1 < 3 then
      if hj : j.1 < 3 then decide (p.1 ⟨i.1, hi⟩ = ⟨j.1, hj⟩) else true
    else
      if hj : j.1 < 3 then false else decide (p.2 ⟨i.1 - 3, by omega⟩ = ⟨j.1 - 3, by omega⟩)

private lemma blockS3S2Mat_not_isPermMat (p : Equiv.Perm (Fin 3) × Equiv.Perm (Fin 2)) :
    ¬ IsPermMat (blockS3S2Mat p) := by
  rintro ⟨τ, hτ⟩
  -- Row 0 has `true` in BOTH column 3 and column 4, impossible for a permutation matrix!
  have h3 := congrFun (congrFun hτ ⟨0, by decide⟩) ⟨3, by decide⟩
  have h4 := congrFun (congrFun hτ ⟨0, by decide⟩) ⟨4, by decide⟩
  simp [blockS3S2Mat, permMat] at h3 h4
  have h34 : (⟨3, by decide⟩ : Fin 5) = ⟨4, by decide⟩ := h3.symm.trans h4
  exact absurd (congrArg Fin.val h34) (by decide)

private lemma blockS3S2Mat_mul (p q : Equiv.Perm (Fin 3) × Equiv.Perm (Fin 2)) :
    bmatMul (blockS3S2Mat p) (blockS3S2Mat q) = blockS3S2Mat (q.1 * p.1, q.2 * p.2) := by
  funext i j
  apply Bool.eq_iff_iff.mpr
  simp only [bmatMul_apply, blockS3S2Mat]
  by_cases hi : i.1 < 3 <;> by_cases hj : j.1 < 3
  · simp only [hi, hj, ↓reduceDIte, decide_eq_true_eq]
    simp only [Equiv.Perm.mul_apply]
    constructor
    · rintro ⟨r, hr, hrj⟩
      by_cases hr3 : r.1 < 3
      · simp only [hr3, ↓reduceDIte, decide_eq_true_eq] at hr hrj; rw [hr]; exact hrj
      · simp [hr3] at hrj
    · intro h
      let r : Fin 5 := ⟨(p.1 ⟨i.1, hi⟩).1, Nat.lt_trans (p.1 ⟨i.1, hi⟩).2 (by decide)⟩
      refine ⟨r, ?_, ?_⟩
      · simp [r]
      · simp [r, h]
  · simp only [hi, hj, ↓reduceDIte, iff_true]
    -- Witness `r` in `{3, 4}` with `q.2 (r - 3) = j - 3`
    let r2 : Fin 2 := q.2.symm ⟨j.1 - 3, by omega⟩
    let r : Fin 5 := ⟨r2.1 + 3, by omega⟩
    have hr3 : ¬ r.1 < 3 := by dsimp [r]; omega
    refine ⟨r, ?_, ?_⟩
    · simp [hr3]
    · simp only [hr3, ↓reduceDIte, decide_eq_true_eq]
      have hsub : (⟨r.1 - 3, by omega⟩ : Fin 2) = r2 := by ext; dsimp [r]; omega
      rw [hsub]; exact q.2.apply_symm_apply _
  · simp only [hi, hj, ↓reduceDIte, Bool.false_eq_true, iff_false, not_exists, not_and]
    intro r hr hrj
    by_cases hr3 : r.1 < 3
    · simp [hr3] at hr
    · simp [hr3] at hrj
  · simp only [hi, hj, ↓reduceDIte, decide_eq_true_eq]
    simp only [Equiv.Perm.mul_apply]
    constructor
    · rintro ⟨r, hr, hrj⟩
      by_cases hr3 : r.1 < 3
      · simp [hr3] at hr
      · simp only [hr3, ↓reduceDIte, decide_eq_true_eq] at hr hrj
        rw [hr]; exact hrj
    · intro h
      let r2 : Fin 2 := p.2 ⟨i.1 - 3, by omega⟩
      let r : Fin 5 := ⟨r2.1 + 3, by omega⟩
      have hr3 : ¬ r.1 < 3 := by dsimp [r]; omega
      have hsub : (⟨r.1 - 3, by omega⟩ : Fin 2) = r2 := by ext; dsimp [r]; omega
      refine ⟨r, ?_, ?_⟩
      · simp [hr3, hsub, r2]
      · simp [hr3, hsub, r2, h]

private lemma blockS3S2Mat_injective : Function.Injective blockS3S2Mat := by
  intro p q h
  apply Prod.ext
  · ext ⟨i, hi⟩
    have h1 := congrFun (congrFun h ⟨i, Nat.lt_trans hi (by decide)⟩)
      ⟨(p.1 ⟨i, hi⟩).1, Nat.lt_trans (p.1 ⟨i, hi⟩).2 (by decide)⟩
    simp only [blockS3S2Mat, hi, (p.1 ⟨i, hi⟩).2, ↓reduceDIte, decide_true] at h1
    exact congrArg Fin.val (of_decide_eq_true h1.symm).symm
  · ext ⟨i, hi⟩
    have hi3 : ¬ (i + 3 < 3) := by omega
    have hj3 : ¬ ((p.2 ⟨i, hi⟩).1 + 3 < 3) := by omega
    have h1 := congrFun (congrFun h ⟨i + 3, by omega⟩) ⟨(p.2 ⟨i, hi⟩).1 + 3, by omega⟩
    simp only [blockS3S2Mat, hi3, hj3, ↓reduceDIte] at h1
    have hsub1 : (⟨i + 3 - 3, by omega⟩ : Fin 2) = ⟨i, hi⟩ := Fin.ext (by dsimp; omega)
    have hsub2 : (⟨(p.2 ⟨i, hi⟩).1 + 3 - 3, by omega⟩ : Fin 2) = p.2 ⟨i, hi⟩ := Fin.ext (by dsimp; omega)
    simp only [hsub1, hsub2, decide_true] at h1
    exact congrArg Fin.val (of_decide_eq_true h1.symm).symm

/-- Sharp anti-vacuity witnesses confirming EVERY bound in Lemma 3(4) is tight:
1. `ℐ_3^1` has a subgroup of exact order `2` (`ℤ_2`);
2. `ℐ_5^1` has a subgroup of exact order `24` (`S_4`);
3. `ℐ_5^1` has a subgroup of exact order `12` (`S_3 × S_2`). -/
theorem lemma3_sharpness_witnesses :
    (∃ G : MonoidSubgroup (AffIdealOne 3), Fintype.card G.carrier = 2) ∧
    (∃ G : MonoidSubgroup (AffIdealOne 5), Fintype.card G.carrier = 24) ∧
    (∃ G : MonoidSubgroup (AffIdealOne 5), Fintype.card G.carrier = 12) := by
  classical
  refine ⟨exists_subgroup_card_factorial_in_AffIdealOne (k := 2) (m := 3) (by decide),
    exists_subgroup_card_factorial_in_AffIdealOne (k := 4) (m := 5) (by decide), ?_⟩
  let emb : Equiv.Perm (Fin 3) × Equiv.Perm (Fin 2) → AffIdealOne 5 := fun p =>
    ⟨⟨bvecZero, blockS3S2Mat p⟩, Or.inl (blockS3S2Mat_not_isPermMat p)⟩
  have hemb_mul : ∀ p q, emb p * emb q = emb (q.1 * p.1, q.2 * p.2) := fun p q =>
    Subtype.ext (AffBMat.ext
      (by
        change bvecOr bvecZero (bvecMul bvecZero (blockS3S2Mat q)) = bvecZero
        rw [bvecMul_zero_vec, bvecOr_zero_right])
      (blockS3S2Mat_mul p q))
  have hemb_inj : Function.Injective emb := fun p q h =>
    blockS3S2Mat_injective (congrArg (fun x : AffIdealOne 5 => x.1.A) h)
  let G : MonoidSubgroup (AffIdealOne 5) :=
    { carrier := Set.range emb
      e := emb (1, 1)
      e_mem := ⟨(1, 1), rfl⟩
      mul_mem := by rintro _ _ ⟨p, rfl⟩ ⟨q, rfl⟩; exact ⟨(q.1 * p.1, q.2 * p.2), (hemb_mul p q).symm⟩
      e_mul := by rintro _ ⟨p, rfl⟩; rw [hemb_mul]; simp
      mul_e := by rintro _ ⟨p, rfl⟩; rw [hemb_mul]; simp
      exists_inv := by
        rintro _ ⟨p, rfl⟩
        exact ⟨emb (p.1⁻¹, p.2⁻¹), ⟨(p.1⁻¹, p.2⁻¹), rfl⟩,
          by rw [hemb_mul]; simp, by rw [hemb_mul]; simp⟩ }
  refine ⟨G, ?_⟩
  let eG : (Equiv.Perm (Fin 3) × Equiv.Perm (Fin 2)) ≃ G.carrier :=
    Equiv.ofBijective (fun p => ⟨emb p, ⟨p, rfl⟩⟩)
      ⟨fun p q h => hemb_inj (congrArg Subtype.val h), fun ⟨_, p, hp⟩ => ⟨p, Subtype.ext hp⟩⟩
  have hcard := @Fintype.card_congr _ _ _ G.instFintypeCarrier eG
  exact hcard.symm.trans
    (by rw [Fintype.card_prod, Fintype.card_perm, Fintype.card_perm, Fintype.card_fin, Fintype.card_fin]; decide)

end Lemma3Subgroups

/-! ## Section 4: Exact Layered Skew Circuit Model (`TR14-183` Def. 4) & Lemma 1 -/

section SkewCircuitsAndLemma1

/-- Input literal or constant `1` permitted at an input gate (`TR14-183` Def. 4 & `PROOF.md` §1). -/
inductive InputLit (n : ℕ) where
  | var (i : Fin n) (pos : Bool)
  | constOne
  deriving DecidableEq

/-- Evaluate an input literal on `x : Fin n → Bool`. -/
def InputLit.eval {n : ℕ} (x : Fin n → Bool) : InputLit n → Bool
  | .var i true => x i
  | .var i false => !(x i)
  | .constOne => true

/-- A gate in a layer of a width-`w` layered skew circuit (`TR14-183` Def. 4):
- `input lit`: an input gate (`x_i`, `¬x_i`, or constant `1`);
- `orGate cs`: an unbounded-fan-in `OR` gate over wires `cs` in the previous layer (empty `OR` = `false`);
- `skewAnd a b`: a fan-in-2 `AND` gate over wires `a, b` in the previous layer where `b` is an input gate.
There are NO `NOT` gates, and every gate (including input gates) counts toward width `w`. -/
inductive SkewGate (n w : ℕ) where
  | input (lit : InputLit n)
  | orGate (children : Finset (Fin w))
  | skewAnd (anyChild inputChild : Fin w)
  deriving DecidableEq

def SkewGate.isInput {n w : ℕ} : SkewGate n w → Bool
  | .input _ => true
  | _ => false

/-- Evaluate a single gate given the previous layer's wire values `prev`. -/
def SkewGate.eval {n w : ℕ} (x : Fin n → Bool) (prev : Fin w → Bool) : SkewGate n w → Bool
  | .input lit => lit.eval x
  | .orGate cs => decide (∃ k ∈ cs, prev k = true)
  | .skewAnd a b => prev a && prev b

/-- A strictly layered width-`w` skew circuit on `n` input variables (`TR14-183` Def. 4). -/
structure SkewCircuit (n w : ℕ) where
  layers : List (Fin w → SkewGate n w)
  hnonempty : layers ≠ []
  hlayer0 : ∀ (h0 : 0 < layers.length) (j : Fin w),
    (∃ lit, (layers[0]'h0) j = .input lit) ∨ (layers[0]'h0) j = .orGate ∅
  hskew : ∀ (t : ℕ) (ht : t + 1 < layers.length) (j : Fin w) (a b : Fin w),
    (layers[t + 1]'ht) j = .skewAnd a b → ((layers[t]'(by omega)) b).isInput = true

/-- Layer-by-layer evaluation of a skew circuit at layer `t`. -/
def SkewCircuit.evalAt {n w : ℕ} (C : SkewCircuit n w) (x : Fin n → Bool) :
    ∀ (t : ℕ), t < C.layers.length → (Fin w → Bool)
  | 0, h0 => fun j => ((C.layers[0]'h0) j).eval x (fun _ => false)
  | t + 1, ht => fun j => ((C.layers[t + 1]'ht) j).eval x (C.evalAt x t (by omega))

/-- Output value of a skew circuit at output slot `outSlot` of the final layer. -/
def SkewCircuit.eval {n w : ℕ} (C : SkewCircuit n w) (outSlot : Fin w) (x : Fin n → Bool) : Bool :=
  C.evalAt x (C.layers.length - 1) (Nat.sub_lt (List.length_pos_iff.mpr C.hnonempty) Nat.one_pos) outSlot

/-- Width-monotonicity embedding `SK^w ⊆ SK^{w+1}` (`SkewCircuit n w → SkewCircuit n (w + 1)`):
lifts all wire indices via `Fin.castSucc` and pads the new last slot with `.orGate ∅`. -/
def SkewGate.widen {n w : ℕ} : SkewGate n w → SkewGate n (w + 1)
  | .input lit => .input lit
  | .orGate cs => .orGate (cs.image Fin.castSucc)
  | .skewAnd a b => .skewAnd a.castSucc b.castSucc

def widenLayer {n w : ℕ} (L : Fin w → SkewGate n w) : Fin (w + 1) → SkewGate n (w + 1) :=
  fun j => if h : j.1 < w then (L ⟨j.1, h⟩).widen else .orGate ∅

def SkewCircuit.widen {n w : ℕ} (C : SkewCircuit n w) : SkewCircuit n (w + 1) where
  layers := C.layers.map widenLayer
  hnonempty := by simp [C.hnonempty]
  hlayer0 := by
    intro h0 j
    simp only [List.getElem_map, widenLayer]
    by_cases hj : j.1 < w
    · simp only [hj, ↓reduceDIte]
      rcases C.hlayer0 (by simpa using h0) ⟨j.1, hj⟩ with ⟨lit, hlit⟩ | hor
      · left; exact ⟨lit, by rw [hlit]; rfl⟩
      · right; rw [hor]; simp [SkewGate.widen]
    · right; simp [hj]
  hskew := by
    intro t ht j a b h
    simp only [List.getElem_map, widenLayer] at h ⊢
    by_cases hj : j.1 < w
    · simp only [hj, ↓reduceDIte] at h
      cases hg : (C.layers[t + 1]'(by simpa using ht)) ⟨j.1, hj⟩ with
      | input lit => rw [hg] at h; simp [SkewGate.widen] at h
      | orGate cs => rw [hg] at h; simp [SkewGate.widen] at h
      | skewAnd a' b' =>
        rw [hg] at h; simp only [SkewGate.widen, SkewGate.skewAnd.injEq] at h
        rcases h with ⟨rfl, rfl⟩
        have hb : (b'.castSucc : Fin (w + 1)).1 < w := b'.2
        simp only [hb, ↓reduceDIte]
        have hsk := C.hskew t (by simpa using ht) ⟨j.1, hj⟩ a' b' hg
        cases hprev : (C.layers[t]'(by simp at ht; omega)) b' <;> simp [hprev, SkewGate.isInput, SkewGate.widen] at hsk ⊢
    · simp [hj] at h

lemma SkewCircuit.widen_evalAt {n w : ℕ} (C : SkewCircuit n w) (x : Fin n → Bool)
    (t : ℕ) (ht : t < C.layers.length) (j : Fin w) :
    C.widen.evalAt x t (by simpa [SkewCircuit.widen] using ht) j.castSucc = C.evalAt x t ht j := by
  have hlayer : ∀ (s : ℕ) (hs : s < C.layers.length) (k : Fin w),
      (C.widen.layers[s]'(by simpa [SkewCircuit.widen] using hs)) k.castSucc =
        ((C.layers[s]'hs) k).widen := by
    intro s hs k
    have hL : (List.map widenLayer C.layers)[s]'(by simpa using hs) = widenLayer (C.layers[s]'hs) :=
      List.getElem_map (f := widenLayer) (l := C.layers) (i := s) (h := by simpa using hs)
    change ((List.map widenLayer C.layers)[s]'(by simpa using hs)) k.castSucc = _
    rw [hL]
    simp [widenLayer, k.2]
  induction t generalizing j with
  | zero =>
    rw [SkewCircuit.evalAt, SkewCircuit.evalAt]
    dsimp only
    rw [hlayer 0 ht j]
    cases (C.layers[0]'ht) j with
    | input lit => rfl
    | orGate cs => simp [SkewGate.widen, SkewGate.eval]
    | skewAnd a b => rfl
  | succ t ih =>
    rw [SkewCircuit.evalAt, SkewCircuit.evalAt]
    dsimp only
    rw [hlayer (t + 1) ht j]
    cases (C.layers[t + 1]'ht) j with
    | input lit => rfl
    | orGate cs =>
      simp only [SkewGate.widen, SkewGate.eval]
      apply Bool.eq_iff_iff.mpr
      simp only [decide_eq_true_eq, Finset.mem_image]
      constructor
      · rintro ⟨_, ⟨k, hk, rfl⟩, hval⟩
        exact ⟨k, hk, by rwa [ih (by omega) k] at hval⟩
      · rintro ⟨k, hk, hval⟩
        exact ⟨k.castSucc, ⟨k, hk, rfl⟩, by rw [ih (by omega) k]; exact hval⟩
    | skewAnd a b =>
      simp only [SkewGate.widen, SkewGate.eval, ih (by omega) a, ih (by omega) b]

/-- Width monotonicity (`SK^w ⊆ SK^{w+1}`): widening a circuit preserves length and function computed. -/
theorem SkewCircuit.widen_eval {n w : ℕ} (C : SkewCircuit n w) (outSlot : Fin w) (x : Fin n → Bool) :
    C.widen.eval outSlot.castSucc x = C.eval outSlot x ∧ C.widen.layers.length = C.layers.length := by
  refine ⟨?_, List.length_map ..⟩
  unfold SkewCircuit.eval
  have hlen : C.widen.layers.length = C.layers.length := List.length_map ..
  have hpos : 0 < C.layers.length := List.length_pos_iff.mpr C.hnonempty
  have heq := C.widen_evalAt x (C.layers.length - 1) (Nat.sub_lt hpos Nat.one_pos) outSlot
  convert heq using 2
  rw [hlen]

/-! ### Helper Definitions and Lemmas for Lemma 1 -/

/-- Whether a layer contains at least one `.input` gate. -/
def layerHasInput {n w : ℕ} (L : Fin w → SkewGate n w) : Bool :=
  decide (∃ k : Fin w, (L k).isInput = true)

/-- The ordered list of non-input gate slots in a layer `L`. -/
def nonInputList {n w : ℕ} (L : Fin w → SkewGate n w) : List (Fin w) :=
  (List.finRange w).filter (fun k => !(L k).isInput)

lemma mem_nonInputList {n w : ℕ} (L : Fin w → SkewGate n w) (k : Fin w) :
    k ∈ nonInputList L ↔ (L k).isInput = false := by
  simp [nonInputList]

lemma nonInputList_nodup {n w : ℕ} (L : Fin w → SkewGate n w) : (nonInputList L).Nodup :=
  (List.nodup_finRange w).filter _

lemma nonInputList_length_eq_card {n w : ℕ} (L : Fin w → SkewGate n w) :
    (nonInputList L).length = (Finset.univ.filter (fun k : Fin w => (L k).isInput = false)).card := by
  rw [← List.toFinset_card_of_nodup (nonInputList_nodup L)]
  congr 1; ext k
  simp [nonInputList]

lemma nonInputList_length_le_sub_one {n w : ℕ} {L : Fin w → SkewGate n w}
    (hin : layerHasInput L = true) : (nonInputList L).length ≤ w - 1 := by
  rw [nonInputList_length_eq_card]
  rcases of_decide_eq_true hin with ⟨k₀, hk₀⟩
  have hsub : Finset.univ.filter (fun k : Fin w => (L k).isInput = false) ⊆ Finset.univ.erase k₀ := by
    intro k hk
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hk
    exact Finset.mem_erase.mpr ⟨fun h => by rw [h, hk₀] at hk; exact absurd hk (by decide), Finset.mem_univ k⟩
  calc (Finset.univ.filter (fun k : Fin w => (L k).isInput = false)).card
      ≤ (Finset.univ.erase k₀).card := Finset.card_le_card hsub
    _ = (Finset.univ : Finset (Fin w)).card - 1 := Finset.card_erase_of_mem (Finset.mem_univ k₀)
    _ = w - 1 := by simp

lemma nonInputList_length_le_sub_two {n w : ℕ} {L : Fin w → SkewGate n w}
    {k₁ k₂ : Fin w} (hne : k₁ ≠ k₂) (h1 : (L k₁).isInput = true) (h2 : (L k₂).isInput = true) :
    (nonInputList L).length ≤ w - 2 := by
  rw [nonInputList_length_eq_card]
  have hsub : Finset.univ.filter (fun k : Fin w => (L k).isInput = false) ⊆
      (Finset.univ.erase k₁).erase k₂ := by
    intro k hk
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hk
    refine Finset.mem_erase.mpr ⟨fun h => by rw [h, h2] at hk; exact absurd hk (by decide),
      Finset.mem_erase.mpr ⟨fun h => by rw [h, h1] at hk; exact absurd hk (by decide), Finset.mem_univ k⟩⟩
  have hk2_mem : k₂ ∈ (Finset.univ : Finset (Fin w)).erase k₁ :=
    Finset.mem_erase.mpr ⟨hne.symm, Finset.mem_univ k₂⟩
  calc (Finset.univ.filter (fun k : Fin w => (L k).isInput = false)).card
      ≤ ((Finset.univ.erase k₁).erase k₂).card := Finset.card_le_card hsub
    _ = (Finset.univ.erase k₁).card - 1 := Finset.card_erase_of_mem hk2_mem
    _ = ((Finset.univ : Finset (Fin w)).card - 1) - 1 := by rw [Finset.card_erase_of_mem (Finset.mem_univ k₁)]
    _ = w - 2 := by simp; omega

/-- Map state coordinate `d : Fin (w - 1)` to its non-input gate slot in layer `L` (or `none` if padded). -/
def slotOf {n w : ℕ} (L : Fin w → SkewGate n w) (d : Fin (w - 1)) : Option (Fin w) :=
  (nonInputList L)[d.1]?

lemma exists_slotOf_eq_some {n w : ℕ} {L : Fin w → SkewGate n w} (hin : layerHasInput L = true)
    {k : Fin w} (hk : (L k).isInput = false) :
    ∃ d : Fin (w - 1), slotOf L d = some k := by
  have hmem : k ∈ nonInputList L := (mem_nonInputList L k).mpr hk
  rcases List.mem_iff_getElem.mp hmem with ⟨idx, hidx, hget⟩
  have hle := nonInputList_length_le_sub_one hin
  refine ⟨⟨idx, by omega⟩, ?_⟩
  simp [slotOf, List.getElem?_eq_getElem hidx, hget]

lemma slotOf_eq_some_inj {n w : ℕ} {L : Fin w → SkewGate n w} {d₁ d₂ : Fin (w - 1)} {k : Fin w}
    (h1 : slotOf L d₁ = some k) (h2 : slotOf L d₂ = some k) : d₁ = d₂ := by
  simp only [slotOf, List.getElem?_eq_some_iff] at h1 h2
  rcases h1 with ⟨hd1, hk1⟩
  rcases h2 with ⟨hd2, hk2⟩
  exact Fin.ext ((List.Nodup.getElem_inj_iff (nonInputList_nodup L)).mp (hk1.trans hk2.symm))

/-- State vector `v ∈ {0, 1}^{w-1}` holding the non-input gate values of layer `L` (padded with `false`). -/
def stateVec {n w : ℕ} (L : Fin w → SkewGate n w) (vals : Fin w → Bool) : BVec (w - 1) :=
  fun d => match slotOf L d with | some k => vals k | none => false

/-- The set of input variables queried by `.input` gates in layer `L` (cardinality `≤ w`). -/
def layerQueriedVars {n w : ℕ} (L : Fin w → SkewGate n w) : Finset (Fin n) :=
  Finset.univ.biUnion (fun k : Fin w =>
    match L k with
    | .input (.var i _) => {i}
    | _ => ∅)

lemma card_layerQueriedVars_le {n w : ℕ} (L : Fin w → SkewGate n w) :
    (layerQueriedVars L).card ≤ w := by
  let f : Fin w → Option (Fin n) := fun k =>
    match L k with
    | .input (.var i _) => some i
    | _ => none
  have hsub : (layerQueriedVars L).image some ⊆ Finset.univ.image f := by
    intro o ho
    rcases Finset.mem_image.mp ho with ⟨i, hi, rfl⟩
    rcases Finset.mem_biUnion.mp hi with ⟨k, _, hk⟩
    refine Finset.mem_image.mpr ⟨k, Finset.mem_univ k, ?_⟩
    dsimp [f]
    cases hLk : L k with
    | input lit =>
      rw [hLk] at hk
      cases lit with
      | var j pos => simp only [Finset.mem_singleton] at hk; simp [hk]
      | constOne => simp at hk
    | orGate _ => rw [hLk] at hk; simp at hk
    | skewAnd _ _ => rw [hLk] at hk; simp at hk
  calc (layerQueriedVars L).card
      = ((layerQueriedVars L).image some).card :=
        (Finset.card_image_of_injective _ (Option.some_injective _)).symm
    _ ≤ (Finset.univ.image f).card := Finset.card_le_card hsub
    _ ≤ (Finset.univ : Finset (Fin w)).card := Finset.card_image_le
    _ = w := by simp

lemma inputLit_eval_eq_of_eq_on_layer {n w : ℕ} {L : Fin w → SkewGate n w} {x y : Fin n → Bool}
    (hxy : ∀ i ∈ layerQueriedVars L, x i = y i) {k : Fin w} {lit : InputLit n}
    (hk : L k = .input lit) : lit.eval x = lit.eval y := by
  cases lit with
  | constOne => rfl
  | var i pos =>
    have hi : i ∈ layerQueriedVars L :=
      Finset.mem_biUnion.mpr ⟨k, Finset.mem_univ k, by simp [hk]⟩
    cases pos <;> simp [InputLit.eval, hxy i hi]

/-- Affine propagation `(c_t, a_t)` from an input layer `t0` forward by `steps` layers,
where intermediate layers `t0 + 1 .. t0 + steps - 1` contain NO `.input` gates. -/
def propAffine {n w : ℕ} (C : SkewCircuit n w) (t0 : ℕ) (ht0 : t0 < C.layers.length)
    (x : Fin n → Bool) : (steps : ℕ) → (t0 + steps < C.layers.length) → (Fin w → Bool × BVec (w - 1))
  | 0, _ => fun k =>
      match (C.layers[t0]'ht0) k with
      | .input lit => (lit.eval x, bvecZero)
      | _ => (false, fun d => decide (slotOf (C.layers[t0]'ht0) d = some k))
  | 1, h1 =>
      let prev := propAffine C t0 ht0 x 0 ht0
      fun j =>
        match (C.layers[t0 + 1]'h1) j with
        | .input _ => (false, bvecZero)
        | .orGate cs =>
            (decide (∃ k ∈ cs, (prev k).1 = true),
             fun d => decide (∃ k ∈ cs, (prev k).2 d = true))
        | .skewAnd a b =>
            let u := match (C.layers[t0]'ht0) b with | .input lit => lit.eval x | _ => false
            ((prev a).1 && u, fun d => (prev a).2 d && u)
  | s + 2, h2 =>
      let prev := propAffine C t0 ht0 x (s + 1) (by omega)
      fun j =>
        match (C.layers[t0 + (s + 2)]'h2) j with
        | .orGate cs =>
            (decide (∃ k ∈ cs, (prev k).1 = true),
             fun d => decide (∃ k ∈ cs, (prev k).2 d = true))
        | _ => (false, bvecZero)

private lemma propAffine_zero {n w : ℕ} (C : SkewCircuit n w) (t0 : ℕ) (ht0 : t0 < C.layers.length)
    (x : Fin n → Bool) (h0 : t0 + 0 < C.layers.length) (k : Fin w) :
    propAffine C t0 ht0 x 0 h0 k =
      match (C.layers[t0]'ht0) k with
      | .input lit => (lit.eval x, bvecZero)
      | _ => (false, fun d => decide (slotOf (C.layers[t0]'ht0) d = some k)) := rfl

private lemma propAffine_one {n w : ℕ} (C : SkewCircuit n w) (t0 : ℕ) (ht0 : t0 < C.layers.length)
    (x : Fin n → Bool) (h1 : t0 + 1 < C.layers.length) (j : Fin w) :
    propAffine C t0 ht0 x 1 h1 j =
      match (C.layers[t0 + 1]'h1) j with
      | .input _ => (false, bvecZero)
      | .orGate cs =>
          (decide (∃ k ∈ cs, (propAffine C t0 ht0 x 0 ht0 k).1 = true),
           fun d => decide (∃ k ∈ cs, (propAffine C t0 ht0 x 0 ht0 k).2 d = true))
      | .skewAnd a b =>
          let u := match (C.layers[t0]'ht0) b with | .input lit => lit.eval x | _ => false
          ((propAffine C t0 ht0 x 0 ht0 a).1 && u, fun d => (propAffine C t0 ht0 x 0 ht0 a).2 d && u) := rfl

private lemma propAffine_succ_succ {n w : ℕ} (C : SkewCircuit n w) (t0 : ℕ) (ht0 : t0 < C.layers.length)
    (x : Fin n → Bool) (s : ℕ) (h2 : t0 + (s + 2) < C.layers.length) (j : Fin w) :
    propAffine C t0 ht0 x (s + 2) h2 j =
      match (C.layers[t0 + (s + 2)]'h2) j with
      | .orGate cs =>
          (decide (∃ k ∈ cs, (propAffine C t0 ht0 x (s + 1) (by omega) k).1 = true),
           fun d => decide (∃ k ∈ cs, (propAffine C t0 ht0 x (s + 1) (by omega) k).2 d = true))
      | _ => (false, bvecZero) := rfl

/-- Exact evaluation invariant for `propAffine`. -/
private lemma propAffine_eval {n w : ℕ} (C : SkewCircuit n w) (t0 : ℕ) (ht0 : t0 < C.layers.length)
    (hin0 : layerHasInput (C.layers[t0]'ht0) = true) (x : Fin n → Bool) :
    ∀ (steps : ℕ) (hs : t0 + steps < C.layers.length),
      (∀ r : ℕ, 1 ≤ r → (hr : r < steps) → layerHasInput (C.layers[t0 + r]'(by omega)) = false) →
      ∀ j : Fin w, (steps = 0 ∨ ((C.layers[t0 + steps]'hs) j).isInput = false) →
        C.evalAt x (t0 + steps) hs j =
          ((propAffine C t0 ht0 x steps hs j).1 ||
            decide (∃ d : Fin (w - 1),
              (propAffine C t0 ht0 x steps hs j).2 d = true ∧
              stateVec (C.layers[t0]'ht0) (C.evalAt x t0 ht0) d = true)) := by
  intro steps
  induction steps with
  | zero =>
    intro hs _ j _
    change C.evalAt x t0 ht0 j = _
    rw [propAffine_zero]
    cases hgate : (C.layers[t0]'ht0) j with
    | input lit =>
      have heval : C.evalAt x t0 ht0 j = lit.eval x := by
        cases t0 with
        | zero => simp [SkewCircuit.evalAt, hgate, SkewGate.eval]
        | succ t' => simp [SkewCircuit.evalAt, hgate, SkewGate.eval]
      simp [bvecZero, heval]
    | orGate cs =>
      have hni : ((C.layers[t0]'ht0) j).isInput = false := by simp [hgate, SkewGate.isInput]
      rcases exists_slotOf_eq_some hin0 hni with ⟨d0, hd0⟩
      simp only [Bool.false_or]
      apply Bool.eq_iff_iff.mpr
      simp only [decide_eq_true_eq]
      constructor
      · intro hj
        exact ⟨d0, hd0, by simp [stateVec, hd0, hj]⟩
      · rintro ⟨d, hd, hval⟩
        simp only [stateVec, hd] at hval; exact hval
    | skewAnd a b =>
      have hni : ((C.layers[t0]'ht0) j).isInput = false := by simp [hgate, SkewGate.isInput]
      rcases exists_slotOf_eq_some hin0 hni with ⟨d0, hd0⟩
      simp only [Bool.false_or]
      apply Bool.eq_iff_iff.mpr
      simp only [decide_eq_true_eq]
      constructor
      · intro hj
        exact ⟨d0, hd0, by simp [stateVec, hd0, hj]⟩
      · rintro ⟨d, hd, hval⟩
        simp only [stateVec, hd] at hval; exact hval
  | succ s ih =>
    intro hs hnoin j hj
    have hj_ni : ((C.layers[t0 + (s + 1)]'hs) j).isInput = false := by
      rcases hj with h0 | hni; omega; exact hni
    cases s with
    | zero =>
      -- Step `t0 → t0 + 1`
      have hprev : ∀ k : Fin w, C.evalAt x t0 ht0 k =
          ((propAffine C t0 ht0 x 0 ht0 k).1 ||
            decide (∃ d : Fin (w - 1),
              (propAffine C t0 ht0 x 0 ht0 k).2 d = true ∧
              stateVec (C.layers[t0]'ht0) (C.evalAt x t0 ht0) d = true)) :=
        fun k => ih ht0 (fun _ _ h2 => by omega) k (Or.inl rfl)
      change ((C.layers[t0 + 1]'hs) j).eval x (C.evalAt x t0 ht0) = _
      rw [propAffine_one]
      cases hgate : (C.layers[t0 + 1]'hs) j with
      | input lit => simp [hgate, SkewGate.isInput] at hj_ni
      | orGate cs =>
        simp only [SkewGate.eval]
        apply Bool.eq_iff_iff.mpr
        simp only [Bool.or_eq_true, decide_eq_true_eq]
        constructor
        · rintro ⟨k, hk, hval⟩
          rw [hprev k] at hval
          simp only [Bool.or_eq_true, decide_eq_true_eq] at hval
          rcases hval with h1 | ⟨d, hd, hv⟩
          · exact Or.inl ⟨k, hk, h1⟩
          · exact Or.inr ⟨d, ⟨k, hk, hd⟩, hv⟩
        · rintro (⟨k, hk, h1⟩ | ⟨d, ⟨k, hk, hd⟩, hv⟩)
          · exact ⟨k, hk, by rw [hprev k]; simp [h1]⟩
          · exact ⟨k, hk, by rw [hprev k]; simp only [Bool.or_eq_true, decide_eq_true_eq]; exact Or.inr ⟨d, hd, hv⟩⟩
      | skewAnd a b =>
        have hb_in : ((C.layers[t0]'ht0) b).isInput = true := C.hskew t0 hs j a b hgate
        cases hgb : (C.layers[t0]'ht0) b with
        | orGate _ => simp [hgb, SkewGate.isInput] at hb_in
        | skewAnd _ _ => simp [hgb, SkewGate.isInput] at hb_in
        | input lit =>
          have hval_b : C.evalAt x t0 ht0 b = lit.eval x := by
            cases t0 with
            | zero => simp [SkewCircuit.evalAt, hgb, SkewGate.eval]
            | succ t' => simp [SkewCircuit.evalAt, hgb, SkewGate.eval]
          simp only [SkewGate.eval, hgb, hval_b, hprev a]
          apply Bool.eq_iff_iff.mpr
          simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq]
          constructor
          · rintro ⟨h1 | ⟨d, hd, hv⟩, hu⟩
            · exact Or.inl ⟨h1, hu⟩
            · exact Or.inr ⟨d, ⟨hd, hu⟩, hv⟩
          · rintro (⟨h1, hu⟩ | ⟨d, ⟨hd, hu⟩, hv⟩)
            · exact ⟨Or.inl h1, hu⟩
            · exact ⟨Or.inr ⟨d, hd, hv⟩, hu⟩
    | succ s' =>
      -- Step `t0 + (s' + 1) → t0 + (s' + 2)`: previous layer `t0 + (s' + 1)` has NO `.input` gates!
      have hprev_noin : layerHasInput (C.layers[t0 + (s' + 1)]'(by omega)) = false :=
        hnoin (s' + 1) (by omega) (by omega)
      have hprev_all_ni : ∀ k : Fin w, ((C.layers[t0 + (s' + 1)]'(by omega)) k).isInput = false := by
        intro k
        cases hk : ((C.layers[t0 + (s' + 1)]'(by omega)) k).isInput
        · rfl
        · exfalso
          have htrue : layerHasInput (C.layers[t0 + (s' + 1)]'(by omega)) = true :=
            decide_eq_true ⟨k, hk⟩
          rw [htrue] at hprev_noin; exact absurd hprev_noin (by decide)
      have hprev := fun k => ih (by omega)
        (fun r hr1 hr2 => hnoin r hr1 (by omega)) k (Or.inr (hprev_all_ni k))
      change ((C.layers[t0 + (s' + 2)]'hs) j).eval x (C.evalAt x (t0 + (s' + 1)) (by omega)) = _
      rw [propAffine_succ_succ]
      cases hgate : (C.layers[t0 + (s' + 2)]'hs) j with
      | input lit => simp [hgate, SkewGate.isInput] at hj_ni
      | skewAnd a b =>
        exfalso
        have hgate' : (C.layers[(t0 + (s' + 1)) + 1]'(by omega)) j = .skewAnd a b := by
          convert hgate using 2
        have hsk := C.hskew (t0 + (s' + 1)) (by omega) j a b hgate'
        rw [hprev_all_ni b] at hsk; exact absurd hsk (by decide)
      | orGate cs =>
        simp only [SkewGate.eval]
        apply Bool.eq_iff_iff.mpr
        simp only [Bool.or_eq_true, decide_eq_true_eq]
        constructor
        · rintro ⟨k, hk, hval⟩
          rw [hprev k] at hval
          simp only [Bool.or_eq_true, decide_eq_true_eq] at hval
          rcases hval with h1 | ⟨d, hd, hv⟩
          · exact Or.inl ⟨k, hk, h1⟩
          · exact Or.inr ⟨d, ⟨k, hk, hd⟩, hv⟩
        · rintro (⟨k, hk, h1⟩ | ⟨d, ⟨k, hk, hd⟩, hv⟩)
          · exact ⟨k, hk, by rw [hprev k]; simp [h1]⟩
          · exact ⟨k, hk, by rw [hprev k]; simp only [Bool.or_eq_true, decide_eq_true_eq]; exact Or.inr ⟨d, hd, hv⟩⟩

/-- Local variable dependence of `propAffine`: depends ONLY on variables queried in layer `t0`. -/
private lemma propAffine_dep {n w : ℕ} (C : SkewCircuit n w) (t0 : ℕ) (ht0 : t0 < C.layers.length)
    {x y : Fin n → Bool} (hxy : ∀ i ∈ layerQueriedVars (C.layers[t0]'ht0), x i = y i) :
    ∀ (steps : ℕ) (hs : t0 + steps < C.layers.length),
      propAffine C t0 ht0 x steps hs = propAffine C t0 ht0 y steps hs := by
  intro steps
  induction steps with
  | zero =>
    intro hs; funext k
    rw [propAffine_zero, propAffine_zero]
    cases hk : (C.layers[t0]'ht0) k with
    | input lit => simp [inputLit_eval_eq_of_eq_on_layer hxy hk]
    | orGate _ => rfl
    | skewAnd _ _ => rfl
  | succ s ih =>
    intro hs
    cases s with
    | zero =>
      have h0 := ih ht0
      funext j; rw [propAffine_one, propAffine_one, h0]
      cases (C.layers[t0 + 1]'hs) j with
      | input _ => rfl
      | orGate _ => rfl
      | skewAnd a b =>
        dsimp only
        cases hgb : (C.layers[t0]'ht0) b with
        | input lit => simp only [inputLit_eval_eq_of_eq_on_layer hxy hgb]
        | orGate _ => rfl
        | skewAnd _ _ => rfl
    | succ s' =>
      have hprev := ih (by omega)
      funext j; rw [propAffine_succ_succ, propAffine_succ_succ, hprev]

/-- If layer `t0` has `≥ 2` input gates (`w ≥ 3`), row `w - 2` of the linear block in `propAffine`
is identically `false` at every downstream layer. -/
private lemma propAffine_row_false_of_two_inputs {n w : ℕ} (hw : 3 ≤ w) (C : SkewCircuit n w)
    (t0 : ℕ) (ht0 : t0 < C.layers.length)
    {k₁ k₂ : Fin w} (hne : k₁ ≠ k₂)
    (h1 : ((C.layers[t0]'ht0) k₁).isInput = true) (h2 : ((C.layers[t0]'ht0) k₂).isInput = true)
    (x : Fin n → Bool) :
    ∀ (steps : ℕ) (hs : t0 + steps < C.layers.length) (j : Fin w),
      (propAffine C t0 ht0 x steps hs j).2 ⟨w - 2, by omega⟩ = false := by
  have hlen := nonInputList_length_le_sub_two hne h1 h2
  have hnone : slotOf (C.layers[t0]'ht0) ⟨w - 2, by omega⟩ = none := by
    simp [slotOf, List.getElem?_eq_none (by omega)]
  intro steps
  induction steps with
  | zero =>
    intro hs j
    rw [propAffine_zero]
    cases hgate : (C.layers[t0]'ht0) j <;> simp [bvecZero, hnone]
  | succ s ih =>
    intro hs j
    cases s with
    | zero =>
      rw [propAffine_one]
      cases hgate : (C.layers[t0 + 1]'hs) j with
      | input _ => rfl
      | orGate cs =>
        simp only [decide_eq_false_iff_not, not_exists, not_and]
        intro k _ hk; rw [ih ht0 k] at hk; exact absurd hk (by decide)
      | skewAnd a b =>
        simp [ih ht0 a]
    | succ s' =>
      rw [propAffine_succ_succ]
      cases hgate : (C.layers[t0 + (s' + 2)]'hs) j with
      | input _ => rfl
      | skewAnd _ _ => rfl
      | orGate cs =>
        simp only [decide_eq_false_iff_not, not_exists, not_and]
        intro k _ hk; rw [ih (by omega) k] at hk; exact absurd hk (by decide)

/-- If layer `t0` has a unique input gate at slot `b₀` (with literal `lit₀`), the linear block
`(propAffine ...).2` is entrywise monotone in the single Boolean bit `lit₀.eval x`. -/
private lemma propAffine_mono_of_one_input {n w : ℕ} (C : SkewCircuit n w)
    (t0 : ℕ) (ht0 : t0 < C.layers.length) (b₀ : Fin w) (lit₀ : InputLit n)
    (hb₀ : (C.layers[t0]'ht0) b₀ = .input lit₀)
    (huniq : ∀ k : Fin w, ((C.layers[t0]'ht0) k).isInput = true → k = b₀)
    {x y : Fin n → Bool} (hxy : lit₀.eval x = true → lit₀.eval y = true) :
    ∀ (steps : ℕ) (hs : t0 + steps < C.layers.length) (j : Fin w) (d : Fin (w - 1)),
      (propAffine C t0 ht0 x steps hs j).2 d = true →
      (propAffine C t0 ht0 y steps hs j).2 d = true := by
  intro steps
  induction steps with
  | zero =>
    intro hs j d h
    rw [propAffine_zero] at h ⊢
    cases hgate : (C.layers[t0]'ht0) j <;> simpa [hgate] using h
  | succ s ih =>
    intro hs j d h
    cases s with
    | zero =>
      rw [propAffine_one] at h ⊢
      cases hgate : (C.layers[t0 + 1]'hs) j with
      | input _ => simp [hgate, bvecZero] at h
      | orGate cs =>
        simp only [hgate, decide_eq_true_eq] at h ⊢
        rcases h with ⟨k, hk, hkd⟩
        exact ⟨k, hk, ih ht0 k d hkd⟩
      | skewAnd a b =>
        have hb_eq : b = b₀ := huniq b (C.hskew t0 hs j a b hgate)
        subst hb_eq
        simp only [hgate, hb₀, Bool.and_eq_true] at h ⊢
        exact ⟨ih ht0 a d h.1, hxy h.2⟩
    | succ s' =>
      rw [propAffine_succ_succ] at h ⊢
      cases hgate : (C.layers[t0 + (s' + 2)]'hs) j with
      | input _ => simp [hgate, bvecZero] at h
      | skewAnd _ _ => simp [hgate, bvecZero] at h
      | orGate cs =>
        simp only [hgate, decide_eq_true_eq] at h ⊢
        rcases h with ⟨k, hk, hkd⟩
        exact ⟨k, hk, ih (by omega) k d hkd⟩

/-- Helper: If no layer `< t` has an input gate, then `C.evalAt x t` on non-input gates is
completely independent of `x`. -/
private lemma evalAt_indep_before_first_input {n w : ℕ} (C : SkewCircuit n w)
    (x y : Fin n → Bool) :
    ∀ (t : ℕ) (ht : t < C.layers.length),
      (∀ (r : ℕ) (hr : r < t), layerHasInput (C.layers[r]'(by omega)) = false) →
      ∀ j : Fin w, ((C.layers[t]'ht) j).isInput = false →
        C.evalAt x t ht j = C.evalAt y t ht j := by
  intro t
  induction t with
  | zero =>
    intro h0 _ j hni
    rcases C.hlayer0 h0 j with ⟨lit, hlit⟩ | hor
    · simp [hlit, SkewGate.isInput] at hni
    · simp [SkewCircuit.evalAt, hor, SkewGate.eval]
  | succ t ih =>
    intro ht hno j hni
    have hprev_noin : layerHasInput (C.layers[t]'(by omega)) = false := hno t (Nat.lt_succ_self t)
    have hprev_all_ni : ∀ k : Fin w, ((C.layers[t]'(by omega)) k).isInput = false := by
      intro k
      cases hk : ((C.layers[t]'(by omega)) k).isInput
      · rfl
      · exfalso
        have htrue : layerHasInput (C.layers[t]'(by omega)) = true := decide_eq_true ⟨k, hk⟩
        rw [htrue] at hprev_noin; exact absurd hprev_noin (by decide)
    have hprev_eq : ∀ k : Fin w, C.evalAt x t (by omega) k = C.evalAt y t (by omega) k :=
      fun k => ih (by omega) (fun r hr => hno r (by omega)) k (hprev_all_ni k)
    cases hgate : (C.layers[t + 1]'ht) j with
    | input lit => simp [hgate, SkewGate.isInput] at hni
    | skewAnd a b =>
      exfalso
      have hsk := C.hskew t ht j a b hgate
      rw [hprev_all_ni b] at hsk; exact absurd hsk (by decide)
    | orGate cs =>
      simp only [SkewCircuit.evalAt, hgate, SkewGate.eval]
      congr 1; apply propext
      constructor
      · rintro ⟨k, hk, hval⟩; exact ⟨k, hk, by rw [← hprev_eq k]; exact hval⟩
      · rintro ⟨k, hk, hval⟩; exact ⟨k, hk, by rw [hprev_eq k]; exact hval⟩

/-- **Lemma 1 (`PROOF.md` §1 — Affine Monoid Representation & Monotone Permutation Uniqueness):**
For every `n`, every width `w ≥ 3`, every layered skew circuit `C : SkewCircuit n w`, and every
output slot `outSlot : Fin w`:
- Either `C` has no input gates and computes a constant Boolean function;
- Or there exist `L` (`1 ≤ L ≤ C.layers.length`), a hardwired initial vector `v_init : BVec (w - 1)`,
  `L` local variable subsets `vars_j ⊆ Fin n` with `|vars_j| ≤ w`, `L` local transition functions
  `M_j : (Fin n → Bool) → AffBMat (w - 1)`, and `L` fixed input-independent candidate permutations
  `P_j : Equiv.Perm (Fin (w - 1))` such that:
  1. **(Exact Simulation)** `∀ x, C.eval outSlot x = (AffBMat.act v_init (List.ofFn (fun j => M j x)).prod) ⟨0, _⟩`;
  2. **(Local Dependence `≤ w` Variables)** Each `M j x` depends only on `x` restricted to `vars j`;
  3. **(Monotone Permutation Uniqueness)** `∀ j x, IsPermMat (M j x).A → (M j x).A = permMat (P j)`,
     and for the final transition `j = L - 1`, `¬ IsPermMat (M ⟨L - 1, _⟩ x).A` ALWAYS. -/
theorem lemma1_affine_representation {n w : ℕ} (hw : 3 ≤ w) (C : SkewCircuit n w)
    (outSlot : Fin w) :
    (∃ b : Bool, ∀ x : Fin n → Bool, C.eval outSlot x = b) ∨
    (∃ (L : ℕ) (hLpos : 1 ≤ L) (_hLle : L ≤ C.layers.length)
       (v_init : BVec (w - 1))
       (vars : Fin L → Finset (Fin n))
       (M : Fin L → (Fin n → Bool) → AffBMat (w - 1))
       (P : Fin L → Equiv.Perm (Fin (w - 1))),
      (∀ j, (vars j).card ≤ w) ∧
      (∀ j x y, (∀ i ∈ vars j, x i = y i) → M j x = M j y) ∧
      (∀ j x, IsPermMat (M j x).A → (M j x).A = permMat (P j)) ∧
      (∀ x, ¬ IsPermMat (M ⟨L - 1, by omega⟩ x).A) ∧
      (∀ x, C.eval outSlot x =
        AffBMat.act v_init (List.ofFn (fun j => M j x)).prod ⟨0, by omega⟩)) := by
  let ℓ₀ := C.layers.length
  have hℓ₀_pos : 0 < ℓ₀ := List.length_pos_iff.mpr C.hnonempty
  -- `X` is the strictly increasing list of all layer indices containing at least one `.input` gate.
  let X : List (Fin ℓ₀) := (List.finRange ℓ₀).filter (fun t => layerHasInput (C.layers[t.1]'t.2))
  by_cases hXnil : X = []
  · -- Case `L = 0`: no layer has any input gate, so `C.eval outSlot` is constant!
    left
    have hall_noin : ∀ r (hr : r < ℓ₀), layerHasInput (C.layers[r]'hr) = false := by
      intro r hr
      cases h : layerHasInput (C.layers[r]'hr)
      · rfl
      · exfalso
        have hmem : (⟨r, hr⟩ : Fin ℓ₀) ∈ X := by
          simp [X, h]
        rw [hXnil] at hmem; exact List.not_mem_nil hmem
    refine ⟨C.eval outSlot (fun _ => false), fun x => ?_⟩
    unfold SkewCircuit.eval
    apply evalAt_indep_before_first_input C x (fun _ => false) (ℓ₀ - 1) (Nat.sub_lt hℓ₀_pos Nat.one_pos)
    · intro r hr; exact hall_noin r (by omega)
    · have hni := hall_noin (ℓ₀ - 1) (Nat.sub_lt hℓ₀_pos Nat.one_pos)
      cases hk : ((C.layers[ℓ₀ - 1]'(Nat.sub_lt hℓ₀_pos Nat.one_pos)) outSlot).isInput
      · rfl
      · exfalso
        have htrue : layerHasInput (C.layers[ℓ₀ - 1]'(Nat.sub_lt hℓ₀_pos Nat.one_pos)) = true :=
          decide_eq_true ⟨outSlot, hk⟩
        rw [htrue] at hni; exact absurd hni (by decide)
  · -- Case `L = X.length ≥ 1`
    right
    let L := X.length
    have hLpos : 1 ≤ L := Nat.succ_le_of_lt (List.length_pos_iff.mpr hXnil)
    have hLle : L ≤ ℓ₀ := by
      calc X.length ≤ (List.finRange ℓ₀).length := List.length_filter_le ..
        _ = ℓ₀ := List.length_finRange
    -- Strict monotonicity and completeness of `X`:
    have hX_sorted : X.Pairwise (fun a b : Fin ℓ₀ => a.1 < b.1) := by
      have hfin : (List.finRange ℓ₀).Pairwise (fun a b : Fin ℓ₀ => a.1 < b.1) := by
        rw [List.pairwise_iff_getElem]
        intro i j hi hj hij
        simpa using hij
      exact hfin.filter _
    have hX_lt : ∀ (j₁ j₂ : Fin L), j₁.1 < j₂.1 → (X[j₁.1]'j₁.2).1 < (X[j₂.1]'j₂.2).1 :=
      fun j₁ j₂ h => List.pairwise_iff_getElem.mp hX_sorted j₁.1 j₂.1 j₁.2 j₂.2 h
    have hX_hasIn : ∀ j : Fin L, layerHasInput (C.layers[(X[j.1]'j.2).1]'(X[j.1]'j.2).2) = true := by
      intro j
      have hmem : X[j.1]'j.2 ∈ X := List.getElem_mem j.2
      simp only [X, List.mem_filter, List.mem_finRange, true_and] at hmem
      exact hmem
    have hX_noIn_before : ∀ (r : ℕ) (hr : r < (X[0]'(by omega)).1),
        layerHasInput (C.layers[r]'(Nat.lt_trans hr (X[0]'(by omega)).2)) = false := by
      intro r hr
      have hrℓ : r < ℓ₀ := Nat.lt_trans hr (X[0]'(by omega)).2
      cases h : layerHasInput (C.layers[r]'hrℓ)
      · rfl
      · exfalso
        have hmem : (⟨r, hrℓ⟩ : Fin ℓ₀) ∈ X := by simp [X, h]
        rcases List.mem_iff_getElem.mp hmem with ⟨idx, hidx, hget⟩
        cases idx with
        | zero =>
          have hEq : r = (X[0]'(by omega)).1 := congrArg Fin.val hget.symm
          omega
        | succ idx' =>
          have hlt := hX_lt ⟨0, by omega⟩ ⟨idx' + 1, hidx⟩ (Nat.succ_pos idx')
          dsimp only at hlt
          have hEq : r = (X[idx' + 1]'hidx).1 := congrArg Fin.val hget.symm
          omega
    have hX_noIn_between : ∀ (j : Fin L) (hj : j.1 + 1 < L) (r : ℕ),
        (X[j.1]'j.2).1 < r → (hr2 : r < (X[j.1 + 1]'hj).1) →
        layerHasInput (C.layers[r]'(Nat.lt_trans hr2 (X[j.1 + 1]'hj).2)) = false := by
      intro j hj r hr1 hr2
      have hrℓ : r < ℓ₀ := Nat.lt_trans hr2 (X[j.1 + 1]'hj).2
      cases h : layerHasInput (C.layers[r]'hrℓ)
      · rfl
      · exfalso
        have hmem : (⟨r, hrℓ⟩ : Fin ℓ₀) ∈ X := by simp [X, h]
        rcases List.mem_iff_getElem.mp hmem with ⟨idx, hidx, hget⟩
        have hEq : r = (X[idx]'hidx).1 := congrArg Fin.val hget.symm
        by_cases h1 : idx ≤ j.1
        · by_cases h1e : idx = j.1
          · subst h1e; omega
          · have hlt := hX_lt ⟨idx, hidx⟩ j (by dsimp only; omega)
            dsimp only at hlt; omega
        · by_cases h2e : idx = j.1 + 1
          · subst h2e; omega
          · have hlt := hX_lt ⟨j.1 + 1, hj⟩ ⟨idx, hidx⟩ (by dsimp only; omega)
            dsimp only at hlt; omega
    have hX_noIn_after : ∀ (r : ℕ), (X[L - 1]'(by omega)).1 < r → (hr2 : r < ℓ₀) →
        layerHasInput (C.layers[r]'hr2) = false := by
      intro r hr1 hr2
      cases h : layerHasInput (C.layers[r]'hr2)
      · rfl
      · exfalso
        have hmem : (⟨r, hr2⟩ : Fin ℓ₀) ∈ X := by simp [X, h]
        rcases List.mem_iff_getElem.mp hmem with ⟨idx, hidx, hget⟩
        have hEq : r = (X[idx]'hidx).1 := congrArg Fin.val hget.symm
        by_cases he : idx = L - 1
        · subst he; omega
        · have hlt := hX_lt ⟨idx, hidx⟩ ⟨L - 1, by omega⟩ (by dsimp only; omega)
          dsimp only at hlt; omega
    -- Hardwired initial vector `v_init` = state at first input layer `X[0]`
    let tFirst := X[0]'(by omega)
    let v_init : BVec (w - 1) :=
      stateVec (C.layers[tFirst.1]'tFirst.2) (C.evalAt (fun _ => false) tFirst.1 tFirst.2)
    have hv_init_eq : ∀ x : Fin n → Bool,
        stateVec (C.layers[tFirst.1]'tFirst.2) (C.evalAt x tFirst.1 tFirst.2) = v_init := by
      intro x; funext d
      simp only [stateVec, v_init]
      cases hs : slotOf (C.layers[tFirst.1]'tFirst.2) d with
      | none => rfl
      | some k =>
        have hmem : k ∈ nonInputList (C.layers[tFirst.1]'tFirst.2) := by
          simp only [slotOf, List.getElem?_eq_some_iff] at hs
          rcases hs with ⟨hd, rfl⟩; exact List.getElem_mem hd
        exact evalAt_indep_before_first_input C x (fun _ => false) tFirst.1 tFirst.2
          hX_noIn_before k ((mem_nonInputList _ k).mp hmem)
    -- Local variable sets `vars j`
    let vars : Fin L → Finset (Fin n) := fun j =>
      layerQueriedVars (C.layers[(X[j.1]'j.2).1]'(X[j.1]'j.2).2)
    -- Transition matrices `M j x : AffBMat (w - 1)`
    let M : Fin L → (Fin n → Bool) → AffBMat (w - 1) := fun j x =>
      let t0 := X[j.1]'j.2
      if hj : j.1 + 1 < L then
        let t1 := X[j.1 + 1]'hj
        have hlt : t0.1 < t1.1 := hX_lt j ⟨j.1 + 1, hj⟩ (Nat.lt_succ_self j.1)
        let steps := t1.1 - t0.1
        have hs : t0.1 + steps < ℓ₀ := by dsimp [steps]; omega
        let pa := propAffine C t0.1 t0.2 x steps hs
        { c := fun col =>
            match slotOf (C.layers[t1.1]'t1.2) col with
            | some k => (pa k).1
            | none => false
          A := fun d col =>
            match slotOf (C.layers[t1.1]'t1.2) col with
            | some k => (pa k).2 d
            | none => false }
      else
        let tLast : Fin ℓ₀ := ⟨ℓ₀ - 1, Nat.sub_lt hℓ₀_pos Nat.one_pos⟩
        let steps := tLast.1 - t0.1
        have hs : t0.1 + steps < ℓ₀ := by dsimp [steps, tLast]; omega
        let pa := propAffine C t0.1 t0.2 x steps hs
        { c := fun col => if col.1 = 0 then (pa outSlot).1 else false
          A := fun d col => if col.1 = 0 then (pa outSlot).2 d else false }
    -- Prove Monotone Permutation Uniqueness for every `j : Fin L`:
    have huniq_perm : ∀ j : Fin L, ∃ Pj : Equiv.Perm (Fin (w - 1)),
        ∀ x : Fin n → Bool, IsPermMat (M j x).A → (M j x).A = permMat Pj := by
      intro j
      let t0 := X[j.1]'j.2
      by_cases hj : j.1 + 1 < L
      · -- Check whether layer `t0` has `≥ 2` input gates or exactly `1` input gate!
        by_cases htwo : ∃ k₁ k₂ : Fin w, k₁ ≠ k₂ ∧
            ((C.layers[t0.1]'t0.2) k₁).isInput = true ∧ ((C.layers[t0.1]'t0.2) k₂).isInput = true
        · rcases htwo with ⟨k₁, k₂, hne, hk₁, hk₂⟩
          refine ⟨1, fun x hP => ?_⟩
          exfalso
          rcases hP with ⟨σ, hσ⟩
          have hrow := congrFun (congrFun hσ ⟨w - 2, by omega⟩) (σ ⟨w - 2, by omega⟩)
          simp only [permMat, decide_true, M, hj, ↓reduceDIte] at hrow
          cases hslot : slotOf (C.layers[(X[j.1 + 1]'hj).1]'(X[j.1 + 1]'hj).2) (σ ⟨w - 2, by omega⟩) with
          | none => simp [hslot] at hrow
          | some k =>
            simp only [hslot] at hrow
            have hlt_t01 : t0.1 < (X[j.1 + 1]'hj).1 := hX_lt j ⟨j.1 + 1, hj⟩ (Nat.lt_succ_self j.1)
            have hfalse := propAffine_row_false_of_two_inputs hw C t0.1 t0.2 hne hk₁ hk₂ x
              ((X[j.1 + 1]'hj).1 - t0.1) (by omega) k
            rw [hfalse] at hrow; exact absurd hrow (by decide)
        · -- Layer `t0` has a UNIQUE input gate `b₀` with literal `lit₀`!
          push Not at htwo
          rcases of_decide_eq_true (hX_hasIn j) with ⟨b₀, hb₀_in⟩
          have hb₀_in' : ((C.layers[t0.1]'t0.2) b₀).isInput = true := hb₀_in
          have huniq_b : ∀ k : Fin w, ((C.layers[t0.1]'t0.2) k).isInput = true → k = b₀ := by
            intro k hk; by_contra hne; exact htwo k b₀ hne hk hb₀_in'
          cases hgb₀ : (C.layers[t0.1]'t0.2) b₀ with
          | orGate _ => rw [hgb₀] at hb₀_in'; simp [SkewGate.isInput] at hb₀_in'
          | skewAnd _ _ => rw [hgb₀] at hb₀_in'; simp [SkewGate.isInput] at hb₀_in'
          | input lit₀ =>
            -- For ANY `x, y`, `(M j x).A` and `(M j y).A` are comparable via `lit₀.eval x` vs `lit₀.eval y`!
            have hcomp : ∀ x y : Fin n → Bool, IsPermMat (M j x).A → IsPermMat (M j y).A →
                (M j x).A = (M j y).A := by
              intro x y hPx hPy
              have hle_of : ∀ a b : Fin n → Bool, (lit₀.eval a = true → lit₀.eval b = true) →
                  bmatLe (M j a).A (M j b).A := by
                intro a b hab d col hval
                simp only [M, hj, ↓reduceDIte] at hval ⊢
                cases hslot : slotOf (C.layers[(X[j.1 + 1]'hj).1]'(X[j.1 + 1]'hj).2) col with
                | none => simp [hslot] at hval
                | some k =>
                  simp only [hslot] at hval ⊢
                  exact propAffine_mono_of_one_input C t0.1 t0.2 b₀ lit₀ hgb₀ huniq_b hab _ _ k d hval
              cases hx : lit₀.eval x <;> cases hy : lit₀.eval y
              · exact permMat_eq_of_le hPx hPy (hle_of x y (by simp [hx]))
              · exact permMat_eq_of_le hPx hPy (hle_of x y (by simp [hx]))
              · exact (permMat_eq_of_le hPy hPx (hle_of y x (by simp [hy]))).symm
              · exact permMat_eq_of_le hPx hPy (hle_of x y (by simp [hy]))
            by_cases hex : ∃ x₀ : Fin n → Bool, IsPermMat (M j x₀).A
            · rcases hex with ⟨x₀, ⟨P₀, hP₀⟩⟩
              exact ⟨P₀, fun x hPx => (hcomp x x₀ hPx ⟨P₀, hP₀⟩).trans hP₀⟩
            · push Not at hex
              exact ⟨1, fun x hPx => (hex x hPx).elim⟩
      · -- Final transition `j = L - 1`: column `1` is identically `false`, so NEVER a permutation!
        refine ⟨1, fun x hP => ?_⟩
        exfalso
        rcases hP with ⟨σ, hσ⟩
        have hcol1 := congrFun (congrFun hσ (σ.symm ⟨1, by omega⟩)) ⟨1, by omega⟩
        simp [permMat, M, hj] at hcol1
    choose P hP using huniq_perm
    refine ⟨L, hLpos, hLle, v_init, vars, M, P, ?_, ?_, hP, ?_, ?_⟩
    · -- `(vars j).card ≤ w`
      intro j; exact card_layerQueriedVars_le _
    · -- Local dependence on `vars j`
      intro j x y hxy
      simp only [M]
      by_cases hj : j.1 + 1 < L
      · simp only [hj, ↓reduceDIte]
        have hstep_lt : (X[j.1]'j.2).1 + ((X[j.1 + 1]'hj).1 - (X[j.1]'j.2).1) < C.layers.length := by
          have := hX_lt j ⟨j.1 + 1, hj⟩ (Nat.lt_succ_self j.1)
          have := (X[j.1 + 1]'hj).2
          omega
        have hpa := propAffine_dep C (X[j.1]'j.2).1 (X[j.1]'j.2).2 hxy
          ((X[j.1 + 1]'hj).1 - (X[j.1]'j.2).1) hstep_lt
        simp [hpa]
      · simp only [hj, ↓reduceDIte]
        have hstep_lt : (X[j.1]'j.2).1 + ((ℓ₀ - 1) - (X[j.1]'j.2).1) < C.layers.length := by
          have := (X[j.1]'j.2).2
          omega
        have hpa := propAffine_dep C (X[j.1]'j.2).1 (X[j.1]'j.2).2 hxy
          ((ℓ₀ - 1) - (X[j.1]'j.2).1) hstep_lt
        simp [hpa]
    · -- Final transition `j = L - 1` is NEVER a permutation
      intro x hP_last
      rcases hP_last with ⟨σ, hσ⟩
      have hnot : ¬ (L - 1 + 1 < L) := by omega
      have hcol1 := congrFun (congrFun hσ (σ.symm ⟨1, by omega⟩)) ⟨1, by omega⟩
      simp [permMat, M, hnot] at hcol1
    · -- Exact simulation for every `x : Fin n → Bool`!
      intro x
      -- Show by induction on `k < L` that the prefix product of `M 0 .. M (k - 1)` applied to `v_init`
      -- equals `stateVec (C.layers[X[k]]) (C.evalAt x X[k])`!
      have hpref : ∀ (k : ℕ) (hk : k < L),
          AffBMat.act v_init ((List.ofFn (fun j : Fin L => M j x)).take k).prod =
            stateVec (C.layers[(X[k]'hk).1]'(X[k]'hk).2)
              (C.evalAt x (X[k]'hk).1 (X[k]'hk).2) := by
        intro k
        induction k with
        | zero =>
          intro hk
          simp only [List.take_zero, List.prod_nil, AffBMat.act_one]
          exact (hv_init_eq x).symm
        | succ k ih =>
          intro hk
          have htake : ((List.ofFn (fun j : Fin L => M j x)).take (k + 1)) =
              ((List.ofFn (fun j : Fin L => M j x)).take k) ++ [M ⟨k, by omega⟩ x] := by
            rw [List.take_succ_eq_append_getElem (by simp; omega)]
            simp
          rw [htake, List.prod_append, List.prod_singleton, ← AffBMat.act_mul, ih (by omega)]
          -- Now verify one step `AffBMat.act (stateVec t0) (M ⟨k, _⟩ x) = stateVec t1`!
          have hklt : k + 1 < L := hk
          let t0 := X[k]'(by omega)
          let t1 := X[k + 1]'hklt
          have ht01 : t0.1 < t1.1 := hX_lt ⟨k, by omega⟩ ⟨k + 1, hklt⟩ (Nat.lt_succ_self k)
          have hsteps_eq : t0.1 + (t1.1 - t0.1) = t1.1 := by omega
          funext col
          simp only [AffBMat.act, M, hklt, ↓reduceDIte, bvecOr_apply, stateVec]
          cases hslot : slotOf (C.layers[t1.1]'t1.2) col with
          | none =>
            simp only [Bool.false_or]
            apply Bool.eq_false_iff.mpr
            intro h
            rw [bvecMul_apply] at h
            rcases h with ⟨d, _, hd⟩
            simp [t1, hslot] at hd
          | some slot =>
            have hmem_slot : slot ∈ nonInputList (C.layers[t1.1]'t1.2) := by
              simp only [slotOf, List.getElem?_eq_some_iff] at hslot
              rcases hslot with ⟨hd, rfl⟩; exact List.getElem_mem hd
            have hni_slot : ((C.layers[t1.1]'t1.2) slot).isInput = false :=
              (mem_nonInputList _ slot).mp hmem_slot
            have hni_slot' : ((C.layers[t0.1 + (t1.1 - t0.1)]'(by omega)) slot).isInput = false := by
              have hlay_eq : C.layers[t0.1 + (t1.1 - t0.1)]'(by omega) = C.layers[t1.1]'t1.2 := by
                congr 1
              rw [hlay_eq]; exact hni_slot
            have hpa := propAffine_eval C t0.1 t0.2 (hX_hasIn ⟨k, by omega⟩) x (t1.1 - t0.1)
              (by omega)
              (fun r hr1 hr2 => hX_noIn_between ⟨k, by omega⟩ hklt (t0.1 + r)
                (by change t0.1 < t0.1 + r; omega) (by change t0.1 + r < t1.1; omega))
              slot (Or.inr hni_slot')
            have heval_eq : C.evalAt x (t0.1 + (t1.1 - t0.1)) (by omega) slot = C.evalAt x t1.1 t1.2 slot := by
              congr 1
            apply Bool.eq_iff_iff.mpr
            simp only [t1, hslot, Bool.or_eq_true, bvecMul_apply]
            rw [← heval_eq, hpa]
            simp only [Bool.or_eq_true, decide_eq_true_eq]
            constructor
            · rintro (h1 | ⟨d, hv, ha⟩); exact Or.inl h1; exact Or.inr ⟨d, ha, hv⟩
            · rintro (h1 | ⟨d, ha, hv⟩); exact Or.inl h1; exact Or.inr ⟨d, hv, ha⟩
      -- Final transition `M ⟨L - 1, _⟩ x` produces `C.eval outSlot x` in coordinate `0`!
      have hfull : List.ofFn (fun j : Fin L => M j x) =
          ((List.ofFn (fun j : Fin L => M j x)).take (L - 1)) ++ [M ⟨L - 1, by omega⟩ x] := by
        have hL1 : (List.ofFn (fun j : Fin L => M j x)).length = (L - 1) + 1 := by
          rw [List.length_ofFn]; omega
        conv_lhs => rw [← List.take_length (l := List.ofFn (fun j : Fin L => M j x)), hL1]
        rw [List.take_succ_eq_append_getElem (by rw [List.length_ofFn]; omega)]
        simp
      rw [hfull, List.prod_append, List.prod_singleton, ← AffBMat.act_mul, hpref (L - 1) (by omega)]
      have hnot : ¬ (L - 1 + 1 < L) := by omega
      let t0 := X[L - 1]'(by omega)
      let tLast : Fin ℓ₀ := ⟨ℓ₀ - 1, Nat.sub_lt hℓ₀_pos Nat.one_pos⟩
      have hsteps_eq : t0.1 + (tLast.1 - t0.1) = tLast.1 := by dsimp [tLast]; omega
      have hpa := propAffine_eval C t0.1 t0.2 (hX_hasIn ⟨L - 1, by omega⟩) x (tLast.1 - t0.1)
        (by omega) (fun r hr1 hr2 => hX_noIn_after (t0.1 + r) (by omega) (by omega))
        outSlot (by
          by_cases h0 : tLast.1 - t0.1 = 0
          · exact Or.inl h0
          · right
            have hlt_last : t0.1 < tLast.1 := by omega
            have hno_last := hX_noIn_after tLast.1 hlt_last tLast.2
            have hni_last : ((C.layers[tLast.1]'tLast.2) outSlot).isInput = false := by
              cases hk : ((C.layers[tLast.1]'tLast.2) outSlot).isInput
              · rfl
              · exfalso
                have htrue : layerHasInput (C.layers[tLast.1]'tLast.2) = true := decide_eq_true ⟨outSlot, hk⟩
                rw [htrue] at hno_last; exact absurd hno_last (by decide)
            have hlay_eq : C.layers[t0.1 + (tLast.1 - t0.1)]'(by omega) = C.layers[tLast.1]'tLast.2 := by
              congr 1
            rw [hlay_eq]; exact hni_last)
      have heval_eq : C.evalAt x (t0.1 + (tLast.1 - t0.1)) (by omega) outSlot = C.eval outSlot x := by
        unfold SkewCircuit.eval; congr 1
      rw [← heval_eq, hpa]
      simp only [AffBMat.act, M, hnot, ↓reduceDIte, bvecOr_apply]
      apply Bool.eq_iff_iff.mpr
      simp only [Bool.or_eq_true, bvecMul_apply, decide_eq_true_eq, ↓reduceIte]
      constructor
      · rintro (h1 | ⟨d, ha, hv⟩); exact Or.inl h1; exact Or.inr ⟨d, hv, ha⟩
      · rintro (h1 | ⟨d, hv, ha⟩); exact Or.inl h1; exact Or.inr ⟨d, ha, hv⟩

end SkewCircuitsAndLemma1

/-! ## Section 5: Lemma 4 (`AC^0` Run Collapse), Concrete `ACC^0[q]` Circuits, Cascade Simulation, Theorems 1 & 3 -/

section Lemma4AndACC0

/-! ### Part 5A: Algebraic Monotone Permutation-Run Collapse (`PROOF.md` §3, Lemma 4) -/

/-- Precomputed product of candidate permutations `∏_{r = a}^{b - 1} P_r` (`0 ≤ a ≤ b ≤ L`). -/
def permRange {m L : ℕ} (P : Fin L → Equiv.Perm (Fin m)) (a b : ℕ) : BMat m :=
  (((List.range (b - a)).map (fun k =>
    if h : a + k < L then BMatM.mk (permMat (P ⟨a + k, h⟩)) else 1)).prod).val

lemma permRange_self {m L : ℕ} (P : Fin L → Equiv.Perm (Fin m)) (a : ℕ) :
    permRange P a a = bmatOne := by
  simp [permRange]

lemma permRange_isPermMat {m L : ℕ} (P : Fin L → Equiv.Perm (Fin m)) (a b : ℕ) :
    IsPermMat (permRange P a b) := by
  unfold permRange
  suffices ∀ l : List (BMatM m), (∀ X ∈ l, IsPermMat X.val) → IsPermMat (l.prod).val by
    apply this
    intro X hX
    rcases List.mem_map.mp hX with ⟨k, _, rfl⟩
    split_ifs
    · exact ⟨P _, rfl⟩
    · exact isPermMat_one
  intro l
  induction l with
  | nil => intro _; exact isPermMat_one
  | cons X xs ih =>
    intro h
    exact isPermMat_mul (h X (List.mem_cons_self ..))
      (ih (fun Y hY => h Y (List.mem_cons_of_mem _ hY)))

lemma permRange_succ {m L : ℕ} (P : Fin L → Equiv.Perm (Fin m)) {a b : ℕ}
    (hab : a ≤ b) (hb : b < L) :
    bmatMul (permRange P a b) (permMat (P ⟨b, hb⟩)) = permRange P a (b + 1) := by
  unfold permRange
  have hsub : b + 1 - a = (b - a) + 1 := by omega
  rw [hsub, List.range_succ, List.map_append, List.map_singleton, List.prod_append, List.prod_singleton]
  have heq : a + (b - a) = b := by omega
  simp only [BMatM.mul_val, heq, hb, ↓reduceDIte]

/-- Unmarked run product over `[a, b)`: if every `k ∈ [a, b)` satisfies `(M k).A = permMat (P k)`,
then the exact affine product of `M_a * ⋯ * M_{b-1}` is given in closed form by `permRange`. -/
private lemma unmarked_run_prod {m L : ℕ} (M : Fin L → AffBMat m)
    (P : Fin L → Equiv.Perm (Fin m)) {a b : ℕ} (hab : a ≤ b) (hbL : b ≤ L)
    (hunm : ∀ k : Fin L, a ≤ k.1 → k.1 < b → (M k).A = permMat (P k)) :
    (((List.ofFn M).drop a).take (b - a)).prod =
      { c := fun col => decide (∃ j : Fin L, a ≤ j.1 ∧ j.1 < b ∧
          bvecMul (M j).c (permRange P (j.1 + 1) b) col = true)
        A := permRange P a b } := by
  induction b with
  | zero =>
    have ha0 : a = 0 := by omega
    subst ha0
    apply AffBMat.ext
    · funext col; simp [bvecZero]
    · simp [permRange_self]
  | succ b ih =>
    by_cases hEq : a = b + 1
    · subst hEq
      apply AffBMat.ext
      · funext col
        simp only [Nat.sub_self, List.take_zero, List.prod_nil, AffBMat.one_c, bvecZero]
        symm; simp only [decide_eq_false_iff_not, not_exists, not_and]; intro j h1 h2; omega
      · simp [permRange_self]
    · have hab' : a ≤ b := by omega
      have hbL' : b < L := by omega
      have htake : (((List.ofFn M).drop a).take (b + 1 - a)) =
          (((List.ofFn M).drop a).take (b - a)) ++ [M ⟨b, hbL'⟩] := by
        rw [show b + 1 - a = (b - a) + 1 by omega, List.take_succ_eq_append_getElem (by simp; omega)]
        simp [show a + (b - a) = b by omega]
      rw [htake, List.prod_append, List.prod_singleton,
        ih hab' (by omega) (fun k h1 h2 => hunm k h1 (by omega))]
      have hMbA : (M ⟨b, hbL'⟩).A = permMat (P ⟨b, hbL'⟩) := hunm ⟨b, hbL'⟩ hab' (Nat.lt_succ_self b)
      apply AffBMat.ext
      · funext col
        apply Bool.eq_iff_iff.mpr
        simp only [AffBMat.mul_c, bvecOr_apply, Bool.or_eq_true, decide_eq_true_eq, hMbA]
        rw [bvecMul_apply]
        simp only [decide_eq_true_eq]
        constructor
        · rintro (hcur | ⟨i, ⟨j, hj1, hj2, hji⟩, hib⟩)
          · refine ⟨⟨b, hbL'⟩, hab', Nat.lt_succ_self b, ?_⟩
            simpa [permRange_self, bvecMul_one] using hcur
          · refine ⟨j, hj1, Nat.lt_succ_of_lt hj2, ?_⟩
            rw [← permRange_succ P (by omega) hbL', ← bvecMul_mul, bvecMul_apply]
            exact ⟨i, hji, hib⟩
        · rintro ⟨j, hj1, hj2, hval⟩
          by_cases hjb : j.1 = b
          · left
            have hjEq : j = ⟨b, hbL'⟩ := Fin.ext hjb
            subst hjEq
            simpa [permRange_self, bvecMul_one] using hval
          · right
            have hjlt : j.1 < b := by omega
            rw [← permRange_succ P (by omega) hbL', ← bvecMul_mul, bvecMul_apply] at hval
            rcases hval with ⟨i, hji, hib⟩
            exact ⟨i, ⟨j, hj1, hjlt, hji⟩, hib⟩
      · simp only [AffBMat.mul_A, hMbA]
        exact permRange_succ P hab' hbL'

/-- Mark bit `z_j := 1[A_j ∉ S_m]` (`PROOF.md` §3). -/
def markBit {m L : ℕ} (M : Fin L → AffBMat m) (j : Fin L) : Bool :=
  decide (¬ IsPermMat (M j).A)

/-- `prev_{t, a}` (0-indexed: `a = 0` means no prior marked index; `a = p + 1` means last marked index is `p`). -/
def prevSelector {L : ℕ} (z : Fin L → Bool) (t : Fin L) (a : Fin (t.1 + 1)) : Bool :=
  z t &&
  (decide (a.1 = 0) || decide (∃ h : a.1 - 1 < L, z ⟨a.1 - 1, h⟩ = true)) &&
  decide (∀ k : Fin L, a.1 ≤ k.1 → k.1 < t.1 → z k = false)

/-- `inrun_{t, j}`: `z_t = 1` and `j < t` lies strictly after the previous marked index. -/
def inrunSelector {L : ℕ} (z : Fin L → Bool) (t j : Fin L) : Bool :=
  z t && decide (j.1 < t.1) && decide (∀ k : Fin L, j.1 ≤ k.1 → k.1 < t.1 → z k = false)

/-- `last_a`: `a ∈ [0..L]` is the index immediately after the last marked position (or `0` if none). -/
def lastSelector {L : ℕ} (z : Fin L → Bool) (a : Fin (L + 1)) : Bool :=
  (decide (a.1 = 0) || decide (∃ h : a.1 - 1 < L, z ⟨a.1 - 1, h⟩ = true)) &&
  decide (∀ k : Fin L, a.1 ≤ k.1 → z k = false)

/-- `tail_j`: `j` lies in the unmarked suffix after the last marked position. -/
def tailSelector {L : ℕ} (z : Fin L → Bool) (j : Fin L) : Bool :=
  decide (∀ k : Fin L, j.1 ≤ k.1 → z k = false)

/-- Run-prefix matrix collapsed immediately before marked step `t` (`PROOF.md` §3, L84). -/
def runPrefixMat {m L : ℕ} (M : Fin L → AffBMat m) (P : Fin L → Equiv.Perm (Fin m))
    (t : Fin L) : AffBMat m :=
  let z := markBit M
  { c := fun col => decide (∃ j : Fin L, inrunSelector z t j = true ∧
      bvecMul (M j).c (permRange P (j.1 + 1) t.1) col = true)
    A := fun r col => decide (∃ a : Fin (t.1 + 1), prevSelector z t a = true ∧
      permRange P a.1 t.1 r col = true) }

/-- Collapsed transition `M̃_t ∈ ℐ_m^1` (`PROOF.md` §3, L83–84). -/
def collapsedElem {m L : ℕ} (M : Fin L → AffBMat m) (P : Fin L → Equiv.Perm (Fin m))
    (t : Fin L) : AffIdealOne m :=
  if hz : markBit M t = true then
    ⟨runPrefixMat M P t * M t, Or.inl (affIdeal_twoSided (of_decide_eq_true hz) _).2⟩
  else
    1

/-- Trailing unmarked suffix matrix `T ∈ ℳ_aff(S_m)` (`PROOF.md` §3, L86). -/
def collapsedTail {m L : ℕ} (M : Fin L → AffBMat m) (P : Fin L → Equiv.Perm (Fin m)) : AffBMat m :=
  let z := markBit M
  { c := fun col => decide (∃ j : Fin L, tailSelector z j = true ∧
      bvecMul (M j).c (permRange P (j.1 + 1) L) col = true)
    A := fun r col => decide (∃ a : Fin (L + 1), lastSelector z a = true ∧
      permRange P a.1 L r col = true) }

/-- **Lemma 4 (Algebraic Identity, `PROOF.md` §3):**
For any `M : Fin L → AffBMat m` and fixed permutations `P : Fin L → Equiv.Perm (Fin m)` satisfying
Lemma 1(3), the collapsed word `M̃_t ∈ ℐ_m^1` and trailing matrix `T` satisfy:
1. `∏_{j=0}^{L-1} M_j = (∏_{t=0}^{L-1} M̃_t) · T`;
2. `T.A ∈ S_m` (so `T ∈ ℳ_aff(S_m)`). -/
theorem lemma4_run_collapse_eq {m L : ℕ} (M : Fin L → AffBMat m)
    (P : Fin L → Equiv.Perm (Fin m))
    (hP : ∀ j : Fin L, IsPermMat (M j).A → (M j).A = permMat (P j)) :
    (List.ofFn M).prod =
      (List.ofFn (fun t => (collapsedElem M P t).1)).prod * collapsedTail M P ∧
    IsPermMat (collapsedTail M P).A := by
  have hM_perm_of_z : ∀ k : Fin L, markBit M k = false → (M k).A = permMat (P k) := by
    intro k hk
    apply hP k
    by_contra hnot
    have ht : markBit M k = true := decide_eq_true hnot
    rw [ht] at hk; exact absurd hk (by decide)
  -- Helper: unique start `a_k ≤ k` of the current unmarked run ending at `k`.
  have hrun_inv : ∀ k (hk : k ≤ L), ∃ a : ℕ, a ≤ k ∧
      (a = 0 ∨ ∃ h : a - 1 < L, markBit M ⟨a - 1, h⟩ = true) ∧
      (∀ r : Fin L, a ≤ r.1 → r.1 < k → markBit M r = false) ∧
      ((List.ofFn M).take k).prod =
        ((List.ofFn (fun t => (collapsedElem M P t).1)).take k).prod *
        (((List.ofFn M).drop a).take (k - a)).prod := by
    intro k
    induction k with
    | zero =>
      intro _; exact ⟨0, le_rfl, Or.inl rfl, fun _ _ h => (Nat.not_lt_zero _ h).elim, by simp⟩
    | succ k ih =>
      intro hk
      rcases ih (by omega) with ⟨a, hak, ha_start, ha_unm, hprod⟩
      have htakeM : (List.ofFn M).take (k + 1) = (List.ofFn M).take k ++ [M ⟨k, by omega⟩] := by
        rw [List.take_succ_eq_append_getElem (by simp; omega)]; simp
      have htakeC : (List.ofFn (fun t => (collapsedElem M P t).1)).take (k + 1) =
          (List.ofFn (fun t => (collapsedElem M P t).1)).take k ++ [(collapsedElem M P ⟨k, by omega⟩).1] := by
        rw [List.take_succ_eq_append_getElem (by simp; omega)]; simp
      by_cases hzk : markBit M ⟨k, by omega⟩ = true
      · -- Marked step `k`: `runPrefixMat M P ⟨k, _⟩` equals the unmarked run `[a, k)`,
        -- so `collapsedElem k` absorbs the run + `M k`, resetting the new run start to `k + 1`!
        have hprev_uniq : ∀ a' : Fin (k + 1), prevSelector (markBit M) ⟨k, by omega⟩ a' = true ↔ a'.1 = a := by
          intro a'
          simp only [prevSelector, hzk, Bool.true_and, Bool.and_eq_true, Bool.or_eq_true,
            decide_eq_true_eq]
          constructor
          · rintro ⟨ha'0 | ⟨h', hz'⟩, hunm'⟩
            · by_contra hne
              rcases ha_start with ha0 | ⟨ha1, hza1⟩
              · omega
              · have hfalse := hunm' ⟨a - 1, ha1⟩ (by dsimp only; omega) (by dsimp only; omega)
                rw [hza1] at hfalse; exact absurd hfalse (by decide)
            · by_contra hne
              by_cases hlt : a'.1 < a
              · rcases ha_start with ha0 | ⟨ha1, hza1⟩
                · omega
                · have hfalse := hunm' ⟨a - 1, ha1⟩ (by dsimp only; omega) (by dsimp only; omega)
                  rw [hza1] at hfalse; exact absurd hfalse (by decide)
              · have hfalse := ha_unm ⟨a'.1 - 1, h'⟩ (by dsimp only; omega) (by dsimp only; omega)
                rw [hz'] at hfalse; exact absurd hfalse (by decide)
          · intro hEq
            refine ⟨?_, fun r hr1 hr2 => ha_unm r (by omega) hr2⟩
            rw [hEq]; exact ha_start
        have hinrun_iff : ∀ j : Fin L, inrunSelector (markBit M) ⟨k, by omega⟩ j = true ↔ a ≤ j.1 ∧ j.1 < k := by
          intro j
          simp only [inrunSelector, hzk, Bool.true_and, Bool.and_eq_true, decide_eq_true_eq]
          constructor
          · rintro ⟨hjk, hunm'⟩
            refine ⟨?_, hjk⟩
            by_contra hlt
            rcases ha_start with ha0 | ⟨ha1, hza1⟩
            · omega
            · have hfalse := hunm' ⟨a - 1, ha1⟩ (by dsimp only; omega) (by dsimp only; omega)
              rw [hza1] at hfalse; exact absurd hfalse (by decide)
          · rintro ⟨haj, hjk⟩
            exact ⟨hjk, fun r hr1 hr2 => ha_unm r (by omega) hr2⟩
        have hrun_eq : runPrefixMat M P ⟨k, by omega⟩ = (((List.ofFn M).drop a).take (k - a)).prod := by
          rw [unmarked_run_prod M P hak (by omega) (fun r hr1 hr2 => hM_perm_of_z r (ha_unm r hr1 hr2))]
          apply AffBMat.ext
          · funext col
            apply Bool.eq_iff_iff.mpr
            simp only [runPrefixMat, decide_eq_true_eq]
            constructor
            · rintro ⟨j, hj, h3⟩; rcases (hinrun_iff j).mp hj with ⟨h1, h2⟩; exact ⟨j, h1, h2, h3⟩
            · rintro ⟨j, h1, h2, h3⟩; exact ⟨j, (hinrun_iff j).mpr ⟨h1, h2⟩, h3⟩
          · funext r col
            apply Bool.eq_iff_iff.mpr
            simp only [runPrefixMat, decide_eq_true_eq]
            constructor
            · rintro ⟨a', ha', hval⟩; rw [(hprev_uniq a').mp ha'] at hval; exact hval
            · intro hval; exact ⟨⟨a, by omega⟩, (hprev_uniq ⟨a, by omega⟩).mpr rfl, hval⟩
        refine ⟨k + 1, le_rfl, Or.inr ⟨by omega, by simpa using hzk⟩, fun _ h1 h2 => by omega, ?_⟩
        rw [htakeM, htakeC, List.prod_append, List.prod_singleton, List.prod_append,
          List.prod_singleton, hprod, mul_assoc]
        have hcol_k : (collapsedElem M P ⟨k, by omega⟩).1 = runPrefixMat M P ⟨k, by omega⟩ * M ⟨k, by omega⟩ := by
          simp [collapsedElem, hzk]
        rw [hcol_k, hrun_eq]
        simp only [Nat.sub_self, List.take_zero, List.prod_nil, mul_one]
      · -- Unmarked step `k`: `collapsedElem k = 1`, run `[a, k)` extends to `[a, k + 1)`!
        have hzk_false : markBit M ⟨k, by omega⟩ = false := Bool.eq_false_iff.mpr hzk
        refine ⟨a, by omega, ha_start, fun r hr1 hr2 => ?_, ?_⟩
        · by_cases hrk : r.1 = k
          · have : r = ⟨k, by omega⟩ := Fin.ext hrk
            rwa [this]
          · exact ha_unm r hr1 (by omega)
        · have htake_run : (((List.ofFn M).drop a).take (k + 1 - a)) =
              (((List.ofFn M).drop a).take (k - a)) ++ [M ⟨k, by omega⟩] := by
            rw [show k + 1 - a = (k - a) + 1 by omega, List.take_succ_eq_append_getElem (by simp; omega)]
            simp [show a + (k - a) = k by omega]
          rw [htakeM, htakeC, htake_run, List.prod_append, List.prod_singleton,
            List.prod_append, List.prod_singleton, List.prod_append, List.prod_singleton, hprod]
          have hcol_k : (collapsedElem M P ⟨k, by omega⟩).1 = 1 := by
            simp [collapsedElem, hzk]; rfl
          rw [hcol_k, mul_one, mul_assoc]
  -- Specialize `hrun_inv` to `k = L`:
  rcases hrun_inv L le_rfl with ⟨a, haL, ha_start, ha_unm, hprod⟩
  have hlast_uniq : ∀ a' : Fin (L + 1), lastSelector (markBit M) a' = true ↔ a'.1 = a := by
    intro a'
    simp only [lastSelector, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq]
    constructor
    · rintro ⟨ha'0 | ⟨h', hz'⟩, hunm'⟩
      · by_contra hne
        rcases ha_start with ha0 | ⟨ha1, hza1⟩
        · omega
        · have hfalse := hunm' ⟨a - 1, ha1⟩ (by dsimp only; omega)
          rw [hza1] at hfalse; exact absurd hfalse (by decide)
      · by_contra hne
        by_cases hlt : a'.1 < a
        · rcases ha_start with ha0 | ⟨ha1, hza1⟩
          · omega
          · have hfalse := hunm' ⟨a - 1, ha1⟩ (by dsimp only; omega)
            rw [hza1] at hfalse; exact absurd hfalse (by decide)
        · have hfalse := ha_unm ⟨a'.1 - 1, h'⟩ (by dsimp only; omega) (by dsimp only; omega)
          rw [hz'] at hfalse; exact absurd hfalse (by decide)
    · intro hEq
      refine ⟨?_, fun r hr1 => ha_unm r (by omega) r.2⟩
      rw [hEq]; exact ha_start
  have htail_iff : ∀ j : Fin L, tailSelector (markBit M) j = true ↔ a ≤ j.1 := by
    intro j
    simp only [tailSelector, decide_eq_true_eq]
    constructor
    · intro hunm'
      by_contra hlt
      rcases ha_start with ha0 | ⟨ha1, hza1⟩
      · omega
      · have hfalse := hunm' ⟨a - 1, ha1⟩ (by dsimp only; omega)
        rw [hza1] at hfalse; exact absurd hfalse (by decide)
    · intro haj r hr; exact ha_unm r (by omega) r.2
  have htail_eq : collapsedTail M P = (((List.ofFn M).drop a).take (L - a)).prod := by
    rw [unmarked_run_prod M P haL le_rfl (fun r hr1 _ => hM_perm_of_z r (ha_unm r hr1 r.2))]
    apply AffBMat.ext
    · funext col
      apply Bool.eq_iff_iff.mpr
      simp only [collapsedTail, decide_eq_true_eq]
      constructor
      · rintro ⟨j, hj1, hj2⟩; exact ⟨j, (htail_iff j).mp hj1, j.2, hj2⟩
      · rintro ⟨j, hj1, _, hj2⟩; exact ⟨j, (htail_iff j).mpr hj1, hj2⟩
    · funext r col
      apply Bool.eq_iff_iff.mpr
      simp only [collapsedTail, decide_eq_true_eq]
      constructor
      · rintro ⟨a', ha', hval⟩; rw [(hlast_uniq a').mp ha'] at hval; exact hval
      · intro hval; exact ⟨⟨a, by omega⟩, (hlast_uniq ⟨a, by omega⟩).mpr rfl, hval⟩
  have htake_full_M : (List.ofFn M).take L = List.ofFn M := List.take_of_length_le (by simp)
  have htake_full_C : (List.ofFn (fun t => (collapsedElem M P t).1)).take L =
      List.ofFn (fun t => (collapsedElem M P t).1) := List.take_of_length_le (by simp)
  rw [htake_full_M, htake_full_C, ← htail_eq] at hprod
  refine ⟨hprod, ?_⟩
  rw [htail_eq, unmarked_run_prod M P haL le_rfl (fun r hr1 _ => hM_perm_of_z r (ha_unm r hr1 r.2))]
  exact permRange_isPermMat P a L

/-! ### Part 5B: Concrete Layered Unbounded-Fan-In `ACC^0[q]` Circuit Model (`MultiACC n q`) -/

/-- A gate in a layer of an unbounded-fan-in `ACC^0[q]` circuit (`q = 0` forbids `MOD` gates,
yielding pure `AC^0`; `q ≥ 2` permits `MOD_q` gates testing `(count of true inputs) % q = 0`). -/
inductive ACCGate (n q inW : ℕ) where
  | const (b : Bool)
  | input (i : Fin n) (pos : Bool)
  | wire (j : Fin inW)
  | notW (j : Fin inW)
  | andW (js : List (Fin inW))
  | orW (js : List (Fin inW))
  | modQ (hq : 2 ≤ q) (js : List (Fin inW))

/-- Exact Boolean evaluation of an `ACCGate`. -/
def ACCGate.eval {n q inW : ℕ} (x : Fin n → Bool) (prev : Fin inW → Bool) :
    ACCGate n q inW → Bool
  | .const b => b
  | .input i true => x i
  | .input i false => !(x i)
  | .wire j => prev j
  | .notW j => !(prev j)
  | .andW js => js.all prev
  | .orW js => js.any prev
  | .modQ _ js => decide ((js.countP prev) % q = 0)

/-- Lift a pure `AC^0` gate (`q = 0`) into any `ACC^0[q]` circuit. -/
def ACCGate.liftAC0 {n q inW : ℕ} : ACCGate n 0 inW → ACCGate n q inW
  | .const b => .const b
  | .input i pos => .input i pos
  | .wire j => .wire j
  | .notW j => .notW j
  | .andW js => .andW js
  | .orW js => .orW js
  | .modQ hq _ => (by omega : False).elim

@[simp] lemma ACCGate.liftAC0_eval {n q inW : ℕ} (g : ACCGate n 0 inW)
    (x : Fin n → Bool) (prev : Fin inW → Bool) :
    (g.liftAC0 (q := q)).eval x prev = g.eval x prev := by
  cases g with
  | input _ pos => cases pos <;> rfl
  | modQ hq _ => omega
  | _ => rfl

private lemma nat_mul_right_add_div {a b c : ℕ} (hb : 0 < b) (hc : c < b) :
    (a * b + c) / b = a := by
  rw [Nat.mul_comm a b, Nat.mul_add_div hb, Nat.div_eq_of_lt hc, Nat.add_zero]

private lemma nat_mul_right_add_mod {a b c : ℕ} (hc : c < b) :
    (a * b + c) % b = c := by
  rw [Nat.mul_comm a b, Nat.mul_add_mod, Nat.mod_eq_of_lt hc]

private lemma nat_div_lt_of_lt_mul_right {u a b : ℕ} (h : u < a * b) : u / b < a :=
  Nat.div_lt_of_lt_mul (by rwa [Nat.mul_comm])

private lemma nat_mul_add_lt_mul {a b c d : ℕ} (ha : a < b) (hc : c < d) :
    a * d + c < b * d := by
  have h1 : (a + 1) * d ≤ b * d := Nat.mul_le_mul_right d ha
  rw [Nat.add_mul, Nat.one_mul] at h1
  omega

private def bitsToNat : ∀ (k : ℕ), (Fin k → Bool) → ℕ
  | 0, _ => 0
  | k + 1, f => (if f 0 then 1 else 0) + 2 * bitsToNat k (fun i => f i.succ)

private lemma bitsToNat_lt : ∀ (k : ℕ) (f : Fin k → Bool), bitsToNat k f < 2 ^ k
  | 0, _ => by simp [bitsToNat]
  | k + 1, f => by
    have ih := bitsToNat_lt k (fun i => f i.succ)
    have hpow : 2 ^ (k + 1) = 2 * 2 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    dsimp [bitsToNat]
    cases h0 : f 0 <;> simp <;> omega

private lemma bitsToNat_bit : ∀ (k : ℕ) (f : Fin k → Bool) (pos : Fin k),
    ((bitsToNat k f) / 2 ^ pos.1) % 2 = if f pos then 1 else 0
  | 0, _, pos => Fin.elim0 pos
  | k + 1, f, pos => by
    refine Fin.cases ?_ ?_ pos
    · dsimp [bitsToNat]
      cases h0 : f 0 <;> simp
    · intro pos'
      have ih := bitsToNat_bit k (fun i => f i.succ) pos'
      dsimp [bitsToNat]
      have hpow : 2 ^ (pos'.1 + 1) = 2 * 2 ^ pos'.1 := by
        rw [Nat.pow_succ, Nat.mul_comm]
      rw [hpow, ← Nat.div_div_eq_div_mul]
      have hdiv2 : ((if f 0 then 1 else 0) + 2 * bitsToNat k (fun i => f i.succ)) / 2 =
          bitsToNat k (fun i => f i.succ) := by
        cases h0 : f 0
        · simp
        · simp; omega
      rw [hdiv2]
      exact ih

/-- Layered multi-output unbounded-fan-in `ACC^0[q]` circuit block from `w₁` to `w₂` wires. -/
inductive MultiACC (n q : ℕ) : ℕ → ℕ → Type where
  | id {w : ℕ} : MultiACC n q w w
  | comp {w₁ w₂ w₃ : ℕ} : MultiACC n q w₁ w₂ → (Fin w₃ → ACCGate n q w₂) → MultiACC n q w₁ w₃

/-- Exact circuit depth (number of gate layers). -/
def MultiACC.depth {n q w₁ w₂ : ℕ} : MultiACC n q w₁ w₂ → ℕ
  | .id => 0
  | .comp c _ => c.depth + 1

/-- Exact circuit size (total number of gates across all layers). -/
def MultiACC.size {n q w₁ w₂ : ℕ} : MultiACC n q w₁ w₂ → ℕ
  | .id => 0
  | .comp (w₃ := w₃) c _ => c.size + w₃

/-- Exact evaluation of a `MultiACC` circuit. -/
def MultiACC.eval {n q w₁ w₂ : ℕ} (x : Fin n → Bool) (v : Fin w₁ → Bool) :
    MultiACC n q w₁ w₂ → (Fin w₂ → Bool)
  | .id => v
  | .comp c layer => fun k => (layer k).eval x (c.eval x v)

/-- Sequential composition of two `MultiACC` circuit blocks. -/
def MultiACC.append {n q w₁ w₂ w₃ : ℕ} (c₁ : MultiACC n q w₁ w₂) :
    MultiACC n q w₂ w₃ → MultiACC n q w₁ w₃
  | .id => c₁
  | .comp c₂ layer => .comp (c₁.append c₂) layer

@[simp] lemma MultiACC.depth_append {n q w₁ w₂ w₃ : ℕ} (c₁ : MultiACC n q w₁ w₂)
    (c₂ : MultiACC n q w₂ w₃) : (c₁.append c₂).depth = c₁.depth + c₂.depth := by
  induction c₂ with
  | id => rfl
  | comp c₂ _ ih => simp [MultiACC.append, MultiACC.depth, ih, Nat.add_assoc]

@[simp] lemma MultiACC.size_append {n q w₁ w₂ w₃ : ℕ} (c₁ : MultiACC n q w₁ w₂)
    (c₂ : MultiACC n q w₂ w₃) : (c₁.append c₂).size = c₁.size + c₂.size := by
  induction c₂ with
  | id => rfl
  | comp c₂ _ ih => simp [MultiACC.append, MultiACC.size, ih, Nat.add_assoc]

@[simp] lemma MultiACC.eval_append {n q w₁ w₂ w₃ : ℕ} (x : Fin n → Bool) (v : Fin w₁ → Bool)
    (c₁ : MultiACC n q w₁ w₂) (c₂ : MultiACC n q w₂ w₃) :
    (c₁.append c₂).eval x v = c₂.eval x (c₁.eval x v) := by
  induction c₂ with
  | id => rfl
  | comp c₂ layer ih => funext k; simp [MultiACC.append, MultiACC.eval, ih]

/-- Lift a pure `AC^0` (`q = 0`) circuit block into `ACC^0[q]`. -/
def MultiACC.liftAC0 {n q w₁ w₂ : ℕ} : MultiACC n 0 w₁ w₂ → MultiACC n q w₁ w₂
  | .id => .id
  | .comp c layer => .comp (c.liftAC0) (fun k => (layer k).liftAC0)

@[simp] lemma MultiACC.liftAC0_depth {n q w₁ w₂ : ℕ} (c : MultiACC n 0 w₁ w₂) :
    (c.liftAC0 (q := q)).depth = c.depth := by
  induction c with
  | id => rfl
  | comp c _ ih => simp [MultiACC.liftAC0, MultiACC.depth, ih]

@[simp] lemma MultiACC.liftAC0_size {n q w₁ w₂ : ℕ} (c : MultiACC n 0 w₁ w₂) :
    (c.liftAC0 (q := q)).size = c.size := by
  induction c with
  | id => rfl
  | comp c _ ih => simp [MultiACC.liftAC0, MultiACC.size, ih]

@[simp] lemma MultiACC.liftAC0_eval {n q w₁ w₂ : ℕ} (x : Fin n → Bool) (v : Fin w₁ → Bool)
    (c : MultiACC n 0 w₁ w₂) : (c.liftAC0 (q := q)).eval x v = c.eval x v := by
  induction c with
  | id => rfl
  | comp c layer ih => funext k; simp [MultiACC.liftAC0, MultiACC.eval, ih]

/-- **DNF Depth-3 Pure `AC^0` Compilation for Local `≤ w`-Variable Boolean Families:**
Any family `f : Fin K → (Fin n → Bool) → Bool` where each `f r` depends only on a variable set
`vars r ⊆ Fin n` of size `≤ w` is computed by a pure `AC^0` circuit (`MultiACC n 0 0 K`) of
exact depth `3` and exact size `K * (2 * w + 2 ^ w + 1)` (independent of `n`!). -/
lemma ac0_local_family {n w K : ℕ} (vars : Fin K → Finset (Fin n))
    (hcard : ∀ r, (vars r).card ≤ w) (f : Fin K → (Fin n → Bool) → Bool)
    (hdep : ∀ r x y, (∀ i ∈ vars r, x i = y i) → f r x = f r y) :
    ∃ C : MultiACC n 0 0 K,
      C.depth = 3 ∧
      C.size = K * (2 * w + 2 ^ w + 1) ∧
      ∀ x : Fin n → Bool, C.eval x Fin.elim0 = fun r => f r x := by
  let vlist : Fin K → List (Fin n) := fun r => (vars r).toList
  have hvlen : ∀ r, (vlist r).length ≤ w := fun r => by
    rw [Finset.length_toList]; exact hcard r
  -- Bit `pos` of assignment code `a : Fin (2 ^ w)`
  let bitOf : Fin (2 ^ w) → Fin w → Bool := fun a pos => decide ((a.1 / 2 ^ pos.1) % 2 = 1)
  -- Concrete input assignment realizing code `a` on `vlist r`
  let assignOf : Fin K → Fin (2 ^ w) → (Fin n → Bool) := fun r a i =>
    match (vlist r).idxOf? i with
    | some pos => if h : pos < w then bitOf a ⟨pos, h⟩ else false
    | none => false
  -- Index maps for Layer 1 (`K * (2 * w)` wires) and Layer 2 (`K * 2 ^ w` wires)
  let idx1 : Fin K → Fin w → Bool → Fin (K * (2 * w)) := fun r pos b =>
    ⟨r.1 * (2 * w) + pos.1 * 2 + (if b then 1 else 0), by
      have hr := r.2; have hp := pos.2; cases b <;> simp <;> nlinarith⟩
  let idx2 : Fin K → Fin (2 ^ w) → Fin (K * 2 ^ w) := fun r a =>
    ⟨r.1 * 2 ^ w + a.1, by
      have hr := r.2; have ha := a.2; nlinarith⟩
  -- Layer 1: literals for every `(r, pos, b)`
  let L1 : Fin (K * (2 * w)) → ACCGate n 0 0 := fun u =>
    if hw0 : w = 0 then .const true
    else
      let r_idx := u.1 / (2 * w)
      let rem := u.1 % (2 * w)
      let pos := rem / 2
      let b := decide (rem % 2 = 1)
      if hr : r_idx < K then
        match (vlist ⟨r_idx, hr⟩)[pos]? with
        | some i => .input i b
        | none => .const true
      else .const true
  -- Layer 2: minterms for every `(r, a)`
  let L2 : Fin (K * 2 ^ w) → ACCGate n 0 (K * (2 * w)) := fun u =>
    let r_idx := u.1 / 2 ^ w
    let a_idx := u.1 % 2 ^ w
    if hr : r_idx < K then
      let a : Fin (2 ^ w) := ⟨a_idx, Nat.mod_lt _ (Nat.two_pow_pos w)⟩
      .andW ((List.finRange w).map (fun pos => idx1 ⟨r_idx, hr⟩ pos (bitOf a pos)))
    else .const false
  -- Layer 3: DNF OR over true assignments `a` for each `r`
  let L3 : Fin K → ACCGate n 0 (K * 2 ^ w) := fun r =>
    .orW (((List.finRange (2 ^ w)).filter (fun a => f r (assignOf r a))).map (idx2 r))
  let C : MultiACC n 0 0 K := .comp (.comp (.comp .id L1) L2) L3
  refine ⟨C, rfl, ?_, fun x => ?_⟩
  · simp only [C, MultiACC.size]; ring
  · -- Verify evaluation of `L1`, `L2`, `L3`
    have hL1_eval : ∀ (r : Fin K) (pos : Fin w) (b : Bool),
        (L1 (idx1 r pos b)).eval x Fin.elim0 =
          match (vlist r)[pos.1]? with
          | some i => if b then x i else !(x i)
          | none => true := by
      intro r pos b
      have hw0 : w ≠ 0 := Nat.ne_of_gt (Nat.lt_of_le_of_lt (Nat.zero_le pos.1) pos.2)
      have hdiv : (idx1 r pos b).1 / (2 * w) = r.1 := by
        dsimp [idx1]
        have hp : pos.1 * 2 + (if b then 1 else 0) < 2 * w := by
          cases b <;> simp <;> omega
        rw [Nat.add_assoc]
        exact nat_mul_right_add_div (by omega) hp
      have hmod : (idx1 r pos b).1 % (2 * w) = pos.1 * 2 + (if b then 1 else 0) := by
        dsimp [idx1]
        have hp : pos.1 * 2 + (if b then 1 else 0) < 2 * w := by
          cases b <;> simp <;> omega
        rw [Nat.add_assoc]
        exact nat_mul_right_add_mod hp
      have hpos : (pos.1 * 2 + (if b then 1 else 0)) / 2 = pos.1 := by
        cases b
        · simp
        · simp; omega
      have hb : decide ((pos.1 * 2 + (if b then 1 else 0)) % 2 = 1) = b := by
        cases b <;> simp
      simp only [L1, hw0, ↓reduceDIte, hdiv, hmod, r.2, hpos, hb]
      cases (vlist r)[pos.1]? with
      | none => rfl
      | some i => cases b <;> rfl
    have hL2_eval : ∀ (r : Fin K) (a : Fin (2 ^ w)),
        ((MultiACC.comp (.comp .id L1) L2).eval x Fin.elim0) (idx2 r a) = true ↔
          ∀ (pos : Fin w) (i : Fin n), (vlist r)[pos.1]? = some i → x i = bitOf a pos := by
      intro r a
      have hdiv : (idx2 r a).1 / 2 ^ w = r.1 := nat_mul_right_add_div (Nat.two_pow_pos w) a.2
      have hmod : (idx2 r a).1 % 2 ^ w = a.1 := nat_mul_right_add_mod a.2
      change (L2 (idx2 r a)).eval x (fun u => (L1 u).eval x Fin.elim0) = true ↔ _
      simp only [L2, hdiv, hmod, r.2, ↓reduceDIte, Fin.eta]
      rw [ACCGate.eval]
      simp only [List.all_eq_true, List.mem_map, List.mem_finRange, true_and, forall_exists_index,
        forall_apply_eq_imp_iff]
      constructor
      · intro hall pos i hi
        have hp := hall pos
        rw [hL1_eval r pos (bitOf a pos), hi] at hp
        cases hb : bitOf a pos <;> simp [hb] at hp ⊢ <;> exact hp
      · intro hall pos
        rw [hL1_eval r pos (bitOf a pos)]
        cases hi : (vlist r)[pos.1]? with
        | none => rfl
        | some i =>
          have hxi := hall pos i hi
          cases hb : bitOf a pos <;> simp [hb, hxi]
    -- Show every `x` matches a concrete code `a_x : Fin (2 ^ w)` on `vlist r`
    have hex_code : ∀ r : Fin K, ∃ a : Fin (2 ^ w),
        ∀ (pos : Fin w) (i : Fin n), (vlist r)[pos.1]? = some i → x i = bitOf a pos := by
      intro r
      let bits : Fin w → Bool := fun pos =>
        match (vlist r)[pos.1]? with
        | some i => x i
        | none => false
      let code : ℕ := bitsToNat w bits
      have hcode_lt : code < 2 ^ w := bitsToNat_lt w bits
      have hbit_spec : ∀ pos : Fin w, bitOf ⟨code, hcode_lt⟩ pos = bits pos := by
        intro pos
        dsimp [bitOf, code]
        rw [bitsToNat_bit w bits pos]
        cases bits pos <;> rfl
      refine ⟨⟨code, hcode_lt⟩, fun pos i hi => ?_⟩
      rw [hbit_spec pos]; simp [bits, hi]
    -- Show if `x` matches `a` on `vlist r`, then `f r x = f r (assignOf r a)`!
    have hmatch_eq : ∀ (r : Fin K) (a : Fin (2 ^ w)),
        (∀ (pos : Fin w) (i : Fin n), (vlist r)[pos.1]? = some i → x i = bitOf a pos) →
        f r x = f r (assignOf r a) := by
      intro r a hmatch
      apply hdep r x (assignOf r a)
      intro i hi
      have hmem : i ∈ vlist r := Finset.mem_toList.mpr hi
      have hnodup : (vlist r).Nodup := Finset.nodup_toList (vars r)
      rcases List.mem_iff_getElem.mp hmem with ⟨pos, hpos, hget⟩
      have hpos_w : pos < w := lt_of_lt_of_le hpos (hvlen r)
      have hidx : (vlist r).idxOf? i = some pos := by
        rw [List.idxOf?_eq_some_iff]
        refine ⟨hpos, hget, fun j hj hji => ?_⟩
        have heq := (List.Nodup.getElem_inj_iff hnodup).mp (hji.trans hget.symm)
        omega
      have h1 := hmatch ⟨pos, hpos_w⟩ i (by rw [List.getElem?_eq_getElem hpos, hget])
      simp only [assignOf, hidx, hpos_w, ↓reduceDIte]
      exact h1
    funext r
    apply Bool.eq_iff_iff.mpr
    change (L3 r).eval x ((MultiACC.comp (.comp .id L1) L2).eval x Fin.elim0) = true ↔ _
    simp only [L3, ACCGate.eval, List.any_eq_true, List.mem_map,
      List.mem_filter, List.mem_finRange, true_and]
    constructor
    · rintro ⟨_, ⟨a, hfa, rfl⟩, hmatch⟩
      rw [hmatch_eq r a ((hL2_eval r a).mp hmatch)]; exact hfa
    · intro hfx
      rcases hex_code r with ⟨a, hmatch⟩
      exact ⟨idx2 r a, ⟨a, by rw [← hmatch_eq r a hmatch]; exact hfx, rfl⟩, (hL2_eval r a).mpr hmatch⟩

/-! ### Part 5C: Lemma 4 Explicit Constant-Depth `AC^0` Circuit Compilation -/

/-- Bit-packing of an `AffBMat m` into `m + m * m` Booleans (`c` followed by rows of `A`). -/
def affBMatBits {m : ℕ} (M : AffBMat m) : Fin (m + m * m) → Bool := fun k =>
  if hk : k.1 < m then M.c ⟨k.1, hk⟩
  else
    let idx := k.1 - m
    if hm : m = 0 then false
    else
      M.A ⟨idx / m, Nat.div_lt_of_lt_mul (by omega)⟩ ⟨idx % m, Nat.mod_lt _ (Nat.pos_of_ne_zero hm)⟩

/-- Bit-packing of the entire Lemma 4 output `(M̃_0, …, M̃_{L-1}, T)` into `(L + 1) * (m + m * m)` bits. -/
def lemma4OutputBits {m L : ℕ} (M : Fin L → AffBMat m) (P : Fin L → Equiv.Perm (Fin m)) :
    Fin ((L + 1) * (m + m * m)) → Bool := fun k =>
  if h0 : m + m * m = 0 then false
  else
    let blk := k.1 / (m + m * m)
    let off : Fin (m + m * m) := ⟨k.1 % (m + m * m), Nat.mod_lt _ (Nat.pos_of_ne_zero h0)⟩
    if hblk : blk < L then affBMatBits (collapsedElem M P ⟨blk, hblk⟩).1 off
    else affBMatBits (collapsedTail M P) off

/-- **Lemma 4 (`AC^0` Circuit Compilation, `PROOF.md` §3):**
For fixed `m, w` and ANY `n, L` and local transitions `M_j(x)` depending on `≤ w` input variables,
there exists a **pure `AC^0` circuit** (`MultiACC n 0 0 ((L + 1) * (m + m * m))`, zero `MOD` gates!)
of **universal constant depth `≤ 7`** and **size `O((L + 1)^2)`** (explicit constant depending only
on `m, w`, completely independent of `n`!) computing all bits of `(M̃_0(x), …, M̃_{L-1}(x), T(x))`! -/
theorem lemma4_ac0_circuit {n m w L : ℕ} (hm : 1 ≤ m)
    (vars : Fin L → Finset (Fin n)) (hcard : ∀ j, (vars j).card ≤ w)
    (M : Fin L → (Fin n → Bool) → AffBMat m)
    (hdep : ∀ j x y, (∀ i ∈ vars j, x i = y i) → M j x = M j y)
    (P : Fin L → Equiv.Perm (Fin m)) :
    ∃ C : MultiACC n 0 0 ((L + 1) * (m + m * m)),
      C.depth = 7 ∧
      C.size ≤ ((m + m * m + 2) * (2 * w + 2 ^ w + 1) + m * m * m + 6 * m * m + 8 * m + 8) * (L + 1) ^ 2 ∧
      ∀ x : Fin n → Bool,
        C.eval x Fin.elim0 = lemma4OutputBits (fun j => M j x) P := by
  -- Step 1 (Layers 1..3): Compute all local bits of `M_j(x)`, `z_j(x)`, and `¬z_j(x)` via `ac0_local_family`!
  let stride := m + m * m + 2
  have hstride_pos : 0 < stride := by dsimp [stride]; omega
  let K1 := L * stride
  let vars1 : Fin K1 → Finset (Fin n) := fun u => vars ⟨u.1 / stride, nat_div_lt_of_lt_mul_right u.2⟩
  let f1 : Fin K1 → (Fin n → Bool) → Bool := fun u x =>
    let j : Fin L := ⟨u.1 / stride, nat_div_lt_of_lt_mul_right u.2⟩
    let off := u.1 % stride
    if hoff : off < m + m * m then affBMatBits (M j x) ⟨off, hoff⟩
    else if off = m + m * m then markBit (fun r => M r x) j
    else !(markBit (fun r => M r x) j)
  have hcard1 : ∀ u, (vars1 u).card ≤ w := fun u => hcard _
  have hdep1 : ∀ u x y, (∀ i ∈ vars1 u, x i = y i) → f1 u x = f1 u y := by
    intro u x y hxy
    have hM := hdep ⟨u.1 / stride, nat_div_lt_of_lt_mul_right u.2⟩ x y hxy
    simp only [f1, markBit, hM]
  rcases ac0_local_family vars1 hcard1 f1 hdep1 with ⟨C1, hC1d, hC1s, hC1e⟩
  -- Wire accessors into Layer 3 (`K1` wires):
  let wMc : Fin L → Fin m → Fin K1 := fun j col =>
    ⟨j.1 * stride + col.1, by dsimp [K1, stride]; nlinarith [j.2, col.2]⟩
  let wMA : Fin L → Fin m → Fin m → Fin K1 := fun j r col =>
    ⟨j.1 * stride + (m + r.1 * m + col.1), by dsimp [K1, stride]; nlinarith [j.2, r.2, col.2]⟩
  let wZ : Fin L → Fin K1 := fun j =>
    ⟨j.1 * stride + (m + m * m), by dsimp [K1, stride]; nlinarith [j.2]⟩
  let wNotZ : Fin L → Fin K1 := fun j =>
    ⟨j.1 * stride + (m + m * m + 1), by dsimp [K1, stride]; nlinarith [j.2]⟩
  have hW_c : ∀ x j col, C1.eval x Fin.elim0 (wMc j col) = (M j x).c col := by
    intro x j col
    rw [hC1e x]
    have hdiv : (wMc j col).1 / stride = j.1 :=
      nat_mul_right_add_div hstride_pos (by dsimp [stride]; omega)
    have hmod : (wMc j col).1 % stride = col.1 :=
      nat_mul_right_add_mod (by dsimp [stride]; omega)
    have hlt : col.1 < m + m * m := by omega
    simp [f1, hdiv, hmod, hlt, affBMatBits, col.2]
  have hW_A : ∀ x j r col, C1.eval x Fin.elim0 (wMA j r col) = (M j x).A r col := by
    intro x j r col
    rw [hC1e x]
    have hoff_lt : m + r.1 * m + col.1 < m + m * m := by nlinarith [r.2, col.2]
    have hdiv : (wMA j r col).1 / stride = j.1 :=
      nat_mul_right_add_div hstride_pos (by dsimp [stride]; omega)
    have hmod : (wMA j r col).1 % stride = m + r.1 * m + col.1 :=
      nat_mul_right_add_mod (by dsimp [stride]; omega)
    have hnotm : ¬ (m + r.1 * m + col.1 < m) := by omega
    have hsub : m + r.1 * m + col.1 - m = r.1 * m + col.1 := by omega
    have hm0 : m ≠ 0 := by omega
    have hr_div : (r.1 * m + col.1) / m = r.1 := nat_mul_right_add_div (by omega) col.2
    have hc_mod : (r.1 * m + col.1) % m = col.1 := nat_mul_right_add_mod col.2
    simp [f1, hdiv, hmod, hoff_lt, affBMatBits, hnotm, hsub, hm0, hr_div, hc_mod]
  have hW_Z : ∀ x j, C1.eval x Fin.elim0 (wZ j) = markBit (fun r => M r x) j := by
    intro x j; rw [hC1e x]
    have hdiv : (wZ j).1 / stride = j.1 :=
      nat_mul_right_add_div hstride_pos (by dsimp [stride]; omega)
    have hmod : (wZ j).1 % stride = m + m * m :=
      nat_mul_right_add_mod (by dsimp [stride]; omega)
    simp [f1, hdiv, hmod]
  have hW_notZ : ∀ x j, C1.eval x Fin.elim0 (wNotZ j) = !(markBit (fun r => M r x) j) := by
    intro x j; rw [hC1e x]
    have hdiv : (wNotZ j).1 / stride = j.1 :=
      nat_mul_right_add_div hstride_pos (by dsimp [stride]; omega)
    have hmod : (wNotZ j).1 % stride = m + m * m + 1 :=
      nat_mul_right_add_mod (by dsimp [stride]; omega)
    simp [f1, hdiv, hmod]
  -- Layers 4–7: merge `inrun ∧ c_j[i]` and `tail ∧ c_j[i]` into Layer 4 (`andW`),
  -- OR-combine `runPrefixMat` & `collapsedTail` in Layer 5 (`orW`), form matrix-product terms
  -- in Layer 6 (`andW`), and output `(M̃_0, …, M̃_{L-1}, T)` in Layer 7 (`orW`).
  let w4_a := K1
  let w4_b := L * (L + 1)
  let w4_c := L * L * m
  let w4_d := L + 1
  let w4_e := L * m
  let W4 := w4_a + w4_b + w4_c + w4_d + w4_e
  let L4 : Fin W4 → ACCGate n 0 K1 := fun u =>
    if h1 : u.1 < w4_a then .wire ⟨u.1, h1⟩
    else if h2 : u.1 < w4_a + w4_b then
      let idx := u.1 - w4_a
      let t_idx := idx / (L + 1)
      let a_idx := idx % (L + 1)
      if ht : t_idx < L then
        if ha : a_idx ≤ t_idx then
          let t : Fin L := ⟨t_idx, ht⟩
          let prefixWires : List (Fin K1) :=
            if ha0 : a_idx = 0 then [wZ t]
            else [wZ t, wZ ⟨a_idx - 1, by omega⟩]
          let midWires : List (Fin K1) :=
            ((List.finRange L).filter (fun k => decide (a_idx ≤ k.1 ∧ k.1 < t_idx))).map wNotZ
          .andW (prefixWires ++ midWires)
        else .const false
      else .const false
    else if h3 : u.1 < w4_a + w4_b + w4_c then
      let idx := u.1 - (w4_a + w4_b)
      let tj := idx / m
      let i_idx := idx % m
      let t_idx := tj / L
      let j_idx := tj % L
      if ht : t_idx < L then
        if hj : j_idx < t_idx then
          let t : Fin L := ⟨t_idx, ht⟩
          let j : Fin L := ⟨j_idx, by omega⟩
          let i : Fin m := ⟨i_idx, Nat.mod_lt _ (by omega)⟩
          let midWires : List (Fin K1) :=
            ((List.finRange L).filter (fun k => decide (j_idx ≤ k.1 ∧ k.1 < t_idx))).map wNotZ
          .andW (wZ t :: wMc j i :: midWires)
        else .const false
      else .const false
    else if h4 : u.1 < w4_a + w4_b + w4_c + w4_d then
      let a_idx := u.1 - (w4_a + w4_b + w4_c)
      let prefixWires : List (Fin K1) :=
        if ha0 : a_idx = 0 then []
        else if haL : a_idx - 1 < L then [wZ ⟨a_idx - 1, haL⟩]
        else []
      let midWires : List (Fin K1) :=
        ((List.finRange L).filter (fun k => decide (a_idx ≤ k.1))).map wNotZ
      .andW (prefixWires ++ midWires)
    else
      let idx := u.1 - (w4_a + w4_b + w4_c + w4_d)
      let j_idx := idx / m
      let i_idx := idx % m
      if hj : j_idx < L then
        let j : Fin L := ⟨j_idx, hj⟩
        let i : Fin m := ⟨i_idx, Nat.mod_lt _ (by omega)⟩
        let midWires : List (Fin K1) :=
          ((List.finRange L).filter (fun k => decide (j_idx ≤ k.1))).map wNotZ
        .andW (wMc j i :: midWires)
      else .const false
  let C4 : MultiACC n 0 0 W4 := .comp C1 L4
  -- Wire accessors into Layer 4:
  let p4_prev : (t : Fin L) → (a : Fin (t.1 + 1)) → Fin W4 := fun t a =>
    ⟨w4_a + (t.1 * (L + 1) + a.1), by
      have h := nat_mul_add_lt_mul t.2 (show a.1 < L + 1 by omega)
      dsimp [W4, w4_b]; omega⟩
  let p4_inrunC : Fin L → Fin L → Fin m → Fin W4 := fun t j i =>
    ⟨w4_a + w4_b + ((t.1 * L + j.1) * m + i.1), by
      have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul t.2 j.2) i.2
      dsimp [W4, w4_c]; omega⟩
  let p4_last : Fin (L + 1) → Fin W4 := fun a =>
    ⟨w4_a + w4_b + w4_c + a.1, by dsimp [W4, w4_d]; omega⟩
  let p4_tailC : Fin L → Fin m → Fin W4 := fun j i =>
    ⟨w4_a + w4_b + w4_c + w4_d + (j.1 * m + i.1), by
      have h := nat_mul_add_lt_mul j.2 i.2
      dsimp [W4, w4_e]; omega⟩
  have h4_orig : ∀ x (u : Fin K1), C4.eval x Fin.elim0 ⟨u.1, by dsimp [W4, w4_a]; omega⟩ = C1.eval x Fin.elim0 u := by
    intro x u; simp [C4, MultiACC.eval, L4, w4_a, u.2, ACCGate.eval]
  have h4_prev : ∀ x (t : Fin L) (a : Fin (t.1 + 1)),
      C4.eval x Fin.elim0 (p4_prev t a) = prevSelector (markBit (fun r => M r x)) t a := by
    intro x t a
    have hlt1 : ¬ (w4_a + (t.1 * (L + 1) + a.1) < w4_a) := by omega
    have hlt2 : w4_a + (t.1 * (L + 1) + a.1) < w4_a + w4_b := by
      have h := nat_mul_add_lt_mul t.2 (show a.1 < L + 1 by omega)
      dsimp [w4_b]; omega
    have hsub : w4_a + (t.1 * (L + 1) + a.1) - w4_a = t.1 * (L + 1) + a.1 := by omega
    have hdiv : (t.1 * (L + 1) + a.1) / (L + 1) = t.1 :=
      nat_mul_right_add_div (Nat.succ_pos L) (by omega)
    have hmod : (t.1 * (L + 1) + a.1) % (L + 1) = a.1 :=
      nat_mul_right_add_mod (by omega)
    have ha_le : a.1 ≤ t.1 := Nat.lt_succ_iff.mp a.2
    apply Bool.eq_iff_iff.mpr
    simp only [C4, MultiACC.eval, p4_prev, L4, hlt1, hlt2, ↓reduceDIte, hsub, hdiv, hmod, t.2, ha_le,
      ACCGate.eval, List.all_append, Bool.and_eq_true, prevSelector, Bool.or_eq_true, decide_eq_true_eq]
    by_cases ha0 : a.1 = 0
    · simp only [ha0, ↓reduceDIte, List.all_cons, List.all_nil, Bool.and_true, hW_Z,
        true_or, and_true, List.all_eq_true, List.mem_map, List.mem_filter, List.mem_finRange,
        true_and, decide_eq_true_eq]
      constructor
      · rintro ⟨hzt, hall⟩
        refine ⟨hzt, fun k hk1 hk2 => ?_⟩
        have hnot := hall (wNotZ k) ⟨k, ⟨hk1, hk2⟩, rfl⟩
        rw [hW_notZ] at hnot
        cases hz : markBit (fun r => M r x) k <;> simp [hz] at hnot ⊢
      · rintro ⟨hzt, hall⟩
        refine ⟨hzt, ?_⟩
        rintro _ ⟨k, ⟨hk1, hk2⟩, rfl⟩
        rw [hW_notZ, hall k hk1 hk2]; rfl
    · have ha1 : a.1 - 1 < L := by omega
      simp only [ha0, ↓reduceDIte, List.all_cons, List.all_nil, Bool.and_true, Bool.and_eq_true,
        hW_Z, false_or, ha1, exists_true_left, List.all_eq_true, List.mem_map, List.mem_filter,
        List.mem_finRange, true_and, decide_eq_true_eq]
      constructor
      · rintro ⟨⟨hzt, hza⟩, hall⟩
        refine ⟨⟨hzt, hza⟩, fun k hk1 hk2 => ?_⟩
        have hnot := hall (wNotZ k) ⟨k, ⟨hk1, hk2⟩, rfl⟩
        rw [hW_notZ] at hnot
        cases hz : markBit (fun r => M r x) k <;> simp [hz] at hnot ⊢
      · rintro ⟨⟨hzt, hza⟩, hall⟩
        refine ⟨⟨hzt, hza⟩, ?_⟩
        rintro _ ⟨k, ⟨hk1, hk2⟩, rfl⟩
        rw [hW_notZ, hall k hk1 hk2]; rfl
  have h4_inrunC : ∀ x (t j : Fin L) (i : Fin m),
      C4.eval x Fin.elim0 (p4_inrunC t j i) =
        (inrunSelector (markBit (fun r => M r x)) t j && (M j x).c i) := by
    intro x t j i
    have hlt1 : ¬ (w4_a + w4_b + ((t.1 * L + j.1) * m + i.1) < w4_a) := by omega
    have hlt2 : ¬ (w4_a + w4_b + ((t.1 * L + j.1) * m + i.1) < w4_a + w4_b) := by omega
    have hlt3 : w4_a + w4_b + ((t.1 * L + j.1) * m + i.1) < w4_a + w4_b + w4_c := by
      have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul t.2 j.2) i.2
      dsimp [w4_c]; omega
    have hsub : w4_a + w4_b + ((t.1 * L + j.1) * m + i.1) - (w4_a + w4_b) =
        (t.1 * L + j.1) * m + i.1 := by omega
    have hdiv1 : ((t.1 * L + j.1) * m + i.1) / m = t.1 * L + j.1 :=
      nat_mul_right_add_div (by omega) i.2
    have hmod1 : ((t.1 * L + j.1) * m + i.1) % m = i.1 := nat_mul_right_add_mod i.2
    have hLpos : 0 < L := Nat.lt_of_le_of_lt (Nat.zero_le t.1) t.2
    have hdiv2 : (t.1 * L + j.1) / L = t.1 := nat_mul_right_add_div hLpos j.2
    have hmod2 : (t.1 * L + j.1) % L = j.1 := nat_mul_right_add_mod j.2
    apply Bool.eq_iff_iff.mpr
    simp only [C4, MultiACC.eval, p4_inrunC, L4, hlt1, hlt2, hlt3, ↓reduceDIte, hsub, hdiv1,
      hmod1, hdiv2, hmod2, t.2, ACCGate.eval, inrunSelector, Bool.and_eq_true, decide_eq_true_eq]
    by_cases hjt : j.1 < t.1
    · simp only [hjt, ↓reduceDIte, List.all_cons, Bool.and_eq_true, List.all_eq_true, List.mem_map,
        List.mem_filter, List.mem_finRange, true_and, decide_eq_true_eq, hW_Z, hW_c]
      constructor
      · rintro ⟨hzt, hc, hall⟩
        refine ⟨⟨⟨hzt, trivial⟩, fun k hk1 hk2 => ?_⟩, hc⟩
        have hnot := hall (wNotZ k) ⟨k, ⟨hk1, hk2⟩, rfl⟩
        rw [hW_notZ] at hnot
        cases hz : markBit (fun r => M r x) k <;> simp [hz] at hnot ⊢
      · rintro ⟨⟨⟨hzt, _⟩, hall⟩, hc⟩
        refine ⟨hzt, hc, ?_⟩
        rintro _ ⟨k, ⟨hk1, hk2⟩, rfl⟩
        rw [hW_notZ, hall k hk1 hk2]; rfl
    · simp [hjt]
  have h4_last : ∀ x (a : Fin (L + 1)),
      C4.eval x Fin.elim0 (p4_last a) = lastSelector (markBit (fun r => M r x)) a := by
    intro x a
    have hlt1 : ¬ (w4_a + w4_b + w4_c + a.1 < w4_a) := by omega
    have hlt2 : ¬ (w4_a + w4_b + w4_c + a.1 < w4_a + w4_b) := by omega
    have hlt3 : ¬ (w4_a + w4_b + w4_c + a.1 < w4_a + w4_b + w4_c) := by omega
    have hlt4 : w4_a + w4_b + w4_c + a.1 < w4_a + w4_b + w4_c + w4_d := by dsimp [w4_d]; omega
    have hsub : w4_a + w4_b + w4_c + a.1 - (w4_a + w4_b + w4_c) = a.1 := by omega
    apply Bool.eq_iff_iff.mpr
    simp only [C4, MultiACC.eval, p4_last, L4, hlt1, hlt2, hlt3, hlt4, ↓reduceDIte, hsub,
      ACCGate.eval, List.all_append, Bool.and_eq_true, lastSelector, Bool.or_eq_true, decide_eq_true_eq]
    by_cases ha0 : a.1 = 0
    · simp only [ha0, ↓reduceDIte, List.all_nil, true_or, true_and,
        List.all_eq_true, List.mem_map, List.mem_filter, List.mem_finRange, true_and, decide_eq_true_eq]
      constructor
      · intro hall k hk
        have hnot := hall (wNotZ k) ⟨k, hk, rfl⟩
        rw [hW_notZ] at hnot
        cases hz : markBit (fun r => M r x) k <;> simp [hz] at hnot ⊢
      · intro hall
        rintro _ ⟨k, hk, rfl⟩
        rw [hW_notZ, hall k hk]; rfl
    · have ha1 : a.1 - 1 < L := by omega
      simp only [ha0, ha1, ↓reduceDIte, List.all_cons, List.all_nil, Bool.and_true, hW_Z,
        false_or, exists_true_left, List.all_eq_true, List.mem_map, List.mem_filter,
        List.mem_finRange, true_and, decide_eq_true_eq]
      constructor
      · rintro ⟨hza, hall⟩
        refine ⟨hza, fun k hk => ?_⟩
        have hnot := hall (wNotZ k) ⟨k, hk, rfl⟩
        rw [hW_notZ] at hnot
        cases hz : markBit (fun r => M r x) k <;> simp [hz] at hnot ⊢
      · rintro ⟨hza, hall⟩
        refine ⟨hza, ?_⟩
        rintro _ ⟨k, hk, rfl⟩
        rw [hW_notZ, hall k hk]; rfl
  have h4_tailC : ∀ x (j : Fin L) (i : Fin m),
      C4.eval x Fin.elim0 (p4_tailC j i) =
        (tailSelector (markBit (fun r => M r x)) j && (M j x).c i) := by
    intro x j i
    have hlt1 : ¬ (w4_a + w4_b + w4_c + w4_d + (j.1 * m + i.1) < w4_a) := by omega
    have hlt2 : ¬ (w4_a + w4_b + w4_c + w4_d + (j.1 * m + i.1) < w4_a + w4_b) := by omega
    have hlt3 : ¬ (w4_a + w4_b + w4_c + w4_d + (j.1 * m + i.1) < w4_a + w4_b + w4_c) := by omega
    have hlt4 : ¬ (w4_a + w4_b + w4_c + w4_d + (j.1 * m + i.1) < w4_a + w4_b + w4_c + w4_d) := by omega
    have hsub : w4_a + w4_b + w4_c + w4_d + (j.1 * m + i.1) - (w4_a + w4_b + w4_c + w4_d) =
        j.1 * m + i.1 := by omega
    have hdiv : (j.1 * m + i.1) / m = j.1 := nat_mul_right_add_div (by omega) i.2
    have hmod : (j.1 * m + i.1) % m = i.1 := nat_mul_right_add_mod i.2
    apply Bool.eq_iff_iff.mpr
    simp only [C4, MultiACC.eval, p4_tailC, L4, hlt1, hlt2, hlt3, hlt4, ↓reduceDIte, hsub, hdiv,
      hmod, j.2, ACCGate.eval, List.all_cons, Bool.and_eq_true, List.all_eq_true, List.mem_map,
      List.mem_filter, List.mem_finRange, true_and, decide_eq_true_eq, hW_c, tailSelector]
    constructor
    · rintro ⟨hc, hall⟩
      refine ⟨fun k hk => ?_, hc⟩
      have hnot := hall (wNotZ k) ⟨k, hk, rfl⟩
      rw [hW_notZ] at hnot
      cases hz : markBit (fun r => M r x) k <;> simp [hz] at hnot ⊢
    · rintro ⟨hall, hc⟩
      refine ⟨hc, ?_⟩
      rintro _ ⟨k, hk, rfl⟩
      rw [hW_notZ, hall k hk]; rfl
  -- Layer 5 (depth 5): OR-combine into `runPrefixMat t` (`L * (m + m*m)`) + `collapsedTail` (`m + m*m`),
  -- passing through `K1`!
  let bs := m + m * m
  have hbs_pos : 0 < bs := by dsimp [bs]; omega
  let W5 := K1 + (L + 1) * bs
  let L5 : Fin W5 → ACCGate n 0 W4 := fun u =>
    if h1 : u.1 < K1 then .wire ⟨u.1, by dsimp [W4, w4_a]; omega⟩
    else
      let idx := u.1 - K1
      let blk := idx / bs
      let off := idx % bs
      if hblk : blk < L then
        let t : Fin L := ⟨blk, hblk⟩
        if hoff : off < m then
          let col : Fin m := ⟨off, hoff⟩
          .orW (((List.finRange L).flatMap (fun j =>
            ((List.finRange m).filter (fun i => permRange P (j.1 + 1) t.1 i col)).map
              (fun i => p4_inrunC t j i))))
        else
          let idxA := off - m
          let r : Fin m := ⟨idxA / m, Nat.div_lt_of_lt_mul (by
            have hmod : off < m + m * m := Nat.mod_lt idx hbs_pos
            dsimp [idxA]; omega)⟩
          let col : Fin m := ⟨idxA % m, Nat.mod_lt _ (by omega)⟩
          .orW (((List.finRange (t.1 + 1)).filter (fun a => permRange P a.1 t.1 r col)).map
            (fun a => p4_prev t a))
      else
        if hoff : off < m then
          let col : Fin m := ⟨off, hoff⟩
          .orW (((List.finRange L).flatMap (fun j =>
            ((List.finRange m).filter (fun i => permRange P (j.1 + 1) L i col)).map
              (fun i => p4_tailC j i))))
        else
          let idxA := off - m
          let r : Fin m := ⟨idxA / m, Nat.div_lt_of_lt_mul (by
            have hmod : off < m + m * m := Nat.mod_lt idx hbs_pos
            dsimp [idxA]; omega)⟩
          let col : Fin m := ⟨idxA % m, Nat.mod_lt _ (by omega)⟩
          .orW (((List.finRange (L + 1)).filter (fun a => permRange P a.1 L r col)).map
            (fun a => p4_last a))
  let C5 : MultiACC n 0 0 W5 := .comp C4 L5
  let p5_rpC : Fin L → Fin m → Fin W5 := fun t col =>
    ⟨K1 + (t.1 * bs + col.1), by
      have h := nat_mul_add_lt_mul (show t.1 < L + 1 by omega) (show col.1 < bs by dsimp [bs]; omega)
      dsimp [W5]; omega⟩
  let p5_rpA : Fin L → Fin m → Fin m → Fin W5 := fun t r col =>
    ⟨K1 + (t.1 * bs + (m + r.1 * m + col.1)), by
      have h1 : m + r.1 * m + col.1 < bs := by
        have h := nat_mul_add_lt_mul r.2 col.2; dsimp [bs]; omega
      have h2 := nat_mul_add_lt_mul (show t.1 < L + 1 by omega) h1
      dsimp [W5]; omega⟩
  let p5_tail : Fin bs → Fin W5 := fun off =>
    ⟨K1 + (L * bs + off.1), by
      have h := nat_mul_add_lt_mul (show L < L + 1 by omega) off.2
      dsimp [W5]; omega⟩
  have h5_orig : ∀ x (u : Fin K1), C5.eval x Fin.elim0 ⟨u.1, by dsimp [W5]; omega⟩ = C1.eval x Fin.elim0 u := by
    intro x u; simp [C5, MultiACC.eval, L5, u.2, ACCGate.eval, h4_orig]
  have h5_rpC : ∀ x (t : Fin L) (col : Fin m),
      C5.eval x Fin.elim0 (p5_rpC t col) = (runPrefixMat (fun r => M r x) P t).c col := by
    intro x t col
    have hnot1 : ¬ (K1 + (t.1 * bs + col.1) < K1) := by omega
    have hsub : K1 + (t.1 * bs + col.1) - K1 = t.1 * bs + col.1 := by omega
    have hdiv : (t.1 * bs + col.1) / bs = t.1 :=
      nat_mul_right_add_div hbs_pos (by dsimp [bs]; omega)
    have hmod : (t.1 * bs + col.1) % bs = col.1 :=
      nat_mul_right_add_mod (by dsimp [bs]; omega)
    apply Bool.eq_iff_iff.mpr
    simp only [C5, MultiACC.eval, p5_rpC, L5, hnot1, ↓reduceDIte, hsub, hdiv, hmod, t.2, col.2,
      ACCGate.eval, List.any_eq_true, List.mem_flatMap, List.mem_finRange, true_and,
      List.mem_map, List.mem_filter, runPrefixMat, decide_eq_true_eq, bvecMul_apply]
    constructor
    · rintro ⟨_, ⟨j, i, hp, rfl⟩, hval⟩
      rw [h4_inrunC, Bool.and_eq_true] at hval
      exact ⟨j, hval.1, i, hval.2, hp⟩
    · rintro ⟨j, hinr, i, hc, hp⟩
      exact ⟨p4_inrunC t j i, ⟨j, i, hp, rfl⟩, by rw [h4_inrunC, Bool.and_eq_true]; exact ⟨hinr, hc⟩⟩
  have h5_rpA : ∀ x (t : Fin L) (r col : Fin m),
      C5.eval x Fin.elim0 (p5_rpA t r col) = (runPrefixMat (fun s => M s x) P t).A r col := by
    intro x t r col
    have hoff_lt : m + r.1 * m + col.1 < bs := by
      have h := nat_mul_add_lt_mul r.2 col.2; dsimp [bs]; omega
    have hnot1 : ¬ (K1 + (t.1 * bs + (m + r.1 * m + col.1)) < K1) := by omega
    have hsub : K1 + (t.1 * bs + (m + r.1 * m + col.1)) - K1 = t.1 * bs + (m + r.1 * m + col.1) := by omega
    have hdiv : (t.1 * bs + (m + r.1 * m + col.1)) / bs = t.1 :=
      nat_mul_right_add_div hbs_pos hoff_lt
    have hmod : (t.1 * bs + (m + r.1 * m + col.1)) % bs = m + r.1 * m + col.1 :=
      nat_mul_right_add_mod hoff_lt
    have hnotm : ¬ (m + r.1 * m + col.1 < m) := by omega
    have hsubm : m + r.1 * m + col.1 - m = r.1 * m + col.1 := by omega
    have hr_div : (r.1 * m + col.1) / m = r.1 := nat_mul_right_add_div (by omega) col.2
    have hc_mod : (r.1 * m + col.1) % m = col.1 := nat_mul_right_add_mod col.2
    have hL5 : L5 (p5_rpA t r col) =
        .orW (((List.finRange (t.1 + 1)).filter (fun a => permRange P a.1 t.1 r col)).map
          (fun a => p4_prev t a)) := by
      have hbody : ∀ (blk : ℕ) (hblk : blk < L) (off : ℕ) (hoff : ¬ off < m) (hmod_lt : off < bs),
          blk = t.1 → (off - m) / m = r.1 → (off - m) % m = col.1 →
          (let t' : Fin L := ⟨blk, hblk⟩
           let idxA := off - m
           let r' : Fin m := ⟨idxA / m, Nat.div_lt_of_lt_mul (by dsimp [idxA, bs] at *; omega)⟩
           let col' : Fin m := ⟨idxA % m, Nat.mod_lt _ (by omega)⟩
           (ACCGate.orW (((List.finRange (t'.1 + 1)).filter (fun a => permRange P a.1 t'.1 r' col')).map
             (fun a => p4_prev t' a)) : ACCGate n 0 W4)) =
          (.orW (((List.finRange (t.1 + 1)).filter (fun a => permRange P a.1 t.1 r col)).map
            (fun a => p4_prev t a)) : ACCGate n 0 W4) := by
        rintro blk hblk off hoff hmod_lt rfl hr hc
        have hr' : (⟨(off - m) / m, Nat.div_lt_of_lt_mul (by dsimp [bs] at *; omega)⟩ : Fin m) = r := Fin.ext hr
        have hc' : (⟨(off - m) % m, Nat.mod_lt _ (by omega)⟩ : Fin m) = col := Fin.ext hc
        simp only [hr', hc', Fin.eta]
      dsimp only [L5, p5_rpA]
      rw [dite_eq_right_of_eq_false (eq_false hnot1),
        dite_eq_left_of_eq_true (eq_true (by rw [hsub, hdiv]; exact t.2)),
        dite_eq_right_of_eq_false (eq_false (by rw [hsub, hmod]; exact hnotm))]
      exact hbody _ _ _ (by rw [hsub, hmod]; exact hnotm) (Nat.mod_lt _ hbs_pos) (by rw [hsub, hdiv])
        (by rw [hsub, hmod, hsubm, hr_div]) (by rw [hsub, hmod, hsubm, hc_mod])
    apply Bool.eq_iff_iff.mpr
    change (L5 (p5_rpA t r col)).eval x (C4.eval x Fin.elim0) = true ↔ _
    rw [hL5]
    simp only [ACCGate.eval, List.any_eq_true, List.mem_map, List.mem_filter,
      List.mem_finRange, true_and, runPrefixMat, decide_eq_true_eq]
    constructor
    · rintro ⟨_, ⟨a, hp, rfl⟩, hval⟩
      rw [h4_prev] at hval; exact ⟨a, hval, hp⟩
    · rintro ⟨a, hprev, hp⟩
      exact ⟨p4_prev t a, ⟨a, hp, rfl⟩, by rw [h4_prev]; exact hprev⟩
  have h5_tail : ∀ x (off : Fin bs),
      C5.eval x Fin.elim0 (p5_tail off) = affBMatBits (collapsedTail (fun s => M s x) P) off := by
    intro x off
    have hnot1 : ¬ (K1 + (L * bs + off.1) < K1) := by omega
    have hsub : K1 + (L * bs + off.1) - K1 = L * bs + off.1 := by omega
    have hdiv : (L * bs + off.1) / bs = L := nat_mul_right_add_div hbs_pos off.2
    have hmod : (L * bs + off.1) % bs = off.1 := nat_mul_right_add_mod off.2
    have hnotL : ¬ (L < L) := Nat.lt_irrefl L
    apply Bool.eq_iff_iff.mpr
    simp only [C5, MultiACC.eval, p5_tail, L5, hnot1, ↓reduceDIte, hsub, hdiv, hmod, hnotL,
      affBMatBits]
    by_cases hoff : off.1 < m
    · simp only [hoff, ↓reduceDIte, ACCGate.eval, List.any_eq_true, List.mem_flatMap,
        List.mem_finRange, true_and, List.mem_map, List.mem_filter, collapsedTail,
        decide_eq_true_eq, bvecMul_apply]
      constructor
      · rintro ⟨_, ⟨j, i, hp, rfl⟩, hval⟩
        rw [h4_tailC, Bool.and_eq_true] at hval
        exact ⟨j, hval.1, i, hval.2, hp⟩
      · rintro ⟨j, htl, i, hc, hp⟩
        exact ⟨p4_tailC j i, ⟨j, i, hp, rfl⟩, by rw [h4_tailC, Bool.and_eq_true]; exact ⟨htl, hc⟩⟩
    · have hm0 : m ≠ 0 := by omega
      simp only [hoff, hm0, ↓reduceDIte, ACCGate.eval, List.any_eq_true, List.mem_map,
        List.mem_filter, List.mem_finRange, true_and, collapsedTail, decide_eq_true_eq]
      constructor
      · rintro ⟨_, ⟨a, hp, rfl⟩, hval⟩
        rw [h4_last] at hval; exact ⟨a, hval, hp⟩
      · rintro ⟨a, hlst, hp⟩
        exact ⟨p4_last a, ⟨a, hp, rfl⟩, by rw [h4_last]; exact hlst⟩
  -- Layer 6 (depth 6): Compute all conjunction terms for `collapsedElem t` (`runPrefixMat t * M_t`
  -- gated by `z_t`, or identity `1` gated by `¬z_t`) + pass through `collapsedTail`!
  let s6_c1 := L * m              -- `z_t && M_t.c[col]`
  let s6_c2 := L * m * m          -- `z_t && rp_t.c[i] && M_t.A[i, col]`
  let s6_a1 := L * m * m * m      -- `z_t && rp_t.A[r, k] && M_t.A[k, col]`
  let s6_id := L                  -- `¬z_t`
  let W6 := bs + s6_c1 + s6_c2 + s6_a1 + s6_id
  let L6 : Fin W6 → ACCGate n 0 W5 := fun u =>
    if h1 : u.1 < bs then .wire (p5_tail ⟨u.1, h1⟩)
    else if h2 : u.1 < bs + s6_c1 then
      let idx := u.1 - bs
      let t : Fin L := ⟨idx / m, nat_div_lt_of_lt_mul_right (by dsimp [s6_c1] at h2; omega)⟩
      let col : Fin m := ⟨idx % m, Nat.mod_lt _ (by omega)⟩
      .andW [⟨(wZ t).1, by dsimp [W5]; omega⟩, ⟨(wMc t col).1, by dsimp [W5]; omega⟩]
    else if h3 : u.1 < bs + s6_c1 + s6_c2 then
      let idx := u.1 - (bs + s6_c1)
      let tc := idx / m
      let i : Fin m := ⟨idx % m, Nat.mod_lt _ (by omega)⟩
      let t : Fin L := ⟨tc / m, nat_div_lt_of_lt_mul_right
        (nat_div_lt_of_lt_mul_right (by dsimp [s6_c2] at h3; omega))⟩
      let col : Fin m := ⟨tc % m, Nat.mod_lt _ (by omega)⟩
      .andW [⟨(wZ t).1, by dsimp [W5]; omega⟩, p5_rpC t i, ⟨(wMA t i col).1, by dsimp [W5]; omega⟩]
    else if h4 : u.1 < bs + s6_c1 + s6_c2 + s6_a1 then
      let idx := u.1 - (bs + s6_c1 + s6_c2)
      let trc := idx / m
      let k : Fin m := ⟨idx % m, Nat.mod_lt _ (by omega)⟩
      let tr := trc / m
      let col : Fin m := ⟨trc % m, Nat.mod_lt _ (by omega)⟩
      let t : Fin L := ⟨tr / m, nat_div_lt_of_lt_mul_right
        (nat_div_lt_of_lt_mul_right (nat_div_lt_of_lt_mul_right (by dsimp [s6_a1] at h4; omega)))⟩
      let r : Fin m := ⟨tr % m, Nat.mod_lt _ (by omega)⟩
      .andW [⟨(wZ t).1, by dsimp [W5]; omega⟩, p5_rpA t r k, ⟨(wMA t k col).1, by dsimp [W5]; omega⟩]
    else
      let t_idx := u.1 - (bs + s6_c1 + s6_c2 + s6_a1)
      if ht : t_idx < L then .wire ⟨(wNotZ ⟨t_idx, ht⟩).1, by dsimp [W5]; omega⟩
      else .const false
  let C6 : MultiACC n 0 0 W6 := .comp C5 L6
  let p6_tail : Fin bs → Fin W6 := fun off => ⟨off.1, by dsimp [W6]; omega⟩
  let p6_c1 : Fin L → Fin m → Fin W6 := fun t col =>
    ⟨bs + (t.1 * m + col.1), by
      have h := nat_mul_add_lt_mul t.2 col.2; dsimp [W6, s6_c1]; omega⟩
  let p6_c2 : Fin L → Fin m → Fin m → Fin W6 := fun t col i =>
    ⟨bs + s6_c1 + ((t.1 * m + col.1) * m + i.1), by
      have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul t.2 col.2) i.2; dsimp [W6, s6_c2]; omega⟩
  let p6_a1 : Fin L → Fin m → Fin m → Fin m → Fin W6 := fun t r col k =>
    ⟨bs + s6_c1 + s6_c2 + (((t.1 * m + r.1) * m + col.1) * m + k.1), by
      have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul (nat_mul_add_lt_mul t.2 r.2) col.2) k.2
      dsimp [W6, s6_a1]; omega⟩
  let p6_notZ : Fin L → Fin W6 := fun t =>
    ⟨bs + s6_c1 + s6_c2 + s6_a1 + t.1, by dsimp [W6, s6_id]; omega⟩
  have h6_tail : ∀ x (off : Fin bs),
      C6.eval x Fin.elim0 (p6_tail off) = affBMatBits (collapsedTail (fun s => M s x) P) off := by
    intro x off; simp [C6, MultiACC.eval, p6_tail, L6, off.2, ACCGate.eval, h5_tail]
  have h6_c1 : ∀ x (t : Fin L) (col : Fin m),
      C6.eval x Fin.elim0 (p6_c1 t col) = (markBit (fun s => M s x) t && (M t x).c col) := by
    intro x t col
    have h1 : ¬ (bs + (t.1 * m + col.1) < bs) := by omega
    have h2 : bs + (t.1 * m + col.1) < bs + s6_c1 := by
      have h := nat_mul_add_lt_mul t.2 col.2; dsimp [s6_c1]; omega
    have hsub : bs + (t.1 * m + col.1) - bs = t.1 * m + col.1 := by omega
    have hdiv : (t.1 * m + col.1) / m = t.1 := nat_mul_right_add_div (by omega) col.2
    have hmod : (t.1 * m + col.1) % m = col.1 := nat_mul_right_add_mod col.2
    simp [C6, MultiACC.eval, p6_c1, L6, h1, h2, hsub, hdiv, hmod, ACCGate.eval, h5_orig, hW_Z, hW_c]
  have h6_c2 : ∀ x (t : Fin L) (col i : Fin m),
      C6.eval x Fin.elim0 (p6_c2 t col i) =
        (markBit (fun s => M s x) t && (runPrefixMat (fun s => M s x) P t).c i && (M t x).A i col) := by
    intro x t col i
    have h1 : ¬ (bs + s6_c1 + ((t.1 * m + col.1) * m + i.1) < bs) := by omega
    have h2 : ¬ (bs + s6_c1 + ((t.1 * m + col.1) * m + i.1) < bs + s6_c1) := by omega
    have h3 : bs + s6_c1 + ((t.1 * m + col.1) * m + i.1) < bs + s6_c1 + s6_c2 := by
      have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul t.2 col.2) i.2; dsimp [s6_c2]; omega
    have hsub : bs + s6_c1 + ((t.1 * m + col.1) * m + i.1) - (bs + s6_c1) =
        (t.1 * m + col.1) * m + i.1 := by omega
    have hdiv1 : ((t.1 * m + col.1) * m + i.1) / m = t.1 * m + col.1 :=
      nat_mul_right_add_div (by omega) i.2
    have hmod1 : ((t.1 * m + col.1) * m + i.1) % m = i.1 := nat_mul_right_add_mod i.2
    have hdiv2 : (t.1 * m + col.1) / m = t.1 := nat_mul_right_add_div (by omega) col.2
    have hmod2 : (t.1 * m + col.1) % m = col.1 := nat_mul_right_add_mod col.2
    simp [C6, MultiACC.eval, p6_c2, L6, h1, h2, h3, hsub, hdiv1, hmod1, hdiv2, hmod2,
      ACCGate.eval, h5_orig, h5_rpC, hW_Z, hW_A, Bool.and_assoc]
  have h6_a1 : ∀ x (t : Fin L) (r col k : Fin m),
      C6.eval x Fin.elim0 (p6_a1 t r col k) =
        (markBit (fun s => M s x) t && (runPrefixMat (fun s => M s x) P t).A r k && (M t x).A k col) := by
    intro x t r col k
    have h1 : ¬ (bs + s6_c1 + s6_c2 + (((t.1 * m + r.1) * m + col.1) * m + k.1) < bs) := by omega
    have h2 : ¬ (bs + s6_c1 + s6_c2 + (((t.1 * m + r.1) * m + col.1) * m + k.1) < bs + s6_c1) := by omega
    have h3 : ¬ (bs + s6_c1 + s6_c2 + (((t.1 * m + r.1) * m + col.1) * m + k.1) < bs + s6_c1 + s6_c2) := by omega
    have h4 : bs + s6_c1 + s6_c2 + (((t.1 * m + r.1) * m + col.1) * m + k.1) < bs + s6_c1 + s6_c2 + s6_a1 := by
      have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul (nat_mul_add_lt_mul t.2 r.2) col.2) k.2
      dsimp [s6_a1]; omega
    have hsub : bs + s6_c1 + s6_c2 + (((t.1 * m + r.1) * m + col.1) * m + k.1) - (bs + s6_c1 + s6_c2) =
        ((t.1 * m + r.1) * m + col.1) * m + k.1 := by omega
    have hd1 : (((t.1 * m + r.1) * m + col.1) * m + k.1) / m = (t.1 * m + r.1) * m + col.1 :=
      nat_mul_right_add_div (by omega) k.2
    have hm1 : (((t.1 * m + r.1) * m + col.1) * m + k.1) % m = k.1 := nat_mul_right_add_mod k.2
    have hd2 : ((t.1 * m + r.1) * m + col.1) / m = t.1 * m + r.1 :=
      nat_mul_right_add_div (by omega) col.2
    have hm2 : ((t.1 * m + r.1) * m + col.1) % m = col.1 := nat_mul_right_add_mod col.2
    have hd3 : (t.1 * m + r.1) / m = t.1 := nat_mul_right_add_div (by omega) r.2
    have hm3 : (t.1 * m + r.1) % m = r.1 := nat_mul_right_add_mod r.2
    simp [C6, MultiACC.eval, p6_a1, L6, h1, h2, h3, h4, hsub, hd1, hm1, hd2, hm2, hd3, hm3,
      ACCGate.eval, h5_orig, h5_rpA, hW_Z, hW_A, Bool.and_assoc]
  have h6_notZ : ∀ x (t : Fin L),
      C6.eval x Fin.elim0 (p6_notZ t) = !(markBit (fun s => M s x) t) := by
    intro x t
    have h1 : ¬ (bs + s6_c1 + s6_c2 + s6_a1 + t.1 < bs) := by omega
    have h2 : ¬ (bs + s6_c1 + s6_c2 + s6_a1 + t.1 < bs + s6_c1) := by omega
    have h3 : ¬ (bs + s6_c1 + s6_c2 + s6_a1 + t.1 < bs + s6_c1 + s6_c2) := by omega
    have h4 : ¬ (bs + s6_c1 + s6_c2 + s6_a1 + t.1 < bs + s6_c1 + s6_c2 + s6_a1) := by omega
    have hsub : bs + s6_c1 + s6_c2 + s6_a1 + t.1 - (bs + s6_c1 + s6_c2 + s6_a1) = t.1 := by omega
    simp [C6, MultiACC.eval, p6_notZ, L6, h1, h2, h3, h4, hsub, t.2, ACCGate.eval, h5_orig, hW_notZ]
  -- Layer 7 (depth 7): final OR readout of `(L + 1) * bs` bits of `(M̃_0, …, M̃_{L-1}, T)`!
  let L7 : Fin ((L + 1) * bs) → ACCGate n 0 W6 := fun u =>
    let blk := u.1 / bs
    let off : Fin bs := ⟨u.1 % bs, Nat.mod_lt _ hbs_pos⟩
    if hblk : blk < L then
      let t : Fin L := ⟨blk, hblk⟩
      if hoff : off.1 < m then
        let col : Fin m := ⟨off.1, hoff⟩
        .orW (p6_c1 t col :: (List.finRange m).map (p6_c2 t col))
      else
        let idxA := off.1 - m
        let r : Fin m := ⟨idxA / m, Nat.div_lt_of_lt_mul (by have := off.2; dsimp [bs] at this; omega)⟩
        let col : Fin m := ⟨idxA % m, Nat.mod_lt _ (by omega)⟩
        let mulTerms := (List.finRange m).map (p6_a1 t r col)
        if r = col then .orW (p6_notZ t :: mulTerms)
        else .orW mulTerms
    else .wire (p6_tail off)
  let C7 : MultiACC n 0 0 ((L + 1) * bs) := .comp C6 L7
  refine ⟨C7, by simp [C7, C6, C5, C4, hC1d, MultiACC.depth], ?_, fun x => ?_⟩
  · -- Exact quadratic size bound in `(L + 1) ^ 2`
    simp only [C7, C6, C5, C4, MultiACC.size, hC1s, K1, stride, W4, w4_a, w4_b, w4_c, w4_d, w4_e,
      W5, bs, W6, s6_c1, s6_c2, s6_a1, s6_id]
    have hL0 : 1 ≤ (L + 1) ^ 2 := by
      have : (L + 1) ^ 2 = L * L + 2 * L + 1 := by ring
      omega
    have hL1 : L ≤ (L + 1) ^ 2 := by nlinarith
    have hL2 : L + 1 ≤ (L + 1) ^ 2 := by nlinarith
    have hL3 : L * (L + 1) ≤ (L + 1) ^ 2 := by nlinarith
    have hL4 : L * L ≤ (L + 1) ^ 2 := by nlinarith
    have hb1 : L * (m + m * m + 2) * (2 * w + 2 ^ w + 1) ≤
        ((m + m * m + 2) * (2 * w + 2 ^ w + 1)) * (L + 1) ^ 2 := by
      calc L * (m + m * m + 2) * (2 * w + 2 ^ w + 1)
          = ((m + m * m + 2) * (2 * w + 2 ^ w + 1)) * L := by ring
        _ ≤ ((m + m * m + 2) * (2 * w + 2 ^ w + 1)) * (L + 1) ^ 2 := Nat.mul_le_mul_left _ hL1
    have hb2 : L * (m + m * m + 2) ≤ (m + m * m + 2) * (L + 1) ^ 2 := by
      rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL1
    have hb3 : L * L * m ≤ m * (L + 1) ^ 2 := by
      rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL4
    have hb4 : L * m ≤ m * (L + 1) ^ 2 := by
      rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL1
    have hb5 : (L + 1) * (m + m * m) ≤ (m + m * m) * (L + 1) ^ 2 := by
      rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL2
    have hb6 : m + m * m ≤ (m + m * m) * (L + 1) ^ 2 := by
      simpa using Nat.mul_le_mul_left (m + m * m) hL0
    have hb7 : L * m * m ≤ (m * m) * (L + 1) ^ 2 := by
      calc L * m * m = (m * m) * L := by ring
        _ ≤ (m * m) * (L + 1) ^ 2 := Nat.mul_le_mul_left _ hL1
    have hb8 : L * m * m * m ≤ (m * m * m) * (L + 1) ^ 2 := by
      calc L * m * m * m = (m * m * m) * L := by ring
        _ ≤ (m * m * m) * (L + 1) ^ 2 := Nat.mul_le_mul_left _ hL1
    have hsum :
        ((m + m * m + 2) * (2 * w + 2 ^ w + 1)) * (L + 1) ^ 2 +
        (m + m * m + 2) * (L + 1) ^ 2 + (L + 1) ^ 2 + m * (L + 1) ^ 2 + (L + 1) ^ 2 + m * (L + 1) ^ 2 +
        (m + m * m + 2) * (L + 1) ^ 2 + (m + m * m) * (L + 1) ^ 2 +
        (m + m * m) * (L + 1) ^ 2 + m * (L + 1) ^ 2 + (m * m) * (L + 1) ^ 2 +
        (m * m * m) * (L + 1) ^ 2 + (L + 1) ^ 2 + (m + m * m) * (L + 1) ^ 2
        ≤ ((m + m * m + 2) * (2 * w + 2 ^ w + 1) + m * m * m + 6 * m * m + 8 * m + 8) * (L + 1) ^ 2 := by
      have hcoef :
          ((m + m * m + 2) * (2 * w + 2 ^ w + 1) + (m + m * m + 2) + 1 + m + 1 + m +
           (m + m * m + 2) + (m + m * m) + (m + m * m) + m + m * m + m * m * m + 1 + (m + m * m))
          ≤ ((m + m * m + 2) * (2 * w + 2 ^ w + 1) + m * m * m + 6 * m * m + 8 * m + 8) := by
        have : 6 * m * m = 6 * (m * m) := by ring
        omega
      calc _ = ((m + m * m + 2) * (2 * w + 2 ^ w + 1) + (m + m * m + 2) + 1 + m + 1 + m +
              (m + m * m + 2) + (m + m * m) + (m + m * m) + m + m * m + m * m * m + 1 + (m + m * m)) * (L + 1) ^ 2 := by ring
        _ ≤ _ := Nat.mul_le_mul_right _ hcoef
    omega
  · funext u
    have hbs0 : m + m * m ≠ 0 := by omega
    have hm0 : m ≠ 0 := by omega
    apply Bool.eq_iff_iff.mpr
    simp only [C7, MultiACC.eval, L7, lemma4OutputBits, hbs0, ↓reduceDIte]
    dsimp only [bs]
    by_cases hblk : u.1 / (m + m * m) < L
    · have hcol_true : ∀ (t : Fin L), markBit (fun s => M s x) t = true →
          (collapsedElem (fun s => M s x) P t).1 = runPrefixMat (fun s => M s x) P t * M t x := fun t ht => by
        simp [collapsedElem, ht]
      have hcol_false : ∀ (t : Fin L), markBit (fun s => M s x) t = false →
          (collapsedElem (fun s => M s x) P t).1 = 1 := fun t ht => by
        simp [collapsedElem, ht]; rfl
      simp only [hblk, ↓reduceDIte, affBMatBits]
      by_cases hoff : u.1 % (m + m * m) < m
      · simp only [hoff, ↓reduceDIte, ACCGate.eval, List.any_cons, Bool.or_eq_true,
          List.any_eq_true, List.mem_map, List.mem_finRange, true_and, h6_c1]
        by_cases hzt : markBit (fun s => M s x) ⟨u.1 / (m + m * m), hblk⟩ = true
        · rw [hcol_true _ hzt]
          simp only [hzt, Bool.true_and, AffBMat.mul_c, bvecOr_apply,
            bvecMul_apply, Bool.or_eq_true]
          constructor
          · rintro (hc | ⟨_, ⟨i, rfl⟩, hval⟩)
            · exact Or.inl hc
            · rw [h6_c2, hzt, Bool.true_and, Bool.and_eq_true] at hval
              exact Or.inr ⟨i, hval.1, hval.2⟩
          · rintro (hc | ⟨i, hrp, hA⟩)
            · exact Or.inl hc
            · refine Or.inr ⟨p6_c2 ⟨u.1 / (m + m * m), hblk⟩ ⟨u.1 % (m + m * m), hoff⟩ i, ⟨i, rfl⟩, ?_⟩
              rw [h6_c2, hzt, Bool.true_and, Bool.and_eq_true]; exact ⟨hrp, hA⟩
        · have hzf : markBit (fun s => M s x) ⟨u.1 / (m + m * m), hblk⟩ = false := Bool.eq_false_iff.mpr hzt
          rw [hcol_false _ hzf]
          simp only [hzf, Bool.false_and, Bool.false_eq_true, false_or]
          constructor
          · rintro ⟨_, ⟨i, rfl⟩, hval⟩
            rw [h6_c2, hzf] at hval; simp at hval
          · intro h1; exact False.elim (Bool.false_ne_true h1)
      · simp only [hoff, hm0, ↓reduceDIte]
        have hr_lt : (u.1 % (m + m * m) - m) / m < m :=
          Nat.div_lt_of_lt_mul (by have := Nat.mod_lt u.1 hbs_pos; dsimp [bs] at this; omega)
        have hc_lt : (u.1 % (m + m * m) - m) % m < m := Nat.mod_lt _ (by omega)
        by_cases hzt : markBit (fun s => M s x) ⟨u.1 / (m + m * m), hblk⟩ = true
        · rw [hcol_true _ hzt]
          by_cases hrc : (⟨(u.1 % (m + m * m) - m) / m, hr_lt⟩ : Fin m) = ⟨(u.1 % (m + m * m) - m) % m, hc_lt⟩
          · simp only [hrc, ↓reduceIte, ACCGate.eval, List.any_cons,
              Bool.or_eq_true, List.any_eq_true, List.mem_map, List.mem_finRange, true_and,
              h6_notZ, hzt, Bool.not_true, Bool.false_eq_true, false_or,
              AffBMat.mul_A, bmatMul_apply]
            constructor
            · rintro ⟨_, ⟨k, rfl⟩, hval⟩
              rw [h6_a1, hzt, Bool.true_and, Bool.and_eq_true] at hval; exact ⟨k, hval.1, hval.2⟩
            · rintro ⟨k, h1, h2⟩
              refine ⟨p6_a1 ⟨u.1 / (m + m * m), hblk⟩ ⟨(u.1 % (m + m * m) - m) % m, hc_lt⟩
                ⟨(u.1 % (m + m * m) - m) % m, hc_lt⟩ k, ⟨k, rfl⟩, ?_⟩
              rw [h6_a1, hzt, Bool.true_and, Bool.and_eq_true]; exact ⟨h1, h2⟩
          · simp only [hrc, ↓reduceIte, ACCGate.eval, List.any_eq_true,
              List.mem_map, List.mem_finRange, true_and, AffBMat.mul_A, bmatMul_apply]
            constructor
            · rintro ⟨_, ⟨k, rfl⟩, hval⟩
              rw [h6_a1, hzt, Bool.true_and, Bool.and_eq_true] at hval; exact ⟨k, hval.1, hval.2⟩
            · rintro ⟨k, h1, h2⟩
              refine ⟨p6_a1 ⟨u.1 / (m + m * m), hblk⟩ ⟨(u.1 % (m + m * m) - m) / m, hr_lt⟩
                ⟨(u.1 % (m + m * m) - m) % m, hc_lt⟩ k, ⟨k, rfl⟩, ?_⟩
              rw [h6_a1, hzt, Bool.true_and, Bool.and_eq_true]; exact ⟨h1, h2⟩
        · have hzf : markBit (fun s => M s x) ⟨u.1 / (m + m * m), hblk⟩ = false := Bool.eq_false_iff.mpr hzt
          rw [hcol_false _ hzf]
          by_cases hrc : (⟨(u.1 % (m + m * m) - m) / m, hr_lt⟩ : Fin m) = ⟨(u.1 % (m + m * m) - m) % m, hc_lt⟩
          · simp only [hrc, ↓reduceIte, ACCGate.eval, List.any_cons, Bool.or_eq_true, h6_notZ, hzf,
              Bool.not_false, true_or]
            constructor
            · intro _; change bmatOne _ _ = true; simp [bmatOne]
            · intro _; trivial
          · simp only [hrc, ↓reduceIte, ACCGate.eval, List.any_eq_true,
              List.mem_map, List.mem_finRange, true_and]
            constructor
            · rintro ⟨_, ⟨k, rfl⟩, hval⟩
              rw [h6_a1, hzf] at hval; simp at hval
            · intro h1; change bmatOne _ _ = true at h1; simp [bmatOne, hrc] at h1
    · simp [hblk, ACCGate.eval, h6_tail]

/-! ### Part 5D: Barrington–Thérien Krohn–Rhodes Cascade Simulation in `ACC^0[q]` -/

/-- A single stage in a Krohn–Rhodes / Barrington–Thérien cascade over modulus `q`:
- `resetId`: aperiodic `U_2`-type reset/identity stage on finite state space `Fin k`;
- `cyclic`: cyclic group stage `ZMod p` with `2 ≤ p` and `p ∣ q`. -/
inductive KRStage (M Sprev : Type) (q : ℕ) where
  | resetId (k : ℕ) (hk : 1 ≤ k) (init : Fin k) (step : M → Sprev → Option (Fin k))
  | cyclic (p : ℕ) (hp : 2 ≤ p) (hdvd : p ∣ q) (step : M → Sprev → Fin p)

/-- State type of a single `KRStage`. -/
def KRStage.State {M Sprev : Type} {q : ℕ} : KRStage M Sprev q → Type
  | .resetId k _ _ _ => Fin k
  | .cyclic p _ _ _ => Fin p

def KRStage.initState {M Sprev : Type} {q : ℕ} : (st : KRStage M Sprev q) → st.State
  | .resetId _ _ init _ => init
  | .cyclic p hp _ _ => ⟨0, by omega⟩

def KRStage.nextState {M Sprev : Type} {q : ℕ} :
    (st : KRStage M Sprev q) → M → Sprev → st.State → st.State
  | .resetId _ _ _ step, a, sp, cur =>
      match step a sp with
      | some r => r
      | none => cur
  | .cyclic p hp _ step, a, sp, cur =>
      ⟨(cur.1 + (step a sp).1) % p, Nat.mod_lt _ (by omega)⟩

/-- A Krohn–Rhodes cascade of `K` stages over input alphabet `M` and modulus `q`,
indexed by its concrete product state space `S : Type`. -/
inductive KRCascadeChain (M : Type) (q : ℕ) : Type → Type 1 where
  | nil : KRCascadeChain M q (Fin 1)
  | snoc {Sprev : Type} (prev : KRCascadeChain M q Sprev) (stage : KRStage M Sprev q) :
      KRCascadeChain M q (Sprev × stage.State)

def KRCascadeChain.len {M : Type} {q : ℕ} : {S : Type} → KRCascadeChain M q S → ℕ
  | _, .nil => 0
  | _, .snoc prev _ => prev.len + 1

def KRCascadeChain.stateCard {M : Type} {q : ℕ} : {S : Type} → KRCascadeChain M q S → ℕ
  | _, .nil => 1
  | _, .snoc prev (.resetId k _ _ _) => prev.stateCard * k
  | _, .snoc prev (.cyclic p _ _ _) => prev.stateCard * p

private def finProdFinEquiv {a b : ℕ} : Fin a × Fin b ≃ Fin (a * b) where
  toFun p := ⟨p.1.1 * b + p.2.1, nat_mul_add_lt_mul p.1.2 p.2.2⟩
  invFun z :=
    if hb : b = 0 then
      False.elim (by have := z.2; simp [hb] at this)
    else
      (⟨z.1 / b, nat_div_lt_of_lt_mul_right z.2⟩, ⟨z.1 % b, Nat.mod_lt _ (Nat.pos_of_ne_zero hb)⟩)
  left_inv := fun ⟨x, y⟩ => by
    have hb : b ≠ 0 := Nat.ne_of_gt (Nat.lt_of_le_of_lt (Nat.zero_le y.1) y.2)
    simp only [hb, ↓reduceDIte]
    exact Prod.ext (Fin.ext (nat_mul_right_add_div (Nat.pos_of_ne_zero hb) y.2))
      (Fin.ext (nat_mul_right_add_mod y.2))
  right_inv := fun z => by
    have hb : b ≠ 0 := by intro h; have := z.2; simp [h] at this
    simp only [hb, ↓reduceDIte]
    exact Fin.ext (by dsimp; rw [Nat.mul_comm]; exact Nat.div_add_mod z.1 b)

lemma KRCascadeChain.stateCard_pos {M : Type} {q : ℕ} {S : Type} (C : KRCascadeChain M q S) :
    0 < C.stateCard := by
  induction C with
  | nil => exact Nat.one_pos
  | snoc prev st ih =>
    cases st with
    | resetId k hk _ _ => exact Nat.mul_pos ih hk
    | cyclic p hp _ _ => exact Nat.mul_pos ih (by omega)

/-- Concrete equivalence `S ≃ Fin C.stateCard` for 1-hot circuit wire indexing. -/
def KRCascadeChain.stateEquiv {M : Type} {q : ℕ} : {S : Type} → (C : KRCascadeChain M q S) → S ≃ Fin C.stateCard
  | _, .nil => Equiv.refl (Fin 1)
  | _, .snoc prev (.resetId k _ _ _) =>
      (Equiv.prodCongr prev.stateEquiv (Equiv.refl (Fin k))).trans finProdFinEquiv
  | _, .snoc prev (.cyclic p _ _ _) =>
      (Equiv.prodCongr prev.stateEquiv (Equiv.refl (Fin p))).trans finProdFinEquiv

private lemma stateEquiv_snoc_resetId_eq_iff {M : Type} {q k : ℕ} {Sprev : Type}
    (prev : KRCascadeChain M q Sprev) (hk : 1 ≤ k) (init : Fin k) (step : M → Sprev → Option (Fin k))
    (p : Sprev × Fin k) (s : Fin (prev.stateCard * k)) :
    (KRCascadeChain.snoc prev (.resetId k hk init step)).stateEquiv p = s ↔
      prev.stateEquiv p.1 = ⟨s.1 / k, nat_div_lt_of_lt_mul_right s.2⟩ ∧
      p.2 = ⟨s.1 % k, Nat.mod_lt _ hk⟩ := by
  constructor
  · intro h
    have hval : (prev.stateEquiv p.1).1 * k + p.2.1 = s.1 := congrArg Fin.val h
    refine ⟨Fin.ext ?_, Fin.ext ?_⟩
    · dsimp only; rw [← hval]; exact (nat_mul_right_add_div hk p.2.2).symm
    · dsimp only; rw [← hval]; exact (nat_mul_right_add_mod p.2.2).symm
  · rintro ⟨h1, h2⟩
    apply Fin.ext
    change (prev.stateEquiv p.1).1 * k + p.2.1 = s.1
    rw [congrArg Fin.val h1, congrArg Fin.val h2]
    dsimp only
    rw [Nat.mul_comm]; exact Nat.div_add_mod s.1 k

private lemma stateEquiv_snoc_cyclic_eq_iff {M : Type} {q p : ℕ} {Sprev : Type}
    (prev : KRCascadeChain M q Sprev) (hp : 2 ≤ p) (hdvd : p ∣ q) (step : M → Sprev → Fin p)
    (x : Sprev × Fin p) (s : Fin (prev.stateCard * p)) :
    (KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).stateEquiv x = s ↔
      prev.stateEquiv x.1 = ⟨s.1 / p, nat_div_lt_of_lt_mul_right s.2⟩ ∧
      x.2 = ⟨s.1 % p, Nat.mod_lt _ (by omega)⟩ := by
  constructor
  · intro h
    have hval : (prev.stateEquiv x.1).1 * p + x.2.1 = s.1 := congrArg Fin.val h
    refine ⟨Fin.ext ?_, Fin.ext ?_⟩
    · dsimp only; rw [← hval]; exact (nat_mul_right_add_div (by omega : 0 < p) x.2.2).symm
    · dsimp only; rw [← hval]; exact (nat_mul_right_add_mod x.2.2).symm
  · rintro ⟨h1, h2⟩
    apply Fin.ext
    change (prev.stateEquiv x.1).1 * p + x.2.1 = s.1
    rw [congrArg Fin.val h1, congrArg Fin.val h2]
    dsimp only
    rw [Nat.mul_comm]; exact Nat.div_add_mod s.1 p

def KRCascadeChain.init {M : Type} {q : ℕ} : {S : Type} → (C : KRCascadeChain M q S) → S
  | _, .nil => ⟨0, Nat.one_pos⟩
  | _, .snoc prev st => (prev.init, st.initState)

def KRCascadeChain.step {M : Type} {q : ℕ} :
    {S : Type} → (C : KRCascadeChain M q S) → M → S → S
  | _, .nil, _, _ => ⟨0, Nat.one_pos⟩
  | _, .snoc prev st, a, (sp, sc) => (prev.step a sp, st.nextState a sp sc)

/-- Prefix state after reading the first `u` symbols of `w : Fin L → M`. -/
def KRCascadeChain.runPrefix {M : Type} {q L : ℕ} {S : Type} (C : KRCascadeChain M q S)
    (w : Fin L → M) : (u : ℕ) → u ≤ L → S
  | 0, _ => C.init
  | u + 1, hu => C.step (w ⟨u, by omega⟩) (C.runPrefix w u (by omega))

/-- A full Krohn–Rhodes / Barrington–Thérien cascade realizing the word problem of a finite monoid `M`
using only `U_2`-type reset/identity stages and cyclic `ZMod p` stages with `p ∣ q`. -/
structure KRCascade (M : Type) [Monoid M] (q : ℕ) where
  State : Type
  chain : KRCascadeChain M q State
  readout : State → M
  correct : ∀ {L : ℕ} (w : Fin L → M),
    readout (chain.runPrefix w L le_rfl) = (List.ofFn w).prod

/-- **Unconditional Barrington–Thérien Cascade Simulation (`PROOF.md` §4):**
For ANY finite alphabet `M` (`eM : M ≃ Fin mCard`), ANY modulus `q ≥ 2`, ANY `KRCascadeChain M q S`,
and ANY word length `L`, there exists an explicit layered `ACC^0[q]` circuit (`MultiACC n q`) taking
the `L * mCard` 1-hot input wires for `w : Fin L → M` and outputting BOTH the passed-through input
wires AND the `(L + 1) * C.stateCard` 1-hot prefix-state wires `C.runPrefix w u` (`0 ≤ u ≤ L`), with:
- **Depth `≤ 4 * C.len + 1`** (universal constant depending ONLY on cascade length `C.len`!);
- **Size `≤ c(C, mCard) * (L + 1)^2`** (explicit quadratic size in `L`, independent of `n`!). -/
theorem cascadeChain_prefix_sim {n q mCard : ℕ} (hq : 2 ≤ q)
    {M : Type} (eM : M ≃ Fin mCard) {State : Type} (C : KRCascadeChain M q State) :
    ∃ (cSize : ℕ), ∀ (L : ℕ),
      ∃ circ : MultiACC n q (L * mCard) (L * mCard + (L + 1) * C.stateCard),
        circ.depth ≤ 4 * C.len + 1 ∧
        circ.size ≤ cSize * (L + 1) ^ 2 ∧
        ∀ (x : Fin n → Bool) (w : Fin L → M),
          let inV : Fin (L * mCard) → Bool := fun u =>
            if _hm0 : mCard = 0 then false
            else
              let t : Fin L := ⟨u.1 / mCard, nat_div_lt_of_lt_mul_right u.2⟩
              decide ((eM (w t)).1 = u.1 % mCard)
          let outV := circ.eval x inV
          (∀ u : Fin (L * mCard), outV ⟨u.1, by omega⟩ = inV u) ∧
          (∀ (u : Fin (L + 1)) (s : Fin C.stateCard),
            outV ⟨L * mCard + (u.1 * C.stateCard + s.1), by nlinarith [u.2, s.2]⟩ =
              decide (C.stateEquiv (C.runPrefix w u.1 (Nat.lt_succ_iff.mp u.2)) = s)) := by
  induction C with
  | nil =>
    refine ⟨mCard + 2, fun L => ?_⟩
    let L0 : Fin (L * mCard + (L + 1) * 1) → ACCGate n q (L * mCard) := fun u =>
      if h : u.1 < L * mCard then .wire ⟨u.1, h⟩ else .const true
    refine ⟨.comp .id L0, by simp [MultiACC.depth, KRCascadeChain.len], ?_, fun x w => ?_⟩
    · simp only [MultiACC.size, KRCascadeChain.stateCard, Nat.zero_add, Nat.mul_one]
      have hsq : (L + 1) ^ 2 = L * L + 2 * L + 1 := by ring
      have h1 : L ≤ (L + 1) ^ 2 := by omega
      have h2 : L + 1 ≤ (L + 1) ^ 2 := by omega
      calc L * mCard + (L + 1)
          ≤ (L + 1) ^ 2 * mCard + (L + 1) ^ 2 := Nat.add_le_add (Nat.mul_le_mul_right _ h1) h2
        _ = (mCard + 1) * (L + 1) ^ 2 := by ring
        _ ≤ (mCard + 2) * (L + 1) ^ 2 := Nat.mul_le_mul_right _ (by omega)
    · refine ⟨fun u => by simp [MultiACC.eval, L0, u.2, ACCGate.eval], fun u s => ?_⟩
      have hs0 : s = ⟨0, Nat.one_pos⟩ := Fin.ext (by
        have := s.2; dsimp [KRCascadeChain.stateCard] at this ⊢; omega)
      subst hs0
      have hnot : ¬ (L * mCard + (u.1 * 1 + 0) < L * mCard) := by omega
      have hrun : KRCascadeChain.runPrefix (KRCascadeChain.nil (M := M) (q := q)) w u.1 (Nat.lt_succ_iff.mp u.2) = ⟨0, Nat.one_pos⟩ :=
        Fin.ext (by
          have := (KRCascadeChain.runPrefix (KRCascadeChain.nil (M := M) (q := q)) w u.1 (Nat.lt_succ_iff.mp u.2)).2
          dsimp; omega)
      change (L0 ⟨L * mCard + (u.1 * 1 + 0), _⟩).eval x _ =
        decide ((Equiv.refl (Fin 1)) (KRCascadeChain.runPrefix (KRCascadeChain.nil (M := M) (q := q)) w u.1 (Nat.lt_succ_iff.mp u.2)) = ⟨0, Nat.one_pos⟩)
      rw [hrun]
      dsimp only [L0]
      rw [dite_eq_right_of_eq_false (eq_false hnot)]
      rfl
  | snoc prev st ih =>
    rcases ih with ⟨cPrev, hPrev⟩
    have hsp_pos : 0 < prev.stateCard := prev.stateCard_pos
    cases st with
    | resetId k hk init step =>
      -- 4 layers on top of `prev`:
      --   Step A (1 `andW` layer): for each `(t, a, sp)`, detect `w t = a ∧ prevPrefix(t) = sp` (size `L * mCard * S`).
      --   Step B (1 `orW` layer): compute `isReset(t, r)` (`L * k`) and `isId(t)` (`L`).
      --   Step C (1 `andW` layer): compute `allId(u)` (`L + 1`) and `lastReset(u, t, r)` (`(L + 1) * L * k`).
      --   Step D (1 `orW` + `andW`? Wait: we can fold `prevPrefix(u) = sp` right into Step C's `andW`!!
      --           YES!! `allIdS(u, sp) := prevPrefix(u) = sp ∧ allId(u)` and
      --           `lastResetS(u, sp, t, r) := prevPrefix(u) = sp ∧ isReset(t, r) ∧ ⋀_{t < j < u} isId(j)`!
      --           Then Step D is ONE single `orW` layer!! EXACTLY 4 LAYERS!!)
      let S := prev.stateCard
      refine ⟨cPrev + 4 * mCard + 4 * S + 4 * mCard * S + 4 * k * S + 4 * k + 8, fun L => ?_⟩
      rcases hPrev L with ⟨cP, hcPd, hcPs, hcPe⟩
      let Wp := L * mCard + (L + 1) * S
      -- Accessors into `cP` outputs (`Wp` wires):
      let wIn : Fin L → Fin mCard → Fin Wp := fun t a =>
        ⟨t.1 * mCard + a.1, by dsimp [Wp]; nlinarith [t.2, a.2]⟩
      let wPr : Fin (L + 1) → Fin S → Fin Wp := fun u sp =>
        ⟨L * mCard + (u.1 * S + sp.1), by dsimp [Wp]; nlinarith [u.2, sp.2]⟩
      -- Step A (Layer +1): passthrough `Wp` + `L * mCard * S` pairs `(t, a, sp)`
      let Wa := Wp + L * mCard * S
      let La : Fin Wa → ACCGate n q Wp := fun u =>
        if h1 : u.1 < Wp then .wire ⟨u.1, h1⟩
        else
          let idx := u.1 - Wp
          let ta := idx / S
          let sp : Fin S := ⟨idx % S, Nat.mod_lt _ hsp_pos⟩
          if hm0 : mCard = 0 then .const false
          else
            let t : Fin L := ⟨ta / mCard, nat_div_lt_of_lt_mul_right
              (nat_div_lt_of_lt_mul_right (by dsimp [Wa] at u; omega))⟩
            let a : Fin mCard := ⟨ta % mCard, Nat.mod_lt _ (Nat.pos_of_ne_zero hm0)⟩
            .andW [wIn t a, wPr ⟨t.1, Nat.lt_succ_of_lt t.2⟩ sp]
      let pA : Fin L → Fin mCard → Fin S → Fin Wa := fun t a sp =>
        ⟨Wp + ((t.1 * mCard + a.1) * S + sp.1), by
          have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul t.2 a.2) sp.2
          dsimp [Wa]; omega⟩
      -- Step B (Layer +2): passthrough `Wp` + `isReset(t, r)` (`L * k`) + `isId(t)` (`L`)
      let Wb := Wp + L * k + L
      let Lb : Fin Wb → ACCGate n q Wa := fun u =>
        if h1 : u.1 < Wp then .wire ⟨u.1, by dsimp [Wa]; omega⟩
        else if h2 : u.1 < Wp + L * k then
          let idx := u.1 - Wp
          let t : Fin L := ⟨idx / k, nat_div_lt_of_lt_mul_right (by omega)⟩
          let r : Fin k := ⟨idx % k, Nat.mod_lt _ hk⟩
          .orW ((List.finRange mCard).flatMap (fun a =>
            ((List.finRange S).filter (fun sp =>
              decide (step (eM.symm a) (prev.stateEquiv.symm sp) = some r))).map (pA t a)))
        else
          let t : Fin L := ⟨u.1 - (Wp + L * k), by dsimp [Wb] at u; omega⟩
          .orW ((List.finRange mCard).flatMap (fun a =>
            ((List.finRange S).filter (fun sp =>
              decide (step (eM.symm a) (prev.stateEquiv.symm sp) = none))).map (pA t a)))
      let pB_rst : Fin L → Fin k → Fin Wb := fun t r =>
        ⟨Wp + (t.1 * k + r.1), by dsimp [Wb]; nlinarith [t.2, r.2]⟩
      let pB_id : Fin L → Fin Wb := fun t =>
        ⟨Wp + L * k + t.1, by dsimp [Wb]; omega⟩
      -- Step C (Layer +3): passthrough `L * mCard` + `allIdS(u, sp)` (`(L+1)*S`) + `lastResetS(u, sp, t, r)` (`(L+1)*S*L*k`)
      let Wc_in := L * mCard
      let Wc_all := (L + 1) * S
      let Wc_rst := (L + 1) * S * L * k
      let Wc := Wc_in + Wc_all + Wc_rst
      let Lc : Fin Wc → ACCGate n q Wb := fun u =>
        if h1 : u.1 < Wc_in then .wire ⟨u.1, by dsimp [Wb, Wp, Wc_in] at *; omega⟩
        else if h2 : u.1 < Wc_in + Wc_all then
          let idx := u.1 - Wc_in
          let uPos : Fin (L + 1) := ⟨idx / S, nat_div_lt_of_lt_mul_right (by dsimp [Wc_all] at h2; omega)⟩
          let sp : Fin S := ⟨idx % S, Nat.mod_lt _ hsp_pos⟩
          let idWires := ((List.finRange L).filter (fun j => decide (j.1 < uPos.1))).map pB_id
          .andW (⟨(wPr uPos sp).1, by dsimp [Wb]; omega⟩ :: idWires)
        else
          let idx := u.1 - (Wc_in + Wc_all)
          let r : Fin k := ⟨idx % k, Nat.mod_lt _ hk⟩
          let idx1 := idx / k
          if hL0 : L = 0 then .const false
          else
            let t : Fin L := ⟨idx1 % L, Nat.mod_lt _ (Nat.pos_of_ne_zero hL0)⟩
            let idx2 := idx1 / L
            let sp : Fin S := ⟨idx2 % S, Nat.mod_lt _ hsp_pos⟩
            let uPos : Fin (L + 1) := ⟨idx2 / S, nat_div_lt_of_lt_mul_right
              (nat_div_lt_of_lt_mul_right (nat_div_lt_of_lt_mul_right (by dsimp [Wc, Wc_rst] at u; omega)))⟩
            if htu : t.1 < uPos.1 then
              let idWires := ((List.finRange L).filter (fun j => decide (t.1 < j.1 ∧ j.1 < uPos.1))).map pB_id
              .andW (⟨(wPr uPos sp).1, by dsimp [Wb]; omega⟩ :: pB_rst t r :: idWires)
            else .const false
      let pC_all : Fin (L + 1) → Fin S → Fin Wc := fun uPos sp =>
        ⟨Wc_in + (uPos.1 * S + sp.1), by dsimp [Wc, Wc_all]; nlinarith [uPos.2, sp.2]⟩
      let pC_rst : Fin (L + 1) → Fin S → Fin L → Fin k → Fin Wc := fun uPos sp t r =>
        ⟨Wc_in + Wc_all + (((uPos.1 * S + sp.1) * L + t.1) * k + r.1), by
          have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul (nat_mul_add_lt_mul uPos.2 sp.2) t.2) r.2
          dsimp [Wc, Wc_rst]; omega⟩
      -- Step D (Layer +4): passthrough `L * mCard` + final 1-hot `(L + 1) * (S * k)` state wires!
      let Wd := L * mCard + (L + 1) * (S * k)
      let Ld : Fin Wd → ACCGate n q Wc := fun u =>
        if h1 : u.1 < L * mCard then .wire ⟨u.1, by dsimp [Wc, Wc_in]; omega⟩
        else
          let idx := u.1 - L * mCard
          let uPos : Fin (L + 1) := ⟨idx / (S * k), nat_div_lt_of_lt_mul_right (by dsimp [Wd] at u; omega)⟩
          let stIdx := idx % (S * k)
          let sp : Fin S := ⟨stIdx / k, nat_div_lt_of_lt_mul_right (Nat.mod_lt idx (Nat.mul_pos hsp_pos hk))⟩
          let r : Fin k := ⟨stIdx % k, Nat.mod_lt _ hk⟩
          let rstList := (List.finRange L).map (fun t => pC_rst uPos sp t r)
          if r = init then .orW (pC_all uPos sp :: rstList)
          else .orW rstList
      let circ : MultiACC n q (L * mCard) Wd := .comp (.comp (.comp (.comp cP La) Lb) Lc) Ld
      refine ⟨circ, by simp [circ, MultiACC.depth, KRCascadeChain.len]; omega, ?_, fun x w => ?_⟩
      · -- Size bound: quadratic in `L + 1`
        simp only [circ, MultiACC.size, KRCascadeChain.stateCard, Wa, Wb, Wc, Wd, Wp, Wc_in, Wc_all, Wc_rst]
        have hsq : (L + 1) ^ 2 = L * L + 2 * L + 1 := by ring
        have hL1 : L ≤ (L + 1) ^ 2 := by omega
        have hL2 : L + 1 ≤ (L + 1) ^ 2 := by omega
        have hL3 : (L + 1) * L ≤ (L + 1) ^ 2 := by
          have : (L + 1) * L = L * L + L := by ring
          omega
        have hb1 : L * mCard ≤ mCard * (L + 1) ^ 2 := by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL1
        have hb2 : (L + 1) * S ≤ S * (L + 1) ^ 2 := by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL2
        have hb3 : L * mCard * S ≤ (mCard * S) * (L + 1) ^ 2 := by
          calc L * mCard * S = (mCard * S) * L := by ring
            _ ≤ (mCard * S) * (L + 1) ^ 2 := Nat.mul_le_mul_left _ hL1
        have hb4 : L * k ≤ k * (L + 1) ^ 2 := by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL1
        have hb5 : (L + 1) * S * L * k ≤ (k * S) * (L + 1) ^ 2 := by
          calc (L + 1) * S * L * k = (k * S) * ((L + 1) * L) := by ring
            _ ≤ (k * S) * (L + 1) ^ 2 := Nat.mul_le_mul_left _ hL3
        have hb6 : (L + 1) * (S * k) ≤ (k * S) * (L + 1) ^ 2 := by
          calc (L + 1) * (S * k) = (k * S) * (L + 1) := by ring
            _ ≤ (k * S) * (L + 1) ^ 2 := Nat.mul_le_mul_left _ hL2
        have hsum :
            cPrev * (L + 1) ^ 2 +
            (mCard * (L + 1) ^ 2 + S * (L + 1) ^ 2 + (mCard * S) * (L + 1) ^ 2) +
            (mCard * (L + 1) ^ 2 + S * (L + 1) ^ 2 + k * (L + 1) ^ 2 + (L + 1) ^ 2) +
            (mCard * (L + 1) ^ 2 + S * (L + 1) ^ 2 + (k * S) * (L + 1) ^ 2) +
            (mCard * (L + 1) ^ 2 + (k * S) * (L + 1) ^ 2)
            ≤ (cPrev + 4 * mCard + 4 * S + 4 * mCard * S + 4 * k * S + 4 * k + 8) * (L + 1) ^ 2 := by
          have hcoef :
              cPrev + (mCard + S + mCard * S) + (mCard + S + k + 1) + (mCard + S + k * S) + (mCard + k * S)
              ≤ cPrev + 4 * mCard + 4 * S + 4 * mCard * S + 4 * k * S + 4 * k + 8 := by
            have : 4 * mCard * S = 4 * (mCard * S) := by ring
            have : 4 * k * S = 4 * (k * S) := by ring
            omega
          calc _ = (cPrev + (mCard + S + mCard * S) + (mCard + S + k + 1) + (mCard + S + k * S) + (mCard + k * S)) * (L + 1) ^ 2 := by ring
            _ ≤ _ := Nat.mul_le_mul_right _ hcoef
        change cP.size + (L * mCard + (L + 1) * S + L * mCard * S) +
          (L * mCard + (L + 1) * S + L * k + L) + (L * mCard + (L + 1) * S + (L + 1) * S * L * k) +
          (L * mCard + (L + 1) * (S * k)) ≤ _
        omega
      · -- Exact functional verification of all 4 layers!
        intro inV outV
        rcases hcPe x w with ⟨hPin, hPst⟩
        let Ca := MultiACC.comp cP La
        let Cb := MultiACC.comp Ca Lb
        let Cc := MultiACC.comp Cb Lc
        have hA_wp : ∀ u : Fin Wp, Ca.eval x inV ⟨u.1, by dsimp [Wa]; omega⟩ = cP.eval x inV u := fun u => by
          simp [Ca, MultiACC.eval, La, u.2, ACCGate.eval]
        have hA_pair : ∀ (t : Fin L) (a : Fin mCard) (sp : Fin S),
            Ca.eval x inV (pA t a sp) = true ↔
              w t = eM.symm a ∧ prev.stateEquiv (prev.runPrefix w t.1 (by omega)) = sp := by
          intro t a sp
          have hm0 : mCard ≠ 0 := Nat.ne_of_gt (Nat.lt_of_le_of_lt (Nat.zero_le a.1) a.2)
          have hnot : ¬ (Wp + ((t.1 * mCard + a.1) * S + sp.1) < Wp) := by omega
          have hsub : Wp + ((t.1 * mCard + a.1) * S + sp.1) - Wp = (t.1 * mCard + a.1) * S + sp.1 := by omega
          have hd1 : ((t.1 * mCard + a.1) * S + sp.1) / S = t.1 * mCard + a.1 :=
            nat_mul_right_add_div hsp_pos sp.2
          have hm1 : ((t.1 * mCard + a.1) * S + sp.1) % S = sp.1 := nat_mul_right_add_mod sp.2
          have hd2 : (t.1 * mCard + a.1) / mCard = t.1 :=
            nat_mul_right_add_div (Nat.pos_of_ne_zero hm0) a.2
          have hm2 : (t.1 * mCard + a.1) % mCard = a.1 := nat_mul_right_add_mod a.2
          have hPin_ta := hPin ⟨t.1 * mCard + a.1, nat_mul_add_lt_mul t.2 a.2⟩
          have hPst_ts := hPst ⟨t.1, Nat.lt_succ_of_lt t.2⟩ sp
          simp only [Ca, MultiACC.eval, pA, La, hnot, hm0, ↓reduceDIte, hsub, hd1, hm1, hd2, hm2,
            ACCGate.eval, List.all_cons, List.all_nil, Bool.and_true, Bool.and_eq_true, wIn, wPr]
          rw [hPin_ta, hPst_ts]
          simp only [hm0, ↓reduceDIte, hd2, hm2, Fin.eta, decide_eq_true_eq]
          constructor
          · rintro ⟨h1, h2⟩
            exact ⟨eM.injective (by rw [Equiv.apply_symm_apply]; exact Fin.ext h1), h2⟩
          · rintro ⟨h1, h2⟩
            exact ⟨by rw [h1, Equiv.apply_symm_apply], h2⟩
        have hB_wp : ∀ u : Fin Wp, Cb.eval x inV ⟨u.1, by dsimp [Wb]; omega⟩ = cP.eval x inV u := fun u => by
          simp [Cb, MultiACC.eval, Lb, u.2, ACCGate.eval, hA_wp]
        have hB_rst : ∀ (t : Fin L) (r : Fin k),
            Cb.eval x inV (pB_rst t r) = true ↔
              step (w t) (prev.runPrefix w t.1 (by omega)) = some r := by
          intro t r
          have hnot : ¬ (Wp + (t.1 * k + r.1) < Wp) := by omega
          have hlt2 : Wp + (t.1 * k + r.1) < Wp + L * k := by
            have := nat_mul_add_lt_mul t.2 r.2; omega
          have hsub : Wp + (t.1 * k + r.1) - Wp = t.1 * k + r.1 := by omega
          have hdiv : (t.1 * k + r.1) / k = t.1 := nat_mul_right_add_div hk r.2
          have hmod : (t.1 * k + r.1) % k = r.1 := nat_mul_right_add_mod r.2
          simp only [Cb, MultiACC.eval, pB_rst, Lb, hnot, hlt2, ↓reduceDIte, hsub, hdiv, hmod, Fin.eta,
            ACCGate.eval, List.any_eq_true, List.mem_flatMap, List.mem_finRange, true_and,
            List.mem_map, List.mem_filter, decide_eq_true_eq]
          constructor
          · rintro ⟨_, ⟨a, sp, hst, rfl⟩, hpair⟩
            rcases (hA_pair t a sp).mp hpair with ⟨hw, hsp⟩
            rw [← hsp, Equiv.symm_apply_apply] at hst
            simpa [hw] using hst
          · intro hst
            let a := eM (w t)
            let sp := prev.stateEquiv (prev.runPrefix w t.1 (by omega))
            refine ⟨pA t a sp, ⟨a, sp, ?_, rfl⟩, (hA_pair t a sp).mpr ⟨(Equiv.symm_apply_apply _ _).symm, rfl⟩⟩
            simpa [a, sp] using hst
        have hB_id : ∀ (t : Fin L),
            Cb.eval x inV (pB_id t) = true ↔
              step (w t) (prev.runPrefix w t.1 (by omega)) = none := by
          intro t
          have h1 : ¬ (Wp + L * k + t.1 < Wp) := by omega
          have h2 : ¬ (Wp + L * k + t.1 < Wp + L * k) := by omega
          have hsub : Wp + L * k + t.1 - (Wp + L * k) = t.1 := by omega
          simp only [Cb, MultiACC.eval, pB_id, Lb, h1, h2, ↓reduceDIte, hsub, Fin.eta, ACCGate.eval,
            List.any_eq_true, List.mem_flatMap, List.mem_finRange, true_and, List.mem_map,
            List.mem_filter, decide_eq_true_eq]
          constructor
          · rintro ⟨_, ⟨a, sp, hst, rfl⟩, hpair⟩
            rcases (hA_pair t a sp).mp hpair with ⟨hw, hsp⟩
            rw [← hsp, Equiv.symm_apply_apply] at hst
            simpa [hw] using hst
          · intro hst
            let a := eM (w t)
            let sp := prev.stateEquiv (prev.runPrefix w t.1 (by omega))
            refine ⟨pA t a sp, ⟨a, sp, ?_, rfl⟩, (hA_pair t a sp).mpr ⟨(Equiv.symm_apply_apply _ _).symm, rfl⟩⟩
            simpa [a, sp] using hst
        -- Characterize the `resetId` component of `(prev.snoc _).runPrefix w u`:
        have hreset_char : ∀ (u : ℕ) (hu : u ≤ L) (r : Fin k),
            ((KRCascadeChain.snoc prev (.resetId k hk init step)).runPrefix w u hu).2 = r ↔
              (r = init ∧ ∀ j : Fin L, j.1 < u → step (w j) (prev.runPrefix w j.1 (by omega)) = none) ∨
              (∃ t : Fin L, t.1 < u ∧ step (w t) (prev.runPrefix w t.1 (by omega)) = some r ∧
                ∀ j : Fin L, t.1 < j.1 → j.1 < u → step (w j) (prev.runPrefix w j.1 (by omega)) = none) := by
          intro u
          induction u with
          | zero =>
            intro _ r
            simp only [KRCascadeChain.runPrefix, KRCascadeChain.init, KRStage.initState,
              Nat.not_lt_zero, IsEmpty.forall_iff, implies_true, and_true, false_and, exists_false, or_false]
            exact eq_comm
          | succ u ihu =>
            intro hu r
            have hprev_eq : ((KRCascadeChain.snoc prev (.resetId k hk init step)).runPrefix w u (by omega)).1 =
                prev.runPrefix w u (by omega) := by
              clear ihu
              induction u with
              | zero => rfl
              | succ u' ihu' => simp [KRCascadeChain.runPrefix, KRCascadeChain.step, ihu' (by omega)]
            simp only [KRCascadeChain.runPrefix, KRCascadeChain.step, KRStage.nextState, hprev_eq]
            cases hstep_u : step (w ⟨u, by omega⟩) (prev.runPrefix w u (by omega)) with
            | some r₀ =>
              constructor
              · intro hr; subst hr
                exact Or.inr ⟨⟨u, by omega⟩, Nat.lt_succ_self u, hstep_u, fun j hj1 hj2 => by dsimp at hj1; omega⟩
              · rintro (⟨_, hall⟩ | ⟨t, htu, hst, hall⟩)
                · have hnone := hall ⟨u, by omega⟩ (Nat.lt_succ_self u)
                  rw [hstep_u] at hnone; exact absurd hnone (by simp)
                · by_cases htu_eq : t.1 = u
                  · have htEq : t = ⟨u, by omega⟩ := Fin.ext htu_eq
                    rw [htEq, hstep_u] at hst; exact Option.some.inj hst
                  · have hnone := hall ⟨u, by omega⟩ (by dsimp; omega) (Nat.lt_succ_self u)
                    rw [hstep_u] at hnone; exact absurd hnone (by simp)
            | none =>
              rw [ihu (by omega) r]
              constructor
              · rintro (⟨rfl, hall⟩ | ⟨t, htu, hst, hall⟩)
                · left
                  refine ⟨rfl, fun j hj => ?_⟩
                  by_cases hju : j.1 = u
                  · have : j = ⟨u, by omega⟩ := Fin.ext hju; rw [this]; exact hstep_u
                  · exact hall j (by omega)
                · right
                  refine ⟨t, Nat.lt_succ_of_lt htu, hst, fun j hj1 hj2 => ?_⟩
                  by_cases hju : j.1 = u
                  · have : j = ⟨u, by omega⟩ := Fin.ext hju; rw [this]; exact hstep_u
                  · exact hall j hj1 (by omega)
              · rintro (⟨rfl, hall⟩ | ⟨t, htu, hst, hall⟩)
                · exact Or.inl ⟨rfl, fun j hj => hall j (Nat.lt_succ_of_lt hj)⟩
                · by_cases htu_eq : t.1 = u
                  · have htEq : t = ⟨u, by omega⟩ := Fin.ext htu_eq
                    rw [htEq, hstep_u] at hst; exact absurd hst (by simp)
                  · exact Or.inr ⟨t, by omega, hst, fun j hj1 hj2 => hall j hj1 (Nat.lt_succ_of_lt hj2)⟩
        have hC_in : ∀ u : Fin (L * mCard), Cc.eval x inV ⟨u.1, by dsimp [Wc, Wc_in]; omega⟩ = inV u := fun u => by
          have hlt : u.1 < Wc_in := u.2
          simp only [Cc, MultiACC.eval, Lc, hlt, ↓reduceDIte, ACCGate.eval]
          rw [hB_wp ⟨u.1, by dsimp [Wp]; omega⟩, hPin u]
        have hC_all : ∀ (uPos : Fin (L + 1)) (sp : Fin S),
            Cc.eval x inV (pC_all uPos sp) = true ↔
              prev.stateEquiv (prev.runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)) = sp ∧
              ∀ j : Fin L, j.1 < uPos.1 → step (w j) (prev.runPrefix w j.1 (by omega)) = none := by
          intro uPos sp
          have h1 : ¬ (Wc_in + (uPos.1 * S + sp.1) < Wc_in) := by omega
          have h2 : Wc_in + (uPos.1 * S + sp.1) < Wc_in + Wc_all := by
            have := nat_mul_add_lt_mul uPos.2 sp.2; dsimp [Wc_all]; omega
          have hsub : Wc_in + (uPos.1 * S + sp.1) - Wc_in = uPos.1 * S + sp.1 := by omega
          have hdiv : (uPos.1 * S + sp.1) / S = uPos.1 := nat_mul_right_add_div hsp_pos sp.2
          have hmod : (uPos.1 * S + sp.1) % S = sp.1 := nat_mul_right_add_mod sp.2
          simp only [Cc, MultiACC.eval, pC_all, Lc, h1, h2, ↓reduceDIte, hsub, hdiv, hmod, Fin.eta,
            ACCGate.eval, List.all_cons, Bool.and_eq_true, List.all_eq_true, List.mem_map,
            List.mem_filter, List.mem_finRange, true_and, decide_eq_true_eq]
          rw [hB_wp (wPr uPos sp), hPst uPos sp, decide_eq_true_eq]
          constructor
          · rintro ⟨h1', h2'⟩; exact ⟨h1', fun j hj => (hB_id j).mp (h2' (pB_id j) ⟨j, hj, rfl⟩)⟩
          · rintro ⟨h1', h2'⟩; exact ⟨h1', fun _ ⟨j, hj, hEq⟩ => hEq ▸ (hB_id j).mpr (h2' j hj)⟩
        have hC_rst : ∀ (uPos : Fin (L + 1)) (sp : Fin S) (t : Fin L) (r : Fin k),
            Cc.eval x inV (pC_rst uPos sp t r) = true ↔
              t.1 < uPos.1 ∧
              prev.stateEquiv (prev.runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)) = sp ∧
              step (w t) (prev.runPrefix w t.1 (by omega)) = some r ∧
              ∀ j : Fin L, t.1 < j.1 → j.1 < uPos.1 → step (w j) (prev.runPrefix w j.1 (by omega)) = none := by
          intro uPos sp t r
          have hL0 : L ≠ 0 := Nat.ne_of_gt (Nat.lt_of_le_of_lt (Nat.zero_le t.1) t.2)
          have h1 : ¬ (Wc_in + Wc_all + (((uPos.1 * S + sp.1) * L + t.1) * k + r.1) < Wc_in) := by omega
          have h2 : ¬ (Wc_in + Wc_all + (((uPos.1 * S + sp.1) * L + t.1) * k + r.1) < Wc_in + Wc_all) := by omega
          have hsub : Wc_in + Wc_all + (((uPos.1 * S + sp.1) * L + t.1) * k + r.1) - (Wc_in + Wc_all) =
              ((uPos.1 * S + sp.1) * L + t.1) * k + r.1 := by omega
          have hm1 : (((uPos.1 * S + sp.1) * L + t.1) * k + r.1) % k = r.1 := nat_mul_right_add_mod r.2
          have hd1 : (((uPos.1 * S + sp.1) * L + t.1) * k + r.1) / k = (uPos.1 * S + sp.1) * L + t.1 :=
            nat_mul_right_add_div hk r.2
          have hm2 : ((uPos.1 * S + sp.1) * L + t.1) % L = t.1 := nat_mul_right_add_mod t.2
          have hd2 : ((uPos.1 * S + sp.1) * L + t.1) / L = uPos.1 * S + sp.1 :=
            nat_mul_right_add_div (Nat.pos_of_ne_zero hL0) t.2
          have hm3 : (uPos.1 * S + sp.1) % S = sp.1 := nat_mul_right_add_mod sp.2
          have hd3 : (uPos.1 * S + sp.1) / S = uPos.1 := nat_mul_right_add_div hsp_pos sp.2
          simp only [Cc, MultiACC.eval, pC_rst, Lc, h1, h2, hL0, ↓reduceDIte, hsub, hm1, hd1, hm2, hd2,
            hm3, hd3, Fin.eta]
          by_cases htu : t.1 < uPos.1
          · simp only [htu, ↓reduceDIte, ACCGate.eval, List.all_cons, Bool.and_eq_true,
              List.all_eq_true, List.mem_map, List.mem_filter, List.mem_finRange, true_and,
              decide_eq_true_eq]
            rw [hB_wp (wPr uPos sp), hPst uPos sp, decide_eq_true_eq, hB_rst t r]
            constructor
            · rintro ⟨h1', h2', h3'⟩
              exact ⟨h1', h2', fun j hj1 hj2 => (hB_id j).mp (h3' (pB_id j) ⟨j, ⟨hj1, hj2⟩, rfl⟩)⟩
            · rintro ⟨h1', h2', h3'⟩
              exact ⟨h1', h2', fun _ ⟨j, ⟨hj1, hj2⟩, hEq⟩ => hEq ▸ (hB_id j).mpr (h3' j hj1 hj2)⟩
          · simp [htu, ACCGate.eval]
        refine ⟨fun u => by
          simp only [outV, circ, MultiACC.eval, Ld, u.2, ↓reduceDIte, ACCGate.eval]
          exact hC_in u, fun uPos s => ?_⟩
        have hnot : ¬ (L * mCard + (uPos.1 * (S * k) + s.1) < L * mCard) := by omega
        have hsub : L * mCard + (uPos.1 * (S * k) + s.1) - L * mCard = uPos.1 * (S * k) + s.1 := by omega
        have hdiv : (uPos.1 * (S * k) + s.1) / (S * k) = uPos.1 :=
          nat_mul_right_add_div (Nat.mul_pos hsp_pos hk) s.2
        have hmod : (uPos.1 * (S * k) + s.1) % (S * k) = s.1 := nat_mul_right_add_mod s.2
        let sp : Fin S := ⟨s.1 / k, nat_div_lt_of_lt_mul_right s.2⟩
        let r : Fin k := ⟨s.1 % k, Nat.mod_lt _ hk⟩
        have hfst_gen : ∀ (u : ℕ) (hu : u ≤ L),
            ((KRCascadeChain.snoc prev (.resetId k hk init step)).runPrefix w u hu).1 =
              prev.runPrefix w u hu := by
          intro u
          induction u with
          | zero => intro _; rfl
          | succ u' ihu' => intro hu; simp [KRCascadeChain.runPrefix, KRCascadeChain.step, ihu' (by omega)]
        have hfst_eq := hfst_gen uPos.1 (Nat.lt_succ_iff.mp uPos.2)
        have hequiv_iff : (KRCascadeChain.snoc prev (.resetId k hk init step)).stateEquiv
            ((KRCascadeChain.snoc prev (.resetId k hk init step)).runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)) = s ↔
            prev.stateEquiv (prev.runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)) = sp ∧
            ((KRCascadeChain.snoc prev (.resetId k hk init step)).runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)).2 = r :=
          (stateEquiv_snoc_resetId_eq_iff prev hk init step
            ((KRCascadeChain.snoc prev (.resetId k hk init step)).runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)) s).trans
            (and_congr (by rw [hfst_eq]) Iff.rfl)
        apply Bool.eq_iff_iff.mpr
        rw [decide_eq_true_eq, hequiv_iff, hreset_char uPos.1 (Nat.lt_succ_iff.mp uPos.2) r]
        change (Ld ⟨L * mCard + (uPos.1 * (S * k) + s.1), _⟩).eval x (Cc.eval x inV) = true ↔ _
        dsimp only [Ld]
        rw [dite_eq_right_of_eq_false (eq_false hnot)]
        simp only [hsub, hdiv, hmod, Fin.eta]
        by_cases hri : r = init
        · have hri' : (⟨s.1 % k, Nat.mod_lt _ hk⟩ : Fin k) = init := hri
          simp only [hri', hri, ↓reduceIte, ACCGate.eval, List.any_cons, Bool.or_eq_true, List.any_eq_true,
            List.mem_map, List.mem_finRange, true_and]
          constructor
          · rintro (hA | ⟨_, ⟨t, rfl⟩, hR⟩)
            · rcases (hC_all uPos sp).mp hA with ⟨hsp, hall⟩
              exact ⟨hsp, Or.inl hall⟩
            · rcases (hC_rst uPos sp t init).mp hR with ⟨htu, hsp, hst, hall⟩
              exact ⟨hsp, Or.inr ⟨t, htu, hst, hall⟩⟩
          · rintro ⟨hsp, hall | ⟨t, htu, hst, hall⟩⟩
            · exact Or.inl ((hC_all uPos sp).mpr ⟨hsp, hall⟩)
            · exact Or.inr ⟨pC_rst uPos sp t init, ⟨t, rfl⟩, (hC_rst uPos sp t init).mpr ⟨htu, hsp, hst, hall⟩⟩
        · have hri' : ¬ ((⟨s.1 % k, Nat.mod_lt _ hk⟩ : Fin k) = init) := hri
          simp only [hri', hri, ↓reduceIte, ACCGate.eval, List.any_eq_true, List.mem_map, List.mem_finRange,
            true_and, false_and, false_or]
          constructor
          · rintro ⟨_, ⟨t, rfl⟩, hR⟩
            rcases (hC_rst uPos sp t r).mp hR with ⟨htu, hsp, hst, hall⟩
            exact ⟨hsp, t, htu, hst, hall⟩
          · rintro ⟨hsp, t, htu, hst, hall⟩
            exact ⟨pC_rst uPos sp t r, ⟨t, rfl⟩, (hC_rst uPos sp t r).mpr ⟨htu, hsp, hst, hall⟩⟩
    | cyclic p hp hdvd step =>
      -- 4 layers on top of `prev`:
      --   Step A (1 `andW` layer): passthrough `Wp` + `(t, a, sp)` pairs (`L * mCard * S`) + 1 `const true` wire!
      --   Step B (1 `orW` layer): passthrough `Wp` + `stepEq(t, d)` (`L * p`) + passthrough `const true`!
      --   Step C (1 `modQ` layer!): passthrough `Wp` + `sumEq(u, v)` (`(L + 1) * p`), each a SINGLE `MOD_q` gate!
      --   Step D (1 `andW` layer): passthrough `L * mCard` + combine `prevPrefix(u) = sp ∧ sumEq(u) = v`!
      let S := prev.stateCard
      let mult := q / p
      have hmult_eq : mult * p = q := Nat.div_mul_cancel hdvd
      have hmult_pos : 0 < mult := Nat.pos_of_ne_zero (fun h0 => by rw [h0, Nat.zero_mul] at hmult_eq; omega)
      refine ⟨cPrev + 4 * mCard + 4 * S + 4 * mCard * S + 4 * p * S + 4 * p + 8, fun L => ?_⟩
      rcases hPrev L with ⟨cP, hcPd, hcPs, hcPe⟩
      let Wp := L * mCard + (L + 1) * S
      let wIn : Fin L → Fin mCard → Fin Wp := fun t a =>
        ⟨t.1 * mCard + a.1, by dsimp [Wp]; nlinarith [t.2, a.2]⟩
      let wPr : Fin (L + 1) → Fin S → Fin Wp := fun u sp =>
        ⟨L * mCard + (u.1 * S + sp.1), by dsimp [Wp]; nlinarith [u.2, sp.2]⟩
      -- Step A (Layer +1): `Wp` + `L * mCard * S` + 1 (`const true`)
      let Wa := Wp + L * mCard * S + 1
      let La : Fin Wa → ACCGate n q Wp := fun u =>
        if h1 : u.1 < Wp then .wire ⟨u.1, h1⟩
        else if h2 : u.1 < Wp + L * mCard * S then
          let idx := u.1 - Wp
          let ta := idx / S
          let sp : Fin S := ⟨idx % S, Nat.mod_lt _ hsp_pos⟩
          if hm0 : mCard = 0 then .const false
          else
            let t : Fin L := ⟨ta / mCard, nat_div_lt_of_lt_mul_right
              (nat_div_lt_of_lt_mul_right (by omega))⟩
            let a : Fin mCard := ⟨ta % mCard, Nat.mod_lt _ (Nat.pos_of_ne_zero hm0)⟩
            .andW [wIn t a, wPr ⟨t.1, Nat.lt_succ_of_lt t.2⟩ sp]
        else .const true
      let pA : Fin L → Fin mCard → Fin S → Fin Wa := fun t a sp =>
        ⟨Wp + ((t.1 * mCard + a.1) * S + sp.1), by
          have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul t.2 a.2) sp.2
          dsimp [Wa]; omega⟩
      let pA_one : Fin Wa := ⟨Wp + L * mCard * S, by dsimp [Wa]; omega⟩
      -- Step B (Layer +2): `Wp` + `stepEq(t, d)` (`L * p`) + `const true` (1)
      let Wb := Wp + L * p + 1
      let Lb : Fin Wb → ACCGate n q Wa := fun u =>
        if h1 : u.1 < Wp then .wire ⟨u.1, by dsimp [Wa]; omega⟩
        else if h2 : u.1 < Wp + L * p then
          let idx := u.1 - Wp
          let t : Fin L := ⟨idx / p, nat_div_lt_of_lt_mul_right (by omega)⟩
          let d : Fin p := ⟨idx % p, Nat.mod_lt _ (by omega)⟩
          .orW ((List.finRange mCard).flatMap (fun a =>
            ((List.finRange S).filter (fun sp =>
              decide (step (eM.symm a) (prev.stateEquiv.symm sp) = d))).map (pA t a)))
        else .wire pA_one
      let pB_step : Fin L → Fin p → Fin Wb := fun t d =>
        ⟨Wp + (t.1 * p + d.1), by dsimp [Wb]; nlinarith [t.2, d.2]⟩
      let pB_one : Fin Wb := ⟨Wp + L * p, by dsimp [Wb]; omega⟩
      -- Step C (Layer +3): `Wp` + `sumEq(u, v)` (`(L + 1) * p`), each a SINGLE `modQ` gate!
      let Wc := Wp + (L + 1) * p
      let Lc : Fin Wc → ACCGate n q Wb := fun u =>
        if h1 : u.1 < Wp then .wire ⟨u.1, by dsimp [Wb]; omega⟩
        else
          let idx := u.1 - Wp
          let uPos : Fin (L + 1) := ⟨idx / p, nat_div_lt_of_lt_mul_right (by dsimp [Wc] at u; omega)⟩
          let v : Fin p := ⟨idx % p, Nat.mod_lt _ (by omega)⟩
          let stepWires : List (Fin Wb) :=
            ((List.finRange L).filter (fun t => decide (t.1 < uPos.1))).flatMap (fun t =>
              (List.finRange p).flatMap (fun d => List.replicate (mult * d.1) (pB_step t d)))
          let offsetWires : List (Fin Wb) := List.replicate (mult * ((p - v.1) % p)) pB_one
          .modQ hq (offsetWires ++ stepWires)
      let pC_sum : Fin (L + 1) → Fin p → Fin Wc := fun uPos v =>
        ⟨Wp + (uPos.1 * p + v.1), by dsimp [Wc]; nlinarith [uPos.2, v.2]⟩
      -- Step D (Layer +4): `L * mCard` + combine `(sp, v)` (`(L + 1) * (S * p)`)
      let Wd := L * mCard + (L + 1) * (S * p)
      let Ld : Fin Wd → ACCGate n q Wc := fun u =>
        if h1 : u.1 < L * mCard then .wire ⟨u.1, by dsimp [Wc, Wp]; omega⟩
        else
          let idx := u.1 - L * mCard
          let uPos : Fin (L + 1) := ⟨idx / (S * p), nat_div_lt_of_lt_mul_right (by dsimp [Wd] at u; omega)⟩
          let stIdx := idx % (S * p)
          let sp : Fin S := ⟨stIdx / p, nat_div_lt_of_lt_mul_right (Nat.mod_lt idx (Nat.mul_pos hsp_pos (by omega)))⟩
          let v : Fin p := ⟨stIdx % p, Nat.mod_lt _ (by omega)⟩
          .andW [⟨(wPr uPos sp).1, by dsimp [Wc]; omega⟩, pC_sum uPos v]
      let circ : MultiACC n q (L * mCard) Wd := .comp (.comp (.comp (.comp cP La) Lb) Lc) Ld
      refine ⟨circ, by simp [circ, MultiACC.depth, KRCascadeChain.len]; omega, ?_, fun x w => ?_⟩
      · simp only [circ, MultiACC.size, KRCascadeChain.stateCard, Wa, Wb, Wc, Wd, Wp]
        have hsq : (L + 1) ^ 2 = L * L + 2 * L + 1 := by ring
        have hL0 : 1 ≤ (L + 1) ^ 2 := by omega
        have hL1 : L ≤ (L + 1) ^ 2 := by omega
        have hL2 : L + 1 ≤ (L + 1) ^ 2 := by omega
        have hb1 : L * mCard ≤ mCard * (L + 1) ^ 2 := by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL1
        have hb2 : (L + 1) * S ≤ S * (L + 1) ^ 2 := by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL2
        have hb3 : L * mCard * S ≤ (mCard * S) * (L + 1) ^ 2 := by
          calc L * mCard * S = (mCard * S) * L := by ring
            _ ≤ (mCard * S) * (L + 1) ^ 2 := Nat.mul_le_mul_left _ hL1
        have hb4 : L * p ≤ p * (L + 1) ^ 2 := by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL1
        have hb5 : (L + 1) * p ≤ p * (L + 1) ^ 2 := by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hL2
        have hb6 : (L + 1) * (S * p) ≤ (p * S) * (L + 1) ^ 2 := by
          calc (L + 1) * (S * p) = (p * S) * (L + 1) := by ring
            _ ≤ (p * S) * (L + 1) ^ 2 := Nat.mul_le_mul_left _ hL2
        have hsum :
            cPrev * (L + 1) ^ 2 +
            (mCard * (L + 1) ^ 2 + S * (L + 1) ^ 2 + (mCard * S) * (L + 1) ^ 2 + (L + 1) ^ 2) +
            (mCard * (L + 1) ^ 2 + S * (L + 1) ^ 2 + p * (L + 1) ^ 2 + (L + 1) ^ 2) +
            (mCard * (L + 1) ^ 2 + S * (L + 1) ^ 2 + p * (L + 1) ^ 2) +
            (mCard * (L + 1) ^ 2 + (p * S) * (L + 1) ^ 2)
            ≤ (cPrev + 4 * mCard + 4 * S + 4 * mCard * S + 4 * p * S + 4 * p + 8) * (L + 1) ^ 2 := by
          have hcoef :
              cPrev + (mCard + S + mCard * S + 1) + (mCard + S + p + 1) + (mCard + S + p) + (mCard + p * S)
              ≤ cPrev + 4 * mCard + 4 * S + 4 * mCard * S + 4 * p * S + 4 * p + 8 := by
            have : 4 * mCard * S = 4 * (mCard * S) := by ring
            have : 4 * p * S = 4 * (p * S) := by ring
            omega
          calc _ = (cPrev + (mCard + S + mCard * S + 1) + (mCard + S + p + 1) + (mCard + S + p) + (mCard + p * S)) * (L + 1) ^ 2 := by ring
            _ ≤ _ := Nat.mul_le_mul_right _ hcoef
        change cP.size + (L * mCard + (L + 1) * S + L * mCard * S + 1) +
          (L * mCard + (L + 1) * S + L * p + 1) + (L * mCard + (L + 1) * S + (L + 1) * p) +
          (L * mCard + (L + 1) * (S * p)) ≤ _
        omega
      · intro inV outV
        rcases hcPe x w with ⟨hPin, hPst⟩
        let Ca := MultiACC.comp cP La
        let Cb := MultiACC.comp Ca Lb
        let Cc := MultiACC.comp Cb Lc
        have hA_wp : ∀ u : Fin Wp, Ca.eval x inV ⟨u.1, by dsimp [Wa]; omega⟩ = cP.eval x inV u := fun u => by
          simp [Ca, MultiACC.eval, La, u.2, ACCGate.eval]
        have hA_one : Ca.eval x inV pA_one = true := by
          have h1 : ¬ (Wp + L * mCard * S < Wp) := by omega
          simp [Ca, MultiACC.eval, pA_one, La, h1, ACCGate.eval]
        have hA_pair : ∀ (t : Fin L) (a : Fin mCard) (sp : Fin S),
            Ca.eval x inV (pA t a sp) = true ↔
              w t = eM.symm a ∧ prev.stateEquiv (prev.runPrefix w t.1 (by omega)) = sp := by
          intro t a sp
          have hm0 : mCard ≠ 0 := Nat.ne_of_gt (Nat.lt_of_le_of_lt (Nat.zero_le a.1) a.2)
          have h1 : ¬ (Wp + ((t.1 * mCard + a.1) * S + sp.1) < Wp) := by omega
          have h2 : Wp + ((t.1 * mCard + a.1) * S + sp.1) < Wp + L * mCard * S := by
            have h := nat_mul_add_lt_mul (nat_mul_add_lt_mul t.2 a.2) sp.2; omega
          have hsub : Wp + ((t.1 * mCard + a.1) * S + sp.1) - Wp = (t.1 * mCard + a.1) * S + sp.1 := by omega
          have hd1 : ((t.1 * mCard + a.1) * S + sp.1) / S = t.1 * mCard + a.1 :=
            nat_mul_right_add_div hsp_pos sp.2
          have hm1 : ((t.1 * mCard + a.1) * S + sp.1) % S = sp.1 := nat_mul_right_add_mod sp.2
          have hd2 : (t.1 * mCard + a.1) / mCard = t.1 :=
            nat_mul_right_add_div (Nat.pos_of_ne_zero hm0) a.2
          have hm2 : (t.1 * mCard + a.1) % mCard = a.1 := nat_mul_right_add_mod a.2
          have hPin_ta := hPin ⟨t.1 * mCard + a.1, nat_mul_add_lt_mul t.2 a.2⟩
          have hPst_ts := hPst ⟨t.1, Nat.lt_succ_of_lt t.2⟩ sp
          simp only [Ca, MultiACC.eval, pA, La, h1, h2, hm0, ↓reduceDIte, hsub, hd1, hm1, hd2, hm2,
            ACCGate.eval, List.all_cons, List.all_nil, Bool.and_true, Bool.and_eq_true, wIn, wPr]
          rw [hPin_ta, hPst_ts]
          simp only [hm0, ↓reduceDIte, hd2, hm2, Fin.eta, decide_eq_true_eq]
          constructor
          · rintro ⟨h1', h2'⟩
            exact ⟨eM.injective (by rw [Equiv.apply_symm_apply]; exact Fin.ext h1'), h2'⟩
          · rintro ⟨h1', h2'⟩
            exact ⟨by rw [h1', Equiv.apply_symm_apply], h2'⟩
        have hB_wp : ∀ u : Fin Wp, Cb.eval x inV ⟨u.1, by dsimp [Wb]; omega⟩ = cP.eval x inV u := fun u => by
          simp [Cb, MultiACC.eval, Lb, u.2, ACCGate.eval, hA_wp]
        have hB_one : Cb.eval x inV pB_one = true := by
          have h1 : ¬ (Wp + L * p < Wp) := by omega
          simp [Cb, MultiACC.eval, pB_one, Lb, h1, ACCGate.eval, hA_one]
        have hB_step : ∀ (t : Fin L) (d : Fin p),
            Cb.eval x inV (pB_step t d) = decide (step (w t) (prev.runPrefix w t.1 (by omega)) = d) := by
          intro t d
          have h1 : ¬ (Wp + (t.1 * p + d.1) < Wp) := by omega
          have h2 : Wp + (t.1 * p + d.1) < Wp + L * p := by
            have := nat_mul_add_lt_mul t.2 d.2; omega
          have hsub : Wp + (t.1 * p + d.1) - Wp = t.1 * p + d.1 := by omega
          have hdiv : (t.1 * p + d.1) / p = t.1 := nat_mul_right_add_div (by omega) d.2
          have hmod : (t.1 * p + d.1) % p = d.1 := nat_mul_right_add_mod d.2
          apply Bool.eq_iff_iff.mpr
          simp only [Cb, MultiACC.eval, pB_step, Lb, h1, h2, ↓reduceDIte, hsub, hdiv, hmod, Fin.eta,
            ACCGate.eval, List.any_eq_true, List.mem_flatMap, List.mem_finRange, true_and,
            List.mem_map, List.mem_filter, decide_eq_true_eq]
          constructor
          · rintro ⟨_, ⟨a, sp, hst, rfl⟩, hpair⟩
            rcases (hA_pair t a sp).mp hpair with ⟨hw, hsp⟩
            rw [← hsp, Equiv.symm_apply_apply] at hst
            simpa [hw] using hst
          · intro hst
            let a := eM (w t)
            let sp := prev.stateEquiv (prev.runPrefix w t.1 (by omega))
            refine ⟨pA t a sp, ⟨a, sp, ?_, rfl⟩, (hA_pair t a sp).mpr ⟨(Equiv.symm_apply_apply _ _).symm, rfl⟩⟩
            simpa [a, sp] using hst
        -- Helper: exact modular sum of the `cyclic` component of `(prev.snoc _).runPrefix`
        let delta : Fin L → ℕ := fun t => (step (w t) (prev.runPrefix w t.1 (by omega))).1
        have hcyc_char : ∀ (u : ℕ) (hu : u ≤ L),
            (((KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).runPrefix w u hu).2).1 =
              (((List.finRange L).filter (fun t => decide (t.1 < u))).map delta).sum % p := by
          intro u
          induction u with
          | zero =>
            intro _
            simp [KRCascadeChain.runPrefix, KRCascadeChain.init, KRStage.initState]
          | succ u ihu =>
            intro hu
            have hprev_eq : ((KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).runPrefix w u (by omega)).1 =
                prev.runPrefix w u (by omega) := by
              clear ihu
              induction u with
              | zero => rfl
              | succ u' ihu' => simp [KRCascadeChain.runPrefix, KRCascadeChain.step, ihu' (by omega)]
            simp only [KRCascadeChain.runPrefix, KRCascadeChain.step, KRStage.nextState, hprev_eq,
              ihu (by omega)]
            have hsum_step : (((List.finRange L).filter (fun t => decide (t.1 < u + 1))).map delta).sum =
                (((List.finRange L).filter (fun t => decide (t.1 < u))).map delta).sum + delta ⟨u, by omega⟩ := by
              have hlist_eq : ∀ {α : Type} (l : List α) (g : α → ℕ) (P Q : α → Bool) (a₀ : α),
                  l.Nodup → a₀ ∈ l → Q a₀ = true → P a₀ = false →
                  (∀ x ∈ l, x ≠ a₀ → Q x = P x) →
                  ((l.filter Q).map g).sum = ((l.filter P).map g).sum + g a₀ := by
                intro α l g P Q a₀ hnd hmem hQ0 hP0 hrest
                induction l with
                | nil => exact (List.not_mem_nil hmem).elim
                | cons z zs ihl =>
                  rw [List.nodup_cons] at hnd
                  rcases List.mem_cons.mp hmem with rfl | hmem'
                  · have hflt : zs.filter Q = zs.filter P := by
                      apply List.filter_congr
                      intro y hy
                      exact hrest y (List.mem_cons_of_mem _ hy) (fun h => hnd.1 (h ▸ hy))
                    simp [hQ0, hP0, hflt, Nat.add_comm]
                  · have hne : z ≠ a₀ := fun h => hnd.1 (h ▸ hmem')
                    have hQP : Q z = P z := hrest z (List.mem_cons_self ..) hne
                    have ih' := ihl hnd.2 hmem' (fun y hy => hrest y (List.mem_cons_of_mem _ hy))
                    simp only [List.filter_cons, hQP]
                    cases P z <;> simp [ih', Nat.add_assoc]
              exact hlist_eq (α := Fin L) (List.finRange L) delta
                (fun t => decide (t.1 < u)) (fun t => decide (t.1 < u + 1)) ⟨u, by omega⟩
                (List.nodup_finRange L) (List.mem_finRange _) (by simp) (by simp)
                (fun t _ hne => by
                  have hne' : t.1 ≠ u := fun h => hne (Fin.ext h)
                  apply Bool.eq_iff_iff.mpr; simp only [decide_eq_true_eq]; omega)
            rw [hsum_step, Nat.mod_add_mod]
        -- Helper: `countP` over `flatMap` equals sum of `countP`
        have hcountP_flatMap : ∀ {α β : Type} (l : List α) (f : α → List β) (pred : β → Bool),
            (l.flatMap f).countP pred = (l.map (fun a => (f a).countP pred)).sum := by
          intro α β l f pred
          induction l with
          | nil => rfl
          | cons a rest ih => simp [List.flatMap_cons, List.countP_append, ih]
        have hC_wp : ∀ u : Fin Wp, Cc.eval x inV ⟨u.1, by dsimp [Wc]; omega⟩ = cP.eval x inV u := fun u => by
          simp [Cc, MultiACC.eval, Lc, u.2, ACCGate.eval, hB_wp]
        have hC_sum : ∀ (uPos : Fin (L + 1)) (v : Fin p),
            Cc.eval x inV (pC_sum uPos v) = true ↔
              (((KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).runPrefix w uPos.1
                (Nat.lt_succ_iff.mp uPos.2)).2) = v := by
          intro uPos v
          have h1 : ¬ (Wp + (uPos.1 * p + v.1) < Wp) := by omega
          have hsub : Wp + (uPos.1 * p + v.1) - Wp = uPos.1 * p + v.1 := by omega
          have hdiv : (uPos.1 * p + v.1) / p = uPos.1 := nat_mul_right_add_div (by omega) v.2
          have hmod : (uPos.1 * p + v.1) % p = v.1 := nat_mul_right_add_mod v.2
          simp only [Cc, MultiACC.eval, pC_sum, Lc, h1, ↓reduceDIte, hsub, hdiv, hmod,
            ACCGate.eval, decide_eq_true_eq, List.countP_append, List.countP_replicate, hB_one,
            ↓reduceIte]
          -- Each inner `List.finRange p` sum contributes `mult * delta t`!
          have hinner : ∀ t : Fin L,
              ((List.finRange p).map (fun d => (List.replicate (mult * d.1) (pB_step t d)).countP (Cb.eval x inV))).sum =
                mult * delta t := by
            intro t
            have hterm : ∀ d : Fin p,
                (List.replicate (mult * d.1) (pB_step t d)).countP (Cb.eval x inV) =
                  if d = step (w t) (prev.runPrefix w t.1 (by omega)) then mult * d.1 else 0 := by
              intro d
              rw [List.countP_replicate, hB_step t d]
              by_cases h : step (w t) (prev.runPrefix w t.1 (by omega)) = d
              · simp [h]
              · simp [h, Ne.symm h]
            have hmap : (List.finRange p).map (fun d => (List.replicate (mult * d.1) (pB_step t d)).countP (Cb.eval x inV)) =
                (List.finRange p).map (fun d => if d = step (w t) (prev.runPrefix w t.1 (by omega)) then mult * d.1 else 0) :=
              List.map_congr_left (fun d _ => hterm d)
            rw [hmap]
            have hsum_fin : ∀ {α : Type} [DecidableEq α] (l : List α) (g : α → ℕ) (target : α),
                l.Nodup → target ∈ l →
                (l.map (fun d => if d = target then g d else 0)).sum = g target := by
              intro α _ l g target hnd hmem
              induction l with
              | nil => exact (List.not_mem_nil hmem).elim
              | cons z zs ihl =>
                rw [List.nodup_cons] at hnd
                rcases List.mem_cons.mp hmem with rfl | hmem'
                · have hzero : (zs.map (fun d => if d = target then g d else 0)).sum = 0 := by
                    have hEq : zs.map (fun d => if d = target then g d else 0) = zs.map (fun _ => 0) :=
                      List.map_congr_left (fun y hy => by
                        have hne : y ≠ target := fun h => hnd.1 (h ▸ hy)
                        simp [hne])
                    rw [hEq]; clear hEq hnd; induction zs with | nil => rfl | cons _ _ _ => simp
                  simp [hzero]
                · have hne : z ≠ target := fun h => hnd.1 (h ▸ hmem')
                  simp [hne, ihl hnd.2 hmem']
            exact hsum_fin (α := Fin p) (List.finRange p) (fun d => mult * d.1) _
              (List.nodup_finRange p) (List.mem_finRange _)
          have houter : (((List.finRange L).filter (fun t => decide (t.1 < uPos.1))).flatMap (fun t =>
              (List.finRange p).flatMap (fun d => List.replicate (mult * d.1) (pB_step t d)))).countP (Cb.eval x inV) =
              mult * (((List.finRange L).filter (fun t => decide (t.1 < uPos.1))).map delta).sum := by
            rw [hcountP_flatMap]
            have hcongr : ((List.finRange L).filter (fun t => decide (t.1 < uPos.1))).map
                (fun t => ((List.finRange p).flatMap (fun d => List.replicate (mult * d.1) (pB_step t d))).countP (Cb.eval x inV)) =
                ((List.finRange L).filter (fun t => decide (t.1 < uPos.1))).map (fun t => mult * delta t) :=
              List.map_congr_left (fun t _ => by rw [hcountP_flatMap]; exact hinner t)
            rw [hcongr]
            generalize ((List.finRange L).filter (fun t => decide (t.1 < uPos.1))) = ts
            induction ts with
            | nil => simp
            | cons t rest iht => simp [iht, Nat.mul_add]
          rw [houter, ← Nat.mul_add]
          conv_lhs => rw [← hmult_eq, Nat.mul_mod_mul_left, Nat.mul_eq_zero]
          have hmn0 : mult ≠ 0 := Nat.ne_of_gt hmult_pos
          have hfin_eq : ((KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).runPrefix w uPos.1
              (Nat.lt_succ_iff.mp uPos.2)).2 = v ↔
              (((KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).runPrefix w uPos.1
                (Nat.lt_succ_iff.mp uPos.2)).2).1 = v.1 := Fin.ext_iff
          rw [hfin_eq, hcyc_char uPos.1 (Nat.lt_succ_iff.mp uPos.2)]
          simp only [hmn0, false_or]
          let Sval := (((List.finRange L).filter (fun t => decide (t.1 < uPos.1))).map delta).sum
          change ((p - v.1) % p + Sval) % p = 0 ↔ Sval % p = v.1
          rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
          have hvlt : v.1 < p := v.2
          have hSlt : Sval % p < p := Nat.mod_lt Sval (by omega)
          constructor
          · intro h0
            have h1 : (p - v.1 + Sval % p) % p = 0 := by rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]; exact h0
            rcases Nat.dvd_of_mod_eq_zero h1 with ⟨k, hk⟩
            cases k with
            | zero => simp at hk; omega
            | succ k' =>
              cases k' with
              | zero => simp at hk; omega
              | succ k'' =>
                have : 2 * p ≤ p * (k'' + 1 + 1) := by
                  calc 2 * p = p * 2 := Nat.mul_comm 2 p
                    _ ≤ p * (k'' + 1 + 1) := Nat.mul_le_mul_left p (by omega)
                omega
          · intro hEq
            have hveq : Sval % p = v.1 % p := hEq.trans (Nat.mod_eq_of_lt hvlt).symm
            rw [Nat.add_mod, hveq, ← Nat.add_mod, show p - v.1 + v.1 = p by omega, Nat.mod_self]
        refine ⟨fun u => by
          change (Ld ⟨u.1, by dsimp [Wd]; omega⟩).eval x (Cc.eval x inV) = inV u
          dsimp only [Ld]
          rw [dite_eq_left_of_eq_true (eq_true u.2)]
          exact (hC_wp ⟨u.1, by dsimp [Wp]; omega⟩).trans (hPin u), fun uPos s => ?_⟩
        have hnot : ¬ (L * mCard + (uPos.1 * (S * p) + s.1) < L * mCard) := by omega
        have hsub : L * mCard + (uPos.1 * (S * p) + s.1) - L * mCard = uPos.1 * (S * p) + s.1 := by omega
        have hsp_p : 0 < S * p := Nat.mul_pos hsp_pos (by omega)
        have hdiv : (uPos.1 * (S * p) + s.1) / (S * p) = uPos.1 := nat_mul_right_add_div hsp_p s.2
        have hmod : (uPos.1 * (S * p) + s.1) % (S * p) = s.1 := nat_mul_right_add_mod s.2
        let sp : Fin S := ⟨s.1 / p, nat_div_lt_of_lt_mul_right s.2⟩
        let v : Fin p := ⟨s.1 % p, Nat.mod_lt _ (by omega)⟩
        have hfst_gen : ∀ (u : ℕ) (hu : u ≤ L),
            ((KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).runPrefix w u hu).1 =
              prev.runPrefix w u hu := by
          intro u
          induction u with
          | zero => intro _; rfl
          | succ u' ihu' => intro hu; simp [KRCascadeChain.runPrefix, KRCascadeChain.step, ihu' (by omega)]
        have hfst_eq := hfst_gen uPos.1 (Nat.lt_succ_iff.mp uPos.2)
        have hequiv_iff : (KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).stateEquiv
            ((KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)) = s ↔
            prev.stateEquiv (prev.runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)) = sp ∧
            ((KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)).2 = v :=
          (stateEquiv_snoc_cyclic_eq_iff prev hp hdvd step
            ((KRCascadeChain.snoc prev (.cyclic p hp hdvd step)).runPrefix w uPos.1 (Nat.lt_succ_iff.mp uPos.2)) s).trans
            (and_congr (by rw [hfst_eq]) Iff.rfl)
        apply Bool.eq_iff_iff.mpr
        rw [decide_eq_true_eq, hequiv_iff]
        change (Ld ⟨L * mCard + (uPos.1 * (S * p) + s.1), _⟩).eval x (Cc.eval x inV) = true ↔ _
        dsimp only [Ld]
        rw [dite_eq_right_of_eq_false (eq_false hnot)]
        simp only [hsub, hdiv, hmod, Fin.eta, ACCGate.eval, List.all_cons, List.all_nil,
          Bool.and_true, Bool.and_eq_true]
        rw [hC_wp (wPr uPos sp), hPst uPos sp, decide_eq_true_eq, hC_sum uPos v]

/-- **Full Monoid Word-Problem Simulation in `ACC^0[q]` (`barrington_therien_cascade_sim`):**
Given ANY finite monoid `M` (`eM : M ≃ Fin mCard`), modulus `q ≥ 2`, and `KRCascade M q`,
there exists a universal constant depth `d = 4 * K + 2` and quadratic size `O((L + 1)^2)` `ACC^0[q]`
circuit computing the 1-hot encoding of `(List.ofFn w).prod` from the 1-hot encoding of `w : Fin L → M`. -/
theorem barrington_therien_cascade_sim {n q mCard : ℕ} (hq : 2 ≤ q)
    {M : Type} [Monoid M] [DecidableEq M] (eM : M ≃ Fin mCard) (casc : KRCascade M q) :
    ∃ cSize : ℕ, ∀ (L : ℕ),
      ∃ circ : MultiACC n q (L * mCard) mCard,
        circ.depth ≤ 4 * casc.chain.len + 2 ∧
        circ.size ≤ cSize * (L + 1) ^ 2 ∧
        ∀ (x : Fin n → Bool) (w : Fin L → M),
          let inV : Fin (L * mCard) → Bool := fun u =>
            if mCard = 0 then false
            else
              let t : Fin L := ⟨u.1 / mCard, nat_div_lt_of_lt_mul_right u.2⟩
              decide ((eM (w t)).1 = u.1 % mCard)
          ∀ mIdx : Fin mCard,
            circ.eval x inV mIdx = decide (eM (List.ofFn w).prod = mIdx) := by
  rcases cascadeChain_prefix_sim (n := n) hq eM casc.chain with ⟨c0, hsim⟩
  refine ⟨c0 + mCard + 1, fun L => ?_⟩
  rcases hsim L with ⟨c1, hc1d, hc1s, hc1e⟩
  let S := casc.chain.stateCard
  let Lout : Fin mCard → ACCGate n q (L * mCard + (L + 1) * S) := fun mIdx =>
    .orW (((List.finRange S).filter (fun s =>
      decide (eM (casc.readout (casc.chain.stateEquiv.symm s)) = mIdx))).map
        (fun s => ⟨L * mCard + (L * S + s.1), by
          have := nat_mul_add_lt_mul (show L < L + 1 by omega) s.2; dsimp only [S] at *; omega⟩))
  refine ⟨.comp c1 Lout, by simp [MultiACC.depth]; omega, ?_, fun x w mIdx => ?_⟩
  · simp only [MultiACC.size]
    have hL0 : 1 ≤ (L + 1) ^ 2 := by
      have : (L + 1) ^ 2 = L * L + 2 * L + 1 := by ring
      omega
    have hm : mCard ≤ mCard * (L + 1) ^ 2 := by simpa using Nat.mul_le_mul_left mCard hL0
    calc c1.size + mCard
        ≤ c0 * (L + 1) ^ 2 + mCard * (L + 1) ^ 2 := Nat.add_le_add hc1s hm
      _ = (c0 + mCard) * (L + 1) ^ 2 := by ring
      _ ≤ (c0 + mCard + 1) * (L + 1) ^ 2 := Nat.mul_le_mul_right _ (by omega)
  · rcases hc1e x w with ⟨_, hst⟩
    apply Bool.eq_iff_iff.mpr
    simp only [MultiACC.eval, Lout, ACCGate.eval, List.any_eq_true, List.mem_map, List.mem_filter,
      List.mem_finRange, true_and, decide_eq_true_eq]
    constructor
    · rintro ⟨_, ⟨s, hro, rfl⟩, hs⟩
      have hstL : decide (casc.chain.stateEquiv (casc.chain.runPrefix w L le_rfl) = s) = true :=
        (hst ⟨L, Nat.lt_succ_self L⟩ s).symm.trans hs
      have hstEq := of_decide_eq_true hstL
      rw [← casc.correct w, ← hro]
      congr 2; rw [← hstEq, Equiv.symm_apply_apply]
    · intro heq
      let s := casc.chain.stateEquiv (casc.chain.runPrefix w L le_rfl)
      have hro : eM (casc.readout (casc.chain.stateEquiv.symm s)) = mIdx := by
        simpa [s, casc.correct w] using heq
      refine ⟨⟨L * mCard + (L * S + s.1), by
        have := nat_mul_add_lt_mul (show L < L + 1 by omega) s.2; dsimp only [S] at *; omega⟩, ⟨s, hro, rfl⟩, ?_⟩
      have hstL := hst ⟨L, Nat.lt_succ_self L⟩ s
      simpa [s] using hstL

/-! ### Part 5E: Composing Lemma 1 + Lemma 4 + Cascade Simulation into Theorems 1 and 3 -/

private def MultiACC.liftN {n q w₁ w₂ : ℕ} : MultiACC 0 q w₁ w₂ → MultiACC n q w₁ w₂
  | .id => .id
  | .comp c layer => .comp (MultiACC.liftN c) (fun k =>
      match layer k with
      | .const b => .const b
      | .input i _ => Fin.elim0 i
      | .wire j => .wire j
      | .notW j => .notW j
      | .andW js => .andW js
      | .orW js => .orW js
      | .modQ hq' js => .modQ hq' js)

private lemma MultiACC.liftN_depth {n q w₁ w₂ : ℕ} (c : MultiACC 0 q w₁ w₂) :
    (MultiACC.liftN (n := n) c).depth = c.depth := by
  induction c with | id => rfl | comp c _ ih => simp [MultiACC.liftN, MultiACC.depth, ih]

private lemma MultiACC.liftN_size {n q w₁ w₂ : ℕ} (c : MultiACC 0 q w₁ w₂) :
    (MultiACC.liftN (n := n) c).size = c.size := by
  induction c with | id => rfl | comp c _ ih => simp [MultiACC.liftN, MultiACC.size, ih]

private lemma MultiACC.liftN_eval {n q w₁ w₂ : ℕ} (x : Fin n → Bool) (v : Fin w₁ → Bool)
    (c : MultiACC 0 q w₁ w₂) :
    (MultiACC.liftN (n := n) c).eval x v = c.eval Fin.elim0 v := by
  induction c with
  | id => rfl
  | comp c layer ih =>
    funext k; simp only [MultiACC.liftN, MultiACC.eval, ih]
    cases layer k with
    | input i _ => exact Fin.elim0 i
    | _ => rfl

private def MultiACC.parPass {n q extra w₁ w₂ : ℕ} :
    MultiACC n q w₁ w₂ → MultiACC n q (extra + w₁) (extra + w₂)
  | .id => .id
  | .comp (w₂ := wm) c layer =>
      .comp (MultiACC.parPass c) (fun u =>
        if h : u.1 < extra then .wire ⟨u.1, by omega⟩
        else
          let g := layer ⟨u.1 - extra, by omega⟩
          let shift : Fin wm → Fin (extra + wm) := fun j => ⟨extra + j.1, by omega⟩
          match g with
          | .const b => .const b
          | .input i pos => .input i pos
          | .wire j => .wire (shift j)
          | .notW j => .notW (shift j)
          | .andW js => .andW (js.map shift)
          | .orW js => .orW (js.map shift)
          | .modQ hq' js => .modQ hq' (js.map shift))

private lemma MultiACC.parPass_depth {n q extra w₁ w₂ : ℕ} (c : MultiACC n q w₁ w₂) :
    (MultiACC.parPass (extra := extra) c).depth = c.depth := by
  induction c with | id => rfl | comp c _ ih => simp [MultiACC.parPass, MultiACC.depth, ih]

private lemma MultiACC.parPass_size {n q extra w₁ w₂ : ℕ} (c : MultiACC n q w₁ w₂) :
    (MultiACC.parPass (extra := extra) c).size = c.size + c.depth * extra := by
  induction c with
  | id => simp [MultiACC.parPass, MultiACC.size, MultiACC.depth]
  | comp c _ ih => simp [MultiACC.parPass, MultiACC.size, MultiACC.depth, ih]; ring

private lemma MultiACC.parPass_eval {n q extra w₁ w₂ : ℕ} (x : Fin n → Bool)
    (v : Fin (extra + w₁) → Bool) (c : MultiACC n q w₁ w₂) :
    (∀ u : Fin extra, (MultiACC.parPass (extra := extra) c).eval x v ⟨u.1, by omega⟩ = v ⟨u.1, by omega⟩) ∧
    (∀ u : Fin w₂, (MultiACC.parPass (extra := extra) c).eval x v ⟨extra + u.1, by omega⟩ =
      c.eval x (fun j => v ⟨extra + j.1, by omega⟩) u) := by
  induction c with
  | id => exact ⟨fun _ => rfl, fun _ => rfl⟩
  | comp c layer ih =>
    rcases ih with ⟨ih1, ih2⟩
    refine ⟨fun u => by simp [MultiACC.parPass, MultiACC.eval, u.2, ACCGate.eval, ih1], fun u => ?_⟩
    have hnot : ¬ (extra + u.1 < extra) := by omega
    have hsub : extra + u.1 - extra = u.1 := by omega
    simp only [MultiACC.parPass, MultiACC.eval, hnot, ↓reduceDIte, hsub]
    cases layer u with
    | const b => rfl
    | input i pos => cases pos <;> rfl
    | wire j => simp [ACCGate.eval, ih2]
    | notW j => simp [ACCGate.eval, ih2]
    | andW js => simp [ACCGate.eval, List.all_map, Function.comp_def, ih2]
    | orW js => simp [ACCGate.eval, List.any_map, Function.comp_def, ih2]
    | modQ hq' js => simp [ACCGate.eval, List.countP_map, Function.comp_def, ih2]

/-- Master Circuit Compilation Theorem (`SK^w → ACC^0[q]`):
For any width `w ≥ 3`, modulus `q ≥ 2`, and Krohn–Rhodes cascade `casc : KRCascade (AffIdealOne (w - 1)) q`,
there exist universal constants `d₀, c₀` (depending ONLY on `w` and `casc`, **independent of `n` and
circuit length `ℓ₀`**!) such that EVERY width-`w` skew circuit `C : SkewCircuit n w` (with output
slot `outSlot`) is computed by a single-output `ACC^0[q]` circuit (`MultiACC n q 0 1`) of depth `≤ d₀`
and size `≤ c₀ * (C.layers.length + 1)^2`! -/
theorem skewCircuit_in_acc0_of_cascade {w q : ℕ} (hw : 3 ≤ w) (hq : 2 ≤ q)
    (casc : KRCascade (AffIdealOne (w - 1)) q) :
    ∃ (d₀ c₀ : ℕ), ∀ {n : ℕ} (C : SkewCircuit n w) (outSlot : Fin w),
      ∃ circ : MultiACC n q 0 1,
        circ.depth ≤ d₀ ∧
        circ.size ≤ c₀ * (C.layers.length + 1) ^ 2 ∧
        ∀ x : Fin n → Bool, circ.eval x Fin.elim0 ⟨0, Nat.one_pos⟩ = C.eval outSlot x := by
  let m := w - 1
  have hm : 1 ≤ m := by omega
  obtain ⟨mCard, eM, hmC_pos⟩ : ∃ (mCard : ℕ) (eM : AffIdealOne m ≃ Fin mCard), 0 < mCard :=
    ⟨Fintype.card (AffIdealOne m), Fintype.equivFin (AffIdealOne m), Fintype.card_pos_iff.mpr ⟨1⟩⟩
  let bs := m + m * m
  have hbs_pos : 0 < bs := by dsimp [bs]; omega
  rcases barrington_therien_cascade_sim (n := 0) hq eM casc with ⟨cCasc, hCasc⟩
  let cL4 := (m + m * m + 2) * (2 * w + 2 ^ w + 1) + m * m * m + 6 * m * m + 8 * m + 8
  have hliftN_depth := @MultiACC.liftN_depth
  have hliftN_size := @MultiACC.liftN_size
  have hliftN_eval := @MultiACC.liftN_eval
  have hparPass_depth := @MultiACC.parPass_depth
  have hparPass_size := @MultiACC.parPass_size
  have hparPass_eval := @MultiACC.parPass_eval
  -- Now set universal constants `d₀` and `c₀`!
  let dCasc := 4 * casc.chain.len + 2
  refine ⟨7 + 2 + dCasc + 2, cL4 + 4 * bs + 4 * mCard + cCasc + dCasc * bs + 2 * mCard * m + 16, ?_⟩
  intro n C outSlot
  rcases lemma1_affine_representation hw C outSlot with ⟨b, hconst⟩ |
    ⟨L, hLpos, hLle, v_init, vars, M, P, hvars_card, hM_dep, hM_perm, _, hC_sim⟩
  · -- Constant circuit: depth 1, size 1!
    refine ⟨.comp .id (fun _ => .const b), by dsimp [MultiACC.depth, dCasc]; omega, ?_,
      fun x => by simp [MultiACC.eval, ACCGate.eval, hconst x]⟩
    simp only [MultiACC.size, Nat.zero_add]
    have h1 : 1 ≤ (C.layers.length + 1) ^ 2 := by
      have : (C.layers.length + 1) ^ 2 = C.layers.length * C.layers.length + 2 * C.layers.length + 1 := by ring
      omega
    exact Nat.one_le_iff_ne_zero.mpr (Nat.mul_ne_zero (by omega) (by omega))
  · -- Non-constant circuit: compose Lemma 4 AC^0 (`C4`) + 1-hot encoder + `parPass casc` + final readout!
    rcases lemma4_ac0_circuit hm vars hvars_card M hM_dep P with ⟨C4, hC4d, hC4s, hC4e⟩
    let C4q : MultiACC n q 0 ((L + 1) * bs) := C4.liftAC0
    -- Layer +1 (bits + negated bits of `C4q`, width `2 * (L + 1) * bs`)
    let W_neg := 2 * (L + 1) * bs
    have hW_neg_eq : W_neg = (L + 1) * bs + (L + 1) * bs := by dsimp [W_neg]; ring
    let L_neg : Fin W_neg → ACCGate n q ((L + 1) * bs) := fun u =>
      if h : u.1 < (L + 1) * bs then .wire ⟨u.1, h⟩
      else .notW ⟨u.1 - (L + 1) * bs, by have := u.2; omega⟩
    -- Layer +2 (`bs` tail bits ++ `L * mCard` 1-hot wires for `M̃_t`)
    let L_1hot : Fin (bs + L * mCard) → ACCGate n q W_neg := fun u =>
      if h : u.1 < bs then .wire ⟨L * bs + u.1, by
        have hlt := nat_mul_add_lt_mul (show L < L + 1 by omega) h; omega⟩
      else
        let idx := u.1 - bs
        let t : Fin L := ⟨idx / mCard, nat_div_lt_of_lt_mul_right (by omega)⟩
        let mIdx : Fin mCard := ⟨idx % mCard, Nat.mod_lt _ hmC_pos⟩
        let targetBits := affBMatBits (eM.symm mIdx).1
        .andW ((List.finRange bs).map (fun off =>
          if targetBits off then ⟨t.1 * bs + off.1, by
            have hlt := nat_mul_add_lt_mul (show t.1 < L + 1 by omega) off.2
            dsimp only [W_neg, bs] at hW_neg_eq ⊢; omega⟩
          else ⟨(L + 1) * bs + (t.1 * bs + off.1), by
            have hlt := nat_mul_add_lt_mul (show t.1 < L + 1 by omega) off.2
            dsimp only [W_neg, bs] at hW_neg_eq ⊢; omega⟩))
    -- Cascade on the `L * mCard` wires while passing through the `bs` tail bits!
    rcases hCasc L with ⟨cCasc0, hcCd, hcCs, hcCe⟩
    let cCascN : MultiACC n q (bs + L * mCard) (bs + mCard) :=
      MultiACC.parPass (MultiACC.liftN cCasc0)
    -- Final 2 layers: combine `mIdx` (1-hot of `∏ M̃_t`) with `T` (`bs` bits) and hardwired `v_init`
    -- to output coordinate `0` of `AffBMat.act v_init ((∏ M̃_t) * T)`!
    let W_fin1 := 1 + mCard * m
    let L_fin1 : Fin W_fin1 → ACCGate n q (bs + mCard) := fun u =>
      if h0 : u.1 = 0 then .wire ⟨0, by dsimp [bs]; omega⟩
      else
        let idx := u.1 - 1
        let mIdx : Fin mCard := ⟨idx / m, nat_div_lt_of_lt_mul_right (by dsimp [W_fin1] at u; omega)⟩
        let i : Fin m := ⟨idx % m, Nat.mod_lt _ hm⟩
        if AffBMat.act v_init (eM.symm mIdx).1 i then
          .andW [⟨bs + mIdx.1, by omega⟩, ⟨m + i.1 * m + 0, by
            have := nat_mul_add_lt_mul i.2 hm; dsimp [bs]; omega⟩]
        else .const false
    let L_fin2 : Fin 1 → ACCGate n q W_fin1 := fun _ => .orW (List.finRange W_fin1)
    let Cpre := MultiACC.comp (.comp C4q L_neg) L_1hot
    let Cmid := Cpre.append cCascN
    let circ : MultiACC n q 0 1 := .comp (.comp Cmid L_fin1) L_fin2
    refine ⟨circ, ?_, ?_, fun x => ?_⟩
    · simp only [circ, Cmid, Cpre, MultiACC.depth, MultiACC.depth_append, C4q, MultiACC.liftAC0_depth, hC4d,
        cCascN, hparPass_depth, hliftN_depth]
      omega
    · simp only [circ, Cmid, Cpre, MultiACC.size, MultiACC.size_append, C4q, MultiACC.liftAC0_size,
        cCascN, hparPass_size, hliftN_size, hliftN_depth, W_neg, W_fin1]
      have hLle' : L + 1 ≤ C.layers.length + 1 := Nat.add_le_add_right hLle 1
      have hsq : (L + 1) ^ 2 ≤ (C.layers.length + 1) ^ 2 := Nat.pow_le_pow_left hLle' 2
      have hsq_exp : (C.layers.length + 1) ^ 2 = C.layers.length * C.layers.length + 2 * C.layers.length + 1 := by ring
      have hB0 : 1 ≤ (C.layers.length + 1) ^ 2 := by omega
      have hB1 : L ≤ (C.layers.length + 1) ^ 2 := by omega
      have hB2 : L + 1 ≤ (C.layers.length + 1) ^ 2 := by omega
      have hsub1 : cCasc0.size ≤ cCasc * (C.layers.length + 1) ^ 2 :=
        hcCs.trans (Nat.mul_le_mul_left _ hsq)
      have hsub2 : C4.size ≤ cL4 * (C.layers.length + 1) ^ 2 :=
        hC4s.trans (Nat.mul_le_mul_left _ hsq)
      have hsub3 : cCasc0.depth * bs ≤ (dCasc * bs) * (C.layers.length + 1) ^ 2 :=
        (Nat.mul_le_mul_right _ hcCd).trans (by simpa using Nat.mul_le_mul_left (dCasc * bs) hB0)
      have hsub4 : 2 * (L + 1) * bs ≤ (2 * bs) * (C.layers.length + 1) ^ 2 := by
        calc 2 * (L + 1) * bs = (2 * bs) * (L + 1) := by ring
          _ ≤ (2 * bs) * (C.layers.length + 1) ^ 2 := Nat.mul_le_mul_left _ hB2
      have hsub5 : bs ≤ bs * (C.layers.length + 1) ^ 2 := by simpa using Nat.mul_le_mul_left bs hB0
      have hsub6 : L * mCard ≤ mCard * (C.layers.length + 1) ^ 2 := by
        rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ hB1
      have hsub7 : mCard * m ≤ (mCard * m) * (C.layers.length + 1) ^ 2 := by
        simpa using Nat.mul_le_mul_left (mCard * m) hB0
      have hsum :
          cL4 * (C.layers.length + 1) ^ 2 + (2 * bs) * (C.layers.length + 1) ^ 2 +
          (bs * (C.layers.length + 1) ^ 2 + mCard * (C.layers.length + 1) ^ 2) +
          (cCasc * (C.layers.length + 1) ^ 2 + (dCasc * bs) * (C.layers.length + 1) ^ 2) +
          ((C.layers.length + 1) ^ 2 + (mCard * m) * (C.layers.length + 1) ^ 2) +
          (C.layers.length + 1) ^ 2
          ≤ (cL4 + 4 * bs + 4 * mCard + cCasc + dCasc * bs + 2 * mCard * m + 16) * (C.layers.length + 1) ^ 2 := by
        have hcoef :
            cL4 + 2 * bs + (bs + mCard) + (cCasc + dCasc * bs) + (1 + mCard * m) + 1
            ≤ cL4 + 4 * bs + 4 * mCard + cCasc + dCasc * bs + 2 * mCard * m + 16 := by
          have : 2 * mCard * m = 2 * (mCard * m) := by ring
          omega
        calc _ = (cL4 + 2 * bs + (bs + mCard) + (cCasc + dCasc * bs) + (1 + mCard * m) + 1) * (C.layers.length + 1) ^ 2 := by ring
          _ ≤ _ := Nat.mul_le_mul_right _ hcoef
      omega
    · -- Exact functional equivalence: `circ.eval x Fin.elim0 0 = C.eval outSlot x`!
      let w : Fin L → AffIdealOne m := fun t => collapsedElem (fun j => M j x) P t
      let T : AffBMat m := collapsedTail (fun j => M j x) P
      have hcol := (lemma4_run_collapse_eq (fun j => M j x) P (fun j => hM_perm j x)).1
      -- First check `L_neg` + `L_1hot` output:
      have hpre_tail : ∀ off : Fin bs, Cpre.eval x Fin.elim0 ⟨off.1, by omega⟩ = affBMatBits T off := by
        intro off
        have hlt1 : off.1 < bs := off.2
        have hlt2 : L * bs + off.1 < (L + 1) * bs := nat_mul_add_lt_mul (show L < L + 1 by omega) off.2
        have hbs0 : m + m * m ≠ 0 := by omega
        have hdiv : (L * (m + m * m) + off.1) / (m + m * m) = L := nat_mul_right_add_div hbs_pos off.2
        have hmod : (L * (m + m * m) + off.1) % (m + m * m) = off.1 := nat_mul_right_add_mod off.2
        have hnotL : ¬ (L < L) := Nat.lt_irrefl L
        simp only [Cpre, MultiACC.eval, L_1hot, L_neg, hlt1, hlt2, ↓reduceDIte, ACCGate.eval,
          C4q, MultiACC.liftAC0_eval, hC4e, lemma4OutputBits, hbs0, T]
        dsimp only [bs]
        simp only [hdiv, hmod, hnotL, ↓reduceDIte, Fin.eta]
      have hpre_1hot : ∀ u : Fin (L * mCard),
          Cpre.eval x Fin.elim0 ⟨bs + u.1, by omega⟩ =
            (if hm0 : mCard = 0 then false
             else decide ((eM (w ⟨u.1 / mCard, nat_div_lt_of_lt_mul_right u.2⟩)).1 = u.1 % mCard)) := by
        intro u
        have hm0 : mCard ≠ 0 := Nat.ne_of_gt hmC_pos
        have hnot : ¬ (bs + u.1 < bs) := by omega
        have hsub : bs + u.1 - bs = u.1 := by omega
        let t : Fin L := ⟨u.1 / mCard, nat_div_lt_of_lt_mul_right u.2⟩
        let mIdx : Fin mCard := ⟨u.1 % mCard, Nat.mod_lt _ hmC_pos⟩
        -- Helper: `affBMatBits` is injective on `AffBMat m`!
        have hbits_inj : ∀ A B : AffBMat m, (∀ off : Fin bs, affBMatBits A off = affBMatBits B off) → A = B := by
          intro A B hall
          apply AffBMat.ext
          · funext col
            have h := hall ⟨col.1, by dsimp [bs]; omega⟩
            simpa [affBMatBits, col.2] using h
          · funext r col
            have hlt : m + r.1 * m + col.1 < bs := by
              have := nat_mul_add_lt_mul r.2 col.2; dsimp [bs]; omega
            have h := hall ⟨m + r.1 * m + col.1, hlt⟩
            have hnotm : ¬ (m + r.1 * m + col.1 < m) := by omega
            have hsubm : m + r.1 * m + col.1 - m = r.1 * m + col.1 := by omega
            have hm' : m ≠ 0 := by omega
            have hd : (r.1 * m + col.1) / m = r.1 := nat_mul_right_add_div hm col.2
            have hmd : (r.1 * m + col.1) % m = col.1 := nat_mul_right_add_mod col.2
            simpa [affBMatBits, hnotm, hsubm, hm', hd, hmd] using h
        have hC4_bit : ∀ off : Fin bs,
            C4.eval x Fin.elim0 ⟨u.1 / mCard * bs + off.1, nat_mul_add_lt_mul (show u.1 / mCard < L + 1 by have := t.2; dsimp [t] at this; omega) off.2⟩ =
              affBMatBits (w t).1 off := by
          intro off
          rw [hC4e x]
          have hbs0 : m + m * m ≠ 0 := by omega
          have ht_lt : u.1 / mCard < L := t.2
          have hdiv : (u.1 / mCard * (m + m * m) + off.1) / (m + m * m) = u.1 / mCard := nat_mul_right_add_div hbs_pos off.2
          have hmod : (u.1 / mCard * (m + m * m) + off.1) % (m + m * m) = off.1 := nat_mul_right_add_mod off.2
          simp only [lemma4OutputBits, hbs0, ↓reduceDIte, w, t]
          dsimp only [bs]
          simp only [hdiv, hmod, ht_lt, ↓reduceDIte, Fin.eta]
        apply Bool.eq_iff_iff.mpr
        simp only [Cpre, MultiACC.eval, L_1hot, hnot, hm0, ↓reduceDIte, hsub, ACCGate.eval,
          List.all_eq_true, List.mem_map, List.mem_finRange, true_and, forall_exists_index,
          forall_apply_eq_imp_iff, decide_eq_true_eq]
        constructor
        · intro hall
          have hEqM : (w t).1 = (eM.symm mIdx).1 := by
            apply hbits_inj
            intro off
            have ho := hall off
            cases htb : affBMatBits (eM.symm mIdx).1 off
            · have htb' : affBMatBits (eM.symm ⟨u.1 % mCard, Nat.mod_lt _ hmC_pos⟩).1 off = false := htb
              have hnot_neg : ¬ ((L + 1) * bs + (u.1 / mCard * bs + off.1) < (L + 1) * bs) := by omega
              have hsub_neg : (L + 1) * bs + (u.1 / mCard * bs + off.1) - (L + 1) * bs = u.1 / mCard * bs + off.1 := by omega
              simp only [htb', Bool.false_eq_true, ↓reduceIte, L_neg, hnot_neg, ↓reduceDIte,
                hsub_neg, C4q, MultiACC.liftAC0_eval] at ho
              rw [hC4_bit off] at ho
              cases hbit : affBMatBits (w t).1 off <;> simp [hbit] at ho ⊢
            · have htb' : affBMatBits (eM.symm ⟨u.1 % mCard, Nat.mod_lt _ hmC_pos⟩).1 off = true := htb
              have hlt_pos : u.1 / mCard * bs + off.1 < (L + 1) * bs :=
                nat_mul_add_lt_mul (show u.1 / mCard < L + 1 by have := t.2; dsimp [t] at this; omega) off.2
              simp only [htb', ↓reduceIte, L_neg, hlt_pos, ↓reduceDIte,
                C4q, MultiACC.liftAC0_eval] at ho
              rw [hC4_bit off] at ho
              exact ho
          have hwEq : w t = eM.symm mIdx := Subtype.ext hEqM
          rw [hwEq, Equiv.apply_symm_apply]
        · intro heq off
          have hwEq : w t = eM.symm mIdx := eM.injective (by rw [Equiv.apply_symm_apply]; exact Fin.ext heq)
          cases htb : affBMatBits (eM.symm mIdx).1 off
          · have hnot_neg : ¬ ((L + 1) * bs + (u.1 / mCard * bs + off.1) < (L + 1) * bs) := by omega
            have hsub_neg : (L + 1) * bs + (u.1 / mCard * bs + off.1) - (L + 1) * bs = u.1 / mCard * bs + off.1 := by omega
            simp only [Bool.false_eq_true, ↓reduceIte, L_neg, hnot_neg, ↓reduceDIte,
              hsub_neg, C4q, MultiACC.liftAC0_eval]
            rw [hC4_bit off, hwEq, htb]; rfl
          · have hlt_pos : u.1 / mCard * bs + off.1 < (L + 1) * bs :=
              nat_mul_add_lt_mul (show u.1 / mCard < L + 1 by have := t.2; dsimp [t] at this; omega) off.2
            simp only [↓reduceIte, L_neg, hlt_pos, ↓reduceDIte,
              C4q, MultiACC.liftAC0_eval]
            rw [hC4_bit off, hwEq, htb]
      -- Now evaluate `Cpre.append cCascN` via `hparPass_eval`, `hliftN_eval`, and `hcCe`!
      have hmid_tail : ∀ off : Fin bs, Cmid.eval x Fin.elim0 ⟨off.1, by omega⟩ = affBMatBits T off := by
        intro off
        simp only [Cmid, MultiACC.eval_append, cCascN]
        rw [(hparPass_eval x (Cpre.eval x Fin.elim0) (MultiACC.liftN cCasc0)).1 off, hpre_tail off]
      have hmid_prod : ∀ mIdx : Fin mCard,
          Cmid.eval x Fin.elim0 ⟨bs + mIdx.1, by omega⟩ = decide (eM (List.ofFn w).prod = mIdx) := by
        intro mIdx
        simp only [Cmid, MultiACC.eval_append, cCascN]
        rw [(hparPass_eval x (Cpre.eval x Fin.elim0) (MultiACC.liftN cCasc0)).2 mIdx, hliftN_eval]
        have hin_eq : (fun j : Fin (L * mCard) => Cpre.eval x Fin.elim0 ⟨bs + j.1, by omega⟩) =
            (fun u : Fin (L * mCard) =>
              if _hm0 : mCard = 0 then false
              else decide ((eM (w ⟨u.1 / mCard, nat_div_lt_of_lt_mul_right u.2⟩)).1 = u.1 % mCard)) :=
          funext hpre_1hot
        rw [hin_eq]
        exact hcCe Fin.elim0 w mIdx
      -- Also note `((List.ofFn w).prod).1 = (List.ofFn (fun t => (w t).1)).prod`!
      have hprod_val : ((List.ofFn w).prod).1 = (List.ofFn (fun t => (w t).1)).prod := by
        have hmap : List.ofFn (fun t => (w t).1) = (List.ofFn w).map (fun a : AffIdealOne m => a.1) := by
          rw [List.map_ofFn]; rfl
        rw [hmap]
        generalize List.ofFn w = l
        induction l with
        | nil => rfl
        | cons a rest ih =>
          simp only [List.prod_cons, List.map_cons]
          exact congrArg (a.1 * ·) ih
      -- Finally match `L_fin1` + `L_fin2` with `C.eval outSlot x`!
      rw [hC_sim x, hcol, ← AffBMat.act_mul, ← hprod_val]
      apply Bool.eq_iff_iff.mpr
      simp only [circ, MultiACC.eval, L_fin2, ACCGate.eval, List.any_eq_true, List.mem_finRange,
        true_and, AffBMat.act, bvecOr_apply, bvecMul_apply, Bool.or_eq_true]
      have hm_pos : 0 < m := hm
      constructor
      · rintro ⟨u, hu⟩
        by_cases hu0 : u.1 = 0
        · left
          simp only [L_fin1, hu0, ↓reduceDIte] at hu
          have ht0 := hmid_tail ⟨0, by dsimp [bs]; omega⟩
          simpa [affBMatBits, hm_pos, T] using ht0.symm.trans hu
        · right
          simp only [L_fin1, hu0, ↓reduceDIte] at hu
          let idx := u.1 - 1
          let mIdx : Fin mCard := ⟨idx / m, nat_div_lt_of_lt_mul_right (by dsimp [W_fin1] at u; omega)⟩
          let i : Fin m := ⟨idx % m, Nat.mod_lt _ hm⟩
          by_cases hact : AffBMat.act v_init (eM.symm mIdx).1 i = true
          · have hact' : AffBMat.act v_init (eM.symm ⟨(u.1 - 1) / m, nat_div_lt_of_lt_mul_right (by dsimp [W_fin1] at u; omega)⟩).1
                ⟨(u.1 - 1) % m, Nat.mod_lt _ hm⟩ = true := hact
            simp only [hact', ↓reduceIte, List.all_cons, List.all_nil, Bool.and_true,
              Bool.and_eq_true] at hu
            rcases hu with ⟨hmEq, hTA⟩
            have hmEq' : decide (eM (List.ofFn w).prod = mIdx) = true := (hmid_prod mIdx).symm.trans hmEq
            rw [decide_eq_true_eq] at hmEq'
            have hprodEq : (List.ofFn w).prod = eM.symm mIdx :=
              eM.injective (by rw [hmEq', Equiv.apply_symm_apply])
            refine ⟨i, ?_, ?_⟩
            · have hact'' : AffBMat.act v_init ((List.ofFn w).prod).1 i = true := by
                rw [hprodEq]; exact hact
              simpa [AffBMat.act, bvecOr_apply, bvecMul_apply, Bool.or_eq_true] using hact''
            · have hlt : m + i.1 * m + 0 < bs := by
                have := nat_mul_add_lt_mul i.2 hm; dsimp [bs]; omega
              have htA := hmid_tail ⟨m + i.1 * m + 0, hlt⟩
              have hnotm : ¬ (m + i.1 * m + 0 < m) := by omega
              have hsubm : m + i.1 * m + 0 - m = i.1 * m + 0 := by omega
              have hm0 : m ≠ 0 := by omega
              have hd : (i.1 * m + 0) / m = i.1 := by rw [Nat.add_zero, Nat.mul_div_cancel _ hm]
              have hmd : (i.1 * m + 0) % m = 0 := by simp
              simpa [affBMatBits, hnotm, hsubm, hm0, hd, hmd, T] using htA.symm.trans hTA
          · have hact' : ¬ (AffBMat.act v_init (eM.symm ⟨(u.1 - 1) / m, nat_div_lt_of_lt_mul_right (by dsimp [W_fin1] at u; omega)⟩).1
                ⟨(u.1 - 1) % m, Nat.mod_lt _ hm⟩ = true) := hact
            have hactF : AffBMat.act v_init (eM.symm ⟨(u.1 - 1) / m, nat_div_lt_of_lt_mul_right (by dsimp [W_fin1] at u; omega)⟩).1
                ⟨(u.1 - 1) % m, Nat.mod_lt _ hm⟩ = false := Bool.eq_false_iff.mpr hact'
            simp only [hactF, Bool.false_eq_true, ↓reduceIte] at hu
      · rintro (hTc | ⟨i, hact, hTA⟩)
        · refine ⟨⟨0, by dsimp [W_fin1]; omega⟩, ?_⟩
          simp only [L_fin1, ↓reduceDIte]
          have ht0 := hmid_tail ⟨0, by dsimp [bs]; omega⟩
          rw [ht0]; simpa [affBMatBits, hm_pos, T] using hTc
        · let mIdx := eM (List.ofFn w).prod
          refine ⟨⟨1 + (mIdx.1 * m + i.1), by
            have := nat_mul_add_lt_mul mIdx.2 i.2; dsimp only [W_fin1, m] at *; omega⟩, ?_⟩
          have hne0 : ¬ (1 + (mIdx.1 * m + i.1) = 0) := by omega
          have hsub : 1 + (mIdx.1 * m + i.1) - 1 = mIdx.1 * m + i.1 := by omega
          have hd : (mIdx.1 * m + i.1) / m = mIdx.1 := nat_mul_right_add_div hm i.2
          have hmd : (mIdx.1 * m + i.1) % m = i.1 := nat_mul_right_add_mod i.2
          have hact' : AffBMat.act v_init (eM.symm ⟨mIdx.1, mIdx.2⟩).1 ⟨i.1, i.2⟩ = true := by
            simpa [mIdx, AffBMat.act, bvecOr_apply, bvecMul_apply, Bool.or_eq_true] using hact
          simp only [L_fin1, hne0, ↓reduceDIte, hsub, hd, hmd, hact', ↓reduceIte,
            List.all_cons, List.all_nil, Bool.and_true, Bool.and_eq_true]
          refine ⟨(hmid_prod mIdx).trans (by simp [mIdx]), ?_⟩
          have hlt : m + i.1 * m + 0 < bs := by
            have := nat_mul_add_lt_mul i.2 hm; dsimp only [bs, m] at *; omega
          have htA := hmid_tail ⟨m + i.1 * m + 0, hlt⟩
          have hnotm : ¬ (m + i.1 * m + 0 < m) := by omega
          have hsubm : m + i.1 * m + 0 - m = i.1 * m + 0 := by omega
          have hm0 : m ≠ 0 := by omega
          have hd' : (i.1 * m + 0) / m = i.1 := by rw [Nat.add_zero, Nat.mul_div_cancel _ hm]
          have hmd' : (i.1 * m + 0) % m = 0 := by simp
          rw [htA]; simpa [affBMatBits, hnotm, hsubm, hm0, hd', hmd', T] using hTA

/-! ### Part 5F: Main Theorems 1 (`SK^4`) and 3 (`SK^5 ⊆ SK^6`) -/

/-- **Theorem 1A (Unconditional Algebraic Collapse for `SK^4`, `PROOF.md` §4):**
1. Every width-`4` skew circuit `C` is either constant or reduces via an explicit depth-`7`,
   size-`O(ℓ₀^2)` pure `AC^0` circuit to evaluating an affine product over the fixed finite
   monoid `ℐ_3^1` (`|ℐ_3^1| = 4049`, linear monoid `N_3` of size `507`) followed by a permutation
   tail `T ∈ ℳ_aff(S_3)`.
2. Every subgroup of `N_3` and every subgroup of `ℐ_3^1` is a solvable `2`-group of order `1` or `2`. -/
theorem theorem1_sk4_algebraic_collapse :
    (Fintype.card (NMonoid 3) = 507 ∧ Fintype.card (AffIdealOne 3) = 4049) ∧
    (∀ G : MonoidSubgroup (NMonoid 3),
      (Fintype.card G.carrier = 1 ∨ Fintype.card G.carrier = 2) ∧
      (∀ p, Nat.Prime p → p ∣ Fintype.card G.carrier → p = 2) ∧
      Group.IsSolvable G.carrier) ∧
    (∀ G : MonoidSubgroup (AffIdealOne 3),
      (Fintype.card G.carrier = 1 ∨ Fintype.card G.carrier = 2) ∧
      (∀ p, Nat.Prime p → p ∣ Fintype.card G.carrier → p = 2) ∧
      Group.IsSolvable G.carrier) ∧
    (∀ {n : ℕ} (C : SkewCircuit n 4) (outSlot : Fin 4),
      (∃ b : Bool, ∀ x, C.eval outSlot x = b) ∨
      (∃ (L : ℕ) (_ : 1 ≤ L) (_ : L ≤ C.layers.length)
         (v_init : BVec 3)
         (M : Fin L → (Fin n → Bool) → AffBMat 3)
         (P : Fin L → Equiv.Perm (Fin 3))
         (ac0 : MultiACC n 0 0 ((L + 1) * 12)),
        ac0.depth = 7 ∧
        ac0.size ≤ 463 * (L + 1) ^ 2 ∧
        (∀ x, ac0.eval x Fin.elim0 = lemma4OutputBits (fun j => M j x) P) ∧
        (∀ x, IsPermMat (collapsedTail (fun j => M j x) P).A) ∧
        (∀ x, C.eval outSlot x =
          AffBMat.act v_init
            ((List.ofFn (fun t => (collapsedElem (fun j => M j x) P t).1)).prod *
              collapsedTail (fun j => M j x) P) ⟨0, by decide⟩))) := by
  refine ⟨⟨card_NMonoid3, card_AffIdealOne3⟩,
    lemma3_N3_subgroups_order_le_two,
    lemma3_I3_subgroups_order_le_two, ?_⟩
  intro n C outSlot
  rcases lemma1_affine_representation (by decide : 3 ≤ 4) C outSlot with ⟨b, hb⟩ |
    ⟨L, hLpos, hLle, v_init, vars, M, P, hvc, hdep, hperm, _, hsim⟩
  · exact Or.inl ⟨b, hb⟩
  · rcases lemma4_ac0_circuit (by decide : 1 ≤ 3) vars hvc M hdep P with ⟨ac0, hd, hs, he⟩
    refine Or.inr ⟨L, hLpos, hLle, v_init, M, P, ac0, hd, hs, he, fun x =>
      (lemma4_run_collapse_eq (fun j => M j x) P (fun j => hperm j x)).2, fun x => ?_⟩
    rw [hsim x, (lemma4_run_collapse_eq (fun j => M j x) P (fun j => hperm j x)).1]

/-- **Theorem 1B (`SK^4 ⊆ AC^0[2]` via Barrington–Thérien Cascade):**
Given any Krohn–Rhodes `U_2`/`ℤ_2` cascade for `ℐ_3^1`, there exist universal constants `d₀, c₀`
(independent of `n` and `C.layers.length`) such that EVERY width-`4` skew circuit `C` is computed
by an `AC^0[2]` circuit (`MultiACC n 2 0 1`) of depth `≤ d₀` and size `≤ c₀ * (C.layers.length + 1)^2`. -/
theorem theorem1_sk4_in_ac02_of_cascade (casc : KRCascade (AffIdealOne 3) 2) :
    ∃ (d₀ c₀ : ℕ), ∀ {n : ℕ} (C : SkewCircuit n 4) (outSlot : Fin 4),
      ∃ circ : MultiACC n 2 0 1,
        circ.depth ≤ d₀ ∧
        circ.size ≤ c₀ * (C.layers.length + 1) ^ 2 ∧
        ∀ x : Fin n → Bool, circ.eval x Fin.elim0 ⟨0, Nat.one_pos⟩ = C.eval outSlot x :=
  skewCircuit_in_acc0_of_cascade (by decide) (by decide) casc

/-- **Theorem 3A (Unconditional Width Monotonicity & Solvable-`{2, 3}` Algebraic Collapse for `SK^5 ⊆ SK^6`):**
1. Width monotonicity `SK^5 ⊆ SK^6` (`C.widen` preserves length and function computed).
2. Every subgroup of `N_5` and every subgroup of `ℐ_5^1` is solvable, has order dividing `24` or `12`,
   and has prime divisors `⊆ {2, 3}`.
3. Every width-`6` skew circuit `C` is either constant or reduces via an explicit depth-`7`,
   size-`O(ℓ₀^2)` pure `AC^0` circuit to evaluating an affine product over `ℐ_5^1` followed by
   a permutation tail `T ∈ ℳ_aff(S_5)`. -/
theorem theorem3_sk5_sk6_solvable_collapse :
    (∀ {n : ℕ} (C : SkewCircuit n 5) (outSlot : Fin 5),
      ∃ C6 : SkewCircuit n 6, C6.layers.length = C.layers.length ∧
        ∀ x, C6.eval outSlot.castSucc x = C.eval outSlot x) ∧
    (∀ G : MonoidSubgroup (NMonoid 5),
      (Fintype.card G.carrier ∣ 24 ∨ Fintype.card G.carrier ∣ 12) ∧
      (∀ p, Nat.Prime p → p ∣ Fintype.card G.carrier → p = 2 ∨ p = 3) ∧
      Group.IsSolvable G.carrier) ∧
    (∀ G : MonoidSubgroup (AffIdealOne 5),
      (Fintype.card G.carrier ∣ 24 ∨ Fintype.card G.carrier ∣ 12) ∧
      (∀ p, Nat.Prime p → p ∣ Fintype.card G.carrier → p = 2 ∨ p = 3) ∧
      Group.IsSolvable G.carrier) ∧
    (∀ {n : ℕ} (C : SkewCircuit n 6) (outSlot : Fin 6),
      (∃ b : Bool, ∀ x, C.eval outSlot x = b) ∨
      (∃ (L : ℕ) (_ : 1 ≤ L) (_ : L ≤ C.layers.length)
         (v_init : BVec 5)
         (M : Fin L → (Fin n → Bool) → AffBMat 5)
         (P : Fin L → Equiv.Perm (Fin 5))
         (ac0 : MultiACC n 0 0 ((L + 1) * 30)),
        ac0.depth = 7 ∧
        ac0.size ≤ 2787 * (L + 1) ^ 2 ∧
        (∀ x, ac0.eval x Fin.elim0 = lemma4OutputBits (fun j => M j x) P) ∧
        (∀ x, IsPermMat (collapsedTail (fun j => M j x) P).A) ∧
        (∀ x, C.eval outSlot x =
          AffBMat.act v_init
            ((List.ofFn (fun t => (collapsedElem (fun j => M j x) P t).1)).prod *
              collapsedTail (fun j => M j x) P) ⟨0, by decide⟩))) := by
  refine ⟨fun C outSlot => ⟨C.widen, (C.widen_eval outSlot (fun _ => false)).2,
      fun x => (C.widen_eval outSlot x).1⟩,
    lemma3_N5_subgroups_solvable_2_3,
    lemma3_I5_subgroups_solvable_2_3, ?_⟩
  intro n C outSlot
  rcases lemma1_affine_representation (by decide : 3 ≤ 6) C outSlot with ⟨b, hb⟩ |
    ⟨L, hLpos, hLle, v_init, vars, M, P, hvc, hdep, hperm, _, hsim⟩
  · exact Or.inl ⟨b, hb⟩
  · rcases lemma4_ac0_circuit (by decide : 1 ≤ 5) vars hvc M hdep P with ⟨ac0, hd, hs, he⟩
    refine Or.inr ⟨L, hLpos, hLle, v_init, M, P, ac0, hd, hs, he, fun x =>
      (lemma4_run_collapse_eq (fun j => M j x) P (fun j => hperm j x)).2, fun x => ?_⟩
    rw [hsim x, (lemma4_run_collapse_eq (fun j => M j x) P (fun j => hperm j x)).1]

/-- **Theorem 3B (`SK^5 ⊆ SK^6 ⊆ ACC^0[6]` via Barrington–Thérien Cascade):**
Given any Krohn–Rhodes `U_2`/`ℤ_2`/`ℤ_3` cascade for `ℐ_5^1` (modulus `6`), there exist universal
constants `d₀, c₀` (independent of `n` and `C.layers.length`) such that EVERY width-`5` or width-`6`
skew circuit is computed by an `ACC^0[6]` circuit (`MultiACC n 6 0 1`) of depth `≤ d₀` and size
`≤ c₀ * (C.layers.length + 1)^2`. -/
theorem theorem3_sk5_sk6_in_acc06_of_cascade (casc : KRCascade (AffIdealOne 5) 6) :
    ∃ (d₀ c₀ : ℕ),
      (∀ {n : ℕ} (C : SkewCircuit n 6) (outSlot : Fin 6),
        ∃ circ : MultiACC n 6 0 1,
          circ.depth ≤ d₀ ∧
          circ.size ≤ c₀ * (C.layers.length + 1) ^ 2 ∧
          ∀ x : Fin n → Bool, circ.eval x Fin.elim0 ⟨0, Nat.one_pos⟩ = C.eval outSlot x) ∧
      (∀ {n : ℕ} (C : SkewCircuit n 5) (outSlot : Fin 5),
        ∃ circ : MultiACC n 6 0 1,
          circ.depth ≤ d₀ ∧
          circ.size ≤ c₀ * (C.layers.length + 1) ^ 2 ∧
          ∀ x : Fin n → Bool, circ.eval x Fin.elim0 ⟨0, Nat.one_pos⟩ = C.eval outSlot x) := by
  rcases skewCircuit_in_acc0_of_cascade (w := 6) (q := 6) (by decide) (by decide) casc with ⟨d₀, c₀, h6⟩
  refine ⟨d₀, c₀, h6, fun C outSlot => ?_⟩
  rcases h6 C.widen outSlot.castSucc with ⟨circ, hd, hs, he⟩
  refine ⟨circ, hd, ?_, fun x => (he x).trans (C.widen_eval outSlot x).1⟩
  simpa [(C.widen_eval outSlot (fun _ => false)).2] using hs

end Lemma4AndACC0

/-! ## Section 6: Theorem 2 (Explicit `(4n - 2)`-Layer Width-`5` Skew Circuit for `MOD_{3,n}`) & Anti-Vacuity Checks -/

section Theorem2Mod3InSK5

/-- Exact `MOD_{3,n}` Boolean function: `true ↔ (#{i : x_i = true}) % 3 = 0`. -/
def mod3Fn {n : ℕ} (x : Fin n → Bool) : Bool :=
  decide ((Finset.univ.filter (fun i : Fin n => x i = true)).card % 3 = 0)

/-- Helper: build a width-5 layer from 5 explicit gates. -/
def mkLayer5 {n : ℕ} (g0 g1 g2 g3 g4 : SkewGate n 5) : Fin 5 → SkewGate n 5
  | ⟨0, _⟩ => g0
  | ⟨1, _⟩ => g1
  | ⟨2, _⟩ => g2
  | ⟨3, _⟩ => g3
  | ⟨4, _⟩ => g4

/-- The 4 layers of Stage `i` (`1 ≤ i < n`) implementing the controlled cyclic shift
`(0 1 2) = (0 2)(0 1)` (`PROOF.md` §4, L106–110 & `verify.py` L482–491). -/
def mod3StageLayers (n : ℕ) (i : ℕ) (hi : i < n) : List (Fin 5 → SkewGate n 5) :=
  let xi : InputLit n := .var ⟨i, hi⟩ true
  let nxi : InputLit n := .var ⟨i, hi⟩ false
  let l1 := mkLayer5 (.orGate {2}) (.skewAnd 0 4) (.skewAnd 1 3) (.skewAnd 1 4) (.skewAnd 0 3)
  let l2 := mkLayer5 (.orGate {1, 2}) (.orGate {3, 4}) (.orGate {0}) (.input xi) (.input nxi)
  let l3 := mkLayer5 (.orGate {1}) (.skewAnd 0 4) (.skewAnd 2 3) (.skewAnd 2 4) (.skewAnd 0 3)
  let l4 :=
    if hnext : i + 1 < n then
      mkLayer5 (.orGate {1, 2}) (.orGate {0}) (.orGate {3, 4})
        (.input (.var ⟨i + 1, hnext⟩ true)) (.input (.var ⟨i + 1, hnext⟩ false))
    else
      mkLayer5 (.orGate {1, 2}) (.orGate {0}) (.orGate {3, 4}) (.orGate {0}) (.orGate {0})
  [l1, l2, l3, l4]

/-- Full layer list for the explicit width-`5` skew circuit computing `MOD_{3,n}` (`n ≥ 1`). -/
def mod3Layers (n : ℕ) (hn : 1 ≤ n) : List (Fin 5 → SkewGate n 5) :=
  let x0 : InputLit n := .var ⟨0, hn⟩ true
  let nx0 : InputLit n := .var ⟨0, hn⟩ false
  let layer0 := mkLayer5 (.input nx0) (.input x0) (.input x0) (.input nx0) (.input x0)
  let layer1 :=
    if h1 : 1 < n then
      mkLayer5 (.orGate {0}) (.orGate {1}) (.skewAnd 2 3)
        (.input (.var ⟨1, h1⟩ true)) (.input (.var ⟨1, h1⟩ false))
    else
      mkLayer5 (.orGate {0}) (.orGate {1}) (.skewAnd 2 3) (.orGate {0}) (.orGate {0})
  let stages : List (Fin 5 → SkewGate n 5) :=
    ((List.range (n - 1)).attach).flatMap (fun ⟨k, hk⟩ =>
      mod3StageLayers n (k + 1) (by rw [List.mem_range] at hk; omega))
  layer0 :: layer1 :: stages

private lemma mod3Layers_stages_length (n : ℕ) (hn : 1 ≤ n) :
    (((List.range (n - 1)).attach).flatMap (fun x =>
      mod3StageLayers n (x.1 + 1) (by have := x.2; rw [List.mem_range] at this; omega))).length = 4 * (n - 1) := by
  rw [List.length_flatMap]
  have hmap : (((List.range (n - 1)).attach).map (fun x =>
      (mod3StageLayers n (x.1 + 1) (by have := x.2; rw [List.mem_range] at this; omega)).length)) =
      List.replicate (n - 1) 4 := by
    apply List.ext_getElem (by simp)
    intro i h1 h2
    simp [mod3StageLayers]
  rw [hmap, List.sum_replicate, smul_eq_mul, Nat.mul_comm]

lemma mod3Layers_length (n : ℕ) (hn : 1 ≤ n) : (mod3Layers n hn).length = 4 * n - 2 := by
  unfold mod3Layers
  simp only [List.length_cons]
  have hst := mod3Layers_stages_length n hn
  have hfeq : (((List.range (n - 1)).attach).flatMap (fun ⟨k, hk⟩ =>
      mod3StageLayers n (k + 1) (by rw [List.mem_range] at hk; omega))).length = 4 * (n - 1) := hst
  rw [hfeq]
  omega

private lemma mod3Layers_getElem_zero (n : ℕ) (hn : 1 ≤ n) (h : 0 < (mod3Layers n hn).length) :
    (mod3Layers n hn)[0]'h =
      mkLayer5 (.input (.var ⟨0, hn⟩ false)) (.input (.var ⟨0, hn⟩ true))
        (.input (.var ⟨0, hn⟩ true)) (.input (.var ⟨0, hn⟩ false)) (.input (.var ⟨0, hn⟩ true)) := rfl

private lemma mod3Layers_getElem_one (n : ℕ) (hn : 1 ≤ n) (h : 1 < (mod3Layers n hn).length) :
    (mod3Layers n hn)[1]'h =
      if h1 : 1 < n then
        mkLayer5 (.orGate {0}) (.orGate {1}) (.skewAnd 2 3)
          (.input (.var ⟨1, h1⟩ true)) (.input (.var ⟨1, h1⟩ false))
      else
        mkLayer5 (.orGate {0}) (.orGate {1}) (.skewAnd 2 3) (.orGate {0}) (.orGate {0}) := rfl

private lemma mod3StageLayers_0 (n i : ℕ) (hi : i < n) (h : 0 < (mod3StageLayers n i hi).length) :
    (mod3StageLayers n i hi)[0]'h =
      mkLayer5 (.orGate {2}) (.skewAnd 0 4) (.skewAnd 1 3) (.skewAnd 1 4) (.skewAnd 0 3) := rfl

private lemma mod3StageLayers_1 (n i : ℕ) (hi : i < n) (h : 1 < (mod3StageLayers n i hi).length) :
    (mod3StageLayers n i hi)[1]'h =
      mkLayer5 (.orGate {1, 2}) (.orGate {3, 4}) (.orGate {0})
        (.input (.var ⟨i, hi⟩ true)) (.input (.var ⟨i, hi⟩ false)) := rfl

private lemma mod3StageLayers_2 (n i : ℕ) (hi : i < n) (h : 2 < (mod3StageLayers n i hi).length) :
    (mod3StageLayers n i hi)[2]'h =
      mkLayer5 (.orGate {1}) (.skewAnd 0 4) (.skewAnd 2 3) (.skewAnd 2 4) (.skewAnd 0 3) := rfl

private lemma mod3StageLayers_3 (n i : ℕ) (hi : i < n) (h : 3 < (mod3StageLayers n i hi).length) :
    (mod3StageLayers n i hi)[3]'h =
      if hnext : i + 1 < n then
        mkLayer5 (.orGate {1, 2}) (.orGate {0}) (.orGate {3, 4})
          (.input (.var ⟨i + 1, hnext⟩ true)) (.input (.var ⟨i + 1, hnext⟩ false))
      else
        mkLayer5 (.orGate {1, 2}) (.orGate {0}) (.orGate {3, 4}) (.orGate {0}) (.orGate {0}) := rfl

/-- Direct indexing lemma for `mod3Layers` at layer `0`, `1`, and stage `k` (`0 ≤ k < n - 1`, offsets `0..3`). -/
private lemma mod3Layers_getElem_stage (n : ℕ) (hn : 1 ≤ n) (k : ℕ) (hk : k < n - 1) (off : ℕ)
    (hoff : off < 4) :
    (mod3Layers n hn)[2 + 4 * k + off]'(by rw [mod3Layers_length n hn]; omega) =
      (mod3StageLayers n (k + 1) (by omega))[off]'(by simp [mod3StageLayers]; omega) := by
  have hget_eq : ∀ {α : Type} (l₁ l₂ : List α) (h : l₁ = l₂) (idx : ℕ) (h1 : idx < l₁.length),
      l₁[idx]'h1 = l₂[idx]'(h ▸ h1) := by
    rintro α l _ rfl _ _; rfl
  have hstages : ∀ (m : ℕ) (f : Fin m → List (Fin 5 → SkewGate n 5))
      (hf : ∀ r : Fin m, (f r).length = 4)
      (k : ℕ) (hk : k < m) (off : ℕ) (hoff : off < 4),
        ((List.ofFn f).flatMap id)[4 * k + off]'(by
          have hlen : ((List.ofFn f).flatMap id).length = 4 * m := by
            rw [List.length_flatMap]
            have hm : ((List.ofFn f).map (fun a => (id a).length)) = List.replicate m 4 := by
              apply List.ext_getElem (by simp)
              intro i h1 h2; simp [hf]
            rw [hm, List.sum_replicate, smul_eq_mul, Nat.mul_comm]
          omega) = (f ⟨k, hk⟩)[off]'(by rw [hf]; exact hoff) := by
    intro m
    induction m with
    | zero => intro _ _ _ hk; omega
    | succ m ih =>
      intro f hlen k hk off hoff
      have happ : (List.ofFn f).flatMap id = f 0 ++ (List.ofFn (fun r => f r.succ)).flatMap id := by
        rw [List.ofFn_succ, List.flatMap_cons, id_eq]
      rw [hget_eq _ _ happ]
      cases k with
      | zero =>
        simp only [Nat.mul_zero, Nat.zero_add]
        rw [List.getElem_append_left (by rw [hlen 0]; exact hoff)]
        rfl
      | succ k' =>
        have hge : (f 0).length ≤ 4 * (k' + 1) + off := by rw [hlen 0]; omega
        rw [List.getElem_append_right hge]
        have hsub : 4 * (k' + 1) + off - (f 0).length = 4 * k' + off := by rw [hlen 0]; omega
        have hrec := ih (fun r => f r.succ) (fun r => hlen r.succ) k' (by omega) off hoff
        simpa [hsub] using hrec
  let f : Fin (n - 1) → List (Fin 5 → SkewGate n 5) :=
    fun r => mod3StageLayers n (r.1 + 1) (by omega)
  have hflat_map : ∀ {α β : Type} (l : List α) (g : α → List β),
      l.flatMap g = (l.map g).flatMap id := by
    intro α β l g
    induction l with
    | nil => rfl
    | cons a as ih => simp [ih]
  have hflat_eq : (((List.range (n - 1)).attach).flatMap (fun ⟨r, hr⟩ =>
      mod3StageLayers n (r + 1) (by rw [List.mem_range] at hr; omega))) =
      (List.ofFn f).flatMap id := by
    have hmap : ((List.range (n - 1)).attach).map (fun ⟨r, hr⟩ =>
        mod3StageLayers n (r + 1) (by rw [List.mem_range] at hr; omega)) = List.ofFn f := by
      apply List.ext_getElem (by simp)
      intro i h1 h2; simp [f]
    rw [hflat_map, hmap]
  have hidx : 2 + 4 * k + off = ((4 * k + off) + 1) + 1 := by omega
  have hrec := hstages (n - 1) f (fun r => by simp [f, mod3StageLayers]) k hk off hoff
  have hget : (mod3Layers n hn)[((4 * k + off) + 1) + 1]'(by rw [mod3Layers_length n hn]; omega) =
      (((List.range (n - 1)).attach).flatMap (fun ⟨r, hr⟩ =>
        mod3StageLayers n (r + 1) (by rw [List.mem_range] at hr; omega)))[4 * k + off]'(by
          rw [hflat_eq, List.length_flatMap]
          have hm : ((List.ofFn f).map (fun a => (id a).length)) = List.replicate (n - 1) 4 := by
            apply List.ext_getElem (by simp)
            intro i h1 h2; simp [f, mod3StageLayers]
          rw [hm, List.sum_replicate, smul_eq_mul, Nat.mul_comm]; omega) := rfl
  calc (mod3Layers n hn)[2 + 4 * k + off]'(by rw [mod3Layers_length n hn]; omega)
      = (mod3Layers n hn)[((4 * k + off) + 1) + 1]'(by rw [mod3Layers_length n hn]; omega) := by congr 1
    _ = _ := hget
    _ = ((List.ofFn f).flatMap id)[4 * k + off]'(by
          have hlen : ((List.ofFn f).flatMap id).length = 4 * (n - 1) := by
            rw [List.length_flatMap]
            have hm : ((List.ofFn f).map (fun a => (id a).length)) = List.replicate (n - 1) 4 := by
              apply List.ext_getElem (by simp)
              intro i h1 h2; simp [f, mod3StageLayers]
            rw [hm, List.sum_replicate, smul_eq_mul, Nat.mul_comm]
          omega) := by congr 1
    _ = _ := hrec

/-- The explicit width-`5` layered skew circuit `mod3SkewCircuit n hn` for `MOD_{3,n}` (`n ≥ 1`). -/
def mod3SkewCircuit (n : ℕ) (hn : 1 ≤ n) : SkewCircuit n 5 where
  layers := mod3Layers n hn
  hnonempty := by intro h; have := congrArg List.length h; rw [mod3Layers_length n hn] at this; simp at this; omega
  hlayer0 := by
    intro h0 j
    left
    rw [mod3Layers_getElem_zero n hn h0]
    fin_cases j <;> simp [mkLayer5]
  hskew := by
    intro t ht j a b hg
    have ht_len : t + 1 < 4 * n - 2 := by rw [mod3Layers_length n hn] at ht; exact ht
    by_cases ht0 : t = 0
    · subst ht0
      -- `t + 1 = 1`: check `layer1` vs `layer0`
      rw [mod3Layers_getElem_one n hn ht] at hg
      rw [mod3Layers_getElem_zero n hn (by rw [mod3Layers_length n hn]; omega)]
      by_cases h1 : 1 < n
      · simp only [h1, ↓reduceDIte] at hg
        fin_cases j <;> simp [mkLayer5] at hg
        rcases hg with ⟨rfl, rfl⟩; rfl
      · simp only [h1, ↓reduceDIte] at hg
        fin_cases j <;> simp [mkLayer5] at hg
        rcases hg with ⟨rfl, rfl⟩; rfl
    · -- `t ≥ 1`: decompose `t + 1 = 2 + 4 * k + off` with `k = (t - 1) / 4`, `off = (t - 1) % 4`!
      generalize hk_eq : (t - 1) / 4 = k
      generalize hoff_eq : (t - 1) % 4 = off
      have hdivmod : 4 * k + off = t - 1 := by rw [← hk_eq, ← hoff_eq]; exact Nat.div_add_mod (t - 1) 4
      have hoff : off < 4 := by rw [← hoff_eq]; exact Nat.mod_lt _ (by decide)
      have hk : k < n - 1 := by omega
      have ht1_eq : t + 1 = 2 + 4 * k + off := by omega
      have hlayer_cur := mod3Layers_getElem_stage n hn k hk off hoff
      have hg' : ((mod3StageLayers n (k + 1) (by omega))[off]'(by simp [mod3StageLayers]; omega)) j =
          .skewAnd a b := by
        rw [← hlayer_cur]; convert hg using 2; exact ht1_eq.symm
      have hoff_cases : off = 0 ∨ off = 1 ∨ off = 2 ∨ off = 3 := by omega
      rcases hoff_cases with rfl | rfl | rfl | rfl
      · -- `off = 0` (`l1` of stage `k + 1`): `b ∈ {3, 4}`, previous layer is `layer1` (if `k = 0`) or `l4` of stage `k` (if `k ≥ 1`)
        rw [mod3StageLayers_0] at hg'
        have hb34 : b = 3 ∨ b = 4 := by
          fin_cases j <;> simp [mkLayer5] at hg'
          all_goals (rcases hg' with ⟨rfl, rfl⟩; first | exact Or.inl rfl | exact Or.inr rfl)
        by_cases hk0 : k = 0
        · have ht_eq : t = 1 := by omega
          have hn1 : 1 < n := by omega
          have hprev : (mod3Layers n hn)[t]'(by rw [mod3Layers_length n hn]; omega) =
              mkLayer5 (.orGate {0}) (.orGate {1}) (.skewAnd 2 3)
                (.input (.var ⟨1, hn1⟩ true)) (.input (.var ⟨1, hn1⟩ false)) := by
            subst ht_eq
            rw [mod3Layers_getElem_one n hn (by rw [mod3Layers_length n hn]; omega)]
            simp [hn1]
          rw [hprev]
          rcases hb34 with rfl | rfl <;> rfl
        · have hk' : k - 1 < n - 1 := by omega
          have ht_eq : t = 2 + 4 * (k - 1) + 3 := by omega
          have hprev := mod3Layers_getElem_stage n hn (k - 1) hk' 3 (by decide)
          have hprev' : (mod3Layers n hn)[t]'(by rw [mod3Layers_length n hn]; omega) =
              (mod3StageLayers n ((k - 1) + 1) (by omega))[3]'(by simp [mod3StageLayers]) := by
            convert hprev using 2
          rw [hprev', mod3StageLayers_3]
          have hnext : (k - 1) + 1 + 1 < n := by omega
          simp only [hnext, ↓reduceDIte]
          rcases hb34 with rfl | rfl <;> rfl
      · -- `off = 1` (`l2`): no `.skewAnd` gates at all!
        rw [mod3StageLayers_1] at hg'
        fin_cases j <;> simp [mkLayer5] at hg'
      · -- `off = 2` (`l3` of stage `k + 1`): `b ∈ {3, 4}`, previous layer is `l2` of stage `k + 1`!
        rw [mod3StageLayers_2] at hg'
        have hb34 : b = 3 ∨ b = 4 := by
          fin_cases j <;> simp [mkLayer5] at hg'
          all_goals (rcases hg' with ⟨rfl, rfl⟩; first | exact Or.inl rfl | exact Or.inr rfl)
        have ht_eq : t = 2 + 4 * k + 1 := by omega
        have hprev := mod3Layers_getElem_stage n hn k hk 1 (by decide)
        have hprev' : (mod3Layers n hn)[t]'(by rw [mod3Layers_length n hn]; omega) =
            (mod3StageLayers n (k + 1) (by omega))[1]'(by simp [mod3StageLayers]) := by
          convert hprev using 2
        rw [hprev', mod3StageLayers_1]
        rcases hb34 with rfl | rfl <;> rfl
      · -- `off = 3` (`l4`): no `.skewAnd` gates at all!
        rw [mod3StageLayers_3] at hg'
        by_cases hnext : k + 1 + 1 < n
        · simp only [hnext, ↓reduceDIte] at hg'; fin_cases j <;> simp [mkLayer5] at hg'
        · simp only [hnext, ↓reduceDIte] at hg'; fin_cases j <;> simp [mkLayer5] at hg'

/-- **Theorem 2 (`PROOF.md` §4 — Explicit Width-`5` Skew Circuit for `MOD_{3,n}`, ALL `n ≥ 1`):**
For EVERY `n ≥ 1`, `mod3SkewCircuit n hn : SkewCircuit n 5` satisfies:
1. Exact length `4 * n - 2`;
2. **Constant-free:** no `.input .constOne` gate appears anywhere in the circuit;
3. **Fan-in `≤ 2`:** every `.orGate cs` has `1 ≤ cs.card ∧ cs.card ≤ 2` (and every `.skewAnd` has fan-in `2`);
4. **Exact semantics:** for EVERY `x : Fin n → Bool`,
   `(mod3SkewCircuit n hn).eval ⟨0, by decide⟩ x = mod3Fn x`. -/
theorem theorem2_mod3_in_sk5 (n : ℕ) (hn : 1 ≤ n) :
    (mod3SkewCircuit n hn).layers.length = 4 * n - 2 ∧
    (∀ L ∈ (mod3SkewCircuit n hn).layers, ∀ j : Fin 5, L j ≠ .input .constOne) ∧
    (∀ L ∈ (mod3SkewCircuit n hn).layers, ∀ j : Fin 5, ∀ cs, L j = .orGate cs → 1 ≤ cs.card ∧ cs.card ≤ 2) ∧
    (∀ x : Fin n → Bool, (mod3SkewCircuit n hn).eval ⟨0, by decide⟩ x = mod3Fn x) := by
  refine ⟨mod3Layers_length n hn, ?_, ?_, ?_⟩
  · -- Constant-free
    intro L hL j
    simp only [mod3SkewCircuit, mod3Layers, List.mem_cons, List.mem_flatMap, List.mem_attach,
      true_and, Subtype.exists] at hL
    rcases hL with rfl | rfl | ⟨k, hk, hLk⟩
    · fin_cases j <;> simp [mkLayer5]
    · split_ifs <;> (fin_cases j <;> simp [mkLayer5])
    · simp only [mod3StageLayers, List.mem_cons, List.not_mem_nil, or_false] at hLk
      rcases hLk with rfl | rfl | rfl | rfl
      · fin_cases j <;> simp [mkLayer5]
      · fin_cases j <;> simp [mkLayer5]
      · fin_cases j <;> simp [mkLayer5]
      · split_ifs <;> (fin_cases j <;> simp [mkLayer5])
  · -- Fan-in `1 ≤ cs.card ≤ 2` for every `.orGate`
    intro L hL j cs hcs
    simp only [mod3SkewCircuit, mod3Layers, List.mem_cons, List.mem_flatMap, List.mem_attach,
      true_and, Subtype.exists] at hL
    rcases hL with rfl | rfl | ⟨k, hk, hLk⟩
    · fin_cases j <;> simp [mkLayer5] at hcs
    · split_ifs at hcs <;> (fin_cases j <;> simp [mkLayer5] at hcs; all_goals (subst hcs; decide))
    · simp only [mod3StageLayers, List.mem_cons, List.not_mem_nil, or_false] at hLk
      rcases hLk with rfl | rfl | rfl | rfl
      · fin_cases j <;> simp [mkLayer5] at hcs; subst hcs; decide
      · fin_cases j <;> simp [mkLayer5] at hcs; all_goals (subst hcs; decide)
      · fin_cases j <;> simp [mkLayer5] at hcs; subst hcs; decide
      · split_ifs at hcs <;> (fin_cases j <;> simp [mkLayer5] at hcs; all_goals (subst hcs; decide))
  · -- Exact 1-hot mod-3 invariant by induction on `k` (`1 ≤ k ≤ n`)!
    intro x
    let C := mod3SkewCircuit n hn
    let pop : ℕ → ℕ := fun k => (Finset.univ.filter (fun i : Fin n => i.1 < k ∧ x i = true)).card
    have hpop1 : pop 1 = if x ⟨0, hn⟩ then 1 else 0 := by
      dsimp [pop]
      cases hx0 : x ⟨0, hn⟩
      · have hemp : Finset.univ.filter (fun i : Fin n => i.1 < 1 ∧ x i = true) = ∅ := by
          ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty,
            iff_false, not_and]
          intro h1 hx; have hi0 : i = ⟨0, hn⟩ := Fin.ext (by dsimp; omega); rw [hi0, hx0] at hx; exact absurd hx (by decide)
        rw [hemp]; rfl
      · have hsing : Finset.univ.filter (fun i : Fin n => i.1 < 1 ∧ x i = true) = {⟨0, hn⟩} := by
          ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton, Fin.ext_iff]
          constructor
          · intro h; omega
          · intro h; refine ⟨by omega, ?_⟩; have : i = ⟨0, hn⟩ := Fin.ext h; rwa [this]
        rw [hsing]; simp
    have hpop_succ : ∀ (k : ℕ) (hk : k < n), pop (k + 1) = pop k + if x ⟨k, hk⟩ then 1 else 0 := by
      intro k hk
      dsimp [pop]
      cases hxk : x ⟨k, hk⟩
      · simp only [Bool.false_eq_true, ↓reduceIte, Nat.add_zero]
        congr 1; ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        constructor
        · rintro ⟨h1, h2⟩
          refine ⟨?_, h2⟩
          by_contra hge
          have hik : i = ⟨k, hk⟩ := Fin.ext (by dsimp; omega)
          rw [hik, hxk] at h2; exact absurd h2 (by decide)
        · rintro ⟨h1, h2⟩; exact ⟨by omega, h2⟩
      · simp only [↓reduceIte]
        have hins : Finset.univ.filter (fun i : Fin n => i.1 < k + 1 ∧ x i = true) =
            insert ⟨k, hk⟩ (Finset.univ.filter (fun i : Fin n => i.1 < k ∧ x i = true)) := by
          ext i; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert, Fin.ext_iff]
          constructor
          · rintro ⟨h1, h2⟩
            by_cases hik : i.1 = k
            · exact Or.inl hik
            · exact Or.inr ⟨by omega, h2⟩
          · rintro (hik | ⟨h1, h2⟩)
            · refine ⟨by omega, ?_⟩; have : i = ⟨k, hk⟩ := Fin.ext hik; rwa [this]
            · exact ⟨by omega, h2⟩
        have hnotm : (⟨k, hk⟩ : Fin n) ∉ Finset.univ.filter (fun i : Fin n => i.1 < k ∧ x i = true) := by simp
        rw [hins, Finset.card_insert_of_notMem hnotm]
    -- Main induction: at layer `4 * k - 3` (`1 ≤ k ≤ n`), slots `0, 1, 2` hold the 1-hot residue `pop k % 3`,
    -- and if `k < n`, slots `3, 4` hold `(x k, ¬x k)`!
    have hinv : ∀ (k : ℕ) (hk1 : 1 ≤ k) (hkn : k ≤ n),
        let t := 4 * k - 3
        have ht : t < C.layers.length := by dsimp [t, C, mod3SkewCircuit]; rw [mod3Layers_length n hn]; omega
        let v := C.evalAt x t ht
        v 0 = decide (pop k % 3 = 0) ∧
        v 1 = decide (pop k % 3 = 1) ∧
        v 2 = decide (pop k % 3 = 2) ∧
        (∀ hklt : k < n, v 3 = x ⟨k, hklt⟩ ∧ v 4 = !(x ⟨k, hklt⟩)) := by
      intro k
      induction k with
      | zero => intro hk1; omega
      | succ k ih =>
        intro _ hkn
        cases k with
        | zero =>
          -- Base `k = 1`: layer `t = 1`!
          have hlen := mod3Layers_length n hn
          have hL0_eq : C.layers[0]'(by dsimp [C, mod3SkewCircuit]; omega) =
              mkLayer5 (.input (.var ⟨0, hn⟩ false)) (.input (.var ⟨0, hn⟩ true))
                (.input (.var ⟨0, hn⟩ true)) (.input (.var ⟨0, hn⟩ false)) (.input (.var ⟨0, hn⟩ true)) :=
            mod3Layers_getElem_zero n hn (by omega)
          have hL1_eq : C.layers[1]'(by dsimp [C, mod3SkewCircuit]; omega) =
              if h1 : 1 < n then
                mkLayer5 (.orGate {0}) (.orGate {1}) (.skewAnd 2 3)
                  (.input (.var ⟨1, h1⟩ true)) (.input (.var ⟨1, h1⟩ false))
              else
                mkLayer5 (.orGate {0}) (.orGate {1}) (.skewAnd 2 3) (.orGate {0}) (.orGate {0}) :=
            mod3Layers_getElem_one n hn (by omega)
          have hv0 : C.evalAt x 0 (by dsimp [C, mod3SkewCircuit]; omega) =
              fun j => match j with
                | ⟨0, _⟩ => !(x ⟨0, hn⟩)
                | ⟨1, _⟩ => x ⟨0, hn⟩
                | ⟨2, _⟩ => x ⟨0, hn⟩
                | ⟨3, _⟩ => !(x ⟨0, hn⟩)
                | ⟨4, _⟩ => x ⟨0, hn⟩ := by
            funext j
            rw [SkewCircuit.evalAt, hL0_eq]
            fin_cases j <;> simp [mkLayer5, SkewGate.eval, InputLit.eval]
          have hv1 : ∀ j : Fin 5, C.evalAt x 1 (by dsimp [C, mod3SkewCircuit]; omega) j =
              ((C.layers[1]'(by dsimp [C, mod3SkewCircuit]; omega)) j).eval x
                (C.evalAt x 0 (by dsimp [C, mod3SkewCircuit]; omega)) := fun _ => rfl
          refine ⟨?_, ?_, ?_, fun h1 => ?_⟩
          · rw [hv1 0, hv0, hL1_eq]; cases hx0 : x ⟨0, hn⟩ <;> by_cases h1 : 1 < n <;>
              simp [h1, mkLayer5, SkewGate.eval, hpop1, hx0]
          · rw [hv1 1, hv0, hL1_eq]; cases hx0 : x ⟨0, hn⟩ <;> by_cases h1 : 1 < n <;>
              simp [h1, mkLayer5, SkewGate.eval, hpop1, hx0]
          · rw [hv1 2, hv0, hL1_eq]; cases hx0 : x ⟨0, hn⟩ <;> by_cases h1 : 1 < n <;>
              simp [h1, mkLayer5, SkewGate.eval, hpop1, hx0]
          · constructor
            · rw [hv1 3, hL1_eq]; simp [h1, mkLayer5, SkewGate.eval, InputLit.eval]
            · rw [hv1 4, hL1_eq]; simp [h1, mkLayer5, SkewGate.eval, InputLit.eval]
        | succ k' =>
          -- Inductive step from `m = k' + 1` (layer `t0 = 4 * k' + 1`) to `m + 1 = k' + 2` (layer `t0 + 4 = 4 * k' + 5`)!
          have hm1 : 1 ≤ k' + 1 := by omega
          have hmlt : k' + 1 < n := by omega
          have hlen := mod3Layers_length n hn
          rcases ih hm1 (by omega) with ⟨hr0, hr1, hr2, h34⟩
          rcases h34 hmlt with ⟨hx3, hx4⟩
          let t0 := 4 * (k' + 1) - 3
          have ht0_eq : t0 = 4 * k' + 1 := by omega
          have ht0 : t0 < C.layers.length := by dsimp [C, mod3SkewCircuit]; omega
          have ht1 : t0 + 1 < C.layers.length := by dsimp [C, mod3SkewCircuit]; omega
          have ht2 : t0 + 2 < C.layers.length := by dsimp [C, mod3SkewCircuit]; omega
          have ht3 : t0 + 3 < C.layers.length := by dsimp [C, mod3SkewCircuit]; omega
          have ht4 : t0 + 4 < C.layers.length := by dsimp [C, mod3SkewCircuit]; omega
          -- Identify the 4 stage layers `t0 + 1, t0 + 2, t0 + 3, t0 + 4` = `mod3StageLayers n (k' + 1)`!
          have hl1 : C.layers[t0 + 1]'ht1 =
              mkLayer5 (.orGate {2}) (.skewAnd 0 4) (.skewAnd 1 3) (.skewAnd 1 4) (.skewAnd 0 3) := by
            have h := mod3Layers_getElem_stage n hn k' (by omega) 0 (by decide)
            have hidx : t0 + 1 = 2 + 4 * k' + 0 := by omega
            calc C.layers[t0 + 1]'ht1
                = (mod3Layers n hn)[2 + 4 * k' + 0]'(by rw [hlen]; omega) := by congr 1
              _ = _ := h
              _ = _ := rfl
          have hl2 : C.layers[t0 + 2]'ht2 =
              mkLayer5 (.orGate {1, 2}) (.orGate {3, 4}) (.orGate {0})
                (.input (.var ⟨k' + 1, hmlt⟩ true)) (.input (.var ⟨k' + 1, hmlt⟩ false)) := by
            have h := mod3Layers_getElem_stage n hn k' (by omega) 1 (by decide)
            have hidx : t0 + 2 = 2 + 4 * k' + 1 := by omega
            calc C.layers[t0 + 2]'ht2
                = (mod3Layers n hn)[2 + 4 * k' + 1]'(by rw [hlen]; omega) := by congr 1
              _ = _ := h
              _ = _ := rfl
          have hl3 : C.layers[t0 + 3]'ht3 =
              mkLayer5 (.orGate {1}) (.skewAnd 0 4) (.skewAnd 2 3) (.skewAnd 2 4) (.skewAnd 0 3) := by
            have h := mod3Layers_getElem_stage n hn k' (by omega) 2 (by decide)
            have hidx : t0 + 3 = 2 + 4 * k' + 2 := by omega
            calc C.layers[t0 + 3]'ht3
                = (mod3Layers n hn)[2 + 4 * k' + 2]'(by rw [hlen]; omega) := by congr 1
              _ = _ := h
              _ = _ := rfl
          have hl4 : C.layers[t0 + 4]'ht4 =
              if hnext : k' + 1 + 1 < n then
                mkLayer5 (.orGate {1, 2}) (.orGate {0}) (.orGate {3, 4})
                  (.input (.var ⟨k' + 1 + 1, hnext⟩ true)) (.input (.var ⟨k' + 1 + 1, hnext⟩ false))
              else
                mkLayer5 (.orGate {1, 2}) (.orGate {0}) (.orGate {3, 4}) (.orGate {0}) (.orGate {0}) := by
            have h := mod3Layers_getElem_stage n hn k' (by omega) 3 (by decide)
            have hidx : t0 + 4 = 2 + 4 * k' + 3 := by omega
            calc C.layers[t0 + 4]'ht4
                = (mod3Layers n hn)[2 + 4 * k' + 3]'(by rw [hlen]; omega) := by congr 1
              _ = _ := h
              _ = _ := rfl
          let v0 := C.evalAt x t0 ht0
          let v1 := C.evalAt x (t0 + 1) ht1
          let v2 := C.evalAt x (t0 + 2) ht2
          let v3 := C.evalAt x (t0 + 3) ht3
          let v4 := C.evalAt x (t0 + 4) ht4
          let r0 := v0 0; let r1 := v0 1; let r2 := v0 2
          let xi := x ⟨k' + 1, hmlt⟩
          have hx3' : v0 3 = xi := hx3
          have hx4' : v0 4 = !xi := hx4
          -- Compute `v1` from `v0`: `[r2, r0 && !xi, r1 && xi, r1 && !xi, r0 && xi]`
          have hv1_0 : v1 0 = r2 := by
            change ((C.layers[t0 + 1]'ht1) 0).eval x v0 = r2
            rw [hl1]; simp [mkLayer5, SkewGate.eval, r2]
          have hv1_1 : v1 1 = (r0 && !xi) := by
            change ((C.layers[t0 + 1]'ht1) 1).eval x v0 = _
            rw [hl1]; simp [mkLayer5, SkewGate.eval, r0, hx4']
          have hv1_2 : v1 2 = (r1 && xi) := by
            change ((C.layers[t0 + 1]'ht1) 2).eval x v0 = _
            rw [hl1]; simp [mkLayer5, SkewGate.eval, r1, hx3']
          have hv1_3 : v1 3 = (r1 && !xi) := by
            change ((C.layers[t0 + 1]'ht1) 3).eval x v0 = _
            rw [hl1]; simp [mkLayer5, SkewGate.eval, r1, hx4']
          have hv1_4 : v1 4 = (r0 && xi) := by
            change ((C.layers[t0 + 1]'ht1) 4).eval x v0 = _
            rw [hl1]; simp [mkLayer5, SkewGate.eval, r0, hx3']
          -- Compute `v2` from `v1`: `[r0', r1', r2, xi, !xi]`
          have hv2_0 : v2 0 = ((r0 && !xi) || (r1 && xi)) := by
            change ((C.layers[t0 + 2]'ht2) 0).eval x v1 = _
            rw [hl2]; simp [mkLayer5, SkewGate.eval, hv1_1, hv1_2]
          have hv2_1 : v2 1 = ((r1 && !xi) || (r0 && xi)) := by
            change ((C.layers[t0 + 2]'ht2) 1).eval x v1 = _
            rw [hl2]; simp [mkLayer5, SkewGate.eval, hv1_3, hv1_4]
          have hv2_2 : v2 2 = r2 := by
            change ((C.layers[t0 + 2]'ht2) 2).eval x v1 = _
            rw [hl2]; simp [mkLayer5, SkewGate.eval, hv1_0]
          have hv2_3 : v2 3 = xi := by
            change ((C.layers[t0 + 2]'ht2) 3).eval x v1 = _
            rw [hl2]; rfl
          have hv2_4 : v2 4 = !xi := by
            change ((C.layers[t0 + 2]'ht2) 4).eval x v1 = _
            rw [hl2]; rfl
          -- Compute `v3` from `v2`
          have hv3_0 : v3 0 = v2 1 := by
            change ((C.layers[t0 + 3]'ht3) 0).eval x v2 = _
            rw [hl3]; simp [mkLayer5, SkewGate.eval]
          have hv3_1 : v3 1 = (v2 0 && !xi) := by
            change ((C.layers[t0 + 3]'ht3) 1).eval x v2 = _
            rw [hl3]; simp [mkLayer5, SkewGate.eval, hv2_4]
          have hv3_2 : v3 2 = (r2 && xi) := by
            change ((C.layers[t0 + 3]'ht3) 2).eval x v2 = _
            rw [hl3]; simp [mkLayer5, SkewGate.eval, hv2_2, hv2_3]
          have hv3_3 : v3 3 = (r2 && !xi) := by
            change ((C.layers[t0 + 3]'ht3) 3).eval x v2 = _
            rw [hl3]; simp [mkLayer5, SkewGate.eval, hv2_2, hv2_4]
          have hv3_4 : v3 4 = (v2 0 && xi) := by
            change ((C.layers[t0 + 3]'ht3) 4).eval x v2 = _
            rw [hl3]; simp [mkLayer5, SkewGate.eval, hv2_3]
          -- Compute `v4` from `v3`
          have hv4_0 : v4 0 = ((v2 0 && !xi) || (r2 && xi)) := by
            change ((C.layers[t0 + 4]'ht4) 0).eval x v3 = _
            rw [hl4]; by_cases hnext : k' + 1 + 1 < n <;> simp [hnext, mkLayer5, SkewGate.eval, hv3_1, hv3_2]
          have hv4_1 : v4 1 = v2 1 := by
            change ((C.layers[t0 + 4]'ht4) 1).eval x v3 = _
            rw [hl4]; by_cases hnext : k' + 1 + 1 < n <;> simp [hnext, mkLayer5, SkewGate.eval, hv3_0]
          have hv4_2 : v4 2 = ((r2 && !xi) || (v2 0 && xi)) := by
            change ((C.layers[t0 + 4]'ht4) 2).eval x v3 = _
            rw [hl4]; by_cases hnext : k' + 1 + 1 < n <;> simp [hnext, mkLayer5, SkewGate.eval, hv3_3, hv3_4]
          have ht4_eq : 4 * (k' + 1 + 1) - 3 = t0 + 4 := by omega
          have hv4_eq : C.evalAt x (4 * (k' + 1 + 1) - 3) (by dsimp [C, mod3SkewCircuit]; omega) = v4 := by
            dsimp [v4]; congr 1
          dsimp only
          rw [hv4_eq]
          -- Now split on `xi : Bool` and `(pop (k' + 1)) % 3 ∈ {0, 1, 2}`!
          have hpop_step := hpop_succ (k' + 1) hmlt
          have hmod_lt : pop (k' + 1) % 3 < 3 := Nat.mod_lt _ (by decide)
          have hr0' : r0 = decide (pop (k' + 1) % 3 = 0) := hr0
          have hr1' : r1 = decide (pop (k' + 1) % 3 = 1) := hr1
          have hr2' : r2 = decide (pop (k' + 1) % 3 = 2) := hr2
          refine ⟨?_, ?_, ?_, fun hnext => ?_⟩
          · rw [hv4_0, hv2_0, hpop_step, hr0', hr1', hr2']
            dsimp only [xi]
            cases x ⟨k' + 1, hmlt⟩ <;> simp; omega
          · rw [hv4_1, hv2_1, hpop_step, hr0', hr1']
            dsimp only [xi]
            cases x ⟨k' + 1, hmlt⟩ <;> simp; omega
          · rw [hv4_2, hv2_0, hpop_step, hr0', hr1', hr2']
            dsimp only [xi]
            cases x ⟨k' + 1, hmlt⟩ <;> simp; omega
          · constructor
            · simp only [v4, SkewCircuit.evalAt, hl4, hnext, ↓reduceDIte, mkLayer5, SkewGate.eval, InputLit.eval]
            · simp only [v4, SkewCircuit.evalAt, hl4, hnext, ↓reduceDIte, mkLayer5, SkewGate.eval, InputLit.eval]
    -- Apply `hinv` at `k = n`!
    rcases hinv n hn le_rfl with ⟨hfinal, _, _, _⟩
    have hpop_all : pop n = (Finset.univ.filter (fun i : Fin n => x i = true)).card := by
      dsimp [pop]; congr 1; ext i; simp
    have ht_last : 4 * n - 3 = C.layers.length - 1 := by
      dsimp [C, mod3SkewCircuit]; rw [mod3Layers_length n hn]; omega
    unfold SkewCircuit.eval mod3Fn
    rw [← hpop_all, ← hfinal]
    congr 1
    exact ht_last.symm

/-! ### Anti-Vacuity Concrete Sanity Checks (`XOR_2 ∈ SK^4` and `MOD_{3,n}` for `n = 1..4`) -/

/-- Explicit width-`4`, length-`3`, constant-free skew circuit computing `XOR_2(x_0, x_1)`
(anti-vacuity witness showing `SkewCircuit n 4` is genuinely rich and non-trivial). -/
def xor2SkewCircuit : SkewCircuit 2 4 where
  layers :=
    [ fun j => match j with
        | ⟨0, _⟩ => .input (.var 0 true)
        | ⟨1, _⟩ => .input (.var 0 false)
        | ⟨2, _⟩ => .input (.var 1 true)
        | ⟨3, _⟩ => .input (.var 1 false),
      fun j => match j with
        | ⟨0, _⟩ => .skewAnd 0 3
        | ⟨1, _⟩ => .skewAnd 1 2
        | ⟨2, _⟩ => .orGate ∅
        | ⟨3, _⟩ => .orGate ∅,
      fun j => match j with
        | ⟨0, _⟩ => .orGate {0, 1}
        | ⟨1, _⟩ => .orGate ∅
        | ⟨2, _⟩ => .orGate ∅
        | ⟨3, _⟩ => .orGate ∅ ]
  hnonempty := by decide
  hlayer0 := by intro _ j; left; fin_cases j <;> simp
  hskew := by
    intro t ht j a b h
    have ht0 : t = 0 ∨ t = 1 := by simp at ht; omega
    rcases ht0 with rfl | rfl
    · fin_cases j <;> simp at h
      · rcases h with ⟨rfl, rfl⟩; rfl
      · rcases h with ⟨rfl, rfl⟩; rfl
    · fin_cases j <;> simp at h

theorem xor2_in_sk4_sanity :
    ∀ x : Fin 2 → Bool, xor2SkewCircuit.eval ⟨0, by decide⟩ x = xor (x 0) (x 1) := by
  intro x
  cases hx0 : x 0 <;> cases hx1 : x 1 <;>
    simp [xor2SkewCircuit, SkewCircuit.eval, SkewCircuit.evalAt, SkewGate.eval, InputLit.eval, hx0, hx1]

/-- Concrete small-`n` anti-vacuity verification of `mod3SkewCircuit` for `n = 1, 2, 3, 4`. -/
theorem mod3_small_n_sanity :
    (mod3SkewCircuit 1 (by decide)).layers.length = 2 ∧
    (mod3SkewCircuit 2 (by decide)).layers.length = 6 ∧
    (mod3SkewCircuit 3 (by decide)).layers.length = 10 ∧
    (mod3SkewCircuit 4 (by decide)).layers.length = 14 ∧
    (∀ x : Fin 1 → Bool, (mod3SkewCircuit 1 (by decide)).eval ⟨0, by decide⟩ x = mod3Fn x) ∧
    (∀ x : Fin 2 → Bool, (mod3SkewCircuit 2 (by decide)).eval ⟨0, by decide⟩ x = mod3Fn x) ∧
    (∀ x : Fin 3 → Bool, (mod3SkewCircuit 3 (by decide)).eval ⟨0, by decide⟩ x = mod3Fn x) ∧
    (∀ x : Fin 4 → Bool, (mod3SkewCircuit 4 (by decide)).eval ⟨0, by decide⟩ x = mod3Fn x) :=
  ⟨(theorem2_mod3_in_sk5 1 (by decide)).1,
   (theorem2_mod3_in_sk5 2 (by decide)).1,
   (theorem2_mod3_in_sk5 3 (by decide)).1,
   (theorem2_mod3_in_sk5 4 (by decide)).1,
   (theorem2_mod3_in_sk5 1 (by decide)).2.2.2,
   (theorem2_mod3_in_sk5 2 (by decide)).2.2.2,
   (theorem2_mod3_in_sk5 3 (by decide)).2.2.2,
   (theorem2_mod3_in_sk5 4 (by decide)).2.2.2⟩

end Theorem2Mod3InSK5

/-! ## Axiom Verification (`#print axioms` on EVERY Main Theorem) -/

#print axioms lemma2_mul_isPermMat_iff
#print axioms card_NMonoid3
#print axioms card_AffIdealOne3
#print axioms lemma3_1_proj_injective
#print axioms lemma3_2_faithful_action_on_joinIrred
#print axioms lemma3_3_antichain_idempotent
#print axioms lemma3_4_ideal_subgroup_embeds_nonTransitive
#print axioms lemma3_N3_subgroups_order_le_two
#print axioms lemma3_I3_subgroups_order_le_two
#print axioms lemma3_N5_subgroups_solvable_2_3
#print axioms lemma3_I5_subgroups_solvable_2_3
#print axioms lemma3_sharpness_witnesses
#print axioms lemma1_affine_representation
#print axioms lemma4_run_collapse_eq
#print axioms lemma4_ac0_circuit
#print axioms barrington_therien_cascade_sim
#print axioms theorem1_sk4_algebraic_collapse
#print axioms theorem1_sk4_in_ac02_of_cascade
#print axioms theorem2_mod3_in_sk5
#print axioms theorem3_sk5_sk6_solvable_collapse
#print axioms theorem3_sk5_sk6_in_acc06_of_cascade
#print axioms xor2_in_sk4_sanity
#print axioms mod3_small_n_sanity

end OpenMath.Balaji2014SkewCircuits
