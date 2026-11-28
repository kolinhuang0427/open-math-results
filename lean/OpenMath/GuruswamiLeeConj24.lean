import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.IteratedDeriv.Defs
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Topology.Order.Compact
import Mathlib.Topology.Order.DenselyOrdered
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.LocalExtr
import Mathlib.Topology.Order.OrderClosed
import Mathlib.Tactic

/-!
# Proof of Conjecture 2.4 of Guruswami–Lee (2015 / 2017)

Primary source:
Venkatesan Guruswami and Euiwoong Lee,
*"Towards a Characterization of Approximation Resistance for Symmetric CSPs"*,
ECCC TR15-105 (2015) / APPROX 2015 / *Theory of Computing*, Vol. 13, Art. 3 (2017),
`DOI: 10.4086/toc.2017.v013a003`, Section 1.2 (pp. 4–5) and Section 2.1 (pp. 6–8).

For `k ≥ 2` and a non-empty subset `S ⊆ {1, ..., k - 1}` with `s_min = min S` and
`s_max = max S`, define the random-assignment satisfaction probability
```
  f(α) = ∑ s ∈ S, (k choose s) * α ^ s * (1 - α) ^ (k - s)
```
and Condition (1.1):
```
  (s_max + s_min - 1) ^ 2 / (k - 1) ≥ 4 * s_max * s_min / k.
```

**Conjecture 2.4 (Guruswami–Lee):** If Condition (1.1) does not hold, then `f` is unimodal
on `[0, 1]` with a unique maximizer `α* ∈ (0, 1)` and `f''(α*) < 0`.

## Main Results

* `OpenMath.GuruswamiLeeConj24.lemma1_quadratic_separation`:
  Under `¬ Condition11 k S hS`, for every probability distribution `ν` on `S`,
  `ρ < p ^ 2`, where `p = E[s / k]` and `ρ = E[s(s - 1) / (k(k - 1))]`.
* `OpenMath.GuruswamiLeeConj24.lemma2_second_deriv_neg_of_crit`:
  Under `¬ Condition11 k S hS`, every interior critical point `α ∈ (0, 1)` of `f`
  satisfies `deriv (deriv f) α < 0`.
* `OpenMath.GuruswamiLeeConj24.guruswami_lee_conjecture_2_4`:
  Under `¬ Condition11 k S hS`, there exists `α* ∈ (0, 1)` which is the unique global
  maximizer of `f` on `[0, 1]`, with `deriv f α* = 0`, `deriv (deriv f) α* < 0`,
  `iteratedDeriv 2 f α* < 0`, `StrictMonoOn f (Icc 0 α*)`, and `StrictAntiOn f (Icc α* 1)`.
-/

namespace OpenMath.GuruswamiLeeConj24

open Filter Set Topology

/-- The satisfaction probability function of the symmetric CSP `SCSP(S)` under an i.i.d.
`Bernoulli(α)` assignment:
`f(α) = ∑ s ∈ S, (k choose s) * α ^ s * (1 - α) ^ (k - s)`. -/
def symCSPProb (k : ℕ) (S : Finset ℕ) (α : ℝ) : ℝ :=
  ∑ s ∈ S, (Nat.choose k s : ℝ) * α ^ s * (1 - α) ^ (k - s)

/-- Condition (1.1) of Guruswami–Lee (2015/2017):
`(s_max + s_min - 1) ^ 2 / (k - 1) ≥ 4 * s_max * s_min / k`,
where `s_min = min S` and `s_max = max S`. -/
def Condition11 (k : ℕ) (S : Finset ℕ) (hS : S.Nonempty) : Prop :=
  let sMin : ℝ := (S.min' hS : ℝ)
  let sMax : ℝ := (S.max' hS : ℝ)
  (sMax + sMin - 1) ^ 2 / ((k : ℝ) - 1) ≥ 4 * sMax * sMin / (k : ℝ)

/-! ### Elementary Boundary, Positivity, and Derivative Identities -/

/-- Single Bernstein basis monomial `α ^ s * (1 - α) ^ (k - s)`. -/
private def term (k s : ℕ) (α : ℝ) : ℝ :=
  α ^ s * (1 - α) ^ (k - s)

/-- Derivative of `term k s`. -/
private def termDeriv (k s : ℕ) (α : ℝ) : ℝ :=
  (s : ℝ) * α ^ (s - 1) * (1 - α) ^ (k - s) -
    ((k - s : ℕ) : ℝ) * α ^ s * (1 - α) ^ (k - s - 1)

/-- Explicit derivative of `symCSPProb k S`. -/
private def symCSPProbDeriv (k : ℕ) (S : Finset ℕ) (α : ℝ) : ℝ :=
  ∑ s ∈ S, (Nat.choose k s : ℝ) * termDeriv k s α

private lemma symCSPProb_eq_sum_term (k : ℕ) (S : Finset ℕ) (α : ℝ) :
    symCSPProb k S α = ∑ s ∈ S, (Nat.choose k s : ℝ) * term k s α := by
  simp only [symCSPProb, term, mul_assoc]

lemma symCSPProb_zero {k : ℕ} {S : Finset ℕ} (hSub : S ⊆ Finset.Icc 1 (k - 1)) :
    symCSPProb k S 0 = 0 := by
  unfold symCSPProb
  refine Finset.sum_eq_zero fun s hs => ?_
  have hs1 : 1 ≤ s := (Finset.mem_Icc.mp (hSub hs)).1
  have hpow : (0 : ℝ) ^ s = 0 := zero_pow (by omega)
  simp [hpow]

lemma symCSPProb_one {k : ℕ} {S : Finset ℕ} (hk : 2 ≤ k) (hSub : S ⊆ Finset.Icc 1 (k - 1)) :
    symCSPProb k S 1 = 0 := by
  unfold symCSPProb
  refine Finset.sum_eq_zero fun s hs => ?_
  have hsk : s ≤ k - 1 := (Finset.mem_Icc.mp (hSub hs)).2
  have hpow : (1 - (1 : ℝ)) ^ (k - s) = 0 := by
    rw [sub_self]
    exact zero_pow (by omega)
  rw [hpow, mul_zero]

lemma symCSPProb_pos {k : ℕ} {S : Finset ℕ} (hk : 2 ≤ k) (hS : S.Nonempty)
    (hSub : S ⊆ Finset.Icc 1 (k - 1)) {α : ℝ} (hα : α ∈ Ioo (0 : ℝ) 1) :
    0 < symCSPProb k S α := by
  unfold symCSPProb
  refine Finset.sum_pos (fun s hs => ?_) hS
  have hsk : s ≤ k := by
    have := (Finset.mem_Icc.mp (hSub hs)).2
    omega
  have hc : (0 : ℝ) < (Nat.choose k s : ℝ) := by
    exact_mod_cast Nat.choose_pos hsk
  have h1 : 0 < α ^ s := pow_pos hα.1 s
  have h2 : 0 < (1 - α) ^ (k - s) := pow_pos (sub_pos.mpr hα.2) (k - s)
  positivity

private lemma hasDerivAt_term (k s : ℕ) (α : ℝ) :
    HasDerivAt (term k s) (termDeriv k s α) α := by
  have h1 : HasDerivAt (fun x : ℝ => x ^ s) ((s : ℝ) * α ^ (s - 1)) α :=
    hasDerivAt_pow s α
  have h1m : HasDerivAt (fun x : ℝ => 1 - x) (-1) α := by
    simpa using (hasDerivAt_const α (1 : ℝ)).fun_sub (hasDerivAt_id' α)
  have h2 : HasDerivAt (fun x : ℝ => (1 - x) ^ (k - s))
      (((k - s : ℕ) : ℝ) * (1 - α) ^ (k - s - 1) * (-1)) α :=
    h1m.fun_pow (k - s)
  have hmul : HasDerivAt (term k s)
      ((s : ℝ) * α ^ (s - 1) * (1 - α) ^ (k - s) +
        α ^ s * (((k - s : ℕ) : ℝ) * (1 - α) ^ (k - s - 1) * (-1))) α :=
    h1.mul h2
  convert hmul using 1
  simp only [termDeriv]
  ring

private lemma hasDerivAt_symCSPProb (k : ℕ) (S : Finset ℕ) (α : ℝ) :
    HasDerivAt (symCSPProb k S) (symCSPProbDeriv k S α) α := by
  have hsum : HasDerivAt (fun x => ∑ s ∈ S, (Nat.choose k s : ℝ) * term k s x)
      (symCSPProbDeriv k S α) α := by
    refine HasDerivAt.fun_sum fun s _ => ?_
    exact (hasDerivAt_term k s α).const_mul (Nat.choose k s : ℝ)
  have heq : (fun x => ∑ s ∈ S, (Nat.choose k s : ℝ) * term k s x) = symCSPProb k S := by
    ext x
    exact (symCSPProb_eq_sum_term k S x).symm
  rwa [heq] at hsum

lemma differentiable_symCSPProb (k : ℕ) (S : Finset ℕ) :
    Differentiable ℝ (symCSPProb k S) :=
  fun α => (hasDerivAt_symCSPProb k S α).differentiableAt

lemma continuous_symCSPProb (k : ℕ) (S : Finset ℕ) :
    Continuous (symCSPProb k S) :=
  (differentiable_symCSPProb k S).continuous

private lemma deriv_symCSPProb_eq (k : ℕ) (S : Finset ℕ) :
    deriv (symCSPProb k S) = symCSPProbDeriv k S := by
  ext α
  exact (hasDerivAt_symCSPProb k S α).deriv

private lemma differentiable_termDeriv (k s : ℕ) : Differentiable ℝ (termDeriv k s) := by
  unfold termDeriv
  have h1m : Differentiable ℝ (fun x : ℝ => 1 - x) :=
    (differentiable_const (1 : ℝ)).sub differentiable_id
  exact (((differentiable_const (s : ℝ)).mul (differentiable_id.pow (s - 1))).mul
      (h1m.pow (k - s))).sub
    (((differentiable_const ((k - s : ℕ) : ℝ)).mul (differentiable_id.pow s)).mul
      (h1m.pow (k - s - 1)))

lemma differentiable_deriv_symCSPProb (k : ℕ) (S : Finset ℕ) :
    Differentiable ℝ (deriv (symCSPProb k S)) := by
  rw [deriv_symCSPProb_eq]
  unfold symCSPProbDeriv
  exact Differentiable.fun_sum fun s _ =>
    (differentiable_const (Nat.choose k s : ℝ)).mul (differentiable_termDeriv k s)

lemma continuous_deriv_symCSPProb (k : ℕ) (S : Finset ℕ) :
    Continuous (deriv (symCSPProb k S)) :=
  (differentiable_deriv_symCSPProb k S).continuous

private lemma mul_termDeriv {k s : ℕ} (hs1 : 1 ≤ s) (hsk : s ≤ k - 1) (hk : 2 ≤ k) (α : ℝ) :
    α * (1 - α) * termDeriv k s α = ((s : ℝ) - (k : ℝ) * α) * term k s α := by
  have hks1 : 1 ≤ k - s := by omega
  have hsk' : s ≤ k := by omega
  have hpow1 : α * α ^ (s - 1) = α ^ s := by
    rw [← pow_succ', Nat.sub_add_cancel hs1]
  have hpow2 : (1 - α) * (1 - α) ^ (k - s - 1) = (1 - α) ^ (k - s) := by
    rw [← pow_succ', Nat.sub_add_cancel hks1]
  have hcast : ((k - s : ℕ) : ℝ) = (k : ℝ) - (s : ℝ) := Nat.cast_sub hsk'
  simp only [termDeriv, term]
  rw [hcast]
  calc
    α * (1 - α) * ((s : ℝ) * α ^ (s - 1) * (1 - α) ^ (k - s) -
        ((k : ℝ) - (s : ℝ)) * α ^ s * (1 - α) ^ (k - s - 1))
        = (s : ℝ) * (α * α ^ (s - 1)) * (1 - α) * (1 - α) ^ (k - s) -
          ((k : ℝ) - (s : ℝ)) * α * α ^ s * ((1 - α) * (1 - α) ^ (k - s - 1)) := by ring
    _ = (s : ℝ) * α ^ s * (1 - α) * (1 - α) ^ (k - s) -
          ((k : ℝ) - (s : ℝ)) * α * α ^ s * (1 - α) ^ (k - s) := by rw [hpow1, hpow2]
    _ = ((s : ℝ) - (k : ℝ) * α) * (α ^ s * (1 - α) ^ (k - s)) := by ring

/-- Exact first-derivative moment identity:
`α(1 - α) f'(α) = ∑ s ∈ S, (k choose s) (s - kα) α^s (1 - α)^(k - s)`. -/
lemma mul_deriv_symCSPProb {k : ℕ} {S : Finset ℕ} (hk : 2 ≤ k)
    (hSub : S ⊆ Finset.Icc 1 (k - 1)) (α : ℝ) :
    α * (1 - α) * deriv (symCSPProb k S) α =
      ∑ s ∈ S, (Nat.choose k s : ℝ) * ((s : ℝ) - (k : ℝ) * α) * term k s α := by
  rw [deriv_symCSPProb_eq, symCSPProbDeriv, Finset.mul_sum]
  refine Finset.sum_congr rfl fun s hs => ?_
  have hs' := Finset.mem_Icc.mp (hSub hs)
  calc
    α * (1 - α) * ((Nat.choose k s : ℝ) * termDeriv k s α)
        = (Nat.choose k s : ℝ) * (α * (1 - α) * termDeriv k s α) := by ring
    _ = (Nat.choose k s : ℝ) * (((s : ℝ) - (k : ℝ) * α) * term k s α) := by
          rw [mul_termDeriv hs'.1 hs'.2 hk α]
    _ = (Nat.choose k s : ℝ) * ((s : ℝ) - (k : ℝ) * α) * term k s α := by ring

/-- Exact second-derivative moment identity at any critical point `f'(α) = 0`:
`(α(1 - α))^2 f''(α) = ∑ s ∈ S, (k choose s) α^s (1 - α)^(k - s) (s(s - 1) - k(k - 1) α^2)`. -/
lemma sq_mul_second_deriv_at_crit {k : ℕ} {S : Finset ℕ} (hk : 2 ≤ k)
    (hSub : S ⊆ Finset.Icc 1 (k - 1)) {α : ℝ} (hcrit : deriv (symCSPProb k S) α = 0) :
    (α * (1 - α)) ^ 2 * deriv (deriv (symCSPProb k S)) α =
      ∑ s ∈ S, (Nat.choose k s : ℝ) * term k s α *
        ((s : ℝ) * ((s : ℝ) - 1) - (k : ℝ) * ((k : ℝ) - 1) * α ^ 2) := by
  let L : ℝ → ℝ := fun x => x * (1 - x) * deriv (symCSPProb k S) x
  let R : ℝ → ℝ := fun x =>
    ∑ s ∈ S, (Nat.choose k s : ℝ) * ((s : ℝ) - (k : ℝ) * x) * term k s x
  have hLR : L = R := funext fun x => mul_deriv_symCSPProb hk hSub x
  have hpoly : HasDerivAt (fun x : ℝ => x * (1 - x)) (1 - 2 * α) α := by
    have h1m : HasDerivAt (fun x : ℝ => 1 - x) (-1) α := by
      simpa using (hasDerivAt_const α (1 : ℝ)).fun_sub (hasDerivAt_id' α)
    convert (hasDerivAt_id' α).fun_mul h1m using 1
    ring
  have hdf : HasDerivAt (deriv (symCSPProb k S)) (deriv (deriv (symCSPProb k S)) α) α :=
    (differentiable_deriv_symCSPProb k S α).hasDerivAt
  have hL : HasDerivAt L
      ((1 - 2 * α) * deriv (symCSPProb k S) α +
        α * (1 - α) * deriv (deriv (symCSPProb k S)) α) α :=
    hpoly.mul hdf
  have hR : HasDerivAt R
      (∑ s ∈ S, (Nat.choose k s : ℝ) *
        (-(k : ℝ) * term k s α + ((s : ℝ) - (k : ℝ) * α) * termDeriv k s α)) α := by
    have hR' : HasDerivAt
        (fun x => ∑ s ∈ S, (Nat.choose k s : ℝ) * (((s : ℝ) - (k : ℝ) * x) * term k s x))
        (∑ s ∈ S, (Nat.choose k s : ℝ) *
          (-(k : ℝ) * term k s α + ((s : ℝ) - (k : ℝ) * α) * termDeriv k s α)) α := by
      refine HasDerivAt.fun_sum fun s _ => ?_
      have hlin : HasDerivAt (fun x : ℝ => (s : ℝ) - (k : ℝ) * x) (-(k : ℝ)) α := by
        simpa using (hasDerivAt_const α (s : ℝ)).fun_sub ((hasDerivAt_id' α).const_mul (k : ℝ))
      exact (hlin.mul (hasDerivAt_term k s α)).const_mul (Nat.choose k s : ℝ)
    have hReq : (fun x => ∑ s ∈ S, (Nat.choose k s : ℝ) *
        (((s : ℝ) - (k : ℝ) * x) * term k s x)) = R := by
      ext x
      simp only [R, mul_assoc]
    rwa [hReq] at hR'
  have hderivEq : (1 - 2 * α) * deriv (symCSPProb k S) α +
      α * (1 - α) * deriv (deriv (symCSPProb k S)) α =
      ∑ s ∈ S, (Nat.choose k s : ℝ) *
        (-(k : ℝ) * term k s α + ((s : ℝ) - (k : ℝ) * α) * termDeriv k s α) :=
    (hLR ▸ hL).unique hR
  rw [hcrit, mul_zero, zero_add] at hderivEq
  have hfirst : ∑ s ∈ S, (Nat.choose k s : ℝ) * ((s : ℝ) - (k : ℝ) * α) * term k s α = 0 := by
    have := mul_deriv_symCSPProb hk hSub α
    rw [hcrit, mul_zero] at this
    exact this.symm
  have hmul : (α * (1 - α)) ^ 2 * deriv (deriv (symCSPProb k S)) α =
      ∑ s ∈ S, (Nat.choose k s : ℝ) * term k s α *
        (-(k : ℝ) * α * (1 - α) + ((s : ℝ) - (k : ℝ) * α) ^ 2) := by
    calc
      (α * (1 - α)) ^ 2 * deriv (deriv (symCSPProb k S)) α
          = α * (1 - α) * (α * (1 - α) * deriv (deriv (symCSPProb k S)) α) := by ring
      _ = α * (1 - α) * ∑ s ∈ S, (Nat.choose k s : ℝ) *
            (-(k : ℝ) * term k s α + ((s : ℝ) - (k : ℝ) * α) * termDeriv k s α) := by
              rw [hderivEq]
      _ = ∑ s ∈ S, (Nat.choose k s : ℝ) * term k s α *
            (-(k : ℝ) * α * (1 - α) + ((s : ℝ) - (k : ℝ) * α) ^ 2) := by
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun s hs => ?_
            have hs' := Finset.mem_Icc.mp (hSub hs)
            have htd := mul_termDeriv hs'.1 hs'.2 hk α
            calc
              α * (1 - α) * ((Nat.choose k s : ℝ) *
                  (-(k : ℝ) * term k s α + ((s : ℝ) - (k : ℝ) * α) * termDeriv k s α))
                  = (Nat.choose k s : ℝ) * (-(k : ℝ) * α * (1 - α) * term k s α +
                      ((s : ℝ) - (k : ℝ) * α) * (α * (1 - α) * termDeriv k s α)) := by ring
              _ = (Nat.choose k s : ℝ) * (-(k : ℝ) * α * (1 - α) * term k s α +
                      ((s : ℝ) - (k : ℝ) * α) * (((s : ℝ) - (k : ℝ) * α) * term k s α)) := by
                    rw [htd]
              _ = (Nat.choose k s : ℝ) * term k s α *
                    (-(k : ℝ) * α * (1 - α) + ((s : ℝ) - (k : ℝ) * α) ^ 2) := by ring
  rw [hmul]
  have hsplit : ∑ s ∈ S, (Nat.choose k s : ℝ) * term k s α *
        (-(k : ℝ) * α * (1 - α) + ((s : ℝ) - (k : ℝ) * α) ^ 2) =
      (∑ s ∈ S, (Nat.choose k s : ℝ) * term k s α *
        ((s : ℝ) * ((s : ℝ) - 1) - (k : ℝ) * ((k : ℝ) - 1) * α ^ 2)) +
      (1 - 2 * (k : ℝ) * α) *
        (∑ s ∈ S, (Nat.choose k s : ℝ) * ((s : ℝ) - (k : ℝ) * α) * term k s α) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun s _ => ?_
    ring
  rw [hsplit, hfirst, mul_zero, add_zero]

/-! ### Lemma 1: Strict Quadratic Separation -/

/-- **Lemma 1 (Strict Quadratic Separation):**
For `k ≥ 2`, non-empty `S ⊆ {1, ..., k - 1}` violating Condition (1.1), and any probability
distribution `ν` supported on `S`, let `p = E_ν[s / k]` and `ρ = E_ν[s(s - 1) / (k(k - 1))]`.
Then `ρ < p ^ 2`. -/
theorem lemma1_quadratic_separation {k : ℕ} (hk : 2 ≤ k) {S : Finset ℕ} (hS : S.Nonempty)
    (hNot11 : ¬ Condition11 k S hS)
    {ν : ℕ → ℝ} (hν_nonneg : ∀ s ∈ S, 0 ≤ ν s) (hν_sum : ∑ s ∈ S, ν s = 1) :
    (∑ s ∈ S, ν s * ((s : ℝ) * ((s : ℝ) - 1) / ((k : ℝ) * ((k : ℝ) - 1)))) <
      (∑ s ∈ S, ν s * ((s : ℝ) / (k : ℝ))) ^ 2 := by
  set sMin : ℝ := (S.min' hS : ℝ)
  set sMax : ℝ := (S.max' hS : ℝ)
  set p : ℝ := ∑ s ∈ S, ν s * ((s : ℝ) / (k : ℝ))
  set ρ : ℝ := ∑ s ∈ S, ν s * ((s : ℝ) * ((s : ℝ) - 1) / ((k : ℝ) * ((k : ℝ) - 1)))
  have hk_pos : (0 : ℝ) < (k : ℝ) := by
    have : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    linarith
  have hk1_pos : (0 : ℝ) < (k : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    linarith
  have hkk1_pos : (0 : ℝ) < (k : ℝ) * ((k : ℝ) - 1) := mul_pos hk_pos hk1_pos
  have hstrict : (sMax + sMin - 1) ^ 2 / ((k : ℝ) - 1) < 4 * sMax * sMin / (k : ℝ) := by
    unfold Condition11 at hNot11
    exact lt_of_not_ge hNot11
  have hpoint : ∀ s ∈ S,
      ν s * ((s : ℝ) * ((s : ℝ) - 1) / ((k : ℝ) * ((k : ℝ) - 1))) ≤
        ν s * ((sMin + sMax - 1) / ((k : ℝ) - 1) * ((s : ℝ) / (k : ℝ)) -
          sMin * sMax / ((k : ℝ) * ((k : ℝ) - 1))) := by
    intro s hs
    have hmin_le : sMin ≤ (s : ℝ) := Nat.cast_le.mpr (Finset.min'_le S s hs)
    have hle_max : (s : ℝ) ≤ sMax := Nat.cast_le.mpr (Finset.le_max' S s hs)
    have hprod : 0 ≤ ((s : ℝ) - sMin) * (sMax - (s : ℝ)) :=
      mul_nonneg (sub_nonneg.mpr hmin_le) (sub_nonneg.mpr hle_max)
    have hineq : (s : ℝ) * ((s : ℝ) - 1) ≤ (sMin + sMax - 1) * (s : ℝ) - sMin * sMax := by
      nlinarith
    have hdiv : (s : ℝ) * ((s : ℝ) - 1) / ((k : ℝ) * ((k : ℝ) - 1)) ≤
        (sMin + sMax - 1) / ((k : ℝ) - 1) * ((s : ℝ) / (k : ℝ)) -
          sMin * sMax / ((k : ℝ) * ((k : ℝ) - 1)) := by
      have hrhs : (sMin + sMax - 1) / ((k : ℝ) - 1) * ((s : ℝ) / (k : ℝ)) -
            sMin * sMax / ((k : ℝ) * ((k : ℝ) - 1)) =
          ((sMin + sMax - 1) * (s : ℝ) - sMin * sMax) / ((k : ℝ) * ((k : ℝ) - 1)) := by
        field_simp [ne_of_gt hk_pos, ne_of_gt hk1_pos]
      rw [hrhs]
      exact div_le_div_of_nonneg_right hineq (le_of_lt hkk1_pos)
    exact mul_le_mul_of_nonneg_left hdiv (hν_nonneg s hs)
  have hρ_le : ρ ≤ (sMin + sMax - 1) / ((k : ℝ) - 1) * p -
      sMin * sMax / ((k : ℝ) * ((k : ℝ) - 1)) := by
    calc
      ρ ≤ ∑ s ∈ S, ν s * ((sMin + sMax - 1) / ((k : ℝ) - 1) * ((s : ℝ) / (k : ℝ)) -
            sMin * sMax / ((k : ℝ) * ((k : ℝ) - 1))) := Finset.sum_le_sum hpoint
      _ = (sMin + sMax - 1) / ((k : ℝ) - 1) * p -
            (∑ s ∈ S, ν s) * (sMin * sMax / ((k : ℝ) * ((k : ℝ) - 1))) := by
            simp only [p, mul_sub, Finset.sum_sub_distrib, Finset.mul_sum, Finset.sum_mul]
            congr 1
            refine Finset.sum_congr rfl fun s _ => by ring
      _ = (sMin + sMax - 1) / ((k : ℝ) - 1) * p -
            sMin * sMax / ((k : ℝ) * ((k : ℝ) - 1)) := by rw [hν_sum, one_mul]
  have hsq : p ^ 2 - ((sMin + sMax - 1) / ((k : ℝ) - 1) * p -
        sMin * sMax / ((k : ℝ) * ((k : ℝ) - 1))) =
      (p - (sMin + sMax - 1) / (2 * ((k : ℝ) - 1))) ^ 2 +
        (1 / (4 * ((k : ℝ) - 1))) *
          (4 * sMax * sMin / (k : ℝ) - (sMax + sMin - 1) ^ 2 / ((k : ℝ) - 1)) := by
    field_simp [ne_of_gt hk_pos, ne_of_gt hk1_pos]
    ring
  have hpos1 : 0 ≤ (p - (sMin + sMax - 1) / (2 * ((k : ℝ) - 1))) ^ 2 := sq_nonneg _
  have hpos2 : 0 < (1 / (4 * ((k : ℝ) - 1))) *
      (4 * sMax * sMin / (k : ℝ) - (sMax + sMin - 1) ^ 2 / ((k : ℝ) - 1)) :=
    mul_pos (by positivity) (sub_pos.mpr hstrict)
  linarith

/-! ### Lemma 2: Negative Curvature at Every Interior Critical Point -/

/-- **Lemma 2 (Negative Curvature at Every Interior Critical Point):**
Under `¬ Condition11 k S hS`, every interior critical point `α ∈ (0, 1)` of `symCSPProb k S`
satisfies `deriv (deriv (symCSPProb k S)) α < 0`. -/
theorem lemma2_second_deriv_neg_of_crit {k : ℕ} (hk : 2 ≤ k) {S : Finset ℕ} (hS : S.Nonempty)
    (hSub : S ⊆ Finset.Icc 1 (k - 1)) (hNot11 : ¬ Condition11 k S hS)
    {α : ℝ} (hα : α ∈ Ioo (0 : ℝ) 1) (hcrit : deriv (symCSPProb k S) α = 0) :
    deriv (deriv (symCSPProb k S)) α < 0 := by
  have hk_pos : (0 : ℝ) < (k : ℝ) := by
    have : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    linarith
  have hk1_pos : (0 : ℝ) < (k : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    linarith
  have hkk1_pos : (0 : ℝ) < (k : ℝ) * ((k : ℝ) - 1) := mul_pos hk_pos hk1_pos
  have hf_pos : 0 < symCSPProb k S α := symCSPProb_pos hk hS hSub hα
  let ν : ℕ → ℝ := fun s => (Nat.choose k s : ℝ) * term k s α / symCSPProb k S α
  have hν_nonneg : ∀ s ∈ S, 0 ≤ ν s := by
    intro s _
    have h1 : 0 ≤ α ^ s := pow_nonneg (le_of_lt hα.1) s
    have h2 : 0 ≤ (1 - α) ^ (k - s) := pow_nonneg (le_of_lt (sub_pos.mpr hα.2)) (k - s)
    have h3 : (0 : ℝ) ≤ (Nat.choose k s : ℝ) := Nat.cast_nonneg _
    exact div_nonneg (mul_nonneg h3 (mul_nonneg h1 h2)) (le_of_lt hf_pos)
  have hν_sum : ∑ s ∈ S, ν s = 1 := by
    simp only [ν, ← Finset.sum_div, ← symCSPProb_eq_sum_term]
    exact div_self (ne_of_gt hf_pos)
  have hp_eq : ∑ s ∈ S, ν s * ((s : ℝ) / (k : ℝ)) = α := by
    have hfirst : ∑ s ∈ S, (Nat.choose k s : ℝ) * ((s : ℝ) - (k : ℝ) * α) * term k s α = 0 := by
      have := mul_deriv_symCSPProb hk hSub α
      rw [hcrit, mul_zero] at this
      exact this.symm
    have hdiff : (∑ s ∈ S, ν s * ((s : ℝ) / (k : ℝ))) - α = 0 := by
      have hrew : (∑ s ∈ S, ν s * ((s : ℝ) / (k : ℝ))) - α =
          (∑ s ∈ S, (Nat.choose k s : ℝ) * ((s : ℝ) - (k : ℝ) * α) * term k s α) /
            ((k : ℝ) * symCSPProb k S α) := by
        have hα_sum : α = ∑ s ∈ S, ν s * α := by
          rw [← Finset.sum_mul, hν_sum, one_mul]
        conv_lhs => rw [hα_sum]
        rw [← Finset.sum_sub_distrib, Finset.sum_div]
        refine Finset.sum_congr rfl fun s _ => ?_
        simp only [ν]
        field_simp [ne_of_gt hk_pos, ne_of_gt hf_pos]
      rw [hrew, hfirst, zero_div]
    linarith
  have hsep : (∑ s ∈ S, ν s * ((s : ℝ) * ((s : ℝ) - 1) / ((k : ℝ) * ((k : ℝ) - 1)))) < α ^ 2 := by
    rw [← hp_eq]
    exact lemma1_quadratic_separation hk hS hNot11 hν_nonneg hν_sum
  have hsec_eq : (α * (1 - α)) ^ 2 * deriv (deriv (symCSPProb k S)) α =
      (k : ℝ) * ((k : ℝ) - 1) * symCSPProb k S α *
        ((∑ s ∈ S, ν s * ((s : ℝ) * ((s : ℝ) - 1) / ((k : ℝ) * ((k : ℝ) - 1)))) - α ^ 2) := by
    rw [sq_mul_second_deriv_at_crit hk hSub hcrit]
    have hα2_sum : α ^ 2 = ∑ s ∈ S, ν s * α ^ 2 := by
      rw [← Finset.sum_mul, hν_sum, one_mul]
    conv_rhs => rw [hα2_sum]
    rw [← Finset.sum_sub_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl fun s _ => ?_
    simp only [ν]
    field_simp [ne_of_gt hk_pos, ne_of_gt hk1_pos, ne_of_gt hf_pos]
  have hprod_neg : (α * (1 - α)) ^ 2 * deriv (deriv (symCSPProb k S)) α < 0 := by
    rw [hsec_eq]
    have hcoeff : 0 < (k : ℝ) * ((k : ℝ) - 1) * symCSPProb k S α :=
      mul_pos hkk1_pos hf_pos
    nlinarith
  have hα_sq_pos : 0 < (α * (1 - α)) ^ 2 := by
    exact sq_pos_of_pos (mul_pos hα.1 (sub_pos.mpr hα.2))
  nlinarith

/-! ### Topological Uniqueness and Completion of Conjecture 2.4 -/

/-- If `g : ℝ → ℝ` is differentiable everywhere and `deriv g x < 0` at every zero `x ∈ (0, 1)`,
then `g` cannot vanish at two points `0 < α₁ < α₂ < 1`. -/
private lemma not_two_zeros_of_deriv_neg {g : ℝ → ℝ}
    (hg : Differentiable ℝ g)
    (hneg : ∀ x ∈ Ioo (0 : ℝ) 1, g x = 0 → deriv g x < 0)
    {α₁ α₂ : ℝ} (h1 : α₁ ∈ Ioo (0 : ℝ) 1) (h2 : α₂ ∈ Ioo (0 : ℝ) 1)
    (hlt : α₁ < α₂) (hg1 : g α₁ = 0) (hg2 : g α₂ = 0) : False := by
  -- Step 1: pick `x₁ ∈ (α₁, α₂)` with `g x₁ < 0` using `deriv g α₁ < 0`.
  have hx₁_ex : ∃ x₁ ∈ Ioo α₁ α₂, g x₁ < 0 := by
    have hd1 := (hg α₁).hasDerivAt.tendsto_slope_zero_right
    have hev_slope : ∀ᶠ t in 𝓝[>] (0 : ℝ), t⁻¹ • (g (α₁ + t) - g α₁) < 0 :=
      hd1.eventually (Iio_mem_nhds (hneg α₁ h1 hg1))
    have hev_pos : ∀ᶠ t in 𝓝[>] (0 : ℝ), (0 : ℝ) < t := self_mem_nhdsWithin
    have hev_lt : ∀ᶠ t in 𝓝[>] (0 : ℝ), t < α₂ - α₁ :=
      nhdsWithin_le_nhds (Iio_mem_nhds (sub_pos.mpr hlt))
    obtain ⟨t, hslope, ht_pos, ht_lt⟩ := (hev_slope.and (hev_pos.and hev_lt)).exists
    rw [smul_eq_mul, hg1, sub_zero] at hslope
    have ht_inv : 0 < t⁻¹ := inv_pos.mpr ht_pos
    refine ⟨α₁ + t, ⟨by linarith, by linarith⟩, ?_⟩
    nlinarith
  obtain ⟨x₁, hx₁, hgx₁⟩ := hx₁_ex
  -- Step 2: pick `x₂ ∈ (x₁, α₂)` with `g x₂ > 0` using `deriv g α₂ < 0`.
  have hx₂_ex : ∃ x₂ ∈ Ioo x₁ α₂, 0 < g x₂ := by
    have hd2 := (hg α₂).hasDerivAt.tendsto_slope_zero_left
    have hev_slope : ∀ᶠ t in 𝓝[<] (0 : ℝ), t⁻¹ • (g (α₂ + t) - g α₂) < 0 :=
      hd2.eventually (Iio_mem_nhds (hneg α₂ h2 hg2))
    have hev_neg : ∀ᶠ t in 𝓝[<] (0 : ℝ), t < (0 : ℝ) := self_mem_nhdsWithin
    have hev_gt : ∀ᶠ t in 𝓝[<] (0 : ℝ), x₁ - α₂ < t :=
      nhdsWithin_le_nhds (Ioi_mem_nhds (sub_neg.mpr hx₁.2))
    obtain ⟨t, hslope, ht_neg, ht_gt⟩ := (hev_slope.and (hev_neg.and hev_gt)).exists
    rw [smul_eq_mul, hg2, sub_zero] at hslope
    have ht_inv : t⁻¹ < 0 := inv_lt_zero.mpr ht_neg
    refine ⟨α₂ + t, ⟨by linarith, by linarith⟩, ?_⟩
    nlinarith
  obtain ⟨x₂, hx₂, hgx₂⟩ := hx₂_ex
  -- Step 3: let `α₀` be the least element of `[x₁, x₂] ∩ {t | g t ≥ 0}`.
  let K : Set ℝ := Icc x₁ x₂ ∩ g ⁻¹' Ici 0
  have hK_compact : IsCompact K :=
    isCompact_Icc.inter_right (isClosed_Ici.preimage hg.continuous)
  have hK_ne : K.Nonempty := ⟨x₂, ⟨le_of_lt hx₂.1, le_rfl⟩, le_of_lt hgx₂⟩
  obtain ⟨α₀, hα₀_mem, hα₀_least⟩ := hK_compact.exists_isLeast hK_ne
  have hx₁_lt_α₀ : x₁ < α₀ := by
    refine lt_of_le_of_ne hα₀_mem.1.1 ?_
    rintro rfl
    have : 0 ≤ g x₁ := hα₀_mem.2
    linarith
  have hα₀_Ioo : α₀ ∈ Ioo (0 : ℝ) 1 :=
    ⟨by linarith [h1.1, hx₁.1], by linarith [h2.2, hx₂.2, hα₀_mem.1.2]⟩
  have hneg_left : ∀ y ∈ Ico x₁ α₀, g y < 0 := by
    intro y hy
    by_contra hge
    have hge : 0 ≤ g y := not_lt.mp hge
    have hyK : y ∈ K := ⟨⟨hy.1, le_trans (le_of_lt hy.2) hα₀_mem.1.2⟩, hge⟩
    have := hα₀_least hyK
    linarith [hy.2]
  have hgα₀ : g α₀ = 0 := by
    have hle : g α₀ ≤ 0 := by
      have htend : Tendsto g (𝓝[<] α₀) (𝓝 (g α₀)) :=
        hg.continuous.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
      refine le_of_tendsto htend ?_
      have hev1 : ∀ᶠ y in 𝓝[<] α₀, y < α₀ := self_mem_nhdsWithin
      have hev2 : ∀ᶠ y in 𝓝[<] α₀, x₁ < y := nhdsWithin_le_nhds (Ioi_mem_nhds hx₁_lt_α₀)
      filter_upwards [hev1, hev2] with y hy1 hy2
      exact le_of_lt (hneg_left y ⟨le_of_lt hy2, hy1⟩)
    have hge : 0 ≤ g α₀ := hα₀_mem.2
    linarith
  -- Step 4: since `g < 0` on `[x₁, α₀)` and `g α₀ = 0`, the left slope is `≥ 0`, so `g'(α₀) ≥ 0`.
  have hdα₀_nonneg : 0 ≤ deriv g α₀ := by
    have hd0 := (hg α₀).hasDerivAt.tendsto_slope_zero_left
    refine ge_of_tendsto hd0 ?_
    have hev_neg : ∀ᶠ t in 𝓝[<] (0 : ℝ), t < (0 : ℝ) := self_mem_nhdsWithin
    have hev_gt : ∀ᶠ t in 𝓝[<] (0 : ℝ), x₁ - α₀ < t :=
      nhdsWithin_le_nhds (Ioi_mem_nhds (sub_neg.mpr hx₁_lt_α₀))
    filter_upwards [hev_neg, hev_gt] with t ht_neg ht_gt
    rw [smul_eq_mul, hgα₀, sub_zero]
    have hgt : g (α₀ + t) < 0 := hneg_left (α₀ + t) ⟨by linarith, by linarith⟩
    have ht_inv : t⁻¹ < 0 := inv_lt_zero.mpr ht_neg
    nlinarith
  have hdα₀_neg : deriv g α₀ < 0 := hneg α₀ hα₀_Ioo hgα₀
  linarith

/-- If `g : ℝ → ℝ` is differentiable everywhere and `deriv g x < 0` at every zero `x ∈ (0, 1)`,
then `g` has at most one zero in `(0, 1)`. -/
private lemma unique_zero_of_deriv_neg {g : ℝ → ℝ}
    (hg : Differentiable ℝ g)
    (hneg : ∀ x ∈ Ioo (0 : ℝ) 1, g x = 0 → deriv g x < 0)
    {α₁ α₂ : ℝ} (h1 : α₁ ∈ Ioo (0 : ℝ) 1) (h2 : α₂ ∈ Ioo (0 : ℝ) 1)
    (hg1 : g α₁ = 0) (hg2 : g α₂ = 0) : α₁ = α₂ := by
  rcases lt_trichotomy α₁ α₂ with hlt | heq | hgt
  · exact False.elim (not_two_zeros_of_deriv_neg hg hneg h1 h2 hlt hg1 hg2)
  · exact heq
  · exact False.elim (not_two_zeros_of_deriv_neg hg hneg h2 h1 hgt hg2 hg1)

/-- **Main Theorem (Conjecture 2.4 of Guruswami–Lee, 2015/2017):**
For every `k ≥ 2` and non-empty `S ⊆ {1, ..., k - 1}` violating Condition (1.1),
the satisfaction probability function
`f(α) = ∑ s ∈ S, (k choose s) * α ^ s * (1 - α) ^ (k - s)`
has a unique maximizer `α* ∈ (0, 1)` on `[0, 1]`, satisfies `f'(α*) = 0`, `f''(α*) < 0`,
and is strictly increasing on `[0, α*]` and strictly decreasing on `[α*, 1]`. -/
theorem guruswami_lee_conjecture_2_4
    (k : ℕ) (hk : 2 ≤ k) (S : Finset ℕ) (hS : S.Nonempty)
    (hSub : S ⊆ Finset.Icc 1 (k - 1))
    (hNot11 : ¬ Condition11 k S hS) :
    ∃ αStar ∈ Ioo (0 : ℝ) 1,
      (∀ α ∈ Icc (0 : ℝ) 1, α ≠ αStar → symCSPProb k S α < symCSPProb k S αStar) ∧
      deriv (symCSPProb k S) αStar = 0 ∧
      deriv (deriv (symCSPProb k S)) αStar < 0 ∧
      iteratedDeriv 2 (symCSPProb k S) αStar < 0 ∧
      StrictMonoOn (symCSPProb k S) (Icc 0 αStar) ∧
      StrictAntiOn (symCSPProb k S) (Icc αStar 1) := by
  let f := symCSPProb k S
  have hf_cont : Continuous f := continuous_symCSPProb k S
  have hf_diff : Differentiable ℝ f := differentiable_symCSPProb k S
  have hdf_diff : Differentiable ℝ (deriv f) := differentiable_deriv_symCSPProb k S
  have hdf_cont : Continuous (deriv f) := continuous_deriv_symCSPProb k S
  have hf0 : f 0 = 0 := symCSPProb_zero hSub
  have hf1 : f 1 = 0 := symCSPProb_one hk hSub
  -- Step 1: Existence of a global maximizer `αStar ∈ (0, 1)` with `f'(αStar) = 0`.
  obtain ⟨αStar, hαStar_Icc, hαStar_max⟩ :=
    isCompact_Icc.exists_isMaxOn (nonempty_Icc.mpr (zero_le_one : (0 : ℝ) ≤ 1))
      hf_cont.continuousOn
  have hhalf_pos : 0 < f (1 / 2) :=
    symCSPProb_pos hk hS hSub ⟨by norm_num, by norm_num⟩
  have hαStar_pos_val : 0 < f αStar := by
    have hle : f (1 / 2) ≤ f αStar := hαStar_max ⟨by norm_num, by norm_num⟩
    linarith
  have hαStar_Ioo : αStar ∈ Ioo (0 : ℝ) 1 := by
    refine ⟨lt_of_le_of_ne hαStar_Icc.1 ?_, lt_of_le_of_ne hαStar_Icc.2 ?_⟩
    · rintro h0
      rw [← h0, hf0] at hαStar_pos_val
      linarith
    · rintro h1
      rw [h1, hf1] at hαStar_pos_val
      linarith
  have hcrit : deriv f αStar = 0 :=
    (hαStar_max.isLocalMax (Icc_mem_nhds hαStar_Ioo.1 hαStar_Ioo.2)).deriv_eq_zero
  -- Step 2: `αStar` is the unique critical point of `f` in `(0, 1)`, and `f''(αStar) < 0`.
  have hneg_crit : ∀ α ∈ Ioo (0 : ℝ) 1, deriv f α = 0 → deriv (deriv f) α < 0 :=
    fun α hα hc => lemma2_second_deriv_neg_of_crit hk hS hSub hNot11 hα hc
  have hsec_neg : deriv (deriv f) αStar < 0 := hneg_crit αStar hαStar_Ioo hcrit
  have hiter_neg : iteratedDeriv 2 f αStar < 0 := by
    rw [iteratedDeriv_succ, iteratedDeriv_one]
    exact hsec_neg
  have huniq_crit : ∀ α ∈ Ioo (0 : ℝ) 1, deriv f α = 0 → α = αStar :=
    fun α hα hc => unique_zero_of_deriv_neg hdf_diff hneg_crit hα hαStar_Ioo hc hcrit
  -- Step 3: `f' > 0` on `(0, αStar)` and `f' < 0` on `(αStar, 1)`.
  have hderiv_pos_left : ∀ x ∈ Ioo 0 αStar, 0 < deriv f x := by
    obtain ⟨d, hd, hslope⟩ := exists_deriv_eq_slope f hαStar_Ioo.1
      hf_cont.continuousOn hf_diff.differentiableOn
    have hd_pos : 0 < deriv f d := by
      rw [hslope, hf0, sub_zero, sub_zero]
      exact div_pos hαStar_pos_val hαStar_Ioo.1
    intro x hx
    by_contra hle
    have hle : deriv f x ≤ 0 := not_lt.mp hle
    have hne : deriv f x ≠ 0 := by
      intro h0
      have := huniq_crit x ⟨hx.1, lt_trans hx.2 hαStar_Ioo.2⟩ h0
      linarith [hx.2]
    have hx_neg : deriv f x < 0 := lt_of_le_of_ne hle hne
    rcases le_total x d with hxd | hdx
    · have hmem : (0 : ℝ) ∈ deriv f '' Icc x d :=
        intermediate_value_Icc hxd hdf_cont.continuousOn ⟨le_of_lt hx_neg, le_of_lt hd_pos⟩
      obtain ⟨z, hz, hz0⟩ := hmem
      have hz_Ioo : z ∈ Ioo (0 : ℝ) 1 :=
        ⟨lt_of_lt_of_le hx.1 hz.1, lt_trans (lt_of_le_of_lt hz.2 hd.2) hαStar_Ioo.2⟩
      have := huniq_crit z hz_Ioo hz0
      linarith [hz.2, hd.2]
    · have hmem : (0 : ℝ) ∈ deriv f '' Icc d x :=
        intermediate_value_Icc' hdx hdf_cont.continuousOn ⟨le_of_lt hx_neg, le_of_lt hd_pos⟩
      obtain ⟨z, hz, hz0⟩ := hmem
      have hz_Ioo : z ∈ Ioo (0 : ℝ) 1 :=
        ⟨lt_of_lt_of_le hd.1 hz.1, lt_trans (lt_of_le_of_lt hz.2 hx.2) hαStar_Ioo.2⟩
      have := huniq_crit z hz_Ioo hz0
      linarith [hz.2, hx.2]
  have hderiv_neg_right : ∀ x ∈ Ioo αStar 1, deriv f x < 0 := by
    obtain ⟨d, hd, hslope⟩ := exists_deriv_eq_slope f hαStar_Ioo.2
      hf_cont.continuousOn hf_diff.differentiableOn
    have hd_neg : deriv f d < 0 := by
      rw [hslope, hf1, zero_sub]
      exact div_neg_of_neg_of_pos (neg_lt_zero.mpr hαStar_pos_val) (sub_pos.mpr hαStar_Ioo.2)
    intro x hx
    by_contra hge
    have hge : 0 ≤ deriv f x := not_lt.mp hge
    have hne : deriv f x ≠ 0 := by
      intro h0
      have := huniq_crit x ⟨lt_trans hαStar_Ioo.1 hx.1, hx.2⟩ h0
      linarith [hx.1]
    have hx_pos : 0 < deriv f x := lt_of_le_of_ne hge hne.symm
    rcases le_total x d with hxd | hdx
    · have hmem : (0 : ℝ) ∈ deriv f '' Icc x d :=
        intermediate_value_Icc' hxd hdf_cont.continuousOn ⟨le_of_lt hd_neg, le_of_lt hx_pos⟩
      obtain ⟨z, hz, hz0⟩ := hmem
      have hz_Ioo : z ∈ Ioo (0 : ℝ) 1 :=
        ⟨lt_trans hαStar_Ioo.1 (lt_of_lt_of_le hx.1 hz.1), lt_of_le_of_lt hz.2 hd.2⟩
      have := huniq_crit z hz_Ioo hz0
      linarith [hz.1, hx.1]
    · have hmem : (0 : ℝ) ∈ deriv f '' Icc d x :=
        intermediate_value_Icc hdx hdf_cont.continuousOn ⟨le_of_lt hd_neg, le_of_lt hx_pos⟩
      obtain ⟨z, hz, hz0⟩ := hmem
      have hz_Ioo : z ∈ Ioo (0 : ℝ) 1 :=
        ⟨lt_trans hαStar_Ioo.1 (lt_of_lt_of_le hd.1 hz.1), lt_of_le_of_lt hz.2 hx.2⟩
      have := huniq_crit z hz_Ioo hz0
      linarith [hz.1, hd.1]
  -- Step 4: Strict monotonicity on `[0, αStar]` and strict antitonicity on `[αStar, 1]`.
  have hmono : StrictMonoOn f (Icc 0 αStar) :=
    strictMonoOn_of_deriv_pos (convex_Icc 0 αStar) hf_cont.continuousOn
      (by rw [interior_Icc]; exact hderiv_pos_left)
  have hanti : StrictAntiOn f (Icc αStar 1) :=
    strictAntiOn_of_deriv_neg (convex_Icc αStar 1) hf_cont.continuousOn
      (by rw [interior_Icc]; exact hderiv_neg_right)
  -- Step 5: Strict uniqueness of the global maximizer on `[0, 1]`.
  have huniq_max : ∀ α ∈ Icc (0 : ℝ) 1, α ≠ αStar → f α < f αStar := by
    intro α hα hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · exact hmono ⟨hα.1, le_of_lt hlt⟩ ⟨le_of_lt hαStar_Ioo.1, le_rfl⟩ hlt
    · exact hanti ⟨le_rfl, le_of_lt hαStar_Ioo.2⟩ ⟨le_of_lt hgt, hα.2⟩ hgt
  exact ⟨αStar, hαStar_Ioo, huniq_max, hcrit, hsec_neg, hiter_neg, hmono, hanti⟩

/-- Uniqueness packaging: under `¬ Condition11 k S hS`, there exists a unique maximizer
`α* ∈ [0, 1]` of `symCSPProb k S` on `[0, 1]`, and it lies in `(0, 1)` with `f''(α*) < 0`. -/
theorem guruswami_lee_conjecture_2_4_unique_maximizer
    (k : ℕ) (hk : 2 ≤ k) (S : Finset ℕ) (hS : S.Nonempty)
    (hSub : S ⊆ Finset.Icc 1 (k - 1))
    (hNot11 : ¬ Condition11 k S hS) :
    ∃! αStar : ℝ, αStar ∈ Icc (0 : ℝ) 1 ∧ IsMaxOn (symCSPProb k S) (Icc 0 1) αStar := by
  obtain ⟨αStar, hαStar_Ioo, huniq_max, -, -, -, -, -⟩ :=
    guruswami_lee_conjecture_2_4 k hk S hS hSub hNot11
  refine ⟨αStar, ⟨⟨le_of_lt hαStar_Ioo.1, le_of_lt hαStar_Ioo.2⟩, ?_⟩, ?_⟩
  · intro α hα
    by_cases h : α = αStar
    · exact le_of_eq (congrArg (symCSPProb k S) h)
    · exact le_of_lt (huniq_max α hα h)
  · rintro β ⟨hβ_Icc, hβ_max⟩
    by_contra hne
    have hlt : symCSPProb k S β < symCSPProb k S αStar := huniq_max β hβ_Icc hne
    have hle : symCSPProb k S αStar ≤ symCSPProb k S β :=
      hβ_max ⟨le_of_lt hαStar_Ioo.1, le_of_lt hαStar_Ioo.2⟩
    linarith

#print axioms lemma1_quadratic_separation
#print axioms lemma2_second_deriv_neg_of_crit
#print axioms guruswami_lee_conjecture_2_4
#print axioms guruswami_lee_conjecture_2_4_unique_maximizer

end OpenMath.GuruswamiLeeConj24
