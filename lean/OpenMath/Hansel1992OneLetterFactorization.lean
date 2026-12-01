import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Data.Finset.Card
import Mathlib.RingTheory.Polynomial.Cyclotomic.Roots
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Hansel–Krob (1992) / De Felice (2012/2013): Refutation of the One-Letter Factorization Question

100% unconditional Lean 4 formalization of the refutation in
`targets/hansel-1992-one-letter-factorization/COUNTEREXAMPLE.md`, resolving the 34-year-old
open question/conjecture from:

> D. Krob and G. Hansel, in V. Bruyère (Ed.), *"Research topics in the theory of codes"*,
> *Bull. EATCS* **48** (1992), 412–424; quoted verbatim in C. De Felice,
> `arXiv:1205.2310v2` (`main.tex` L151–169, L811–815, L2008–2011) /
> *Acta Informatica* **50** (2013), 381–402.

## Main Results Formalized Unconditionally in `Polynomial ℤ`
1. **Definitions & Equivalence (Section 1):** `HasZeroOneCoeffs`, `geomSum n = ∑_{i=0}^n X^i`,
   `IsOneLetterCodeFactorization N P S` (`P * (X - 1) * S = X^N - 1`), `IsPositiveFactorization`,
   and `oneLetterCodeFactorization_iff_geomSum`.
2. **Minimal Counterexample at `n = 11`, `N = 12` (Section 2):**
   `P11 = 1 + X^2 + X^3 + X^5`, `Q11 = 1 + X - X^3 + X^5 + X^6` satisfy `HasZeroOneCoeffs P11`,
   `P11 * Q11 = geomSum 11`, `Q11 * (X - 1) * P11 = X^12 - 1`, `Q11.coeff 3 = -1`,
   `¬ HasZeroOneCoeffs Q11`, and `¬ IsPositiveFactorization Q11 P11`, directly refuting both
   the polynomial formulation (`L2008–2011`) and the one-letter maximal code factorization
   conjecture (`L166–169`, `L811–815`). Also includes exact Mathlib `Polynomial.cyclotomic`
   factorizations (`P11 = Φ_2 Φ_4 Φ_6`, `Q11 = Φ_3 Φ_12`) and the `ℤ/12ℤ` Hajós tiling identity.
3. **Exact Minimality for ALL `0 ≤ n ≤ 10` & Uniqueness at `n = 11` (Section 3):**
   Using binary bitmask recovery via evaluation at `X = 2` (`mask ∣ 2^(n+1) - 1`) and exact
   back-substitution, proves unconditionally that:
   - for EVERY `n ≤ 10` and ALL `P, Q ∈ ℤ[X]`, `P * Q = geomSum n → HasZeroOneCoeffs P → HasZeroOneCoeffs Q`;
   - at `n = 11`, `(P11, Q11)` is the UNIQUE counterexample (`P * Q = geomSum 11 → HasZeroOneCoeffs P → ¬ HasZeroOneCoeffs Q → P = P11 ∧ Q = Q11`).
4. **Infinite Counterexample Family for ALL `m ≥ 1` (`n = 12m - 1`, Section 4):**
   `Pm m = P11` and `Qm m = Q11 * ∑_{j=0}^{m-1} X^(12j)` satisfy `HasZeroOneCoeffs (Pm m)`,
   `Pm m * Qm m = geomSum (12 * m - 1)`, `IsOneLetterCodeFactorization (12 * m) (Qm m) (Pm m)`,
   `(Qm m).coeff (12 * j + 3) = -1` for every `j < m`, `¬ HasZeroOneCoeffs (Qm m)`, and
   `¬ IsPositiveFactorization (Qm m) (Pm m)`.
5. **Anti-Vacuity Sanity Checks & Axiom Audit (Section 5):** Concrete positive factorization check
   and `#print axioms` on every main theorem verifying strictly `[propext, Classical.choice, Quot.sound]`.
-/

namespace OpenMath.Hansel1992OneLetterFactorization

open Polynomial

/-! ## Section 1: Exact Problem Definitions and Equivalence -/

section Definitions

/-- A polynomial `f ∈ ℤ[X]` has `{0, 1}` coefficients (`main.tex` L153–156, L2010). -/
def HasZeroOneCoeffs (f : Polynomial ℤ) : Prop :=
  ∀ k : ℕ, f.coeff k = 0 ∨ f.coeff k = 1

/-- Geometric sum `1 + X + X^2 + … + X^n ∈ ℤ[X]` (`main.tex` L2009). -/
noncomputable def geomSum (n : ℕ) : Polynomial ℤ :=
  ∑ i ∈ Finset.range (n + 1), (X : Polynomial ℤ) ^ i

/-- One-letter maximal code factorization of `C = {a^N}` (`main.tex` L151–153):
`C - 1 = a^N - 1 = P(a - 1)S`. -/
def IsOneLetterCodeFactorization (N : ℕ) (P S : Polynomial ℤ) : Prop :=
  P * (X - 1) * S = X ^ N - 1

/-- Positive factorization (`main.tex` L153–156): `P, S` or `-P, -S` have `{0, 1}` coefficients. -/
def IsPositiveFactorization (P S : Polynomial ℤ) : Prop :=
  (HasZeroOneCoeffs P ∧ HasZeroOneCoeffs S) ∨
  (HasZeroOneCoeffs (-P) ∧ HasZeroOneCoeffs (-S))

private lemma poly_finset_sum_coeff {ι : Type} (s : Finset ι) (f : ι → Polynomial ℤ) (k : ℕ) :
    (∑ i ∈ s, f i).coeff k = ∑ i ∈ s, (f i).coeff k := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, Polynomial.coeff_add, ih]

lemma geomSum_coeff (n k : ℕ) : (geomSum n).coeff k = if k ≤ n then 1 else 0 := by
  rw [geomSum, poly_finset_sum_coeff]
  by_cases hk : k ≤ n
  · have hmem : k ∈ Finset.range (n + 1) := Finset.mem_range.mpr (by omega)
    rw [Finset.sum_eq_single k]
    · simp [Polynomial.coeff_X_pow, hk]
    · intro b _ hb; simp [Polynomial.coeff_X_pow, Ne.symm hb]
    · intro habs; exact absurd hmem habs
  · have hsum0 : (∑ x ∈ Finset.range (n + 1), ((X : Polynomial ℤ) ^ x).coeff k) = 0 := by
      apply Finset.sum_eq_zero
      intro b hb
      have hblt : b < n + 1 := Finset.mem_range.mp hb
      have hne : k ≠ b := by omega
      simp [Polynomial.coeff_X_pow, hne]
    rw [hsum0]
    simp only [hk, ↓reduceIte]

lemma geomSum_ne_zero (n : ℕ) : geomSum n ≠ 0 := by
  intro h0
  have h := congrArg (fun f : Polynomial ℤ => f.coeff 0) h0
  simp [geomSum_coeff] at h

lemma geomSum_natDegree (n : ℕ) : (geomSum n).natDegree = n := by
  apply le_antisymm
  · rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
    intro k hk
    rw [geomSum_coeff]
    have : ¬ (k ≤ n) := by omega
    simp [this]
  · apply Polynomial.le_natDegree_of_ne_zero
    rw [geomSum_coeff]
    simp

lemma geomSum_mul_X_sub_one (n : ℕ) :
    geomSum n * ((X : Polynomial ℤ) - 1) = X ^ (n + 1) - 1 := by
  induction n with
  | zero =>
    unfold geomSum
    simp
  | succ k ih =>
    have hsplit : geomSum (k + 1) = geomSum k + X ^ (k + 1) := by
      unfold geomSum
      rw [Finset.sum_range_succ]
    rw [hsplit, add_mul, ih]
    ring

lemma geomSum_eval_two (n : ℕ) : (geomSum n).eval 2 = (2 : ℤ) ^ (n + 1) - 1 := by
  have h := congrArg (Polynomial.eval (2 : ℤ)) (geomSum_mul_X_sub_one n)
  simp only [Polynomial.eval_mul, Polynomial.eval_sub, Polynomial.eval_X, Polynomial.eval_one,
    Polynomial.eval_pow] at h
  linarith

private lemma poly_ne_zero_of_eval_two_ne_zero {f : Polynomial ℤ} (h : f.eval 2 ≠ 0) : f ≠ 0 := by
  intro h0
  apply h
  rw [h0, Polynomial.eval_zero]

/-- Exact equivalence between one-letter maximal code factorizations of `C = {a^N}` (`N ≥ 1`)
and polynomial factorizations of `1 + a + … + a^{N-1}` (`main.tex` L151–153). -/
theorem oneLetterCodeFactorization_iff_geomSum (N : ℕ) (hN : 1 ≤ N) (P S : Polynomial ℤ) :
    IsOneLetterCodeFactorization N P S ↔ P * S = geomSum (N - 1) := by
  unfold IsOneLetterCodeFactorization
  have hXsub : (X : Polynomial ℤ) - 1 ≠ 0 :=
    poly_ne_zero_of_eval_two_ne_zero (by simp)
  have hgeom : X ^ N - 1 = geomSum (N - 1) * ((X : Polynomial ℤ) - 1) := by
    have h := geomSum_mul_X_sub_one (N - 1)
    have hN1 : N - 1 + 1 = N := by omega
    rw [hN1] at h
    exact h.symm
  constructor
  · intro h
    apply mul_right_cancel₀ hXsub
    calc P * S * (X - 1) = P * (X - 1) * S := by ring
      _ = X ^ N - 1 := h
      _ = geomSum (N - 1) * (X - 1) := hgeom
  · intro h
    calc P * (X - 1) * S = P * S * (X - 1) := by ring
      _ = geomSum (N - 1) * (X - 1) := by rw [h]
      _ = X ^ N - 1 := hgeom.symm

end Definitions

/-! ## Section 2: Minimal Counterexample (`n = 11`, `N = 12`), Cyclotomics & Hajós Tiling -/

section MinimalCounterexample

/-- Minimal counterexample divisor `P(a) = 1 + a^2 + a^3 + a^5 ∈ {0, 1}[a]`. -/
noncomputable def P11 : Polynomial ℤ :=
  1 + X ^ 2 + X ^ 3 + X ^ 5

/-- Minimal counterexample cofactor `Q(a) = 1 + a - a^3 + a^5 + a^6 ∈ ℤ[a]` (`[a^3]Q = -1`). -/
noncomputable def Q11 : Polynomial ℤ :=
  1 + X - X ^ 3 + X ^ 5 + X ^ 6

lemma P11_coeff (k : ℕ) :
    P11.coeff k =
      (if k = 0 then 1 else 0) + (if k = 2 then 1 else 0) +
      (if k = 3 then 1 else 0) + (if k = 5 then 1 else 0) := by
  unfold P11
  simp only [Polynomial.coeff_add, Polynomial.coeff_one, Polynomial.coeff_X_pow]

lemma Q11_coeff (k : ℕ) :
    Q11.coeff k =
      (if k = 0 then 1 else 0) + (if k = 1 then 1 else 0) -
      (if k = 3 then 1 else 0) + (if k = 5 then 1 else 0) +
      (if k = 6 then 1 else 0) := by
  unfold Q11
  simp only [Polynomial.coeff_add, Polynomial.coeff_sub, Polynomial.coeff_one, Polynomial.coeff_X,
    Polynomial.coeff_X_pow]
  by_cases h1 : k = 1
  · subst h1; simp
  · have h1' : 1 ≠ k := Ne.symm h1
    simp [h1, h1']

theorem P11_zero_one : HasZeroOneCoeffs P11 := by
  intro k
  rw [P11_coeff]
  by_cases h0 : k = 0 <;> by_cases h2 : k = 2 <;> by_cases h3 : k = 3 <;> by_cases h5 : k = 5 <;>
    simp [h0, h2, h3, h5]

lemma Q11_coeff_zero : Q11.coeff 0 = 1 := by
  rw [Q11_coeff]; norm_num

lemma Q11_coeff_three : Q11.coeff 3 = -1 := by
  rw [Q11_coeff]; norm_num

lemma Q11_coeff_gt_six {k : ℕ} (hk : 6 < k) : Q11.coeff k = 0 := by
  rw [Q11_coeff]
  have h0 : k ≠ 0 := by omega
  have h1 : k ≠ 1 := by omega
  have h3 : k ≠ 3 := by omega
  have h5 : k ≠ 5 := by omega
  have h6 : k ≠ 6 := by omega
  simp [h0, h1, h3, h5, h6]

theorem Q11_not_zero_one : ¬ HasZeroOneCoeffs Q11 := by
  intro h
  have h3 := h 3
  rw [Q11_coeff_three] at h3
  omega

theorem neg_Q11_not_zero_one : ¬ HasZeroOneCoeffs (-Q11) := by
  intro h
  have h0 := h 0
  rw [Polynomial.coeff_neg, Q11_coeff_zero] at h0
  omega

theorem P11_mul_Q11 : P11 * Q11 = geomSum 11 := by
  unfold P11 Q11 geomSum
  simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, zero_add]
  ring

theorem P11_code_factorization_12 :
    IsOneLetterCodeFactorization 12 Q11 P11 ∧
    HasZeroOneCoeffs P11 ∧
    ¬ IsPositiveFactorization Q11 P11 := by
  refine ⟨?_, P11_zero_one, ?_⟩
  · rw [oneLetterCodeFactorization_iff_geomSum 12 (by omega)]
    rw [mul_comm]
    exact P11_mul_Q11
  · rintro (⟨hQ, _⟩ | ⟨hnQ, _⟩)
    · exact Q11_not_zero_one hQ
    · exact neg_Q11_not_zero_one hnQ

/-- **Main Refutation 1 (`arXiv:1205.2310v2`, `main.tex` L2008–2011):**
Refutes the Hansel–Krob polynomial question: there exist `n ∈ ℕ` and `P, Q ∈ ℤ[X]` with
`P * Q = 1 + X + … + X^n` and `P ∈ {0, 1}[X]`, yet `Q ∉ {0, 1}[X]`. -/
theorem refute_hansel_krob_polynomial :
    ¬ (∀ (n : ℕ) (P Q : Polynomial ℤ),
        P * Q = geomSum n → HasZeroOneCoeffs P → HasZeroOneCoeffs Q) := by
  intro h
  exact Q11_not_zero_one (h 11 P11 Q11 P11_mul_Q11 P11_zero_one)

/-- **Main Refutation 2 (`arXiv:1205.2310v2`, `main.tex` L166–169 & L811–815):**
Refutes the Hansel–Krob one-letter maximal code factorization conjecture: there exists a
factorization `(P_code, S_code)` of `C = {a^12}` with `S_code ∈ {0, 1}[a]` that is NOT positive. -/
theorem refute_hansel_krob_code_factorization :
    ¬ (∀ (N : ℕ) (P S : Polynomial ℤ), 1 ≤ N →
        IsOneLetterCodeFactorization N P S → HasZeroOneCoeffs S → IsPositiveFactorization P S) := by
  intro h
  exact P11_code_factorization_12.2.2
    (h 12 Q11 P11 (by omega) P11_code_factorization_12.1 P11_code_factorization_12.2.1)

-- Explicit Mathlib `Polynomial.cyclotomic` identities for `d ∈ {1, 2, 3, 4, 6, 12}`!
lemma cyclotomic_1_int : Polynomial.cyclotomic 1 ℤ = X - 1 := by
  have h := Polynomial.prod_cyclotomic_eq_X_pow_sub_one (by decide : 0 < 1) ℤ
  have hd : Nat.divisors 1 = {1} := by decide
  rw [hd, Finset.prod_singleton] at h
  simp [h]

lemma cyclotomic_2_int : Polynomial.cyclotomic 2 ℤ = X + 1 := by
  have h := Polynomial.prod_cyclotomic_eq_X_pow_sub_one (by decide : 0 < 2) ℤ
  have hd : Nat.divisors 2 = {1, 2} := by decide
  rw [hd, Finset.prod_pair (by decide), cyclotomic_1_int] at h
  have hne : (X : Polynomial ℤ) - 1 ≠ 0 := poly_ne_zero_of_eval_two_ne_zero (by simp)
  apply mul_left_cancel₀ hne
  rw [h]; ring

lemma cyclotomic_3_int : Polynomial.cyclotomic 3 ℤ = 1 + X + X ^ 2 := by
  have h := Polynomial.prod_cyclotomic_eq_X_pow_sub_one (by decide : 0 < 3) ℤ
  have hd : Nat.divisors 3 = {1, 3} := by decide
  rw [hd, Finset.prod_pair (by decide), cyclotomic_1_int] at h
  have hne : (X : Polynomial ℤ) - 1 ≠ 0 := poly_ne_zero_of_eval_two_ne_zero (by simp)
  apply mul_left_cancel₀ hne
  rw [h]; ring

lemma cyclotomic_4_int : Polynomial.cyclotomic 4 ℤ = 1 + X ^ 2 := by
  have h := Polynomial.prod_cyclotomic_eq_X_pow_sub_one (by decide : 0 < 4) ℤ
  have hd : Nat.divisors 4 = {1, 2, 4} := by decide
  rw [hd, Finset.prod_insert (by decide), Finset.prod_pair (by decide),
    cyclotomic_1_int, cyclotomic_2_int] at h
  have hne : ((X : Polynomial ℤ) - 1) * (X + 1) ≠ 0 :=
    poly_ne_zero_of_eval_two_ne_zero (by simp)
  apply mul_left_cancel₀ hne
  rw [mul_assoc, h]; ring

lemma cyclotomic_6_int : Polynomial.cyclotomic 6 ℤ = 1 - X + X ^ 2 := by
  have h := Polynomial.prod_cyclotomic_eq_X_pow_sub_one (by decide : 0 < 6) ℤ
  have hd : Nat.divisors 6 = {1, 2, 3, 6} := by decide
  rw [hd, Finset.prod_insert (by decide), Finset.prod_insert (by decide),
    Finset.prod_pair (by decide), cyclotomic_1_int, cyclotomic_2_int, cyclotomic_3_int] at h
  have hne : ((X : Polynomial ℤ) - 1) * (X + 1) * (1 + X + X ^ 2) ≠ 0 :=
    poly_ne_zero_of_eval_two_ne_zero (by simp)
  apply mul_left_cancel₀ hne
  calc ((X : Polynomial ℤ) - 1) * (X + 1) * (1 + X + X ^ 2) * Polynomial.cyclotomic 6 ℤ
      = (X - 1) * ((X + 1) * ((1 + X + X ^ 2) * Polynomial.cyclotomic 6 ℤ)) := by ring
    _ = X ^ 6 - 1 := h
    _ = ((X : Polynomial ℤ) - 1) * (X + 1) * (1 + X + X ^ 2) * (1 - X + X ^ 2) := by ring

lemma cyclotomic_12_int : Polynomial.cyclotomic 12 ℤ = 1 - X ^ 2 + X ^ 4 := by
  have h := Polynomial.prod_cyclotomic_eq_X_pow_sub_one (by decide : 0 < 12) ℤ
  have hd : Nat.divisors 12 = {1, 2, 3, 4, 6, 12} := by decide
  rw [hd, Finset.prod_insert (by decide), Finset.prod_insert (by decide),
    Finset.prod_insert (by decide), Finset.prod_insert (by decide),
    Finset.prod_pair (by decide),
    cyclotomic_1_int, cyclotomic_2_int, cyclotomic_3_int, cyclotomic_4_int, cyclotomic_6_int] at h
  have hne : ((X : Polynomial ℤ) - 1) * (X + 1) * (1 + X + X ^ 2) * (1 + X ^ 2) * (1 - X + X ^ 2) ≠ 0 :=
    poly_ne_zero_of_eval_two_ne_zero (by simp)
  apply mul_left_cancel₀ hne
  calc ((X : Polynomial ℤ) - 1) * (X + 1) * (1 + X + X ^ 2) * (1 + X ^ 2) * (1 - X + X ^ 2) *
        Polynomial.cyclotomic 12 ℤ
      = (X - 1) * ((X + 1) * ((1 + X + X ^ 2) * ((1 + X ^ 2) * ((1 - X + X ^ 2) *
          Polynomial.cyclotomic 12 ℤ)))) := by ring
    _ = X ^ 12 - 1 := h
    _ = ((X : Polynomial ℤ) - 1) * (X + 1) * (1 + X + X ^ 2) * (1 + X ^ 2) * (1 - X + X ^ 2) *
        (1 - X ^ 2 + X ^ 4) := by ring

/-- Exact cyclotomic factorization (`COUNTEREXAMPLE.md` §1):
`P11 = Φ_2 Φ_4 Φ_6` and `Q11 = Φ_3 Φ_12`. -/
theorem P11_Q11_cyclotomic_factorization :
    P11 = Polynomial.cyclotomic 2 ℤ * Polynomial.cyclotomic 4 ℤ * Polynomial.cyclotomic 6 ℤ ∧
    Q11 = Polynomial.cyclotomic 3 ℤ * Polynomial.cyclotomic 12 ℤ := by
  rw [cyclotomic_2_int, cyclotomic_4_int, cyclotomic_6_int, cyclotomic_3_int, cyclotomic_12_int]
  unfold P11 Q11
  constructor <;> ring

/-- Non-Krasner Hajós tiling of `ℤ/12ℤ` (`COUNTEREXAMPLE.md` §2):
`I = {0, 2, 3, 5}`, `T = {0, 4, 8}` tile `ℤ/12ℤ` uniquely and satisfy
`P11 * (1 + X^4 + X^8) - geomSum 11 = X * (X^12 - 1)`. -/
theorem P11_hajos_tiling_Z12 :
    (∀ r : Fin 12, ∃! p : Fin 4 × Fin 3,
      (([0, 2, 3, 5][p.1.1]'(p.1.2)) + ([0, 4, 8][p.2.1]'(p.2.2))) % 12 = r.1) ∧
    P11 * (1 + X ^ 4 + X ^ 8) - geomSum 11 = X * (X ^ 12 - 1) := by
  refine ⟨?_, ?_⟩
  · have h : ∀ r : Fin 12, ∃ p : Fin 4 × Fin 3,
        (([0, 2, 3, 5][p.1.1]'(p.1.2)) + ([0, 4, 8][p.2.1]'(p.2.2))) % 12 = r.1 ∧
        ∀ q : Fin 4 × Fin 3,
          (([0, 2, 3, 5][q.1.1]'(q.1.2)) + ([0, 4, 8][q.2.1]'(q.2.2))) % 12 = r.1 → q = p := by
      decide
    exact h
  · unfold P11 geomSum
    simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, zero_add]
    ring

end MinimalCounterexample

/-! ## Section 3: Exact Minimality for ALL `0 ≤ n ≤ 10` & Uniqueness at `n = 11` -/

section MinimalityAndUniqueness

/-- Binary integer encoded by `f : ℕ → Bool` on coordinates `0, …, N - 1`. -/
private def bitsNat (N : ℕ) (f : ℕ → Bool) : ℕ :=
  ∑ i ∈ Finset.range N, if f i then 2 ^ i else 0

private lemma bitsNat_lt (N : ℕ) (f : ℕ → Bool) : bitsNat N f < 2 ^ N := by
  induction N with
  | zero => simp [bitsNat]
  | succ k ih =>
    unfold bitsNat at ih ⊢
    rw [Finset.sum_range_succ, pow_succ]
    cases f k <;> simp <;> omega

private lemma bitsNat_bit (N : ℕ) (f : ℕ → Bool) (i : ℕ) (hi : i < N) :
    (bitsNat N f / 2 ^ i) % 2 = if f i then 1 else 0 := by
  induction N with
  | zero => omega
  | succ k ih =>
    have hstep : bitsNat (k + 1) f = bitsNat k f + if f k then 2 ^ k else 0 := by
      unfold bitsNat; rw [Finset.sum_range_succ]
    rw [hstep]
    by_cases hik : i = k
    · subst hik
      have hlt : bitsNat i f < 2 ^ i := bitsNat_lt i f
      have hpos : 0 < 2 ^ i := Nat.pow_pos (by decide)
      cases hfk : f i
      · simp only [Bool.false_eq_true, ↓reduceIte, add_zero]
        rw [Nat.div_eq_of_lt hlt]
      · simp only [↓reduceIte]
        rw [Nat.add_div_right _ hpos, Nat.div_eq_of_lt hlt]
    · have hilt : i < k := by omega
      cases hfk : f k
      · simp only [Bool.false_eq_true, ↓reduceIte, add_zero]
        exact ih hilt
      · simp only [↓reduceIte]
        have hpos : 0 < 2 ^ i := Nat.pow_pos (by decide)
        have hpow : 2 ^ k = 2 ^ i * (2 * 2 ^ (k - 1 - i)) := by
          have hk_eq : k = i + (1 + (k - 1 - i)) := by omega
          conv_lhs => rw [hk_eq]
          rw [pow_add, pow_add, pow_one]
        rw [hpow, Nat.add_mul_div_left _ _ hpos, Nat.add_mul_mod_self_left]
        exact ih hilt

/-- `i`-th binary digit of `m` as an integer in `{0, 1}`. -/
private def bitOfMask (m i : ℕ) : ℤ :=
  if (m / 2 ^ i) % 2 = 1 then 1 else 0

/-- Reconstruct the `{0, 1}`-polynomial of degree `≤ n` with bitmask `m`. -/
private noncomputable def polyOfMask (n m : ℕ) : Polynomial ℤ :=
  ∑ i ∈ Finset.range (n + 1), Polynomial.C (bitOfMask m i) * (X : Polynomial ℤ) ^ i

private lemma polyOfMask_coeff (n m k : ℕ) :
    (polyOfMask n m).coeff k = if k ≤ n then bitOfMask m k else 0 := by
  rw [polyOfMask, poly_finset_sum_coeff]
  by_cases hk : k ≤ n
  · have hmem : k ∈ Finset.range (n + 1) := Finset.mem_range.mpr (by omega)
    rw [Finset.sum_eq_single k]
    · simp [hk]
    · intro b _ hb; simp [Ne.symm hb]
    · intro habs; exact absurd hmem habs
  · have hsum0 : (∑ x ∈ Finset.range (n + 1), (Polynomial.C (bitOfMask m x) * (X : Polynomial ℤ) ^ x).coeff k) = 0 := by
      apply Finset.sum_eq_zero
      intro b hb
      have hblt : b < n + 1 := Finset.mem_range.mp hb
      have hne : k ≠ b := by omega
      simp [hne]
    rw [hsum0]
    simp only [hk, ↓reduceIte]

/-- Key structural reduction: any `{0, 1}`-divisor `P` of `geomSum n` has `P(0) = 1`,
`deg P, deg Q ≤ n`, bitmask `m := P(2)` dividing `2^(n+1) - 1`, and `P = polyOfMask n m`. -/
private lemma eq_polyOfMask_of_dvd_geomSum (n : ℕ) (P Q : Polynomial ℤ)
    (hPQ : P * Q = geomSum n) (hP01 : HasZeroOneCoeffs P) :
    P.coeff 0 = 1 ∧ P.natDegree ≤ n ∧ Q.natDegree ≤ n ∧
    ∃ m : ℕ, m ∣ (2 ^ (n + 1) - 1) ∧ P = polyOfMask n m := by
  have hPne : P ≠ 0 := fun h0 => geomSum_ne_zero n (by rw [← hPQ, h0, zero_mul])
  have hQne : Q ≠ 0 := fun h0 => geomSum_ne_zero n (by rw [← hPQ, h0, mul_zero])
  have h0mul : P.coeff 0 * Q.coeff 0 = 1 := by
    have h := congrArg (fun f : Polynomial ℤ => f.coeff 0) hPQ
    rw [Polynomial.mul_coeff_zero, geomSum_coeff] at h
    simpa using h
  have hP0 : P.coeff 0 = 1 := by
    rcases hP01 0 with h0 | h1
    · rw [h0, zero_mul] at h0mul; omega
    · exact h1
  have hdeg : P.natDegree + Q.natDegree = n := by
    rw [← Polynomial.natDegree_mul hPne hQne, hPQ, geomSum_natDegree]
  have hPdeg : P.natDegree ≤ n := by omega
  have hQdeg : Q.natDegree ≤ n := by omega
  let m : ℕ := bitsNat (n + 1) (fun i => decide (P.coeff i = 1))
  have hPeval : P.eval 2 = (m : ℤ) := by
    rw [Polynomial.eval_eq_sum_range' (by omega : P.natDegree < n + 1)]
    unfold m bitsNat
    rw [Nat.cast_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rcases hP01 i with h0 | h1
    · simp [h0]
    · simp [h1]
  have hdvd : m ∣ (2 ^ (n + 1) - 1) := by
    have hev := congrArg (Polynomial.eval (2 : ℤ)) hPQ
    rw [Polynomial.eval_mul, hPeval, geomSum_eval_two] at hev
    have hge1 : 1 ≤ 2 ^ (n + 1) := Nat.one_le_pow _ _ (by decide)
    have hcast : ((2 ^ (n + 1) - 1 : ℕ) : ℤ) = (2 : ℤ) ^ (n + 1) - 1 := by
      rw [Nat.cast_sub hge1]; norm_cast
    have hdvdZ : (m : ℤ) ∣ ((2 ^ (n + 1) - 1 : ℕ) : ℤ) := ⟨Q.eval 2, by rw [hcast, ← hev]⟩
    exact Int.ofNat_dvd.mp hdvdZ
  have hPeq : P = polyOfMask n m := by
    ext k
    rw [polyOfMask_coeff]
    by_cases hk : k ≤ n
    · simp only [hk, ↓reduceIte, bitOfMask]
      have hbit := bitsNat_bit (n + 1) (fun i => decide (P.coeff i = 1)) k (by omega)
      change (m / 2 ^ k) % 2 = if decide (P.coeff k = 1) then 1 else 0 at hbit
      rw [hbit]
      rcases hP01 k with h0 | h1
      · simp [h0]
      · simp [h1]
    · simp only [hk, ↓reduceIte]
      exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
  exact ⟨hP0, hPdeg, hQdeg, m, hdvd, hPeq⟩

/-- Exact back-substitution table `[q_0, q_1, …, q_{len-1}]` solving `P * Q = geomSum n`
when `P(0) = 1` (pure structural recursion on `len` for instant kernel reduction). -/
private def qTableAux (m : ℕ) : ℕ → List ℤ
  | 0 => []
  | k + 1 =>
    let prev := qTableAux m k
    let s : ℤ := (List.range k).foldl (fun acc j => acc + bitOfMask m (k - j) * prev.getD j 0) 0
    prev ++ [1 - s]

private lemma qTableAux_length (m len : ℕ) : (qTableAux m len).length = len := by
  induction len with
  | zero => rfl
  | succ k ih => simp [qTableAux, ih]

private lemma foldl_add_eq_sum_range (k : ℕ) (f : ℕ → ℤ) (init : ℤ) :
    (List.range k).foldl (fun acc j => acc + f j) init = init + ∑ j ∈ Finset.range k, f j := by
  induction k generalizing init with
  | zero => simp
  | succ r ih =>
    rw [List.range_succ, List.foldl_append, ih, List.foldl_cons, List.foldl_nil,
      Finset.sum_range_succ]
    ring

private lemma getD_append_left {α : Type} (l₁ l₂ : List α) (j : ℕ) (d : α) (hj : j < l₁.length) :
    (l₁ ++ l₂).getD j d = l₁.getD j d := by
  simp [List.getD, List.getElem?_append_left hj]

private lemma getD_append_eq {α : Type} (l₁ : List α) (x d : α) :
    (l₁ ++ [x]).getD l₁.length d = x := by
  simp [List.getD]

/-- Soundness of back-substitution: whenever `P * Q = geomSum n` with `P = polyOfMask n m`
and `P.coeff 0 = 1`, every coefficient `Q.coeff j` (`j < len ≤ n + 1`) equals `(qTableAux m len).getD j 0`. -/
private lemma Q_coeff_eq_qTableAux (n m : ℕ) (P Q : Polynomial ℤ)
    (hPQ : P * Q = geomSum n) (hPeq : P = polyOfMask n m) (hP0 : P.coeff 0 = 1) :
    ∀ len ≤ n + 1, ∀ j < len, Q.coeff j = (qTableAux m len).getD j 0 := by
  intro len
  induction len with
  | zero => intro _ j hj; omega
  | succ k ih =>
    intro hklen j hj
    have ih' := ih (by omega)
    change Q.coeff j = (qTableAux m k ++ [1 - (List.range k).foldl
      (fun acc r => acc + bitOfMask m (k - r) * (qTableAux m k).getD r 0) 0]).getD j 0
    by_cases hjk : j < k
    · rw [getD_append_left _ _ _ _ (by rw [qTableAux_length]; exact hjk)]
      exact ih' j hjk
    · have hjEq : j = k := by omega
      rw [hjEq]
      have hget := getD_append_eq (qTableAux m k)
        (1 - (List.range k).foldl (fun acc r => acc + bitOfMask m (k - r) * (qTableAux m k).getD r 0) 0) 0
      rw [qTableAux_length] at hget
      rw [hget]
      rw [foldl_add_eq_sum_range, zero_add]
      have hmul := congrArg (fun f : Polynomial ℤ => f.coeff k) hPQ
      rw [Polynomial.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => P.coeff a * Q.coeff b),
        geomSum_coeff] at hmul
      have hkle : k ≤ n := by omega
      simp only [hkle, ↓reduceIte] at hmul
      -- Reindex `∑ i ∈ range (k + 1), P.coeff i * Q.coeff (k - i)` as `∑ r ∈ range (k + 1), P.coeff (k - r) * Q.coeff r`!
      have hswap : (∑ i ∈ Finset.range (k + 1), P.coeff i * Q.coeff (k - i)) =
          ∑ r ∈ Finset.range (k + 1), P.coeff (k - r) * Q.coeff r := by
        rw [← Finset.sum_range_reflect (fun r => P.coeff (k - r) * Q.coeff r) (k + 1)]
        refine Finset.sum_congr rfl fun i hi => ?_
        have hilt : i < k + 1 := Finset.mem_range.mp hi
        have h1 : k + 1 - 1 - i = k - i := by omega
        have h2 : k - (k - i) = i := by omega
        rw [h1, h2]
      rw [hswap, Finset.sum_range_succ, Nat.sub_self, hP0, one_mul] at hmul
      have hsum_eq : (∑ r ∈ Finset.range k, P.coeff (k - r) * Q.coeff r) =
          ∑ r ∈ Finset.range k, bitOfMask m (k - r) * (qTableAux m k).getD r 0 := by
        refine Finset.sum_congr rfl fun r hr => ?_
        have hrlt : r < k := Finset.mem_range.mp hr
        rw [ih' r hrlt, hPeq, polyOfMask_coeff]
        have hle : k - r ≤ n := by omega
        simp [hle]
      rw [hsum_eq] at hmul
      linarith

/-- Computable product check for `polyOfMask n m` against `qTableAux m (n + 1)` on degree `r`. -/
private def prodCoeffCheck (n m : ℕ) (qTab : List ℤ) (r : ℕ) : ℤ :=
  (List.range (r + 1)).foldl
    (fun acc j => acc + (if j ≤ n then bitOfMask m j else 0) * qTab.getD (r - j) 0) 0

/-- Computable test: either `m` does NOT yield a valid exact quotient `Q` for `geomSum n`,
or every coefficient of `Q` lies in `{0, 1}`. -/
private def checkDivisor (n m : ℕ) : Bool :=
  let qTab := qTableAux m (n + 1)
  let divides := (List.range (2 * n + 1)).all (fun r =>
    prodCoeffCheck n m qTab r == (if r ≤ n then 1 else 0))
  let qIs01 := qTab.all (fun c => c == 0 || c == 1)
  (!divides) || qIs01

/-- Soundness of `checkDivisor`: if `checkDivisor n m = true`, then any genuine factorization
`P * Q = geomSum n` with `P = polyOfMask n m`, `P(0) = 1`, `deg Q ≤ n` MUST have `HasZeroOneCoeffs Q`. -/
private lemma hasZeroOneCoeffs_of_checkDivisor (n m : ℕ) (P Q : Polynomial ℤ)
    (hPQ : P * Q = geomSum n) (hPeq : P = polyOfMask n m) (hP0 : P.coeff 0 = 1)
    (hQdeg : Q.natDegree ≤ n) (hchk : checkDivisor n m = true) :
    HasZeroOneCoeffs Q := by
  have hQtab := Q_coeff_eq_qTableAux n m P Q hPQ hPeq hP0 (n + 1) le_rfl
  -- First show `divides = true`!
  have hdiv : (List.range (2 * n + 1)).all (fun r =>
      prodCoeffCheck n m (qTableAux m (n + 1)) r == (if r ≤ n then 1 else 0)) = true := by
    rw [List.all_eq_true]
    intro r hr
    rw [beq_iff_eq]
    unfold prodCoeffCheck
    rw [foldl_add_eq_sum_range, zero_add]
    have hmul := congrArg (fun f : Polynomial ℤ => f.coeff r) hPQ
    rw [Polynomial.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => P.coeff a * Q.coeff b),
      geomSum_coeff] at hmul
    rw [← hmul]
    refine Finset.sum_congr rfl fun j hj => ?_
    rw [hPeq, polyOfMask_coeff]
    congr 1
    by_cases hsub : r - j ≤ n
    · exact (hQtab (r - j) (by omega)).symm
    · have hQ0 : Q.coeff (r - j) = 0 := Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
      have hget : (qTableAux m (n + 1)).getD (r - j) 0 = 0 := by
        simp only [List.getD]
        rw [List.getElem?_eq_none (by rw [qTableAux_length]; omega)]
        rfl
      rw [hQ0, hget]
  -- Extract `qIs01 = true` from `hchk` and `hdiv`!
  have hq01 : (qTableAux m (n + 1)).all (fun c => c == 0 || c == 1) = true := by
    unfold checkDivisor at hchk
    dsimp only at hchk
    rw [hdiv] at hchk
    simpa using hchk
  rw [List.all_eq_true] at hq01
  intro k
  by_cases hk : k ≤ n
  · rw [hQtab k (by omega)]
    have hklen : k < (qTableAux m (n + 1)).length := by rw [qTableAux_length]; omega
    have hmem : (qTableAux m (n + 1)).getD k 0 ∈ qTableAux m (n + 1) := by
      simp only [List.getD, List.getElem?_eq_getElem hklen, Option.getD_some]
      exact List.getElem_mem hklen
    have hc := hq01 _ hmem
    simpa [Bool.or_eq_true, beq_iff_eq] using hc
  · left
    exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)

-- Exact divisor-list generators via prime factorizations of `2^(n+1) - 1` (`0 ≤ n ≤ 11`)!
private def mulList (La Lb : List ℕ) : List ℕ :=
  La.flatMap (fun x => Lb.map (fun y => x * y))

private lemma dvd_one_mem {d : ℕ} (h : d ∣ 1) : d ∈ [1] := by
  simp [Nat.dvd_one.mp h]

private lemma dvd_prime_check_mem (p : ℕ) (hp : 2 ≤ p)
    (hchk : (List.range p).all (fun d => decide (d < 2) || (p % d != 0)) = true)
    {d : ℕ} (h : d ∣ p) : d ∈ [1, p] := by
  have hle : d ≤ p := Nat.le_of_dvd (by omega) h
  have hpos : 1 ≤ d := by
    rcases Nat.eq_zero_or_pos d with rfl | hpos
    · rcases h with ⟨k, hk⟩; simp at hk; omega
    · exact hpos
  by_cases h1 : d = 1
  · simp [h1]
  · by_cases hp' : d = p
    · simp [hp']
    · exfalso
      have hlt : d < p := by omega
      have hge2 : 2 ≤ d := by omega
      have hall := List.all_eq_true.mp hchk d (List.mem_range.mpr hlt)
      have hmod : p % d = 0 := Nat.mod_eq_zero_of_dvd h
      have hnotlt : ¬ (d < 2) := by omega
      simp [hnotlt, hmod] at hall

private lemma dvd_nine_mem {d : ℕ} (h : d ∣ 9) : d ∈ [1, 3, 9] := by
  have hle : d ≤ 9 := Nat.le_of_dvd (by decide) h
  rcases h with ⟨k, hk⟩
  have hpos : 1 ≤ d := by
    rcases Nat.eq_zero_or_pos d with rfl | hpos
    · simp at hk
    · exact hpos
  have hcases : d = 1 ∨ d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 ∨ d = 8 ∨ d = 9 := by omega
  rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> simp <;> omega

private lemma dvd_mul_mem {a b d : ℕ} {La Lb : List ℕ}
    (ha : ∀ x, x ∣ a → x ∈ La) (hb : ∀ y, y ∣ b → y ∈ Lb) (h : d ∣ a * b) :
    d ∈ mulList La Lb := by
  rcases Nat.dvd_mul.mp h with ⟨x, y, hxa, hyb, rfl⟩
  exact List.mem_flatMap.mpr ⟨x, ha x hxa, List.mem_map.mpr ⟨y, hb y hyb, rfl⟩⟩

private def divsList : ℕ → List ℕ
  | 0 => [1]
  | 1 => [1, 3]
  | 2 => [1, 7]
  | 3 => mulList [1, 3] [1, 5]
  | 4 => [1, 31]
  | 5 => mulList [1, 3, 9] [1, 7]
  | 6 => [1, 127]
  | 7 => mulList (mulList [1, 3] [1, 5]) [1, 17]
  | 8 => mulList [1, 7] [1, 73]
  | 9 => mulList (mulList [1, 3] [1, 11]) [1, 31]
  | 10 => mulList [1, 23] [1, 89]
  | 11 => mulList (mulList (mulList [1, 3, 9] [1, 5]) [1, 7]) [1, 13]
  | _ => []

private lemma mem_divsList_of_dvd {n m : ℕ} (hn : n ≤ 11) (hdvd : m ∣ 2 ^ (n + 1) - 1) :
    m ∈ divsList n := by
  have hcases : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 ∨ n = 6 ∨ n = 7 ∨ n = 8 ∨ n = 9 ∨ n = 10 ∨ n = 11 := by
    omega
  rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact dvd_one_mem hdvd
  · exact dvd_prime_check_mem 3 (by decide) (by decide) hdvd
  · exact dvd_prime_check_mem 7 (by decide) (by decide) hdvd
  · exact dvd_mul_mem (fun _ => dvd_prime_check_mem 3 (by decide) (by decide))
      (fun _ => dvd_prime_check_mem 5 (by decide) (by decide)) hdvd
  · exact dvd_prime_check_mem 31 (by decide) (by decide) hdvd
  · exact dvd_mul_mem (fun _ => dvd_nine_mem)
      (fun _ => dvd_prime_check_mem 7 (by decide) (by decide)) hdvd
  · exact dvd_prime_check_mem 127 (by decide) (by decide) hdvd
  · exact dvd_mul_mem
      (fun _ => dvd_mul_mem (fun _ => dvd_prime_check_mem 3 (by decide) (by decide))
        (fun _ => dvd_prime_check_mem 5 (by decide) (by decide)))
      (fun _ => dvd_prime_check_mem 17 (by decide) (by decide)) hdvd
  · exact dvd_mul_mem (fun _ => dvd_prime_check_mem 7 (by decide) (by decide))
      (fun _ => dvd_prime_check_mem 73 (by decide) (by decide)) hdvd
  · exact dvd_mul_mem
      (fun _ => dvd_mul_mem (fun _ => dvd_prime_check_mem 3 (by decide) (by decide))
        (fun _ => dvd_prime_check_mem 11 (by decide) (by decide)))
      (fun _ => dvd_prime_check_mem 31 (by decide) (by decide)) hdvd
  · exact dvd_mul_mem (fun _ => dvd_prime_check_mem 23 (by decide) (by decide))
      (fun _ => dvd_prime_check_mem 89 (by decide) (by decide)) hdvd
  · exact dvd_mul_mem
      (fun _ => dvd_mul_mem
        (fun _ => dvd_mul_mem (fun _ => dvd_nine_mem)
          (fun _ => dvd_prime_check_mem 5 (by decide) (by decide)))
        (fun _ => dvd_prime_check_mem 7 (by decide) (by decide)))
      (fun _ => dvd_prime_check_mem 13 (by decide) (by decide)) hdvd

-- Pure kernel `decide` over the 43 divisors for `0 ≤ n ≤ 10` and 23 non-`45` divisors for `n = 11`!
private lemma checkDivisor_all_le_ten :
    (List.range 11).all (fun n => (divsList n).all (checkDivisor n)) = true := by
  decide

private lemma checkDivisor_eleven_ne_45 :
    ((divsList 11).filter (fun m => m != 45)).all (checkDivisor 11) = true := by
  decide

/-- **Proposition 1 (Exact Minimality for ALL `0 ≤ n ≤ 10`, `COUNTEREXAMPLE.md` §3):**
For EVERY `n ≤ 10` (in particular every `1 ≤ n ≤ 10`) and ALL `P, Q ∈ ℤ[X]`,
if `P * Q = 1 + X + … + X^n` and `P` has `{0, 1}` coefficients, then `Q` also has `{0, 1}` coefficients. -/
theorem minimality_all_n_le_ten (n : ℕ) (hn : n ≤ 10) (P Q : Polynomial ℤ)
    (hPQ : P * Q = geomSum n) (hP01 : HasZeroOneCoeffs P) :
    HasZeroOneCoeffs Q := by
  rcases eq_polyOfMask_of_dvd_geomSum n P Q hPQ hP01 with ⟨hP0, _, hQdeg, m, hdvd, hPeq⟩
  have hmem : m ∈ divsList n := mem_divsList_of_dvd (by omega) hdvd
  have hall := List.all_eq_true.mp checkDivisor_all_le_ten n (List.mem_range.mpr (by omega))
  have hchk := List.all_eq_true.mp hall m hmem
  exact hasZeroOneCoeffs_of_checkDivisor n m P Q hPQ hPeq hP0 hQdeg hchk

/-- **Proposition 1 (Exact Uniqueness at `n = 11`, `COUNTEREXAMPLE.md` §3):**
At `n = 11`, `(P11, Q11) = (1 + X^2 + X^3 + X^5, 1 + X - X^3 + X^5 + X^6)` is the UNIQUE
counterexample over `ℤ[X]`. -/
theorem uniqueness_at_n_eq_eleven (P Q : Polynomial ℤ)
    (hPQ : P * Q = geomSum 11) (hP01 : HasZeroOneCoeffs P) (hQnot01 : ¬ HasZeroOneCoeffs Q) :
    P = P11 ∧ Q = Q11 := by
  rcases eq_polyOfMask_of_dvd_geomSum 11 P Q hPQ hP01 with ⟨hP0, _, hQdeg, m, hdvd, hPeq⟩
  have hmem : m ∈ divsList 11 := mem_divsList_of_dvd le_rfl hdvd
  have hm45 : m = 45 := by
    by_contra hne
    have hfilt : m ∈ (divsList 11).filter (fun d => d != 45) :=
      List.mem_filter.mpr ⟨hmem, bne_iff_ne.mpr hne⟩
    have hchk := List.all_eq_true.mp checkDivisor_eleven_ne_45 m hfilt
    exact hQnot01 (hasZeroOneCoeffs_of_checkDivisor 11 m P Q hPQ hPeq hP0 hQdeg hchk)
  subst hm45
  have hP11_eq : polyOfMask 11 45 = P11 := by
    ext k
    rw [polyOfMask_coeff, P11_coeff]
    by_cases hk : k ≤ 11
    · have hcases : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 ∨ k = 5 ∨
          k = 6 ∨ k = 7 ∨ k = 8 ∨ k = 9 ∨ k = 10 ∨ k = 11 := by omega
      rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
        decide
    · have h0 : k ≠ 0 := by omega
      have h2 : k ≠ 2 := by omega
      have h3 : k ≠ 3 := by omega
      have h5 : k ≠ 5 := by omega
      simp [hk, h0, h2, h3, h5]
  have hP : P = P11 := hPeq.trans hP11_eq
  have hP11_ne : P11 ≠ 0 :=
    poly_ne_zero_of_eval_two_ne_zero (by unfold P11; simp)
  have hQ : Q = Q11 := by
    apply mul_left_cancel₀ hP11_ne
    calc P11 * Q = P * Q := by rw [hP]
      _ = geomSum 11 := hPQ
      _ = P11 * Q11 := P11_mul_Q11.symm
  exact ⟨hP, hQ⟩

end MinimalityAndUniqueness

/-! ## Section 4: Infinite Counterexample Family (`n = 12m - 1`, all `m ≥ 1`) -/

section InfiniteFamily

/-- Infinite family divisor `P_m(X) = P11 = 1 + X^2 + X^3 + X^5`. -/
noncomputable def Pm (_m : ℕ) : Polynomial ℤ := P11

/-- Infinite family cofactor `Q_m(X) = Q11 * ∑_{j=0}^{m-1} X^{12j}`. -/
noncomputable def Qm (m : ℕ) : Polynomial ℤ :=
  Q11 * ∑ j ∈ Finset.range m, (X : Polynomial ℤ) ^ (12 * j)

theorem Pm_zero_one (m : ℕ) : HasZeroOneCoeffs (Pm m) :=
  P11_zero_one

private lemma geomSum_11_mul_block_sum (m : ℕ) :
    geomSum 11 * (∑ j ∈ Finset.range m, (X : Polynomial ℤ) ^ (12 * j)) =
      ∑ r ∈ Finset.range (12 * m), (X : Polynomial ℤ) ^ r := by
  induction m with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    have hsplit : (∑ r ∈ Finset.range (12 * (k + 1)), (X : Polynomial ℤ) ^ r) =
        (∑ r ∈ Finset.range (12 * k), (X : Polynomial ℤ) ^ r) +
        ∑ i ∈ Finset.range 12, (X : Polynomial ℤ) ^ (12 * k + i) := by
      have h12 : 12 * (k + 1) = 12 * k + 12 := by omega
      rw [h12, Finset.sum_range_add]
    rw [hsplit]
    congr 1
    unfold geomSum
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← pow_add, add_comm]

theorem Pm_mul_Qm (m : ℕ) (hm : 1 ≤ m) :
    Pm m * Qm m = geomSum (12 * m - 1) := by
  unfold Pm Qm
  rw [← mul_assoc, P11_mul_Q11, geomSum_11_mul_block_sum]
  unfold geomSum
  have h1 : 12 * m - 1 + 1 = 12 * m := by omega
  rw [h1]

theorem Qm_coeff_three_mod_twelve (m j : ℕ) (hj : j < m) :
    (Qm m).coeff (12 * j + 3) = -1 := by
  unfold Qm
  rw [Finset.mul_sum, poly_finset_sum_coeff]
  rw [Finset.sum_eq_single j]
  · rw [Polynomial.coeff_mul_X_pow']
    have hge : 12 * j ≤ 12 * j + 3 := by omega
    have hsub : 12 * j + 3 - 12 * j = 3 := by omega
    simp [hge, hsub, Q11_coeff_three]
  · intro r hr hne
    rw [Polynomial.coeff_mul_X_pow']
    by_cases hle : 12 * r ≤ 12 * j + 3
    · have hgt6 : 6 < 12 * j + 3 - 12 * r := by omega
      simp [hle, Q11_coeff_gt_six hgt6]
    · simp [hle]
  · intro habs
    exact absurd (Finset.mem_range.mpr hj) habs

theorem Qm_coeff_zero (m : ℕ) (hm : 1 ≤ m) : (Qm m).coeff 0 = 1 := by
  unfold Qm
  rw [Finset.mul_sum, poly_finset_sum_coeff]
  rw [Finset.sum_eq_single 0]
  · simp [Q11_coeff_zero]
  · intro r _ hr0
    rw [Polynomial.coeff_mul_X_pow']
    have hnot : ¬ (12 * r ≤ 0) := by omega
    simp [hnot]
  · intro habs
    exact absurd (Finset.mem_range.mpr (by omega)) habs

/-- **Proposition 2 (Infinite Counterexample Family for ALL `m ≥ 1`, `COUNTEREXAMPLE.md` §3):**
For every `m ≥ 1` (`n = 12m - 1`, `N = 12m`), `(Pm m, Qm m)` is a counterexample to both the
polynomial formulation and the one-letter maximal code factorization conjecture, with
`[X^{12j+3}] Q_m = -1` for every `0 ≤ j < m`. -/
theorem infinite_family_counterexample (m : ℕ) (hm : 1 ≤ m) :
    HasZeroOneCoeffs (Pm m) ∧
    Pm m * Qm m = geomSum (12 * m - 1) ∧
    IsOneLetterCodeFactorization (12 * m) (Qm m) (Pm m) ∧
    (∀ j < m, (Qm m).coeff (12 * j + 3) = -1) ∧
    ¬ HasZeroOneCoeffs (Qm m) ∧
    ¬ IsPositiveFactorization (Qm m) (Pm m) := by
  have hprod := Pm_mul_Qm m hm
  have hcode : IsOneLetterCodeFactorization (12 * m) (Qm m) (Pm m) := by
    rw [oneLetterCodeFactorization_iff_geomSum (12 * m) (by omega), mul_comm]
    exact hprod
  have hnot01 : ¬ HasZeroOneCoeffs (Qm m) := by
    intro h
    have h3 := h 3
    have hval := Qm_coeff_three_mod_twelve m 0 (by omega)
    simp at hval
    rw [hval] at h3
    omega
  have hnegNot01 : ¬ HasZeroOneCoeffs (-(Qm m)) := by
    intro h
    have h0 := h 0
    rw [Polynomial.coeff_neg, Qm_coeff_zero m hm] at h0
    omega
  have hnotPos : ¬ IsPositiveFactorization (Qm m) (Pm m) := by
    rintro (⟨hQ, _⟩ | ⟨hnQ, _⟩)
    · exact hnot01 hQ
    · exact hnegNot01 hnQ
  exact ⟨Pm_zero_one m, hprod, hcode, Qm_coeff_three_mod_twelve m, hnot01, hnotPos⟩

end InfiniteFamily

/-! ## Section 5: Anti-Vacuity Concrete Witness & Axiom Audit -/

section AntiVacuityAndAxioms

/-- Concrete positive factorization check (`n = 5`, `N = 6`): `(1 + X^2 + X^4)(1 + X) = geomSum 5`
with both factors in `{0, 1}[X]`, confirming `HasZeroOneCoeffs` and `IsPositiveFactorization` are non-vacuous. -/
theorem sanity_positive_factorization_n5 :
    let P : Polynomial ℤ := 1 + X ^ 2 + X ^ 4
    let Q : Polynomial ℤ := 1 + X
    P * Q = geomSum 5 ∧ HasZeroOneCoeffs P ∧ HasZeroOneCoeffs Q ∧
    IsOneLetterCodeFactorization 6 Q P ∧ IsPositiveFactorization Q P := by
  intro P Q
  have hPQ : P * Q = geomSum 5 := by
    dsimp only [P, Q]
    unfold geomSum
    simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, zero_add]
    ring
  have hP01 : HasZeroOneCoeffs P := by
    intro k
    dsimp only [P]
    simp only [Polynomial.coeff_add, Polynomial.coeff_one, Polynomial.coeff_X_pow]
    by_cases h0 : k = 0 <;> by_cases h2 : k = 2 <;> by_cases h4 : k = 4 <;>
      simp [h0, h2, h4]
  have hQ01 : HasZeroOneCoeffs Q := by
    intro k
    dsimp only [Q]
    simp only [Polynomial.coeff_add, Polynomial.coeff_one, Polynomial.coeff_X]
    by_cases h0 : k = 0
    · subst h0; simp
    · by_cases h1 : k = 1
      · subst h1; simp
      · have h1' : 1 ≠ k := Ne.symm h1
        simp [h0, h1']
  have hcode : IsOneLetterCodeFactorization 6 Q P := by
    rw [oneLetterCodeFactorization_iff_geomSum 6 (by omega), mul_comm]
    exact hPQ
  exact ⟨hPQ, hP01, hQ01, hcode, Or.inl ⟨hQ01, hP01⟩⟩

end AntiVacuityAndAxioms

#print axioms oneLetterCodeFactorization_iff_geomSum
#print axioms P11_zero_one
#print axioms Q11_not_zero_one
#print axioms neg_Q11_not_zero_one
#print axioms P11_mul_Q11
#print axioms P11_code_factorization_12
#print axioms refute_hansel_krob_polynomial
#print axioms refute_hansel_krob_code_factorization
#print axioms P11_Q11_cyclotomic_factorization
#print axioms P11_hajos_tiling_Z12
#print axioms minimality_all_n_le_ten
#print axioms uniqueness_at_n_eq_eleven
#print axioms Pm_zero_one
#print axioms Pm_mul_Qm
#print axioms Qm_coeff_three_mod_twelve
#print axioms infinite_family_counterexample
#print axioms sanity_positive_factorization_n5

end OpenMath.Hansel1992OneLetterFactorization
