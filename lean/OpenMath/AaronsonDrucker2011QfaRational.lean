import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Analysis.Matrix.Spectrum
import Mathlib.Analysis.Matrix.Normed
import Mathlib.Topology.Sequences
import Mathlib.Tactic

/-!
# Aaronson–Drucker (`arXiv:1101.5355` / ICALP 2011 / `ECCC TR11-008`) — Disproof of Open Problem (3)

This file formalizes the complete disproof from
`targets/aaronson-drucker-1101.5355-qfa-rational/PROOF.md`, refuting Open Problem (3) from:

> Scott Aaronson and Andrew Drucker, *"Advice Coins for Classical and Quantum Computation"*,
> `arXiv:1101.5355v1` (27 Jan 2011) / *ICALP 2011*, LNCS 6755:61–72 / `ECCC TR11-008`,
> §Open Problems, Problem (3):
> *"Given any degree-$d$ rational function $a(p)$ such that $0 \le a(p) \le 1$ for all
> $0 \le p \le 1$, does there exist a $d$-state (or at least $\operatorname{poly}(d)$-state) QFA
> $M$ such that $\Pr[M(\$_p) \text{ accepts}] = a(p)$?"*

## Main Results Formalized

For every finite-dimensional coin-flipping quantum finite automaton `M : CoinQFA w` on
`ℋ ≅ ℂ^{w+1}` (`Option (Fin w)`, with accepting state `none = |Acc⟩` and work space `Fin w`,
halting or non-halting):

1. **Theorem 1 (`qfa_zero_set_obstruction`):** If `M.acceptProb p₀ = 0` for some `p₀ ∈ (0, 1)`,
   then `M.acceptProb p = 0` for **all** `p ∈ [0, 1]`.
2. **Corollary 1 (`no_qfa_for_two_p_sub_one_sq`):** The degree-2 polynomial
   `a(p) = (2p - 1)^2` satisfies `0 ≤ a(p) ≤ 1` on `[0, 1]`, yet **no** finite-state QFA of any
   dimension `s = w + 1` satisfies `M.acceptProb p = (2p - 1)^2` for all `p ∈ [0, 1]`.
3. **Theorem 2 (`qfa_one_set_obstruction`):** Even for **non-halting** finite-dimensional QFAs,
   if `M.acceptProb p₀ = 1` for some `p₀ ∈ (0, 1)`, then `M.acceptProb p = 1` for **all**
   `p ∈ (0, 1)`.
4. **Corollary 2 (`no_qfa_for_four_p_one_sub_p`):** The degree-2 polynomial `a(p) = 4p(1 - p)`
   satisfies `0 ≤ a(p) ≤ 1` on `[0, 1]`, yet **no** finite-state QFA (even non-halting) achieves
   `M.acceptProb p = 4p(1 - p)` on `[0, 1]`.
5. **Sharpness (`sharpness_three_state_qfa`):** Explicit 3-state (`w = 2`) non-halting classical
   PFA/QFA realizing `a_M(p) = 1` for all `p ∈ (0, 1)` and `a_M(0) = a_M(1) = 0`.
-/

namespace OpenMath.AaronsonDrucker2011QfaRational

open Matrix Filter Topology
open scoped ComplexOrder

noncomputable section

/-! ### 1. Matrix Positivity, Kernel, Domination, and Compactness Helpers -/

section MatrixHelpers

lemma posSemidef_quadFormRe_nonneg {ι : Type*} [Fintype ι] [DecidableEq ι]
    {A : Matrix ι ι ℂ} (hA : A.PosSemidef) (v : ι → ℂ) :
    0 ≤ (star v ⬝ᵥ A.mulVec v).re := by
  have h := (Matrix.posSemidef_iff_dotProduct_mulVec.mp hA).2 v
  exact (Complex.le_def.mp h).1

lemma posSemidef_quadForm_im_zero {ι : Type*} [Fintype ι] [DecidableEq ι]
    {A : Matrix ι ι ℂ} (hA : A.PosSemidef) (v : ι → ℂ) :
    (star v ⬝ᵥ A.mulVec v).im = 0 := by
  have h := (Matrix.posSemidef_iff_dotProduct_mulVec.mp hA).2 v
  exact (Complex.le_def.mp h).2.symm

lemma posSemidef_diag_re_nonneg {ι : Type*} [Fintype ι] [DecidableEq ι]
    {A : Matrix ι ι ℂ} (hA : A.PosSemidef) (i : ι) : 0 ≤ (A i i).re := by
  have h := posSemidef_quadFormRe_nonneg hA (Pi.single i 1)
  have heq : star (Pi.single i (1 : ℂ)) ⬝ᵥ A.mulVec (Pi.single i 1) = A i i := by
    simp [dotProduct, Matrix.mulVec, Pi.single_apply]
  rwa [heq] at h

lemma posSemidef_trace_re_nonneg {ι : Type*} [Fintype ι] [DecidableEq ι]
    {A : Matrix ι ι ℂ} (hA : A.PosSemidef) : 0 ≤ A.trace.re := by
  rw [Matrix.trace, Complex.re_sum]
  exact Finset.sum_nonneg fun i _ => posSemidef_diag_re_nonneg hA i

lemma posSemidef_of_herm_quad {ι : Type*} [Fintype ι] [DecidableEq ι]
    {A : Matrix ι ι ℂ} (hH : A.IsHermitian)
    (hq : ∀ v : ι → ℂ, 0 ≤ (star v ⬝ᵥ A.mulVec v).re) : A.PosSemidef := by
  rw [Matrix.posSemidef_iff_dotProduct_mulVec]
  refine ⟨hH, fun v => ?_⟩
  have hstar : star (star v ⬝ᵥ A.mulVec v) = star v ⬝ᵥ A.mulVec v := by
    calc star (star v ⬝ᵥ A.mulVec v)
        = star (A.mulVec v) ⬝ᵥ star (star v) := by
          simp [dotProduct, star_sum, mul_comm]
      _ = (star v ᵥ* Aᴴ) ⬝ᵥ v := by rw [star_star, Matrix.star_mulVec]
      _ = (star v ᵥ* A) ⬝ᵥ v := by rw [hH]
      _ = star v ⬝ᵥ A.mulVec v := (Matrix.dotProduct_mulVec (star v) A v).symm
  have him : (star v ⬝ᵥ A.mulVec v).im = 0 := by
    have := congrArg Complex.im hstar
    simp only [Complex.star_def, Complex.conj_im] at this
    linarith
  exact Complex.le_def.mpr ⟨hq v, him.symm⟩

/-- Real scalar multiplication of a PSD matrix by `c ≥ 0` preserves PSD. -/
lemma posSemidef_smul_real {ι : Type*} [Fintype ι] [DecidableEq ι]
    {A : Matrix ι ι ℂ} (hA : A.PosSemidef) {c : ℝ} (hc : 0 ≤ c) :
    ((c : ℂ) • A).PosSemidef := by
  refine posSemidef_of_herm_quad ?_ ?_
  · ext i j
    have hji : star (A j i) = A i j := by
      simpa [Matrix.conjTranspose_apply] using congrFun (congrFun hA.isHermitian i) j
    simp only [Matrix.conjTranspose_apply, Matrix.smul_apply, smul_eq_mul, star_mul',
      Complex.star_def, Complex.conj_ofReal]
    rw [← Complex.star_def, hji, mul_comm]
  · intro v
    have heq : star v ⬝ᵥ ((c : ℂ) • A).mulVec v = (c : ℂ) * (star v ⬝ᵥ A.mulVec v) := by
      rw [Matrix.smul_mulVec, dotProduct_smul, smul_eq_mul]
    rw [heq, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
    exact mul_nonneg hc (posSemidef_quadFormRe_nonneg hA v)

variable {w : ℕ}

/-- Spectral quadratic-form formula: for Hermitian `A`, letting `U = A.eigenvectorUnitary` and
`y = U^* v`, `Re(v^* A v) = ∑_i λ_i ‖y_i‖^2`. -/
lemma hermitian_quadForm_spectral {A : Matrix (Fin w) (Fin w) ℂ} (hA : A.IsHermitian)
    (v : Fin w → ℂ) :
    let U : Matrix (Fin w) (Fin w) ℂ := (hA.eigenvectorUnitary : Matrix (Fin w) (Fin w) ℂ)
    let y : Fin w → ℂ := Uᴴ.mulVec v
    (star v ⬝ᵥ A.mulVec v).re = ∑ i : Fin w, hA.eigenvalues i * ‖y i‖ ^ 2 := by
  intro U y
  have hspec : A = U * Matrix.diagonal (RCLike.ofReal ∘ hA.eigenvalues) * Uᴴ := by
    simpa [U, Unitary.conjStarAlgAut_apply, Matrix.star_eq_conjTranspose] using hA.spectral_theorem
  have hquad : star v ⬝ᵥ A.mulVec v =
      star y ⬝ᵥ (Matrix.diagonal (RCLike.ofReal ∘ hA.eigenvalues)).mulVec y := by
    calc star v ⬝ᵥ A.mulVec v
        = star v ⬝ᵥ (U * (Matrix.diagonal (RCLike.ofReal ∘ hA.eigenvalues) * Uᴴ)).mulVec v := by
          conv_lhs => rw [hspec]
          rw [Matrix.mul_assoc]
      _ = star v ⬝ᵥ U.mulVec ((Matrix.diagonal (RCLike.ofReal ∘ hA.eigenvalues)).mulVec y) := by
          rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
      _ = (star v ᵥ* U) ⬝ᵥ (Matrix.diagonal (RCLike.ofReal ∘ hA.eigenvalues)).mulVec y := by
          rw [Matrix.dotProduct_mulVec]
      _ = star y ⬝ᵥ (Matrix.diagonal (RCLike.ofReal ∘ hA.eigenvalues)).mulVec y := by
          congr 1
          dsimp [y]
          rw [Matrix.star_mulVec, Matrix.conjTranspose_conjTranspose]
  rw [hquad]
  have hdiag : star y ⬝ᵥ (Matrix.diagonal (RCLike.ofReal ∘ hA.eigenvalues)).mulVec y =
      ∑ i : Fin w, (hA.eigenvalues i : ℂ) * (star (y i) * y i) := by
    simp only [dotProduct, Pi.star_apply, Matrix.mulVec_diagonal, Function.comp_apply,
      RCLike.ofReal_eq_complex_ofReal]
    refine Finset.sum_congr rfl fun i _ => by ring
  rw [hdiag, Complex.re_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hnorm : star (y i) * y i = ((‖y i‖ ^ 2 : ℝ) : ℂ) := by
    rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  rw [hnorm, ← Complex.ofReal_mul, Complex.ofReal_re]

/-- For PSD `A`, `A.mulVec v = 0 ↔ Re(v^* A v) = 0`. -/
lemma posSemidef_mulVec_eq_zero_iff {A : Matrix (Fin w) (Fin w) ℂ} (hA : A.PosSemidef)
    (v : Fin w → ℂ) : A.mulVec v = 0 ↔ (star v ⬝ᵥ A.mulVec v).re = 0 := by
  constructor
  · intro h; simp [h]
  · intro h0
    let U : Matrix (Fin w) (Fin w) ℂ := (hA.isHermitian.eigenvectorUnitary : Matrix (Fin w) (Fin w) ℂ)
    let y : Fin w → ℂ := Uᴴ.mulVec v
    have hsum := hermitian_quadForm_spectral hA.isHermitian v
    change (star v ⬝ᵥ A.mulVec v).re = ∑ i : Fin w, hA.isHermitian.eigenvalues i * ‖y i‖ ^ 2 at hsum
    rw [h0] at hsum
    have hterm0 : ∀ i : Fin w, hA.isHermitian.eigenvalues i * ‖y i‖ ^ 2 = 0 := by
      have hnn : ∀ i ∈ (Finset.univ : Finset (Fin w)),
          0 ≤ hA.isHermitian.eigenvalues i * ‖y i‖ ^ 2 := fun i _ =>
        mul_nonneg (hA.eigenvalues_nonneg i) (sq_nonneg _)
      exact fun i => (Finset.sum_eq_zero_iff_of_nonneg hnn).mp hsum.symm i (Finset.mem_univ i)
    have hDy0 : (Matrix.diagonal (RCLike.ofReal ∘ hA.isHermitian.eigenvalues)).mulVec y = 0 := by
      funext i
      simp only [Matrix.mulVec_diagonal, Pi.zero_apply, Function.comp_apply,
        RCLike.ofReal_eq_complex_ofReal]
      rcases mul_eq_zero.mp (hterm0 i) with hlam | hy
      · simp [hlam]
      · have hy0 : y i = 0 := norm_eq_zero.mp (sq_eq_zero_iff.mp hy)
        simp [hy0]
    have hspec : A = U * Matrix.diagonal (RCLike.ofReal ∘ hA.isHermitian.eigenvalues) * Uᴴ := by
      simpa [U, Unitary.conjStarAlgAut_apply, Matrix.star_eq_conjTranspose] using hA.isHermitian.spectral_theorem
    rw [hspec, Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
    change U.mulVec ((Matrix.diagonal (RCLike.ofReal ∘ hA.isHermitian.eigenvalues)).mulVec y) = 0
    rw [hDy0, Matrix.mulVec_zero]

/-- If `0 ≤ A ≤ B` (both PSD and `(B - A).PosSemidef`), then `ker B ≤ ker A`. -/
lemma ker_le_of_posSemidef_sub {A B : Matrix (Fin w) (Fin w) ℂ}
    (hA : A.PosSemidef) (hB : B.PosSemidef) (hsub : (B - A).PosSemidef) :
    LinearMap.ker B.mulVecLin ≤ LinearMap.ker A.mulVecLin := by
  intro v hv
  have hBv : B.mulVec v = 0 := hv
  have hB0 : (star v ⬝ᵥ B.mulVec v).re = 0 := (posSemidef_mulVec_eq_zero_iff hB v).mp hBv
  have hAnn : 0 ≤ (star v ⬝ᵥ A.mulVec v).re := posSemidef_quadFormRe_nonneg hA v
  have hSnn : 0 ≤ (star v ⬝ᵥ (B - A).mulVec v).re := posSemidef_quadFormRe_nonneg hsub v
  have hsplit : (star v ⬝ᵥ (B - A).mulVec v).re =
      (star v ⬝ᵥ B.mulVec v).re - (star v ⬝ᵥ A.mulVec v).re := by
    rw [Matrix.sub_mulVec, dotProduct_sub, Complex.sub_re]
  have hA0 : (star v ⬝ᵥ A.mulVec v).re = 0 := by linarith
  exact (posSemidef_mulVec_eq_zero_iff hA v).mpr hA0

/-- Upper bound `Re(v^* τ v) ≤ Re(tr τ) * ∑_i ‖v_i‖^2` for every PSD matrix `τ`. -/
lemma posSemidef_quadForm_le_trace_mul_norm_sq {τ : Matrix (Fin w) (Fin w) ℂ}
    (hτ : τ.PosSemidef) (v : Fin w → ℂ) :
    (star v ⬝ᵥ τ.mulVec v).re ≤ τ.trace.re * ∑ i : Fin w, ‖v i‖ ^ 2 := by
  let U : Matrix (Fin w) (Fin w) ℂ := (hτ.isHermitian.eigenvectorUnitary : Matrix (Fin w) (Fin w) ℂ)
  let y : Fin w → ℂ := Uᴴ.mulVec v
  have hspec := hermitian_quadForm_spectral hτ.isHermitian v
  change (star v ⬝ᵥ τ.mulVec v).re = ∑ i : Fin w, hτ.isHermitian.eigenvalues i * ‖y i‖ ^ 2 at hspec
  -- Trace equals sum of eigenvalues
  have htr : τ.trace.re = ∑ i : Fin w, hτ.isHermitian.eigenvalues i := by
    have htr_c : τ.trace = ∑ i : Fin w, (hτ.isHermitian.eigenvalues i : ℂ) := by
      have hsp : τ = U * Matrix.diagonal (RCLike.ofReal ∘ hτ.isHermitian.eigenvalues) * Uᴴ := by
        simpa [U, Unitary.conjStarAlgAut_apply, Matrix.star_eq_conjTranspose] using hτ.isHermitian.spectral_theorem
      have hUU : Uᴴ * U = 1 := by
        have := Unitary.coe_star_mul_self hτ.isHermitian.eigenvectorUnitary
        simpa [U, Matrix.star_eq_conjTranspose] using this
      calc τ.trace = (U * Matrix.diagonal (RCLike.ofReal ∘ hτ.isHermitian.eigenvalues) * Uᴴ).trace := by
            rw [← hsp]
        _ = (Uᴴ * (U * Matrix.diagonal (RCLike.ofReal ∘ hτ.isHermitian.eigenvalues))).trace :=
            Matrix.trace_mul_comm _ _
        _ = (Matrix.diagonal (RCLike.ofReal ∘ hτ.isHermitian.eigenvalues)).trace := by
            rw [← Matrix.mul_assoc, hUU, Matrix.one_mul]
        _ = ∑ i : Fin w, (hτ.isHermitian.eigenvalues i : ℂ) := by
            simp [Matrix.trace_diagonal]
    rw [htr_c, Complex.re_sum]
    simp
  -- Unitary `Uᴴ` preserves Euclidean norm squared `∑ ‖y i‖^2 = ∑ ‖v i‖^2`
  have hnorm_eq : ∑ i : Fin w, ‖y i‖ ^ 2 = ∑ i : Fin w, ‖v i‖ ^ 2 := by
    have hUU : U * Uᴴ = 1 := by
      have := Unitary.coe_mul_star_self hτ.isHermitian.eigenvectorUnitary
      simpa [U, Matrix.star_eq_conjTranspose] using this
    have hdot : star y ⬝ᵥ y = star v ⬝ᵥ v := by
      calc star y ⬝ᵥ y = (star v ᵥ* U) ⬝ᵥ Uᴴ.mulVec v := by
            dsimp [y]; rw [Matrix.star_mulVec, Matrix.conjTranspose_conjTranspose]
        _ = star v ⬝ᵥ (U * Uᴴ).mulVec v := by
            rw [← Matrix.dotProduct_mulVec, Matrix.mulVec_mulVec]
        _ = star v ⬝ᵥ v := by rw [hUU, Matrix.one_mulVec]
    have hre : ∀ z : Fin w → ℂ, (star z ⬝ᵥ z).re = ∑ i : Fin w, ‖z i‖ ^ 2 := fun z => by
      simp only [dotProduct, Pi.star_apply, Complex.re_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq, Complex.ofReal_re]
    rw [← hre y, ← hre v, hdot]
  rw [hspec, ← hnorm_eq, Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  have hle : hτ.isHermitian.eigenvalues i ≤ τ.trace.re := by
    rw [htr]
    exact Finset.single_le_sum (fun j _ => hτ.eigenvalues_nonneg j) (Finset.mem_univ i)
  exact mul_le_mul_of_nonneg_right hle (sq_nonneg _)

/-- **Finite-Dimensional Domination Lemma:** If `S, τ` are PSD on `ℂ^w` with `ker S ≤ ker τ`,
then there exists `c ≥ 0` such that `(c • S - τ).PosSemidef`. -/
lemma exists_posSemidef_smul_sub_of_ker_le {S τ : Matrix (Fin w) (Fin w) ℂ}
    (hS : S.PosSemidef) (hτ : τ.PosSemidef)
    (hker : LinearMap.ker S.mulVecLin ≤ LinearMap.ker τ.mulVecLin) :
    ∃ c : ℝ, 0 ≤ c ∧ ((c : ℂ) • S - τ).PosSemidef := by
  let U : Matrix (Fin w) (Fin w) ℂ := (hS.isHermitian.eigenvectorUnitary : Matrix (Fin w) (Fin w) ℂ)
  let lam : Fin w → ℝ := hS.isHermitian.eigenvalues
  let posIdx : Finset (Fin w) := Finset.univ.filter fun i => 0 < lam i
  by_cases hpos : posIdx.Nonempty
  · let lamMin : ℝ := posIdx.inf' hpos lam
    have hlamMin_pos : 0 < lamMin := by
      rw [Finset.lt_inf'_iff]
      intro i hi; exact (Finset.mem_filter.mp hi).2
    let c : ℝ := τ.trace.re / lamMin
    have hc_nn : 0 ≤ c := div_nonneg (posSemidef_trace_re_nonneg hτ) (le_of_lt hlamMin_pos)
    refine ⟨c, hc_nn, posSemidef_of_herm_quad ?_ ?_⟩
    · exact ((posSemidef_smul_real hS hc_nn).isHermitian).sub hτ.isHermitian
    · intro v
      rw [Matrix.sub_mulVec, dotProduct_sub, Complex.sub_re, Matrix.smul_mulVec, dotProduct_smul,
        smul_eq_mul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
      -- Decompose `v = v_pos + v_ker` in the eigenbasis `U` of `S`
      let y : Fin w → ℂ := Uᴴ.mulVec v
      let yPos : Fin w → ℂ := fun i => if 0 < lam i then y i else 0
      let yKer : Fin w → ℂ := fun i => if 0 < lam i then 0 else y i
      have hy_add : y = yPos + yKer := funext fun i => by dsimp [yPos, yKer]; split_ifs <;> simp
      let vPos : Fin w → ℂ := U.mulVec yPos
      let vKer : Fin w → ℂ := U.mulVec yKer
      have hUU : U * Uᴴ = 1 := by
        simpa [U, Matrix.star_eq_conjTranspose] using Unitary.coe_mul_star_self hS.isHermitian.eigenvectorUnitary
      have hUstarU : Uᴴ * U = 1 := by
        simpa [U, Matrix.star_eq_conjTranspose] using Unitary.coe_star_mul_self hS.isHermitian.eigenvectorUnitary
      have hv_add : v = vPos + vKer := by
        dsimp [vPos, vKer]
        rw [← Matrix.mulVec_add, ← hy_add]
        dsimp [y]; rw [Matrix.mulVec_mulVec, hUU, Matrix.one_mulVec]
      -- `vKer ∈ ker S ≤ ker τ`, so `τ.mulVec vKer = 0`
      have hvKer_kerS : S.mulVec vKer = 0 := by
        rw [posSemidef_mulVec_eq_zero_iff hS]
        have hsp := hermitian_quadForm_spectral hS.isHermitian vKer
        have hUy : Uᴴ.mulVec vKer = yKer := by
          dsimp [vKer]; rw [Matrix.mulVec_mulVec, hUstarU, Matrix.one_mulVec]
        change (star vKer ⬝ᵥ S.mulVec vKer).re = ∑ i : Fin w, lam i * ‖(Uᴴ.mulVec vKer) i‖ ^ 2 at hsp
        rw [hsp, hUy]
        apply Finset.sum_eq_zero
        intro i _
        by_cases hi : 0 < lam i
        · simp [yKer, hi]
        · have h0 : lam i = 0 := le_antisymm (not_lt.mp hi) (hS.eigenvalues_nonneg i)
          simp [h0]
      have hvKer_kerτ : τ.mulVec vKer = 0 := hker hvKer_kerS
      -- Therefore `v^* τ v = vPos^* τ vPos`
      have hτ_eq : star v ⬝ᵥ τ.mulVec v = star vPos ⬝ᵥ τ.mulVec vPos := by
        rw [hv_add, Matrix.mulVec_add, hvKer_kerτ, add_zero, star_add, add_dotProduct]
        have hcross : star vKer ⬝ᵥ τ.mulVec vPos = 0 := by
          have hstar : star (star vKer ⬝ᵥ τ.mulVec vPos) = star vPos ⬝ᵥ τ.mulVec vKer := by
            calc star (star vKer ⬝ᵥ τ.mulVec vPos)
                = star (τ.mulVec vPos) ⬝ᵥ star (star vKer) := by
                  simp [dotProduct, star_sum, mul_comm]
              _ = (star vPos ᵥ* τᴴ) ⬝ᵥ vKer := by rw [star_star, Matrix.star_mulVec]
              _ = star vPos ⬝ᵥ τ.mulVec vKer := by rw [hτ.isHermitian, ← Matrix.dotProduct_mulVec]
          rw [hvKer_kerτ, dotProduct_zero] at hstar
          exact star_eq_zero.mp hstar
        rw [hcross, add_zero]
      -- Norm of `vPos` equals `∑_{i ∈ posIdx} ‖y i‖^2`
      have hnorm_vPos : ∑ i : Fin w, ‖vPos i‖ ^ 2 = ∑ i ∈ posIdx, ‖y i‖ ^ 2 := by
        have hdot : star vPos ⬝ᵥ vPos = star yPos ⬝ᵥ yPos := by
          calc star vPos ⬝ᵥ vPos = (star yPos ᵥ* Uᴴ) ⬝ᵥ U.mulVec yPos := by
                dsimp [vPos]; rw [Matrix.star_mulVec]
            _ = star yPos ⬝ᵥ (Uᴴ * U).mulVec yPos := by
                rw [← Matrix.dotProduct_mulVec, Matrix.mulVec_mulVec]
            _ = star yPos ⬝ᵥ yPos := by rw [hUstarU, Matrix.one_mulVec]
        have hre : ∀ z : Fin w → ℂ, (star z ⬝ᵥ z).re = ∑ i : Fin w, ‖z i‖ ^ 2 := fun z => by
          simp only [dotProduct, Pi.star_apply, Complex.re_sum]
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq, Complex.ofReal_re]
        rw [← hre vPos, hdot, hre yPos, ← Finset.sum_filter_add_sum_filter_not Finset.univ (fun i => 0 < lam i)]
        have hzero : ∑ i ∈ Finset.univ.filter (fun i => ¬ 0 < lam i), ‖yPos i‖ ^ 2 = 0 := by
          apply Finset.sum_eq_zero; intro i hi
          have hni : ¬ 0 < lam i := (Finset.mem_filter.mp hi).2
          simp [yPos, hni]
        rw [hzero, add_zero]
        refine Finset.sum_congr rfl fun i hi => ?_
        have hpi : 0 < lam i := (Finset.mem_filter.mp hi).2
        simp [yPos, hpi]
      -- Lower bound on `v^* S v`: `lamMin * ∑_{i ∈ posIdx} ‖y i‖^2 ≤ Re(v^* S v)`
      have hS_ge : lamMin * ∑ i ∈ posIdx, ‖y i‖ ^ 2 ≤ (star v ⬝ᵥ S.mulVec v).re := by
        have hsp := hermitian_quadForm_spectral hS.isHermitian v
        change (star v ⬝ᵥ S.mulVec v).re = ∑ i : Fin w, lam i * ‖y i‖ ^ 2 at hsp
        rw [hsp, Finset.mul_sum]
        calc ∑ i ∈ posIdx, lamMin * ‖y i‖ ^ 2
            ≤ ∑ i ∈ posIdx, lam i * ‖y i‖ ^ 2 := Finset.sum_le_sum fun i hi =>
              mul_le_mul_of_nonneg_right (Finset.inf'_le lam hi) (sq_nonneg _)
          _ ≤ ∑ i : Fin w, lam i * ‖y i‖ ^ 2 :=
              Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
                (fun i _ _ => mul_nonneg (hS.eigenvalues_nonneg i) (sq_nonneg _))
      -- Upper bound on `v^* τ v`: `Re(v^* τ v) ≤ τ.trace.re * ∑_{i ∈ posIdx} ‖y i‖^2`
      have hτ_le : (star v ⬝ᵥ τ.mulVec v).re ≤ τ.trace.re * ∑ i ∈ posIdx, ‖y i‖ ^ 2 := by
        rw [hτ_eq, ← hnorm_vPos]
        exact posSemidef_quadForm_le_trace_mul_norm_sq hτ vPos
      have hmul : c * (lamMin * ∑ i ∈ posIdx, ‖y i‖ ^ 2) = τ.trace.re * ∑ i ∈ posIdx, ‖y i‖ ^ 2 := by
        dsimp [c]; field_simp [ne_of_gt hlamMin_pos]
      have hge2 : c * (lamMin * ∑ i ∈ posIdx, ‖y i‖ ^ 2) ≤ c * (star v ⬝ᵥ S.mulVec v).re :=
        mul_le_mul_of_nonneg_left hS_ge hc_nn
      linarith
  · -- All eigenvalues of `S` are `0` ⇒ `S = 0` ⇒ `τ = 0`, pick `c = 0`
    have hS0 : S = 0 := by
      have hall0 : ∀ i : Fin w, lam i = 0 := fun i => by
        by_contra hne
        exact hpos ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ i, lt_of_le_of_ne (hS.eigenvalues_nonneg i) (Ne.symm hne)⟩⟩
      have hsp := hS.isHermitian.spectral_theorem
      have hd0 : Matrix.diagonal (RCLike.ofReal ∘ hS.isHermitian.eigenvalues) =
          (0 : Matrix (Fin w) (Fin w) ℂ) := by
        ext i j; by_cases hij : i = j
        · subst hij; simp [Matrix.diagonal, Function.comp_apply, show hS.isHermitian.eigenvalues i = 0 from hall0 i]
        · simp [Matrix.diagonal, hij]
      rw [Unitary.conjStarAlgAut_apply, hd0, Matrix.mul_zero, Matrix.zero_mul] at hsp
      exact hsp
    have hτ0 : τ = 0 := by
      ext i j
      have hv : S.mulVec (Pi.single j 1) = 0 := by simp [hS0]
      have hτv : τ.mulVec (Pi.single j 1) = 0 := hker hv
      have := congrFun hτv i
      simpa [Matrix.mulVec, dotProduct, Pi.single_apply] using this
    exact ⟨0, le_rfl, by simp [hS0, hτ0, Matrix.PosSemidef.zero]⟩

/-- Entrywise bound for PSD matrices: `‖A i j‖ ≤ Re(A.trace)` for all `i, j`. -/
lemma posSemidef_entry_norm_le_trace {A : Matrix (Fin w) (Fin w) ℂ} (hA : A.PosSemidef)
    (i j : Fin w) : ‖A i j‖ ≤ A.trace.re := by
  by_cases hij : i = j
  · subst hij
    have him : (A i i).im = 0 := by
      have hii : star (A i i) = A i i := by
        simpa [Matrix.conjTranspose_apply] using congrFun (congrFun hA.isHermitian i) i
      have := congrArg Complex.im hii
      simp only [Complex.star_def, Complex.conj_im] at this; linarith
    have hre : 0 ≤ (A i i).re := posSemidef_diag_re_nonneg hA i
    have hnorm : ‖A i i‖ = (A i i).re := by
      rw [Complex.norm_def, Complex.normSq_apply, him, mul_zero, add_zero, Real.sqrt_mul_self hre]
    rw [hnorm, Matrix.trace, Complex.re_sum]
    exact Finset.single_le_sum (fun k _ => posSemidef_diag_re_nonneg hA k) (Finset.mem_univ i)
  · by_cases h0 : A i j = 0
    · rw [h0, norm_zero]; exact posSemidef_trace_re_nonneg hA
    · let α : ℂ := star (A i j) / (‖A i j‖ : ℂ)
      let v : Fin w → ℂ := Pi.single i 1 - α • Pi.single j 1
      have hq := posSemidef_quadFormRe_nonneg hA v
      have hnz : (‖A i j‖ : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (norm_ne_zero_iff.mpr h0)
      have hmul_c : A i j * star (A i j) = (‖A i j‖ : ℂ) ^ 2 := by
        rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq, Complex.ofReal_pow]
      have hα_star : star α = A i j / (‖A i j‖ : ℂ) := by
        change star (star (A i j) / (‖A i j‖ : ℂ)) = _
        rw [star_div₀, star_star, Complex.star_def, Complex.conj_ofReal]
      have hα_norm : star α * α = 1 := by
        rw [hα_star]; dsimp [α]
        field_simp [hnz]; exact hmul_c
      have hα_cross : α * A i j = (‖A i j‖ : ℂ) := by
        dsimp [α]; field_simp [hnz]; rw [mul_comm]; exact hmul_c
      have hji : A j i = star (A i j) := by
        have h := congrFun (congrFun hA.isHermitian j) i
        simpa [Matrix.conjTranspose_apply] using h.symm
      have hexpand : star v ⬝ᵥ A.mulVec v =
          A i i + A j j - 2 * (‖A i j‖ : ℂ) := by
        have hmul_v : A.mulVec v = (fun k => A k i - α * A k j) := by
          funext k
          change (A.mulVec (Pi.single i 1 - α • Pi.single j 1)) k = A k i - α * A k j
          rw [Matrix.mulVec_sub, Matrix.mulVec_smul, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
          have h1 : ∀ t : Fin w, A.mulVec (Pi.single t 1) k = A k t := fun t => by
            simp [Matrix.mulVec, dotProduct, Pi.single_apply]
          rw [h1 i, h1 j]
        rw [hmul_v]
        have hdot : star v ⬝ᵥ (fun k => A k i - α * A k j) =
            (A i i - α * A i j) - star α * (A j i - α * A j j) := by
          change (star (Pi.single i 1 - α • Pi.single j 1)) ⬝ᵥ (fun k => A k i - α * A k j) = _
          rw [star_sub, star_smul, sub_dotProduct, smul_dotProduct, smul_eq_mul]
          have h1 : ∀ (t : Fin w) (f : Fin w → ℂ), (star (Pi.single t (1 : ℂ))) ⬝ᵥ f = f t := fun t f => by
            simp [dotProduct, Pi.star_apply, Pi.single_apply]
          rw [h1 i, h1 j]
        rw [hdot, hji]
        have hterm2 : star α * star (A i j) = (‖A i j‖ : ℂ) := by
          have h := congrArg star hα_cross
          rw [star_mul'] at h
          have hre : star (‖A i j‖ : ℂ) = (‖A i j‖ : ℂ) := by
            rw [Complex.star_def, Complex.conj_ofReal]
          rw [hre] at h; exact h
        have hterm3 : star α * (α * A j j) = A j j := by
          rw [← mul_assoc, hα_norm, one_mul]
        rw [hα_cross]
        linear_combination -hterm2 + hterm3
      rw [hexpand] at hq
      have h2re : (2 * (‖A i j‖ : ℂ)).re = 2 * ‖A i j‖ := by
        simp [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im]
      rw [Complex.sub_re, Complex.add_re, h2re] at hq
      have hsum_diag : (A i i).re + (A j j).re ≤ A.trace.re := by
        rw [Matrix.trace, Complex.re_sum]
        have hsub : ({i, j} : Finset (Fin w)) ⊆ Finset.univ := Finset.subset_univ _
        have h1 := Finset.sum_le_sum_of_subset_of_nonneg hsub
          (fun k _ _ => posSemidef_diag_re_nonneg hA k)
        rwa [Finset.sum_pair hij] at h1
      have hnorm_nn : 0 ≤ ‖A i j‖ := norm_nonneg _
      linarith

/-- Every decreasing chain `K : ℕ → Submodule ℂ (Fin w → ℂ)` stabilizes at some finite `N₀`. -/
lemma antitone_submodule_stabilizes (K : ℕ → Submodule ℂ (Fin w → ℂ))
    (hanti : Antitone K) : ∃ N₀ : ℕ, ∀ N ≥ N₀, K N = K N₀ := by
  have hex : ∃ d : ℕ, ∃ N : ℕ, Module.finrank ℂ (K N) = d := ⟨_, 0, rfl⟩
  classical
  let dMin := Nat.find hex
  obtain ⟨N₀, hN₀⟩ := Nat.find_spec hex
  refine ⟨N₀, fun N hN => ?_⟩
  have hle : K N ≤ K N₀ := hanti hN
  have hdim_le : Module.finrank ℂ (K N) ≤ dMin := (Submodule.finrank_mono hle).trans_eq hN₀
  have hdim_ge : dMin ≤ Module.finrank ℂ (K N) := Nat.find_min' hex ⟨N, rfl⟩
  have hdim_eq : Module.finrank ℂ (K N) = Module.finrank ℂ (K N₀) := by omega
  exact Submodule.eq_of_le_of_finrank_eq hle hdim_eq

/-- Entry-projection continuity on `Matrix (Fin w) (Fin w) ℂ` (product topology). -/
private lemma continuous_matrix_entry (i j : Fin w) :
    Continuous (fun A : Matrix (Fin w) (Fin w) ℂ => A i j) :=
  (continuous_apply j).comp (continuous_apply i)

private lemma continuous_matrix_sum {α : Type} (s : Finset α)
    (f : α → Matrix (Fin w) (Fin w) ℂ → ℂ)
    (hf : ∀ a ∈ s, Continuous (f a)) : Continuous (fun A => ∑ a ∈ s, f a A) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using continuous_const
  | @insert a s ha ih =>
    have heq : (fun A => ∑ x ∈ insert a s, f x A) = fun A => f a A + ∑ x ∈ s, f x A :=
      funext fun A => Finset.sum_insert ha
    rw [heq]
    exact (hf a (Finset.mem_insert_self _ _)).add
      (ih fun x hx => hf x (Finset.mem_insert_of_mem hx))

/-- Compactness of `{A : Matrix (Fin w) (Fin w) ℂ | A.PosSemidef ∧ A.trace.re ≤ 1 ∧ K ≤ ker A}`
in the product topology via Tychonoff's theorem (`isCompact_univ_pi`) and closedness. -/
lemma isCompact_psd_trace_le_one (K : Submodule ℂ (Fin w → ℂ)) :
    IsCompact {A : Matrix (Fin w) (Fin w) ℂ |
      A.PosSemidef ∧ A.trace.re ≤ 1 ∧ K ≤ LinearMap.ker A.mulVecLin} := by
  have hClosed : IsClosed {A : Matrix (Fin w) (Fin w) ℂ |
      A.PosSemidef ∧ A.trace.re ≤ 1 ∧ K ≤ LinearMap.ker A.mulVecLin} := by
    have hHerm : IsClosed {A : Matrix (Fin w) (Fin w) ℂ | A.IsHermitian} := by
      have heq : {A : Matrix (Fin w) (Fin w) ℂ | A.IsHermitian} =
          ⋂ (i : Fin w) (j : Fin w), {A | star (A j i) = A i j} := by
        ext A
        simp only [Set.mem_ofPred_eq, Set.mem_iInter, Matrix.IsHermitian]
        constructor
        · intro h i j; exact congrFun (congrFun h i) j
        · intro h; ext i j; exact h i j
      rw [heq]
      exact isClosed_iInter fun i => isClosed_iInter fun j =>
        isClosed_eq (continuous_star.comp (continuous_matrix_entry j i)) (continuous_matrix_entry i j)
    have hQuad : IsClosed {A : Matrix (Fin w) (Fin w) ℂ |
        ∀ v : Fin w → ℂ, 0 ≤ (star v ⬝ᵥ A.mulVec v).re} := by
      have heq : {A : Matrix (Fin w) (Fin w) ℂ | ∀ v : Fin w → ℂ, 0 ≤ (star v ⬝ᵥ A.mulVec v).re} =
          ⋂ v : Fin w → ℂ, {A | 0 ≤ (star v ⬝ᵥ A.mulVec v).re} := by ext A; simp
      rw [heq]
      refine isClosed_iInter fun v => isClosed_le continuous_const ?_
      refine Complex.continuous_re.comp ?_
      change Continuous (fun A : Matrix (Fin w) (Fin w) ℂ => ∑ i : Fin w, star (v i) * ∑ j : Fin w, A i j * v j)
      exact continuous_matrix_sum Finset.univ _ fun i _ =>
        continuous_const.mul (continuous_matrix_sum Finset.univ _ fun j _ =>
          (continuous_matrix_entry i j).mul continuous_const)
    have hTr : IsClosed {A : Matrix (Fin w) (Fin w) ℂ | A.trace.re ≤ 1} := by
      refine isClosed_le (Complex.continuous_re.comp ?_) continuous_const
      change Continuous (fun A : Matrix (Fin w) (Fin w) ℂ => ∑ i : Fin w, A i i)
      exact continuous_matrix_sum Finset.univ _ fun i _ => continuous_matrix_entry i i
    have hKer : IsClosed {A : Matrix (Fin w) (Fin w) ℂ | K ≤ LinearMap.ker A.mulVecLin} := by
      have heq : {A : Matrix (Fin w) (Fin w) ℂ | K ≤ LinearMap.ker A.mulVecLin} =
          ⋂ (v : {v // v ∈ K}) (i : Fin w), {A | A.mulVec v.1 i = 0} := by
        ext A
        simp only [Set.mem_ofPred_eq, Set.mem_iInter, Subtype.forall, IsConcreteLE.le_iff,
          LinearMap.mem_ker, Matrix.mulVecLin_apply]
        constructor
        · intro h v hv i; exact congrFun (h hv) i
        · intro h v hv; funext i; exact h v hv i
      rw [heq]
      refine isClosed_iInter fun v => isClosed_iInter fun i => isClosed_eq ?_ continuous_const
      change Continuous (fun A : Matrix (Fin w) (Fin w) ℂ => ∑ j : Fin w, A i j * v.1 j)
      exact continuous_matrix_sum Finset.univ _ fun j _ =>
        (continuous_matrix_entry i j).mul continuous_const
    have hset : {A : Matrix (Fin w) (Fin w) ℂ |
        A.PosSemidef ∧ A.trace.re ≤ 1 ∧ K ≤ LinearMap.ker A.mulVecLin} =
        ({A | A.IsHermitian} ∩ {A | ∀ v, 0 ≤ (star v ⬝ᵥ A.mulVec v).re}) ∩
        ({A | A.trace.re ≤ 1} ∩ {A | K ≤ LinearMap.ker A.mulVecLin}) := by
      ext A; simp only [Set.mem_ofPred_eq, Set.mem_inter_iff]
      exact ⟨fun ⟨hA, htr, hk⟩ => ⟨⟨hA.isHermitian, posSemidef_quadFormRe_nonneg hA⟩, ⟨htr, hk⟩⟩,
             fun ⟨⟨hH, hq⟩, ⟨htr, hk⟩⟩ => ⟨posSemidef_of_herm_quad hH hq, htr, hk⟩⟩
    rw [hset]
    exact (hHerm.inter hQuad).inter (hTr.inter hKer)
  let box : Set (Matrix (Fin w) (Fin w) ℂ) :=
    Set.pi Set.univ fun _ => Set.pi Set.univ fun _ => Metric.closedBall (0 : ℂ) 1
  have hbox : IsCompact box :=
    isCompact_univ_pi fun _ => isCompact_univ_pi fun _ => isCompact_closedBall (0 : ℂ) 1
  refine hbox.of_isClosed_subset hClosed fun A ⟨hA, htr, _⟩ i _ j _ => ?_
  rw [Metric.mem_closedBall, dist_zero_right]
  exact (posSemidef_entry_norm_le_trace hA i j).trans htr

end MatrixHelpers

/-! ### 2. Coin-Flipping Quantum Finite Automaton Model (`qcoin13.tex` §§2–3) -/

/-- Projection onto the work subspace `ℋ_work = span{|Acc⟩}^⊥` (`Fin w`) from `Option (Fin w)`. -/
def projWork {w : ℕ} (A : Matrix (Option (Fin w)) (Option (Fin w)) ℂ) : Matrix (Fin w) (Fin w) ℂ :=
  fun i j => A (some i) (some j)

/-- Embedding of a work-space operator `σ` on `Fin w` into `Option (Fin w)` (`0` on `none`). -/
def embedWork {w : ℕ} (σ : Matrix (Fin w) (Fin w) ℂ) : Matrix (Option (Fin w)) (Option (Fin w)) ℂ
  | some i, some j => σ i j
  | _, _ => 0

/-- Accepting projector `Γ_Acc = |Acc⟩⟨Acc|` on `Option (Fin w)`. -/
def accProj (w : ℕ) : Matrix (Option (Fin w)) (Option (Fin w)) ℂ
  | none, none => 1
  | _, _ => 0

lemma projWork_posSemidef {w : ℕ} {A : Matrix (Option (Fin w)) (Option (Fin w)) ℂ}
    (hA : A.PosSemidef) : (projWork A).PosSemidef := by
  refine posSemidef_of_herm_quad ?_ ?_
  · ext i j
    simpa [projWork, Matrix.conjTranspose_apply] using congrFun (congrFun hA.isHermitian (some i)) (some j)
  · intro v
    let v' : Option (Fin w) → ℂ | none => 0 | some i => v i
    have h := posSemidef_quadFormRe_nonneg hA v'
    have heq : star v' ⬝ᵥ A.mulVec v' = star v ⬝ᵥ (projWork A).mulVec v := by
      simp [dotProduct, Matrix.mulVec, v', projWork, Fintype.sum_option]
    rwa [heq] at h

lemma embedWork_posSemidef {w : ℕ} {σ : Matrix (Fin w) (Fin w) ℂ}
    (hσ : σ.PosSemidef) : (embedWork σ).PosSemidef := by
  refine posSemidef_of_herm_quad ?_ ?_
  · ext i j
    cases i <;> cases j
    · simp [embedWork]
    · simp [embedWork]
    · simp [embedWork]
    · simpa [embedWork, Matrix.conjTranspose_apply] using congrFun (congrFun hσ.isHermitian _) _
  · intro v
    have h := posSemidef_quadFormRe_nonneg hσ (fun i => v (some i))
    have heq : star v ⬝ᵥ (embedWork σ).mulVec v =
        star (fun i => v (some i)) ⬝ᵥ σ.mulVec (fun i => v (some i)) := by
      simp [dotProduct, Matrix.mulVec, embedWork, Fintype.sum_option]
    rw [heq]; exact h

lemma trace_split_option {w : ℕ} (A : Matrix (Option (Fin w)) (Option (Fin w)) ℂ) :
    A.trace = A none none + (projWork A).trace := by
  simp [Matrix.trace, Fintype.sum_option, projWork]

lemma embedWork_trace {w : ℕ} (σ : Matrix (Fin w) (Fin w) ℂ) :
    (embedWork σ).trace = σ.trace := by
  simp [Matrix.trace, Fintype.sum_option, embedWork]

lemma projWork_accProj (w : ℕ) : projWork (accProj w) = 0 := rfl

lemma projWork_embedWork {w : ℕ} (σ : Matrix (Fin w) (Fin w) ℂ) :
    projWork (embedWork σ) = σ := rfl

/-- A finite-state coin-flipping quantum finite automaton `M` of state dimension `s = w + 1 ≥ 1`
(accepting state `none = |Acc⟩`, work space `Fin w`), following `qcoin13.tex` §§2–3:
- initial density operator `ρ₀ ⪰ 0` with `Tr(ρ₀) = 1`,
- two positive trace-preserving superoperators `E false, E true` that halt upon observing `|Acc⟩`
  and commute with the projective measurement `{Γ_Acc, I - Γ_Acc}`. -/
structure CoinQFA (w : ℕ) where
  ρ₀ : Matrix (Option (Fin w)) (Option (Fin w)) ℂ
  ρ₀_psd : ρ₀.PosSemidef
  ρ₀_trace : ρ₀.trace = 1
  E : Bool → (Matrix (Option (Fin w)) (Option (Fin w)) ℂ →ₗ[ℂ]
              Matrix (Option (Fin w)) (Option (Fin w)) ℂ)
  E_pos : ∀ b A, A.PosSemidef → (E b A).PosSemidef
  E_trace : ∀ b A, (E b A).trace = A.trace
  E_halt : ∀ b, E b (accProj w) = accProj w
  E_meas : ∀ b A, E b A = A none none • accProj w + E b (embedWork (projWork A))

namespace CoinQFA

variable {w : ℕ} (M : CoinQFA w)

/-- Convex mixture superoperator `E_p = p E_1 + (1 - p) E_0`. -/
def Ep (p : ℝ) : Matrix (Option (Fin w)) (Option (Fin w)) ℂ →ₗ[ℂ]
    Matrix (Option (Fin w)) (Option (Fin w)) ℂ :=
  (p : ℂ) • M.E true + ((1 - p : ℝ) : ℂ) • M.E false

/-- Induced trace-non-increasing positive map `F_b` on the work space `Fin w`. -/
def Fb (b : Bool) : Matrix (Fin w) (Fin w) ℂ →ₗ[ℂ] Matrix (Fin w) (Fin w) ℂ :=
  { toFun := fun σ => projWork (M.E b (embedWork σ))
    map_add' := fun σ₁ σ₂ => by
      have hadd : embedWork (σ₁ + σ₂) = embedWork σ₁ + embedWork σ₂ := by
        ext i j; cases i <;> cases j <;> simp [embedWork]
      rw [hadd, map_add]; rfl
    map_smul' := fun c σ => by
      have hsm : embedWork (c • σ) = c • embedWork σ := by
        ext i j; cases i <;> cases j <;> simp [embedWork]
      rw [hsm, map_smul]; rfl }

/-- Convex mixture work-space map `F_p = p F_1 + (1 - p) F_0`. -/
def Fp (p : ℝ) : Matrix (Fin w) (Fin w) ℂ →ₗ[ℂ] Matrix (Fin w) (Fin w) ℂ :=
  (p : ℂ) • M.Fb true + ((1 - p : ℝ) : ℂ) • M.Fb false

/-- Initial work-space sub-density operator `σ₀ = (I - Γ_Acc) ρ₀ (I - Γ_Acc)`. -/
def σ₀ : Matrix (Fin w) (Fin w) ℂ := projWork M.ρ₀

/-- Probability of having accepted by step `t` on a `p`-biased coin:
`a_{M, t}(p) = ⟨Acc | E_p^t(ρ₀) | Acc⟩`. -/
def acceptProbStep (p : ℝ) (t : ℕ) : ℝ :=
  (((M.Ep p)^[t] M.ρ₀) none none).re

/-- Asymptotic acceptance probability `a_M(p) = sup_t a_{M, t}(p) = lim_{t → ∞} a_{M, t}(p)`. -/
def acceptProb (p : ℝ) : ℝ :=
  ⨆ t : ℕ, M.acceptProbStep p t

lemma Fb_pos (b : Bool) {σ : Matrix (Fin w) (Fin w) ℂ} (hσ : σ.PosSemidef) :
    (M.Fb b σ).PosSemidef :=
  projWork_posSemidef (M.E_pos b _ (embedWork_posSemidef hσ))

lemma Fb_trace_le (b : Bool) {σ : Matrix (Fin w) (Fin w) ℂ} (hσ : σ.PosSemidef) :
    (M.Fb b σ).trace.re ≤ σ.trace.re := by
  have hEpsd : (M.E b (embedWork σ)).PosSemidef := M.E_pos b _ (embedWork_posSemidef hσ)
  have htr : (M.E b (embedWork σ)).trace = σ.trace := by
    rw [M.E_trace, embedWork_trace]
  have hsplit := trace_split_option (M.E b (embedWork σ))
  have hacc_nn : 0 ≤ ((M.E b (embedWork σ)) none none).re := by
    have h := posSemidef_quadFormRe_nonneg hEpsd (Pi.single none 1)
    have heq : star (Pi.single none (1 : ℂ)) ⬝ᵥ (M.E b (embedWork σ)).mulVec (Pi.single none 1) =
        M.E b (embedWork σ) none none := by
      simp [dotProduct, Matrix.mulVec, Pi.single_apply]
    rwa [heq] at h
  have hre := congrArg Complex.re (hsplit.symm.trans htr)
  simp only [Complex.add_re] at hre
  change (projWork (M.E b (embedWork σ))).trace.re ≤ σ.trace.re
  linarith

lemma Ep_pos {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1)
    {A : Matrix (Option (Fin w)) (Option (Fin w)) ℂ} (hA : A.PosSemidef) :
    (M.Ep p A).PosSemidef :=
  (posSemidef_smul_real (M.E_pos true A hA) hp0).add
    (posSemidef_smul_real (M.E_pos false A hA) (by linarith))

lemma Ep_trace (p : ℝ) (A : Matrix (Option (Fin w)) (Option (Fin w)) ℂ) :
    (M.Ep p A).trace = A.trace := by
  simp only [Ep, LinearMap.add_apply, LinearMap.smul_apply, Matrix.trace_add, Matrix.trace_smul,
    smul_eq_mul, M.E_trace]
  push_cast; ring

lemma Fp_pos {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1)
    {σ : Matrix (Fin w) (Fin w) ℂ} (hσ : σ.PosSemidef) :
    (M.Fp p σ).PosSemidef :=
  (posSemidef_smul_real (M.Fb_pos true hσ) hp0).add
    (posSemidef_smul_real (M.Fb_pos false hσ) (by linarith))

lemma Fp_trace_le {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1)
    {σ : Matrix (Fin w) (Fin w) ℂ} (hσ : σ.PosSemidef) :
    (M.Fp p σ).trace.re ≤ σ.trace.re := by
  simp only [Fp, LinearMap.add_apply, LinearMap.smul_apply, Matrix.trace_add, Matrix.trace_smul,
    smul_eq_mul, Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
    zero_mul, sub_zero]
  have h1 := M.Fb_trace_le true hσ
  have h0 := M.Fb_trace_le false hσ
  nlinarith

lemma Ep_iter_pos {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (t : ℕ) :
    ((M.Ep p)^[t] M.ρ₀).PosSemidef := by
  induction t with
  | zero => exact M.ρ₀_psd
  | succ t ih => rw [Function.iterate_succ_apply']; exact M.Ep_pos hp0 hp1 ih

lemma Ep_iter_trace (p : ℝ) (t : ℕ) : ((M.Ep p)^[t] M.ρ₀).trace = 1 := by
  induction t with
  | zero => exact M.ρ₀_trace
  | succ t ih => rw [Function.iterate_succ_apply', M.Ep_trace, ih]

lemma Fp_iter_pos {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1)
    {σ : Matrix (Fin w) (Fin w) ℂ} (hσ : σ.PosSemidef) (t : ℕ) :
    ((M.Fp p)^[t] σ).PosSemidef := by
  induction t with
  | zero => exact hσ
  | succ t ih => rw [Function.iterate_succ_apply']; exact M.Fp_pos hp0 hp1 ih

lemma projWork_Ep (p : ℝ) (A : Matrix (Option (Fin w)) (Option (Fin w)) ℂ) :
    projWork (M.Ep p A) = M.Fp p (projWork A) := by
  ext i j
  simp only [Ep, Fp, Fb, LinearMap.add_apply, LinearMap.smul_apply, LinearMap.coe_mk, AddHom.coe_mk,
    projWork, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
  rw [M.E_meas true A, M.E_meas false A]
  simp [accProj]

lemma projWork_Ep_iter (p : ℝ) (t : ℕ) :
    projWork ((M.Ep p)^[t] M.ρ₀) = (M.Fp p)^[t] M.σ₀ := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', M.projWork_Ep, ih]

/-- Key identity: `a_{M, t}(p) = 1 - Re(Tr(F_p^t(σ₀)))`. -/
lemma acceptProbStep_eq_one_sub_trace (p : ℝ) (t : ℕ) :
    M.acceptProbStep p t = 1 - ((M.Fp p)^[t] M.σ₀).trace.re := by
  unfold acceptProbStep
  have htr := M.Ep_iter_trace p t
  have hsp := trace_split_option ((M.Ep p)^[t] M.ρ₀)
  rw [htr, M.projWork_Ep_iter] at hsp
  have hre := congrArg Complex.re hsp
  simp only [Complex.one_re, Complex.add_re] at hre
  linarith

lemma acceptProbStep_monotone {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    Monotone (M.acceptProbStep p) := by
  refine monotone_nat_of_le_succ fun t => ?_
  rw [M.acceptProbStep_eq_one_sub_trace, M.acceptProbStep_eq_one_sub_trace,
    Function.iterate_succ_apply']
  have hσ0 : M.σ₀.PosSemidef := projWork_posSemidef M.ρ₀_psd
  have hle := M.Fp_trace_le hp0 hp1 (M.Fp_iter_pos hp0 hp1 hσ0 t)
  linarith

lemma acceptProbStep_bounds {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (t : ℕ) :
    0 ≤ M.acceptProbStep p t ∧ M.acceptProbStep p t ≤ 1 := by
  constructor
  · unfold acceptProbStep
    have h := posSemidef_quadFormRe_nonneg (M.Ep_iter_pos hp0 hp1 t) (Pi.single none 1)
    have heq : star (Pi.single none (1 : ℂ)) ⬝ᵥ ((M.Ep p)^[t] M.ρ₀).mulVec (Pi.single none 1) =
        ((M.Ep p)^[t] M.ρ₀) none none := by
      simp [dotProduct, Matrix.mulVec, Pi.single_apply]
    rwa [heq] at h
  · rw [M.acceptProbStep_eq_one_sub_trace]
    have hσ0 : M.σ₀.PosSemidef := projWork_posSemidef M.ρ₀_psd
    have hnn := posSemidef_trace_re_nonneg (M.Fp_iter_pos hp0 hp1 hσ0 t)
    linarith

lemma acceptProb_tendsto {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    Tendsto (M.acceptProbStep p) atTop (nhds (M.acceptProb p)) :=
  tendsto_atTop_ciSup (M.acceptProbStep_monotone hp0 hp1)
    ⟨1, by rintro _ ⟨t, rfl⟩; exact (M.acceptProbStep_bounds hp0 hp1 t).2⟩

lemma acceptProbStep_le_acceptProb {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (t : ℕ) :
    M.acceptProbStep p t ≤ M.acceptProb p :=
  le_ciSup ⟨1, by rintro _ ⟨k, rfl⟩; exact (M.acceptProbStep_bounds hp0 hp1 k).2⟩ t

lemma acceptProb_bounds {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    0 ≤ M.acceptProb p ∧ M.acceptProb p ≤ 1 := by
  constructor
  · exact (M.acceptProbStep_bounds hp0 hp1 0).1.trans (M.acceptProbStep_le_acceptProb hp0 hp1 0)
  · exact ciSup_le fun t => (M.acceptProbStep_bounds hp0 hp1 t).2

/-! ### 3. Theorem 1: Zero-Set Obstruction and Corollary 1 -/

/-- Apply the sequence of superoperators `E_{w_0}, …, E_{w_{t-1}}` to `A`. -/
def applyWord : ∀ {t : ℕ}, (Fin t → Bool) →
    Matrix (Option (Fin w)) (Option (Fin w)) ℂ → Matrix (Option (Fin w)) (Option (Fin w)) ℂ
  | 0, _, A => A
  | _ + 1, b, A => M.E (b 0) (applyWord (fun i => b i.succ) A)

/-- Number of `true` entries in a binary string `b : Fin t → Bool`. -/
def boolWeight {t : ℕ} (b : Fin t → Bool) : ℕ :=
  (Finset.univ.filter fun i : Fin t => b i = true).card

lemma applyWord_pos {t : ℕ} (b : Fin t → Bool)
    {A : Matrix (Option (Fin w)) (Option (Fin w)) ℂ} (hA : A.PosSemidef) :
    (M.applyWord b A).PosSemidef := by
  induction t with
  | zero => exact hA
  | succ t ih => exact M.E_pos (b 0) _ (ih (fun i => b i.succ))

/-- Multilinearity expansion of `(E_p)^[t] A` over all binary words `b : Fin t → Bool`. -/
lemma Ep_iter_expand (p : ℝ) (t : ℕ) (A : Matrix (Option (Fin w)) (Option (Fin w)) ℂ) :
    (M.Ep p)^[t] A =
      ∑ b : Fin t → Bool,
        ((p ^ boolWeight b * (1 - p) ^ (t - boolWeight b) : ℝ) : ℂ) • M.applyWord b A := by
  induction t with
  | zero =>
    have huniv : (Finset.univ : Finset (Fin 0 → Bool)) = {Fin.elim0} := by
      ext b; simp only [Finset.mem_univ, Finset.mem_singleton, true_iff]; funext i; exact Fin.elim0 i
    rw [huniv, Finset.sum_singleton]
    simp [applyWord, boolWeight]
  | succ t ih =>
    rw [Function.iterate_succ_apply', ih]
    simp only [Ep, LinearMap.add_apply, LinearMap.smul_apply, map_sum, map_smul]
    -- Bijection `Bool × (Fin t → Bool) ≃ (Fin (t + 1) → Bool)` via `Fin.cons`
    let e : Bool × (Fin t → Bool) ≃ (Fin (t + 1) → Bool) :=
      { toFun := fun q => Fin.cons q.1 q.2
        invFun := fun b => (b 0, fun i => b i.succ)
        left_inv := fun ⟨b0, bs⟩ => Prod.ext rfl (funext fun i => rfl)
        right_inv := fun b => funext fun i => by cases i using Fin.cases <;> rfl }
    rw [← Equiv.sum_comp e, Fintype.sum_prod_type]
    have hbool : (Finset.univ : Finset Bool) = {true, false} := by decide
    rw [hbool, Finset.sum_pair (by decide : true ≠ false)]
    simp only [smul_add, Finset.sum_add_distrib]
    apply congrArg₂ (· + ·)
    · refine Finset.sum_congr rfl fun bs _ => ?_
      have hw : boolWeight (e (true, bs)) = boolWeight bs + 1 := by
        unfold boolWeight
        have h1 : (Finset.univ.filter fun i : Fin (t + 1) => e (true, bs) i = true) =
            insert 0 ((Finset.univ.filter fun i : Fin t => bs i = true).image Fin.succ) := by
          ext i; cases i using Fin.cases <;> simp [e, Fin.succ_ne_zero]
        rw [h1, Finset.card_insert_of_notMem (by simp [Fin.succ_ne_zero]),
          Finset.card_image_of_injective _ (Fin.succ_injective _)]
      have hsub : t + 1 - (boolWeight bs + 1) = t - boolWeight bs := by omega
      have hsc : (((p ^ boolWeight bs * (1 - p) ^ (t - boolWeight bs) : ℝ) : ℂ) •
          ((p : ℂ) • M.E true (M.applyWord bs A))) =
          ((p ^ (boolWeight bs + 1) * (1 - p) ^ (t - boolWeight bs) : ℝ) : ℂ) •
            M.E true (M.applyWord bs A) := by
        rw [smul_smul]; congr 1; push_cast; rw [pow_succ]; ring
      rw [hw, hsub, hsc]
      rfl
    · refine Finset.sum_congr rfl fun bs _ => ?_
      have hw : boolWeight (e (false, bs)) = boolWeight bs := by
        unfold boolWeight
        have h1 : (Finset.univ.filter fun i : Fin (t + 1) => e (false, bs) i = true) =
            (Finset.univ.filter fun i : Fin t => bs i = true).image Fin.succ := by
          ext i; cases i using Fin.cases <;> simp [e]
        rw [h1, Finset.card_image_of_injective _ (Fin.succ_injective _)]
      have hle : boolWeight bs ≤ t := by
        calc boolWeight bs ≤ (Finset.univ : Finset (Fin t)).card := Finset.card_filter_le _ _
          _ = t := Fintype.card_fin t
      have hsub : t + 1 - boolWeight bs = (t - boolWeight bs) + 1 := by omega
      have hsc : (((p ^ boolWeight bs * (1 - p) ^ (t - boolWeight bs) : ℝ) : ℂ) •
          (((1 - p : ℝ) : ℂ) • M.E false (M.applyWord bs A))) =
          ((p ^ boolWeight bs * (1 - p) ^ ((t - boolWeight bs) + 1) : ℝ) : ℂ) •
            M.E false (M.applyWord bs A) := by
        rw [smul_smul]; congr 1; push_cast; rw [pow_succ]; ring
      rw [hw, hsub, hsc]
      rfl

/-- **Theorem 1 (`PROOF.md` — Zero-Set Obstruction):**
For every coin-flipping QFA `M` of any finite dimension `s = w + 1 ≥ 1`, if `a_M(p₀) = 0` for
some `p₀ ∈ (0, 1)`, then `a_M(p) = 0` for **all** `p ∈ [0, 1]`. -/
theorem qfa_zero_set_obstruction {p₀ : ℝ} (hp0 : 0 < p₀) (hp1 : p₀ < 1)
    (hzero : M.acceptProb p₀ = 0) :
    ∀ p ∈ Set.Icc (0 : ℝ) 1, M.acceptProb p = 0 := by
  -- Step 1: Every step `t` satisfies `a_{M, t}(p₀) = 0`
  have hstep0 : ∀ t : ℕ, M.acceptProbStep p₀ t = 0 := fun t =>
    le_antisymm ((M.acceptProbStep_le_acceptProb (le_of_lt hp0) (le_of_lt hp1) t).trans_eq hzero)
      (M.acceptProbStep_bounds (le_of_lt hp0) (le_of_lt hp1) t).1
  -- Step 2: Every individual word `b : Fin t → Bool` has `(applyWord b ρ₀ none none).re = 0`
  have hword0 : ∀ (t : ℕ) (b : Fin t → Bool), (M.applyWord b M.ρ₀ none none).re = 0 := by
    intro t b
    have hexp := M.Ep_iter_expand p₀ t M.ρ₀
    have hsum0 : ∑ b' : Fin t → Bool,
        p₀ ^ boolWeight b' * (1 - p₀) ^ (t - boolWeight b') * (M.applyWord b' M.ρ₀ none none).re = 0 := by
      have h := hstep0 t
      unfold acceptProbStep at h
      rw [hexp, Matrix.sum_apply, Complex.re_sum] at h
      have hre : ∀ (r : ℝ) (z : ℂ), ((r : ℂ) * z).re = r * z.re := fun r z => by
        rw [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im]; ring
      simpa only [Matrix.smul_apply, smul_eq_mul, hre] using h
    have hnn : ∀ b' ∈ (Finset.univ : Finset (Fin t → Bool)),
        0 ≤ p₀ ^ boolWeight b' * (1 - p₀) ^ (t - boolWeight b') * (M.applyWord b' M.ρ₀ none none).re := by
      intro b' _
      have hwpos : 0 ≤ p₀ ^ boolWeight b' * (1 - p₀) ^ (t - boolWeight b') := by
        have : 0 < 1 - p₀ := by linarith
        positivity
      have hdiag : 0 ≤ (M.applyWord b' M.ρ₀ none none).re := by
        have h := posSemidef_quadFormRe_nonneg (M.applyWord_pos b' M.ρ₀_psd) (Pi.single none 1)
        have heq : star (Pi.single none (1 : ℂ)) ⬝ᵥ (M.applyWord b' M.ρ₀).mulVec (Pi.single none 1) =
            M.applyWord b' M.ρ₀ none none := by
          simp [dotProduct, Matrix.mulVec, Pi.single_apply]
        rwa [heq] at h
      exact mul_nonneg hwpos hdiag
    have hb0 := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp hsum0 b (Finset.mem_univ b)
    have hwt_pos : 0 < p₀ ^ boolWeight b * (1 - p₀) ^ (t - boolWeight b) := by
      have : 0 < 1 - p₀ := by linarith
      positivity
    exact (mul_eq_zero.mp hb0).resolve_left (ne_of_gt hwt_pos)
  -- Step 3: For arbitrary `p ∈ [0, 1]`, `a_{M, t}(p) = 0` for all `t`, hence `a_M(p) = 0`
  intro p ⟨hp0', hp1'⟩
  have hstept : ∀ t : ℕ, M.acceptProbStep p t = 0 := by
    intro t
    unfold acceptProbStep
    rw [M.Ep_iter_expand p t M.ρ₀, Matrix.sum_apply, Complex.re_sum]
    apply Finset.sum_eq_zero
    intro b _
    have hre : ∀ (r : ℝ) (z : ℂ), ((r : ℂ) * z).re = r * z.re := fun r z => by
      rw [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im]; ring
    simp only [Matrix.smul_apply, smul_eq_mul, hre, hword0 t b, mul_zero]
  have hconst : Tendsto (M.acceptProbStep p) atTop (nhds 0) := by
    have hfun : M.acceptProbStep p = fun _ => (0 : ℝ) := funext hstept
    rw [hfun]; exact tendsto_const_nhds
  exact tendsto_nhds_unique (M.acceptProb_tendsto hp0' hp1') hconst

/-- **Corollary 1 (Disproof of Aaronson–Drucker Open Problem 3):**
The degree-2 polynomial `a(p) = (2p - 1)^2` satisfies `0 ≤ a(p) ≤ 1` on `[0, 1]`, yet **no**
finite-state QFA of any dimension `s = w + 1 ≥ 1` realizes `a(p) = (2p - 1)^2` on `[0, 1]`. -/
theorem no_qfa_for_two_p_sub_one_sq :
    (∀ p ∈ Set.Icc (0 : ℝ) 1, 0 ≤ (2 * p - 1) ^ 2 ∧ (2 * p - 1) ^ 2 ≤ 1) ∧
    ¬ ∃ (w : ℕ) (M : CoinQFA w), ∀ p ∈ Set.Icc (0 : ℝ) 1, M.acceptProb p = (2 * p - 1) ^ 2 := by
  constructor
  · intro p ⟨hp0, hp1⟩
    constructor
    · positivity
    · nlinarith
  · rintro ⟨w, M, hM⟩
    have hhalf : M.acceptProb (1 / 2) = 0 := by
      have := hM (1 / 2) ⟨by norm_num, by norm_num⟩
      linarith
    have h0 := M.qfa_zero_set_obstruction (by norm_num : (0 : ℝ) < 1 / 2) (by norm_num : (1 / 2 : ℝ) < 1)
      hhalf 0 ⟨le_rfl, by norm_num⟩
    have h1 := hM 0 ⟨le_rfl, by norm_num⟩
    linarith

/-! ### 4. Theorem 2: Interior `1`-Set Obstruction (Even for Non-Halting QFAs) and Corollary 2 -/

/-- **Theorem 2 (`PROOF.md` — Interior `1`-Set Obstruction):**
For every finite-dimensional coin-flipping QFA `M` (halting or non-halting), if `a_M(p₀) = 1` for
some `p₀ ∈ (0, 1)`, then `a_M(p) = 1` for **all** `p ∈ (0, 1)`. -/
theorem qfa_one_set_obstruction {p₀ : ℝ} (hp0 : 0 < p₀) (hp1 : p₀ < 1)
    (hone : M.acceptProb p₀ = 1) :
    ∀ p ∈ Set.Ioo (0 : ℝ) 1, M.acceptProb p = 1 := by
  have hσ0_psd : M.σ₀.PosSemidef := projWork_posSemidef M.ρ₀_psd
  have hFp0_psd : ∀ t : ℕ, ((M.Fp p₀)^[t] M.σ₀).PosSemidef := fun t =>
    M.Fp_iter_pos (le_of_lt hp0) (le_of_lt hp1) hσ0_psd t
  -- Step 1: Partial sums `S_N = ∑_{t ≤ N} F_{p₀}^t(σ₀)` and stabilizing kernel `K = ker S_{N₀}`
  let S_N : ℕ → Matrix (Fin w) (Fin w) ℂ := fun N => ∑ t ∈ Finset.range (N + 1), (M.Fp p₀)^[t] M.σ₀
  have hSN_psd : ∀ N : ℕ, (S_N N).PosSemidef := fun N => by
    induction N with
    | zero => simpa [S_N] using hσ0_psd
    | succ N ih => rw [show S_N (N + 1) = S_N N + (M.Fp p₀)^[N + 1] M.σ₀ from
        Finset.sum_range_succ _ _]; exact ih.add (hFp0_psd (N + 1))
  have hK_anti : Antitone (fun N => LinearMap.ker (S_N N).mulVecLin) := by
    refine antitone_nat_of_succ_le fun N => ?_
    have hsub : S_N (N + 1) - S_N N = (M.Fp p₀)^[N + 1] M.σ₀ := by
      simp [S_N, Finset.sum_range_succ]
    exact ker_le_of_posSemidef_sub (hSN_psd N) (hSN_psd (N + 1)) (hsub ▸ hFp0_psd (N + 1))
  obtain ⟨N₀, hN₀⟩ := antitone_submodule_stabilizes _ hK_anti
  let S := S_N N₀
  let K := LinearMap.ker S.mulVecLin
  have hS_psd : S.PosSemidef := hSN_psd N₀
  -- Every `F_{p₀}^t(σ₀)` satisfies `K ≤ ker (F_{p₀}^t(σ₀))`
  have hK_le_Fp0 : ∀ t : ℕ, K ≤ LinearMap.ker ((M.Fp p₀)^[t] M.σ₀).mulVecLin := by
    intro t
    have hKt : K = LinearMap.ker (S_N (max N₀ t)).mulVecLin := (hN₀ (max N₀ t) (le_max_left _ _)).symm
    rw [hKt]
    have hsub : (S_N (max N₀ t) - (M.Fp p₀)^[t] M.σ₀).PosSemidef := by
      have hmem : t ∈ Finset.range (max N₀ t + 1) :=
        Finset.mem_range.mpr (by omega)
      have hsplit : S_N (max N₀ t) - (M.Fp p₀)^[t] M.σ₀ =
          ∑ j ∈ (Finset.range (max N₀ t + 1)).erase t, (M.Fp p₀)^[j] M.σ₀ := by
        have hadd := Finset.add_sum_erase (Finset.range (max N₀ t + 1)) (fun j => (M.Fp p₀)^[j] M.σ₀) hmem
        dsimp [S_N]
        rw [← hadd, add_sub_cancel_left]
      rw [hsplit]
      exact Finset.sum_induction _ (fun A : Matrix (Fin w) (Fin w) ℂ => A.PosSemidef) (fun _ _ h1 h2 => h1.add h2)
        Matrix.PosSemidef.zero (fun j _ => hFp0_psd j)
    exact ker_le_of_posSemidef_sub (hFp0_psd t) (hSN_psd (max N₀ t)) hsub
  -- Equation (1): `Re(Tr(F_{p₀}^t(S))) → 0` as `t → ∞`
  have hTr0_σ0 : Tendsto (fun t => ((M.Fp p₀)^[t] M.σ₀).trace.re) atTop (nhds 0) := by
    have h1 := M.acceptProb_tendsto (le_of_lt hp0) (le_of_lt hp1)
    rw [hone] at h1
    have h2 : Tendsto (fun t => 1 - M.acceptProbStep p₀ t) atTop (nhds (1 - 1)) :=
      tendsto_const_nhds.sub h1
    simpa [M.acceptProbStep_eq_one_sub_trace] using h2
  have hTr0_S : Tendsto (fun t => ((M.Fp p₀)^[t] S).trace.re) atTop (nhds 0) := by
    have hlin : ∀ t : ℕ, ((M.Fp p₀)^[t] S).trace.re =
        ∑ j ∈ Finset.range (N₀ + 1), ((M.Fp p₀)^[t + j] M.σ₀).trace.re := by
      intro t
      have hiter_lin : ∀ k : ℕ, (M.Fp p₀)^[k] S =
          ∑ j ∈ Finset.range (N₀ + 1), (M.Fp p₀)^[k + j] M.σ₀ := by
        intro k
        induction k with
        | zero => simp [S, S_N]
        | succ k ih =>
          rw [Function.iterate_succ_apply', ih, map_sum]
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [← Function.iterate_succ_apply' (M.Fp p₀) (k + j) M.σ₀, show k + 1 + j = (k + j) + 1 by omega]
      rw [hiter_lin t, Matrix.trace_sum, Complex.re_sum]
    simp_rw [hlin]
    have hsum_gen : ∀ s : Finset ℕ,
        Tendsto (fun t => ∑ j ∈ s, ((M.Fp p₀)^[t + j] M.σ₀).trace.re) atTop (nhds 0) := by
      intro s; induction s using Finset.induction_on with
      | empty => simp
      | @insert a s ha ih =>
        simp_rw [Finset.sum_insert ha]
        simpa using (hTr0_σ0.comp (tendsto_add_atTop_nat a)).add ih
    exact hsum_gen (Finset.range (N₀ + 1))
  -- Step 2: Fix any `p ∈ (0, 1)` and dominate `F_p ≤ M_p • F_{p₀}` on PSD operators
  intro p ⟨hp0', hp1'⟩
  let Mp : ℝ := max (p / p₀) ((1 - p) / (1 - p₀))
  have hMp_pos : 0 < Mp := lt_of_lt_of_le (div_pos hp0' hp0) (le_max_left _ _)
  have hFp_le_Mp : ∀ {τ : Matrix (Fin w) (Fin w) ℂ}, τ.PosSemidef →
      ((Mp : ℂ) • M.Fp p₀ τ - M.Fp p τ).PosSemidef := by
    intro τ hτ
    have h1 : 0 ≤ Mp * p₀ - p := by
      have : p / p₀ ≤ Mp := le_max_left _ _
      have := (div_le_iff₀ hp0).mp this
      linarith
    have h2 : 0 ≤ Mp * (1 - p₀) - (1 - p) := by
      have : (1 - p) / (1 - p₀) ≤ Mp := le_max_right _ _
      have := (div_le_iff₀ (by linarith : 0 < 1 - p₀)).mp this
      linarith
    have heq : (Mp : ℂ) • M.Fp p₀ τ - M.Fp p τ =
        ((Mp * p₀ - p : ℝ) : ℂ) • M.Fb true τ + ((Mp * (1 - p₀) - (1 - p) : ℝ) : ℂ) • M.Fb false τ := by
      simp only [Fp, LinearMap.add_apply, LinearMap.smul_apply]
      ext i j; simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
      push_cast; ring
    rw [heq]
    exact (posSemidef_smul_real (M.Fb_pos true hτ) h1).add
      (posSemidef_smul_real (M.Fb_pos false hτ) h2)
  -- Step 3: `K ≤ ker (F_p^t σ₀)` for ALL `t ≥ 0`
  have hK_le_Fp : ∀ t : ℕ, K ≤ LinearMap.ker ((M.Fp p)^[t] M.σ₀).mulVecLin := by
    intro t
    induction t with
    | zero => exact hK_le_Fp0 0
    | succ t ih =>
      rw [Function.iterate_succ_apply']
      set τ := (M.Fp p)^[t] M.σ₀
      have hτ_psd : τ.PosSemidef := M.Fp_iter_pos (le_of_lt hp0') (le_of_lt hp1') hσ0_psd t
      obtain ⟨c, hc_nn, hc_sub⟩ := exists_posSemidef_smul_sub_of_ker_le hS_psd hτ_psd ih
      -- `0 ≤ F_p τ ≤ M_p • F_{p₀} τ ≤ (c * M_p) • F_{p₀} S`
      have hdom1 : ((Mp : ℂ) • M.Fp p₀ τ - M.Fp p τ).PosSemidef := hFp_le_Mp hτ_psd
      have hdom2 : ((c * Mp : ℝ) : ℂ) • M.Fp p₀ S - (Mp : ℂ) • M.Fp p₀ τ =
          (Mp : ℂ) • M.Fp p₀ ((c : ℂ) • S - τ) := by
        rw [map_sub, map_smul, smul_sub, smul_smul]; congr 2; push_cast; ring
      have hdom2_psd : (((c * Mp : ℝ) : ℂ) • M.Fp p₀ S - (Mp : ℂ) • M.Fp p₀ τ).PosSemidef := by
        rw [hdom2]
        exact posSemidef_smul_real (M.Fp_pos (le_of_lt hp0) (le_of_lt hp1) hc_sub) (le_of_lt hMp_pos)
      have hdom_tot : (((c * Mp : ℝ) : ℂ) • M.Fp p₀ S - M.Fp p τ).PosSemidef := by
        have hadd := hdom2_psd.add hdom1
        simpa [sub_add_sub_cancel] using hadd
      have hFpS_psd : (M.Fp p₀ S).PosSemidef := M.Fp_pos (le_of_lt hp0) (le_of_lt hp1) hS_psd
      have hK_FpS : K ≤ LinearMap.ker (M.Fp p₀ S).mulVecLin := by
        intro v hv
        have hexp : M.Fp p₀ S = ∑ j ∈ Finset.range (N₀ + 1), (M.Fp p₀)^[j + 1] M.σ₀ := by
          dsimp [S, S_N]; rw [map_sum]
          refine Finset.sum_congr rfl fun j _ => (Function.iterate_succ_apply' _ _ _).symm
        change (M.Fp p₀ S).mulVec v = 0
        rw [hexp, Matrix.sum_mulVec]
        exact Finset.sum_eq_zero fun j _ => hK_le_Fp0 (j + 1) hv
      have hker_le := ker_le_of_posSemidef_sub (M.Fp_pos (le_of_lt hp0') (le_of_lt hp1') hτ_psd)
        (posSemidef_smul_real hFpS_psd (mul_nonneg hc_nn (le_of_lt hMp_pos))) hdom_tot
      intro v hv
      apply hker_le
      change (((c * Mp : ℝ) : ℂ) • M.Fp p₀ S).mulVec v = 0
      have h0 : (M.Fp p₀ S).mulVec v = 0 := hK_FpS hv
      rw [Matrix.smul_mulVec, h0, smul_zero]
  -- Step 4: Suppose for contradiction `a_M(p) < 1`; let `r = 1 - a_M(p) > 0`
  by_contra hne1
  have hlt1 : M.acceptProb p < 1 := lt_of_le_of_ne (M.acceptProb_bounds (le_of_lt hp0') (le_of_lt hp1')).2 hne1
  let r : ℝ := 1 - M.acceptProb p
  have hr_pos : 0 < r := by dsimp [r]; linarith
  -- Cesàro averages `σBar T = (1 / (T + 1)) ∑_{t ≤ T} F_p^t σ₀`
  let σBar : ℕ → Matrix (Fin w) (Fin w) ℂ := fun T =>
    (((T + 1 : ℕ) : ℂ)⁻¹) • ∑ t ∈ Finset.range (T + 1), (M.Fp p)^[t] M.σ₀
  let C : Set (Matrix (Fin w) (Fin w) ℂ) :=
    {A | A.PosSemidef ∧ A.trace.re ≤ 1 ∧ K ≤ LinearMap.ker A.mulVecLin}
  have hσBar_mem : ∀ T : ℕ, σBar T ∈ C := by
    intro T
    have hsum_psd : (∑ t ∈ Finset.range (T + 1), (M.Fp p)^[t] M.σ₀).PosSemidef :=
      Finset.sum_induction _ (fun A : Matrix (Fin w) (Fin w) ℂ => A.PosSemidef) (fun _ _ h1 h2 => h1.add h2)
        Matrix.PosSemidef.zero (fun t _ => M.Fp_iter_pos (le_of_lt hp0') (le_of_lt hp1') hσ0_psd t)
    have hinv_nn : (0 : ℝ) ≤ ((T + 1 : ℕ) : ℝ)⁻¹ := by positivity
    have hpsd : (σBar T).PosSemidef := by
      simpa [σBar] using posSemidef_smul_real hsum_psd hinv_nn
    have htr_le : (σBar T).trace.re ≤ 1 := by
      have hterm_le : ∀ t : ℕ, ((M.Fp p)^[t] M.σ₀).trace.re ≤ 1 := fun t => by
        have := (M.acceptProbStep_bounds (le_of_lt hp0') (le_of_lt hp1') t).1
        rw [M.acceptProbStep_eq_one_sub_trace] at this; linarith
      have hre : (σBar T).trace.re =
          ((T + 1 : ℕ) : ℝ)⁻¹ * ∑ t ∈ Finset.range (T + 1), ((M.Fp p)^[t] M.σ₀).trace.re := by
        simp only [σBar, Matrix.trace_smul, Matrix.trace_sum, smul_eq_mul, Complex.mul_re,
          ← Complex.ofReal_natCast, ← Complex.ofReal_inv, Complex.ofReal_re, Complex.ofReal_im,
          zero_mul, sub_zero, Complex.re_sum]
      rw [hre]
      have hsum_le : ∑ t ∈ Finset.range (T + 1), ((M.Fp p)^[t] M.σ₀).trace.re ≤ ((T + 1 : ℕ) : ℝ) := by
        calc ∑ t ∈ Finset.range (T + 1), ((M.Fp p)^[t] M.σ₀).trace.re
            ≤ ∑ _t ∈ Finset.range (T + 1), (1 : ℝ) := Finset.sum_le_sum fun t _ => hterm_le t
          _ = ((T + 1 : ℕ) : ℝ) := by simp
      have hposT : (0 : ℝ) < ((T + 1 : ℕ) : ℝ) := by positivity
      calc ((T + 1 : ℕ) : ℝ)⁻¹ * ∑ t ∈ Finset.range (T + 1), ((M.Fp p)^[t] M.σ₀).trace.re
          ≤ ((T + 1 : ℕ) : ℝ)⁻¹ * ((T + 1 : ℕ) : ℝ) := mul_le_mul_of_nonneg_left hsum_le hinv_nn
        _ = 1 := inv_mul_cancel₀ (ne_of_gt hposT)
    have hker : K ≤ LinearMap.ker (σBar T).mulVecLin := by
      intro v hv
      change (σBar T).mulVec v = 0
      simp only [σBar, Matrix.smul_mulVec, Matrix.sum_mulVec]
      have hz : ∀ t ∈ Finset.range (T + 1), ((M.Fp p)^[t] M.σ₀).mulVec v = 0 := fun t _ => hK_le_Fp t hv
      rw [Finset.sum_eq_zero hz, smul_zero]
    exact ⟨hpsd, htr_le, hker⟩
  -- Every `σBar T` has `Re(Tr(σBar T)) ≥ r`
  have hσBar_tr_ge : ∀ T : ℕ, r ≤ (σBar T).trace.re := by
    intro T
    have hterm_ge : ∀ t : ℕ, r ≤ ((M.Fp p)^[t] M.σ₀).trace.re := fun t => by
      have h := M.acceptProbStep_le_acceptProb (le_of_lt hp0') (le_of_lt hp1') t
      rw [M.acceptProbStep_eq_one_sub_trace] at h; dsimp [r]; linarith
    have hre : (σBar T).trace.re =
        ((T + 1 : ℕ) : ℝ)⁻¹ * ∑ t ∈ Finset.range (T + 1), ((M.Fp p)^[t] M.σ₀).trace.re := by
      simp only [σBar, Matrix.trace_smul, Matrix.trace_sum, smul_eq_mul, Complex.mul_re,
        ← Complex.ofReal_natCast, ← Complex.ofReal_inv, Complex.ofReal_re, Complex.ofReal_im,
        zero_mul, sub_zero, Complex.re_sum]
    rw [hre]
    have hposT : (0 : ℝ) < ((T + 1 : ℕ) : ℝ) := by positivity
    have hsum_ge : ((T + 1 : ℕ) : ℝ) * r ≤ ∑ t ∈ Finset.range (T + 1), ((M.Fp p)^[t] M.σ₀).trace.re := by
      calc ((T + 1 : ℕ) : ℝ) * r = ∑ _t ∈ Finset.range (T + 1), r := by simp
        _ ≤ ∑ t ∈ Finset.range (T + 1), ((M.Fp p)^[t] M.σ₀).trace.re :=
            Finset.sum_le_sum fun t _ => hterm_ge t
    calc r = ((T + 1 : ℕ) : ℝ)⁻¹ * (((T + 1 : ℕ) : ℝ) * r) := by
          field_simp [ne_of_gt hposT]
      _ ≤ ((T + 1 : ℕ) : ℝ)⁻¹ * ∑ t ∈ Finset.range (T + 1), ((M.Fp p)^[t] M.σ₀).trace.re :=
          mul_le_mul_of_nonneg_left hsum_ge (by positivity)
  -- Extract convergent subsequence `σBar (φ k) → σ* ∈ C` by compactness of `C`
  have : FirstCountableTopology (Matrix (Fin w) (Fin w) ℂ) :=
    inferInstanceAs (FirstCountableTopology (Fin w → Fin w → ℂ))
  obtain ⟨σStar, hσStar_mem, φ, hφ_mono, hφ_lim⟩ :=
    (isCompact_psd_trace_le_one K).isSeqCompact hσBar_mem
  obtain ⟨hσStar_psd, _, hK_le_σStar⟩ := hσStar_mem
  -- `Re(Tr(σ*)) ≥ r > 0`
  have hσStar_tr_ge : r ≤ σStar.trace.re := by
    have hcont_tr : Continuous (fun A : Matrix (Fin w) (Fin w) ℂ => A.trace.re) := by
      refine Complex.continuous_re.comp ?_
      change Continuous (fun A : Matrix (Fin w) (Fin w) ℂ => ∑ i : Fin w, A i i)
      exact continuous_matrix_sum Finset.univ _ fun i _ => continuous_matrix_entry i i
    exact ge_of_tendsto (hcont_tr.continuousAt.tendsto.comp hφ_lim)
      (Eventually.of_forall fun k => hσBar_tr_ge (φ k))
  -- Fixed-point equation `F_p(σ*) = σ*` via entrywise telescoping `|(F_p(σBar T) - σBar T)_{ij}| ≤ 2 / (T + 1) → 0`
  have hFp_fix : M.Fp p σStar = σStar := by
    have hcont_Fp : Continuous (M.Fp p) := by
      refine continuous_pi fun i => continuous_pi fun j => ?_
      have hexp : (fun A : Matrix (Fin w) (Fin w) ℂ => M.Fp p A i j) =
          fun A => ∑ a : Fin w, ∑ b : Fin w, A a b * M.Fp p (Matrix.single a b 1) i j := by
        funext A
        have hA_eq : A = ∑ a : Fin w, ∑ b : Fin w, A a b • Matrix.single a b (1 : ℂ) := by
          ext x y
          simp [Matrix.sum_apply, Matrix.single, ite_and]
        conv_lhs => rw [hA_eq]
        simp only [map_sum, map_smul, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
      rw [hexp]
      exact continuous_matrix_sum Finset.univ _ fun a _ =>
        continuous_matrix_sum Finset.univ _ fun b _ =>
          (continuous_matrix_entry a b).mul continuous_const
    have hlim_diff : Tendsto (fun k => M.Fp p (σBar (φ k)) - σBar (φ k)) atTop (nhds (M.Fp p σStar - σStar)) :=
      (hcont_Fp.continuousAt.tendsto.comp hφ_lim).sub hφ_lim
    have htelescope : ∀ T : ℕ, M.Fp p (σBar T) - σBar T =
        (((T + 1 : ℕ) : ℂ)⁻¹) • ((M.Fp p)^[T + 1] M.σ₀ - M.σ₀) := by
      intro T
      have h1 : M.Fp p (∑ t ∈ Finset.range (T + 1), (M.Fp p)^[t] M.σ₀) -
          ∑ t ∈ Finset.range (T + 1), (M.Fp p)^[t] M.σ₀ = (M.Fp p)^[T + 1] M.σ₀ - M.σ₀ := by
        induction T with
        | zero => simp
        | succ k ih =>
          have hs : ∑ t ∈ Finset.range (k + 2), (M.Fp p)^[t] M.σ₀ =
              (∑ t ∈ Finset.range (k + 1), (M.Fp p)^[t] M.σ₀) + (M.Fp p)^[k + 1] M.σ₀ :=
            Finset.sum_range_succ _ (k + 1)
          rw [hs, map_add, Function.iterate_succ_apply' (M.Fp p) (k + 1) M.σ₀]
          have hsub : M.Fp p (∑ t ∈ Finset.range (k + 1), (M.Fp p)^[t] M.σ₀) + M.Fp p ((M.Fp p)^[k + 1] M.σ₀) -
              ((∑ t ∈ Finset.range (k + 1), (M.Fp p)^[t] M.σ₀) + (M.Fp p)^[k + 1] M.σ₀) =
              (M.Fp p (∑ t ∈ Finset.range (k + 1), (M.Fp p)^[t] M.σ₀) -
                ∑ t ∈ Finset.range (k + 1), (M.Fp p)^[t] M.σ₀) +
              (M.Fp p ((M.Fp p)^[k + 1] M.σ₀) - (M.Fp p)^[k + 1] M.σ₀) := by abel
          rw [hsub, ih]
          abel
      change M.Fp p ((((T + 1 : ℕ) : ℂ)⁻¹) • ∑ t ∈ Finset.range (T + 1), (M.Fp p)^[t] M.σ₀) -
          (((T + 1 : ℕ) : ℂ)⁻¹) • ∑ t ∈ Finset.range (T + 1), (M.Fp p)^[t] M.σ₀ = _
      rw [map_smul, ← smul_sub, h1]
    have hlim0 : Tendsto (fun k => M.Fp p (σBar (φ k)) - σBar (φ k)) atTop (nhds 0) := by
      refine tendsto_pi_nhds.mpr fun i => tendsto_pi_nhds.mpr fun j => ?_
      rw [Metric.tendsto_atTop]
      intro ε hε
      have hbd : ∀ t : ℕ, ‖((M.Fp p)^[t] M.σ₀) i j‖ ≤ 1 := fun t => by
        have htr1 : ((M.Fp p)^[t] M.σ₀).trace.re ≤ 1 := by
          have := (M.acceptProbStep_bounds (le_of_lt hp0') (le_of_lt hp1') t).1
          rw [M.acceptProbStep_eq_one_sub_trace] at this; linarith
        exact (posSemidef_entry_norm_le_trace
          (M.Fp_iter_pos (le_of_lt hp0') (le_of_lt hp1') hσ0_psd t) i j).trans htr1
      obtain ⟨N, hN⟩ := exists_nat_gt (2 / ε)
      refine ⟨N, fun k hk => ?_⟩
      change dist ((M.Fp p (σBar (φ k)) - σBar (φ k)) i j) 0 < ε
      rw [dist_zero_right, htelescope (φ k), Matrix.smul_apply, Matrix.sub_apply, smul_eq_mul,
        norm_mul, norm_inv, Complex.norm_natCast]
      have hsub_le : ‖((M.Fp p)^[φ k + 1] M.σ₀) i j - M.σ₀ i j‖ ≤ 2 := by
        calc ‖((M.Fp p)^[φ k + 1] M.σ₀) i j - M.σ₀ i j‖
            ≤ ‖((M.Fp p)^[φ k + 1] M.σ₀) i j‖ + ‖M.σ₀ i j‖ := norm_sub_le _ _
          _ ≤ 1 + 1 := add_le_add (hbd (φ k + 1)) (hbd 0)
          _ = 2 := by norm_num
      have hle2 : ((φ k + 1 : ℕ) : ℝ)⁻¹ * ‖((M.Fp p)^[φ k + 1] M.σ₀) i j - M.σ₀ i j‖ ≤
          2 / ((φ k + 1 : ℕ) : ℝ) := by
        rw [div_eq_inv_mul]; exact mul_le_mul_of_nonneg_left hsub_le (by positivity)
      have hφk : N ≤ φ k := hk.trans (hφ_mono.id_le k)
      have hlt : 2 / ((φ k + 1 : ℕ) : ℝ) < ε := by
        have hpos : (0 : ℝ) < ((φ k + 1 : ℕ) : ℝ) := by positivity
        rw [div_lt_iff₀ hpos]
        have h2 : 2 < ε * (N : ℝ) := by have := (div_lt_iff₀ hε).mp hN; linarith
        have h3 : (N : ℝ) ≤ ((φ k + 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : N ≤ φ k + 1)
        nlinarith
      exact lt_of_le_of_lt hle2 hlt
    exact sub_eq_zero.mp (tendsto_nhds_unique hlim_diff hlim0)
  -- Step 5: Trace preservation and kernel invariance on `ker σ*` for BOTH `F true` and `F false`
  have hFb_tr_eq : ∀ b : Bool, (M.Fb b σStar).trace.re = σStar.trace.re := by
    have htr_fix : σStar.trace.re =
        p * (M.Fb true σStar).trace.re + (1 - p) * (M.Fb false σStar).trace.re := by
      have h := congrArg (fun A => A.trace.re) hFp_fix.symm
      simpa [Fp, Matrix.trace_add, Matrix.trace_smul, smul_eq_mul, Complex.add_re, Complex.mul_re,
        Complex.ofReal_re, Complex.ofReal_im] using h
    have h1 := M.Fb_trace_le true hσStar_psd
    have h0 := M.Fb_trace_le false hσStar_psd
    intro b; cases b <;> nlinarith
  have hFb_ker_le : ∀ b : Bool,
      LinearMap.ker σStar.mulVecLin ≤ LinearMap.ker (M.Fb b σStar).mulVecLin := by
    intro b
    cases b
    · have hsub : (σStar - ((1 - p : ℝ) : ℂ) • M.Fb false σStar).PosSemidef := by
        have heq : σStar - ((1 - p : ℝ) : ℂ) • M.Fb false σStar = (p : ℂ) • M.Fb true σStar := by
          have h : (p : ℂ) • M.Fb true σStar + ((1 - p : ℝ) : ℂ) • M.Fb false σStar = σStar := hFp_fix
          exact sub_eq_of_eq_add h.symm
        rw [heq]
        exact posSemidef_smul_real (M.Fb_pos true hσStar_psd) (le_of_lt hp0')
      have hkl := ker_le_of_posSemidef_sub
        (posSemidef_smul_real (M.Fb_pos false hσStar_psd) (by linarith)) hσStar_psd hsub
      intro v hv
      have h1 : (((1 - p : ℝ) : ℂ) • M.Fb false σStar).mulVec v = 0 := hkl hv
      rw [Matrix.smul_mulVec] at h1
      have hnz : ((1 - p : ℝ) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (by linarith)
      exact (smul_eq_zero.mp h1).resolve_left hnz
    · have hsub : (σStar - (p : ℂ) • M.Fb true σStar).PosSemidef := by
        have heq : σStar - (p : ℂ) • M.Fb true σStar = ((1 - p : ℝ) : ℂ) • M.Fb false σStar := by
          have h : (p : ℂ) • M.Fb true σStar + ((1 - p : ℝ) : ℂ) • M.Fb false σStar = σStar := hFp_fix
          exact sub_eq_of_eq_add' h.symm
        rw [heq]
        exact posSemidef_smul_real (M.Fb_pos false hσStar_psd) (by linarith)
      have hkl := ker_le_of_posSemidef_sub
        (posSemidef_smul_real (M.Fb_pos true hσStar_psd) (le_of_lt hp0')) hσStar_psd hsub
      intro v hv
      have h1 : ((p : ℂ) • M.Fb true σStar).mulVec v = 0 := hkl hv
      rw [Matrix.smul_mulVec] at h1
      have hnz : (p : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (ne_of_gt hp0')
      exact (smul_eq_zero.mp h1).resolve_left hnz
  -- Dual-free invariance on ALL PSD `τ` with `ker σ* ≤ ker τ`!
  have hinv_Fp0 : ∀ {τ : Matrix (Fin w) (Fin w) ℂ}, τ.PosSemidef →
      LinearMap.ker σStar.mulVecLin ≤ LinearMap.ker τ.mulVecLin →
      (M.Fp p₀ τ).trace.re = τ.trace.re ∧
      LinearMap.ker σStar.mulVecLin ≤ LinearMap.ker (M.Fp p₀ τ).mulVecLin := by
    intro τ hτ hkerτ
    obtain ⟨c, hc_nn, hsub⟩ := exists_posSemidef_smul_sub_of_ker_le hσStar_psd hτ hkerτ
    have hFb_inv : ∀ b : Bool,
        (M.Fb b τ).trace.re = τ.trace.re ∧
        LinearMap.ker σStar.mulVecLin ≤ LinearMap.ker (M.Fb b τ).mulVecLin := by
      intro b
      have hle1 : (M.Fb b τ).trace.re ≤ τ.trace.re := M.Fb_trace_le b hτ
      have hle2 : (M.Fb b ((c : ℂ) • σStar - τ)).trace.re ≤ ((c : ℂ) • σStar - τ).trace.re :=
        M.Fb_trace_le b hsub
      have heq_sum : (M.Fb b ((c : ℂ) • σStar - τ)).trace.re =
          c * (M.Fb b σStar).trace.re - (M.Fb b τ).trace.re := by
        rw [map_sub, map_smul, Matrix.trace_sub, Matrix.trace_smul, smul_eq_mul,
          Complex.sub_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
      have heq_rhs : ((c : ℂ) • σStar - τ).trace.re = c * σStar.trace.re - τ.trace.re := by
        rw [Matrix.trace_sub, Matrix.trace_smul, smul_eq_mul,
          Complex.sub_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
      rw [heq_sum, heq_rhs, hFb_tr_eq b] at hle2
      have htr_eq : (M.Fb b τ).trace.re = τ.trace.re := by linarith
      have hdom : ((c : ℂ) • M.Fb b σStar - M.Fb b τ).PosSemidef := by
        have := M.Fb_pos b hsub
        rwa [map_sub, map_smul] at this
      have hkl := ker_le_of_posSemidef_sub (M.Fb_pos b hτ)
        (posSemidef_smul_real (M.Fb_pos b hσStar_psd) hc_nn) hdom
      refine ⟨htr_eq, fun v hv => hkl ?_⟩
      change ((c : ℂ) • M.Fb b σStar).mulVec v = 0
      have h0 : (M.Fb b σStar).mulVec v = 0 := hFb_ker_le b hv
      rw [Matrix.smul_mulVec, h0, smul_zero]
    constructor
    · simp only [Fp, LinearMap.add_apply, LinearMap.smul_apply, Matrix.trace_add, Matrix.trace_smul,
        smul_eq_mul, Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
        zero_mul, sub_zero, (hFb_inv true).1, (hFb_inv false).1]
      ring
    · intro v hv
      change (M.Fp p₀ τ).mulVec v = 0
      simp only [Fp, LinearMap.add_apply, LinearMap.smul_apply, Matrix.add_mulVec, Matrix.smul_mulVec]
      have ht : (M.Fb true τ).mulVec v = 0 := (hFb_inv true).2 hv
      have hf : (M.Fb false τ).mulVec v = 0 := (hFb_inv false).2 hv
      rw [ht, hf, smul_zero, smul_zero, add_zero]
  -- By induction on `t`, `Re(Tr(F_{p₀}^t σ*)) = Re(Tr(σ*)) ≥ r` for ALL `t ≥ 0`!
  have hFp0_const : ∀ t : ℕ,
      ((M.Fp p₀)^[t] σStar).trace.re = σStar.trace.re ∧
      LinearMap.ker σStar.mulVecLin ≤ LinearMap.ker ((M.Fp p₀)^[t] σStar).mulVecLin := by
    intro t
    induction t with
    | zero => exact ⟨rfl, le_rfl⟩
    | succ t ih =>
      rw [Function.iterate_succ_apply']
      have hstep := hinv_Fp0 (M.Fp_iter_pos (le_of_lt hp0) (le_of_lt hp1) hσStar_psd t) ih.2
      exact ⟨hstep.1.trans ih.1, hstep.2⟩
  -- Step 6: Since `K = ker S ≤ ker σ*`, dominate `σ* ≤ c S` and derive contradiction with (1)!
  obtain ⟨c, hc_nn, hdomS⟩ := exists_posSemidef_smul_sub_of_ker_le hS_psd hσStar_psd hK_le_σStar
  have hr_le_cS : ∀ t : ℕ, r ≤ c * ((M.Fp p₀)^[t] S).trace.re := by
    intro t
    have hiter_sub : (M.Fp p₀)^[t] ((c : ℂ) • S - σStar) =
        (c : ℂ) • (M.Fp p₀)^[t] S - (M.Fp p₀)^[t] σStar := by
      induction t with
      | zero => rfl
      | succ t ih =>
        rw [Function.iterate_succ_apply', Function.iterate_succ_apply', Function.iterate_succ_apply',
          ih, map_sub, map_smul]
    have hnn := posSemidef_trace_re_nonneg (M.Fp_iter_pos (le_of_lt hp0) (le_of_lt hp1) hdomS t)
    rw [hiter_sub, Matrix.trace_sub, Matrix.trace_smul, smul_eq_mul, Complex.sub_re,
      Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero, (hFp0_const t).1] at hnn
    linarith
  have hlim_cS : Tendsto (fun t => c * ((M.Fp p₀)^[t] S).trace.re) atTop (nhds 0) := by
    simpa using hTr0_S.const_mul c
  have hr_le0 : r ≤ 0 := ge_of_tendsto' hlim_cS hr_le_cS
  linarith

/-- **Corollary 2 (`PROOF.md`):** The degree-2 polynomial `a(p) = 4p(1 - p)` satisfies
`0 ≤ a(p) ≤ 1` on `[0, 1]`, yet **no** finite-state QFA (even non-halting) realizes
`a(p) = 4p(1 - p)` on `[0, 1]`. -/
theorem no_qfa_for_four_p_one_sub_p :
    (∀ p ∈ Set.Icc (0 : ℝ) 1, 0 ≤ 4 * p * (1 - p) ∧ 4 * p * (1 - p) ≤ 1) ∧
    ¬ ∃ (w : ℕ) (M : CoinQFA w), ∀ p ∈ Set.Icc (0 : ℝ) 1, M.acceptProb p = 4 * p * (1 - p) := by
  constructor
  · intro p ⟨hp0, hp1⟩
    constructor
    · nlinarith
    · nlinarith [sq_nonneg (2 * p - 1)]
  · rintro ⟨w, M, hM⟩
    have hhalf : M.acceptProb (1 / 2) = 1 := by
      have := hM (1 / 2) ⟨by norm_num, by norm_num⟩; linarith
    have hq := M.qfa_one_set_obstruction (by norm_num : (0 : ℝ) < 1 / 2)
      (by norm_num : (1 / 2 : ℝ) < 1) hhalf (1 / 4) ⟨by norm_num, by norm_num⟩
    have hq' := hM (1 / 4) ⟨by norm_num, by norm_num⟩
    linarith

/-! ### 5. Sharpness of `(0, 1)` in Theorem 2: Explicit 3-State Non-Halting PFA/QFA -/

/-- Explicit 3-state (`w = 2`) non-halting classical PFA embedded as a `CoinQFA 2`:
- Work states `0` (start) and `1` (saw first coin = `1`); accepting state `none`.
- On coin `0`: state `0 → 0` (wait for `1`), state `1 → Acc` (saw `1` then `0`, accept!).
- On coin `1`: state `0 → 1` (saw `1`), state `1 → 1` (wait for `0`).
Actually even simpler: 2 work states (`0` = "haven't seen 1 yet", `1` = "saw 1, haven't seen 0 yet"):
starting at work state `0`, accepts iff the coin stream contains `1` followed later by `0`!
- For `p = 0`: always stays in `0` ⇒ `a_M(0) = 0`.
- For `p = 1`: moves `0 → 1` and stays in `1` forever ⇒ `a_M(1) = 0`.
- For `p ∈ (0, 1)`: probability of not having accepted after `t` steps is `(1-p)^t + p*(p^t - (1-p)^t)/(p - (1-p))`
  (bounded above by `(t + 1) * (max p (1 - p))^t → 0`), so `a_M(p) = 1`! -/
def sharpnessQFA : CoinQFA 2 where
  ρ₀ := Matrix.single (some 0) (some 0) 1
  ρ₀_psd := by
    refine posSemidef_of_herm_quad ?_ ?_
    · ext i j; simp only [Matrix.conjTranspose_apply, Matrix.single_apply, and_comm]
      split_ifs <;> simp
    · intro v
      have heq : star v ⬝ᵥ (Matrix.single (some 0) (some 0) (1 : ℂ)).mulVec v =
          star (v (some 0)) * v (some 0) := by
        simp [dotProduct, Matrix.mulVec, Matrix.single, Fintype.sum_option, Fin.sum_univ_two]
      rw [heq, Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq,
        Complex.ofReal_re]
      positivity
  ρ₀_trace := by simp [Matrix.trace, Matrix.single]
  E := fun b =>
    if b then
      -- Coin `1`: `none ↦ none`, `some 0 ↦ some 1`, `some 1 ↦ some 1`
      { toFun := fun A =>
          A none none • accProj 2 +
          (A (some 0) (some 0) + A (some 1) (some 1)) • Matrix.single (some 1) (some 1) 1
        map_add' := fun A B => by ext i j; simp [add_smul]; ring
        map_smul' := fun c A => by
          ext i j
          cases i with
          | none => cases j <;> simp [accProj, Matrix.single]
          | some a => cases j with
            | none => simp [accProj, Matrix.single]
            | some b => fin_cases a <;> fin_cases b <;> (simp [accProj, Matrix.single]; try ring) }
    else
      -- Coin `0`: `none ↦ none`, `some 0 ↦ some 0`, `some 1 ↦ none`
      { toFun := fun A =>
          (A none none + A (some 1) (some 1)) • accProj 2 +
          A (some 0) (some 0) • Matrix.single (some 0) (some 0) 1
        map_add' := fun A B => by ext i j; simp [add_smul]; ring
        map_smul' := fun c A => by
          ext i j
          cases i with
          | none => cases j <;> (simp [accProj, Matrix.single]; try ring)
          | some a => cases j <;> simp [accProj, Matrix.single] }
  E_pos := fun b A hA => by
    have hdiag : ∀ x : Option (Fin 2), 0 ≤ (A x x).re ∧ (A x x).im = 0 := fun x => by
      have h1 := posSemidef_quadFormRe_nonneg hA (Pi.single x 1)
      have h2 := posSemidef_quadForm_im_zero hA (Pi.single x 1)
      have heq : star (Pi.single x (1 : ℂ)) ⬝ᵥ A.mulVec (Pi.single x 1) = A x x := by
        simp [dotProduct, Matrix.mulVec, Pi.single_apply]
      rw [heq] at h1 h2
      exact ⟨h1, h2⟩
    have hsingle_psd : ∀ x : Option (Fin 2), (Matrix.single x x (1 : ℂ)).PosSemidef := fun x => by
      refine posSemidef_of_herm_quad ?_ ?_
      · ext i j; simp only [Matrix.conjTranspose_apply, Matrix.single_apply, and_comm]
        split_ifs <;> simp
      · intro v
        have heq : star v ⬝ᵥ (Matrix.single x x (1 : ℂ)).mulVec v = star (v x) * v x := by
          rcases x with _ | i
          · simp [dotProduct, Matrix.mulVec, Matrix.single, Fintype.sum_option]
          · fin_cases i <;> simp [dotProduct, Matrix.mulVec, Matrix.single, Fintype.sum_option, Fin.sum_univ_two]
        rw [heq, Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq,
          Complex.ofReal_re]
        positivity
    have hacc_eq : accProj 2 = Matrix.single none none 1 := by
      ext i j; cases i <;> cases j <;> simp [accProj, Matrix.single]
    have hreal : ∀ z : ℂ, z.im = 0 → z = (z.re : ℂ) := fun z hz => Complex.ext rfl (by simp [hz])
    have hn_eq := hreal (A none none) (hdiag none).2
    have h0_eq := hreal (A (some 0) (some 0)) (hdiag (some 0)).2
    have h1_eq := hreal (A (some 1) (some 1)) (hdiag (some 1)).2
    cases b with
    | false =>
      change ((A none none + A (some 1) (some 1)) • accProj 2 +
        A (some 0) (some 0) • Matrix.single (some 0) (some 0) 1).PosSemidef
      rw [hacc_eq, hn_eq, h1_eq, h0_eq, ← Complex.ofReal_add]
      exact (posSemidef_smul_real (hsingle_psd none) (add_nonneg (hdiag none).1 (hdiag (some 1)).1)).add
        (posSemidef_smul_real (hsingle_psd (some 0)) (hdiag (some 0)).1)
    | true =>
      change (A none none • accProj 2 +
        (A (some 0) (some 0) + A (some 1) (some 1)) • Matrix.single (some 1) (some 1) 1).PosSemidef
      rw [hacc_eq, hn_eq, h1_eq, h0_eq, ← Complex.ofReal_add]
      exact (posSemidef_smul_real (hsingle_psd none) (hdiag none).1).add
        (posSemidef_smul_real (hsingle_psd (some 1)) (add_nonneg (hdiag (some 0)).1 (hdiag (some 1)).1))
  E_trace := fun b A => by
    cases b with
    | false => simp [Matrix.trace, Fintype.sum_option, Fin.sum_univ_two, accProj, Matrix.single]; ring
    | true => simp [Matrix.trace, Fintype.sum_option, Fin.sum_univ_two, accProj, Matrix.single]
  E_halt := fun b => by
    cases b <;> ext i j <;> cases i <;> cases j <;> simp [accProj, Matrix.single]
  E_meas := fun b A => by
    cases b <;> ext i j <;> cases i <;> cases j <;> simp [accProj, Matrix.single, embedWork, projWork]

/-- **Sharpness of the Open Interval `(0, 1)` in Theorem 2:**
`sharpnessQFA` (3 states, non-halting) satisfies `a_M(0) = 0`, `a_M(1) = 0`, and
`a_M(p) = 1` for every `p ∈ (0, 1)`. -/
theorem sharpness_three_state_qfa :
    sharpnessQFA.acceptProb 0 = 0 ∧
    sharpnessQFA.acceptProb 1 = 0 ∧
    ∀ p ∈ Set.Ioo (0 : ℝ) 1, sharpnessQFA.acceptProb p = 1 := by
  -- Closed-form diagonal work-state entries `(u_t, v_t)` of `F_p^t σ₀`:
  -- `u_{t+1} = (1 - p) u_t`, `v_{t+1} = p (u_t + v_t)`, starting from `(u_0, v_0) = (1, 0)`!
  have hdiag_step : ∀ (p : ℝ) (t : ℕ),
      (((sharpnessQFA.Fp p)^[t] sharpnessQFA.σ₀) 0 0).re = (1 - p) ^ t ∧
      (((sharpnessQFA.Fp p)^[t] sharpnessQFA.σ₀) 1 1).re =
        ∑ k ∈ Finset.range t, p ^ (t - k) * (1 - p) ^ k := by
    intro p t
    induction t with
    | zero =>
      simp [sharpnessQFA, σ₀, projWork, Matrix.single]
    | succ t ih =>
      rw [Function.iterate_succ_apply']
      have hFp_00 : ∀ σ : Matrix (Fin 2) (Fin 2) ℂ,
          (sharpnessQFA.Fp p σ 0 0).re = (1 - p) * (σ 0 0).re := fun σ => by
        simp [Fp, Fb, sharpnessQFA, projWork, embedWork, accProj, Matrix.single,
          Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im]
      have hFp_11 : ∀ σ : Matrix (Fin 2) (Fin 2) ℂ,
          (sharpnessQFA.Fp p σ 1 1).re = p * ((σ 0 0).re + (σ 1 1).re) := fun σ => by
        simp [Fp, Fb, sharpnessQFA, projWork, embedWork, accProj, Matrix.single,
          Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im]; ring
      constructor
      · rw [hFp_00, ih.1, pow_succ]; ring
      · rw [hFp_11, ih.1, ih.2, Finset.sum_range_succ, mul_add, Finset.mul_sum]
        rw [Nat.add_sub_cancel_left, pow_one, add_comm]
        congr 1
        refine Finset.sum_congr rfl fun k hk => ?_
        have hkt : k < t := Finset.mem_range.mp hk
        have hsub : t + 1 - k = (t - k) + 1 := by omega
        rw [hsub, pow_succ]; ring
  have htr_formula : ∀ (p : ℝ) (t : ℕ),
      ((sharpnessQFA.Fp p)^[t] sharpnessQFA.σ₀).trace.re =
        (1 - p) ^ t + ∑ k ∈ Finset.range t, p ^ (t - k) * (1 - p) ^ k := fun p t => by
    rw [Matrix.trace, Fin.sum_univ_two, Matrix.diag_apply, Matrix.diag_apply, Complex.add_re,
      (hdiag_step p t).1, (hdiag_step p t).2]
  refine ⟨?_, ?_, ?_⟩
  · -- `p = 0`: trace is `1 + 0 = 1` at every step, so `acceptProbStep 0 t = 0`
    have h0 : ∀ t : ℕ, sharpnessQFA.acceptProbStep 0 t = 0 := fun t => by
      rw [sharpnessQFA.acceptProbStep_eq_one_sub_trace, htr_formula]
      have hsum0 : ∑ k ∈ Finset.range t, (0 : ℝ) ^ (t - k) * (1 - 0) ^ k = 0 :=
        Finset.sum_eq_zero fun k hk => by
          have : t - k ≠ 0 := by have := Finset.mem_range.mp hk; omega
          simp [zero_pow this]
      rw [hsum0]; simp
    have hc : Tendsto (sharpnessQFA.acceptProbStep 0) atTop (nhds 0) := by
      have hf : sharpnessQFA.acceptProbStep 0 = fun _ => (0 : ℝ) := funext h0
      rw [hf]; exact tendsto_const_nhds
    exact tendsto_nhds_unique (sharpnessQFA.acceptProb_tendsto le_rfl (by norm_num)) hc
  · -- `p = 1`: trace is `0^t + (if t=0 then 0 else 1) = 1` at every step, so `acceptProbStep 1 t = 0`
    have h1 : ∀ t : ℕ, sharpnessQFA.acceptProbStep 1 t = 0 := fun t => by
      rw [sharpnessQFA.acceptProbStep_eq_one_sub_trace, htr_formula]
      cases t with
      | zero => simp
      | succ t =>
        rw [sub_self, zero_pow (Nat.succ_ne_zero t), zero_add, Finset.sum_range_succ']
        have hrest : ∑ k ∈ Finset.range t, (1 : ℝ) ^ (t + 1 - (k + 1)) * (0 : ℝ) ^ (k + 1) = 0 :=
          Finset.sum_eq_zero fun k _ => by simp [zero_pow (Nat.succ_ne_zero k)]
        rw [hrest]; simp
    have hc : Tendsto (sharpnessQFA.acceptProbStep 1) atTop (nhds 0) := by
      have hf : sharpnessQFA.acceptProbStep 1 = fun _ => (0 : ℝ) := funext h1
      rw [hf]; exact tendsto_const_nhds
    exact tendsto_nhds_unique (sharpnessQFA.acceptProb_tendsto (by norm_num) le_rfl) hc
  · -- `p ∈ (0, 1)`: trace `≤ (t + 1) * q^t → 0` where `q = max p (1 - p) < 1`, so `acceptProb p = 1`
    intro p ⟨hp0, hp1⟩
    let q : ℝ := max p (1 - p)
    have hq_nn : 0 ≤ q := le_trans (le_of_lt hp0) (le_max_left _ _)
    have hq_lt1 : q < 1 := max_lt hp1 (by linarith)
    have htr_le : ∀ t : ℕ, ((sharpnessQFA.Fp p)^[t] sharpnessQFA.σ₀).trace.re ≤ ((t + 1 : ℕ) : ℝ) * q ^ t := by
      intro t
      rw [htr_formula]
      have h1 : (1 - p) ^ t ≤ q ^ t := pow_le_pow_left₀ (by linarith) (le_max_right _ _) t
      have h2 : ∑ k ∈ Finset.range t, p ^ (t - k) * (1 - p) ^ k ≤ (t : ℝ) * q ^ t := by
        calc ∑ k ∈ Finset.range t, p ^ (t - k) * (1 - p) ^ k
            ≤ ∑ k ∈ Finset.range t, q ^ (t - k) * q ^ k := Finset.sum_le_sum fun k _ =>
              mul_le_mul (pow_le_pow_left₀ (le_of_lt hp0) (le_max_left _ _) _)
                (pow_le_pow_left₀ (by linarith) (le_max_right _ _) _) (by positivity) (by positivity)
          _ = ∑ _k ∈ Finset.range t, q ^ t := Finset.sum_congr rfl fun k hk => by
              rw [← pow_add, Nat.sub_add_cancel (le_of_lt (Finset.mem_range.mp hk))]
          _ = (t : ℝ) * q ^ t := by simp
      push_cast; linarith
    -- `(t + 1) * q^t → 0` as `t → ∞` (using `q < 1`)
    have hlim_qt : Tendsto (fun t : ℕ => ((t + 1 : ℕ) : ℝ) * q ^ t) atTop (nhds 0) := by
      -- For `q = 0`, trivial; for `0 < q < 1`, write `q = 1 / (1 + δ)` (`δ > 0`),
      -- `(1 + δ)^t ≥ 1 + t δ + t(t-1)/2 * δ^2` ⇒ `(t + 1) q^t → 0`!
      by_cases hq0 : q = 0
      · rw [Metric.tendsto_atTop]
        intro ε hε
        refine ⟨1, fun t ht => ?_⟩
        rw [dist_zero_right, hq0, zero_pow (by omega), mul_zero, norm_zero]
        exact hε
      · have hq_pos : 0 < q := lt_of_le_of_ne hq_nn (Ne.symm hq0)
        let δ : ℝ := 1 / q - 1
        have hδ_pos : 0 < δ := by
          dsimp [δ]; rw [sub_pos, lt_div_iff₀ hq_pos]; linarith
        have hq_inv : 1 + δ = 1 / q := by dsimp [δ]; ring
        have hbinom : ∀ t : ℕ, 2 ≤ t → ((t * (t - 1) / 2 : ℕ) : ℝ) * δ ^ 2 ≤ (1 + δ) ^ t := by
          intro t ht
          have h := add_pow δ 1 t
          rw [add_comm] at h
          have h2le : 2 ∈ Finset.range (t + 1) := Finset.mem_range.mpr (by omega)
          have hsingle := Finset.single_le_sum
            (f := fun k => δ ^ k * (1 : ℝ) ^ (t - k) * (t.choose k : ℝ))
            (fun k _ => by positivity) h2le
          have hch : t.choose 2 = t * (t - 1) / 2 := Nat.choose_two_right t
          rw [one_pow, mul_one, hch] at hsingle
          rw [h]; linarith
        rw [Metric.tendsto_atTop]
        intro ε hε
        obtain ⟨N, hN⟩ := exists_nat_gt (6 / (ε * δ ^ 2))
        refine ⟨max N 3, fun t ht => ?_⟩
        have ht3 : 3 ≤ t := le_trans (le_max_right _ _) ht
        have htN : N ≤ t := le_trans (le_max_left _ _) ht
        rw [dist_zero_right, Real.norm_of_nonneg (by positivity)]
        have hqt_pos : 0 < q ^ t := pow_pos hq_pos t
        have hinv_pow : (1 + δ) ^ t = (q ^ t)⁻¹ := by rw [hq_inv, one_div, inv_pow]
        have hdiv : ((t + 1 : ℕ) : ℝ) * q ^ t = ((t + 1 : ℕ) : ℝ) / (1 + δ) ^ t := by
          rw [hinv_pow, div_inv_eq_mul]
        rw [hdiv, div_lt_iff₀ (pow_pos (by linarith : 0 < 1 + δ) t)]
        have hquad := hbinom t (by omega)
        have hhalf : ((t * (t - 1) / 2 : ℕ) : ℝ) ≥ ((t + 1 : ℕ) : ℝ) * (t : ℝ) / 6 := by
          have heven : 2 ∣ t * (t - 1) := by
            rcases Nat.even_or_odd t with ⟨k, rfl⟩ | ⟨k, rfl⟩
            · exact ⟨k * (k + k - 1), by ring⟩
            · exact ⟨(2 * k + 1) * k, by
                have hsub : 2 * k + 1 - 1 = 2 * k := by omega
                rw [hsub]; ring⟩
          have hnat : 6 * (t * (t - 1) / 2) ≥ (t + 1) * t := by
            have h2 : 2 * (t * (t - 1) / 2) = t * (t - 1) := Nat.mul_div_cancel' heven
            have : 3 * (t * (t - 1)) ≥ (t + 1) * t := by
              zify [show 1 ≤ t by omega]
              nlinarith
            omega
          have hR : (6 : ℝ) * ((t * (t - 1) / 2 : ℕ) : ℝ) ≥ ((t + 1 : ℕ) : ℝ) * (t : ℝ) := by
            exact_mod_cast hnat
          linarith
        have h1 : 6 < ε * (t : ℝ) * δ ^ 2 := by
          have hεδ : 0 < ε * δ ^ 2 := by positivity
          have hNlt : 6 < (N : ℝ) * (ε * δ ^ 2) := (div_lt_iff₀ hεδ).mp hN
          have htR : (N : ℝ) ≤ (t : ℝ) := by exact_mod_cast htN
          nlinarith
        have h2 : ((t + 1 : ℕ) : ℝ) < ε * (((t + 1 : ℕ) : ℝ) * (t : ℝ) / 6 * δ ^ 2) := by
          have ht1_pos : (0 : ℝ) < ((t + 1 : ℕ) : ℝ) := by positivity
          nlinarith
        have h3 : ((t + 1 : ℕ) : ℝ) * (t : ℝ) / 6 * δ ^ 2 ≤ ((t * (t - 1) / 2 : ℕ) : ℝ) * δ ^ 2 :=
          mul_le_mul_of_nonneg_right hhalf (sq_nonneg δ)
        nlinarith
    have htr0 : Tendsto (fun t => ((sharpnessQFA.Fp p)^[t] sharpnessQFA.σ₀).trace.re) atTop (nhds 0) :=
      squeeze_zero (fun t => posSemidef_trace_re_nonneg
        (sharpnessQFA.Fp_iter_pos (le_of_lt hp0) (le_of_lt hp1) (projWork_posSemidef sharpnessQFA.ρ₀_psd) t))
        htr_le hlim_qt
    have hstep_lim : Tendsto (sharpnessQFA.acceptProbStep p) atTop (nhds 1) := by
      have h := (tendsto_const_nhds (x := (1 : ℝ))).sub htr0
      have hfun : sharpnessQFA.acceptProbStep p = fun t => 1 - ((sharpnessQFA.Fp p)^[t] sharpnessQFA.σ₀).trace.re :=
        funext (sharpnessQFA.acceptProbStep_eq_one_sub_trace p)
      rw [hfun]
      simpa using h
    exact tendsto_nhds_unique (sharpnessQFA.acceptProb_tendsto (le_of_lt hp0) (le_of_lt hp1)) hstep_lim

end CoinQFA

end

end OpenMath.AaronsonDrucker2011QfaRational
