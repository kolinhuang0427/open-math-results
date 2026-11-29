import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card
import Mathlib.Order.Lattice.Nat
import Mathlib.Algebra.Field.Rat
import Mathlib.Algebra.Order.Ring.Rat
import Mathlib.Algebra.Order.Archimedean.Basic
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push

open scoped Matrix

/-!
# Sharpness of Pálvölgyi's 3/2 Protocol-Tree Leaf-Balance Bound (2005/2010)

This file provides a complete, self-contained Lean 4 formalization resolving Dömötör Pálvölgyi's
open question from *Communication Complexity* (2005 ELTE MSc thesis, `arXiv:1007.1841v1`,
`szakdolgozat.tex`, Section 1.3, line 458):

> *"However, it still remains an open question whether the `3/2` can be improved or not.
> Even `C^P_0(f)/C^P_1(f) → 1` as `C^P(f) → ∞` is possible, but we do not think that is likely."*

## Main Results

1. **Deterministic Protocol Trees & Leaf-Count Partition Numbers (`§1`):**
   Exact formalization of deterministic two-party communication protocol trees (`Protocol X Y`),
   leaf counts (`leaves`, `zeroLeaves`, `oneLeaves`), and partition numbers `CP`, `CP0`, `CP1`,
   along with pullback invariance under surjections and `0`/`1`-swap under Boolean complement.

2. **Matrix `W_m` and Explicit Protocol Upper Bounds (`§2–§3`):**
   For every `m ≥ 2`, we construct the symmetric `3m × 3m` Boolean matrix `W m : RowIdx m → ColIdx m → Bool`
   and an explicit deterministic protocol tree (`protoW`) with `3m` zero-leaves and `2m` one-leaves
   (`prop3_upper_bounds`: `CP0 (W m) ≤ 3 * m`, `CP1 (W m) ≤ 2 * m`, `CP (W m) ≤ 5 * m`).

3. **Exact `ℚ`-Ranks and Lower Bound `C^P_1(W_m) = 2m` (`§4`):**
   - `lemma4_rank_Wmat`: `rank_ℚ(W_m) = 2m`.
   - `lemma4_CP1`: `CP1 (W m) = 2 * m`.
   - `lemma5_rank_WbarMat`: `rank_ℚ(W̄_m) ≥ 2m + 1`.

4. **Subadditive Protocol-Tree Potential `Ψ` and Lower Bound `C^P_0(W_m) = 3m` (`§5`):**
   - `lemma6_psi_symm`, `lemma6_psi_one_rect`, `lemma6_psi_zero_rect`: symmetry and leaf values of `Ψ`.
   - `lemma7_psi_subadd_row`, `lemma7_psi_subadd_col`: subadditivity of `Ψ` under disjoint row
     and column partitions via Grassmann's dimension formula and explicit linear independence
     across all three cases (including Subcases 3a, 3b, 3c).
   - `theorem1_Wm`: `CP0 (W m) = 3 * m`, `CP1 (W m) = 2 * m`, `CP (W m) = 5 * m`, and
     `(CP0 (W m) : ℚ) / (CP1 (W m) : ℚ) = 3 / 2`.

5. **Boolean Cube Domain `{0,1}ⁿ × {0,1}ⁿ`, Complement, and `3/2` Sharpness (`§6`):**
   - `theorem1_fn`: for every `n ≥ 3` and `m := 2 ^ n / 3 ≥ 2`, the padded function
     `f_n n hn : (Fin n → Bool) → (Fin n → Bool) → Bool` satisfies `CP0 = 3m`, `CP1 = 2m`,
     `CP = 5m`, ratio `3/2`, and its complement `f_n_comp` swaps `CP0` and `CP1`.
   - `corollary2_no_improvement_CP0`, `corollary2_no_improvement_CP1`,
     `corollary2_not_tendsto_one`: the constant `3/2` cannot be improved multiplicatively or
     additively even as `C^P(f) → ∞` on `{0,1}ⁿ × {0,1}ⁿ`, refuting `C^P_0(f)/C^P_1(f) → 1`.
-/

namespace OpenMath.PalvolgyiLeafBalance

/-! ## Section 1: Deterministic Protocol Trees and Leaf-Count Partition Numbers -/

/-- A deterministic two-party communication protocol tree over inputs `X × Y` with Boolean output
(`szakdolgozat.tex`, line 144). At an `alice` node, `g x = true` follows the left branch and
`g x = false` follows the right branch (likewise `h y` at a `bob` node). -/
inductive Protocol (X Y : Type*) where
  | leaf (b : Bool) : Protocol X Y
  | alice (g : X → Bool) (left right : Protocol X Y) : Protocol X Y
  | bob (h : Y → Bool) (left right : Protocol X Y) : Protocol X Y

/-- Evaluate a deterministic protocol tree on input pair `(x, y)`. -/
def Protocol.eval {X Y : Type*} : Protocol X Y → X → Y → Bool
  | .leaf b, _, _ => b
  | .alice g l r, x, y => if g x then l.eval x y else r.eval x y
  | .bob h l r, x, y => if h y then l.eval x y else r.eval x y

/-- Total number of leaves in a protocol tree. -/
def Protocol.leaves {X Y : Type*} : Protocol X Y → ℕ
  | .leaf _ => 1
  | .alice _ l r => l.leaves + r.leaves
  | .bob _ l r => l.leaves + r.leaves

/-- Number of `0`-leaves (`false`-labeled leaves) in a protocol tree. -/
def Protocol.zeroLeaves {X Y : Type*} : Protocol X Y → ℕ
  | .leaf false => 1
  | .leaf true => 0
  | .alice _ l r => l.zeroLeaves + r.zeroLeaves
  | .bob _ l r => l.zeroLeaves + r.zeroLeaves

/-- Number of `1`-leaves (`true`-labeled leaves) in a protocol tree. -/
def Protocol.oneLeaves {X Y : Type*} : Protocol X Y → ℕ
  | .leaf false => 0
  | .leaf true => 1
  | .alice _ l r => l.oneLeaves + r.oneLeaves
  | .bob _ l r => l.oneLeaves + r.oneLeaves

lemma Protocol.leaves_eq_add {X Y : Type*} (T : Protocol X Y) :
    T.leaves = T.zeroLeaves + T.oneLeaves := by
  induction T with
  | leaf b => cases b <;> rfl
  | alice _ l r ihl ihr => simp only [Protocol.leaves, Protocol.zeroLeaves, Protocol.oneLeaves]; omega
  | bob _ l r ihl ihr => simp only [Protocol.leaves, Protocol.zeroLeaves, Protocol.oneLeaves]; omega

/-- Predicate asserting that protocol tree `T` computes `f : X → Y → Bool`. -/
def Protocol.Computes {X Y : Type*} (T : Protocol X Y) (f : X → Y → Bool) : Prop :=
  ∀ x y, T.eval x y = f x y

/-- Protocol partition number `C^P(f)`: minimum total number of leaves in a protocol computing `f`. -/
noncomputable def CP {X Y : Type*} (f : X → Y → Bool) : ℕ :=
  sInf { k : ℕ | ∃ T : Protocol X Y, T.Computes f ∧ T.leaves = k }

/-- Protocol `0`-partition number `C^P_0(f)`: minimum number of `0`-leaves. -/
noncomputable def CP0 {X Y : Type*} (f : X → Y → Bool) : ℕ :=
  sInf { k : ℕ | ∃ T : Protocol X Y, T.Computes f ∧ T.zeroLeaves = k }

/-- Protocol `1`-partition number `C^P_1(f)`: minimum number of `1`-leaves. -/
noncomputable def CP1 {X Y : Type*} (f : X → Y → Bool) : ℕ :=
  sInf { k : ℕ | ∃ T : Protocol X Y, T.Computes f ∧ T.oneLeaves = k }

lemma CP_le {X Y : Type*} {f : X → Y → Bool} (T : Protocol X Y) (hT : T.Computes f) :
    CP f ≤ T.leaves :=
  Nat.sInf_le ⟨T, hT, rfl⟩

lemma CP0_le {X Y : Type*} {f : X → Y → Bool} (T : Protocol X Y) (hT : T.Computes f) :
    CP0 f ≤ T.zeroLeaves :=
  Nat.sInf_le ⟨T, hT, rfl⟩

lemma CP1_le {X Y : Type*} {f : X → Y → Bool} (T : Protocol X Y) (hT : T.Computes f) :
    CP1 f ≤ T.oneLeaves :=
  Nat.sInf_le ⟨T, hT, rfl⟩

lemma le_CP {X Y : Type*} {f : X → Y → Bool} {k : ℕ}
    (hex : ∃ T : Protocol X Y, T.Computes f)
    (hlb : ∀ T : Protocol X Y, T.Computes f → k ≤ T.leaves) : k ≤ CP f := by
  obtain ⟨T₀, hT₀⟩ := hex
  exact le_csInf ⟨T₀.leaves, T₀, hT₀, rfl⟩ (by rintro _ ⟨T, hT, rfl⟩; exact hlb T hT)

lemma le_CP0 {X Y : Type*} {f : X → Y → Bool} {k : ℕ}
    (hex : ∃ T : Protocol X Y, T.Computes f)
    (hlb : ∀ T : Protocol X Y, T.Computes f → k ≤ T.zeroLeaves) : k ≤ CP0 f := by
  obtain ⟨T₀, hT₀⟩ := hex
  exact le_csInf ⟨T₀.zeroLeaves, T₀, hT₀, rfl⟩ (by rintro _ ⟨T, hT, rfl⟩; exact hlb T hT)

lemma le_CP1 {X Y : Type*} {f : X → Y → Bool} {k : ℕ}
    (hex : ∃ T : Protocol X Y, T.Computes f)
    (hlb : ∀ T : Protocol X Y, T.Computes f → k ≤ T.oneLeaves) : k ≤ CP1 f := by
  obtain ⟨T₀, hT₀⟩ := hex
  exact le_csInf ⟨T₀.oneLeaves, T₀, hT₀, rfl⟩ (by rintro _ ⟨T, hT, rfl⟩; exact hlb T hT)

lemma CP0_add_CP1_le_CP {X Y : Type*} {f : X → Y → Bool}
    (hex : ∃ T : Protocol X Y, T.Computes f) : CP0 f + CP1 f ≤ CP f := by
  obtain ⟨T₀, hT₀⟩ := hex
  have hmem : CP f ∈ { k : ℕ | ∃ T : Protocol X Y, T.Computes f ∧ T.leaves = k } :=
    Nat.sInf_mem ⟨T₀.leaves, T₀, hT₀, rfl⟩
  rcases hmem with ⟨T, hT, hleaves⟩
  have h0 : CP0 f ≤ T.zeroLeaves := CP0_le T hT
  have h1 : CP1 f ≤ T.oneLeaves := CP1_le T hT
  have hsum := T.leaves_eq_add
  omega

/-- Pull back a protocol tree along maps `πX : X' → X` and `πY : Y' → Y`. -/
def Protocol.pullback {X Y X' Y' : Type*} (πX : X' → X) (πY : Y' → Y) :
    Protocol X Y → Protocol X' Y'
  | .leaf b => .leaf b
  | .alice g l r => .alice (g ∘ πX) (l.pullback πX πY) (r.pullback πX πY)
  | .bob h l r => .bob (h ∘ πY) (l.pullback πX πY) (r.pullback πX πY)

lemma Protocol.eval_pullback {X Y X' Y' : Type*} (πX : X' → X) (πY : Y' → Y)
    (T : Protocol X Y) (x' : X') (y' : Y') :
    (T.pullback πX πY).eval x' y' = T.eval (πX x') (πY y') := by
  induction T with
  | leaf b => rfl
  | alice g l r ihl ihr => simp [Protocol.pullback, Protocol.eval, ihl, ihr]
  | bob h l r ihl ihr => simp [Protocol.pullback, Protocol.eval, ihl, ihr]

lemma Protocol.leaves_pullback {X Y X' Y' : Type*} (πX : X' → X) (πY : Y' → Y)
    (T : Protocol X Y) : (T.pullback πX πY).leaves = T.leaves := by
  induction T with
  | leaf _ => rfl
  | alice _ _ _ ihl ihr => simp [Protocol.pullback, Protocol.leaves, ihl, ihr]
  | bob _ _ _ ihl ihr => simp [Protocol.pullback, Protocol.leaves, ihl, ihr]

lemma Protocol.zeroLeaves_pullback {X Y X' Y' : Type*} (πX : X' → X) (πY : Y' → Y)
    (T : Protocol X Y) : (T.pullback πX πY).zeroLeaves = T.zeroLeaves := by
  induction T with
  | leaf b => cases b <;> rfl
  | alice _ _ _ ihl ihr => simp [Protocol.pullback, Protocol.zeroLeaves, ihl, ihr]
  | bob _ _ _ ihl ihr => simp [Protocol.pullback, Protocol.zeroLeaves, ihl, ihr]

lemma Protocol.oneLeaves_pullback {X Y X' Y' : Type*} (πX : X' → X) (πY : Y' → Y)
    (T : Protocol X Y) : (T.pullback πX πY).oneLeaves = T.oneLeaves := by
  induction T with
  | leaf b => cases b <;> rfl
  | alice _ _ _ ihl ihr => simp [Protocol.pullback, Protocol.oneLeaves, ihl, ihr]
  | bob _ _ _ ihl ihr => simp [Protocol.pullback, Protocol.oneLeaves, ihl, ihr]

/-- Pullback along maps admitting right inverses (i.e. surjections) preserves `CP`, `CP0`, `CP1`. -/
lemma CP_pullback_eq {X Y X' Y' : Type*} (f : X → Y → Bool)
    (πX : X' → X) (πY : Y' → Y) (σX : X → X') (σY : Y → Y')
    (hX : ∀ x, πX (σX x) = x) (hY : ∀ y, πY (σY y) = y) :
    let f' : X' → Y' → Bool := fun x' y' => f (πX x') (πY y')
    CP f' = CP f ∧ CP0 f' = CP0 f ∧ CP1 f' = CP1 f := by
  intro f'
  have hsetL : { k | ∃ T : Protocol X' Y', T.Computes f' ∧ T.leaves = k } =
      { k | ∃ T : Protocol X Y, T.Computes f ∧ T.leaves = k } := by
    ext k; constructor
    · rintro ⟨T, hT, rfl⟩
      refine ⟨T.pullback σX σY, fun x y => ?_, T.leaves_pullback σX σY⟩
      rw [Protocol.eval_pullback, hT, show f' (σX x) (σY y) = f x y by simp [f', hX, hY]]
    · rintro ⟨T, hT, rfl⟩
      refine ⟨T.pullback πX πY, fun x' y' => ?_, T.leaves_pullback πX πY⟩
      rw [Protocol.eval_pullback, hT]
  have hset0 : { k | ∃ T : Protocol X' Y', T.Computes f' ∧ T.zeroLeaves = k } =
      { k | ∃ T : Protocol X Y, T.Computes f ∧ T.zeroLeaves = k } := by
    ext k; constructor
    · rintro ⟨T, hT, rfl⟩
      refine ⟨T.pullback σX σY, fun x y => ?_, T.zeroLeaves_pullback σX σY⟩
      rw [Protocol.eval_pullback, hT, show f' (σX x) (σY y) = f x y by simp [f', hX, hY]]
    · rintro ⟨T, hT, rfl⟩
      refine ⟨T.pullback πX πY, fun x' y' => ?_, T.zeroLeaves_pullback πX πY⟩
      rw [Protocol.eval_pullback, hT]
  have hset1 : { k | ∃ T : Protocol X' Y', T.Computes f' ∧ T.oneLeaves = k } =
      { k | ∃ T : Protocol X Y, T.Computes f ∧ T.oneLeaves = k } := by
    ext k; constructor
    · rintro ⟨T, hT, rfl⟩
      refine ⟨T.pullback σX σY, fun x y => ?_, T.oneLeaves_pullback σX σY⟩
      rw [Protocol.eval_pullback, hT, show f' (σX x) (σY y) = f x y by simp [f', hX, hY]]
    · rintro ⟨T, hT, rfl⟩
      refine ⟨T.pullback πX πY, fun x' y' => ?_, T.oneLeaves_pullback πX πY⟩
      rw [Protocol.eval_pullback, hT]
  exact ⟨congrArg sInf hsetL, congrArg sInf hset0, congrArg sInf hset1⟩

/-- Negate all leaf labels of a protocol tree. -/
def Protocol.neg {X Y : Type*} : Protocol X Y → Protocol X Y
  | .leaf b => .leaf (!b)
  | .alice g l r => .alice g l.neg r.neg
  | .bob h l r => .bob h l.neg r.neg

lemma Protocol.eval_neg {X Y : Type*} (T : Protocol X Y) (x : X) (y : Y) :
    T.neg.eval x y = !(T.eval x y) := by
  induction T with
  | leaf _ => rfl
  | alice g l r ihl ihr =>
    simp only [Protocol.neg, Protocol.eval]
    split_ifs <;> assumption
  | bob h l r ihl ihr =>
    simp only [Protocol.neg, Protocol.eval]
    split_ifs <;> assumption

lemma Protocol.leaves_neg {X Y : Type*} (T : Protocol X Y) : T.neg.leaves = T.leaves := by
  induction T with
  | leaf _ => rfl
  | alice _ _ _ ihl ihr => simp [Protocol.neg, Protocol.leaves, ihl, ihr]
  | bob _ _ _ ihl ihr => simp [Protocol.neg, Protocol.leaves, ihl, ihr]

lemma Protocol.zeroLeaves_neg {X Y : Type*} (T : Protocol X Y) :
    T.neg.zeroLeaves = T.oneLeaves := by
  induction T with
  | leaf b => cases b <;> rfl
  | alice _ _ _ ihl ihr => simp [Protocol.neg, Protocol.zeroLeaves, Protocol.oneLeaves, ihl, ihr]
  | bob _ _ _ ihl ihr => simp [Protocol.neg, Protocol.zeroLeaves, Protocol.oneLeaves, ihl, ihr]

lemma Protocol.oneLeaves_neg {X Y : Type*} (T : Protocol X Y) :
    T.neg.oneLeaves = T.zeroLeaves := by
  induction T with
  | leaf b => cases b <;> rfl
  | alice _ _ _ ihl ihr => simp [Protocol.neg, Protocol.zeroLeaves, Protocol.oneLeaves, ihl, ihr]
  | bob _ _ _ ihl ihr => simp [Protocol.neg, Protocol.zeroLeaves, Protocol.oneLeaves, ihl, ihr]

/-- Boolean complement preserves `CP` and swaps `CP0` with `CP1`. -/
lemma CP_comp_eq {X Y : Type*} (f : X → Y → Bool) :
    let fbar : X → Y → Bool := fun x y => !(f x y)
    CP fbar = CP f ∧ CP0 fbar = CP1 f ∧ CP1 fbar = CP0 f := by
  intro fbar
  have hneg : ∀ T : Protocol X Y, T.Computes fbar ↔ T.neg.Computes f := by
    intro T; constructor
    · intro hT x y; rw [Protocol.eval_neg, hT]; simp [fbar]
    · intro hT x y
      have := hT x y
      rw [Protocol.eval_neg] at this
      cases h : T.eval x y <;> simp [h, fbar] at this ⊢ <;> exact this
  have hsetL : { k | ∃ T : Protocol X Y, T.Computes fbar ∧ T.leaves = k } =
      { k | ∃ T : Protocol X Y, T.Computes f ∧ T.leaves = k } := by
    ext k; constructor
    · rintro ⟨T, hT, rfl⟩; exact ⟨T.neg, (hneg T).mp hT, T.leaves_neg⟩
    · rintro ⟨T, hT, rfl⟩
      refine ⟨T.neg, fun x y => by rw [Protocol.eval_neg, hT], T.leaves_neg⟩
  have hset0 : { k | ∃ T : Protocol X Y, T.Computes fbar ∧ T.zeroLeaves = k } =
      { k | ∃ T : Protocol X Y, T.Computes f ∧ T.oneLeaves = k } := by
    ext k; constructor
    · rintro ⟨T, hT, rfl⟩; exact ⟨T.neg, (hneg T).mp hT, T.oneLeaves_neg⟩
    · rintro ⟨T, hT, rfl⟩
      refine ⟨T.neg, fun x y => by rw [Protocol.eval_neg, hT], T.zeroLeaves_neg⟩
  have hset1 : { k | ∃ T : Protocol X Y, T.Computes fbar ∧ T.oneLeaves = k } =
      { k | ∃ T : Protocol X Y, T.Computes f ∧ T.zeroLeaves = k } := by
    ext k; constructor
    · rintro ⟨T, hT, rfl⟩; exact ⟨T.neg, (hneg T).mp hT, T.zeroLeaves_neg⟩
    · rintro ⟨T, hT, rfl⟩
      refine ⟨T.neg, fun x y => by rw [Protocol.eval_neg, hT], T.oneLeaves_neg⟩
  exact ⟨congrArg sInf hsetL, congrArg sInf hset0, congrArg sInf hset1⟩

/-! ## Section 2: Submatrix Rank, Row Spaces, and Grassmann Identities over `ℚ` -/

section SubmatrixRank

variable {α β : Type*}

/-- Submatrix of `M : Matrix α β ℚ` restricted to row finset `R` and column finset `C`. -/
def subMat (M : Matrix α β ℚ) (R : Finset α) (C : Finset β) : Matrix R C ℚ :=
  M.submatrix Subtype.val Subtype.val

/-- Rational rank of the submatrix `M[R × C]`. -/
noncomputable def subRank (M : Matrix α β ℚ) (R : Finset α) (C : Finset β) : ℕ :=
  (subMat M R C).rank

/-- Row space of `M[R × C]` as a `ℚ`-submodule of `C → ℚ`. -/
def rowSpaceSub (M : Matrix α β ℚ) (R : Finset α) (C : Finset β) : Submodule ℚ (C → ℚ) :=
  Submodule.span ℚ (Set.range (subMat M R C))

lemma subRank_eq_finrank_rowSpaceSub (M : Matrix α β ℚ) (R : Finset α) (C : Finset β) :
    subRank M R C = Module.finrank ℚ (rowSpaceSub M R C) :=
  Matrix.rank_eq_finrank_span_row (subMat M R C)

lemma row_mem_rowSpaceSub (M : Matrix α β ℚ) {R : Finset α} {C : Finset β}
    {x : α} (hx : x ∈ R) :
    (fun y : C => M x y.val) ∈ rowSpaceSub M R C :=
  Submodule.subset_span ⟨⟨x, hx⟩, rfl⟩

lemma rowSpaceSub_union [DecidableEq α] (M : Matrix α β ℚ) (R₁ R₂ : Finset α) (C : Finset β) :
    rowSpaceSub M (R₁ ∪ R₂) C = rowSpaceSub M R₁ C ⊔ rowSpaceSub M R₂ C := by
  unfold rowSpaceSub
  rw [← Submodule.span_union]
  congr 1
  ext v
  simp only [Set.mem_union]
  constructor
  · rintro ⟨⟨x, hx⟩, rfl⟩
    rcases Finset.mem_union.mp hx with hx₁ | hx₂
    · exact Or.inl ⟨⟨x, hx₁⟩, rfl⟩
    · exact Or.inr ⟨⟨x, hx₂⟩, rfl⟩
  · rintro (⟨⟨x, hx₁⟩, rfl⟩ | ⟨⟨x, hx₂⟩, rfl⟩)
    · exact ⟨⟨x, Finset.mem_union_left R₂ hx₁⟩, rfl⟩
    · exact ⟨⟨x, Finset.mem_union_right R₁ hx₂⟩, rfl⟩

/-- Grassmann's dimension formula for row unions of submatrices. -/
lemma subRank_union_add_inf [DecidableEq α] (M : Matrix α β ℚ) (R₁ R₂ : Finset α) (C : Finset β) :
    subRank M (R₁ ∪ R₂) C +
      Module.finrank ℚ (rowSpaceSub M R₁ C ⊓ rowSpaceSub M R₂ C : Submodule ℚ (C → ℚ)) =
    subRank M R₁ C + subRank M R₂ C := by
  rw [subRank_eq_finrank_rowSpaceSub, subRank_eq_finrank_rowSpaceSub,
      subRank_eq_finrank_rowSpaceSub, rowSpaceSub_union]
  exact Submodule.finrank_sup_add_finrank_inf_eq (rowSpaceSub M R₁ C) (rowSpaceSub M R₂ C)

lemma subRank_union_le_add_row [DecidableEq α] (M : Matrix α β ℚ) (R₁ R₂ : Finset α) (C : Finset β) :
    subRank M (R₁ ∪ R₂) C ≤ subRank M R₁ C + subRank M R₂ C := by
  have h := subRank_union_add_inf M R₁ R₂ C
  omega

lemma subRank_transpose (M : Matrix α β ℚ) (R : Finset α) (C : Finset β) :
    subRank Mᵀ C R = subRank M R C := by
  unfold subRank
  have h : subMat Mᵀ C R = (subMat M R C)ᵀ := rfl
  rw [h, Matrix.rank_transpose]

lemma subRank_union_le_add_col [DecidableEq β] (M : Matrix α β ℚ) (R : Finset α) (C₁ C₂ : Finset β) :
    subRank M R (C₁ ∪ C₂) ≤ subRank M R C₁ + subRank M R C₂ := by
  rw [← subRank_transpose M R (C₁ ∪ C₂), ← subRank_transpose M R C₁, ← subRank_transpose M R C₂]
  exact subRank_union_le_add_row Mᵀ C₁ C₂ R

/-- Reindexing rows and columns of a matrix by equivalences preserves its `ℚ`-rank. -/
lemma matrix_rank_reindex {R₁ C₁ R₂ C₂ : Type*} [Fintype R₁] [Fintype C₁]
    [Fintype R₂] [Fintype C₂] (A : Matrix R₁ C₁ ℚ) (B : Matrix R₂ C₂ ℚ)
    (eR : R₁ ≃ R₂) (eC : C₁ ≃ C₂) (hAB : ∀ r c, A r c = B (eR r) (eC c)) :
    A.rank = B.rank := by
  rw [Matrix.rank_eq_finrank_span_row, Matrix.rank_eq_finrank_span_row]
  let L : (C₁ → ℚ) ≃ₗ[ℚ] (C₂ → ℚ) :=
    { toFun := fun v c₂ => v (eC.symm c₂)
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl
      invFun := fun w c₁ => w (eC c₁)
      left_inv := fun v => by funext c₁; simp
      right_inv := fun w => by funext c₂; simp }
  have hmap : Submodule.map L.toLinearMap (Submodule.span ℚ (Set.range A.row)) =
      Submodule.span ℚ (Set.range B.row) := by
    rw [Submodule.map_span]
    congr 1
    ext w
    simp only [Set.mem_image, Set.mem_range]
    constructor
    · rintro ⟨_, ⟨r, rfl⟩, rfl⟩
      refine ⟨eR r, ?_⟩
      funext c₂
      change B (eR r) c₂ = A r (eC.symm c₂)
      rw [hAB r (eC.symm c₂), Equiv.apply_symm_apply]
    · rintro ⟨r₂, rfl⟩
      refine ⟨A.row (eR.symm r₂), ⟨eR.symm r₂, rfl⟩, ?_⟩
      funext c₂
      change A (eR.symm r₂) (eC.symm c₂) = B r₂ c₂
      rw [hAB, Equiv.apply_symm_apply, Equiv.apply_symm_apply]
  rw [← hmap, LinearEquiv.finrank_map_eq]

/-- A linearly independent family inside a finite-dimensional submodule lower-bounds its `finrank`. -/
lemma card_le_finrank_of_linearIndependent {ι V : Type*} [Fintype ι] [AddCommGroup V]
    [Module ℚ V] [Module.Finite ℚ V] {S : Submodule ℚ V} {v : ι → V}
    (hv_mem : ∀ i, v i ∈ S) (hv_ind : LinearIndependent ℚ v) :
    Fintype.card ι ≤ Module.finrank ℚ S := by
  have hle : Submodule.span ℚ (Set.range v) ≤ S :=
    Submodule.span_le.mpr (by rintro _ ⟨i, rfl⟩; exact hv_mem i)
  have hcard : Module.finrank ℚ (Submodule.span ℚ (Set.range v)) = Fintype.card ι :=
    finrank_span_eq_card hv_ind
  rw [← hcard]
  exact Submodule.finrank_mono hle

/-- If an `ι × ι` submatrix of `M` has trivial right kernel, then `|ι| ≤ subRank M univ univ`. -/
lemma card_le_subRank_of_submatrix_ker [Fintype α] [Fintype β] {ι : Type*} [Fintype ι]
    (M : Matrix α β ℚ) (ιR : ι → α) (ιC : ι → β)
    (hker : ∀ g : ι → ℚ, (∀ i : ι, ∑ j : ι, M (ιR i) (ιC j) * g j = 0) → ∀ j : ι, g j = 0) :
    Fintype.card ι ≤ subRank M Finset.univ Finset.univ := by
  rw [← subRank_transpose, subRank_eq_finrank_rowSpaceSub]
  let U : Finset α := Finset.univ
  let v : ι → U → ℚ := fun j x => M x.val (ιC j)
  have hv_mem : ∀ j, v j ∈ rowSpaceSub Mᵀ Finset.univ U := fun j =>
    row_mem_rowSpaceSub Mᵀ (Finset.mem_univ (ιC j))
  have hv_ind : LinearIndependent ℚ v := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    apply hker g
    intro i
    have hi := congrFun hg ⟨ιR i, Finset.mem_univ _⟩
    simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul, v] at hi
    simpa only [mul_comm] using hi
  exact card_le_finrank_of_linearIndependent hv_mem hv_ind

end SubmatrixRank

/-! ## Section 3: Construction of `W_m`, Identities, and Explicit Protocol (Proposition 3) -/

/-- The `3m`-element row domain `X_m = A ⊔ B ⊔ C` (`PROOF.md` §2). -/
inductive RowIdx (m : ℕ) where
  | a (i : Fin m) : RowIdx m
  | b (i : Fin m) : RowIdx m
  | c (i : Fin m) : RowIdx m
  deriving DecidableEq

/-- The `3m`-element column domain `Y_m = D ⊔ E ⊔ F` (`PROOF.md` §2). -/
inductive ColIdx (m : ℕ) where
  | d (j : Fin m) : ColIdx m
  | e (j : Fin m) : ColIdx m
  | f (j : Fin m) : ColIdx m
  deriving DecidableEq

/-- Equivalence `RowIdx m ≃ Fin m ⊕ (Fin m ⊕ Fin m)`. -/
def equivRowSum (m : ℕ) : RowIdx m ≃ Fin m ⊕ (Fin m ⊕ Fin m) where
  toFun
    | .a i => Sum.inl i
    | .b i => Sum.inr (Sum.inl i)
    | .c i => Sum.inr (Sum.inr i)
  invFun
    | Sum.inl i => .a i
    | Sum.inr (Sum.inl i) => .b i
    | Sum.inr (Sum.inr i) => .c i
  left_inv x := by cases x <;> rfl
  right_inv s := by rcases s with i | (i | i) <;> rfl

/-- Symmetry bijection `τ : RowIdx m ≃ ColIdx m` sending `a_i ↦ d_i, b_i ↦ e_i, c_i ↦ f_i`. -/
def tau (m : ℕ) : RowIdx m ≃ ColIdx m where
  toFun
    | .a i => .d i
    | .b i => .e i
    | .c i => .f i
  invFun
    | .d j => .a j
    | .e j => .b j
    | .f j => .c j
  left_inv x := by cases x <;> rfl
  right_inv y := by cases y <;> rfl

instance (m : ℕ) : Fintype (RowIdx m) :=
  Fintype.ofEquiv (Fin m ⊕ (Fin m ⊕ Fin m)) (equivRowSum m).symm

instance (m : ℕ) : Fintype (ColIdx m) :=
  Fintype.ofEquiv (RowIdx m) (tau m)

lemma card_RowIdx (m : ℕ) : Fintype.card (RowIdx m) = 3 * m := by
  rw [Fintype.card_congr (equivRowSum m)]
  simp only [Fintype.card_sum, Fintype.card_fin]
  omega

lemma card_ColIdx (m : ℕ) : Fintype.card (ColIdx m) = 3 * m := by
  rw [Fintype.card_congr (tau m).symm, card_RowIdx]

/-- The `3m × 3m` symmetric Boolean function `W_m : RowIdx m → ColIdx m → Bool` (`PROOF.md` §2). -/
def W (m : ℕ) : RowIdx m → ColIdx m → Bool
  | .a i, .d j => decide (i ≠ j)
  | .a i, .e j => decide (i ≠ j)
  | .a _, .f _ => false
  | .b i, .d j => decide (i ≠ j)
  | .b _, .e _ => true
  | .b i, .f j => decide (i = j)
  | .c _, .d _ => false
  | .c i, .e j => decide (i = j)
  | .c i, .f j => decide (i = j)

/-- Rational `0`/`1`-matrix representation of `W_m`. -/
def Wmat (m : ℕ) : Matrix (RowIdx m) (ColIdx m) ℚ :=
  fun x y => if W m x y then 1 else 0

/-- Rational `0`/`1`-matrix representation of `W̄_m = J_{3m} - W_m`. -/
def WbarMat (m : ℕ) : Matrix (RowIdx m) (ColIdx m) ℚ :=
  fun x y => if W m x y then 0 else 1

/-- Symmetry of `W_m` under `τ`. -/
lemma W_symm (m : ℕ) (x x' : RowIdx m) : W m x (tau m x') = W m x' (tau m x) := by
  cases x with
  | a i =>
    cases x' with
    | a j => simp [W, tau, ne_comm]
    | b j => simp [W, tau, ne_comm]
    | c j => rfl
  | b i =>
    cases x' with
    | a j => simp [W, tau, ne_comm]
    | b j => rfl
    | c j => simp [W, tau, eq_comm]
  | c i =>
    cases x' with
    | a j => rfl
    | b j => simp [W, tau, eq_comm]
    | c j => simp [W, tau, eq_comm]

lemma WbarMat_symm (m : ℕ) (x x' : RowIdx m) :
    WbarMat m x (tau m x') = WbarMat m x' (tau m x) := by
  simp only [WbarMat, W_symm]

/-- Row-triple linear identity for `W_m`: `W_m(a_i, y) + W_m(c_i, y) = W_m(b_i, y)`. -/
lemma Wmat_row_triple (m : ℕ) (i : Fin m) (y : ColIdx m) :
    Wmat m (.a i) y + Wmat m (.c i) y = Wmat m (.b i) y := by
  cases y with
  | d j => by_cases h : i = j <;> simp [Wmat, W, h]
  | e j => by_cases h : i = j <;> simp [Wmat, W, h]
  | f j => by_cases h : i = j <;> simp [Wmat, W, h]

/-- Row-triple linear identity for `W̄_m`: `W̄_m(a_i, y) - W̄_m(b_i, y) + W̄_m(c_i, y) = 1`. -/
lemma WbarMat_row_triple (m : ℕ) (i : Fin m) (y : ColIdx m) :
    WbarMat m (.a i) y - WbarMat m (.b i) y + WbarMat m (.c i) y = 1 := by
  cases y with
  | d j => by_cases h : i = j <;> simp [WbarMat, W, h]
  | e j => by_cases h : i = j <;> simp [WbarMat, W, h]
  | f j => by_cases h : i = j <;> simp [WbarMat, W, h]

/-- Index `i ∈ Fin m` of the row-triple `{a_i, b_i, c_i}` containing `x`. -/
def rowBlockIdx {m : ℕ} : RowIdx m → Fin m
  | .a i => i
  | .b i => i
  | .c i => i

/-- The 5-leaf strip protocol on `B_i × Y_m` (`3` zero-leaves, `2` one-leaves; `PROOF.md` §3). -/
def stripProtocol (m : ℕ) (i : Fin m) : Protocol (RowIdx m) (ColIdx m) :=
  .bob (fun y => decide (y = .e i ∨ y = .f i))
    (.alice (fun x => decide (x = .a i)) (.leaf false) (.leaf true))
    (.alice (fun x => decide (x = .c i))
      (.leaf false)
      (.bob (fun y => match y with
          | .d j => decide (j ≠ i)
          | .e j => decide (j ≠ i)
          | .f _ => false)
        (.leaf true) (.leaf false)))

lemma stripProtocol_zeroLeaves (m : ℕ) (i : Fin m) : (stripProtocol m i).zeroLeaves = 3 := rfl
lemma stripProtocol_oneLeaves (m : ℕ) (i : Fin m) : (stripProtocol m i).oneLeaves = 2 := rfl
lemma stripProtocol_leaves (m : ℕ) (i : Fin m) : (stripProtocol m i).leaves = 5 := rfl

lemma stripProtocol_eval (m : ℕ) (i : Fin m) (x : RowIdx m) (y : ColIdx m)
    (hx : rowBlockIdx x = i) : (stripProtocol m i).eval x y = W m x y := by
  cases x with
  | a i' =>
    dsimp [rowBlockIdx] at hx; subst hx
    cases y with
    | d j => by_cases h : j = i' <;> simp [stripProtocol, Protocol.eval, W, h, ne_comm]
    | e j => by_cases h : j = i' <;> simp [stripProtocol, Protocol.eval, W, h, ne_comm]
    | f j => by_cases h : j = i' <;> simp [stripProtocol, Protocol.eval, W, h]
  | b i' =>
    dsimp [rowBlockIdx] at hx; subst hx
    cases y with
    | d j => by_cases h : j = i' <;> simp [stripProtocol, Protocol.eval, W, h, ne_comm]
    | e j => by_cases h : j = i' <;> simp [stripProtocol, Protocol.eval, W, h]
    | f j => by_cases h : j = i' <;> simp [stripProtocol, Protocol.eval, W, h, eq_comm]
  | c i' =>
    dsimp [rowBlockIdx] at hx; subst hx
    cases y with
    | d j => simp [stripProtocol, Protocol.eval, W]
    | e j => by_cases h : j = i' <;> simp [stripProtocol, Protocol.eval, W, h, eq_comm]
    | f j => by_cases h : j = i' <;> simp [stripProtocol, Protocol.eval, W, h, eq_comm]

/-- Top Alice phase splitting `X_m` into strips `B_0, ..., B_k`. -/
def topProtocol (m : ℕ) : (k : ℕ) → k < m → Protocol (RowIdx m) (ColIdx m)
  | 0, hk => stripProtocol m ⟨0, hk⟩
  | k + 1, hk =>
    .alice (fun x => decide ((rowBlockIdx x).val = k + 1))
      (stripProtocol m ⟨k + 1, hk⟩)
      (topProtocol m k (by omega))

lemma topProtocol_zeroLeaves (m : ℕ) : ∀ (k : ℕ) (hk : k < m),
    (topProtocol m k hk).zeroLeaves = 3 * (k + 1)
  | 0, _ => rfl
  | k + 1, hk => by
    simp only [topProtocol, Protocol.zeroLeaves, stripProtocol_zeroLeaves,
      topProtocol_zeroLeaves m k (by omega)]
    omega

lemma topProtocol_oneLeaves (m : ℕ) : ∀ (k : ℕ) (hk : k < m),
    (topProtocol m k hk).oneLeaves = 2 * (k + 1)
  | 0, _ => rfl
  | k + 1, hk => by
    simp only [topProtocol, Protocol.oneLeaves, stripProtocol_oneLeaves,
      topProtocol_oneLeaves m k (by omega)]
    omega

lemma topProtocol_eval (m : ℕ) : ∀ (k : ℕ) (hk : k < m) (x : RowIdx m) (y : ColIdx m),
    (rowBlockIdx x).val ≤ k → (topProtocol m k hk).eval x y = W m x y
  | 0, hk, x, y, hle => by
    have hidx : rowBlockIdx x = ⟨0, hk⟩ := by ext; dsimp only; omega
    exact stripProtocol_eval m ⟨0, hk⟩ x y hidx
  | k + 1, hk, x, y, hle => by
    simp only [topProtocol, Protocol.eval]
    by_cases heq : (rowBlockIdx x).val = k + 1
    · simp only [heq, decide_true, ↓reduceIte]
      exact stripProtocol_eval m ⟨k + 1, hk⟩ x y (by ext; exact heq)
    · simp only [heq, decide_false, Bool.false_eq_true, ↓reduceIte]
      exact topProtocol_eval m k (by omega) x y (by omega)

/-- Explicit protocol tree computing `W_m` with `3m` zero-leaves and `2m` one-leaves. -/
def protoW (m : ℕ) (hm : 2 ≤ m) : Protocol (RowIdx m) (ColIdx m) :=
  topProtocol m (m - 1) (by omega)

lemma protoW_computes (m : ℕ) (hm : 2 ≤ m) : (protoW m hm).Computes (W m) := fun x y =>
  topProtocol_eval m (m - 1) (by omega) x y (by have := (rowBlockIdx x).isLt; omega)

lemma protoW_zeroLeaves (m : ℕ) (hm : 2 ≤ m) : (protoW m hm).zeroLeaves = 3 * m := by
  unfold protoW
  rw [topProtocol_zeroLeaves]
  omega

lemma protoW_oneLeaves (m : ℕ) (hm : 2 ≤ m) : (protoW m hm).oneLeaves = 2 * m := by
  unfold protoW
  rw [topProtocol_oneLeaves]
  omega

lemma protoW_leaves (m : ℕ) (hm : 2 ≤ m) : (protoW m hm).leaves = 5 * m := by
  rw [Protocol.leaves_eq_add, protoW_zeroLeaves, protoW_oneLeaves]
  omega

/-- **Proposition 3 (Upper Bounds):** For every `m ≥ 2`, `CP0 (W m) ≤ 3m`, `CP1 (W m) ≤ 2m`,
and `CP (W m) ≤ 5m`. -/
theorem prop3_upper_bounds (m : ℕ) (hm : 2 ≤ m) :
    CP0 (W m) ≤ 3 * m ∧ CP1 (W m) ≤ 2 * m ∧ CP (W m) ≤ 5 * m := by
  refine ⟨?_, ?_, ?_⟩
  · rw [← protoW_zeroLeaves m hm]; exact CP0_le (protoW m hm) (protoW_computes m hm)
  · rw [← protoW_oneLeaves m hm]; exact CP1_le (protoW m hm) (protoW_computes m hm)
  · rw [← protoW_leaves m hm]; exact CP_le (protoW m hm) (protoW_computes m hm)

/-! ## Section 4: Exact `ℚ`-Ranks (Lemmas 4 & 5) and `C^P_1(W_m) = 2m` -/

/-- **Lemma 4 (Rank of `W_m`):** For every `m ≥ 2`, `rank_ℚ(W_m) = 2m`. -/
theorem lemma4_rank_Wmat (m : ℕ) (hm : 2 ≤ m) :
    subRank (Wmat m) Finset.univ Finset.univ = 2 * m := by
  apply le_antisymm
  · -- Upper bound `≤ 2m`: every `b_i` row is `a_i + c_i`
    rw [subRank_eq_finrank_rowSpaceSub]
    let U : Finset (ColIdx m) := Finset.univ
    let basisRows : Fin m ⊕ Fin m → U → ℚ :=
      fun idx y => Wmat m (Sum.elim RowIdx.a RowIdx.c idx) y.val
    have hle : rowSpaceSub (Wmat m) Finset.univ U ≤
        Submodule.span ℚ (Set.range basisRows) := by
      rw [rowSpaceSub, Submodule.span_le]
      rintro _ ⟨⟨x, _⟩, rfl⟩
      cases x with
      | a i => exact Submodule.subset_span ⟨Sum.inl i, rfl⟩
      | c i => exact Submodule.subset_span ⟨Sum.inr i, rfl⟩
      | b i =>
        have ha : basisRows (Sum.inl i) ∈ Submodule.span ℚ (Set.range basisRows) :=
          Submodule.subset_span ⟨Sum.inl i, rfl⟩
        have hc : basisRows (Sum.inr i) ∈ Submodule.span ℚ (Set.range basisRows) :=
          Submodule.subset_span ⟨Sum.inr i, rfl⟩
        have hsum : (fun y : U => Wmat m (.b i) y.val) =
            basisRows (Sum.inl i) + basisRows (Sum.inr i) := by
          funext y
          exact (Wmat_row_triple m i y.val).symm
        change (fun y : U => Wmat m (.b i) y.val) ∈ _
        rw [hsum]
        exact Submodule.add_mem _ ha hc
    have hcard : Module.finrank ℚ (Submodule.span ℚ (Set.range basisRows)) ≤ 2 * m := by
      have h := finrank_range_le_card (R := ℚ) basisRows
      dsimp [Set.finrank] at h
      simp only [Fintype.card_sum, Fintype.card_fin] at h
      omega
    exact le_trans (Submodule.finrank_mono hle) hcard
  · -- Lower bound `≥ 2m`: `W_m[(A ∪ C) × (D ∪ F)] = diag(J_m - I_m, I_m)` has trivial kernel
    have hcard : Fintype.card (Fin m ⊕ Fin m) = 2 * m := by
      simp only [Fintype.card_sum, Fintype.card_fin]; omega
    rw [← hcard]
    apply card_le_subRank_of_submatrix_ker (Wmat m)
      (Sum.elim RowIdx.a RowIdx.c) (Sum.elim ColIdx.d ColIdx.f)
    intro g hker
    let v₁ : Fin m → ℚ := fun i => g (Sum.inl i)
    let v₂ : Fin m → ℚ := fun i => g (Sum.inr i)
    have hv₂ : ∀ i : Fin m, v₂ i = 0 := by
      intro i
      have hi := hker (Sum.inr i)
      simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, Wmat, W,
        Bool.false_eq_true, ↓reduceIte, zero_mul, Finset.sum_const_zero, zero_add] at hi
      have hi' : (∑ x : Fin m, if i = x then v₂ x else 0) = 0 := by
        refine (Finset.sum_congr rfl fun x _ => ?_).trans hi
        by_cases h : i = x <;> simp [h, v₂]
      simpa using hi'
    have hv₁_eq : ∀ i : Fin m, v₁ i = ∑ j : Fin m, v₁ j := by
      intro i
      have hi := hker (Sum.inl i)
      simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, Wmat, W,
        Bool.false_eq_true, ↓reduceIte, zero_mul, Finset.sum_const_zero, add_zero] at hi
      have hsum : (∑ j : Fin m, (if decide (i ≠ j) = true then (1 : ℚ) else 0) * v₁ j) + v₁ i =
          ∑ j : Fin m, v₁ j := by
        have h1 : (∑ j : Fin m, (if i = j then v₁ j else 0)) = v₁ i := by
          simp
        rw [← h1, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun j _ => ?_
        by_cases h : i = j <;> simp [h]
      have hi' : (∑ j : Fin m, (if decide (i ≠ j) = true then (1 : ℚ) else 0) * v₁ j) = 0 := hi
      linarith
    have hS : (∑ j : Fin m, v₁ j) = 0 := by
      set S := ∑ j : Fin m, v₁ j
      have hsumS : S = (m : ℚ) * S := by
        calc S = ∑ i : Fin m, v₁ i := rfl
          _ = ∑ _i : Fin m, S := Finset.sum_congr rfl fun i _ => hv₁_eq i
          _ = (m : ℚ) * S := by simp
      have hm1 : ((m : ℚ) - 1) ≠ 0 := by
        have : (2 : ℚ) ≤ (m : ℚ) := by exact_mod_cast hm
        linarith
      have hmul : ((m : ℚ) - 1) * S = 0 := by linarith
      exact (mul_eq_zero.mp hmul).resolve_left hm1
    intro j
    rcases j with i | i
    · change v₁ i = 0; rw [hv₁_eq i, hS]
    · exact hv₂ i

/-- Protocol-tree rank subadditivity: `subRank (Wmat m) R C ≤ T.oneLeaves` whenever `T` agrees
with `W m` on `R × C`. -/
lemma subRank_Wmat_le_oneLeaves (m : ℕ) (T : Protocol (RowIdx m) (ColIdx m)) :
    ∀ (R : Finset (RowIdx m)) (C : Finset (ColIdx m)),
      (∀ x ∈ R, ∀ y ∈ C, T.eval x y = W m x y) →
      subRank (Wmat m) R C ≤ T.oneLeaves := by
  induction T with
  | leaf b =>
    intro R C hT
    cases b with
    | false =>
      rw [subRank_eq_finrank_rowSpaceSub]
      have hbot : rowSpaceSub (Wmat m) R C = ⊥ := by
        rw [rowSpaceSub, Submodule.span_eq_bot]
        rintro _ ⟨⟨x, hx⟩, rfl⟩
        funext ⟨y, hy⟩
        have hw : W m x y = false := (hT x hx y hy).symm
        simp [subMat, Wmat, hw]
      rw [hbot, finrank_bot]
      exact Nat.zero_le _
    | true =>
      rw [subRank_eq_finrank_rowSpaceSub]
      let oneVec : Unit → C → ℚ := fun _ _ => 1
      have hle : rowSpaceSub (Wmat m) R C ≤ Submodule.span ℚ (Set.range oneVec) := by
        rw [rowSpaceSub, Submodule.span_le]
        rintro _ ⟨⟨x, hx⟩, rfl⟩
        refine Submodule.subset_span ⟨(), ?_⟩
        funext ⟨y, hy⟩
        have hw : W m x y = true := (hT x hx y hy).symm
        simp [subMat, Wmat, hw, oneVec]
      have hcard : Module.finrank ℚ (Submodule.span ℚ (Set.range oneVec)) ≤ 1 := by
        have h := finrank_range_le_card (R := ℚ) oneVec
        dsimp [Set.finrank] at h
        simpa using h
      exact le_trans (Submodule.finrank_mono hle) hcard
  | alice g l r ihl ihr =>
    intro R C hT
    let R₁ := R.filter (fun x => g x = true)
    let R₀ := R.filter (fun x => g x = false)
    have hU : R₁ ∪ R₀ = R := by
      ext x
      simp only [Finset.mem_union, Finset.mem_filter, R₁, R₀]
      cases g x <;> simp
    have hl : subRank (Wmat m) R₁ C ≤ l.oneLeaves := by
      apply ihl R₁ C
      intro x hx y hy
      have hxR : x ∈ R := (Finset.mem_filter.mp hx).1
      have hgx : g x = true := (Finset.mem_filter.mp hx).2
      have := hT x hxR y hy
      simpa [Protocol.eval, hgx] using this
    have hr : subRank (Wmat m) R₀ C ≤ r.oneLeaves := by
      apply ihr R₀ C
      intro x hx y hy
      have hxR : x ∈ R := (Finset.mem_filter.mp hx).1
      have hgx : g x = false := (Finset.mem_filter.mp hx).2
      have := hT x hxR y hy
      simpa [Protocol.eval, hgx] using this
    rw [← hU]
    exact le_trans (subRank_union_le_add_row (Wmat m) R₁ R₀ C) (Nat.add_le_add hl hr)
  | bob h l r ihl ihr =>
    intro R C hT
    let C₁ := C.filter (fun y => h y = true)
    let C₀ := C.filter (fun y => h y = false)
    have hU : C₁ ∪ C₀ = C := by
      ext y
      simp only [Finset.mem_union, Finset.mem_filter, C₁, C₀]
      cases h y <;> simp
    have hl : subRank (Wmat m) R C₁ ≤ l.oneLeaves := by
      apply ihl R C₁
      intro x hx y hy
      have hyC : y ∈ C := (Finset.mem_filter.mp hy).1
      have hhy : h y = true := (Finset.mem_filter.mp hy).2
      have := hT x hx y hyC
      simpa [Protocol.eval, hhy] using this
    have hr : subRank (Wmat m) R C₀ ≤ r.oneLeaves := by
      apply ihr R C₀
      intro x hx y hy
      have hyC : y ∈ C := (Finset.mem_filter.mp hy).1
      have hhy : h y = false := (Finset.mem_filter.mp hy).2
      have := hT x hx y hyC
      simpa [Protocol.eval, hhy] using this
    rw [← hU]
    exact le_trans (subRank_union_le_add_col (Wmat m) R C₁ C₀) (Nat.add_le_add hl hr)

/-- **Lemma 4 (`C^P_1(W_m) = 2m`):** For every `m ≥ 2`, `CP1 (W m) = 2 * m`. -/
theorem lemma4_CP1 (m : ℕ) (hm : 2 ≤ m) : CP1 (W m) = 2 * m := by
  apply le_antisymm
  · exact (prop3_upper_bounds m hm).2.1
  · apply le_CP1 ⟨protoW m hm, protoW_computes m hm⟩
    intro T hT
    have h := subRank_Wmat_le_oneLeaves m T Finset.univ Finset.univ (fun x _ y _ => hT x y)
    rwa [lemma4_rank_Wmat m hm] at h

/-- **Lemma 5 (Rank of `W̄_m`):** For every `m ≥ 2`, `rank_ℚ(W̄_m) ≥ 2m + 1`. -/
theorem lemma5_rank_WbarMat (m : ℕ) (hm : 2 ≤ m) :
    2 * m + 1 ≤ subRank (WbarMat m) Finset.univ Finset.univ := by
  let i0 : Fin m := ⟨0, by omega⟩
  have hcard : Fintype.card (Fin m ⊕ (Fin m ⊕ Unit)) = 2 * m + 1 := by
    simp only [Fintype.card_sum, Fintype.card_fin, Fintype.card_unit]; omega
  rw [← hcard]
  apply card_le_subRank_of_submatrix_ker (WbarMat m)
    (Sum.elim RowIdx.a (Sum.elim RowIdx.b (fun _ => RowIdx.c i0)))
    (Sum.elim ColIdx.d (Sum.elim ColIdx.e (fun _ => ColIdx.f i0)))
  intro g hker
  let x : Fin m → ℚ := fun i => g (Sum.inl i)
  let y : Fin m → ℚ := fun i => g (Sum.inr (Sum.inl i))
  let z : ℚ := g (Sum.inr (Sum.inr ()))
  -- Block equation (1): `x i + y i + z = 0`
  have heq1 : ∀ i : Fin m, x i + y i + z = 0 := by
    intro i
    have hi := hker (Sum.inl i)
    simp only [Fintype.sum_sum_type, Fintype.sum_unique, Sum.elim_inl, Sum.elim_inr, WbarMat, W,
      decide_eq_true_eq, Bool.false_eq_true, ↓reduceIte, one_mul] at hi
    have h1 : (∑ j : Fin m, (if ¬i = j then (0 : ℚ) else 1) * x j) = x i := by
      have : ∀ j : Fin m, (if ¬i = j then (0 : ℚ) else 1) * x j = if i = j then x j else 0 := by
        intro j; by_cases h : i = j <;> simp [h]
      rw [Finset.sum_congr rfl fun j _ => this j]; simp
    have h2 : (∑ j : Fin m, (if ¬i = j then (0 : ℚ) else 1) * y j) = y i := by
      have : ∀ j : Fin m, (if ¬i = j then (0 : ℚ) else 1) * y j = if i = j then y j else 0 := by
        intro j; by_cases h : i = j <;> simp [h]
      rw [Finset.sum_congr rfl fun j _ => this j]; simp
    change (∑ j : Fin m, (if ¬i = j then (0 : ℚ) else 1) * x j) +
        ((∑ j : Fin m, (if ¬i = j then (0 : ℚ) else 1) * y j) + z) = 0 at hi
    rw [h1, h2] at hi
    linarith
  -- Block equation (2): `x i + (if i = i0 then 0 else z) = 0`
  have heq2 : ∀ i : Fin m, x i + (if i = i0 then 0 else z) = 0 := by
    intro i
    have hi := hker (Sum.inr (Sum.inl i))
    simp only [Fintype.sum_sum_type, Fintype.sum_unique, Sum.elim_inl, Sum.elim_inr, WbarMat, W,
      decide_eq_true_eq, ↓reduceIte, zero_mul, Finset.sum_const_zero, zero_add] at hi
    have h1 : (∑ j : Fin m, (if ¬i = j then (0 : ℚ) else 1) * x j) = x i := by
      have : ∀ j : Fin m, (if ¬i = j then (0 : ℚ) else 1) * x j = if i = j then x j else 0 := by
        intro j; by_cases h : i = j <;> simp [h]
      rw [Finset.sum_congr rfl fun j _ => this j]; simp
    have h2 : (if i = i0 then (0 : ℚ) else 1) * z = if i = i0 then 0 else z := by
      by_cases h : i = i0 <;> simp [h]
    change (∑ j : Fin m, (if ¬i = j then (0 : ℚ) else 1) * x j) +
        (if i = i0 then (0 : ℚ) else 1) * z = 0 at hi
    rw [h1, h2] at hi
    exact hi
  -- Block equation (3): `(∑ j, x j) + (∑ j, if j = i0 then 0 else y j) = 0`
  have heq3 : (∑ j : Fin m, x j) + (∑ j : Fin m, if j = i0 then 0 else y j) = 0 := by
    have hi := hker (Sum.inr (Sum.inr ()))
    simp only [Fintype.sum_sum_type, Fintype.sum_unique, Sum.elim_inl, Sum.elim_inr, WbarMat, W,
      decide_eq_true_eq, Bool.false_eq_true, ↓reduceIte, one_mul, zero_mul, add_zero] at hi
    have h2 : (∑ j : Fin m, (if i0 = j then (0 : ℚ) else 1) * y j) =
        ∑ j : Fin m, if j = i0 then 0 else y j := by
      refine Finset.sum_congr rfl fun j _ => ?_
      by_cases h : j = i0
      · subst h; simp
      · have h' : i0 ≠ j := Ne.symm h
        simp [h, h']
    change (∑ j : Fin m, x j) + (∑ j : Fin m, (if i0 = j then (0 : ℚ) else 1) * y j) = 0 at hi
    rwa [h2] at hi
  -- Solve for `x`, `y`, `z`
  have hx_val : ∀ i : Fin m, x i = if i = i0 then 0 else -z := by
    intro i; have := heq2 i; by_cases h : i = i0 <;> simp [h] at this ⊢ <;> linarith
  have hy_val : ∀ i : Fin m, y i = if i = i0 then -z else 0 := by
    intro i; have h1 := heq1 i; have h2 := hx_val i
    by_cases h : i = i0 <;> simp [h] at h1 h2 ⊢ <;> linarith
  have hsum_y : (∑ j : Fin m, if j = i0 then (0 : ℚ) else y j) = 0 := by
    refine Finset.sum_eq_zero fun j _ => ?_
    by_cases h : j = i0
    · simp [h]
    · simp [h, hy_val j]
  have hsum_x : (∑ j : Fin m, x j) = -((m : ℚ) - 1) * z := by
    have hadd : (∑ j : Fin m, x j) + (-z) = ∑ _j : Fin m, (-z) := by
      have hite : (∑ j : Fin m, if j = i0 then (-z) else 0) = -z := by simp
      rw [← hite, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [hx_val j]
      by_cases h : j = i0 <;> simp [h]
    have hconst : (∑ _j : Fin m, (-z)) = -(m : ℚ) * z := by
      simp [Finset.sum_const, nsmul_eq_mul]
    linarith
  have hz : z = 0 := by
    rw [hsum_x, hsum_y, add_zero] at heq3
    have hm1 : -((m : ℚ) - 1) ≠ 0 := by
      have : (2 : ℚ) ≤ (m : ℚ) := by exact_mod_cast hm
      linarith
    exact (mul_eq_zero.mp heq3).resolve_left hm1
  intro j
  rcases j with i | (i | ⟨⟩)
  · change x i = 0; rw [hx_val i, hz]; simp
  · change y i = 0; rw [hy_val i, hz]; simp
  · exact hz

/-! ## Section 5: The Subadditive Invariant `Ψ` (Lemmas 6 & 7) and `C^P_0(W_m) = 3m` -/

/-- Set of complete index blocks `K(R, C) = {i ∈ [m] | {a_i,b_i,c_i} ⊆ R ∧ {d_i,e_i,f_i} ⊆ C}`. -/
def Kset (m : ℕ) (R : Finset (RowIdx m)) (C : Finset (ColIdx m)) : Finset (Fin m) :=
  Finset.univ.filter fun i =>
    RowIdx.a i ∈ R ∧ RowIdx.b i ∈ R ∧ RowIdx.c i ∈ R ∧
    ColIdx.d i ∈ C ∧ ColIdx.e i ∈ C ∧ ColIdx.f i ∈ C

/-- The subadditive protocol-tree invariant `Ψ(R, C)` (`PROOF.md` §5):
`0` if `R` or `C` is empty, and `rank_ℚ(W̄_m[R × C]) + max(0, |K(R, C)| - 1)` otherwise. -/
noncomputable def Psi (m : ℕ) (R : Finset (RowIdx m)) (C : Finset (ColIdx m)) : ℕ :=
  if R.Nonempty ∧ C.Nonempty then
    subRank (WbarMat m) R C + ((Kset m R C).card - 1)
  else 0

/-- **Lemma 6(1) (Symmetry of `Ψ`):** `Ψ(R, C) = Ψ(τ⁻¹(C), τ(R))`. -/
lemma lemma6_psi_symm (m : ℕ) (R : Finset (RowIdx m)) (C : Finset (ColIdx m)) :
    Psi m R C = Psi m (C.map (tau m).symm.toEmbedding) (R.map (tau m).toEmbedding) := by
  let R' := C.map (tau m).symm.toEmbedding
  let C' := R.map (tau m).toEmbedding
  have hne : (R.Nonempty ∧ C.Nonempty) ↔ (R'.Nonempty ∧ C'.Nonempty) := by
    simp [R', C', and_comm]
  by_cases h : R.Nonempty ∧ C.Nonempty
  · have h' : R'.Nonempty ∧ C'.Nonempty := hne.mp h
    dsimp only [R', C'] at h'
    simp only [Psi, h, h']
    have hK : Kset m R C = Kset m R' C' := by
      ext i
      simp only [Kset, Finset.mem_filter, Finset.mem_univ, true_and, R', C', Finset.mem_map,
        Equiv.toEmbedding_apply]
      constructor
      · rintro ⟨ha, hb, hc, hd, he, hf⟩
        exact ⟨⟨.d i, hd, rfl⟩, ⟨.e i, he, rfl⟩, ⟨.f i, hf, rfl⟩,
               ⟨.a i, ha, rfl⟩, ⟨.b i, hb, rfl⟩, ⟨.c i, hc, rfl⟩⟩
      · rintro ⟨⟨y₁, hy₁, hy₁e⟩, ⟨y₂, hy₂, hy₂e⟩, ⟨y₃, hy₃, hy₃e⟩,
                ⟨x₁, hx₁, hx₁e⟩, ⟨x₂, hx₂, hx₂e⟩, ⟨x₃, hx₃, hx₃e⟩⟩
        have h1 : x₁ = .a i := (tau m).injective hx₁e
        have h2 : x₂ = .b i := (tau m).injective hx₂e
        have h3 : x₃ = .c i := (tau m).injective hx₃e
        have h4 : y₁ = .d i := (tau m).symm.injective hy₁e
        have h5 : y₂ = .e i := (tau m).symm.injective hy₂e
        have h6 : y₃ = .f i := (tau m).symm.injective hy₃e
        subst h1; subst h2; subst h3; subst h4; subst h5; subst h6
        exact ⟨hx₁, hx₂, hx₃, hy₁, hy₂, hy₃⟩
    have hrank : subRank (WbarMat m) R C = subRank (WbarMat m) R' C' := by
      rw [← subRank_transpose (WbarMat m) R' C']
      unfold subRank
      let eR : { x // x ∈ R } ≃ { y // y ∈ C' } :=
        { toFun := fun ⟨x, hx⟩ => ⟨tau m x, Finset.mem_map.mpr ⟨x, hx, rfl⟩⟩
          invFun := fun ⟨y, hy⟩ => ⟨(tau m).symm y, by
            rcases Finset.mem_map.mp hy with ⟨x, hx, rfl⟩; simpa using hx⟩
          left_inv := fun ⟨x, _⟩ => by ext; simp
          right_inv := fun ⟨y, _⟩ => by ext; simp }
      let eC : { y // y ∈ C } ≃ { x // x ∈ R' } :=
        { toFun := fun ⟨y, hy⟩ => ⟨(tau m).symm y, Finset.mem_map.mpr ⟨y, hy, rfl⟩⟩
          invFun := fun ⟨x, hx⟩ => ⟨tau m x, by
            rcases Finset.mem_map.mp hx with ⟨y, hy, rfl⟩; simpa using hy⟩
          left_inv := fun ⟨y, _⟩ => by ext; simp
          right_inv := fun ⟨x, _⟩ => by ext; simp }
      apply matrix_rank_reindex (subMat (WbarMat m) R C) (subMat (WbarMat m)ᵀ C' R') eR eC
      intro ⟨x, _⟩ ⟨y, _⟩
      change WbarMat m x y = WbarMat m ((tau m).symm y) (tau m x)
      have hsym := WbarMat_symm m x ((tau m).symm y)
      simpa using hsym
    rw [hK, hrank]
  · have h' : ¬ (R'.Nonempty ∧ C'.Nonempty) := fun hh => h (hne.mpr hh)
    dsimp only [R', C'] at h'
    simp only [Psi, h, h', ↓reduceIte]

/-- **Lemma 6(2):** On any monochromatic `1`-rectangle (or empty rectangle), `Ψ(R, C) = 0`. -/
lemma lemma6_psi_one_rect (m : ℕ) (R : Finset (RowIdx m)) (C : Finset (ColIdx m))
    (h1 : ∀ x ∈ R, ∀ y ∈ C, W m x y = true) : Psi m R C = 0 := by
  by_cases hne : R.Nonempty ∧ C.Nonempty
  · have hrank : subRank (WbarMat m) R C = 0 := by
      rw [subRank_eq_finrank_rowSpaceSub]
      have hbot : rowSpaceSub (WbarMat m) R C = ⊥ := by
        rw [rowSpaceSub, Submodule.span_eq_bot]
        rintro _ ⟨⟨x, hx⟩, rfl⟩
        funext ⟨y, hy⟩
        simp [subMat, WbarMat, h1 x hx y hy]
      rw [hbot, finrank_bot]
    have hK : Kset m R C = ∅ := by
      rw [Finset.eq_empty_iff_forall_notMem]
      intro i hi
      have hmem := (Finset.mem_filter.mp hi).2
      have := h1 (.a i) hmem.1 (.d i) hmem.2.2.2.1
      simp [W] at this
    simp [Psi, hne, hrank, hK]
  · simp [Psi, hne]

/-- **Lemma 6(3):** On any monochromatic `0`-rectangle, `Ψ(R, C) ≤ 1` (and `= 1` if nonempty). -/
lemma lemma6_psi_zero_rect (m : ℕ) (R : Finset (RowIdx m)) (C : Finset (ColIdx m))
    (h0 : ∀ x ∈ R, ∀ y ∈ C, W m x y = false) :
    Psi m R C = if R.Nonempty ∧ C.Nonempty then 1 else 0 := by
  by_cases hne : R.Nonempty ∧ C.Nonempty
  · have hK : Kset m R C = ∅ := by
      rw [Finset.eq_empty_iff_forall_notMem]
      intro i hi
      have hmem := (Finset.mem_filter.mp hi).2
      have := h0 (.b i) hmem.2.1 (.e i) hmem.2.2.2.2.1
      simp [W] at this
    have hrank : subRank (WbarMat m) R C = 1 := by
      rw [subRank_eq_finrank_rowSpaceSub]
      let oneVec : Unit → C → ℚ := fun _ _ => 1
      have hspan : rowSpaceSub (WbarMat m) R C = Submodule.span ℚ (Set.range oneVec) := by
        apply le_antisymm
        · rw [rowSpaceSub, Submodule.span_le]
          rintro _ ⟨⟨x, hx⟩, rfl⟩
          refine Submodule.subset_span ⟨(), ?_⟩
          funext ⟨y, hy⟩
          simp [subMat, WbarMat, h0 x hx y hy, oneVec]
        · rw [Submodule.span_le]
          rintro _ ⟨⟨⟩, rfl⟩
          obtain ⟨x₀, hx₀⟩ := hne.1
          have hrow : (fun y : C => WbarMat m x₀ y.val) = oneVec () := by
            funext ⟨y, hy⟩
            simp [WbarMat, h0 x₀ hx₀ y hy, oneVec]
          rw [← hrow]
          exact row_mem_rowSpaceSub (WbarMat m) hx₀
      rw [hspan]
      have hind : LinearIndependent ℚ oneVec := by
        rw [Fintype.linearIndependent_iff]
        intro g hg ⟨⟩
        obtain ⟨y₀, hy₀⟩ := hne.2
        have := congrFun hg ⟨y₀, hy₀⟩
        simpa [oneVec] using this
      simpa using finrank_span_eq_card hind
    simp [Psi, hne, hrank, hK]
  · simp [Psi, hne]

/-! ### Helper Vectors and Block-Coordinate Formulas for Lemma 7 -/

/-- All-ones vector on column finset `C`. -/
def onesVec {m : ℕ} (C : Finset (ColIdx m)) : C → ℚ := fun _ => 1

/-- Partial signed row-triple combination `w_i(R) = ∑_{x ∈ {a_i,b_i,c_i} ∩ R} ε(x) r(x)` on `C`. -/
def wVec {m : ℕ} (R : Finset (RowIdx m)) (C : Finset (ColIdx m)) (i : Fin m) : C → ℚ :=
  (if RowIdx.a i ∈ R then fun y : C => WbarMat m (.a i) y.val else 0) +
  (if RowIdx.b i ∈ R then fun y : C => -WbarMat m (.b i) y.val else 0) +
  (if RowIdx.c i ∈ R then fun y : C => WbarMat m (.c i) y.val else 0)

/-- Global-block coefficients `(c_D, c_E, c_F)` and local spikes `(δ_D, δ_E, δ_F)` of `w_i(R)`. -/
def cD {m : ℕ} (R : Finset (RowIdx m)) (i : Fin m) : ℚ :=
  if RowIdx.c i ∈ R then 1 else 0

def cE {m : ℕ} (R : Finset (RowIdx m)) (i : Fin m) : ℚ :=
  if RowIdx.c i ∈ R then 1 else 0

def cF {m : ℕ} (R : Finset (RowIdx m)) (i : Fin m) : ℚ :=
  (if RowIdx.a i ∈ R then 1 else 0) - (if RowIdx.b i ∈ R then 1 else 0) +
  (if RowIdx.c i ∈ R then 1 else 0)

def δD {m : ℕ} (R : Finset (RowIdx m)) (i : Fin m) : ℚ :=
  (if RowIdx.a i ∈ R then 1 else 0) - (if RowIdx.b i ∈ R then 1 else 0)

def δE {m : ℕ} (R : Finset (RowIdx m)) (i : Fin m) : ℚ :=
  (if RowIdx.a i ∈ R then 1 else 0) - (if RowIdx.c i ∈ R then 1 else 0)

def δF {m : ℕ} (R : Finset (RowIdx m)) (i : Fin m) : ℚ :=
  (if RowIdx.b i ∈ R then 1 else 0) - (if RowIdx.c i ∈ R then 1 else 0)

lemma wVec_mem_rowSpaceSub {m : ℕ} (R : Finset (RowIdx m)) (C : Finset (ColIdx m)) (i : Fin m) :
    wVec R C i ∈ rowSpaceSub (WbarMat m) R C := by
  unfold wVec
  refine Submodule.add_mem _ (Submodule.add_mem _ ?_ ?_) ?_
  · split_ifs with h
    · exact row_mem_rowSpaceSub (WbarMat m) h
    · exact Submodule.zero_mem _
  · split_ifs with h
    · exact Submodule.neg_mem _ (row_mem_rowSpaceSub (WbarMat m) h)
    · exact Submodule.zero_mem _
  · split_ifs with h
    · exact row_mem_rowSpaceSub (WbarMat m) h
    · exact Submodule.zero_mem _

lemma onesVec_mem_rowSpaceSub {m : ℕ} {R : Finset (RowIdx m)} {C : Finset (ColIdx m)}
    {i : Fin m} (hi : i ∈ Kset m R C) :
    onesVec C ∈ rowSpaceSub (WbarMat m) R C := by
  have hmem := (Finset.mem_filter.mp hi).2
  have heq : onesVec C = wVec R C i := by
    funext ⟨y, _⟩
    simp only [onesVec, wVec, hmem.1, hmem.2.1, hmem.2.2.1, ↓reduceIte, Pi.add_apply]
    linarith [WbarMat_row_triple m i y]
  rw [heq]
  exact wVec_mem_rowSpaceSub R C i

lemma wVec_add_eq_ones {m : ℕ} {R₁ R₂ : Finset (RowIdx m)} {C : Finset (ColIdx m)}
    (hdisj : Disjoint R₁ R₂) {i : Fin m} (hi : i ∈ Kset m (R₁ ∪ R₂) C) :
    wVec R₁ C i + wVec R₂ C i = onesVec C := by
  have hmem := (Finset.mem_filter.mp hi).2
  have ha := Finset.mem_union.mp hmem.1
  have hb := Finset.mem_union.mp hmem.2.1
  have hc := Finset.mem_union.mp hmem.2.2.1
  have hnot1 : ∀ x ∈ R₁, x ∉ R₂ := fun x hx => Finset.disjoint_left.mp hdisj hx
  have hnot2 : ∀ x ∈ R₂, x ∉ R₁ := fun x hx => Finset.disjoint_right.mp hdisj hx
  funext ⟨y, _⟩
  simp only [Pi.add_apply, wVec, onesVec]
  have hA : (if RowIdx.a i ∈ R₁ then WbarMat m (.a i) y else 0) +
      (if RowIdx.a i ∈ R₂ then WbarMat m (.a i) y else 0) = WbarMat m (.a i) y := by
    rcases ha with h | h
    · simp [h, hnot1 _ h]
    · simp [h, hnot2 _ h]
  have hB : (if RowIdx.b i ∈ R₁ then -WbarMat m (.b i) y else 0) +
      (if RowIdx.b i ∈ R₂ then -WbarMat m (.b i) y else 0) = -WbarMat m (.b i) y := by
    rcases hb with h | h
    · simp [h, hnot1 _ h]
    · simp [h, hnot2 _ h]
  have hC : (if RowIdx.c i ∈ R₁ then WbarMat m (.c i) y else 0) +
      (if RowIdx.c i ∈ R₂ then WbarMat m (.c i) y else 0) = WbarMat m (.c i) y := by
    rcases hc with h | h
    · simp [h, hnot1 _ h]
    · simp [h, hnot2 _ h]
  have htriple := WbarMat_row_triple m i y
  -- Reduce the `if` on functions to `if` on values
  have hfA₁ : (if RowIdx.a i ∈ R₁ then fun y : C => WbarMat m (.a i) y.val else 0) ⟨y, ‹_›⟩ =
      if RowIdx.a i ∈ R₁ then WbarMat m (.a i) y else 0 := by split_ifs <;> rfl
  have hfA₂ : (if RowIdx.a i ∈ R₂ then fun y : C => WbarMat m (.a i) y.val else 0) ⟨y, ‹_›⟩ =
      if RowIdx.a i ∈ R₂ then WbarMat m (.a i) y else 0 := by split_ifs <;> rfl
  have hfB₁ : (if RowIdx.b i ∈ R₁ then fun y : C => -WbarMat m (.b i) y.val else 0) ⟨y, ‹_›⟩ =
      if RowIdx.b i ∈ R₁ then -WbarMat m (.b i) y else 0 := by split_ifs <;> rfl
  have hfB₂ : (if RowIdx.b i ∈ R₂ then fun y : C => -WbarMat m (.b i) y.val else 0) ⟨y, ‹_›⟩ =
      if RowIdx.b i ∈ R₂ then -WbarMat m (.b i) y else 0 := by split_ifs <;> rfl
  have hfC₁ : (if RowIdx.c i ∈ R₁ then fun y : C => WbarMat m (.c i) y.val else 0) ⟨y, ‹_›⟩ =
      if RowIdx.c i ∈ R₁ then WbarMat m (.c i) y else 0 := by split_ifs <;> rfl
  have hfC₂ : (if RowIdx.c i ∈ R₂ then fun y : C => WbarMat m (.c i) y.val else 0) ⟨y, ‹_›⟩ =
      if RowIdx.c i ∈ R₂ then WbarMat m (.c i) y else 0 := by split_ifs <;> rfl
  rw [hfA₁, hfA₂, hfB₁, hfB₂, hfC₁, hfC₂]
  linarith

lemma wVec_eval_d {m : ℕ} (R : Finset (RowIdx m)) (C : Finset (ColIdx m)) (i j : Fin m)
    (hj : ColIdx.d j ∈ C) :
    wVec R C i ⟨.d j, hj⟩ = cD R i + (if j = i then δD R i else 0) := by
  simp only [wVec, Pi.add_apply, cD, δD]
  have hfA : (if RowIdx.a i ∈ R then fun y : C => WbarMat m (.a i) y.val else 0) ⟨.d j, hj⟩ =
      if RowIdx.a i ∈ R then WbarMat m (.a i) (.d j) else 0 := by split_ifs <;> rfl
  have hfB : (if RowIdx.b i ∈ R then fun y : C => -WbarMat m (.b i) y.val else 0) ⟨.d j, hj⟩ =
      if RowIdx.b i ∈ R then -WbarMat m (.b i) (.d j) else 0 := by split_ifs <;> rfl
  have hfC : (if RowIdx.c i ∈ R then fun y : C => WbarMat m (.c i) y.val else 0) ⟨.d j, hj⟩ =
      if RowIdx.c i ∈ R then WbarMat m (.c i) (.d j) else 0 := by split_ifs <;> rfl
  rw [hfA, hfB, hfC]
  by_cases hji : j = i
  · subst hji
    by_cases ha : RowIdx.a j ∈ R <;> by_cases hb : RowIdx.b j ∈ R <;>
      by_cases hc : RowIdx.c j ∈ R <;> simp [WbarMat, W, ha, hb, hc]
  · have hij : i ≠ j := Ne.symm hji
    by_cases ha : RowIdx.a i ∈ R <;> by_cases hb : RowIdx.b i ∈ R <;>
      by_cases hc : RowIdx.c i ∈ R <;> simp [WbarMat, W, hji, hij, ha, hb, hc]

lemma wVec_eval_e {m : ℕ} (R : Finset (RowIdx m)) (C : Finset (ColIdx m)) (i j : Fin m)
    (hj : ColIdx.e j ∈ C) :
    wVec R C i ⟨.e j, hj⟩ = cE R i + (if j = i then δE R i else 0) := by
  simp only [wVec, Pi.add_apply, cE, δE]
  have hfA : (if RowIdx.a i ∈ R then fun y : C => WbarMat m (.a i) y.val else 0) ⟨.e j, hj⟩ =
      if RowIdx.a i ∈ R then WbarMat m (.a i) (.e j) else 0 := by split_ifs <;> rfl
  have hfB : (if RowIdx.b i ∈ R then fun y : C => -WbarMat m (.b i) y.val else 0) ⟨.e j, hj⟩ =
      if RowIdx.b i ∈ R then -WbarMat m (.b i) (.e j) else 0 := by split_ifs <;> rfl
  have hfC : (if RowIdx.c i ∈ R then fun y : C => WbarMat m (.c i) y.val else 0) ⟨.e j, hj⟩ =
      if RowIdx.c i ∈ R then WbarMat m (.c i) (.e j) else 0 := by split_ifs <;> rfl
  rw [hfA, hfB, hfC]
  by_cases hji : j = i
  · subst hji
    by_cases ha : RowIdx.a j ∈ R <;> by_cases hb : RowIdx.b j ∈ R <;>
      by_cases hc : RowIdx.c j ∈ R <;> simp [WbarMat, W, ha, hb, hc]
  · have hij : i ≠ j := Ne.symm hji
    by_cases ha : RowIdx.a i ∈ R <;> by_cases hb : RowIdx.b i ∈ R <;>
      by_cases hc : RowIdx.c i ∈ R <;> simp [WbarMat, W, hji, hij, ha, hb, hc]

lemma wVec_eval_f {m : ℕ} (R : Finset (RowIdx m)) (C : Finset (ColIdx m)) (i j : Fin m)
    (hj : ColIdx.f j ∈ C) :
    wVec R C i ⟨.f j, hj⟩ = cF R i + (if j = i then δF R i else 0) := by
  simp only [wVec, Pi.add_apply, cF, δF]
  have hfA : (if RowIdx.a i ∈ R then fun y : C => WbarMat m (.a i) y.val else 0) ⟨.f j, hj⟩ =
      if RowIdx.a i ∈ R then WbarMat m (.a i) (.f j) else 0 := by split_ifs <;> rfl
  have hfB : (if RowIdx.b i ∈ R then fun y : C => -WbarMat m (.b i) y.val else 0) ⟨.f j, hj⟩ =
      if RowIdx.b i ∈ R then -WbarMat m (.b i) (.f j) else 0 := by split_ifs <;> rfl
  have hfC : (if RowIdx.c i ∈ R then fun y : C => WbarMat m (.c i) y.val else 0) ⟨.f j, hj⟩ =
      if RowIdx.c i ∈ R then WbarMat m (.c i) (.f j) else 0 := by split_ifs <;> rfl
  rw [hfA, hfB, hfC]
  by_cases hji : j = i
  · subst hji
    by_cases ha : RowIdx.a j ∈ R <;> by_cases hb : RowIdx.b j ∈ R <;>
      by_cases hc : RowIdx.c j ∈ R <;> simp [WbarMat, W, ha, hb, hc]
  · have hij : i ≠ j := Ne.symm hji
    by_cases ha : RowIdx.a i ∈ R <;> by_cases hb : RowIdx.b i ∈ R <;>
      by_cases hc : RowIdx.c i ∈ R <;> simp [WbarMat, W, hji, hij, ha, hb, hc]

lemma delta_ne_zero {m : ℕ} {R₁ R₂ : Finset (RowIdx m)} {C : Finset (ColIdx m)}
    {i : Fin m} (hiK : i ∈ Kset m (R₁ ∪ R₂) C)
    (hi1 : i ∉ Kset m R₁ C) (hi2 : i ∉ Kset m R₂ C) :
    ¬ (δD R₁ i = 0 ∧ δE R₁ i = 0 ∧ δF R₁ i = 0) := by
  have hmem := (Finset.mem_filter.mp hiK).2
  rintro ⟨hD, hE, _⟩
  unfold δD at hD; unfold δE at hE
  by_cases ha : RowIdx.a i ∈ R₁ <;> by_cases hb : RowIdx.b i ∈ R₁ <;>
    by_cases hc : RowIdx.c i ∈ R₁
  · exact hi1 (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha, hb, hc, hmem.2.2.2⟩)
  · simp [ha, hc] at hE
  · simp [ha, hb] at hD
  · simp [ha, hb] at hD
  · simp [ha, hb] at hD
  · simp [ha, hb] at hD
  · simp [ha, hc] at hE
  · have ha2 : RowIdx.a i ∈ R₂ := (Finset.mem_union.mp hmem.1).resolve_left ha
    have hb2 : RowIdx.b i ∈ R₂ := (Finset.mem_union.mp hmem.2.1).resolve_left hb
    have hc2 : RowIdx.c i ∈ R₂ := (Finset.mem_union.mp hmem.2.2.1).resolve_left hc
    exact hi2 (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha2, hb2, hc2, hmem.2.2.2⟩)

/-- Helper for Case 2 of Lemma 7 (`K₁` nonempty gives `d ≥ |K_S|`). -/
lemma lemma7_case2_bound {m : ℕ} {R₁ R₂ : Finset (RowIdx m)} {C : Finset (ColIdx m)}
    (hdisj : Disjoint R₁ R₂)
    {i₁ : Fin m} (hi₁ : i₁ ∈ Kset m R₁ C) :
    let K := Kset m (R₁ ∪ R₂) C
    let KS := K \ (Kset m R₁ C ∪ Kset m R₂ C)
    KS.card ≤ Module.finrank ℚ
      (rowSpaceSub (WbarMat m) R₁ C ⊓ rowSpaceSub (WbarMat m) R₂ C : Submodule ℚ (C → ℚ)) := by
  intro K KS
  have hi₁_mem := (Finset.mem_filter.mp hi₁).2
  have hi₁_notKS : i₁ ∉ KS := by simp [KS, hi₁]
  have h1_in_R₁ : onesVec C ∈ rowSpaceSub (WbarMat m) R₁ C := onesVec_mem_rowSpaceSub hi₁
  let S := (rowSpaceSub (WbarMat m) R₁ C ⊓ rowSpaceSub (WbarMat m) R₂ C : Submodule ℚ (C → ℚ))
  let v : KS → C → ℚ := fun i => wVec R₂ C i.val
  have hv_mem : ∀ i : KS, v i ∈ S := by
    intro ⟨i, hi⟩
    have hiK : i ∈ K := (Finset.mem_sdiff.mp hi).1
    refine ⟨?_, wVec_mem_rowSpaceSub R₂ C i⟩
    have heq : wVec R₂ C i = onesVec C - wVec R₁ C i :=
      eq_sub_of_add_eq' (wVec_add_eq_ones hdisj hiK)
    dsimp only [v]
    rw [heq]
    exact Submodule.sub_mem _ h1_in_R₁ (wVec_mem_rowSpaceSub R₁ C i)
  have hv_ind : LinearIndependent ℚ v := by
    rw [Fintype.linearIndependent_iff]
    intro μ hμ
    set α := ∑ i : KS, μ i * cD R₂ i.val
    set β := ∑ i : KS, μ i * cE R₂ i.val
    set γ := ∑ i : KS, μ i * cF R₂ i.val
    have heval : ∀ j : Fin m, ColIdx.d j ∈ C → ColIdx.e j ∈ C → ColIdx.f j ∈ C →
        (α + ∑ i : KS, if j = i.val then μ i * δD R₂ i.val else 0) = 0 ∧
        (β + ∑ i : KS, if j = i.val then μ i * δE R₂ i.val else 0) = 0 ∧
        (γ + ∑ i : KS, if j = i.val then μ i * δF R₂ i.val else 0) = 0 := by
      intro j hd he hf
      refine ⟨?_, ?_, ?_⟩
      · have h := congrFun hμ ⟨.d j, hd⟩
        simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul, v,
          wVec_eval_d R₂ C _ j hd, mul_add, Finset.sum_add_distrib, mul_ite, mul_zero] at h
        exact h
      · have h := congrFun hμ ⟨.e j, he⟩
        simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul, v,
          wVec_eval_e R₂ C _ j he, mul_add, Finset.sum_add_distrib, mul_ite, mul_zero] at h
        exact h
      · have h := congrFun hμ ⟨.f j, hf⟩
        simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul, v,
          wVec_eval_f R₂ C _ j hf, mul_add, Finset.sum_add_distrib, mul_ite, mul_zero] at h
        exact h
    have habc0 : α = 0 ∧ β = 0 ∧ γ = 0 := by
      have h0 := heval i₁ hi₁_mem.2.2.2.1 hi₁_mem.2.2.2.2.1 hi₁_mem.2.2.2.2.2
      have hne : ∀ i : KS, i₁ ≠ i.val := fun i heq => hi₁_notKS (heq ▸ i.property)
      simp only [hne, ↓reduceIte, Finset.sum_const_zero, add_zero] at h0
      exact h0
    intro i
    have hiK : i.val ∈ K := (Finset.mem_sdiff.mp i.property).1
    have hiNot : i.val ∉ Kset m R₁ C ∪ Kset m R₂ C := (Finset.mem_sdiff.mp i.property).2
    have hi1 : i.val ∉ Kset m R₁ C := fun h => hiNot (Finset.mem_union_left _ h)
    have hi2 : i.val ∉ Kset m R₂ C := fun h => hiNot (Finset.mem_union_right _ h)
    have himem := (Finset.mem_filter.mp hiK).2
    have hi_ev := heval i.val himem.2.2.2.1 himem.2.2.2.2.1 himem.2.2.2.2.2
    rw [habc0.1, habc0.2.1, habc0.2.2, zero_add, zero_add, zero_add] at hi_ev
    rcases hi_ev with ⟨hD_ev, hE_ev, hF_ev⟩
    have hD : μ i * δD R₂ i.val = 0 := by
      have hsum : (∑ j : KS, if i.val = j.val then μ j * δD R₂ j.val else 0) =
          μ i * δD R₂ i.val := by
        rw [Finset.sum_eq_single i]
        · simp
        · intro j _ hji; simp [show i.val ≠ j.val from fun h => hji (Subtype.ext h.symm)]
        · intro h; exact (h (Finset.mem_univ i)).elim
      rwa [hsum] at hD_ev
    have hE : μ i * δE R₂ i.val = 0 := by
      have hsum : (∑ j : KS, if i.val = j.val then μ j * δE R₂ j.val else 0) =
          μ i * δE R₂ i.val := by
        rw [Finset.sum_eq_single i]
        · simp
        · intro j _ hji; simp [show i.val ≠ j.val from fun h => hji (Subtype.ext h.symm)]
        · intro h; exact (h (Finset.mem_univ i)).elim
      rwa [hsum] at hE_ev
    have hF : μ i * δF R₂ i.val = 0 := by
      have hsum : (∑ j : KS, if i.val = j.val then μ j * δF R₂ j.val else 0) =
          μ i * δF R₂ i.val := by
        rw [Finset.sum_eq_single i]
        · simp
        · intro j _ hji; simp [show i.val ≠ j.val from fun h => hji (Subtype.ext h.symm)]
        · intro h; exact (h (Finset.mem_univ i)).elim
      rwa [hsum] at hF_ev
    have hKsym : i.val ∈ Kset m (R₂ ∪ R₁) C := by rwa [Finset.union_comm]
    have hδne := delta_ne_zero hKsym hi2 hi1
    by_contra hμi
    exact hδne ⟨(mul_eq_zero.mp hD).resolve_left hμi,
      (mul_eq_zero.mp hE).resolve_left hμi, (mul_eq_zero.mp hF).resolve_left hμi⟩
  simpa using card_le_finrank_of_linearIndependent hv_mem hv_ind

/-- **Lemma 7(1) (Row-partition subadditivity of `Ψ`):** For disjoint `R₁, R₂ ⊆ X_m`,
`Ψ(R₁ ∪ R₂, C) ≤ Ψ(R₁, C) + Ψ(R₂, C)`. -/
theorem lemma7_psi_subadd_row (m : ℕ) (R₁ R₂ : Finset (RowIdx m)) (C : Finset (ColIdx m))
    (hdisj : Disjoint R₁ R₂) :
    Psi m (R₁ ∪ R₂) C ≤ Psi m R₁ C + Psi m R₂ C := by
  by_cases hC : C.Nonempty
  · by_cases hR₁ : R₁.Nonempty
    · by_cases hR₂ : R₂.Nonempty
      · have hR₁₂ : (R₁ ∪ R₂).Nonempty := hR₁.mono Finset.subset_union_left
        simp only [Psi, hR₁₂, hR₁, hR₂, hC, and_self, ↓reduceIte]
        have hgrass := subRank_union_add_inf (WbarMat m) R₁ R₂ C
        set d := Module.finrank ℚ
          (rowSpaceSub (WbarMat m) R₁ C ⊓ rowSpaceSub (WbarMat m) R₂ C : Submodule ℚ (C → ℚ))
        set K := Kset m (R₁ ∪ R₂) C
        set K₁ := Kset m R₁ C
        set K₂ := Kset m R₂ C
        set KS := K \ (K₁ ∪ K₂)
        have hK₁_sub : K₁ ⊆ K := by
          intro i hi
          have h := (Finset.mem_filter.mp hi).2
          exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,
            Finset.mem_union_left _ h.1, Finset.mem_union_left _ h.2.1,
            Finset.mem_union_left _ h.2.2.1, h.2.2.2⟩
        have hK₂_sub : K₂ ⊆ K := by
          intro i hi
          have h := (Finset.mem_filter.mp hi).2
          exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,
            Finset.mem_union_right _ h.1, Finset.mem_union_right _ h.2.1,
            Finset.mem_union_right _ h.2.2.1, h.2.2.2⟩
        have hK12_disj : Disjoint K₁ K₂ := by
          rw [Finset.disjoint_left]
          intro i hi₁ hi₂
          have ha₁ : RowIdx.a i ∈ R₁ := (Finset.mem_filter.mp hi₁).2.1
          have ha₂ : RowIdx.a i ∈ R₂ := (Finset.mem_filter.mp hi₂).2.1
          exact Finset.disjoint_left.mp hdisj ha₁ ha₂
        have hK_card : K.card = K₁.card + K₂.card + KS.card := by
          have hsub : K₁ ∪ K₂ ⊆ K := Finset.union_subset hK₁_sub hK₂_sub
          have hsdiff : KS.card = K.card - (K₁ ∪ K₂).card := Finset.card_sdiff_of_subset hsub
          have hunion := Finset.card_union_of_disjoint hK12_disj
          have hle : (K₁ ∪ K₂).card ≤ K.card := Finset.card_le_card hsub
          omega
        by_cases hk : K.card ≤ 1
        · omega
        · -- Now `K.card ≥ 2`; split into Cases 1, 2, 3
          by_cases hK₁ : K₁.Nonempty
          · by_cases hK₂ : K₂.Nonempty
            · -- **Case 1: `k₁ ≥ 1` and `k₂ ≥ 1`; show `d ≥ s + 1`**
              obtain ⟨i₁, hi₁⟩ := hK₁
              obtain ⟨i₂, hi₂⟩ := hK₂
              have hi₁_mem := (Finset.mem_filter.mp hi₁).2
              have hi₁_notKS : i₁ ∉ KS := by simp [KS, hi₁]
              have h1_in_S : onesVec C ∈
                  (rowSpaceSub (WbarMat m) R₁ C ⊓ rowSpaceSub (WbarMat m) R₂ C : Submodule ℚ (C → ℚ)) :=
                ⟨onesVec_mem_rowSpaceSub hi₁, onesVec_mem_rowSpaceSub hi₂⟩
              let v : Option KS → C → ℚ
                | none => onesVec C
                | some i => wVec R₁ C i.val
              have hv_mem : ∀ idx : Option KS, v idx ∈
                  (rowSpaceSub (WbarMat m) R₁ C ⊓ rowSpaceSub (WbarMat m) R₂ C : Submodule ℚ (C → ℚ)) := by
                intro idx
                cases idx with
                | none => exact h1_in_S
                | some i =>
                  have hiK : i.val ∈ K := (Finset.mem_sdiff.mp i.property).1
                  refine ⟨wVec_mem_rowSpaceSub R₁ C i.val, ?_⟩
                  have heq : wVec R₁ C i.val = onesVec C - wVec R₂ C i.val :=
                    eq_sub_of_add_eq (wVec_add_eq_ones hdisj hiK)
                  dsimp only [v]
                  rw [heq]
                  exact Submodule.sub_mem _ h1_in_S.2 (wVec_mem_rowSpaceSub R₂ C i.val)
              have hv_ind : LinearIndependent ℚ v := by
                rw [Fintype.linearIndependent_iff]
                intro g hg
                let ν : ℚ := g none
                let μ : KS → ℚ := fun i => g (some i)
                set α := ν + ∑ i : KS, μ i * cD R₁ i.val
                set β := ν + ∑ i : KS, μ i * cE R₁ i.val
                set γ := ν + ∑ i : KS, μ i * cF R₁ i.val
                have heval : ∀ j : Fin m, ColIdx.d j ∈ C → ColIdx.e j ∈ C → ColIdx.f j ∈ C →
                    (α + ∑ i : KS, if j = i.val then μ i * δD R₁ i.val else 0) = 0 ∧
                    (β + ∑ i : KS, if j = i.val then μ i * δE R₁ i.val else 0) = 0 ∧
                    (γ + ∑ i : KS, if j = i.val then μ i * δF R₁ i.val else 0) = 0 := by
                  intro j hd he hf
                  refine ⟨?_, ?_, ?_⟩
                  · have h := congrFun hg ⟨.d j, hd⟩
                    rw [Fintype.sum_option] at h
                    simp only [Pi.add_apply, Finset.sum_apply, Pi.smul_apply, Pi.zero_apply,
                      smul_eq_mul, v, onesVec, mul_one, wVec_eval_d R₁ C _ j hd, mul_add,
                      Finset.sum_add_distrib, mul_ite, mul_zero] at h
                    linarith
                  · have h := congrFun hg ⟨.e j, he⟩
                    rw [Fintype.sum_option] at h
                    simp only [Pi.add_apply, Finset.sum_apply, Pi.smul_apply, Pi.zero_apply,
                      smul_eq_mul, v, onesVec, mul_one, wVec_eval_e R₁ C _ j he, mul_add,
                      Finset.sum_add_distrib, mul_ite, mul_zero] at h
                    linarith
                  · have h := congrFun hg ⟨.f j, hf⟩
                    rw [Fintype.sum_option] at h
                    simp only [Pi.add_apply, Finset.sum_apply, Pi.smul_apply, Pi.zero_apply,
                      smul_eq_mul, v, onesVec, mul_one, wVec_eval_f R₁ C _ j hf, mul_add,
                      Finset.sum_add_distrib, mul_ite, mul_zero] at h
                    linarith
                have habc0 : α = 0 ∧ β = 0 ∧ γ = 0 := by
                  have h0 := heval i₁ hi₁_mem.2.2.2.1 hi₁_mem.2.2.2.2.1 hi₁_mem.2.2.2.2.2
                  have hne : ∀ i : KS, i₁ ≠ i.val := fun i heq => hi₁_notKS (heq ▸ i.property)
                  simp only [hne, ↓reduceIte, Finset.sum_const_zero, add_zero] at h0
                  exact h0
                have hμ0 : ∀ i : KS, μ i = 0 := by
                  intro i
                  have hiK : i.val ∈ K := (Finset.mem_sdiff.mp i.property).1
                  have hiNot : i.val ∉ K₁ ∪ K₂ := (Finset.mem_sdiff.mp i.property).2
                  have hi1 : i.val ∉ K₁ := fun h => hiNot (Finset.mem_union_left _ h)
                  have hi2 : i.val ∉ K₂ := fun h => hiNot (Finset.mem_union_right _ h)
                  have himem := (Finset.mem_filter.mp hiK).2
                  have hi_ev := heval i.val himem.2.2.2.1 himem.2.2.2.2.1 himem.2.2.2.2.2
                  rw [habc0.1, habc0.2.1, habc0.2.2, zero_add, zero_add, zero_add] at hi_ev
                  rcases hi_ev with ⟨hD_ev, hE_ev, hF_ev⟩
                  have hD : μ i * δD R₁ i.val = 0 := by
                    have hsum : (∑ j : KS, if i.val = j.val then μ j * δD R₁ j.val else 0) =
                        μ i * δD R₁ i.val := by
                      rw [Finset.sum_eq_single i]
                      · simp
                      · intro j _ hji; simp [show i.val ≠ j.val from fun h => hji (Subtype.ext h.symm)]
                      · intro h; exact (h (Finset.mem_univ i)).elim
                    rwa [hsum] at hD_ev
                  have hE : μ i * δE R₁ i.val = 0 := by
                    have hsum : (∑ j : KS, if i.val = j.val then μ j * δE R₁ j.val else 0) =
                        μ i * δE R₁ i.val := by
                      rw [Finset.sum_eq_single i]
                      · simp
                      · intro j _ hji; simp [show i.val ≠ j.val from fun h => hji (Subtype.ext h.symm)]
                      · intro h; exact (h (Finset.mem_univ i)).elim
                    rwa [hsum] at hE_ev
                  have hF : μ i * δF R₁ i.val = 0 := by
                    have hsum : (∑ j : KS, if i.val = j.val then μ j * δF R₁ j.val else 0) =
                        μ i * δF R₁ i.val := by
                      rw [Finset.sum_eq_single i]
                      · simp
                      · intro j _ hji; simp [show i.val ≠ j.val from fun h => hji (Subtype.ext h.symm)]
                      · intro h; exact (h (Finset.mem_univ i)).elim
                    rwa [hsum] at hF_ev
                  by_contra hμi
                  exact delta_ne_zero hiK hi1 hi2
                    ⟨(mul_eq_zero.mp hD).resolve_left hμi,
                     (mul_eq_zero.mp hE).resolve_left hμi,
                     (mul_eq_zero.mp hF).resolve_left hμi⟩
                have hν0 : ν = 0 := by
                  have hα := habc0.1
                  simp only [α, hμ0, zero_mul, Finset.sum_const_zero, add_zero] at hα
                  exact hα
                intro idx
                cases idx with
                | none => exact hν0
                | some i => exact hμ0 i
              have hd : KS.card + 1 ≤ d := by
                have h := card_le_finrank_of_linearIndependent hv_mem hv_ind
                simpa [Fintype.card_option] using h
              have hk1 : 1 ≤ K₁.card := Finset.Nonempty.card_pos ⟨i₁, hi₁⟩
              have hk2 : 1 ≤ K₂.card := Finset.Nonempty.card_pos ⟨i₂, hi₂⟩
              omega
            · -- **Case 2a: `k₁ ≥ 1` and `k₂ = 0`; show `d ≥ s`**
              obtain ⟨i₁, hi₁⟩ := hK₁
              have hd : KS.card ≤ d := lemma7_case2_bound hdisj hi₁
              have hk1 : 1 ≤ K₁.card := Finset.Nonempty.card_pos ⟨i₁, hi₁⟩
              have hk2 : K₂.card = 0 := Finset.not_nonempty_iff_eq_empty.mp hK₂ ▸ Finset.card_empty
              omega
          · by_cases hK₂ : K₂.Nonempty
            · -- **Case 2b: `k₁ = 0` and `k₂ ≥ 1`; symmetric to Case 2a**
              obtain ⟨i₂, hi₂⟩ := hK₂
              have hd' := lemma7_case2_bound hdisj.symm hi₂
              dsimp only at hd'
              have hKS_eq : Kset m (R₂ ∪ R₁) C \ (Kset m R₂ C ∪ Kset m R₁ C) = KS := by
                simp only [KS, K, K₁, K₂, Finset.union_comm]
              have hinf_eq :
                  (rowSpaceSub (WbarMat m) R₂ C ⊓ rowSpaceSub (WbarMat m) R₁ C : Submodule ℚ (C → ℚ)) =
                  (rowSpaceSub (WbarMat m) R₁ C ⊓ rowSpaceSub (WbarMat m) R₂ C : Submodule ℚ (C → ℚ)) :=
                inf_comm _ _
              rw [hKS_eq, hinf_eq] at hd'
              have hk1 : K₁.card = 0 := Finset.not_nonempty_iff_eq_empty.mp hK₁ ▸ Finset.card_empty
              have hk2 : 1 ≤ K₂.card := Finset.Nonempty.card_pos ⟨i₂, hi₂⟩
              omega
            · -- **Case 3: `k₁ = 0` and `k₂ = 0`; here `KS = K`, `s = k ≥ 2`, show `d ≥ s - 1`**
              have hK₁_empty : K₁ = ∅ := Finset.not_nonempty_iff_eq_empty.mp hK₁
              have hK₂_empty : K₂ = ∅ := Finset.not_nonempty_iff_eq_empty.mp hK₂
              have hKS_eq_K : KS = K := by simp [KS, hK₁_empty, hK₂_empty]
              have hKS_ge2 : 2 ≤ KS.card := by rw [hKS_eq_K]; omega
              have hKS_ne : KS.Nonempty := Finset.card_pos.mp (by omega)
              obtain ⟨i₀, hi₀⟩ := hKS_ne
              let KS' := KS.erase i₀
              let v : KS' → C → ℚ := fun i => wVec R₁ C i.val - wVec R₁ C i₀
              have hv_mem : ∀ i : KS', v i ∈
                  (rowSpaceSub (WbarMat m) R₁ C ⊓ rowSpaceSub (WbarMat m) R₂ C : Submodule ℚ (C → ℚ)) := by
                intro ⟨i, hi⟩
                have hiKS : i ∈ KS := Finset.mem_of_mem_erase hi
                have hiK : i ∈ K := (Finset.mem_sdiff.mp hiKS).1
                have hi₀K : i₀ ∈ K := (Finset.mem_sdiff.mp hi₀).1
                refine ⟨Submodule.sub_mem _ (wVec_mem_rowSpaceSub R₁ C i)
                          (wVec_mem_rowSpaceSub R₁ C i₀), ?_⟩
                have heq : wVec R₁ C i - wVec R₁ C i₀ = wVec R₂ C i₀ - wVec R₂ C i := by
                  have h1 := wVec_add_eq_ones hdisj hiK
                  have h0 := wVec_add_eq_ones hdisj hi₀K
                  funext y
                  have h1y := congrFun h1 y
                  have h0y := congrFun h0 y
                  simp only [Pi.sub_apply, Pi.add_apply] at h1y h0y ⊢
                  linarith
                dsimp only [v]
                rw [heq]
                exact Submodule.sub_mem _ (wVec_mem_rowSpaceSub R₂ C i₀)
                  (wVec_mem_rowSpaceSub R₂ C i)
              have hv_ind : LinearIndependent ℚ v := by
                rw [Fintype.linearIndependent_iff]
                intro μ hμ
                -- Extend `μ` to `μ' : Fin m → ℚ` on `KS` with `μ'(i₀) = -∑ μ`
                let μ' : Fin m → ℚ := fun j =>
                  if hj : j ∈ KS' then μ ⟨j, hj⟩
                  else if j = i₀ then -(∑ i : KS', μ i) else 0
                have hsum_μ' : ∑ j ∈ KS, μ' j = 0 := by
                  rw [← Finset.add_sum_erase KS μ' hi₀]
                  have hi₀_not : i₀ ∉ KS' := Finset.notMem_erase i₀ KS
                  have h0 : μ' i₀ = -(∑ i : KS', μ i) := by simp [μ', hi₀_not]
                  have hrest : ∑ j ∈ KS', μ' j = ∑ i : KS', μ i := by
                    rw [← Finset.sum_attach KS' μ']
                    refine Finset.sum_congr rfl fun i _ => ?_
                    simp [μ', i.property]
                  rw [h0, show KS.erase i₀ = KS' from rfl, hrest]
                  ring
                have hlin_μ' : ∑ j ∈ KS, μ' j • wVec R₁ C j = 0 := by
                  rw [← Finset.add_sum_erase KS (fun j => μ' j • wVec R₁ C j) hi₀]
                  have hi₀_not : i₀ ∉ KS' := Finset.notMem_erase i₀ KS
                  have h0 : μ' i₀ = -(∑ i : KS', μ i) := by simp [μ', hi₀_not]
                  have hrest : (∑ j ∈ KS', μ' j • wVec R₁ C j) = ∑ i : KS', μ i • wVec R₁ C i.val := by
                    rw [← Finset.sum_attach KS' (fun j => μ' j • wVec R₁ C j)]
                    refine Finset.sum_congr rfl fun i _ => ?_
                    simp [μ', i.property]
                  rw [h0, show KS.erase i₀ = KS' from rfl, hrest]
                  have hcomb : (-(∑ i : KS', μ i)) • wVec R₁ C i₀ + ∑ i : KS', μ i • wVec R₁ C i.val =
                      ∑ i : KS', μ i • v i := by
                    funext y
                    simp only [Pi.add_apply, Pi.smul_apply, Finset.sum_apply, smul_eq_mul, v,
                      Pi.sub_apply, mul_sub, Finset.sum_sub_distrib, neg_mul, Finset.sum_mul]
                    ring
                  rw [hcomb, hμ]
                set α := ∑ j ∈ KS, μ' j * cD R₁ j
                set β := ∑ j ∈ KS, μ' j * cE R₁ j
                set γ := ∑ j ∈ KS, μ' j * cF R₁ j
                have hdag : ∀ j ∈ KS,
                    μ' j * δD R₁ j = -α ∧ μ' j * δE R₁ j = -β ∧ μ' j * δF R₁ j = -γ := by
                  intro j hj
                  have hjK : j ∈ K := (Finset.mem_sdiff.mp hj).1
                  have hjmem := (Finset.mem_filter.mp hjK).2
                  refine ⟨?_, ?_, ?_⟩
                  · have h := congrFun hlin_μ' ⟨.d j, hjmem.2.2.2.1⟩
                    simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul,
                      wVec_eval_d R₁ C _ j hjmem.2.2.2.1, mul_add, Finset.sum_add_distrib,
                      mul_ite, mul_zero, Finset.sum_ite_eq, hj, ↓reduceIte] at h
                    linarith
                  · have h := congrFun hlin_μ' ⟨.e j, hjmem.2.2.2.2.1⟩
                    simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul,
                      wVec_eval_e R₁ C _ j hjmem.2.2.2.2.1, mul_add, Finset.sum_add_distrib,
                      mul_ite, mul_zero, Finset.sum_ite_eq, hj, ↓reduceIte] at h
                    linarith
                  · have h := congrFun hlin_μ' ⟨.f j, hjmem.2.2.2.2.2⟩
                    simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul,
                      wVec_eval_f R₁ C _ j hjmem.2.2.2.2.2, mul_add, Finset.sum_add_distrib,
                      mul_ite, mul_zero, Finset.sum_ite_eq, hj, ↓reduceIte] at h
                    linarith
                -- Show `(α, β, γ) = (0, 0, 0)` by ruling out Subcases 3a, 3b, 3c
                have habc0 : α = 0 ∧ β = 0 ∧ γ = 0 := by
                  by_contra hne0
                  -- Universal identity: `δD - δE + δF = 0`, hence `β = α + γ`
                  have hβ_eq : β = α + γ := by
                    have h0 := hdag i₀ hi₀
                    have hδ : δD R₁ i₀ - δE R₁ i₀ + δF R₁ i₀ = 0 := by
                      unfold δD δE δF; ring
                    have : μ' i₀ * (δD R₁ i₀ - δE R₁ i₀ + δF R₁ i₀) = 0 := by rw [hδ, mul_zero]
                    linarith
                  -- At least one of `α, β, γ` is `0` (two of the 3 Booleans at `i₀` agree)
                  have hone0 : γ = 0 ∨ β = 0 ∨ α = 0 := by
                    have h0 := hdag i₀ hi₀
                    by_cases ha : RowIdx.a i₀ ∈ R₁ <;> by_cases hb : RowIdx.b i₀ ∈ R₁ <;>
                      by_cases hc : RowIdx.c i₀ ∈ R₁
                    · left; simp [δF, hb, hc] at h0; linarith
                    · right; right; simp [δD, ha, hb] at h0; linarith
                    · right; left; simp [δE, ha, hc] at h0; linarith
                    · left; simp [δF, hb, hc] at h0; linarith
                    · left; simp [δF, hb, hc] at h0; linarith
                    · right; left; simp [δE, ha, hc] at h0; linarith
                    · right; right; simp [δD, ha, hb] at h0; linarith
                    · left; simp [δF, hb, hc] at h0; linarith
                  have hKS_pos : (KS.card : ℚ) ≠ 0 := by
                    have : (2 : ℚ) ≤ (KS.card : ℚ) := by exact_mod_cast hKS_ge2
                    linarith
                  rcases hone0 with hγ0 | hβ0 | hα0
                  · -- **Subcase 3a: `γ = 0`, `α = β ≠ 0`**
                    have hαne : α ≠ 0 := by intro hα; apply hne0; exact ⟨hα, by linarith, hγ0⟩
                    have hterm : ∀ j ∈ KS,
                        μ' j * cF R₁ j = (if RowIdx.a j ∈ R₁ then -α else 0) ∧
                        (RowIdx.a j ∉ R₁ → μ' j = α) := by
                      intro j hj
                      have hd := hdag j hj
                      have hjK : j ∈ K := (Finset.mem_sdiff.mp hj).1
                      have hj1 : j ∉ K₁ := fun h => (Finset.mem_sdiff.mp hj).2 (Finset.mem_union_left _ h)
                      have hj2 : j ∉ K₂ := fun h => (Finset.mem_sdiff.mp hj).2 (Finset.mem_union_right _ h)
                      have hμne : μ' j ≠ 0 := by
                        intro h0; rw [h0, zero_mul] at hd; exact hαne (by linarith)
                      have hδF0 : δF R₁ j = 0 :=
                        (mul_eq_zero.mp (by linarith [hd.2.2, hγ0])).resolve_left hμne
                      by_cases ha : RowIdx.a j ∈ R₁ <;> by_cases hb : RowIdx.b j ∈ R₁ <;>
                        by_cases hc : RowIdx.c j ∈ R₁
                      · exfalso; exact delta_ne_zero hjK hj1 hj2 (by simp [δD, δE, δF, ha, hb, hc])
                      · exfalso; simp [δF, hb, hc] at hδF0
                      · exfalso; simp [δF, hb, hc] at hδF0
                      · simp only [δD, cF, ha, hb, hc, ↓reduceIte, sub_zero, add_zero, mul_one] at hd ⊢
                        exact ⟨by linarith, fun h => False.elim (h trivial)⟩
                      · simp only [δD, cF, ha, hb, hc, ↓reduceIte, zero_sub, mul_neg_one] at hd ⊢
                        exact ⟨by ring, fun _ => by linarith⟩
                      · exfalso; simp [δF, hb, hc] at hδF0
                      · exfalso; simp [δF, hb, hc] at hδF0
                      · exfalso; exact delta_ne_zero hjK hj1 hj2 (by simp [δD, δE, δF, ha, hb, hc])
                    have hsumF : ∑ j ∈ KS, (if RowIdx.a j ∈ R₁ then -α else 0) = 0 := by
                      calc ∑ j ∈ KS, (if RowIdx.a j ∈ R₁ then -α else 0)
                          = ∑ j ∈ KS, μ' j * cF R₁ j :=
                            Finset.sum_congr rfl fun j hj => (hterm j hj).1.symm
                        _ = γ := rfl
                        _ = 0 := hγ0
                    have hcount0 : ((KS.filter (fun j => RowIdx.a j ∈ R₁)).card : ℚ) * (-α) = 0 := by
                      rw [← Finset.sum_filter] at hsumF
                      simpa [Finset.sum_const, nsmul_eq_mul] using hsumF
                    have hfilt0 : (KS.filter (fun j => RowIdx.a j ∈ R₁)).card = 0 := by
                      have hneg : -α ≠ 0 := neg_ne_zero.mpr hαne
                      exact_mod_cast (mul_eq_zero.mp hcount0).resolve_right hneg
                    have hnoA : ∀ j ∈ KS, RowIdx.a j ∉ R₁ := by
                      intro j hj ha
                      have hpos : 0 < (KS.filter (fun j => RowIdx.a j ∈ R₁)).card :=
                        Finset.card_pos.mpr ⟨j, Finset.mem_filter.mpr ⟨hj, ha⟩⟩
                      omega
                    have hallα : ∑ j ∈ KS, μ' j = (KS.card : ℚ) * α := by
                      calc ∑ j ∈ KS, μ' j = ∑ _j ∈ KS, α :=
                            Finset.sum_congr rfl fun j hj => (hterm j hj).2 (hnoA j hj)
                        _ = (KS.card : ℚ) * α := by simp [Finset.sum_const, nsmul_eq_mul]
                    rw [hsum_μ'] at hallα
                    exact hαne ((mul_eq_zero.mp hallα.symm).resolve_left hKS_pos)
                  · -- **Subcase 3b: `β = 0`, `γ = -α ≠ 0`**
                    have hαne : α ≠ 0 := by intro hα; apply hne0; exact ⟨hα, hβ0, by linarith⟩
                    have hterm : ∀ j ∈ KS,
                        μ' j * cE R₁ j = (if RowIdx.a j ∈ R₁ then -α else 0) ∧
                        (RowIdx.a j ∉ R₁ → μ' j = α) := by
                      intro j hj
                      have hd := hdag j hj
                      have hjK : j ∈ K := (Finset.mem_sdiff.mp hj).1
                      have hj1 : j ∉ K₁ := fun h => (Finset.mem_sdiff.mp hj).2 (Finset.mem_union_left _ h)
                      have hj2 : j ∉ K₂ := fun h => (Finset.mem_sdiff.mp hj).2 (Finset.mem_union_right _ h)
                      have hμne : μ' j ≠ 0 := by
                        intro h0; rw [h0, zero_mul] at hd; exact hαne (by linarith)
                      have hδE0 : δE R₁ j = 0 :=
                        (mul_eq_zero.mp (by linarith [hd.2.1, hβ0])).resolve_left hμne
                      by_cases ha : RowIdx.a j ∈ R₁ <;> by_cases hb : RowIdx.b j ∈ R₁ <;>
                        by_cases hc : RowIdx.c j ∈ R₁
                      · exfalso; exact delta_ne_zero hjK hj1 hj2 (by simp [δD, δE, δF, ha, hb, hc])
                      · exfalso; simp [δE, ha, hc] at hδE0
                      · simp only [δD, cE, ha, hb, hc, ↓reduceIte, sub_zero, mul_one] at hd ⊢
                        exact ⟨by linarith, fun h => False.elim (h trivial)⟩
                      · exfalso; simp [δE, ha, hc] at hδE0
                      · exfalso; simp [δE, ha, hc] at hδE0
                      · simp only [δD, cE, ha, hb, hc, ↓reduceIte, zero_sub, mul_neg_one,
                          mul_zero] at hd ⊢
                        exact ⟨trivial, fun _ => by linarith⟩
                      · exfalso; simp [δE, ha, hc] at hδE0
                      · exfalso; exact delta_ne_zero hjK hj1 hj2 (by simp [δD, δE, δF, ha, hb, hc])
                    have hsumE : ∑ j ∈ KS, (if RowIdx.a j ∈ R₁ then -α else 0) = 0 := by
                      calc ∑ j ∈ KS, (if RowIdx.a j ∈ R₁ then -α else 0)
                          = ∑ j ∈ KS, μ' j * cE R₁ j :=
                            Finset.sum_congr rfl fun j hj => (hterm j hj).1.symm
                        _ = β := rfl
                        _ = 0 := hβ0
                    have hcount0 : ((KS.filter (fun j => RowIdx.a j ∈ R₁)).card : ℚ) * (-α) = 0 := by
                      rw [← Finset.sum_filter] at hsumE
                      simpa [Finset.sum_const, nsmul_eq_mul] using hsumE
                    have hfilt0 : (KS.filter (fun j => RowIdx.a j ∈ R₁)).card = 0 := by
                      have hneg : -α ≠ 0 := neg_ne_zero.mpr hαne
                      exact_mod_cast (mul_eq_zero.mp hcount0).resolve_right hneg
                    have hnoA : ∀ j ∈ KS, RowIdx.a j ∉ R₁ := by
                      intro j hj ha
                      have hpos : 0 < (KS.filter (fun j => RowIdx.a j ∈ R₁)).card :=
                        Finset.card_pos.mpr ⟨j, Finset.mem_filter.mpr ⟨hj, ha⟩⟩
                      omega
                    have hallα : ∑ j ∈ KS, μ' j = (KS.card : ℚ) * α := by
                      calc ∑ j ∈ KS, μ' j = ∑ _j ∈ KS, α :=
                            Finset.sum_congr rfl fun j hj => (hterm j hj).2 (hnoA j hj)
                        _ = (KS.card : ℚ) * α := by simp [Finset.sum_const, nsmul_eq_mul]
                    rw [hsum_μ'] at hallα
                    exact hαne ((mul_eq_zero.mp hallα.symm).resolve_left hKS_pos)
                  · -- **Subcase 3c: `α = 0`, `β = γ ≠ 0`**
                    have hβne : β ≠ 0 := by intro hβ; apply hne0; exact ⟨hα0, hβ, by linarith⟩
                    have hterm : ∀ j ∈ KS,
                        μ' j * cD R₁ j = (if RowIdx.c j ∈ R₁ then β else 0) ∧
                        (RowIdx.c j ∉ R₁ → μ' j = -β) := by
                      intro j hj
                      have hd := hdag j hj
                      have hjK : j ∈ K := (Finset.mem_sdiff.mp hj).1
                      have hj1 : j ∉ K₁ := fun h => (Finset.mem_sdiff.mp hj).2 (Finset.mem_union_left _ h)
                      have hj2 : j ∉ K₂ := fun h => (Finset.mem_sdiff.mp hj).2 (Finset.mem_union_right _ h)
                      have hμne : μ' j ≠ 0 := by
                        intro h0; rw [h0, zero_mul] at hd; exact hβne (by linarith)
                      have hδD0 : δD R₁ j = 0 :=
                        (mul_eq_zero.mp (by linarith [hd.1, hα0])).resolve_left hμne
                      by_cases ha : RowIdx.a j ∈ R₁ <;> by_cases hb : RowIdx.b j ∈ R₁ <;>
                        by_cases hc : RowIdx.c j ∈ R₁
                      · exfalso; exact delta_ne_zero hjK hj1 hj2 (by simp [δD, δE, δF, ha, hb, hc])
                      · simp only [δE, cD, ha, hc, ↓reduceIte, sub_zero, mul_one, mul_zero] at hd ⊢
                        exact ⟨trivial, fun _ => by linarith⟩
                      · exfalso; simp [δD, ha, hb] at hδD0
                      · exfalso; simp [δD, ha, hb] at hδD0
                      · exfalso; simp [δD, ha, hb] at hδD0
                      · exfalso; simp [δD, ha, hb] at hδD0
                      · simp only [δE, cD, ha, hc, ↓reduceIte, zero_sub, mul_neg_one,
                          mul_one] at hd ⊢
                        exact ⟨by linarith, fun h => False.elim (h trivial)⟩
                      · exfalso; exact delta_ne_zero hjK hj1 hj2 (by simp [δD, δE, δF, ha, hb, hc])
                    have hsumD : ∑ j ∈ KS, (if RowIdx.c j ∈ R₁ then β else 0) = 0 := by
                      calc ∑ j ∈ KS, (if RowIdx.c j ∈ R₁ then β else 0)
                          = ∑ j ∈ KS, μ' j * cD R₁ j :=
                            Finset.sum_congr rfl fun j hj => (hterm j hj).1.symm
                        _ = α := rfl
                        _ = 0 := hα0
                    have hcount0 : ((KS.filter (fun j => RowIdx.c j ∈ R₁)).card : ℚ) * β = 0 := by
                      rw [← Finset.sum_filter] at hsumD
                      simpa [Finset.sum_const, nsmul_eq_mul] using hsumD
                    have hfilt0 : (KS.filter (fun j => RowIdx.c j ∈ R₁)).card = 0 := by
                      exact_mod_cast (mul_eq_zero.mp hcount0).resolve_right hβne
                    have hnoC : ∀ j ∈ KS, RowIdx.c j ∉ R₁ := by
                      intro j hj hc
                      have hpos : 0 < (KS.filter (fun j => RowIdx.c j ∈ R₁)).card :=
                        Finset.card_pos.mpr ⟨j, Finset.mem_filter.mpr ⟨hj, hc⟩⟩
                      omega
                    have hallβ : ∑ j ∈ KS, μ' j = (KS.card : ℚ) * (-β) := by
                      calc ∑ j ∈ KS, μ' j = ∑ _j ∈ KS, (-β) :=
                            Finset.sum_congr rfl fun j hj => (hterm j hj).2 (hnoC j hj)
                        _ = (KS.card : ℚ) * (-β) := by simp [Finset.sum_const, nsmul_eq_mul]
                    rw [hsum_μ'] at hallβ
                    have hneg : -β = 0 := (mul_eq_zero.mp hallβ.symm).resolve_left hKS_pos
                    exact hβne (by linarith)
                -- Now `(α, β, γ) = (0, 0, 0)` forces `μ i = 0` for all `i : KS'`
                intro ⟨j, hj⟩
                have hjKS : j ∈ KS := Finset.mem_of_mem_erase hj
                have hjK : j ∈ K := (Finset.mem_sdiff.mp hjKS).1
                have hj1 : j ∉ K₁ := fun h => (Finset.mem_sdiff.mp hjKS).2 (Finset.mem_union_left _ h)
                have hj2 : j ∉ K₂ := fun h => (Finset.mem_sdiff.mp hjKS).2 (Finset.mem_union_right _ h)
                have hd := hdag j hjKS
                rw [habc0.1, habc0.2.1, habc0.2.2, neg_zero] at hd
                have hμj : μ' j = 0 := by
                  by_contra hne
                  exact delta_ne_zero hjK hj1 hj2
                    ⟨(mul_eq_zero.mp hd.1).resolve_left hne,
                     (mul_eq_zero.mp hd.2.1).resolve_left hne,
                     (mul_eq_zero.mp hd.2.2).resolve_left hne⟩
                simpa [μ', hj] using hμj
              have hd : KS.card - 1 ≤ d := by
                have h := card_le_finrank_of_linearIndependent hv_mem hv_ind
                rw [Fintype.card_coe, Finset.card_erase_of_mem hi₀] at h
                exact h
              rw [hKS_eq_K] at hd
              rw [hK₁_empty, hK₂_empty, Finset.card_empty] at *
              omega
      · have hR₂e : R₂ = ∅ := Finset.not_nonempty_iff_eq_empty.mp hR₂
        subst hR₂e
        simp [Psi]
    · have hR₁e : R₁ = ∅ := Finset.not_nonempty_iff_eq_empty.mp hR₁
      subst hR₁e
      simp [Psi]
  · simp [Psi, hC]

/-- **Lemma 7(2) (Column-partition subadditivity of `Ψ`):** For disjoint `C₁, C₂ ⊆ Y_m`,
`Ψ(R, C₁ ∪ C₂) ≤ Ψ(R, C₁) + Ψ(R, C₂)`. -/
theorem lemma7_psi_subadd_col (m : ℕ) (R : Finset (RowIdx m)) (C₁ C₂ : Finset (ColIdx m))
    (hdisj : Disjoint C₁ C₂) :
    Psi m R (C₁ ∪ C₂) ≤ Psi m R C₁ + Psi m R C₂ := by
  rw [lemma6_psi_symm m R (C₁ ∪ C₂), lemma6_psi_symm m R C₁, lemma6_psi_symm m R C₂,
      Finset.map_union]
  apply lemma7_psi_subadd_row
  rw [Finset.disjoint_left]
  intro x hx₁ hx₂
  rcases Finset.mem_map.mp hx₁ with ⟨y₁, hy₁, rfl⟩
  rcases Finset.mem_map.mp hx₂ with ⟨y₂, hy₂, h⟩
  have hy : y₁ = y₂ := (tau m).symm.injective h.symm
  subst hy
  exact Finset.disjoint_left.mp hdisj hy₁ hy₂

/-- Induction from leaves to root: `Ψ(R, C) ≤ T.zeroLeaves` whenever `T` agrees with `W m` on `R × C`. -/
lemma psi_le_zeroLeaves (m : ℕ) (T : Protocol (RowIdx m) (ColIdx m)) :
    ∀ (R : Finset (RowIdx m)) (C : Finset (ColIdx m)),
      (∀ x ∈ R, ∀ y ∈ C, T.eval x y = W m x y) →
      Psi m R C ≤ T.zeroLeaves := by
  induction T with
  | leaf b =>
    intro R C hT
    cases b with
    | false =>
      have h := lemma6_psi_zero_rect m R C (fun x hx y hy => (hT x hx y hy).symm)
      rw [h]; split_ifs <;> simp [Protocol.zeroLeaves]
    | true =>
      have h := lemma6_psi_one_rect m R C (fun x hx y hy => (hT x hx y hy).symm)
      rw [h]; exact Nat.zero_le _
  | alice g l r ihl ihr =>
    intro R C hT
    let R₁ := R.filter (fun x => g x = true)
    let R₀ := R.filter (fun x => g x = false)
    have hU : R₁ ∪ R₀ = R := by
      ext x
      simp only [Finset.mem_union, Finset.mem_filter, R₁, R₀]
      cases g x <;> simp
    have hdisj : Disjoint R₁ R₀ := by
      rw [Finset.disjoint_left]
      intro x hx₁ hx₀
      have h1 := (Finset.mem_filter.mp hx₁).2
      have h0 := (Finset.mem_filter.mp hx₀).2
      rw [h1] at h0; exact Bool.noConfusion h0
    have hl : Psi m R₁ C ≤ l.zeroLeaves := by
      apply ihl R₁ C
      intro x hx y hy
      have hxR := (Finset.mem_filter.mp hx).1
      have hgx := (Finset.mem_filter.mp hx).2
      simpa [Protocol.eval, hgx] using hT x hxR y hy
    have hr : Psi m R₀ C ≤ r.zeroLeaves := by
      apply ihr R₀ C
      intro x hx y hy
      have hxR := (Finset.mem_filter.mp hx).1
      have hgx := (Finset.mem_filter.mp hx).2
      simpa [Protocol.eval, hgx] using hT x hxR y hy
    rw [← hU]
    exact le_trans (lemma7_psi_subadd_row m R₁ R₀ C hdisj) (Nat.add_le_add hl hr)
  | bob h l r ihl ihr =>
    intro R C hT
    let C₁ := C.filter (fun y => h y = true)
    let C₀ := C.filter (fun y => h y = false)
    have hU : C₁ ∪ C₀ = C := by
      ext y
      simp only [Finset.mem_union, Finset.mem_filter, C₁, C₀]
      cases h y <;> simp
    have hdisj : Disjoint C₁ C₀ := by
      rw [Finset.disjoint_left]
      intro y hy₁ hy₀
      have h1 := (Finset.mem_filter.mp hy₁).2
      have h0 := (Finset.mem_filter.mp hy₀).2
      rw [h1] at h0; exact Bool.noConfusion h0
    have hl : Psi m R C₁ ≤ l.zeroLeaves := by
      apply ihl R C₁
      intro x hx y hy
      have hyC := (Finset.mem_filter.mp hy).1
      have hhy := (Finset.mem_filter.mp hy).2
      simpa [Protocol.eval, hhy] using hT x hx y hyC
    have hr : Psi m R C₀ ≤ r.zeroLeaves := by
      apply ihr R C₀
      intro x hx y hy
      have hyC := (Finset.mem_filter.mp hy).1
      have hhy := (Finset.mem_filter.mp hy).2
      simpa [Protocol.eval, hhy] using hT x hx y hyC
    rw [← hU]
    exact le_trans (lemma7_psi_subadd_col m R C₁ C₀ hdisj) (Nat.add_le_add hl hr)

/-- **Theorem 1 (for `W_m`, `m ≥ 2`):** `C^P_0(W_m) = 3m`, `C^P_1(W_m) = 2m`, `C^P(W_m) = 5m`,
and `C^P_0(W_m) / C^P_1(W_m) = 3 / 2`. -/
theorem theorem1_Wm (m : ℕ) (hm : 2 ≤ m) :
    CP0 (W m) = 3 * m ∧
    CP1 (W m) = 2 * m ∧
    CP (W m) = 5 * m ∧
    (CP0 (W m) : ℚ) / (CP1 (W m) : ℚ) = 3 / 2 := by
  have hCP1 : CP1 (W m) = 2 * m := lemma4_CP1 m hm
  have hCP0 : CP0 (W m) = 3 * m := by
    apply le_antisymm
    · exact (prop3_upper_bounds m hm).1
    · apply le_CP0 ⟨protoW m hm, protoW_computes m hm⟩
      intro T hT
      have hpsi := psi_le_zeroLeaves m T Finset.univ Finset.univ (fun x _ y _ => hT x y)
      have hneR : (Finset.univ : Finset (RowIdx m)).Nonempty := ⟨.a ⟨0, by omega⟩, Finset.mem_univ _⟩
      have hneC : (Finset.univ : Finset (ColIdx m)).Nonempty := ⟨.d ⟨0, by omega⟩, Finset.mem_univ _⟩
      have hK : Kset m Finset.univ Finset.univ = Finset.univ := by
        ext i; simp [Kset]
      have hpsi_val : Psi m Finset.univ Finset.univ =
          subRank (WbarMat m) Finset.univ Finset.univ + (m - 1) := by
        simp [Psi, hneR, hneC, hK]
      have hrank := lemma5_rank_WbarMat m hm
      omega
  have hCP : CP (W m) = 5 * m := by
    apply le_antisymm
    · exact (prop3_upper_bounds m hm).2.2
    · have hsum := CP0_add_CP1_le_CP ⟨protoW m hm, protoW_computes m hm⟩
      omega
  have hrat : (CP0 (W m) : ℚ) / (CP1 (W m) : ℚ) = 3 / 2 := by
    rw [hCP0, hCP1]
    push_cast
    have hm0 : (m : ℚ) ≠ 0 := by exact_mod_cast (show m ≠ 0 by omega)
    rw [div_eq_div_iff (by positivity) (by norm_num)]
    ring
  exact ⟨hCP0, hCP1, hCP, hrat⟩

/-! ## Section 6: Boolean Cube Domain `{0,1}ⁿ × {0,1}ⁿ`, Complement, and `3/2` Sharpness -/

/-- Padded Boolean-cube function `f_n : {0,1}ⁿ × {0,1}ⁿ → {0,1}` (`n ≥ 3`, `m := ⌊2ⁿ / 3⌋ ≥ 2`)
satisfying Pálvölgyi's domain convention (`szakdolgozat.tex`, line 157; `PROOF.md` §6). -/
noncomputable def f_n (n : ℕ) (hn : 3 ≤ n) : (Fin n → Bool) → (Fin n → Bool) → Bool :=
  let m := 2 ^ n / 3
  let hcardB : Fintype.card (Fin n → Bool) = 2 ^ n := by simp
  let eBool : (Fin n → Bool) ≃ Fin (2 ^ n) := Fintype.equivFinOfCardEq hcardB
  let eRow : RowIdx m ≃ Fin (3 * m) := Fintype.equivFinOfCardEq (card_RowIdx m)
  have h3m : 1 ≤ 3 * m := by
    have hpow : 8 ≤ 2 ^ n := le_trans (by decide : 8 ≤ 2 ^ 3) (Nat.pow_le_pow_right (by omega) hn)
    omega
  let πX : (Fin n → Bool) → RowIdx m := fun u =>
    eRow.symm ⟨min (eBool u).val (3 * m - 1), by omega⟩
  let πY : (Fin n → Bool) → ColIdx m := fun v => tau m (πX v)
  fun u v => W m (πX u) (πY v)

/-- Boolean complement `f̄_n := ¬ f_n` on `{0,1}ⁿ × {0,1}ⁿ`. -/
noncomputable def f_n_comp (n : ℕ) (hn : 3 ≤ n) : (Fin n → Bool) → (Fin n → Bool) → Bool :=
  fun u v => !(f_n n hn u v)

/-- **Theorem 1 (Boolean cube `{0,1}ⁿ × {0,1}ⁿ` and complement):** For every `n ≥ 3` and
`m := 2 ^ n / 3 ≥ 2`, `f_n` achieves `C^P_0 = 3m`, `C^P_1 = 2m`, `C^P = 5m`, `C^P_0/C^P_1 = 3/2`,
while `f_n_comp` achieves `C^P_0 = 2m`, `C^P_1 = 3m`, `C^P = 5m`, `C^P_1/C^P_0 = 3/2`. -/
theorem theorem1_fn (n : ℕ) (hn : 3 ≤ n) :
    let m := 2 ^ n / 3
    (CP0 (f_n n hn) = 3 * m ∧
     CP1 (f_n n hn) = 2 * m ∧
     CP (f_n n hn) = 5 * m ∧
     (CP0 (f_n n hn) : ℚ) / (CP1 (f_n n hn) : ℚ) = 3 / 2) ∧
    (CP0 (f_n_comp n hn) = 2 * m ∧
     CP1 (f_n_comp n hn) = 3 * m ∧
     CP (f_n_comp n hn) = 5 * m ∧
     (CP1 (f_n_comp n hn) : ℚ) / (CP0 (f_n_comp n hn) : ℚ) = 3 / 2) := by
  let m := 2 ^ n / 3
  have hpow : 8 ≤ 2 ^ n := le_trans (by decide : 8 ≤ 2 ^ 3) (Nat.pow_le_pow_right (by omega) hn)
  have hm : 2 ≤ m := by omega
  have h3m_le : 3 * m ≤ 2 ^ n := by omega
  have h3m_pos : 1 ≤ 3 * m := by omega
  let hcardB : Fintype.card (Fin n → Bool) = 2 ^ n := by simp
  let eBool : (Fin n → Bool) ≃ Fin (2 ^ n) := Fintype.equivFinOfCardEq hcardB
  let eRow : RowIdx m ≃ Fin (3 * m) := Fintype.equivFinOfCardEq (card_RowIdx m)
  let πX : (Fin n → Bool) → RowIdx m := fun u =>
    eRow.symm ⟨min (eBool u).val (3 * m - 1), by omega⟩
  let πY : (Fin n → Bool) → ColIdx m := fun v => tau m (πX v)
  let σX : RowIdx m → (Fin n → Bool) := fun x =>
    eBool.symm ⟨(eRow x).val, by have := (eRow x).isLt; omega⟩
  let σY : ColIdx m → (Fin n → Bool) := fun y => σX ((tau m).symm y)
  have hX : ∀ x : RowIdx m, πX (σX x) = x := by
    intro x
    have hxlt : (eRow x).val < 3 * m := (eRow x).isLt
    have hmin : min (eRow x).val (3 * m - 1) = (eRow x).val := by omega
    simp only [πX, σX, Equiv.apply_symm_apply]
    have hfin : (⟨min (eRow x).val (3 * m - 1), by omega⟩ : Fin (3 * m)) = eRow x := by
      ext; exact hmin
    rw [hfin, Equiv.symm_apply_apply]
  have hY : ∀ y : ColIdx m, πY (σY y) = y := by
    intro y
    simp only [πY, σY, hX, Equiv.apply_symm_apply]
  have hpb := CP_pullback_eq (W m) πX πY σX σY hX hY
  have hfn_eq : (fun u v => W m (πX u) (πY v)) = f_n n hn := rfl
  rw [hfn_eq] at hpb
  have hWm := theorem1_Wm m hm
  have hcomp := CP_comp_eq (f_n n hn)
  have hfn0 : CP0 (f_n n hn) = 3 * m := hpb.2.1.trans hWm.1
  have hfn1 : CP1 (f_n n hn) = 2 * m := hpb.2.2.trans hWm.2.1
  have hfnL : CP (f_n n hn) = 5 * m := hpb.1.trans hWm.2.2.1
  have hfnR : (CP0 (f_n n hn) : ℚ) / (CP1 (f_n n hn) : ℚ) = 3 / 2 := by
    rw [hpb.2.1, hpb.2.2]; exact hWm.2.2.2
  have hcfn0 : CP0 (f_n_comp n hn) = 2 * m := hcomp.2.1.trans hfn1
  have hcfn1 : CP1 (f_n_comp n hn) = 3 * m := hcomp.2.2.trans hfn0
  have hcfnL : CP (f_n_comp n hn) = 5 * m := hcomp.1.trans hfnL
  have hcfnR : (CP1 (f_n_comp n hn) : ℚ) / (CP0 (f_n_comp n hn) : ℚ) = 3 / 2 := by
    rw [hcfn1, hcfn0, ← hfn0, ← hfn1]; exact hfnR
  exact ⟨⟨hfn0, hfn1, hfnL, hfnR⟩, ⟨hcfn0, hcfn1, hcfnL, hcfnR⟩⟩

/-- Helper: `5 * (2 ^ n / 3)` grows unboundedly with `n ≥ 3`. -/
lemma exists_n_with_large_m (M : ℕ) : ∃ n : ℕ, 3 ≤ n ∧ M ≤ 2 ^ n / 3 := by
  refine ⟨max 3 (3 * M + 3), le_max_left _ _, ?_⟩
  have h1 : 3 * M + 3 ≤ max 3 (3 * M + 3) := le_max_right _ _
  have h2 : max 3 (3 * M + 3) < 2 ^ max 3 (3 * M + 3) := Nat.lt_two_pow_self
  omega

/-- **Corollary 2(a) (No multiplicative or additive improvement of `3/2` for `C^P_0 / C^P_1`):**
For any `c, b : ℚ` with `c < 3/2` (or `c = 3/2 ∧ 0 < b`) and any threshold `M : ℕ`, there exists
`n ≥ 3` and `f : {0,1}ⁿ × {0,1}ⁿ → {0,1}` with `CP f ≥ M`, `CP0 f / CP1 f = 3/2`, and
`CP0 f > c * CP1 f - b`. -/
theorem corollary2_no_improvement_CP0 (c b : ℚ) (himp : c < 3 / 2 ∨ (c = 3 / 2 ∧ 0 < b)) (M : ℕ) :
    ∃ (n : ℕ) (f : (Fin n → Bool) → (Fin n → Bool) → Bool),
      M ≤ CP f ∧
      (CP0 f : ℚ) / (CP1 f : ℚ) = 3 / 2 ∧
      c * (CP1 f : ℚ) - b < (CP0 f : ℚ) := by
  rcases himp with hlt | ⟨rfl, hbpos⟩
  · -- Pick `n` so large that `(3/2 - c) * (2 * m) > -b` and `5 * m ≥ M`
    have hgap : 0 < 3 / 2 - c := by linarith
    obtain ⟨K, hK⟩ := exists_nat_gt ((-b) / (2 * (3 / 2 - c)))
    obtain ⟨n, hn, hm_ge⟩ := exists_n_with_large_m (max M K)
    refine ⟨n, f_n n hn, ?_, ?_, ?_⟩
    · have h := (theorem1_fn n hn).1
      rw [h.2.2.1]; have : M ≤ 2 ^ n / 3 := le_trans (le_max_left M K) hm_ge; omega
    · exact (theorem1_fn n hn).1.2.2.2
    · have h := (theorem1_fn n hn).1
      rw [h.1, h.2.1]
      push_cast
      have hK_le : (K : ℚ) ≤ ((2 ^ n / 3 : ℕ) : ℚ) := by
        exact_mod_cast le_trans (le_max_right M K) hm_ge
      have hgt : (-b) / (2 * (3 / 2 - c)) < ((2 ^ n / 3 : ℕ) : ℚ) := lt_of_lt_of_le hK hK_le
      have hmul : -b < ((2 ^ n / 3 : ℕ) : ℚ) * (2 * (3 / 2 - c)) :=
        (div_lt_iff₀ (by linarith)).mp hgt
      linarith
  · obtain ⟨n, hn, hm_ge⟩ := exists_n_with_large_m M
    refine ⟨n, f_n n hn, ?_, ?_, ?_⟩
    · have h := (theorem1_fn n hn).1
      rw [h.2.2.1]; omega
    · exact (theorem1_fn n hn).1.2.2.2
    · have h := (theorem1_fn n hn).1
      rw [h.1, h.2.1]
      push_cast
      linarith

/-- **Corollary 2(b) (Symmetric sharpness for `C^P_1 / C^P_0` via complement `f̄_n`).** -/
theorem corollary2_no_improvement_CP1 (c b : ℚ) (himp : c < 3 / 2 ∨ (c = 3 / 2 ∧ 0 < b)) (M : ℕ) :
    ∃ (n : ℕ) (f : (Fin n → Bool) → (Fin n → Bool) → Bool),
      M ≤ CP f ∧
      (CP1 f : ℚ) / (CP0 f : ℚ) = 3 / 2 ∧
      c * (CP0 f : ℚ) - b < (CP1 f : ℚ) := by
  obtain ⟨n, f, hM, hrat, hgt⟩ := corollary2_no_improvement_CP0 c b himp M
  refine ⟨n, fun x y => !(f x y), ?_, ?_, ?_⟩
  · have hc := CP_comp_eq f; rwa [hc.1]
  · have hc := CP_comp_eq f; rwa [hc.2.1, hc.2.2]
  · have hc := CP_comp_eq f; rwa [hc.2.1, hc.2.2]

/-- **Corollary 2(c) (Refutation of `C^P_0(f)/C^P_1(f) → 1` as `C^P(f) → ∞`):**
Pálvölgyi's conjectured impossibility (`szakdolgozat.tex`, line 458) is confirmed:
`C^P_0(f)/C^P_1(f)` does NOT tend to `1` as `C^P(f) → ∞`, even restricted to `{0,1}ⁿ × {0,1}ⁿ`. -/
theorem corollary2_not_tendsto_one :
    ¬ (∀ ε : ℚ, 0 < ε → ∃ M : ℕ,
        ∀ (n : ℕ) (f : (Fin n → Bool) → (Fin n → Bool) → Bool),
          M ≤ CP f → |(CP0 f : ℚ) / (CP1 f : ℚ) - 1| < ε) := by
  intro hlim
  obtain ⟨M, hM⟩ := hlim (1 / 2) (by norm_num)
  obtain ⟨n, hn, hm_ge⟩ := exists_n_with_large_m M
  have h := (theorem1_fn n hn).1
  have hCP : M ≤ CP (f_n n hn) := by rw [h.2.2.1]; omega
  have hlt := hM n (f_n n hn) hCP
  rw [h.2.2.2] at hlt
  norm_num at hlt

end OpenMath.PalvolgyiLeafBalance

#print axioms OpenMath.PalvolgyiLeafBalance.prop3_upper_bounds
#print axioms OpenMath.PalvolgyiLeafBalance.lemma4_rank_Wmat
#print axioms OpenMath.PalvolgyiLeafBalance.lemma4_CP1
#print axioms OpenMath.PalvolgyiLeafBalance.lemma5_rank_WbarMat
#print axioms OpenMath.PalvolgyiLeafBalance.lemma7_psi_subadd_row
#print axioms OpenMath.PalvolgyiLeafBalance.lemma7_psi_subadd_col
#print axioms OpenMath.PalvolgyiLeafBalance.theorem1_Wm
#print axioms OpenMath.PalvolgyiLeafBalance.theorem1_fn
#print axioms OpenMath.PalvolgyiLeafBalance.corollary2_no_improvement_CP0
#print axioms OpenMath.PalvolgyiLeafBalance.corollary2_no_improvement_CP1
#print axioms OpenMath.PalvolgyiLeafBalance.corollary2_not_tendsto_one
