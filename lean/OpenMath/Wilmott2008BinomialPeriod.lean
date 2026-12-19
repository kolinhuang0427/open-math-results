import Mathlib.Data.Nat.Choose.Dvd
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.ZMod.Basic
import Mathlib.FieldTheory.Finite.GaloisField
import Mathlib.FieldTheory.Separable
import Mathlib.RingTheory.Polynomial.Basic
import Mathlib.Tactic

/-!
# Wilmott–Wild (`arXiv:0811.1879v1` §3 Conjecture, 18 Years Open)
# Exact Period of Wilmott's Binomial Summation Sequence Modulo `p^m`

This file formalizes the complete proof from
`targets/wilmott-0811.1879-binomial-period/PROOF.md` (Report #223), resolving the Conjecture of:

> C. M. Wilmott and P. R. Wild, *"On a Generalized Quantum SWAP Gate"*,
> `arXiv:0811.1879v1` (Nov 2008), §3 p. 9.

## Main Theorem Formalized

For every prime `p`, every integer `m ≥ 1`, and `q := p ^ m`, the binomial summation sequence
```
a_j := ∑_{i = 0}^{⌊j / q⌋} Nat.choose (j - (q - 1) * i) i   (mod q)
```
is purely periodic modulo `q` with **exact minimal period** `T = p ^ (m - 1) * (p ^ (2 * m) - 1)`.
-/

open Polynomial

namespace OpenMath.Wilmott2008BinomialPeriod

/-! ### 1. Sequence Definition, Recurrence, and Monic Polynomial `f_q` -/

/-- Wilmott's binomial summation sequence (`arXiv:0811.1879v1` §3):
`wilmottSeq q j = ∑_{i = 0}^{⌊j / q⌋} Nat.choose (j - (q - 1) * i) i`. -/
def wilmottSeq (q j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (j / q + 1), Nat.choose (j - (q - 1) * i) i

/-- Characteristic polynomial `f_q(X) = X^q - X^(q - 1) - 1 ∈ R[X]`. -/
noncomputable def charPoly (R : Type*) [CommRing R] (q : ℕ) : R[X] :=
  X ^ q - X ^ (q - 1) - 1

lemma charPoly_map {R S : Type*} [CommRing R] [CommRing S] (φ : R →+* S) (q : ℕ) :
    (charPoly R q).map φ = charPoly S q := by
  simp [charPoly]

lemma charPoly_monic {R : Type*} [CommRing R] {q : ℕ} (hq : 2 ≤ q) :
    (charPoly R q).Monic := by
  have h1 : (X ^ (q - 1) + 1 : R[X]).natDegree < q := by
    have hlt1 : (X ^ (q - 1) : R[X]).natDegree < q := by
      by_cases hnt : Nontrivial R
      · rw [natDegree_X_pow]; omega
      · rw [not_nontrivial_iff_subsingleton] at hnt
        have : (X ^ (q - 1) : R[X]) = 0 := Subsingleton.elim _ _
        rw [this, natDegree_zero]; omega
    have hlt2 : (1 : R[X]).natDegree < q := by rw [natDegree_one]; omega
    exact lt_of_le_of_lt (natDegree_add_le _ _) (max_lt hlt1 hlt2)
  have heq : charPoly R q = X ^ q - (X ^ (q - 1) + 1) := by unfold charPoly; ring
  rw [heq]
  by_cases hnt : Nontrivial R
  · refine (monic_X_pow q).sub_of_left (degree_lt_degree ?_)
    rw [natDegree_X_pow]; exact h1
  · rw [not_nontrivial_iff_subsingleton] at hnt
    rw [Polynomial.Monic, Polynomial.leadingCoeff]; exact Subsingleton.elim _ _

lemma charPoly_natDegree {R : Type*} [CommRing R] [Nontrivial R] {q : ℕ} (hq : 2 ≤ q) :
    (charPoly R q).natDegree = q := by
  have h1 : (X ^ (q - 1) + 1 : R[X]).natDegree < q := by
    have hlt1 : (X ^ (q - 1) : R[X]).natDegree < q := by rw [natDegree_X_pow]; omega
    have hlt2 : (1 : R[X]).natDegree < q := by rw [natDegree_one]; omega
    exact lt_of_le_of_lt (natDegree_add_le _ _) (max_lt hlt1 hlt2)
  have heq : charPoly R q = X ^ q - (X ^ (q - 1) + 1) := by unfold charPoly; ring
  rw [heq, natDegree_sub_eq_left_of_natDegree_lt]
  · exact natDegree_X_pow q
  · rwa [natDegree_X_pow]

/-- Initial values: `wilmottSeq q j = 1` for all `0 ≤ j < q`. -/
lemma wilmottSeq_lt {q j : ℕ} (hj : j < q) : wilmottSeq q j = 1 := by
  unfold wilmottSeq
  rw [Nat.div_eq_of_lt hj]
  simp

/-- Fundamental recurrence (`PROOF.md` Lemma 1):
`wilmottSeq q (j + q) = wilmottSeq q (j + q - 1) + wilmottSeq q j` for all `q ≥ 2, j ≥ 0`. -/
lemma wilmottSeq_rec {q : ℕ} (hq : 2 ≤ q) (j : ℕ) :
    wilmottSeq q (j + q) = wilmottSeq q (j + q - 1) + wilmottSeq q j := by
  unfold wilmottSeq
  have hq0 : 0 < q := by omega
  rw [Nat.add_div_right j hq0]
  set l := j / q
  set r := j % q
  have hjm : j = q * l + r := (Nat.div_add_mod j q).symm
  have hrlt : r < q := Nat.mod_lt j hq0
  have hq1 : q - 1 + 1 = q := by omega
  by_cases hr0 : r = 0
  · rw [hr0, add_zero] at hjm
    have hdiv_m1 : (j + q - 1) / q = l := by
      have : j + q - 1 = q * l + (q - 1) := by omega
      rw [this, Nat.mul_add_div hq0, Nat.div_eq_of_lt (by omega), add_zero]
    rw [hdiv_m1, Finset.sum_range_succ, Finset.sum_range_succ', Finset.sum_range_succ', Finset.sum_range_succ]
    have htop1 : Nat.choose (j + q - (q - 1) * (l + 1)) (l + 1) = 1 := by
      have harg : j + q - (q - 1) * (l + 1) = l + 1 := by
        have h1 : (q - 1) * (l + 1) + (l + 1) = q * (l + 1) := by
          cases q with | zero => omega | succ q' => simp; ring
        have h2 : j + q = q * (l + 1) := by rw [hjm]; ring
        exact Nat.sub_eq_of_eq_add (by rw [h2, ← h1, add_comm])
      rw [harg, Nat.choose_self]
    have htop2 : Nat.choose (j - (q - 1) * l) l = 1 := by
      have harg : j - (q - 1) * l = l := by
        have h1 : (q - 1) * l + l = q * l := by
          cases q with | zero => omega | succ q' => simp; ring
        exact Nat.sub_eq_of_eq_add (by rw [hjm, ← h1, add_comm])
      rw [harg, Nat.choose_self]
    have hmid : ∑ x ∈ Finset.range l, Nat.choose (j + q - (q - 1) * (x + 1)) (x + 1) =
        ∑ x ∈ Finset.range l, Nat.choose (j + q - 1 - (q - 1) * (x + 1)) (x + 1) +
        ∑ x ∈ Finset.range l, Nat.choose (j - (q - 1) * x) x := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun x hx => ?_
      have hxl : x < l := Finset.mem_range.mp hx
      have hle : (q - 1) * (x + 1) ≤ j + q - 1 := by
        have : (q - 1) * (x + 1) ≤ q * l := by
          calc (q - 1) * (x + 1) ≤ q * (x + 1) := Nat.mul_le_mul_right _ (by omega)
            _ ≤ q * l := Nat.mul_le_mul_left _ hxl
        omega
      have harg1 : j + q - (q - 1) * (x + 1) = (j + q - 1 - (q - 1) * (x + 1)) + 1 := by omega
      have harg2 : j - (q - 1) * x = j + q - 1 - (q - 1) * (x + 1) := by
        have hmul : (q - 1) * (x + 1) = (q - 1) * x + (q - 1) := by ring
        omega
      rw [harg1, harg2, Nat.choose_succ_succ, add_comm]
    simp only [mul_zero, Nat.sub_zero, Nat.choose_zero_right, htop1, htop2, hmid]
    ring
  · have hdiv_m1 : (j + q - 1) / q = l + 1 := by
      have hmul : q * (l + 1) = q * l + q := by ring
      have : j + q - 1 = q * (l + 1) + (r - 1) := by omega
      rw [this, Nat.mul_add_div hq0, Nat.div_eq_of_lt (by omega : r - 1 < q), add_zero]
    rw [hdiv_m1]
    have hL : ∑ i ∈ Finset.range (l + 1 + 1), Nat.choose (j + q - (q - 1) * i) i =
        ∑ x ∈ Finset.range (l + 1), Nat.choose (j + q - (q - 1) * (x + 1)) (x + 1) +
        Nat.choose (j + q - (q - 1) * 0) 0 := Finset.sum_range_succ' _ _
    have hR : ∑ i ∈ Finset.range (l + 1 + 1), Nat.choose (j + q - 1 - (q - 1) * i) i =
        ∑ x ∈ Finset.range (l + 1), Nat.choose (j + q - 1 - (q - 1) * (x + 1)) (x + 1) +
        Nat.choose (j + q - 1 - (q - 1) * 0) 0 := Finset.sum_range_succ' _ _
    rw [hL, hR]
    have hmid : ∑ x ∈ Finset.range (l + 1), Nat.choose (j + q - (q - 1) * (x + 1)) (x + 1) =
        ∑ x ∈ Finset.range (l + 1), Nat.choose (j + q - 1 - (q - 1) * (x + 1)) (x + 1) +
        ∑ x ∈ Finset.range (l + 1), Nat.choose (j - (q - 1) * x) x := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun x hx => ?_
      have hxl : x ≤ l := Nat.lt_succ_iff.mp (Finset.mem_range.mp hx)
      have hle : (q - 1) * (x + 1) ≤ j + q - 1 := by
        have h1 : (q - 1) * (x + 1) ≤ q * (l + 1) := by
          calc (q - 1) * (x + 1) ≤ q * (x + 1) := Nat.mul_le_mul_right _ (by omega)
            _ ≤ q * (l + 1) := Nat.mul_le_mul_left _ (Nat.succ_le_succ hxl)
        have hmul : q * (l + 1) = q * l + q := by ring
        have h2 : q * (l + 1) ≤ j + q - 1 := by omega
        omega
      have harg1 : j + q - (q - 1) * (x + 1) = (j + q - 1 - (q - 1) * (x + 1)) + 1 := by omega
      have harg2 : j - (q - 1) * x = j + q - 1 - (q - 1) * (x + 1) := by
        have hmul : (q - 1) * (x + 1) = (q - 1) * x + (q - 1) := by ring
        omega
      rw [harg1, harg2, Nat.choose_succ_succ, add_comm]
    simp only [mul_zero, Nat.sub_zero, Nat.choose_zero_right, hmid]
    ring

/-! ### 2. Lemma 1: Periodicity Mod `q` ↔ Divisibility `charPoly (ZMod q) q ∣ X^d - 1` -/

private lemma coeff_finset_sum {R ι : Type*} [Semiring R] (s : Finset ι) (f : ι → R[X]) (k : ℕ) :
    (∑ i ∈ s, f i).coeff k = ∑ i ∈ s, (f i).coeff k := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => simp [Finset.sum_insert ha]

/-- Helper: any sequence `u : ℕ → ZMod q` defines a `ZMod q`-linear functional on `(ZMod q)[X]`. -/
private noncomputable def polyEvalSeq {q : ℕ} (u : ℕ → ZMod q) : (ZMod q)[X] →ₗ[ZMod q] ZMod q where
  toFun P := P.sum fun k a => a * u k
  map_add' P Q := by
    simp only [Polynomial.sum_def]
    have hsub : (P + Q).support ⊆ P.support ∪ Q.support := Polynomial.support_add
    rw [Finset.sum_subset hsub (fun k _ hk => by rw [Polynomial.notMem_support_iff.mp hk, zero_mul]),
        Finset.sum_subset (Finset.subset_union_left (s₁ := P.support) (s₂ := Q.support))
          (fun k _ hk => by rw [Polynomial.notMem_support_iff.mp hk, zero_mul]),
        Finset.sum_subset (Finset.subset_union_right (s₁ := P.support) (s₂ := Q.support))
          (fun k _ hk => by rw [Polynomial.notMem_support_iff.mp hk, zero_mul]),
        ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k _ => by rw [Polynomial.coeff_add, add_mul]
  map_smul' c P := by
    simp only [RingHom.id_apply, smul_eq_mul, Polynomial.sum_def, Finset.mul_sum]
    have hsub : (c • P).support ⊆ P.support := fun k hk => by
      rw [Polynomial.mem_support_iff, Polynomial.coeff_smul, smul_eq_mul] at hk
      rw [Polynomial.mem_support_iff]
      exact fun h0 => hk (by rw [h0, mul_zero])
    rw [Finset.sum_subset hsub]
    · refine Finset.sum_congr rfl fun k _ => by simp [mul_assoc]
    · intro k _ hk; rw [Polynomial.notMem_support_iff.mp hk, zero_mul]

private lemma polyEvalSeq_X_pow {q : ℕ} (u : ℕ → ZMod q) (k : ℕ) :
    polyEvalSeq u (X ^ k) = u k := by
  simp only [polyEvalSeq, LinearMap.coe_mk, AddHom.coe_mk, Polynomial.X_pow_eq_monomial]
  rw [Polynomial.sum_monomial_index (n := k) (1 : ZMod q) (fun k a => a * u k) (zero_mul (u k)), one_mul]

private lemma polyEvalSeq_mul_charPoly_eq_zero {q : ℕ} (hq : 2 ≤ q) (u : ℕ → ZMod q)
    (hrec : ∀ j, u (j + q) = u (j + q - 1) + u j) (g : (ZMod q)[X]) :
    polyEvalSeq u (charPoly (ZMod q) q * g) = 0 := by
  induction g using Polynomial.induction_on' with
  | add p₁ p₂ h₁ h₂ => rw [mul_add, map_add, h₁, h₂, add_zero]
  | monomial k a =>
    have hmul : charPoly (ZMod q) q * monomial k a =
        a • (X ^ (k + q) - X ^ (k + q - 1) - X ^ k) := by
      rw [← C_mul_X_pow_eq_monomial, charPoly]
      have h1 : X ^ q * (C a * X ^ k) = a • X ^ (k + q) := by
        rw [Algebra.smul_def, Polynomial.algebraMap_eq, pow_add]; ring
      have h2 : X ^ (q - 1) * (C a * X ^ k) = a • X ^ (k + q - 1) := by
        have hkq : k + q - 1 = k + (q - 1) := by omega
        rw [hkq, Algebra.smul_def, Polynomial.algebraMap_eq, pow_add]; ring
      have h3 : (1 : (ZMod q)[X]) * (C a * X ^ k) = a • X ^ k := by
        rw [Algebra.smul_def, Polynomial.algebraMap_eq, one_mul]
      rw [sub_mul, sub_mul, h1, h2, h3, smul_sub, smul_sub]
    rw [hmul, map_smul, map_sub, map_sub, polyEvalSeq_X_pow, polyEvalSeq_X_pow, polyEvalSeq_X_pow, hrec k]
    simp

/-- **Lemma 1 (`PROOF.md`):** For `q ≥ 2` and `d ≥ 0`, `d` is a period of `(wilmottSeq q j mod q)`
if and only if `charPoly (ZMod q) q ∣ (X ^ d - 1)` in `(ZMod q)[X]`. -/
lemma period_iff_dvd {q : ℕ} (hq : 2 ≤ q) (d : ℕ) :
    (∀ j : ℕ, (wilmottSeq q (j + d) : ZMod q) = (wilmottSeq q j : ZMod q)) ↔
    charPoly (ZMod q) q ∣ (X ^ d - 1 : (ZMod q)[X]) := by
  haveI : NeZero q := ⟨by omega⟩
  haveI : Nontrivial (ZMod q) := ZMod.nontrivial_iff.mpr (by omega)
  let a : ℕ → ZMod q := fun j => (wilmottSeq q j : ZMod q)
  have ha_rec : ∀ j, a (j + q) = a (j + q - 1) + a j := fun j => by
    dsimp only [a]; rw [wilmottSeq_rec hq j, Nat.cast_add]
  constructor
  · intro hper
    let c : ℕ → ZMod q := fun j => a (j + 1) - a j
    have hc_rec : ∀ j, c (j + q) = c (j + q - 1) + c j := fun j => by
      dsimp only [c]
      have h1 : j + q + 1 = (j + 1) + q := by omega
      have h2 : j + q - 1 + 1 = j + q := by omega
      have h3 : j + 1 + q - 1 = j + q := by omega
      rw [h1, ha_rec (j + 1), ha_rec j, h2, h3]; ring
    have hc_lt : ∀ j, j < q - 1 → c j = 0 := fun j hj => by
      dsimp only [c, a]
      rw [wilmottSeq_lt (by omega), wilmottSeq_lt (by omega), sub_self]
    have hc_top : c (q - 1) = 1 := by
      dsimp only [c, a]
      have hq1 : q - 1 + 1 = q := by omega
      rw [hq1, wilmottSeq_lt (by omega : q - 1 < q)]
      have haq : wilmottSeq q q = 2 := by
        have h0 := wilmottSeq_rec hq 0
        simp only [zero_add] at h0
        rw [h0, wilmottSeq_lt (by omega : q - 1 < q), wilmottSeq_lt (by omega : 0 < q)]
      rw [haq]; norm_num
    have hc_per : ∀ j, c (j + d) = c j := fun j => by
      dsimp only [c, a]
      have h1 : j + d + 1 = (j + 1) + d := by omega
      rw [h1, hper (j + 1), hper j]
    let f := charPoly (ZMod q) q
    have hf_monic : f.Monic := charPoly_monic hq
    set h : (ZMod q)[X] := (X ^ d - 1 : (ZMod q)[X]) %ₘ f
    set g : (ZMod q)[X] := (X ^ d - 1 : (ZMod q)[X]) /ₘ f
    have hg : (X ^ d - 1 : (ZMod q)[X]) = h + f * g :=
      (Polynomial.modByMonic_add_div (X ^ d - 1 : (ZMod q)[X]) f).symm
    have hdeg_h : h.natDegree < q := by
      by_cases hh0 : h = 0
      · rw [hh0, natDegree_zero]; omega
      · have hlt : h.degree < f.degree := Polynomial.degree_modByMonic_lt (X ^ d - 1 : (ZMod q)[X]) hf_monic
        rw [Polynomial.degree_eq_natDegree hh0, Polynomial.degree_eq_natDegree hf_monic.ne_zero,
          charPoly_natDegree hq] at hlt
        exact WithBot.coe_lt_coe.mp hlt
    have heval_zero : ∀ k : ℕ, polyEvalSeq c (X ^ k * h) = 0 := fun k => by
      have h1 : X ^ k * (X ^ d - 1) = X ^ k * h + f * (X ^ k * g) := by
        rw [hg, mul_add, ← mul_assoc, mul_comm (X ^ k) f, mul_assoc]
      have h2 : polyEvalSeq c (X ^ k * (X ^ d - 1)) = 0 := by
        have hsub : X ^ k * (X ^ d - 1 : (ZMod q)[X]) = X ^ (k + d) - X ^ k := by
          rw [mul_sub, mul_one, pow_add]
        rw [hsub, map_sub, polyEvalSeq_X_pow, polyEvalSeq_X_pow, hc_per k, sub_self]
      rw [h1, map_add, polyEvalSeq_mul_charPoly_eq_zero hq c hc_rec, add_zero] at h2
      exact h2
    have hcoeff_zero : ∀ k : ℕ, k < q → h.coeff (q - 1 - k) = 0 := by
      intro k
      induction k using Nat.strong_induction_on with
      | ind k ih =>
        intro hkq
        have h0 := heval_zero k
        have hexp : polyEvalSeq c (X ^ k * h) = ∑ r ∈ Finset.range q, h.coeff r * c (r + k) := by
          have hsub : (X ^ k * h).support ⊆ (Finset.range q).image (· + k) := by
            intro n hn
            rw [Polynomial.mem_support_iff, Polynomial.coeff_X_pow_mul'] at hn
            split_ifs at hn with hkn
            · refine Finset.mem_image.mpr ⟨n - k, Finset.mem_range.mpr ?_, Nat.sub_add_cancel hkn⟩
              by_contra hge; exact hn (Polynomial.coeff_eq_zero_of_natDegree_lt (by omega))
            · exact absurd rfl hn
          rw [polyEvalSeq, LinearMap.coe_mk, AddHom.coe_mk, Polynomial.sum_def,
            Finset.sum_subset hsub (fun n _ hn => by simp [Polynomial.notMem_support_iff.mp hn]),
            Finset.sum_image (fun _ _ _ _ h => Nat.add_right_cancel h)]
          refine Finset.sum_congr rfl fun r _ => by
            rw [Polynomial.coeff_X_pow_mul', if_pos (Nat.le_add_left k r), Nat.add_sub_cancel]
        rw [hexp] at h0
        have hsing : ∑ r ∈ Finset.range q, h.coeff r * c (r + k) =
            h.coeff (q - 1 - k) * c (q - 1 - k + k) := by
          rw [Finset.sum_eq_single (q - 1 - k)]
          · intro r hr hne
            have hrq : r < q := Finset.mem_range.mp hr
            by_cases hlt : r < q - 1 - k
            · rw [hc_lt (r + k) (by omega), mul_zero]
            · have hr_eq : r = q - 1 - (q - 1 - r) := by omega
              rw [hr_eq, ih (q - 1 - r) (by omega) (by omega), zero_mul]
          · intro hnot; exact absurd (Finset.mem_range.mpr (by omega)) hnot
        rw [hsing, show q - 1 - k + k = q - 1 by omega, hc_top, mul_one] at h0
        exact h0
    have hh0 : h = 0 := by
      ext r
      by_cases hrq : r < q
      · have : r = q - 1 - (q - 1 - r) := by omega
        rw [this]; exact hcoeff_zero (q - 1 - r) (by omega)
      · exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
    rw [hh0, zero_add] at hg
    exact ⟨g, hg⟩
  · rintro ⟨g, hg⟩ j
    have hmul : X ^ (j + d) - X ^ j = charPoly (ZMod q) q * (X ^ j * g) := by
      calc X ^ (j + d) - X ^ j = X ^ j * (X ^ d - 1) := by rw [mul_sub, mul_one, pow_add]
        _ = X ^ j * (charPoly (ZMod q) q * g) := by rw [hg]
        _ = charPoly (ZMod q) q * (X ^ j * g) := by ring
    have h0 : polyEvalSeq a (X ^ (j + d) - X ^ j) = 0 := by
      rw [hmul]; exact polyEvalSeq_mul_charPoly_eq_zero hq a ha_rec _
    rw [map_sub, polyEvalSeq_X_pow, polyEvalSeq_X_pow, sub_eq_zero] at h0
    exact h0

/-! ### 3. Lemmas 2 & 3: Separability, Root Parameterization in `𝔽_{q²}`, and Exact Order `q² - 1` Mod `p` -/

/-- Shared Galois-field helper: in `K = GaloisField p (2 * m)`, every `t` with `t^(q + 1) = 1`
and `t ≠ -1` yields a root `α = 1 + t⁻¹` of `charPoly K q` with `α^(q - 1) = t` and `α^q = t + 1`. -/
private lemma galois_root_props {p m : ℕ} [Fact p.Prime] (hm : 1 ≤ m)
    (t : GaloisField p (2 * m)) (ht_pow : t ^ (p ^ m + 1) = 1) (ht_ne_neg1 : t ≠ -1) :
    let q := p ^ m
    let α := (1 : GaloisField p (2 * m)) + t⁻¹
    t ≠ 0 ∧ α ≠ 0 ∧ α ^ q = t + 1 ∧ α ^ (q - 1) = t ∧ (charPoly (GaloisField p (2 * m)) q).IsRoot α := by
  intro q α
  have hp : p.Prime := Fact.out
  have hq2 : 2 ≤ q := le_trans hp.two_le (by simpa using Nat.pow_le_pow_right hp.pos hm)
  have ht_ne0 : t ≠ 0 := fun h0 => by rw [h0, zero_pow (by omega)] at ht_pow; exact zero_ne_one ht_pow
  have hα_ne0 : α ≠ 0 := fun h0 => ht_ne_neg1 (by
    have : t⁻¹ = -1 := eq_neg_of_add_eq_zero_right h0
    have := congrArg Inv.inv this; simpa using this)
  have hα_q : α ^ q = t + 1 := by
    have htq : t ^ q = t⁻¹ := by
      apply mul_right_cancel₀ ht_ne0; rw [← pow_succ, ht_pow, inv_mul_cancel₀ ht_ne0]
    calc α ^ q = 1 ^ q + (t⁻¹) ^ q := add_pow_char_pow (1 : GaloisField p (2 * m)) t⁻¹ p m
      _ = 1 + (t ^ q)⁻¹ := by rw [one_pow, inv_pow]
      _ = 1 + t := by rw [htq, inv_inv]
      _ = t + 1 := add_comm 1 t
  have hα_q1 : α ^ (q - 1) = t := by
    apply mul_right_cancel₀ hα_ne0
    rw [← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ q), hα_q]
    dsimp only [α]
    rw [mul_add, mul_one, mul_inv_cancel₀ ht_ne0]
  have hroot : (charPoly (GaloisField p (2 * m)) q).IsRoot α := by
    rw [Polynomial.IsRoot, charPoly, eval_sub, eval_sub, eval_pow, eval_pow, eval_X, eval_one, hα_q, hα_q1]
    ring
  exact ⟨ht_ne0, hα_ne0, hα_q, hα_q1, hroot⟩

/-- Helper: powers `g^a` (`a < orderOf g`) are pairwise distinct in any group. -/
private lemma pow_inj_of_lt_orderOf {G : Type*} [Group G] (g : G) {a b : ℕ}
    (ha : a < orderOf g) (hb : b < orderOf g) (heq : g ^ a = g ^ b) : a = b := by
  wlog hle : a ≤ b generalizing a b
  · exact (this hb ha heq.symm (Nat.le_of_not_le hle)).symm
  have hsub : g ^ (b - a) = 1 := by
    apply mul_left_cancel (a := g ^ a)
    rw [← pow_add, Nat.add_sub_of_le hle, mul_one, heq]
  have hdvd : orderOf g ∣ b - a := orderOf_dvd_of_pow_eq_one hsub
  by_cases h0 : b - a = 0
  · omega
  · have := Nat.le_of_dvd (Nat.pos_of_ne_zero h0) hdvd
    omega

/-- Shared Galois-field helper: existence of a primitive `(q + 1)`-th root of unity `ζu` in `(GaloisField p (2*m))ˣ`. -/
private lemma exists_primitive_mu {p m : ℕ} [Fact p.Prime] (hm : 1 ≤ m) :
    ∃ ζu : (GaloisField p (2 * m))ˣ, orderOf ζu = p ^ m + 1 := by
  classical
  let K := GaloisField p (2 * m)
  letI : Fintype K := Fintype.ofFinite K
  set q := p ^ m
  have hp : p.Prime := Fact.out
  have hq2 : 2 ≤ q := le_trans hp.two_le (by simpa using Nat.pow_le_pow_right hp.pos hm)
  have hq2_pos : 1 ≤ q ^ 2 := by nlinarith
  have hcardK : Fintype.card K = q ^ 2 := by
    rw [← Nat.card_eq_fintype_card, GaloisField.card p (2 * m) (by omega),
      show 2 * m = m * 2 by ring, pow_mul]
  obtain ⟨g, hg⟩ := IsCyclic.exists_generator (α := Kˣ)
  have hord_g : orderOf g = q ^ 2 - 1 := by
    rw [orderOf_eq_card_of_forall_mem_zpowers hg, Nat.card_eq_fintype_card, Fintype.card_units, hcardK]
  have hfac : (q + 1) * (q - 1) = q ^ 2 - 1 := by zify [show 1 ≤ q by omega, hq2_pos]; ring
  refine ⟨g ^ (q - 1), ?_⟩
  have hgcd : Nat.gcd ((q + 1) * (q - 1)) (q - 1) = q - 1 := Nat.gcd_eq_right (dvd_mul_left _ _)
  rw [orderOf_pow, hord_g, ← hfac, hgcd]
  exact Nat.mul_div_cancel _ (by omega)

/-- **Lemma 2 (`PROOF.md`):** Over `ZMod p` (`p` prime, `q = p ^ m`, `m ≥ 1`),
`charPoly (ZMod p) q` is separable and divides `X ^ (q ^ 2 - 1) - 1`. -/
lemma charPoly_separable_and_dvd_mod_p {p m : ℕ} [Fact p.Prime] (hm : 1 ≤ m) :
    let q := p ^ m
    (charPoly (ZMod p) q).Separable ∧
    charPoly (ZMod p) q ∣ (X ^ (q ^ 2 - 1) - 1 : (ZMod p)[X]) := by
  intro q
  have hp : p.Prime := Fact.out
  have hq2 : 2 ≤ q := le_trans hp.two_le (by simpa using Nat.pow_le_pow_right hp.pos hm)
  have hq2_pos : 1 ≤ q ^ 2 := by nlinarith
  -- Step 1: `f'(X) = X^(q - 2)` in `(ZMod p)[X]`, coprime to `f` via `(-1)*f + (X^2 - X)*X^(q-2) = 1`!
  have hq_zero : (q : ZMod p) = 0 := (ZMod.natCast_eq_zero_iff q p).mpr (dvd_pow_self p (by omega))
  have hderiv : (charPoly (ZMod p) q).derivative = X ^ (q - 2) := by
    unfold charPoly
    rw [derivative_sub, derivative_sub, derivative_X_pow, derivative_X_pow, derivative_one, sub_zero]
    have h1 : ((q - 1 : ℕ) : ZMod p) = -1 := by
      have hadd : ((q - 1 : ℕ) : ZMod p) + ((1 : ℕ) : ZMod p) = 0 := by
        rw [← Nat.cast_add, Nat.sub_add_cancel (by omega), hq_zero]
      exact eq_neg_of_add_eq_zero_left (by simpa using hadd)
    rw [hq_zero, C_0, zero_mul, zero_sub, h1, map_neg, map_one, neg_mul, one_mul, neg_neg]
    congr 1
  have hsep : (charPoly (ZMod p) q).Separable := by
    rw [Polynomial.Separable, hderiv]
    refine ⟨-1, X ^ 2 - X, ?_⟩
    unfold charPoly
    have hq_eq1 : 2 + (q - 2) = q := by omega
    have hq_eq2 : q - 2 + 1 = q - 1 := by omega
    have hpow2 : (X ^ 2 : (ZMod p)[X]) * X ^ (q - 2) = X ^ q := by rw [← pow_add, hq_eq1]
    have hpow1 : (X : (ZMod p)[X]) * X ^ (q - 2) = X ^ (q - 1) := by rw [← pow_succ', hq_eq2]
    rw [neg_one_mul, sub_mul, hpow2, hpow1]; abel
  -- Step 2: Embed into `K = GaloisField p (2 * m)` (`|K| = q^2`) and produce all `q` distinct roots!
  classical
  let K := GaloisField p (2 * m)
  obtain ⟨ζu, hord_ζ⟩ := exists_primitive_mu (p := p) hm
  let mu : Finset K := (Finset.range (q + 1)).image fun k => ((ζu ^ k : Kˣ) : K)
  have hmu_card : mu.card = q + 1 := by
    have hinj : Set.InjOn (fun k => ((ζu ^ k : Kˣ) : K)) (Finset.range (q + 1)) := by
      intro a ha b hb heq
      exact pow_inj_of_lt_orderOf ζu
        (by rw [hord_ζ]; exact Finset.mem_range.mp ha)
        (by rw [hord_ζ]; exact Finset.mem_range.mp hb) (Units.ext heq)
    rw [Finset.card_image_of_injOn hinj, Finset.card_range]
  have hmu_pow : ∀ t ∈ mu, t ^ (q + 1) = 1 := by
    intro t ht; rw [Finset.mem_image] at ht; obtain ⟨k, _, rfl⟩ := ht
    rw [← Units.val_pow_eq_pow_val, ← pow_mul, mul_comm k (q + 1), pow_mul, ← hord_ζ, pow_orderOf_eq_one, one_pow, Units.val_one]
  -- `-1 ∈ mu` (since `(-1)^(q+1) = 1`, and `mu` already has ALL `q + 1` roots of `X^(q+1) - 1`!)
  have hneg1_mem : (-1 : K) ∈ mu := by
    have hpow : (-1 : K) ^ (q + 1) = 1 := by
      by_cases hp2' : p = 2
      · subst hp2'
        have h1 : (-1 : K) = 1 := by
          have h2 : (2 : K) = 0 := by exact_mod_cast CharP.cast_eq_zero K 2
          have : (1 : K) + 1 = 0 := by rwa [one_add_one_eq_two]
          exact eq_of_sub_eq_zero (by linear_combination -this)
        rw [h1, one_pow]
      · exact (hp.odd_of_ne_two hp2').pow.add_one.neg_one_pow
    -- If `-1 ∉ mu`, then `insert (-1) mu` has `q + 2` roots of `X^(q+1) - 1`, impossible!
    by_contra hnot
    let S := insert (-1 : K) mu
    have hne : (X ^ (q + 1) - 1 : K[X]) ≠ 0 := fun h0 => by
      have hne_z : q + 1 ≠ 0 := by omega
      have := congrArg (fun P => P.coeff (q + 1)) h0
      simp only [Polynomial.coeff_sub, Polynomial.coeff_X_pow, Polynomial.coeff_one,
        Polynomial.coeff_zero, ↓reduceIte, hne_z, sub_zero] at this
      exact one_ne_zero this
    have hsub : S.val ≤ (X ^ (q + 1) - 1 : K[X]).roots :=
      (Multiset.le_iff_subset S.nodup).mpr fun t ht => by
        rw [Finset.mem_val, Finset.mem_insert] at ht
        rw [Polynomial.mem_roots hne, Polynomial.IsRoot, eval_sub, eval_pow, eval_X, eval_one]
        rcases ht with rfl | ht'
        · rw [hpow, sub_self]
        · rw [hmu_pow t ht', sub_self]
    have hle : S.card ≤ q + 1 := calc
      S.card = S.val.card := rfl
      _ ≤ (X ^ (q + 1) - 1 : K[X]).roots.card := Multiset.card_le_card hsub
      _ ≤ (X ^ (q + 1) - 1 : K[X]).natDegree := Polynomial.card_roots' _
      _ ≤ q + 1 := (natDegree_sub_le _ _).trans (max_le (natDegree_X_pow_le _) (by simp))
    rw [Finset.card_insert_of_notMem hnot, hmu_card] at hle
    omega
  let α : K → K := fun t => 1 + t⁻¹
  let Rset : Finset K := (mu.erase (-1)).image α
  have hR_card : Rset.card = q := by
    have hinj : Set.InjOn α (mu.erase (-1)) := fun t₁ _ t₂ _ heq => inv_injective (add_left_cancel heq)
    rw [Finset.card_image_of_injOn hinj, Finset.card_erase_of_mem hneg1_mem, hmu_card, Nat.add_sub_cancel]
  have hfac : (q - 1) * (q + 1) = q ^ 2 - 1 := by zify [show 1 ≤ q by omega, hq2_pos]; ring
  have hdvd_K : charPoly K q ∣ (X ^ (q ^ 2 - 1) - 1 : K[X]) := by
    have hdvd_f : (∏ r ∈ Rset, (X - C r)) ∣ charPoly K q := by
      refine Finset.prod_dvd_of_coprime (fun r₁ _ r₂ _ hne =>
        Polynomial.pairwise_coprime_X_sub_C (fun _ _ h => h) hne) fun r hr => ?_
      rw [Finset.mem_image] at hr; obtain ⟨t, ht, rfl⟩ := hr
      exact Polynomial.dvd_iff_isRoot.mpr
        (galois_root_props hm t (hmu_pow t (Finset.mem_erase.mp ht).2) (Finset.mem_erase.mp ht).1).2.2.2.2
    have hdvd_P : (∏ r ∈ Rset, (X - C r)) ∣ (X ^ (q ^ 2 - 1) - 1 : K[X]) := by
      refine Finset.prod_dvd_of_coprime (fun r₁ _ r₂ _ hne =>
        Polynomial.pairwise_coprime_X_sub_C (fun _ _ h => h) hne) fun r hr => ?_
      rw [Finset.mem_image] at hr; obtain ⟨t, ht, rfl⟩ := hr
      have ht_pow := hmu_pow t (Finset.mem_erase.mp ht).2
      have hα_q1 := (galois_root_props hm t ht_pow (Finset.mem_erase.mp ht).1).2.2.2.1
      rw [Polynomial.dvd_iff_isRoot, Polynomial.IsRoot, eval_sub, eval_pow, eval_X, eval_one,
        ← hfac, pow_mul, hα_q1, ht_pow, sub_self]
    have hprod_monic : (∏ r ∈ Rset, (X - C r)).Monic :=
      Polynomial.monic_prod_of_monic _ _ fun r _ => Polynomial.monic_X_sub_C r
    have hprod_deg : (∏ r ∈ Rset, (X - C r)).natDegree = q := by
      rw [Polynomial.natDegree_prod_of_monic _ _ fun r _ => Polynomial.monic_X_sub_C r]
      simp [Polynomial.natDegree_X_sub_C, hR_card]
    obtain ⟨c, hc⟩ := hdvd_f
    have hc_ne0 : c ≠ 0 := fun h0 => by
      rw [h0, mul_zero] at hc; exact (charPoly_monic hq2 : (charPoly K q).Monic).ne_zero hc
    have hc_deg : c.natDegree = 0 := by
      have hdeg := congrArg Polynomial.natDegree hc
      rw [charPoly_natDegree hq2, Polynomial.natDegree_mul hprod_monic.ne_zero hc_ne0, hprod_deg] at hdeg
      omega
    have hc_monic : c.Monic := by
      have hlc := congrArg Polynomial.leadingCoeff hc
      rw [(charPoly_monic hq2).leadingCoeff, Polynomial.leadingCoeff_mul, hprod_monic.leadingCoeff, one_mul] at hlc
      exact hlc.symm
    rw [Polynomial.eq_one_of_monic_natDegree_zero hc_monic hc_deg, mul_one] at hc
    rwa [hc]
  refine ⟨hsep, ?_⟩
  let φ : ZMod p →+* K := ZMod.castHom (dvd_refl p) K
  have hrem0 : ((X ^ (q ^ 2 - 1) - 1 : (ZMod p)[X]) %ₘ charPoly (ZMod p) q).map φ = 0 := by
    rw [Polynomial.map_modByMonic φ (charPoly_monic hq2), charPoly_map, Polynomial.map_sub,
      Polynomial.map_pow, Polynomial.map_X, Polynomial.map_one]
    exact (Polynomial.modByMonic_eq_zero_iff_dvd (charPoly_monic hq2)).mpr hdvd_K
  exact (Polynomial.modByMonic_eq_zero_iff_dvd (charPoly_monic hq2)).mp
    (Polynomial.map_injective φ (RingHom.injective φ) (by simpa using hrem0))

/-- **Lemma 3 (`PROOF.md`):** For every prime `p` and `m ≥ 1` (`q = p^m`), no proper divisor of
`q^2 - 1` works mod `p`: if `charPoly (ZMod p) q ∣ (X ^ d - 1)`, then `(q ^ 2 - 1) ∣ d`. -/
lemma dvd_mod_p_implies_q2_sub_one_dvd {p m d : ℕ} [Fact p.Prime] (hm : 1 ≤ m)
    (hdvd : charPoly (ZMod p) (p ^ m) ∣ (X ^ d - 1 : (ZMod p)[X])) :
    (p ^ m) ^ 2 - 1 ∣ d := by
  set q := p ^ m
  have hp : p.Prime := Fact.out
  have hq2 : 2 ≤ q := le_trans hp.two_le (by simpa using Nat.pow_le_pow_right hp.pos hm)
  have hq2_gt1 : 1 < q ^ 2 := by nlinarith
  set g := Nat.gcd d (q ^ 2 - 1)
  have hg_dvd_q2 : g ∣ q ^ 2 - 1 := Nat.gcd_dvd_right d (q ^ 2 - 1)
  have hg_dvd_d : g ∣ d := Nat.gcd_dvd_left d (q ^ 2 - 1)
  suffices hg_eq : g = q ^ 2 - 1 by rw [← hg_eq]; exact hg_dvd_d
  by_contra hne
  have hq2_sub_pos : 0 < q ^ 2 - 1 := by omega
  have hg_pos : 0 < g := Nat.gcd_pos_of_pos_right d hq2_sub_pos
  have hquot_gt1 : 1 < (q ^ 2 - 1) / g := by
    have hlt : g < q ^ 2 - 1 := lt_of_le_of_ne (Nat.le_of_dvd hq2_sub_pos hg_dvd_q2) hne
    have hmul := Nat.div_mul_cancel hg_dvd_q2
    nlinarith
  obtain ⟨r, hr_prime, hr_dvd_quot⟩ := Nat.exists_prime_and_dvd (by omega : (q ^ 2 - 1) / g ≠ 1)
  have hr_dvd_q2 : r ∣ q ^ 2 - 1 := dvd_trans hr_dvd_quot (Nat.div_dvd_of_dvd hg_dvd_q2)
  set d' := (q ^ 2 - 1) / r
  have hg_dvd_d' : g ∣ d' := by
    obtain ⟨k, hk⟩ := hr_dvd_quot
    refine ⟨k, ?_⟩
    have h1 : g * (r * k) = q ^ 2 - 1 := by rw [← hk, mul_comm, Nat.div_mul_cancel hg_dvd_q2]
    have h2 : r * d' = q ^ 2 - 1 := Nat.mul_div_cancel' hr_dvd_q2
    have hr_pos : 0 < r := hr_prime.pos
    nlinarith
  classical
  let K := GaloisField p (2 * m)
  let φ : ZMod p →+* K := ZMod.castHom (dvd_refl p) K
  have hdvd_K : charPoly K q ∣ (X ^ d - 1 : K[X]) := by
    obtain ⟨u, hu⟩ := hdvd
    refine ⟨u.map φ, ?_⟩
    simpa [charPoly_map] using congrArg (Polynomial.map φ) hu
  have hfac : (q + 1) * (q - 1) = q ^ 2 - 1 := by zify [show 1 ≤ q by omega, show 1 ≤ q ^ 2 by omega]; ring
  have hα_d' : ∀ t : K, t ^ (q + 1) = 1 → t ≠ -1 → (1 + t⁻¹) ^ d' = 1 := by
    intro t ht_pow ht_ne_neg1
    obtain ⟨_, hα_ne0, _, hα_q1, hroot⟩ := galois_root_props hm t ht_pow ht_ne_neg1
    change (charPoly K q).IsRoot (1 + t⁻¹) at hroot
    have hd1 : (1 + t⁻¹ : K) ^ d = 1 := by
      obtain ⟨u, hu⟩ := hdvd_K
      have hev := congrArg (Polynomial.eval (1 + t⁻¹)) hu
      simp only [eval_sub, eval_pow, eval_X, eval_one, eval_mul, hroot.eq_zero, zero_mul] at hev
      exact sub_eq_zero.mp hev
    have hq21 : (1 + t⁻¹ : K) ^ (q ^ 2 - 1) = 1 := by
      rw [← hfac, mul_comm (q + 1) (q - 1), pow_mul, hα_q1, ht_pow]
    let u : Kˣ := Units.mk0 (1 + t⁻¹) hα_ne0
    have hord_dvd_g : orderOf u ∣ g := Nat.dvd_gcd
      (orderOf_dvd_of_pow_eq_one (Units.ext (by simpa [u] using hd1)))
      (orderOf_dvd_of_pow_eq_one (Units.ext (by simpa [u] using hq21)))
    have hpow_u : u ^ d' = 1 := orderOf_dvd_iff_pow_eq_one.mp (dvd_trans hord_dvd_g hg_dvd_d')
    simpa [u] using congrArg Units.val hpow_u
  obtain ⟨ζu, hord_ζ⟩ := exists_primitive_mu (p := p) hm
  by_cases hr_plus : r ∣ q + 1
  · have hζ_pow : (ζu : K) ^ (q + 1) = 1 := by
      rw [← Units.val_pow_eq_pow_val, ← hord_ζ, pow_orderOf_eq_one, Units.val_one]
    have hζ_ne_neg1 : (ζu : K) ≠ -1 := fun hneg => by
      have hdvd2 : orderOf ζu ∣ 2 := orderOf_dvd_of_pow_eq_one (Units.ext (by simp [hneg]))
      rw [hord_ζ] at hdvd2; have := Nat.le_of_dvd (by omega) hdvd2; omega
    have h1 := hα_d' (ζu : K) hζ_pow hζ_ne_neg1
    have hα_q1 := (galois_root_props hm (ζu : K) hζ_pow hζ_ne_neg1).2.2.2.1
    have hd'_eq : d' = (q - 1) * ((q + 1) / r) := by
      obtain ⟨k, hk⟩ := hr_plus
      have hr0 : 0 < r := hr_prime.pos
      have hmul : r * ((q - 1) * k) = q ^ 2 - 1 := by
        calc r * ((q - 1) * k) = (r * k) * (q - 1) := by ring
          _ = (q + 1) * (q - 1) := by rw [hk]
          _ = q ^ 2 - 1 := hfac
      rw [hk, Nat.mul_div_cancel_left _ hr0]
      exact Nat.div_eq_of_eq_mul_right hr0 hmul.symm
    rw [hd'_eq, pow_mul, hα_q1] at h1
    have hdvd_ord : orderOf ζu ∣ (q + 1) / r := orderOf_dvd_of_pow_eq_one (Units.ext (by simpa using h1))
    rw [hord_ζ] at hdvd_ord
    have hle := Nat.le_of_dvd (Nat.div_pos (Nat.le_of_dvd (by omega) hr_plus) hr_prime.pos) hdvd_ord
    have hlt : (q + 1) / r < q + 1 := Nat.div_lt_self (by omega) hr_prime.one_lt
    omega
  · have hr_minus : r ∣ q - 1 :=
      (hr_prime.dvd_mul.mp (hfac ▸ hr_dvd_q2)).resolve_left hr_plus
    have hr3 : 3 ≤ r := by
      have hr2 := hr_prime.two_le
      by_contra hlt; have hr_eq2 : r = 2 := by omega
      subst hr_eq2; apply hr_plus; obtain ⟨k, hk⟩ := hr_minus; exact ⟨k + 1, by omega⟩
    let mu : Finset K := (Finset.range (q + 1)).image fun k => ((ζu ^ k : Kˣ) : K)
    have hmu_card : mu.card = q + 1 := by
      have hinj : Set.InjOn (fun k => ((ζu ^ k : Kˣ) : K)) (Finset.range (q + 1)) := by
        intro a ha b hb heq
        exact pow_inj_of_lt_orderOf ζu
          (by rw [hord_ζ]; exact Finset.mem_range.mp ha)
          (by rw [hord_ζ]; exact Finset.mem_range.mp hb) (Units.ext heq)
      rw [Finset.card_image_of_injOn hinj, Finset.card_range]
    have hmu_pow : ∀ t ∈ mu, t ^ (q + 1) = 1 := by
      intro t ht; rw [Finset.mem_image] at ht; obtain ⟨k, _, rfl⟩ := ht
      rw [← Units.val_pow_eq_pow_val, ← pow_mul, mul_comm k (q + 1), pow_mul, ← hord_ζ, pow_orderOf_eq_one, one_pow, Units.val_one]
    let M := mu.erase (-1)
    have hM_card : q ≤ M.card := by
      dsimp only [M]
      by_cases hmem : (-1 : K) ∈ mu
      · rw [Finset.card_erase_of_mem hmem, hmu_card]; omega
      · rw [Finset.erase_eq_of_notMem hmem, hmu_card]; omega
    let sMap : K → K := fun t => t + t⁻¹ + 2
    let S := M.image sMap
    have hS_sub : S.val ≤ (X ^ ((q - 1) / r) - 1 : K[X]).roots :=
      (Multiset.le_iff_subset S.nodup).mpr fun s hs => by
        rw [Finset.mem_val, Finset.mem_image] at hs
        obtain ⟨t, htM, rfl⟩ := hs
        have ht_ne_neg1 : t ≠ -1 := (Finset.mem_erase.mp htM).1
        have ht_pow : t ^ (q + 1) = 1 := hmu_pow t (Finset.mem_erase.mp htM).2
        obtain ⟨ht_ne0, _, hα_q, _, _⟩ := galois_root_props hm t ht_pow ht_ne_neg1
        have hs_eq : sMap t = (1 + t⁻¹) ^ (q + 1) := by
          rw [pow_succ, hα_q]; dsimp only [sMap]; field_simp [ht_ne0]; ring
        have hd'_eq : d' = (q + 1) * ((q - 1) / r) := by
          obtain ⟨k, hk⟩ := hr_minus
          have hr0 : 0 < r := hr_prime.pos
          have hmul : r * ((q + 1) * k) = q ^ 2 - 1 := by
            calc r * ((q + 1) * k) = (q + 1) * (r * k) := by ring
              _ = (q + 1) * (q - 1) := by rw [hk]
              _ = q ^ 2 - 1 := hfac
          rw [hk, Nat.mul_div_cancel_left _ hr0]
          exact Nat.div_eq_of_eq_mul_right hr0 hmul.symm
        have hs_pow : (sMap t) ^ ((q - 1) / r) = 1 := by
          rw [hs_eq, ← pow_mul, ← hd'_eq]; exact hα_d' t ht_pow ht_ne_neg1
        have hne0 : (X ^ ((q - 1) / r) - 1 : K[X]) ≠ 0 := fun h0 => by
          have hpos : 1 ≤ (q - 1) / r := Nat.div_pos (Nat.le_of_dvd (by omega) hr_minus) hr_prime.pos
          have hne_z : (q - 1) / r ≠ 0 := by omega
          have := congrArg (fun P => P.coeff ((q - 1) / r)) h0
          simp only [Polynomial.coeff_sub, Polynomial.coeff_X_pow, Polynomial.coeff_one,
            Polynomial.coeff_zero, ↓reduceIte, if_neg hne_z, sub_zero] at this
          exact one_ne_zero this
        rw [Polynomial.mem_roots hne0, Polynomial.IsRoot, eval_sub, eval_pow, eval_X, eval_one, hs_pow, sub_self]
    have hS_le : S.card ≤ (q - 1) / 3 := by
      have h1 : S.card ≤ (q - 1) / r := calc
        S.card = S.val.card := rfl
        _ ≤ (X ^ ((q - 1) / r) - 1 : K[X]).roots.card := Multiset.card_le_card hS_sub
        _ ≤ (X ^ ((q - 1) / r) - 1 : K[X]).natDegree := Polynomial.card_roots' _
        _ ≤ (q - 1) / r := (natDegree_sub_le _ _).trans (max_le (natDegree_X_pow_le _) (by simp))
      exact h1.trans (Nat.div_le_div_left hr3 (by omega))
    have hM_le : M.card ≤ 2 * S.card := by
      have hfib : ∀ s ∈ S, (M.filter fun t => sMap t = s).card ≤ 2 := by
        intro s hs; rw [Finset.mem_image] at hs; obtain ⟨t₁, ht₁M, rfl⟩ := hs
        have ht₁0 : t₁ ≠ 0 := (galois_root_props hm t₁ (hmu_pow t₁ (Finset.mem_erase.mp ht₁M).2)
          (Finset.mem_erase.mp ht₁M).1).1
        have hsub : (M.filter fun t => sMap t = sMap t₁) ⊆ {t₁, t₁⁻¹} := by
          intro t₂ ht₂; obtain ⟨ht₂M, heq⟩ := Finset.mem_filter.mp ht₂
          have ht₂0 : t₂ ≠ 0 := (galois_root_props hm t₂ (hmu_pow t₂ (Finset.mem_erase.mp ht₂M).2)
            (Finset.mem_erase.mp ht₂M).1).1
          have hmul : (t₂ - t₁) * (t₂ * t₁ - 1) = 0 := by
            have hsum : t₂ + t₂⁻¹ = t₁ + t₁⁻¹ := add_right_cancel heq
            have hclear : (t₂ + t₂⁻¹) * (t₂ * t₁) = (t₁ + t₁⁻¹) * (t₂ * t₁) := congrArg (· * (t₂ * t₁)) hsum
            have h1 : (t₂ + t₂⁻¹) * (t₂ * t₁) = t₂ ^ 2 * t₁ + t₁ := by field_simp [ht₂0]
            have h2 : (t₁ + t₁⁻¹) * (t₂ * t₁) = t₁ ^ 2 * t₂ + t₂ := by field_simp [ht₁0]
            rw [h1, h2] at hclear; linear_combination hclear
          rcases mul_eq_zero.mp hmul with h | h
          · simp [sub_eq_zero.mp h]
          · simp [eq_inv_of_mul_eq_one_left (sub_eq_zero.mp h)]
        exact (Finset.card_le_card hsub).trans Finset.card_le_two
      calc M.card = ∑ s ∈ S, (M.filter fun t => sMap t = s).card :=
            Finset.card_eq_sum_card_fiberwise fun t ht => Finset.mem_image_of_mem sMap ht
        _ ≤ ∑ _s ∈ S, 2 := Finset.sum_le_sum hfib
        _ = 2 * S.card := by simp [mul_comm]
    omega

/-! ### 4. Lemma 4: Closed-Form Lift to `ℤ[X]` Mod `(p^k, f_q)` and Exact `p`-Part for `m ≥ 2` -/

/-- Congruence modulo `(n, f_q)` in `ℤ[X]`: `∃ A B : ℤ[X], P - Q = (n : ℤ[X]) * A + charPoly ℤ q * B`. -/
private def CongMod (n q : ℕ) (P Q : ℤ[X]) : Prop :=
  ∃ A B : ℤ[X], P - Q = (n : ℤ[X]) * A + charPoly ℤ q * B

private lemma congMod_iff_dvd_zmod {n q : ℕ} (P Q : ℤ[X]) :
    CongMod n q P Q ↔
    charPoly (ZMod n) q ∣ (P.map (Int.castRingHom (ZMod n)) - Q.map (Int.castRingHom (ZMod n))) := by
  let φ := Int.castRingHom (ZMod n)
  constructor
  · rintro ⟨A, B, hAB⟩
    refine ⟨B.map φ, ?_⟩
    have hmap := congrArg (Polynomial.map φ) hAB
    have hn0 : ((n : ℤ[X]).map φ) = 0 := by
      rw [Polynomial.map_natCast, ← C_eq_natCast, ZMod.natCast_self, C_0]
    simp only [Polynomial.map_sub, Polynomial.map_add, Polynomial.map_mul, hn0,
      charPoly_map, zero_mul, zero_add] at hmap
    exact hmap
  · rintro ⟨B', hB'⟩
    obtain ⟨B, rfl⟩ := Polynomial.map_surjective φ ZMod.intCast_surjective B'
    have hdiff0 : (P - Q - charPoly ℤ q * B).map φ = 0 := by
      simp only [Polynomial.map_sub, Polynomial.map_mul, charPoly_map]
      dsimp only [φ] at hB' ⊢; rw [hB', sub_self]
    let D := P - Q - charPoly ℤ q * B
    have hdvd_coeff : ∀ k, (n : ℤ) ∣ D.coeff k := fun k => by
      have hk := congrArg (fun R => R.coeff k) hdiff0
      simp only [Polynomial.coeff_map, Polynomial.coeff_zero] at hk
      exact (ZMod.intCast_zmod_eq_zero_iff_dvd (D.coeff k) n).mp hk
    let A : ℤ[X] := ∑ k ∈ D.support, Polynomial.monomial k (D.coeff k / n)
    have hDA : D = (n : ℤ[X]) * A := by
      ext k
      rw [show ((n : ℤ[X]) * A).coeff k = (n : ℤ) * A.coeff k by
            rw [← C_eq_natCast, Polynomial.coeff_C_mul],
          coeff_finset_sum]
      simp only [Polynomial.coeff_monomial, Finsupp.single_apply]
      rw [Finset.sum_ite_eq']
      split_ifs with hk
      · exact (Int.mul_ediv_cancel' (hdvd_coeff k)).symm
      · simp [Polynomial.notMem_support_iff.mp hk]
    exact ⟨A, B, by linear_combination hDA⟩

/-- Cancellation of `p^(m-1)` against monic `charPoly ℤ q`. -/
private lemma congMod_cancel_prime_pow {p m q : ℕ} (hp : p.Prime) (hm : 1 ≤ m) (hq : 2 ≤ q) (G : ℤ[X])
    (h : CongMod (p ^ m) q ((p ^ (m - 1) : ℕ) * G) 0) :
    CongMod p q G 0 := by
  obtain ⟨A, B, hAB⟩ := h
  rw [sub_zero] at hAB
  have hp_pow : ((p ^ m : ℕ) : ℤ[X]) = ((p ^ (m - 1) : ℕ) : ℤ[X]) * (p : ℤ[X]) := by
    norm_cast; rw [← pow_succ, Nat.sub_add_cancel hm]
  have hB_dvd : ∀ k, ((p ^ (m - 1) : ℕ) : ℤ) ∣ B.coeff k := by
    have h1 : charPoly ℤ q * B = ((p ^ (m - 1) : ℕ) : ℤ[X]) * (G - (p : ℤ[X]) * A) := by
      rw [hp_pow] at hAB; linear_combination -hAB
    have hmod0 : charPoly (ZMod (p ^ (m - 1))) q * (B.map (Int.castRingHom (ZMod (p ^ (m - 1))))) = 0 := by
      have hmap := congrArg (Polynomial.map (Int.castRingHom (ZMod (p ^ (m - 1))))) h1
      have hz : (((p ^ (m - 1) : ℕ) : ℤ[X]).map (Int.castRingHom (ZMod (p ^ (m - 1))))) = 0 := by
        rw [Polynomial.map_natCast, ← C_eq_natCast, ZMod.natCast_self, C_0]
      simp only [Polynomial.map_mul, charPoly_map, hz, zero_mul] at hmap
      exact hmap
    have hB0 : B.map (Int.castRingHom (ZMod (p ^ (m - 1)))) = 0 :=
      (Polynomial.Monic.mul_right_eq_zero_iff (charPoly_monic hq)).mp hmod0
    intro k
    have hk := congrArg (fun R => R.coeff k) hB0
    simp only [Polynomial.coeff_map, Polynomial.coeff_zero] at hk
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd (B.coeff k) (p ^ (m - 1))).mp hk
  let B' : ℤ[X] := ∑ k ∈ B.support, Polynomial.monomial k (B.coeff k / (p ^ (m - 1) : ℕ))
  have hB_eq : B = ((p ^ (m - 1) : ℕ) : ℤ[X]) * B' := by
    ext k
    rw [show (((p ^ (m - 1) : ℕ) : ℤ[X]) * B').coeff k = ((p ^ (m - 1) : ℕ) : ℤ) * B'.coeff k by
          rw [← C_eq_natCast, Polynomial.coeff_C_mul],
        coeff_finset_sum]
    simp only [Polynomial.coeff_monomial, Finsupp.single_apply]
    rw [Finset.sum_ite_eq']
    split_ifs with hk
    · exact (Int.mul_ediv_cancel' (hB_dvd k)).symm
    · simp [Polynomial.notMem_support_iff.mp hk]
  have hfac : ((p ^ (m - 1) : ℕ) : ℤ[X]) * G =
      ((p ^ (m - 1) : ℕ) : ℤ[X]) * ((p : ℤ[X]) * A + charPoly ℤ q * B') := by
    rw [hAB, hp_pow, hB_eq]; ring
  have hnz : ((p ^ (m - 1) : ℕ) : ℤ[X]) ≠ 0 := Nat.cast_ne_zero.mpr (pow_ne_zero _ hp.ne_zero)
  exact ⟨A, B', by rw [sub_zero]; exact mul_left_cancel₀ hnz hfac⟩

/-- Lifting lemma (generalized LTE in `ℤ[X]`). -/
private lemma one_add_prime_pow_lift {p k : ℕ} (hp : p.Prime) (hk : 1 ≤ k) (h : ℤ[X]) :
    (∃ U : ℤ[X], (1 + ((p ^ k : ℕ) : ℤ[X]) * h) ^ p - 1 = ((p ^ (k + 1) : ℕ) : ℤ[X]) * U) ∧
    ((3 ≤ p ∨ 2 ≤ k) →
      ∃ U : ℤ[X], (1 + ((p ^ k : ℕ) : ℤ[X]) * h) ^ p - (1 + ((p ^ (k + 1) : ℕ) : ℤ[X]) * h) =
        ((p ^ (k + 2) : ℕ) : ℤ[X]) * U) := by
  have hexp : (1 + ((p ^ k : ℕ) : ℤ[X]) * h) ^ p =
      ∑ j ∈ Finset.range (p + 1), (((Nat.choose p j * (p ^ k) ^ j : ℕ) : ℤ[X]) * h ^ j) := by
    rw [add_comm, add_pow]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [one_pow, mul_one, mul_pow]; push_cast; ring
  have hsum_dvd : ∀ (S : Finset ℕ) (d : ℕ) (F : ℕ → ℤ[X]),
      (∀ j ∈ S, ∃ u : ℤ[X], F j = (d : ℤ[X]) * u) →
      ∃ U : ℤ[X], ∑ j ∈ S, F j = (d : ℤ[X]) * U := by
    intro S d F hF
    induction S using Finset.induction_on with
    | empty => exact ⟨0, by simp⟩
    | insert a s ha ih =>
      obtain ⟨ua, hua⟩ := hF a (Finset.mem_insert_self a s)
      obtain ⟨us, hus⟩ := ih (fun j hj => hF j (Finset.mem_insert_of_mem hj))
      exact ⟨ua + us, by rw [Finset.sum_insert ha, hua, hus, mul_add]⟩
  constructor
  · rw [hexp, Finset.sum_range_succ']
    simp only [Nat.choose_zero_right, pow_zero, mul_one, Nat.cast_one, add_sub_cancel_right]
    refine hsum_dvd (Finset.range p) (p ^ (k + 1)) _ fun j hj => ?_
    have hjp : j < p := Finset.mem_range.mp hj
    have hdvd : p ^ (k + 1) ∣ Nat.choose p (j + 1) * (p ^ k) ^ (j + 1) := by
      rw [← pow_mul]
      by_cases hlast : j + 1 = p
      · rw [hlast, Nat.choose_self, one_mul]
        exact Nat.pow_dvd_pow p (by have := hp.two_le; nlinarith)
      · have hd1 : p ∣ Nat.choose p (j + 1) := Nat.Prime.dvd_choose_self hp (by omega) (by omega)
        have hd2 : p ^ k ∣ p ^ (k * (j + 1)) := Nat.pow_dvd_pow p (by nlinarith)
        simpa [pow_succ'] using mul_dvd_mul hd1 hd2
    obtain ⟨c, hc⟩ := hdvd
    exact ⟨(c : ℤ[X]) * h ^ (j + 1), by rw [hc]; push_cast; ring⟩
  · intro hcond
    have hsplit : ∑ j ∈ Finset.range (p + 1), (((Nat.choose p j * (p ^ k) ^ j : ℕ) : ℤ[X]) * h ^ j) -
        (1 + ((p ^ (k + 1) : ℕ) : ℤ[X]) * h) =
        ∑ j ∈ Finset.Icc 2 p, (((Nat.choose p j * (p ^ k) ^ j : ℕ) : ℤ[X]) * h ^ j) := by
      have hsub : Finset.range (p + 1) = {0, 1} ∪ Finset.Icc 2 p := by
        ext j; simp only [Finset.mem_range, Finset.mem_union, Finset.mem_insert,
          Finset.mem_singleton, Finset.mem_Icc]; have := hp.two_le; omega
      have hdisj : Disjoint ({0, 1} : Finset ℕ) (Finset.Icc 2 p) := by
        rw [Finset.disjoint_left]; intro j hj1 hj2
        simp only [Finset.mem_insert, Finset.mem_singleton] at hj1
        simp only [Finset.mem_Icc] at hj2; omega
      rw [hsub, Finset.sum_union hdisj, Finset.sum_pair (by omega : (0 : ℕ) ≠ 1)]
      simp only [Nat.choose_zero_right, pow_zero, mul_one, Nat.cast_one, Nat.choose_one_right,
        pow_one, pow_succ']
      push_cast; ring
    rw [hexp, hsplit]
    refine hsum_dvd (Finset.Icc 2 p) (p ^ (k + 2)) _ fun j hj => ?_
    obtain ⟨hj2, hjp⟩ := Finset.mem_Icc.mp hj
    have hdvd : p ^ (k + 2) ∣ Nat.choose p j * (p ^ k) ^ j := by
      rw [← pow_mul]
      by_cases hlast : j = p
      · rw [hlast, Nat.choose_self, one_mul]
        refine Nat.pow_dvd_pow p ?_
        rcases hcond with hp3 | hk2 <;> nlinarith [hp.two_le]
      · have hd1 : p ∣ Nat.choose p j := Nat.Prime.dvd_choose_self hp (by omega) (by omega)
        have hd2 : p ^ (k + 1) ∣ p ^ (k * j) := Nat.pow_dvd_pow p (by nlinarith)
        simpa [pow_succ', Nat.add_assoc] using mul_dvd_mul hd1 hd2
    obtain ⟨c, hc⟩ := hdvd
    exact ⟨(c : ℤ[X]) * h ^ j, by rw [hc]; push_cast; ring⟩

/-- Polynomial `g_p(T) = ∑_{k=1}^{p-1} (choose(p, k) / p) T^{k * s} ∈ ℤ[T]`. -/
private noncomputable def gPolyZ (p s : ℕ) : ℤ[X] :=
  ∑ k ∈ Finset.Icc 1 (p - 1), ((Nat.choose p k / p : ℕ) : ℤ[X]) * X ^ (k * s)

/-- Lemma 4(2a): Closed-form congruence `X^(q^2 - 1) ≡ 1 + p * g(t) (mod p^2, f_q)` in `ℤ[X]`. -/
private lemma wilmott_mod_p2_lift {p m : ℕ} (hp : p.Prime) (hm : 2 ≤ m) :
    let q := p ^ m
    let s := p ^ (m - 1)
    CongMod (p ^ 2) q (X ^ (q ^ 2 - 1)) (1 + (p : ℤ[X]) * (gPolyZ p s).comp (X ^ (q - 1))) := by
  intro q s
  have hq2 : 2 ≤ q := le_trans hp.two_le (by simpa using Nat.pow_le_pow_right hp.pos (by omega : 1 ≤ m))
  have hqs : q = p * s := by dsimp [q, s]; rw [← pow_succ', Nat.sub_add_cancel (by omega)]
  let t : ℤ[X] := X ^ (q - 1)
  let gt : ℤ[X] := (gPolyZ p s).comp t
  have hgt_eq : ((p : ℤ[X]) * gt) = ∑ k ∈ Finset.Icc 1 (p - 1), ((Nat.choose p k : ℕ) : ℤ[X]) * t ^ (k * s) := by
    simp only [gt, gPolyZ, Polynomial.sum_comp, Polynomial.mul_comp, Polynomial.natCast_comp,
      Polynomial.pow_comp, Polynomial.X_comp, Finset.mul_sum]
    refine Finset.sum_congr rfl fun k hk => ?_
    obtain ⟨hk1, hkp⟩ := Finset.mem_Icc.mp hk
    have hmul : p * (Nat.choose p k / p) = Nat.choose p k :=
      Nat.mul_div_cancel' (Nat.Prime.dvd_choose_self hp (by omega) (by omega))
    rw [← mul_assoc]; norm_cast; rw [hmul]
  -- Helper: `(a + 1)^p = a^p + 1 + p * w` in `ℤ[X]`!
  have hadd_one_p : ∀ a : ℤ[X], ∃ w : ℤ[X], (a + 1) ^ p = (a ^ p + 1) + (p : ℤ[X]) * w := by
    intro a; rw [add_pow]
    have hsub : Finset.range (p + 1) = {0, p} ∪ Finset.Icc 1 (p - 1) := by
      ext j; simp only [Finset.mem_range, Finset.mem_union, Finset.mem_insert,
        Finset.mem_singleton, Finset.mem_Icc]; have := hp.two_le; omega
    have hdisj : Disjoint ({0, p} : Finset ℕ) (Finset.Icc 1 (p - 1)) := by
      rw [Finset.disjoint_left]; intro j h1 h2
      simp only [Finset.mem_insert, Finset.mem_singleton] at h1
      simp only [Finset.mem_Icc] at h2; omega
    rw [hsub, Finset.sum_union hdisj, Finset.sum_pair (by have := hp.two_le; omega : (0 : ℕ) ≠ p)]
    simp only [pow_zero, one_pow, mul_one, Nat.choose_zero_right, Nat.choose_self, Nat.cast_one]
    refine ⟨∑ j ∈ Finset.Icc 1 (p - 1), ((Nat.choose p j / p : ℕ) : ℤ[X]) * a ^ j, ?_⟩
    rw [add_comm 1 (a ^ p), Finset.mul_sum]; congr 1
    refine Finset.sum_congr rfl fun j hj => ?_
    obtain ⟨hj1, hjp⟩ := Finset.mem_Icc.mp hj
    have hmul : p * (Nat.choose p j / p) = Nat.choose p j :=
      Nat.mul_div_cancel' (Nat.Prime.dvd_choose_self hp (by omega) (by omega))
    rw [← mul_assoc]; norm_cast; rw [hmul]; ring
  -- Induction on `r`: `(t + 1)^(p^r) = (t^(p^r) + 1) + p * u`!
  have hind : ∀ r : ℕ, ∃ u : ℤ[X], (t + 1) ^ (p ^ r) = (t ^ (p ^ r) + 1) + (p : ℤ[X]) * u := by
    intro r; induction r with
    | zero => exact ⟨0, by simp⟩
    | succ r ih =>
      obtain ⟨u, hu⟩ := ih
      rw [pow_succ, pow_mul, hu]
      obtain ⟨w1, hw1⟩ : ∃ w1, ((t ^ (p ^ r) + 1) + (p : ℤ[X]) * u) ^ p - (t ^ (p ^ r) + 1) ^ p = (p : ℤ[X]) * w1 := by
        have h1 := sub_dvd_pow_sub_pow ((t ^ (p ^ r) + 1) + (p : ℤ[X]) * u) (t ^ (p ^ r) + 1) p
        simp only [add_sub_cancel_left] at h1
        obtain ⟨c, hc⟩ := h1; exact ⟨u * c, by rw [hc]; ring⟩
      obtain ⟨w2, hw2⟩ := hadd_one_p (t ^ (p ^ r))
      exact ⟨w1 + w2, by rw [← pow_mul, ← pow_succ]; linear_combination hw1 + hw2⟩
  obtain ⟨u, hu⟩ := hind (m - 1)
  -- Raise `(t + 1)^s = (t^s + 1) + p * u` to the `p`-th power mod `p^2`!
  have hkill : ∃ A₁ : ℤ[X], ((t ^ s + 1) + (p : ℤ[X]) * u) ^ p - (t ^ s + 1) ^ p =
      ((p ^ 2 : ℕ) : ℤ[X]) * A₁ := by
    rw [add_comm (t ^ s + 1), add_pow, Finset.sum_range_succ']
    simp only [pow_zero, one_mul, Nat.choose_zero_right, Nat.cast_one, mul_one, Nat.sub_zero, add_sub_cancel_right]
    have hfold : ∀ (S : Finset ℕ) (F : ℕ → ℤ[X]), (∀ j ∈ S, ∃ w, F j = ((p ^ 2 : ℕ) : ℤ[X]) * w) →
        ∃ W, ∑ j ∈ S, F j = ((p ^ 2 : ℕ) : ℤ[X]) * W := by
      intro S F hF; induction S using Finset.induction_on with
      | empty => exact ⟨0, by simp⟩
      | insert a s ha ih =>
        obtain ⟨wa, hwa⟩ := hF a (Finset.mem_insert_self _ _)
        obtain ⟨ws, hws⟩ := ih (fun j hj => hF j (Finset.mem_insert_of_mem hj))
        exact ⟨wa + ws, by rw [Finset.sum_insert ha, hwa, hws, mul_add]⟩
    refine hfold _ _ fun j _ => ?_
    have hdvd : p ^ 2 ∣ Nat.choose p (j + 1) * p ^ (j + 1) := by
      by_cases hj0 : j = 0
      · subst hj0; simp [Nat.choose_one_right, sq]
      · exact dvd_mul_of_dvd_right (Nat.pow_dvd_pow p (by omega)) _
    obtain ⟨c, hc⟩ := hdvd
    refine ⟨(c : ℤ[X]) * u ^ (j + 1) * (t ^ s + 1) ^ (p - (j + 1)), ?_⟩
    rw [mul_pow]
    have hcast : ((p ^ 2 : ℕ) : ℤ[X]) * (c : ℤ[X]) = (Nat.choose p (j + 1) : ℤ[X]) * (p : ℤ[X]) ^ (j + 1) := by
      norm_cast; exact hc.symm
    linear_combination -hcast * (u ^ (j + 1) * (t ^ s + 1) ^ (p - (j + 1)))
  obtain ⟨A₁, hA₁⟩ := hkill
  have h2 : (t ^ s + 1) ^ p = t ^ q + 1 + (p : ℤ[X]) * gt := by
    rw [add_pow]
    have hsub : Finset.range (p + 1) = {0, p} ∪ Finset.Icc 1 (p - 1) := by
      ext j; simp only [Finset.mem_range, Finset.mem_union, Finset.mem_insert,
        Finset.mem_singleton, Finset.mem_Icc]; have := hp.two_le; omega
    have hdisj : Disjoint ({0, p} : Finset ℕ) (Finset.Icc 1 (p - 1)) := by
      rw [Finset.disjoint_left]; intro j h1 h2
      simp only [Finset.mem_insert, Finset.mem_singleton] at h1
      simp only [Finset.mem_Icc] at h2; omega
    rw [hsub, Finset.sum_union hdisj, Finset.sum_pair (by have := hp.two_le; omega : (0 : ℕ) ≠ p)]
    simp only [pow_zero, one_pow, mul_one, Nat.choose_zero_right, Nat.choose_self, Nat.cast_one]
    rw [← pow_mul, mul_comm s p, ← hqs, hgt_eq, add_comm 1 (t ^ q)]
    congr 1; refine Finset.sum_congr rfl fun k _ => by rw [← pow_mul, mul_comm s k]; ring
  have htp_q : (t + 1) ^ q - (t ^ q + 1 + (p : ℤ[X]) * gt) = ((p ^ 2 : ℕ) : ℤ[X]) * A₁ := by
    have hpow : (t + 1) ^ q = ((t + 1) ^ s) ^ p := by rw [← pow_mul, mul_comm s p, ← hqs]
    rw [hpow, hu, ← h2]; exact hA₁
  have htx : t * X - (t + 1) = charPoly ℤ q := by
    dsimp only [t, charPoly]; rw [← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ q)]; ring
  obtain ⟨B₁, hB₁⟩ : charPoly ℤ q ∣ ((t * X) ^ q - (t + 1) ^ q) := by
    rw [← htx]; exact sub_dvd_pow_sub_pow (t * X) (t + 1) q
  obtain ⟨B₂, hB₂⟩ : charPoly ℤ q ∣ (t ^ q * X ^ q - t ^ q * (t + 1)) :=
    ⟨t ^ q, by
      have : t ^ q * X ^ q - t ^ q * (t + 1) = t ^ q * (X ^ q - t - 1) := by ring
      rw [this, mul_comm]; rfl⟩
  have hq_exp : q ^ 2 - 1 = (q - 1) * (q + 1) := by
    have hq1 : 1 ≤ q := by omega
    have hq2' : 1 ≤ q ^ 2 := by nlinarith
    zify [hq1, hq2']; ring
  have hX_eq_t : (X : ℤ[X]) ^ (q ^ 2 - 1) = t ^ (q + 1) := by
    dsimp only [t]; rw [hq_exp, pow_mul]
  refine ⟨A₁, B₁ - B₂, ?_⟩
  rw [hX_eq_t]
  have hpow_tx : (t * X) ^ q = t ^ q * X ^ q := mul_pow t X q
  have ht_succ : t ^ q * (t + 1) = t ^ (q + 1) + t ^ q := by rw [pow_succ]; ring
  linear_combination htp_q + hB₁ - hB₂ - hpow_tx - ht_succ

/-- Lemma 4(2b): `g(t) ≢ 0 (mod p, f_q)` in `ℤ[X]`. -/
private lemma wilmott_gt_ne0_mod_p {p m : ℕ} [Fact p.Prime] (hm : 2 ≤ m) :
    let q := p ^ m
    let s := p ^ (m - 1)
    ¬ CongMod p q ((gPolyZ p s).comp (X ^ (q - 1))) 0 := by
  intro q s h0
  have hp : p.Prime := Fact.out
  have hq2 : 2 ≤ q := le_trans hp.two_le (by simpa using Nat.pow_le_pow_right hp.pos (by omega : 1 ≤ m))
  have hqs : q = p * s := by dsimp [q, s]; rw [← pow_succ', Nat.sub_add_cancel (by omega)]
  have hs_pos : 1 ≤ s := Nat.one_le_pow _ _ hp.pos
  rw [congMod_iff_dvd_zmod, Polynomial.map_zero, sub_zero] at h0
  classical
  let K := GaloisField p (2 * m)
  let φ : ZMod p →+* K := ZMod.castHom (dvd_refl p) K
  let GK : K[X] := (gPolyZ p s).map (Int.castRingHom K)
  have hGK_coeff_s : GK.coeff s = 1 := by
    simp only [GK, gPolyZ, Polynomial.map_sum, Polynomial.map_mul, Polynomial.map_natCast,
      Polynomial.map_pow, Polynomial.map_X, coeff_finset_sum]
    rw [Finset.sum_eq_single 1]
    · simp only [one_mul, Nat.choose_one_right, Nat.div_self hp.pos, Nat.cast_one, one_mul,
        Polynomial.coeff_X_pow, ↓reduceIte]
    · intro k _ hne
      have : k * s ≠ s := fun heq => hne (by nlinarith)
      rw [← C_eq_natCast, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow, if_neg this.symm, mul_zero]
    · intro hnot; exact absurd (Finset.mem_Icc.mpr ⟨le_rfl, by have := hp.two_le; omega⟩) hnot
  have hGK_ne0 : GK ≠ 0 := fun h => by
    have := congrArg (fun R => R.coeff s) h; rw [hGK_coeff_s, Polynomial.coeff_zero] at this
    exact one_ne_zero this
  have hGK_deg : GK.natDegree < q := by
    refine (Polynomial.natDegree_lt_iff_degree_lt hGK_ne0).mpr ?_
    rw [Polynomial.degree_lt_iff_coeff_zero]
    intro n hnq
    simp only [GK, gPolyZ, Polynomial.map_sum, Polynomial.map_mul, Polynomial.map_natCast,
      Polynomial.map_pow, Polynomial.map_X, coeff_finset_sum]
    refine Finset.sum_eq_zero fun k hk => ?_
    obtain ⟨_, hkp⟩ := Finset.mem_Icc.mp hk
    have hlt : k * s < q := by
      rw [hqs]
      exact Nat.mul_lt_mul_of_pos_right (by have := hp.two_le; omega) hs_pos
    rw [← C_eq_natCast, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow, if_neg (by omega), mul_zero]
  obtain ⟨ζu, hord_ζ⟩ := exists_primitive_mu (p := p) (by omega : 1 ≤ m)
  let mu : Finset K := (Finset.range (q + 1)).image fun k => ((ζu ^ k : Kˣ) : K)
  have hmu_card : mu.card = q + 1 := by
    have hinj : Set.InjOn (fun k => ((ζu ^ k : Kˣ) : K)) (Finset.range (q + 1)) := by
      intro a ha b hb heq
      exact pow_inj_of_lt_orderOf ζu
        (by rw [hord_ζ]; exact Finset.mem_range.mp ha)
        (by rw [hord_ζ]; exact Finset.mem_range.mp hb) (Units.ext heq)
    rw [Finset.card_image_of_injOn hinj, Finset.card_range]
  let M := mu.erase (-1)
  have hM_card : q ≤ M.card := by
    dsimp only [M]
    by_cases hmem : (-1 : K) ∈ mu
    · rw [Finset.card_erase_of_mem hmem, hmu_card]; omega
    · rw [Finset.erase_eq_of_notMem hmem, hmu_card]; omega
  have hM_roots : M.val ≤ GK.roots :=
    (Multiset.le_iff_subset M.nodup).mpr fun u hu => by
      rw [Finset.mem_val] at hu
      have hu_ne_neg1 : u ≠ -1 := (Finset.mem_erase.mp hu).1
      have hu_mu := (Finset.mem_erase.mp hu).2
      rw [Finset.mem_image] at hu_mu; obtain ⟨k, _, rfl⟩ := hu_mu
      have hu_pow : ((ζu ^ k : Kˣ) : K) ^ (q + 1) = 1 := by
        rw [← Units.val_pow_eq_pow_val, ← pow_mul, mul_comm k (q + 1), pow_mul, ← hord_ζ, pow_orderOf_eq_one, one_pow, Units.val_one]
      obtain ⟨_, _, _, hα_q1, hroot_f⟩ := galois_root_props (by omega : 1 ≤ m) ((ζu ^ k : Kˣ) : K) hu_pow hu_ne_neg1
      change (charPoly K q).IsRoot (1 + ((ζu ^ k : Kˣ) : K)⁻¹) at hroot_f
      obtain ⟨Q, hQ⟩ := h0
      have hmapK := congrArg (Polynomial.map φ) hQ
      have hcomp_hom : φ.comp (Int.castRingHom (ZMod p)) = Int.castRingHom K := RingHom.ext_int _ _
      rw [Polynomial.map_map, hcomp_hom, Polynomial.map_mul, charPoly_map] at hmapK
      have hev := congrArg (Polynomial.eval (1 + ((ζu ^ k : Kˣ) : K)⁻¹)) hmapK
      simp only [eval_mul, hroot_f.eq_zero, zero_mul] at hev
      have hev_gt : (((gPolyZ p s).comp (X ^ (q - 1))).map (Int.castRingHom K)).eval
          (1 + ((ζu ^ k : Kˣ) : K)⁻¹) = GK.eval ((ζu ^ k : Kˣ) : K) := by
        dsimp only [GK]
        rw [Polynomial.map_comp, Polynomial.eval_comp, Polynomial.map_pow, Polynomial.map_X,
          eval_pow, eval_X, hα_q1]
      rw [hev_gt] at hev
      exact (Polynomial.mem_roots hGK_ne0).mpr hev
  have hcard_le : M.card ≤ GK.natDegree :=
    (Multiset.card_le_card hM_roots).trans (Polynomial.card_roots' GK)
  omega

/-- Iterative LTE lift from `k₀` to `m - 1` modulo `(p^m, f_q)`. -/
private lemma wilmott_iter_lift {p m q k₀ : ℕ} (hp : p.Prime) (hm : 2 ≤ m) (hk₀ : 1 ≤ k₀)
    (hle : k₀ ≤ m - 1) (hcond : 3 ≤ p ∨ 2 ≤ k₀) (H : ℤ[X])
    (hstart : CongMod (p ^ (k₀ + 1)) q (X ^ (p ^ (k₀ - 1) * (q ^ 2 - 1))) (1 + ((p ^ k₀ : ℕ) : ℤ[X]) * H)) :
    CongMod (p ^ m) q (X ^ (p ^ (m - 2) * (q ^ 2 - 1))) (1 + ((p ^ (m - 1) : ℕ) : ℤ[X]) * H) := by
  suffices hstep : ∀ d : ℕ, k₀ + d ≤ m - 1 →
      CongMod (p ^ (k₀ + d + 1)) q (X ^ (p ^ (k₀ + d - 1) * (q ^ 2 - 1)))
        (1 + ((p ^ (k₀ + d) : ℕ) : ℤ[X]) * H) by
    have hres := hstep (m - 1 - k₀) (by omega)
    have he1 : k₀ + (m - 1 - k₀) + 1 = m := by omega
    have he2 : k₀ + (m - 1 - k₀) - 1 = m - 2 := by omega
    have he3 : k₀ + (m - 1 - k₀) = m - 1 := by omega
    rwa [he1, he2, he3] at hres
  intro d; induction d with
  | zero => intro _; simpa using hstart
  | succ d ih =>
    intro hdle
    obtain ⟨A, B, hAB⟩ := ih (by omega)
    set k := k₀ + d
    have hk1 : 1 ≤ k := by omega
    have hcond' : 3 ≤ p ∨ 2 ≤ k := by rcases hcond with h | h; exact Or.inl h; exact Or.inr (by omega)
    have hpow_eq : (X : ℤ[X]) ^ (p ^ (k + 1 - 1) * (q ^ 2 - 1)) = ((X : ℤ[X]) ^ (p ^ (k - 1) * (q ^ 2 - 1))) ^ p := by
      have hexp : p ^ (k + 1 - 1) * (q ^ 2 - 1) = (p ^ (k - 1) * (q ^ 2 - 1)) * p := by
        have : p ^ (k + 1 - 1) = p ^ (k - 1) * p := by rw [← pow_succ]; congr 1; omega
        rw [this]; ring
      rw [hexp, pow_mul]
    let U := 1 + ((p ^ k : ℕ) : ℤ[X]) * H
    have hX_eq : X ^ (p ^ (k - 1) * (q ^ 2 - 1)) = U + (((p ^ (k + 1) : ℕ) : ℤ[X]) * A + charPoly ℤ q * B) := by
      dsimp only [U]; linear_combination hAB
    obtain ⟨W₁, hW₁⟩ : ∃ W₁ : ℤ[X], (U + ((p ^ (k + 1) : ℕ) : ℤ[X]) * A + charPoly ℤ q * B) ^ p -
        (U + ((p ^ (k + 1) : ℕ) : ℤ[X]) * A) ^ p = charPoly ℤ q * W₁ := by
      have h1 : (U + ((p ^ (k + 1) : ℕ) : ℤ[X]) * A + charPoly ℤ q * B) -
          (U + ((p ^ (k + 1) : ℕ) : ℤ[X]) * A) ∣
          (U + ((p ^ (k + 1) : ℕ) : ℤ[X]) * A + charPoly ℤ q * B) ^ p -
          (U + ((p ^ (k + 1) : ℕ) : ℤ[X]) * A) ^ p :=
        sub_dvd_pow_sub_pow (R := ℤ[X]) _ _ p
      simp only [add_sub_cancel_left] at h1
      obtain ⟨c, hc⟩ := h1; exact ⟨B * c, by rw [hc]; ring⟩
    obtain ⟨W₂, hW₂⟩ : ∃ W₂, (U + ((p ^ (k + 1) : ℕ) : ℤ[X]) * A) ^ p - U ^ p =
        ((p ^ (k + 2) : ℕ) : ℤ[X]) * W₂ := by
      rw [add_comm U, add_pow, Finset.sum_range_succ']
      simp only [pow_zero, one_mul, Nat.choose_zero_right, Nat.cast_one, mul_one, Nat.sub_zero, add_sub_cancel_right]
      have hfold : ∀ (S : Finset ℕ) (F : ℕ → ℤ[X]), (∀ j ∈ S, ∃ w, F j = ((p ^ (k + 2) : ℕ) : ℤ[X]) * w) →
          ∃ W, ∑ j ∈ S, F j = ((p ^ (k + 2) : ℕ) : ℤ[X]) * W := by
        intro S F hF; induction S using Finset.induction_on with
        | empty => exact ⟨0, by simp⟩
        | insert a s ha ih =>
          obtain ⟨wa, hwa⟩ := hF a (Finset.mem_insert_self _ _)
          obtain ⟨ws, hws⟩ := ih (fun j hj => hF j (Finset.mem_insert_of_mem hj))
          exact ⟨wa + ws, by rw [Finset.sum_insert ha, hwa, hws, mul_add]⟩
      refine hfold _ _ fun j hj => ?_
      have hjp : j < p := Finset.mem_range.mp hj
      have hdvd : p ^ (k + 2) ∣ Nat.choose p (j + 1) * (p ^ (k + 1)) ^ (j + 1) := by
        rw [← pow_mul]
        by_cases hlast : j + 1 = p
        · rw [hlast, Nat.choose_self, one_mul]
          exact Nat.pow_dvd_pow p (by have := hp.two_le; nlinarith)
        · have hd1 : p ∣ Nat.choose p (j + 1) := Nat.Prime.dvd_choose_self hp (by omega) (by omega)
          have hd2 : p ^ (k + 1) ∣ p ^ ((k + 1) * (j + 1)) := Nat.pow_dvd_pow p (by nlinarith)
          simpa [pow_succ', Nat.add_assoc] using mul_dvd_mul hd1 hd2
      obtain ⟨c, hc⟩ := hdvd
      refine ⟨(c : ℤ[X]) * A ^ (j + 1) * U ^ (p - (j + 1)), ?_⟩
      rw [mul_pow]
      have hcast : ((p ^ (k + 2) : ℕ) : ℤ[X]) * (c : ℤ[X]) =
          (Nat.choose p (j + 1) : ℤ[X]) * ((p ^ (k + 1) : ℕ) : ℤ[X]) ^ (j + 1) := by
        norm_cast; exact hc.symm
      linear_combination -hcast * (A ^ (j + 1) * U ^ (p - (j + 1)))
    obtain ⟨W₃, hW₃⟩ := (one_add_prime_pow_lift hp hk1 H).2 hcond'
    refine ⟨W₂ + W₃, W₁, ?_⟩
    change X ^ (p ^ (k + 1 - 1) * (q ^ 2 - 1)) - (1 + ((p ^ (k + 1) : ℕ) : ℤ[X]) * H) =
      ((p ^ (k + 2) : ℕ) : ℤ[X]) * (W₂ + W₃) + charPoly ℤ q * W₁
    rw [hpow_eq, hX_eq, ← add_assoc]
    linear_combination hW₁ + hW₂ + hW₃

/-- **Lemma 4 (`PROOF.md`):** For `p` prime, `m ≥ 2`, and `q = p ^ m`:
1. `charPoly (ZMod q) q ∣ (X ^ (p ^ (m - 1) * (q ^ 2 - 1)) - 1)`.
2. `¬ (charPoly (ZMod q) q ∣ (X ^ (p ^ (m - 2) * (q ^ 2 - 1)) - 1))`. -/
lemma exact_prime_part_mod_q {p m : ℕ} [Fact p.Prime] (hm : 2 ≤ m) :
    let q := p ^ m
    charPoly (ZMod q) q ∣ (X ^ (p ^ (m - 1) * (q ^ 2 - 1)) - 1 : (ZMod q)[X]) ∧
    ¬ (charPoly (ZMod q) q ∣ (X ^ (p ^ (m - 2) * (q ^ 2 - 1)) - 1 : (ZMod q)[X])) := by
  intro q
  have hp : p.Prime := Fact.out
  have hq2 : 2 ≤ q := le_trans hp.two_le (by simpa using Nat.pow_le_pow_right hp.pos (by omega : 1 ≤ m))
  set s := p ^ (m - 1)
  have hqs : q = p * s := by dsimp [q, s]; rw [← pow_succ', Nat.sub_add_cancel (by omega)]
  have hs_pos : 1 ≤ s := Nat.one_le_pow _ _ hp.pos
  -- Part (1): lift `X^(q^2 - 1) ≡ 1 (mod p, f_q)` `m - 1` times!
  have hbase_p : CongMod p q (X ^ (q ^ 2 - 1)) 1 :=
    (congMod_iff_dvd_zmod _ _).mpr (by simpa using (charPoly_separable_and_dvd_mod_p (p := p) (m := m) (by omega)).2)
  have hlift_up : ∀ r : ℕ, CongMod (p ^ (r + 1)) q (X ^ (p ^ r * (q ^ 2 - 1))) 1 := by
    intro r; induction r with
    | zero => simpa using hbase_p
    | succ r ih =>
      obtain ⟨A, B, hAB⟩ := ih
      have hpow_eq : (X : ℤ[X]) ^ (p ^ (r + 1) * (q ^ 2 - 1)) = ((X : ℤ[X]) ^ (p ^ r * (q ^ 2 - 1))) ^ p := by
        rw [show p ^ (r + 1) * (q ^ 2 - 1) = (p ^ r * (q ^ 2 - 1)) * p by rw [pow_succ]; ring, pow_mul]
      have hX_eq : X ^ (p ^ r * (q ^ 2 - 1)) = (1 + ((p ^ (r + 1) : ℕ) : ℤ[X]) * A) + charPoly ℤ q * B := by
        linear_combination hAB
      obtain ⟨U, hU⟩ := (one_add_prime_pow_lift hp (by omega : 1 ≤ r + 1) A).1
      obtain ⟨W, hW⟩ : ∃ W : ℤ[X], ((1 + ((p ^ (r + 1) : ℕ) : ℤ[X]) * A) + charPoly ℤ q * B) ^ p -
          (1 + ((p ^ (r + 1) : ℕ) : ℤ[X]) * A) ^ p = charPoly ℤ q * W := by
        have hdvd : ((1 + ((p ^ (r + 1) : ℕ) : ℤ[X]) * A) + charPoly ℤ q * B) -
            (1 + ((p ^ (r + 1) : ℕ) : ℤ[X]) * A) ∣
            ((1 + ((p ^ (r + 1) : ℕ) : ℤ[X]) * A) + charPoly ℤ q * B) ^ p -
            (1 + ((p ^ (r + 1) : ℕ) : ℤ[X]) * A) ^ p :=
          sub_dvd_pow_sub_pow (R := ℤ[X]) _ _ p
        simp only [add_sub_cancel_left] at hdvd
        obtain ⟨C, hC⟩ := hdvd; exact ⟨B * C, by rw [hC]; ring⟩
      refine ⟨U, W, ?_⟩
      rw [hpow_eq, hX_eq]; linear_combination hW + hU
  have hpart1 : charPoly (ZMod q) q ∣ (X ^ (p ^ (m - 1) * (q ^ 2 - 1)) - 1 : (ZMod q)[X]) := by
    have h1 := hlift_up (m - 1); rw [Nat.sub_add_cancel (by omega)] at h1
    simpa [q] using (congMod_iff_dvd_zmod (X ^ (p ^ (m - 1) * (q ^ 2 - 1))) 1).mp h1
  refine ⟨hpart1, ?_⟩
  -- Part (2): combine `wilmott_mod_p2_lift`, `wilmott_gt_ne0_mod_p`, and `wilmott_iter_lift`!
  let gt : ℤ[X] := (gPolyZ p s).comp (X ^ (q - 1))
  have hmod_p2 : CongMod (p ^ 2) q (X ^ (q ^ 2 - 1)) (1 + (p : ℤ[X]) * gt) := wilmott_mod_p2_lift hp hm
  intro hbad
  have hbad_cong : CongMod (p ^ m) q (X ^ (p ^ (m - 2) * (q ^ 2 - 1))) 1 :=
    (congMod_iff_dvd_zmod _ _).mpr (by simpa [q] using hbad)
  by_cases hcase : 3 ≤ p ∨ m = 2
  · have hstep_m : CongMod (p ^ m) q (X ^ (p ^ (m - 2) * (q ^ 2 - 1))) (1 + ((p ^ (m - 1) : ℕ) : ℤ[X]) * gt) := by
      rcases hcase with hp3 | hm2
      · exact wilmott_iter_lift hp hm le_rfl (by omega) (Or.inl hp3) gt (by simpa using hmod_p2)
      · subst hm2; simpa using hmod_p2
    obtain ⟨A₁, B₁, h1⟩ := hbad_cong
    obtain ⟨A₂, B₂, h2⟩ := hstep_m
    have hcomb : CongMod (p ^ m) q (((p ^ (m - 1) : ℕ) : ℤ[X]) * gt) 0 :=
      ⟨A₁ - A₂, B₁ - B₂, by linear_combination h1 - h2⟩
    exact wilmott_gt_ne0_mod_p hm (congMod_cancel_prime_pow hp (by omega) hq2 gt hcomb)
  · have hp2' : p = 2 := by have := hp.two_le; omega
    have hm3 : 3 ≤ m := by omega
    have hmod8 : CongMod (p ^ 3) q (X ^ (p ^ 1 * (q ^ 2 - 1))) (1 + ((p ^ 2 : ℕ) : ℤ[X]) * (gt + gt ^ 2)) := by
      obtain ⟨A, B, hAB⟩ := hmod_p2
      have hpow2 : (X : ℤ[X]) ^ (p ^ 1 * (q ^ 2 - 1)) = ((X : ℤ[X]) ^ (q ^ 2 - 1)) ^ 2 := by
        rw [hp2', pow_one, mul_comm 2]
        exact pow_mul (X : ℤ[X]) (q ^ 2 - 1) 2
      have h4 : ((p ^ 2 : ℕ) : ℤ[X]) = 4 := by rw [hp2']; norm_num
      have h8 : ((p ^ 3 : ℕ) : ℤ[X]) = 8 := by rw [hp2']; norm_num
      have h2 : (p : ℤ[X]) = 2 := by rw [hp2']; norm_num
      rw [h4, h2] at hAB
      have hX_eq : X ^ (q ^ 2 - 1) = (1 + (2 : ℤ[X]) * gt) + (4 : ℤ[X]) * A + charPoly ℤ q * B := by
        linear_combination hAB
      rw [hpow2, hX_eq]
      refine ⟨A + (2 : ℤ[X]) * gt * A + (2 : ℤ[X]) * A ^ 2,
              (2 : ℤ[X]) * (1 + (2 : ℤ[X]) * gt + (4 : ℤ[X]) * A) * B + charPoly ℤ q * B ^ 2, ?_⟩
      rw [h8, h4]
      ring
    have hstep_m := wilmott_iter_lift hp hm (by omega) (by omega) (Or.inr le_rfl) (gt + gt ^ 2) hmod8
    obtain ⟨A₁, B₁, h1⟩ := hbad_cong
    obtain ⟨A₂, B₂, h2⟩ := hstep_m
    have hcomb : CongMod (p ^ m) q (((p ^ (m - 1) : ℕ) : ℤ[X]) * (gt + gt ^ 2)) 0 :=
      ⟨A₁ - A₂, B₁ - B₂, by linear_combination h1 - h2⟩
    have hzero_mod2 : CongMod p q (gt + gt ^ 2) 0 := congMod_cancel_prime_pow hp (by omega) hq2 _ hcomb
    rw [congMod_iff_dvd_zmod, Polynomial.map_zero, sub_zero] at hzero_mod2
    let K := GaloisField p (2 * m)
    obtain ⟨ζu, hord_ζ⟩ := exists_primitive_mu (p := p) (by omega : 1 ≤ m)
    have hζ_pow : (ζu : K) ^ (q + 1) = 1 := by
      rw [← Units.val_pow_eq_pow_val, ← hord_ζ, pow_orderOf_eq_one, Units.val_one]
    have hζ_ne_neg1 : (ζu : K) ≠ -1 := fun hneg => by
      have hdvd2 : orderOf ζu ∣ 2 := orderOf_dvd_of_pow_eq_one (Units.ext (by simp [hneg]))
      rw [hord_ζ] at hdvd2; have := Nat.le_of_dvd (by omega) hdvd2; omega
    obtain ⟨_, _, _, hα_q1, hroot_f⟩ := galois_root_props (by omega : 1 ≤ m) (ζu : K) hζ_pow hζ_ne_neg1
    change (charPoly K q).IsRoot (1 + (ζu : K)⁻¹) at hroot_f
    let φ : ZMod p →+* K := ZMod.castHom (dvd_refl p) K
    obtain ⟨Q, hQ⟩ := hzero_mod2
    have hmapK := congrArg (Polynomial.map φ) hQ
    have hcomp_hom : φ.comp (Int.castRingHom (ZMod p)) = Int.castRingHom K := RingHom.ext_int _ _
    rw [Polynomial.map_map, hcomp_hom, Polynomial.map_mul, charPoly_map] at hmapK
    have hev := congrArg (Polynomial.eval (1 + (ζu : K)⁻¹)) hmapK
    simp only [eval_mul, hroot_f.eq_zero, zero_mul] at hev
    have hgPoly2 : gPolyZ p s = X ^ s := by dsimp only [gPolyZ]; rw [hp2']; simp
    have hev_eq : ((gt + gt ^ 2).map (Int.castRingHom K)).eval (1 + (ζu : K)⁻¹) =
        (ζu : K) ^ s * (1 + (ζu : K) ^ s) := by
      dsimp only [gt]; rw [hgPoly2, Polynomial.pow_comp, Polynomial.X_comp]
      simp only [Polynomial.map_add, Polynomial.map_pow, Polynomial.map_X, eval_add, eval_pow, eval_X]
      rw [hα_q1]; ring
    rw [hev_eq] at hev
    rcases mul_eq_zero.mp hev with h0 | h1
    · exact pow_ne_zero s ζu.ne_zero h0
    · have hneg1 : (-1 : K) = 1 := by
        have hp_zero : ((p : ℕ) : K) = 0 := CharP.cast_eq_zero K p
        have h2 : (2 : K) = 0 := by simpa [hp2'] using hp_zero
        have : (1 : K) + 1 = 0 := by rwa [one_add_one_eq_two]
        exact eq_of_sub_eq_zero (by linear_combination -this)
      have hζs_eq1 : (ζu : K) ^ s = 1 := by
        have := eq_neg_of_add_eq_zero_right h1; rwa [hneg1] at this
      have hdvd_s : orderOf ζu ∣ s := orderOf_dvd_of_pow_eq_one (Units.ext (by simpa using hζs_eq1))
      rw [hord_ζ] at hdvd_s
      have hle := Nat.le_of_dvd hs_pos hdvd_s
      have hlt : s < q + 1 := by rw [hqs]; nlinarith [hp.two_le]
      omega

/-! ### 5. Main Theorem (Wilmott 2008 Conjecture — All Primes `p`, All `m ≥ 1`) -/

/-- **Main Theorem (Resolution of Wilmott–Wild `arXiv:0811.1879v1` §3 Conjecture):**
For every prime `p`, every integer `m ≥ 1`, and `q = p ^ m`, the sequence
`a_j = ∑_{i = 0}^{⌊j / q⌋} Nat.choose (j - (q - 1) * i) i (mod q)` is purely periodic
with **exact minimal period** `T = p ^ (m - 1) * (p ^ (2 * m) - 1)`:
1. `T > 0` and `a_{j + T} ≡ a_j (mod q)` for all `j ≥ 0`.
2. For every `d : ℕ`, if `a_{j + d} ≡ a_j (mod q)` for all `j ≥ 0`, then `T ∣ d`
   (in particular, every positive period `d > 0` satisfies `T ≤ d`). -/
theorem wilmott_exact_minimal_period {p m : ℕ} (hp : p.Prime) (hm : 1 ≤ m) :
    let q := p ^ m
    let T := p ^ (m - 1) * (p ^ (2 * m) - 1)
    0 < T ∧
    (∀ j : ℕ, (wilmottSeq q (j + T) : ZMod q) = (wilmottSeq q j : ZMod q)) ∧
    (∀ d : ℕ, (∀ j : ℕ, (wilmottSeq q (j + d) : ZMod q) = (wilmottSeq q j : ZMod q)) → T ∣ d) := by
  have : Fact p.Prime := ⟨hp⟩
  intro q T
  have hq2 : 2 ≤ q := le_trans hp.two_le (by simpa using Nat.pow_le_pow_right hp.pos hm)
  have hq2_eq : q ^ 2 = p ^ (2 * m) := by dsimp [q]; rw [← pow_mul, mul_comm]
  have hq2_gt1 : 1 < q ^ 2 := by nlinarith
  have hT_eq : T = p ^ (m - 1) * (q ^ 2 - 1) := by rw [hq2_eq]
  have hT_pos : 0 < T := by
    rw [hT_eq]
    exact Nat.mul_pos (pow_pos hp.pos _) (by omega)
  refine ⟨hT_pos, ?_, ?_⟩
  · by_cases hm1 : m = 1
    · subst hm1
      have h1 := (charPoly_separable_and_dvd_mod_p (p := p) (m := 1) le_rfl).2
      have h1' : charPoly (ZMod p) p ∣ (X ^ (p ^ 2 - 1) - 1 : (ZMod p)[X]) := by simpa using h1
      have hper_p := (period_iff_dvd hp.two_le (p ^ 2 - 1)).mpr h1'
      intro j
      rw [ZMod.natCast_eq_natCast_iff]
      dsimp only [q, T]
      rw [pow_one, Nat.sub_self, pow_zero, one_mul, show 2 * 1 = 2 by rfl]
      exact (ZMod.natCast_eq_natCast_iff _ _ _).mp (hper_p j)
    · rw [period_iff_dvd hq2, hT_eq]
      exact (exact_prime_part_mod_q (p := p) (m := m) (by omega)).1
  · intro d hper
    rw [period_iff_dvd hq2] at hper
    have hdvd_p : charPoly (ZMod p) q ∣ (X ^ d - 1 : (ZMod p)[X]) := by
      let ψ : ZMod q →+* ZMod p := ZMod.castHom (dvd_pow_self p (by omega)) (ZMod p)
      obtain ⟨g, hg⟩ := hper
      refine ⟨g.map ψ, ?_⟩
      simpa [charPoly_map] using congrArg (Polynomial.map ψ) hg
    have hq2_dvd_d : q ^ 2 - 1 ∣ d := dvd_mod_p_implies_q2_sub_one_dvd hm hdvd_p
    rw [hT_eq]
    by_cases hm1 : m = 1
    · subst hm1; simpa using hq2_dvd_d
    · have hm2 : 2 ≤ m := by omega
      have hcop : Nat.Coprime (p ^ (m - 1)) (q ^ 2 - 1) := by
        refine Nat.Coprime.pow_left _ (hp.coprime_iff_not_dvd.mpr fun hd => ?_)
        have h1 : p ∣ q ^ 2 := dvd_pow (dvd_pow_self p (by omega)) (by omega)
        have h2 : p ∣ 1 := by
          have := Nat.dvd_sub h1 hd
          rwa [Nat.sub_sub_self (by omega : 1 ≤ q ^ 2)] at this
        exact hp.not_dvd_one h2
      suffices hpm_dvd_d : p ^ (m - 1) ∣ d from hcop.mul_dvd_of_dvd_of_dvd hpm_dvd_d hq2_dvd_d
      by_contra hndvd
      set gp := Nat.gcd d (p ^ (m - 1))
      have hgp_dvd : gp ∣ p ^ (m - 1) := Nat.gcd_dvd_right _ _
      obtain ⟨e, he_le, hgp_eq⟩ := (Nat.dvd_prime_pow hp).mp hgp_dvd
      have he_lt : e ≤ m - 2 := by
        by_contra hge
        have he_eq : e = m - 1 := by omega
        rw [he_eq] at hgp_eq
        exact hndvd (hgp_eq ▸ Nat.gcd_dvd_left d (p ^ (m - 1)))
      have hgp_dvd_m2 : gp ∣ p ^ (m - 2) := hgp_eq ▸ Nat.pow_dvd_pow p he_lt
      set T' := p ^ (m - 1) * (q ^ 2 - 1)
      have hT'_per : charPoly (ZMod q) q ∣ (X ^ T' - 1 : (ZMod q)[X]) :=
        (exact_prime_part_mod_q (p := p) (m := m) hm2).1
      have hper_mul : ∀ (n step : ℕ),
          (∀ j, (wilmottSeq q (j + step) : ZMod q) = (wilmottSeq q j : ZMod q)) →
          ∀ j, (wilmottSeq q (j + n * step) : ZMod q) = (wilmottSeq q j : ZMod q) := by
        intro n step hs; induction n with
        | zero => intro j; simp
        | succ n ih => intro j; rw [Nat.succ_mul, ← add_assoc, hs, ih]
      have hper_d : ∀ j, (wilmottSeq q (j + d) : ZMod q) = (wilmottSeq q j : ZMod q) :=
        (period_iff_dvd hq2 d).mpr hper
      have hper_T' : ∀ j, (wilmottSeq q (j + T') : ZMod q) = (wilmottSeq q j : ZMod q) :=
        (period_iff_dvd hq2 T').mpr hT'_per
      set gT := Nat.gcd d T'
      have hbez : ∃ a b : ℕ, gT + b * T' = a * d := by
        by_cases hd0 : d = 0
        · subst hd0; exact absurd (dvd_zero _) hndvd
        · have hab := Nat.gcd_eq_gcd_ab d T'
          let k : ℤ := max 0 (max (-(Nat.gcdA d T')) (Nat.gcdB d T')) + 1
          have hk0 : 0 ≤ k := by dsimp [k]; omega
          have hk1 : 0 ≤ k + Nat.gcdA d T' := by dsimp [k]; omega
          have hk2 : 0 ≤ k - Nat.gcdB d T' := by dsimp [k]; omega
          have hT1 : (1 : ℤ) ≤ T' := by
            have : 0 < T' := Nat.mul_pos (pow_pos hp.pos _) (by omega)
            omega
          have hd1 : (1 : ℤ) ≤ d := by omega
          have ha_pos : 0 ≤ Nat.gcdA d T' + k * T' := by nlinarith
          have hb_pos : 0 ≤ k * d - Nat.gcdB d T' := by nlinarith
          refine ⟨(Nat.gcdA d T' + k * T').toNat, (k * d - Nat.gcdB d T').toNat, ?_⟩
          zify
          rw [Int.toNat_of_nonneg ha_pos, Int.toNat_of_nonneg hb_pos]
          dsimp [gT]; linarith
      obtain ⟨a, b, hab⟩ := hbez
      have hper_gT : ∀ j, (wilmottSeq q (j + gT) : ZMod q) = (wilmottSeq q j : ZMod q) := fun j => by
        calc (wilmottSeq q (j + gT) : ZMod q)
            = (wilmottSeq q (j + gT + b * T') : ZMod q) := (hper_mul b T' hper_T' (j + gT)).symm
          _ = (wilmottSeq q (j + a * d) : ZMod q) := by rw [add_assoc, hab]
          _ = (wilmottSeq q j : ZMod q) := hper_mul a d hper_d j
      have hgT_dvd_m2 : gT ∣ p ^ (m - 2) * (q ^ 2 - 1) := by
        have h1 : gT = gp * (q ^ 2 - 1) := by
          obtain ⟨c, hc⟩ := hq2_dvd_d
          dsimp only [gT, gp, T']
          rw [hc, mul_comm (q ^ 2 - 1) c, Nat.gcd_mul_right]
          congr 1
          rw [mul_comm c (q ^ 2 - 1)]
          exact (hcop.symm.gcd_mul_left_cancel c).symm
        rw [h1]
        exact mul_dvd_mul_right hgp_dvd_m2 (q ^ 2 - 1)
      obtain ⟨c, hc⟩ := hgT_dvd_m2
      have hper_m2 : ∀ j, (wilmottSeq q (j + p ^ (m - 2) * (q ^ 2 - 1)) : ZMod q) = (wilmottSeq q j : ZMod q) := by
        intro j; rw [hc, mul_comm]; exact hper_mul c gT hper_gT j
      exact (exact_prime_part_mod_q (p := p) (m := m) hm2).2 ((period_iff_dvd hq2 _).mp hper_m2)

end OpenMath.Wilmott2008BinomialPeriod
