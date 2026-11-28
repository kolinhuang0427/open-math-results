import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Analysis.Analytic.Polynomial
import Mathlib.Analysis.Calculus.Deriv.Polynomial
import Mathlib.Analysis.Calculus.IteratedDeriv.Defs
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Set.Card
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic

/-!
# Refutation of the Koiran–Portier–Tavenas (2012 / 2015) Section 6 Wronskian Open Question

Primary source:
Pascal Koiran, Natacha Portier, and Sébastien Tavenas,
*"A Wronskian Approach to the Real $\tau$-Conjecture"*,
`arXiv:1205.1015v3` (`WronskienArXiv.tex`, Section 2 & Section 6, ll. 1252–1259);
*Journal of Symbolic Computation*, Vol. 68, Part 2 (2015), pp. 195–214
(`DOI: 10.1016/j.jsc.2014.10.004`).

> **Open question (§6):** Let `f_1, ..., f_k` be analytic functions on an infinite interval `I`
> and `a_1, ..., a_k` be non-zero real constants. Is the inequality
> `Z(a_1 f_1 + ... + a_k f_k) ≤ k - 1 + ∑_{i=1}^k Z(W(f_1, ..., f_i))`
> always true?

We disprove this inequality completely on `I = ℝ` already at `k = 3` with degree-4 polynomials
and `a_1 = a_2 = a_3 = 1`:
1. **Two-parameter polynomial family (`4 < a < b < a^2 / 4`):**
   `f_1(x) = x`, `f_2(x) = 1 - x^2`, `f_3(x) = x^4 - (a - 1) x^2 - x + (b - 1)` satisfy
   - `S(x) = f_1(x) + f_2(x) + f_3(x) = x^4 - a x^2 + b`, with `4` distinct simple real roots;
   - `W_1(x) = x` (`1` real root), `W_2(x) = -(x^2 + 1) < 0` (`0` real roots), and
     `W_3(x) = -6 x^4 - 12 x^2 - 2(b - a) < 0` (`0` real roots);
   - hence `Z_ℝ(S) = 4 > 3 = (3 - 1) + Z_ℝ(W_1) + Z_ℝ(W_2) + Z_ℝ(W_3)`.
2. **Primary explicit integer counterexample (`a = 5, b = 6`):**
   `f_1(x) = x`, `f_2(x) = 1 - x^2`, `f_3(x) = x^4 - 4 x^2 - x + 5`, giving
   `S(x) = x^4 - 5 x^2 + 6 = (x^2 - 2)(x^2 - 3)` with explicit roots `±√2, ±√3`,
   `W_1(x) = x`, `W_2(x) = -(x^2 + 1)`, and `W_3(x) = -2(3 x^4 + 6 x^2 + 1) < 0`.

## Main Results

* `OpenMath.KptWronskianRoots.eval_wronskianPoly`:
  Evaluating the polynomial Wronskian `wronskianPoly f` at `x` equals the analytic Wronskian
  `wronskianFn` of the evaluated polynomial functions.
* `OpenMath.KptWronskianRoots.family_counterexample`:
  Full refutation for every `(a, b) : ℝ × ℝ` with `4 < a ∧ a < b ∧ b < a ^ 2 / 4`
  (both via `Set.ncard` of real zeros and via `Polynomial.roots` / `roots.toFinset`).
* `OpenMath.KptWronskianRoots.explicit_counterexample`:
  Full verification of the primary integer counterexample `(a = 5, b = 6)` with explicit
  root set `{-√3, -√2, √2, √3}`.
* `OpenMath.KptWronskianRoots.not_kpt_section6_open_question`:
  Direct refutation of the verbatim KPT Section 6 Open question over `AnalyticOnNhd ℝ _ Set.univ`.
* `OpenMath.KptWronskianRoots.not_kpt_section6_open_question_polynomial`:
  Direct refutation of the KPT Section 6 inequality over `Polynomial ℝ`.
-/

namespace OpenMath.KptWronskianRoots

open Polynomial

/-! ### 1. Polynomial and Analytic Wronskians and Real Root Counts -/

/-- The polynomial Wronskian `W(f_1, ..., f_n) = det((f_v^{(u-1)})_{u, v})` in `ℝ[X]`. -/
noncomputable def wronskianPoly {n : ℕ} (f : Fin n → Polynomial ℝ) : Polynomial ℝ :=
  Matrix.det (Matrix.of fun (u v : Fin n) => (Polynomial.derivative^[u.1]) (f v))

/-- The analytic-function Wronskian `W(f_1, ..., f_n)(x) = det((f_v^{(u-1)}(x))_{u, v})`. -/
noncomputable def wronskianFn {n : ℕ} (f : Fin n → ℝ → ℝ) (x : ℝ) : ℝ :=
  Matrix.det (Matrix.of fun (u v : Fin n) => iteratedDeriv u.1 (f v) x)

/-- Distinct real root count `Z_I(g) = |{ x ∈ I | g(x) = 0 }|` of `g : ℝ → ℝ` on `I ⊆ ℝ`. -/
noncomputable def realRootCount (I : Set ℝ) (g : ℝ → ℝ) : ℕ :=
  Set.ncard { x ∈ I | g x = 0 }

/-- Prefix restriction `(f_1, ..., f_i)` (`i ≤ k`). -/
def prefixFn {α : Type*} {k : ℕ} (f : Fin k → α) {i : ℕ} (hi : i ≤ k) : Fin i → α :=
  fun v => f (Fin.castLE hi v)

/-- Iterated analytic derivative of a polynomial function equals evaluation of the iterated
formal polynomial derivative. -/
lemma iteratedDeriv_eval_eq (n : ℕ) (p : Polynomial ℝ) (x : ℝ) :
    iteratedDeriv n (fun t => p.eval t) x = (Polynomial.derivative^[n] p).eval x := by
  induction n generalizing p with
  | zero =>
    simp [iteratedDeriv_zero]
  | succ n ih =>
    rw [iteratedDeriv_succ', Function.iterate_succ_apply]
    have hd : deriv (fun t => p.eval t) = fun t => p.derivative.eval t :=
      funext fun t => (p.hasDerivAt t).deriv
    rw [hd]
    exact ih p.derivative

/-- Evaluating `wronskianPoly f` at `x : ℝ` agrees identically with `wronskianFn` of the
evaluated functions `fun v t => (f v).eval t`. -/
theorem eval_wronskianPoly {n : ℕ} (f : Fin n → Polynomial ℝ) (x : ℝ) :
    (wronskianPoly f).eval x = wronskianFn (fun v t => (f v).eval t) x := by
  unfold wronskianPoly wronskianFn
  change Polynomial.evalRingHom x _ = _
  rw [RingHom.map_det]
  congr 1
  ext u v
  simp only [RingHom.mapMatrix_apply, Matrix.map_apply, Matrix.of_apply, Polynomial.coe_evalRingHom]
  exact (iteratedDeriv_eval_eq u.1 (f v) x).symm

/-! ### 2. The Two-Parameter Family and Primary Explicit Counterexample -/

/-- `f_1(x) = x`. -/
noncomputable def f1 : Polynomial ℝ := X

/-- `f_2(x) = 1 - x^2`. -/
noncomputable def f2 : Polynomial ℝ := 1 - X ^ 2

/-- `f_3(a, b)(x) = x^4 - (a - 1) x^2 - x + (b - 1)`. -/
noncomputable def f3 (a b : ℝ) : Polynomial ℝ :=
  X ^ 4 - C (a - 1) * X ^ 2 - X + C (b - 1)

/-- The 2-parameter family `(f_1, f_2, f_3(a, b))` over `ℝ[X]`. -/
noncomputable def familyTriple (a b : ℝ) : Fin 3 → Polynomial ℝ :=
  ![f1, f2, f3 a b]

/-- Primary explicit integer polynomial `f_3(x) = x^4 - 4 x^2 - x + 5` (`a = 5, b = 6`). -/
noncomputable def explicitF3 : Polynomial ℝ :=
  X ^ 4 - 4 * X ^ 2 - X + 5

/-- Primary explicit integer counterexample triple `![X, 1 - X^2, X^4 - 4X^2 - X + 5]`. -/
noncomputable def explicitTriple : Fin 3 → Polynomial ℝ :=
  ![f1, f2, explicitF3]

lemma explicitF3_eq : explicitF3 = f3 5 6 := by
  unfold explicitF3 f3
  have h4 : C ((5 : ℝ) - 1) = (4 : Polynomial ℝ) := by
    rw [show (5 : ℝ) - 1 = 4 by norm_num, map_ofNat]
  have h5 : C ((6 : ℝ) - 1) = (5 : Polynomial ℝ) := by
    rw [show (6 : ℝ) - 1 = 5 by norm_num, map_ofNat]
  rw [h4, h5]

lemma explicitTriple_eq : explicitTriple = familyTriple 5 6 := by
  unfold explicitTriple familyTriple
  rw [explicitF3_eq]

lemma explicit_params_valid : (4 : ℝ) < 5 ∧ (5 : ℝ) < 6 ∧ (6 : ℝ) < (5 : ℝ) ^ 2 / 4 := by
  norm_num

/-! ### 3. Formal Derivatives and Exact Wronskians in `ℝ[X]` -/

private lemma derivative_f1 : f1.derivative = 1 := by
  simp [f1]

private lemma derivative2_f1 : (Polynomial.derivative^[2]) f1 = 0 := by
  simp [Function.iterate_succ_apply, derivative_f1]

private lemma derivative_f2 : f2.derivative = -2 * X := by
  unfold f2
  simp only [derivative_sub, derivative_one, derivative_X_pow, Nat.cast_ofNat, map_ofNat]
  ring

private lemma derivative2_f2 : (Polynomial.derivative^[2]) f2 = -2 := by
  simp only [Function.iterate_succ_apply, Function.iterate_zero_apply, derivative_f2]
  have hneg : (-2 * X : Polynomial ℝ) = C (-2 : ℝ) * X := by
    simp only [map_neg, map_ofNat]
  rw [hneg, derivative_C_mul_X]
  simp only [map_neg, map_ofNat]

private lemma derivative_f3 (a b : ℝ) :
    (f3 a b).derivative = 4 * X ^ 3 - C (2 * (a - 1)) * X - 1 := by
  unfold f3
  simp only [derivative_add, derivative_sub, derivative_C, derivative_X, derivative_X_pow,
    derivative_C_mul, Nat.cast_ofNat]
  rw [map_mul, map_ofNat]
  simp only [map_ofNat]
  ring

private lemma derivative2_f3 (a b : ℝ) :
    (Polynomial.derivative^[2]) (f3 a b) = 12 * X ^ 2 - C (2 * (a - 1)) := by
  simp only [Function.iterate_succ_apply, Function.iterate_zero_apply, derivative_f3]
  simp only [derivative_sub, derivative_one, derivative_mul, derivative_C, derivative_X,
    derivative_X_pow, derivative_ofNat, Nat.cast_ofNat, map_ofNat]
  ring

/-- Sum of the three family polynomials: `S(x) = x^4 - a x^2 + b`. -/
lemma familySum_eq (a b : ℝ) :
    ∑ v : Fin 3, familyTriple a b v = X ^ 4 - C a * X ^ 2 + C b := by
  simp only [Fin.sum_univ_three, familyTriple, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, f1, f2, f3, map_sub, map_one]
  ring

/-- `W_1 = W(f_1) = X`. -/
lemma wronskianPoly_1 (a b : ℝ) :
    wronskianPoly (prefixFn (familyTriple a b) (by omega : 1 ≤ 3)) = X := by
  unfold wronskianPoly prefixFn
  rw [Matrix.det_fin_one]
  simp [familyTriple, f1]

/-- `W_2 = W(f_1, f_2) = -(X^2 + 1)`. -/
lemma wronskianPoly_2 (a b : ℝ) :
    wronskianPoly (prefixFn (familyTriple a b) (by omega : 2 ≤ 3)) = -(X ^ 2 + 1) := by
  unfold wronskianPoly prefixFn
  rw [Matrix.det_fin_two]
  change f1 * f2.derivative - f2 * f1.derivative = -(X ^ 2 + 1)
  rw [derivative_f1, derivative_f2]
  unfold f1 f2
  ring

/-- `W_3 = W(f_1, f_2, f_3(a, b)) = -6 X^4 - 12 X^2 - 2(b - a)`. -/
lemma wronskianPoly_3 (a b : ℝ) :
    wronskianPoly (prefixFn (familyTriple a b) (le_refl 3)) =
      -6 * X ^ 4 - 12 * X ^ 2 - C (2 * (b - a)) := by
  unfold wronskianPoly prefixFn
  rw [Matrix.det_fin_three]
  change f1 * f2.derivative * (Polynomial.derivative^[2]) (f3 a b) -
      f1 * (f3 a b).derivative * (Polynomial.derivative^[2]) f2 -
      f2 * f1.derivative * (Polynomial.derivative^[2]) (f3 a b) +
      f2 * (f3 a b).derivative * (Polynomial.derivative^[2]) f1 +
      f3 a b * f1.derivative * (Polynomial.derivative^[2]) f2 -
      f3 a b * f2.derivative * (Polynomial.derivative^[2]) f1 =
    -6 * X ^ 4 - 12 * X ^ 2 - C (2 * (b - a))
  rw [derivative_f1, derivative2_f1, derivative_f2, derivative2_f2,
    derivative_f3, derivative2_f3]
  unfold f1 f2 f3
  simp only [map_sub, map_mul, map_one, map_ofNat]
  ring

lemma explicit_sum_eq :
    ∑ v : Fin 3, explicitTriple v = X ^ 4 - 5 * X ^ 2 + 6 := by
  rw [explicitTriple_eq, familySum_eq]
  simp only [map_ofNat]

lemma explicit_wronskianPoly_3 :
    wronskianPoly (prefixFn explicitTriple (le_refl 3)) =
      -2 * (3 * X ^ 4 + 6 * X ^ 2 + 1) := by
  rw [explicitTriple_eq, wronskianPoly_3]
  have h2 : C (2 * ((6 : ℝ) - 5)) = (2 : Polynomial ℝ) := by
    rw [show 2 * ((6 : ℝ) - 5) = 2 by norm_num, map_ofNat]
  rw [h2]
  ring

/-! ### 4. Exact Real Root Counts for `S`, `W_1`, `W_2`, `W_3` -/

lemma wronskianPoly_1_roots (a b : ℝ) :
    let W1 := wronskianPoly (prefixFn (familyTriple a b) (by omega : 1 ≤ 3))
    realRootCount Set.univ (fun x => W1.eval x) = 1 ∧
    W1.roots.toFinset.card = 1 ∧
    W1.roots.card = 1 := by
  intro W1
  have hW1 : W1 = X := wronskianPoly_1 a b
  have hset : { x ∈ (Set.univ : Set ℝ) | W1.eval x = 0 } = {0} := by
    ext x
    simp [hW1]
  have hroots : W1.roots = {0} := by
    rw [hW1]
    exact Polynomial.roots_X
  refine ⟨?_, ?_, ?_⟩
  · unfold realRootCount
    rw [hset, Set.ncard_singleton]
  · rw [hroots]
    simp
  · rw [hroots]
    simp

lemma wronskianPoly_2_neg (a b x : ℝ) :
    (wronskianPoly (prefixFn (familyTriple a b) (by omega : 2 ≤ 3))).eval x < 0 := by
  rw [wronskianPoly_2]
  simp only [eval_neg, eval_add, eval_pow, eval_X, eval_one]
  nlinarith [sq_nonneg x]

lemma wronskianPoly_2_roots (a b : ℝ) :
    let W2 := wronskianPoly (prefixFn (familyTriple a b) (by omega : 2 ≤ 3))
    realRootCount Set.univ (fun x => W2.eval x) = 0 ∧
    W2.roots.toFinset.card = 0 ∧
    W2.roots.card = 0 := by
  intro W2
  have hne : ∀ x : ℝ, W2.eval x ≠ 0 := fun x => ne_of_lt (wronskianPoly_2_neg a b x)
  have hW2_ne : W2 ≠ 0 := fun h0 => hne 0 (by simp [h0])
  have hset : { x ∈ (Set.univ : Set ℝ) | W2.eval x = 0 } = ∅ := by
    ext x
    simp [hne x]
  have hroots : W2.roots = 0 :=
    (Polynomial.roots_eq_zero_iff_not_isRoot hW2_ne).mpr fun x => hne x
  refine ⟨?_, ?_, ?_⟩
  · unfold realRootCount
    rw [hset, Set.ncard_empty]
  · rw [hroots]; simp
  · rw [hroots]; simp

lemma wronskianPoly_3_neg {a b : ℝ} (hab : a < b) (x : ℝ) :
    (wronskianPoly (prefixFn (familyTriple a b) (le_refl 3))).eval x < 0 := by
  rw [wronskianPoly_3]
  simp only [eval_sub, eval_mul, eval_neg, eval_ofNat, eval_pow, eval_X, eval_C]
  have hx4 : 0 ≤ x ^ 4 := by
    have : x ^ 4 = (x ^ 2) ^ 2 := by ring
    rw [this]
    exact sq_nonneg (x ^ 2)
  nlinarith [sq_nonneg x]

lemma wronskianPoly_3_roots {a b : ℝ} (hab : a < b) :
    let W3 := wronskianPoly (prefixFn (familyTriple a b) (le_refl 3))
    realRootCount Set.univ (fun x => W3.eval x) = 0 ∧
    W3.roots.toFinset.card = 0 ∧
    W3.roots.card = 0 := by
  intro W3
  have hne : ∀ x : ℝ, W3.eval x ≠ 0 := fun x => ne_of_lt (wronskianPoly_3_neg hab x)
  have hW3_ne : W3 ≠ 0 := fun h0 => hne 0 (by simp [h0])
  have hset : { x ∈ (Set.univ : Set ℝ) | W3.eval x = 0 } = ∅ := by
    ext x
    simp [hne x]
  have hroots : W3.roots = 0 :=
    (Polynomial.roots_eq_zero_iff_not_isRoot hW3_ne).mpr fun x => hne x
  refine ⟨?_, ?_, ?_⟩
  · unfold realRootCount
    rw [hset, Set.ncard_empty]
  · rw [hroots]; simp
  · rw [hroots]; simp

/-- Factorization and exact 4-root proof for `S(x) = x^4 - a x^2 + b` when `0 < a`, `0 < b`,
and `b < a^2 / 4`. -/
lemma biquadratic_four_roots {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (hdisc : b < a ^ 2 / 4) :
    let S : Polynomial ℝ := X ^ 4 - C a * X ^ 2 + C b;
    let s₁ := Real.sqrt ((a - Real.sqrt (a ^ 2 - 4 * b)) / 2);
    let s₂ := Real.sqrt ((a + Real.sqrt (a ^ 2 - 4 * b)) / 2);
    (-s₂ < -s₁) ∧ -s₁ < s₁ ∧ s₁ < s₂ ∧
    S = (X - C (-s₂)) * (X - C (-s₁)) * (X - C s₁) * (X - C s₂) ∧
    { x ∈ (Set.univ : Set ℝ) | S.eval x = 0 } = ({-s₂, -s₁, s₁, s₂} : Finset ℝ) ∧
    realRootCount Set.univ (fun x => S.eval x) = 4 ∧
    S.roots.toFinset.card = 4 ∧
    S.roots.card = 4 := by
  intro S s₁ s₂
  set Δ : ℝ := a ^ 2 - 4 * b
  set r₁ : ℝ := (a - Real.sqrt Δ) / 2
  set r₂ : ℝ := (a + Real.sqrt Δ) / 2
  have hΔ_pos : 0 < Δ := by linarith
  have hsqrtΔ_pos : 0 < Real.sqrt Δ := Real.sqrt_pos.mpr hΔ_pos
  have hsqrtΔ_sq : (Real.sqrt Δ) ^ 2 = Δ := Real.sq_sqrt (le_of_lt hΔ_pos)
  have hsqrtΔ_lt : Real.sqrt Δ < a := (Real.sqrt_lt' ha).mpr (by nlinarith)
  have hr₁_pos : 0 < r₁ := by dsimp [r₁]; linarith
  have hr₁_lt_r₂ : r₁ < r₂ := by dsimp [r₁, r₂]; linarith
  have hr₂_pos : 0 < r₂ := lt_trans hr₁_pos hr₁_lt_r₂
  have hs₁_pos : 0 < s₁ := Real.sqrt_pos.mpr hr₁_pos
  have hs₁_lt_s₂ : s₁ < s₂ := Real.sqrt_lt_sqrt (le_of_lt hr₁_pos) hr₁_lt_r₂
  have hs₁_sq : s₁ ^ 2 = r₁ := Real.sq_sqrt (le_of_lt hr₁_pos)
  have hs₂_sq : s₂ ^ 2 = r₂ := Real.sq_sqrt (le_of_lt hr₂_pos)
  have hr_sum : r₁ + r₂ = a := by dsimp [r₁, r₂]; ring
  have hr_prod : r₁ * r₂ = b := by
    have h4 : 4 * (r₁ * r₂) = a ^ 2 - (Real.sqrt Δ) ^ 2 := by dsimp [r₁, r₂]; ring
    rw [hsqrtΔ_sq] at h4
    dsimp [Δ] at h4
    linarith
  have hfac : S = (X - C (-s₂)) * (X - C (-s₁)) * (X - C s₁) * (X - C s₂) := by
    have hstep1 : (X - C (-s₂)) * (X - C (-s₁)) * (X - C s₁) * (X - C s₂) =
        X ^ 4 - C (s₁ ^ 2 + s₂ ^ 2) * X ^ 2 + C (s₁ ^ 2 * s₂ ^ 2) := by
      simp only [map_neg, map_add, map_mul, map_pow]
      ring
    rw [hstep1, hs₁_sq, hs₂_sq, hr_sum, hr_prod]
  let rootFinset : Finset ℝ := {-s₂, -s₁, s₁, s₂}
  have hcard4 : rootFinset.card = 4 := by
    have h1 : -s₂ ∉ ({-s₁, s₁, s₂} : Finset ℝ) := by simp; refine ⟨by linarith, by linarith, by linarith⟩
    have h2 : -s₁ ∉ ({s₁, s₂} : Finset ℝ) := by simp; refine ⟨by linarith, by linarith⟩
    have h3 : s₁ ∉ ({s₂} : Finset ℝ) := by simp; linarith
    simp only [rootFinset, Finset.card_insert_of_notMem h1, Finset.card_insert_of_notMem h2,
      Finset.card_insert_of_notMem h3, Finset.card_singleton]
  have hset : { x ∈ (Set.univ : Set ℝ) | S.eval x = 0 } = (rootFinset : Set ℝ) := by
    ext x
    simp only [Set.mem_ofPred_eq, Set.mem_univ, true_and, Finset.mem_coe, rootFinset,
      Finset.mem_insert, Finset.mem_singleton]
    rw [hfac]
    simp only [eval_mul, eval_sub, eval_X, eval_C, mul_eq_zero, sub_eq_zero]
    tauto
  have hncard : realRootCount Set.univ (fun x => S.eval x) = 4 := by
    unfold realRootCount
    rw [hset, Set.ncard_coe_finset, hcard4]
  have hroots : S.roots = {-s₂, -s₁, s₁, s₂} := by
    have hne1 : X - C (-s₂) ≠ 0 := Polynomial.X_sub_C_ne_zero (-s₂)
    have hne2 : X - C (-s₁) ≠ 0 := Polynomial.X_sub_C_ne_zero (-s₁)
    have hne3 : X - C s₁ ≠ 0 := Polynomial.X_sub_C_ne_zero s₁
    have hne4 : X - C s₂ ≠ 0 := Polynomial.X_sub_C_ne_zero s₂
    rw [hfac,
      Polynomial.roots_mul (mul_ne_zero (mul_ne_zero (mul_ne_zero hne1 hne2) hne3) hne4),
      Polynomial.roots_mul (mul_ne_zero (mul_ne_zero hne1 hne2) hne3),
      Polynomial.roots_mul (mul_ne_zero hne1 hne2),
      Polynomial.roots_X_sub_C, Polynomial.roots_X_sub_C,
      Polynomial.roots_X_sub_C, Polynomial.roots_X_sub_C]
    ext x
    simp only [Multiset.insert_eq_cons, Multiset.count_add, Multiset.count_cons,
      Multiset.count_singleton]
    ring
  have htoFinset : S.roots.toFinset = rootFinset := by
    ext x
    simp [hroots, rootFinset]
  have htoFinset_card : S.roots.toFinset.card = 4 := by
    rw [htoFinset, hcard4]
  have hroots_card : S.roots.card = 4 := by
    rw [hroots]
    simp
  exact ⟨by linarith, by linarith, hs₁_lt_s₂, hfac, hset, hncard, htoFinset_card, hroots_card⟩

/-! ### 5. Full Refutation Theorems: 2-Parameter Family, Explicit Witness, and Open Question -/

/-- **Two-Parameter Family Refutation (`4 < a < b < a^2 / 4`):**
For every real pair `(a, b)` with `4 < a < b < a^2 / 4`, the polynomial triple
`f_1 = X`, `f_2 = 1 - X^2`, `f_3 = X^4 - (a - 1) X^2 - X + (b - 1)` has
`Z_ℝ(f_1 + f_2 + f_3) = 4 > 3 = (3 - 1) + Z_ℝ(W_1) + Z_ℝ(W_2) + Z_ℝ(W_3)`
(both for distinct real roots and counting with multiplicity), with `W_2 < 0` and `W_3 < 0`
strictly on all of `ℝ`. -/
theorem family_counterexample {a b : ℝ} (ha : 4 < a) (hab : a < b) (hdisc : b < a ^ 2 / 4) :
    let f := familyTriple a b
    let S := ∑ v : Fin 3, f v
    let W1 := wronskianPoly (prefixFn f (by omega : 1 ≤ 3))
    let W2 := wronskianPoly (prefixFn f (by omega : 2 ≤ 3))
    let W3 := wronskianPoly (prefixFn f (le_refl 3))
    (∀ x : ℝ, W2.eval x < 0) ∧
    (∀ x : ℝ, W3.eval x < 0) ∧
    realRootCount Set.univ (fun x => S.eval x) = 4 ∧
    realRootCount Set.univ (fun x => W1.eval x) = 1 ∧
    realRootCount Set.univ (fun x => W2.eval x) = 0 ∧
    realRootCount Set.univ (fun x => W3.eval x) = 0 ∧
    S.roots.toFinset.card = 4 ∧
    W1.roots.toFinset.card = 1 ∧
    W2.roots.toFinset.card = 0 ∧
    W3.roots.toFinset.card = 0 ∧
    (3 - 1) + ∑ i : Fin 3,
      realRootCount Set.univ (fun x => (wronskianPoly (prefixFn f (Nat.succ_le_of_lt i.isLt))).eval x)
      < realRootCount Set.univ (fun x => S.eval x) ∧
    (3 - 1) + ∑ i : Fin 3,
      (wronskianPoly (prefixFn f (Nat.succ_le_of_lt i.isLt))).roots.toFinset.card
      < S.roots.toFinset.card := by
  intro f S W1 W2 W3
  have hS_eq : S = X ^ 4 - C a * X ^ 2 + C b := familySum_eq a b
  have hS := biquadratic_four_roots (by linarith : (0 : ℝ) < a) (by linarith : (0 : ℝ) < b) hdisc
  have h1 := wronskianPoly_1_roots a b
  have h2 := wronskianPoly_2_roots a b
  have h3 := wronskianPoly_3_roots hab
  have hS_ncard : realRootCount Set.univ (fun x => S.eval x) = 4 := by
    rw [hS_eq]; exact hS.2.2.2.2.2.1
  have hS_fin : S.roots.toFinset.card = 4 := by
    rw [hS_eq]; exact hS.2.2.2.2.2.2.1
  refine ⟨wronskianPoly_2_neg a b, wronskianPoly_3_neg hab,
    hS_ncard, h1.1, h2.1, h3.1, hS_fin, h1.2.1, h2.2.1, h3.2.1, ?_, ?_⟩
  · rw [Fin.sum_univ_three]
    change (3 - 1) + (realRootCount Set.univ (fun x => W1.eval x) +
      realRootCount Set.univ (fun x => W2.eval x) +
      realRootCount Set.univ (fun x => W3.eval x)) < realRootCount Set.univ (fun x => S.eval x)
    rw [h1.1, h2.1, h3.1, hS_ncard]
    omega
  · rw [Fin.sum_univ_three]
    change (3 - 1) + (W1.roots.toFinset.card + W2.roots.toFinset.card + W3.roots.toFinset.card) <
      S.roots.toFinset.card
    rw [h1.2.1, h2.2.1, h3.2.1, hS_fin]
    omega

/-- **Primary Explicit Integer Counterexample (`a = 5, b = 6`):**
`f_1 = X`, `f_2 = 1 - X^2`, `f_3 = X^4 - 4 X^2 - X + 5` gives
`S = X^4 - 5 X^2 + 6` with exact real root set `{-√3, -√2, √2, √3}` (size `4`),
`W_1 = X` (`1` root), `W_2 = -(X^2 + 1) < 0` (`0` roots),
`W_3 = -2(3 X^4 + 6 X^2 + 1) < 0` (`0` roots), violating `4 ≤ 2 + 1 + 0 + 0 = 3`. -/
theorem explicit_counterexample :
    let f := explicitTriple
    let S := ∑ v : Fin 3, f v
    let W1 := wronskianPoly (prefixFn f (by omega : 1 ≤ 3))
    let W2 := wronskianPoly (prefixFn f (by omega : 2 ≤ 3))
    let W3 := wronskianPoly (prefixFn f (le_refl 3))
    S = X ^ 4 - 5 * X ^ 2 + 6 ∧
    W1 = X ∧
    W2 = -(X ^ 2 + 1) ∧
    W3 = -2 * (3 * X ^ 4 + 6 * X ^ 2 + 1) ∧
    { x ∈ (Set.univ : Set ℝ) | S.eval x = 0 } =
      ({-Real.sqrt 3, -Real.sqrt 2, Real.sqrt 2, Real.sqrt 3} : Finset ℝ) ∧
    realRootCount Set.univ (fun x => S.eval x) = 4 ∧
    realRootCount Set.univ (fun x => W1.eval x) = 1 ∧
    realRootCount Set.univ (fun x => W2.eval x) = 0 ∧
    realRootCount Set.univ (fun x => W3.eval x) = 0 ∧
    (3 - 1) + ∑ i : Fin 3,
      realRootCount Set.univ (fun x => (wronskianPoly (prefixFn f (Nat.succ_le_of_lt i.isLt))).eval x)
      < realRootCount Set.univ (fun x => S.eval x) := by
  intro f S W1 W2 W3
  have hfam := family_counterexample explicit_params_valid.1 explicit_params_valid.2.1
    explicit_params_valid.2.2
  have hS_eq : S = X ^ 4 - 5 * X ^ 2 + 6 := explicit_sum_eq
  have hW1_eq : W1 = X := by
    dsimp [W1, f]; rw [explicitTriple_eq]; exact wronskianPoly_1 5 6
  have hW2_eq : W2 = -(X ^ 2 + 1) := by
    dsimp [W2, f]; rw [explicitTriple_eq]; exact wronskianPoly_2 5 6
  have hW3_eq : W3 = -2 * (3 * X ^ 4 + 6 * X ^ 2 + 1) := explicit_wronskianPoly_3
  have hroots_set : { x ∈ (Set.univ : Set ℝ) | S.eval x = 0 } =
      ({-Real.sqrt 3, -Real.sqrt 2, Real.sqrt 2, Real.sqrt 3} : Finset ℝ) := by
    ext x
    simp only [Set.mem_ofPred_eq, Set.mem_univ, true_and, Finset.mem_coe, Finset.mem_insert,
      Finset.mem_singleton]
    rw [hS_eq]
    have hpoly : (X ^ 4 - 5 * X ^ 2 + 6 : Polynomial ℝ).eval x = (x ^ 2 - 2) * (x ^ 2 - 3) := by
      simp only [eval_add, eval_sub, eval_mul, eval_pow, eval_X, eval_ofNat]
      ring
    rw [hpoly, mul_eq_zero, sub_eq_zero, sub_eq_zero]
    have h2 : x ^ 2 = 2 ↔ x = Real.sqrt 2 ∨ x = -Real.sqrt 2 := by
      rw [← sq_eq_sq_iff_eq_or_eq_neg, Real.sq_sqrt (by norm_num)]
    have h3 : x ^ 2 = 3 ↔ x = Real.sqrt 3 ∨ x = -Real.sqrt 3 := by
      rw [← sq_eq_sq_iff_eq_or_eq_neg, Real.sq_sqrt (by norm_num)]
    rw [h2, h3]
    tauto
  refine ⟨hS_eq, hW1_eq, hW2_eq, hW3_eq, hroots_set, ?_, ?_, ?_, ?_, ?_⟩
  · simpa only [f, S, explicitTriple_eq] using hfam.2.2.1
  · simpa only [f, W1, explicitTriple_eq] using hfam.2.2.2.1
  · simpa only [f, W2, explicitTriple_eq] using hfam.2.2.2.2.1
  · simpa only [f, W3, explicitTriple_eq] using hfam.2.2.2.2.2.1
  · simpa only [f, S, explicitTriple_eq] using hfam.2.2.2.2.2.2.2.2.2.2.1

/-- **Direct Refutation of the Verbatim Koiran–Portier–Tavenas (§6) Open Question**
for real-analytic functions on the infinite interval `I = ℝ` (`Set.univ`). -/
theorem not_kpt_section6_open_question :
    ¬ (∀ (k : ℕ), 1 ≤ k →
        ∀ (f : Fin k → ℝ → ℝ) (c : Fin k → ℝ),
          (∀ v, AnalyticOnNhd ℝ (f v) Set.univ) →
          (∀ v, c v ≠ 0) →
          realRootCount Set.univ (fun x => ∑ v : Fin k, c v * f v x) ≤
            (k - 1) + ∑ i : Fin k,
              realRootCount Set.univ (wronskianFn (prefixFn f (Nat.succ_le_of_lt i.isLt)))) := by
  intro hconj
  have hinst := hconj 3 (by omega)
    (fun v x => (explicitTriple v).eval x)
    (fun _ => 1)
    (fun v => AnalyticOnNhd.eval_polynomial (explicitTriple v))
    (fun _ => one_ne_zero)
  have hlhs : (fun x => ∑ v : Fin 3, (1 : ℝ) * (explicitTriple v).eval x) =
      (fun x => (∑ v : Fin 3, explicitTriple v).eval x) := by
    ext x
    simp only [one_mul]
    exact (map_sum (Polynomial.evalRingHom x) explicitTriple Finset.univ).symm
  have hrhs : ∀ i : Fin 3,
      wronskianFn (prefixFn (fun v x => (explicitTriple v).eval x) (Nat.succ_le_of_lt i.isLt)) =
      fun x => (wronskianPoly (prefixFn explicitTriple (Nat.succ_le_of_lt i.isLt))).eval x := by
    intro i
    ext x
    exact (eval_wronskianPoly (prefixFn explicitTriple (Nat.succ_le_of_lt i.isLt)) x).symm
  rw [hlhs] at hinst
  simp_rw [hrhs] at hinst
  have hlt := explicit_counterexample.2.2.2.2.2.2.2.2.2
  omega

/-- **Direct Refutation over `ℝ[X]`** using `Polynomial.roots.toFinset.card` and `wronskianPoly`. -/
theorem not_kpt_section6_open_question_polynomial :
    ¬ (∀ (k : ℕ), 1 ≤ k →
        ∀ (f : Fin k → Polynomial ℝ) (c : Fin k → ℝ),
          (∀ v, c v ≠ 0) →
          (∑ v : Fin k, C (c v) * f v).roots.toFinset.card ≤
            (k - 1) + ∑ i : Fin k,
              (wronskianPoly (prefixFn f (Nat.succ_le_of_lt i.isLt))).roots.toFinset.card) := by
  intro hconj
  have hinst := hconj 3 (by omega) (familyTriple 5 6) (fun _ => 1) (fun _ => one_ne_zero)
  have hlhs : (∑ v : Fin 3, C (1 : ℝ) * familyTriple 5 6 v) = ∑ v : Fin 3, familyTriple 5 6 v := by
    simp
  rw [hlhs] at hinst
  have hfam := family_counterexample explicit_params_valid.1 explicit_params_valid.2.1
    explicit_params_valid.2.2
  have hlt := hfam.2.2.2.2.2.2.2.2.2.2.2
  omega

#print axioms eval_wronskianPoly
#print axioms family_counterexample
#print axioms explicit_counterexample
#print axioms not_kpt_section6_open_question
#print axioms not_kpt_section6_open_question_polynomial

end OpenMath.KptWronskianRoots
