import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic

/-!
# Impossibility of Planar Pfaffian Tensor Contraction Networks Simulating `SWAP`
and Fixing the Dangling Wires of `Theorem 4.4` (`arXiv:1311.4066v1`)

Formalization of the algebraic and combinatorial core of
`targets/margulies-1311.4066-pfaffian-swap/PROOF.md`, resolving the open problems in
Susan Margulies and Jason Morton, *Polynomial-time Solvable #CSP Problems via Algebraic Models
and Pfaffian Circuits* (`arXiv:1311.4066v1`, Section 4 `Example 4.5`/`sec_swap`/`Theorem 4.4`,
Section 5 `Definition 5.1`, and Section 6 Open Question 3 for `SWAP`).

## Main Results Formalized

1. **Section 1 (4-Qubit Tensors, $\mathrm{GL}(2,\mathbb{C})^4$ Action, $\overline{\mathcal{P}_4}$, `SWAP`):**
   - Concrete 4-qubit tensors `Tensor4 := Fin 2 → Fin 2 → Fin 2 → Fin 2 → ℂ`, local action
     `act4 M₁ M₂ M₃ M₄`, Zariski-closed Pfaffian variety `InP4Bar` (8 odd-weight equations +
     Plücker quadric `Plucker4`), parity-shifted union `InPfaffianUnion` ($\overline{\mathcal{P}_4} \cup
     (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$), Pfaffian state map `sPf4Mat`, and `swapTensor`.
   - Exact characterization on the open dense chart $v_{0000} \neq 0$ (`smul_sPf4Mat_mem_inP4Bar`,
     `inP4Bar_eq_smul_sPf4Mat_of_ne_zero`) and dihedral $D_4$ symmetry of `InP4Bar`.
2. **Section 2 (Lemma 3 — Degree-6 $\mathrm{GL}(2,\mathbb{C})^4$-Covariant Obstruction):**
   - Exact Luque–Thibon invariants `invH` (deg 2), `invL` (deg 4), `invD6 = det (matS v)` (deg 6),
     and obstruction polynomial `invF v := invD6 v + 2 * invH v * invL v`.
   - Exact covariance `invF_act4`:
     `invF (act4 M₁ M₂ M₃ M₄ v) = (M₁.det * M₂.det * M₃.det * M₄.det) ^ 3 * invF v`.
   - Exact vanishing `invF_eq_zero_of_inPfaffianUnion` on EVERY
     $v \in \overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$,
     and non-vanishing `invF_swap : invF swapTensor = 4`.
   - Main impossibility theorem `swap_not_in_gl4_orbit_of_pfaffian_union` and its Euclidean/Zariski
     orbit-closure strengthening `swap_not_in_closure_gl4_orbit_of_pfaffian_union`.
3. **Section 3 (Lemma 1 — Disconnected Matricization Rank Obstruction):**
   - Equivalence of factorization across any bipartition `U : Finset (Fin 4)` with vanishing of all
     $2 \times 2$ minors (`factorizesAcross_iff_hasRankLeOneAcross`), invariance under `act4`,
     explicit nonzero $2 \times 2$ minors of `swapTensor` across every non-crossing nontrivial
     bipartition ($\{1,2\}|\{3,4\}$, $\{1,4\}|\{2,3\}$, and $\{i\}|[4]\setminus\{i\}$), and
     `swap_not_gl4_image_of_rank_le_one`.
4. **Section 4 (Lemma 2 3-Edge Parity Gadget & Theorem 2 on `Theorem 4.4` Dangling Wires):**
   - Explicit Step 1 ($I_2$) and Step 2 (3-edge planar Pfaffian parity gadget `parityGadgetOp_eq_pauliX`)
     applying $X$ on wire 1, plus the Lemma 2 sign-factoring identity.
   - General 1-arity bipartite Pfaffian parity theorem (`contract1_inAxisUnion`) forcing any
     1-external-leg Pfaffian fragment to lie in $\mathbb{C}|0\rangle \cup \mathbb{C}|1\rangle$.
   - Exact verification of `Theorem 4.4` matrices $E, F$: both $E|1\rangle$ and $F|0\rangle$ have
     both coordinates nonzero (`matE_ket1_not_inAxisUnion`, `matF_ket0_not_inAxisUnion`), yielding
     `theorem44_dangling_wires_impossible`.
-/

namespace OpenMath.Margulies13114066PfaffianSwap

noncomputable section

open scoped Matrix Kronecker

/-! ## Section 1: 4-Qubit Tensors, $\mathrm{GL}(2,\mathbb{C})^4$ Action, $\overline{\mathcal{P}_4}$, and `SWAP` -/

/-- A $4$-qubit complex tensor in $(\mathbb{C}^2)^{\otimes 4}$, indexed by `(i, j, k, l) ∈ {0,1}⁴`. -/
abbrev Tensor4 := Fin 2 → Fin 2 → Fin 2 → Fin 2 → ℂ

/-- A $2 \times 2$ complex matrix. -/
abbrev Mat2 := Matrix (Fin 2) (Fin 2) ℂ

/-- Action of a $2 \times 2$ matrix on leg `0` (wire 1). -/
def actLeg0 (M : Mat2) (v : Tensor4) : Tensor4 :=
  fun i j k l => ∑ i' : Fin 2, M i i' * v i' j k l

/-- Action of a $2 \times 2$ matrix on leg `1` (wire 2). -/
def actLeg1 (M : Mat2) (v : Tensor4) : Tensor4 :=
  fun i j k l => ∑ j' : Fin 2, M j j' * v i j' k l

/-- Action of a $2 \times 2$ matrix on leg `2` (wire 3). -/
def actLeg2 (M : Mat2) (v : Tensor4) : Tensor4 :=
  fun i j k l => ∑ k' : Fin 2, M k k' * v i j k' l

/-- Action of a $2 \times 2$ matrix on leg `3` (wire 4). -/
def actLeg3 (M : Mat2) (v : Tensor4) : Tensor4 :=
  fun i j k l => ∑ l' : Fin 2, M l l' * v i j k l'

/-- Simultaneous local action `(M₁ ⊗ M₂ ⊗ M₃ ⊗ M₄) v` on $(\mathbb{C}^2)^{\otimes 4}$. -/
def act4 (M₁ M₂ M₃ M₄ : Mat2) (v : Tensor4) : Tensor4 :=
  fun i j k l =>
    ∑ i' : Fin 2, ∑ j' : Fin 2, ∑ k' : Fin 2, ∑ l' : Fin 2,
      M₁ i i' * M₂ j j' * M₃ k k' * M₄ l l' * v i' j' k' l'

lemma act4_eq_comp (M₁ M₂ M₃ M₄ : Mat2) (v : Tensor4) :
    act4 M₁ M₂ M₃ M₄ v = actLeg0 M₁ (actLeg1 M₂ (actLeg2 M₃ (actLeg3 M₄ v))) := by
  funext i j k l
  simp only [act4, actLeg0, actLeg1, actLeg2, actLeg3, Fin.sum_univ_two]
  ring

lemma actLeg0_one (v : Tensor4) : actLeg0 1 v = v := by
  funext i j k l
  simp [actLeg0, Matrix.one_apply]

lemma actLeg1_one (v : Tensor4) : actLeg1 1 v = v := by
  funext i j k l
  simp [actLeg1, Matrix.one_apply]

lemma actLeg2_one (v : Tensor4) : actLeg2 1 v = v := by
  funext i j k l
  simp [actLeg2, Matrix.one_apply]

lemma actLeg3_one (v : Tensor4) : actLeg3 1 v = v := by
  funext i j k l
  simp [actLeg3, Matrix.one_apply]

lemma act4_one (v : Tensor4) : act4 1 1 1 1 v = v := by
  rw [act4_eq_comp, actLeg3_one, actLeg2_one, actLeg1_one, actLeg0_one]

lemma actLeg0_mul (A B : Mat2) (v : Tensor4) :
    actLeg0 (A * B) v = actLeg0 A (actLeg0 B v) := by
  funext i j k l
  simp only [actLeg0, Matrix.mul_apply, Fin.sum_univ_two]
  ring

lemma actLeg1_mul (A B : Mat2) (v : Tensor4) :
    actLeg1 (A * B) v = actLeg1 A (actLeg1 B v) := by
  funext i j k l
  simp only [actLeg1, Matrix.mul_apply, Fin.sum_univ_two]
  ring

lemma actLeg2_mul (A B : Mat2) (v : Tensor4) :
    actLeg2 (A * B) v = actLeg2 A (actLeg2 B v) := by
  funext i j k l
  simp only [actLeg2, Matrix.mul_apply, Fin.sum_univ_two]
  ring

lemma actLeg3_mul (A B : Mat2) (v : Tensor4) :
    actLeg3 (A * B) v = actLeg3 A (actLeg3 B v) := by
  funext i j k l
  simp only [actLeg3, Matrix.mul_apply, Fin.sum_univ_two]
  ring

lemma actLeg0_comm_actLeg1 (A B : Mat2) (v : Tensor4) :
    actLeg0 A (actLeg1 B v) = actLeg1 B (actLeg0 A v) := by
  funext i j k l; simp only [actLeg0, actLeg1, Fin.sum_univ_two]; ring

lemma actLeg0_comm_actLeg2 (A B : Mat2) (v : Tensor4) :
    actLeg0 A (actLeg2 B v) = actLeg2 B (actLeg0 A v) := by
  funext i j k l; simp only [actLeg0, actLeg2, Fin.sum_univ_two]; ring

lemma actLeg0_comm_actLeg3 (A B : Mat2) (v : Tensor4) :
    actLeg0 A (actLeg3 B v) = actLeg3 B (actLeg0 A v) := by
  funext i j k l; simp only [actLeg0, actLeg3, Fin.sum_univ_two]; ring

lemma actLeg1_comm_actLeg2 (A B : Mat2) (v : Tensor4) :
    actLeg1 A (actLeg2 B v) = actLeg2 B (actLeg1 A v) := by
  funext i j k l; simp only [actLeg1, actLeg2, Fin.sum_univ_two]; ring

lemma actLeg1_comm_actLeg3 (A B : Mat2) (v : Tensor4) :
    actLeg1 A (actLeg3 B v) = actLeg3 B (actLeg1 A v) := by
  funext i j k l; simp only [actLeg1, actLeg3, Fin.sum_univ_two]; ring

lemma actLeg2_comm_actLeg3 (A B : Mat2) (v : Tensor4) :
    actLeg2 A (actLeg3 B v) = actLeg3 B (actLeg2 A v) := by
  funext i j k l; simp only [actLeg2, actLeg3, Fin.sum_univ_two]; ring

lemma act4_mul (A₁ A₂ A₃ A₄ B₁ B₂ B₃ B₄ : Mat2) (v : Tensor4) :
    act4 (A₁ * B₁) (A₂ * B₂) (A₃ * B₃) (A₄ * B₄) v =
      act4 A₁ A₂ A₃ A₄ (act4 B₁ B₂ B₃ B₄ v) := by
  rw [act4_eq_comp, act4_eq_comp, act4_eq_comp]
  rw [actLeg0_mul, actLeg1_mul, actLeg2_mul, actLeg3_mul]
  rw [actLeg0_comm_actLeg1 B₁ A₂]
  rw [actLeg1_comm_actLeg2 B₂ A₃, actLeg0_comm_actLeg2 B₁ A₃]
  rw [actLeg2_comm_actLeg3 B₃ A₄, actLeg1_comm_actLeg3 B₂ A₄, actLeg0_comm_actLeg3 B₁ A₄]

/-- Pauli $X$ matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. -/
def pauliX : Mat2 := !![0, 1; 1, 0]

lemma pauliX_det : pauliX.det = -1 := by
  simp [pauliX, Matrix.det_fin_two]

lemma pauliX_mul_self : pauliX * pauliX = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [pauliX, Matrix.mul_apply, Fin.sum_univ_two]

/-- The 4-qubit Plücker quadric defining $\overline{\mathcal{P}_4}$ on even-weight tensors:
    $v_{0000}v_{1111} - v_{1100}v_{0011} + v_{1010}v_{0101} - v_{1001}v_{0110}$. -/
def Plucker4 (v : Tensor4) : ℂ :=
  v 0 0 0 0 * v 1 1 1 1 - v 1 1 0 0 * v 0 0 1 1 +
    v 1 0 1 0 * v 0 1 0 1 - v 1 0 0 1 * v 0 1 1 0

/-- Membership in the Zariski-closed 4-qubit Pfaffian variety $\overline{\mathcal{P}_4}$:
    all 8 odd-Hamming-weight coordinates vanish and the Plücker quadric vanishes. -/
def InP4Bar (v : Tensor4) : Prop :=
  (∀ i j k l : Fin 2, Odd (i.val + j.val + k.val + l.val) → v i j k l = 0) ∧
    Plucker4 v = 0

/-- Membership in the parity-shifted variety $(X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$. -/
def InXP4Bar (v : Tensor4) : Prop :=
  ∃ w : Tensor4, InP4Bar w ∧ v = act4 pauliX 1 1 1 w

/-- Membership in $\overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$. -/
def InPfaffianUnion (v : Tensor4) : Prop :=
  InP4Bar v ∨ InXP4Bar v

lemma act4_pauliX_invol (v : Tensor4) :
    act4 pauliX 1 1 1 (act4 pauliX 1 1 1 v) = v := by
  rw [act4_eq_comp, act4_eq_comp, actLeg3_one, actLeg2_one, actLeg1_one,
      actLeg3_one, actLeg2_one, actLeg1_one, ← actLeg0_mul, pauliX_mul_self, actLeg0_one]

lemma inXP4Bar_iff (v : Tensor4) :
    InXP4Bar v ↔ InP4Bar (act4 pauliX 1 1 1 v) := by
  constructor
  · rintro ⟨w, hw, rfl⟩
    rwa [act4_pauliX_invol]
  · intro h
    exact ⟨act4 pauliX 1 1 1 v, h, (act4_pauliX_invol v).symm⟩

lemma smul_mem_inP4Bar (α : ℂ) {v : Tensor4} (hv : InP4Bar v) :
    InP4Bar (fun i j k l => α * v i j k l) := by
  refine ⟨fun i j k l hodd => by simp [hv.1 i j k l hodd], ?_⟩
  have hP := hv.2
  simp only [Plucker4] at hP ⊢
  linear_combination (α * α) * hP

lemma smul_mem_inPfaffianUnion (α : ℂ) {v : Tensor4} (hv : InPfaffianUnion v) :
    InPfaffianUnion (fun i j k l => α * v i j k l) := by
  rcases hv with h | ⟨w, hw, rfl⟩
  · exact Or.inl (smul_mem_inP4Bar α h)
  · refine Or.inr ⟨fun i j k l => α * w i j k l, smul_mem_inP4Bar α hw, ?_⟩
    funext i j k l
    simp only [act4, Fin.sum_univ_two]
    ring

/-- The 4-qubit Pfaffian state $\mathrm{sPf}(\Xi)$ for a $4 \times 4$ skew-symmetric matrix $\Xi$. -/
def sPf4Mat (Ξ : Matrix (Fin 4) (Fin 4) ℂ) : Tensor4 :=
  fun i j k l =>
    match i.val, j.val, k.val, l.val with
    | 0, 0, 0, 0 => 1
    | 1, 1, 0, 0 => Ξ 0 1
    | 1, 0, 1, 0 => Ξ 0 2
    | 1, 0, 0, 1 => Ξ 0 3
    | 0, 1, 1, 0 => Ξ 1 2
    | 0, 1, 0, 1 => Ξ 1 3
    | 0, 0, 1, 1 => Ξ 2 3
    | 1, 1, 1, 1 => Ξ 0 1 * Ξ 2 3 - Ξ 0 2 * Ξ 1 3 + Ξ 0 3 * Ξ 1 2
    | _, _, _, _ => 0

lemma sPf4Mat_mem_inP4Bar (Ξ : Matrix (Fin 4) (Fin 4) ℂ) : InP4Bar (sPf4Mat Ξ) := by
  refine ⟨?_, ?_⟩
  · intro i j k l hodd
    fin_cases i <;> fin_cases j <;> fin_cases k <;> fin_cases l <;>
      first | exact absurd hodd (by decide) | rfl
  · simp [Plucker4, sPf4Mat]
    ring

lemma smul_sPf4Mat_mem_inP4Bar (α : ℂ) (Ξ : Matrix (Fin 4) (Fin 4) ℂ) :
    InP4Bar (fun i j k l => α * sPf4Mat Ξ i j k l) :=
  smul_mem_inP4Bar α (sPf4Mat_mem_inP4Bar Ξ)

/-- Converse on the dense open chart $v_{0000} \neq 0$: every $v \in \overline{\mathcal{P}_4}$ with
    $v_{0000} \neq 0$ equals $v_{0000} \cdot \mathrm{sPf}(\Xi)$ for a skew-symmetric $\Xi$. -/
theorem inP4Bar_eq_smul_sPf4Mat_of_ne_zero {v : Tensor4} (hv : InP4Bar v) (h0 : v 0 0 0 0 ≠ 0) :
    ∃ Ξ : Matrix (Fin 4) (Fin 4) ℂ,
      Ξᵀ = -Ξ ∧ v = fun i j k l => v 0 0 0 0 * sPf4Mat Ξ i j k l := by
  let a := v 0 0 0 0
  let x12 := v 1 1 0 0 / a
  let x13 := v 1 0 1 0 / a
  let x14 := v 1 0 0 1 / a
  let x23 := v 0 1 1 0 / a
  let x24 := v 0 1 0 1 / a
  let x34 := v 0 0 1 1 / a
  let Ξ : Matrix (Fin 4) (Fin 4) ℂ :=
    !![0, x12, x13, x14;
       -x12, 0, x23, x24;
       -x13, -x23, 0, x34;
       -x14, -x24, -x34, 0]
  refine ⟨Ξ, ?_, ?_⟩
  · ext r c
    fin_cases r <;> fin_cases c <;> simp [Ξ]
  · funext i j k l
    have hodd := hv.1
    have hP := hv.2
    simp only [Plucker4] at hP
    fin_cases i <;> fin_cases j <;> fin_cases k <;> fin_cases l
    · simp [sPf4Mat]
    · exact (hodd 0 0 0 1 (by decide)).trans (by simp [sPf4Mat])
    · exact (hodd 0 0 1 0 (by decide)).trans (by simp [sPf4Mat])
    · simp [sPf4Mat, Ξ, x34, a]; field_simp [h0]
    · exact (hodd 0 1 0 0 (by decide)).trans (by simp [sPf4Mat])
    · simp [sPf4Mat, Ξ, x24, a]; field_simp [h0]
    · simp [sPf4Mat, Ξ, x23, a]; field_simp [h0]
    · exact (hodd 0 1 1 1 (by decide)).trans (by simp [sPf4Mat])
    · exact (hodd 1 0 0 0 (by decide)).trans (by simp [sPf4Mat])
    · simp [sPf4Mat, Ξ, x14, a]; field_simp [h0]
    · simp [sPf4Mat, Ξ, x13, a]; field_simp [h0]
    · exact (hodd 1 0 1 1 (by decide)).trans (by simp [sPf4Mat])
    · simp [sPf4Mat, Ξ, x12, a]; field_simp [h0]
    · exact (hodd 1 1 0 1 (by decide)).trans (by simp [sPf4Mat])
    · exact (hodd 1 1 1 0 (by decide)).trans (by simp [sPf4Mat])
    · change v 1 1 1 1 = v 0 0 0 0 * (Ξ 0 1 * Ξ 2 3 - Ξ 0 2 * Ξ 1 3 + Ξ 0 3 * Ξ 1 2)
      simp [Ξ, x12, x13, x14, x23, x24, x34, a]
      field_simp [h0]
      linear_combination hP

/-- Cyclic wire shift `(i, j, k, l) ↦ (j, k, l, i)` preserves $\overline{\mathcal{P}_4}$. -/
def cyclicShift (v : Tensor4) : Tensor4 := fun i j k l => v j k l i

/-- Wire order reversal `(i, j, k, l) ↦ (l, k, j, i)` preserves $\overline{\mathcal{P}_4}$. -/
def wireReverse (v : Tensor4) : Tensor4 := fun i j k l => v l k j i

lemma cyclicShift_mem_inP4Bar {v : Tensor4} (hv : InP4Bar v) : InP4Bar (cyclicShift v) := by
  refine ⟨fun i j k l hodd => hv.1 j k l i (by convert hodd using 1; omega), ?_⟩
  have hP := hv.2
  simp only [Plucker4, cyclicShift] at hP ⊢
  linear_combination hP

lemma wireReverse_mem_inP4Bar {v : Tensor4} (hv : InP4Bar v) : InP4Bar (wireReverse v) := by
  refine ⟨fun i j k l hodd => hv.1 l k j i (by convert hodd using 1; omega), ?_⟩
  have hP := hv.2
  simp only [Plucker4, wireReverse] at hP ⊢
  linear_combination hP

/-- The 4-arity $\mathrm{SWAP}$ tensor in clockwise crossing wire order `(1,2,3,4)`:
    $|0000\rangle + |0101\rangle + |1010\rangle + |1111\rangle$. -/
def swapTensor : Tensor4 :=
  fun i j k l => if i = k ∧ j = l then 1 else 0

/-! ## Section 2: Lemma 3 — Degree-6 $\mathrm{GL}(2,\mathbb{C})^4$-Covariant Obstruction -/

/-- Degree-2 Luque–Thibon $4$-qubit invariant $H(v)$. -/
def invH (v : Tensor4) : ℂ :=
  v 0 0 0 0 * v 1 1 1 1 - v 0 0 0 1 * v 1 1 1 0 - v 0 0 1 0 * v 1 1 0 1 + v 0 0 1 1 * v 1 1 0 0
  - v 0 1 0 0 * v 1 0 1 1 + v 0 1 0 1 * v 1 0 1 0 + v 0 1 1 0 * v 1 0 0 1 - v 0 1 1 1 * v 1 0 0 0

/-- The $4 \times 4$ matricization of $v$ across bipartition $\{1,2\} \mid \{3,4\}$. -/
def mat1234 (v : Tensor4) : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  fun p q => v p.1 p.2 q.1 q.2

/-- Degree-4 Luque–Thibon $4$-qubit invariant $L(v) = \det(v_{ij, k\ell})$. -/
def invL (v : Tensor4) : ℂ := (mat1234 v).det

/-- The $2 \times 2$ symplectic form $\varepsilon = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. -/
def epsMat : Mat2 := !![0, 1; -1, 0]

/-- Contraction of legs 2 and 3 of two copies of $v$ via $\varepsilon$:
    $T_{i_1 i_2, \ell_1 \ell_2}(v) = \sum_{j_1,j_2,k_1,k_2} \varepsilon_{j_1 j_2}\varepsilon_{k_1 k_2}
      v_{i_1 j_1 k_1 \ell_1} v_{i_2 j_2 k_2 \ell_2}$. -/
def tensorT (v : Tensor4) (i₁ i₂ l₁ l₂ : Fin 2) : ℂ :=
  ∑ j₁ : Fin 2, ∑ j₂ : Fin 2, ∑ k₁ : Fin 2, ∑ k₂ : Fin 2,
    epsMat j₁ j₂ * epsMat k₁ k₂ * v i₁ j₁ k₁ l₁ * v i₂ j₂ k₂ l₂

/-- Symmetrized $3 \times 3$ matrix $S(v)$ indexed by $\{00, \tfrac{01+10}{2}, 11\}$. -/
def matS (v : Tensor4) : Matrix (Fin 3) (Fin 3) ℂ :=
  fun r c =>
    match r, c with
    | 0, 0 => tensorT v 0 0 0 0
    | 0, 1 => (tensorT v 0 0 0 1 + tensorT v 0 0 1 0) / 2
    | 0, 2 => tensorT v 0 0 1 1
    | 1, 0 => (tensorT v 0 1 0 0 + tensorT v 1 0 0 0) / 2
    | 1, 1 => (tensorT v 0 1 0 1 + tensorT v 0 1 1 0 + tensorT v 1 0 0 1 + tensorT v 1 0 1 0) / 4
    | 1, 2 => (tensorT v 0 1 1 1 + tensorT v 1 0 1 1) / 2
    | 2, 0 => tensorT v 1 1 0 0
    | 2, 1 => (tensorT v 1 1 0 1 + tensorT v 1 1 1 0) / 2
    | 2, 2 => tensorT v 1 1 1 1

/-- Degree-6 Luque–Thibon invariant $D_6(v) = \det S(v)$. -/
def invD6 (v : Tensor4) : ℂ := (matS v).det

/-- The homogeneous degree-6 $\mathrm{GL}(2,\mathbb{C})^4$-covariant obstruction polynomial
    $F(v) = D_6(v) + 2 H(v) L(v)$. -/
def invF (v : Tensor4) : ℂ := invD6 v + 2 * invH v * invL v

/-! ### Covariance of $H$, $L$, $D_6$, and $F$ -/

lemma invH_actLeg0 (M : Mat2) (v : Tensor4) : invH (actLeg0 M v) = M.det * invH v := by
  simp only [invH, actLeg0, Matrix.det_fin_two, Fin.sum_univ_two]
  ring

lemma invH_actLeg1 (M : Mat2) (v : Tensor4) : invH (actLeg1 M v) = M.det * invH v := by
  simp only [invH, actLeg1, Matrix.det_fin_two, Fin.sum_univ_two]
  ring

lemma invH_actLeg2 (M : Mat2) (v : Tensor4) : invH (actLeg2 M v) = M.det * invH v := by
  simp only [invH, actLeg2, Matrix.det_fin_two, Fin.sum_univ_two]
  ring

lemma invH_actLeg3 (M : Mat2) (v : Tensor4) : invH (actLeg3 M v) = M.det * invH v := by
  simp only [invH, actLeg3, Matrix.det_fin_two, Fin.sum_univ_two]
  ring

theorem invH_act4 (M₁ M₂ M₃ M₄ : Mat2) (v : Tensor4) :
    invH (act4 M₁ M₂ M₃ M₄ v) = (M₁.det * M₂.det * M₃.det * M₄.det) * invH v := by
  rw [act4_eq_comp, invH_actLeg0, invH_actLeg1, invH_actLeg2, invH_actLeg3]
  ring

lemma mat1234_act4 (M₁ M₂ M₃ M₄ : Mat2) (v : Tensor4) :
    mat1234 (act4 M₁ M₂ M₃ M₄ v) = (M₁ ⊗ₖ M₂) * mat1234 v * (M₃ ⊗ₖ M₄)ᵀ := by
  ext ⟨i, j⟩ ⟨k, l⟩
  simp only [mat1234, act4, Matrix.mul_apply, Matrix.transpose_apply, Matrix.kroneckerMap_apply,
    Fintype.sum_prod_type, Fin.sum_univ_two]
  ring

theorem invL_act4 (M₁ M₂ M₃ M₄ : Mat2) (v : Tensor4) :
    invL (act4 M₁ M₂ M₃ M₄ v) = (M₁.det * M₂.det * M₃.det * M₄.det) ^ 2 * invL v := by
  unfold invL
  rw [mat1234_act4, Matrix.det_mul, Matrix.det_mul, Matrix.det_transpose,
      Matrix.det_kronecker, Matrix.det_kronecker]
  simp only [Fintype.card_fin]
  ring

/-- The $3 \times 3$ symmetric square representation $\mathrm{Sym}^2(M)$ on the averaged basis
    $\{00, \tfrac{01+10}{2}, 11\}$. -/
def sym2 (M : Mat2) : Matrix (Fin 3) (Fin 3) ℂ :=
  fun r c =>
    match r, c with
    | 0, 0 => M 0 0 * M 0 0
    | 0, 1 => 2 * M 0 0 * M 0 1
    | 0, 2 => M 0 1 * M 0 1
    | 1, 0 => M 0 0 * M 1 0
    | 1, 1 => M 0 0 * M 1 1 + M 0 1 * M 1 0
    | 1, 2 => M 0 1 * M 1 1
    | 2, 0 => M 1 0 * M 1 0
    | 2, 1 => 2 * M 1 0 * M 1 1
    | 2, 2 => M 1 1 * M 1 1

lemma sym2_det (M : Mat2) : (sym2 M).det = M.det ^ 3 := by
  simp only [sym2, Matrix.det_fin_three, Matrix.det_fin_two]
  ring

lemma tensorT_expand (v : Tensor4) (i₁ i₂ l₁ l₂ : Fin 2) :
    tensorT v i₁ i₂ l₁ l₂ =
      v i₁ 0 0 l₁ * v i₂ 1 1 l₂ - v i₁ 0 1 l₁ * v i₂ 1 0 l₂ -
      v i₁ 1 0 l₁ * v i₂ 0 1 l₂ + v i₁ 1 1 l₁ * v i₂ 0 0 l₂ := by
  simp only [tensorT, epsMat, Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val',
    Matrix.cons_val_zero, Matrix.cons_val_one]
  ring

lemma tensorT_actLeg0 (M : Mat2) (v : Tensor4) (i₁ i₂ l₁ l₂ : Fin 2) :
    tensorT (actLeg0 M v) i₁ i₂ l₁ l₂ =
      ∑ p : Fin 2, ∑ q : Fin 2, M i₁ p * M i₂ q * tensorT v p q l₁ l₂ := by
  simp only [tensorT_expand, actLeg0, Fin.sum_univ_two]
  ring

lemma tensorT_actLeg1 (M : Mat2) (v : Tensor4) (i₁ i₂ l₁ l₂ : Fin 2) :
    tensorT (actLeg1 M v) i₁ i₂ l₁ l₂ = M.det * tensorT v i₁ i₂ l₁ l₂ := by
  simp only [tensorT_expand, actLeg1, Matrix.det_fin_two, Fin.sum_univ_two]
  ring

lemma tensorT_actLeg2 (M : Mat2) (v : Tensor4) (i₁ i₂ l₁ l₂ : Fin 2) :
    tensorT (actLeg2 M v) i₁ i₂ l₁ l₂ = M.det * tensorT v i₁ i₂ l₁ l₂ := by
  simp only [tensorT_expand, actLeg2, Matrix.det_fin_two, Fin.sum_univ_two]
  ring

lemma tensorT_actLeg3 (M : Mat2) (v : Tensor4) (i₁ i₂ l₁ l₂ : Fin 2) :
    tensorT (actLeg3 M v) i₁ i₂ l₁ l₂ =
      ∑ p : Fin 2, ∑ q : Fin 2, M l₁ p * M l₂ q * tensorT v i₁ i₂ p q := by
  simp only [tensorT_expand, actLeg3, Fin.sum_univ_two]
  ring

lemma matS_actLeg0 (M : Mat2) (v : Tensor4) :
    matS (actLeg0 M v) = sym2 M * matS v := by
  ext r c
  fin_cases r <;> fin_cases c <;>
    simp only [Matrix.mul_apply, Fin.sum_univ_three, Fin.isValue, Fin.mk_zero, Fin.mk_one,
      matS, sym2, tensorT_actLeg0, Fin.sum_univ_two] <;>
    ring

lemma matS_actLeg1 (M : Mat2) (v : Tensor4) :
    matS (actLeg1 M v) = M.det • matS v := by
  ext r c
  fin_cases r <;> fin_cases c <;>
    simp only [Matrix.smul_apply, smul_eq_mul, Fin.isValue, Fin.mk_zero, Fin.mk_one,
      matS, tensorT_actLeg1] <;>
    ring

lemma matS_actLeg2 (M : Mat2) (v : Tensor4) :
    matS (actLeg2 M v) = M.det • matS v := by
  ext r c
  fin_cases r <;> fin_cases c <;>
    simp only [Matrix.smul_apply, smul_eq_mul, Fin.isValue, Fin.mk_zero, Fin.mk_one,
      matS, tensorT_actLeg2] <;>
    ring

lemma matS_actLeg3 (M : Mat2) (v : Tensor4) :
    matS (actLeg3 M v) = matS v * (sym2 M)ᵀ := by
  ext r c
  fin_cases r <;> fin_cases c <;>
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
      Fin.isValue, Fin.mk_zero, Fin.mk_one, matS, sym2, tensorT_actLeg3, Fin.sum_univ_two] <;>
    ring

lemma invD6_actLeg0 (M : Mat2) (v : Tensor4) : invD6 (actLeg0 M v) = M.det ^ 3 * invD6 v := by
  unfold invD6
  rw [matS_actLeg0, Matrix.det_mul, sym2_det]

lemma invD6_actLeg1 (M : Mat2) (v : Tensor4) : invD6 (actLeg1 M v) = M.det ^ 3 * invD6 v := by
  unfold invD6
  rw [matS_actLeg1, Matrix.det_smul, Fintype.card_fin]

lemma invD6_actLeg2 (M : Mat2) (v : Tensor4) : invD6 (actLeg2 M v) = M.det ^ 3 * invD6 v := by
  unfold invD6
  rw [matS_actLeg2, Matrix.det_smul, Fintype.card_fin]

lemma invD6_actLeg3 (M : Mat2) (v : Tensor4) : invD6 (actLeg3 M v) = M.det ^ 3 * invD6 v := by
  unfold invD6
  rw [matS_actLeg3, Matrix.det_mul, Matrix.det_transpose, sym2_det, mul_comm]

theorem invD6_act4 (M₁ M₂ M₃ M₄ : Mat2) (v : Tensor4) :
    invD6 (act4 M₁ M₂ M₃ M₄ v) = (M₁.det * M₂.det * M₃.det * M₄.det) ^ 3 * invD6 v := by
  rw [act4_eq_comp, invD6_actLeg0, invD6_actLeg1, invD6_actLeg2, invD6_actLeg3]
  ring

/-- **Lemma 3(1) ($\mathrm{GL}(2,\mathbb{C})^4$-Covariance of $F$):**
    $F((M_1 \otimes M_2 \otimes M_3 \otimes M_4) v) = (\det M_1 \det M_2 \det M_3 \det M_4)^3 F(v)$. -/
theorem invF_act4 (M₁ M₂ M₃ M₄ : Mat2) (v : Tensor4) :
    invF (act4 M₁ M₂ M₃ M₄ v) = (M₁.det * M₂.det * M₃.det * M₄.det) ^ 3 * invF v := by
  unfold invF
  rw [invD6_act4, invH_act4, invL_act4]
  ring

/-! ### Exact Vanishing on $\overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$ -/

/-- Explicit bijection `Fin 4 ≃ Fin 2 × Fin 2` for evaluating $4 \times 4$ determinants. -/
def fin4EquivPair : Fin 4 ≃ Fin 2 × Fin 2 where
  toFun
    | 0 => (0, 0)
    | 1 => (0, 1)
    | 2 => (1, 0)
    | 3 => (1, 1)
  invFun
    | (0, 0) => 0
    | (0, 1) => 1
    | (1, 0) => 2
    | (1, 1) => 3
  left_inv := by intro x; fin_cases x <;> rfl
  right_inv := by rintro ⟨a, b⟩; fin_cases a <;> fin_cases b <;> rfl

/-- Explicit Laplace expansion of a $4 \times 4$ complex determinant along row 0. -/
lemma det_fin_four (M : Matrix (Fin 4) (Fin 4) ℂ) :
    M.det =
      M 0 0 * (M 1 1 * M 2 2 * M 3 3 - M 1 1 * M 2 3 * M 3 2 -
               M 1 2 * M 2 1 * M 3 3 + M 1 2 * M 2 3 * M 3 1 +
               M 1 3 * M 2 1 * M 3 2 - M 1 3 * M 2 2 * M 3 1)
      - M 0 1 * (M 1 0 * M 2 2 * M 3 3 - M 1 0 * M 2 3 * M 3 2 -
                 M 1 2 * M 2 0 * M 3 3 + M 1 2 * M 2 3 * M 3 0 +
                 M 1 3 * M 2 0 * M 3 2 - M 1 3 * M 2 2 * M 3 0)
      + M 0 2 * (M 1 0 * M 2 1 * M 3 3 - M 1 0 * M 2 3 * M 3 1 -
                 M 1 1 * M 2 0 * M 3 3 + M 1 1 * M 2 3 * M 3 0 +
                 M 1 3 * M 2 0 * M 3 1 - M 1 3 * M 2 1 * M 3 0)
      - M 0 3 * (M 1 0 * M 2 1 * M 3 2 - M 1 0 * M 2 2 * M 3 1 -
                 M 1 1 * M 2 0 * M 3 2 + M 1 1 * M 2 2 * M 3 0 +
                 M 1 2 * M 2 0 * M 3 1 - M 1 2 * M 2 1 * M 3 0) := by
  rw [Matrix.det_succ_row_zero, Fin.sum_univ_four]
  simp only [Matrix.det_fin_three, Matrix.submatrix_apply, Fin.succ_zero_eq_one,
    Fin.succ_one_eq_two, Fin.succAbove_zero]
  have hs2 : Fin.succ (2 : Fin 3) = (3 : Fin 4) := rfl
  have ha10 : (1 : Fin 4).succAbove 0 = 0 := rfl
  have ha11 : (1 : Fin 4).succAbove 1 = 2 := rfl
  have ha12 : (1 : Fin 4).succAbove 2 = 3 := rfl
  have ha20 : (2 : Fin 4).succAbove 0 = 0 := rfl
  have ha21 : (2 : Fin 4).succAbove 1 = 1 := rfl
  have ha22 : (2 : Fin 4).succAbove 2 = 3 := rfl
  have ha30 : (3 : Fin 4).succAbove 0 = 0 := rfl
  have ha31 : (3 : Fin 4).succAbove 1 = 1 := rfl
  have ha32 : (3 : Fin 4).succAbove 2 = 2 := rfl
  have hv0 : ((0 : Fin 4).val) = 0 := rfl
  have hv1 : ((1 : Fin 4).val) = 1 := rfl
  have hv2 : ((2 : Fin 4).val) = 2 := rfl
  have hv3 : ((3 : Fin 4).val) = 3 := rfl
  rw [hs2, ha10, ha11, ha12, ha20, ha21, ha22, ha30, ha31, ha32, hv0, hv1, hv2, hv3]
  ring

lemma invH_of_even {v : Tensor4}
    (heven : ∀ i j k l : Fin 2, Odd (i.val + j.val + k.val + l.val) → v i j k l = 0) :
    invH v =
      v 0 0 0 0 * v 1 1 1 1 + v 0 0 1 1 * v 1 1 0 0 +
      v 0 1 0 1 * v 1 0 1 0 + v 0 1 1 0 * v 1 0 0 1 := by
  have h0001 : v 0 0 0 1 = 0 := heven 0 0 0 1 (by decide)
  have h0010 : v 0 0 1 0 = 0 := heven 0 0 1 0 (by decide)
  have h0100 : v 0 1 0 0 = 0 := heven 0 1 0 0 (by decide)
  have h0111 : v 0 1 1 1 = 0 := heven 0 1 1 1 (by decide)
  simp [invH, h0001, h0010, h0100, h0111]

lemma invL_of_even {v : Tensor4}
    (heven : ∀ i j k l : Fin 2, Odd (i.val + j.val + k.val + l.val) → v i j k l = 0) :
    invL v =
      (v 0 0 0 0 * v 1 1 1 1 - v 0 0 1 1 * v 1 1 0 0) *
      (v 0 1 0 1 * v 1 0 1 0 - v 0 1 1 0 * v 1 0 0 1) := by
  have h0001 : v 0 0 0 1 = 0 := heven 0 0 0 1 (by decide)
  have h0010 : v 0 0 1 0 = 0 := heven 0 0 1 0 (by decide)
  have h0100 : v 0 1 0 0 = 0 := heven 0 1 0 0 (by decide)
  have h0111 : v 0 1 1 1 = 0 := heven 0 1 1 1 (by decide)
  have h1000 : v 1 0 0 0 = 0 := heven 1 0 0 0 (by decide)
  have h1011 : v 1 0 1 1 = 0 := heven 1 0 1 1 (by decide)
  have h1101 : v 1 1 0 1 = 0 := heven 1 1 0 1 (by decide)
  have h1110 : v 1 1 1 0 = 0 := heven 1 1 1 0 (by decide)
  unfold invL
  rw [← Matrix.det_reindex_self fin4EquivPair.symm (mat1234 v), det_fin_four]
  simp only [Matrix.reindex_apply, Matrix.submatrix_apply, Equiv.symm_symm,
    fin4EquivPair, Equiv.coe_fn_mk, mat1234,
    h0001, h0010, h0100, h0111, h1000, h1011, h1101, h1110]
  ring

lemma invD6_of_even {v : Tensor4}
    (heven : ∀ i j k l : Fin 2, Odd (i.val + j.val + k.val + l.val) → v i j k l = 0) :
    invD6 v =
      2 * (v 0 0 0 0 * v 1 1 1 1 + v 0 1 1 0 * v 1 0 0 1 -
           v 0 0 1 1 * v 1 1 0 0 - v 0 1 0 1 * v 1 0 1 0) *
          (v 0 0 0 0 * v 0 1 1 0 * v 1 0 0 1 * v 1 1 1 1 -
           v 0 0 1 1 * v 0 1 0 1 * v 1 0 1 0 * v 1 1 0 0) := by
  have h0001 : v 0 0 0 1 = 0 := heven 0 0 0 1 (by decide)
  have h0010 : v 0 0 1 0 = 0 := heven 0 0 1 0 (by decide)
  have h0100 : v 0 1 0 0 = 0 := heven 0 1 0 0 (by decide)
  have h0111 : v 0 1 1 1 = 0 := heven 0 1 1 1 (by decide)
  have h1000 : v 1 0 0 0 = 0 := heven 1 0 0 0 (by decide)
  have h1011 : v 1 0 1 1 = 0 := heven 1 0 1 1 (by decide)
  have h1101 : v 1 1 0 1 = 0 := heven 1 1 0 1 (by decide)
  have h1110 : v 1 1 1 0 = 0 := heven 1 1 1 0 (by decide)
  simp only [invD6, Matrix.det_fin_three, matS, tensorT_expand,
    h0001, h0010, h0100, h0111, h1000, h1011, h1101, h1110]
  ring

/-- **Lemma 3(2a):** $F(v) = 0$ identically for EVERY $v \in \overline{\mathcal{P}_4}$
    (including boundary points where $v_{0000} = 0$). -/
theorem invF_eq_zero_of_inP4Bar {v : Tensor4} (hv : InP4Bar v) : invF v = 0 := by
  unfold invF
  rw [invH_of_even hv.1, invL_of_even hv.1, invD6_of_even hv.1]
  have hP := hv.2
  simp only [Plucker4] at hP
  set X := v 0 0 0 0 * v 1 1 1 1
  set Y := v 0 0 1 1 * v 1 1 0 0
  set Z := v 0 1 0 1 * v 1 0 1 0
  set W := v 0 1 1 0 * v 1 0 0 1
  have hX : X = Y - Z + W := by linear_combination hP
  have h1 : v 0 0 0 0 * v 0 1 1 0 * v 1 0 0 1 * v 1 1 1 1 = X * W := by ring
  have h2 : v 0 0 1 1 * v 0 1 0 1 * v 1 0 1 0 * v 1 1 0 0 = Y * Z := by ring
  rw [h1, h2, hX]
  ring

/-- **Lemma 3(2b):** $F(v) = 0$ identically for EVERY $v \in (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$. -/
theorem invF_eq_zero_of_inXP4Bar {v : Tensor4} (hv : InXP4Bar v) : invF v = 0 := by
  rcases hv with ⟨w, hw, rfl⟩
  rw [invF_act4, invF_eq_zero_of_inP4Bar hw, mul_zero]

/-- **Lemma 3(2):** $F(v) = 0$ for EVERY $v \in \overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$. -/
theorem invF_eq_zero_of_inPfaffianUnion {v : Tensor4} (hv : InPfaffianUnion v) : invF v = 0 := by
  rcases hv with h | h
  · exact invF_eq_zero_of_inP4Bar h
  · exact invF_eq_zero_of_inXP4Bar h

/-- Explicit closed forms on $\mathrm{sPf}(\Xi)$ matching `PROOF.md` Lemma 3(2). -/
lemma invH_sPf4Mat (Ξ : Matrix (Fin 4) (Fin 4) ℂ) :
    invH (sPf4Mat Ξ) = 2 * (Ξ 0 1 * Ξ 2 3 + Ξ 0 3 * Ξ 1 2) := by
  rw [invH_of_even (sPf4Mat_mem_inP4Bar Ξ).1]
  simp [sPf4Mat]
  ring

lemma invL_sPf4Mat (Ξ : Matrix (Fin 4) (Fin 4) ℂ) :
    invL (sPf4Mat Ξ) = -((Ξ 0 2 * Ξ 1 3 - Ξ 0 3 * Ξ 1 2) ^ 2) := by
  rw [invL_of_even (sPf4Mat_mem_inP4Bar Ξ).1]
  simp [sPf4Mat]
  ring

lemma invD6_sPf4Mat (Ξ : Matrix (Fin 4) (Fin 4) ℂ) :
    invD6 (sPf4Mat Ξ) =
      4 * (Ξ 0 1 * Ξ 2 3 + Ξ 0 3 * Ξ 1 2) * (Ξ 0 2 * Ξ 1 3 - Ξ 0 3 * Ξ 1 2) ^ 2 := by
  rw [invD6_of_even (sPf4Mat_mem_inP4Bar Ξ).1]
  simp [sPf4Mat]
  ring

/-! ### Evaluation on `SWAP` and Main Orbit Impossibility Theorem -/

lemma invH_swap : invH swapTensor = 2 := by
  simp [invH, swapTensor]
  norm_num

lemma mat1234_swap : mat1234 swapTensor = 1 := by
  ext ⟨i, j⟩ ⟨k, l⟩
  simp [mat1234, swapTensor, Matrix.one_apply, Prod.ext_iff]

lemma invL_swap : invL swapTensor = 1 := by
  simp [invL, mat1234_swap]

lemma matS_swap : matS swapTensor = 0 := by
  ext r c
  fin_cases r <;> fin_cases c <;>
    simp [matS, tensorT_expand, swapTensor]

lemma invD6_swap : invD6 swapTensor = 0 := by
  simp [invD6, matS_swap]

/-- **Lemma 3(3):** $F(\mathrm{SWAP}) = 4 \neq 0$. -/
theorem invF_swap : invF swapTensor = 4 := by
  simp [invF, invD6_swap, invH_swap, invL_swap]
  norm_num

theorem invF_swap_ne_zero : invF swapTensor ≠ 0 := by
  rw [invF_swap]
  norm_num

/-- **Theorem 1 (Algebraic Orbit Impossibility):**
    For all invertible $M_1, M_2, M_3, M_4 \in \mathrm{GL}(2,\mathbb{C})$ and every
    $v \in \overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$,
    $v \neq (M_1 \otimes M_2 \otimes M_3 \otimes M_4)\,\mathrm{SWAP}$. -/
theorem swap_not_in_gl4_orbit_of_pfaffian_union
    (M₁ M₂ M₃ M₄ : Mat2)
    (h₁ : M₁.det ≠ 0) (h₂ : M₂.det ≠ 0) (h₃ : M₃.det ≠ 0) (h₄ : M₄.det ≠ 0)
    {v : Tensor4} (hv : InPfaffianUnion v) :
    v ≠ act4 M₁ M₂ M₃ M₄ swapTensor := by
  intro heq
  have hzero : invF v = 0 := invF_eq_zero_of_inPfaffianUnion hv
  rw [heq, invF_act4, invF_swap] at hzero
  have hprod : (M₁.det * M₂.det * M₃.det * M₄.det) ^ 3 * 4 ≠ 0 :=
    mul_ne_zero (pow_ne_zero 3 (mul_ne_zero (mul_ne_zero (mul_ne_zero h₁ h₂) h₃) h₄)) (by norm_num)
  exact hprod hzero

/-- Stronger reverse direction: for ALL $2 \times 2$ matrices $M_1, M_2, M_3, M_4$ (even singular!)
    and every $v \in \overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$,
    $(M_1 \otimes M_2 \otimes M_3 \otimes M_4)\,v \neq \mathrm{SWAP}$. -/
theorem swap_not_eq_act4_of_inPfaffianUnion
    (M₁ M₂ M₃ M₄ : Mat2)
    {v : Tensor4} (hv : InPfaffianUnion v) :
    act4 M₁ M₂ M₃ M₄ v ≠ swapTensor := by
  intro heq
  have hzero : invF (act4 M₁ M₂ M₃ M₄ v) = 0 := by
    rw [invF_act4, invF_eq_zero_of_inPfaffianUnion hv, mul_zero]
  rw [heq] at hzero
  exact invF_swap_ne_zero hzero

/-- The full $\mathrm{GL}(2,\mathbb{C})^4$-orbit of
    $\overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$. -/
def GL4OrbitPfaffianUnion : Set Tensor4 :=
  { t | ∃ (M₁ M₂ M₃ M₄ : Mat2),
      M₁.det ≠ 0 ∧ M₂.det ≠ 0 ∧ M₃.det ≠ 0 ∧ M₄.det ≠ 0 ∧
      ∃ v : Tensor4, InPfaffianUnion v ∧ t = act4 M₁ M₂ M₃ M₄ v }

private lemma continuous_coord (i j k l : Fin 2) : Continuous (fun v : Tensor4 => v i j k l) :=
  ((continuous_apply l).comp ((continuous_apply k).comp
    ((continuous_apply j).comp (continuous_apply i))))

lemma continuous_invH : Continuous invH := by
  unfold invH
  have c := continuous_coord
  fun_prop

lemma continuous_invL : Continuous invL := by
  have hrew : invL = fun v =>
      ((Matrix.reindex fin4EquivPair.symm fin4EquivPair.symm (mat1234 v)).det) := by
    funext v
    exact (Matrix.det_reindex_self fin4EquivPair.symm (mat1234 v)).symm
  rw [hrew]
  simp_rw [det_fin_four]
  have c := continuous_coord
  simp only [Matrix.reindex_apply, Matrix.submatrix_apply, Equiv.symm_symm,
    fin4EquivPair, Equiv.coe_fn_mk, mat1234]
  fun_prop

lemma continuous_invD6 : Continuous invD6 := by
  unfold invD6
  simp_rw [Matrix.det_fin_three]
  simp only [matS, tensorT_expand]
  have c := continuous_coord
  fun_prop

lemma continuous_invF : Continuous invF := by
  unfold invF
  exact continuous_invD6.add ((continuous_const.mul continuous_invH).mul continuous_invL)

/-- **Orbit-Closure Impossibility (`PROOF.md` Remark after Theorem 1):**
    `SWAP` does not even lie in the Euclidean (hence Zariski) closure of
    $\mathrm{GL}(2,\mathbb{C})^4 \cdot (\overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4})$. -/
theorem swap_not_in_closure_gl4_orbit_of_pfaffian_union :
    swapTensor ∉ closure GL4OrbitPfaffianUnion := by
  have hsub : GL4OrbitPfaffianUnion ⊆ invF ⁻¹' {0} := by
    rintro t ⟨M₁, M₂, M₃, M₄, _, _, _, _, v, hv, rfl⟩
    simp [Set.mem_preimage, Set.mem_singleton_iff, invF_act4, invF_eq_zero_of_inPfaffianUnion hv]
  have hclosed : IsClosed (invF ⁻¹' ({0} : Set ℂ)) :=
    isClosed_singleton.preimage continuous_invF
  intro hmem
  have hzero : invF swapTensor = 0 :=
    (closure_minimal hsub hclosed hmem)
  exact invF_swap_ne_zero hzero

/-! ## Section 3: Lemma 1 — Disconnected Matricization Rank Obstruction -/

/-- Evaluate a `Tensor4` at an index tuple `x : Fin 4 → Fin 2`. -/
def eval4 (v : Tensor4) (x : Fin 4 → Fin 2) : ℂ :=
  v (x 0) (x 1) (x 2) (x 3)

/-- Splice two index tuples across a bipartition `U ⊆ Fin 4`: take `x` on `U` and `y` outside `U`. -/
def splice (U : Finset (Fin 4)) (x y : Fin 4 → Fin 2) : Fin 4 → Fin 2 :=
  fun r => if r ∈ U then x r else y r

/-- The $2 \times 2$ minor of the matricization of `v` across bipartition `U | Uᶜ` at rows/columns
    determined by `x, y : Fin 4 → Fin 2`. -/
def minor2x2 (U : Finset (Fin 4)) (v : Tensor4) (x y : Fin 4 → Fin 2) : ℂ :=
  eval4 v x * eval4 v y - eval4 v (splice U x y) * eval4 v (splice U y x)

/-- Matricization rank $\le 1$ across `U | Uᶜ`: all $2 \times 2$ minors vanish. -/
def HasRankLeOneAcross (U : Finset (Fin 4)) (v : Tensor4) : Prop :=
  ∀ x y : Fin 4 → Fin 2, minor2x2 U v x y = 0

/-- Exact tensor-product factorization across `U | Uᶜ`: $v = T_U \otimes T_{U^c}$. -/
def FactorizesAcross (U : Finset (Fin 4)) (v : Tensor4) : Prop :=
  ∃ f g : (Fin 4 → Fin 2) → ℂ,
    (∀ x y, (∀ r ∈ U, x r = y r) → f x = f y) ∧
    (∀ x y, (∀ r ∉ U, x r = y r) → g x = g y) ∧
    (∀ x, eval4 v x = f x * g x)

/-- Over $\mathbb{C}$, tensor factorization across `U | Uᶜ` is equivalent to vanishing of all
    $2 \times 2$ minors (matricization rank $\le 1$). -/
theorem factorizesAcross_iff_hasRankLeOneAcross (U : Finset (Fin 4)) (v : Tensor4) :
    FactorizesAcross U v ↔ HasRankLeOneAcross U v := by
  constructor
  · rintro ⟨f, g, hf, hg, hfg⟩ x y
    unfold minor2x2
    have hfx : f (splice U x y) = f x := hf _ _ (fun r hr => by simp [splice, hr])
    have hfy : f (splice U y x) = f y := hf _ _ (fun r hr => by simp [splice, hr])
    have hgy : g (splice U x y) = g y := hg _ _ (fun r hr => by simp [splice, hr])
    have hgx : g (splice U y x) = g x := hg _ _ (fun r hr => by simp [splice, hr])
    rw [hfg x, hfg y, hfg (splice U x y), hfg (splice U y x), hfx, hfy, hgy, hgx]
    ring
  · intro hminor
    by_cases hzero : ∀ x, eval4 v x = 0
    · exact ⟨fun _ => 0, fun _ => 0, fun _ _ _ => rfl, fun _ _ _ => rfl,
        fun x => by simp [hzero x]⟩
    · push Not at hzero
      rcases hzero with ⟨x₀, hx₀⟩
      refine ⟨fun x => eval4 v (splice U x x₀) / eval4 v x₀,
              fun y => eval4 v (splice U x₀ y), ?_, ?_, ?_⟩
      · intro x y hxy
        have hsp : splice U x x₀ = splice U y x₀ := by
          funext r
          simp only [splice]
          split_ifs with hr
          · exact hxy r hr
          · rfl
        dsimp only
        rw [hsp]
      · intro x y hxy
        have hsp : splice U x₀ x = splice U x₀ y := by
          funext r
          simp only [splice]
          split_ifs with hr
          · rfl
          · exact hxy r hr
        dsimp only
        rw [hsp]
      · intro x
        have hm := hminor x x₀
        unfold minor2x2 at hm
        have hmul : eval4 v x * eval4 v x₀ = eval4 v (splice U x x₀) * eval4 v (splice U x₀ x) :=
          sub_eq_zero.mp hm
        field_simp [hx₀]
        exact hmul

private lemma eval4_actLeg0 (M : Mat2) (v : Tensor4) (x : Fin 4 → Fin 2) :
    eval4 (actLeg0 M v) x = ∑ i' : Fin 2, M (x 0) i' * eval4 v (Function.update x 0 i') := by
  simp [eval4, actLeg0, Fin.sum_univ_two]

private lemma eval4_actLeg1 (M : Mat2) (v : Tensor4) (x : Fin 4 → Fin 2) :
    eval4 (actLeg1 M v) x = ∑ j' : Fin 2, M (x 1) j' * eval4 v (Function.update x 1 j') := by
  simp [eval4, actLeg1, Fin.sum_univ_two]

private lemma eval4_actLeg2 (M : Mat2) (v : Tensor4) (x : Fin 4 → Fin 2) :
    eval4 (actLeg2 M v) x = ∑ k' : Fin 2, M (x 2) k' * eval4 v (Function.update x 2 k') := by
  simp [eval4, actLeg2, Fin.sum_univ_two]

private lemma eval4_actLeg3 (M : Mat2) (v : Tensor4) (x : Fin 4 → Fin 2) :
    eval4 (actLeg3 M v) x = ∑ l' : Fin 2, M (x 3) l' * eval4 v (Function.update x 3 l') := by
  simp [eval4, actLeg3, Fin.sum_univ_two]

private lemma factorizesAcross_actLeg_aux (U : Finset (Fin 4)) (r₀ : Fin 4) (M : Mat2)
    (v w : Tensor4)
    (hstep : ∀ x, eval4 w x = ∑ b : Fin 2, M (x r₀) b * eval4 v (Function.update x r₀ b))
    (hv : FactorizesAcross U v) : FactorizesAcross U w := by
  rcases hv with ⟨f, g, hf, hg, hfg⟩
  by_cases hr₀ : r₀ ∈ U
  · refine ⟨fun x => ∑ b : Fin 2, M (x r₀) b * f (Function.update x r₀ b), g, ?_, hg, ?_⟩
    · intro x y hxy
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [hxy r₀ hr₀]
      congr 1
      apply hf
      intro r hr
      by_cases hrr : r = r₀
      · subst hrr; simp
      · simp [Function.update, hrr, hxy r hr]
    · intro x
      rw [hstep x, Finset.sum_mul]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [hfg (Function.update x r₀ b)]
      have hgx : g (Function.update x r₀ b) = g x := by
        apply hg
        intro r hr
        have hne : r ≠ r₀ := fun h => hr (h ▸ hr₀)
        simp [Function.update, hne]
      rw [hgx, mul_assoc]
  · refine ⟨f, fun x => ∑ b : Fin 2, M (x r₀) b * g (Function.update x r₀ b), hf, ?_, ?_⟩
    · intro x y hxy
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [hxy r₀ hr₀]
      congr 1
      apply hg
      intro r hr
      by_cases hrr : r = r₀
      · subst hrr; simp
      · simp [Function.update, hrr, hxy r hr]
    · intro x
      rw [hstep x, Finset.mul_sum]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [hfg (Function.update x r₀ b)]
      have hfx : f (Function.update x r₀ b) = f x := by
        apply hf
        intro r hr
        have hne : r ≠ r₀ := fun h => hr₀ (h ▸ hr)
        simp [Function.update, hne]
      rw [hfx]
      ring

theorem factorizesAcross_act4 (U : Finset (Fin 4)) (M₁ M₂ M₃ M₄ : Mat2) {v : Tensor4}
    (hv : FactorizesAcross U v) : FactorizesAcross U (act4 M₁ M₂ M₃ M₄ v) := by
  rw [act4_eq_comp]
  exact factorizesAcross_actLeg_aux U 0 M₁ _ _ (eval4_actLeg0 M₁ _)
    (factorizesAcross_actLeg_aux U 1 M₂ _ _ (eval4_actLeg1 M₂ _)
      (factorizesAcross_actLeg_aux U 2 M₃ _ _ (eval4_actLeg2 M₃ _)
        (factorizesAcross_actLeg_aux U 3 M₄ _ _ (eval4_actLeg3 M₄ _) hv)))

theorem hasRankLeOneAcross_act4 (U : Finset (Fin 4)) (M₁ M₂ M₃ M₄ : Mat2) {v : Tensor4}
    (hv : HasRankLeOneAcross U v) : HasRankLeOneAcross U (act4 M₁ M₂ M₃ M₄ v) :=
  (factorizesAcross_iff_hasRankLeOneAcross U _).mp
    (factorizesAcross_act4 U M₁ M₂ M₃ M₄ ((factorizesAcross_iff_hasRankLeOneAcross U v).mpr hv))

/-- Non-crossing nontrivial bipartitions of the cyclic 4-cycle `(0, 1, 2, 3)`:
    every nontrivial cut except the crossing partition `{0, 2} | {1, 3}`. -/
def IsNonCrossingNontrivialCut (U : Finset (Fin 4)) : Prop :=
  U.Nonempty ∧ U ≠ Finset.univ ∧ U ≠ ({0, 2} : Finset (Fin 4)) ∧ U ≠ ({1, 3} : Finset (Fin 4))

lemma minor2x2_compl (U : Finset (Fin 4)) (v : Tensor4) (x y : Fin 4 → Fin 2) :
    minor2x2 Uᶜ v x y = minor2x2 U v x y := by
  unfold minor2x2
  have h1 : splice Uᶜ x y = splice U y x := by
    funext r; by_cases hr : r ∈ U <;> simp [splice, hr]
  have h2 : splice Uᶜ y x = splice U x y := by
    funext r; by_cases hr : r ∈ U <;> simp [splice, hr]
  rw [h1, h2, mul_comm (eval4 v (splice U y x))]

lemma swap_minor_cut12_34 :
    minor2x2 ({0, 1} : Finset (Fin 4)) swapTensor ![0, 0, 0, 0] ![1, 1, 1, 1] = 1 := by
  simp [minor2x2, eval4, splice, swapTensor]

lemma swap_minor_cut14_23 :
    minor2x2 ({0, 3} : Finset (Fin 4)) swapTensor ![0, 0, 0, 0] ![1, 1, 1, 1] = 1 := by
  simp [minor2x2, eval4, splice, swapTensor]

lemma swap_minor_cut0 :
    minor2x2 ({0} : Finset (Fin 4)) swapTensor ![0, 0, 0, 0] ![1, 0, 1, 0] = 1 := by
  simp [minor2x2, eval4, splice, swapTensor]

lemma swap_minor_cut1 :
    minor2x2 ({1} : Finset (Fin 4)) swapTensor ![0, 0, 0, 0] ![0, 1, 0, 1] = 1 := by
  simp [minor2x2, eval4, splice, swapTensor]

lemma swap_minor_cut2 :
    minor2x2 ({2} : Finset (Fin 4)) swapTensor ![0, 0, 0, 0] ![1, 0, 1, 0] = 1 := by
  simp [minor2x2, eval4, splice, swapTensor]

lemma swap_minor_cut3 :
    minor2x2 ({3} : Finset (Fin 4)) swapTensor ![0, 0, 0, 0] ![0, 1, 0, 1] = 1 := by
  simp [minor2x2, eval4, splice, swapTensor]

/-- Every non-crossing nontrivial bipartition `U ⊆ Fin 4` has a nonzero $2 \times 2$ minor of
    `SWAP` (hence `SWAP` has matricization rank $> 1$ across `U | Uᶜ`). -/
theorem swap_has_nonzero_minor_of_nonCrossing {U : Finset (Fin 4)}
    (hU : IsNonCrossingNontrivialCut U) :
    ∃ x y : Fin 4 → Fin 2, minor2x2 U swapTensor x y ≠ 0 := by
  have hcases :
      U = {0} ∨ U = {1} ∨ U = {2} ∨ U = {3} ∨
      U = {0, 1} ∨ U = {0, 3} ∨
      Uᶜ = {0} ∨ Uᶜ = {1} ∨ Uᶜ = {2} ∨ Uᶜ = {3} ∨
      Uᶜ = {0, 1} ∨ Uᶜ = {0, 3} := by
    revert hU
    unfold IsNonCrossingNontrivialCut
    decide +revert
  rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | h | h | h | h | h | h
  · exact ⟨![0, 0, 0, 0], ![1, 0, 1, 0], by rw [swap_minor_cut0]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![0, 1, 0, 1], by rw [swap_minor_cut1]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![1, 0, 1, 0], by rw [swap_minor_cut2]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![0, 1, 0, 1], by rw [swap_minor_cut3]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![1, 1, 1, 1], by rw [swap_minor_cut12_34]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![1, 1, 1, 1], by rw [swap_minor_cut14_23]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![1, 0, 1, 0], by rw [← minor2x2_compl, h, swap_minor_cut0]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![0, 1, 0, 1], by rw [← minor2x2_compl, h, swap_minor_cut1]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![1, 0, 1, 0], by rw [← minor2x2_compl, h, swap_minor_cut2]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![0, 1, 0, 1], by rw [← minor2x2_compl, h, swap_minor_cut3]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![1, 1, 1, 1], by rw [← minor2x2_compl, h, swap_minor_cut12_34]; norm_num⟩
  · exact ⟨![0, 0, 0, 0], ![1, 1, 1, 1], by rw [← minor2x2_compl, h, swap_minor_cut14_23]; norm_num⟩

/-- Exact $4 \times 4$ matricization of `SWAP` across $\{1,4\} \mid \{2,3\}$ also has full rank 4
    ($\det = -1 \neq 0$). -/
def mat1423 (v : Tensor4) : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  fun p q => v p.1 q.1 q.2 p.2

lemma det_mat1423_swap : (mat1423 swapTensor).det = -1 := by
  rw [← Matrix.det_reindex_self fin4EquivPair.symm (mat1423 swapTensor), det_fin_four]
  simp [Matrix.reindex_apply, Matrix.submatrix_apply, fin4EquivPair, mat1423, swapTensor]

/-- Helper: inverting a single invertible $2 \times 2$ matrix via its classical adjugate. -/
def inv2 (M : Mat2) : Mat2 :=
  fun i j =>
    M.det⁻¹ *
      match i, j with
      | 0, 0 => M 1 1
      | 0, 1 => -M 0 1
      | 1, 0 => -M 1 0
      | 1, 1 => M 0 0

lemma inv2_mul_self {M : Mat2} (hM : M.det ≠ 0) : inv2 M * M = 1 := by
  ext i j
  have hd : M 0 0 * M 1 1 - M 0 1 * M 1 0 ≠ 0 := by
    simpa [Matrix.det_fin_two] using hM
  fin_cases i <;> fin_cases j <;>
    simp only [inv2, Matrix.mul_apply, Matrix.one_apply, Matrix.det_fin_two, Fin.sum_univ_two,
      Fin.isValue, Fin.mk_zero, Fin.mk_one, ↓reduceIte, zero_ne_one, one_ne_zero] <;>
    field_simp [hd] <;> ring

lemma act4_inv2_left {M₁ M₂ M₃ M₄ : Mat2}
    (h₁ : M₁.det ≠ 0) (h₂ : M₂.det ≠ 0) (h₃ : M₃.det ≠ 0) (h₄ : M₄.det ≠ 0) (v : Tensor4) :
    act4 (inv2 M₁) (inv2 M₂) (inv2 M₃) (inv2 M₄) (act4 M₁ M₂ M₃ M₄ v) = v := by
  rw [← act4_mul, inv2_mul_self h₁, inv2_mul_self h₂, inv2_mul_self h₃, inv2_mul_self h₄, act4_one]

/-- **Lemma 1 (Disconnected Fragments Cannot Simulate `SWAP`):**
    No tensor `T` of matricization rank $\le 1$ across any non-crossing nontrivial bipartition `U`
    can equal $(M_1 \otimes M_2 \otimes M_3 \otimes M_4)\,\mathrm{SWAP}$ for invertible
    $M_1, M_2, M_3, M_4 \in \mathrm{GL}(2,\mathbb{C})$. -/
theorem swap_not_gl4_image_of_rank_le_one
    {U : Finset (Fin 4)} (hU : IsNonCrossingNontrivialCut U)
    {T : Tensor4} (hT : HasRankLeOneAcross U T)
    (M₁ M₂ M₃ M₄ : Mat2)
    (h₁ : M₁.det ≠ 0) (h₂ : M₂.det ≠ 0) (h₃ : M₃.det ≠ 0) (h₄ : M₄.det ≠ 0) :
    T ≠ act4 M₁ M₂ M₃ M₄ swapTensor := by
  intro heq
  have hswap : HasRankLeOneAcross U swapTensor := by
    have hinv := hasRankLeOneAcross_act4 U (inv2 M₁) (inv2 M₂) (inv2 M₃) (inv2 M₄) hT
    rw [heq, act4_inv2_left h₁ h₂ h₃ h₄] at hinv
    exact hinv
  rcases swap_has_nonzero_minor_of_nonCrossing hU with ⟨x, y, hne⟩
  exact hne (hswap x y)

theorem swap_not_eq_act4_of_rank_le_one
    {U : Finset (Fin 4)} (hU : IsNonCrossingNontrivialCut U)
    {T : Tensor4} (hT : HasRankLeOneAcross U T)
    (M₁ M₂ M₃ M₄ : Mat2) :
    act4 M₁ M₂ M₃ M₄ T ≠ swapTensor := by
  intro heq
  have hswap : HasRankLeOneAcross U swapTensor := by
    rw [← heq]
    exact hasRankLeOneAcross_act4 U M₁ M₂ M₃ M₄ hT
  rcases swap_has_nonzero_minor_of_nonCrossing hU with ⟨x, y, hne⟩
  exact hne (hswap x y)

/-! ## Section 4: 3-Edge Parity Gadget (Lemma 2 Step 2) & Theorem 2 (`Theorem 4.4` Dangling Wires) -/

/-- 2-arity Pfaffian gate $\mathrm{sPf}(M) = |00\rangle + M_{01}|11\rangle$. -/
def sPf2 (M : Mat2) : Fin 2 → Fin 2 → ℂ :=
  fun a b =>
    match a.val, b.val with
    | 0, 0 => 1
    | 1, 1 => M 0 1
    | _, _ => 0

/-- 2-arity Pfaffian cogate $\mathrm{sPf}^*(M) = M_{01}\langle 00| + \langle 11|$. -/
def sPfDual2 (M : Mat2) : Fin 2 → Fin 2 → ℂ :=
  fun a b =>
    match a.val, b.val with
    | 0, 0 => M 0 1
    | 1, 1 => 1
    | _, _ => 0

/-- 3-arity Pfaffian gate $\mathrm{sPf}(M) = |000\rangle + M_{01}|110\rangle + M_{02}|101\rangle + M_{12}|011\rangle$. -/
def sPf3 (M : Matrix (Fin 3) (Fin 3) ℂ) : Fin 2 → Fin 2 → Fin 2 → ℂ :=
  fun a b c =>
    match a.val, b.val, c.val with
    | 0, 0, 0 => 1
    | 1, 1, 0 => M 0 1
    | 1, 0, 1 => M 0 2
    | 0, 1, 1 => M 1 2
    | _, _, _ => 0

/-- 1-arity Pfaffian cogate $\mathrm{sPf}^*([0]) = \langle 1|$. -/
def sPfDual1 (_M : Matrix (Fin 1) (Fin 1) ℂ) : Fin 2 → ℂ :=
  fun a => if a = 1 then 1 else 0

/-- **Lemma 2, Step 1:** Contracting any 1-qubit bra with the 2-arity Pfaffian gate
    $I_2 = \mathrm{sPf}(\varepsilon) = |00\rangle + |11\rangle$ is the identity map. -/
lemma step1_identity_gadget (ψ : Fin 2 → ℂ) (a : Fin 2) :
    ∑ b : Fin 2, ψ b * sPf2 epsMat b a = ψ a := by
  fin_cases a <;> simp [sPf2, epsMat, Fin.sum_univ_two]

/-- Skew-symmetric $3 \times 3$ matrix for the auxiliary 3-arity gate $G_{\mathrm{aux}}$ in Lemma 2 Step 2. -/
def xiAux : Matrix (Fin 3) (Fin 3) ℂ :=
  !![0, 1, 1; -1, 0, 1; -1, -1, 0]

lemma xiAux_skew : xiAuxᵀ = -xiAux := by
  ext r c
  fin_cases r <;> fin_cases c <;> simp [xiAux]

/-- The 2-arity cogate $C_{\mathrm{id}} = \mathrm{sPf}^*(\varepsilon) = \langle 00| + \langle 11|$. -/
def cId : Fin 2 → Fin 2 → ℂ := sPfDual2 epsMat

/-- The 3-arity gate $G_{\mathrm{aux}} = \mathrm{sPf}(\Xi_{\mathrm{aux}}) = |000\rangle + |110\rangle + |101\rangle + |011\rangle$. -/
def gAux : Fin 2 → Fin 2 → Fin 2 → ℂ := sPf3 xiAux

/-- The 1-arity cogate $C_{\mathrm{aux}} = \mathrm{sPf}^*([0]) = \langle 1|$. -/
def cAux : Fin 2 → ℂ := sPfDual1 0

/-- Linear operator induced by contracting the 3-edge planar Pfaffian parity gadget
    $(C_{\mathrm{id}}, G_{\mathrm{aux}}, C_{\mathrm{aux}})$ along internal edges $e_1''$ and $e_5$. -/
def parityGadgetOp : Mat2 :=
  fun e₁' e₁ => ∑ e₁'' : Fin 2, ∑ e₅ : Fin 2, cId e₁ e₁'' * gAux e₁' e₁'' e₅ * cAux e₅

/-- **Lemma 2, Step 2:** The 3-edge planar Pfaffian parity gadget implements the exact Pauli $X$
    bit-flip operator $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ while increasing $m_{\mathrm{int}}$ by $3$. -/
theorem parityGadgetOp_eq_pauliX : parityGadgetOp = pauliX := by
  ext e₁' e₁
  fin_cases e₁' <;> fin_cases e₁ <;>
    simp [parityGadgetOp, cId, gAux, cAux, sPfDual2, sPf3, sPfDual1, epsMat, xiAux, pauliX,
      Fin.sum_univ_two]

theorem contract_parityGadget_leg0 (v : Tensor4) :
    actLeg0 parityGadgetOp v = act4 pauliX 1 1 1 v := by
  rw [parityGadgetOp_eq_pauliX, act4_eq_comp, actLeg3_one, actLeg2_one, actLeg1_one]

/-- **Lemma 2 Sign-Factoring Identity:**
    $(-1)^{p_a + p_b + 1} = (-1)^{p_a + a} (-1)^{p_b + b} (-1)^{a + b + 1}$. -/
lemma lemma2_sign_factoring (p_a p_b a b : ℕ) :
    ((-1 : ℂ) ^ (p_a + p_b + 1)) =
      ((-1 : ℂ) ^ (p_a + a)) * ((-1 : ℂ) ^ (p_b + b)) * ((-1 : ℂ) ^ (a + b + 1)) := by
  have h : (p_a + a) + (p_b + b) + (a + b + 1) = (p_a + p_b + 1) + 2 * (a + b) := by omega
  calc ((-1 : ℂ) ^ (p_a + p_b + 1))
      = (-1 : ℂ) ^ (p_a + p_b + 1) * ((-1 : ℂ) ^ 2) ^ (a + b) := by norm_num
    _ = (-1 : ℂ) ^ ((p_a + p_b + 1) + 2 * (a + b)) := by rw [← pow_mul, ← pow_add]
    _ = (-1 : ℂ) ^ ((p_a + a) + (p_b + b) + (a + b + 1)) := by rw [← h]
    _ = ((-1 : ℂ) ^ (p_a + a)) * ((-1 : ℂ) ^ (p_b + b)) * ((-1 : ℂ) ^ (a + b + 1)) := by
        rw [pow_add, pow_add]

/-! ### Theorem 2: 1-Arity Pfaffian Parity and `Theorem 4.4` Dangling-Wire Impossibility -/

/-- Hamming weight of a binary assignment on `m` internal edges. -/
def hammingWeight {m : ℕ} (x : Fin m → Fin 2) : ℕ :=
  ∑ i : Fin m, (x i).val

/-- Contraction of a 1-external-leg bipartite fragment with `m` internal edges, gate tensor `G`,
    and internal cogate tensor `C`. -/
def contract1 (m : ℕ) (G : Fin 2 → (Fin m → Fin 2) → ℂ) (C : (Fin m → Fin 2) → ℂ) : Fin 2 → ℂ :=
  fun b => ∑ x : Fin m → Fin 2, G b x * C x

/-- Computational basis vectors $|0\rangle, |1\rangle \in \mathbb{C}^2$. -/
def ket0 : Fin 2 → ℂ := ![1, 0]
def ket1 : Fin 2 → ℂ := ![0, 1]

/-- Membership in the coordinate-axis union $\mathbb{C}|0\rangle \cup \mathbb{C}|1\rangle$. -/
def InAxisUnion (u : Fin 2 → ℂ) : Prop :=
  u 0 = 0 ∨ u 1 = 0

lemma inAxisUnion_iff_exists_smul (u : Fin 2 → ℂ) :
    InAxisUnion u ↔ (∃ α : ℂ, u = α • ket0) ∨ (∃ α : ℂ, u = α • ket1) := by
  constructor
  · rintro (h0 | h1)
    · refine Or.inr ⟨u 1, ?_⟩
      funext i; fin_cases i <;> simp [ket1, h0]
    · refine Or.inl ⟨u 0, ?_⟩
      funext i; fin_cases i <;> simp [ket0, h1]
  · rintro (⟨α, rfl⟩ | ⟨α, rfl⟩)
    · exact Or.inr (by simp [ket0])
    · exact Or.inl (by simp [ket1])

/-- **1-Arity Parity Lemma (Even $m_{\mathrm{int}}$):**
    Any 1-external-leg bipartite Pfaffian fragment with even internal edge count contracts to
    a multiple of $|0\rangle$ (its $|1\rangle$-coordinate vanishes). -/
theorem contract1_parity_even (m : ℕ) (hm : Even m)
    (G : Fin 2 → (Fin m → Fin 2) → ℂ) (C : (Fin m → Fin 2) → ℂ)
    (hG : ∀ b x, Odd (b.val + hammingWeight x) → G b x = 0)
    (hC : ∀ x, ¬ (hammingWeight x % 2 = m % 2) → C x = 0) :
    contract1 m G C 1 = 0 := by
  unfold contract1
  refine Finset.sum_eq_zero fun x _ => ?_
  by_cases hwx : hammingWeight x % 2 = m % 2
  · have hm0 : m % 2 = 0 := Nat.even_iff.mp hm
    have hodd : Odd ((1 : Fin 2).val + hammingWeight x) := by
      rw [Nat.odd_iff]
      simp only [Fin.val_one]
      omega
    rw [hG 1 x hodd, zero_mul]
  · rw [hC x hwx, mul_zero]

/-- **1-Arity Parity Lemma (Odd $m_{\mathrm{int}}$):**
    Any 1-external-leg bipartite Pfaffian fragment with odd internal edge count contracts to
    a multiple of $|1\rangle$ (its $|0\rangle$-coordinate vanishes). -/
theorem contract1_parity_odd (m : ℕ) (hm : Odd m)
    (G : Fin 2 → (Fin m → Fin 2) → ℂ) (C : (Fin m → Fin 2) → ℂ)
    (hG : ∀ b x, Odd (b.val + hammingWeight x) → G b x = 0)
    (hC : ∀ x, ¬ (hammingWeight x % 2 = m % 2) → C x = 0) :
    contract1 m G C 0 = 0 := by
  unfold contract1
  refine Finset.sum_eq_zero fun x _ => ?_
  by_cases hwx : hammingWeight x % 2 = m % 2
  · have hm1 : m % 2 = 1 := Nat.odd_iff.mp hm
    have hodd : Odd ((0 : Fin 2).val + hammingWeight x) := by
      rw [Nat.odd_iff]
      simp only [Fin.val_zero]
      omega
    rw [hG 0 x hodd, zero_mul]
  · rw [hC x hwx, mul_zero]

/-- **1-Arity Bipartite Pfaffian Closure:**
    Every 1-external-leg bipartite Pfaffian fragment contracts into $\mathbb{C}|0\rangle \cup \mathbb{C}|1\rangle$. -/
theorem contract1_inAxisUnion (m : ℕ)
    (G : Fin 2 → (Fin m → Fin 2) → ℂ) (C : (Fin m → Fin 2) → ℂ)
    (hG : ∀ b x, Odd (b.val + hammingWeight x) → G b x = 0)
    (hC : ∀ x, ¬ (hammingWeight x % 2 = m % 2) → C x = 0) :
    InAxisUnion (contract1 m G C) := by
  rcases Nat.even_or_odd m with hm | hm
  · exact Or.inr (contract1_parity_even m hm G C hG hC)
  · exact Or.inl (contract1_parity_odd m hm G C hG hC)

/-- Exact basis matrix $E$ on the dangling wire of $\mathrm{cg}_{\mathrm{top}}$ in
    `arXiv:1311.4066v1` Theorem 4.4 (`thm_cnot12_br`):
    $E = \begin{pmatrix} -2 & 2i \\ i/4 & -1/4 \end{pmatrix}$. -/
def matE : Mat2 :=
  !![-2, 2 * Complex.I; Complex.I / 4, -(1 / 4 : ℂ)]

/-- Exact basis matrix $F$ on the dangling wire of $\mathrm{cg}_{\mathrm{bot}}$ in
    `arXiv:1311.4066v1` Theorem 4.4 (`thm_cnot12_br`):
    $F = \begin{pmatrix} (-1+i)/2 & -1/2 \\ 1-i & -i \end{pmatrix}$. -/
def matF : Mat2 :=
  !![(-1 + Complex.I) / 2, -(1 / 2 : ℂ); 1 - Complex.I, -Complex.I]

lemma matE_det : matE.det = 1 := by
  simp only [matE, Matrix.det_fin_two, Matrix.of_apply, Matrix.cons_val',
    Matrix.cons_val_zero, Matrix.cons_val_one]
  ring_nf
  simp [Complex.I_sq]
  norm_num

lemma matF_det : matF.det = 1 := by
  simp only [matF, Matrix.det_fin_two, Matrix.of_apply, Matrix.cons_val',
    Matrix.cons_val_zero, Matrix.cons_val_one]
  ring_nf
  simp [Complex.I_sq]
  norm_num

lemma matE_mulVec_ket1_0 : (matE.mulVec ket1) 0 = 2 * Complex.I := by
  simp [matE, ket1, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

lemma matE_mulVec_ket1_1 : (matE.mulVec ket1) 1 = -(1 / 4 : ℂ) := by
  simp [matE, ket1, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

lemma matF_mulVec_ket0_0 : (matF.mulVec ket0) 0 = (-1 + Complex.I) / 2 := by
  simp [matF, ket0, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

lemma matF_mulVec_ket0_1 : (matF.mulVec ket0) 1 = 1 - Complex.I := by
  simp [matF, ket0, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

lemma matE_mulVec_ket1_both_ne_zero :
    (matE.mulVec ket1) 0 ≠ 0 ∧ (matE.mulVec ket1) 1 ≠ 0 := by
  rw [matE_mulVec_ket1_0, matE_mulVec_ket1_1]
  refine ⟨mul_ne_zero (by norm_num) Complex.I_ne_zero, by norm_num⟩

lemma matF_mulVec_ket0_both_ne_zero :
    (matF.mulVec ket0) 0 ≠ 0 ∧ (matF.mulVec ket0) 1 ≠ 0 := by
  rw [matF_mulVec_ket0_0, matF_mulVec_ket0_1]
  have h1 : (-1 + Complex.I : ℂ) ≠ 0 := by
    intro h
    have hre := congrArg Complex.re h
    simp at hre
  have h2 : (1 - Complex.I : ℂ) ≠ 0 := by
    intro h
    have hre := congrArg Complex.re h
    simp at hre
  exact ⟨div_ne_zero h1 (by norm_num), h2⟩

theorem matE_ket1_not_inAxisUnion : ¬ InAxisUnion (matE.mulVec ket1) := by
  rintro (h0 | h1)
  · exact matE_mulVec_ket1_both_ne_zero.1 h0
  · exact matE_mulVec_ket1_both_ne_zero.2 h1

theorem matF_ket0_not_inAxisUnion : ¬ InAxisUnion (matF.mulVec ket0) := by
  rintro (h0 | h1)
  · exact matF_mulVec_ket0_both_ne_zero.1 h0
  · exact matF_mulVec_ket0_both_ne_zero.2 h1

/-- **Theorem 2 (Impossibility of Fixing `Theorem 4.4` Dangling Wires):**
    No 1-arity bipartite Pfaffian fragment can produce any nonzero scalar multiple of
    $E|1\rangle$ (for $\mathrm{cg}_{\mathrm{top}}$) or $F|0\rangle$ (for $\mathrm{cg}_{\mathrm{bot}}$). -/
theorem theorem44_dangling_wires_impossible (m : ℕ)
    (G : Fin 2 → (Fin m → Fin 2) → ℂ) (C : (Fin m → Fin 2) → ℂ)
    (hG : ∀ b x, Odd (b.val + hammingWeight x) → G b x = 0)
    (hC : ∀ x, ¬ (hammingWeight x % 2 = m % 2) → C x = 0)
    {c : ℂ} (hc : c ≠ 0) :
    contract1 m G C ≠ c • (matE.mulVec ket1) ∧
    contract1 m G C ≠ c • (matF.mulVec ket0) := by
  have haxis := contract1_inAxisUnion m G C hG hC
  refine ⟨?_, ?_⟩
  · intro heq
    rw [heq] at haxis
    rcases haxis with h0 | h1
    · simp only [Pi.smul_apply, smul_eq_mul, mul_eq_zero] at h0
      exact matE_mulVec_ket1_both_ne_zero.1 (h0.resolve_left hc)
    · simp only [Pi.smul_apply, smul_eq_mul, mul_eq_zero] at h1
      exact matE_mulVec_ket1_both_ne_zero.2 (h1.resolve_left hc)
  · intro heq
    rw [heq] at haxis
    rcases haxis with h0 | h1
    · simp only [Pi.smul_apply, smul_eq_mul, mul_eq_zero] at h0
      exact matF_mulVec_ket0_both_ne_zero.1 (h0.resolve_left hc)
    · simp only [Pi.smul_apply, smul_eq_mul, mul_eq_zero] at h1
      exact matF_mulVec_ket0_both_ne_zero.2 (h1.resolve_left hc)

end

end OpenMath.Margulies13114066PfaffianSwap
