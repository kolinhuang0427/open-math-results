import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max
import Mathlib.Tactic

/-!
# Aaronson (`arXiv:cs/0406061` / `ECCC TR04-061` / STOC 2005) — Exact `(n + 1)`-Bit Lower Bound for `(ε, 0)`-Agreement

This file formalizes the complete proof from
`targets/aaronson-cs0406061-eps0-agreement/PROOF.md`, resolving Scott Aaronson's §3 conjecture
and §5 Open Problem 2 from:

> Scott Aaronson, *"The Complexity of Agreement"*,
> `arXiv:cs/0406061v1` (30 Jun 2004) / `ECCC TR04-061` / *STOC 2005*, pp. 634–643,
> `doi:10.1145/1060590.1060686`.

## Main Results Formalized

For every `ε ∈ (0, 1/2)` and every `n ≥ 1` (`N = 2^n`), with integer base
`W = ⌊(2 - 2ε)/(1 - 2ε)⌋ + 1 ≥ 3`, strictly positive product prior `D(x, y) ∝ W^(x + y)` on
`Ω = Fin N × Fin N`, and Boolean target `f(x, y) = 1[x > y]` (`GT_n`):

1. **Lemma 1 (`agreeing_rect_monochromatic`):** Every nonempty `(ε, 0)`-agreeing combinatorial
   rectangle `R = A × B ⊆ Ω` is monochromatic for `GT_n`.
2. **Kraft's Inequality (`kraft_inequality`):** For any finite prefix-free `T ⊆ {0, 1}^*`,
   `∑_{m ∈ T} 2^{-|m|} ≤ 1`.
3. **Theorem 1 (`aaronson_eps0_agreement_lower_bound`):** Every deterministic protocol with
   prefix-free transcript set `T` achieving `(ε, 0)`-agreement on `(Ω, D, GT_n)` satisfies:
   - `2^(n + 1) - 1 ≤ T.card`,
   - `∃ ω ∈ Ω, n + 1 ≤ (tr ω).length`,
   - if every transcript has length `≤ n`, then `∃ ω* ∈ Ω` with `|E_A(ω*) - E_B(ω*)| > ε`
     (hence under point-mass `D' = δ_{ω*}`, `(ε, δ)`-agreement fails for every `δ < 1`),
   - the average transcript length over one representative per leaf is strictly greater than `n`
     (`(n : ℝ) < (∑ m ∈ T, (m.length : ℝ)) / (T.card : ℝ)`).
4. **Exact Tightness (`aaronson_eps0_agreement_upper_bound`):** Explicit `(n + 1)`-bit prefix-free
   protocol achieving exact `(0, 0)`-agreement (`|E_A - E_B| = 0`) on every state `ω ∈ Ω`.
-/

namespace OpenMath.Aaronson2005Eps0Agreement

noncomputable section

/-! ### 1. Prior Distribution, Conditional Expectations, and Protocol Model -/

/-- Integer weight base `W(ε) := ⌊(2 - 2ε) / (1 - 2ε)⌋₊ + 1`. -/
def weightBase (ε : ℝ) : ℕ :=
  Nat.floor ((2 - 2 * ε) / (1 - 2 * ε)) + 1

lemma weightBase_ge_three {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1 / 2) :
    3 ≤ weightBase ε := by
  unfold weightBase
  have hden : 0 < 1 - 2 * ε := by linarith
  have hgt2 : (2 : ℝ) < (2 - 2 * ε) / (1 - 2 * ε) := by
    rw [lt_div_iff₀ hden]; linarith
  have hfl : 2 ≤ Nat.floor ((2 - 2 * ε) / (1 - 2 * ε)) :=
    Nat.le_floor (by exact_mod_cast le_of_lt hgt2)
  omega

/-- Key inequality (1): `(W - 2) / (W - 1) > 2ε` for `W = weightBase ε` and `ε ∈ (0, 1/2)`. -/
lemma weightBase_ratio_gt {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1 / 2) :
    2 * ε < ((weightBase ε : ℝ) - 2) / ((weightBase ε : ℝ) - 1) := by
  have hW3 : 3 ≤ weightBase ε := weightBase_ge_three hε0 hε1
  have hden : 0 < 1 - 2 * ε := by linarith
  have hWden : (0 : ℝ) < (weightBase ε : ℝ) - 1 := by
    have : (3 : ℝ) ≤ (weightBase ε : ℝ) := by exact_mod_cast hW3
    linarith
  have hlt : (2 - 2 * ε) / (1 - 2 * ε) < (weightBase ε : ℝ) := by
    unfold weightBase
    push_cast
    exact Nat.lt_floor_add_one _
  have hmul : 2 - 2 * ε < (weightBase ε : ℝ) * (1 - 2 * ε) := (div_lt_iff₀ hden).mp hlt
  rw [lt_div_iff₀ hWden]
  linarith

/-- Unnormalized product prior weight `w(x, y) = W^(x + y)`. -/
def unnormWeight (W : ℕ) {N : ℕ} (x y : Fin N) : ℝ :=
  (W : ℝ) ^ (x.val + y.val)

/-- Partition function `Z = ∑_{(x, y)} W^(x + y)`. -/
def partitionFn (W N : ℕ) : ℝ :=
  ∑ x : Fin N, ∑ y : Fin N, unnormWeight W x y

/-- Normalized strictly positive product prior `D(x, y) = W^(x + y) / Z`. -/
def priorD (W N : ℕ) (x y : Fin N) : ℝ :=
  unnormWeight W x y / partitionFn W N

lemma unnormWeight_pos {W N : ℕ} (hW : 1 ≤ W) (x y : Fin N) : 0 < unnormWeight W x y := by
  unfold unnormWeight
  have hWpos : (0 : ℝ) < (W : ℝ) := by exact_mod_cast (by omega : 0 < W)
  exact pow_pos hWpos _

lemma partitionFn_pos {W N : ℕ} (hW : 1 ≤ W) (hN : 0 < N) : 0 < partitionFn W N := by
  unfold partitionFn
  have : Nonempty (Fin N) := ⟨⟨0, hN⟩⟩
  exact Finset.sum_pos (fun x _ => Finset.sum_pos (fun y _ => unnormWeight_pos hW x y)
    Finset.univ_nonempty) Finset.univ_nonempty

lemma priorD_pos {W N : ℕ} (hW : 1 ≤ W) (hN : 0 < N) (x y : Fin N) : 0 < priorD W N x y :=
  div_pos (unnormWeight_pos hW x y) (partitionFn_pos hW hN)

lemma priorD_sum_one {W N : ℕ} (hW : 1 ≤ W) (hN : 0 < N) :
    ∑ x : Fin N, ∑ y : Fin N, priorD W N x y = 1 := by
  unfold priorD
  have hZ : partitionFn W N ≠ 0 := ne_of_gt (partitionFn_pos hW hN)
  simp_rw [← Finset.sum_div]
  exact div_self hZ

/-- Target Boolean function `GT_n(x, y) = 1[x > y] ∈ {0, 1}`. -/
def gtFun {N : ℕ} (x y : Fin N) : ℝ :=
  if y.val < x.val then 1 else 0

/-- Alice's posterior expectation `E_A(x, B) = E_{(x, y') ~ D | {x} × B}[f(x, y')]`. -/
def postA {N : ℕ} (D : Fin N → Fin N → ℝ) (f : Fin N → Fin N → ℝ)
    (x : Fin N) (B : Finset (Fin N)) : ℝ :=
  (∑ y' ∈ B, D x y' * f x y') / (∑ y' ∈ B, D x y')

/-- Bob's posterior expectation `E_B(y, A) = E_{(x', y) ~ D | A × {y}}[f(x', y)]`. -/
def postB {N : ℕ} (D : Fin N → Fin N → ℝ) (f : Fin N → Fin N → ℝ)
    (y : Fin N) (A : Finset (Fin N)) : ℝ :=
  (∑ x' ∈ A, D x' y * f x' y) / (∑ x' ∈ A, D x' y)

/-- Simplification of `postA` under the product prior `priorD W N`. -/
lemma postA_priorD {W N : ℕ} (hW : 1 ≤ W) (hN : 0 < N) (x : Fin N) (B : Finset (Fin N)) :
    postA (priorD W N) gtFun x B =
      (∑ y' ∈ B.filter (fun y' => y'.val < x.val), (W : ℝ) ^ y'.val) /
      (∑ y' ∈ B, (W : ℝ) ^ y'.val) := by
  unfold postA priorD unnormWeight gtFun
  have hZ : partitionFn W N ≠ 0 := ne_of_gt (partitionFn_pos hW hN)
  have hWx : (W : ℝ) ^ x.val ≠ 0 := pow_ne_zero _ (by exact_mod_cast (by omega : W ≠ 0))
  have hnum : ∑ y' ∈ B, (W : ℝ) ^ (x.val + y'.val) / partitionFn W N *
      (if y'.val < x.val then (1 : ℝ) else 0) =
      ((W : ℝ) ^ x.val / partitionFn W N) *
        ∑ y' ∈ B.filter (fun y' => y'.val < x.val), (W : ℝ) ^ y'.val := by
    rw [Finset.mul_sum, Finset.sum_filter]
    refine Finset.sum_congr rfl fun y' _ => ?_
    split_ifs <;> rw [pow_add] <;> ring
  have hden : ∑ y' ∈ B, (W : ℝ) ^ (x.val + y'.val) / partitionFn W N =
      ((W : ℝ) ^ x.val / partitionFn W N) * ∑ y' ∈ B, (W : ℝ) ^ y'.val := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun y' _ => ?_
    rw [pow_add]; ring
  rw [hnum, hden, mul_div_mul_left _ _ (div_ne_zero hWx hZ)]

/-- Simplification of `postB` under the product prior `priorD W N`. -/
lemma postB_priorD {W N : ℕ} (hW : 1 ≤ W) (hN : 0 < N) (y : Fin N) (A : Finset (Fin N)) :
    postB (priorD W N) gtFun y A =
      (∑ x' ∈ A.filter (fun x' => y.val < x'.val), (W : ℝ) ^ x'.val) /
      (∑ x' ∈ A, (W : ℝ) ^ x'.val) := by
  unfold postB priorD unnormWeight gtFun
  have hZ : partitionFn W N ≠ 0 := ne_of_gt (partitionFn_pos hW hN)
  have hWy : (W : ℝ) ^ y.val ≠ 0 := pow_ne_zero _ (by exact_mod_cast (by omega : W ≠ 0))
  have hnum : ∑ x' ∈ A, (W : ℝ) ^ (x'.val + y.val) / partitionFn W N *
      (if y.val < x'.val then (1 : ℝ) else 0) =
      ((W : ℝ) ^ y.val / partitionFn W N) *
        ∑ x' ∈ A.filter (fun x' => y.val < x'.val), (W : ℝ) ^ x'.val := by
    rw [Finset.mul_sum, Finset.sum_filter]
    refine Finset.sum_congr rfl fun x' _ => ?_
    split_ifs <;> rw [pow_add] <;> ring
  have hden : ∑ x' ∈ A, (W : ℝ) ^ (x'.val + y.val) / partitionFn W N =
      ((W : ℝ) ^ y.val / partitionFn W N) * ∑ x' ∈ A, (W : ℝ) ^ x'.val := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun x' _ => ?_
    rw [pow_add]; ring
  rw [hnum, hden, mul_div_mul_left _ _ (div_ne_zero hWy hZ)]

/-! ### 2. Lemma 1: Monochromaticity of `(ε, 0)`-Agreeing Rectangles -/

/-- Geometric sum bound (2): `∑_{k < t} W^k < W^t / (W - 1)` for `W ≥ 3`. -/
lemma geom_sum_lt_div {W : ℕ} (hW : 3 ≤ W) (t : ℕ) :
    ∑ k ∈ Finset.range t, (W : ℝ) ^ k < (W : ℝ) ^ t / ((W : ℝ) - 1) := by
  have hW1 : (0 : ℝ) < (W : ℝ) - 1 := by
    have : (3 : ℝ) ≤ (W : ℝ) := by exact_mod_cast hW
    linarith
  have hid : ((W : ℝ) - 1) * ∑ k ∈ Finset.range t, (W : ℝ) ^ k = (W : ℝ) ^ t - 1 := by
    induction t with
    | zero => simp
    | succ t ih =>
      rw [Finset.sum_range_succ, mul_add, ih, pow_succ]
      ring
  rw [lt_div_iff₀ hW1, mul_comm, hid]
  linarith

/-- **Lemma 1 (`PROOF.md`):** Every nonempty `(ε, 0)`-agreeing combinatorial rectangle `A × B`
for `GT_n` under `priorD (weightBase ε) N` is monochromatic (`gtFun` is constant on `A × B`). -/
theorem agreeing_rect_monochromatic {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1 / 2)
    {N : ℕ} (hN : 0 < N) (A B : Finset (Fin N)) (hA : A.Nonempty) (hB : B.Nonempty)
    (hagree : ∀ x ∈ A, ∀ y ∈ B,
      |postA (priorD (weightBase ε) N) gtFun x B - postB (priorD (weightBase ε) N) gtFun y A| ≤ ε) :
    (∀ x ∈ A, ∀ y ∈ B, gtFun x y = 1) ∨ (∀ x ∈ A, ∀ y ∈ B, gtFun x y = 0) := by
  set W := weightBase ε
  have hW3 : 3 ≤ W := weightBase_ge_three hε0 hε1
  have hW1 : 1 ≤ W := by omega
  have hWpos : (0 : ℝ) < (W : ℝ) := by exact_mod_cast (by omega : 0 < W)
  have hWsub1 : (0 : ℝ) < (W : ℝ) - 1 := by
    have : (3 : ℝ) ≤ (W : ℝ) := by exact_mod_cast hW3
    linarith
  have hratio : 2 * ε < ((W : ℝ) - 2) / ((W : ℝ) - 1) := weightBase_ratio_gt hε0 hε1
  let xStar : Fin N := A.max' hA
  let yStar : Fin N := B.max' hB
  have hxStar_mem : xStar ∈ A := Finset.max'_mem A hA
  have hyStar_mem : yStar ∈ B := Finset.max'_mem B hB
  have hxStar_max : ∀ x ∈ A, x.val ≤ xStar.val := fun x hx => Finset.le_max' A x hx
  have hyStar_max : ∀ y ∈ B, y.val ≤ yStar.val := fun y hy => Finset.le_max' B y hy
  by_cases hcmp : yStar.val < xStar.val
  · -- Case 1: `x^* > y^*` ⇒ `gtFun ≡ 1` on `A × B`
    left
    intro x hx y hy
    by_contra hne1
    have hxy_le : x.val ≤ y.val := by
      unfold gtFun at hne1; split_ifs at hne1 with hlt
      · exact absurd rfl hne1
      · omega
    -- `E_A(x^*) = 1`
    have hEAxStar : postA (priorD W N) gtFun xStar B = 1 := by
      rw [postA_priorD hW1 hN]
      have hfilt : B.filter (fun y' => y'.val < xStar.val) = B := by
        rw [Finset.filter_eq_self]
        intro y' hy'; have := hyStar_max y' hy'; omega
      rw [hfilt]
      have hden_pos : 0 < ∑ y' ∈ B, (W : ℝ) ^ y'.val :=
        Finset.sum_pos (fun y' _ => pow_pos hWpos _) hB
      exact div_self (ne_of_gt hden_pos)
    -- `E_A(x) < 1 / (W - 1)`
    have hEAx_lt : postA (priorD W N) gtFun x B < 1 / ((W : ℝ) - 1) := by
      rw [postA_priorD hW1 hN]
      have hnum_le : ∑ y' ∈ B.filter (fun y' => y'.val < x.val), (W : ℝ) ^ y'.val ≤
          ∑ k ∈ Finset.range yStar.val, (W : ℝ) ^ k := by
        have himg : (B.filter (fun y' => y'.val < x.val)).image Fin.val ⊆ Finset.range yStar.val := by
          intro k hk
          rw [Finset.mem_image] at hk; obtain ⟨y', hy', rfl⟩ := hk
          have hy'_lt : y'.val < x.val := (Finset.mem_filter.mp hy').2
          have hy_le := hyStar_max y hy
          simp only [Finset.mem_range]; omega
        calc ∑ y' ∈ B.filter (fun y' => y'.val < x.val), (W : ℝ) ^ y'.val
            = ∑ k ∈ (B.filter (fun y' => y'.val < x.val)).image Fin.val, (W : ℝ) ^ k := by
              rw [Finset.sum_image (fun a _ b _ h => Fin.ext h)]
          _ ≤ ∑ k ∈ Finset.range yStar.val, (W : ℝ) ^ k :=
              Finset.sum_le_sum_of_subset_of_nonneg himg (fun _ _ _ => by positivity)
      have hden_ge : (W : ℝ) ^ yStar.val ≤ ∑ y' ∈ B, (W : ℝ) ^ y'.val :=
        Finset.single_le_sum (fun y' _ => le_of_lt (pow_pos hWpos _)) hyStar_mem
      have hWy_pos : 0 < (W : ℝ) ^ yStar.val := pow_pos hWpos _
      have hden_pos : 0 < ∑ y' ∈ B, (W : ℝ) ^ y'.val := lt_of_lt_of_le hWy_pos hden_ge
      have hnum_lt : ∑ y' ∈ B.filter (fun y' => y'.val < x.val), (W : ℝ) ^ y'.val <
          (W : ℝ) ^ yStar.val / ((W : ℝ) - 1) :=
        lt_of_le_of_lt hnum_le (geom_sum_lt_div hW3 yStar.val)
      have h1 : (∑ y' ∈ B.filter (fun y' => y'.val < x.val), (W : ℝ) ^ y'.val) /
          (∑ y' ∈ B, (W : ℝ) ^ y'.val) ≤
          (∑ y' ∈ B.filter (fun y' => y'.val < x.val), (W : ℝ) ^ y'.val) / (W : ℝ) ^ yStar.val :=
        div_le_div_of_nonneg_left (Finset.sum_nonneg fun _ _ => by positivity) hWy_pos hden_ge
      have h2 : (∑ y' ∈ B.filter (fun y' => y'.val < x.val), (W : ℝ) ^ y'.val) / (W : ℝ) ^ yStar.val <
          ((W : ℝ) ^ yStar.val / ((W : ℝ) - 1)) / (W : ℝ) ^ yStar.val :=
        div_lt_div_of_pos_right hnum_lt hWy_pos
      have h3 : ((W : ℝ) ^ yStar.val / ((W : ℝ) - 1)) / (W : ℝ) ^ yStar.val = 1 / ((W : ℝ) - 1) := by
        field_simp [ne_of_gt hWy_pos, ne_of_gt hWsub1]
      linarith
    have ha1 := hagree xStar hxStar_mem yStar hyStar_mem
    have ha2 := hagree x hx yStar hyStar_mem
    rw [abs_le] at ha1 ha2
    have hdiff_gt : ((W : ℝ) - 2) / ((W : ℝ) - 1) <
        postA (priorD W N) gtFun xStar B - postA (priorD W N) gtFun x B := by
      have hid : 1 - 1 / ((W : ℝ) - 1) = ((W : ℝ) - 2) / ((W : ℝ) - 1) := by
        field_simp [ne_of_gt hWsub1]; ring
      linarith
    linarith
  · -- Case 2: `x^* ≤ y^*` ⇒ `gtFun ≡ 0` on `A × B`
    right
    intro x hx y hy
    by_contra hne0
    have hyx_lt : y.val < x.val := by
      unfold gtFun at hne0; split_ifs at hne0 with hlt
      · exact hlt
      · exact absurd rfl hne0
    -- `E_B(y^*) = 0`
    have hEByStar : postB (priorD W N) gtFun yStar A = 0 := by
      rw [postB_priorD hW1 hN]
      have hemp : A.filter (fun x' => yStar.val < x'.val) = ∅ := by
        rw [Finset.filter_eq_empty_iff]
        intro x' hx'; have := hxStar_max x' hx'; omega
      rw [hemp, Finset.sum_empty, zero_div]
    -- `1 - E_B(y) < 1 / (W - 1)`
    have hEBy_gt : ((W : ℝ) - 2) / ((W : ℝ) - 1) < postB (priorD W N) gtFun y A := by
      rw [postB_priorD hW1 hN]
      have hden_ge : (W : ℝ) ^ xStar.val ≤ ∑ x' ∈ A, (W : ℝ) ^ x'.val :=
        Finset.single_le_sum (fun x' _ => le_of_lt (pow_pos hWpos _)) hxStar_mem
      have hWx_pos : 0 < (W : ℝ) ^ xStar.val := pow_pos hWpos _
      have hden_pos : 0 < ∑ x' ∈ A, (W : ℝ) ^ x'.val := lt_of_lt_of_le hWx_pos hden_ge
      have hsplit : ∑ x' ∈ A, (W : ℝ) ^ x'.val =
          (∑ x' ∈ A.filter (fun x' => y.val < x'.val), (W : ℝ) ^ x'.val) +
          (∑ x' ∈ A.filter (fun x' => ¬ (y.val < x'.val)), (W : ℝ) ^ x'.val) :=
        (Finset.sum_filter_add_sum_filter_not A (fun x' => y.val < x'.val) _).symm
      have hcomp_le : ∑ x' ∈ A.filter (fun x' => ¬ (y.val < x'.val)), (W : ℝ) ^ x'.val ≤
          ∑ k ∈ Finset.range xStar.val, (W : ℝ) ^ k := by
        have himg : (A.filter (fun x' => ¬ (y.val < x'.val))).image Fin.val ⊆ Finset.range xStar.val := by
          intro k hk
          rw [Finset.mem_image] at hk; obtain ⟨x', hx', rfl⟩ := hk
          have hx'_le : ¬ (y.val < x'.val) := (Finset.mem_filter.mp hx').2
          have hx_le := hxStar_max x hx
          simp only [Finset.mem_range]; omega
        calc ∑ x' ∈ A.filter (fun x' => ¬ (y.val < x'.val)), (W : ℝ) ^ x'.val
            = ∑ k ∈ (A.filter (fun x' => ¬ (y.val < x'.val))).image Fin.val, (W : ℝ) ^ k := by
              rw [Finset.sum_image (fun a _ b _ h => Fin.ext h)]
          _ ≤ ∑ k ∈ Finset.range xStar.val, (W : ℝ) ^ k :=
              Finset.sum_le_sum_of_subset_of_nonneg himg (fun _ _ _ => by positivity)
      have hcomp_lt : ∑ x' ∈ A.filter (fun x' => ¬ (y.val < x'.val)), (W : ℝ) ^ x'.val <
          (W : ℝ) ^ xStar.val / ((W : ℝ) - 1) :=
        lt_of_le_of_lt hcomp_le (geom_sum_lt_div hW3 xStar.val)
      have h1sub : 1 - (∑ x' ∈ A.filter (fun x' => y.val < x'.val), (W : ℝ) ^ x'.val) /
          (∑ x' ∈ A, (W : ℝ) ^ x'.val) =
          (∑ x' ∈ A.filter (fun x' => ¬ (y.val < x'.val)), (W : ℝ) ^ x'.val) /
          (∑ x' ∈ A, (W : ℝ) ^ x'.val) := by
        field_simp [ne_of_gt hden_pos]; linarith
      have h1 : (∑ x' ∈ A.filter (fun x' => ¬ (y.val < x'.val)), (W : ℝ) ^ x'.val) /
          (∑ x' ∈ A, (W : ℝ) ^ x'.val) ≤
          (∑ x' ∈ A.filter (fun x' => ¬ (y.val < x'.val)), (W : ℝ) ^ x'.val) / (W : ℝ) ^ xStar.val :=
        div_le_div_of_nonneg_left (Finset.sum_nonneg fun _ _ => by positivity) hWx_pos hden_ge
      have h2 : (∑ x' ∈ A.filter (fun x' => ¬ (y.val < x'.val)), (W : ℝ) ^ x'.val) / (W : ℝ) ^ xStar.val <
          ((W : ℝ) ^ xStar.val / ((W : ℝ) - 1)) / (W : ℝ) ^ xStar.val :=
        div_lt_div_of_pos_right hcomp_lt hWx_pos
      have h3 : ((W : ℝ) ^ xStar.val / ((W : ℝ) - 1)) / (W : ℝ) ^ xStar.val = 1 / ((W : ℝ) - 1) := by
        field_simp [ne_of_gt hWx_pos, ne_of_gt hWsub1]
      have hid : 1 - 1 / ((W : ℝ) - 1) = ((W : ℝ) - 2) / ((W : ℝ) - 1) := by
        field_simp [ne_of_gt hWsub1]; ring
      linarith
    have ha1 := hagree xStar hxStar_mem y hy
    have ha2 := hagree xStar hxStar_mem yStar hyStar_mem
    rw [abs_le] at ha1 ha2
    linarith

/-! ### 3. Prefix-Free Sets and Kraft's Inequality -/

/-- A set `T` of binary strings is prefix-free if no element is a proper prefix of another. -/
def PrefixFree (T : Finset (List Bool)) : Prop :=
  ∀ u ∈ T, ∀ v ∈ T, u <+: v → u = v

/-- **Kraft's Inequality:** Every finite prefix-free set `T` of binary strings satisfies
`∑_{m ∈ T} (1 / 2)^|m| ≤ 1`. -/
theorem kraft_inequality (T : Finset (List Bool)) (hpf : PrefixFree T) :
    ∑ m ∈ T, ((1 : ℝ) / 2) ^ m.length ≤ 1 := by
  -- Strong induction on the maximum length `L` of strings in `T`
  suffices hL : ∀ L : ℕ, ∀ S : Finset (List Bool), PrefixFree S →
      (∀ m ∈ S, m.length ≤ L) → ∑ m ∈ S, ((1 : ℝ) / 2) ^ m.length ≤ 1 by
    exact hL (T.sup List.length) T hpf (fun m hm => Finset.le_sup (f := List.length) hm)
  intro L
  induction L with
  | zero =>
    intro S _ hlen
    have hsub : S ⊆ {[]} := by
      intro m hm
      simp only [Finset.mem_singleton]
      exact List.eq_nil_of_length_eq_zero (Nat.eq_zero_of_le_zero (hlen m hm))
    calc ∑ m ∈ S, ((1 : ℝ) / 2) ^ m.length
        ≤ ∑ m ∈ ({[]} : Finset (List Bool)), ((1 : ℝ) / 2) ^ m.length :=
          Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => by positivity)
      _ = 1 := by simp
  | succ L ih =>
    intro S hpfS hlen
    by_cases hnil : [] ∈ S
    · -- If `[] ∈ S`, prefix-freeness forces `S = {[]}`
      have heq : S = {[]} := by
        ext m; simp only [Finset.mem_singleton]
        constructor
        · intro hm; exact (hpfS [] hnil m hm (List.nil_prefix)).symm
        · rintro rfl; exact hnil
      rw [heq]; simp
    · -- Split `S` into strings starting with `false` and strings starting with `true`
      let S0 : Finset (List Bool) := (S.filter (fun m => m.head? = some false)).image List.tail
      let S1 : Finset (List Bool) := (S.filter (fun m => m.head? = some true)).image List.tail
      have hpf0 : PrefixFree S0 := by
        intro u hu v hv hpre
        rw [Finset.mem_image] at hu hv
        obtain ⟨u', hu', rfl⟩ := hu; obtain ⟨v', hv', rfl⟩ := hv
        have hu'S := (Finset.mem_filter.mp hu').1; have hu'h := (Finset.mem_filter.mp hu').2
        have hv'S := (Finset.mem_filter.mp hv').1; have hv'h := (Finset.mem_filter.mp hv').2
        cases u' with
        | nil => simp at hu'h
        | cons a us =>
          cases v' with
          | nil => simp at hv'h
          | cons b vs =>
            simp only [List.head?_cons, Option.some.injEq] at hu'h hv'h
            subst hu'h; subst hv'h
            have hcons : (false :: us) <+: (false :: vs) := List.cons_prefix_cons.mpr ⟨rfl, hpre⟩
            have heq := hpfS _ hu'S _ hv'S hcons
            exact (List.cons.inj heq).2
      have hpf1 : PrefixFree S1 := by
        intro u hu v hv hpre
        rw [Finset.mem_image] at hu hv
        obtain ⟨u', hu', rfl⟩ := hu; obtain ⟨v', hv', rfl⟩ := hv
        have hu'S := (Finset.mem_filter.mp hu').1; have hu'h := (Finset.mem_filter.mp hu').2
        have hv'S := (Finset.mem_filter.mp hv').1; have hv'h := (Finset.mem_filter.mp hv').2
        cases u' with
        | nil => simp at hu'h
        | cons a us =>
          cases v' with
          | nil => simp at hv'h
          | cons b vs =>
            simp only [List.head?_cons, Option.some.injEq] at hu'h hv'h
            subst hu'h; subst hv'h
            have hcons : (true :: us) <+: (true :: vs) := List.cons_prefix_cons.mpr ⟨rfl, hpre⟩
            have heq := hpfS _ hu'S _ hv'S hcons
            exact (List.cons.inj heq).2
      have hlen0 : ∀ m ∈ S0, m.length ≤ L := by
        intro m hm; rw [Finset.mem_image] at hm; obtain ⟨u', hu', rfl⟩ := hm
        have h1 := hlen u' (Finset.mem_filter.mp hu').1
        have h2 := (Finset.mem_filter.mp hu').2
        cases u' with | nil => simp at h2 | cons _ us => simp at h1 ⊢; omega
      have hlen1 : ∀ m ∈ S1, m.length ≤ L := by
        intro m hm; rw [Finset.mem_image] at hm; obtain ⟨u', hu', rfl⟩ := hm
        have h1 := hlen u' (Finset.mem_filter.mp hu').1
        have h2 := (Finset.mem_filter.mp hu').2
        cases u' with | nil => simp at h2 | cons _ us => simp at h1 ⊢; omega
      have hpart : S = S.filter (fun m => m.head? = some false) ∪
          S.filter (fun m => m.head? = some true) := by
        ext m; simp only [Finset.mem_union, Finset.mem_filter]
        constructor
        · intro hm
          cases m with
          | nil => exact absurd hm hnil
          | cons b ms => cases b <;> simp [hm]
        · rintro (⟨hm, _⟩ | ⟨hm, _⟩) <;> exact hm
      have hdisj : Disjoint (S.filter (fun m => m.head? = some false))
          (S.filter (fun m => m.head? = some true)) := by
        rw [Finset.disjoint_filter]; intro m _ h1 h2; rw [h1] at h2; simp at h2
      have hsum_half : ∀ (b : Bool),
          ∑ m ∈ S.filter (fun m => m.head? = some b), ((1 : ℝ) / 2) ^ m.length =
          (1 / 2) * ∑ t ∈ (S.filter (fun m => m.head? = some b)).image List.tail,
            ((1 : ℝ) / 2) ^ t.length := by
        intro b
        rw [Finset.mul_sum]
        refine Finset.sum_bij (fun m _ => m.tail) ?_ ?_ ?_ ?_
        · intro m hm; exact Finset.mem_image.mpr ⟨m, hm, rfl⟩
        · intro m₁ hm₁ m₂ hm₂ h
          have h1 := (Finset.mem_filter.mp hm₁).2; have h2 := (Finset.mem_filter.mp hm₂).2
          cases m₁ with | nil => simp at h1 | cons b₁ t₁ =>
            cases m₂ with | nil => simp at h2 | cons b₂ t₂ =>
              simp only [List.head?_cons, Option.some.injEq] at h1 h2
              simp only [List.tail_cons] at h
              rw [h1, h2, h]
        · intro t ht; rw [Finset.mem_image] at ht; obtain ⟨m, hm, rfl⟩ := ht
          exact ⟨m, hm, rfl⟩
        · intro m hm
          have h1 := (Finset.mem_filter.mp hm).2
          cases m with | nil => simp at h1 | cons _ t => simp [pow_succ]; ring
      rw [hpart, Finset.sum_union hdisj, hsum_half false, hsum_half true]
      have h0 := ih S0 hpf0 hlen0
      have h1 := ih S1 hpf1 hlen1
      linarith

/-! ### 4. Deterministic Communication Protocols and Main Theorem 1 -/

/-- A deterministic two-party communication protocol on `Fin N × Fin N` with finite prefix-free
transcript set `T`, assigning each state `(x, y)` a transcript `tr x y ∈ T` whose fibers are
combinatorial rectangles `rect m = (A_m, B_m)`. -/
structure DetProtocol (N : ℕ) where
  T : Finset (List Bool)
  prefixFree : PrefixFree T
  tr : Fin N → Fin N → List Bool
  tr_mem : ∀ x y, tr x y ∈ T
  rect : List Bool → Finset (Fin N) × Finset (Fin N)
  fiber_eq_rect : ∀ m ∈ T, ∀ x y, tr x y = m ↔ x ∈ (rect m).1 ∧ y ∈ (rect m).2
  rect_nonempty : ∀ m ∈ T, (rect m).1.Nonempty ∧ (rect m).2.Nonempty

/-- A protocol achieves `(ε, 0)`-agreement under `(D, f)` if every state `(x, y)` in every leaf
rectangle `R_m = A_m × B_m` satisfies `|E_A(x, B_m) - E_B(y, A_m)| ≤ ε`. -/
def DetProtocol.achievesEps0 {N : ℕ} (P : DetProtocol N)
    (D f : Fin N → Fin N → ℝ) (ε : ℝ) : Prop :=
  ∀ m ∈ P.T, ∀ x ∈ (P.rect m).1, ∀ y ∈ (P.rect m).2,
    |postA D f x (P.rect m).2 - postB D f y (P.rect m).1| ≤ ε

/-- **Fooling-Set Lower Bound:** If every leaf rectangle of `Π` is monochromatic for `GT_n`,
then `2 * N - 1 ≤ P.T.card`. -/
theorem monochromatic_rect_count_ge {N : ℕ} (hN : 1 ≤ N) (P : DetProtocol N)
    (hmono : ∀ m ∈ P.T,
      (∀ x ∈ (P.rect m).1, ∀ y ∈ (P.rect m).2, gtFun x y = 1) ∨
      (∀ x ∈ (P.rect m).1, ∀ y ∈ (P.rect m).2, gtFun x y = 0)) :
    2 * N - 1 ≤ P.T.card := by
  let pt : Fin N ⊕ Fin (N - 1) → Fin N × Fin N
    | Sum.inl k => (k, k)
    | Sum.inr k => (⟨k.val + 1, by omega⟩, ⟨k.val, by omega⟩)
  let mapT : Fin N ⊕ Fin (N - 1) → List Bool := fun p => P.tr (pt p).1 (pt p).2
  have hinj : Function.Injective mapT := by
    intro p₁ p₂ heq
    have hm : mapT p₁ ∈ P.T := P.tr_mem _ _
    have hmem1 : (pt p₁).1 ∈ (P.rect (mapT p₁)).1 ∧ (pt p₁).2 ∈ (P.rect (mapT p₁)).2 :=
      (P.fiber_eq_rect (mapT p₁) hm _ _).mp rfl
    have hmem2 : (pt p₂).1 ∈ (P.rect (mapT p₁)).1 ∧ (pt p₂).2 ∈ (P.rect (mapT p₁)).2 :=
      (P.fiber_eq_rect (mapT p₁) hm _ _).mp heq.symm
    cases p₁ with
    | inl i =>
      cases p₂ with
      | inl j =>
        congr 1
        by_contra hne
        rcases lt_or_gt_of_ne (fun h => hne (Fin.ext h)) with hlt | hgt
        · rcases hmono (mapT (Sum.inl i)) hm with h1 | h0
          · have := h1 i hmem1.1 i hmem1.2; simp [gtFun] at this
          · have := h0 j hmem2.1 i hmem1.2; simp [gtFun, hlt] at this
        · rcases hmono (mapT (Sum.inl i)) hm with h1 | h0
          · have := h1 i hmem1.1 i hmem1.2; simp [gtFun] at this
          · have := h0 i hmem1.1 j hmem2.2; simp [gtFun, hgt] at this
      | inr j =>
        exfalso
        rcases hmono (mapT (Sum.inl i)) hm with h1 | h0
        · have := h1 i hmem1.1 i hmem1.2; simp [gtFun] at this
        · have := h0 (pt (Sum.inr j)).1 hmem2.1 (pt (Sum.inr j)).2 hmem2.2
          simp [pt, gtFun] at this
    | inr i =>
      cases p₂ with
      | inl j =>
        exfalso
        rcases hmono (mapT (Sum.inr i)) hm with h1 | h0
        · have := h1 j hmem2.1 j hmem2.2; simp [gtFun] at this
        · have := h0 (pt (Sum.inr i)).1 hmem1.1 (pt (Sum.inr i)).2 hmem1.2
          simp [pt, gtFun] at this
      | inr j =>
        congr 1
        by_contra hne
        rcases lt_or_gt_of_ne (fun h => hne (Fin.ext h)) with hlt | hgt
        · rcases hmono (mapT (Sum.inr i)) hm with h1 | h0
          · have := h1 (pt (Sum.inr i)).1 hmem1.1 (pt (Sum.inr j)).2 hmem2.2
            have hle : ¬ j.val < i.val + 1 := by omega
            simp [pt, gtFun, hle] at this
          · have := h0 (pt (Sum.inr i)).1 hmem1.1 (pt (Sum.inr i)).2 hmem1.2
            simp [pt, gtFun] at this
        · rcases hmono (mapT (Sum.inr i)) hm with h1 | h0
          · have := h1 (pt (Sum.inr j)).1 hmem2.1 (pt (Sum.inr i)).2 hmem1.2
            have hle : ¬ i.val < j.val + 1 := by omega
            simp [pt, gtFun, hle] at this
          · have := h0 (pt (Sum.inr i)).1 hmem1.1 (pt (Sum.inr i)).2 hmem1.2
            simp [pt, gtFun] at this
  have hsub : Finset.univ.image mapT ⊆ P.T := by
    intro m hm; rw [Finset.mem_image] at hm; obtain ⟨p, _, rfl⟩ := hm; exact P.tr_mem _ _
  have hcard := Finset.card_le_card hsub
  rw [Finset.card_image_of_injective _ hinj] at hcard
  simp only [Finset.card_univ, Fintype.card_sum, Fintype.card_fin] at hcard
  omega

/-- **Theorem 1 (`PROOF.md`, Parts 1(a)–1(c)):**
For every `ε ∈ (0, 1/2)` and every `n ≥ 1` (`N = 2^n`), under the strictly positive product prior
`D = priorD (weightBase ε) (2^n)` and `f = gtFun`:
1. Every deterministic `(ε, 0)`-agreement protocol `Π` has at least `2^(n + 1) - 1` distinct
   transcripts.
2. There exists a state `(x*, y*)` whose transcript has length at least `n + 1` bits.
3. Any protocol communicating at most `n` bits on every state fails `(ε, 0)`-agreement at some
   state `(x*, y*)` (`|E_A(x*, m) - E_B(y*, m)| > ε`), hence fails `(ε, δ)`-agreement for every
   `δ < 1` under the point-mass distribution `δ_{(x*, y*)}`.
4. The average transcript length over the leaves of `Π` (uniform over one representative per leaf)
   is strictly greater than `n` bits. -/
theorem aaronson_eps0_agreement_lower_bound {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1 / 2)
    {n : ℕ} (hn : 1 ≤ n) :
    let N := 2 ^ n
    let D := priorD (weightBase ε) N
    -- (a)+(b)+(d) For every `(ε, 0)`-agreeing protocol `Π`:
    (∀ P : DetProtocol N, P.achievesEps0 D gtFun ε →
      2 ^ (n + 1) - 1 ≤ P.T.card ∧
      (∃ x y : Fin N, n + 1 ≤ (P.tr x y).length) ∧
      ((n : ℝ) < (∑ m ∈ P.T, (m.length : ℝ)) / (P.T.card : ℝ))) ∧
    -- (c) No protocol with all transcript lengths `≤ n` can achieve `(ε, 0)`-agreement:
    (∀ P : DetProtocol N, (∀ x y : Fin N, (P.tr x y).length ≤ n) →
      ∃ m ∈ P.T, ∃ x ∈ (P.rect m).1, ∃ y ∈ (P.rect m).2,
        ε < |postA D gtFun x (P.rect m).2 - postB D gtFun y (P.rect m).1|) := by
  intro N D
  have hN_pos : 0 < N := pow_pos (by norm_num) n
  have h2n_ge2 : 2 ≤ N := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ n := Nat.pow_le_pow_right (by norm_num) hn
  have hleaf_ge : ∀ P : DetProtocol N, P.achievesEps0 D gtFun ε → 2 ^ (n + 1) - 1 ≤ P.T.card := by
    intro P hag
    have hmono : ∀ m ∈ P.T,
        (∀ x ∈ (P.rect m).1, ∀ y ∈ (P.rect m).2, gtFun x y = 1) ∨
        (∀ x ∈ (P.rect m).1, ∀ y ∈ (P.rect m).2, gtFun x y = 0) := fun m hm =>
      agreeing_rect_monochromatic hε0 hε1 hN_pos (P.rect m).1 (P.rect m).2
        (P.rect_nonempty m hm).1 (P.rect_nonempty m hm).2 (hag m hm)
    have h := monochromatic_rect_count_ge (by omega : 1 ≤ N) P hmono
    have hpow : 2 * N = 2 ^ (n + 1) := by dsimp [N]; rw [pow_succ]; ring
    omega
  constructor
  · intro P hag
    have hcard : 2 ^ (n + 1) - 1 ≤ P.T.card := hleaf_ge P hag
    have hcard_gt : 2 ^ n < P.T.card := by
      have hpow : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [pow_succ]; ring
      omega
    have hkraft := kraft_inequality P.T P.prefixFree
    -- (b) Some state has transcript length ≥ n + 1
    have hmax_ge : ∃ x y : Fin N, n + 1 ≤ (P.tr x y).length := by
      by_contra hall
      push Not at hall
      have hle_n : ∀ m ∈ P.T, m.length ≤ n := by
        intro m hm
        obtain ⟨x, hx⟩ := (P.rect_nonempty m hm).1
        obtain ⟨y, hy⟩ := (P.rect_nonempty m hm).2
        have htr : P.tr x y = m := (P.fiber_eq_rect m hm x y).mpr ⟨hx, hy⟩
        have := hall x y
        rw [htr] at this; omega
      have hsum_ge : (P.T.card : ℝ) * ((1 : ℝ) / 2) ^ n ≤ ∑ m ∈ P.T, ((1 : ℝ) / 2) ^ m.length := by
        calc (P.T.card : ℝ) * ((1 : ℝ) / 2) ^ n
            = ∑ _m ∈ P.T, ((1 : ℝ) / 2) ^ n := by simp
          _ ≤ ∑ m ∈ P.T, ((1 : ℝ) / 2) ^ m.length := Finset.sum_le_sum fun m hm => by
              exact pow_le_pow_of_le_one (by positivity) (by norm_num) (hle_n m hm)
      have hcard_le : (P.T.card : ℝ) ≤ (2 : ℝ) ^ n := by
        have h1 : (P.T.card : ℝ) * ((1 : ℝ) / 2) ^ n ≤ 1 := hsum_ge.trans hkraft
        rw [one_div_pow, mul_one_div, div_le_one (by positivity)] at h1
        exact h1
      have hcard_gtR : (2 : ℝ) ^ n < (P.T.card : ℝ) := by exact_mod_cast hcard_gt
      linarith
    -- (d) Average transcript length over `P.T` is strictly greater than `n`
    -- Proof via elementary exponential inequality `exp(t) ≥ 1 + t` (zero heavy Jensen API needed!):
    -- Let `avg := (∑ |m|) / |T|`. Then for each `m`, `2^(-|m|) = exp(-|m| log 2)`
    -- and `exp((avg - |m|) log 2) ≥ 1 + (avg - |m|) log 2`.
    -- Summing over `m ∈ T` gives `∑ exp((avg - |m|) log 2) ≥ |T|`, i.e.,
    -- `exp(avg * log 2) * ∑ 2^(-|m|) ≥ |T|`, hence `2^avg ≥ |T| / (∑ 2^(-|m|)) ≥ |T| > 2^n`,
    -- so `avg > n`!!
    have havg_gt : (n : ℝ) < (∑ m ∈ P.T, (m.length : ℝ)) / (P.T.card : ℝ) := by
      have hT_pos : (0 : ℝ) < (P.T.card : ℝ) := by exact_mod_cast (by omega : 0 < P.T.card)
      let avg : ℝ := (∑ m ∈ P.T, (m.length : ℝ)) / (P.T.card : ℝ)
      have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
      have hsum_exp : (P.T.card : ℝ) ≤
          ∑ m ∈ P.T, Real.exp ((avg - (m.length : ℝ)) * Real.log 2) := by
        have h1 : ∀ m ∈ P.T, 1 + (avg - (m.length : ℝ)) * Real.log 2 ≤
            Real.exp ((avg - (m.length : ℝ)) * Real.log 2) := fun m _ => by
          linarith [Real.add_one_le_exp ((avg - (m.length : ℝ)) * Real.log 2)]
        have h2 := Finset.sum_le_sum h1
        have hsum_lin : ∑ m ∈ P.T, (1 + (avg - (m.length : ℝ)) * Real.log 2) = (P.T.card : ℝ) := by
          rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, mul_one, ← Finset.sum_mul,
            Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul]
          have hmul_avg : (P.T.card : ℝ) * avg = ∑ m ∈ P.T, (m.length : ℝ) :=
            mul_div_cancel₀ _ (ne_of_gt hT_pos)
          rw [hmul_avg, sub_self, zero_mul, add_zero]
        linarith
      have hfactor : ∑ m ∈ P.T, Real.exp ((avg - (m.length : ℝ)) * Real.log 2) =
          Real.exp (avg * Real.log 2) * ∑ m ∈ P.T, ((1 : ℝ) / 2) ^ m.length := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun m _ => ?_
        rw [sub_mul, Real.exp_sub, div_eq_mul_inv]
        congr 1
        rw [← Real.exp_neg, show -((m.length : ℝ) * Real.log 2) = (m.length : ℝ) * Real.log (1 / 2) by
          rw [one_div, Real.log_inv]; ring]
        rw [Real.exp_nat_mul, Real.exp_log (by norm_num : (0 : ℝ) < 1 / 2)]
      rw [hfactor] at hsum_exp
      have hcard_le_exp : (P.T.card : ℝ) ≤ Real.exp (avg * Real.log 2) :=
        hsum_exp.trans (mul_le_of_le_one_right (le_of_lt (Real.exp_pos _)) hkraft)
      have h2n_eq : (2 : ℝ) ^ n = Real.exp ((n : ℝ) * Real.log 2) := by
        rw [Real.exp_nat_mul, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
      have hcard_gtR : Real.exp ((n : ℝ) * Real.log 2) < Real.exp (avg * Real.log 2) := by
        rw [← h2n_eq]
        exact lt_of_lt_of_le (by exact_mod_cast hcard_gt) hcard_le_exp
      have hmul_lt : (n : ℝ) * Real.log 2 < avg * Real.log 2 := Real.exp_lt_exp.mp hcard_gtR
      exact lt_of_mul_lt_mul_right hmul_lt (le_of_lt hlog2_pos)
    exact ⟨hcard, hmax_ge, havg_gt⟩
  · intro P hlen
    by_contra hall
    push Not at hall
    have hag : P.achievesEps0 D gtFun ε := hall
    have hcard : 2 ^ (n + 1) - 1 ≤ P.T.card := hleaf_ge P hag
    have hcard_gt : 2 ^ n < P.T.card := by
      have hpow : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [pow_succ]; ring
      omega
    have hkraft := kraft_inequality P.T P.prefixFree
    have hle_n : ∀ m ∈ P.T, m.length ≤ n := by
      intro m hm
      obtain ⟨x, hx⟩ := (P.rect_nonempty m hm).1
      obtain ⟨y, hy⟩ := (P.rect_nonempty m hm).2
      have htr : P.tr x y = m := (P.fiber_eq_rect m hm x y).mpr ⟨hx, hy⟩
      rw [← htr]; exact hlen x y
    have hsum_ge : (P.T.card : ℝ) * ((1 : ℝ) / 2) ^ n ≤ ∑ m ∈ P.T, ((1 : ℝ) / 2) ^ m.length := by
      calc (P.T.card : ℝ) * ((1 : ℝ) / 2) ^ n
          = ∑ _m ∈ P.T, ((1 : ℝ) / 2) ^ n := by simp
        _ ≤ ∑ m ∈ P.T, ((1 : ℝ) / 2) ^ m.length := Finset.sum_le_sum fun m hm => by
            exact pow_le_pow_of_le_one (by positivity) (by norm_num) (hle_n m hm)
    have hcard_le : (P.T.card : ℝ) ≤ (2 : ℝ) ^ n := by
      have h1 : (P.T.card : ℝ) * ((1 : ℝ) / 2) ^ n ≤ 1 := hsum_ge.trans hkraft
      rw [one_div_pow, mul_one_div, div_le_one (by positivity)] at h1
      exact h1
    have hcard_gtR : (2 : ℝ) ^ n < (P.T.card : ℝ) := by exact_mod_cast hcard_gt
    linarith

/-! ### 5. Exact Tightness (Theorem 1 Part 2): `(n + 1)`-Bit `(0, 0)`-Agreement Protocol -/

/-- Fixed-length `n`-bit binary representation of a natural number `k < 2^n`. -/
def natToBits : ℕ → ℕ → List Bool
  | 0, _ => []
  | n + 1, k => (k % 2 == 1) :: natToBits n (k / 2)

lemma natToBits_length (n k : ℕ) : (natToBits n k).length = n := by
  induction n generalizing k with
  | zero => rfl
  | succ n ih => simp [natToBits, ih]

lemma natToBits_inj (n : ℕ) {a b : ℕ} (ha : a < 2 ^ n) (hb : b < 2 ^ n)
    (heq : natToBits n a = natToBits n b) : a = b := by
  induction n generalizing a b with
  | zero => simp at ha hb; omega
  | succ n ih =>
    simp only [natToBits, List.cons.injEq] at heq
    have hdiv : a / 2 = b / 2 := ih (by rw [pow_succ] at ha; omega) (by rw [pow_succ] at hb; omega) heq.2
    have hmod : a % 2 = b % 2 := by
      have h1 : a % 2 = 0 ∨ a % 2 = 1 := by omega
      have h2 : b % 2 = 0 ∨ b % 2 = 1 := by omega
      rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;> simp [h1, h2] at heq ⊢
    omega

/-- **Theorem 1 Part 2 (Exact Tightness):** For every `n ≥ 1` and ANY strictly positive prior `D`
on `Fin (2^n) × Fin (2^n)`, there exists an explicit deterministic prefix-free protocol where
every transcript has length exactly `n + 1` bits and achieves exact `(0, 0)`-agreement
(`|E_A(x, m) - E_B(y, m)| = 0` on every state). -/
theorem aaronson_eps0_agreement_upper_bound {n : ℕ} (_hn : 1 ≤ n)
    (D : Fin (2 ^ n) → Fin (2 ^ n) → ℝ) (hD_pos : ∀ x y, 0 < D x y) :
    ∃ P : DetProtocol (2 ^ n),
      (∀ x y : Fin (2 ^ n), (P.tr x y).length = n + 1) ∧
      P.achievesEps0 D gtFun 0 := by
  let N := 2 ^ n
  let tr : Fin N → Fin N → List Bool := fun x y =>
    decide (y.val < x.val) :: natToBits n x.val
  have htr_len : ∀ x y : Fin N, (tr x y).length = n + 1 := fun x y => by
    simp [tr, natToBits_length]
  let T : Finset (List Bool) := (Finset.univ : Finset (Fin N × Fin N)).image (fun p => tr p.1 p.2)
  have hpf : PrefixFree T := by
    intro u hu v hv hpre
    rw [Finset.mem_image] at hu hv
    obtain ⟨p, _, rfl⟩ := hu; obtain ⟨q, _, rfl⟩ := hv
    have hlen : (tr p.1 p.2).length = (tr q.1 q.2).length := by rw [htr_len, htr_len]
    obtain ⟨t, ht⟩ := hpre
    have ht_len : t.length = 0 := by
      have := congrArg List.length ht; simp only [List.length_append] at this; omega
    have htnil : t = [] := List.eq_nil_of_length_eq_zero ht_len
    simpa [htnil] using ht
  classical
  let rect' : List Bool → Finset (Fin N) × Finset (Fin N) := fun m =>
    (Finset.univ.filter (fun x : Fin N => natToBits n x.val = m.tail),
     Finset.univ.filter (fun y : Fin N => ∃ x : Fin N, tr x y = m))
  have hfib : ∀ m ∈ T, ∀ x y : Fin N, tr x y = m ↔ x ∈ (rect' m).1 ∧ y ∈ (rect' m).2 := by
    intro m hm x y
    rw [Finset.mem_image] at hm
    obtain ⟨⟨x0, y0⟩, _, rfl⟩ := hm
    dsimp only [rect', tr]
    simp only [List.tail_cons]
    constructor
    · intro h
      have h1 := List.cons.inj h
      exact ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, h1.2⟩,
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, ⟨x, h⟩⟩⟩
    · rintro ⟨hx, hy⟩
      have hx_bits : natToBits n x.val = natToBits n x0.val := (Finset.mem_filter.mp hx).2
      obtain ⟨x', hx'⟩ := (Finset.mem_filter.mp hy).2
      have hx_eq : x = x0 := Fin.ext (natToBits_inj n x.isLt x0.isLt hx_bits)
      have hx'_inj := List.cons.inj hx'
      have hx'_eq : x' = x0 := Fin.ext (natToBits_inj n x'.isLt x0.isLt hx'_inj.2)
      subst hx_eq; subst hx'_eq
      exact hx'
  have hne : ∀ m ∈ T, (rect' m).1.Nonempty ∧ (rect' m).2.Nonempty := by
    intro m hm
    have hm' := hm
    rw [Finset.mem_image] at hm'
    obtain ⟨⟨x0, y0⟩, _, rfl⟩ := hm'
    have hmem := (hfib _ hm x0 y0).mp rfl
    exact ⟨⟨x0, hmem.1⟩, ⟨y0, hmem.2⟩⟩
  let P : DetProtocol N :=
    { T := T
      prefixFree := hpf
      tr := tr
      tr_mem := fun x y => Finset.mem_image.mpr ⟨(x, y), Finset.mem_univ _, rfl⟩
      rect := rect'
      fiber_eq_rect := hfib
      rect_nonempty := hne }
  refine ⟨P, htr_len, fun m hm x hx y hy => ?_⟩
  -- Every pair `(x', y') ∈ rect' m` has the exact same value of `gtFun x' y'`!
  have hconst : ∀ x₁ ∈ (P.rect m).1, ∀ y₁ ∈ (P.rect m).2,
      gtFun x₁ y₁ = gtFun x y := by
    intro x₁ hx₁ y₁ hy₁
    have h1 := (P.fiber_eq_rect m hm x₁ y₁).mpr ⟨hx₁, hy₁⟩
    have h2 := (P.fiber_eq_rect m hm x y).mpr ⟨hx, hy⟩
    have hhead : decide (y₁.val < x₁.val) = decide (y.val < x.val) :=
      (List.cons.inj (h1.trans h2.symm)).1
    unfold gtFun
    by_cases hc : y.val < x.val
    · have hc1 : y₁.val < x₁.val := by simpa [hc] using hhead
      simp [hc, hc1]
    · have hc1 : ¬ (y₁.val < x₁.val) := by simpa [hc] using hhead
      simp [hc, hc1]
  have hEA : postA D gtFun x (P.rect m).2 = gtFun x y := by
    unfold postA
    have hnum : ∑ y' ∈ (P.rect m).2, D x y' * gtFun x y' =
        (∑ y' ∈ (P.rect m).2, D x y') * gtFun x y := by
      rw [Finset.sum_mul]
      exact Finset.sum_congr rfl fun y' hy' => by rw [hconst x hx y' hy']
    have hden_pos : 0 < ∑ y' ∈ (P.rect m).2, D x y' :=
      Finset.sum_pos (fun y' _ => hD_pos x y') (P.rect_nonempty m hm).2
    rw [hnum, mul_div_cancel_left₀ _ (ne_of_gt hden_pos)]
  have hEB : postB D gtFun y (P.rect m).1 = gtFun x y := by
    unfold postB
    have hnum : ∑ x' ∈ (P.rect m).1, D x' y * gtFun x' y =
        (∑ x' ∈ (P.rect m).1, D x' y) * gtFun x y := by
      rw [Finset.sum_mul]
      exact Finset.sum_congr rfl fun x' hx' => by rw [hconst x' hx' y hy]
    have hden_pos : 0 < ∑ x' ∈ (P.rect m).1, D x' y :=
      Finset.sum_pos (fun x' _ => hD_pos x' y) (P.rect_nonempty m hm).1
    rw [hnum, mul_div_cancel_left₀ _ (ne_of_gt hden_pos)]
  rw [hEA, hEB, sub_self, abs_zero]

end

end OpenMath.Aaronson2005Eps0Agreement
