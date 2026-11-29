import Mathlib.MeasureTheory.Measure.Basic
import Mathlib.MeasureTheory.Measure.Typeclasses.Probability
import Mathlib.MeasureTheory.Measure.Dirac.Basic
import Mathlib.MeasureTheory.Measure.Map
import Mathlib.MeasureTheory.Measure.Real
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.MeasureTheory.Integral.IntegrableOn
import Mathlib.MeasureTheory.Constructions.BorelSpace.Basic
import Mathlib.MeasureTheory.Constructions.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Finset.SymmDiff
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Positivity

/-!
# Refutation of One-Point Vanishing-Measure Sufficiency in Khot–Tulsiani–Worah (2013/2014)

This file provides a complete, self-contained, axiom-free Lean 4 formalization of the proof in
`targets/khot-1305.5500-approx-resist-decidability/PROOF.md`, resolving:

1. **Khot–Tulsiani–Worah (`arXiv:1305.5500v2` / *STOC 2014*, §1.2, L435–441):**
   Refutes one-point vanishing-measure sufficiency for the KTW approximation-resistance family
   `F_sym` via an explicit `6`-ary predicate `f6` (`|f6⁻¹(1)| = 24`, `ρ(f6) = 3/8`) admitting an
   explicit `2`-point vanishing probability measure `Λ = (1/6) δ_{ζ₁} + (5/6) δ_{ζ₂}` on the
   moment polytope `C(f6)`, yet admitting **no** `1`-point vanishing measure `δ_ζ` on `C(f6)`
   (`theorem1_refutes_one_point_sufficiency`).
2. **Every arity `k ≥ 6` & Potechin (`arXiv:1807.04421v2` / *STOC 2019*, §10 item 5):**
   Padding `f6` with `k - 6` dummy variables gives for every `k ≥ 6` a predicate `fPad k hk ∈ F_sym`
   with exact minimum vanishing-measure support size `2` (`corollary1_all_arities_ge_6`).
3. **Separation `f6 ∈ F_sym \ F_part` (KTW Defs. 1.1 & 1.2):**
   No Borel probability measure `Λ` on `C(f6)` (of **any** support size — finite or infinite)
   satisfies the partite vanishing criterion `IsVanishingPart f6 Λ` (`proposition1_f6_not_in_FPart`).
4. **KTW's Specific Test Cases (`arXiv:1305.5500v2`, §1.2, L442–446):**
   - Austrin–Håstad Example 8.7 (`predAH87`, `arXiv:1204.5662` Ex. 8.7) satisfies
     `0 ∉ C(predAH87)` yet admits an explicit `1`-point vanishing measure in **both** `F_part` and
     `F_sym` (`proposition2_ah_example_8_7`).
   - Austrin–Håstad `GLST+` (`predGLSTPlus`, `arXiv:1204.5662` Exs. 8.4/8.6) has all `16` Fourier
     coefficients nonzero and `0 ∉ C(predGLSTPlus)`, its original Austrin–Håstad point fails KTW
     vanishing at `t = 2`, yet an explicit `6`-point dyadic distribution yields a `1`-point
     vanishing measure in `F_sym` (`proposition3_glst_plus`).
-/

namespace OpenMath.Khot2013ApproxResistSupport

open Classical MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

/-! ## §1. Exact KTW Definitions (Borel Probability Measures on Moment Polytopes) -/

/-- A `k`-ary Boolean predicate on `{-1, 1}^k` (`true ↦ +1`, `false ↦ -1`). -/
abbrev Pred (k : ℕ) := (Fin k → Bool) → Bool

/-- Sign encoding `{-1, 1}` inside `ℝ`: `true ↦ +1`, `false ↦ -1`. -/
def signVal (b : Bool) : ℝ := if b then 1 else -1

@[simp] lemma signVal_true : signVal true = 1 := rfl
@[simp] lemma signVal_false : signVal false = -1 := rfl

private lemma ite_true_val {α : Sort*} {P : Prop} {d : Decidable P} {a b : α} (h : P) :
    @ite α P d a b = a := by
  cases d with
  | isFalse hn => exact (hn h).elim
  | isTrue _ => rfl

private lemma ite_false_val {α : Sort*} {P : Prop} {d : Decidable P} {a b : α} (h : ¬ P) :
    @ite α P d a b = b := by
  cases d with
  | isFalse _ => rfl
  | isTrue hp => exact (h hp).elim

private lemma dite_true_val {α : Sort*} {P : Prop} {d : Decidable P} {a : P → α} {b : ¬ P → α}
    (h : P) : @dite α P d a b = a h := by
  cases d with
  | isFalse hn => exact (hn h).elim
  | isTrue _ => rfl

private lemma dite_false_val {α : Sort*} {P : Prop} {d : Decidable P} {a : P → α} {b : ¬ P → α}
    (h : ¬ P) : @dite α P d a b = b h := by
  cases d with
  | isFalse _ => rfl
  | isTrue hp => exact (h hp).elim
@[simp] lemma signVal_not (b : Bool) : signVal (!b) = -signVal b := by cases b <;> norm_num
@[simp] lemma signVal_mul_self (b : Bool) : signVal b * signVal b = 1 := by cases b <;> norm_num
lemma abs_signVal (b : Bool) : |signVal b| = 1 := by cases b <;> norm_num

/-- Parity character `χ_S(x) = ∏_{i ∈ S} x_i`. -/
def chi {k : ℕ} (S : Finset (Fin k)) (x : Fin k → Bool) : ℝ :=
  ∏ i ∈ S, signVal (x i)

@[simp] lemma chi_empty {k : ℕ} (x : Fin k → Bool) : chi (∅ : Finset (Fin k)) x = 1 := by
  simp [chi]

lemma chi_mul_chi {k : ℕ} (S T : Finset (Fin k)) (x : Fin k → Bool) :
    chi S x * chi T x = chi (symmDiff S T) x := by
  unfold chi
  have hdisj1 : Disjoint (S \ T) (S ∩ T) :=
    Finset.disjoint_left.mpr fun a ha hb => (Finset.mem_sdiff.mp ha).2 (Finset.mem_inter.mp hb).2
  have hdisj2 : Disjoint (T \ S) (T ∩ S) :=
    Finset.disjoint_left.mpr fun a ha hb => (Finset.mem_sdiff.mp ha).2 (Finset.mem_inter.mp hb).2
  have h1 : (∏ i ∈ S, signVal (x i)) =
      (∏ i ∈ S \ T, signVal (x i)) * (∏ i ∈ S ∩ T, signVal (x i)) := by
    rw [← Finset.prod_union hdisj1, Finset.sdiff_union_inter]
  have h2 : (∏ i ∈ T, signVal (x i)) =
      (∏ i ∈ T \ S, signVal (x i)) * (∏ i ∈ S ∩ T, signVal (x i)) := by
    rw [Finset.inter_comm, ← Finset.prod_union hdisj2, Finset.sdiff_union_inter]
  have hsq : (∏ i ∈ S ∩ T, signVal (x i)) * (∏ i ∈ S ∩ T, signVal (x i)) = 1 := by
    rw [← Finset.prod_mul_distrib]
    exact Finset.prod_eq_one fun i _ => signVal_mul_self (x i)
  have hsd : symmDiff S T = (S \ T) ∪ (T \ S) := Finset.symmDiff_def S T
  have hdisj : Disjoint (S \ T) (T \ S) :=
    Finset.disjoint_left.mpr fun a ha hb => (Finset.mem_sdiff.mp ha).2 (Finset.mem_sdiff.mp hb).1
  rw [h1, h2, hsd, Finset.prod_union hdisj]
  calc ((∏ i ∈ S \ T, signVal (x i)) * (∏ i ∈ S ∩ T, signVal (x i))) *
        ((∏ i ∈ T \ S, signVal (x i)) * (∏ i ∈ S ∩ T, signVal (x i)))
      = ((∏ i ∈ S \ T, signVal (x i)) * (∏ i ∈ T \ S, signVal (x i))) *
        ((∏ i ∈ S ∩ T, signVal (x i)) * (∏ i ∈ S ∩ T, signVal (x i))) := by ring
    _ = (∏ i ∈ S \ T, signVal (x i)) * (∏ i ∈ T \ S, signVal (x i)) := by rw [hsq, mul_one]

/-- Helper: involution negating summands forces a finite sum to vanish. -/
lemma sum_eq_zero_of_involution {α : Type*} [Fintype α] (g : α → ℝ) (e : α ≃ α)
    (hneg : ∀ a, g (e a) = -g a) : ∑ a : α, g a = 0 := by
  have h1 : ∑ a : α, g (e a) = ∑ a : α, g a := Equiv.sum_comp e g
  have h2 : ∑ a : α, g (e a) = -(∑ a : α, g a) := by
    simp_rw [hneg, Finset.sum_neg_distrib]
  linarith

/-- Character sum over `{-1, 1}^k`: `2^k` if `S = ∅`, else `0`. -/
lemma sum_chi {k : ℕ} (S : Finset (Fin k)) :
    (∑ x : Fin k → Bool, chi S x) = if S = ∅ then (2 : ℝ) ^ k else 0 := by
  by_cases hS : S = ∅
  · subst hS
    simp only [chi_empty, ↓reduceIte, Finset.sum_const, Finset.card_univ, Fintype.card_pi,
      Fintype.card_bool, Finset.prod_const, Fintype.card_fin, nsmul_eq_mul, mul_one,
      Nat.cast_pow, Nat.cast_ofNat]
  · simp only [hS, ↓reduceIte]
    obtain ⟨i₀, hi₀⟩ := Finset.nonempty_iff_ne_empty.mpr hS
    let flip : (Fin k → Bool) ≃ (Fin k → Bool) :=
      { toFun := fun x => Function.update x i₀ !(x i₀)
        invFun := fun x => Function.update x i₀ !(x i₀)
        left_inv := fun x => by
          funext j
          by_cases hj : j = i₀
          · subst hj; simp
          · simp [Function.update_of_ne hj]
        right_inv := fun x => by
          funext j
          by_cases hj : j = i₀
          · subst hj; simp
          · simp [Function.update_of_ne hj] }
    refine sum_eq_zero_of_involution (chi S) flip fun x => ?_
    unfold chi
    rw [← Finset.mul_prod_erase S _ hi₀, ← Finset.mul_prod_erase S _ hi₀]
    have hrest : ∏ i ∈ S.erase i₀, signVal (flip x i) = ∏ i ∈ S.erase i₀, signVal (x i) := by
      refine Finset.prod_congr rfl fun i hi => ?_
      have hne : i ≠ i₀ := (Finset.mem_erase.mp hi).1
      simp [flip, Function.update_of_ne hne]
    rw [hrest]
    simp [flip]

/-- Fourier character orthogonality over `{-1, 1}^k`. -/
lemma fourier_orthogonality {k : ℕ} (S T : Finset (Fin k)) :
    (∑ x : Fin k → Bool, chi S x * chi T x) = if S = T then (2 : ℝ) ^ k else 0 := by
  simp_rw [chi_mul_chi]
  rw [sum_chi]
  have hiff : symmDiff S T = ∅ ↔ S = T := symmDiff_eq_bot
  by_cases h : S = T
  · simp [h]
  · have hne : symmDiff S T ≠ ∅ := fun heq => h (hiff.mp heq)
    simp [h, hne]

/-- Exact Fourier coefficient `f̂(S) = 2^{-k} ∑_{x ∈ f⁻¹(1)} ∏_{i ∈ S} x_i` (KTW L341). -/
def fourierCoeff {k : ℕ} (f : Pred k) (S : Finset (Fin k)) : ℝ :=
  (∑ x : Fin k → Bool, (if f x then (1 : ℝ) else 0) * chi S x) / (2 : ℝ) ^ k

/-- If `1_f(x) = ∑_{T} c T * χ_T(x)`, then `fourierCoeff f S = c S` for every `S`. -/
lemma fourierCoeff_of_expansion {k : ℕ} (f : Pred k) (c : Finset (Fin k) → ℝ)
    (hexp : ∀ x : Fin k → Bool,
      (if f x then (1 : ℝ) else 0) = ∑ T : Finset (Fin k), c T * chi T x)
    (S : Finset (Fin k)) :
    fourierCoeff f S = c S := by
  classical
  unfold fourierCoeff
  have hsum : (∑ x : Fin k → Bool, (if f x then (1 : ℝ) else 0) * chi S x) =
      c S * (2 : ℝ) ^ k := by
    simp_rw [hexp, Finset.sum_mul]
    rw [Finset.sum_comm]
    have hinner : ∀ T : Finset (Fin k),
        (∑ x : Fin k → Bool, c T * chi T x * chi S x) =
        if T = S then c T * (2 : ℝ) ^ k else 0 := by
      intro T
      have hmul : ∀ x, c T * chi T x * chi S x = c T * (chi T x * chi S x) := fun _ => by ring
      simp_rw [hmul, ← Finset.mul_sum, fourier_orthogonality]
      split_ifs <;> ring
    simp_rw [hinner]
    simp
  rw [hsum]
  have hpow : (2 : ℝ) ^ k ≠ 0 := by positivity
  field_simp

/-- `(k+1) × (k+1)` real moment matrix indexed by `Fin (k + 1)` (`0` for constant `1`, `i+1` for `x_i`). -/
abbrev MomentMatrix (k : ℕ) := Fin (k + 1) → Fin (k + 1) → ℝ

/-- Extended sign vector `(1, x_1, ..., x_k)` indexed by `Fin (k + 1)`. -/
def extSign {k : ℕ} (x : Fin k → Bool) : Fin (k + 1) → ℝ :=
  Fin.cases 1 (fun i => signVal (x i))

@[simp] lemma extSign_zero {k : ℕ} (x : Fin k → Bool) : extSign x 0 = 1 := rfl
@[simp] lemma extSign_succ {k : ℕ} (x : Fin k → Bool) (i : Fin k) :
    extSign x i.succ = signVal (x i) := rfl

/-- A probability distribution `ν` on `{-1, 1}^k` supported on `f⁻¹(1)` (`ν ∈ D(f)`). -/
def IsDistOn {k : ℕ} (f : Pred k) (ν : (Fin k → Bool) → ℝ) : Prop :=
  (∀ x, 0 ≤ ν x) ∧ (∑ x : Fin k → Bool, ν x = 1) ∧ (∀ x, ν x ≠ 0 → f x = true)

/-- Moment matrix `ζ(ν) ∈ ℝ^{(k+1)×(k+1)}` (KTW Def. `def:cf`, L1435–1451). -/
def momentMatrixOf {k : ℕ} (ν : (Fin k → Bool) → ℝ) : MomentMatrix k :=
  fun a b => ∑ x : Fin k → Bool, ν x * extSign x a * extSign x b

lemma momentMatrixOf_symm {k : ℕ} (ν : (Fin k → Bool) → ℝ) (a b : Fin (k + 1)) :
    momentMatrixOf ν a b = momentMatrixOf ν b a := by
  unfold momentMatrixOf
  refine Finset.sum_congr rfl fun x _ => by ring

lemma momentMatrixOf_diag {k : ℕ} {f : Pred k} {ν : (Fin k → Bool) → ℝ} (hν : IsDistOn f ν)
    (a : Fin (k + 1)) :
    momentMatrixOf ν a a = 1 := by
  unfold momentMatrixOf
  have h1 : ∀ x : Fin k → Bool, ν x * extSign x a * extSign x a = ν x := by
    intro x
    refine Fin.cases ?_ (fun i => ?_) a
    · simp
    · simp only [extSign_succ]
      rw [mul_assoc, signVal_mul_self, mul_one]
  simp_rw [h1]
  exact hν.2.1

lemma momentMatrixOf_abs_le_one {k : ℕ} {f : Pred k} {ν : (Fin k → Bool) → ℝ} (hν : IsDistOn f ν)
    (a b : Fin (k + 1)) :
    |momentMatrixOf ν a b| ≤ 1 := by
  unfold momentMatrixOf
  calc |∑ x : Fin k → Bool, ν x * extSign x a * extSign x b|
      ≤ ∑ x : Fin k → Bool, |ν x * extSign x a * extSign x b| := Finset.abs_sum_le_sum_abs ..
    _ = ∑ x : Fin k → Bool, ν x := by
        refine Finset.sum_congr rfl fun x _ => ?_
        have hxa : |extSign x a| = 1 := Fin.cases (by norm_num) (fun i => abs_signVal (x i)) a
        have hxb : |extSign x b| = 1 := Fin.cases (by norm_num) (fun i => abs_signVal (x i)) b
        rw [abs_mul, abs_mul, abs_of_nonneg (hν.1 x), hxa, hxb, mul_one, mul_one]
    _ = 1 := hν.2.1

/-- Moment polytope `C(f) = {ζ(ν) : ν ∈ D(f)} ⊆ ℝ^{(k+1)×(k+1)}` (KTW Def. `def:cf`). -/
def momentPolytope {k : ℕ} (f : Pred k) : Set (MomentMatrix k) :=
  { ζ | ∃ ν, IsDistOn f ν ∧ ζ = momentMatrixOf ν }

lemma momentPolytope_symm {k : ℕ} {f : Pred k} {ζ : MomentMatrix k}
    (hζ : ζ ∈ momentPolytope f) (a b : Fin (k + 1)) : ζ a b = ζ b a := by
  rcases hζ with ⟨ν, _, rfl⟩
  exact momentMatrixOf_symm ν a b

lemma momentPolytope_diag {k : ℕ} {f : Pred k} {ζ : MomentMatrix k}
    (hζ : ζ ∈ momentPolytope f) (a : Fin (k + 1)) : ζ a a = 1 := by
  rcases hζ with ⟨ν, hν, rfl⟩
  exact momentMatrixOf_diag hν a

lemma momentPolytope_abs_le_one {k : ℕ} {f : Pred k} {ζ : MomentMatrix k}
    (hζ : ζ ∈ momentPolytope f) (a b : Fin (k + 1)) : |ζ a b| ≤ 1 := by
  rcases hζ with ⟨ν, hν, rfl⟩
  exact momentMatrixOf_abs_le_one hν a b

/-- The pairwise-independent (zero-off-diagonal) moment matrix `I_{k+1}` (`0` in KTW notation). -/
def idMomentMatrix (k : ℕ) : MomentMatrix k :=
  fun a b => if a = b then 1 else 0

/-- Extended index embedding `0 ↦ 0`, `u+1 ↦ π(u)+1` for a bijection `π : Fin t ≃ S`. -/
def extIdx {k t : ℕ} {S : Finset (Fin k)} (π : Fin t ≃ ↥S) : Fin (t + 1) → Fin (k + 1) :=
  Fin.cases 0 (fun u => (π u).val.succ)

@[simp] lemma extIdx_zero {k t : ℕ} {S : Finset (Fin k)} (π : Fin t ≃ ↥S) :
    extIdx π 0 = 0 := rfl
@[simp] lemma extIdx_succ {k t : ℕ} {S : Finset (Fin k)} (π : Fin t ≃ ↥S) (u : Fin t) :
    extIdx π u.succ = (π u).val.succ := rfl

/-- Projected and sign-flipped `(t+1) × (t+1)` matrix `ζ_{S, π, b}` (KTW L1458–1469). -/
def projMatrix {k t : ℕ} (S : Finset (Fin k)) (π : Fin t ≃ ↥S) (b : Fin t → Bool)
    (ζ : MomentMatrix k) : MomentMatrix t :=
  fun a c => extSign b a * extSign b c * ζ (extIdx π a) (extIdx π c)

lemma continuous_projMatrix {k t : ℕ} (S : Finset (Fin k)) (π : Fin t ≃ ↥S) (b : Fin t → Bool) :
    Continuous (projMatrix S π b) := by
  refine continuous_pi fun a => continuous_pi fun c => ?_
  have hcoord : Continuous (fun ζ : MomentMatrix k => ζ (extIdx π a) (extIdx π c)) :=
    (continuous_apply (extIdx π c)).comp (continuous_apply (extIdx π a))
  exact continuous_const.mul hcoord

lemma measurable_projMatrix {k t : ℕ} (S : Finset (Fin k)) (π : Fin t ≃ ↥S) (b : Fin t → Bool) :
    Measurable (projMatrix S π b) :=
  (continuous_projMatrix S π b).measurable

/-- Exact signed Borel measure evaluation `Λ^{(t)}(A)` on a Borel set `A ⊆ ℝ^{(t+1)×(t+1)}`
(KTW Def. 1.1 `def:chars`, L322–333):
`Λ^{(t)}(A) = E_{|S|=t} E_{π:[t]→S} E_{b∈{-1,1}^t}[(∏ b_u) f̂(S) Λ_{S,π,b}(A)]`. -/
noncomputable def vanishingSymAt {k : ℕ} (f : Pred k) (Λ : Measure (MomentMatrix k))
    (t : ℕ) (A : Set (MomentMatrix t)) : ℝ :=
  (1 / ((Nat.choose k t * Nat.factorial t * 2 ^ t : ℕ) : ℝ)) *
    ∑ S : { S : Finset (Fin k) // S.card = t },
      ∑ π : Fin t ≃ ↥S.val,
        ∑ b : Fin t → Bool,
          (∏ u : Fin t, signVal (b u)) * fourierCoeff f S.val *
            (Λ.map (projMatrix S.val π b)).real A

/-- `Λ` is a **vanishing Borel probability measure** on `C(f)` in the symmetric sense (KTW Def. 1.1). -/
def IsVanishingSym {k : ℕ} (f : Pred k) (Λ : Measure (MomentMatrix k)) : Prop :=
  IsProbabilityMeasure Λ ∧
  Λ (momentPolytope f)ᶜ = 0 ∧
  ∀ t : ℕ, 1 ≤ t → t ≤ k → ∀ A : Set (MomentMatrix t), MeasurableSet A →
    vanishingSymAt f Λ t A = 0

/-- Symmetric KTW approximation-resistant family `F_sym` (KTW Def. 1.1, Thm. `sdp:thm`). -/
def InFSym {k : ℕ} (f : Pred k) : Prop :=
  ∃ Λ : Measure (MomentMatrix k), IsVanishingSym f Λ

/-- Exact signed Borel measure evaluation `Λ^S(A)` for partite family `F_part`
(KTW Def. 1.2 `def:charp`, L413–424), fixing the canonical increasing bijection `π_S`. -/
noncomputable def vanishingPartAt {k : ℕ} (f : Pred k) (Λ : Measure (MomentMatrix k))
    (S : Finset (Fin k)) (A : Set (MomentMatrix S.card)) : ℝ :=
  (1 / ((2 ^ S.card : ℕ) : ℝ)) * fourierCoeff f S *
    ∑ b : Fin S.card → Bool,
      (∏ u : Fin S.card, signVal (b u)) *
        (Λ.map (projMatrix S (S.orderIsoOfFin rfl).toEquiv b)).real A

/-- `Λ` is a **partite vanishing Borel probability measure** on `C(f)` (KTW Def. 1.2). -/
def IsVanishingPart {k : ℕ} (f : Pred k) (Λ : Measure (MomentMatrix k)) : Prop :=
  IsProbabilityMeasure Λ ∧
  Λ (momentPolytope f)ᶜ = 0 ∧
  ∀ S : Finset (Fin k), S.Nonempty → ∀ A : Set (MomentMatrix S.card), MeasurableSet A →
    vanishingPartAt f Λ S A = 0

/-- Partite KTW family `F_part` (KTW Def. 1.2). -/
def InFPart {k : ℕ} (f : Pred k) : Prop :=
  ∃ Λ : Measure (MomentMatrix k), IsVanishingPart f Λ

/-- `f` admits a **1-point** vanishing measure `Λ = δ_ζ` on `C(f)` in `F_sym`. -/
def HasOnePointVanishingSym {k : ℕ} (f : Pred k) : Prop :=
  ∃ ζ ∈ momentPolytope f, IsVanishingSym f (Measure.dirac ζ)

/-- `f` admits a **2-point** vanishing measure `Λ = w δ_{ζ₁} + (1 - w) δ_{ζ₂}` (`ζ₁ ≠ ζ₂`,
`0 < w < 1`) on `C(f)` in `F_sym`. -/
def HasTwoPointVanishingSym {k : ℕ} (f : Pred k) : Prop :=
  ∃ ζ₁ ∈ momentPolytope f, ∃ ζ₂ ∈ momentPolytope f, ζ₁ ≠ ζ₂ ∧
    ∃ w : ℝ, 0 < w ∧ w < 1 ∧
      IsVanishingSym f (ENNReal.ofReal w • Measure.dirac ζ₁ +
        ENNReal.ofReal (1 - w) • Measure.dirac ζ₂)

/-! ### General Measure & Symmetry Cancellation Helpers -/

lemma dirac_compl_eq_zero {α : Type*} [MeasurableSpace α] [MeasurableSingletonClass α]
    {s : Set α} {a : α} (ha : a ∈ s) : Measure.dirac a sᶜ = 0 := by
  rw [Measure.dirac_apply, Set.indicator_of_notMem (by simpa using ha)]

lemma card_equiv_pair {α : Type*} [DecidableEq α] {i j : α} (hij : i ≠ j)
    [Fintype (Fin 2 ≃ ↥({i, j} : Finset α))] :
    Fintype.card (Fin 2 ≃ ↥({i, j} : Finset α)) = 2 := by
  have hcard : Fintype.card ↥({i, j} : Finset α) = 2 := by
    rw [Fintype.card_coe, Finset.card_pair hij]
  have he : (Fin 2 ≃ ↥({i, j} : Finset α)) ≃ Equiv.Perm (Fin 2) :=
    Equiv.equivCongr (Equiv.refl (Fin 2)) (Fintype.equivFinOfCardEq hcard)
  rw [Fintype.card_congr he, Fintype.card_perm, Fintype.card_fin]
  decide

/-- Exact value of `(δ_ζ.map (projMatrix S π b)).real A` as a `{0, 1}` indicator. -/
lemma dirac_map_proj_real {k t : ℕ} (S : Finset (Fin k)) (π : Fin t ≃ ↥S) (b : Fin t → Bool)
    (ζ : MomentMatrix k) {A : Set (MomentMatrix t)} (hA : MeasurableSet A) :
    ((Measure.dirac ζ).map (projMatrix S π b)).real A =
      if projMatrix S π b ζ ∈ A then 1 else 0 := by
  rw [Measure.map_dirac' (measurable_projMatrix S π b) ζ, Measure.real, Measure.dirac_apply' _ hA]
  by_cases hmem : projMatrix S π b ζ ∈ A
  · simp [hmem]
  · simp [hmem]

/-- Linearity of `vanishingSymAt` for a convex combination of two Dirac measures. -/
lemma vanishingSymAt_two_dirac {k : ℕ} (f : Pred k) (ζ₁ ζ₂ : MomentMatrix k)
    {w : ℝ} (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (t : ℕ) {A : Set (MomentMatrix t)} (hA : MeasurableSet A) :
    vanishingSymAt f
        (ENNReal.ofReal w • Measure.dirac ζ₁ + ENNReal.ofReal (1 - w) • Measure.dirac ζ₂) t A =
      w * vanishingSymAt f (Measure.dirac ζ₁) t A +
      (1 - w) * vanishingSymAt f (Measure.dirac ζ₂) t A := by
  have hterm : ∀ (S : Finset (Fin k)) (π : Fin t ≃ ↥S) (b : Fin t → Bool),
      ((ENNReal.ofReal w • Measure.dirac ζ₁ +
          ENNReal.ofReal (1 - w) • Measure.dirac ζ₂).map (projMatrix S π b)).real A =
      w * ((Measure.dirac ζ₁).map (projMatrix S π b)).real A +
      (1 - w) * ((Measure.dirac ζ₂).map (projMatrix S π b)).real A := by
    intro S π b
    have hm := measurable_projMatrix S π b
    rw [Measure.map_add _ _ hm, Measure.map_smul, Measure.map_smul]
    · simp only [Measure.real, FunLike.coe_add, Pi.add_apply, FunLike.coe_smul, Pi.smul_apply,
        smul_eq_mul]
      have hfin1 : ENNReal.ofReal w * (Measure.dirac ζ₁).map (projMatrix S π b) A ≠ ∞ := by
        rw [Measure.map_dirac' hm, Measure.dirac_apply' _ hA]
        by_cases h : projMatrix S π b ζ₁ ∈ A <;> simp [h]
      have hfin2 : ENNReal.ofReal (1 - w) * (Measure.dirac ζ₂).map (projMatrix S π b) A ≠ ∞ := by
        rw [Measure.map_dirac' hm, Measure.dirac_apply' _ hA]
        by_cases h : projMatrix S π b ζ₂ ∈ A <;> simp [h]
      rw [ENNReal.toReal_add hfin1 hfin2, ENNReal.toReal_mul, ENNReal.toReal_mul,
        ENNReal.toReal_ofReal hw0, ENNReal.toReal_ofReal (by linarith)]
    · exact hm.aemeasurable
    · exact hm.aemeasurable
  unfold vanishingSymAt
  simp_rw [hterm]
  have hrearr : ∀ (a b c : ℝ), a * (w * b + (1 - w) * c) = w * (a * b) + (1 - w) * (a * c) :=
    fun _ _ _ => by ring
  simp_rw [hrearr, Finset.sum_add_distrib, ← Finset.mul_sum]
  ring

/-- A convex combination of two Dirac measures inside `momentPolytope f` is a probability measure
supported on `momentPolytope f`. -/
lemma isProb_two_dirac {k : ℕ} {f : Pred k} {ζ₁ ζ₂ : MomentMatrix k}
    (h1 : ζ₁ ∈ momentPolytope f) (h2 : ζ₂ ∈ momentPolytope f)
    {w : ℝ} (hw0 : 0 ≤ w) (hw1 : w ≤ 1) :
    IsProbabilityMeasure
        (ENNReal.ofReal w • Measure.dirac ζ₁ + ENNReal.ofReal (1 - w) • Measure.dirac ζ₂) ∧
      (ENNReal.ofReal w • Measure.dirac ζ₁ + ENNReal.ofReal (1 - w) • Measure.dirac ζ₂)
        (momentPolytope f)ᶜ = 0 := by
  constructor
  · refine ⟨?_⟩
    simp only [FunLike.coe_add, Pi.add_apply, FunLike.coe_smul, Pi.smul_apply, smul_eq_mul,
      Measure.dirac_apply_of_mem (Set.mem_univ _), mul_one]
    rw [← ENNReal.ofReal_add hw0 (by linarith)]
    norm_num
  · simp only [FunLike.coe_add, Pi.add_apply, FunLike.coe_smul, Pi.smul_apply, smul_eq_mul,
      dirac_compl_eq_zero h1, dirac_compl_eq_zero h2, mul_zero, add_zero]

/-- **Odd-level cancellation:** If `ζ` has zero first moments (`∀ i, ζ 0 i.succ = 0 ∧ ζ i.succ 0 = 0`)
and `Odd t`, then pairing `b` with `!b` kills the sign-weighted sum for EVERY `(S, π)` and `A`. -/
lemma dirac_odd_level_cancel {k t : ℕ} (hodd : Odd t)
    {ζ : MomentMatrix k} (hbias : ∀ i : Fin k, ζ 0 i.succ = 0 ∧ ζ i.succ 0 = 0)
    (S : Finset (Fin k)) (π : Fin t ≃ ↥S)
    {A : Set (MomentMatrix t)} (hA : MeasurableSet A) :
    ∑ b : Fin t → Bool, (∏ u : Fin t, signVal (b u)) *
      ((Measure.dirac ζ).map (projMatrix S π b)).real A = 0 := by
  let flip : (Fin t → Bool) ≃ (Fin t → Bool) :=
    { toFun := fun b u => !(b u)
      invFun := fun b u => !(b u)
      left_inv := fun b => by funext u; simp
      right_inv := fun b => by funext u; simp }
  refine sum_eq_zero_of_involution _ flip fun b => ?_
  have hmat : projMatrix S π (flip b) ζ = projMatrix S π b ζ := by
    funext a c
    refine Fin.cases ?_ (fun u => ?_) a <;> refine Fin.cases ?_ (fun v => ?_) c
    · simp [projMatrix]
    · simp [projMatrix, (hbias (π v).val).1]
    · simp [projMatrix, (hbias (π u).val).2]
    · simp [projMatrix, flip]
  have hprod : (∏ u : Fin t, signVal (flip b u)) = -(∏ u : Fin t, signVal (b u)) := by
    simp only [flip, Equiv.coe_fn_mk, signVal_not, Finset.prod_neg, Finset.card_univ,
      Fintype.card_fin]
    rw [Odd.neg_one_pow hodd]
    ring
  rw [dirac_map_proj_real S π (flip b) ζ hA, dirac_map_proj_real S π b ζ hA, hmat, hprod]
  ring

/-- **Decoupled-coordinate cancellation:** If coordinate `i₀ ∈ S` is decoupled in `ζ`
(`ζ 0 i₀.succ = ζ i₀.succ 0 = 0` and `∀ j ≠ i₀, ζ i₀.succ j.succ = ζ j.succ i₀.succ = 0`),
then flipping only bit `u₀ = π.symm ⟨i₀, hi₀⟩` kills the sign-weighted sum for EVERY `A`. -/
lemma dirac_decoupled_cancel {k t : ℕ}
    {ζ : MomentMatrix k} {i₀ : Fin k}
    (hdec0 : ζ 0 i₀.succ = 0 ∧ ζ i₀.succ 0 = 0)
    (hdec2 : ∀ j : Fin k, j ≠ i₀ → ζ i₀.succ j.succ = 0 ∧ ζ j.succ i₀.succ = 0)
    (S : Finset (Fin k)) (hi₀ : i₀ ∈ S) (π : Fin t ≃ ↥S)
    {A : Set (MomentMatrix t)} (hA : MeasurableSet A) :
    ∑ b : Fin t → Bool, (∏ u : Fin t, signVal (b u)) *
      ((Measure.dirac ζ).map (projMatrix S π b)).real A = 0 := by
  let u₀ : Fin t := π.symm ⟨i₀, hi₀⟩
  have hπu₀ : (π u₀).val = i₀ := by simp [u₀]
  let flip : (Fin t → Bool) ≃ (Fin t → Bool) :=
    { toFun := fun b => Function.update b u₀ !(b u₀)
      invFun := fun b => Function.update b u₀ !(b u₀)
      left_inv := fun b => by
        funext u; by_cases hu : u = u₀
        · subst hu; simp
        · simp [Function.update_of_ne hu]
      right_inv := fun b => by
        funext u; by_cases hu : u = u₀
        · subst hu; simp
        · simp [Function.update_of_ne hu] }
  refine sum_eq_zero_of_involution _ flip fun b => ?_
  have hmat : projMatrix S π (flip b) ζ = projMatrix S π b ζ := by
    funext a c
    refine Fin.cases ?_ (fun u => ?_) a <;> refine Fin.cases ?_ (fun v => ?_) c
    · simp [projMatrix]
    · by_cases hv : v = u₀
      · subst hv; simp [projMatrix, hπu₀, hdec0.1]
      · simp [projMatrix, flip, Function.update_of_ne hv]
    · by_cases hu : u = u₀
      · subst hu; simp [projMatrix, hπu₀, hdec0.2]
      · simp [projMatrix, flip, Function.update_of_ne hu]
    · by_cases hu : u = u₀ <;> by_cases hv : v = u₀
      · subst hu; subst hv; simp [projMatrix, flip]
      · subst hu
        have hne : (π v).val ≠ i₀ := fun heq => hv (π.injective (Subtype.ext (heq.trans hπu₀.symm)))
        simp [projMatrix, hπu₀, (hdec2 (π v).val hne).1]
      · subst hv
        have hne : (π u).val ≠ i₀ := fun heq => hu (π.injective (Subtype.ext (heq.trans hπu₀.symm)))
        simp [projMatrix, hπu₀, (hdec2 (π u).val hne).2]
      · simp [projMatrix, flip, Function.update_of_ne hu, Function.update_of_ne hv]
  have hprod : (∏ u : Fin t, signVal (flip b u)) = -(∏ u : Fin t, signVal (b u)) := by
    rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ u₀),
      ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ u₀)]
    have hrest : ∏ u ∈ Finset.univ.erase u₀, signVal (flip b u) =
        ∏ u ∈ Finset.univ.erase u₀, signVal (b u) := by
      refine Finset.prod_congr rfl fun u hu => ?_
      simp [flip, Function.update_of_ne (Finset.mem_erase.mp hu).1]
    rw [hrest]
    simp [flip]
  rw [dirac_map_proj_real S π (flip b) ζ hA, dirac_map_proj_real S π b ζ hA, hmat, hprod]
  ring

/-- Canonical zero-bias `3 × 3` symmetric moment matrix with off-diagonal correlation `r`. -/
def mat2 (r : ℝ) : MomentMatrix 2 :=
  fun a c =>
    if a = c then 1
    else if (a = 1 ∧ c = 2) ∨ (a = 2 ∧ c = 1) then r
    else 0

/-- Exact level-2 Dirac sum for any zero-bias symmetric moment matrix `ζ ∈ C(f)`:
for any pair `S = {i, j}` (`i ≠ j`) and any bijection `π : Fin 2 ≃ S`,
`∑_{b : Fin 2 → Bool} (b_0 b_1) δ_{ζ_{S,π,b}}(A) = 2 (1_A(mat2(r)) - 1_A(mat2(-r)))`
where `r = ζ(i+1, j+1)`. -/
lemma level2_dirac_sum {k : ℕ} {f : Pred k} {ζ : MomentMatrix k} (hζ : ζ ∈ momentPolytope f)
    (hbias : ∀ i : Fin k, ζ 0 i.succ = 0 ∧ ζ i.succ 0 = 0)
    {i j : Fin k} (_hij : i ≠ j) (π : Fin 2 ≃ ↥({i, j} : Finset (Fin k)))
    {A : Set (MomentMatrix 2)} (hA : MeasurableSet A) :
    ∑ b : Fin 2 → Bool, (∏ u : Fin 2, signVal (b u)) *
      ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real A =
    2 * ((if mat2 (ζ i.succ j.succ) ∈ A then (1 : ℝ) else 0) -
         (if mat2 (-ζ i.succ j.succ) ∈ A then (1 : ℝ) else 0)) := by
  have hpair : ζ (π 0).val.succ (π 1).val.succ = ζ i.succ j.succ := by
    have h0 : (π 0).val = i ∨ (π 0).val = j := by
      have hp := (π 0).property; simp only [Finset.mem_insert, Finset.mem_singleton] at hp; exact hp
    have h1 : (π 1).val = i ∨ (π 1).val = j := by
      have hp := (π 1).property; simp only [Finset.mem_insert, Finset.mem_singleton] at hp; exact hp
    have hne : (π 0).val ≠ (π 1).val := fun h => by
      have := π.injective (Subtype.ext h); simp at this
    rcases h0 with h0 | h0 <;> rcases h1 with h1 | h1
    · exact (hne (h0.trans h1.symm)).elim
    · rw [h0, h1]
    · rw [h0, h1, momentPolytope_symm hζ]
    · exact (hne (h0.trans h1.symm)).elim
  have hproj_eq : ∀ b : Fin 2 → Bool,
      projMatrix {i, j} π b ζ = mat2 (signVal (b 0) * signVal (b 1) * ζ i.succ j.succ) := by
    intro b
    funext a c
    refine Fin.cases ?_ (fun u => ?_) a <;> refine Fin.cases ?_ (fun v => ?_) c
    · simp [projMatrix, mat2, momentPolytope_diag hζ]
    · simp [projMatrix, mat2, (hbias (π v).val).1, (Fin.succ_ne_zero v).symm]
    · simp [projMatrix, mat2, (hbias (π u).val).2]
    · fin_cases u <;> fin_cases v
      · simp only [projMatrix, mat2, ↓reduceIte, momentPolytope_diag hζ, mul_one]
        change signVal (b 0) * signVal (b 0) = 1
        exact signVal_mul_self (b 0)
      · simp only [projMatrix, mat2, Fin.zero_eta, Fin.mk_one, extSign_succ, extIdx_succ, hpair]
        have h12 : (Fin.succ (0 : Fin 2)) = (1 : Fin 3) ∧ (Fin.succ (1 : Fin 2)) = (2 : Fin 3) := ⟨rfl, rfl⟩
        simp [h12]
      · simp only [projMatrix, mat2, Fin.zero_eta, Fin.mk_one, extSign_succ, extIdx_succ,
          momentPolytope_symm hζ (π 1).val.succ (π 0).val.succ, hpair]
        have h21 : (Fin.succ (1 : Fin 2)) = (2 : Fin 3) ∧ (Fin.succ (0 : Fin 2)) = (1 : Fin 3) := ⟨rfl, rfl⟩
        simp only [h21, show (2 : Fin 3) ≠ 1 by decide, ↓reduceIte, and_self, or_true]
        ring
      · simp only [projMatrix, mat2, ↓reduceIte, momentPolytope_diag hζ, mul_one]
        change signVal (b 1) * signVal (b 1) = 1
        exact signVal_mul_self (b 1)
  let e4 : (Bool × Bool) ≃ (Fin 2 → Bool) :=
    { toFun := fun p u => if u = 0 then p.1 else p.2
      invFun := fun b => (b 0, b 1)
      left_inv := fun ⟨_, _⟩ => rfl
      right_inv := fun b => by funext u; fin_cases u <;> rfl }
  rw [← Equiv.sum_comp e4]
  simp only [Fintype.sum_prod_type, Fintype.sum_bool, Fin.prod_univ_two, e4,
    Equiv.coe_fn_mk, dirac_map_proj_real _ _ _ _ hA, hproj_eq]
  simp only [Fin.isValue, ↓reduceIte, show (1 : Fin 2) ≠ 0 by decide,
    signVal_true, signVal_false, mul_one, mul_neg, neg_mul, one_mul, neg_neg]
  ring

/-! ## §2. Main Theorem: Explicit 6-Ary Predicate `f6` Requiring Support Size 2 -/

/-- Explicit 6-ary predicate `f6(x₁, x₂, x₃, y₁, y₂, z)` (`PROOF.md` §2.1):
- `C₀` (16 pts): `x₁ = x₂ = x₃`
- `C₁` (4 pts):  `x₁ = x₂ = -x₃ ∧ y₁ = y₂ ∧ z = +1`
- `C₂` (4 pts):  `x₁ = -x₂ = x₃ ∧ y₁ = -y₂ ∧ z = -1` -/
def f6 : Pred 6 := fun x =>
  (x 0 == x 1 && x 1 == x 2) ||
  (x 0 == x 1 && x 1 != x 2 && x 3 == x 4 && x 5) ||
  (x 0 == x 2 && x 0 != x 1 && x 3 != x 4 && !x 5)

/-- Explicit Fourier coefficient table for `f6` (`PROOF.md` Lemma 1(1)). -/
def f6Coeff (S : Finset (Fin 6)) : ℝ :=
  if S = ∅ then 3 / 8
  else if S = {0, 1} then 1 / 4
  else if S = {0, 2} then 1 / 4
  else if S = {1, 2} then 1 / 8
  else if S = {0, 1, 5} then 1 / 8
  else if S = {0, 2, 5} then -1 / 8
  else if S = {3, 4, 5} then 1 / 8
  else if S = {0, 1, 3, 4} then 1 / 8
  else if S = {0, 2, 3, 4} then -1 / 8
  else if S = {1, 2, 3, 4, 5} then -1 / 8
  else 0

/-- **Lemma 1(1):** Exact Fourier expansion of `f6` on all `64` subsets of `Fin 6`. -/
lemma f6_fourier_eq (S : Finset (Fin 6)) : fourierCoeff f6 S = f6Coeff S := by
  refine fourierCoeff_of_expansion f6 f6Coeff (fun x => ?_) S
  -- Sum over the 10 explicit nonzero subsets
  let supp : Finset (Finset (Fin 6)) :=
    {∅, {0, 1}, {0, 2}, {1, 2}, {0, 1, 5}, {0, 2, 5}, {3, 4, 5},
     {0, 1, 3, 4}, {0, 2, 3, 4}, {1, 2, 3, 4, 5}}
  have hsum_supp : (∑ T : Finset (Fin 6), f6Coeff T * chi T x) =
      ∑ T ∈ supp, f6Coeff T * chi T x := by
    symm
    refine Finset.sum_subset (Finset.subset_univ supp) fun T _ hT => ?_
    have h0 : f6Coeff T = 0 := by
      unfold f6Coeff
      simp only [supp, Finset.mem_insert, Finset.mem_singleton, not_or] at hT
      rcases hT with ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10⟩
      simp [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10]
    rw [h0, zero_mul]
  rw [hsum_supp]
  have hexpand : (∑ T ∈ supp, f6Coeff T * chi T x) =
      (3 / 8 : ℝ) +
      (1 / 4) * signVal (x 0) * signVal (x 1) +
      (1 / 4) * signVal (x 0) * signVal (x 2) +
      (1 / 8) * signVal (x 1) * signVal (x 2) +
      (1 / 8) * signVal (x 0) * signVal (x 1) * signVal (x 5) -
      (1 / 8) * signVal (x 0) * signVal (x 2) * signVal (x 5) +
      (1 / 8) * signVal (x 3) * signVal (x 4) * signVal (x 5) +
      (1 / 8) * signVal (x 0) * signVal (x 1) * signVal (x 3) * signVal (x 4) -
      (1 / 8) * signVal (x 0) * signVal (x 2) * signVal (x 3) * signVal (x 4) -
      (1 / 8) * signVal (x 1) * signVal (x 2) * signVal (x 3) * signVal (x 4) * signVal (x 5) := by
    dsimp only [supp]
    rw [Finset.sum_insert (by decide), Finset.sum_insert (by decide),
      Finset.sum_insert (by decide), Finset.sum_insert (by decide),
      Finset.sum_insert (by decide), Finset.sum_insert (by decide),
      Finset.sum_insert (by decide), Finset.sum_insert (by decide),
      Finset.sum_insert (by decide), Finset.sum_singleton]
    have hcoeff :
        f6Coeff ∅ = 3 / 8 ∧ f6Coeff {0, 1} = 1 / 4 ∧ f6Coeff {0, 2} = 1 / 4 ∧
        f6Coeff {1, 2} = 1 / 8 ∧ f6Coeff {0, 1, 5} = 1 / 8 ∧ f6Coeff {0, 2, 5} = -1 / 8 ∧
        f6Coeff {3, 4, 5} = 1 / 8 ∧ f6Coeff {0, 1, 3, 4} = 1 / 8 ∧
        f6Coeff {0, 2, 3, 4} = -1 / 8 ∧ f6Coeff {1, 2, 3, 4, 5} = -1 / 8 := by
      refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
      · unfold f6Coeff; exact ite_true_val rfl
      · unfold f6Coeff; rw [ite_false_val (by decide)]; exact ite_true_val rfl
      · unfold f6Coeff; rw [ite_false_val (by decide), ite_false_val (by decide)]; exact ite_true_val rfl
      · unfold f6Coeff
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide)]
        exact ite_true_val rfl
      · unfold f6Coeff
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide)]
        exact ite_true_val rfl
      · unfold f6Coeff
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide), ite_false_val (by decide)]
        exact ite_true_val rfl
      · unfold f6Coeff
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide)]
        exact ite_true_val rfl
      · unfold f6Coeff
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide)]
        exact ite_true_val rfl
      · unfold f6Coeff
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide), ite_false_val (by decide)]
        exact ite_true_val rfl
      · unfold f6Coeff
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide)]
        exact ite_true_val rfl
    rw [hcoeff.1, hcoeff.2.1, hcoeff.2.2.1, hcoeff.2.2.2.1, hcoeff.2.2.2.2.1,
      hcoeff.2.2.2.2.2.1, hcoeff.2.2.2.2.2.2.1, hcoeff.2.2.2.2.2.2.2.1,
      hcoeff.2.2.2.2.2.2.2.2.1, hcoeff.2.2.2.2.2.2.2.2.2]
    simp only [chi, Finset.prod_empty,
      Finset.prod_insert (by decide : (0 : Fin 6) ∉ ({1} : Finset _)),
      Finset.prod_insert (by decide : (0 : Fin 6) ∉ ({2} : Finset _)),
      Finset.prod_insert (by decide : (1 : Fin 6) ∉ ({2} : Finset _)),
      Finset.prod_insert (by decide : (0 : Fin 6) ∉ ({1, 5} : Finset _)),
      Finset.prod_insert (by decide : (1 : Fin 6) ∉ ({5} : Finset _)),
      Finset.prod_insert (by decide : (0 : Fin 6) ∉ ({2, 5} : Finset _)),
      Finset.prod_insert (by decide : (2 : Fin 6) ∉ ({5} : Finset _)),
      Finset.prod_insert (by decide : (3 : Fin 6) ∉ ({4, 5} : Finset _)),
      Finset.prod_insert (by decide : (4 : Fin 6) ∉ ({5} : Finset _)),
      Finset.prod_insert (by decide : (0 : Fin 6) ∉ ({1, 3, 4} : Finset _)),
      Finset.prod_insert (by decide : (1 : Fin 6) ∉ ({3, 4} : Finset _)),
      Finset.prod_insert (by decide : (3 : Fin 6) ∉ ({4} : Finset _)),
      Finset.prod_insert (by decide : (0 : Fin 6) ∉ ({2, 3, 4} : Finset _)),
      Finset.prod_insert (by decide : (2 : Fin 6) ∉ ({3, 4} : Finset _)),
      Finset.prod_insert (by decide : (1 : Fin 6) ∉ ({2, 3, 4, 5} : Finset _)),
      Finset.prod_insert (by decide : (2 : Fin 6) ∉ ({3, 4, 5} : Finset _)),
      Finset.prod_singleton]
    ring
  rw [hexpand]
  -- Check pointwise by splitting on the 6 Boolean coordinates
  cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;>
    cases h3 : x 3 <;> cases h4 : x 4 <;> cases h5 : x 5 <;>
    simp only [f6, h0, h1, h2, h3, h4, h5, signVal_true, signVal_false] <;> norm_num

lemma f6_card_accept :
    (Finset.univ.filter fun x : Fin 6 → Bool => f6 x = true).card = 24 := by
  have h0 := f6_fourier_eq ∅
  unfold fourierCoeff f6Coeff at h0
  simp only [↓reduceIte, chi_empty, mul_one] at h0
  have hsum : (∑ x : Fin 6 → Bool, if f6 x = true then (1 : ℝ) else 0) =
      ((Finset.univ.filter fun x : Fin 6 → Bool => f6 x = true).card : ℝ) := by
    rw [Finset.sum_boole]
  rw [hsum] at h0
  have hcast : ((Finset.univ.filter fun x : Fin 6 → Bool => f6 x = true).card : ℝ) = 24 := by
    linarith
  exact_mod_cast hcast

lemma f6_fourier_level2 (S : Finset (Fin 6)) (hS : S.card = 2) :
    fourierCoeff f6 S =
      if S = {0, 1} then 1 / 4
      else if S = {0, 2} then 1 / 4
      else if S = {1, 2} then 1 / 8
      else 0 := by
  rw [f6_fourier_eq]
  unfold f6Coeff
  have h0 : S ≠ ∅ := by intro h; subst h; simp at hS
  have h3a : S ≠ {0, 1, 5} := by intro h; subst h; simp at hS
  have h3b : S ≠ {0, 2, 5} := by intro h; subst h; simp at hS
  have h3c : S ≠ {3, 4, 5} := by intro h; subst h; simp at hS
  have h4a : S ≠ {0, 1, 3, 4} := by intro h; subst h; simp at hS
  have h4b : S ≠ {0, 2, 3, 4} := by intro h; subst h; simp at hS
  have h5 : S ≠ {1, 2, 3, 4, 5} := by intro h; subst h; simp at hS
  simp only [h0, h3a, h3b, h3c, h4a, h4b, h5, ↓reduceIte]

/-- **Lemma 1(2):** Every accepting assignment of `f6` obeys `x₁ x₂ + x₁ x₃ - x₂ x₃ = +1`, so every
moment matrix `ζ ∈ C(f6)` satisfies the hyperplane invariant `ζ(1, 2) + ζ(1, 3) - ζ(2, 3) = +1`. -/
lemma f6_pointwise_hyperplane (x : Fin 6 → Bool) (hx : f6 x = true) :
    signVal (x 0) * signVal (x 1) + signVal (x 0) * signVal (x 2) -
      signVal (x 1) * signVal (x 2) = 1 := by
  cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;>
    simp [f6, h0, h1, h2] at hx ⊢

lemma f6_hyperplane {ζ : MomentMatrix 6} (hζ : ζ ∈ momentPolytope f6) :
    ζ 1 2 + ζ 1 3 - ζ 2 3 = 1 := by
  rcases hζ with ⟨ν, hν, rfl⟩
  unfold momentMatrixOf
  have hlin : (∑ x : Fin 6 → Bool, ν x * extSign x 1 * extSign x 2) +
      (∑ x : Fin 6 → Bool, ν x * extSign x 1 * extSign x 3) -
      (∑ x : Fin 6 → Bool, ν x * extSign x 2 * extSign x 3) =
      ∑ x : Fin 6 → Bool, ν x * (signVal (x 0) * signVal (x 1) +
        signVal (x 0) * signVal (x 2) - signVal (x 1) * signVal (x 2)) := by
    rw [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun x _ => ?_
    change ν x * signVal (x 0) * signVal (x 1) + ν x * signVal (x 0) * signVal (x 2) -
      ν x * signVal (x 1) * signVal (x 2) = _
    ring
  rw [hlin]
  have h1 : ∀ x : Fin 6 → Bool,
      ν x * (signVal (x 0) * signVal (x 1) + signVal (x 0) * signVal (x 2) -
        signVal (x 1) * signVal (x 2)) = ν x := by
    intro x
    by_cases hνx : ν x = 0
    · simp [hνx]
    · rw [f6_pointwise_hyperplane x (hν.2.2 x hνx), mul_one]
  simp_rw [h1]
  exact hν.2.1

/-! ### Lemma 2: Explicit 2-Point Vanishing Measure `Λ = (1/6) δ_{ζ₁} + (5/6) δ_{ζ₂}` -/

/-- Uniform distribution `ν₁ = Unif(C₀)` on the 16 assignments with `x₁ = x₂ = x₃`. -/
def nu1 : (Fin 6 → Bool) → ℝ := fun x =>
  if x 0 == x 1 && x 1 == x 2 then 1 / 16 else 0

/-- Uniform distribution `ν₂ = Unif(C₁ ⊔ C₂)` on the 8 assignments in `C₁ ⊔ C₂`. -/
def nu2 : (Fin 6 → Bool) → ℝ := fun x =>
  if (x 0 == x 1 && x 1 != x 2 && x 3 == x 4 && x 5) ||
     (x 0 == x 2 && x 0 != x 1 && x 3 != x 4 && !x 5) then 1 / 8 else 0

/-- Moment matrix `ζ₁ = ζ(ν₁)`. -/
def zeta1 : MomentMatrix 6 := momentMatrixOf nu1

/-- Moment matrix `ζ₂ = ζ(ν₂)`. -/
def zeta2 : MomentMatrix 6 := momentMatrixOf nu2

/-- Helper: split a sum over `Fin 6 → Bool` into 6 nested Boolean sums. -/
lemma sum_fin6_bool (g : (Fin 6 → Bool) → ℝ) :
    (∑ x : Fin 6 → Bool, g x) =
      ∑ b0 : Bool, ∑ b1 : Bool, ∑ b2 : Bool, ∑ b3 : Bool, ∑ b4 : Bool, ∑ b5 : Bool,
        g ![b0, b1, b2, b3, b4, b5] := by
  let e : (Bool × Bool × Bool × Bool × Bool × Bool) ≃ (Fin 6 → Bool) :=
    { toFun := fun ⟨b0, b1, b2, b3, b4, b5⟩ => ![b0, b1, b2, b3, b4, b5]
      invFun := fun x => (x 0, x 1, x 2, x 3, x 4, x 5)
      left_inv := fun ⟨_, _, _, _, _, _⟩ => rfl
      right_inv := fun x => by funext i; fin_cases i <;> rfl }
  rw [← Equiv.sum_comp e]
  simp only [Fintype.sum_prod_type, e, Equiv.coe_fn_mk]

/-- Exact 8-point support formula for `nu2`: `∑ x, nu2 x * g x = (1/8) * (sum of 8 vectors)`. -/
lemma sum_nu2_mul (g : (Fin 6 → Bool) → ℝ) :
    (∑ x : Fin 6 → Bool, nu2 x * g x) =
      (1 / 8 : ℝ) * (
        g ![true, true, false, true, true, true] +
        g ![true, true, false, false, false, true] +
        g ![false, false, true, true, true, true] +
        g ![false, false, true, false, false, true] +
        g ![true, false, true, true, false, false] +
        g ![true, false, true, false, true, false] +
        g ![false, true, false, true, false, false] +
        g ![false, true, false, false, true, false]) := by
  let S8 : Finset (Fin 6 → Bool) :=
    { ![true, true, false, true, true, true],
      ![true, true, false, false, false, true],
      ![false, false, true, true, true, true],
      ![false, false, true, false, false, true],
      ![true, false, true, true, false, false],
      ![true, false, true, false, true, false],
      ![false, true, false, true, false, false],
      ![false, true, false, false, true, false] }
  have hzero : ∀ x : Fin 6 → Bool, x ∉ S8 → nu2 x * g x = 0 := by
    intro x hx
    suffices h0 : nu2 x = 0 by rw [h0, zero_mul]
    unfold nu2
    split_ifs with h
    · exfalso; apply hx
      have hvec : x = ![x 0, x 1, x 2, x 3, x 4, x 5] := by funext i; fin_cases i <;> rfl
      rw [hvec]
      cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;>
        cases h3 : x 3 <;> cases h4 : x 4 <;> cases h5 : x 5 <;>
        simp [h0, h1, h2, h3, h4, h5] at h ⊢
      all_goals simp [S8]
    · rfl
  rw [← Finset.sum_subset (Finset.subset_univ S8) (fun x _ hx => hzero x hx)]
  have hval : ∀ x ∈ S8, nu2 x = 1 / 8 := by
    intro x hx
    simp only [S8, Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      simp [nu2]
  dsimp only [S8]
  rw [Finset.sum_insert (by decide), Finset.sum_insert (by decide),
    Finset.sum_insert (by decide), Finset.sum_insert (by decide),
    Finset.sum_insert (by decide), Finset.sum_insert (by decide),
    Finset.sum_insert (by decide), Finset.sum_singleton]
  have hv1 : nu2 ![true, true, false, true, true, true] = 1 / 8 := hval _ (by simp [S8])
  have hv2 : nu2 ![true, true, false, false, false, true] = 1 / 8 := hval _ (by simp [S8])
  have hv3 : nu2 ![false, false, true, true, true, true] = 1 / 8 := hval _ (by simp [S8])
  have hv4 : nu2 ![false, false, true, false, false, true] = 1 / 8 := hval _ (by simp [S8])
  have hv5 : nu2 ![true, false, true, true, false, false] = 1 / 8 := hval _ (by simp [S8])
  have hv6 : nu2 ![true, false, true, false, true, false] = 1 / 8 := hval _ (by simp [S8])
  have hv7 : nu2 ![false, true, false, true, false, false] = 1 / 8 := hval _ (by simp [S8])
  have hv8 : nu2 ![false, true, false, false, true, false] = 1 / 8 := hval _ (by simp [S8])
  rw [hv1, hv2, hv3, hv4, hv5, hv6, hv7, hv8]
  ring

lemma nu1_isDist : IsDistOn f6 nu1 := by
  refine ⟨fun x => by unfold nu1; split_ifs <;> norm_num, ?_, ?_⟩
  · have hcard : (Finset.univ.filter fun x : Fin 6 → Bool =>
        (x 0 == x 1 && x 1 == x 2) = true).card = 16 := by
      let F16 : Finset (Fin 6 → Bool) :=
        Finset.univ.filter fun x : Fin 6 → Bool => (x 0 == x 1 && x 1 == x 2) = true
      let e : (Bool × (Fin 3 → Bool)) ≃ ↥F16 :=
        { toFun := fun ⟨b, w⟩ =>
            ⟨![b, b, b, w 0, w 1, w 2], by simp [F16]⟩
          invFun := fun ⟨x, _⟩ => (x 0, ![x 3, x 4, x 5])
          left_inv := fun ⟨b, w⟩ => by
            ext <;> try rfl
            rename_i i; fin_cases i <;> rfl
          right_inv := fun ⟨x, hx⟩ => by
            apply Subtype.ext; funext i
            simp only [F16, Finset.mem_filter, Finset.mem_univ, true_and,
              Bool.and_eq_true, beq_iff_eq] at hx
            fin_cases i <;> simp [hx.1, hx.2] }
      change F16.card = 16
      rw [← Fintype.card_coe, ← Fintype.card_congr e]
      simp [Fintype.card_pi]
    have hsum : (∑ x : Fin 6 → Bool, nu1 x) =
        ((Finset.univ.filter fun x : Fin 6 → Bool => (x 0 == x 1 && x 1 == x 2) = true).card : ℝ) * (1 / 16) := by
      unfold nu1
      rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
    rw [hsum, hcard]
    norm_num
  · intro x hx
    unfold nu1 at hx
    split_ifs at hx with h
    · simp [f6, h]
    · exact (hx rfl).elim

lemma nu2_isDist : IsDistOn f6 nu2 := by
  refine ⟨fun x => by unfold nu2; split_ifs <;> norm_num, ?_, ?_⟩
  · have h := sum_nu2_mul (fun _ => 1)
    simp only [mul_one] at h
    rw [h]; norm_num
  · intro x hx
    unfold nu2 at hx
    split_ifs at hx with h
    · unfold f6
      rcases Bool.or_eq_true_iff.mp h with h1 | h2
      · simp [h1]
      · simp [h2]
    · exact (hx rfl).elim

lemma zeta1_mem : zeta1 ∈ momentPolytope f6 := ⟨nu1, nu1_isDist, rfl⟩
lemma zeta2_mem : zeta2 ∈ momentPolytope f6 := ⟨nu2, nu2_isDist, rfl⟩

/-- Exact entry evaluation for `zeta1` via clean involutions (zero 64-term expansion!). -/
lemma zeta1_entries :
    (∀ i : Fin 6, zeta1 0 i.succ = 0 ∧ zeta1 i.succ 0 = 0) ∧
    (∀ i : Fin 6, 3 ≤ i.val → ∀ j : Fin 6, j ≠ i →
      zeta1 i.succ j.succ = 0 ∧ zeta1 j.succ i.succ = 0) ∧
    zeta1 1 2 = 1 ∧ zeta1 1 3 = 1 ∧ zeta1 2 3 = 1 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro i
    suffices h : zeta1 0 i.succ = 0 from ⟨h, (momentMatrixOf_symm nu1 _ _).trans h⟩
    let flipAll : (Fin 6 → Bool) ≃ (Fin 6 → Bool) :=
      { toFun := fun x j => !(x j)
        invFun := fun x j => !(x j)
        left_inv := fun x => by funext j; simp
        right_inv := fun x => by funext j; simp }
    unfold zeta1 momentMatrixOf
    refine sum_eq_zero_of_involution _ flipAll fun x => ?_
    have hnu : nu1 (flipAll x) = nu1 x := by
      unfold nu1; simp [flipAll]
    rw [hnu]
    simp only [extSign_zero, extSign_succ, mul_one, flipAll, Equiv.coe_fn_mk, signVal_not]
    ring
  · intro i hi j hij
    suffices h : zeta1 i.succ j.succ = 0 from ⟨h, (momentMatrixOf_symm nu1 _ _).trans h⟩
    let flipI : (Fin 6 → Bool) ≃ (Fin 6 → Bool) :=
      { toFun := fun x => Function.update x i !(x i)
        invFun := fun x => Function.update x i !(x i)
        left_inv := fun x => by
          funext u; by_cases hu : u = i
          · subst hu; simp
          · simp [Function.update_of_ne hu]
        right_inv := fun x => by
          funext u; by_cases hu : u = i
          · subst hu; simp
          · simp [Function.update_of_ne hu] }
    unfold zeta1 momentMatrixOf
    refine sum_eq_zero_of_involution _ flipI fun x => ?_
    have h0 : (0 : Fin 6) ≠ i := fun h => by subst h; omega
    have h1 : (1 : Fin 6) ≠ i := fun h => by subst h; omega
    have h2 : (2 : Fin 6) ≠ i := fun h => by subst h; omega
    have hnu : nu1 (flipI x) = nu1 x := by
      unfold nu1; simp [flipI, Function.update_of_ne h0, Function.update_of_ne h1,
        Function.update_of_ne h2]
    rw [hnu]
    simp only [extSign_succ, flipI, Equiv.coe_fn_mk, Function.update_self,
      Function.update_of_ne hij, signVal_not]
    ring
  · unfold zeta1 momentMatrixOf
    have h1 : ∀ x : Fin 6 → Bool, nu1 x * extSign x 1 * extSign x 2 = nu1 x := by
      intro x; unfold nu1; split_ifs with h
      · simp only [Bool.and_eq_true, beq_iff_eq] at h
        change (1 / 16 : ℝ) * signVal (x 0) * signVal (x 1) = 1 / 16
        rw [h.1, mul_assoc, signVal_mul_self, mul_one]
      · simp
    simp_rw [h1]; exact nu1_isDist.2.1
  · unfold zeta1 momentMatrixOf
    have h1 : ∀ x : Fin 6 → Bool, nu1 x * extSign x 1 * extSign x 3 = nu1 x := by
      intro x; unfold nu1; split_ifs with h
      · simp only [Bool.and_eq_true, beq_iff_eq] at h
        change (1 / 16 : ℝ) * signVal (x 0) * signVal (x 2) = 1 / 16
        rw [h.1, h.2, mul_assoc, signVal_mul_self, mul_one]
      · simp
    simp_rw [h1]; exact nu1_isDist.2.1
  · unfold zeta1 momentMatrixOf
    have h1 : ∀ x : Fin 6 → Bool, nu1 x * extSign x 2 * extSign x 3 = nu1 x := by
      intro x; unfold nu1; split_ifs with h
      · simp only [Bool.and_eq_true, beq_iff_eq] at h
        change (1 / 16 : ℝ) * signVal (x 1) * signVal (x 2) = 1 / 16
        rw [h.2, mul_assoc, signVal_mul_self, mul_one]
      · simp
    simp_rw [h1]; exact nu1_isDist.2.1

/-- Exact entry evaluation for `zeta2` via the 8-point support formula `sum_nu2_mul`. -/
lemma zeta2_entries :
    (∀ i : Fin 6, zeta2 0 i.succ = 0 ∧ zeta2 i.succ 0 = 0) ∧
    (∀ i : Fin 6, 3 ≤ i.val → ∀ j : Fin 6, j ≠ i →
      zeta2 i.succ j.succ = 0 ∧ zeta2 j.succ i.succ = 0) ∧
    zeta2 1 2 = 0 ∧ zeta2 1 3 = 0 ∧ zeta2 2 3 = -1 := by
  have hev0 : ∀ i : Fin 6,
      zeta2 0 i.succ = (1 / 8 : ℝ) * (
        signVal (![true, true, false, true, true, true] i) +
        signVal (![true, true, false, false, false, true] i) +
        signVal (![false, false, true, true, true, true] i) +
        signVal (![false, false, true, false, false, true] i) +
        signVal (![true, false, true, true, false, false] i) +
        signVal (![true, false, true, false, true, false] i) +
        signVal (![false, true, false, true, false, false] i) +
        signVal (![false, true, false, false, true, false] i)) := by
    intro i
    unfold zeta2 momentMatrixOf
    simp_rw [extSign_zero, extSign_succ, mul_one]
    exact sum_nu2_mul (fun x => signVal (x i))
  have hev2 : ∀ i j : Fin 6,
      zeta2 i.succ j.succ = (1 / 8 : ℝ) * (
        signVal (![true, true, false, true, true, true] i) * signVal (![true, true, false, true, true, true] j) +
        signVal (![true, true, false, false, false, true] i) * signVal (![true, true, false, false, false, true] j) +
        signVal (![false, false, true, true, true, true] i) * signVal (![false, false, true, true, true, true] j) +
        signVal (![false, false, true, false, false, true] i) * signVal (![false, false, true, false, false, true] j) +
        signVal (![true, false, true, true, false, false] i) * signVal (![true, false, true, true, false, false] j) +
        signVal (![true, false, true, false, true, false] i) * signVal (![true, false, true, false, true, false] j) +
        signVal (![false, true, false, true, false, false] i) * signVal (![false, true, false, true, false, false] j) +
        signVal (![false, true, false, false, true, false] i) * signVal (![false, true, false, false, true, false] j)) := by
    intro i j
    unfold zeta2 momentMatrixOf
    have hassoc : (∑ x : Fin 6 → Bool, nu2 x * extSign x i.succ * extSign x j.succ) =
        ∑ x : Fin 6 → Bool, nu2 x * (signVal (x i) * signVal (x j)) :=
      Finset.sum_congr rfl fun x _ => by simp only [extSign_succ]; ring
    rw [hassoc, sum_nu2_mul]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro i
    suffices h : zeta2 0 i.succ = 0 from ⟨h, (momentMatrixOf_symm nu2 _ _).trans h⟩
    rw [hev0]
    fin_cases i <;> simp
  · intro i hi j hij
    suffices h : zeta2 i.succ j.succ = 0 from ⟨h, (momentMatrixOf_symm nu2 _ _).trans h⟩
    rw [hev2]
    fin_cases i <;> try (dsimp at hi; omega)
    all_goals fin_cases j <;> try exact (hij rfl).elim
    all_goals simp
  · change zeta2 (Fin.succ 0) (Fin.succ 1) = 0
    rw [hev2]; simp
  · change zeta2 (Fin.succ 0) (Fin.succ 2) = 0
    rw [hev2]; simp
  · change zeta2 (Fin.succ 1) (Fin.succ 2) = -1
    rw [hev2]; simp; norm_num

lemma zeta1_ne_zeta2 : zeta1 ≠ zeta2 := by
  intro h
  have h23 : zeta1 2 3 = zeta2 2 3 := congrFun (congrFun h 2) 3
  linarith [zeta1_entries.2.2.2.2, zeta2_entries.2.2.2.2]

/-- Exact level-2 evaluation of `vanishingSymAt f6 (Measure.dirac ζ)` for any `ζ ∈ C(f6)` with zero
biases and known correlations on `(0,1), (0,2), (1,2)` (reused for `zeta1` and `zeta2`). -/
lemma f6_vanishingSymAt_level2_zero_bias {ζ : MomentMatrix 6} (hζ : ζ ∈ momentPolytope f6)
    (hbias : ∀ i : Fin 6, ζ 0 i.succ = 0 ∧ ζ i.succ 0 = 0)
    {A : Set (MomentMatrix 2)} (hA : MeasurableSet A) :
    vanishingSymAt f6 (Measure.dirac ζ) 2 A =
      (1 / 15 : ℝ) *
        ((1 / 4) * ((if mat2 (ζ 1 2) ∈ A then (1 : ℝ) else 0) -
                    (if mat2 (-ζ 1 2) ∈ A then (1 : ℝ) else 0)) +
         (1 / 4) * ((if mat2 (ζ 1 3) ∈ A then (1 : ℝ) else 0) -
                    (if mat2 (-ζ 1 3) ∈ A then (1 : ℝ) else 0)) +
         (1 / 8) * ((if mat2 (ζ 2 3) ∈ A then (1 : ℝ) else 0) -
                    (if mat2 (-ζ 2 3) ∈ A then (1 : ℝ) else 0))) * (1 / 2) := by
  unfold vanishingSymAt
  -- Rewrite inner sum over `(π, b)` using `fourierCoeff f6` vanishing outside `{0,1}, {0,2}, {1,2}`
  let S01 : { S : Finset (Fin 6) // S.card = 2 } := ⟨{0, 1}, by decide⟩
  let S02 : { S : Finset (Fin 6) // S.card = 2 } := ⟨{0, 2}, by decide⟩
  let S12 : { S : Finset (Fin 6) // S.card = 2 } := ⟨{1, 2}, by decide⟩
  have hsub : ∀ S : { S : Finset (Fin 6) // S.card = 2 },
      S ∉ ({S01, S02, S12} : Finset _) →
      (∑ π : Fin 2 ≃ ↥S.val, ∑ b : Fin 2 → Bool,
        (∏ u : Fin 2, signVal (b u)) * fourierCoeff f6 S.val *
          ((Measure.dirac ζ).map (projMatrix S.val π b)).real A) = 0 := by
    intro S hS
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hS
    have h01 : S.val ≠ {0, 1} := fun h => hS.1 (Subtype.ext h)
    have h02 : S.val ≠ {0, 2} := fun h => hS.2.1 (Subtype.ext h)
    have h12 : S.val ≠ {1, 2} := fun h => hS.2.2 (Subtype.ext h)
    have hf0 : fourierCoeff f6 S.val = 0 := by
      rw [f6_fourier_level2 S.val S.property]
      simp [h01, h02, h12]
    simp [hf0]
  rw [← Finset.sum_subset (Finset.subset_univ ({S01, S02, S12} : Finset _)) (fun S _ hS => hsub S hS)]
  have hne1 : S01 ≠ S02 := by
    intro h; exact (by decide : ({0, 1} : Finset (Fin 6)) ≠ {0, 2}) (congrArg Subtype.val h)
  have hne2 : S01 ≠ S12 := by
    intro h; exact (by decide : ({0, 1} : Finset (Fin 6)) ≠ {1, 2}) (congrArg Subtype.val h)
  have hne3 : S02 ≠ S12 := by
    intro h; exact (by decide : ({0, 2} : Finset (Fin 6)) ≠ {1, 2}) (congrArg Subtype.val h)
  rw [Finset.sum_insert (by simp [hne1, hne2]), Finset.sum_insert (by simp [hne3]),
    Finset.sum_singleton]
  have heval_pair : ∀ (i j : Fin 6) (hij : i ≠ j),
      (∑ π : Fin 2 ≃ ↥({i, j} : Finset (Fin 6)), ∑ b : Fin 2 → Bool,
        (∏ u : Fin 2, signVal (b u)) * fourierCoeff f6 {i, j} *
          ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real A) =
      4 * fourierCoeff f6 {i, j} *
        ((if mat2 (ζ i.succ j.succ) ∈ A then (1 : ℝ) else 0) -
         (if mat2 (-ζ i.succ j.succ) ∈ A then (1 : ℝ) else 0)) := by
    intro i j hij
    have hpull : ∀ π : Fin 2 ≃ ↥({i, j} : Finset (Fin 6)),
        (∑ b : Fin 2 → Bool, (∏ u : Fin 2, signVal (b u)) * fourierCoeff f6 {i, j} *
          ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real A) =
        fourierCoeff f6 {i, j} * (2 * ((if mat2 (ζ i.succ j.succ) ∈ A then (1 : ℝ) else 0) -
          (if mat2 (-ζ i.succ j.succ) ∈ A then (1 : ℝ) else 0))) := by
      intro π
      have hcomm : ∀ b : Fin 2 → Bool,
          (∏ u : Fin 2, signVal (b u)) * fourierCoeff f6 {i, j} *
            ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real A =
          fourierCoeff f6 {i, j} * ((∏ u : Fin 2, signVal (b u)) *
            ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real A) := fun _ => by ring
      simp_rw [hcomm, ← Finset.mul_sum]
      rw [level2_dirac_sum hζ hbias hij π hA]
    simp_rw [hpull]
    rw [Finset.sum_const, Finset.card_univ, card_equiv_pair hij]
    ring
  have hS01 := heval_pair 0 1 (by decide)
  have hS02 := heval_pair 0 2 (by decide)
  have hS12 := heval_pair 1 2 (by decide)
  dsimp only [S01, S02, S12]
  rw [hS01, hS02, hS12, f6_fourier_level2 {0, 1} (by decide),
    f6_fourier_level2 {0, 2} (by decide), f6_fourier_level2 {1, 2} (by decide)]
  simp only [↓reduceIte, show ({0, 2} : Finset (Fin 6)) ≠ {0, 1} by decide,
    show ({1, 2} : Finset (Fin 6)) ≠ {0, 1} by decide,
    show ({1, 2} : Finset (Fin 6)) ≠ {0, 2} by decide]
  have hchoose : Nat.choose 6 2 * Nat.factorial 2 * 2 ^ 2 = 120 := by decide
  rw [hchoose]
  push_cast
  ring

/-- Helper: every subset `S ⊆ Fin 6` of size `t ≥ 4` contains a coordinate `i₀` with `i₀.val ≥ 3`. -/
lemma exists_ge_three_of_card_ge_four {S : Finset (Fin 6)} (hS : 4 ≤ S.card) :
    ∃ i₀ ∈ S, 3 ≤ i₀.val := by
  by_contra hall
  push Not at hall
  have hsub : S ⊆ ({0, 1, 2} : Finset (Fin 6)) := by
    intro i hi
    have hlt := hall i hi
    fin_cases i <;> simp_all
  have hle : S.card ≤ 3 := le_trans (Finset.card_le_card hsub) (by decide)
  omega

/-- **Lemma 2 (`PROOF.md` §2.4):** `Λ = (1/6) δ_{ζ₁} + (5/6) δ_{ζ₂}` vanishes identically on `C(f6)`
across all levels `t ∈ {1, 2, 3, 4, 5, 6}`. -/
theorem f6_two_point_vanishing :
    IsVanishingSym f6
      (ENNReal.ofReal (1 / 6 : ℝ) • Measure.dirac zeta1 +
       ENNReal.ofReal (1 - 1 / 6 : ℝ) • Measure.dirac zeta2) := by
  obtain ⟨hprob, hsupp⟩ := isProb_two_dirac (w := 1 / 6) zeta1_mem zeta2_mem (by norm_num) (by norm_num)
  refine ⟨hprob, hsupp, fun t ht1 ht6 A hA => ?_⟩
  rw [vanishingSymAt_two_dirac f6 zeta1 zeta2 (w := 1 / 6) (by norm_num) (by norm_num) t hA]
  interval_cases t
  · -- `t = 1` (odd)
    have h1 : vanishingSymAt f6 (Measure.dirac zeta1) 1 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 1 }) (π : Fin 1 ≃ ↥S.val),
          (∑ b : Fin 1 → Bool, (∏ u : Fin 1, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        have hpull : ∀ b, (∏ u : Fin 1, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 1, signVal (b u)) *
              ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_odd_level_cancel (by decide : Odd 1) zeta1_entries.1 S.val π hA, mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    have h2 : vanishingSymAt f6 (Measure.dirac zeta2) 1 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 1 }) (π : Fin 1 ≃ ↥S.val),
          (∑ b : Fin 1 → Bool, (∏ u : Fin 1, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        have hpull : ∀ b, (∏ u : Fin 1, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 1, signVal (b u)) *
              ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_odd_level_cancel (by decide : Odd 1) zeta2_entries.1 S.val π hA, mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    rw [h1, h2]; ring
  · -- `t = 2`: exact cancellation `(1/6) * (5/16) + (5/6) * (-1/16) = 0`!
    rw [f6_vanishingSymAt_level2_zero_bias zeta1_mem zeta1_entries.1 hA,
      f6_vanishingSymAt_level2_zero_bias zeta2_mem zeta2_entries.1 hA,
      zeta1_entries.2.2.1, zeta1_entries.2.2.2.1, zeta1_entries.2.2.2.2,
      zeta2_entries.2.2.1, zeta2_entries.2.2.2.1, zeta2_entries.2.2.2.2]
    norm_num
    ring
  · -- `t = 3` (odd)
    have h1 : vanishingSymAt f6 (Measure.dirac zeta1) 3 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 3 }) (π : Fin 3 ≃ ↥S.val),
          (∑ b : Fin 3 → Bool, (∏ u : Fin 3, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        have hpull : ∀ b, (∏ u : Fin 3, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 3, signVal (b u)) *
              ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_odd_level_cancel (by decide : Odd 3) zeta1_entries.1 S.val π hA, mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    have h2 : vanishingSymAt f6 (Measure.dirac zeta2) 3 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 3 }) (π : Fin 3 ≃ ↥S.val),
          (∑ b : Fin 3 → Bool, (∏ u : Fin 3, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        have hpull : ∀ b, (∏ u : Fin 3, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 3, signVal (b u)) *
              ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_odd_level_cancel (by decide : Odd 3) zeta2_entries.1 S.val π hA, mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    rw [h1, h2]; ring
  · -- `t = 4`: every 4-subset contains a decoupled coordinate `i₀ ∈ {3, 4, 5}`
    have h1 : vanishingSymAt f6 (Measure.dirac zeta1) 4 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 4 }) (π : Fin 4 ≃ ↥S.val),
          (∑ b : Fin 4 → Bool, (∏ u : Fin 4, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        obtain ⟨i₀, hi₀, hge⟩ := exists_ge_three_of_card_ge_four (by omega : 4 ≤ S.val.card)
        have hpull : ∀ b, (∏ u : Fin 4, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 4, signVal (b u)) *
              ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_decoupled_cancel (zeta1_entries.1 i₀) (zeta1_entries.2.1 i₀ hge) S.val hi₀ π hA,
          mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    have h2 : vanishingSymAt f6 (Measure.dirac zeta2) 4 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 4 }) (π : Fin 4 ≃ ↥S.val),
          (∑ b : Fin 4 → Bool, (∏ u : Fin 4, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        obtain ⟨i₀, hi₀, hge⟩ := exists_ge_three_of_card_ge_four (by omega : 4 ≤ S.val.card)
        have hpull : ∀ b, (∏ u : Fin 4, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 4, signVal (b u)) *
              ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_decoupled_cancel (zeta2_entries.1 i₀) (zeta2_entries.2.1 i₀ hge) S.val hi₀ π hA,
          mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    rw [h1, h2]; ring
  · -- `t = 5` (odd)
    have h1 : vanishingSymAt f6 (Measure.dirac zeta1) 5 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 5 }) (π : Fin 5 ≃ ↥S.val),
          (∑ b : Fin 5 → Bool, (∏ u : Fin 5, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        have hpull : ∀ b, (∏ u : Fin 5, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 5, signVal (b u)) *
              ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_odd_level_cancel (by decide : Odd 5) zeta1_entries.1 S.val π hA, mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    have h2 : vanishingSymAt f6 (Measure.dirac zeta2) 5 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 5 }) (π : Fin 5 ≃ ↥S.val),
          (∑ b : Fin 5 → Bool, (∏ u : Fin 5, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        have hpull : ∀ b, (∏ u : Fin 5, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 5, signVal (b u)) *
              ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_odd_level_cancel (by decide : Odd 5) zeta2_entries.1 S.val π hA, mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    rw [h1, h2]; ring
  · -- `t = 6`: contains decoupled coordinate `i₀ ∈ {3, 4, 5}`
    have h1 : vanishingSymAt f6 (Measure.dirac zeta1) 6 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 6 }) (π : Fin 6 ≃ ↥S.val),
          (∑ b : Fin 6 → Bool, (∏ u : Fin 6, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        obtain ⟨i₀, hi₀, hge⟩ := exists_ge_three_of_card_ge_four (by omega : 4 ≤ S.val.card)
        have hpull : ∀ b, (∏ u : Fin 6, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 6, signVal (b u)) *
              ((Measure.dirac zeta1).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_decoupled_cancel (zeta1_entries.1 i₀) (zeta1_entries.2.1 i₀ hge) S.val hi₀ π hA,
          mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    have h2 : vanishingSymAt f6 (Measure.dirac zeta2) 6 A = 0 := by
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 6) // S.card = 6 }) (π : Fin 6 ≃ ↥S.val),
          (∑ b : Fin 6 → Bool, (∏ u : Fin 6, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        obtain ⟨i₀, hi₀, hge⟩ := exists_ge_three_of_card_ge_four (by omega : 4 ≤ S.val.card)
        have hpull : ∀ b, (∏ u : Fin 6, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A =
            fourierCoeff f6 S.val * ((∏ u : Fin 6, signVal (b u)) *
              ((Measure.dirac zeta2).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_decoupled_cancel (zeta2_entries.1 i₀) (zeta2_entries.2.1 i₀ hge) S.val hi₀ π hA,
          mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    rw [h1, h2]; ring

/-! ### Lemma 3: Impossibility of Any 1-Point Vanishing Measure on `C(f6)` -/

/-- Closed (hence Borel measurable) slice `A_r = {M : MomentMatrix 2 | M 1 2 = r}`. -/
def slice12 (r : ℝ) : Set (MomentMatrix 2) := { M | M 1 2 = r }

lemma measurableSet_slice12 (r : ℝ) : MeasurableSet (slice12 r) := by
  have hcont : Continuous (fun M : MomentMatrix 2 => M 1 2) :=
    (continuous_apply (2 : Fin 3)).comp (continuous_apply (1 : Fin 3))
  exact isClosed_singleton.preimage hcont |>.measurableSet

/-- Parity + sign cancellation lemma (`PROOF.md` Lemma 3):
If `2(1[a=r] - 1[a=-r]) + 2(1[b=r] - 1[b=-r]) + (1[c=r] - 1[c=-r]) = 0` for all `r > 0`,
then `c = 0` and `a + b = 0` (so `a + b - c = 0`). -/
lemma eta_vanishing_forces_sum_zero {a b c : ℝ}
    (heta : ∀ r : ℝ, 0 < r →
      2 * ((if a = r then (1 : ℝ) else 0) - (if a = -r then 1 else 0)) +
      2 * ((if b = r then (1 : ℝ) else 0) - (if b = -r then 1 else 0)) +
      ((if c = r then (1 : ℝ) else 0) - (if c = -r then 1 else 0)) = 0) :
    a + b - c = 0 := by
  -- Step 1: `c = 0` by parity at `r = |c| > 0`
  have hc0 : c = 0 := by
    by_contra hne
    have hr : 0 < |c| := abs_pos.mpr hne
    have heq := heta |c| hr
    have hcr : (if c = |c| then (1 : ℝ) else 0) - (if c = -|c| then 1 else 0) = 1 ∨
               (if c = |c| then (1 : ℝ) else 0) - (if c = -|c| then 1 else 0) = -1 := by
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · right
        have h1 : |c| = -c := abs_of_neg hlt
        rw [ite_false_val (by linarith), ite_true_val (by linarith)]; norm_num
      · left
        have h1 : |c| = c := abs_of_pos hgt
        rw [ite_true_val (by linarith), ite_false_val (by linarith)]; norm_num
    -- Every integer term `(if x = r then 1 else 0) - (if x = -r then 1 else 0)` is in `{-1, 0, 1}`,
    -- so `2 * ia + 2 * ib + (±1)` can never equal `0`!
    have hint : ∀ x : ℝ, ∃ k : ℤ,
        ((if x = |c| then (1 : ℝ) else 0) - (if x = -|c| then 1 else 0)) = (k : ℝ) := by
      intro x
      split_ifs
      · exact ⟨0, by norm_num⟩
      · exact ⟨1, by norm_num⟩
      · exact ⟨-1, by norm_num⟩
      · exact ⟨0, by norm_num⟩
    obtain ⟨ka, hka⟩ := hint a
    obtain ⟨kb, hkb⟩ := hint b
    rw [hka, hkb] at heq
    rcases hcr with h1 | h1 <;> rw [h1] at heq
    · have hz : (2 * ka + 2 * kb + 1 : ℤ) = 0 := by
        have hcast : ((2 * ka + 2 * kb + 1 : ℤ) : ℝ) = 0 := by push_cast; linarith
        exact_mod_cast hcast
      omega
    · have hz : (2 * ka + 2 * kb - 1 : ℤ) = 0 := by
        have hcast : ((2 * ka + 2 * kb - 1 : ℤ) : ℝ) = 0 := by push_cast; linarith
        exact_mod_cast hcast
      omega
  -- Step 2: `a + b = 0`
  subst hc0
  have hab : a + b = 0 := by
    by_cases ha : a = 0
    · subst ha
      by_cases hb : b = 0
      · simp [hb]
      · exfalso
        have hr : 0 < |b| := abs_pos.mpr hb
        have heq := heta |b| hr
        rw [ite_false_val (show (0 : ℝ) ≠ |b| by linarith),
          ite_false_val (show (0 : ℝ) ≠ -|b| by linarith)] at heq
        rcases lt_or_gt_of_ne hb with hlt | hgt
        · have h1 : |b| = -b := abs_of_neg hlt
          rw [ite_false_val (by linarith), ite_true_val (by linarith)] at heq; linarith
        · have h1 : |b| = b := abs_of_pos hgt
          rw [ite_true_val (by linarith), ite_false_val (by linarith)] at heq; linarith
    · have hr : 0 < |a| := abs_pos.mpr ha
      have heq := heta |a| hr
      rw [ite_false_val (show (0 : ℝ) ≠ |a| by linarith),
        ite_false_val (show (0 : ℝ) ≠ -|a| by linarith)] at heq
      rcases lt_or_gt_of_ne ha with hlt | hgt
      · have h1 : |a| = -a := abs_of_neg hlt
        rw [ite_false_val (by linarith), ite_true_val (by linarith)] at heq
        by_cases hba : b = |a|
        · linarith
        · rw [ite_false_val hba] at heq
          split_ifs at heq <;> linarith
      · have h1 : |a| = a := abs_of_pos hgt
        rw [ite_true_val (by linarith), ite_false_val (by linarith)] at heq
        by_cases hba : b = -|a|
        · linarith
        · rw [ite_false_val hba] at heq
          split_ifs at heq <;> linarith
  linarith

/-- For ANY symmetric `ζ ∈ MomentMatrix k` (with NO assumption on first moments!), evaluating the
level-2 sign-weighted Dirac sum on `slice12 r` depends ONLY on `ζ(i+1, j+1)`. -/
lemma level2_dirac_slice12 {k : ℕ} {f : Pred k} {ζ : MomentMatrix k} (hζ : ζ ∈ momentPolytope f)
    {i j : Fin k} (_hij : i ≠ j) (π : Fin 2 ≃ ↥({i, j} : Finset (Fin k))) (r : ℝ) :
    ∑ b : Fin 2 → Bool, (∏ u : Fin 2, signVal (b u)) *
      ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real (slice12 r) =
    2 * ((if ζ i.succ j.succ = r then (1 : ℝ) else 0) -
         (if ζ i.succ j.succ = -r then (1 : ℝ) else 0)) := by
  have hpair : ζ (π 0).val.succ (π 1).val.succ = ζ i.succ j.succ := by
    have h0 : (π 0).val = i ∨ (π 0).val = j := by
      have hp := (π 0).property
      simp only [Finset.mem_insert, Finset.mem_singleton] at hp
      exact hp
    have h1 : (π 1).val = i ∨ (π 1).val = j := by
      have hp := (π 1).property
      simp only [Finset.mem_insert, Finset.mem_singleton] at hp
      exact hp
    have hne : (π 0).val ≠ (π 1).val := fun h => by
      have := π.injective (Subtype.ext h); simp at this
    rcases h0 with h0 | h0 <;> rcases h1 with h1 | h1
    · exact (hne (h0.trans h1.symm)).elim
    · rw [h0, h1]
    · rw [h0, h1, momentPolytope_symm hζ]
    · exact (hne (h0.trans h1.symm)).elim
  have hmem : ∀ b : Fin 2 → Bool,
      (projMatrix {i, j} π b ζ ∈ slice12 r) ↔
        signVal (b 0) * signVal (b 1) * ζ i.succ j.succ = r := by
    intro b
    change extSign b (Fin.succ 0) * extSign b (Fin.succ 1) *
        ζ (extIdx π (Fin.succ 0)) (extIdx π (Fin.succ 1)) = r ↔ _
    simp only [extSign_succ, extIdx_succ, hpair]
  let e4 : (Bool × Bool) ≃ (Fin 2 → Bool) :=
    { toFun := fun p u => if u = 0 then p.1 else p.2
      invFun := fun b => (b 0, b 1)
      left_inv := fun ⟨_, _⟩ => rfl
      right_inv := fun b => by funext u; fin_cases u <;> rfl }
  rw [← Equiv.sum_comp e4]
  simp only [Fintype.sum_prod_type, Fintype.sum_bool, Fin.prod_univ_two, e4, Equiv.coe_fn_mk,
    dirac_map_proj_real _ _ _ _ (measurableSet_slice12 r), hmem]
  simp only [Fin.isValue, ↓reduceIte, show (1 : Fin 2) ≠ 0 by decide,
    signVal_true, signVal_false, mul_one, mul_neg, neg_mul, one_mul, neg_neg]
  have hneg_iff : (-ζ i.succ j.succ = r) ↔ (ζ i.succ j.succ = -r) := by
    constructor <;> intro h <;> linarith
  simp only [hneg_iff]
  ring

/-- **Lemma 3 (`PROOF.md` §2.5):** No single point `ζ ∈ C(f6)` satisfies `(δ_ζ)^{(2)} ≡ 0`. -/
theorem f6_no_one_point_vanishing : ¬ HasOnePointVanishingSym f6 := by
  rintro ⟨ζ, hζ, _, _, hvan⟩
  have heta : ∀ r : ℝ, 0 < r →
      2 * ((if ζ 1 2 = r then (1 : ℝ) else 0) - (if ζ 1 2 = -r then 1 else 0)) +
      2 * ((if ζ 1 3 = r then (1 : ℝ) else 0) - (if ζ 1 3 = -r then 1 else 0)) +
      ((if ζ 2 3 = r then (1 : ℝ) else 0) - (if ζ 2 3 = -r then 1 else 0)) = 0 := by
    intro r _
    have h0 := hvan 2 (by omega) (by omega) (slice12 r) (measurableSet_slice12 r)
    unfold vanishingSymAt at h0
    let S01 : { S : Finset (Fin 6) // S.card = 2 } := ⟨{0, 1}, by decide⟩
    let S02 : { S : Finset (Fin 6) // S.card = 2 } := ⟨{0, 2}, by decide⟩
    let S12 : { S : Finset (Fin 6) // S.card = 2 } := ⟨{1, 2}, by decide⟩
    have hsub : ∀ S : { S : Finset (Fin 6) // S.card = 2 },
        S ∉ ({S01, S02, S12} : Finset _) →
        (∑ π : Fin 2 ≃ ↥S.val, ∑ b : Fin 2 → Bool,
          (∏ u : Fin 2, signVal (b u)) * fourierCoeff f6 S.val *
            ((Measure.dirac ζ).map (projMatrix S.val π b)).real (slice12 r)) = 0 := by
      intro S hS
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hS
      have hf0 : fourierCoeff f6 S.val = 0 := by
        rw [f6_fourier_level2 S.val S.property]
        have h01 : S.val ≠ {0, 1} := fun h => hS.1 (Subtype.ext h)
        have h02 : S.val ≠ {0, 2} := fun h => hS.2.1 (Subtype.ext h)
        have h12 : S.val ≠ {1, 2} := fun h => hS.2.2 (Subtype.ext h)
        simp [h01, h02, h12]
      simp [hf0]
    rw [← Finset.sum_subset (Finset.subset_univ ({S01, S02, S12} : Finset _))
      (fun S _ hS => hsub S hS)] at h0
    have hne1 : S01 ≠ S02 := by
      intro h; exact (by decide : ({0, 1} : Finset (Fin 6)) ≠ {0, 2}) (congrArg Subtype.val h)
    have hne2 : S01 ≠ S12 := by
      intro h; exact (by decide : ({0, 1} : Finset (Fin 6)) ≠ {1, 2}) (congrArg Subtype.val h)
    have hne3 : S02 ≠ S12 := by
      intro h; exact (by decide : ({0, 2} : Finset (Fin 6)) ≠ {1, 2}) (congrArg Subtype.val h)
    rw [Finset.sum_insert (by simp [hne1, hne2]), Finset.sum_insert (by simp [hne3]),
      Finset.sum_singleton] at h0
    have heval : ∀ (i j : Fin 6) (hij : i ≠ j),
        (∑ π : Fin 2 ≃ ↥({i, j} : Finset (Fin 6)), ∑ b : Fin 2 → Bool,
          (∏ u : Fin 2, signVal (b u)) * fourierCoeff f6 {i, j} *
            ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real (slice12 r)) =
        4 * fourierCoeff f6 {i, j} *
          ((if ζ i.succ j.succ = r then (1 : ℝ) else 0) -
           (if ζ i.succ j.succ = -r then (1 : ℝ) else 0)) := by
      intro i j hij
      have hpull : ∀ π : Fin 2 ≃ ↥({i, j} : Finset (Fin 6)),
          (∑ b : Fin 2 → Bool, (∏ u : Fin 2, signVal (b u)) * fourierCoeff f6 {i, j} *
            ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real (slice12 r)) =
          fourierCoeff f6 {i, j} * (2 * ((if ζ i.succ j.succ = r then (1 : ℝ) else 0) -
            (if ζ i.succ j.succ = -r then (1 : ℝ) else 0))) := by
        intro π
        have hcomm : ∀ b : Fin 2 → Bool,
            (∏ u : Fin 2, signVal (b u)) * fourierCoeff f6 {i, j} *
              ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real (slice12 r) =
            fourierCoeff f6 {i, j} * ((∏ u : Fin 2, signVal (b u)) *
              ((Measure.dirac ζ).map (projMatrix {i, j} π b)).real (slice12 r)) := fun _ => by ring
        simp_rw [hcomm, ← Finset.mul_sum, level2_dirac_slice12 hζ hij π r]
      simp_rw [hpull]
      rw [Finset.sum_const, Finset.card_univ, card_equiv_pair hij]
      ring
    dsimp only [S01, S02, S12] at h0
    rw [heval 0 1 (by decide), heval 0 2 (by decide),
      heval 1 2 (by decide), f6_fourier_level2 {0, 1} (by decide),
      f6_fourier_level2 {0, 2} (by decide), f6_fourier_level2 {1, 2} (by decide)] at h0
    simp only [↓reduceIte, show ({0, 2} : Finset (Fin 6)) ≠ {0, 1} by decide,
      show ({1, 2} : Finset (Fin 6)) ≠ {0, 1} by decide,
      show ({1, 2} : Finset (Fin 6)) ≠ {0, 2} by decide] at h0
    have hchoose : Nat.choose 6 2 * Nat.factorial 2 * 2 ^ 2 = 120 := by decide
    rw [hchoose] at h0
    push_cast at h0
    linarith
  have hzero := eta_vanishing_forces_sum_zero heta
  have hone := f6_hyperplane hζ
  linarith

/-- **Theorem 1 (`PROOF.md` §2.2):** `f6 ∈ F_sym` admits a `2`-point vanishing measure and NO
`1`-point vanishing measure, refuting one-point sufficiency in KTW `arXiv:1305.5500v2` §1.2. -/
theorem theorem1_refutes_one_point_sufficiency :
    InFSym f6 ∧ HasTwoPointVanishingSym f6 ∧ ¬ HasOnePointVanishingSym f6 :=
  ⟨⟨_, f6_two_point_vanishing⟩,
   ⟨zeta1, zeta1_mem, zeta2, zeta2_mem, zeta1_ne_zeta2, 1 / 6, by norm_num, by norm_num,
    f6_two_point_vanishing⟩,
   f6_no_one_point_vanishing⟩

/-! ## §3. Corollary 1 (Every Arity `k ≥ 6` & Potechin §10 Item 5) & Proposition 1 (`F_sym \ F_part`) -/

/-- Index injection `Fin 6 ↪ Fin k` for `6 ≤ k`. -/
def emb6 {k : ℕ} (hk : 6 ≤ k) : Fin 6 ↪ Fin k :=
  ⟨fun i => ⟨i.val, by omega⟩, fun _ _ h => Fin.ext (congrArg (Fin.val : Fin k → ℕ) h)⟩

@[simp] lemma emb6_apply {k : ℕ} (hk : 6 ≤ k) (i : Fin 6) :
    emb6 hk i = ⟨i.val, by omega⟩ := rfl

@[simp] lemma emb6_val {k : ℕ} (hk : 6 ≤ k) (i : Fin 6) : (emb6 hk i).val = i.val := rfl

/-- Padded `k`-ary predicate `f_k(x₁, ..., x₆, w₁, ..., w_{k-6}) := f6(x₁, ..., x₆)` (`k ≥ 6`). -/
def fPad (k : ℕ) (hk : 6 ≤ k) : Pred k :=
  fun x => f6 (fun i => x (emb6 hk i))

/-- Fourier coefficients of `fPad k hk`: identical to `f6` inside `{0..5}`, `0` if any dummy
variable `≥ 6` appears in `S`. -/
lemma fPad_fourier {k : ℕ} (hk : 6 ≤ k) (S : Finset (Fin k)) :
    fourierCoeff (fPad k hk) S =
      if h : ∀ i ∈ S, i.val < 6 then
        fourierCoeff f6 (S.attach.image fun i => ⟨i.val.val, h i.val i.property⟩)
      else 0 := by
  classical
  -- Split `Fin k → Bool` into `(Fin 6 → Bool) × (Fin (k - 6) → Bool)`
  let eSplit : ((Fin 6 → Bool) × (Fin (k - 6) → Bool)) ≃ (Fin k → Bool) :=
    { toFun := fun p j =>
        if h : j.val < 6 then p.1 ⟨j.val, h⟩ else p.2 ⟨j.val - 6, by omega⟩
      invFun := fun x =>
        (fun i => x (emb6 hk i), fun r => x ⟨6 + r.val, by omega⟩)
      left_inv := fun ⟨x, w⟩ => by
        ext i
        · simp [i.isLt]
        · have hne : ¬ (6 + i.val < 6) := by omega
          simp only [hne, ↓reduceDIte]
          exact congrArg w (Fin.ext (by dsimp; omega))
      right_inv := fun x => by
        funext j
        by_cases h : j.val < 6
        · simp [h]
        · simp only [h, ↓reduceDIte]
          exact congrArg x (Fin.ext (by dsimp; omega)) }
  let S_lo : Finset (Fin 6) := Finset.univ.filter fun i => emb6 hk i ∈ S
  let S_hi : Finset (Fin (k - 6)) := Finset.univ.filter fun r => (⟨6 + r.val, by omega⟩ : Fin k) ∈ S
  have hchi_split : ∀ (x : Fin 6 → Bool) (w : Fin (k - 6) → Bool),
      chi S (eSplit (x, w)) = chi S_lo x * chi S_hi w := by
    intro x w
    let S1 : Finset (Fin k) := S_lo.map (emb6 hk)
    let eHi : Fin (k - 6) ↪ Fin k :=
      ⟨fun r => ⟨6 + r.val, by omega⟩, fun _ _ h => Fin.ext (by have := congrArg (Fin.val : Fin k → ℕ) h; dsimp at this; omega)⟩
    have heHi : ∀ r : Fin (k - 6), eHi r = ⟨6 + r.val, by omega⟩ := fun _ => rfl
    let S2 : Finset (Fin k) := S_hi.map eHi
    have hSunion : S = S1 ∪ S2 := by
      ext j
      simp only [Finset.mem_union, S1, S2, Finset.mem_map, S_lo, S_hi, Finset.mem_filter,
        Finset.mem_univ, true_and]
      simp only [emb6_apply, heHi]
      constructor
      · intro hj
        by_cases hlt : j.val < 6
        · left
          have heq : (⟨j.val, by omega⟩ : Fin k) = j := Fin.ext rfl
          exact ⟨⟨j.val, hlt⟩, heq.symm ▸ hj, heq⟩
        · right
          have heq : (⟨6 + (j.val - 6), by omega⟩ : Fin k) = j := Fin.ext (by dsimp; omega)
          exact ⟨⟨j.val - 6, by omega⟩, heq.symm ▸ hj, heq⟩
      · rintro (⟨i, hi, rfl⟩ | ⟨r, hr, rfl⟩)
        · exact hi
        · exact hr
    have hdisj : Disjoint S1 S2 := by
      rw [Finset.disjoint_left]
      intro j hj1 hj2
      simp only [S1, S2, Finset.mem_map, emb6_apply, heHi] at hj1 hj2
      rcases hj1 with ⟨i, _, rfl⟩
      rcases hj2 with ⟨r, _, heq⟩
      have hv := congrArg (Fin.val : Fin k → ℕ) heq
      dsimp at hv
      have := i.isLt
      omega
    unfold chi
    rw [hSunion, Finset.prod_union hdisj, Finset.prod_map, Finset.prod_map]
    congr 1
    · refine Finset.prod_congr rfl fun i _ => ?_
      simp [eSplit, i.isLt]
    · refine Finset.prod_congr rfl fun r _ => ?_
      have hne : ¬ (6 + r.val < 6) := by omega
      change signVal (if h : (6 + r.val) < 6 then x ⟨6 + r.val, h⟩ else w ⟨6 + r.val - 6, by omega⟩) = signVal (w r)
      simp only [hne, ↓reduceDIte]
      exact congrArg (fun u => signVal (w u)) (Fin.ext (by dsimp; omega))
  have hf_split : ∀ (x : Fin 6 → Bool) (w : Fin (k - 6) → Bool),
      fPad k hk (eSplit (x, w)) = f6 x := by
    intro x w
    unfold fPad
    congr 1; funext i; simp [eSplit, i.isLt]
  conv_lhs => unfold fourierCoeff
  rw [← Equiv.sum_comp eSplit, Fintype.sum_prod_type]
  simp_rw [hf_split, hchi_split]
  have hfact : ∀ x : Fin 6 → Bool,
      (∑ w : Fin (k - 6) → Bool, (if f6 x then (1 : ℝ) else 0) * (chi S_lo x * chi S_hi w)) =
      (if f6 x then (1 : ℝ) else 0) * chi S_lo x * (∑ w : Fin (k - 6) → Bool, chi S_hi w) := by
    intro x
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun w _ => by ring
  simp_rw [hfact, sum_chi]
  by_cases h : ∀ i ∈ S, i.val < 6
  · rw [dite_true_val h]
    have hhi_empty : S_hi = ∅ := by
      ext r
      simp only [S_hi, Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty, iff_false]
      intro hmem
      have := h ⟨6 + r.val, by omega⟩ hmem
      dsimp at this; omega
    have hlo_eq : S_lo = S.attach.image fun i => ⟨i.val.val, h i.val i.property⟩ := by
      ext i
      simp only [S_lo, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image,
        Finset.mem_attach, true_and, Subtype.exists]
      constructor
      · intro hi
        exact ⟨emb6 hk i, hi, Fin.ext rfl⟩
      · rintro ⟨j, hj, heq⟩
        have hjeq : emb6 hk i = j :=
          Fin.ext (by have hv := congrArg (Fin.val : Fin 6 → ℕ) heq; dsimp at hv; rw [emb6_val, ← hv])
        rwa [hjeq]
    simp only [hhi_empty, ↓reduceIte, ← Finset.sum_mul, hlo_eq]
    unfold fourierCoeff
    have hpow : (2 : ℝ) ^ k = (2 : ℝ) ^ 6 * (2 : ℝ) ^ (k - 6) := by
      rw [← pow_add]; congr 1; omega
    rw [hpow]
    have hne : (2 : ℝ) ^ (k - 6) ≠ 0 := by positivity
    field_simp
  · rw [dite_false_val h]
    have hhi_ne : S_hi ≠ ∅ := by
      push Not at h
      rcases h with ⟨j, hj, hge⟩
      intro hemp
      have heq : (⟨6 + (j.val - 6), by omega⟩ : Fin k) = j := Fin.ext (by dsimp; omega)
      have hmem : (⟨j.val - 6, by omega⟩ : Fin (k - 6)) ∈ S_hi := by
        simp only [S_hi, Finset.mem_filter, Finset.mem_univ, true_and]
        exact heq.symm ▸ hj
      rw [hemp] at hmem; simp at hmem
    simp [hhi_ne]

/-- Lifted distribution `ν̃(x, w) = ν(x) / 2^{k-6}` on `Fin k → Bool`. -/
def liftDist {k : ℕ} (hk : 6 ≤ k) (ν : (Fin 6 → Bool) → ℝ) : (Fin k → Bool) → ℝ :=
  fun x => ν (fun i => x (emb6 hk i)) / (2 : ℝ) ^ (k - 6)

lemma liftDist_isDist {k : ℕ} (hk : 6 ≤ k) {ν : (Fin 6 → Bool) → ℝ} (hν : IsDistOn f6 ν) :
    IsDistOn (fPad k hk) (liftDist hk ν) := by
  let eSplit : ((Fin 6 → Bool) × (Fin (k - 6) → Bool)) ≃ (Fin k → Bool) :=
    { toFun := fun p j =>
        if h : j.val < 6 then p.1 ⟨j.val, h⟩ else p.2 ⟨j.val - 6, by omega⟩
      invFun := fun x =>
        (fun i => x (emb6 hk i), fun r => x ⟨6 + r.val, by omega⟩)
      left_inv := fun ⟨x, w⟩ => by
        ext i
        · simp [i.isLt]
        · have hne : ¬ (6 + i.val < 6) := by omega
          simp only [hne, ↓reduceDIte]
          exact congrArg w (Fin.ext (by dsimp; omega))
      right_inv := fun x => by
        funext j
        by_cases h : j.val < 6
        · simp [h]
        · simp only [h, ↓reduceDIte]
          exact congrArg x (Fin.ext (by dsimp; omega)) }
  refine ⟨fun x => div_nonneg (hν.1 _) (by positivity), ?_, ?_⟩
  · rw [← Equiv.sum_comp eSplit, Fintype.sum_prod_type]
    have hval : ∀ (x : Fin 6 → Bool) (w : Fin (k - 6) → Bool),
        liftDist hk ν (eSplit (x, w)) = ν x / (2 : ℝ) ^ (k - 6) := by
      intro x w
      unfold liftDist
      congr 2; funext i; simp [eSplit, i.isLt]
    simp_rw [hval, Finset.sum_const, Finset.card_univ, Fintype.card_pi, Fintype.card_bool,
      Finset.prod_const, Finset.card_fin, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat]
    have hne : (2 : ℝ) ^ (k - 6) ≠ 0 := by positivity
    have hsimp : ∀ x : Fin 6 → Bool, (2 : ℝ) ^ (k - 6) * (ν x / (2 : ℝ) ^ (k - 6)) = ν x :=
      fun x => by field_simp
    simp_rw [hsimp]
    exact hν.2.1
  · intro x hx
    unfold liftDist at hx
    have hne : ν (fun i => x (emb6 hk i)) ≠ 0 := fun h0 => hx (by rw [h0, zero_div])
    exact hν.2.2 _ hne

/-- The lifted moment matrix `ζ(liftDist hk ν)` agrees with `ζ(ν)` on `{0..6}`! -/
lemma momentMatrixOf_liftDist_lo {k : ℕ} (hk : 6 ≤ k) (ν : (Fin 6 → Bool) → ℝ)
    (a b : Fin 7) :
    momentMatrixOf (liftDist hk ν) ⟨a.val, by omega⟩ ⟨b.val, by omega⟩ = momentMatrixOf ν a b := by
  let eSplit : ((Fin 6 → Bool) × (Fin (k - 6) → Bool)) ≃ (Fin k → Bool) :=
    { toFun := fun p j =>
        if h : j.val < 6 then p.1 ⟨j.val, h⟩ else p.2 ⟨j.val - 6, by omega⟩
      invFun := fun x =>
        (fun i => x (emb6 hk i), fun r => x ⟨6 + r.val, by omega⟩)
      left_inv := fun ⟨x, w⟩ => by
        ext i
        · simp [i.isLt]
        · have hne : ¬ (6 + i.val < 6) := by omega
          simp only [hne, ↓reduceDIte]
          exact congrArg w (Fin.ext (by dsimp; omega))
      right_inv := fun x => by
        funext j
        by_cases h : j.val < 6
        · simp [h]
        · simp only [h, ↓reduceDIte]
          exact congrArg x (Fin.ext (by dsimp; omega)) }
  unfold momentMatrixOf
  rw [← Equiv.sum_comp eSplit, Fintype.sum_prod_type]
  have hext : ∀ (u : Fin 7) (x : Fin 6 → Bool) (w : Fin (k - 6) → Bool),
      extSign (eSplit (x, w)) ⟨u.val, by omega⟩ = extSign x u := by
    intro u x w
    refine Fin.cases ?_ (fun i => ?_) u
    · rfl
    · change signVal (eSplit (x, w) ⟨i.val, by omega⟩) = signVal (x i)
      simp [eSplit, i.isLt]
  have hval : ∀ (x : Fin 6 → Bool) (w : Fin (k - 6) → Bool),
      liftDist hk ν (eSplit (x, w)) *
        extSign (eSplit (x, w)) ⟨a.val, by omega⟩ *
        extSign (eSplit (x, w)) ⟨b.val, by omega⟩ =
      (ν x * extSign x a * extSign x b) / (2 : ℝ) ^ (k - 6) := by
    intro x w
    rw [hext a, hext b]
    unfold liftDist
    have hx : (fun i => eSplit (x, w) (emb6 hk i)) = x := by
      funext i; simp [eSplit, i.isLt]
    rw [hx]; ring
  simp_rw [hval, Finset.sum_const, Finset.card_univ, Fintype.card_pi, Fintype.card_bool,
    Finset.prod_const, Finset.card_fin, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat]
  have hne : (2 : ℝ) ^ (k - 6) ≠ 0 := by positivity
  refine Finset.sum_congr rfl fun x _ => by field_simp

/-- **Corollary 1 (`PROOF.md` §2.6):** For EVERY arity `k ≥ 6`, `fPad k hk ∈ F_sym`, admits an
explicit `2`-point vanishing measure, and admits NO `1`-point vanishing measure (settling both
KTW `arXiv:1305.5500v2` §1.2 and Potechin *STOC 2019* §10 item 5 for all `k ≥ 6`). -/
theorem corollary1_all_arities_ge_6 (k : ℕ) (hk : 6 ≤ k) :
    InFSym (fPad k hk) ∧
    HasTwoPointVanishingSym (fPad k hk) ∧
    ¬ HasOnePointVanishingSym (fPad k hk) := by
  classical
  let z1 : MomentMatrix k := momentMatrixOf (liftDist hk nu1)
  let z2 : MomentMatrix k := momentMatrixOf (liftDist hk nu2)
  have hz1_mem : z1 ∈ momentPolytope (fPad k hk) := ⟨liftDist hk nu1, liftDist_isDist hk nu1_isDist, rfl⟩
  have hz2_mem : z2 ∈ momentPolytope (fPad k hk) := ⟨liftDist hk nu2, liftDist_isDist hk nu2_isDist, rfl⟩
  have hz1_ne_z2 : z1 ≠ z2 := by
    intro h
    have h23 : z1 ⟨2, by omega⟩ ⟨3, by omega⟩ = z2 ⟨2, by omega⟩ ⟨3, by omega⟩ :=
      congrFun (congrFun h ⟨2, by omega⟩) ⟨3, by omega⟩
    dsimp only [z1, z2] at h23
    have h1 : momentMatrixOf (liftDist hk nu1) ⟨2, by omega⟩ ⟨3, by omega⟩ = momentMatrixOf nu1 2 3 :=
      momentMatrixOf_liftDist_lo hk nu1 2 3
    have h2 : momentMatrixOf (liftDist hk nu2) ⟨2, by omega⟩ ⟨3, by omega⟩ = momentMatrixOf nu2 2 3 :=
      momentMatrixOf_liftDist_lo hk nu2 2 3
    rw [h1, h2] at h23
    change zeta1 2 3 = zeta2 2 3 at h23
    linarith [zeta1_entries.2.2.2.2, zeta2_entries.2.2.2.2]
  -- Helper: relate `vanishingSymAt (fPad k hk) (δ_{z_m}) t A` to `vanishingSymAt f6 (δ_{zeta_m}) t A`
  have hvan_lift : ∀ (ν : (Fin 6 → Bool) → ℝ) (t : ℕ) (A : Set (MomentMatrix t)),
      MeasurableSet A →
      vanishingSymAt (fPad k hk) (Measure.dirac (momentMatrixOf (liftDist hk ν))) t A =
        ((Nat.choose 6 t : ℝ) / (Nat.choose k t : ℝ)) *
          vanishingSymAt f6 (Measure.dirac (momentMatrixOf ν)) t A := by
    intro ν t A hA
    by_cases ht6 : t ≤ 6
    · have hpos6 : (0 : ℝ) < (Nat.choose 6 t * Nat.factorial t * 2 ^ t : ℕ) := by
        exact_mod_cast Nat.mul_pos (Nat.mul_pos (Nat.choose_pos ht6) (Nat.factorial_pos t)) (by positivity)
      have hposk : (0 : ℝ) < (Nat.choose k t * Nat.factorial t * 2 ^ t : ℕ) := by
        exact_mod_cast Nat.mul_pos (Nat.mul_pos (Nat.choose_pos (le_trans ht6 hk)) (Nat.factorial_pos t)) (by positivity)
      -- Bijection between subsets `S ⊆ Fin 6` of card `t` and subsets `S' ⊆ Fin k` of card `t` inside `{0..5}`
      let mapS : { S : Finset (Fin 6) // S.card = t } ↪ { S' : Finset (Fin k) // S'.card = t } :=
        ⟨fun S => ⟨S.val.map (emb6 hk), by simp [S.property]⟩, fun S1 S2 h => by
          apply Subtype.ext
          have hv := congrArg Subtype.val h
          exact Finset.map_injective (emb6 hk) hv⟩
      have hmapS_val : ∀ S : { S : Finset (Fin 6) // S.card = t },
          (mapS S).val = S.val.map (emb6 hk) := fun _ => rfl
      have hzero_out : ∀ S' : { S' : Finset (Fin k) // S'.card = t },
          S' ∉ Finset.univ.map mapS →
          (∑ π : Fin t ≃ ↥S'.val, ∑ b : Fin t → Bool,
            (∏ u : Fin t, signVal (b u)) * fourierCoeff (fPad k hk) S'.val *
              ((Measure.dirac (momentMatrixOf (liftDist hk ν))).map (projMatrix S'.val π b)).real A) = 0 := by
        intro S' hnot
        have hnot_lo : ¬ ∀ i ∈ S'.val, i.val < 6 := by
          intro hlo
          apply hnot
          rw [Finset.mem_map]
          let S0 : Finset (Fin 6) := S'.val.attach.image fun i => ⟨i.val.val, hlo i.val i.property⟩
          have hmap_eq : S0.map (emb6 hk) = S'.val := by
            ext j
            simp only [S0, Finset.mem_map, Finset.mem_image, Finset.mem_attach, true_and,
              Subtype.exists, emb6_apply]
            constructor
            · rintro ⟨i, ⟨j', hj', heq⟩, rfl⟩
              have hjeq : (⟨i.val, by omega⟩ : Fin k) = j' :=
                Fin.ext (by have hv := congrArg (Fin.val : Fin 6 → ℕ) heq; dsimp at hv; rw [← hv])
              rwa [hjeq]
            · intro hj
              exact ⟨⟨j.val, hlo j hj⟩, ⟨j, hj, rfl⟩, Fin.ext rfl⟩
          have hS0card : S0.card = t := by
            have := congrArg Finset.card hmap_eq
            simpa [S'.property] using this
          exact ⟨⟨S0, hS0card⟩, Finset.mem_univ _, Subtype.ext hmap_eq⟩
        have hf0 : fourierCoeff (fPad k hk) S'.val = 0 := by
          rw [fPad_fourier hk S'.val]
          simp only [hnot_lo, ↓reduceDIte]
        simp [hf0]
      have hsum_eq :
          (∑ S' : { S' : Finset (Fin k) // S'.card = t },
            ∑ π : Fin t ≃ ↥S'.val, ∑ b : Fin t → Bool,
              (∏ u : Fin t, signVal (b u)) * fourierCoeff (fPad k hk) S'.val *
                ((Measure.dirac (momentMatrixOf (liftDist hk ν))).map (projMatrix S'.val π b)).real A) =
          (∑ S : { S : Finset (Fin 6) // S.card = t },
            ∑ π : Fin t ≃ ↥S.val, ∑ b : Fin t → Bool,
              (∏ u : Fin t, signVal (b u)) * fourierCoeff f6 S.val *
                ((Measure.dirac (momentMatrixOf ν)).map (projMatrix S.val π b)).real A) := by
        rw [← Finset.sum_subset (Finset.subset_univ (Finset.univ.map mapS))
          (fun S' _ hnot => hzero_out S' hnot), Finset.sum_map]
        refine Finset.sum_congr rfl fun S _ => ?_
        have hlo : ∀ i ∈ (mapS S).val, i.val < 6 := by
          intro i hi
          rw [hmapS_val] at hi
          rcases Finset.mem_map.mp hi with ⟨j, _, rfl⟩
          exact j.isLt
        have hf_eq : fourierCoeff (fPad k hk) (mapS S).val = fourierCoeff f6 S.val := by
          rw [fPad_fourier hk (mapS S).val, dite_true_val hlo]
          congr 1
          ext i
          simp only [Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists]
          constructor
          · rintro ⟨j, hj, heq⟩
            rw [hmapS_val] at hj
            rcases Finset.mem_map.mp hj with ⟨i', hi', rfl⟩
            have : i' = i :=
              Fin.ext (by have hv := congrArg (Fin.val : Fin 6 → ℕ) heq; rw [emb6_val] at hv; exact hv)
            rwa [← this]
          · intro hi
            exact ⟨emb6 hk i, by rw [hmapS_val]; exact Finset.mem_map.mpr ⟨i, hi, rfl⟩, Fin.ext rfl⟩
        let eS : ↥S.val ≃ ↥(mapS S).val :=
          { toFun := fun ⟨i, hi⟩ => ⟨emb6 hk i, Finset.mem_map.mpr ⟨i, hi, rfl⟩⟩
            invFun := fun ⟨j, hj⟩ => ⟨⟨j.val, hlo j hj⟩, by
              rw [hmapS_val] at hj
              rcases Finset.mem_map.mp hj with ⟨i, hi, heq⟩
              have : (⟨j.val, hlo j hj⟩ : Fin 6) = i :=
                Fin.ext (by have hv := congrArg (Fin.val : Fin k → ℕ) heq; rw [emb6_val] at hv; exact hv.symm)
              rwa [this]⟩
            left_inv := fun ⟨i, _⟩ => Subtype.ext (Fin.ext rfl)
            right_inv := fun ⟨j, _⟩ => Subtype.ext (Fin.ext rfl) }
        let ePi : (Fin t ≃ ↥S.val) ≃ (Fin t ≃ ↥(mapS S).val) :=
          Equiv.equivCongr (Equiv.refl (Fin t)) eS
        rw [← Equiv.sum_comp ePi]
        refine Finset.sum_congr rfl fun π _ => Finset.sum_congr rfl fun b _ => ?_
        rw [hf_eq, dirac_map_proj_real _ _ _ _ hA, dirac_map_proj_real _ _ _ _ hA]
        have hproj : projMatrix (mapS S).val (ePi π) b (momentMatrixOf (liftDist hk ν)) =
            projMatrix S.val π b (momentMatrixOf ν) := by
          funext a c
          unfold projMatrix
          congr 1
          have hidx : ∀ u : Fin (t + 1),
              extIdx (ePi π) u = ⟨(extIdx π u).val, by omega⟩ := by
            intro u
            refine Fin.cases rfl (fun r => ?_) u
            apply Fin.ext
            simp [extIdx, ePi, eS]
          rw [hidx a, hidx c, momentMatrixOf_liftDist_lo hk ν (extIdx π a) (extIdx π c)]
        rw [hproj]
      unfold vanishingSymAt
      rw [hsum_eq]
      have hfac_ne : (Nat.factorial t * 2 ^ t : ℝ) ≠ 0 := by positivity
      have hchk_ne : (Nat.choose k t : ℝ) ≠ 0 := by
        exact_mod_cast Nat.ne_of_gt (Nat.choose_pos (le_trans ht6 hk))
      have hch6_ne : (Nat.choose 6 t : ℝ) ≠ 0 := by
        exact_mod_cast Nat.ne_of_gt (Nat.choose_pos ht6)
      push_cast
      field_simp
    · -- `t > 6`: every `t`-subset of `Fin k` has a coordinate `≥ 6`, so `fPad_fourier = 0`!
      have h0 : ∀ S : { S : Finset (Fin k) // S.card = t },
          fourierCoeff (fPad k hk) S.val = 0 := by
        intro S
        rw [fPad_fourier hk S.val]
        have hnot : ¬ ∀ i ∈ S.val, i.val < 6 := by
          intro hlo
          have hsub : S.val ⊆ Finset.univ.map (emb6 hk) := by
            intro j hj
            exact Finset.mem_map.mpr ⟨⟨j.val, hlo j hj⟩, Finset.mem_univ _, Fin.ext rfl⟩
          have hle : S.val.card ≤ 6 := by
            simpa using Finset.card_le_card hsub
          omega
        simp [hnot]
      have hch0 : Nat.choose 6 t = 0 := Nat.choose_eq_zero_of_lt (by omega)
      unfold vanishingSymAt
      simp [h0, hch0]
  have h2pt : IsVanishingSym (fPad k hk)
      (ENNReal.ofReal (1 / 6 : ℝ) • Measure.dirac z1 +
       ENNReal.ofReal (1 - 1 / 6 : ℝ) • Measure.dirac z2) := by
    obtain ⟨hprob, hsupp⟩ := isProb_two_dirac (w := 1 / 6) hz1_mem hz2_mem (by norm_num) (by norm_num)
    refine ⟨hprob, hsupp, fun t ht1 htk A hA => ?_⟩
    rw [vanishingSymAt_two_dirac (fPad k hk) z1 z2 (w := 1 / 6) (by norm_num) (by norm_num) t hA,
      hvan_lift nu1 t A hA, hvan_lift nu2 t A hA]
    by_cases ht6 : t ≤ 6
    · have hbase := f6_two_point_vanishing.2.2 t ht1 ht6 A hA
      rw [vanishingSymAt_two_dirac f6 zeta1 zeta2 (w := 1 / 6) (by norm_num) (by norm_num) t hA] at hbase
      change (1 / 6 : ℝ) * ((Nat.choose 6 t : ℝ) / (Nat.choose k t : ℝ) *
          vanishingSymAt f6 (Measure.dirac zeta1) t A) +
        (1 - 1 / 6) * ((Nat.choose 6 t : ℝ) / (Nat.choose k t : ℝ) *
          vanishingSymAt f6 (Measure.dirac zeta2) t A) = 0
      calc _ = ((Nat.choose 6 t : ℝ) / (Nat.choose k t : ℝ)) *
              ((1 / 6 : ℝ) * vanishingSymAt f6 (Measure.dirac zeta1) t A +
               (1 - 1 / 6) * vanishingSymAt f6 (Measure.dirac zeta2) t A) := by ring
        _ = 0 := by rw [hbase, mul_zero]
    · have hch0 : Nat.choose 6 t = 0 := Nat.choose_eq_zero_of_lt (by omega)
      simp [hch0]
  -- Impossibility of 1-point vanishing measure on `C(fPad k hk)`
  have hno1 : ¬ HasOnePointVanishingSym (fPad k hk) := by
    rintro ⟨ζ, hζ, _, _, hvan⟩
    -- Project `ζ` back to `Fin 7 → Fin 7 → ℝ` via `emb6`: it lies in `momentPolytope f6`!
    rcases hζ with ⟨ν, hν, rfl⟩
    let ν6 : (Fin 6 → Bool) → ℝ := fun y =>
      ∑ x ∈ Finset.univ.filter (fun x : Fin k → Bool => (fun i => x (emb6 hk i)) = y), ν x
    have hν6 : IsDistOn f6 ν6 := by
      refine ⟨fun y => Finset.sum_nonneg fun x _ => hν.1 x, ?_, ?_⟩
      · have hpart := Finset.sum_fiberwise_of_maps_to
          (s := (Finset.univ : Finset (Fin k → Bool)))
          (t := (Finset.univ : Finset (Fin 6 → Bool)))
          (g := fun x i => x (emb6 hk i))
          (f := ν) (fun _ _ => Finset.mem_univ _)
        simpa [ν6, hν.2.1] using hpart
      · intro y hy
        by_contra hf
        have hall0 : ∀ x ∈ Finset.univ.filter (fun x : Fin k → Bool => (fun i => x (emb6 hk i)) = y),
            ν x = 0 := by
          intro x hx
          have hxy : (fun i => x (emb6 hk i)) = y := (Finset.mem_filter.mp hx).2
          by_contra hne
          have hfx := hν.2.2 x hne
          unfold fPad at hfx
          rw [hxy] at hfx
          exact hf hfx
        exact hy (Finset.sum_eq_zero hall0)
    have hζ6_eq : ∀ a b : Fin 7,
        momentMatrixOf ν ⟨a.val, by omega⟩ ⟨b.val, by omega⟩ = momentMatrixOf ν6 a b := by
      intro a b
      unfold momentMatrixOf ν6
      have hpart := Finset.sum_fiberwise_of_maps_to
        (s := (Finset.univ : Finset (Fin k → Bool)))
        (t := (Finset.univ : Finset (Fin 6 → Bool)))
        (g := fun x i => x (emb6 hk i))
        (f := fun x => ν x * extSign x ⟨a.val, by omega⟩ * extSign x ⟨b.val, by omega⟩)
        (fun _ _ => Finset.mem_univ _)
      rw [← hpart]
      refine Finset.sum_congr rfl fun y _ => ?_
      rw [Finset.sum_mul, Finset.sum_mul]
      refine Finset.sum_congr rfl fun x hx => ?_
      have hxy : (fun i => x (emb6 hk i)) = y := (Finset.mem_filter.mp hx).2
      have hext : ∀ u : Fin 7, extSign x ⟨u.val, by omega⟩ = extSign y u := fun u =>
        Fin.cases rfl (fun i => by
          change signVal (x (emb6 hk i)) = signVal (y i)
          rw [← hxy]) u
      rw [hext a, hext b]
    have hhyp : momentMatrixOf ν ⟨1, by omega⟩ ⟨2, by omega⟩ +
        momentMatrixOf ν ⟨1, by omega⟩ ⟨3, by omega⟩ -
        momentMatrixOf ν ⟨2, by omega⟩ ⟨3, by omega⟩ = 1 := by
      have h12 : momentMatrixOf ν ⟨1, by omega⟩ ⟨2, by omega⟩ = momentMatrixOf ν6 1 2 := hζ6_eq 1 2
      have h13 : momentMatrixOf ν ⟨1, by omega⟩ ⟨3, by omega⟩ = momentMatrixOf ν6 1 3 := hζ6_eq 1 3
      have h23 : momentMatrixOf ν ⟨2, by omega⟩ ⟨3, by omega⟩ = momentMatrixOf ν6 2 3 := hζ6_eq 2 3
      rw [h12, h13, h23]
      exact f6_hyperplane ⟨ν6, hν6, rfl⟩
    -- Apply `hvan` at `t = 2` on `slice12 r`
    have hζ_mem : momentMatrixOf ν ∈ momentPolytope (fPad k hk) := ⟨ν, hν, rfl⟩
    have heta : ∀ r : ℝ, 0 < r →
        2 * ((if momentMatrixOf ν ⟨1, by omega⟩ ⟨2, by omega⟩ = r then (1 : ℝ) else 0) -
             (if momentMatrixOf ν ⟨1, by omega⟩ ⟨2, by omega⟩ = -r then 1 else 0)) +
        2 * ((if momentMatrixOf ν ⟨1, by omega⟩ ⟨3, by omega⟩ = r then (1 : ℝ) else 0) -
             (if momentMatrixOf ν ⟨1, by omega⟩ ⟨3, by omega⟩ = -r then 1 else 0)) +
        ((if momentMatrixOf ν ⟨2, by omega⟩ ⟨3, by omega⟩ = r then (1 : ℝ) else 0) -
         (if momentMatrixOf ν ⟨2, by omega⟩ ⟨3, by omega⟩ = -r then 1 else 0)) = 0 := by
      intro r _
      have h0 := hvan 2 (by omega) (by omega) (slice12 r) (measurableSet_slice12 r)
      unfold vanishingSymAt at h0
      let i0 : Fin k := ⟨0, by omega⟩
      let i1 : Fin k := ⟨1, by omega⟩
      let i2 : Fin k := ⟨2, by omega⟩
      have h01_ne : i0 ≠ i1 := by intro h; have := congrArg Fin.val h; dsimp [i0, i1] at this; omega
      have h02_ne : i0 ≠ i2 := by intro h; have := congrArg Fin.val h; dsimp [i0, i2] at this; omega
      have h12_ne : i1 ≠ i2 := by intro h; have := congrArg Fin.val h; dsimp [i1, i2] at this; omega
      let S01 : { S : Finset (Fin k) // S.card = 2 } := ⟨{i0, i1}, Finset.card_pair h01_ne⟩
      let S02 : { S : Finset (Fin k) // S.card = 2 } := ⟨{i0, i2}, Finset.card_pair h02_ne⟩
      let S12 : { S : Finset (Fin k) // S.card = 2 } := ⟨{i1, i2}, Finset.card_pair h12_ne⟩
      have hfk_val : ∀ S : { S : Finset (Fin k) // S.card = 2 },
          fourierCoeff (fPad k hk) S.val =
            if S.val = {i0, i1} then 1 / 4
            else if S.val = {i0, i2} then 1 / 4
            else if S.val = {i1, i2} then 1 / 8
            else 0 := by
        intro S
        rw [fPad_fourier hk S.val]
        by_cases hlo : ∀ i ∈ S.val, i.val < 6
        · rw [dite_true_val hlo]
          let S6 : Finset (Fin 6) := S.val.attach.image fun i => ⟨i.val.val, hlo i.val i.property⟩
          have hcard6 : S6.card = 2 := by
            dsimp only [S6]
            rw [Finset.card_image_of_injective
              (f := fun i : {x // x ∈ S.val} => (⟨i.val.val, hlo i.val i.property⟩ : Fin 6))
              _ (fun a b h => Subtype.ext (Fin.ext (congrArg (Fin.val : Fin 6 → ℕ) h))),
              Finset.card_attach, S.property]
          rw [f6_fourier_level2 S6 hcard6]
          have hiff_pair : ∀ (a b : Fin 6),
              (S6 = {a, b}) ↔ (S.val = {emb6 hk a, emb6 hk b}) := by
            intro a b
            constructor
            · intro hEq
              ext j
              simp only [Finset.mem_insert, Finset.mem_singleton, emb6_apply]
              constructor
              · intro hj
                have hmem : (⟨j.val, hlo j hj⟩ : Fin 6) ∈ S6 :=
                  Finset.mem_image.mpr ⟨⟨j, hj⟩, Finset.mem_attach _ _, rfl⟩
                rw [hEq] at hmem
                simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
                rcases hmem with ha | hb
                · left; exact Fin.ext (congrArg (Fin.val : Fin 6 → ℕ) ha)
                · right; exact Fin.ext (congrArg (Fin.val : Fin 6 → ℕ) hb)
              · rintro (rfl | rfl)
                · have ha : a ∈ S6 := by rw [hEq]; simp
                  rcases Finset.mem_image.mp ha with ⟨⟨j, hj⟩, _, heq⟩
                  have : (⟨a.val, by omega⟩ : Fin k) = j := Fin.ext (congrArg (Fin.val : Fin 6 → ℕ) heq).symm
                  rwa [this]
                · have hb : b ∈ S6 := by rw [hEq]; simp
                  rcases Finset.mem_image.mp hb with ⟨⟨j, hj⟩, _, heq⟩
                  have : (⟨b.val, by omega⟩ : Fin k) = j := Fin.ext (congrArg (Fin.val : Fin 6 → ℕ) heq).symm
                  rwa [this]
            · intro hEq
              ext j
              simp only [S6, Finset.mem_image, Finset.mem_attach, true_and, Subtype.exists,
                hEq, Finset.mem_insert, Finset.mem_singleton, emb6_apply]
              constructor
              · rintro ⟨x, rfl | rfl, heq⟩
                · left; exact (Fin.ext (congrArg (Fin.val : Fin 6 → ℕ) heq)).symm
                · right; exact (Fin.ext (congrArg (Fin.val : Fin 6 → ℕ) heq)).symm
              · rintro (hja | hjb)
                · subst hja; exact ⟨⟨j.val, by omega⟩, Or.inl rfl, Fin.ext rfl⟩
                · subst hjb; exact ⟨⟨j.val, by omega⟩, Or.inr rfl, Fin.ext rfl⟩
          have h1 := hiff_pair 0 1
          have h2 := hiff_pair 0 2
          have h3 := hiff_pair 1 2
          change (if S6 = {0, 1} then (1 / 4 : ℝ) else if S6 = {0, 2} then 1 / 4
            else if S6 = {1, 2} then 1 / 8 else 0) = _
          simp only [h1, h2, h3]
          rfl
        · rw [dite_false_val hlo]
          have hne01 : S.val ≠ {i0, i1} := by
            intro hEq; apply hlo; rw [hEq]; intro i hi; simp [i0, i1] at hi
            rcases hi with rfl | rfl <;> dsimp [i0, i1] <;> omega
          have hne02 : S.val ≠ {i0, i2} := by
            intro hEq; apply hlo; rw [hEq]; intro i hi; simp [i0, i2] at hi
            rcases hi with rfl | rfl <;> dsimp [i0, i2] <;> omega
          have hne12 : S.val ≠ {i1, i2} := by
            intro hEq; apply hlo; rw [hEq]; intro i hi; simp [i1, i2] at hi
            rcases hi with rfl | rfl <;> dsimp [i1, i2] <;> omega
          simp [hne01, hne02, hne12]
      have hsub : ∀ S : { S : Finset (Fin k) // S.card = 2 },
          S ∉ ({S01, S02, S12} : Finset _) →
          (∑ π : Fin 2 ≃ ↥S.val, ∑ b : Fin 2 → Bool,
            (∏ u : Fin 2, signVal (b u)) * fourierCoeff (fPad k hk) S.val *
              ((Measure.dirac (momentMatrixOf ν)).map (projMatrix S.val π b)).real (slice12 r)) = 0 := by
        intro S hS
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hS
        have hf0 : fourierCoeff (fPad k hk) S.val = 0 := by
          rw [hfk_val S]
          have h01 : S.val ≠ {i0, i1} := fun h => hS.1 (Subtype.ext h)
          have h02 : S.val ≠ {i0, i2} := fun h => hS.2.1 (Subtype.ext h)
          have h12 : S.val ≠ {i1, i2} := fun h => hS.2.2 (Subtype.ext h)
          simp [h01, h02, h12]
        simp [hf0]
      rw [← Finset.sum_subset (Finset.subset_univ ({S01, S02, S12} : Finset _))
        (fun S _ hS => hsub S hS)] at h0
      have hne1 : S01 ≠ S02 := by
        intro h
        have hv : ({i0, i1} : Finset (Fin k)) = {i0, i2} := congrArg Subtype.val h
        have hmem : i1 ∈ ({i0, i2} : Finset (Fin k)) := by rw [← hv]; simp
        simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
        rcases hmem with h' | h'
        · exact h01_ne h'.symm
        · exact h12_ne h'
      have hne2 : S01 ≠ S12 := by
        intro h
        have hv : ({i0, i1} : Finset (Fin k)) = {i1, i2} := congrArg Subtype.val h
        have hmem : i0 ∈ ({i1, i2} : Finset (Fin k)) := by rw [← hv]; simp
        simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
        rcases hmem with h' | h'
        · exact h01_ne h'
        · exact h02_ne h'
      have hne3 : S02 ≠ S12 := by
        intro h
        have hv : ({i0, i2} : Finset (Fin k)) = {i1, i2} := congrArg Subtype.val h
        have hmem : i0 ∈ ({i1, i2} : Finset (Fin k)) := by rw [← hv]; simp
        simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
        rcases hmem with h' | h'
        · exact h01_ne h'
        · exact h02_ne h'
      rw [Finset.sum_insert (by simp [hne1, hne2]), Finset.sum_insert (by simp [hne3]),
        Finset.sum_singleton] at h0
      have heval : ∀ (a b : Fin k) (hab : a ≠ b),
          (∑ π : Fin 2 ≃ ↥({a, b} : Finset (Fin k)), ∑ s : Fin 2 → Bool,
            (∏ u : Fin 2, signVal (s u)) * fourierCoeff (fPad k hk) {a, b} *
              ((Measure.dirac (momentMatrixOf ν)).map (projMatrix {a, b} π s)).real (slice12 r)) =
          4 * fourierCoeff (fPad k hk) {a, b} *
            ((if momentMatrixOf ν a.succ b.succ = r then (1 : ℝ) else 0) -
             (if momentMatrixOf ν a.succ b.succ = -r then (1 : ℝ) else 0)) := by
        intro a b hab
        have hpull : ∀ π : Fin 2 ≃ ↥({a, b} : Finset (Fin k)),
            (∑ s : Fin 2 → Bool, (∏ u : Fin 2, signVal (s u)) * fourierCoeff (fPad k hk) {a, b} *
              ((Measure.dirac (momentMatrixOf ν)).map (projMatrix {a, b} π s)).real (slice12 r)) =
            fourierCoeff (fPad k hk) {a, b} * (2 * ((if momentMatrixOf ν a.succ b.succ = r then (1 : ℝ) else 0) -
              (if momentMatrixOf ν a.succ b.succ = -r then (1 : ℝ) else 0))) := by
          intro π
          have hcomm : ∀ s : Fin 2 → Bool,
              (∏ u : Fin 2, signVal (s u)) * fourierCoeff (fPad k hk) {a, b} *
                ((Measure.dirac (momentMatrixOf ν)).map (projMatrix {a, b} π s)).real (slice12 r) =
              fourierCoeff (fPad k hk) {a, b} * ((∏ u : Fin 2, signVal (s u)) *
                ((Measure.dirac (momentMatrixOf ν)).map (projMatrix {a, b} π s)).real (slice12 r)) := fun _ => by ring
          simp_rw [hcomm, ← Finset.mul_sum, level2_dirac_slice12 hζ_mem hab π r]
        simp_rw [hpull]
        rw [Finset.sum_const, Finset.card_univ, card_equiv_pair hab]
        ring
      dsimp only [S01, S02, S12] at h0
      rw [heval i0 i1 h01_ne, heval i0 i2 h02_ne, heval i1 i2 h12_ne,
        hfk_val S01, hfk_val S02, hfk_val S12] at h0
      have hv1 : ({i0, i2} : Finset (Fin k)) ≠ {i0, i1} := fun h => hne1 (Subtype.ext h.symm)
      have hv2 : ({i1, i2} : Finset (Fin k)) ≠ {i0, i1} := fun h => hne2 (Subtype.ext h.symm)
      have hv3 : ({i1, i2} : Finset (Fin k)) ≠ {i0, i2} := fun h => hne3 (Subtype.ext h.symm)
      dsimp only [S01, S02, S12] at h0
      simp only [↓reduceIte, hv1, hv2, hv3] at h0
      have hpos : (0 : ℝ) < (1 / ((Nat.choose k 2 * Nat.factorial 2 * 2 ^ 2 : ℕ) : ℝ)) := by
        have hch : 0 < Nat.choose k 2 := Nat.choose_pos (by omega)
        have hfac : 0 < Nat.factorial 2 := Nat.factorial_pos 2
        have hmul : 0 < Nat.choose k 2 * Nat.factorial 2 * 2 ^ 2 := by positivity
        have : (0 : ℝ) < ((Nat.choose k 2 * Nat.factorial 2 * 2 ^ 2 : ℕ) : ℝ) := by exact_mod_cast hmul
        exact one_div_pos.mpr this
      rcases mul_eq_zero.mp h0 with hcoef0 | hsum0
      · linarith
      · have hs0 : i0.succ = ⟨1, by omega⟩ := Fin.ext rfl
        have hs1 : i1.succ = ⟨2, by omega⟩ := Fin.ext rfl
        have hs2 : i2.succ = ⟨3, by omega⟩ := Fin.ext rfl
        rw [hs0, hs1, hs2] at hsum0
        linarith
    have hzero := eta_vanishing_forces_sum_zero heta
    linarith
  exact ⟨⟨_, h2pt⟩, ⟨z1, hz1_mem, z2, hz2_mem, hz1_ne_z2, 1 / 6, by norm_num, by norm_num, h2pt⟩, hno1⟩

/-- **Proposition 1 (`PROOF.md` §2.6):** `f6 ∈ F_sym \ F_part`: **NO** Borel probability measure
`Λ` on `C(f6)` (of any support size — finite or infinite) satisfies the partite vanishing
condition `IsVanishingPart f6 Λ`. -/
theorem proposition1_f6_not_in_FPart : InFSym f6 ∧ ¬ InFPart f6 := by
  refine ⟨⟨_, f6_two_point_vanishing⟩, ?_⟩
  rintro ⟨Λ, hprob, hsupp, hvan⟩
  have : IsProbabilityMeasure Λ := hprob
  have hae : ∀ᵐ ζ ∂Λ, ζ ∈ momentPolytope f6 := by
    rwa [ae_iff, show {ζ | ζ ∉ momentPolytope f6} = (momentPolytope f6)ᶜ from rfl]
  -- Helper: for any pair `S = {i, j}` (`i < j`) with `f̂₆(S) ≠ 0`, `∫ ζ, ζ i.succ j.succ ∂Λ = 0`!
  have hint_zero : ∀ (i j : Fin 6) (hij : i < j),
      fourierCoeff f6 {i, j} ≠ 0 →
      ∫ ζ, ζ i.succ j.succ ∂Λ = 0 := by
    intro i j hij hfc_ne
    let S : Finset (Fin 6) := {i, j}
    have hScard : S.card = 2 := Finset.card_pair (ne_of_lt hij)
    let π : Fin 2 ≃ ↥S := (S.orderIsoOfFin hScard).toEquiv
    have hπ0 : (π 0).val = i := by
      have hlt : (π 0).val < (π 1).val := (S.orderIsoOfFin hScard).strictMono (by decide : (0 : Fin 2) < 1)
      have h0 : (π 0).val = i ∨ (π 0).val = j := by
        have hp := (π 0).property; simp only [S, Finset.mem_insert, Finset.mem_singleton] at hp; exact hp
      have h1 : (π 1).val = i ∨ (π 1).val = j := by
        have hp := (π 1).property; simp only [S, Finset.mem_insert, Finset.mem_singleton] at hp; exact hp
      rcases h0 with h0 | h0 <;> rcases h1 with h1 | h1
      · rw [h0, h1] at hlt; exact (lt_irrefl _ hlt).elim
      · exact h0
      · rw [h0, h1] at hlt; exact (lt_asymm hij hlt).elim
      · rw [h0, h1] at hlt; exact (lt_irrefl _ hlt).elim
    have hπ1 : (π 1).val = j := by
      have hlt : (π 0).val < (π 1).val := (S.orderIsoOfFin hScard).strictMono (by decide : (0 : Fin 2) < 1)
      have h1 : (π 1).val = i ∨ (π 1).val = j := by
        have hp := (π 1).property; simp only [S, Finset.mem_insert, Finset.mem_singleton] at hp; exact hp
      rcases h1 with h1 | h1
      · rw [hπ0, h1] at hlt; exact (lt_irrefl _ hlt).elim
      · exact h1
    let bPP : Fin 2 → Bool := fun _ => true
    let bMM : Fin 2 → Bool := fun _ => false
    let bPM : Fin 2 → Bool := fun u => if u = 0 then true else false
    let bMP : Fin 2 → Bool := fun u => if u = 0 then false else true
    let μPos : Measure (MomentMatrix 2) :=
      Λ.map (projMatrix S π bPP) + Λ.map (projMatrix S π bMM)
    let μNeg : Measure (MomentMatrix 2) :=
      Λ.map (projMatrix S π bPM) + Λ.map (projMatrix S π bMP)
    have : IsFiniteMeasure (Λ.map (projMatrix S π bPP)) :=
      Measure.isFiniteMeasure_map Λ (projMatrix S π bPP)
    have : IsFiniteMeasure (Λ.map (projMatrix S π bMM)) :=
      Measure.isFiniteMeasure_map Λ (projMatrix S π bMM)
    have : IsFiniteMeasure (Λ.map (projMatrix S π bPM)) :=
      Measure.isFiniteMeasure_map Λ (projMatrix S π bPM)
    have : IsFiniteMeasure (Λ.map (projMatrix S π bMP)) :=
      Measure.isFiniteMeasure_map Λ (projMatrix S π bMP)
    -- Step A: `vanishingPartAt f6 Λ S A = 0` gives `μPos = μNeg` as Borel measures!
    have hμ_eq : μPos = μNeg := by
      ext A hA
      -- Convert `S.card` to `2` via `subst` on a generalized `m = S.card`
      have hvan2 : ∀ (m : ℕ) (hm : S.card = m) (B : Set (MomentMatrix m)),
          MeasurableSet B →
          ∑ b : Fin m → Bool, (∏ u : Fin m, signVal (b u)) *
            (Λ.map (projMatrix S (S.orderIsoOfFin hm).toEquiv b)).real B = 0 := by
        intro m hm B hB
        subst hm
        have h0 := hvan S ⟨i, by simp [S]⟩ B hB
        unfold vanishingPartAt at h0
        have hpos : (1 / ((2 ^ S.card : ℕ) : ℝ)) * fourierCoeff f6 S ≠ 0 := by
          apply mul_ne_zero
          · exact one_div_ne_zero (by positivity)
          · exact hfc_ne
        exact (mul_eq_zero.mp h0).resolve_left hpos
      have hsum0 := hvan2 2 hScard A hA
      let e4 : (Bool × Bool) ≃ (Fin 2 → Bool) :=
        { toFun := fun p u => if u = 0 then p.1 else p.2
          invFun := fun b => (b 0, b 1)
          left_inv := fun ⟨_, _⟩ => rfl
          right_inv := fun b => by funext u; fin_cases u <;> rfl }
      rw [← Equiv.sum_comp e4] at hsum0
      simp only [Fintype.sum_prod_type, Fintype.sum_bool, Fin.prod_univ_two, e4, Equiv.coe_fn_mk,
        Fin.isValue, ↓reduceIte, show (1 : Fin 2) ≠ 0 by decide, signVal_true, signVal_false,
        mul_one, mul_neg, neg_mul, one_mul, neg_neg] at hsum0
      have hb1 : (fun u : Fin 2 => if u = 0 then true else true) = bPP := by
        funext u; fin_cases u <;> rfl
      have hb2 : (fun u : Fin 2 => if u = 0 then false else false) = bMM := by
        funext u; fin_cases u <;> rfl
      have hb3 : (fun u : Fin 2 => if u = 0 then true else false) = bPM := rfl
      have hb4 : (fun u : Fin 2 => if u = 0 then false else true) = bMP := rfl
      rw [hb1, hb2, hb3, hb4] at hsum0
      have hreal_eq : (μPos A).toReal = (μNeg A).toReal := by
        simp only [μPos, μNeg, FunLike.coe_add, Pi.add_apply]
        rw [ENNReal.toReal_add (measure_ne_top _ _) (measure_ne_top _ _),
          ENNReal.toReal_add (measure_ne_top _ _) (measure_ne_top _ _)]
        simp only [Measure.real] at hsum0
        linarith
      exact (ENNReal.toReal_eq_toReal_iff' (measure_ne_top _ _) (measure_ne_top _ _)).mp hreal_eq
    -- Step B: Integrate bounded continuous `M ↦ M 1 2` against `μPos = μNeg`!
    let φ : MomentMatrix 2 → ℝ := fun M => M 1 2
    have hφ_cont : Continuous φ := (continuous_apply (2 : Fin 3)).comp (continuous_apply (1 : Fin 3))
    have hφ_int : ∀ b : Fin 2 → Bool, Integrable φ (Λ.map (projMatrix S π b)) := by
      intro b
      have : IsFiniteMeasure (Λ.map (projMatrix S π b)) := Measure.isFiniteMeasure_map Λ _
      refine Integrable.of_bound hφ_cont.aestronglyMeasurable 1 ?_
      rw [ae_map_iff (measurable_projMatrix S π b).aemeasurable
        (measurableSet_le hφ_cont.norm.measurable measurable_const)]
      filter_upwards [hae] with ζ hζ
      change |extSign b (Fin.succ 0) * extSign b (Fin.succ 1) *
          ζ (extIdx π (Fin.succ 0)) (extIdx π (Fin.succ 1))| ≤ 1
      simp only [extSign_succ, extIdx_succ, abs_mul, abs_signVal, one_mul]
      exact momentPolytope_abs_le_one hζ _ _
    have hint_eq : (∫ M, φ M ∂μPos) = (∫ M, φ M ∂μNeg) := by rw [hμ_eq]
    rw [integral_add_measure (hφ_int bPP) (hφ_int bMM),
      integral_add_measure (hφ_int bPM) (hφ_int bMP)] at hint_eq
    have hmap_int : ∀ b : Fin 2 → Bool,
        (∫ M, φ M ∂(Λ.map (projMatrix S π b))) =
        signVal (b 0) * signVal (b 1) * ∫ ζ, ζ i.succ j.succ ∂Λ := by
      intro b
      rw [integral_map (measurable_projMatrix S π b).aemeasurable hφ_cont.aestronglyMeasurable]
      have hfun : (fun ζ : MomentMatrix 6 => φ (projMatrix S π b ζ)) =
          fun ζ => (signVal (b 0) * signVal (b 1)) * ζ i.succ j.succ := by
        funext ζ
        change extSign b (Fin.succ 0) * extSign b (Fin.succ 1) *
            ζ (extIdx π (Fin.succ 0)) (extIdx π (Fin.succ 1)) =
          (signVal (b 0) * signVal (b 1)) * ζ i.succ j.succ
        simp only [extSign_succ, extIdx_succ, hπ0, hπ1]
      rw [hfun, integral_const_mul]
    rw [hmap_int bPP, hmap_int bMM, hmap_int bPM, hmap_int bMP] at hint_eq
    simp only [bPP, bMM, bPM, bMP, Fin.isValue, ↓reduceIte, show (1 : Fin 2) ≠ 0 by decide,
      signVal_true, signVal_false] at hint_eq
    linarith
  have h12 : ∫ ζ, ζ 1 2 ∂Λ = 0 := hint_zero 0 1 (by decide) (by
    rw [f6_fourier_level2 _ (by decide)]; simp)
  have h13 : ∫ ζ, ζ 1 3 ∂Λ = 0 := hint_zero 0 2 (by decide) (by
    rw [f6_fourier_level2 _ (by decide)]
    simp only [show ({0, 2} : Finset (Fin 6)) ≠ {0, 1} by decide, ↓reduceIte]; norm_num)
  have h23 : ∫ ζ, ζ 2 3 ∂Λ = 0 := hint_zero 1 2 (by decide) (by
    rw [f6_fourier_level2 _ (by decide)]
    simp only [show ({1, 2} : Finset (Fin 6)) ≠ {0, 1} by decide,
      show ({1, 2} : Finset (Fin 6)) ≠ {0, 2} by decide, ↓reduceIte]; norm_num)
  have hint_coord : ∀ a b : Fin 7, Integrable (fun ζ : MomentMatrix 6 => ζ a b) Λ := by
    intro a b
    have hcont : Continuous (fun ζ : MomentMatrix 6 => ζ a b) :=
      (continuous_apply b).comp (continuous_apply a)
    refine Integrable.of_bound hcont.aestronglyMeasurable 1 ?_
    filter_upwards [hae] with ζ hζ
    simpa [Real.norm_eq_abs] using momentPolytope_abs_le_one hζ a b
  have hsum_int : ∫ ζ, (ζ 1 2 + ζ 1 3 - ζ 2 3) ∂Λ = 0 := by
    have h123 : Integrable (fun ζ : MomentMatrix 6 => ζ 1 2 + ζ 1 3) Λ :=
      (hint_coord 1 2).add (hint_coord 1 3)
    rw [integral_sub h123 (hint_coord 2 3),
      integral_add (hint_coord 1 2) (hint_coord 1 3), h12, h13, h23]
    norm_num
  have hsum_one : ∫ ζ, (ζ 1 2 + ζ 1 3 - ζ 2 3) ∂Λ = 1 := by
    have hae1 : (fun ζ : MomentMatrix 6 => ζ 1 2 + ζ 1 3 - ζ 2 3) =ᵐ[Λ] fun _ => (1 : ℝ) := by
      filter_upwards [hae] with ζ hζ
      exact f6_hyperplane hζ
    rw [integral_congr_ae hae1, integral_const]
    simp [Measure.real, measure_univ]
  linarith

/-! ## §4. Direct Resolution of KTW's Specific Test Cases (`ah2` Example 8.7 & `GLST+`) -/

/-- Helper: split a sum over `Fin 4 → Bool` into 4 nested Boolean sums. -/
lemma sum_fin4_bool (g : (Fin 4 → Bool) → ℝ) :
    (∑ x : Fin 4 → Bool, g x) =
      ∑ b0 : Bool, ∑ b1 : Bool, ∑ b2 : Bool, ∑ b3 : Bool, g ![b0, b1, b2, b3] := by
  let e : (Bool × Bool × Bool × Bool) ≃ (Fin 4 → Bool) :=
    { toFun := fun ⟨b0, b1, b2, b3⟩ => ![b0, b1, b2, b3]
      invFun := fun x => (x 0, x 1, x 2, x 3)
      left_inv := fun ⟨_, _, _, _⟩ => rfl
      right_inv := fun x => by funext i; fin_cases i <;> rfl }
  rw [← Equiv.sum_comp e]
  simp only [Fintype.sum_prod_type, e, Equiv.coe_fn_mk]

/-- Austrin–Håstad Example 8.7 (`arXiv:1204.5662`, `journal3.tex` L1534):
`P_{8.7}(x₁, x₂, x₃, x₄) = 1/2 + x₁/4 - x₁ x₄/4 - x₁ x₂ x₃/4 - x₁ x₂ x₃ x₄/4`. -/
def predAH87 : Pred 4 := fun x =>
  if x 3 then !(xor (xor (x 0) (x 1)) (x 2)) else x 0

def ah87Coeff (S : Finset (Fin 4)) : ℝ :=
  if S = ∅ then 1 / 2
  else if S = {0} then 1 / 4
  else if S = {0, 3} then -1 / 4
  else if S = {0, 1, 2} then -1 / 4
  else if S = {0, 1, 2, 3} then -1 / 4
  else 0

lemma ah87_fourier_eq (S : Finset (Fin 4)) : fourierCoeff predAH87 S = ah87Coeff S := by
  refine fourierCoeff_of_expansion predAH87 ah87Coeff (fun x => ?_) S
  let supp : Finset (Finset (Fin 4)) := {∅, {0}, {0, 3}, {0, 1, 2}, {0, 1, 2, 3}}
  have hsum_supp : (∑ T : Finset (Fin 4), ah87Coeff T * chi T x) =
      ∑ T ∈ supp, ah87Coeff T * chi T x := by
    symm
    refine Finset.sum_subset (Finset.subset_univ supp) fun T _ hT => ?_
    have h0 : ah87Coeff T = 0 := by
      unfold ah87Coeff
      simp only [supp, Finset.mem_insert, Finset.mem_singleton, not_or] at hT
      rcases hT with ⟨h1, h2, h3, h4, h5⟩
      simp [h1, h2, h3, h4, h5]
    rw [h0, zero_mul]
  rw [hsum_supp]
  have hexpand : (∑ T ∈ supp, ah87Coeff T * chi T x) =
      (1 / 2 : ℝ) +
      (1 / 4) * signVal (x 0) -
      (1 / 4) * signVal (x 0) * signVal (x 3) -
      (1 / 4) * signVal (x 0) * signVal (x 1) * signVal (x 2) -
      (1 / 4) * signVal (x 0) * signVal (x 1) * signVal (x 2) * signVal (x 3) := by
    dsimp only [supp]
    rw [Finset.sum_insert (by decide), Finset.sum_insert (by decide),
      Finset.sum_insert (by decide), Finset.sum_insert (by decide), Finset.sum_singleton]
    have hc : ah87Coeff ∅ = 1 / 2 ∧ ah87Coeff {0} = 1 / 4 ∧ ah87Coeff {0, 3} = -1 / 4 ∧
        ah87Coeff {0, 1, 2} = -1 / 4 ∧ ah87Coeff {0, 1, 2, 3} = -1 / 4 := by
      refine ⟨?_, ?_, ?_, ?_, ?_⟩
      · unfold ah87Coeff; exact ite_true_val rfl
      · unfold ah87Coeff; rw [ite_false_val (by decide)]; exact ite_true_val rfl
      · unfold ah87Coeff; rw [ite_false_val (by decide), ite_false_val (by decide)]; exact ite_true_val rfl
      · unfold ah87Coeff
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide)]
        exact ite_true_val rfl
      · unfold ah87Coeff
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide)]
        exact ite_true_val rfl
    rw [hc.1, hc.2.1, hc.2.2.1, hc.2.2.2.1, hc.2.2.2.2]
    simp only [chi, Finset.prod_empty,
      Finset.prod_insert (by decide : (0 : Fin 4) ∉ ({3} : Finset _)),
      Finset.prod_insert (by decide : (0 : Fin 4) ∉ ({1, 2} : Finset _)),
      Finset.prod_insert (by decide : (1 : Fin 4) ∉ ({2} : Finset _)),
      Finset.prod_insert (by decide : (0 : Fin 4) ∉ ({1, 2, 3} : Finset _)),
      Finset.prod_insert (by decide : (1 : Fin 4) ∉ ({2, 3} : Finset _)),
      Finset.prod_insert (by decide : (2 : Fin 4) ∉ ({3} : Finset _)),
      Finset.prod_singleton]
    ring
  rw [hexpand]
  cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;> cases h3 : x 3 <;>
    simp only [predAH87, h0, h1, h2, h3, signVal_true, signVal_false] <;> norm_num

/-- Austrin–Håstad's original distribution `ν_AH` on `P_{8.7}` (`journal3.tex` L1537). -/
def nuAH87 : (Fin 4 → Bool) → ℝ := fun x =>
  if x 3 && !(xor (xor (x 0) (x 1)) (x 2)) then 1 / 4 else 0

def zetaAH87 : MomentMatrix 4 := momentMatrixOf nuAH87

lemma nuAH87_isDist : IsDistOn predAH87 nuAH87 := by
  refine ⟨fun x => by unfold nuAH87; split_ifs <;> norm_num, ?_, ?_⟩
  · rw [sum_fin4_bool]
    simp only [Fintype.sum_bool, nuAH87, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two]
    norm_num
  · intro x hx
    cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;> cases h3 : x 3 <;>
      simp [nuAH87, predAH87, h0, h1, h2, h3] at hx ⊢

/-- **Proposition 2 (`PROOF.md` §3.1):** Austrin–Håstad Example 8.7 has `0 ∉ C(P_{8.7})`, yet its
original `1`-point Dirac measure `δ_{ζ_AH}` vanishes identically in **both** `F_part` and `F_sym`. -/
theorem proposition2_ah_example_8_7 :
    idMomentMatrix 4 ∉ momentPolytope predAH87 ∧
    zetaAH87 ∈ momentPolytope predAH87 ∧
    IsVanishingPart predAH87 (Measure.dirac zetaAH87) ∧
    IsVanishingSym predAH87 (Measure.dirac zetaAH87) := by
  -- 1. `0 ∉ C(P_{8.7})` via hyperplane `x₁ + x₄ - x₁ x₄ = +1`
  have hnot0 : idMomentMatrix 4 ∉ momentPolytope predAH87 := by
    rintro ⟨ν, hν, heq⟩
    have hpt : ∀ x : Fin 4 → Bool, predAH87 x = true →
        signVal (x 0) + signVal (x 3) - signVal (x 0) * signVal (x 3) = 1 := by
      intro x hx
      cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;> cases h3 : x 3 <;>
        simp [predAH87, h0, h1, h2, h3] at hx ⊢
    have hlin : momentMatrixOf ν 0 1 + momentMatrixOf ν 0 4 - momentMatrixOf ν 1 4 = 1 := by
      unfold momentMatrixOf
      rw [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
      have h1 : ∀ x : Fin 4 → Bool,
          ν x * extSign x 0 * extSign x 1 + ν x * extSign x 0 * extSign x 4 -
            ν x * extSign x 1 * extSign x 4 = ν x := by
        intro x
        by_cases h0 : ν x = 0
        · simp [h0]
        · have hx := hpt x (hν.2.2 x h0)
          change ν x * 1 * signVal (x 0) + ν x * 1 * signVal (x 3) -
            ν x * signVal (x 0) * signVal (x 3) = ν x
          calc _ = ν x * (signVal (x 0) + signVal (x 3) - signVal (x 0) * signVal (x 3)) := by ring
            _ = ν x := by rw [hx, mul_one]
      simp_rw [h1]
      exact hν.2.1
    have h01 : momentMatrixOf ν 0 1 = 0 := by rw [← heq]; simp [idMomentMatrix]
    have h04 : momentMatrixOf ν 0 4 = 0 := by rw [← heq]; simp [idMomentMatrix]
    have h14 : momentMatrixOf ν 1 4 = 0 := by rw [← heq]; simp [idMomentMatrix]
    linarith
  -- 2. Coordinate `0` is completely decoupled in `zetaAH87`
  have hdec0 : zetaAH87 0 1 = 0 ∧ zetaAH87 1 0 = 0 := by
    suffices h : zetaAH87 0 (Fin.succ 0) = 0 from ⟨h, (momentMatrixOf_symm nuAH87 _ _).trans h⟩
    unfold zetaAH87 momentMatrixOf
    rw [sum_fin4_bool]
    simp only [Fintype.sum_bool, nuAH87, extSign_zero, extSign_succ, signVal_true, signVal_false,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
    norm_num
  have hdec2 : ∀ j : Fin 4, j ≠ 0 → zetaAH87 1 j.succ = 0 ∧ zetaAH87 j.succ 1 = 0 := by
    intro j hj
    suffices h : zetaAH87 (Fin.succ 0) j.succ = 0 from ⟨h, (momentMatrixOf_symm nuAH87 _ _).trans h⟩
    unfold zetaAH87 momentMatrixOf
    rw [sum_fin4_bool]
    fin_cases j
    · exact (hj rfl).elim
    all_goals
      (simp only [Fintype.sum_bool, nuAH87, extSign_succ, signVal_true, signVal_false,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
       norm_num)
  -- Every nonempty subset `S` with `f̂(S) ≠ 0` contains coordinate `0`!
  have hterm0 : ∀ (t : ℕ) (S : Finset (Fin 4)) (π : Fin t ≃ ↥S)
      (A : Set (MomentMatrix t)) (hA : MeasurableSet A), S.Nonempty →
      (∑ b : Fin t → Bool, (∏ u : Fin t, signVal (b u)) * fourierCoeff predAH87 S *
        ((Measure.dirac zetaAH87).map (projMatrix S π b)).real A) = 0 := by
    intro t S π A hA hne
    by_cases h0 : (0 : Fin 4) ∈ S
    · have hpull : ∀ b, (∏ u : Fin t, signVal (b u)) * fourierCoeff predAH87 S *
          ((Measure.dirac zetaAH87).map (projMatrix S π b)).real A =
          fourierCoeff predAH87 S * ((∏ u : Fin t, signVal (b u)) *
            ((Measure.dirac zetaAH87).map (projMatrix S π b)).real A) := fun _ => by ring
      simp_rw [hpull, ← Finset.mul_sum]
      rw [dirac_decoupled_cancel hdec0 hdec2 S h0 π hA, mul_zero]
    · have hf0 : fourierCoeff predAH87 S = 0 := by
        rw [ah87_fourier_eq]
        unfold ah87Coeff
        have hne0 : S ≠ ∅ := Finset.nonempty_iff_ne_empty.mp hne
        have h1 : S ≠ {0} := fun h => h0 (by rw [h]; simp)
        have h2 : S ≠ {0, 3} := fun h => h0 (by rw [h]; simp)
        have h3 : S ≠ {0, 1, 2} := fun h => h0 (by rw [h]; simp)
        have h4 : S ≠ {0, 1, 2, 3} := fun h => h0 (by rw [h]; simp)
        simp [hne0, h1, h2, h3, h4]
      simp [hf0]
  have hmem : zetaAH87 ∈ momentPolytope predAH87 := ⟨nuAH87, nuAH87_isDist, rfl⟩
  have hsupp : Measure.dirac zetaAH87 (momentPolytope predAH87)ᶜ = 0 := dirac_compl_eq_zero hmem
  refine ⟨hnot0, hmem, ⟨inferInstance, hsupp, ?_⟩, ⟨inferInstance, hsupp, ?_⟩⟩
  · intro S hne A hA
    unfold vanishingPartAt
    by_cases h0 : (0 : Fin 4) ∈ S
    · rw [dirac_decoupled_cancel hdec0 hdec2 S h0 (S.orderIsoOfFin rfl).toEquiv hA, mul_zero]
    · have hf0 : fourierCoeff predAH87 S = 0 := by
        rw [ah87_fourier_eq]
        unfold ah87Coeff
        have hne0 : S ≠ ∅ := Finset.nonempty_iff_ne_empty.mp hne
        have h1 : S ≠ {0} := fun h => h0 (by rw [h]; simp)
        have h2 : S ≠ {0, 3} := fun h => h0 (by rw [h]; simp)
        have h3 : S ≠ {0, 1, 2} := fun h => h0 (by rw [h]; simp)
        have h4 : S ≠ {0, 1, 2, 3} := fun h => h0 (by rw [h]; simp)
        simp [hne0, h1, h2, h3, h4]
      simp [hf0]
  · intro t ht1 _ A hA
    unfold vanishingSymAt
    have hall : ∀ (S : { S : Finset (Fin 4) // S.card = t }) (π : Fin t ≃ ↥S.val),
        (∑ b : Fin t → Bool, (∏ u : Fin t, signVal (b u)) * fourierCoeff predAH87 S.val *
          ((Measure.dirac zetaAH87).map (projMatrix S.val π b)).real A) = 0 := fun S π =>
      hterm0 t S.val π A hA (Finset.card_pos.mp (by omega))
    simp only [hall, Finset.sum_const_zero, mul_zero]

/-- Austrin–Håstad `GLST+` predicate (`arXiv:1204.5662`, Examples 8.4/8.6, `journal3.tex` L1439):
`GLST+(x) = (x₁ = -1 ∧ x₂ ≠ x₃) ∨ (x₁ = +1 ∧ x₂ ≠ x₄) ∨ (x₁ = x₂ = x₃ = x₄ = +1)`. -/
def predGLSTPlus : Pred 4 := fun x =>
  (!x 0 && (x 1 != x 2)) ||
  (x 0 && (x 1 != x 3)) ||
  (x 0 && x 1 && x 2 && x 3)

/-- Explicit 6-point dyadic distribution `ν* ∈ D(GLST+)` (`PROOF.md` Proposition 3). -/
def nuGLSTStar : (Fin 4 → Bool) → ℝ := fun x =>
  if !x 0 && !x 1 && x 2 && !x 3 then 1 / 4
  else if !x 0 && x 1 && !x 2 && !x 3 then 1 / 8
  else if !x 0 && x 1 && !x 2 && x 3 then 1 / 8
  else if x 0 && !x 1 && !x 2 && x 3 then 1 / 4
  else if x 0 && x 1 && x 2 && !x 3 then 1 / 8
  else if x 0 && x 1 && x 2 && x 3 then 1 / 8
  else 0

def zetaGLSTStar : MomentMatrix 4 := momentMatrixOf nuGLSTStar

/-- Austrin–Håstad's original distribution `ν_AH` on `GLST+` (`journal3.tex` L1510):
uniform on the 4 assignments of `GLST` with `x₃ ≠ x₄` (`ζ_AH(3,4) = -1`, all other off-diagonals `0`). -/
def nuGLSTAH : (Fin 4 → Bool) → ℝ := fun x =>
  if !x 0 && !x 1 && x 2 && !x 3 then 1 / 4
  else if !x 0 && x 1 && !x 2 && x 3 then 1 / 4
  else if x 0 && !x 1 && !x 2 && x 3 then 1 / 4
  else if x 0 && x 1 && x 2 && !x 3 then 1 / 4
  else 0

def zetaGLSTAH : MomentMatrix 4 := momentMatrixOf nuGLSTAH

lemma nuGLSTStar_isDist : IsDistOn predGLSTPlus nuGLSTStar := by
  refine ⟨fun x => by unfold nuGLSTStar; split_ifs <;> norm_num, ?_, ?_⟩
  · rw [sum_fin4_bool]
    simp only [Fintype.sum_bool, nuGLSTStar, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two]
    norm_num
  · intro x hx
    cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;> cases h3 : x 3 <;>
      simp [nuGLSTStar, predGLSTPlus, h0, h1, h2, h3] at hx ⊢

lemma nuGLSTAH_isDist : IsDistOn predGLSTPlus nuGLSTAH := by
  refine ⟨fun x => by unfold nuGLSTAH; split_ifs <;> norm_num, ?_, ?_⟩
  · rw [sum_fin4_bool]
    simp only [Fintype.sum_bool, nuGLSTAH, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two]
    norm_num
  · intro x hx
    cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;> cases h3 : x 3 <;>
      simp [nuGLSTAH, predGLSTPlus, h0, h1, h2, h3] at hx ⊢

/-- Exact Fourier coefficients of `GLST+`: `GLST` plus `(1/16) ∏(1 + x_i)`. -/
def glstPlusCoeff (S : Finset (Fin 4)) : ℝ :=
  (1 / 16 : ℝ) +
    if S = ∅ then 1 / 2
    else if S = {1, 2} then -1 / 4
    else if S = {1, 3} then -1 / 4
    else if S = {0, 1, 2} then 1 / 4
    else if S = {0, 1, 3} then -1 / 4
    else 0

lemma glstPlus_fourier_eq (S : Finset (Fin 4)) :
    fourierCoeff predGLSTPlus S = glstPlusCoeff S := by
  refine fourierCoeff_of_expansion predGLSTPlus glstPlusCoeff (fun x => ?_) S
  -- Split `glstPlusCoeff T = (1/16) + glstCoeff T`
  have hones : (∑ T : Finset (Fin 4), (1 / 16 : ℝ) * chi T x) =
      if x 0 && x 1 && x 2 && x 3 then 1 else 0 := by
    rw [← Finset.mul_sum]
    have hprod : (∑ T : Finset (Fin 4), chi T x) =
        ∏ i : Fin 4, (signVal (x i) + 1) := by
      have h := Finset.prod_add (fun i : Fin 4 => signVal (x i)) (fun _ => (1 : ℝ)) Finset.univ
      simpa [chi] using h.symm
    rw [hprod, Fin.prod_univ_four]
    cases x 0 <;> cases x 1 <;> cases x 2 <;> cases x 3 <;> norm_num
  let glstC : Finset (Fin 4) → ℝ := fun T =>
    if T = ∅ then 1 / 2
    else if T = {1, 2} then -1 / 4
    else if T = {1, 3} then -1 / 4
    else if T = {0, 1, 2} then 1 / 4
    else if T = {0, 1, 3} then -1 / 4
    else 0
  have hsplit : (∑ T : Finset (Fin 4), glstPlusCoeff T * chi T x) =
      (∑ T : Finset (Fin 4), (1 / 16 : ℝ) * chi T x) +
      (∑ T : Finset (Fin 4), glstC T * chi T x) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun T _ => by unfold glstPlusCoeff; dsimp [glstC]; ring
  rw [hsplit, hones]
  let supp : Finset (Finset (Fin 4)) := {∅, {1, 2}, {1, 3}, {0, 1, 2}, {0, 1, 3}}
  have hsupp : (∑ T : Finset (Fin 4), glstC T * chi T x) = ∑ T ∈ supp, glstC T * chi T x := by
    symm
    refine Finset.sum_subset (Finset.subset_univ supp) fun T _ hT => ?_
    simp only [supp, Finset.mem_insert, Finset.mem_singleton, not_or] at hT
    rcases hT with ⟨h1, h2, h3, h4, h5⟩
    simp [glstC, h1, h2, h3, h4, h5]
  rw [hsupp]
  have hexp : (∑ T ∈ supp, glstC T * chi T x) =
      (1 / 2 : ℝ) -
      (1 / 4) * signVal (x 1) * signVal (x 2) -
      (1 / 4) * signVal (x 1) * signVal (x 3) +
      (1 / 4) * signVal (x 0) * signVal (x 1) * signVal (x 2) -
      (1 / 4) * signVal (x 0) * signVal (x 1) * signVal (x 3) := by
    dsimp only [supp]
    rw [Finset.sum_insert (by decide), Finset.sum_insert (by decide),
      Finset.sum_insert (by decide), Finset.sum_insert (by decide), Finset.sum_singleton]
    have hc : glstC ∅ = 1 / 2 ∧ glstC {1, 2} = -1 / 4 ∧ glstC {1, 3} = -1 / 4 ∧
        glstC {0, 1, 2} = 1 / 4 ∧ glstC {0, 1, 3} = -1 / 4 := by
      refine ⟨?_, ?_, ?_, ?_, ?_⟩
      · dsimp only [glstC]; exact ite_true_val rfl
      · dsimp only [glstC]; rw [ite_false_val (by decide)]; exact ite_true_val rfl
      · dsimp only [glstC]; rw [ite_false_val (by decide), ite_false_val (by decide)]; exact ite_true_val rfl
      · dsimp only [glstC]
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide)]
        exact ite_true_val rfl
      · dsimp only [glstC]
        rw [ite_false_val (by decide), ite_false_val (by decide), ite_false_val (by decide),
          ite_false_val (by decide)]
        exact ite_true_val rfl
    rw [hc.1, hc.2.1, hc.2.2.1, hc.2.2.2.1, hc.2.2.2.2]
    simp only [chi, Finset.prod_empty,
      Finset.prod_insert (by decide : (1 : Fin 4) ∉ ({2} : Finset _)),
      Finset.prod_insert (by decide : (1 : Fin 4) ∉ ({3} : Finset _)),
      Finset.prod_insert (by decide : (0 : Fin 4) ∉ ({1, 2} : Finset _)),
      Finset.prod_insert (by decide : (0 : Fin 4) ∉ ({1, 3} : Finset _)),
      Finset.prod_singleton]
    ring
  rw [hexp]
  cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;> cases h3 : x 3 <;>
    simp only [predGLSTPlus, h0, h1, h2, h3, signVal_true, signVal_false] <;> norm_num

/-- **Proposition 3 (`PROOF.md` §3.2):** `GLST+` has all `16` Fourier coefficients nonzero and
`0 ∉ C(GLST+)`; Austrin–Håstad's original `ζ_AH` fails KTW vanishing at `t = 2`, while the
explicit 6-point dyadic distribution `ν*` gives a `1`-point vanishing measure `δ_{ζ*}` in `F_sym`. -/
theorem proposition3_glst_plus :
    (∀ S : Finset (Fin 4), fourierCoeff predGLSTPlus S ≠ 0) ∧
    idMomentMatrix 4 ∉ momentPolytope predGLSTPlus ∧
    zetaGLSTAH ∈ momentPolytope predGLSTPlus ∧
    ¬ IsVanishingSym predGLSTPlus (Measure.dirac zetaGLSTAH) ∧
    zetaGLSTStar ∈ momentPolytope predGLSTPlus ∧
    IsVanishingSym predGLSTPlus (Measure.dirac zetaGLSTStar) := by
  -- 1. All 16 Fourier coefficients are nonzero
  have hall_nz : ∀ S : Finset (Fin 4), fourierCoeff predGLSTPlus S ≠ 0 := by
    intro S
    rw [glstPlus_fourier_eq]
    unfold glstPlusCoeff
    split_ifs <;> norm_num
  -- 2. `0 ∉ C(GLST+)` via exact hyperplane `(x₂x₃ + x₂x₄ + x₃x₄) - (2x₂ + x₃ + x₄ - x₁x₃ + x₁x₄) = -1`
  have hnot0 : idMomentMatrix 4 ∉ momentPolytope predGLSTPlus := by
    rintro ⟨ν, hν, heq⟩
    have hpt : ∀ x : Fin 4 → Bool, predGLSTPlus x = true →
        (signVal (x 1) * signVal (x 2) + signVal (x 1) * signVal (x 3) +
          signVal (x 2) * signVal (x 3)) -
        (2 * signVal (x 1) + signVal (x 2) + signVal (x 3) -
          signVal (x 0) * signVal (x 2) + signVal (x 0) * signVal (x 3)) = -1 := by
      intro x hx
      cases h0 : x 0 <;> cases h1 : x 1 <;> cases h2 : x 2 <;> cases h3 : x 3 <;>
        simp [predGLSTPlus, h0, h1, h2, h3] at hx ⊢ <;> norm_num
    have hlin : (momentMatrixOf ν 2 3 + momentMatrixOf ν 2 4 + momentMatrixOf ν 3 4) -
        (2 * momentMatrixOf ν 0 2 + momentMatrixOf ν 0 3 + momentMatrixOf ν 0 4 -
          momentMatrixOf ν 1 3 + momentMatrixOf ν 1 4) = -1 := by
      unfold momentMatrixOf
      have hcomb :
          (∑ x, ν x * extSign x 2 * extSign x 3) + (∑ x, ν x * extSign x 2 * extSign x 4) +
          (∑ x, ν x * extSign x 3 * extSign x 4) -
          (2 * (∑ x, ν x * extSign x 0 * extSign x 2) + (∑ x, ν x * extSign x 0 * extSign x 3) +
            (∑ x, ν x * extSign x 0 * extSign x 4) - (∑ x, ν x * extSign x 1 * extSign x 3) +
            (∑ x, ν x * extSign x 1 * extSign x 4)) =
          ∑ x : Fin 4 → Bool, ν x *
            ((signVal (x 1) * signVal (x 2) + signVal (x 1) * signVal (x 3) +
              signVal (x 2) * signVal (x 3)) -
             (2 * signVal (x 1) + signVal (x 2) + signVal (x 3) -
              signVal (x 0) * signVal (x 2) + signVal (x 0) * signVal (x 3))) := by
        simp only [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun x _ => ?_
        change (ν x * signVal (x 1) * signVal (x 2) + ν x * signVal (x 1) * signVal (x 3) +
            ν x * signVal (x 2) * signVal (x 3)) -
          (2 * (ν x * 1 * signVal (x 1)) + ν x * 1 * signVal (x 2) +
            ν x * 1 * signVal (x 3) - ν x * signVal (x 0) * signVal (x 2) +
            ν x * signVal (x 0) * signVal (x 3)) = _
        ring
      rw [hcomb]
      have h1 : ∀ x : Fin 4 → Bool,
          ν x * ((signVal (x 1) * signVal (x 2) + signVal (x 1) * signVal (x 3) +
            signVal (x 2) * signVal (x 3)) -
           (2 * signVal (x 1) + signVal (x 2) + signVal (x 3) -
            signVal (x 0) * signVal (x 2) + signVal (x 0) * signVal (x 3))) = -ν x := by
        intro x
        by_cases h0 : ν x = 0
        · simp [h0]
        · rw [hpt x (hν.2.2 x h0)]; ring
      simp_rw [h1, Finset.sum_neg_distrib, hν.2.1]
    have hzero : ∀ a b : Fin 5, a ≠ b → momentMatrixOf ν a b = 0 := fun a b hab => by
      rw [← heq]; simp [idMomentMatrix, hab]
    rw [hzero 2 3 (by decide), hzero 2 4 (by decide), hzero 3 4 (by decide),
      hzero 0 2 (by decide), hzero 0 3 (by decide), hzero 0 4 (by decide),
      hzero 1 3 (by decide), hzero 1 4 (by decide)] at hlin
    linarith
  -- 3. Entries of `zetaGLSTAH` and `zetaGLSTStar`
  have hAH_mem : zetaGLSTAH ∈ momentPolytope predGLSTPlus := ⟨nuGLSTAH, nuGLSTAH_isDist, rfl⟩
  have hStar_mem : zetaGLSTStar ∈ momentPolytope predGLSTPlus := ⟨nuGLSTStar, nuGLSTStar_isDist, rfl⟩
  have hAH_entries :
      zetaGLSTAH (Fin.succ 0) (Fin.succ 1) = 0 ∧ zetaGLSTAH (Fin.succ 0) (Fin.succ 2) = 0 ∧
      zetaGLSTAH (Fin.succ 0) (Fin.succ 3) = 0 ∧ zetaGLSTAH (Fin.succ 1) (Fin.succ 2) = 0 ∧
      zetaGLSTAH (Fin.succ 1) (Fin.succ 3) = 0 ∧ zetaGLSTAH (Fin.succ 2) (Fin.succ 3) = -1 := by
    have hcalc : ∀ i j : Fin 4, zetaGLSTAH i.succ j.succ =
        ∑ b0 : Bool, ∑ b1 : Bool, ∑ b2 : Bool, ∑ b3 : Bool,
          nuGLSTAH ![b0, b1, b2, b3] * signVal (![b0, b1, b2, b3] i) *
            signVal (![b0, b1, b2, b3] j) := by
      intro i j
      unfold zetaGLSTAH momentMatrixOf
      rw [sum_fin4_bool]
      simp only [extSign_succ]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [hcalc]; simp [nuGLSTAH]
    · rw [hcalc]; simp [nuGLSTAH]
    · rw [hcalc]; simp [nuGLSTAH]
    · rw [hcalc]; simp [nuGLSTAH]
    · rw [hcalc]; simp [nuGLSTAH]
    · rw [hcalc]; simp [nuGLSTAH]; norm_num
  have hStar_bias : ∀ i : Fin 4, zetaGLSTStar 0 i.succ = 0 ∧ zetaGLSTStar i.succ 0 = 0 := by
    intro i
    suffices h : zetaGLSTStar 0 i.succ = 0 from ⟨h, (momentMatrixOf_symm nuGLSTStar _ _).trans h⟩
    unfold zetaGLSTStar momentMatrixOf; rw [sum_fin4_bool]
    simp only [extSign_zero, extSign_succ]
    fin_cases i
    · simp [nuGLSTStar]; norm_num
    · simp [nuGLSTStar]; norm_num
    · simp [nuGLSTStar]; norm_num
    · simp [nuGLSTStar]
  have hStar_entries :
      zetaGLSTStar (Fin.succ 0) (Fin.succ 1) = 0 ∧ zetaGLSTStar (Fin.succ 0) (Fin.succ 2) = 0 ∧
      zetaGLSTStar (Fin.succ 0) (Fin.succ 3) = 1 / 2 ∧ zetaGLSTStar (Fin.succ 1) (Fin.succ 2) = 0 ∧
      zetaGLSTStar (Fin.succ 1) (Fin.succ 3) = 0 ∧ zetaGLSTStar (Fin.succ 2) (Fin.succ 3) = -1 / 2 := by
    have hcalc : ∀ i j : Fin 4, zetaGLSTStar i.succ j.succ =
        ∑ b0 : Bool, ∑ b1 : Bool, ∑ b2 : Bool, ∑ b3 : Bool,
          nuGLSTStar ![b0, b1, b2, b3] * signVal (![b0, b1, b2, b3] i) *
            signVal (![b0, b1, b2, b3] j) := by
      intro i j
      unfold zetaGLSTStar momentMatrixOf
      rw [sum_fin4_bool]
      simp only [extSign_succ]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [hcalc]; simp [nuGLSTStar]; norm_num
    · rw [hcalc]; simp [nuGLSTStar]; norm_num
    · rw [hcalc]; simp [nuGLSTStar]; norm_num
    · rw [hcalc]; simp [nuGLSTStar]; norm_num
    · rw [hcalc]; simp [nuGLSTStar]
    · rw [hcalc]; simp [nuGLSTStar]; norm_num
  -- Helper for evaluating level-2 sum over all 6 pairs of `Fin 4`
  have hsum6_pairs : ∀ (g : { S : Finset (Fin 4) // S.card = 2 } → ℝ),
      (∑ S : { S : Finset (Fin 4) // S.card = 2 }, g S) =
        g ⟨{0, 1}, by decide⟩ + g ⟨{0, 2}, by decide⟩ + g ⟨{0, 3}, by decide⟩ +
        g ⟨{1, 2}, by decide⟩ + g ⟨{1, 3}, by decide⟩ + g ⟨{2, 3}, by decide⟩ := by
    intro g
    let L : Finset { S : Finset (Fin 4) // S.card = 2 } :=
      {⟨{0, 1}, by decide⟩, ⟨{0, 2}, by decide⟩, ⟨{0, 3}, by decide⟩,
       ⟨{1, 2}, by decide⟩, ⟨{1, 3}, by decide⟩, ⟨{2, 3}, by decide⟩}
    have huniv : (Finset.univ : Finset { S : Finset (Fin 4) // S.card = 2 }) = L := by
      ext ⟨S, hS⟩
      simp only [Finset.mem_univ, true_iff, L, Finset.mem_insert, Finset.mem_singleton,
        Subtype.mk.injEq]
      revert S hS
      decide
    rw [huniv]
    dsimp only [L]
    rw [Finset.sum_insert (by simp only [Finset.mem_insert, Finset.mem_singleton, Subtype.mk.injEq]; decide),
      Finset.sum_insert (by simp only [Finset.mem_insert, Finset.mem_singleton, Subtype.mk.injEq]; decide),
      Finset.sum_insert (by simp only [Finset.mem_insert, Finset.mem_singleton, Subtype.mk.injEq]; decide),
      Finset.sum_insert (by simp only [Finset.mem_insert, Finset.mem_singleton, Subtype.mk.injEq]; decide),
      Finset.sum_insert (by simp only [Finset.mem_singleton, Subtype.mk.injEq]; decide),
      Finset.sum_singleton]
    ring
  -- 4. `zetaGLSTAH` fails at `t = 2` on `slice12 1`!
  have hAH_fails : ¬ IsVanishingSym predGLSTPlus (Measure.dirac zetaGLSTAH) := by
    rintro ⟨_, _, hvan⟩
    have h0 := hvan 2 (by omega) (by omega) (slice12 1) (measurableSet_slice12 1)
    unfold vanishingSymAt at h0
    rw [hsum6_pairs] at h0
    have heval : ∀ (i j : Fin 4) (hij : i ≠ j),
        (∑ π : Fin 2 ≃ ↥({i, j} : Finset (Fin 4)), ∑ b : Fin 2 → Bool,
          (∏ u : Fin 2, signVal (b u)) * fourierCoeff predGLSTPlus {i, j} *
            ((Measure.dirac zetaGLSTAH).map (projMatrix {i, j} π b)).real (slice12 1)) =
        4 * fourierCoeff predGLSTPlus {i, j} *
          ((if zetaGLSTAH i.succ j.succ = 1 then (1 : ℝ) else 0) -
           (if zetaGLSTAH i.succ j.succ = -1 then (1 : ℝ) else 0)) := by
      intro i j hij
      have hpull : ∀ π : Fin 2 ≃ ↥({i, j} : Finset (Fin 4)),
          (∑ b : Fin 2 → Bool, (∏ u : Fin 2, signVal (b u)) * fourierCoeff predGLSTPlus {i, j} *
            ((Measure.dirac zetaGLSTAH).map (projMatrix {i, j} π b)).real (slice12 1)) =
          fourierCoeff predGLSTPlus {i, j} * (2 * ((if zetaGLSTAH i.succ j.succ = 1 then (1 : ℝ) else 0) -
            (if zetaGLSTAH i.succ j.succ = -1 then (1 : ℝ) else 0))) := by
        intro π
        have hcomm : ∀ b : Fin 2 → Bool,
            (∏ u : Fin 2, signVal (b u)) * fourierCoeff predGLSTPlus {i, j} *
              ((Measure.dirac zetaGLSTAH).map (projMatrix {i, j} π b)).real (slice12 1) =
            fourierCoeff predGLSTPlus {i, j} * ((∏ u : Fin 2, signVal (b u)) *
              ((Measure.dirac zetaGLSTAH).map (projMatrix {i, j} π b)).real (slice12 1)) := fun _ => by ring
        simp_rw [hcomm, ← Finset.mul_sum, level2_dirac_slice12 hAH_mem hij π 1]
      simp_rw [hpull]
      rw [Finset.sum_const, Finset.card_univ, card_equiv_pair hij]; ring
    rw [heval 0 1 (by decide), heval 0 2 (by decide),
      heval 0 3 (by decide), heval 1 2 (by decide),
      heval 1 3 (by decide), heval 2 3 (by decide),
      hAH_entries.1, hAH_entries.2.1, hAH_entries.2.2.1, hAH_entries.2.2.2.1,
      hAH_entries.2.2.2.2.1, hAH_entries.2.2.2.2.2,
      glstPlus_fourier_eq {2, 3}] at h0
    unfold glstPlusCoeff at h0
    simp only [show ({2, 3} : Finset (Fin 4)) ≠ ∅ by decide,
      show ({2, 3} : Finset (Fin 4)) ≠ {1, 2} by decide,
      show ({2, 3} : Finset (Fin 4)) ≠ {1, 3} by decide,
      show ({2, 3} : Finset (Fin 4)) ≠ {0, 1, 2} by decide,
      show ({2, 3} : Finset (Fin 4)) ≠ {0, 1, 3} by decide, ↓reduceIte] at h0
    have hch : Nat.choose 4 2 * Nat.factorial 2 * 2 ^ 2 = 48 := by decide
    rw [hch] at h0
    norm_num at h0
  -- 5. `delta_{zetaGLSTStar}` vanishes identically for all `t ∈ {1, 2, 3, 4}`!
  have hStar_van : IsVanishingSym predGLSTPlus (Measure.dirac zetaGLSTStar) := by
    have hsupp : Measure.dirac zetaGLSTStar (momentPolytope predGLSTPlus)ᶜ = 0 :=
      dirac_compl_eq_zero hStar_mem
    refine ⟨inferInstance, hsupp, fun t ht1 ht4 A hA => ?_⟩
    interval_cases t
    · -- `t = 1` (odd, zero biases)
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 4) // S.card = 1 }) (π : Fin 1 ≃ ↥S.val),
          (∑ b : Fin 1 → Bool, (∏ u : Fin 1, signVal (b u)) * fourierCoeff predGLSTPlus S.val *
            ((Measure.dirac zetaGLSTStar).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        have hpull : ∀ b, (∏ u : Fin 1, signVal (b u)) * fourierCoeff predGLSTPlus S.val *
            ((Measure.dirac zetaGLSTStar).map (projMatrix S.val π b)).real A =
            fourierCoeff predGLSTPlus S.val * ((∏ u : Fin 1, signVal (b u)) *
              ((Measure.dirac zetaGLSTStar).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_odd_level_cancel (by decide : Odd 1) hStar_bias S.val π hA, mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    · -- `t = 2`: `{0, 3}` (`+1/2`, `f̂ = 1/16`) cancels `{2, 3}` (`-1/2`, `f̂ = 1/16`)!
      unfold vanishingSymAt
      rw [hsum6_pairs]
      have heval : ∀ (i j : Fin 4) (hij : i ≠ j),
          (∑ π : Fin 2 ≃ ↥({i, j} : Finset (Fin 4)), ∑ b : Fin 2 → Bool,
            (∏ u : Fin 2, signVal (b u)) * fourierCoeff predGLSTPlus {i, j} *
              ((Measure.dirac zetaGLSTStar).map (projMatrix {i, j} π b)).real A) =
          4 * fourierCoeff predGLSTPlus {i, j} *
            ((if mat2 (zetaGLSTStar i.succ j.succ) ∈ A then (1 : ℝ) else 0) -
             (if mat2 (-zetaGLSTStar i.succ j.succ) ∈ A then (1 : ℝ) else 0)) := by
        intro i j hij
        have hpull : ∀ π : Fin 2 ≃ ↥({i, j} : Finset (Fin 4)),
            (∑ b : Fin 2 → Bool, (∏ u : Fin 2, signVal (b u)) * fourierCoeff predGLSTPlus {i, j} *
              ((Measure.dirac zetaGLSTStar).map (projMatrix {i, j} π b)).real A) =
            fourierCoeff predGLSTPlus {i, j} * (2 * ((if mat2 (zetaGLSTStar i.succ j.succ) ∈ A then (1 : ℝ) else 0) -
              (if mat2 (-zetaGLSTStar i.succ j.succ) ∈ A then (1 : ℝ) else 0))) := by
          intro π
          have hcomm : ∀ b : Fin 2 → Bool,
              (∏ u : Fin 2, signVal (b u)) * fourierCoeff predGLSTPlus {i, j} *
                ((Measure.dirac zetaGLSTStar).map (projMatrix {i, j} π b)).real A =
              fourierCoeff predGLSTPlus {i, j} * ((∏ u : Fin 2, signVal (b u)) *
                ((Measure.dirac zetaGLSTStar).map (projMatrix {i, j} π b)).real A) := fun _ => by ring
          simp_rw [hcomm, ← Finset.mul_sum, level2_dirac_sum hStar_mem hStar_bias hij π hA]
        simp_rw [hpull]
        rw [Finset.sum_const, Finset.card_univ, card_equiv_pair hij]; ring
      rw [heval 0 1 (by decide), heval 0 2 (by decide),
        heval 0 3 (by decide), heval 1 2 (by decide),
        heval 1 3 (by decide), heval 2 3 (by decide),
        hStar_entries.1, hStar_entries.2.1, hStar_entries.2.2.1, hStar_entries.2.2.2.1,
        hStar_entries.2.2.2.2.1, hStar_entries.2.2.2.2.2,
        glstPlus_fourier_eq {0, 3}, glstPlus_fourier_eq {2, 3}]
      have hneg0 : (-0 : ℝ) = 0 := neg_zero
      have hneg_half : (-(-1 / 2 : ℝ)) = 1 / 2 := by norm_num
      have hneg_half2 : (-(1 / 2 : ℝ)) = -1 / 2 := by norm_num
      rw [hneg0, hneg_half, hneg_half2]
      unfold glstPlusCoeff
      simp only [show ({0, 3} : Finset (Fin 4)) ≠ ∅ by decide,
        show ({0, 3} : Finset (Fin 4)) ≠ {1, 2} by decide,
        show ({0, 3} : Finset (Fin 4)) ≠ {1, 3} by decide,
        show ({0, 3} : Finset (Fin 4)) ≠ {0, 1, 2} by decide,
        show ({0, 3} : Finset (Fin 4)) ≠ {0, 1, 3} by decide,
        show ({2, 3} : Finset (Fin 4)) ≠ ∅ by decide,
        show ({2, 3} : Finset (Fin 4)) ≠ {1, 2} by decide,
        show ({2, 3} : Finset (Fin 4)) ≠ {1, 3} by decide,
        show ({2, 3} : Finset (Fin 4)) ≠ {0, 1, 2} by decide,
        show ({2, 3} : Finset (Fin 4)) ≠ {0, 1, 3} by decide, ↓reduceIte]
      ring
    · -- `t = 3` (odd, zero biases)
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 4) // S.card = 3 }) (π : Fin 3 ≃ ↥S.val),
          (∑ b : Fin 3 → Bool, (∏ u : Fin 3, signVal (b u)) * fourierCoeff predGLSTPlus S.val *
            ((Measure.dirac zetaGLSTStar).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        have hpull : ∀ b, (∏ u : Fin 3, signVal (b u)) * fourierCoeff predGLSTPlus S.val *
            ((Measure.dirac zetaGLSTStar).map (projMatrix S.val π b)).real A =
            fourierCoeff predGLSTPlus S.val * ((∏ u : Fin 3, signVal (b u)) *
              ((Measure.dirac zetaGLSTStar).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_odd_level_cancel (by decide : Odd 3) hStar_bias S.val π hA, mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
    · -- `t = 4`: coordinate `1` (index `2`) is completely decoupled in `zetaGLSTStar`!
      have hdec1_2 : ∀ j : Fin 4, j ≠ 1 → zetaGLSTStar 2 j.succ = 0 ∧ zetaGLSTStar j.succ 2 = 0 := by
        intro j hj
        suffices h : zetaGLSTStar (Fin.succ 1) j.succ = 0 from
          ⟨h, (momentMatrixOf_symm nuGLSTStar _ _).trans h⟩
        fin_cases j
        · exact (momentMatrixOf_symm nuGLSTStar _ _).trans hStar_entries.1
        · exact (hj rfl).elim
        · exact hStar_entries.2.2.2.1
        · exact hStar_entries.2.2.2.2.1
      unfold vanishingSymAt
      have h0 : ∀ (S : { S : Finset (Fin 4) // S.card = 4 }) (π : Fin 4 ≃ ↥S.val),
          (∑ b : Fin 4 → Bool, (∏ u : Fin 4, signVal (b u)) * fourierCoeff predGLSTPlus S.val *
            ((Measure.dirac zetaGLSTStar).map (projMatrix S.val π b)).real A) = 0 := by
        intro S π
        have h1mem : (1 : Fin 4) ∈ S.val := by
          have huniv : S.val = Finset.univ := Finset.eq_univ_of_card S.val (by simpa using S.property)
          rw [huniv]; exact Finset.mem_univ 1
        have hpull : ∀ b, (∏ u : Fin 4, signVal (b u)) * fourierCoeff predGLSTPlus S.val *
            ((Measure.dirac zetaGLSTStar).map (projMatrix S.val π b)).real A =
            fourierCoeff predGLSTPlus S.val * ((∏ u : Fin 4, signVal (b u)) *
              ((Measure.dirac zetaGLSTStar).map (projMatrix S.val π b)).real A) := fun _ => by ring
        simp_rw [hpull, ← Finset.mul_sum]
        rw [dirac_decoupled_cancel (hStar_bias 1) hdec1_2 S.val h1mem π hA, mul_zero]
      simp only [h0, Finset.sum_const_zero, mul_zero]
  exact ⟨hall_nz, hnot0, hAH_mem, hAH_fails, hStar_mem, hStar_van⟩

end

#print axioms f6_fourier_eq
#print axioms f6_card_accept
#print axioms f6_hyperplane
#print axioms f6_two_point_vanishing
#print axioms f6_no_one_point_vanishing
#print axioms theorem1_refutes_one_point_sufficiency
#print axioms corollary1_all_arities_ge_6
#print axioms proposition1_f6_not_in_FPart
#print axioms proposition2_ah_example_8_7
#print axioms proposition3_glst_plus

end OpenMath.Khot2013ApproxResistSupport
