import Mathlib.FieldTheory.Finite.GaloisField
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.RingTheory.IntegralDomain
import Mathlib.Algebra.MvPolynomial.Equiv
import Mathlib.Algebra.MvPolynomial.Degrees
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.CharP.Frobenius
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic

/-!
# Refutation of `algorithmic-method-small-field-prg-r1`

Formalizes the complete elementary refutation of the conjecture:

> For every prime power `q`, every integer `n ≥ 1`, every integer `d ≥ 1`, and every polynomial
> `f ∈ 𝔽_q[x₁, ..., xₙ]` of total degree at most `d` that is indecomposable over `𝔽_q`,
> `d_TV(f(U_{𝔽_q^n}), U_{𝔽_q}) ≤ 4 d / √q`.

## Structure

1. **Section 1 (Verbatim Definitions & Sanity Checks):**
   Total degree (`MvPolynomial.totalDegree`), formal composition (`polyComp`), formal
   indecomposability over `F` (`IsIndecomposable`), fiber counts `N_α(f)` (`fiberCard`),
   total variation distance `d_TV` (`tvDist`), both forms of `ConjectureStatement`, and
   anti-vacuity checks.
2. **Section 2 (General Polynomial Family & Lemma 1):**
   Defines `f_n(x₁, ..., xₙ) = (x₁ + x₃ + ... + xₙ)^(Q²) - (x₁ + x₃ + ... + xₙ) + x₂^a`
   over any field `F` of characteristic `p` where `Q = p^s`, `u ≥ 3` is odd, `k ≥ 2`, `k ∣ Q + 1`,
   `a = k * ((Q^u + 1) / (Q + 1))`. Proves `f_n.totalDegree = a` and `IsIndecomposable f_n`
   over any extension field `F` of characteristic `p`.
3. **Section 3 (Elementary Finite-Field, Cyclic-Group, and Trace Machinery):**
   Purely elementary lemmas for finite fields `L` of order `Q^(2u)` (zero Gauss sums, zero
   Stickelberger): `CharP L p`, cyclic root/power-fiber counting on `Lˣ`, additive-hom fiber
   counting, and properties of `traceLK Q u z = ∑ j < u, z^(Q^(2j))` and `φ(w) = w^(Q²) - w`.
4. **Section 4 (Lemma 2 & Theorem 3):**
   - Lemma 2: `traceLK Q u (y^a) ∈ (K*)^k ∪ {0}` via the 4-line Frobenius shift identity,
     immediately yielding `d_TV(f_n) ≥ ((k - 1)/k) * ((Q² - 1)/Q²)`.
   - Theorem 3: Exact coset-line decomposition on `H_a = ⨆_{j < m} c_j E*`, proving exact fiber
     multiplicities `N_α(f_n)` and exact equality `d_TV(f_n) = ((k - 1)/k) * ((Q² - 1)/Q²)`.
5. **Section 5 (Corollary 4, Concrete Witnesses `q = 17^6` and `q = 2^30`, Main Disproofs):**
   - General infinite odd-characteristic (`Q ≥ 17`, `u = 3`, `k = 2`) and characteristic-2
     (`Q = 2^s`, odd `s ≥ 5`, `u = 3`, `k = 3`) refutations for all `n ≥ 2`.
   - Stronger asymptotic refutation beating `c * d^(3/2) / √q` for every `c < 1 / (4 √2)`.
   - Concrete witnesses `q = 17^6, n = 2, d = 546` (`d_TV = 144/289 > 2184/4913`) and
     `q = 2^30, n = 2, d = 2979` (`d_TV = 341/512 > 2979/8192`).
   - Exact negations `not_conjecture_galoisField` and
     `not_conjecture_algorithmic_method_small_field_prg_r1`.
-/

namespace AlgorithmicMethodSmallFieldPrgR1

open scoped BigOperators Classical

/-! ## Section 1: Verbatim Definitions from `CONJECTURE.md` & Anti-Vacuity Checks -/

/-- A formal polynomial `f ∈ F[x₁, ..., xₙ]` is non-constant iff its total degree is at least `1`. -/
def IsNonConstant {n : ℕ} {F : Type*} [CommSemiring F] (f : MvPolynomial (Fin n) F) : Prop :=
  1 ≤ f.totalDegree

/-- Formal polynomial composition `g ∘ h` in `F[x₁, ..., xₙ]` for a univariate polynomial
`g ∈ F[z]` and a multivariate polynomial `h ∈ F[x₁, ..., xₙ]`. -/
noncomputable def polyComp {n : ℕ} {F : Type*} [CommRing F]
    (g : Polynomial F) (h : MvPolynomial (Fin n) F) : MvPolynomial (Fin n) F :=
  Polynomial.aeval h g

/-- Verbatim Definition 2 (decomposable over `F`):
A non-constant polynomial `f ∈ F[x₁, ..., xₙ]` is decomposable over `F` if there exist
`h ∈ F[x₁, ..., xₙ]` and a univariate polynomial `g ∈ F[z]` with `deg(g) ≥ 2` such that
`f = g ∘ h` as formal polynomials. -/
def IsDecomposable {n : ℕ} {F : Type*} [CommRing F] (f : MvPolynomial (Fin n) F) : Prop :=
  IsNonConstant f ∧ ∃ (h : MvPolynomial (Fin n) F) (g : Polynomial F),
    2 ≤ g.natDegree ∧ f = polyComp g h

/-- Verbatim Definition 2 (indecomposable over `F`):
A non-constant polynomial `f ∈ F[x₁, ..., xₙ]` that is not decomposable over `F`. -/
def IsIndecomposable {n : ℕ} {F : Type*} [CommRing F] (f : MvPolynomial (Fin n) F) : Prop :=
  IsNonConstant f ∧ ¬ ∃ (h : MvPolynomial (Fin n) F) (g : Polynomial F),
    2 ≤ g.natDegree ∧ f = polyComp g h

/-- Verbatim Definition 3: for `f ∈ F[x₁, ..., xₙ]` and `α ∈ F`, the fiber size
`N_α(f) := |{x ∈ Fⁿ : f(x) = α}|`. -/
noncomputable def fiberCard {n : ℕ} {F : Type*} [CommRing F] [Fintype F]
    (f : MvPolynomial (Fin n) F) (α : F) : ℕ :=
  (Finset.univ.filter fun x : Fin n → F => MvPolynomial.eval x f = α).card

/-- Verbatim Definition 3: total variation distance between `f(U_{Fⁿ})` and `U_F`,
`d_TV(f(U_{Fⁿ}), U_F) := (1 / 2) ∑_{α ∈ F} |Pr_{x ~ U_{Fⁿ}}[f(x) = α] - 1 / |F||`. -/
noncomputable def tvDist {n : ℕ} {F : Type*} [CommRing F] [Fintype F]
    (f : MvPolynomial (Fin n) F) : ℝ :=
  (1 / 2 : ℝ) * ∑ α : F,
    |((fiberCard f α : ℝ) / ((Fintype.card F : ℝ) ^ n)) - (1 / (Fintype.card F : ℝ))|

/-- Main Conjecture (`algorithmic-method-small-field-prg-r1`), quantified over all finite fields `F`
(every finite field has prime power cardinality `q = Fintype.card F`). -/
def ConjectureStatement : Prop :=
  ∀ (F : Type) [Field F] [Fintype F] (n d : ℕ),
    1 ≤ n → 1 ≤ d →
    ∀ (f : MvPolynomial (Fin n) F),
      f.totalDegree ≤ d →
      IsIndecomposable f →
      tvDist f ≤ 4 * (d : ℝ) / Real.sqrt (Fintype.card F : ℝ)

/-- Canonical `Fintype` instance on `GaloisField p r` derived from Mathlib's `Finite` instance. -/
noncomputable instance instFintypeGaloisField (p r : ℕ) [Fact p.Prime] :
    Fintype (GaloisField p r) :=
  Fintype.ofFinite (GaloisField p r)

/-- Main Conjecture (`algorithmic-method-small-field-prg-r1`), explicitly quantified over every
prime `p`, exponent `r ≥ 1`, and the canonical finite field `GaloisField p r` of order `q = p^r`. -/
def ConjectureStatementGaloisField : Prop :=
  ∀ (p r : ℕ) [Fact p.Prime], 1 ≤ r →
    ∀ (n d : ℕ), 1 ≤ n → 1 ≤ d →
    ∀ (f : MvPolynomial (Fin n) (GaloisField p r)),
      f.totalDegree ≤ d →
      IsIndecomposable f →
      tvDist f ≤ 4 * (d : ℝ) / Real.sqrt ((p ^ r : ℕ) : ℝ)

/-! ### Anti-Vacuity Sanity Checks for Definitions -/

lemma isNonConstant_iff_not_C {n : ℕ} {F : Type*} [CommSemiring F]
    (f : MvPolynomial (Fin n) F) :
    IsNonConstant f ↔ ¬ ∃ c : F, f = MvPolynomial.C c := by
  unfold IsNonConstant
  constructor
  · rintro h ⟨c, rfl⟩
    rw [MvPolynomial.totalDegree_C] at h
    omega
  · intro h
    by_contra hlt
    have h0 : f.totalDegree = 0 := by omega
    rw [MvPolynomial.totalDegree_eq_zero_iff_eq_C] at h0
    exact h ⟨f.coeff 0, h0⟩

lemma isIndecomposable_iff {n : ℕ} {F : Type*} [CommRing F]
    (f : MvPolynomial (Fin n) F) :
    IsIndecomposable f ↔ IsNonConstant f ∧ ¬ IsDecomposable f := by
  unfold IsIndecomposable IsDecomposable
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h1, fun ⟨_, h3⟩ => h2 h3⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, fun h3 => h2 ⟨h1, h3⟩⟩

lemma polyComp_eq_sum {n : ℕ} {F : Type*} [CommRing F]
    (g : Polynomial F) (h : MvPolynomial (Fin n) F) :
    polyComp g h = ∑ k ∈ g.support, MvPolynomial.C (g.coeff k) * h ^ k := by
  unfold polyComp
  rw [Polynomial.aeval_def, Polynomial.eval₂_eq_sum]
  rfl

lemma two_le_natDegree_iff_degree {F : Type*} [Semiring F] (g : Polynomial F) :
    2 ≤ g.natDegree ↔ (2 : WithBot ℕ) ≤ g.degree := by
  constructor
  · intro h
    have hg : g ≠ 0 := by
      intro h0
      rw [h0, Polynomial.natDegree_zero] at h
      omega
    rw [Polynomial.degree_eq_natDegree hg]
    exact_mod_cast h
  · intro h
    have hg : g ≠ 0 := by
      intro h0
      rw [h0, Polynomial.degree_zero] at h
      exact absurd h (by decide)
    rw [Polynomial.degree_eq_natDegree hg] at h
    exact_mod_cast h

lemma isDecomposable_iff_degree {n : ℕ} {F : Type*} [CommRing F]
    (f : MvPolynomial (Fin n) F) :
    IsDecomposable f ↔ IsNonConstant f ∧ ∃ (h : MvPolynomial (Fin n) F) (g : Polynomial F),
      (2 : WithBot ℕ) ≤ g.degree ∧ f = polyComp g h := by
  unfold IsDecomposable
  constructor
  · rintro ⟨hnc, h, g, hg, hf⟩
    exact ⟨hnc, h, g, (two_le_natDegree_iff_degree g).mp hg, hf⟩
  · rintro ⟨hnc, h, g, hg, hf⟩
    exact ⟨hnc, h, g, (two_le_natDegree_iff_degree g).mpr hg, hf⟩

/-- Algebra equivalence isolating variable `idx : Fin n` as the univariate polynomial indeterminate
over the polynomial ring in the remaining variables. -/
noncomputable def isolateVarEquiv {n : ℕ} (F : Type*) [CommSemiring F] (idx : Fin n) :
    MvPolynomial (Fin n) F ≃ₐ[F] Polynomial (MvPolynomial {j : Fin n // j ≠ idx} F) :=
  (MvPolynomial.renameEquiv F (Equiv.optionSubtypeNe idx).symm).trans
    (MvPolynomial.optionEquivLeft F {j : Fin n // j ≠ idx})

lemma isolateVarEquiv_X_self {n : ℕ} {F : Type*} [CommSemiring F] (idx : Fin n) :
    isolateVarEquiv F idx (MvPolynomial.X idx) = Polynomial.X := by
  simp [isolateVarEquiv, MvPolynomial.renameEquiv_apply, MvPolynomial.optionEquivLeft_X_none]

lemma isolateVarEquiv_X_ne {n : ℕ} {F : Type*} [CommSemiring F] {idx j : Fin n} (h : j ≠ idx) :
    isolateVarEquiv F idx (MvPolynomial.X j) =
      Polynomial.C (MvPolynomial.X ⟨j, h⟩) := by
  have heq : (Equiv.optionSubtypeNe idx).symm j = some ⟨j, h⟩ := by
    apply (Equiv.optionSubtypeNe idx).injective
    simp [Equiv.optionSubtypeNe]
  simp [isolateVarEquiv, MvPolynomial.renameEquiv_apply, heq, MvPolynomial.optionEquivLeft_X_some]

lemma isolateVarEquiv_polyComp {n : ℕ} {F : Type*} [CommRing F] (idx : Fin n)
    (g : Polynomial F) (h : MvPolynomial (Fin n) F) :
    isolateVarEquiv F idx (polyComp g h) =
      (g.map (MvPolynomial.C : F →+* MvPolynomial {j : Fin n // j ≠ idx} F)).comp
        (isolateVarEquiv F idx h) := by
  unfold polyComp
  rw [← Polynomial.aeval_algHom_apply]
  rw [Polynomial.aeval_def, Polynomial.comp, Polynomial.eval₂_map]
  rfl

lemma isIndecomposable_X_zero {F : Type*} [Field F] :
    IsIndecomposable (MvPolynomial.X (0 : Fin 1) : MvPolynomial (Fin 1) F) := by
  refine ⟨?_, ?_⟩
  · unfold IsNonConstant
    rw [MvPolynomial.totalDegree_X]
  · rintro ⟨h, g, hg, hf⟩
    have hdeg := congrArg (fun p => (isolateVarEquiv F (0 : Fin 1) p).natDegree) hf
    rw [isolateVarEquiv_X_self, isolateVarEquiv_polyComp, Polynomial.natDegree_X,
      Polynomial.natDegree_comp,
      Polynomial.natDegree_map_eq_of_injective (MvPolynomial.C_injective _ F)] at hdeg
    have hle : g.natDegree ≤ 1 := by
      rcases Nat.eq_zero_or_pos (isolateVarEquiv F (0 : Fin 1) h).natDegree with h0 | hpos
      · rw [h0, mul_zero] at hdeg; omega
      · nlinarith
    omega

lemma not_isIndecomposable_X_sq {F : Type*} [Field F] :
    ¬ IsIndecomposable ((MvPolynomial.X (0 : Fin 1) : MvPolynomial (Fin 1) F) ^ 2) := by
  intro h
  apply h.2
  refine ⟨MvPolynomial.X 0, Polynomial.X ^ 2, ?_, ?_⟩
  · simp
  · simp [polyComp]

lemma sum_fiberCard {n : ℕ} {F : Type*} [CommRing F] [Fintype F]
    (f : MvPolynomial (Fin n) F) :
    ∑ α : F, fiberCard f α = (Fintype.card F) ^ n := by
  unfold fiberCard
  have h := Finset.card_eq_sum_card_fiberwise
    (s := (Finset.univ : Finset (Fin n → F)))
    (t := (Finset.univ : Finset F))
    (f := fun x : Fin n → F => MvPolynomial.eval x f)
    (fun _ _ => Finset.mem_univ _)
  rw [Finset.card_univ, Fintype.card_fun, Fintype.card_fin] at h
  exact h.symm

lemma tvDist_eq_sum_fiberCard {n : ℕ} (hn : 1 ≤ n) {F : Type*} [Field F] [Fintype F]
    (f : MvPolynomial (Fin n) F) :
    tvDist f = (1 / (2 * (Fintype.card F : ℝ) ^ n)) *
      ∑ α : F, |(fiberCard f α : ℝ) - (Fintype.card F : ℝ) ^ (n - 1)| := by
  unfold tvDist
  set q : ℝ := (Fintype.card F : ℝ)
  have hq : 0 < q := Nat.cast_pos.mpr (Fintype.card_pos (α := F))
  have hqn : 0 < q ^ n := pow_pos hq n
  have hterm : ∀ α : F,
      |(fiberCard f α : ℝ) / q ^ n - 1 / q| =
      |(fiberCard f α : ℝ) - q ^ (n - 1)| / q ^ n := by
    intro α
    have hqpow : q ^ n = q * q ^ (n - 1) := by
      conv_lhs => rw [show n = (n - 1) + 1 by omega, pow_succ, mul_comm]
    have heq : (fiberCard f α : ℝ) / q ^ n - 1 / q =
        ((fiberCard f α : ℝ) - q ^ (n - 1)) / q ^ n := by
      rw [sub_div]
      congr 1
      rw [hqpow]
      have hne1 : q ≠ 0 := ne_of_gt hq
      have hne2 : q ^ (n - 1) ≠ 0 := pow_ne_zero _ hne1
      field_simp
    rw [heq, abs_div, abs_of_pos hqn]
  simp_rw [hterm, ← Finset.sum_div]
  ring

lemma tvDist_nonneg {n : ℕ} {F : Type*} [CommRing F] [Fintype F]
    (f : MvPolynomial (Fin n) F) :
    0 ≤ tvDist f := by
  unfold tvDist
  positivity

lemma tvDist_le_one {n : ℕ} {F : Type*} [Field F] [Fintype F]
    (f : MvPolynomial (Fin n) F) :
    tvDist f ≤ 1 := by
  unfold tvDist
  set q : ℝ := (Fintype.card F : ℝ)
  have hq : 0 < q := Nat.cast_pos.mpr (Fintype.card_pos (α := F))
  have hqn : 0 < q ^ n := pow_pos hq n
  have hle : ∀ α : F,
      |(fiberCard f α : ℝ) / q ^ n - 1 / q| ≤ (fiberCard f α : ℝ) / q ^ n + 1 / q := by
    intro α
    calc |(fiberCard f α : ℝ) / q ^ n - 1 / q|
        ≤ |(fiberCard f α : ℝ) / q ^ n| + |1 / q| := abs_sub _ _
      _ = (fiberCard f α : ℝ) / q ^ n + 1 / q := by
          rw [abs_of_nonneg (by positivity), abs_of_nonneg (by positivity)]
  have hsum : ∑ α : F, ((fiberCard f α : ℝ) / q ^ n + 1 / q) = 2 := by
    rw [Finset.sum_add_distrib, ← Finset.sum_div, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    have hfc : ∑ α : F, (fiberCard f α : ℝ) = q ^ n := by
      rw [← Nat.cast_sum, sum_fiberCard f, Nat.cast_pow]
    rw [hfc, div_self (ne_of_gt hqn)]
    have hqne : q ≠ 0 := ne_of_gt hq
    change 1 + q * (1 / q) = 2
    field_simp
    norm_num
  have hsum_le : ∑ α : F, |(fiberCard f α : ℝ) / q ^ n - 1 / q| ≤ 2 := by
    calc ∑ α : F, |(fiberCard f α : ℝ) / q ^ n - 1 / q|
        ≤ ∑ α : F, ((fiberCard f α : ℝ) / q ^ n + 1 / q) :=
          Finset.sum_le_sum fun α _ => hle α
      _ = 2 := hsum
  linarith

lemma tvDist_X_zero_eq_zero {F : Type*} [Field F] [Fintype F] :
    tvDist (MvPolynomial.X (0 : Fin 1) : MvPolynomial (Fin 1) F) = 0 := by
  rw [tvDist_eq_sum_fiberCard (le_refl 1)]
  suffices h : ∀ α : F, fiberCard (MvPolynomial.X (0 : Fin 1) : MvPolynomial (Fin 1) F) α = 1 by
    simp [h]
  intro α
  unfold fiberCard
  have hset : Finset.univ.filter
      (fun x : Fin 1 → F => MvPolynomial.eval x (MvPolynomial.X 0) = α) = {fun _ => α} := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, MvPolynomial.eval_X,
      Finset.mem_singleton]
    constructor
    · intro hx; ext i; fin_cases i; exact hx
    · intro hx; rw [hx]
  rw [hset, Finset.card_singleton]

/-- General total-variation lower bound from any set `B` of unattained output values. -/
lemma tvDist_ge_of_zero_fibers {n : ℕ} {F : Type*} [Field F] [Fintype F]
    (f : MvPolynomial (Fin n) F) (B : Finset F)
    (hB : ∀ α ∈ B, fiberCard f α = 0) :
    (B.card : ℝ) / (Fintype.card F : ℝ) ≤ tvDist f := by
  unfold tvDist
  set q : ℝ := (Fintype.card F : ℝ)
  have hq : 0 < q := Nat.cast_pos.mpr (Fintype.card_pos (α := F))
  have hqn : 0 < q ^ n := pow_pos hq n
  let g : F → ℝ := fun α => (fiberCard f α : ℝ) / q ^ n - 1 / q
  have hsum_g : ∑ α : F, g α = 0 := by
    simp only [g, Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, Finset.card_univ,
      nsmul_eq_mul]
    have hfc : ∑ α : F, (fiberCard f α : ℝ) = q ^ n := by
      rw [← Nat.cast_sum, sum_fiberCard f, Nat.cast_pow]
    rw [hfc, div_self (ne_of_gt hqn)]
    have hq_eq : (Fintype.card F : ℝ) = q := rfl
    have hqne : q ≠ 0 := ne_of_gt hq
    rw [hq_eq]
    field_simp
    ring
  have hsplit := Finset.sum_add_sum_compl B g
  rw [hsum_g] at hsplit
  have hnegB : ∑ α ∈ B, (-g α) = (B.card : ℝ) / q := by
    have h1 : ∀ α ∈ B, -g α = 1 / q := by
      intro α hα
      simp only [g, hB α hα, Nat.cast_zero, zero_div, zero_sub, neg_neg]
    rw [Finset.sum_congr rfl h1, Finset.sum_const, nsmul_eq_mul, mul_one_div]
  have hle1 : ∑ α ∈ B, (-g α) ≤ ∑ α ∈ B, |g α| :=
    Finset.sum_le_sum fun α _ => neg_le_abs (g α)
  have hle2 : ∑ α ∈ B, (-g α) ≤ ∑ α ∈ Bᶜ, |g α| := by
    have heq : ∑ α ∈ B, (-g α) = ∑ α ∈ Bᶜ, g α := by
      rw [Finset.sum_neg_distrib]
      linarith
    rw [heq]
    exact Finset.sum_le_sum fun α _ => le_abs_self (g α)
  have habs_split : ∑ α : F, |g α| = ∑ α ∈ B, |g α| + ∑ α ∈ Bᶜ, |g α| :=
    (Finset.sum_add_sum_compl B (fun α => |g α|)).symm
  change (B.card : ℝ) / q ≤ (1 / 2 : ℝ) * ∑ α : F, |g α|
  linarith

/-- General exact total-variation identity when `B` is the set of unattained outputs and every
element outside `B` has fiber size at least `|F|^(n - 1)`. -/
lemma tvDist_eq_of_partition {n : ℕ} (hn : 1 ≤ n) {F : Type*} [Field F] [Fintype F]
    (f : MvPolynomial (Fin n) F) (B : Finset F)
    (hB : ∀ α ∈ B, fiberCard f α = 0)
    (hBc : ∀ α, α ∉ B → (Fintype.card F) ^ (n - 1) ≤ fiberCard f α) :
    tvDist f = (B.card : ℝ) / (Fintype.card F : ℝ) := by
  unfold tvDist
  set q : ℝ := (Fintype.card F : ℝ)
  have hq : 0 < q := Nat.cast_pos.mpr (Fintype.card_pos (α := F))
  have hqn : 0 < q ^ n := pow_pos hq n
  let g : F → ℝ := fun α => (fiberCard f α : ℝ) / q ^ n - 1 / q
  have hsum_g : ∑ α : F, g α = 0 := by
    simp only [g, Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, Finset.card_univ,
      nsmul_eq_mul]
    have hfc : ∑ α : F, (fiberCard f α : ℝ) = q ^ n := by
      rw [← Nat.cast_sum, sum_fiberCard f, Nat.cast_pow]
    rw [hfc, div_self (ne_of_gt hqn)]
    have hq_eq : (Fintype.card F : ℝ) = q := rfl
    have hqne : q ≠ 0 := ne_of_gt hq
    rw [hq_eq]
    field_simp
    ring
  have hsplit := Finset.sum_add_sum_compl B g
  rw [hsum_g] at hsplit
  have hB_abs : ∑ α ∈ B, |g α| = ∑ α ∈ B, (-g α) := by
    refine Finset.sum_congr rfl fun α hα => ?_
    have hg : g α = -(1 / q) := by
      simp only [g, hB α hα, Nat.cast_zero, zero_div, zero_sub]
    rw [hg, abs_neg, abs_of_pos (one_div_pos.mpr hq), neg_neg]
  have hBc_abs : ∑ α ∈ Bᶜ, |g α| = ∑ α ∈ Bᶜ, g α := by
    refine Finset.sum_congr rfl fun α hα => ?_
    have hnotB : α ∉ B := Finset.mem_compl.mp hα
    have hge : q ^ (n - 1) ≤ (fiberCard f α : ℝ) := by
      have := Nat.cast_le (α := ℝ).mpr (hBc α hnotB)
      simpa [q] using this
    have hqpow : q ^ n = q * q ^ (n - 1) := by
      conv_lhs => rw [show n = (n - 1) + 1 by omega, pow_succ, mul_comm]
    have hgnonneg : 0 ≤ g α := by
      simp only [g, sub_nonneg]
      rw [div_le_div_iff₀ hq hqn, one_mul, hqpow]
      nlinarith
    exact abs_of_nonneg hgnonneg
  have hnegB : ∑ α ∈ B, (-g α) = (B.card : ℝ) / q := by
    have h1 : ∀ α ∈ B, -g α = 1 / q := by
      intro α hα
      simp only [g, hB α hα, Nat.cast_zero, zero_div, zero_sub, neg_neg]
    rw [Finset.sum_congr rfl h1, Finset.sum_const, nsmul_eq_mul, mul_one_div]
  have hBc_eq : ∑ α ∈ Bᶜ, g α = ∑ α ∈ B, (-g α) := by
    rw [Finset.sum_neg_distrib]
    linarith
  have habs_split : ∑ α : F, |g α| = ∑ α ∈ B, |g α| + ∑ α ∈ Bᶜ, |g α| :=
    (Finset.sum_add_sum_compl B (fun α => |g α|)).symm
  change (1 / 2 : ℝ) * ∑ α : F, |g α| = (B.card : ℝ) / q
  linarith

/-! ## Section 2: General Polynomial Family `f_n` and Lemma 1 (Degree & Indecomposability) -/

lemma prime_pow_ge_two {p s : ℕ} (hp : Nat.Prime p) (hs : 1 ≤ s) : 2 ≤ p ^ s :=
  le_trans hp.two_le (by simpa using Nat.pow_le_pow_right hp.pos hs)

lemma sub_one_dvd_pow_sub_one (a n : ℕ) : a - 1 ∣ a ^ n - 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rcases Nat.eq_zero_or_pos a with rfl | ha
    · simp
    · rcases ih with ⟨c, hc⟩
      refine ⟨a * c + 1, ?_⟩
      have h1 : 1 ≤ a ^ n := Nat.one_le_pow n a ha
      have h2 : 1 ≤ a ^ (n + 1) := Nat.one_le_pow (n + 1) a ha
      zify [ha, h1, h2] at hc ⊢
      calc (a : ℤ) ^ (n + 1) - 1
          = (a : ℤ) * ((a : ℤ) ^ n - 1) + ((a : ℤ) - 1) := by ring
        _ = (a : ℤ) * (((a : ℤ) - 1) * (c : ℤ)) + ((a : ℤ) - 1) := by rw [hc]
        _ = ((a : ℤ) - 1) * ((a : ℤ) * (c : ℤ) + 1) := by ring

lemma pow_right_injective {Q : ℕ} (hQ : 2 ≤ Q) : Function.Injective (fun k : ℕ => Q ^ k) := by
  intro a b hab
  rcases lt_trichotomy a b with hlt | rfl | hgt
  · exact absurd hab (ne_of_lt (Nat.pow_lt_pow_right (by omega) hlt))
  · rfl
  · exact absurd hab (ne_of_gt (Nat.pow_lt_pow_right (by omega) hgt))

lemma poly_eval_sum {R ι : Type*} [CommSemiring R] (s : Finset ι) (f : ι → Polynomial R) (x : R) :
    (∑ i ∈ s, f i).eval x = ∑ i ∈ s, (f i).eval x :=
  map_sum (Polynomial.evalRingHom x) f s

lemma poly_coeff_sum {R ι : Type*} [Semiring R] (s : Finset ι) (f : ι → Polynomial R) (k : ℕ) :
    (∑ i ∈ s, f i).coeff k = ∑ i ∈ s, (f i).coeff k := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha, Polynomial.coeff_add, ih]

/-- The `y`-exponent `a := k * ((Q^u + 1) / (Q + 1))`. -/
def aVal (Q u k : ℕ) : ℕ := k * ((Q ^ u + 1) / (Q + 1))

/-- The index `m := (Q + 1) / k`. -/
def mVal (Q k : ℕ) : ℕ := (Q + 1) / k

lemma Q_add_one_dvd_pow_add_one (Q : ℕ) {u : ℕ} (hu : Odd u) :
    Q + 1 ∣ Q ^ u + 1 := by
  rcases hu with ⟨r, rfl⟩
  induction r with
  | zero => simp
  | succ r ih =>
    rcases ih with ⟨c, hc⟩
    have hstep : Q ^ (2 * (r + 1) + 1) + 1 =
        (Q + 1) * (Q ^ (2 * r + 1) * (Q - 1) + c) := by
      rcases Nat.eq_zero_or_pos Q with rfl | hQ
      · simp at hc ⊢
        omega
      · have hq : (Q + 1) * (Q - 1) + 1 = Q ^ 2 := by
          zify [hQ]
          ring
        calc Q ^ (2 * (r + 1) + 1) + 1
            = Q ^ (2 * r + 1) * Q ^ 2 + 1 := by ring
          _ = Q ^ (2 * r + 1) * ((Q + 1) * (Q - 1) + 1) + 1 := by rw [hq]
          _ = (Q + 1) * (Q ^ (2 * r + 1) * (Q - 1)) + (Q ^ (2 * r + 1) + 1) := by ring
          _ = (Q + 1) * (Q ^ (2 * r + 1) * (Q - 1)) + (Q + 1) * c := by rw [hc]
          _ = (Q + 1) * (Q ^ (2 * r + 1) * (Q - 1) + c) := by ring
    exact ⟨Q ^ (2 * r + 1) * (Q - 1) + c, hstep⟩

lemma aVal_mul_mVal {Q u k : ℕ} (hu : Odd u) (hk : k ∣ Q + 1) :
    aVal Q u k * mVal Q k = Q ^ u + 1 := by
  unfold aVal mVal
  calc k * ((Q ^ u + 1) / (Q + 1)) * ((Q + 1) / k)
      = (k * ((Q + 1) / k)) * ((Q ^ u + 1) / (Q + 1)) := by ring
    _ = (Q + 1) * ((Q ^ u + 1) / (Q + 1)) := by rw [Nat.mul_div_cancel' hk]
    _ = Q ^ u + 1 := Nat.mul_div_cancel' (Q_add_one_dvd_pow_add_one Q hu)

lemma Q_sq_lt_aVal {Q u k : ℕ} (hQ : 2 ≤ Q) (hu3 : 3 ≤ u) (hk2 : 2 ≤ k) :
    Q ^ 2 < aVal Q u k := by
  unfold aVal
  have hQ3 : Q ^ 3 + 1 ≤ Q ^ u + 1 := by
    have := Nat.pow_le_pow_right (by omega : 1 ≤ Q) hu3
    omega
  have hmul : (Q + 1) * (Q ^ 2 - Q + 1) = Q ^ 3 + 1 := by
    zify [show Q ≤ Q ^ 2 by nlinarith]
    ring
  have hdiv : Q ^ 2 - Q + 1 ≤ (Q ^ u + 1) / (Q + 1) := by
    rw [Nat.le_div_iff_mul_le (by omega : 0 < Q + 1)]
    linarith
  have h2 : 2 * (Q ^ 2 - Q + 1) ≤ k * ((Q ^ u + 1) / (Q + 1)) :=
    Nat.mul_le_mul hk2 hdiv
  have hq2 : Q ^ 2 < 2 * (Q ^ 2 - Q + 1) := by
    zify [show Q ≤ Q ^ 2 by nlinarith]
    nlinarith
  omega

lemma coprime_prime_aVal {p s u k : ℕ} (hp : Nat.Prime p) (hs : 1 ≤ s)
    (hu : Odd u) (hk : k ∣ p ^ s + 1) :
    Nat.Coprime p (aVal (p ^ s) u k) := by
  unfold aVal
  apply Nat.Coprime.mul_right
  · rw [hp.coprime_iff_not_dvd]
    intro hpk
    have hp1 : p ∣ p ^ s + 1 := dvd_trans hpk hk
    have hps : p ∣ p ^ s := dvd_pow_self p (by omega)
    have hpone : p ∣ 1 := (Nat.dvd_add_right hps).mp hp1
    exact hp.not_dvd_one hpone
  · rw [hp.coprime_iff_not_dvd]
    intro hpq
    have hqdvd : (p ^ s) ^ u + 1 = (p ^ s + 1) * (((p ^ s) ^ u + 1) / (p ^ s + 1)) :=
      (Nat.mul_div_cancel' (Q_add_one_dvd_pow_add_one (p ^ s) hu)).symm
    have hp1 : p ∣ (p ^ s) ^ u + 1 := by
      rw [hqdvd]
      exact dvd_mul_of_dvd_right hpq _
    have hu_pos : 1 ≤ u := by
      rcases hu with ⟨r, rfl⟩
      omega
    have hpsu : p ∣ (p ^ s) ^ u := by
      rw [← pow_mul]
      exact dvd_pow_self p (by positivity)
    have hpone : p ∣ 1 := (Nat.dvd_add_right hpsu).mp hp1
    exact hp.not_dvd_one hpone

lemma coprime_Q_sq_aVal {p s u k : ℕ} (hp : Nat.Prime p) (hs : 1 ≤ s)
    (hu : Odd u) (hk : k ∣ p ^ s + 1) :
    Nat.Coprime ((p ^ s) ^ 2) (aVal (p ^ s) u k) := by
  rw [← pow_mul]
  exact (coprime_prime_aVal hp hs hu hk).pow_left (s * 2)

/-- Linear combination `x₁ + x₃ + ... + xₙ` (all variables except index `1`). -/
noncomputable def linComb (n : ℕ) (R : Type*) [CommRing R] : MvPolynomial (Fin n) R :=
  ∑ i ∈ Finset.univ.filter (fun i : Fin n => i.val ≠ 1), MvPolynomial.X i

/-- The general counterexample polynomial
`f_n(x₁, ..., xₙ) := (x₁ + x₃ + ... + xₙ)^(Q²) - (x₁ + x₃ + ... + xₙ) + x₂^a`. -/
noncomputable def counterexamplePoly (n Q a : ℕ) (hn : 2 ≤ n) (R : Type*) [CommRing R] :
    MvPolynomial (Fin n) R :=
  (linComb n R) ^ (Q ^ 2) - linComb n R + (MvPolynomial.X ⟨1, by omega⟩) ^ a

lemma linComb_two (R : Type*) [CommRing R] :
    linComb 2 R = MvPolynomial.X (0 : Fin 2) := by
  unfold linComb
  have hset : Finset.univ.filter (fun i : Fin 2 => i.val ≠ 1) = {0} := by
    ext i
    fin_cases i <;> simp
  rw [hset, Finset.sum_singleton]

lemma counterexamplePoly_two (Q a : ℕ) (R : Type*) [CommRing R] :
    counterexamplePoly 2 Q a (le_refl 2) R =
      MvPolynomial.X (0 : Fin 2) ^ (Q ^ 2) - MvPolynomial.X (0 : Fin 2) +
        MvPolynomial.X (1 : Fin 2) ^ a := by
  unfold counterexamplePoly
  rw [linComb_two]
  rfl

lemma sum_pow_char_pow {R ι : Type*} [CommSemiring R] (p m : ℕ) [hp : Fact p.Prime] [CharP R p]
    (s : Finset ι) (g : ι → R) :
    (∑ i ∈ s, g i) ^ (p ^ m) = ∑ i ∈ s, (g i) ^ (p ^ m) := by
  induction s using Finset.induction_on with
  | empty =>
    simp [zero_pow (pow_ne_zero m hp.out.ne_zero)]
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, add_pow_char_pow, ih, Finset.sum_insert ha]

lemma linComb_pow_char_pow {n p s : ℕ} [Fact p.Prime] {F : Type*} [CommRing F] [CharP F p] :
    (linComb n F) ^ ((p ^ s) ^ 2) =
      ∑ i ∈ Finset.univ.filter (fun i : Fin n => i.val ≠ 1),
        (MvPolynomial.X i : MvPolynomial (Fin n) F) ^ ((p ^ s) ^ 2) := by
  unfold linComb
  rw [← pow_mul]
  exact sum_pow_char_pow p (s * 2) _ _

lemma totalDegree_finset_sum_le {σ R ι : Type*} [CommSemiring R] (s : Finset ι)
    (g : ι → MvPolynomial σ R) :
    (∑ i ∈ s, g i).totalDegree ≤ s.sup (fun i => (g i).totalDegree) := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sup_insert]
    exact le_trans (MvPolynomial.totalDegree_add _ _) (max_le_max_left _ ih)

/-- **Lemma 1 (Degree):** Over any field `F` of characteristic `p`, `counterexamplePoly` has exact
total degree `a` whenever `Q = p^s` (`s ≥ 1`) and `Q^2 < a`. -/
theorem lemma1_totalDegree {n p s a : ℕ} [Fact p.Prime] (hn : 2 ≤ n) (hs : 1 ≤ s)
    (ha : (p ^ s) ^ 2 < a) {F : Type*} [Field F] [CharP F p] :
    (counterexamplePoly n (p ^ s) a hn F).totalDegree = a := by
  set Q := p ^ s
  set S : Finset (Fin n) := Finset.univ.filter (fun i : Fin n => i.val ≠ 1)
  have hQ2 : 1 ≤ Q ^ 2 := by
    have hp2 : 2 ≤ p := (Fact.out : Nat.Prime p).two_le
    have hQ : 2 ≤ Q := by
      calc 2 ≤ p := hp2
        _ = p ^ 1 := (pow_one p).symm
        _ ≤ p ^ s := Nat.pow_le_pow_right (by omega) hs
    nlinarith
  have hexp : counterexamplePoly n Q a hn F =
      (∑ i ∈ S, (MvPolynomial.X i : MvPolynomial (Fin n) F) ^ (Q ^ 2)) -
      (∑ i ∈ S, (MvPolynomial.X i : MvPolynomial (Fin n) F)) +
      (MvPolynomial.X ⟨1, by omega⟩) ^ a := by
    unfold counterexamplePoly
    rw [linComb_pow_char_pow]
    rfl
  apply le_antisymm
  · rw [hexp]
    refine le_trans (MvPolynomial.totalDegree_add _ _) (max_le ?_ ?_)
    · refine le_trans (MvPolynomial.totalDegree_sub _ _) (max_le ?_ ?_)
      · refine le_trans (totalDegree_finset_sum_le _ _) (Finset.sup_le fun i _ => ?_)
        calc ((MvPolynomial.X i : MvPolynomial (Fin n) F) ^ (Q ^ 2)).totalDegree
            ≤ Q ^ 2 * (MvPolynomial.X i : MvPolynomial (Fin n) F).totalDegree :=
              MvPolynomial.totalDegree_pow _ _
          _ ≤ Q ^ 2 := by rw [MvPolynomial.totalDegree_X]; omega
          _ ≤ a := le_of_lt ha
      · refine le_trans (totalDegree_finset_sum_le _ _) (Finset.sup_le fun i _ => ?_)
        rw [MvPolynomial.totalDegree_X]
        omega
    · calc ((MvPolynomial.X ⟨1, by omega⟩ : MvPolynomial (Fin n) F) ^ a).totalDegree
          ≤ a * (MvPolynomial.X ⟨1, by omega⟩ : MvPolynomial (Fin n) F).totalDegree :=
            MvPolynomial.totalDegree_pow _ _
        _ = a := by rw [MvPolynomial.totalDegree_X, mul_one]
  · set m : Fin n →₀ ℕ := Finsupp.single ⟨1, by omega⟩ a
    have hcoeff : (counterexamplePoly n Q a hn F).coeff m = 1 := by
      rw [hexp]
      have hadd : ∀ p q : MvPolynomial (Fin n) F, (p + q).coeff m = p.coeff m + q.coeff m :=
        fun p q => by rw [AddMonoidAlgebra.coeff_add, Finsupp.add_apply]
      rw [hadd, MvPolynomial.coeff_sub, MvPolynomial.coeff_sum, MvPolynomial.coeff_sum]
      have hterm1 : ∀ i ∈ S,
          ((MvPolynomial.X i : MvPolynomial (Fin n) F) ^ (Q ^ 2)).coeff m = 0 := by
        intro i hi
        have hi1 : i ≠ ⟨1, by omega⟩ := by
          intro h
          have := (Finset.mem_filter.mp hi).2
          rw [h] at this
          exact this rfl
        rw [MvPolynomial.X_pow_eq_monomial, MvPolynomial.coeff_monomial]
        have hne : Finsupp.single i (Q ^ 2) ≠ m := by
          intro h
          have hev := congrArg (fun d => d ⟨1, by omega⟩) h
          simp [m, hi1] at hev
          omega
        simp [hne]
      have hterm2 : ∀ i ∈ S,
          (MvPolynomial.X i : MvPolynomial (Fin n) F).coeff m = 0 := by
        intro i hi
        have hi1 : i ≠ ⟨1, by omega⟩ := by
          intro h
          have := (Finset.mem_filter.mp hi).2
          rw [h] at this
          exact this rfl
        rw [MvPolynomial.coeff_X]
        have hne : Finsupp.single i 1 ≠ m := by
          intro h
          have hev := congrArg (fun d => d ⟨1, by omega⟩) h
          simp [m, hi1] at hev
          omega
        simp [hne]
      rw [Finset.sum_eq_zero hterm1, Finset.sum_eq_zero hterm2, sub_zero, zero_add]
      rw [MvPolynomial.X_pow_eq_monomial, MvPolynomial.coeff_monomial]
      simp [m]
    have hmem : m ∈ (counterexamplePoly n Q a hn F).support := by
      rw [MvPolynomial.mem_support_iff, hcoeff]
      exact one_ne_zero
    have hle := MvPolynomial.le_totalDegree hmem
    simpa [m, Finsupp.sum_single_index] using hle

/-- **Lemma 1 (Indecomposability over any field `F` of characteristic `p`):**
For every prime power `Q = p^s`, every odd `u ≥ 3`, every `k ≥ 2` dividing `Q + 1`, and every
`n ≥ 2`, `counterexamplePoly n Q (aVal Q u k) hn F` is indecomposable over `F` (in particular over
`L = 𝔽_{Q^(2u)}` and over every extension field `F ⊇ L`, including `AlgebraicClosure L`). -/
theorem lemma1_indecomposable {n p s u k : ℕ} [hp : Fact p.Prime] (hn : 2 ≤ n) (hs : 1 ≤ s)
    (hu3 : 3 ≤ u) (hu : Odd u) (hk2 : 2 ≤ k) (hk : k ∣ p ^ s + 1)
    {F : Type*} [Field F] [CharP F p] :
    IsIndecomposable (counterexamplePoly n (p ^ s) (aVal (p ^ s) u k) hn F) := by
  set Q := p ^ s
  set a := aVal Q u k
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  have ha_gt : Q ^ 2 < a := Q_sq_lt_aVal hQ hu3 hk2
  have hQ2_gt1 : 1 < Q ^ 2 := by nlinarith
  refine ⟨?_, ?_⟩
  · unfold IsNonConstant
    rw [lemma1_totalDegree hn hs ha_gt]
    omega
  · rintro ⟨h, g, hg, hf⟩
    set S : Finset (Fin n) := Finset.univ.filter (fun i : Fin n => i.val ≠ 1)
    have hexp : counterexamplePoly n Q a hn F =
        (∑ i ∈ S, (MvPolynomial.X i : MvPolynomial (Fin n) F) ^ (Q ^ 2)) -
        (∑ i ∈ S, (MvPolynomial.X i : MvPolynomial (Fin n) F)) +
        (MvPolynomial.X ⟨1, by omega⟩) ^ a := by
      unfold counterexamplePoly
      rw [linComb_pow_char_pow]
      rfl
    -- (1) Isolate variable `i₀ = 0`: degree is `Q^2`, so `g.natDegree ∣ Q^2`.
    let i0 : Fin n := ⟨0, by omega⟩
    let i1 : Fin n := ⟨1, by omega⟩
    have hi0_mem : i0 ∈ S := by simp [S, i0]
    have hi1_ne_i0 : i1 ≠ i0 := by
      intro heq
      have hval := congrArg Fin.val heq
      simp [i0, i1] at hval
    have hdeg0 : (isolateVarEquiv F i0 (counterexamplePoly n Q a hn F)).natDegree = Q ^ 2 := by
      rw [hexp, map_add, map_sub, map_sum, map_sum, map_pow, isolateVarEquiv_X_ne hi1_ne_i0]
      have hconst_sum1 : ∃ c1 : MvPolynomial {j : Fin n // j ≠ i0} F,
          ∑ i ∈ S, isolateVarEquiv F i0 ((MvPolynomial.X i : MvPolynomial (Fin n) F) ^ (Q ^ 2)) =
          Polynomial.X ^ (Q ^ 2) + Polynomial.C c1 := by
        rw [← Finset.add_sum_erase _ _ hi0_mem, map_pow, isolateVarEquiv_X_self]
        have hrest : ∀ i ∈ S.erase i0, ∃ ci : MvPolynomial {j : Fin n // j ≠ i0} F,
            isolateVarEquiv F i0 ((MvPolynomial.X i : MvPolynomial (Fin n) F) ^ (Q ^ 2)) =
            Polynomial.C ci := by
          intro i hi
          have hne : i ≠ i0 := (Finset.mem_erase.mp hi).1
          exact ⟨(MvPolynomial.X ⟨i, hne⟩) ^ (Q ^ 2), by
            rw [map_pow, isolateVarEquiv_X_ne hne, ← Polynomial.C_pow]⟩
        choose ci hci using hrest
        refine ⟨∑ i ∈ (S.erase i0).attach, ci i.1 i.2, ?_⟩
        rw [map_sum]
        congr 1
        rw [← Finset.sum_attach (S.erase i0)]
        exact Finset.sum_congr rfl fun i _ => hci i.1 i.2
      have hconst_sum2 : ∃ c2 : MvPolynomial {j : Fin n // j ≠ i0} F,
          ∑ i ∈ S, isolateVarEquiv F i0 (MvPolynomial.X i : MvPolynomial (Fin n) F) =
          Polynomial.X + Polynomial.C c2 := by
        rw [← Finset.add_sum_erase _ _ hi0_mem, isolateVarEquiv_X_self]
        have hrest : ∀ i ∈ S.erase i0, ∃ ci : MvPolynomial {j : Fin n // j ≠ i0} F,
            isolateVarEquiv F i0 (MvPolynomial.X i : MvPolynomial (Fin n) F) =
            Polynomial.C ci := by
          intro i hi
          have hne : i ≠ i0 := (Finset.mem_erase.mp hi).1
          exact ⟨MvPolynomial.X ⟨i, hne⟩, isolateVarEquiv_X_ne hne⟩
        choose ci hci using hrest
        refine ⟨∑ i ∈ (S.erase i0).attach, ci i.1 i.2, ?_⟩
        rw [map_sum]
        congr 1
        rw [← Finset.sum_attach (S.erase i0)]
        exact Finset.sum_congr rfl fun i _ => hci i.1 i.2
      rcases hconst_sum1 with ⟨c1, hc1⟩
      rcases hconst_sum2 with ⟨c2, hc2⟩
      rw [hc1, hc2, ← Polynomial.C_pow]
      set c := c1 - c2 + (MvPolynomial.X ⟨i1, hi1_ne_i0⟩) ^ a
      have hrearr :
          Polynomial.X ^ (Q ^ 2) + Polynomial.C c1 - (Polynomial.X + Polynomial.C c2) +
            Polynomial.C ((MvPolynomial.X ⟨i1, hi1_ne_i0⟩) ^ a) =
          Polynomial.X ^ (Q ^ 2) + (-Polynomial.X + Polynomial.C c) := by
        simp only [c, map_add, map_sub]
        ring
      rw [hrearr]
      have hlt : (-Polynomial.X + Polynomial.C c).natDegree <
          (Polynomial.X ^ (Q ^ 2) :
            Polynomial (MvPolynomial {j : Fin n // j ≠ i0} F)).natDegree := by
        rw [Polynomial.natDegree_X_pow]
        have hle1 : (-Polynomial.X + Polynomial.C c).natDegree ≤ 1 := by
          refine le_trans (Polynomial.natDegree_add_le _ _) (max_le ?_ ?_)
          · rw [Polynomial.natDegree_neg, Polynomial.natDegree_X]
          · rw [Polynomial.natDegree_C]; omega
        omega
      rw [Polynomial.natDegree_add_eq_left_of_natDegree_lt hlt, Polynomial.natDegree_X_pow]
    -- (2) Isolate variable `i₁ = 1`: degree is `a`, so `g.natDegree ∣ a`.
    have hdeg1 : (isolateVarEquiv F i1 (counterexamplePoly n Q a hn F)).natDegree = a := by
      rw [hexp, map_add, map_sub, map_sum, map_sum, map_pow, isolateVarEquiv_X_self]
      have hconst_sum1 : ∃ c1 : MvPolynomial {j : Fin n // j ≠ i1} F,
          ∑ i ∈ S, isolateVarEquiv F i1 ((MvPolynomial.X i : MvPolynomial (Fin n) F) ^ (Q ^ 2)) =
          Polynomial.C c1 := by
        have hrest : ∀ i ∈ S, ∃ ci : MvPolynomial {j : Fin n // j ≠ i1} F,
            isolateVarEquiv F i1 ((MvPolynomial.X i : MvPolynomial (Fin n) F) ^ (Q ^ 2)) =
            Polynomial.C ci := by
          intro i hi
          have hne : i ≠ i1 := by
            intro h
            have := (Finset.mem_filter.mp hi).2
            rw [h] at this
            exact this rfl
          exact ⟨(MvPolynomial.X ⟨i, hne⟩) ^ (Q ^ 2), by
            rw [map_pow, isolateVarEquiv_X_ne hne, ← Polynomial.C_pow]⟩
        choose ci hci using hrest
        refine ⟨∑ i ∈ S.attach, ci i.1 i.2, ?_⟩
        rw [map_sum, ← Finset.sum_attach S]
        exact Finset.sum_congr rfl fun i _ => hci i.1 i.2
      have hconst_sum2 : ∃ c2 : MvPolynomial {j : Fin n // j ≠ i1} F,
          ∑ i ∈ S, isolateVarEquiv F i1 (MvPolynomial.X i : MvPolynomial (Fin n) F) =
          Polynomial.C c2 := by
        have hrest : ∀ i ∈ S, ∃ ci : MvPolynomial {j : Fin n // j ≠ i1} F,
            isolateVarEquiv F i1 (MvPolynomial.X i : MvPolynomial (Fin n) F) =
            Polynomial.C ci := by
          intro i hi
          have hne : i ≠ i1 := by
            intro h
            have := (Finset.mem_filter.mp hi).2
            rw [h] at this
            exact this rfl
          exact ⟨MvPolynomial.X ⟨i, hne⟩, isolateVarEquiv_X_ne hne⟩
        choose ci hci using hrest
        refine ⟨∑ i ∈ S.attach, ci i.1 i.2, ?_⟩
        rw [map_sum, ← Finset.sum_attach S]
        exact Finset.sum_congr rfl fun i _ => hci i.1 i.2
      rcases hconst_sum1 with ⟨c1, hc1⟩
      rcases hconst_sum2 with ⟨c2, hc2⟩
      rw [hc1, hc2, ← map_sub, add_comm]
      have hlt : (Polynomial.C (c1 - c2)).natDegree <
          (Polynomial.X ^ a : Polynomial (MvPolynomial {j : Fin n // j ≠ i1} F)).natDegree := by
        rw [Polynomial.natDegree_C, Polynomial.natDegree_X_pow]
        omega
      rw [Polynomial.natDegree_add_eq_left_of_natDegree_lt hlt, Polynomial.natDegree_X_pow]
    -- (3) Combine via `Polynomial.natDegree_comp` and `Nat.Coprime (Q^2) a`.
    have hdvd0 : g.natDegree ∣ Q ^ 2 := by
      have h0 := congrArg (fun p => (isolateVarEquiv F i0 p).natDegree) hf
      rw [hdeg0, isolateVarEquiv_polyComp, Polynomial.natDegree_comp,
        Polynomial.natDegree_map_eq_of_injective (MvPolynomial.C_injective _ F)] at h0
      exact ⟨(isolateVarEquiv F i0 h).natDegree, h0⟩
    have hdvd1 : g.natDegree ∣ a := by
      have h1 := congrArg (fun p => (isolateVarEquiv F i1 p).natDegree) hf
      rw [hdeg1, isolateVarEquiv_polyComp, Polynomial.natDegree_comp,
        Polynomial.natDegree_map_eq_of_injective (MvPolynomial.C_injective _ F)] at h1
      exact ⟨(isolateVarEquiv F i1 h).natDegree, h1⟩
    have hcop : Nat.Coprime (Q ^ 2) a := coprime_Q_sq_aVal hp.out hs hu hk
    have hdvd_one : g.natDegree ∣ 1 := by
      have := Nat.dvd_gcd hdvd0 hdvd1
      rwa [hcop.gcd_eq_one] at this
    have hle1 : g.natDegree ≤ 1 := Nat.le_of_dvd one_pos hdvd_one
    omega

/-! ## Section 3: Elementary Finite-Field, Cyclic-Group, and Trace Machinery -/

/-- Any finite field `L` of cardinality `p ^ m` (`p` prime) has characteristic `p`. -/
lemma charP_of_card_eq_prime_pow {L : Type*} [Field L] [Fintype L] {p m : ℕ}
    (hp : Nat.Prime p) (hcard : Fintype.card L = p ^ m) :
    CharP L p := by
  let q := ringChar L
  have hq_prime : Nat.Prime q := CharP.char_is_prime L q
  have ⟨k, _, hkq⟩ := FiniteField.card L q
  have hpow : q ^ (k : ℕ) = p ^ m := hkq.symm.trans hcard
  have hk_pos : 0 < (k : ℕ) := k.2
  have hqdvd : q ∣ p ^ m := by
    rw [← hpow]
    exact dvd_pow_self q (Nat.ne_of_gt hk_pos)
  have hqeq : q = p := ((hp.dvd_iff_eq hq_prime.ne_one).mp (hq_prime.dvd_of_dvd_pow hqdvd)).symm
  have hchar : CharP L q := ringChar.charP L
  rwa [hqeq] at hchar

/-- In any finite cyclic group `G`, if `m ∣ |G|` and `0 < m`, the set `{x ∈ G | x^m = 1}` has
exact cardinality `m`. -/
lemma card_pow_eq_one_of_isCyclic {G : Type*} [CommGroup G] [Fintype G] [IsCyclic G]
    {m : ℕ} (hm : m ∣ Fintype.card G) (hm0 : 0 < m) :
    (Finset.univ.filter fun x : G => x ^ m = 1).card = m := by
  rcases IsCyclic.exists_generator (α := G) with ⟨g, hg⟩
  have hord : orderOf g = Fintype.card G :=
    (orderOf_eq_card_of_forall_mem_zpowers hg).trans Nat.card_eq_fintype_card
  rcases hm with ⟨r, hr⟩
  have hr_pos : 0 < r := by
    by_contra h
    have hr0 : r = 0 := by omega
    rw [hr0, mul_zero] at hr
    exact absurd hr (ne_of_gt Fintype.card_pos)
  let h : G := g ^ r
  have hbij : (Finset.univ.filter fun x : G => x ^ m = 1).card = (Finset.range m).card := by
    symm
    refine Finset.card_bij (fun i _ => h ^ i) ?_ ?_ ?_
    · intro i _
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, h]
      rw [← pow_mul, ← pow_mul, show r * (i * m) = m * r * i by ring, pow_mul, ← hr, ← hord,
        pow_orderOf_eq_one, one_pow]
    · intro i hi j hj hij
      simp only [Finset.mem_range] at hi hj
      simp only [h, ← pow_mul] at hij
      wlog hle : i ≤ j generalizing i j
      · exact (this j i hj hi hij.symm (by omega)).symm
      have hpow1 : g ^ (r * (j - i)) = 1 := by
        have hmul : g ^ (r * i) * g ^ (r * (j - i)) = g ^ (r * i) * 1 := by
          rw [← pow_add, ← mul_add, Nat.add_sub_cancel' hle, mul_one, hij]
        exact mul_left_cancel hmul
      have hdvd : m * r ∣ r * (j - i) := by
        rw [← hr, ← hord]
        exact orderOf_dvd_of_pow_eq_one hpow1
      have hdvd' : m ∣ j - i := by
        rw [mul_comm m r] at hdvd
        exact (Nat.mul_dvd_mul_iff_left hr_pos).mp hdvd
      have hzero : j - i = 0 := Nat.eq_zero_of_dvd_of_lt hdvd' (by omega)
      omega
    · intro x hx
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hx
      obtain ⟨k, hk⟩ := Subgroup.mem_zpowers_iff.mp (hg x)
      have hpos_ord : 0 < orderOf g := by rw [hord]; exact Fintype.card_pos
      have hxpow : g ^ (k.natMod (orderOf g)) = x := by
        rw [← hk]
        have h1 : g ^ (k % (orderOf g : ℤ)) = g ^ k := zpow_mod_orderOf g k
        have h2 : (k.natMod (orderOf g) : ℤ) = k % (orderOf g : ℤ) := by
          unfold Int.natMod
          exact Int.toNat_of_nonneg (Int.emod_nonneg k (by positivity))
        rw [← zpow_natCast, h2, h1]
      set t := k.natMod (orderOf g)
      have ht_lt : t < m * r := by
        rw [← hr, ← hord]
        have hlt_int : (t : ℤ) < (orderOf g : ℤ) := by
          have h2 : (t : ℤ) = k % (orderOf g : ℤ) := by
            unfold t Int.natMod
            exact Int.toNat_of_nonneg (Int.emod_nonneg k (by positivity))
          rw [h2]
          exact Int.emod_lt_of_pos k (by positivity)
        exact_mod_cast hlt_int
      have hpow1 : g ^ (t * m) = 1 := by
        rw [pow_mul, hxpow, hx]
      have hdvd : m * r ∣ t * m := by
        rw [← hr, ← hord]
        exact orderOf_dvd_of_pow_eq_one hpow1
      have hrdvd : r ∣ t := by
        rw [mul_comm t m] at hdvd
        exact (Nat.mul_dvd_mul_iff_left hm0).mp hdvd
      rcases hrdvd with ⟨i, hi⟩
      refine ⟨i, Finset.mem_range.mpr ?_, ?_⟩
      · rw [hi, mul_comm m r] at ht_lt
        exact (Nat.mul_lt_mul_left hr_pos).mp ht_lt
      · simp only [h, ← pow_mul, ← hi, hxpow]
  rw [hbij, Finset.card_range]

/-- In any finite cyclic group `G` with `k ∣ |G|` (`k > 0`), `x^(|G|/k) = 1` iff `x` is a `k`-th
power in `G`. -/
lemma pow_eq_one_iff_exists_pow_of_isCyclic {G : Type*} [CommGroup G] [Fintype G] [IsCyclic G]
    {k : ℕ} (hk : k ∣ Fintype.card G) (hk0 : 0 < k) (x : G) :
    x ^ (Fintype.card G / k) = 1 ↔ ∃ y : G, y ^ k = x := by
  constructor
  · intro hx
    rcases IsCyclic.exists_generator (α := G) with ⟨g, hg⟩
    have hord : orderOf g = Fintype.card G :=
      (orderOf_eq_card_of_forall_mem_zpowers hg).trans Nat.card_eq_fintype_card
    rcases hk with ⟨r, hr⟩
    have hr_eq : Fintype.card G / k = r := by rw [hr, Nat.mul_div_cancel_left _ hk0]
    rw [hr_eq] at hx
    obtain ⟨t, ht⟩ := Subgroup.mem_zpowers_iff.mp (hg x)
    have hpos_ord : 0 < orderOf g := by rw [hord]; exact Fintype.card_pos
    set t0 := t.natMod (orderOf g)
    have hxpow : g ^ t0 = x := by
      rw [← ht]
      have h2 : (t0 : ℤ) = t % (orderOf g : ℤ) := by
        unfold t0 Int.natMod
        exact Int.toNat_of_nonneg (Int.emod_nonneg t (by positivity))
      rw [← zpow_natCast, h2, zpow_mod_orderOf]
    have hpow1 : g ^ (t0 * r) = 1 := by rw [pow_mul, hxpow, hx]
    have hdvd : k * r ∣ t0 * r := by
      rw [← hr, ← hord]
      exact orderOf_dvd_of_pow_eq_one hpow1
    have hr_pos : 0 < r := by
      by_contra h
      have hr0 : r = 0 := by omega
      rw [hr0, mul_zero] at hr
      exact absurd hr (ne_of_gt Fintype.card_pos)
    have hkdvd : k ∣ t0 := (Nat.mul_dvd_mul_iff_right hr_pos).mp hdvd
    rcases hkdvd with ⟨s, hs⟩
    refine ⟨g ^ s, ?_⟩
    rw [← pow_mul, mul_comm s k, ← hs, hxpow]
  · rintro ⟨y, rfl⟩
    rw [← pow_mul, Nat.mul_div_cancel' hk, pow_card_eq_one]

/-- In any finite cyclic group `G` with `a ∣ |G|` (`a > 0`), every `a`-th power `z ∈ G` has
exact fiber size `a` under `y ↦ y^a`. -/
lemma card_pow_fiber_of_isCyclic {G : Type*} [CommGroup G] [Fintype G] [IsCyclic G]
    {a : ℕ} (ha : a ∣ Fintype.card G) (ha0 : 0 < a) {z : G}
    (hz : z ^ (Fintype.card G / a) = 1) :
    (Finset.univ.filter fun y : G => y ^ a = z).card = a := by
  obtain ⟨y0, hy0⟩ := (pow_eq_one_iff_exists_pow_of_isCyclic ha ha0 z).mp hz
  have hbij : (Finset.univ.filter fun y : G => y ^ a = z).card =
      (Finset.univ.filter fun u : G => u ^ a = 1).card := by
    refine Finset.card_bij (fun y _ => y * y0⁻¹) ?_ ?_ ?_
    · intro y hy
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hy ⊢
      rw [mul_pow, hy, inv_pow, hy0, mul_inv_cancel]
    · intro y1 _ y2 _ h
      exact mul_right_cancel h
    · intro u hu
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hu
      refine ⟨u * y0, ?_, by simp⟩
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      rw [mul_pow, hu, one_mul, hy0]
  rw [hbij, card_pow_eq_one_of_isCyclic ha ha0]

/-- In a finite field `L` of cardinality `N`, if `m ∣ N - 1` (`0 < m`), then
`{x : L | x ≠ 0 ∧ x^m = 1}` has exact cardinality `m`. -/
lemma card_nonzero_pow_eq_one {L : Type*} [Field L] [Fintype L] {m : ℕ}
    (hm : m ∣ Fintype.card L - 1) (hm0 : 0 < m) :
    (Finset.univ.filter fun x : L => x ≠ 0 ∧ x ^ m = 1).card = m := by
  have hcardU : Fintype.card Lˣ = Fintype.card L - 1 := Fintype.card_units L
  have hmU : m ∣ Fintype.card Lˣ := by rwa [hcardU]
  have hbij : (Finset.univ.filter fun x : L => x ≠ 0 ∧ x ^ m = 1).card =
      (Finset.univ.filter fun u : Lˣ => u ^ m = 1).card := by
    symm
    refine Finset.card_bij (fun u _ => (u : L)) ?_ ?_ ?_
    · intro u hu
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hu ⊢
      exact ⟨u.ne_zero, by rw [← Units.val_pow_eq_pow_val, hu, Units.val_one]⟩
    · intro u1 _ u2 _ h
      exact Units.ext h
    · intro x hx
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hx
      refine ⟨Units.mk0 x hx.1, ?_, rfl⟩
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      apply Units.ext
      simpa using hx.2
  rw [hbij]
  convert card_pow_eq_one_of_isCyclic hmU hm0

/-- In a finite field `L` of cardinality `N`, if `m ∣ N - 1` (`0 < m`), then
`{x : L | x^(m + 1) = x}` has exact cardinality `m + 1`. -/
lemma card_pow_succ_eq_self {L : Type*} [Field L] [Fintype L] {m : ℕ}
    (hm : m ∣ Fintype.card L - 1) (hm0 : 0 < m) :
    (Finset.univ.filter fun x : L => x ^ (m + 1) = x).card = m + 1 := by
  set S := Finset.univ.filter fun x : L => x ^ (m + 1) = x
  set S0 := Finset.univ.filter fun x : L => x ≠ 0 ∧ x ^ m = 1
  have hmem0 : (0 : L) ∈ S := by
    simp [S, zero_pow (by omega : m + 1 ≠ 0)]
  have herase : S.erase 0 = S0 := by
    ext x
    simp only [Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and, S, S0]
    constructor
    · rintro ⟨hx0, hpow⟩
      refine ⟨hx0, ?_⟩
      rw [pow_succ] at hpow
      exact mul_right_cancel₀ hx0 (by simpa using hpow)
    · rintro ⟨hx0, hpow⟩
      exact ⟨hx0, by rw [pow_succ, hpow, one_mul]⟩
  have hcard : S.card = (S.erase 0).card + 1 := (Finset.card_erase_add_one hmem0).symm
  rw [hcard, herase, card_nonzero_pow_eq_one hm hm0]

/-- Uniform fiber cardinality for an additive map restricted to an additive subgroup `H`. -/
lemma card_fiber_restrict {A B : Type*} [AddCommGroup A] [AddCommGroup B] [Fintype A]
    (H : Finset A) (hHadd : ∀ x ∈ H, ∀ y ∈ H, x + y ∈ H)
    (hHsub : ∀ x ∈ H, ∀ y ∈ H, x - y ∈ H) (φ : A →+ B) {b : B}
    (hb : ∃ x0 ∈ H, φ x0 = b) :
    (H.filter fun x => φ x = b).card = (H.filter fun x => φ x = 0).card := by
  rcases hb with ⟨x0, hx0H, hx0⟩
  symm
  refine Finset.card_bij (fun x _ => x + x0) ?_ ?_ ?_
  · intro x hx
    simp only [Finset.mem_filter] at hx ⊢
    exact ⟨hHadd x hx.1 x0 hx0H, by rw [map_add, hx.2, zero_add, hx0]⟩
  · intro x1 _ x2 _ h
    exact add_right_cancel h
  · intro y hy
    simp only [Finset.mem_filter] at hy
    refine ⟨y - x0, ?_, sub_add_cancel y x0⟩
    simp only [Finset.mem_filter]
    exact ⟨hHsub y hy.1 x0 hx0H, by rw [map_sub, hy.2, hx0, sub_self]⟩

/-- Orbit-stabilizer / rank-nullity cardinality identity for an additive map restricted to an
additive subgroup `H`. -/
lemma card_ker_mul_card_image_restrict {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    [Fintype A] (H : Finset A)
    (hHadd : ∀ x ∈ H, ∀ y ∈ H, x + y ∈ H) (hHsub : ∀ x ∈ H, ∀ y ∈ H, x - y ∈ H)
    (φ : A →+ B) :
    (H.filter fun x => φ x = 0).card * (H.image φ).card = H.card := by
  have h := Finset.card_eq_sum_card_fiberwise
    (s := H) (t := H.image φ) (f := φ) (fun x hx => Finset.mem_image_of_mem φ hx)
  have hconst : ∀ b ∈ H.image φ,
      (H.filter fun x => φ x = b).card = (H.filter fun x => φ x = 0).card := by
    intro b hb
    rcases Finset.mem_image.mp hb with ⟨x0, hx0H, hx0⟩
    exact card_fiber_restrict H hHadd hHsub φ ⟨x0, hx0H, hx0⟩
  rw [Finset.sum_congr rfl hconst, Finset.sum_const, smul_eq_mul, mul_comm] at h
  exact h.symm

/-! ### Explicit Trace `Tr_{L/K}` and Subfield Sets inside `L` -/

/-- The field trace `Tr_{L/K}(z) := ∑_{j=0}^{u-1} z^(Q^(2j))` for `L = 𝔽_{Q^(2u)}` over
`K = 𝔽_{Q^2}`. -/
def traceLK (Q u : ℕ) {L : Type*} [CommRing L] (z : L) : L :=
  ∑ j ∈ Finset.range u, z ^ (Q ^ (2 * j))

lemma traceLK_zero (Q u : ℕ) {L : Type*} [CommRing L] (hQ : 1 ≤ Q) :
    traceLK Q u (0 : L) = 0 := by
  unfold traceLK
  refine Finset.sum_eq_zero fun j _ => ?_
  exact zero_pow (pow_ne_zero _ (by omega))

lemma traceLK_add {p s u : ℕ} [Fact p.Prime] {L : Type*} [CommRing L] [CharP L p] (x y : L) :
    traceLK (p ^ s) u (x + y) = traceLK (p ^ s) u x + traceLK (p ^ s) u y := by
  unfold traceLK
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← pow_mul, add_pow_char_pow]

/-- Additive homomorphism version of `traceLK`. -/
def traceLKHom (p s u : ℕ) [Fact p.Prime] (L : Type*) [Field L] [CharP L p] : L →+ L where
  toFun := traceLK (p ^ s) u
  map_zero' := traceLK_zero (p ^ s) u (Nat.one_le_pow s p (Fact.out : Nat.Prime p).pos)
  map_add' := traceLK_add

lemma pow_Q_pow_two_mul_of_mem_K {Q : ℕ} {L : Type*} [CommRing L] {c : L}
    (hc : c ^ (Q ^ 2) = c) (j : ℕ) :
    c ^ (Q ^ (2 * j)) = c := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [show 2 * (j + 1) = 2 * j + 2 by omega, pow_add, pow_mul, ih, hc]

lemma traceLK_mul_of_mem_K {Q u : ℕ} {L : Type*} [CommRing L] {c : L}
    (hc : c ^ (Q ^ 2) = c) (z : L) :
    traceLK Q u (c * z) = c * traceLK Q u z := by
  unfold traceLK
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [mul_pow, pow_Q_pow_two_mul_of_mem_K hc j]

lemma traceLK_mem_K {p s u : ℕ} [Fact p.Prime] {L : Type*} [Field L] [Fintype L]
    [CharP L p] (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) (z : L) :
    (traceLK (p ^ s) u z) ^ ((p ^ s) ^ 2) = traceLK (p ^ s) u z := by
  set Q := p ^ s
  unfold traceLK
  rw [← pow_mul, sum_pow_char_pow p (s * 2)]
  have hterm : ∀ j : ℕ, (z ^ (Q ^ (2 * j))) ^ (p ^ (s * 2)) = z ^ (Q ^ (2 * (j + 1))) := by
    intro j
    rw [← pow_mul, show Q ^ (2 * j) * p ^ (s * 2) = Q ^ (2 * (j + 1)) by
      simp only [Q]; ring]
  simp_rw [hterm]
  have h1 := Finset.sum_range_succ (fun j => z ^ (Q ^ (2 * j))) u
  have h2 := Finset.sum_range_succ' (fun j => z ^ (Q ^ (2 * j))) u
  have htop : z ^ (Q ^ (2 * u)) = z := by
    rw [← hcard]
    exact FiniteField.pow_card z
  have hbot : z ^ (Q ^ (2 * 0)) = z := by simp
  rw [htop] at h1
  rw [hbot] at h2
  have hsum : ∑ j ∈ Finset.range u, z ^ (Q ^ (2 * (j + 1))) + z =
      ∑ j ∈ Finset.range u, z ^ (Q ^ (2 * j)) + z := by
    rw [← h2, h1]
  exact add_right_cancel hsum

/-- Telescoping identity: `Tr_{L/K}(w^(Q²) - w) = 0`. -/
lemma traceLK_artinSchreier {p s u : ℕ} [Fact p.Prime] {L : Type*} [Field L] [Fintype L]
    [CharP L p] (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) (w : L) :
    traceLK (p ^ s) u (w ^ ((p ^ s) ^ 2) - w) = 0 := by
  set Q := p ^ s
  have hsub : traceLK Q u (w ^ (Q ^ 2) - w) =
      ∑ j ∈ Finset.range u, (w ^ (Q ^ (2 * (j + 1))) - w ^ (Q ^ (2 * j))) := by
    rw [sub_eq_add_neg, traceLK_add]
    have hneg : traceLK Q u (-w) = -traceLK Q u w := by
      have := map_neg (traceLKHom p s u L) w
      exact this
    rw [hneg, ← sub_eq_add_neg]
    unfold traceLK
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← pow_mul, show Q ^ 2 * Q ^ (2 * j) = Q ^ (2 * (j + 1)) by ring]
  rw [hsub, Finset.sum_range_sub (fun j => w ^ (Q ^ (2 * j)))]
  simp only [mul_zero, pow_zero, pow_one]
  rw [← hcard, FiniteField.pow_card w, sub_self]

/-- Non-vanishing of `Tr_{L/K}` on `L` (degree `< |L|` polynomial argument). -/
lemma exists_traceLK_ne_zero {p s u : ℕ} [hp : Fact p.Prime] (hs : 1 ≤ s) (hu : 1 ≤ u)
    {L : Type*} [Field L] [Fintype L] (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) :
    ∃ x0 : L, traceLK (p ^ s) u x0 ≠ 0 := by
  set Q := p ^ s
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  let P : Polynomial L := ∑ j ∈ Finset.range u, Polynomial.X ^ (Q ^ (2 * j))
  have hcoeff : P.coeff (Q ^ (2 * (u - 1))) = 1 := by
    simp only [P]
    rw [poly_coeff_sum]
    rw [Finset.sum_eq_single (u - 1)]
    · rw [Polynomial.coeff_X_pow]; simp
    · intro j _ hne
      have hne_pow : Q ^ (2 * j) ≠ Q ^ (2 * (u - 1)) := by
        intro h
        have h1 := pow_right_injective hQ h
        omega
      rw [Polynomial.coeff_X_pow]
      simp [hne_pow.symm]
    · intro hmem
      exfalso
      exact hmem (Finset.mem_range.mpr (by omega))
  have hP0 : P ≠ 0 := by
    intro h0
    rw [h0, Polynomial.coeff_zero] at hcoeff
    exact zero_ne_one hcoeff
  have hdeg : P.natDegree ≤ Q ^ (2 * (u - 1)) := by
    refine le_trans (Polynomial.natDegree_sum_le _ _) (Finset.sup_le fun j hj => ?_)
    simp only [Function.comp_apply, Polynomial.natDegree_X_pow]
    exact Nat.pow_le_pow_right (by omega) (by have := Finset.mem_range.mp hj; omega)
  by_contra hall
  push Not at hall
  have hsub : (Finset.univ : Finset L) ⊆ P.roots.toFinset := by
    intro x _
    rw [Multiset.mem_toFinset, Polynomial.mem_roots hP0, Polynomial.IsRoot.def]
    simp only [P]
    rw [poly_eval_sum]
    simp only [Polynomial.eval_pow, Polynomial.eval_X]
    exact hall x
  have hcard_le : Fintype.card L ≤ P.natDegree := by
    calc Fintype.card L = (Finset.univ : Finset L).card := (Finset.card_univ).symm
      _ ≤ P.roots.toFinset.card := Finset.card_le_card hsub
      _ ≤ P.roots.card := Multiset.toFinset_card_le _
      _ ≤ P.natDegree := Polynomial.card_roots' P
  have hlt : Q ^ (2 * (u - 1)) < Q ^ (2 * u) :=
    Nat.pow_lt_pow_right (by omega : 1 < Q) (by omega)
  omega

/-- Every `t ∈ K` has exact fiber size `Q^(2u - 2)` under `traceLK Q u`. -/
lemma card_traceLK_fiber {p s u : ℕ} [hp : Fact p.Prime] (hs : 1 ≤ s) (hu : 1 ≤ u)
    {L : Type*} [Field L] [Fintype L] [CharP L p]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) {t : L}
    (ht : t ^ ((p ^ s) ^ 2) = t) :
    (Finset.univ.filter fun x : L => traceLK (p ^ s) u x = t).card =
      (p ^ s) ^ (2 * u - 2) := by
  set Q := p ^ s
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  have hQ2_ge4 : 4 ≤ Q ^ 2 := by nlinarith
  have hQ2_pos : 0 < Q ^ 2 := by positivity
  set Kset : Finset L := Finset.univ.filter fun x : L => x ^ (Q ^ 2) = x
  have hKcard : Kset.card = Q ^ 2 := by
    have hdvd : Q ^ 2 - 1 ∣ Fintype.card L - 1 := by
      rw [hcard, pow_mul]
      exact sub_one_dvd_pow_sub_one (Q ^ 2) u
    have h1 := card_pow_succ_eq_self (L := L) hdvd (by omega)
    have heq : Q ^ 2 - 1 + 1 = Q ^ 2 := by omega
    simpa [Kset, heq] using h1
  obtain ⟨x0, hx0⟩ := exists_traceLK_ne_zero hs hu hcard
  have hsurj : ∀ y ∈ Kset, ∃ x : L, traceLK Q u x = y := by
    intro y hy
    have hyK : y ^ (Q ^ 2) = y := (Finset.mem_filter.mp hy).2
    have hx0K : (traceLK Q u x0) ^ (Q ^ 2) = traceLK Q u x0 := traceLK_mem_K hcard x0
    have hcoeffK : (y * (traceLK Q u x0)⁻¹) ^ (Q ^ 2) = y * (traceLK Q u x0)⁻¹ := by
      rw [mul_pow, hyK, inv_pow, hx0K]
    refine ⟨(y * (traceLK Q u x0)⁻¹) * x0, ?_⟩
    rw [traceLK_mul_of_mem_K hcoeffK, mul_assoc, inv_mul_cancel₀ hx0, mul_one]
  have himg : (Finset.univ : Finset L).image (traceLKHom p s u L) = Kset := by
    ext y
    simp only [Finset.mem_image, Finset.mem_univ, true_and, traceLKHom, AddMonoidHom.coe_mk,
      ZeroHom.coe_mk]
    constructor
    · rintro ⟨x, rfl⟩
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, traceLK_mem_K hcard x⟩
    · intro hy
      exact hsurj y hy
  have hmul := card_ker_mul_card_image_restrict (Finset.univ : Finset L)
    (fun _ _ _ _ => Finset.mem_univ _) (fun _ _ _ _ => Finset.mem_univ _)
    (traceLKHom p s u L)
  rw [himg, hKcard, Finset.card_univ, hcard] at hmul
  have hker : (Finset.univ.filter fun x : L => traceLK Q u x = 0).card = Q ^ (2 * u - 2) := by
    have hpow : Q ^ (2 * u) = Q ^ (2 * u - 2) * Q ^ 2 := by
      rw [← pow_add, show 2 * u - 2 + 2 = 2 * u by omega]
    rw [hpow] at hmul
    exact Nat.eq_of_mul_eq_mul_right hQ2_pos hmul
  have hfib := card_fiber_restrict (Finset.univ : Finset L)
    (fun _ _ _ _ => Finset.mem_univ _) (fun _ _ _ _ => Finset.mem_univ _)
    (traceLKHom p s u L) (b := t) (by
      rcases hsurj t (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ht⟩) with ⟨x, hx⟩
      exact ⟨x, Finset.mem_univ _, hx⟩)
  change (Finset.univ.filter fun x : L => traceLK Q u x = t).card =
    (Finset.univ.filter fun x : L => traceLK Q u x = 0).card at hfib
  rw [hfib, hker]

/-! ## Section 4: Lemma 2 (4-Line Frobenius Trace Identity) and Theorem 3 (Exact Multiplicities) -/

/-- Step 3 Frobenius-shift identity: for odd `u`, `(Tr_{L/K}(z))^Q = Tr_{L/K}(z^(Q^u))`. -/
lemma traceLK_pow_Q_eq_traceLK_pow_Q_pow_u {p s u : ℕ} [Fact p.Prime] (hu : Odd u)
    {L : Type*} [Field L] [Fintype L] [CharP L p]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) (z : L) :
    (traceLK (p ^ s) u z) ^ (p ^ s) = traceLK (p ^ s) u (z ^ ((p ^ s) ^ u)) := by
  set Q := p ^ s
  rcases hu with ⟨r, rfl⟩
  unfold traceLK
  rw [sum_pow_char_pow p s]
  have hL : ∑ j ∈ Finset.range (2 * r + 1), (z ^ (Q ^ (2 * j))) ^ Q =
      ∑ j ∈ Finset.range (2 * r + 1), z ^ (Q ^ (2 * j + 1)) := by
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← pow_mul, ← pow_succ]
  have hR : ∑ j ∈ Finset.range (2 * r + 1), (z ^ (Q ^ (2 * r + 1))) ^ (Q ^ (2 * j)) =
      ∑ j ∈ Finset.range (2 * r + 1), z ^ (Q ^ (2 * r + 1 + 2 * j)) := by
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← pow_mul, ← pow_add]
  rw [hL, hR]
  have hsplitL :
      ∑ j ∈ Finset.range (2 * r + 1), z ^ (Q ^ (2 * j + 1)) =
      ∑ j ∈ Finset.range r, z ^ (Q ^ (2 * j + 1)) +
      ∑ j ∈ Finset.range (r + 1), z ^ (Q ^ (2 * (r + j) + 1)) := by
    rw [show 2 * r + 1 = r + (r + 1) by omega, Finset.sum_range_add]
  have hsplitR :
      ∑ j ∈ Finset.range (2 * r + 1), z ^ (Q ^ (2 * r + 1 + 2 * j)) =
      ∑ j ∈ Finset.range (r + 1), z ^ (Q ^ (2 * r + 1 + 2 * j)) +
      ∑ i ∈ Finset.range r, z ^ (Q ^ (2 * r + 1 + 2 * (r + 1 + i))) := by
    rw [show 2 * r + 1 = (r + 1) + r by omega, Finset.sum_range_add]
  rw [hsplitL, hsplitR, add_comm]
  congr 1
  · refine Finset.sum_congr rfl fun j _ => ?_
    congr 2
    ring
  · refine Finset.sum_congr rfl fun i _ => ?_
    symm
    have hexp : 2 * r + 1 + 2 * (r + 1 + i) = 2 * (2 * r + 1) + (2 * i + 1) := by ring
    rw [hexp, pow_add, pow_mul, ← hcard, FiniteField.pow_card z]

/-- **Lemma 2 (Core Algebraic Identity):** For every `y ∈ L`, `T := Tr_{L/K}(y^a)` satisfies either
`T = 0` or `T^((Q² - 1)/k) = 1` (i.e., `T ∈ (K*)^k ∪ {0}`). -/
theorem lemma2_trace_in_kpow_or_zero {p s u k : ℕ} [hp : Fact p.Prime] (hs : 1 ≤ s)
    (hu : Odd u) (hk : k ∣ p ^ s + 1)
    {L : Type*} [Field L] [Fintype L] [CharP L p]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) (y : L) :
    let Q := p ^ s
    let T := traceLK Q u (y ^ aVal Q u k)
    T = 0 ∨ T ^ ((Q ^ 2 - 1) / k) = 1 := by
  intro Q T
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  have hu_pos : 1 ≤ u := by rcases hu with ⟨r, rfl⟩; omega
  have hQu_pos : 1 ≤ Q ^ u := Nat.one_le_pow u Q (by omega)
  by_cases hT : T = 0
  · exact Or.inl hT
  · right
    have hy0 : y ≠ 0 := by
      intro hy
      have ha_pos : 1 ≤ aVal Q u k := by
        have hmul := aVal_mul_mVal hu hk
        by_contra ha0
        have : aVal Q u k = 0 := by omega
        rw [this, zero_mul] at hmul
        omega
      have hz0 : y ^ aVal Q u k = 0 := by rw [hy, zero_pow (by omega)]
      have : T = 0 := by simp only [T, hz0, traceLK_zero Q u (by omega)]
      exact hT this
    set a := aVal Q u k
    set m := mVal Q k
    set z : L := y ^ a
    set ζ : L := z ^ (Q ^ u - 1)
    -- Step 1: ζ^m = 1
    have hζm : ζ ^ m = 1 := by
      have hmul1 : a * (Q ^ u - 1) * m = Q ^ (2 * u) - 1 := by
        calc a * (Q ^ u - 1) * m
            = (a * m) * (Q ^ u - 1) := by ring
          _ = (Q ^ u + 1) * (Q ^ u - 1) := by rw [aVal_mul_mVal hu hk]
          _ = Q ^ (2 * u) - 1 := by
              zify [hQu_pos, Nat.one_le_pow (2 * u) Q (by omega)]
              ring
      calc ζ ^ m = y ^ (a * (Q ^ u - 1) * m) := by simp only [ζ, z, ← pow_mul]
        _ = y ^ (Q ^ (2 * u) - 1) := by rw [hmul1]
        _ = y ^ (Fintype.card L - 1) := by rw [hcard]
        _ = 1 := FiniteField.pow_card_sub_one_eq_one y hy0
    -- Step 2: ζ ∈ K (i.e. ζ^(Q^2) = ζ)
    have hζK : ζ ^ (Q ^ 2) = ζ := by
      have hm_dvd : m ∣ Q ^ 2 - 1 := by
        have h1 : m ∣ Q + 1 := ⟨k, by rw [mul_comm]; exact (Nat.mul_div_cancel' hk).symm⟩
        have h2 : Q + 1 ∣ Q ^ 2 - 1 := ⟨Q - 1, by
          zify [show 1 ≤ Q by omega, show 1 ≤ Q ^ 2 by nlinarith]; ring⟩
        exact dvd_trans h1 h2
      rcases hm_dvd with ⟨c, hc⟩
      have hζ1 : ζ ^ (Q ^ 2 - 1) = 1 := by rw [hc, pow_mul, hζm, one_pow]
      calc ζ ^ (Q ^ 2) = ζ ^ ((Q ^ 2 - 1) + 1) := by rw [Nat.sub_add_cancel (by nlinarith)]
        _ = ζ ^ (Q ^ 2 - 1) * ζ := pow_succ ζ (Q ^ 2 - 1)
        _ = ζ := by rw [hζ1, one_mul]
    -- Step 3: T^Q = ζ * T
    have hTQ : T ^ Q = ζ * T := by
      have hzpow : z ^ (Q ^ u) = ζ * z := by
        calc z ^ (Q ^ u) = z ^ ((Q ^ u - 1) + 1) := by rw [Nat.sub_add_cancel hQu_pos]
          _ = z ^ (Q ^ u - 1) * z := pow_succ z (Q ^ u - 1)
      calc T ^ Q = traceLK Q u (z ^ (Q ^ u)) :=
            traceLK_pow_Q_eq_traceLK_pow_Q_pow_u hu hcard z
        _ = traceLK Q u (ζ * z) := by rw [hzpow]
        _ = ζ * T := traceLK_mul_of_mem_K hζK z
    -- Step 4: T^(Q - 1) = ζ ⇒ T^((Q^2 - 1)/k) = 1
    have hTQ1 : T ^ (Q - 1) = ζ := by
      have hmul : T ^ (Q - 1) * T = ζ * T := by
        rw [← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ Q), hTQ]
      exact mul_right_cancel₀ hT hmul
    have hexp_eq : (Q ^ 2 - 1) / k = (Q - 1) * m := by
      have h1 : Q ^ 2 - 1 = (Q - 1) * (Q + 1) := by
        zify [show 1 ≤ Q by omega, show 1 ≤ Q ^ 2 by nlinarith]; ring
      dsimp only [m, mVal]
      rw [h1, Nat.mul_div_assoc (Q - 1) hk]
    rw [hexp_eq, pow_mul, hTQ1, hζm]

/-- Helper: cardinality of the non-`k`-th-power subset `K* \ (K*)^k` inside `L`. -/
lemma card_K_nonkpow {p s u k : ℕ} [hp : Fact p.Prime] (hs : 1 ≤ s)
    (hk2 : 2 ≤ k) (hk : k ∣ p ^ s + 1)
    {L : Type*} [Field L] [Fintype L]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) :
    let Q := p ^ s
    (Finset.univ.filter fun t : L =>
      t ≠ 0 ∧ t ^ (Q ^ 2) = t ∧ t ^ ((Q ^ 2 - 1) / k) ≠ 1).card =
    (k - 1) * ((Q ^ 2 - 1) / k) := by
  intro Q
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  have hQ2_ge4 : 4 ≤ Q ^ 2 := by nlinarith
  change k ∣ Q + 1 at hk
  have hQ2_dvd_L : Q ^ 2 - 1 ∣ Fintype.card L - 1 := by
    rw [hcard, pow_mul]
    exact sub_one_dvd_pow_sub_one (Q ^ 2) u
  have hk_dvd_Q2 : k ∣ Q ^ 2 - 1 := by
    have h2 : Q + 1 ∣ Q ^ 2 - 1 := ⟨Q - 1, by
      zify [show 1 ≤ Q by omega, show 1 ≤ Q ^ 2 by nlinarith]; ring⟩
    exact dvd_trans hk h2
  have hm_dvd_Q2 : (Q ^ 2 - 1) / k ∣ Q ^ 2 - 1 :=
    ⟨k, by rw [mul_comm]; exact (Nat.mul_div_cancel' hk_dvd_Q2).symm⟩
  have hm_pos : 0 < (Q ^ 2 - 1) / k := by
    have hk_le : k ≤ Q + 1 := Nat.le_of_dvd (by omega) hk
    have hQ2_ge : Q + 2 ≤ Q ^ 2 := by nlinarith
    exact Nat.div_pos (by omega) (by omega)
  set Kstar := Finset.univ.filter fun t : L => t ≠ 0 ∧ t ^ (Q ^ 2 - 1) = 1
  set Kpow := Finset.univ.filter fun t : L => t ≠ 0 ∧ t ^ ((Q ^ 2 - 1) / k) = 1
  have hsub : Kpow ⊆ Kstar := by
    intro t ht
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Kpow, Kstar] at ht ⊢
    refine ⟨ht.1, ?_⟩
    rw [← Nat.mul_div_cancel' hk_dvd_Q2, mul_comm, pow_mul, ht.2, one_pow]
  have hdiff : (Finset.univ.filter fun t : L =>
      t ≠ 0 ∧ t ^ (Q ^ 2) = t ∧ t ^ ((Q ^ 2 - 1) / k) ≠ 1) = Kstar \ Kpow := by
    ext t
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_sdiff, Kstar, Kpow]
    constructor
    · rintro ⟨ht0, htK, htnp⟩
      refine ⟨⟨ht0, ?_⟩, fun h => htnp h.2⟩
      have hmul : t ^ (Q ^ 2 - 1) * t = 1 * t := by
        rw [← pow_succ, Nat.sub_add_cancel (by omega), one_mul, htK]
      exact mul_right_cancel₀ ht0 hmul
    · rintro ⟨⟨ht0, ht1⟩, hnot⟩
      refine ⟨ht0, ?_, fun h => hnot ⟨ht0, h⟩⟩
      rw [← Nat.sub_add_cancel (show 1 ≤ Q ^ 2 by omega), pow_succ, ht1, one_mul]
  rw [hdiff, Finset.card_sdiff, Finset.inter_eq_left.mpr hsub]
  rw [card_nonzero_pow_eq_one hQ2_dvd_L (by omega)]
  rw [card_nonzero_pow_eq_one (dvd_trans hm_dvd_Q2 hQ2_dvd_L) hm_pos]
  have hmul : k * ((Q ^ 2 - 1) / k) = Q ^ 2 - 1 := Nat.mul_div_cancel' hk_dvd_Q2
  zify [show (Q ^ 2 - 1) / k ≤ Q ^ 2 - 1 from Nat.div_le_self _ _,
    show 1 ≤ k by omega] at hmul ⊢
  nlinarith

/-- Cardinality of the bad set `B := {α ∈ L : Tr_{L/K}(α) ∈ K* \ (K*)^k}`. -/
lemma card_badSet {p s u k : ℕ} [hp : Fact p.Prime] (hs : 1 ≤ s) (hu : 1 ≤ u)
    (hk2 : 2 ≤ k) (hk : k ∣ p ^ s + 1)
    {L : Type*} [Field L] [Fintype L] [CharP L p]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) :
    let Q := p ^ s
    (Finset.univ.filter fun α : L =>
      traceLK Q u α ≠ 0 ∧ (traceLK Q u α) ^ ((Q ^ 2 - 1) / k) ≠ 1).card =
    (k - 1) * ((Q ^ 2 - 1) / k) * Q ^ (2 * u - 2) := by
  intro Q
  set B := Finset.univ.filter fun α : L =>
    traceLK Q u α ≠ 0 ∧ (traceLK Q u α) ^ ((Q ^ 2 - 1) / k) ≠ 1
  set Kn := Finset.univ.filter fun t : L =>
    t ≠ 0 ∧ t ^ (Q ^ 2) = t ∧ t ^ ((Q ^ 2 - 1) / k) ≠ 1
  have hmap : ∀ α ∈ B, traceLK Q u α ∈ Kn := by
    intro α hα
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, B, Kn] at hα ⊢
    exact ⟨hα.1, traceLK_mem_K hcard α, hα.2⟩
  have hfib := Finset.card_eq_sum_card_fiberwise (s := B) (t := Kn) (f := traceLK Q u) hmap
  have hconst : ∀ t ∈ Kn,
      (B.filter fun α => traceLK Q u α = t).card = Q ^ (2 * u - 2) := by
    intro t ht
    have ht' := (Finset.mem_filter.mp ht).2
    have hfilt : B.filter (fun α => traceLK Q u α = t) =
        Finset.univ.filter (fun α => traceLK Q u α = t) := by
      ext α
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, B]
      constructor
      · exact fun h => h.2
      · intro h; rw [h]; exact ⟨⟨ht'.1, ht'.2.2⟩, rfl⟩
    rw [hfilt]
    exact card_traceLK_fiber hs hu hcard ht'.2.1
  rw [hfib, Finset.sum_congr rfl hconst, Finset.sum_const, smul_eq_mul,
    card_K_nonkpow hs hk2 hk hcard]

/-- **Lemma 2 (Immediate TV Lower Bound):**
For every `Q = p^s`, odd `u ≥ 3`, `k ≥ 2` dividing `Q + 1`, and `n ≥ 2`,
`d_TV(f_n(U_{Lⁿ}), U_L) ≥ ((k - 1)/k) * ((Q² - 1)/Q²)`. -/
theorem lemma2_tvDist_ge {n p s u k : ℕ} [hp : Fact p.Prime] (hn : 2 ≤ n) (hs : 1 ≤ s)
    (hu : Odd u) (hk2 : 2 ≤ k) (hk : k ∣ p ^ s + 1)
    {L : Type*} [Field L] [Fintype L]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) :
    let Q := p ^ s
    ((k - 1 : ℝ) / (k : ℝ)) * (((Q : ℝ) ^ 2 - 1) / (Q : ℝ) ^ 2) ≤
      tvDist (counterexamplePoly n Q (aVal Q u k) hn L) := by
  intro Q
  have hu_pos : 1 ≤ u := by rcases hu with ⟨r, rfl⟩; omega
  have hchar : CharP L p := by
    apply charP_of_card_eq_prime_pow hp.out (m := s * (2 * u))
    rw [pow_mul, hcard]
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  change k ∣ Q + 1 at hk
  set a := aVal Q u k
  set B := Finset.univ.filter fun α : L =>
    traceLK Q u α ≠ 0 ∧ (traceLK Q u α) ^ ((Q ^ 2 - 1) / k) ≠ 1
  have hzero : ∀ α ∈ B, fiberCard (counterexamplePoly n Q a hn L) α = 0 := by
    intro α hα
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, B] at hα
    unfold fiberCard
    rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
    intro x _ hx
    have hev : MvPolynomial.eval x (counterexamplePoly n Q a hn L) =
        (MvPolynomial.eval x (linComb n L)) ^ (Q ^ 2) - MvPolynomial.eval x (linComb n L) +
          (x ⟨1, by omega⟩) ^ a := by
      simp [counterexamplePoly]
    rw [hev] at hx
    have htr : traceLK Q u α = traceLK Q u ((x ⟨1, by omega⟩) ^ a) := by
      rw [← hx, traceLK_add, traceLK_artinSchreier hcard, zero_add]
    rcases lemma2_trace_in_kpow_or_zero hs hu hk hcard (x ⟨1, by omega⟩) with h0 | h1
    · exact hα.1 (htr.trans h0)
    · exact hα.2 (by rw [htr]; exact h1)
  have hge := tvDist_ge_of_zero_fibers (counterexamplePoly n Q a hn L) B hzero
  have hBcard : (B.card : ℝ) / (Fintype.card L : ℝ) =
      ((k - 1 : ℝ) / (k : ℝ)) * (((Q : ℝ) ^ 2 - 1) / (Q : ℝ) ^ 2) := by
    rw [card_badSet hs hu_pos hk2 hk hcard, hcard]
    have hk_dvd_Q2 : k ∣ Q ^ 2 - 1 :=
      dvd_trans hk ⟨Q - 1, by zify [show 1 ≤ Q by omega, show 1 ≤ Q ^ 2 by nlinarith]; ring⟩
    have hdiv_cast : (((Q ^ 2 - 1) / k : ℕ) : ℝ) = ((Q : ℝ) ^ 2 - 1) / (k : ℝ) := by
      rw [Nat.cast_div hk_dvd_Q2 (by positivity)]
      rw [Nat.cast_sub (by nlinarith : 1 ≤ Q ^ 2), Nat.cast_pow, Nat.cast_one]
    have hkm1 : ((k - 1 : ℕ) : ℝ) = (k : ℝ) - 1 := Nat.cast_sub (by omega)
    change ((k - 1 : ℕ) * ((Q ^ 2 - 1) / k) * Q ^ (2 * u - 2) : ℕ) / ((Q ^ (2 * u) : ℕ) : ℝ) =
      ((k - 1 : ℝ) / (k : ℝ)) * (((Q : ℝ) ^ 2 - 1) / (Q : ℝ) ^ 2)
    push_cast
    rw [hdiv_cast, hkm1, show (Q : ℝ) ^ (2 * u) = (Q : ℝ) ^ (2 * u - 2) * (Q : ℝ) ^ 2 by
      rw [← pow_add, show 2 * u - 2 + 2 = 2 * u by omega]]
    have hQpos : (0 : ℝ) < (Q : ℝ) := by positivity
    have hkpos : (0 : ℝ) < (k : ℝ) := by positivity
    field_simp
  rwa [← hBcard]

/-! ### Theorem 3: Exact Fiber Multiplicities `N_α(f_n)` and Exact TV Distance -/

/-- Exact change-of-variables reduction: `N_α(f_n) = |L|^(n - 2) * N_α(f_2)` for all `n ≥ 2`. -/
lemma fiberCard_fn_eq_mul_f2 {n Q a : ℕ} (hn : 2 ≤ n) {L : Type*} [Field L] [Fintype L]
    (α : L) :
    fiberCard (counterexamplePoly n Q a hn L) α =
      (Fintype.card L) ^ (n - 2) * fiberCard (counterexamplePoly 2 Q a (le_refl 2) L) α := by
  let Tail := {i : Fin n // 2 ≤ i.val}
  let ψ : (Fin n → L) ≃ (Fin 2 → L) × (Tail → L) :=
    { toFun := fun x =>
        (fun k => if k = 0 then
            ∑ i ∈ Finset.univ.filter (fun i : Fin n => i.val ≠ 1), x i
          else x ⟨1, by omega⟩,
         fun j => x j.1)
      invFun := fun ⟨p, tail⟩ i =>
        if h0 : i.val = 0 then
          p 0 - ∑ j : Tail, tail j
        else if h1 : i.val = 1 then
          p 1
        else
          tail ⟨i, by omega⟩
      left_inv := by
        intro x
        ext i
        by_cases h0 : i.val = 0
        · simp only [h0, ↓reduceDIte, ↓reduceIte]
          have hi0 : i = ⟨0, by omega⟩ := Fin.ext h0
          rw [hi0]
          set S := Finset.univ.filter (fun j : Fin n => j.val ≠ 1)
          have hmem : (⟨0, by omega⟩ : Fin n) ∈ S := by simp [S]
          rw [← Finset.add_sum_erase _ _ hmem]
          have htail : ∑ j : Tail, x j.1 = ∑ j ∈ S.erase ⟨0, by omega⟩, x j := by
            refine Finset.sum_bij (fun (j : Tail) _ => j.1) ?_ ?_ ?_ ?_
            · intro j _
              simp only [Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and, S]
              refine ⟨fun h => ?_, by have := j.2; omega⟩
              have hval := congrArg Fin.val h
              have hj2 := j.2
              simp only at hval
              omega
            · intro j1 _ j2 _ h; exact Subtype.ext h
            · intro j hj
              simp only [Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and, S] at hj
              have hj2 : 2 ≤ j.val := by
                have hne0 : j.val ≠ 0 := fun h => hj.1 (Fin.ext h)
                omega
              exact ⟨⟨j, hj2⟩, Finset.mem_univ _, rfl⟩
            · intro _ _; rfl
          rw [htail, add_sub_cancel_right]
        · by_cases h1 : i.val = 1
          · have hi1 : i = ⟨1, by omega⟩ := Fin.ext h1
            simp [hi1]
          · simp [h0, h1]
      right_inv := by
        rintro ⟨p, tail⟩
        ext k
        · fin_cases k
          · simp only [Fin.zero_eta, ↓reduceIte]
            set S := Finset.univ.filter (fun j : Fin n => j.val ≠ 1)
            have hmem : (⟨0, by omega⟩ : Fin n) ∈ S := by simp [S]
            rw [← Finset.add_sum_erase _ _ hmem]
            simp only [↓reduceDIte]
            have htail : ∑ j ∈ S.erase ⟨0, by omega⟩,
                (if h0 : j.val = 0 then p 0 - ∑ t : Tail, tail t
                 else if h1 : j.val = 1 then p 1
                 else tail ⟨j, by omega⟩) = ∑ t : Tail, tail t := by
              symm
              refine Finset.sum_bij (fun (t : Tail) _ => t.1) ?_ ?_ ?_ ?_
              · intro t _
                simp only [Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and, S]
                refine ⟨fun h => ?_, by have := t.2; omega⟩
                have hval := congrArg Fin.val h
                have ht2 := t.2
                simp only at hval
                omega
              · intro t1 _ t2 _ h; exact Subtype.ext h
              · intro j hj
                simp only [Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and, S] at hj
                have hj2 : 2 ≤ j.val := by
                  have hne0 : j.val ≠ 0 := fun h => hj.1 (Fin.ext h)
                  omega
                exact ⟨⟨j, hj2⟩, Finset.mem_univ _, rfl⟩
              · intro t _
                have h0 : t.1.val ≠ 0 := by have := t.2; omega
                have h1 : t.1.val ≠ 1 := by have := t.2; omega
                simp [h0, h1]
            rw [htail, sub_add_cancel]
          · simp
        · have h0 : k.1.val ≠ 0 := by have := k.2; omega
          have h1 : k.1.val ≠ 1 := by have := k.2; omega
          simp [h0, h1] }
  have heval : ∀ x : Fin n → L,
      MvPolynomial.eval x (counterexamplePoly n Q a hn L) =
      MvPolynomial.eval (ψ x).1 (counterexamplePoly 2 Q a (le_refl 2) L) := by
    intro x
    rw [counterexamplePoly_two]
    simp [counterexamplePoly, linComb, ψ]
  unfold fiberCard
  have hbij :
      (Finset.univ.filter fun x : Fin n → L =>
        MvPolynomial.eval x (counterexamplePoly n Q a hn L) = α).card =
      ((Finset.univ.filter fun p : Fin 2 → L =>
        MvPolynomial.eval p (counterexamplePoly 2 Q a (le_refl 2) L) = α) ×ˢ
        (Finset.univ : Finset (Tail → L))).card := by
    refine Finset.card_bij (fun x _ => ψ x) ?_ ?_ ?_
    · intro x hx
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_product] at hx ⊢
      rw [← heval x]
      exact ⟨hx, trivial⟩
    · intro x1 _ x2 _ h; exact ψ.injective h
    · rintro ⟨p, tail⟩ hpt
      simp only [Finset.mem_product, Finset.mem_filter, Finset.mem_univ, true_and] at hpt
      refine ⟨ψ.symm (p, tail), ?_, ψ.apply_symm_apply _⟩
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      rw [heval, ψ.apply_symm_apply]
      exact hpt.1
  rw [hbij, Finset.card_product, Finset.card_univ, Fintype.card_fun]
  have hcardTail : Fintype.card Tail = n - 2 := by
    have hbijT : Fintype.card Tail = (Finset.Ico 2 n).card := by
      rw [← Finset.card_univ]
      refine Finset.card_bij (fun (j : Tail) _ => j.1.val) ?_ ?_ ?_
      · intro j _; exact Finset.mem_Ico.mpr ⟨j.2, j.1.2⟩
      · intro j1 _ j2 _ h; exact Subtype.ext (Fin.ext h)
      · intro m hm
        rcases Finset.mem_Ico.mp hm with ⟨hm2, hmn⟩
        exact ⟨⟨⟨m, hmn⟩, hm2⟩, Finset.mem_univ _, rfl⟩
    rw [hbijT, Nat.card_Ico]
  rw [hcardTail, mul_comm]

/-- Consequently `d_TV(f_n) = d_TV(f_2)` identically for all `n ≥ 2`. -/
lemma tvDist_fn_eq_f2 {n Q a : ℕ} (hn : 2 ≤ n) {L : Type*} [Field L] [Fintype L] :
    tvDist (counterexamplePoly n Q a hn L) = tvDist (counterexamplePoly 2 Q a (le_refl 2) L) := by
  unfold tvDist
  congr 1
  refine Finset.sum_congr rfl fun α _ => ?_
  rw [fiberCard_fn_eq_mul_f2 hn α]
  set q : ℝ := (Fintype.card L : ℝ)
  have hq : q ≠ 0 := Nat.cast_ne_zero.mpr (Fintype.card_pos (α := L)).ne'
  have hpow : q ^ n = q ^ (n - 2) * q ^ 2 := by
    rw [← pow_add, show n - 2 + 2 = n by omega]
  have hqn2 : q ^ (n - 2) ≠ 0 := pow_ne_zero _ hq
  change |((Fintype.card L ^ (n - 2) * fiberCard (counterexamplePoly 2 Q a (le_refl 2) L) α : ℕ) : ℝ) /
      q ^ n - 1 / q| = |(fiberCard (counterexamplePoly 2 Q a (le_refl 2) L) α : ℝ) / q ^ 2 - 1 / q|
  push_cast
  have hq_eq : (Fintype.card L : ℝ) = q := rfl
  rw [hq_eq, hpow]
  congr 1
  field_simp

/-- Step 1 of Theorem 3: `N_α(f_2) = Q² * |{y ∈ L : Tr_{L/K}(y^a) = Tr_{L/K}(α)}|`. -/
lemma theorem3_step1_fiberCard_f2 {p s u a : ℕ} [hp : Fact p.Prime] (hs : 1 ≤ s) (hu : 1 ≤ u)
    {L : Type*} [Field L] [Fintype L] [CharP L p]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) (α : L) :
    let Q := p ^ s
    fiberCard (counterexamplePoly 2 Q a (le_refl 2) L) α =
      Q ^ 2 * (Finset.univ.filter fun y : L => traceLK Q u (y ^ a) = traceLK Q u α).card := by
  intro Q
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  have hQ2_ge4 : 4 ≤ Q ^ 2 := by nlinarith
  let φ : L →+ L :=
    { toFun := fun w => w ^ (Q ^ 2) - w
      map_zero' := by simp [zero_pow (by positivity : Q ^ 2 ≠ 0)]
      map_add' := fun x y => by
        rw [show Q ^ 2 = p ^ (s * 2) by simp only [Q]; ring, add_pow_char_pow]
        ring }
  have hkerφ : (Finset.univ.filter fun w : L => φ w = 0).card = Q ^ 2 := by
    have hset : (Finset.univ.filter fun w : L => φ w = 0) =
        Finset.univ.filter fun w : L => w ^ (Q ^ 2) = w := by
      ext w; simp [φ, sub_eq_zero]
    rw [hset]
    have hdvd : Q ^ 2 - 1 ∣ Fintype.card L - 1 := by
      rw [hcard, pow_mul]
      exact sub_one_dvd_pow_sub_one (Q ^ 2) u
    have h1 := card_pow_succ_eq_self (L := L) hdvd (by omega)
    have heq : Q ^ 2 - 1 + 1 = Q ^ 2 := by omega
    simpa [heq] using h1
  have himg_sub : (Finset.univ : Finset L).image φ ⊆
      Finset.univ.filter (fun v : L => traceLK Q u v = 0) := by
    intro v hv
    rcases Finset.mem_image.mp hv with ⟨w, _, rfl⟩
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, traceLK_artinSchreier hcard w⟩
  have hkerTr : (Finset.univ.filter fun v : L => traceLK Q u v = 0).card = Q ^ (2 * u - 2) :=
    card_traceLK_fiber hs hu hcard (by rw [zero_pow (by positivity : Q ^ 2 ≠ 0)])
  have himg_card : ((Finset.univ : Finset L).image φ).card = Q ^ (2 * u - 2) := by
    have hmul := card_ker_mul_card_image_restrict (Finset.univ : Finset L)
      (fun _ _ _ _ => Finset.mem_univ _) (fun _ _ _ _ => Finset.mem_univ _) φ
    rw [hkerφ, Finset.card_univ, hcard] at hmul
    have hpow : Q ^ (2 * u) = Q ^ 2 * Q ^ (2 * u - 2) := by
      rw [← pow_add, show 2 + (2 * u - 2) = 2 * u by omega]
    rw [hpow] at hmul
    exact Nat.eq_of_mul_eq_mul_left (by positivity : 0 < Q ^ 2) hmul
  have himg_eq : (Finset.univ : Finset L).image φ =
      Finset.univ.filter (fun v : L => traceLK Q u v = 0) :=
    Finset.eq_of_subset_of_card_le himg_sub (by rw [himg_card, hkerTr])
  have hφ_fiber : ∀ v : L,
      (Finset.univ.filter fun w : L => φ w = v).card =
      if traceLK Q u v = 0 then Q ^ 2 else 0 := by
    intro v
    by_cases hv : traceLK Q u v = 0
    · simp only [hv, ↓reduceIte]
      have hmem : v ∈ (Finset.univ : Finset L).image φ := by
        rw [himg_eq]
        exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hv⟩
      rcases Finset.mem_image.mp hmem with ⟨w0, _, hw0⟩
      rw [card_fiber_restrict (Finset.univ : Finset L)
        (fun _ _ _ _ => Finset.mem_univ _) (fun _ _ _ _ => Finset.mem_univ _)
        φ ⟨w0, Finset.mem_univ _, hw0⟩, hkerφ]
    · simp only [hv, ↓reduceIte]
      rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro w _ hw
      have hmem : v ∈ (Finset.univ : Finset L).image φ :=
        Finset.mem_image.mpr ⟨w, Finset.mem_univ _, hw⟩
      rw [himg_eq] at hmem
      exact hv (Finset.mem_filter.mp hmem).2
  -- Partition `(Fin 2 → L)` by `y = x 1` and count `w = x 0`
  unfold fiberCard
  have hbij :
      (Finset.univ.filter fun x : Fin 2 → L =>
        MvPolynomial.eval x (counterexamplePoly 2 Q a (le_refl 2) L) = α).card =
      ∑ y : L, (Finset.univ.filter fun w : L => φ w = α - y ^ a).card := by
    have hprod :
        (Finset.univ.filter fun x : Fin 2 → L =>
          MvPolynomial.eval x (counterexamplePoly 2 Q a (le_refl 2) L) = α).card =
        ((Finset.univ : Finset L).sigma fun y =>
          Finset.univ.filter fun w : L => φ w = α - y ^ a).card := by
      refine Finset.card_bij (fun x _ => ⟨x 1, x 0⟩) ?_ ?_ ?_
      · intro x hx
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_sigma,
          counterexamplePoly_two, map_add, map_sub, map_pow, MvPolynomial.eval_X, φ] at hx ⊢
        exact eq_sub_of_add_eq hx
      · intro x1 _ x2 _ h
        ext i
        fin_cases i
        · exact congrArg Sigma.snd h
        · exact congrArg Sigma.fst h
      · rintro ⟨y, w⟩ hmem
        simp only [Finset.mem_sigma, Finset.mem_univ, Finset.mem_filter, true_and, φ] at hmem
        refine ⟨![w, y], ?_, rfl⟩
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, counterexamplePoly_two,
          map_add, map_sub, map_pow, MvPolynomial.eval_X, Matrix.cons_val_zero, Matrix.cons_val_one]
        change w ^ Q ^ 2 - w = α - y ^ a at hmem
        rw [hmem, sub_add_cancel]
    rw [hprod, Finset.card_sigma]
  rw [hbij]
  have hcond : ∀ y : L,
      (traceLK Q u (α - y ^ a) = 0) ↔ (traceLK Q u (y ^ a) = traceLK Q u α) := by
    intro y
    have hsub : traceLK Q u (α - y ^ a) = traceLK Q u α - traceLK Q u (y ^ a) :=
      map_sub (traceLKHom p s u L) α (y ^ a)
    rw [hsub, sub_eq_zero, eq_comm]
  simp_rw [hφ_fiber, hcond]
  rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const, smul_eq_mul, mul_comm]

/-- Helper for Step 2 of Theorem 3: for any `e ∈ E` (`e^(Q^u) = e`), `e^(Q^m) = e^(Q^(m % u))`. -/
lemma pow_Q_pow_mod_of_mem_E {Q u : ℕ} {L : Type*} [CommRing L] {e : L}
    (he : e ^ (Q ^ u) = e) (m : ℕ) :
    e ^ (Q ^ m) = e ^ (Q ^ (m % u)) := by
  have haux : ∀ q r : ℕ, e ^ (Q ^ (u * q + r)) = e ^ (Q ^ r) := by
    intro q
    induction q with
    | zero => intro r; simp
    | succ q ih =>
      intro r
      rw [show u * (q + 1) + r = u + (u * q + r) by ring, pow_add, pow_mul, he, ih]
  conv_lhs => rw [← Nat.div_add_mod m u]
  exact haux (m / u) (m % u)

/-- Helper for Step 2 of Theorem 3: for `c ≠ 0` and odd `u`, `e ↦ Tr_{L/K}(c * e)` does not
vanish identically on `E = {e ∈ L : e^(Q^u) = e}`. -/
lemma exists_mem_E_traceLK_mul_ne_zero {p s u : ℕ} [hp : Fact p.Prime] (hs : 1 ≤ s)
    (hu : Odd u) {L : Type*} [Field L] [Fintype L]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) {c : L} (hc : c ≠ 0) :
    let Q := p ^ s
    ∃ e0 : L, e0 ^ (Q ^ u) = e0 ∧ traceLK Q u (c * e0) ≠ 0 := by
  intro Q
  rcases hu with ⟨h, rfl⟩
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  set u := 2 * h + 1
  change Fintype.card L = Q ^ (2 * u) at hcard
  set Eset : Finset L := Finset.univ.filter fun e : L => e ^ (Q ^ u) = e
  have hEcard : Eset.card = Q ^ u := by
    have hdvd : Q ^ u - 1 ∣ Fintype.card L - 1 := by
      rw [hcard]
      exact ⟨Q ^ u + 1, by
        zify [Nat.one_le_pow u Q (by omega), Nat.one_le_pow (2 * u) Q (by omega)]; ring⟩
    have hQu2 : 2 ≤ Q ^ u := le_trans hQ
      (by simpa using Nat.pow_le_pow_right (by omega : 1 ≤ Q) (show 1 ≤ u by omega))
    have h1 := card_pow_succ_eq_self (L := L) hdvd (by omega)
    have heq : Q ^ u - 1 + 1 = Q ^ u := Nat.sub_add_cancel (Nat.one_le_pow u Q (by omega))
    simpa [Eset, heq] using h1
  let P : Polynomial L :=
    ∑ r ∈ Finset.range u, Polynomial.C (c ^ (Q ^ (2 * r))) * Polynomial.X ^ (Q ^ ((2 * r) % u))
  have hmod_unique : ∀ r ∈ Finset.range u, (2 * r) % u = 2 * h ↔ r = h := by
    intro r hr
    have hru : r < 2 * h + 1 := Finset.mem_range.mp hr
    dsimp only [u]
    constructor
    · intro hmod
      by_cases hlt : r < h
      · have : (2 * r) % (2 * h + 1) = 2 * r := Nat.mod_eq_of_lt (by omega)
        omega
      · by_cases heq : r = h
        · exact heq
        · have hgt : h < r := by omega
          have : (2 * r) % (2 * h + 1) = 2 * r - (2 * h + 1) := by
            have h1 : 2 * r = (2 * h + 1) + (2 * r - (2 * h + 1)) := by omega
            conv_lhs => rw [h1]
            rw [Nat.add_mod_left, Nat.mod_eq_of_lt (by omega)]
          omega
    · rintro rfl
      exact Nat.mod_eq_of_lt (by omega)
  have hcoeff : P.coeff (Q ^ (2 * h)) = c ^ (Q ^ (2 * h)) := by
    simp only [P]
    rw [poly_coeff_sum, Finset.sum_eq_single h]
    · have hm : (2 * h) % u = 2 * h := Nat.mod_eq_of_lt (by omega)
      rw [Polynomial.coeff_C_mul_X_pow]
      simp [hm]
    · intro r hr hne
      have hne_pow : Q ^ ((2 * r) % u) ≠ Q ^ (2 * h) := by
        intro heq
        have := pow_right_injective hQ heq
        exact hne ((hmod_unique r hr).mp this)
      rw [Polynomial.coeff_C_mul_X_pow]
      simp [hne_pow.symm]
    · intro hmem
      exfalso
      exact hmem (Finset.mem_range.mpr (by omega))
  have hP0 : P ≠ 0 := by
    intro h0
    rw [h0, Polynomial.coeff_zero] at hcoeff
    exact pow_ne_zero _ hc hcoeff.symm
  have hdeg : P.natDegree ≤ Q ^ (2 * h) := by
    refine le_trans (Polynomial.natDegree_sum_le _ _) (Finset.sup_le fun r _ => ?_)
    simp only [Function.comp_apply]
    refine le_trans (Polynomial.natDegree_C_mul_le _ _) ?_
    rw [Polynomial.natDegree_X_pow]
    exact Nat.pow_le_pow_right (by omega) (by have := Nat.mod_lt (2 * r) (by omega : 0 < u); omega)
  have heval : ∀ e ∈ Eset, P.eval e = traceLK Q u (c * e) := by
    intro e he
    have heE : e ^ (Q ^ u) = e := (Finset.mem_filter.mp he).2
    simp only [P, traceLK]
    rw [poly_eval_sum]
    refine Finset.sum_congr rfl fun r _ => ?_
    rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X,
      mul_pow, pow_Q_pow_mod_of_mem_E heE (2 * r)]
  by_contra hall
  push Not at hall
  have hsub : Eset ⊆ P.roots.toFinset := by
    intro e he
    rw [Multiset.mem_toFinset, Polynomial.mem_roots hP0, Polynomial.IsRoot.def, heval e he]
    exact hall e (Finset.mem_filter.mp he).2
  have hcard_le : Q ^ u ≤ Q ^ (2 * h) := by
    calc Q ^ u = Eset.card := hEcard.symm
      _ ≤ P.roots.toFinset.card := Finset.card_le_card hsub
      _ ≤ P.roots.card := Multiset.toFinset_card_le _
      _ ≤ P.natDegree := Polynomial.card_roots' P
      _ ≤ Q ^ (2 * h) := hdeg
  have hlt : Q ^ (2 * h) < Q ^ u := Nat.pow_lt_pow_right (by omega : 1 < Q) (by omega)
  omega

/-- Helper for Step 2 of Theorem 3: exact fiber size `Q^(u - 1)` of `e ↦ Tr_{L/K}(c * e)` on `E`
for any `c ≠ 0` with `ζ := c^(Q^u - 1)` satisfying `ζ^(Q + 1) = 1`. -/
lemma card_E_traceLK_mul_fiber {p s u : ℕ} [hp : Fact p.Prime] (hs : 1 ≤ s) (hu : Odd u)
    {L : Type*} [Field L] [Fintype L] [CharP L p]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u))
    {c : L} (hc : c ≠ 0) (hζ : (c ^ ((p ^ s) ^ u - 1)) ^ (p ^ s + 1) = 1)
    {t : L} (ht : t ^ (p ^ s) = c ^ ((p ^ s) ^ u - 1) * t) :
    let Q := p ^ s
    (Finset.univ.filter fun e : L => e ^ (Q ^ u) = e ∧ traceLK Q u (c * e) = t).card =
      Q ^ (u - 1) := by
  intro Q
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  change Fintype.card L = Q ^ (2 * u) at hcard
  have hu_pos : 1 ≤ u := by rcases hu with ⟨r, rfl⟩; omega
  have hQu_pos : 1 ≤ Q ^ u := Nat.one_le_pow u Q (by omega)
  set ζ : L := c ^ (Q ^ u - 1)
  have hζ0 : ζ ≠ 0 := pow_ne_zero _ hc
  have hζK : ζ ^ (Q ^ 2) = ζ := by
    have h1 : Q ^ 2 - 1 = (Q + 1) * (Q - 1) := by
      zify [show 1 ≤ Q by omega, show 1 ≤ Q ^ 2 by nlinarith]; ring
    have hζ1 : ζ ^ (Q ^ 2 - 1) = 1 := by rw [h1, pow_mul, hζ, one_pow]
    calc ζ ^ (Q ^ 2) = ζ ^ ((Q ^ 2 - 1) + 1) := by rw [Nat.sub_add_cancel (by nlinarith)]
      _ = ζ ^ (Q ^ 2 - 1) * ζ := pow_succ _ _
      _ = ζ := by rw [hζ1, one_mul]
  set Eset : Finset L := Finset.univ.filter fun e : L => e ^ (Q ^ u) = e
  set Vset : Finset L := Finset.univ.filter fun x : L => x ^ Q = ζ * x
  set FQset : Finset L := Finset.univ.filter fun x : L => x ^ Q = x
  have hEadd : ∀ x ∈ Eset, ∀ y ∈ Eset, x + y ∈ Eset := by
    intro x hx y hy
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Eset] at hx hy ⊢
    rw [show Q ^ u = p ^ (s * u) by simp only [Q]; ring, add_pow_char_pow]
    rw [show p ^ (s * u) = Q ^ u by simp only [Q]; ring, hx, hy]
  have hEsub : ∀ x ∈ Eset, ∀ y ∈ Eset, x - y ∈ Eset := by
    intro x hx y hy
    have hneg : (-y) ∈ Eset := by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Eset] at hy ⊢
      have h0 : (y + (-y)) ^ (Q ^ u) = y ^ (Q ^ u) + (-y) ^ (Q ^ u) := by
        rw [show Q ^ u = p ^ (s * u) by simp only [Q]; ring, add_pow_char_pow]
      rw [add_neg_cancel, zero_pow (by omega : Q ^ u ≠ 0), hy] at h0
      exact eq_neg_of_add_eq_zero_right h0.symm
    rw [sub_eq_add_neg]
    exact hEadd x hx (-y) hneg
  let Λ : L →+ L :=
    { toFun := fun e => traceLK Q u (c * e)
      map_zero' := by rw [mul_zero]; exact traceLK_zero Q u (by omega)
      map_add' := fun x y => by rw [mul_add]; exact traceLK_add _ _ }
  -- Λ maps Eset into Vset
  have hΛ_mem : ∀ e ∈ Eset, Λ e ∈ Vset := by
    intro e he
    have heE : e ^ (Q ^ u) = e := (Finset.mem_filter.mp he).2
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Vset, Λ, AddMonoidHom.coe_mk,
      ZeroHom.coe_mk]
    have hce : (c * e) ^ (Q ^ u) = ζ * (c * e) := by
      rw [mul_pow, heE]
      calc c ^ (Q ^ u) * e = c ^ ((Q ^ u - 1) + 1) * e := by rw [Nat.sub_add_cancel hQu_pos]
        _ = (c ^ (Q ^ u - 1) * c) * e := by rw [pow_succ]
        _ = ζ * (c * e) := by ring
    calc (traceLK Q u (c * e)) ^ Q
        = traceLK Q u ((c * e) ^ (Q ^ u)) :=
          traceLK_pow_Q_eq_traceLK_pow_Q_pow_u hu hcard (c * e)
      _ = traceLK Q u (ζ * (c * e)) := by rw [hce]
      _ = ζ * traceLK Q u (c * e) := traceLK_mul_of_mem_K hζK (c * e)
  -- Surjectivity of Λ : Eset → Vset
  obtain ⟨e0, he0E, he0nz⟩ := exists_mem_E_traceLK_mul_ne_zero hs hu hcard hc
  have he0nz' : Λ e0 ≠ 0 := he0nz
  have he0V : (Λ e0) ^ Q = ζ * Λ e0 := (Finset.mem_filter.mp (hΛ_mem e0
    (Finset.mem_filter.mpr ⟨Finset.mem_univ _, he0E⟩))).2
  have hsurj : ∀ x ∈ Vset, ∃ e ∈ Eset, Λ e = x := by
    intro x hx
    have hxV : x ^ Q = ζ * x := (Finset.mem_filter.mp hx).2
    set lam : L := x * (Λ e0)⁻¹
    have hlamQ : lam ^ Q = lam := by
      simp only [lam, mul_pow, inv_pow, hxV, he0V]
      field_simp [hζ0, he0nz']
    have hlam_pow : ∀ m : ℕ, lam ^ (Q ^ m) = lam := by
      intro m
      induction m with
      | zero => simp
      | succ m ih => rw [pow_succ, pow_mul, ih, hlamQ]
    have hlamE : lam * e0 ∈ Eset := by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Eset]
      rw [mul_pow, hlam_pow u, he0E]
    refine ⟨lam * e0, hlamE, ?_⟩
    simp only [Λ, AddMonoidHom.coe_mk, ZeroHom.coe_mk]
    rw [show c * (lam * e0) = lam * (c * e0) by ring,
      traceLK_mul_of_mem_K (hlam_pow 2), show traceLK Q u (c * e0) = Λ e0 from rfl]
    simp only [lam, mul_assoc]
    rw [inv_mul_cancel₀ he0nz', mul_one]
  have himg : Eset.image Λ = Vset := by
    ext x
    simp only [Finset.mem_image]
    constructor
    · rintro ⟨e, he, rfl⟩; exact hΛ_mem e he
    · exact hsurj x
  -- Compute |Vset| = Q via β ∈ Lˣ with β^(Q - 1) = ζ
  have hVcard : Vset.card = Q := by
    have hQ1_dvd : Q - 1 ∣ Fintype.card Lˣ := by
      rw [Fintype.card_units, hcard]
      exact sub_one_dvd_pow_sub_one Q (2 * u)
    have hζ_div : (Units.mk0 ζ hζ0) ^ (Fintype.card Lˣ / (Q - 1)) = 1 := by
      have hdvd : Q + 1 ∣ Fintype.card Lˣ / (Q - 1) := by
        have hQ2_dvd : Q ^ 2 - 1 ∣ Fintype.card Lˣ := by
          rw [Fintype.card_units, hcard, pow_mul]
          exact sub_one_dvd_pow_sub_one (Q ^ 2) u
        have hfact : Q ^ 2 - 1 = (Q - 1) * (Q + 1) := by
          zify [show 1 ≤ Q by omega, show 1 ≤ Q ^ 2 by nlinarith]; ring
        rcases hQ2_dvd with ⟨d, hd⟩
        refine ⟨d, ?_⟩
        rw [hd, hfact, mul_assoc, Nat.mul_div_cancel_left _ (by omega : 0 < Q - 1)]
      rcases hdvd with ⟨d, hd⟩
      rw [hd, pow_mul]
      apply Units.ext
      simpa using congrArg (fun x : L => x ^ d) hζ
    obtain ⟨β, hβ⟩ := (pow_eq_one_iff_exists_pow_of_isCyclic hQ1_dvd (by omega)
      (Units.mk0 ζ hζ0)).mp hζ_div
    have hβ_val : (β : L) ^ (Q - 1) = ζ := congrArg Units.val hβ
    have hFQcard : FQset.card = Q := by
      have hdvd : Q - 1 ∣ Fintype.card L - 1 := by
        rw [hcard]; exact sub_one_dvd_pow_sub_one Q (2 * u)
      have h1 := card_pow_succ_eq_self (L := L) hdvd (by omega)
      have heq : Q - 1 + 1 = Q := by omega
      simpa [FQset, heq] using h1
    have hβQ : (β : L) ^ Q = (β : L) ^ (Q - 1) * (β : L) := by
      rw [← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ Q)]
    have hbijV : Vset.card = FQset.card := by
      symm
      refine Finset.card_bij (fun x _ => (β : L) * x) ?_ ?_ ?_
      · intro x hx
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, FQset, Vset] at hx ⊢
        rw [mul_pow, hx, hβQ, hβ_val]
        ring
      · intro x1 _ x2 _ h; exact mul_left_cancel₀ β.ne_zero h
      · intro y hy
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Vset, FQset] at hy ⊢
        refine ⟨(β : L)⁻¹ * y, ?_, by simp [β.ne_zero]⟩
        rw [mul_pow, hy, inv_pow, hβQ, hβ_val]
        field_simp [β.ne_zero, hζ0]
    rw [hbijV, hFQcard]
  have hEcard : Eset.card = Q ^ u := by
    have hdvd : Q ^ u - 1 ∣ Fintype.card L - 1 := by
      rw [hcard]
      exact ⟨Q ^ u + 1, by
        zify [hQu_pos, Nat.one_le_pow (2 * u) Q (by omega)]; ring⟩
    have hQu2 : 2 ≤ Q ^ u := le_trans hQ
      (by simpa using Nat.pow_le_pow_right (by omega : 1 ≤ Q) hu_pos)
    have h1 := card_pow_succ_eq_self (L := L) hdvd (by omega)
    have heq : Q ^ u - 1 + 1 = Q ^ u := Nat.sub_add_cancel hQu_pos
    simpa [Eset, heq] using h1
  have hmul := card_ker_mul_card_image_restrict Eset hEadd hEsub Λ
  rw [himg, hVcard, hEcard] at hmul
  have hker : (Eset.filter fun e => Λ e = 0).card = Q ^ (u - 1) := by
    have hpow : Q ^ u = Q ^ (u - 1) * Q := by
      rw [← pow_succ, Nat.sub_add_cancel hu_pos]
    rw [hpow] at hmul
    exact Nat.eq_of_mul_eq_mul_right (by omega : 0 < Q) hmul
  have hfib := card_fiber_restrict Eset hEadd hEsub Λ
    (hsurj t (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ht⟩))
  rw [hker] at hfib
  have hfilt : (Finset.univ.filter fun e : L => e ^ (Q ^ u) = e ∧ traceLK Q u (c * e) = t) =
      Eset.filter (fun e => Λ e = t) := by
    ext e
    simp [Eset, Λ]
  rw [hfilt, hfib]

/-- Step 2 of Theorem 3: exact multiplicities `M_t = |{y ∈ L : Tr_{L/K}(y^a) = t}|`. -/
lemma theorem3_step2_M_count {p s u k : ℕ} [hp : Fact p.Prime] (hs : 1 ≤ s)
    (hu3 : 3 ≤ u) (hu : Odd u) (hk2 : 2 ≤ k) (hk : k ∣ p ^ s + 1)
    {L : Type*} [Field L] [Fintype L] [CharP L p]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) (t : L) :
    let Q := p ^ s
    let a := aVal Q u k
    (Finset.univ.filter fun y : L => traceLK Q u (y ^ a) = t).card =
      if t = 0 then Q ^ (u - 1) * (Q ^ u - Q + 1)
      else if t ^ ((Q ^ 2 - 1) / k) = 1 then a * Q ^ (u - 1)
      else 0 := by
  intro Q a
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  change Fintype.card L = Q ^ (2 * u) at hcard
  change k ∣ Q + 1 at hk
  have hu_pos : 1 ≤ u := by omega
  have hQu_pos : 1 ≤ Q ^ u := Nat.one_le_pow u Q (by omega)
  have hQu2 : 2 ≤ Q ^ u := le_trans hQ
    (by simpa using Nat.pow_le_pow_right (by omega : 1 ≤ Q) hu_pos)
  have hQu_sub_pos : 0 < Q ^ u - 1 := by omega
  set m := mVal Q k
  have hm_pos : 0 < m := Nat.div_pos (Nat.le_of_dvd (by omega) hk) (by omega)
  have ha_pos : 0 < a := by
    have := Q_sq_lt_aVal hQ hu3 hk2
    omega
  have ha_mul_m : a * m = Q ^ u + 1 := aVal_mul_mVal hu hk
  have ha_dvd_L : a ∣ Fintype.card Lˣ := by
    rw [Fintype.card_units, hcard]
    refine ⟨m * (Q ^ u - 1), ?_⟩
    calc Q ^ (2 * u) - 1 = (Q ^ u + 1) * (Q ^ u - 1) := by
          zify [hQu_pos, Nat.one_le_pow (2 * u) Q (by omega)]; ring
      _ = (a * m) * (Q ^ u - 1) := by rw [ha_mul_m]
      _ = a * (m * (Q ^ u - 1)) := by ring
  have hdiv_L : Fintype.card Lˣ / a = m * (Q ^ u - 1) := by
    have hmul : a * (m * (Q ^ u - 1)) = Fintype.card Lˣ := by
      rw [Fintype.card_units, hcard]
      calc a * (m * (Q ^ u - 1)) = (a * m) * (Q ^ u - 1) := by ring
        _ = (Q ^ u + 1) * (Q ^ u - 1) := by rw [ha_mul_m]
        _ = Q ^ (2 * u) - 1 := by
            zify [hQu_pos, Nat.one_le_pow (2 * u) Q (by omega)]; ring
    rw [← hmul, Nat.mul_div_cancel_left _ ha_pos]
  -- Reduce to `H_a := {z ∈ L | z ≠ 0 ∧ z^(m * (Q^u - 1)) = 1}`
  set Ha : Finset L := Finset.univ.filter fun z : L => z ≠ 0 ∧ z ^ (m * (Q ^ u - 1)) = 1
  have hM_eq : (Finset.univ.filter fun y : L => traceLK Q u (y ^ a) = t).card =
      (if t = 0 then 1 else 0) + a * (Ha.filter fun z => traceLK Q u z = t).card := by
    set S := Finset.univ.filter fun y : L => traceLK Q u (y ^ a) = t
    have h0_mem : (0 : L) ∈ S ↔ t = 0 := by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, S, zero_pow (by omega : a ≠ 0),
        traceLK_zero Q u (by omega), eq_comm]
    have hsplit : S.card = (if t = 0 then 1 else 0) + (S.erase 0).card := by
      by_cases ht0 : t = 0
      · simp only [ht0, ↓reduceIte]
        have hmem : (0 : L) ∈ S := h0_mem.mpr ht0
        rw [add_comm, Finset.card_erase_add_one hmem]
      · simp only [ht0, ↓reduceIte, zero_add]
        have hnot : (0 : L) ∉ S := fun h => ht0 (h0_mem.mp h)
        rw [Finset.erase_eq_of_notMem hnot]
    rw [hsplit]
    congr 1
    have hmap : ∀ y ∈ S.erase 0, y ^ a ∈ Ha.filter fun z => traceLK Q u z = t := by
      intro y hy
      simp only [Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and, S, Ha] at hy ⊢
      refine ⟨⟨pow_ne_zero a hy.1, ?_⟩, hy.2⟩
      rw [← pow_mul, show a * (m * (Q ^ u - 1)) = Fintype.card L - 1 by
        rw [← Fintype.card_units, ← hdiv_L, Nat.mul_div_cancel' ha_dvd_L]]
      exact FiniteField.pow_card_sub_one_eq_one y hy.1
    have hfib := Finset.card_eq_sum_card_fiberwise
      (s := S.erase 0) (t := Ha.filter fun z => traceLK Q u z = t) (f := fun y => y ^ a) hmap
    have hconst : ∀ z ∈ Ha.filter (fun z => traceLK Q u z = t),
        ((S.erase 0).filter fun y => y ^ a = z).card = a := by
      intro z hz
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Ha] at hz
      have hz0 : z ≠ 0 := hz.1.1
      have hzpow : (Units.mk0 z hz0) ^ (Fintype.card Lˣ / a) = 1 := by
        rw [hdiv_L]
        apply Units.ext
        simpa using hz.1.2
      have hbijU : ((S.erase 0).filter fun y => y ^ a = z).card =
          (Finset.univ.filter fun y : Lˣ => y ^ a = Units.mk0 z hz0).card := by
        symm
        refine Finset.card_bij (fun y _ => (y : L)) ?_ ?_ ?_
        · intro y hy
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_erase, S] at hy ⊢
          have hyval : (y : L) ^ a = z := congrArg Units.val hy
          exact ⟨⟨y.ne_zero, by rw [hyval]; exact hz.2⟩, hyval⟩
        · intro y1 _ y2 _ h; exact Units.ext h
        · intro y hy
          simp only [Finset.mem_filter, Finset.mem_erase, Finset.mem_univ, true_and, S] at hy
          refine ⟨Units.mk0 y hy.1.1, ?_, rfl⟩
          simp only [Finset.mem_filter, Finset.mem_univ, true_and]
          apply Units.ext
          simpa using hy.2
      rw [hbijU]
      convert card_pow_fiber_of_isCyclic ha_dvd_L ha_pos hzpow
    rw [hfib, Finset.sum_congr rfl hconst, Finset.sum_const, smul_eq_mul, mul_comm]
  -- Decompose `Ha = ⨆_{j < m} c_j * E*` using a generator `g` of `Lˣ`
  rcases IsCyclic.exists_generator (α := Lˣ) with ⟨g, hg⟩
  have hord : orderOf g = Fintype.card Lˣ :=
    (orderOf_eq_card_of_forall_mem_zpowers hg).trans Nat.card_eq_fintype_card
  let c : Fin m → L := fun j => ((g ^ (j.val * a) : Lˣ) : L)
  let ζ : Fin m → L := fun j => (c j) ^ (Q ^ u - 1)
  have hc0 : ∀ j : Fin m, c j ≠ 0 := fun j => (g ^ (j.val * a)).ne_zero
  have hζ_pow_m : ∀ j : Fin m, (ζ j) ^ m = 1 := by
    intro j
    have hmul : j.val * a * (Q ^ u - 1) * m = Fintype.card Lˣ * j.val := by
      have : Fintype.card Lˣ = a * (m * (Q ^ u - 1)) := by
        rw [← hdiv_L, Nat.mul_div_cancel' ha_dvd_L]
      rw [this]; ring
    calc (ζ j) ^ m = ((g ^ (j.val * a * (Q ^ u - 1) * m) : Lˣ) : L) := by
          simp only [ζ, c, Units.val_pow_eq_pow_val, ← pow_mul]
      _ = ((g ^ (orderOf g * j.val) : Lˣ) : L) := by rw [hmul, hord]
      _ = 1 := by rw [pow_mul, pow_orderOf_eq_one, one_pow, Units.val_one]
  have hζ_inj : Function.Injective ζ := by
    intro j1 j2 hζeq
    wlog hle : j1.val ≤ j2.val generalizing j1 j2
    · exact (this hζeq.symm (by omega)).symm
    have hU : g ^ (j1.val * a * (Q ^ u - 1)) = g ^ (j2.val * a * (Q ^ u - 1)) := by
      apply Units.ext
      simpa [ζ, c, ← pow_mul] using hζeq
    have hpow1 : g ^ ((j2.val - j1.val) * (a * (Q ^ u - 1))) = 1 := by
      have hmul : g ^ (j1.val * a * (Q ^ u - 1)) * g ^ ((j2.val - j1.val) * (a * (Q ^ u - 1))) =
          g ^ (j1.val * a * (Q ^ u - 1)) * 1 := by
        rw [← pow_add, mul_one, hU]
        congr 1
        have : j1.val + (j2.val - j1.val) = j2.val := Nat.add_sub_cancel' hle
        calc j1.val * a * (Q ^ u - 1) + (j2.val - j1.val) * (a * (Q ^ u - 1))
            = (j1.val + (j2.val - j1.val)) * (a * (Q ^ u - 1)) := by ring
          _ = j2.val * a * (Q ^ u - 1) := by rw [this]; ring
      exact mul_left_cancel hmul
    have hdvd : Fintype.card Lˣ ∣ (j2.val - j1.val) * (a * (Q ^ u - 1)) := by
      rw [← hord]; exact orderOf_dvd_of_pow_eq_one hpow1
    have hLfact : Fintype.card Lˣ = m * (a * (Q ^ u - 1)) := by
      have : Fintype.card Lˣ = a * (m * (Q ^ u - 1)) := by
        rw [← hdiv_L, Nat.mul_div_cancel' ha_dvd_L]
      rw [this]; ring
    rw [hLfact] at hdvd
    have hmdvd : m ∣ j2.val - j1.val :=
      (Nat.mul_dvd_mul_iff_right (Nat.mul_pos ha_pos hQu_sub_pos)).mp hdvd
    have hzero : j2.val - j1.val = 0 := Nat.eq_zero_of_dvd_of_lt hmdvd (by omega)
    exact Fin.ext (by omega)
  set Estar : Finset L := Finset.univ.filter fun e : L => e ≠ 0 ∧ e ^ (Q ^ u - 1) = 1
  have hEstar_card : Estar.card = Q ^ u - 1 := by
    have hdvd : Q ^ u - 1 ∣ Fintype.card L - 1 := by
      rw [hcard]
      exact ⟨Q ^ u + 1, by
        zify [hQu_pos, Nat.one_le_pow (2 * u) Q (by omega)]; ring⟩
    exact card_nonzero_pow_eq_one hdvd hQu_sub_pos
  have hHa_card : Ha.card = m * (Q ^ u - 1) := by
    have hdvd : m * (Q ^ u - 1) ∣ Fintype.card L - 1 := by
      rw [← Fintype.card_units]
      exact ⟨a, by rw [mul_comm, ← hdiv_L, Nat.mul_div_cancel' ha_dvd_L]⟩
    exact card_nonzero_pow_eq_one hdvd (Nat.mul_pos hm_pos hQu_sub_pos)
  have hHa_bij :
      (Ha.filter fun z => traceLK Q u z = t).card =
      ∑ j : Fin m, (Estar.filter fun e => traceLK Q u (c j * e) = t).card := by
    -- Bijection `Fin m × Estar → Ha` via `(j, e) ↦ c j * e`
    have himg_Ha : (Finset.univ ×ˢ Estar : Finset (Fin m × L)).image (fun p => c p.1 * p.2) = Ha := by
      refine Finset.eq_of_subset_of_card_le ?_ ?_
      · intro z hz
        rcases Finset.mem_image.mp hz with ⟨⟨j, e⟩, hje, rfl⟩
        have he := (Finset.mem_filter.mp (Finset.mem_product.mp hje).2).2
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Ha]
        refine ⟨mul_ne_zero (hc0 j) he.1, ?_⟩
        rw [mul_pow, mul_comm m (Q ^ u - 1), pow_mul (c j), pow_mul e, hζ_pow_m j, he.2,
          one_pow, mul_one]
      · have hinj : Set.InjOn (fun p : Fin m × L => c p.1 * p.2)
            (Finset.univ ×ˢ Estar : Finset (Fin m × L)) := by
          rintro ⟨j1, e1⟩ h1 ⟨j2, e2⟩ h2 hce
          have he1 := (Finset.mem_filter.mp (Finset.mem_product.mp h1).2).2
          have he2 := (Finset.mem_filter.mp (Finset.mem_product.mp h2).2).2
          have hpow := congrArg (fun x : L => x ^ (Q ^ u - 1)) hce
          simp only [mul_pow, he1.2, he2.2, mul_one] at hpow
          have hj : j1 = j2 := hζ_inj hpow
          subst hj
          have he : e1 = e2 := mul_left_cancel₀ (hc0 j1) hce
          exact Prod.ext rfl he
        rw [Finset.card_image_of_injOn hinj, Finset.card_product, Finset.card_univ,
          Fintype.card_fin, hEstar_card, hHa_card]
    have hbij :
        (Ha.filter fun z => traceLK Q u z = t).card =
        ((Finset.univ ×ˢ Estar : Finset (Fin m × L)).filter
          fun p => traceLK Q u (c p.1 * p.2) = t).card := by
      symm
      refine Finset.card_bij (fun p _ => c p.1 * p.2) ?_ ?_ ?_
      · intro p hp
        simp only [Finset.mem_filter] at hp ⊢
        refine ⟨?_, hp.2⟩
        rw [← himg_Ha]
        exact Finset.mem_image_of_mem _ hp.1
      · rintro ⟨j1, e1⟩ h1 ⟨j2, e2⟩ h2 hce
        have he1 := (Finset.mem_filter.mp (Finset.mem_product.mp (Finset.mem_filter.mp h1).1).2).2
        have he2 := (Finset.mem_filter.mp (Finset.mem_product.mp (Finset.mem_filter.mp h2).1).2).2
        have hpow := congrArg (fun x : L => x ^ (Q ^ u - 1)) hce
        simp only [mul_pow, he1.2, he2.2, mul_one] at hpow
        have hj : j1 = j2 := hζ_inj hpow
        subst hj
        exact Prod.ext rfl (mul_left_cancel₀ (hc0 j1) hce)
      · intro z hz
        simp only [Finset.mem_filter] at hz
        rw [← himg_Ha] at hz
        rcases Finset.mem_image.mp hz.1 with ⟨p, hp, rfl⟩
        exact ⟨p, Finset.mem_filter.mpr ⟨hp, hz.2⟩, rfl⟩
    rw [hbij]
    have hsig :
        ((Finset.univ ×ˢ Estar : Finset (Fin m × L)).filter
          fun p => traceLK Q u (c p.1 * p.2) = t).card =
        ((Finset.univ : Finset (Fin m)).sigma fun j =>
          Estar.filter fun e => traceLK Q u (c j * e) = t).card := by
      refine Finset.card_bij (fun p _ => ⟨p.1, p.2⟩) ?_ ?_ ?_
      · intro p hp
        simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and,
          Finset.mem_sigma] at hp ⊢
        exact ⟨hp.1, hp.2⟩
      · intro p1 _ p2 _ h
        exact Prod.ext (congrArg Sigma.fst h) (congrArg Sigma.snd h)
      · rintro ⟨j, e⟩ h
        simp only [Finset.mem_sigma, Finset.mem_univ, Finset.mem_filter, true_and] at h
        exact ⟨(j, e), by simp [h.1, h.2], rfl⟩
    rw [hsig, Finset.card_sigma]
  have hζ_pow_Q1 : ∀ j : Fin m, (ζ j) ^ (Q + 1) = 1 := by
    intro j
    have hm_dvd : m ∣ Q + 1 := ⟨k, by rw [mul_comm]; exact (Nat.mul_div_cancel' hk).symm⟩
    rcases hm_dvd with ⟨d, hd⟩
    rw [hd, pow_mul, hζ_pow_m j, one_pow]
  -- Evaluate the three cases for `t`
  rw [hM_eq, hHa_bij]
  by_cases ht0 : t = 0
  · subst ht0
    simp only [↓reduceIte]
    have hterm : ∀ j : Fin m,
        (Estar.filter fun e => traceLK Q u (c j * e) = 0).card = Q ^ (u - 1) - 1 := by
      intro j
      set E0 := Finset.univ.filter fun e : L => e ^ (Q ^ u) = e ∧ traceLK Q u (c j * e) = 0
      have hcardE0 : E0.card = Q ^ (u - 1) :=
        card_E_traceLK_mul_fiber hs hu hcard (hc0 j) (hζ_pow_Q1 j) (by
          rw [zero_pow (by omega : Q ≠ 0), mul_zero])
      have h0mem : (0 : L) ∈ E0 := by
        simp [E0, zero_pow (by omega : Q ^ u ≠ 0), traceLK_zero Q u (by omega)]
      have herase : E0.erase 0 = Estar.filter fun e => traceLK Q u (c j * e) = 0 := by
        ext e
        simp only [Finset.mem_erase, Finset.mem_filter, Finset.mem_univ, true_and, E0, Estar]
        constructor
        · rintro ⟨he0, heE, htr⟩
          refine ⟨⟨he0, ?_⟩, htr⟩
          have hmul : e ^ (Q ^ u - 1) * e = 1 * e := by
            rw [← pow_succ, Nat.sub_add_cancel hQu_pos, one_mul, heE]
          exact mul_right_cancel₀ he0 hmul
        · rintro ⟨⟨he0, he1⟩, htr⟩
          refine ⟨he0, ?_, htr⟩
          rw [← Nat.sub_add_cancel hQu_pos, pow_succ, he1, one_mul]
      rw [← herase, Finset.card_erase_of_mem h0mem, hcardE0]
    simp_rw [hterm, Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul]
    rw [← mul_assoc, ha_mul_m]
    have hQu1 : 1 ≤ Q ^ (u - 1) := Nat.one_le_pow (u - 1) Q (by omega)
    have hQ_le_Qu : Q ≤ Q ^ u := by
      simpa using Nat.pow_le_pow_right (by omega : 1 ≤ Q) hu_pos
    zify [hQu1, hQ_le_Qu]
    have hQpow : (Q : ℤ) ^ u = (Q : ℤ) ^ (u - 1) * (Q : ℤ) := by
      rw [← pow_succ, Nat.sub_add_cancel hu_pos]
    nlinarith
  · simp only [ht0, ↓reduceIte, zero_add]
    by_cases htk : t ^ ((Q ^ 2 - 1) / k) = 1
    · simp only [htk, ↓reduceIte]
      -- `t^(Q - 1)` is one of the `m` distinct `m`-th roots of unity `ζ j`
      have hm_dvd_L : m ∣ Fintype.card L - 1 := by
        rw [← Fintype.card_units]
        have : Fintype.card Lˣ = m * (a * (Q ^ u - 1)) := by
          have h1 : Fintype.card Lˣ = a * (m * (Q ^ u - 1)) := by
            rw [← hdiv_L, Nat.mul_div_cancel' ha_dvd_L]
          rw [h1]; ring
        exact ⟨a * (Q ^ u - 1), this⟩
      set μm : Finset L := Finset.univ.filter fun x : L => x ≠ 0 ∧ x ^ m = 1
      have hμm_card : μm.card = m := card_nonzero_pow_eq_one hm_dvd_L hm_pos
      have himg_ζ : (Finset.univ : Finset (Fin m)).image ζ = μm := by
        refine Finset.eq_of_subset_of_card_le ?_ ?_
        · intro x hx
          rcases Finset.mem_image.mp hx with ⟨j, _, rfl⟩
          exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, pow_ne_zero _ (hc0 j), hζ_pow_m j⟩
        · rw [Finset.card_image_of_injective _ hζ_inj, Finset.card_univ, Fintype.card_fin,
            hμm_card]
      have htQ1_mem : t ^ (Q - 1) ∈ μm := by
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, μm]
        refine ⟨pow_ne_zero _ ht0, ?_⟩
        rw [← pow_mul]
        have hexp : (Q - 1) * m = (Q ^ 2 - 1) / k := by
          have h1 : Q ^ 2 - 1 = (Q - 1) * (Q + 1) := by
            zify [show 1 ≤ Q by omega, show 1 ≤ Q ^ 2 by nlinarith]; ring
          dsimp only [m, mVal]
          rw [h1, Nat.mul_div_assoc (Q - 1) hk]
        rw [hexp, htk]
      rw [← himg_ζ] at htQ1_mem
      rcases Finset.mem_image.mp htQ1_mem with ⟨j0, _, hj0⟩
      have hsum :
          ∑ j : Fin m, (Estar.filter fun e => traceLK Q u (c j * e) = t).card = Q ^ (u - 1) := by
        rw [Finset.sum_eq_single j0]
        · have htV : t ^ Q = ζ j0 * t := by
            rw [hj0, ← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ Q)]
          have hfilt : (Estar.filter fun e => traceLK Q u (c j0 * e) = t) =
              Finset.univ.filter fun e : L => e ^ (Q ^ u) = e ∧ traceLK Q u (c j0 * e) = t := by
            ext e
            simp only [Finset.mem_filter, Finset.mem_univ, true_and, Estar]
            constructor
            · rintro ⟨⟨he0, he1⟩, htr⟩
              exact ⟨by rw [← Nat.sub_add_cancel hQu_pos, pow_succ, he1, one_mul], htr⟩
            · rintro ⟨heE, htr⟩
              have he0 : e ≠ 0 := by
                intro h0
                rw [h0, mul_zero, traceLK_zero Q u (by omega)] at htr
                exact ht0 htr.symm
              refine ⟨⟨he0, ?_⟩, htr⟩
              have hmul : e ^ (Q ^ u - 1) * e = 1 * e := by
                rw [← pow_succ, Nat.sub_add_cancel hQu_pos, one_mul, heE]
              exact mul_right_cancel₀ he0 hmul
          rw [hfilt]
          exact card_E_traceLK_mul_fiber hs hu hcard (hc0 j0) (hζ_pow_Q1 j0) htV
        · intro j _ hne
          rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
          intro e he htr
          have he1 := (Finset.mem_filter.mp he).2
          have heE : e ^ (Q ^ u) = e := by
            rw [← Nat.sub_add_cancel hQu_pos, pow_succ, he1.2, one_mul]
          have hζK : (ζ j) ^ (Q ^ 2) = ζ j := by
            have h1 : Q ^ 2 - 1 = (Q + 1) * (Q - 1) := by
              zify [show 1 ≤ Q by omega, show 1 ≤ Q ^ 2 by nlinarith]; ring
            have hζ1 : (ζ j) ^ (Q ^ 2 - 1) = 1 := by rw [h1, pow_mul, hζ_pow_Q1 j, one_pow]
            calc (ζ j) ^ (Q ^ 2) = (ζ j) ^ ((Q ^ 2 - 1) + 1) := by
                  rw [Nat.sub_add_cancel (by nlinarith)]
              _ = (ζ j) ^ (Q ^ 2 - 1) * ζ j := pow_succ _ _
              _ = ζ j := by rw [hζ1, one_mul]
          have hce : (c j * e) ^ (Q ^ u) = ζ j * (c j * e) := by
            rw [mul_pow, heE]
            calc (c j) ^ (Q ^ u) * e = (c j) ^ ((Q ^ u - 1) + 1) * e := by
                  rw [Nat.sub_add_cancel hQu_pos]
              _ = ((c j) ^ (Q ^ u - 1) * c j) * e := by rw [pow_succ]
              _ = ζ j * (c j * e) := by ring
          have htQ : t ^ Q = ζ j * t := by
            calc t ^ Q = (traceLK Q u (c j * e)) ^ Q := by rw [htr]
              _ = traceLK Q u ((c j * e) ^ (Q ^ u)) :=
                traceLK_pow_Q_eq_traceLK_pow_Q_pow_u hu hcard (c j * e)
              _ = traceLK Q u (ζ j * (c j * e)) := by rw [hce]
              _ = ζ j * traceLK Q u (c j * e) := traceLK_mul_of_mem_K hζK (c j * e)
              _ = ζ j * t := by rw [htr]
          have hζeq : ζ j = ζ j0 := by
            have hmul : t ^ (Q - 1) * t = ζ j * t := by
              rw [← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ Q), htQ]
            have := mul_right_cancel₀ ht0 hmul
            rw [← this, hj0]
          exact hne (hζ_inj hζeq)
        · intro h; exact absurd (Finset.mem_univ j0) h
      rw [hsum]
    · simp only [htk, ↓reduceIte]
      have hzero : (Ha.filter fun z => traceLK Q u z = t).card = 0 := by
        rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
        intro z hz htr
        have hz' := (Finset.mem_filter.mp hz).2
        have hzU : (Units.mk0 z hz'.1) ^ (Fintype.card Lˣ / a) = 1 := by
          rw [hdiv_L]; apply Units.ext; simpa using hz'.2
        obtain ⟨yU, hyU⟩ := (pow_eq_one_iff_exists_pow_of_isCyclic ha_dvd_L ha_pos
          (Units.mk0 z hz'.1)).mp hzU
        have hyval : (yU : L) ^ a = z := congrArg Units.val hyU
        rcases lemma2_trace_in_kpow_or_zero hs hu hk hcard (yU : L) with h0 | h1
        · exact ht0 (htr.symm.trans (by rw [← hyval]; exact h0))
        · exact htk (by rw [← htr, ← hyval]; exact h1)
      rw [← hHa_bij, hzero, mul_zero]

/-- **Theorem 3 (Exact Fiber Multiplicities `N_α(f_n)`):**
For every `Q = p^s`, odd `u ≥ 3`, `k ≥ 2` dividing `Q + 1`, and `n ≥ 2`, the exact fiber
multiplicities of `f_n` over `L` (`|L| = Q^(2u)`) match the three-value closed form. -/
theorem theorem3_fiberCard_fn {n p s u k : ℕ} [hp : Fact p.Prime] (hn : 2 ≤ n) (hs : 1 ≤ s)
    (hu3 : 3 ≤ u) (hu : Odd u) (hk2 : 2 ≤ k) (hk : k ∣ p ^ s + 1)
    {L : Type*} [Field L] [Fintype L]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) (α : L) :
    let Q := p ^ s
    let a := aVal Q u k
    let t := traceLK Q u α
    fiberCard (counterexamplePoly n Q a hn L) α =
      (Fintype.card L) ^ (n - 2) *
        if t = 0 then Q ^ (u + 1) * (Q ^ u - Q + 1)
        else if t ^ ((Q ^ 2 - 1) / k) = 1 then a * Q ^ (u + 1)
        else 0 := by
  intro Q a t
  have hchar : CharP L p := by
    apply charP_of_card_eq_prime_pow hp.out (m := s * (2 * u))
    rw [pow_mul, hcard]
  rw [fiberCard_fn_eq_mul_f2 hn α, theorem3_step1_fiberCard_f2 hs (by omega) hcard α,
    theorem3_step2_M_count hs hu3 hu hk2 hk hcard t]
  congr 1
  dsimp only [Q, a, t]
  split_ifs
  · rw [← mul_assoc, ← pow_add, show 2 + (u - 1) = u + 1 by omega]
  · rw [mul_left_comm, ← pow_add, show 2 + (u - 1) = u + 1 by omega]
  · rw [mul_zero]

/-- **Theorem 3 (Exact Total Variation Distance):**
For every `Q = p^s`, odd `u ≥ 3`, `k ≥ 2` dividing `Q + 1`, and `n ≥ 2`,
`d_TV(f_n(U_{Lⁿ}), U_L) = ((k - 1)/k) * ((Q² - 1)/Q²)`. -/
theorem theorem3_tvDist_eq {n p s u k : ℕ} [hp : Fact p.Prime] (hn : 2 ≤ n) (hs : 1 ≤ s)
    (hu3 : 3 ≤ u) (hu : Odd u) (hk2 : 2 ≤ k) (hk : k ∣ p ^ s + 1)
    {L : Type*} [Field L] [Fintype L]
    (hcard : Fintype.card L = (p ^ s) ^ (2 * u)) :
    let Q := p ^ s
    tvDist (counterexamplePoly n Q (aVal Q u k) hn L) =
      ((k - 1 : ℝ) / (k : ℝ)) * (((Q : ℝ) ^ 2 - 1) / (Q : ℝ) ^ 2) := by
  intro Q
  rw [tvDist_fn_eq_f2 hn]
  have hchar : CharP L p := by
    apply charP_of_card_eq_prime_pow hp.out (m := s * (2 * u))
    rw [pow_mul, hcard]
  have hQ : 2 ≤ Q := prime_pow_ge_two hp.out hs
  change Fintype.card L = Q ^ (2 * u) at hcard
  change k ∣ Q + 1 at hk
  set a := aVal Q u k
  set B := Finset.univ.filter fun α : L =>
    traceLK Q u α ≠ 0 ∧ (traceLK Q u α) ^ ((Q ^ 2 - 1) / k) ≠ 1
  have hB : ∀ α ∈ B, fiberCard (counterexamplePoly 2 Q a (le_refl 2) L) α = 0 := by
    intro α hα
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, B] at hα
    have hfib := theorem3_fiberCard_fn (le_refl 2) hs hu3 hu hk2 hk hcard α
    change fiberCard (counterexamplePoly 2 Q a (le_refl 2) L) α =
      (Fintype.card L) ^ (2 - 2) *
        if traceLK Q u α = 0 then Q ^ (u + 1) * (Q ^ u - Q + 1)
        else if (traceLK Q u α) ^ ((Q ^ 2 - 1) / k) = 1 then a * Q ^ (u + 1)
        else 0 at hfib
    simp only [Nat.sub_self, pow_zero, one_mul, hα.1, hα.2, ↓reduceIte] at hfib
    exact hfib
  have hBc : ∀ α, α ∉ B → (Fintype.card L) ^ (2 - 1) ≤
      fiberCard (counterexamplePoly 2 Q a (le_refl 2) L) α := by
    intro α hnotB
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, not_and, B] at hnotB
    have hfib := theorem3_fiberCard_fn (le_refl 2) hs hu3 hu hk2 hk hcard α
    change fiberCard (counterexamplePoly 2 Q a (le_refl 2) L) α =
      (Fintype.card L) ^ (2 - 2) *
        if traceLK Q u α = 0 then Q ^ (u + 1) * (Q ^ u - Q + 1)
        else if (traceLK Q u α) ^ ((Q ^ 2 - 1) / k) = 1 then a * Q ^ (u + 1)
        else 0 at hfib
    simp only [Nat.sub_self, pow_zero, one_mul] at hfib
    rw [hfib, show 2 - 1 = 1 by rfl, pow_one, hcard]
    by_cases ht0 : traceLK Q u α = 0
    · simp only [ht0, ↓reduceIte]
      have hQ_le : Q ≤ Q ^ u := by
        simpa using Nat.pow_le_pow_right (by omega : 1 ≤ Q) (by omega : 1 ≤ u)
      have hQu1_ge : Q ≤ Q ^ (u - 1) := by
        simpa using Nat.pow_le_pow_right (by omega : 1 ≤ Q) (by omega : 1 ≤ u - 1)
      zify [hQ_le]
      have h1 : (Q : ℤ) ^ (2 * u) = (Q : ℤ) ^ (u + 1) * (Q : ℤ) ^ (u - 1) := by
        rw [← pow_add, show (u + 1) + (u - 1) = 2 * u by omega]
      have h2 : (Q : ℤ) ^ u = (Q : ℤ) ^ (u - 1) * (Q : ℤ) := by
        rw [← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ u)]
      have hpos : (0 : ℤ) ≤ (Q : ℤ) ^ (u + 1) := by positivity
      have hdiff : (Q : ℤ) ^ (u - 1) ≤ (Q : ℤ) ^ u - (Q : ℤ) + 1 := by
        rw [h2]; nlinarith
      rw [h1]
      exact mul_le_mul_of_nonneg_left hdiff hpos
    · have htk : (traceLK Q u α) ^ ((Q ^ 2 - 1) / k) = 1 := by
        by_contra hne
        exact hnotB ht0 hne
      simp only [ht0, htk, ↓reduceIte]
      -- Show `Q^(2u) ≤ a * Q^(u + 1)` by multiplying by `Q + 1`
      have hmul_le : (Q + 1) * Q ^ (2 * u) ≤ (Q + 1) * (a * Q ^ (u + 1)) := by
        have haQ1 : (Q + 1) * a = k * (Q ^ u + 1) := by
          unfold a aVal
          rw [mul_left_comm, Nat.mul_div_cancel' (Q_add_one_dvd_pow_add_one Q hu)]
        calc (Q + 1) * Q ^ (2 * u)
            ≤ (2 * Q) * Q ^ (2 * u) := Nat.mul_le_mul_right _ (by omega)
          _ = 2 * Q ^ u * Q ^ (u + 1) := by
              rw [show 2 * u = u + u by omega, show u + 1 = u + 1 by rfl]
              ring
          _ ≤ k * (Q ^ u + 1) * Q ^ (u + 1) := by
              have h2k : 2 * Q ^ u ≤ k * (Q ^ u + 1) :=
                le_trans (Nat.mul_le_mul_right _ hk2) (Nat.mul_le_mul_left _ (Nat.le_succ _))
              exact Nat.mul_le_mul_right _ h2k
          _ = (Q + 1) * (a * Q ^ (u + 1)) := by rw [← haQ1]; ring
      exact Nat.le_of_mul_le_mul_left hmul_le (by omega : 0 < Q + 1)
  rw [tvDist_eq_of_partition (by omega) _ B hB hBc, card_badSet hs (by omega) hk2 hk hcard, hcard]
  have hk_dvd_Q2 : k ∣ Q ^ 2 - 1 :=
    dvd_trans hk ⟨Q - 1, by zify [show 1 ≤ Q by omega, show 1 ≤ Q ^ 2 by nlinarith]; ring⟩
  have hdiv_cast : (((Q ^ 2 - 1) / k : ℕ) : ℝ) = ((Q : ℝ) ^ 2 - 1) / (k : ℝ) := by
    rw [Nat.cast_div hk_dvd_Q2 (by positivity), Nat.cast_sub (by nlinarith : 1 ≤ Q ^ 2),
      Nat.cast_pow, Nat.cast_one]
  have hkm1 : ((k - 1 : ℕ) : ℝ) = (k : ℝ) - 1 := Nat.cast_sub (by omega)
  change (((k - 1 : ℕ) * ((Q ^ 2 - 1) / k) * Q ^ (2 * u - 2) : ℕ) : ℝ) / ((Q ^ (2 * u) : ℕ) : ℝ) =
    ((k - 1 : ℝ) / (k : ℝ)) * (((Q : ℝ) ^ 2 - 1) / (Q : ℝ) ^ 2)
  push_cast
  rw [hdiv_cast, hkm1, show (Q : ℝ) ^ (2 * u) = (Q : ℝ) ^ (2 * u - 2) * (Q : ℝ) ^ 2 by
    rw [← pow_add, show 2 * u - 2 + 2 = 2 * u by omega]]
  have hQpos : (0 : ℝ) < (Q : ℝ) := by positivity
  have hkpos : (0 : ℝ) < (k : ℝ) := by positivity
  field_simp

/-! ## Section 5: Corollary 4, Concrete Witnesses, Asymptotic Refutation, and Main Negations -/

instance factPrime17 : Fact (Nat.Prime 17) := ⟨by norm_num⟩
instance factPrime3 : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩

lemma aVal_u3 {Q k : ℕ} (hQ : 1 ≤ Q) :
    aVal Q 3 k = k * (Q ^ 2 - Q + 1) := by
  unfold aVal
  congr 1
  have hfact : Q ^ 3 + 1 = (Q + 1) * (Q ^ 2 - Q + 1) := by
    zify [show Q ≤ Q ^ 2 by nlinarith]; ring
  rw [hfact, Nat.mul_div_cancel_left _ (by omega : 0 < Q + 1)]

lemma card_galoisField (p r : ℕ) [Fact p.Prime] (hr : 1 ≤ r) :
    Fintype.card (GaloisField p r) = p ^ r := by
  rw [← Nat.card_eq_fintype_card]
  exact GaloisField.card p r (by omega)

/-- **Corollary 4.1 (All Odd Characteristics, All `n ≥ 2`):**
For every odd prime power `Q = p^s ≥ 17`, every `n ≥ 2`, and every finite field `L` of order `Q^6`,
`f_n` has degree `d = 2(Q² - Q + 1)`, is indecomposable over `L`, and strictly violates
`d_TV ≤ 4 d / √q`. -/
theorem corollary4_odd_char {n p s : ℕ} [hp : Fact p.Prime] (hn : 2 ≤ n) (hs : 1 ≤ s)
    (hodd : Odd (p ^ s)) (hQ17 : 17 ≤ p ^ s)
    {L : Type*} [Field L] [Fintype L] (hcard : Fintype.card L = (p ^ s) ^ 6) :
    let Q := p ^ s
    let d := 2 * (Q ^ 2 - Q + 1)
    let f := counterexamplePoly n Q d hn L
    f.totalDegree = d ∧
    IsIndecomposable f ∧
    tvDist f = ((Q : ℝ) ^ 2 - 1) / (2 * (Q : ℝ) ^ 2) ∧
    4 * (d : ℝ) / Real.sqrt (Fintype.card L : ℝ) < tvDist f := by
  intro Q d f
  have hu3 : Odd 3 := ⟨1, rfl⟩
  have hk2 : 2 ∣ Q + 1 := by rcases hodd with ⟨m, hm⟩; exact ⟨m + 1, by omega⟩
  have hda : aVal Q 3 2 = d := aVal_u3 (by omega)
  have hchar : CharP L p := by
    apply charP_of_card_eq_prime_pow hp.out (m := s * 6)
    rw [pow_mul, hcard]
  have hf_eq : f = counterexamplePoly n Q (aVal Q 3 2) hn L := by simp [f, hda]
  have hdeg : f.totalDegree = d := by
    rw [hf_eq, lemma1_totalDegree hn hs (Q_sq_lt_aVal (by omega) (le_refl 3) (le_refl 2)), hda]
  have hind : IsIndecomposable f := by
    rw [hf_eq]
    exact lemma1_indecomposable hn hs (le_refl 3) hu3 (le_refl 2) hk2
  have htv : tvDist f = ((Q : ℝ) ^ 2 - 1) / (2 * (Q : ℝ) ^ 2) := by
    rw [hf_eq, theorem3_tvDist_eq hn hs (le_refl 3) hu3 (le_refl 2) hk2 (by simpa using hcard)]
    ring
  refine ⟨hdeg, hind, htv, ?_⟩
  rw [htv, hcard]
  have hsqrt : Real.sqrt (((Q ^ 6 : ℕ) : ℝ)) = (Q : ℝ) ^ 3 := by
    have hpow : ((Q ^ 6 : ℕ) : ℝ) = ((Q : ℝ) ^ 3) ^ 2 := by push_cast; ring
    rw [hpow, Real.sqrt_sq (by positivity)]
  rw [hsqrt]
  have hd_cast : (d : ℝ) = 2 * ((Q : ℝ) ^ 2 - (Q : ℝ) + 1) := by
    have hle : Q ≤ Q ^ 2 := by nlinarith
    dsimp only [d]
    rw [Nat.cast_mul, Nat.cast_add, Nat.cast_sub hle]
    push_cast
    ring
  rw [hd_cast]
  have hQ_real : (17 : ℝ) ≤ (Q : ℝ) := by exact_mod_cast hQ17
  have hQpos : (0 : ℝ) < (Q : ℝ) := by linarith
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  have hfac : ((Q : ℝ) ^ 2 - 1) * (Q : ℝ) ^ 3 -
      4 * (2 * ((Q : ℝ) ^ 2 - (Q : ℝ) + 1)) * (2 * (Q : ℝ) ^ 2) =
      (Q : ℝ) ^ 2 * (((Q : ℝ) - 17) * ((Q : ℝ) ^ 2 + (Q : ℝ) + 32) + 528) := by ring
  have hpos_rhs :
      0 < (Q : ℝ) ^ 2 * (((Q : ℝ) - 17) * ((Q : ℝ) ^ 2 + (Q : ℝ) + 32) + 528) := by
    have h1 : 0 ≤ ((Q : ℝ) - 17) * ((Q : ℝ) ^ 2 + (Q : ℝ) + 32) := by
      exact mul_nonneg (by linarith) (by positivity)
    exact mul_pos (by positivity) (by linarith)
  linarith

/-- **Corollary 4.2 (Characteristic 2, All Odd `s ≥ 5`, All `n ≥ 2`):**
For every odd `s ≥ 5`, `Q = 2^s`, every `n ≥ 2`, and every finite field `L` of order `2^(6s)`,
`f_n` has degree `d = 3(Q² - Q + 1)`, is indecomposable over `L`, and strictly violates
`d_TV ≤ 4 d / √q`. -/
theorem corollary4_char2 {n s : ℕ} (hn : 2 ≤ n) (hs5 : 5 ≤ s)
    (hs_odd : Odd s) {L : Type*} [Field L] [Fintype L] (hcard : Fintype.card L = (2 ^ s) ^ 6) :
    let Q := 2 ^ s
    let d := 3 * (Q ^ 2 - Q + 1)
    let f := counterexamplePoly n Q d hn L
    f.totalDegree = d ∧
    IsIndecomposable f ∧
    tvDist f = (2 / 3 : ℝ) * (((Q : ℝ) ^ 2 - 1) / (Q : ℝ) ^ 2) ∧
    4 * (d : ℝ) / Real.sqrt (Fintype.card L : ℝ) < tvDist f := by
  intro Q d f
  have hu3 : Odd 3 := ⟨1, rfl⟩
  have hk3 : 3 ∣ Q + 1 := Q_add_one_dvd_pow_add_one 2 hs_odd
  have hQ32 : 32 ≤ Q := by
    calc 32 = 2 ^ 5 := by norm_num
      _ ≤ 2 ^ s := Nat.pow_le_pow_right (by omega) hs5
  have hda : aVal Q 3 3 = d := aVal_u3 (by omega)
  have hchar : CharP L 2 := by
    apply charP_of_card_eq_prime_pow Nat.prime_two (m := s * 6)
    rw [pow_mul, hcard]
  have hf_eq : f = counterexamplePoly n Q (aVal Q 3 3) hn L := by simp [f, hda]
  have hdeg : f.totalDegree = d := by
    rw [hf_eq, lemma1_totalDegree hn (by omega)
      (Q_sq_lt_aVal (by omega) (le_refl 3) (by omega)), hda]
  have hind : IsIndecomposable f := by
    rw [hf_eq]
    exact lemma1_indecomposable hn (by omega) (le_refl 3) hu3 (by omega) hk3
  have htv : tvDist f = (2 / 3 : ℝ) * (((Q : ℝ) ^ 2 - 1) / (Q : ℝ) ^ 2) := by
    rw [hf_eq, theorem3_tvDist_eq hn (by omega) (le_refl 3) hu3 (by omega) hk3 (by simpa using hcard)]
    dsimp only [Q]
    push_cast
    ring
  refine ⟨hdeg, hind, htv, ?_⟩
  rw [htv, hcard]
  have hsqrt : Real.sqrt (((Q ^ 6 : ℕ) : ℝ)) = (Q : ℝ) ^ 3 := by
    have hpow : ((Q ^ 6 : ℕ) : ℝ) = ((Q : ℝ) ^ 3) ^ 2 := by push_cast; ring
    rw [hpow, Real.sqrt_sq (by positivity)]
  rw [hsqrt]
  have hd_cast : (d : ℝ) = 3 * ((Q : ℝ) ^ 2 - (Q : ℝ) + 1) := by
    have hle : Q ≤ Q ^ 2 := by nlinarith
    dsimp only [d]
    rw [Nat.cast_mul, Nat.cast_add, Nat.cast_sub hle]
    push_cast
    ring
  rw [hd_cast]
  have hQ_real : (32 : ℝ) ≤ (Q : ℝ) := by exact_mod_cast hQ32
  have hQpos : (0 : ℝ) < (Q : ℝ) := by linarith
  have heq : (2 / 3 : ℝ) * (((Q : ℝ) ^ 2 - 1) / (Q : ℝ) ^ 2) =
      (2 * ((Q : ℝ) ^ 2 - 1)) / (3 * (Q : ℝ) ^ 2) := by ring
  rw [heq, div_lt_div_iff₀ (by positivity) (by positivity)]
  have hfac : 2 * ((Q : ℝ) ^ 2 - 1) * (Q : ℝ) ^ 3 -
      4 * (3 * ((Q : ℝ) ^ 2 - (Q : ℝ) + 1)) * (3 * (Q : ℝ) ^ 2) =
      2 * (Q : ℝ) ^ 2 * (((Q : ℝ) - 18) * ((Q : ℝ) ^ 2 + 1) + 16 * (Q : ℝ)) := by ring
  have hpos_rhs :
      0 < 2 * (Q : ℝ) ^ 2 * (((Q : ℝ) - 18) * ((Q : ℝ) ^ 2 + 1) + 16 * (Q : ℝ)) := by
    have h1 : 0 < ((Q : ℝ) - 18) * ((Q : ℝ) ^ 2 + 1) :=
      mul_pos (by linarith) (by positivity)
    exact mul_pos (by positivity) (by linarith)
  linarith

/-- **Primary Concrete Counterexample (`q = 17^6 = 24,137,569`, `n = 2`, `d = 546`):**
`f(x, y) = x^289 - x + y^546 ∈ 𝔽_{17^6}[x, y]` is indecomposable of degree `546`, with exact
`d_TV = 144 / 289 > 2184 / 4913 = 4 * 546 / √(17^6)` (exact positive margin `264 / 4913`). -/
theorem concrete_witness_17_pow_6 :
    let f : MvPolynomial (Fin 2) (GaloisField 17 6) :=
      MvPolynomial.X 0 ^ 289 - MvPolynomial.X 0 + MvPolynomial.X 1 ^ 546
    Fintype.card (GaloisField 17 6) = 17 ^ 6 ∧
    f.totalDegree = 546 ∧
    IsIndecomposable f ∧
    tvDist f = 144 / 289 ∧
    4 * (546 : ℝ) / Real.sqrt ((17 ^ 6 : ℕ) : ℝ) = 2184 / 4913 ∧
    tvDist f - 4 * (546 : ℝ) / Real.sqrt ((17 ^ 6 : ℕ) : ℝ) = 264 / 4913 ∧
    4 * (546 : ℝ) / Real.sqrt ((17 ^ 6 : ℕ) : ℝ) < tvDist f := by
  intro f
  have hcard : Fintype.card (GaloisField 17 6) = (17 ^ 1) ^ 6 := by
    simpa using card_galoisField 17 6 (by omega)
  have hf_eq : f = counterexamplePoly 2 (17 ^ 1) (2 * ((17 ^ 1) ^ 2 - 17 ^ 1 + 1))
      (le_refl 2) (GaloisField 17 6) := by
    rw [counterexamplePoly_two]
    have h2 : 2 * ((17 ^ 1) ^ 2 - 17 ^ 1 + 1) = 546 := by norm_num
    have h1 : (17 ^ 1) ^ 2 = 289 := by norm_num
    rw [h2, h1]
  have ⟨hdeg, hind, htv, _⟩ :=
    corollary4_odd_char (n := 2) (p := 17) (s := 1) (le_refl 2) (le_refl 1)
      ⟨8, by norm_num⟩ (by norm_num) hcard
  rw [← hf_eq] at hdeg hind htv
  have htv_val : tvDist f = 144 / 289 := by rw [htv]; norm_num
  have hsqrt : Real.sqrt ((17 ^ 6 : ℕ) : ℝ) = 4913 := by
    rw [show ((17 ^ 6 : ℕ) : ℝ) = (4913 : ℝ) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  have hrhs : 4 * (546 : ℝ) / Real.sqrt ((17 ^ 6 : ℕ) : ℝ) = 2184 / 4913 := by
    rw [hsqrt]; norm_num
  refine ⟨by simpa using hcard, by simpa using hdeg, hind, htv_val, hrhs, ?_, ?_⟩
  · rw [htv_val, hrhs]; norm_num
  · rw [htv_val, hrhs]; norm_num

/-- **Characteristic-2 Concrete Counterexample (`q = 2^30 = 1,073,741,824`, `n = 2`, `d = 2979`):**
`f(x, y) = x^1024 + x + y^2979 ∈ 𝔽_{2^30}[x, y]` is indecomposable of degree `2979`, with exact
`d_TV = 341 / 512 > 2979 / 8192 = 4 * 2979 / √(2^30)`. -/
theorem concrete_witness_2_pow_30 :
    let f : MvPolynomial (Fin 2) (GaloisField 2 30) :=
      MvPolynomial.X 0 ^ 1024 + MvPolynomial.X 0 + MvPolynomial.X 1 ^ 2979
    Fintype.card (GaloisField 2 30) = 2 ^ 30 ∧
    f.totalDegree = 2979 ∧
    IsIndecomposable f ∧
    tvDist f = 341 / 512 ∧
    4 * (2979 : ℝ) / Real.sqrt ((2 ^ 30 : ℕ) : ℝ) = 2979 / 8192 ∧
    4 * (2979 : ℝ) / Real.sqrt ((2 ^ 30 : ℕ) : ℝ) < tvDist f := by
  intro f
  have hcard : Fintype.card (GaloisField 2 30) = (2 ^ 5) ^ 6 := by
    have h1 := card_galoisField 2 30 (by omega)
    rw [h1]; norm_num
  have hchar : CharP (GaloisField 2 30) 2 :=
    charP_of_card_eq_prime_pow Nat.prime_two (m := 30)
      (card_galoisField 2 30 (by omega))
  have hsub_eq_add : ∀ a b : MvPolynomial (Fin 2) (GaloisField 2 30), a - b = a + b := by
    intro a b
    have h2 : (2 : MvPolynomial (Fin 2) (GaloisField 2 30)) = 0 := CharP.cast_eq_zero _ 2
    have hneg : -b = b := by
      have : b + b = 0 := by rw [← two_mul, h2, zero_mul]
      exact (eq_neg_of_add_eq_zero_right this).symm
    rw [sub_eq_add_neg, hneg]
  have hf_eq : f = counterexamplePoly 2 (2 ^ 5) (3 * ((2 ^ 5) ^ 2 - 2 ^ 5 + 1))
      (le_refl 2) (GaloisField 2 30) := by
    rw [counterexamplePoly_two, hsub_eq_add]
    have h2 : 3 * ((2 ^ 5) ^ 2 - 2 ^ 5 + 1) = 2979 := by norm_num
    have h1 : (2 ^ 5) ^ 2 = 1024 := by norm_num
    rw [h2, h1]
  have ⟨hdeg, hind, htv, _⟩ :=
    corollary4_char2 (n := 2) (s := 5) (le_refl 2) (le_refl 5) ⟨2, rfl⟩ hcard
  rw [← hf_eq] at hdeg hind htv
  have htv_val : tvDist f = 341 / 512 := by rw [htv]; norm_num
  have hsqrt : Real.sqrt ((2 ^ 30 : ℕ) : ℝ) = 32768 := by
    rw [show ((2 ^ 30 : ℕ) : ℝ) = (32768 : ℝ) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  have hrhs : 4 * (2979 : ℝ) / Real.sqrt ((2 ^ 30 : ℕ) : ℝ) = 2979 / 8192 := by
    rw [hsqrt]; norm_num
  refine ⟨card_galoisField 2 30 (by omega), by simpa using hdeg, hind, htv_val, hrhs, ?_⟩
  rw [htv_val, hrhs]; norm_num

/-- **Asymptotic Refutation of `c * d^(3/2) / √q` for every `c < 1 / (4 √2)` and every `n ≥ 2`:**
Using `Q = 3^s` (`u = 3, k = 2`), `d_TV / (d^(3/2) / √q) → 1 / (4 √2)`, refuting every
`o(d^(3/2)/√q)` bound and every `c * d^(3/2)/√q` bound with `c < 1 / (4 √2)`. -/
theorem asymptotic_refutation_three_halves {n : ℕ} (hn : 2 ≤ n) {c : ℝ}
    (hc : c < 1 / (4 * Real.sqrt 2)) :
    ∃ (p r d : ℕ) (_ : Fact p.Prime) (_ : 1 ≤ r) (_ : 1 ≤ d)
      (f : MvPolynomial (Fin n) (GaloisField p r)),
      f.totalDegree ≤ d ∧
      IsIndecomposable f ∧
      c * (d : ℝ) ^ (3 / 2 : ℝ) / Real.sqrt ((p ^ r : ℕ) : ℝ) < tvDist f := by
  -- Pick `s ≥ 3` large enough so `Q = 3^s` satisfies `Q ≥ 17` and beats `c`
  have hδ : 0 < 1 / (4 * Real.sqrt 2) - c := sub_pos.mpr hc
  have hsqrt2_pos : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  obtain ⟨N, hN⟩ := exists_nat_gt (1 / (4 * Real.sqrt 2 * (1 / (4 * Real.sqrt 2) - c)))
  set s := max 3 N
  set Q := 3 ^ s
  have hQ_ge_s : s ≤ Q := le_trans (Nat.lt_pow_self (by omega : 1 < 3)).le (le_refl _)
  have hQ17 : 17 ≤ Q := by
    have : 3 ^ 3 ≤ 3 ^ s := Nat.pow_le_pow_right (by omega) (le_max_left 3 N)
    omega
  have hQ_gt : 1 / (4 * Real.sqrt 2 * (1 / (4 * Real.sqrt 2) - c)) < (Q : ℝ) := by
    have hNle : (N : ℝ) ≤ (Q : ℝ) := by
      exact_mod_cast le_trans (le_max_right 3 N) hQ_ge_s
    linarith
  have hodd : Odd Q := Odd.pow ⟨1, rfl⟩
  have hcard : Fintype.card (GaloisField 3 (6 * s)) = Q ^ 6 := by
    rw [card_galoisField 3 (6 * s) (by omega), show Q ^ 6 = 3 ^ (6 * s) by
      simp only [Q, ← pow_mul, mul_comm]]
  set d := 2 * (Q ^ 2 - Q + 1)
  have hd_pos : 1 ≤ d := by
    dsimp only [d]
    have : Q ≤ Q ^ 2 := by nlinarith
    omega
  set f := counterexamplePoly n Q d hn (GaloisField 3 (6 * s))
  have ⟨hdeg, hind, htv, _⟩ :=
    corollary4_odd_char (n := n) (p := 3) (s := s) hn (by omega) hodd hQ17 hcard
  refine ⟨3, 6 * s, d, factPrime3, by omega, hd_pos, f, hdeg.le, hind, ?_⟩
  rw [htv]
  have hQpos : (0 : ℝ) < (Q : ℝ) := by positivity
  have hQ2_pos : (0 : ℝ) < (Q : ℝ) ^ 2 := by positivity
  have hsqrtq : Real.sqrt ((3 ^ (6 * s) : ℕ) : ℝ) = (Q : ℝ) ^ 3 := by
    have hpow : ((3 ^ (6 * s) : ℕ) : ℝ) = ((Q : ℝ) ^ 3) ^ 2 := by
      simp only [Q]; push_cast; rw [← pow_mul, ← pow_mul]; congr 1; ring
    rw [hpow, Real.sqrt_sq (by positivity)]
  rw [hsqrtq]
  -- Bound `d ≤ 2 * Q^2`, so `d^(3/2) ≤ 2 * √2 * Q^3`
  have hd_le : (d : ℝ) ≤ 2 * (Q : ℝ) ^ 2 := by
    have hle : Q ≤ Q ^ 2 := by nlinarith
    have hd_cast : (d : ℝ) = 2 * ((Q : ℝ) ^ 2 - (Q : ℝ) + 1) := by
      dsimp only [d]
      rw [Nat.cast_mul, Nat.cast_add, Nat.cast_sub hle]
      push_cast
      ring
    rw [hd_cast]
    have hQ17r : (17 : ℝ) ≤ (Q : ℝ) := by exact_mod_cast hQ17
    linarith
  have hrpow : (2 * (Q : ℝ) ^ 2) ^ (3 / 2 : ℝ) = 2 * Real.sqrt 2 * (Q : ℝ) ^ 3 := by
    have h1 : (2 * (Q : ℝ) ^ 2) ^ (3 / 2 : ℝ) =
        ((2 * (Q : ℝ) ^ 2) ^ (1 / 2 : ℝ)) ^ (3 : ℕ) := by
      symm
      rw [← Real.rpow_natCast ((2 * (Q : ℝ) ^ 2) ^ (1 / 2 : ℝ)) 3,
        ← Real.rpow_mul (by positivity)]
      norm_num
    rw [h1, ← Real.sqrt_eq_rpow, Real.sqrt_mul (by norm_num), Real.sqrt_sq hQpos.le]
    have hsq2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    calc (Real.sqrt 2 * (Q : ℝ)) ^ 3
        = Real.sqrt 2 ^ 2 * Real.sqrt 2 * (Q : ℝ) ^ 3 := by ring
      _ = 2 * Real.sqrt 2 * (Q : ℝ) ^ 3 := by rw [hsq2]
  have hd_rpow_le : (d : ℝ) ^ (3 / 2 : ℝ) ≤ 2 * Real.sqrt 2 * (Q : ℝ) ^ 3 := by
    rw [← hrpow]
    exact Real.rpow_le_rpow (by positivity) hd_le (by norm_num)
  by_cases hc0 : c ≤ 0
  · have hlhs : c * (d : ℝ) ^ (3 / 2 : ℝ) / (Q : ℝ) ^ 3 ≤ 0 := by
      have : 0 ≤ (d : ℝ) ^ (3 / 2 : ℝ) / (Q : ℝ) ^ 3 := by positivity
      nlinarith [mul_div_assoc c ((d : ℝ) ^ (3 / 2 : ℝ)) ((Q : ℝ) ^ 3)]
    have hrhs : 0 < ((Q : ℝ) ^ 2 - 1) / (2 * (Q : ℝ) ^ 2) := by
      have hQ17r : (17 : ℝ) ≤ (Q : ℝ) := by exact_mod_cast hQ17
      exact div_pos (by nlinarith) (by positivity)
    linarith
  · push Not at hc0
    have hlhs_le : c * (d : ℝ) ^ (3 / 2 : ℝ) / (Q : ℝ) ^ 3 ≤ 2 * Real.sqrt 2 * c := by
      calc c * (d : ℝ) ^ (3 / 2 : ℝ) / (Q : ℝ) ^ 3
          ≤ c * (2 * Real.sqrt 2 * (Q : ℝ) ^ 3) / (Q : ℝ) ^ 3 := by
            gcongr
        _ = 2 * Real.sqrt 2 * c := by
            field_simp [ne_of_gt hQpos]
    have hstrict : 2 * Real.sqrt 2 * c < ((Q : ℝ) ^ 2 - 1) / (2 * (Q : ℝ) ^ 2) := by
      have h1 : 1 < (Q : ℝ) * (4 * Real.sqrt 2 * (1 / (4 * Real.sqrt 2) - c)) := by
        have hpos : 0 < 4 * Real.sqrt 2 * (1 / (4 * Real.sqrt 2) - c) := by positivity
        have hmul := (div_lt_iff₀ hpos).mp hQ_gt
        linarith
      have h2 : 4 * Real.sqrt 2 * (1 / (4 * Real.sqrt 2) - c) = 1 - 4 * Real.sqrt 2 * c := by
        field_simp [ne_of_gt hsqrt2_pos]
      rw [h2] at h1
      have hQ17r : (17 : ℝ) ≤ (Q : ℝ) := by exact_mod_cast hQ17
      have h3 : 1 < (Q : ℝ) ^ 2 * (1 - 4 * Real.sqrt 2 * c) := by
        have hpos : 0 < 1 - 4 * Real.sqrt 2 * c := by
          rw [← h2]; positivity
        nlinarith
      rw [lt_div_iff₀ (by positivity)]
      nlinarith
    linarith

/-- **Direct Existential Refutation of `algorithmic-method-small-field-prg-r1`:**
Exhibits an explicit prime power `q = 17^6`, `n = 2`, `d = 546`, and indecomposable polynomial
`f ∈ 𝔽_{17^6}[x₁, x₂]` with `deg(f) ≤ d` and `d_TV(f(U), U) > 4 d / √q`. -/
theorem refutation_algorithmic_method_small_field_prg_r1 :
    ∃ (p r n d : ℕ) (_ : Fact p.Prime) (_ : 1 ≤ r) (_ : 1 ≤ n) (_ : 1 ≤ d)
      (f : MvPolynomial (Fin n) (GaloisField p r)),
      f.totalDegree ≤ d ∧
      IsIndecomposable f ∧
      4 * (d : ℝ) / Real.sqrt ((p ^ r : ℕ) : ℝ) < tvDist f := by
  have ⟨_, hdeg, hind, _, _, _, hlt⟩ := concrete_witness_17_pow_6
  exact ⟨17, 6, 2, 546, factPrime17, by omega, by omega, by omega,
    MvPolynomial.X 0 ^ 289 - MvPolynomial.X 0 + MvPolynomial.X 1 ^ 546,
    hdeg.le, hind, hlt⟩

/-- **Exact Negation of `ConjectureStatementGaloisField`.** -/
theorem not_conjecture_galoisField : ¬ ConjectureStatementGaloisField := by
  intro hconj
  rcases refutation_algorithmic_method_small_field_prg_r1 with
    ⟨p, r, n, d, hp, hr, hn, hd, f, hdeg, hind, hlt⟩
  have hle := @hconj p r hp hr n d hn hd f hdeg hind
  linarith

/-- **Exact Negation of `ConjectureStatement` (quantified over all finite fields).** -/
theorem not_conjecture_algorithmic_method_small_field_prg_r1 : ¬ ConjectureStatement := by
  intro hconj
  apply not_conjecture_galoisField
  intro p r hp hr n d hn hd f hdeg hind
  have hle := hconj (GaloisField p r) n d hn hd f hdeg hind
  rwa [card_galoisField p r hr] at hle

end AlgorithmicMethodSmallFieldPrgR1
