import Mathlib.Analysis.Matrix.Spectrum
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.ZMod.Basic
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.LinearAlgebra.FreeModule.Finite.Matrix
import Mathlib.LinearAlgebra.Matrix.Charpoly.Basic
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.ToLin
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Refutation of `rigidity-tensors-disjointness-vol-r1`

Lean 4 formalization of the counterexample refuting the conjecture
`rigidity-tensors-disjointness-vol-r1` (`CONJECTURE.md` / `COUNTEREXAMPLE.md`):

> For every positive integer `N ≥ 1` and every Boolean matrix `M ∈ {0, 1}^{N × N}`,
> `S_{ℝ, 1/2}(M) ≥ ‖M‖_{S_{6/5}}`.

We formalize verbatim:
- Depth-2 synchronous real linear circuits `C = (A, B)`, wire size `S(C) = nnz(A) + nnz(B)`,
  minimum wire size `S_ℝ(M)`, balanced `(1/2)`-volume `ρ_C(1/2)`, and `S_{ℝ, 1/2}(M)`.
- Schatten-`p` norm `‖M‖_{S_p} = (∑ i, σ_i(M)^p)^(1/p)` where `σ_i(M)` are the nonnegative
  square roots of the eigenvalues of `Mᵀ * M`.

We then construct the symmetric Boolean matrix family `M_d ∈ {0, 1}^{2^{d^2} × 2^{d^2}}`
indexed by `G_d = 𝔽_2^{d × d}` with `M_d[X, Y] = 1[det_{𝔽_2}(X + Y) ≠ 0]` and prove:
- **Lemma 1:** 2-Pascal recurrence, Cauchy 2-binomial identity, and exact subspace / `GL_d(𝔽_2)`
  counting over `𝔽_2`.
- **Lemma 2:** Explicit depth-2 circuit computing `M_d` with `ρ_C(1/2) = r(d, 2) · 2^{d^2}`
  and `S(C) = 2 · r(d, 2) · 2^{d^2}`.
- **Lemma 3:** Exact real Walsh–Hadamard orthonormal eigenbasis and eigenvalues `λ_W` of `M_d`,
  yielding `|λ_W| = 2^{C(d, 2)}` for all `W ∈ GL_d(𝔽_2)` and
  `‖M_d‖_{S_p} ≥ |GL_d(𝔽_2)|^{1/p} · 2^{C(d, 2)}`.
- **Theorem 1:** Concrete refutation at `d = 11`, `N = 2^121`, showing
  `3^{1/6} · S_{ℝ, 1/2}(M_11) < ‖M_11‖_{S_{6/5}}` and hence `S_{ℝ, 1/2}(M_11) < ‖M_11‖_{S_{6/5}}`.
- **Theorem 2:** Asymptotic refutation for every Schatten exponent `p ∈ [1, 4/3)` and every
  constant `c > 0`, even for full depth-2 wire size `S_ℝ(M_d)`.
-/

open scoped Matrix BigOperators Classical

namespace OpenMath.RigidityTensorsDisjointnessVolR1

/-! ## Section 1: Formal Definitions from `CONJECTURE.md` -/

section CoreDefinitions

/-- Number of nonzero real entries in a length-`m` vector. -/
noncomputable def nnzVec {m : ℕ} (v : Fin m → ℝ) : ℕ :=
  (Finset.univ.filter (fun i : Fin m => v i ≠ 0)).card

/-- Number of nonzero real entries in an `m × n` real matrix. -/
noncomputable def nnzMat {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) : ℕ :=
  (Finset.univ.filter (fun p : Fin m × Fin n => A p.1 p.2 ≠ 0)).card

lemma nnzMat_eq_sum_cols {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    nnzMat A = ∑ k : Fin n, nnzVec (fun i => A i k) := by
  classical
  simp only [nnzMat, nnzVec, Finset.card_filter]
  exact Fintype.sum_prod_type_right _

lemma nnzMat_eq_sum_rows {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    nnzMat A = ∑ k : Fin m, nnzVec (fun j => A k j) := by
  classical
  simp only [nnzMat, nnzVec, Finset.card_filter]
  exact Fintype.sum_prod_type _

/-- A depth-2 synchronous linear circuit over `ℝ` for `N × N` matrices is a pair `(A, B)`
with `A ∈ ℝ^{N × w}` and `B ∈ ℝ^{w × N}` (`w : ℕ`). -/
structure Depth2Circuit (N : ℕ) where
  width : ℕ
  A : Matrix (Fin N) (Fin width) ℝ
  B : Matrix (Fin width) (Fin N) ℝ

/-- `C` computes `M` iff `A * B = M`. -/
def Depth2Circuit.computes {N : ℕ} (C : Depth2Circuit N) (M : Matrix (Fin N) (Fin N) ℝ) : Prop :=
  C.A * C.B = M

/-- Wire size `S(C) := nnz(A) + nnz(B)`. -/
noncomputable def Depth2Circuit.wireSize {N : ℕ} (C : Depth2Circuit N) : ℕ :=
  nnzMat C.A + nnzMat C.B

/-- Balanced `(1/2)`-volume `ρ_C(1/2) := ∑_{k=1}^w √(nnz(A[*, k]) · nnz(B[k, *]))`. -/
noncomputable def Depth2Circuit.halfVolume {N : ℕ} (C : Depth2Circuit N) : ℝ :=
  ∑ k : Fin C.width,
    Real.sqrt (((nnzVec (fun i => C.A i k) * nnzVec (fun j => C.B k j)) : ℕ) : ℝ)

/-- Minimum depth-2 real wire size `S_ℝ(M) := min_{A B = M} S(C)`. -/
noncomputable def realWireSize {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) : ℕ :=
  sInf { s : ℕ | ∃ C : Depth2Circuit N, C.computes M ∧ C.wireSize = s }

/-- Real `(1/2)`-volume complexity `S_{ℝ, 1/2}(M) := inf_{A B = M} ρ_C(1/2)`. -/
noncomputable def realHalfVolume {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) : ℝ :=
  sInf { r : ℝ | ∃ C : Depth2Circuit N, C.computes M ∧ C.halfVolume = r }

lemma Depth2Circuit.halfVolume_nonneg {N : ℕ} (C : Depth2Circuit N) : 0 ≤ C.halfVolume :=
  Finset.sum_nonneg fun _ _ => Real.sqrt_nonneg _

lemma trivial_circuit_computes {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) :
    ∃ C : Depth2Circuit N, C.computes M :=
  ⟨⟨N, M, 1⟩, Matrix.mul_one M⟩

lemma realHalfVolume_bddBelow {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) :
    BddBelow { r : ℝ | ∃ C : Depth2Circuit N, C.computes M ∧ C.halfVolume = r } := by
  refine ⟨0, ?_⟩
  rintro r ⟨C, _, rfl⟩
  exact C.halfVolume_nonneg

lemma realHalfVolume_le_of_computes {N : ℕ} {M : Matrix (Fin N) (Fin N) ℝ}
    {C : Depth2Circuit N} (hC : C.computes M) :
    realHalfVolume M ≤ C.halfVolume :=
  csInf_le (realHalfVolume_bddBelow M) ⟨C, hC, rfl⟩

lemma realWireSize_le_of_computes {N : ℕ} {M : Matrix (Fin N) (Fin N) ℝ}
    {C : Depth2Circuit N} (hC : C.computes M) :
    realWireSize M ≤ C.wireSize :=
  Nat.sInf_le ⟨C, hC, rfl⟩

lemma Depth2Circuit.halfVolume_le_half_wireSize {N : ℕ} (C : Depth2Circuit N) :
    C.halfVolume ≤ (C.wireSize : ℝ) / 2 := by
  rw [Depth2Circuit.halfVolume, Depth2Circuit.wireSize, nnzMat_eq_sum_cols, nnzMat_eq_sum_rows]
  push_cast
  rw [← Finset.sum_add_distrib, Finset.sum_div]
  refine Finset.sum_le_sum fun k _ => ?_
  set a : ℝ := (nnzVec (fun i => C.A i k) : ℝ)
  set b : ℝ := (nnzVec (fun j => C.B k j) : ℝ)
  have ha : 0 ≤ a := Nat.cast_nonneg _
  have hb : 0 ≤ b := Nat.cast_nonneg _
  have hsq : Real.sqrt (a * b) ≤ (a + b) / 2 := by
    rw [Real.sqrt_le_left (by positivity)]
    nlinarith [sq_nonneg (a - b)]
  simpa only [Nat.cast_mul] using hsq

lemma realHalfVolume_le_half_realWireSize {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) :
    realHalfVolume M ≤ (realWireSize M : ℝ) / 2 := by
  have hne : { s : ℕ | ∃ C : Depth2Circuit N, C.computes M ∧ C.wireSize = s }.Nonempty := by
    obtain ⟨C, hC⟩ := trivial_circuit_computes M
    exact ⟨C.wireSize, C, hC, rfl⟩
  obtain ⟨C, hC, hCs⟩ := Nat.sInf_mem hne
  calc
    realHalfVolume M ≤ C.halfVolume := realHalfVolume_le_of_computes hC
    _ ≤ (C.wireSize : ℝ) / 2 := C.halfVolume_le_half_wireSize
    _ = (realWireSize M : ℝ) / 2 := by rw [realWireSize, hCs]

lemma one_le_realHalfVolume_of_ne_zero {N : ℕ} {M : Matrix (Fin N) (Fin N) ℝ} (hM : M ≠ 0) :
    1 ≤ realHalfVolume M := by
  have hne : { r : ℝ | ∃ C : Depth2Circuit N, C.computes M ∧ C.halfVolume = r }.Nonempty := by
    obtain ⟨C, hC⟩ := trivial_circuit_computes M
    exact ⟨C.halfVolume, C, hC, rfl⟩
  refine le_csInf hne ?_
  rintro r ⟨C, hC, rfl⟩
  have hEntry : ∃ i j : Fin N, M i j ≠ 0 := by
    by_contra h
    push Not at h
    exact hM (Matrix.ext fun i j => h i j)
  obtain ⟨i, j, hij⟩ := hEntry
  rw [← hC, Matrix.mul_apply] at hij
  have hk : ∃ k : Fin C.width, C.A i k * C.B k j ≠ 0 := by
    by_contra h
    push Not at h
    exact hij (Finset.sum_eq_zero fun k _ => h k)
  obtain ⟨k, hk⟩ := hk
  have hA : C.A i k ≠ 0 := left_ne_zero_of_mul hk
  have hB : C.B k j ≠ 0 := right_ne_zero_of_mul hk
  have hnnzA : 1 ≤ nnzVec (fun i' => C.A i' k) := by
    classical
    unfold nnzVec
    exact Finset.card_pos.mpr ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ i, hA⟩⟩
  have hnnzB : 1 ≤ nnzVec (fun j' => C.B k j') := by
    classical
    unfold nnzVec
    exact Finset.card_pos.mpr ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ j, hB⟩⟩
  have hprod : (1 : ℝ) ≤ ((nnzVec (fun i' => C.A i' k) * nnzVec (fun j' => C.B k j') : ℕ) : ℝ) := by
    exact_mod_cast Nat.mul_le_mul hnnzA hnnzB
  have hterm : (1 : ℝ) ≤ Real.sqrt ((nnzVec (fun i' => C.A i' k) * nnzVec (fun j' => C.B k j') : ℕ) : ℝ) := by
    rw [← Real.sqrt_one]
    exact Real.sqrt_le_sqrt hprod
  calc
    (1 : ℝ) ≤ Real.sqrt ((nnzVec (fun i' => C.A i' k) * nnzVec (fun j' => C.B k j') : ℕ) : ℝ) := hterm
    _ ≤ C.halfVolume :=
      Finset.single_le_sum (fun k' _ => Real.sqrt_nonneg _) (Finset.mem_univ k)

lemma two_le_realWireSize_of_ne_zero {N : ℕ} {M : Matrix (Fin N) (Fin N) ℝ} (hM : M ≠ 0) :
    2 ≤ realWireSize M := by
  have h1 := one_le_realHalfVolume_of_ne_zero hM
  have h2 := realHalfVolume_le_half_realWireSize M
  have h3 : (2 : ℝ) ≤ (realWireSize M : ℝ) := by linarith
  exact_mod_cast h3

/-- For any real square matrix `M`, `Mᵀ * M` is Hermitian (real symmetric). -/
lemma transpose_mul_self_isHermitian {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) :
    (Mᵀ * M).IsHermitian := by
  simpa only [Matrix.conjTranspose_eq_transpose_of_trivial] using
    Matrix.isHermitian_conjTranspose_mul_self M

/-- Every eigenvalue of `Mᵀ * M` is nonnegative. -/
lemma transpose_mul_self_eigenvalues_nonneg {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) (i : Fin N) :
    0 ≤ (transpose_mul_self_isHermitian M).eigenvalues i := by
  have h := Matrix.eigenvalues_conjTranspose_mul_self_nonneg M i
  simpa only [Matrix.conjTranspose_eq_transpose_of_trivial] using h

/-- Singular values `σ_i(M)` of `M ∈ ℝ^{N × N}`: nonnegative square roots of the eigenvalues
of `Mᵀ * M`. -/
noncomputable def singularValue {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) (i : Fin N) : ℝ :=
  Real.sqrt ((transpose_mul_self_isHermitian M).eigenvalues i)

lemma singularValue_nonneg {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) (i : Fin N) :
    0 ≤ singularValue M i :=
  Real.sqrt_nonneg _

/-- Schatten-`p` norm `‖M‖_{S_p} := (∑_{i=1}^N σ_i(M)^p)^{1/p}`. -/
noncomputable def schattenNorm {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) (p : ℝ) : ℝ :=
  (∑ i : Fin N, (singularValue M i) ^ p) ^ (1 / p)

lemma schattenNorm_nonneg {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) (p : ℝ) :
    0 ≤ schattenNorm M p := by
  unfold schattenNorm
  exact Real.rpow_nonneg (Finset.sum_nonneg fun i _ => Real.rpow_nonneg (singularValue_nonneg M i) p) _

/-- Fidelity check: `schattenNorm M p` agrees with the sum over the descending-sorted
singular values `√(eigenvalues₀ i)` (`σ_1 ≥ ... ≥ σ_N ≥ 0`). -/
lemma schattenNorm_eq_sum_antitone {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) (p : ℝ) :
    schattenNorm M p =
      (∑ i : Fin (Fintype.card (Fin N)),
        (Real.sqrt ((transpose_mul_self_isHermitian M).eigenvalues₀ i)) ^ p) ^ (1 / p) := by
  unfold schattenNorm singularValue Matrix.IsHermitian.eigenvalues
  congr 1
  exact Fintype.sum_equiv (Fintype.equivOfCardEq (Fintype.card_fin (Fintype.card (Fin N)))).symm
    _ _ (fun _ => rfl)

/-- If a real involutory matrix `U` (`U * U = 1`) diagonalizes `Mᵀ * M`
as `(Mᵀ * M) * U = U * diagonal d`, then the multiset of eigenvalues of `Mᵀ * M` equals
the multiset of `d`, and hence `schattenNorm M p = (∑ i, (Real.sqrt (d i)) ^ p) ^ (1 / p)`. -/
lemma schattenNorm_eq_of_symm_orth_diag {N : ℕ} (M U : Matrix (Fin N) (Fin N) ℝ)
    (d : Fin N → ℝ) (hU_sq : U * U = 1)
    (hdiag : (Mᵀ * M) * U = U * Matrix.diagonal d) (p : ℝ) :
    schattenNorm M p = (∑ i : Fin N, (Real.sqrt (d i)) ^ p) ^ (1 / p) := by
  have hchar : (Mᵀ * M).charpoly = (Matrix.diagonal d).charpoly := by
    calc
      (Mᵀ * M).charpoly = ((Mᵀ * M) * (U * U)).charpoly := by rw [hU_sq, Matrix.mul_one]
      _ = (((Mᵀ * M) * U) * U).charpoly := by rw [Matrix.mul_assoc (Mᵀ * M) U U]
      _ = ((U * Matrix.diagonal d) * U).charpoly := by rw [hdiag]
      _ = (U * (Matrix.diagonal d * U)).charpoly := by rw [Matrix.mul_assoc]
      _ = ((Matrix.diagonal d * U) * U).charpoly := Matrix.charpoly_mul_comm _ _
      _ = (Matrix.diagonal d * (U * U)).charpoly := by rw [Matrix.mul_assoc]
      _ = (Matrix.diagonal d).charpoly := by rw [hU_sq, Matrix.mul_one]
  have hroots_lhs := (transpose_mul_self_isHermitian M).roots_charpoly_eq_eigenvalues
  have hroots_rhs : (Matrix.diagonal d).charpoly.roots = Multiset.map d Finset.univ.val := by
    rw [Matrix.charpoly_diagonal, Polynomial.roots_prod]
    · simp
    · simp [Finset.prod_ne_zero_iff, Polynomial.X_sub_C_ne_zero]
  have hmultiset :
      Multiset.map (transpose_mul_self_isHermitian M).eigenvalues Finset.univ.val =
        Multiset.map d Finset.univ.val := by
    have h := hroots_lhs.symm.trans (congrArg Polynomial.roots hchar |>.trans hroots_rhs)
    simpa [Function.comp_def] using h
  unfold schattenNorm singularValue
  congr 1
  have hsum := congrArg (fun s : Multiset ℝ => (s.map (fun x => (Real.sqrt x) ^ p)).sum) hmultiset
  simpa [Finset.sum_eq_multiset_sum, Multiset.map_map, Function.comp_def] using hsum

/-- A real matrix is Boolean iff every entry is `0` or `1`. -/
def IsBooleanMatrix {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) : Prop :=
  ∀ i j : Fin N, M i j = 0 ∨ M i j = 1

/-- Exact statement of Conjecture `rigidity-tensors-disjointness-vol-r1` from `CONJECTURE.md`. -/
def ConjectureStatement : Prop :=
  ∀ (N : ℕ), 1 ≤ N → ∀ (M : Matrix (Fin N) (Fin N) ℝ),
    IsBooleanMatrix M → schattenNorm M (6 / 5 : ℝ) ≤ realHalfVolume M

/-- Anti-vacuity sanity check: `‖I_N‖_{S_p} = N^{1/p}` for all `N` and `p`. -/
lemma schattenNorm_one_eq (N : ℕ) (p : ℝ) :
    schattenNorm (1 : Matrix (Fin N) (Fin N) ℝ) p = (N : ℝ) ^ (1 / p) := by
  have hdiag : ((1 : Matrix (Fin N) (Fin N) ℝ)ᵀ * 1) * 1 =
      1 * Matrix.diagonal (fun _ : Fin N => (1 : ℝ)) := by
    simp [Matrix.diagonal_one]
  rw [schattenNorm_eq_of_symm_orth_diag 1 1 (fun _ => 1) (Matrix.mul_one 1) hdiag p]
  simp

/-- Anti-vacuity sanity check: `S_{ℝ, 1/2}(0_{N × N}) = 0` via the empty `w = 0` circuit. -/
lemma realHalfVolume_zero_eq (N : ℕ) :
    realHalfVolume (0 : Matrix (Fin N) (Fin N) ℝ) = 0 := by
  let C0 : Depth2Circuit N := ⟨0, Matrix.of fun _ k => Fin.elim0 k, Matrix.of fun k _ => Fin.elim0 k⟩
  have hC0 : C0.computes 0 := by
    ext i j
    simp [C0, Matrix.mul_apply]
  have hle : realHalfVolume (0 : Matrix (Fin N) (Fin N) ℝ) ≤ 0 := by
    calc
      realHalfVolume (0 : Matrix (Fin N) (Fin N) ℝ) ≤ C0.halfVolume :=
        realHalfVolume_le_of_computes hC0
      _ = 0 := by simp [Depth2Circuit.halfVolume, C0]
  have hge : 0 ≤ realHalfVolume (0 : Matrix (Fin N) (Fin N) ℝ) := by
    refine le_csInf ⟨0, C0, hC0, by simp [Depth2Circuit.halfVolume, C0]⟩ ?_
    rintro r ⟨C, _, rfl⟩
    exact C.halfVolume_nonneg
  exact le_antisymm hle hge

end CoreDefinitions

/-! ## Section 2: Lemma 1 (2-Pascal, Cauchy 2-Binomial) and Subspace / `GL_d(𝔽_2)` Counting -/

section Lemma1AndCounting

/-- Gaussian `2`-binomial coefficient `C_2(m, j)`, defined by the `2`-Pascal recurrence. -/
def qBinom2 : ℕ → ℕ → ℕ
  | _, 0 => 1
  | 0, _ + 1 => 0
  | m + 1, j + 1 => qBinom2 m (j + 1) + 2 ^ (m - j) * qBinom2 m j

/-- Total number of `𝔽_2`-linear subspaces of `𝔽_2^d`: `r(d, 2) = ∑_{j=0}^d C_2(d, j)`. -/
def r2 (d : ℕ) : ℕ :=
  ∑ j ∈ Finset.range (d + 1), qBinom2 d j

/-- Ordered `j`-tuples of linearly independent vectors in `𝔽_2^m`: `∏_{i=0}^{j-1} (2^m - 2^i)`. -/
def prodPow2Sub (m j : ℕ) : ℕ :=
  ∏ i ∈ Finset.range j, (2 ^ m - 2 ^ i)

/-- Order of `GL_d(𝔽_2)`: `∏_{i=0}^{d-1} (2^d - 2^i)`. -/
def glCard (d : ℕ) : ℕ :=
  prodPow2Sub d d

lemma qBinom2_zero_right (m : ℕ) : qBinom2 m 0 = 1 := by
  cases m <;> rfl

lemma qBinom2_eq_zero_of_lt {m j : ℕ} (h : m < j) : qBinom2 m j = 0 := by
  induction m generalizing j with
  | zero =>
    cases j with
    | zero => omega
    | succ j => rfl
  | succ m ih =>
    cases j with
    | zero => omega
    | succ j =>
      simp only [qBinom2]
      rw [ih (by omega), ih (by omega), mul_zero, add_zero]

lemma qBinom2_self (m : ℕ) : qBinom2 m m = 1 := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [qBinom2, qBinom2_eq_zero_of_lt (Nat.lt_succ_self m), Nat.sub_self, pow_zero,
      one_mul, zero_add, ih]

lemma prodPow2Sub_zero (m : ℕ) : prodPow2Sub m 0 = 1 := rfl

lemma prodPow2Sub_succ_right (m j : ℕ) :
    prodPow2Sub m (j + 1) = prodPow2Sub m j * (2 ^ m - 2 ^ j) := by
  simp [prodPow2Sub, Finset.prod_range_succ]

lemma prodPow2Sub_succ_succ (m j : ℕ) :
    prodPow2Sub (m + 1) (j + 1) = (2 ^ (m + 1) - 1) * 2 ^ j * prodPow2Sub m j := by
  unfold prodPow2Sub
  rw [Finset.prod_range_succ']
  simp only [pow_zero]
  have hfactor :
      (∏ k ∈ Finset.range j, (2 ^ (m + 1) - 2 ^ (k + 1))) =
        2 ^ j * ∏ k ∈ Finset.range j, (2 ^ m - 2 ^ k) := by
    have hterm : ∀ k : ℕ, 2 ^ (m + 1) - 2 ^ (k + 1) = 2 * (2 ^ m - 2 ^ k) := fun k => by
      rw [pow_succ', pow_succ', ← Nat.mul_sub_left_distrib]
    simp_rw [hterm, Finset.prod_mul_distrib, Finset.prod_const, Finset.card_range]
  rw [hfactor]
  ring

lemma prodPow2Sub_eq_zero_of_lt {m j : ℕ} (h : m < j) : prodPow2Sub m j = 0 := by
  unfold prodPow2Sub
  exact Finset.prod_eq_zero (Finset.mem_range.mpr h) (Nat.sub_self _)

lemma glCard_pos (d : ℕ) : 0 < glCard d := by
  unfold glCard prodPow2Sub
  refine Finset.prod_pos fun i hi => ?_
  rw [Finset.mem_range] at hi
  exact Nat.sub_pos_of_lt (Nat.pow_lt_pow_right (by norm_num) hi)

/-- Exact product identity `C_2(m, j) · |GL_j(𝔽_2)| = ∏_{i=0}^{j-1} (2^m - 2^i)` for all `m, j`. -/
lemma qBinom2_mul_glCard (m j : ℕ) :
    qBinom2 m j * glCard j = prodPow2Sub m j := by
  induction m generalizing j with
  | zero =>
    cases j with
    | zero => rfl
    | succ j =>
      simp [qBinom2, prodPow2Sub_eq_zero_of_lt (Nat.zero_lt_succ j)]
  | succ m ih =>
    cases j with
    | zero => simp [qBinom2, glCard, prodPow2Sub]
    | succ j =>
      by_cases hjm : j ≤ m
      · simp only [qBinom2, add_mul, ih (j + 1)]
        have hgl : glCard (j + 1) = (2 ^ (j + 1) - 1) * 2 ^ j * glCard j :=
          prodPow2Sub_succ_succ j j
        have h1 : prodPow2Sub m (j + 1) = prodPow2Sub m j * (2 ^ m - 2 ^ j) :=
          prodPow2Sub_succ_right m j
        have h2 :
            2 ^ (m - j) * qBinom2 m j * glCard (j + 1) =
              prodPow2Sub m j * (2 ^ m * (2 ^ (j + 1) - 1)) := by
          rw [hgl]
          calc
            2 ^ (m - j) * qBinom2 m j * ((2 ^ (j + 1) - 1) * 2 ^ j * glCard j)
                = (qBinom2 m j * glCard j) * ((2 ^ (m - j) * 2 ^ j) * (2 ^ (j + 1) - 1)) := by ring
            _ = prodPow2Sub m j * (2 ^ m * (2 ^ (j + 1) - 1)) := by
              rw [ih j, ← pow_add, Nat.sub_add_cancel hjm]
        rw [h1, h2, ← mul_add, prodPow2Sub_succ_succ m j]
        have hpow_le : 2 ^ j ≤ 2 ^ m := Nat.pow_le_pow_right (by norm_num) hjm
        have h1_le : 1 ≤ 2 ^ (j + 1) := Nat.one_le_pow _ _ (by norm_num)
        have h1_le' : 1 ≤ 2 ^ (m + 1) := Nat.one_le_pow _ _ (by norm_num)
        have hcore :
            (2 ^ m - 2 ^ j) + 2 ^ m * (2 ^ (j + 1) - 1) = (2 ^ (m + 1) - 1) * 2 ^ j := by
          zify [hpow_le, h1_le, h1_le']
          ring
        rw [hcore]
        ring
      · have hlt : m + 1 < j + 1 := by omega
        rw [qBinom2_eq_zero_of_lt hlt, zero_mul, prodPow2Sub_eq_zero_of_lt hlt]

/-- Lemma 1 (Cauchy `2`-binomial identity over `ℤ`). -/
lemma cauchy_qBinom2_int (m : ℕ) (x : ℤ) :
    ∏ i ∈ Finset.range m, (1 + x * (2 : ℤ) ^ i) =
      ∑ j ∈ Finset.range (m + 1), (qBinom2 m j : ℤ) * (2 : ℤ) ^ (j.choose 2) * x ^ j := by
  induction m with
  | zero => simp [qBinom2]
  | succ m ih =>
    rw [Finset.prod_range_succ, ih, mul_comm _ (1 + x * 2 ^ m), add_mul, one_mul]
    rw [Finset.mul_sum]
    have hleft :
        ∑ j ∈ Finset.range (m + 1), (qBinom2 m j : ℤ) * 2 ^ j.choose 2 * x ^ j =
          ∑ j ∈ Finset.range (m + 2), (qBinom2 m j : ℤ) * 2 ^ j.choose 2 * x ^ j := by
      conv_rhs => rw [Finset.sum_range_succ, qBinom2_eq_zero_of_lt (Nat.lt_succ_self m)]
      simp
    have hright :
        ∑ j ∈ Finset.range (m + 1),
            x * (2 : ℤ) ^ m * ((qBinom2 m j : ℤ) * 2 ^ j.choose 2 * x ^ j) =
          ∑ j ∈ Finset.range (m + 2),
            if j = 0 then 0
            else (qBinom2 m (j - 1) : ℤ) * (2 : ℤ) ^ ((j - 1).choose 2 + m) * x ^ j := by
      conv_rhs => rw [Finset.sum_range_succ']
      simp only [↓reduceIte, add_zero]
      refine Finset.sum_congr rfl fun j _ => ?_
      simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte, Nat.add_sub_cancel]
      rw [pow_add, pow_succ]
      ring
    rw [hleft, hright, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j hj => ?_
    rw [Finset.mem_range] at hj
    cases j with
    | zero =>
      simp [qBinom2_zero_right]
    | succ j =>
      simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte, Nat.add_sub_cancel,
        qBinom2, Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat]
      by_cases hjm : j ≤ m
      · have hch : (j + 1).choose 2 = j.choose 2 + j := by
          rw [Nat.choose_succ_succ, Nat.choose_one_right, add_comm]
        have hexp : j.choose 2 + m = (j + 1).choose 2 + (m - j) := by omega
        rw [hexp, pow_add]
        ring
      · have hlt1 : m < j := by omega
        have hlt2 : m < j + 1 := by omega
        rw [qBinom2_eq_zero_of_lt hlt1, qBinom2_eq_zero_of_lt hlt2]
        simp

/-- Lemma 1 specialization at `x = -1` over `ℝ`. -/
lemma cauchy_qBinom2_neg_one (m : ℕ) :
    ∑ j ∈ Finset.range (m + 1), (-1 : ℝ) ^ j * (2 : ℝ) ^ (j.choose 2) * (qBinom2 m j : ℝ) =
      if m = 0 then 1 else 0 := by
  have hint := cauchy_qBinom2_int m (-1)
  have hreal :
      ∏ i ∈ Finset.range m, (1 + (-1 : ℝ) * (2 : ℝ) ^ i) =
        ∑ j ∈ Finset.range (m + 1), (qBinom2 m j : ℝ) * (2 : ℝ) ^ (j.choose 2) * (-1 : ℝ) ^ j := by
    exact_mod_cast hint
  have hsum_eq :
      ∑ j ∈ Finset.range (m + 1), (-1 : ℝ) ^ j * (2 : ℝ) ^ (j.choose 2) * (qBinom2 m j : ℝ) =
        ∏ i ∈ Finset.range m, (1 + (-1 : ℝ) * (2 : ℝ) ^ i) := by
    rw [hreal]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [hsum_eq]
  cases m with
  | zero => simp
  | succ m =>
    simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte]
    exact Finset.prod_eq_zero (Finset.mem_range.mpr (Nat.zero_lt_succ m)) (by norm_num)

/-! ### Finite-Field Linear Algebra Counting over `𝔽_2 = ZMod 2` -/

/-- Any space of linear maps between finite `𝔽_2`-vector spaces is finite. -/
lemma finite_linearMap_zmod2 (E V : Type*) [AddCommGroup E] [Module (ZMod 2) E] [Finite E]
    [AddCommGroup V] [Module (ZMod 2) V] [Finite V] :
    Finite (E →ₗ[ZMod 2] V) :=
  Finite.of_injective (fun f : E →ₗ[ZMod 2] V => (f : E → V)) DFunLike.coe_injective

/-- The set of `𝔽_2`-submodules of a finite `𝔽_2`-vector space is finite. -/
lemma finite_submodule_zmod2 (V : Type*) [AddCommGroup V] [Module (ZMod 2) V] [Finite V] :
    Finite (Submodule (ZMod 2) V) :=
  Finite.of_injective (fun U : Submodule (ZMod 2) V => (U : Set V)) SetLike.coe_injective

noncomputable local instance instFintypeLinearMapZMod2
    (E V : Type*) [AddCommGroup E] [Module (ZMod 2) E] [Finite E]
    [AddCommGroup V] [Module (ZMod 2) V] [Finite V] :
    Fintype (E →ₗ[ZMod 2] V) :=
  @Fintype.ofFinite _ (finite_linearMap_zmod2 E V)

noncomputable local instance instFintypeSubmoduleZMod2
    (V : Type*) [AddCommGroup V] [Module (ZMod 2) V] [Finite V] :
    Fintype (Submodule (ZMod 2) V) :=
  @Fintype.ofFinite _ (finite_submodule_zmod2 V)

lemma card_zmod2_space (V : Type*) [AddCommGroup V] [Module (ZMod 2) V] [Fintype V] :
    Fintype.card V = 2 ^ Module.finrank (ZMod 2) V := by
  let b := Module.finBasis (ZMod 2) V
  calc
    Fintype.card V = Fintype.card (Fin (Module.finrank (ZMod 2) V) → ZMod 2) :=
      Fintype.card_congr b.equivFun.toEquiv
    _ = 2 ^ Module.finrank (ZMod 2) V := by simp

lemma zmod2_eq_zero_or_one (c : ZMod 2) : c = 0 ∨ c = 1 := by
  fin_cases c
  · left; rfl
  · right; rfl

lemma zmod2_add_eq_zero_iff (a b : ZMod 2) : a + b = 0 ↔ a = b := by
  rcases zmod2_eq_zero_or_one a with rfl | rfl <;>
    rcases zmod2_eq_zero_or_one b with rfl | rfl <;> decide

/-- Number of injective linear maps `(Fin j → ZMod 2) →ₗ[ZMod 2] V` is `∏_{i=0}^{j-1} (2^m - 2^i)`. -/
lemma card_injective_linearMap_fin (V : Type*) [AddCommGroup V] [Module (ZMod 2) V] [Fintype V]
    (j : ℕ) :
    Fintype.card { f : (Fin j → ZMod 2) →ₗ[ZMod 2] V // Function.Injective f } =
      prodPow2Sub (Module.finrank (ZMod 2) V) j := by
  induction j with
  | zero =>
    have : Unique { f : (Fin 0 → ZMod 2) →ₗ[ZMod 2] V // Function.Injective f } :=
      ⟨⟨⟨0, fun a b _ => Subsingleton.elim a b⟩⟩, fun ⟨f, _⟩ =>
        Subtype.ext (LinearMap.ext fun x => by
          have hx : x = 0 := Subsingleton.elim x 0
          rw [hx, map_zero]
          rfl)⟩
    simp [prodPow2Sub]
  | succ j ih =>
    let injInit : (Fin j → ZMod 2) →ₗ[ZMod 2] (Fin (j + 1) → ZMod 2) :=
      { toFun := fun x => Fin.snoc x 0
        map_add' := fun x y => by
          ext i
          refine Fin.lastCases ?_ ?_ i <;> simp
        map_smul' := fun c x => by
          ext i
          refine Fin.lastCases ?_ ?_ i <;> simp }
    let toPair :
        { f : (Fin (j + 1) → ZMod 2) →ₗ[ZMod 2] V // Function.Injective f } →
          Σ g : { g : (Fin j → ZMod 2) →ₗ[ZMod 2] V // Function.Injective g },
            { v : V // v ∉ LinearMap.range g.1 } := fun ⟨f, hf⟩ =>
      ⟨⟨f.comp injInit, hf.comp (fun x y hxy => by
        ext i
        have h := congrFun hxy i.castSucc
        simpa [injInit] using h)⟩,
        ⟨f (Pi.single (Fin.last j) 1), by
          rintro ⟨x, hx⟩
          have hEq : injInit x = Pi.single (Fin.last j) 1 := hf hx
          have hlast := congrFun hEq (Fin.last j)
          simp [injInit] at hlast⟩⟩
    let ofPair :
        (Σ g : { g : (Fin j → ZMod 2) →ₗ[ZMod 2] V // Function.Injective g },
            { v : V // v ∉ LinearMap.range g.1 }) →
          { f : (Fin (j + 1) → ZMod 2) →ₗ[ZMod 2] V // Function.Injective f } := fun ⟨⟨g, hg⟩, ⟨v, hv⟩⟩ =>
      let f : (Fin (j + 1) → ZMod 2) →ₗ[ZMod 2] V :=
        { toFun := fun y => g (Fin.init y) + y (Fin.last j) • v
          map_add' := fun x y => by
            have hinit : Fin.init (x + y) = Fin.init x + Fin.init y := rfl
            rw [hinit, map_add, Pi.add_apply, add_smul]
            abel
          map_smul' := fun c x => by
            have hinit : Fin.init (c • x) = c • Fin.init x := rfl
            rw [hinit, map_smul, Pi.smul_apply, smul_add, smul_smul]
            rfl }
      ⟨f, by
        rw [injective_iff_map_eq_zero]
        intro y hy
        have hy' : g (Fin.init y) + y (Fin.last j) • v = 0 := hy
        have hz : y (Fin.last j) = 0 := by
          rcases zmod2_eq_zero_or_one (y (Fin.last j)) with h0 | h1
          · exact h0
          · exfalso
            rw [h1, one_smul] at hy'
            apply hv
            refine ⟨-Fin.init y, ?_⟩
            rw [map_neg]
            exact (eq_neg_of_add_eq_zero_right hy').symm
        rw [hz, zero_smul, add_zero] at hy'
        have hinit0 : Fin.init y = 0 := (injective_iff_map_eq_zero g).mp hg (Fin.init y) hy'
        ext i
        refine Fin.lastCases ?_ ?_ i
        · exact hz
        · intro k
          exact congrFun hinit0 k⟩
    have hEquiv :
        { f : (Fin (j + 1) → ZMod 2) →ₗ[ZMod 2] V // Function.Injective f } ≃
          Σ g : { g : (Fin j → ZMod 2) →ₗ[ZMod 2] V // Function.Injective g },
            { v : V // v ∉ LinearMap.range g.1 } :=
      { toFun := toPair
        invFun := ofPair
        left_inv := fun ⟨f, hf⟩ => by
          apply Subtype.ext
          apply LinearMap.ext
          intro y
          have hdecomp : y = injInit (Fin.init y) + y (Fin.last j) • Pi.single (Fin.last j) 1 := by
            ext i
            refine Fin.lastCases ?_ ?_ i
            · simp [injInit]
            · intro k
              simp [injInit, Fin.init, Fin.castSucc_ne_last]
          conv_rhs => rw [hdecomp]
          simp [ofPair, toPair, map_add, map_smul]
        right_inv := fun ⟨⟨g, hg⟩, ⟨v, hv⟩⟩ => by
          have hfirst :
              (⟨(ofPair ⟨⟨g, hg⟩, ⟨v, hv⟩⟩).1.comp injInit,
                (toPair (ofPair ⟨⟨g, hg⟩, ⟨v, hv⟩⟩)).1.2⟩ :
                { g : (Fin j → ZMod 2) →ₗ[ZMod 2] V // Function.Injective g }) = ⟨g, hg⟩ := by
            apply Subtype.ext
            apply LinearMap.ext
            intro x
            simp [ofPair, injInit]
          apply Sigma.ext hfirst
          refine (Subtype.heq_iff_coe_eq (fun u => ?_)).mpr ?_
          · rw [congrArg Subtype.val hfirst]
          · have hinit0 : Fin.init (Pi.single (M := fun _ => ZMod 2) (Fin.last j) 1) = 0 := by
              ext k
              simp [Fin.init, Fin.castSucc_ne_last]
            simp [toPair, ofPair, hinit0] }
    rw [Fintype.card_congr hEquiv, Fintype.card_sigma, prodPow2Sub_succ_right, ← ih]
    have hfiber :
        ∀ g : { g : (Fin j → ZMod 2) →ₗ[ZMod 2] V // Function.Injective g },
          Fintype.card { v : V // v ∉ LinearMap.range g.1 } =
            2 ^ Module.finrank (ZMod 2) V - 2 ^ j := by
      intro ⟨g, hg⟩
      have hcard_range : Fintype.card (LinearMap.range g) = 2 ^ j := by
        rw [card_zmod2_space, LinearMap.finrank_range_of_inj hg, Module.finrank_fin_fun]
      have hle : Fintype.card (LinearMap.range g) ≤ Fintype.card V :=
        Fintype.card_le_of_injective Subtype.val Subtype.val_injective
      have hcompl :
          Fintype.card { v : V // v ∉ LinearMap.range g } + Fintype.card (LinearMap.range g) =
            Fintype.card V := by
        have h := Fintype.card_subtype_compl (fun v : V => v ∈ LinearMap.range g)
        omega
      rw [card_zmod2_space V, hcard_range] at hcompl
      exact Nat.eq_sub_of_add_eq hcompl
    simp_rw [hfiber]
    rw [Finset.sum_const, Finset.card_univ, smul_eq_mul]

/-- A `d × d` matrix over `𝔽_2` has nonzero determinant iff its linear map `Matrix.toLin' W`
is injective. -/
lemma det_ne_zero_iff_injective_toLin' {d : ℕ} (W : Matrix (Fin d) (Fin d) (ZMod 2)) :
    W.det ≠ 0 ↔ Function.Injective (Matrix.toLin' W) := by
  constructor
  · intro hdet
    have hu : IsUnit W.det := isUnit_iff_ne_zero.mpr hdet
    intro x y hxy
    have hmul : W *ᵥ x = W *ᵥ y := hxy
    have h1 := congrArg (fun v => W⁻¹ *ᵥ v) hmul
    simp only [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul W hu, Matrix.one_mulVec] at h1
    exact h1
  · intro hinj
    have hbij : Function.Bijective (Matrix.toLin' W) :=
      ⟨hinj, LinearMap.injective_iff_surjective.mp hinj⟩
    let e := LinearEquiv.ofBijective (Matrix.toLin' W) hbij
    let Winv : Matrix (Fin d) (Fin d) (ZMod 2) := LinearMap.toMatrix' e.symm.toLinearMap
    have hmul : W * Winv = 1 := by
      apply (Matrix.toLin').injective
      ext x
      simp [Winv, e]
    have hdet : W.det * Winv.det = 1 := by
      rw [← Matrix.det_mul, hmul, Matrix.det_one]
    exact left_ne_zero_of_mul_eq_one hdet

/-- Exact cardinality of `GL_d(𝔽_2)`: `|{ W ∈ 𝔽_2^{d × d} : det W ≠ 0 }| = glCard d`. -/
lemma card_gl_eq_glCard (d : ℕ) :
    Fintype.card { W : Matrix (Fin d) (Fin d) (ZMod 2) // W.det ≠ 0 } = glCard d := by
  let e : { W : Matrix (Fin d) (Fin d) (ZMod 2) // W.det ≠ 0 } ≃
      { f : (Fin d → ZMod 2) →ₗ[ZMod 2] (Fin d → ZMod 2) // Function.Injective f } :=
    { toFun := fun ⟨W, hW⟩ => ⟨Matrix.toLin' W, (det_ne_zero_iff_injective_toLin' W).mp hW⟩
      invFun := fun ⟨f, hf⟩ =>
        ⟨LinearMap.toMatrix' f, (det_ne_zero_iff_injective_toLin' _).mpr (by simpa using hf)⟩
      left_inv := fun ⟨W, _⟩ => by ext i j; simp
      right_inv := fun ⟨f, _⟩ => by ext x i; simp }
  rw [Fintype.card_congr e]
  convert card_injective_linearMap_fin (Fin d → ZMod 2) d
  simp [glCard]

/-- Exact count of `j`-dimensional `𝔽_2`-subspaces of a finite `𝔽_2`-vector space `V`
equals `qBinom2 (finrank V) j`. -/
lemma card_submodules_finrank_eq_qBinom2
    (V : Type*) [AddCommGroup V] [Module (ZMod 2) V] [Fintype V] (j : ℕ) :
    Fintype.card { U : Submodule (ZMod 2) V // Module.finrank (ZMod 2) U = j } =
      qBinom2 (Module.finrank (ZMod 2) V) j := by
  let InjType := { f : (Fin j → ZMod 2) →ₗ[ZMod 2] V // Function.Injective f }
  let SubType := { U : Submodule (ZMod 2) V // Module.finrank (ZMod 2) U = j }
  let proj : InjType → SubType := fun ⟨f, hf⟩ =>
    ⟨LinearMap.range f, by rw [LinearMap.finrank_range_of_inj hf, Module.finrank_fin_fun]⟩
  have hfiber : ∀ U : SubType,
      (Finset.univ.filter (fun f : InjType => proj f = U)).card = glCard j := by
    intro ⟨U, hU⟩
    let e : { f : InjType // proj f = ⟨U, hU⟩ } ≃
        { g : (Fin j → ZMod 2) →ₗ[ZMod 2] U // Function.Injective g } :=
      { toFun := fun ⟨⟨f, hf⟩, hEq⟩ =>
          have hrange : LinearMap.range f = U := congrArg Subtype.val hEq
          ⟨f.codRestrict U (fun x => by rw [← hrange]; exact LinearMap.mem_range_self f x),
            fun x y hxy => hf (congrArg Subtype.val hxy)⟩
        invFun := fun ⟨g, hg⟩ =>
          ⟨⟨U.subtype.comp g, Subtype.val_injective.comp hg⟩, by
            apply Subtype.ext
            apply Submodule.eq_of_le_of_finrank_eq
            · rintro _ ⟨x, rfl⟩
              exact (g x).2
            · rw [LinearMap.finrank_range_of_inj (Subtype.val_injective.comp hg),
                Module.finrank_fin_fun, hU]⟩
        left_inv := fun ⟨⟨f, hf⟩, _⟩ => by
          apply Subtype.ext
          apply Subtype.ext
          ext x
          rfl
        right_inv := fun ⟨g, hg⟩ => by
          apply Subtype.ext
          ext x
          rfl }
    rw [← Fintype.card_subtype, Fintype.card_congr e]
    convert card_injective_linearMap_fin U j
    rw [hU]
    rfl
  have hsum :
      Fintype.card InjType =
        ∑ U : SubType, (Finset.univ.filter (fun f : InjType => proj f = U)).card := by
    rw [← Finset.card_univ]
    exact Finset.card_eq_sum_card_fiberwise (f := proj) (s := Finset.univ) (t := Finset.univ)
      (fun _ _ => Finset.mem_univ _)
  simp_rw [hfiber] at hsum
  rw [Finset.sum_const, Finset.card_univ, smul_eq_mul, card_injective_linearMap_fin V j,
    ← qBinom2_mul_glCard] at hsum
  exact (Nat.eq_of_mul_eq_mul_right (glCard_pos j) hsum).symm

/-- Exact count of `j`-dimensional subspaces contained in a fixed subspace `K ≤ V`. -/
lemma card_submodules_le_finrank_eq_qBinom2
    (V : Type*) [AddCommGroup V] [Module (ZMod 2) V] [Fintype V]
    (K : Submodule (ZMod 2) V) (j : ℕ) :
    Fintype.card { U : Submodule (ZMod 2) V // U ≤ K ∧ Module.finrank (ZMod 2) U = j } =
      qBinom2 (Module.finrank (ZMod 2) K) j := by
  let e : { W : Submodule (ZMod 2) K // Module.finrank (ZMod 2) W = j } ≃
      { U : Submodule (ZMod 2) V // U ≤ K ∧ Module.finrank (ZMod 2) U = j } :=
    { toFun := fun ⟨W, hW⟩ =>
        ⟨W.map K.subtype,
          ⟨Submodule.map_subtype_le K W, by
            rw [← hW]
            exact (Submodule.equivMapOfInjective K.subtype Subtype.val_injective W).finrank_eq.symm⟩⟩
      invFun := fun ⟨U, hUle, hUdim⟩ =>
        ⟨U.comap K.subtype, by
          have hmap : (U.comap K.subtype).map K.subtype = U :=
            Submodule.map_comap_eq_self (by simpa using hUle)
          have heq :=
            (Submodule.equivMapOfInjective K.subtype Subtype.val_injective (U.comap K.subtype)).finrank_eq
          rw [hmap, hUdim] at heq
          exact heq⟩
      left_inv := fun ⟨W, _⟩ => Subtype.ext (Submodule.comap_map_eq_of_injective Subtype.val_injective W)
      right_inv := fun ⟨U, hUle, _⟩ =>
        Subtype.ext (Submodule.map_comap_eq_self (by simpa using hUle)) }
  rw [← Fintype.card_congr e, card_submodules_finrank_eq_qBinom2 K j]

/-- Exact count of all `𝔽_2`-subspaces of `𝔽_2^d` equals `r2 d`. -/
lemma card_submodules_eq_r2 (d : ℕ) :
    Fintype.card (Submodule (ZMod 2) (Fin d → ZMod 2)) = r2 d := by
  classical
  rw [← Finset.card_univ]
  have hmaps : ∀ V ∈ (Finset.univ : Finset (Submodule (ZMod 2) (Fin d → ZMod 2))),
      Module.finrank (ZMod 2) V ∈ Finset.range (d + 1) := by
    intro V _
    rw [Finset.mem_range]
    have hle := Submodule.finrank_le V
    rw [Module.finrank_fin_fun] at hle
    omega
  rw [Finset.card_eq_sum_card_fiberwise hmaps]
  unfold r2
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← Fintype.card_subtype, card_submodules_finrank_eq_qBinom2, Module.finrank_fin_fun]

end Lemma1AndCounting

/-! ## Section 3: Construction of `M_d` and Lemma 2 (Explicit Depth-2 Circuit) -/

section ConstructionAndLemma2

noncomputable local instance instFintypeLinearMapZMod2'
    (E V : Type*) [AddCommGroup E] [Module (ZMod 2) E] [Finite E]
    [AddCommGroup V] [Module (ZMod 2) V] [Finite V] :
    Fintype (E →ₗ[ZMod 2] V) :=
  @Fintype.ofFinite _ (finite_linearMap_zmod2 E V)

noncomputable local instance instFintypeSubmoduleZMod2'
    (V : Type*) [AddCommGroup V] [Module (ZMod 2) V] [Finite V] :
    Fintype (Submodule (ZMod 2) V) :=
  @Fintype.ofFinite _ (finite_submodule_zmod2 V)

/-- Index space `G_d := 𝔽_2^{d × d}`. -/
abbrev GMat (d : ℕ) := Matrix (Fin d) (Fin d) (ZMod 2)

/-- Matrix dimension `N_d := 2^{d^2} = |G_d|`. -/
def Npow (d : ℕ) : ℕ := 2 ^ (d ^ 2)

lemma Npow_pos (d : ℕ) : 1 ≤ Npow d :=
  Nat.one_le_pow _ _ (by norm_num)

lemma card_GMat (d : ℕ) : Fintype.card (GMat d) = Npow d := by
  change Fintype.card (Fin d → Fin d → ZMod 2) = 2 ^ (d ^ 2)
  simp [sq, ← pow_mul]

/-- Fixed bijection between `G_d = 𝔽_2^{d × d}` and `Fin (2^{d^2})`. -/
noncomputable def equivGMat (d : ℕ) : GMat d ≃ Fin (Npow d) :=
  Fintype.equivFinOfCardEq (card_GMat d)

/-- The counterexample matrix `M_d` indexed directly by `G_d × G_d`:
`M_G d X Y = 1` iff `det_{𝔽_2}(X + Y) ≠ 0`, else `0`. -/
def M_G (d : ℕ) : Matrix (GMat d) (GMat d) ℝ :=
  fun X Y => if (X + Y).det ≠ 0 then 1 else 0

/-- The counterexample Boolean matrix `M_d ∈ {0, 1}^{N_d × N_d}` indexed by `Fin (2^{d^2})`. -/
noncomputable def M_d (d : ℕ) : Matrix (Fin (Npow d)) (Fin (Npow d)) ℝ :=
  Matrix.reindex (equivGMat d) (equivGMat d) (M_G d)

lemma M_d_isBoolean (d : ℕ) : IsBooleanMatrix (M_d d) := by
  intro i j
  unfold M_d
  simp only [Matrix.reindex_apply, Matrix.submatrix_apply]
  unfold M_G
  split_ifs <;> simp

lemma M_G_symm (d : ℕ) : (M_G d)ᵀ = M_G d := by
  ext X Y
  simp [M_G, add_comm]

lemma M_d_symm (d : ℕ) : (M_d d)ᵀ = M_d d := by
  ext i j
  simp only [Matrix.transpose_apply, M_d, Matrix.reindex_apply, Matrix.submatrix_apply]
  unfold M_G
  rw [add_comm]

lemma M_d_ne_zero (d : ℕ) : M_d d ≠ 0 := by
  intro h
  have h01 := congrFun (congrFun h (equivGMat d 0)) (equivGMat d 1)
  simp only [M_d, Matrix.reindex_apply, Matrix.submatrix_apply, Equiv.symm_apply_apply, M_G,
    zero_add, Matrix.det_one, ne_eq, one_ne_zero, not_false_eq_true, ↓reduceIte,
    Matrix.zero_apply] at h01

/-- Fundamental pointwise Möbius identity over subspaces of `𝔽_2^d`:
`1[det Z ≠ 0] = ∑_{V ≤ 𝔽_2^d} (-1)^{dim V} 2^{C(dim V, 2)} · 1[V ≤ ker Z]`. -/
lemma det_ne_zero_indicator_eq_sum_subspaces {d : ℕ} (Z : GMat d) :
    (if Z.det ≠ 0 then (1 : ℝ) else 0) =
      ∑ V : Submodule (ZMod 2) (Fin d → ZMod 2),
        if V ≤ LinearMap.ker (Matrix.toLin' Z) then
          (-1 : ℝ) ^ Module.finrank (ZMod 2) V * (2 : ℝ) ^ (Module.finrank (ZMod 2) V).choose 2
        else 0 := by
  set K : Submodule (ZMod 2) (Fin d → ZMod 2) := LinearMap.ker (Matrix.toLin' Z)
  set m : ℕ := Module.finrank (ZMod 2) K
  rw [← Finset.sum_filter]
  have hmaps : ∀ V ∈ Finset.univ.filter (fun V : Submodule (ZMod 2) (Fin d → ZMod 2) => V ≤ K),
      Module.finrank (ZMod 2) V ∈ Finset.range (m + 1) := by
    intro V hV
    rw [Finset.mem_filter] at hV
    rw [Finset.mem_range]
    have hle := Submodule.finrank_mono hV.2
    omega
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  have hinner : ∀ j ∈ Finset.range (m + 1),
      (∑ V ∈ (Finset.univ.filter (fun V : Submodule (ZMod 2) (Fin d → ZMod 2) => V ≤ K)).filter
          (fun V : Submodule (ZMod 2) (Fin d → ZMod 2) => Module.finrank (ZMod 2) V = j),
        (-1 : ℝ) ^ Module.finrank (ZMod 2) V * (2 : ℝ) ^ (Module.finrank (ZMod 2) V).choose 2) =
      (-1 : ℝ) ^ j * (2 : ℝ) ^ j.choose 2 * (qBinom2 m j : ℝ) := by
    intro j _
    have hcongr :
        (∑ V ∈ (Finset.univ.filter (fun V : Submodule (ZMod 2) (Fin d → ZMod 2) => V ≤ K)).filter
            (fun V : Submodule (ZMod 2) (Fin d → ZMod 2) => Module.finrank (ZMod 2) V = j),
          (-1 : ℝ) ^ Module.finrank (ZMod 2) V * (2 : ℝ) ^ (Module.finrank (ZMod 2) V).choose 2) =
        ∑ _V ∈ Finset.univ.filter
            (fun V : Submodule (ZMod 2) (Fin d → ZMod 2) => V ≤ K ∧ Module.finrank (ZMod 2) V = j),
          (-1 : ℝ) ^ j * (2 : ℝ) ^ j.choose 2 := by
      rw [Finset.filter_filter]
      refine Finset.sum_congr rfl fun V hV => ?_
      rw [Finset.mem_filter] at hV
      rw [hV.2.2]
    rw [hcongr, Finset.sum_const, nsmul_eq_mul, mul_comm]
    rw [← Fintype.card_subtype, card_submodules_le_finrank_eq_qBinom2]
  rw [Finset.sum_congr rfl hinner, cauchy_qBinom2_neg_one m]
  have hiff : Z.det ≠ 0 ↔ m = 0 := by
    rw [det_ne_zero_iff_injective_toLin', ← LinearMap.ker_eq_bot]
    constructor
    · intro hbot
      simp [m, K, hbot]
    · intro hm0
      exact Submodule.finrank_eq_zero.mp hm0
  by_cases h : Z.det ≠ 0
  · simp [h, hiff.mp h]
  · have hmne : m ≠ 0 := fun hm0 => h (hiff.mpr hm0)
    simp [h, hmne]

/-- Middle-gate index type `ℐ = { (V, φ) : V ≤ 𝔽_2^d, φ ∈ Hom(V, 𝔽_2^d) }`. -/
abbrev GateIdx (d : ℕ) :=
  Σ V : Submodule (ZMod 2) (Fin d → ZMod 2), (V →ₗ[ZMod 2] (Fin d → ZMod 2))

noncomputable def equivGate (d : ℕ) : GateIdx d ≃ Fin (Fintype.card (GateIdx d)) :=
  Fintype.equivFin (GateIdx d)

/-- Left circuit matrix `A_G ∈ ℝ^{G_d × ℐ}` of Lemma 2. -/
noncomputable def A_G (d : ℕ) : Matrix (GMat d) (GateIdx d) ℝ :=
  fun X k =>
    if (Matrix.toLin' X).domRestrict k.1 = k.2 then
      (-1 : ℝ) ^ Module.finrank (ZMod 2) k.1 * (2 : ℝ) ^ (Module.finrank (ZMod 2) k.1).choose 2
    else 0

/-- Right circuit matrix `B_G ∈ ℝ^{ℐ × G_d}` of Lemma 2. -/
noncomputable def B_G (d : ℕ) : Matrix (GateIdx d) (GMat d) ℝ :=
  fun k Y =>
    if (Matrix.toLin' Y).domRestrict k.1 = k.2 then 1 else 0

/-- Explicit depth-2 synchronous linear circuit `C_d` computing `M_d` (Lemma 2). -/
noncomputable def circuit_d (d : ℕ) : Depth2Circuit (Npow d) where
  width := Fintype.card (GateIdx d)
  A := Matrix.reindex (equivGMat d) (equivGate d) (A_G d)
  B := Matrix.reindex (equivGate d) (equivGMat d) (B_G d)

/-- Lemma 2 (Correctness): `A_G * B_G = M_G`. -/
lemma A_G_mul_B_G (d : ℕ) : A_G d * B_G d = M_G d := by
  ext X Y
  rw [Matrix.mul_apply, Fintype.sum_sigma]
  have hV : ∀ V : Submodule (ZMod 2) (Fin d → ZMod 2),
      (∑ φ : V →ₗ[ZMod 2] (Fin d → ZMod 2), A_G d X ⟨V, φ⟩ * B_G d ⟨V, φ⟩ Y) =
        if V ≤ LinearMap.ker (Matrix.toLin' (X + Y)) then
          (-1 : ℝ) ^ Module.finrank (ZMod 2) V * (2 : ℝ) ^ (Module.finrank (ZMod 2) V).choose 2
        else 0 := by
    intro V
    have hterm : ∀ φ : V →ₗ[ZMod 2] (Fin d → ZMod 2),
        A_G d X ⟨V, φ⟩ * B_G d ⟨V, φ⟩ Y =
          if φ = (Matrix.toLin' X).domRestrict V then
            if (Matrix.toLin' Y).domRestrict V = (Matrix.toLin' X).domRestrict V then
              (-1 : ℝ) ^ Module.finrank (ZMod 2) V * (2 : ℝ) ^ (Module.finrank (ZMod 2) V).choose 2
            else 0
          else 0 := by
      intro φ
      simp only [A_G, B_G]
      by_cases hX : (Matrix.toLin' X).domRestrict V = φ
      · subst hX
        by_cases hY : (Matrix.toLin' Y).domRestrict V = (Matrix.toLin' X).domRestrict V <;>
          simp [hY]
      · have hne : φ ≠ (Matrix.toLin' X).domRestrict V := Ne.symm hX
        simp [hX, hne]
    simp_rw [hterm]
    rw [Finset.sum_ite_eq' Finset.univ ((Matrix.toLin' X).domRestrict V)]
    simp only [Finset.mem_univ, ↓reduceIte]
    have hiff :
        (Matrix.toLin' Y).domRestrict V = (Matrix.toLin' X).domRestrict V ↔
          V ≤ LinearMap.ker (Matrix.toLin' (X + Y)) := by
      constructor
      · intro hEq v hv
        rw [LinearMap.mem_ker, Matrix.toLin'_apply, Matrix.add_mulVec]
        have hvv : Y *ᵥ v = X *ᵥ v := by
          have := LinearMap.congr_fun hEq ⟨v, hv⟩
          simpa [LinearMap.domRestrict_apply, Matrix.toLin'_apply] using this
        ext i
        rw [Pi.add_apply, Pi.zero_apply, zmod2_add_eq_zero_iff]
        exact (congrFun hvv i).symm
      · intro hle
        ext ⟨v, hv⟩ i
        have hk := hle hv
        rw [LinearMap.mem_ker, Matrix.toLin'_apply, Matrix.add_mulVec] at hk
        have hi := congrFun hk i
        rw [Pi.add_apply, Pi.zero_apply, zmod2_add_eq_zero_iff] at hi
        simpa [LinearMap.domRestrict_apply, Matrix.toLin'_apply] using hi.symm
    by_cases h : (Matrix.toLin' Y).domRestrict V = (Matrix.toLin' X).domRestrict V
    · simp only [h, hiff.mp h, ↓reduceIte]
    · have hn : ¬ V ≤ LinearMap.ker (Matrix.toLin' (X + Y)) := fun h' => h (hiff.mpr h')
      simp only [h, hn, ↓reduceIte]
  simp_rw [hV]
  exact (det_ne_zero_indicator_eq_sum_subspaces (X + Y)).symm

lemma circuit_d_computes (d : ℕ) : (circuit_d d).computes (M_d d) := by
  unfold Depth2Circuit.computes circuit_d M_d
  ext i j
  rw [Matrix.mul_apply]
  simp only [Matrix.reindex_apply, Matrix.submatrix_apply]
  rw [← A_G_mul_B_G d, Matrix.mul_apply]
  exact Fintype.sum_equiv (equivGate d).symm
    (fun k => A_G d ((equivGMat d).symm i) ((equivGate d).symm k) *
      B_G d ((equivGate d).symm k) ((equivGMat d).symm j))
    (fun g => A_G d ((equivGMat d).symm i) g * B_G d g ((equivGMat d).symm j))
    (fun _ => rfl)

lemma circuit_d_col_row_nnz (d : ℕ) (k : Fin (Fintype.card (GateIdx d))) :
    let g := (equivGate d).symm k
    nnzVec (fun i => (circuit_d d).A i k) =
      (Finset.univ.filter (fun X : GMat d => (Matrix.toLin' X).domRestrict g.1 = g.2)).card ∧
    nnzVec (fun j => (circuit_d d).B k j) =
      (Finset.univ.filter (fun X : GMat d => (Matrix.toLin' X).domRestrict g.1 = g.2)).card := by
  intro g
  have hcoef :
      (-1 : ℝ) ^ Module.finrank (ZMod 2) g.1 * (2 : ℝ) ^ (Module.finrank (ZMod 2) g.1).choose 2 ≠ 0 :=
    mul_ne_zero (pow_ne_zero _ (by norm_num)) (pow_ne_zero _ (by norm_num))
  constructor
  · unfold nnzVec
    have hpred : ∀ i : Fin (Npow d),
        ((circuit_d d).A i k ≠ 0) ↔
          (Matrix.toLin' ((equivGMat d).symm i)).domRestrict g.1 = g.2 := by
      intro i
      simp only [circuit_d, Matrix.reindex_apply, Matrix.submatrix_apply, A_G, g]
      by_cases h : (Matrix.toLin' ((equivGMat d).symm i)).domRestrict ((equivGate d).symm k).1 =
          ((equivGate d).symm k).2
      · dsimp only [g] at hcoef
        simp only [h, ↓reduceIte, ne_eq, hcoef, not_false_eq_true]
      · simp only [h, ↓reduceIte, ne_eq, not_true_eq_false]
    rw [← Fintype.card_subtype, ← Fintype.card_subtype]
    refine Fintype.card_congr ?_
    exact
      { toFun := fun ⟨i, hi⟩ => ⟨(equivGMat d).symm i, (hpred i).mp hi⟩
        invFun := fun ⟨X, hX⟩ => ⟨equivGMat d X, (hpred _).mpr (by simpa using hX)⟩
        left_inv := fun ⟨i, _⟩ => Subtype.ext (by simp)
        right_inv := fun ⟨X, _⟩ => Subtype.ext (by simp) }
  · unfold nnzVec
    have hpred : ∀ j : Fin (Npow d),
        ((circuit_d d).B k j ≠ 0) ↔
          (Matrix.toLin' ((equivGMat d).symm j)).domRestrict g.1 = g.2 := by
      intro j
      simp only [circuit_d, Matrix.reindex_apply, Matrix.submatrix_apply, B_G, g]
      by_cases h : (Matrix.toLin' ((equivGMat d).symm j)).domRestrict ((equivGate d).symm k).1 =
          ((equivGate d).symm k).2
      · simp only [h, ↓reduceIte, ne_eq, one_ne_zero, not_false_eq_true]
      · simp only [h, ↓reduceIte, ne_eq, not_true_eq_false]
    rw [← Fintype.card_subtype, ← Fintype.card_subtype]
    refine Fintype.card_congr ?_
    exact
      { toFun := fun ⟨j, hj⟩ => ⟨(equivGMat d).symm j, (hpred j).mp hj⟩
        invFun := fun ⟨X, hX⟩ => ⟨equivGMat d X, (hpred _).mpr (by simpa using hX)⟩
        left_inv := fun ⟨j, _⟩ => Subtype.ext (by simp)
        right_inv := fun ⟨X, _⟩ => Subtype.ext (by simp) }

lemma sum_fiber_card_gateIdx (d : ℕ) :
    (∑ g : GateIdx d,
      (Finset.univ.filter (fun X : GMat d => (Matrix.toLin' X).domRestrict g.1 = g.2)).card) =
      r2 d * 2 ^ (d ^ 2) := by
  rw [Fintype.sum_sigma]
  have hinner : ∀ V : Submodule (ZMod 2) (Fin d → ZMod 2),
      (∑ φ : V →ₗ[ZMod 2] (Fin d → ZMod 2),
        (Finset.univ.filter (fun X : GMat d => (Matrix.toLin' X).domRestrict V = φ)).card) =
        2 ^ (d ^ 2) := by
    intro V
    have hfib :=
      Finset.card_eq_sum_card_fiberwise
        (f := fun X : GMat d => (Matrix.toLin' X).domRestrict V)
        (s := (Finset.univ : Finset (GMat d)))
        (t := (Finset.univ : Finset (V →ₗ[ZMod 2] (Fin d → ZMod 2))))
        (fun _ _ => Finset.mem_univ _)
    rw [← hfib, Finset.card_univ, card_GMat, Npow]
  simp_rw [hinner]
  rw [Finset.sum_const, Finset.card_univ, smul_eq_mul, card_submodules_eq_r2]

lemma sum_fiber_card_fin_gateIdx (d : ℕ) :
    (∑ k : Fin (Fintype.card (GateIdx d)),
      (Finset.univ.filter (fun X : GMat d =>
        (Matrix.toLin' X).domRestrict ((equivGate d).symm k).1 =
          ((equivGate d).symm k).2)).card) =
      r2 d * 2 ^ (d ^ 2) :=
  (Fintype.sum_equiv (equivGate d).symm
    (fun k => (Finset.univ.filter (fun X : GMat d =>
      (Matrix.toLin' X).domRestrict ((equivGate d).symm k).1 =
        ((equivGate d).symm k).2)).card)
    (fun g => (Finset.univ.filter (fun X : GMat d =>
      (Matrix.toLin' X).domRestrict g.1 = g.2)).card)
    (fun _ => rfl)).trans (sum_fiber_card_gateIdx d)

/-- Lemma 2 (Exact `(1/2)`-volume): `ρ_{C_d}(1/2) = r(d, 2) · 2^{d^2}`. -/
lemma circuit_d_halfVolume (d : ℕ) :
    (circuit_d d).halfVolume = (r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2) := by
  unfold Depth2Circuit.halfVolume
  have hterm : ∀ k : Fin (Fintype.card (GateIdx d)),
      Real.sqrt (((nnzVec (fun i => (circuit_d d).A i k) *
        nnzVec (fun j => (circuit_d d).B k j)) : ℕ) : ℝ) =
        ((Finset.univ.filter (fun X : GMat d =>
          (Matrix.toLin' X).domRestrict ((equivGate d).symm k).1 =
            ((equivGate d).symm k).2)).card : ℝ) := by
    intro k
    obtain ⟨hA, hB⟩ := circuit_d_col_row_nnz d k
    rw [hA, hB, Nat.cast_mul, Real.sqrt_mul_self (Nat.cast_nonneg _)]
  change (∑ k : Fin (Fintype.card (GateIdx d)), _) = _
  simp_rw [hterm]
  rw [← Nat.cast_sum, sum_fiber_card_fin_gateIdx d]
  push_cast
  rfl

/-- Lemma 2 (Exact wire size): `S(C_d) = 2 · r(d, 2) · 2^{d^2}`. -/
lemma circuit_d_wireSize (d : ℕ) :
    (circuit_d d).wireSize = 2 * r2 d * 2 ^ (d ^ 2) := by
  rw [Depth2Circuit.wireSize, nnzMat_eq_sum_cols, nnzMat_eq_sum_rows]
  have hA : (∑ k : Fin (circuit_d d).width, nnzVec (fun i => (circuit_d d).A i k)) =
      r2 d * 2 ^ (d ^ 2) := by
    have h1 : ∀ k : Fin (circuit_d d).width,
        nnzVec (fun i => (circuit_d d).A i k) =
          (Finset.univ.filter (fun X : GMat d =>
            (Matrix.toLin' X).domRestrict ((equivGate d).symm k).1 =
              ((equivGate d).symm k).2)).card := fun k => (circuit_d_col_row_nnz d k).1
    simp_rw [h1]
    exact sum_fiber_card_fin_gateIdx d
  have hB : (∑ k : Fin (circuit_d d).width, nnzVec (fun j => (circuit_d d).B k j)) =
      r2 d * 2 ^ (d ^ 2) := by
    have h1 : ∀ k : Fin (circuit_d d).width,
        nnzVec (fun j => (circuit_d d).B k j) =
          (Finset.univ.filter (fun X : GMat d =>
            (Matrix.toLin' X).domRestrict ((equivGate d).symm k).1 =
              ((equivGate d).symm k).2)).card := fun k => (circuit_d_col_row_nnz d k).2
    simp_rw [h1]
    exact sum_fiber_card_fin_gateIdx d
  rw [hA, hB]
  ring

/-- Lemma 2 (`(1/2)`-volume upper bound): `S_{ℝ, 1/2}(M_d) ≤ r(d, 2) · 2^{d^2}`. -/
theorem lemma2_realHalfVolume_le (d : ℕ) :
    realHalfVolume (M_d d) ≤ (r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2) := by
  calc
    realHalfVolume (M_d d) ≤ (circuit_d d).halfVolume :=
      realHalfVolume_le_of_computes (circuit_d_computes d)
    _ = (r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2) := circuit_d_halfVolume d

/-- Lemma 2 (wire-size upper bound): `S_ℝ(M_d) ≤ 2 · r(d, 2) · 2^{d^2}`. -/
theorem lemma2_realWireSize_le (d : ℕ) :
    realWireSize (M_d d) ≤ 2 * r2 d * 2 ^ (d ^ 2) := by
  calc
    realWireSize (M_d d) ≤ (circuit_d d).wireSize :=
      realWireSize_le_of_computes (circuit_d_computes d)
    _ = 2 * r2 d * 2 ^ (d ^ 2) := circuit_d_wireSize d

end ConstructionAndLemma2

/-! ## Section 4: Lemma 3 (Walsh–Hadamard Orthonormal Eigenbasis & Schatten-`p` Lower Bound) -/

section Lemma3Spectral

noncomputable local instance instFintypeLinearMapZMod2''
    (E V : Type*) [AddCommGroup E] [Module (ZMod 2) E] [Finite E]
    [AddCommGroup V] [Module (ZMod 2) V] [Finite V] :
    Fintype (E →ₗ[ZMod 2] V) :=
  @Fintype.ofFinite _ (finite_linearMap_zmod2 E V)

noncomputable local instance instFintypeSubmoduleZMod2''
    (V : Type*) [AddCommGroup V] [Module (ZMod 2) V] [Finite V] :
    Fintype (Submodule (ZMod 2) V) :=
  @Fintype.ofFinite _ (finite_submodule_zmod2 V)

/-- Frobenius `𝔽_2`-inner product `⟨W, X⟩ = ∑_{a,b} W_{a,b} X_{a,b} ∈ 𝔽_2`. -/
def frobInner {d : ℕ} (W X : GMat d) : ZMod 2 :=
  ∑ a : Fin d, ∑ b : Fin d, W a b * X a b

lemma frobInner_comm {d : ℕ} (W X : GMat d) : frobInner W X = frobInner X W := by
  unfold frobInner
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => mul_comm _ _

lemma frobInner_add_right {d : ℕ} (W X Y : GMat d) :
    frobInner W (X + Y) = frobInner W X + frobInner W Y := by
  simp [frobInner, mul_add, Finset.sum_add_distrib]

lemma frobInner_add_left {d : ℕ} (W₁ W₂ X : GMat d) :
    frobInner (W₁ + W₂) X = frobInner W₁ X + frobInner W₂ X := by
  rw [frobInner_comm, frobInner_add_right, frobInner_comm X W₁, frobInner_comm X W₂]

lemma frobInner_zero_left {d : ℕ} (X : GMat d) : frobInner 0 X = 0 := by
  simp [frobInner]

/-- `X ↦ ⟨W, X⟩` as an `𝔽_2`-linear functional on `G_d`. -/
def frobInnerLinear {d : ℕ} (W : GMat d) : GMat d →ₗ[ZMod 2] ZMod 2 where
  toFun := frobInner W
  map_add' := frobInner_add_right W
  map_smul' c X := by
    simp only [frobInner, Matrix.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => by ring

/-- Real additive character `(-1)^{⟨W, X⟩}` on `G_d`. -/
def walshChar {d : ℕ} (W X : GMat d) : ℝ :=
  if frobInner W X = 0 then 1 else -1

lemma zmod2_char_add (a b : ZMod 2) :
    (if a + b = 0 then (1 : ℝ) else -1) =
      (if a = 0 then (1 : ℝ) else -1) * (if b = 0 then (1 : ℝ) else -1) := by
  have h11 : (1 : ZMod 2) + 1 = 0 := by decide
  rcases zmod2_eq_zero_or_one a with rfl | rfl <;>
    rcases zmod2_eq_zero_or_one b with rfl | rfl <;> simp [h11]

lemma walshChar_comm {d : ℕ} (W X : GMat d) : walshChar W X = walshChar X W := by
  simp [walshChar, frobInner_comm]

lemma walshChar_add_right {d : ℕ} (W X Y : GMat d) :
    walshChar W (X + Y) = walshChar W X * walshChar W Y := by
  simp only [walshChar, frobInner_add_right]
  exact zmod2_char_add _ _

lemma walshChar_add_left {d : ℕ} (W₁ W₂ X : GMat d) :
    walshChar (W₁ + W₂) X = walshChar W₁ X * walshChar W₂ X := by
  simp only [walshChar, frobInner_add_left]
  exact zmod2_char_add _ _

/-- Character orthogonality on any `𝔽_2`-subspace `S` for any `𝔽_2`-linear functional `L`. -/
lemma sum_char_submodule {E : Type*} [AddCommGroup E] [Module (ZMod 2) E] [Fintype E]
    (S : Submodule (ZMod 2) E) (L : E →ₗ[ZMod 2] ZMod 2) :
    (∑ x : S, (if L x.1 = 0 then (1 : ℝ) else -1)) =
      if ∀ x ∈ S, L x = 0 then (Fintype.card S : ℝ) else 0 := by
  by_cases h : ∀ x ∈ S, L x = 0
  · rw [ite_eq_left_of_eq_true _ _ (eq_true h)]
    have h1 : ∀ x : S, (if L x.1 = 0 then (1 : ℝ) else -1) = 1 := fun x => by
      rw [h x.1 x.2]
      norm_num
    simp_rw [h1]
    simp
  · rw [ite_eq_right_of_eq_false _ _ (eq_false h)]
    push Not at h
    obtain ⟨x₀, hx₀, hLx₀⟩ := h
    have hL1 : L x₀ = 1 := by
      rcases zmod2_eq_zero_or_one (L x₀) with h0 | h1
      · exact absurd h0 hLx₀
      · exact h1
    set s : ℝ := ∑ x : S, (if L x.1 = 0 then (1 : ℝ) else -1)
    have hshift : s = -s := by
      have hre :
          (∑ x : S, (if L (x.1 + x₀) = 0 then (1 : ℝ) else -1)) = s :=
        Fintype.sum_equiv (Equiv.addRight (⟨x₀, hx₀⟩ : S))
          (fun x : S => if L (x.1 + x₀) = 0 then (1 : ℝ) else -1)
          (fun x : S => if L x.1 = 0 then (1 : ℝ) else -1)
          (fun _ => rfl)
      have hneg : ∀ x : S,
          (if L (x.1 + x₀) = 0 then (1 : ℝ) else -1) = -(if L x.1 = 0 then (1 : ℝ) else -1) := by
        intro x
        rw [map_add, zmod2_char_add, hL1]
        simp
      calc
        s = ∑ x : S, (if L (x.1 + x₀) = 0 then (1 : ℝ) else -1) := hre.symm
        _ = ∑ x : S, -(if L x.1 = 0 then (1 : ℝ) else -1) := Finset.sum_congr rfl fun x _ => hneg x
        _ = -s := by rw [Finset.sum_neg_distrib]
    linarith

/-- Symmetric Walsh–Hadamard orthogonal matrix `U_G ∈ ℝ^{G_d × G_d}`:
`U_G[X, W] = 2^{-d^2/2} (-1)^{⟨W, X⟩}`. -/
noncomputable def U_G (d : ℕ) : Matrix (GMat d) (GMat d) ℝ :=
  fun X W => (Real.sqrt ((2 : ℝ) ^ (d ^ 2)))⁻¹ * walshChar W X

lemma U_G_symm (d : ℕ) : (U_G d)ᵀ = U_G d := by
  ext X W
  simp [U_G, walshChar_comm]

lemma U_G_mul_self (d : ℕ) : U_G d * U_G d = 1 := by
  ext W₁ W₂
  rw [Matrix.mul_apply, Matrix.one_apply]
  have hterm : ∀ X : GMat d,
      U_G d W₁ X * U_G d X W₂ = ((2 : ℝ) ^ (d ^ 2))⁻¹ * walshChar (W₁ + W₂) X := by
    intro X
    unfold U_G
    rw [walshChar_comm X W₁, walshChar_add_left]
    have hsq : (Real.sqrt ((2 : ℝ) ^ (d ^ 2)))⁻¹ * (Real.sqrt ((2 : ℝ) ^ (d ^ 2)))⁻¹ =
        ((2 : ℝ) ^ (d ^ 2))⁻¹ := by
      rw [← mul_inv, Real.mul_self_sqrt (by positivity)]
    calc
      (Real.sqrt ((2 : ℝ) ^ (d ^ 2)))⁻¹ * walshChar W₁ X *
          ((Real.sqrt ((2 : ℝ) ^ (d ^ 2)))⁻¹ * walshChar W₂ X)
          = ((Real.sqrt ((2 : ℝ) ^ (d ^ 2)))⁻¹ * (Real.sqrt ((2 : ℝ) ^ (d ^ 2)))⁻¹) *
              (walshChar W₁ X * walshChar W₂ X) := by ring
      _ = ((2 : ℝ) ^ (d ^ 2))⁻¹ * (walshChar W₁ X * walshChar W₂ X) := by rw [hsq]
  simp_rw [hterm, ← Finset.mul_sum]
  have hsum_top :
      (∑ X : GMat d, walshChar (W₁ + W₂) X) =
        ∑ x : (⊤ : Submodule (ZMod 2) (GMat d)),
          (if frobInnerLinear (W₁ + W₂) x.1 = 0 then (1 : ℝ) else -1) := by
    refine Fintype.sum_equiv
      { toFun := fun X => ⟨X, Submodule.mem_top⟩
        invFun := Subtype.val
        left_inv := fun _ => rfl
        right_inv := fun _ => rfl } _ _ (fun _ => rfl)
  rw [hsum_top, sum_char_submodule]
  have hiff : (∀ x ∈ (⊤ : Submodule (ZMod 2) (GMat d)), frobInnerLinear (W₁ + W₂) x = 0) ↔ W₁ = W₂ := by
    constructor
    · intro h
      ext a b
      let Eab : GMat d := Matrix.of fun i j => if i = a ∧ j = b then 1 else 0
      have hE := h Eab Submodule.mem_top
      have heval : frobInner (W₁ + W₂) Eab = (W₁ + W₂) a b := by
        unfold frobInner
        rw [Finset.sum_eq_single a]
        · rw [Finset.sum_eq_single b]
          · simp [Eab]
          · intro j _ hjb; simp [Eab, hjb]
          · intro hnb; exact absurd (Finset.mem_univ b) hnb
        · intro i _ hia
          refine Finset.sum_eq_zero fun j _ => ?_
          simp [Eab, hia]
        · intro hna; exact absurd (Finset.mem_univ a) hna
      change frobInner (W₁ + W₂) Eab = 0 at hE
      rw [heval, Matrix.add_apply, zmod2_add_eq_zero_iff] at hE
      exact hE
    · intro hEq x _
      subst hEq
      have h0 : W₁ + W₁ = 0 := by
        ext a b
        simp [zmod2_add_eq_zero_iff]
      change frobInner (W₁ + W₁) x = 0
      rw [h0, frobInner_zero_left]
  by_cases hEq : W₁ = W₂
  · rw [ite_eq_left_of_eq_true _ _ (eq_true (hiff.mpr hEq)),
      ite_eq_left_of_eq_true _ _ (eq_true hEq)]
    have hcard : Fintype.card (⊤ : Submodule (ZMod 2) (GMat d)) = 2 ^ (d ^ 2) := by
      calc
        Fintype.card (⊤ : Submodule (ZMod 2) (GMat d)) = Fintype.card (GMat d) :=
          Fintype.card_congr
            { toFun := Subtype.val
              invFun := fun X => ⟨X, Submodule.mem_top⟩
              left_inv := fun _ => rfl
              right_inv := fun _ => rfl }
        _ = 2 ^ (d ^ 2) := card_GMat d
    rw [hcard]
    push_cast
    exact inv_mul_cancel₀ (pow_ne_zero _ (by norm_num))
  · have hnot : ¬ ∀ x ∈ (⊤ : Submodule (ZMod 2) (GMat d)), frobInnerLinear (W₁ + W₂) x = 0 :=
      fun h => hEq (hiff.mp h)
    rw [ite_eq_right_of_eq_false _ _ (eq_false hnot),
      ite_eq_right_of_eq_false _ _ (eq_false hEq), mul_zero]

/-- Reindexed symmetric orthogonal matrix `U_d ∈ ℝ^{N_d × N_d}`. -/
noncomputable def U_d (d : ℕ) : Matrix (Fin (Npow d)) (Fin (Npow d)) ℝ :=
  Matrix.reindex (equivGMat d) (equivGMat d) (U_G d)

lemma U_d_mul_self (d : ℕ) : U_d d * U_d d = 1 := by
  ext i j
  simp only [U_d, Matrix.mul_apply, Matrix.reindex_apply, Matrix.submatrix_apply, Matrix.one_apply]
  have hsum :
      (∑ k : Fin (Npow d),
          U_G d ((equivGMat d).symm i) ((equivGMat d).symm k) *
            U_G d ((equivGMat d).symm k) ((equivGMat d).symm j)) =
        (U_G d * U_G d) ((equivGMat d).symm i) ((equivGMat d).symm j) := by
    rw [Matrix.mul_apply]
    exact Fintype.sum_equiv (equivGMat d).symm _ _ (fun _ => rfl)
  rw [hsum, U_G_mul_self, Matrix.one_apply]
  by_cases h : i = j
  · simp [h]
  · have h' : (equivGMat d).symm i ≠ (equivGMat d).symm j := fun heq =>
      h ((equivGMat d).symm.injective heq)
    simp [h, h']

/-- Eigenvalue `λ_W := ∑_{Z ∈ G_d} 1[det Z ≠ 0] · (-1)^{⟨W, Z⟩}` of `M_d` on `u_W`. -/
def eigVal_G (d : ℕ) (W : GMat d) : ℝ :=
  ∑ Z : GMat d, (if Z.det ≠ 0 then (1 : ℝ) else 0) * walshChar W Z

/-- Eigenvector identity `M_G * U_G = U_G * diagonal (eigVal_G d)`. -/
lemma M_G_mul_U_G (d : ℕ) : M_G d * U_G d = U_G d * Matrix.diagonal (eigVal_G d) := by
  ext X W
  rw [Matrix.mul_apply, Matrix.mul_diagonal]
  have hshift :
      (∑ Y : GMat d, M_G d X Y * U_G d Y W) =
        ∑ Z : GMat d, M_G d X (X + Z) * U_G d (X + Z) W :=
    (Fintype.sum_equiv (Equiv.addLeft X)
      (fun Z => M_G d X (X + Z) * U_G d (X + Z) W)
      (fun Y => M_G d X Y * U_G d Y W)
      (fun _ => rfl)).symm
  rw [hshift]
  have hterm : ∀ Z : GMat d,
      M_G d X (X + Z) * U_G d (X + Z) W =
        U_G d X W * ((if Z.det ≠ 0 then (1 : ℝ) else 0) * walshChar W Z) := by
    intro Z
    have hXX : X + (X + Z) = Z := by
      ext a b
      simp only [Matrix.add_apply]
      rw [← add_assoc]
      have h0 : X a b + X a b = 0 := (zmod2_add_eq_zero_iff _ _).mpr rfl
      rw [h0, zero_add]
    unfold M_G U_G
    rw [hXX, walshChar_add_right]
    ring
  simp_rw [hterm, ← Finset.mul_sum]
  rfl

lemma M_d_mul_U_d (d : ℕ) :
    M_d d * U_d d = U_d d * Matrix.diagonal (fun j => eigVal_G d ((equivGMat d).symm j)) := by
  ext i j
  rw [Matrix.mul_apply, Matrix.mul_diagonal]
  simp only [M_d, U_d, Matrix.reindex_apply, Matrix.submatrix_apply]
  have hsum :
      (∑ k : Fin (Npow d),
          M_G d ((equivGMat d).symm i) ((equivGMat d).symm k) *
            U_G d ((equivGMat d).symm k) ((equivGMat d).symm j)) =
        (M_G d * U_G d) ((equivGMat d).symm i) ((equivGMat d).symm j) := by
    rw [Matrix.mul_apply]
    exact Fintype.sum_equiv (equivGMat d).symm _ _ (fun _ => rfl)
  rw [hsum, M_G_mul_U_G, Matrix.mul_diagonal]

lemma M_d_transpose_mul_self_mul_U_d (d : ℕ) :
    ((M_d d)ᵀ * M_d d) * U_d d =
      U_d d * Matrix.diagonal (fun j => (eigVal_G d ((equivGMat d).symm j)) ^ 2) := by
  rw [M_d_symm, Matrix.mul_assoc, M_d_mul_U_d, ← Matrix.mul_assoc, M_d_mul_U_d, Matrix.mul_assoc,
    Matrix.diagonal_mul_diagonal]
  congr 2
  ext j
  ring

/-- Exact Schatten-`p` norm of `M_d` in terms of its Walsh–Hadamard eigenvalues `λ_W`. -/
lemma schattenNorm_M_d_eq (d : ℕ) (p : ℝ) :
    schattenNorm (M_d d) p = (∑ W : GMat d, |eigVal_G d W| ^ p) ^ (1 / p) := by
  rw [schattenNorm_eq_of_symm_orth_diag (M_d d) (U_d d)
    (fun j => (eigVal_G d ((equivGMat d).symm j)) ^ 2)
    (U_d_mul_self d) (M_d_transpose_mul_self_mul_U_d d) p]
  congr 1
  simp_rw [Real.sqrt_sq_eq_abs]
  exact Fintype.sum_equiv (equivGMat d).symm
    (fun j => |eigVal_G d ((equivGMat d).symm j)| ^ p)
    (fun W => |eigVal_G d W| ^ p)
    (fun _ => rfl)

/-! ### Exact Evaluation of `eigVal_G d W` via Orthogonal Complement `V^⊥` -/

/-- Orthogonal complement `V^⊥ = { z ∈ 𝔽_2^d : ∀ v ∈ V, z · v = 0 }` under standard dot product. -/
def perpSubmodule {d : ℕ} (V : Submodule (ZMod 2) (Fin d → ZMod 2)) :
    Submodule (ZMod 2) (Fin d → ZMod 2) where
  carrier := { z | ∀ v ∈ V, dotProduct z v = 0 }
  add_mem' ha hb v hv := by rw [add_dotProduct, ha v hv, hb v hv, add_zero]
  zero_mem' v _ := zero_dotProduct v
  smul_mem' c z hz v hv := by rw [smul_dotProduct, hz v hv, smul_zero]

/-- Linear evaluation map `z ↦ (v ↦ z · v)` from `𝔽_2^d` to `V*`. -/
def evalDotSubmodule {d : ℕ} (V : Submodule (ZMod 2) (Fin d → ZMod 2)) :
    (Fin d → ZMod 2) →ₗ[ZMod 2] (V →ₗ[ZMod 2] ZMod 2) where
  toFun z :=
    { toFun := fun v => dotProduct z v.1
      map_add' := fun u v => dotProduct_add z u.1 v.1
      map_smul' := fun c u => by simp [dotProduct_smul] }
  map_add' z₁ z₂ := by ext v; exact add_dotProduct z₁ z₂ v.1
  map_smul' c z := by ext v; simp [smul_dotProduct]

lemma ker_evalDotSubmodule {d : ℕ} (V : Submodule (ZMod 2) (Fin d → ZMod 2)) :
    LinearMap.ker (evalDotSubmodule V) = perpSubmodule V := by
  ext z
  simp only [LinearMap.mem_ker, perpSubmodule, Submodule.mem_mk, AddSubmonoid.mem_mk,
    AddSubsemigroup.mem_mk, Set.mem_ofPred_eq, LinearMap.ext_iff, evalDotSubmodule,
    LinearMap.coe_mk, AddHom.coe_mk, LinearMap.zero_apply]
  exact ⟨fun h v hv => h ⟨v, hv⟩, fun h ⟨v, hv⟩ => h v hv⟩

lemma surjective_evalDotSubmodule {d : ℕ} (V : Submodule (ZMod 2) (Fin d → ZMod 2)) :
    Function.Surjective (evalDotSubmodule V) := by
  intro ψ
  obtain ⟨W, hVW⟩ := Submodule.exists_isCompl V
  let ψ' : (Fin d → ZMod 2) →ₗ[ZMod 2] ZMod 2 :=
    ψ.comp (Submodule.projectionOnto V W hVW)
  refine ⟨fun c => ψ' (Pi.single c 1), ?_⟩
  ext ⟨v, hv⟩
  have hdecomp : v = ∑ c : Fin d, v c • Pi.single c (1 : ZMod 2) := by
    ext i
    simp [Finset.sum_apply, Pi.single_apply]
  have hdot : dotProduct (fun c => ψ' (Pi.single c 1)) v = ψ' v := by
    conv_rhs => rw [hdecomp, map_sum]
    unfold dotProduct
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [map_smul, smul_eq_mul, mul_comm]
  change dotProduct (fun c => ψ' (Pi.single c 1)) v = ψ ⟨v, hv⟩
  rw [hdot]
  change ψ (Submodule.projectionOnto V W hVW (⟨v, hv⟩ : V).1) = ψ ⟨v, hv⟩
  rw [Submodule.projectionOnto_apply_left hVW ⟨v, hv⟩]

lemma finrank_perpSubmodule {d : ℕ} (V : Submodule (ZMod 2) (Fin d → ZMod 2)) :
    Module.finrank (ZMod 2) (perpSubmodule V) = d - Module.finrank (ZMod 2) V := by
  have hrk := LinearMap.finrank_range_add_finrank_ker (evalDotSubmodule V)
  rw [LinearMap.range_eq_top.mpr (surjective_evalDotSubmodule V), finrank_top,
    Module.finrank_linearMap_self, ker_evalDotSubmodule, Module.finrank_fin_fun] at hrk
  omega

lemma perpSubmodule_perpSubmodule {d : ℕ} (V : Submodule (ZMod 2) (Fin d → ZMod 2)) :
    perpSubmodule (perpSubmodule V) = V := by
  have hle : V ≤ perpSubmodule (perpSubmodule V) := by
    intro v hv z hz
    rw [dotProduct_comm]
    exact hz v hv
  have hdim : Module.finrank (ZMod 2) (perpSubmodule (perpSubmodule V)) =
      Module.finrank (ZMod 2) V := by
    rw [finrank_perpSubmodule, finrank_perpSubmodule]
    have hVle := Submodule.finrank_le V
    rw [Module.finrank_fin_fun] at hVle
    omega
  exact (Submodule.eq_of_le_of_finrank_eq hle hdim.symm).symm

/-- Subspace `𝒦_V = { Z ∈ 𝔽_2^{d × d} : V ≤ ker Z }`. -/
def kernelSubmodule {d : ℕ} (V : Submodule (ZMod 2) (Fin d → ZMod 2)) :
    Submodule (ZMod 2) (GMat d) where
  carrier := { Z | V ≤ LinearMap.ker (Matrix.toLin' Z) }
  add_mem' hA hB v hv := by
    rw [LinearMap.mem_ker, Matrix.toLin'_apply, Matrix.add_mulVec]
    have ha := hA hv
    have hb := hB hv
    rw [LinearMap.mem_ker, Matrix.toLin'_apply] at ha hb
    rw [ha, hb, add_zero]
  zero_mem' v _ := by simp
  smul_mem' c Z hZ v hv := by
    rw [LinearMap.mem_ker, Matrix.toLin'_apply, Matrix.smul_mulVec]
    have hz := hZ hv
    rw [LinearMap.mem_ker, Matrix.toLin'_apply] at hz
    rw [hz, smul_zero]

lemma mem_kernelSubmodule_iff {d : ℕ} (V : Submodule (ZMod 2) (Fin d → ZMod 2)) (Z : GMat d) :
    Z ∈ kernelSubmodule V ↔ ∀ a : Fin d, Z a ∈ perpSubmodule V := by
  constructor
  · intro hZ a v hv
    have hv0 := hZ hv
    rw [LinearMap.mem_ker, Matrix.toLin'_apply] at hv0
    exact congrFun hv0 a
  · intro hrows v hv
    rw [LinearMap.mem_ker, Matrix.toLin'_apply]
    ext a
    exact hrows a v hv

lemma card_kernelSubmodule {d : ℕ} (V : Submodule (ZMod 2) (Fin d → ZMod 2)) :
    Fintype.card (kernelSubmodule V) = 2 ^ (d * (d - Module.finrank (ZMod 2) V)) := by
  let e : kernelSubmodule V ≃ (Fin d → perpSubmodule V) :=
    { toFun := fun ⟨Z, hZ⟩ a => ⟨Z a, (mem_kernelSubmodule_iff V Z).mp hZ a⟩
      invFun := fun f =>
        ⟨Matrix.of fun a b => (f a).1 b,
          (mem_kernelSubmodule_iff V _).mpr fun a => (f a).2⟩
      left_inv := fun ⟨Z, _⟩ => Subtype.ext (by ext a b; rfl)
      right_inv := fun f => by ext a b; rfl }
  rw [Fintype.card_congr e, Fintype.card_pi_const, card_zmod2_space (perpSubmodule V),
    finrank_perpSubmodule, ← pow_mul, mul_comm]

lemma forall_kernelSubmodule_frobInner_eq_zero_iff {d : ℕ}
    (V : Submodule (ZMod 2) (Fin d → ZMod 2)) (W : GMat d) :
    (∀ Z ∈ kernelSubmodule V, frobInnerLinear W Z = 0) ↔ ∀ a : Fin d, W a ∈ V := by
  constructor
  · intro h a
    rw [← perpSubmodule_perpSubmodule V]
    intro z hz
    let Za : GMat d := Matrix.of fun i j => if i = a then z j else 0
    have hZa : Za ∈ kernelSubmodule V := by
      rw [mem_kernelSubmodule_iff]
      intro i
      by_cases hi : i = a
      · subst hi
        have hrow : Za i = z := by ext j; simp [Za]
        rw [hrow]
        exact hz
      · have hrow : Za i = 0 := by ext j; simp [Za, hi]
        rw [hrow]
        exact Submodule.zero_mem _
    have h0 := h Za hZa
    have heval : frobInner W Za = dotProduct (W a) z := by
      unfold frobInner dotProduct
      rw [Finset.sum_eq_single a]
      · refine Finset.sum_congr rfl fun b _ => ?_; simp [Za]
      · intro i _ hia
        refine Finset.sum_eq_zero fun b _ => ?_; simp [Za, hia]
      · intro hna; exact absurd (Finset.mem_univ a) hna
    change frobInner W Za = 0 at h0
    rw [← heval]
    exact h0
  · intro hW Z hZ
    have hrows := (mem_kernelSubmodule_iff V Z).mp hZ
    change frobInner W Z = 0
    unfold frobInner
    refine Finset.sum_eq_zero fun a _ => ?_
    have hdot : dotProduct (Z a) (W a) = 0 := hrows a (W a) (hW a)
    rw [dotProduct_comm] at hdot
    exact hdot

/-- Lemma 3 (Exact closed form of every eigenvalue `λ_W` of `M_d`):
`λ_W = ∑_{rowspace(W) ≤ V} (-1)^{dim V} · 2^{C(dim V, 2) + d(d - dim V)}`. -/
theorem eigVal_G_eq_sum_subspaces {d : ℕ} (W : GMat d) :
    eigVal_G d W =
      ∑ V : Submodule (ZMod 2) (Fin d → ZMod 2),
        if ∀ a : Fin d, W a ∈ V then
          (-1 : ℝ) ^ Module.finrank (ZMod 2) V *
            (2 : ℝ) ^ ((Module.finrank (ZMod 2) V).choose 2 +
              d * (d - Module.finrank (ZMod 2) V))
        else 0 := by
  unfold eigVal_G
  simp_rw [det_ne_zero_indicator_eq_sum_subspaces, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun V _ => ?_
  have hinner :
      (∑ Z : GMat d,
          (if V ≤ LinearMap.ker (Matrix.toLin' Z) then
            (-1 : ℝ) ^ Module.finrank (ZMod 2) V * (2 : ℝ) ^ (Module.finrank (ZMod 2) V).choose 2
          else 0) * walshChar W Z) =
        ((-1 : ℝ) ^ Module.finrank (ZMod 2) V * (2 : ℝ) ^ (Module.finrank (ZMod 2) V).choose 2) *
          (∑ Z : kernelSubmodule V, (if frobInnerLinear W Z.1 = 0 then (1 : ℝ) else -1)) := by
    have hfilt :
        (∑ Z : GMat d,
            (if V ≤ LinearMap.ker (Matrix.toLin' Z) then
              (-1 : ℝ) ^ Module.finrank (ZMod 2) V * (2 : ℝ) ^ (Module.finrank (ZMod 2) V).choose 2
            else 0) * walshChar W Z) =
          ∑ Z ∈ Finset.univ.filter (fun Z : GMat d => Z ∈ kernelSubmodule V),
            ((-1 : ℝ) ^ Module.finrank (ZMod 2) V * (2 : ℝ) ^ (Module.finrank (ZMod 2) V).choose 2) *
              walshChar W Z := by
      rw [Finset.sum_filter]
      refine Finset.sum_congr rfl fun Z _ => ?_
      change (if Z ∈ kernelSubmodule V then _ else 0) * _ = _
      split_ifs <;> simp
    rw [hfilt, ← Finset.mul_sum]
    congr 1
    rw [Finset.sum_subtype (Finset.univ.filter (fun Z : GMat d => Z ∈ kernelSubmodule V))
      (p := fun Z : GMat d => Z ∈ kernelSubmodule V) (fun Z => by simp)]
    rfl
  rw [hinner, sum_char_submodule]
  by_cases hW : ∀ a : Fin d, W a ∈ V
  · have hk := (forall_kernelSubmodule_frobInner_eq_zero_iff V W).mpr hW
    rw [ite_eq_left_of_eq_true _ _ (eq_true hk),
      ite_eq_left_of_eq_true _ _ (eq_true hW), card_kernelSubmodule]
    push_cast
    rw [pow_add]
    ring
  · have hnk : ¬ ∀ Z ∈ kernelSubmodule V, frobInnerLinear W Z = 0 :=
      fun hk => hW ((forall_kernelSubmodule_frobInner_eq_zero_iff V W).mp hk)
    rw [ite_eq_right_of_eq_false _ _ (eq_false hnk),
      ite_eq_right_of_eq_false _ _ (eq_false hW), mul_zero]

/-- Lemma 3(2): For every `W ∈ GL_d(𝔽_2)`, `λ_W = (-1)^d · 2^{C(d, 2)}`. -/
theorem eigVal_G_of_det_ne_zero {d : ℕ} {W : GMat d} (hW : W.det ≠ 0) :
    eigVal_G d W = (-1 : ℝ) ^ d * (2 : ℝ) ^ (d.choose 2) := by
  rw [eigVal_G_eq_sum_subspaces]
  have hiff : ∀ V : Submodule (ZMod 2) (Fin d → ZMod 2),
      (∀ a : Fin d, W a ∈ V) ↔ V = ⊤ := by
    intro V
    constructor
    · intro hrows
      rw [eq_top_iff]
      intro y _
      have hu : IsUnit Wᵀ.det := isUnit_iff_ne_zero.mpr (by rwa [Matrix.det_transpose])
      let x : Fin d → ZMod 2 := Wᵀ⁻¹ *ᵥ y
      have hy : y = ∑ a : Fin d, x a • W a := by
        have hmul : Wᵀ *ᵥ x = y := by
          simp [x, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv Wᵀ hu]
        rw [← hmul]
        ext b
        simp [Matrix.mulVec, dotProduct, Finset.sum_apply, mul_comm]
      rw [hy]
      exact Submodule.sum_mem V fun a _ => Submodule.smul_mem V (x a) (hrows a)
    · intro htop a
      rw [htop]
      exact Submodule.mem_top
  have hcongr :
      (∑ V : Submodule (ZMod 2) (Fin d → ZMod 2),
          if ∀ a : Fin d, W a ∈ V then
            (-1 : ℝ) ^ Module.finrank (ZMod 2) V *
              (2 : ℝ) ^ ((Module.finrank (ZMod 2) V).choose 2 +
                d * (d - Module.finrank (ZMod 2) V))
          else 0) =
        ∑ V : Submodule (ZMod 2) (Fin d → ZMod 2),
          if V = ⊤ then
            (-1 : ℝ) ^ Module.finrank (ZMod 2) V *
              (2 : ℝ) ^ ((Module.finrank (ZMod 2) V).choose 2 +
                d * (d - Module.finrank (ZMod 2) V))
          else 0 := by
    refine Finset.sum_congr rfl fun V _ => ?_
    by_cases h : V = ⊤
    · simp [h]
    · have hn : ¬ ∀ a : Fin d, W a ∈ V := fun hr => h ((hiff V).mp hr)
      simp [h, hn]
  rw [hcongr, Finset.sum_ite_eq' Finset.univ (⊤ : Submodule (ZMod 2) (Fin d → ZMod 2))]
  simp [finrank_top]

/-- Lemma 3 Schatten-`p` norm lower bound: for all `d : ℕ` and `p > 0`,
`|GL_d(𝔽_2)|^{1/p} · 2^{C(d, 2)} ≤ ‖M_d‖_{S_p}`. -/
theorem lemma3_schattenNorm_ge (d : ℕ) {p : ℝ} (hp : 0 < p) :
    (glCard d : ℝ) ^ (1 / p) * (2 : ℝ) ^ (d.choose 2) ≤ schattenNorm (M_d d) p := by
  rw [schattenNorm_M_d_eq]
  have hsum_ge :
      (glCard d : ℝ) * ((2 : ℝ) ^ (d.choose 2)) ^ p ≤ ∑ W : GMat d, |eigVal_G d W| ^ p := by
    calc
      (glCard d : ℝ) * ((2 : ℝ) ^ (d.choose 2)) ^ p
          = ∑ _W ∈ Finset.univ.filter (fun W : GMat d => W.det ≠ 0), ((2 : ℝ) ^ (d.choose 2)) ^ p := by
            rw [Finset.sum_const, nsmul_eq_mul, ← Fintype.card_subtype, card_gl_eq_glCard]
      _ = ∑ W ∈ Finset.univ.filter (fun W : GMat d => W.det ≠ 0), |eigVal_G d W| ^ p := by
            refine Finset.sum_congr rfl fun W hW => ?_
            rw [Finset.mem_filter] at hW
            rw [eigVal_G_of_det_ne_zero hW.2, abs_mul, abs_pow, abs_neg, abs_one, one_pow,
              one_mul, abs_of_nonneg (by positivity)]
      _ ≤ ∑ W : GMat d, |eigVal_G d W| ^ p :=
            Finset.sum_le_univ_sum_of_nonneg fun W => Real.rpow_nonneg (abs_nonneg _) p
  have hpow := Real.rpow_le_rpow (by positivity) hsum_ge (by positivity : 0 ≤ 1 / p)
  calc
    (glCard d : ℝ) ^ (1 / p) * (2 : ℝ) ^ (d.choose 2)
        = (glCard d : ℝ) ^ (1 / p) * (((2 : ℝ) ^ (d.choose 2)) ^ p) ^ (1 / p) := by
          rw [← Real.rpow_mul (by positivity), mul_one_div_cancel hp.ne', Real.rpow_one]
    _ = ((glCard d : ℝ) * ((2 : ℝ) ^ (d.choose 2)) ^ p) ^ (1 / p) := by
          rw [Real.mul_rpow (Nat.cast_nonneg _) (by positivity)]
    _ ≤ (∑ W : GMat d, |eigVal_G d W| ^ p) ^ (1 / p) := hpow

end Lemma3Spectral

/-! ## Section 5: Theorem 1 (Concrete Counterexample at `d = 11`, `N = 2^121`) -/

section Theorem1Concrete

lemma r2_11_eq : r2 11 = 8933488744 := by decide

lemma glCard_11_eq : glCard 11 = 768105432118265670534631586896281600 := by decide

lemma exact_ineq_d11 :
    3 * (r2 11 * 2 ^ (11 ^ 2 - Nat.choose 11 2)) ^ 6 < (glCard 11) ^ 5 := by
  have hexp : 11 ^ 2 - Nat.choose 11 2 = 66 := by decide
  rw [hexp, r2_11_eq, glCard_11_eq]
  norm_num

private lemma choose_two_le_sq (d : ℕ) : d.choose 2 ≤ d ^ 2 := by
  have h2 : 2 * d.choose 2 = d * (d - 1) := by
    rw [Nat.choose_two_right, Nat.mul_div_cancel' (Nat.even_mul_pred_self d).two_dvd]
  have hle : d * (d - 1) ≤ d ^ 2 := by
    rw [sq]
    exact Nat.mul_le_mul_left d (Nat.sub_le d 1)
  omega

private lemma theorem1_of_sixth_pow_ineq (d : ℕ)
    (h : 3 * (r2 d * 2 ^ (d ^ 2 - d.choose 2)) ^ 6 < (glCard d) ^ 5) :
    (3 : ℝ) ^ (1 / 6 : ℝ) * realHalfVolume (M_d d) < schattenNorm (M_d d) (6 / 5 : ℝ) ∧
      realHalfVolume (M_d d) < schattenNorm (M_d d) (6 / 5 : ℝ) := by
  have hU : realHalfVolume (M_d d) ≤ (r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2) :=
    lemma2_realHalfVolume_le d
  have hL : (glCard d : ℝ) ^ (5 / 6 : ℝ) * (2 : ℝ) ^ (d.choose 2) ≤
      schattenNorm (M_d d) (6 / 5 : ℝ) := by
    have hge := lemma3_schattenNorm_ge d (p := (6 / 5 : ℝ)) (by norm_num)
    have hdiv : (1 : ℝ) / (6 / 5 : ℝ) = (5 / 6 : ℝ) := by norm_num
    rwa [hdiv] at hge
  set c : ℕ := 2 ^ (d ^ 2 - d.choose 2)
  set A : ℝ := (3 : ℝ) ^ (1 / 6 : ℝ) * ((r2 d : ℝ) * (c : ℝ))
  set B : ℝ := (glCard d : ℝ) ^ (5 / 6 : ℝ)
  have hA_nonneg : 0 ≤ A := by positivity
  have hB_nonneg : 0 ≤ B := by positivity
  have hA6 : A ^ 6 = 3 * ((r2 d : ℝ) * (c : ℝ)) ^ 6 := by
    have h3 : ((3 : ℝ) ^ (1 / 6 : ℝ)) ^ (6 : ℕ) = 3 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    simp only [A]
    rw [mul_pow, h3]
  have hB6 : B ^ 6 = (glCard d : ℝ) ^ 5 := by
    simp only [B]
    rw [← Real.rpow_natCast, ← Real.rpow_mul (Nat.cast_nonneg _)]
    norm_num
  have hAB6 : A ^ 6 < B ^ 6 := by
    rw [hA6, hB6]
    have hcast : ((3 * (r2 d * c) ^ 6 : ℕ) : ℝ) < (((glCard d) ^ 5 : ℕ) : ℝ) :=
      Nat.cast_lt.mpr h
    simpa only [Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] using hcast
  have hAB : A < B := (pow_lt_pow_iff_left₀ hA_nonneg hB_nonneg (by norm_num : 6 ≠ 0)).mp hAB6
  have hAB_mul :
      (3 : ℝ) ^ (1 / 6 : ℝ) * ((r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2)) <
        (glCard d : ℝ) ^ (5 / 6 : ℝ) * (2 : ℝ) ^ (d.choose 2) := by
    have hmul := mul_lt_mul_of_pos_right hAB (pow_pos (by norm_num : (0 : ℝ) < 2) (d.choose 2))
    have hsplit : (c : ℝ) * (2 : ℝ) ^ (d.choose 2) = (2 : ℝ) ^ (d ^ 2) := by
      simp only [c, Nat.cast_pow, Nat.cast_ofNat]
      rw [← pow_add, Nat.sub_add_cancel (choose_two_le_sq d)]
    have hEq : A * (2 : ℝ) ^ (d.choose 2) =
        (3 : ℝ) ^ (1 / 6 : ℝ) * ((r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2)) := by
      simp only [A]
      rw [mul_assoc, mul_assoc, hsplit]
    rwa [hEq] at hmul
  have hstrong : (3 : ℝ) ^ (1 / 6 : ℝ) * realHalfVolume (M_d d) <
      schattenNorm (M_d d) (6 / 5 : ℝ) := by
    calc
      (3 : ℝ) ^ (1 / 6 : ℝ) * realHalfVolume (M_d d)
          ≤ (3 : ℝ) ^ (1 / 6 : ℝ) * ((r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2)) :=
        mul_le_mul_of_nonneg_left hU (by positivity)
      _ < (glCard d : ℝ) ^ (5 / 6 : ℝ) * (2 : ℝ) ^ (d.choose 2) := hAB_mul
      _ ≤ schattenNorm (M_d d) (6 / 5 : ℝ) := hL
  have hvol_nonneg : 0 ≤ realHalfVolume (M_d d) :=
    le_trans (by norm_num) (one_le_realHalfVolume_of_ne_zero (M_d_ne_zero d))
  have h1le : (1 : ℝ) ≤ (3 : ℝ) ^ (1 / 6 : ℝ) := Real.one_le_rpow (by norm_num) (by norm_num)
  have hweak : realHalfVolume (M_d d) < schattenNorm (M_d d) (6 / 5 : ℝ) := by
    calc
      realHalfVolume (M_d d) = 1 * realHalfVolume (M_d d) := (one_mul _).symm
      _ ≤ (3 : ℝ) ^ (1 / 6 : ℝ) * realHalfVolume (M_d d) :=
        mul_le_mul_of_nonneg_right h1le hvol_nonneg
      _ < schattenNorm (M_d d) (6 / 5 : ℝ) := hstrong
  exact ⟨hstrong, hweak⟩

/-- **Theorem 1 (Concrete Counterexample at `d = 11`, `N = 2^121`).**
The explicit symmetric Boolean matrix `M_d 11 ∈ {0, 1}^{2^121 × 2^121}` satisfies
`3^{1/6} · S_{ℝ, 1/2}(M_11) < ‖M_11‖_{S_{6/5}}` and hence `S_{ℝ, 1/2}(M_11) < ‖M_11‖_{S_{6/5}}`. -/
theorem theorem1_concrete_d11 :
    (3 : ℝ) ^ (1 / 6 : ℝ) * realHalfVolume (M_d 11) < schattenNorm (M_d 11) (6 / 5 : ℝ) ∧
      realHalfVolume (M_d 11) < schattenNorm (M_d 11) (6 / 5 : ℝ) :=
  theorem1_of_sixth_pow_ineq 11 exact_ineq_d11

/-- Exact existential refutation of `rigidity-tensors-disjointness-vol-r1`. -/
theorem refutation_rigidity_tensors_disjointness_vol_r1 :
    ∃ (N : ℕ) (_ : 1 ≤ N) (M : Matrix (Fin N) (Fin N) ℝ),
      IsBooleanMatrix M ∧ realHalfVolume M < schattenNorm M (6 / 5 : ℝ) :=
  ⟨Npow 11, Npow_pos 11, M_d 11, M_d_isBoolean 11, theorem1_concrete_d11.2⟩

/-- Direct negation of `ConjectureStatement`. -/
theorem not_conjecture_rigidity_tensors_disjointness_vol_r1 : ¬ ConjectureStatement := by
  intro hConj
  obtain ⟨N, hN, M, hBool, hlt⟩ := refutation_rigidity_tensors_disjointness_vol_r1
  exact not_le_of_gt hlt (hConj N hN M hBool)

end Theorem1Concrete

/-! ## Section 6: Theorem 2 (Asymptotic Refutation for All `p ∈ [1, 4/3)` and Full Wire Size) -/

section Theorem2Asymptotic

lemma prod_one_sub_ge_one_sub_sum {k : ℕ} (x : ℕ → ℝ)
    (hx0 : ∀ i, 0 ≤ x i) (hx1 : ∀ i, x i ≤ 1) :
    1 - ∑ i ∈ Finset.range k, x i ≤ ∏ i ∈ Finset.range k, (1 - x i) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, Finset.prod_range_succ]
    have hS : 0 ≤ ∑ i ∈ Finset.range k, x i := Finset.sum_nonneg fun i _ => hx0 i
    have hxk0 : 0 ≤ x k := hx0 k
    have hxk1 : 0 ≤ 1 - x k := by linarith [hx1 k]
    calc
      1 - (∑ i ∈ Finset.range k, x i + x k)
          ≤ (1 - ∑ i ∈ Finset.range k, x i) * (1 - x k) := by nlinarith
      _ ≤ (∏ i ∈ Finset.range k, (1 - x i)) * (1 - x k) :=
        mul_le_mul_of_nonneg_right ih hxk1

lemma sum_inv_pow2_eq (k : ℕ) :
    (∑ t ∈ Finset.range k, (1 / 2 : ℝ) ^ (t + 2)) = 1 / 2 - (1 / 2 : ℝ) ^ (k + 1) := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring

lemma prod_one_sub_inv_pow2_gt_quarter (m : ℕ) :
    (1 / 4 : ℝ) < ∏ t ∈ Finset.range m, (1 - (1 / 2 : ℝ) ^ (t + 1)) := by
  cases m with
  | zero => norm_num
  | succ k =>
    rw [Finset.prod_range_succ']
    have h0 : (1 - (1 / 2 : ℝ) ^ (0 + 1)) = 1 / 2 := by norm_num
    rw [h0]
    have hprod :
        1 / 2 < ∏ t ∈ Finset.range k, (1 - (1 / 2 : ℝ) ^ (t + 2)) := by
      have hge := prod_one_sub_ge_one_sub_sum (k := k) (fun t => (1 / 2 : ℝ) ^ (t + 2))
        (fun t => by positivity)
        (fun t => by
          have : (1 / 2 : ℝ) ^ (t + 2) ≤ (1 / 2 : ℝ) ^ 0 :=
            pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.zero_le _)
          simpa using this)
      rw [sum_inv_pow2_eq] at hge
      have hpos : (0 : ℝ) < (1 / 2 : ℝ) ^ (k + 1) := by positivity
      linarith
    linarith

lemma glCard_eq_pow_mul_prod (d : ℕ) :
    (glCard d : ℝ) = (2 : ℝ) ^ (d ^ 2) * ∏ t ∈ Finset.range d, (1 - (1 / 2 : ℝ) ^ (t + 1)) := by
  unfold glCard prodPow2Sub
  push_cast
  have hterm : ∀ i ∈ Finset.range d,
      ((2 ^ d - 2 ^ i : ℕ) : ℝ) = (2 : ℝ) ^ d * (1 - (1 / 2 : ℝ) ^ (d - i)) := by
    intro i hi
    rw [Finset.mem_range] at hi
    have hle : 2 ^ i ≤ 2 ^ d := Nat.pow_le_pow_right (by norm_num) hi.le
    rw [Nat.cast_sub hle, Nat.cast_pow, Nat.cast_pow, Nat.cast_ofNat]
    have hpow : (2 : ℝ) ^ d * (1 / 2 : ℝ) ^ (d - i) = (2 : ℝ) ^ i := by
      rw [one_div_pow, mul_one_div, div_eq_iff (pow_ne_zero _ (by norm_num : (2 : ℝ) ≠ 0)),
        ← pow_add, Nat.add_sub_of_le hi.le]
    linarith
  rw [Finset.prod_congr rfl hterm, Finset.prod_mul_distrib, Finset.prod_const, Finset.card_range,
    ← pow_mul, ← sq]
  congr 1
  rw [← Finset.prod_range_reflect (fun t => 1 - (1 / 2 : ℝ) ^ (t + 1)) d]
  refine Finset.prod_congr rfl fun i hi => ?_
  rw [Finset.mem_range] at hi
  have hidx : d - 1 - i + 1 = d - i := by omega
  rw [hidx]

lemma glCard_gt_quarter_pow (d : ℕ) :
    (1 / 4 : ℝ) * (2 : ℝ) ^ (d ^ 2) < (glCard d : ℝ) := by
  rw [glCard_eq_pow_mul_prod]
  have h := prod_one_sub_inv_pow2_gt_quarter d
  nlinarith [pow_pos (by norm_num : (0 : ℝ) < 2) (d ^ 2)]

lemma qBinom2_lt_four_pow (d j : ℕ) (hj : j ≤ d) :
    (qBinom2 d j : ℝ) < 4 * (2 : ℝ) ^ ((d : ℝ) ^ 2 / 4) := by
  have hmul : (qBinom2 d j : ℝ) * (glCard j : ℝ) = (prodPow2Sub d j : ℝ) := by
    exact_mod_cast qBinom2_mul_glCard d j
  have hprod_le : (prodPow2Sub d j : ℝ) ≤ (2 : ℝ) ^ (d * j) := by
    have hnat : prodPow2Sub d j ≤ 2 ^ (d * j) := by
      unfold prodPow2Sub
      calc
        ∏ i ∈ Finset.range j, (2 ^ d - 2 ^ i) ≤ ∏ _i ∈ Finset.range j, 2 ^ d :=
          Finset.prod_le_prod (fun _ _ => Nat.sub_le _ _)
        _ = (2 ^ d) ^ j := by rw [Finset.prod_const, Finset.card_range]
        _ = 2 ^ (d * j) := by rw [← pow_mul]
    exact_mod_cast hnat
  have hgl := glCard_gt_quarter_pow j
  by_cases hq : qBinom2 d j = 0
  · rw [hq, Nat.cast_zero]
    positivity
  · have hqpos : (0 : ℝ) < (qBinom2 d j : ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero hq)
    have h1 : (qBinom2 d j : ℝ) * ((1 / 4 : ℝ) * (2 : ℝ) ^ (j ^ 2)) < (2 : ℝ) ^ (d * j) :=
      lt_of_lt_of_le (mul_lt_mul_of_pos_left hgl hqpos) (hmul.trans_le hprod_le)
    have hdiv : (qBinom2 d j : ℝ) < 4 * (2 : ℝ) ^ (d * j - j ^ 2) := by
      have hpow_eq : (2 : ℝ) ^ (d * j) = (2 : ℝ) ^ (j ^ 2) * (2 : ℝ) ^ (d * j - j ^ 2) := by
        rw [← pow_add, Nat.add_sub_of_le (by rw [sq]; exact Nat.mul_le_mul_right j hj)]
      rw [hpow_eq] at h1
      have h2jpos : (0 : ℝ) < (2 : ℝ) ^ (j ^ 2) := by positivity
      nlinarith
    have hexp_le : ((d * j - j ^ 2 : ℕ) : ℝ) ≤ (d : ℝ) ^ 2 / 4 := by
      have hle : j ^ 2 ≤ d * j := by rw [sq]; exact Nat.mul_le_mul_right j hj
      rw [Nat.cast_sub hle, Nat.cast_mul, Nat.cast_pow]
      nlinarith [sq_nonneg ((d : ℝ) - 2 * (j : ℝ))]
    have hpow_le : (2 : ℝ) ^ (d * j - j ^ 2) ≤ (2 : ℝ) ^ ((d : ℝ) ^ 2 / 4) := by
      rw [← Real.rpow_natCast]
      exact Real.rpow_le_rpow_of_exponent_le (by norm_num) hexp_le
    linarith

lemma r2_lt_bound (d : ℕ) :
    (r2 d : ℝ) < 4 * ((d : ℝ) + 1) * (2 : ℝ) ^ ((d : ℝ) ^ 2 / 4) := by
  unfold r2
  push_cast
  have hsum :
      (∑ j ∈ Finset.range (d + 1), (qBinom2 d j : ℝ)) <
        ∑ _j ∈ Finset.range (d + 1), (4 * (2 : ℝ) ^ ((d : ℝ) ^ 2 / 4)) := by
    refine Finset.sum_lt_sum_of_nonempty ⟨0, Finset.mem_range.mpr (Nat.zero_lt_succ d)⟩ fun j hj => ?_
    rw [Finset.mem_range] at hj
    exact qBinom2_lt_four_pow d j (by omega)
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
  push_cast at hsum
  linarith

/-- Theorem 2 upper bound on `(1/2)`-volume and full depth-2 wire size. -/
theorem theorem2_upper_bound (d : ℕ) :
    realHalfVolume (M_d d) ≤ (realWireSize (M_d d) : ℝ) / 2 ∧
      (realWireSize (M_d d) : ℝ) / 2 ≤ (r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2) ∧
      (r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2) < 4 * ((d : ℝ) + 1) * (2 : ℝ) ^ ((5 / 4 : ℝ) * (d : ℝ) ^ 2) := by
  refine ⟨realHalfVolume_le_half_realWireSize (M_d d), ?_, ?_⟩
  · have hw : (realWireSize (M_d d) : ℝ) ≤ 2 * (r2 d : ℝ) * (2 : ℝ) ^ (d ^ 2) := by
      exact_mod_cast lemma2_realWireSize_le d
    linarith
  · have hr := r2_lt_bound d
    have hmul := mul_lt_mul_of_pos_right hr (pow_pos (by norm_num : (0 : ℝ) < 2) (d ^ 2))
    have hpow : (2 : ℝ) ^ ((d : ℝ) ^ 2 / 4) * (2 : ℝ) ^ (d ^ 2) =
        (2 : ℝ) ^ ((5 / 4 : ℝ) * (d : ℝ) ^ 2) := by
      rw [← Real.rpow_natCast (2 : ℝ) (d ^ 2), ← Real.rpow_add (by norm_num)]
      push_cast
      congr 1
      ring
    rw [mul_assoc, hpow] at hmul
    exact hmul

/-- Theorem 2 lower bound on Schatten-`p` norm for all `p ≥ 1`. -/
theorem theorem2_lower_bound (d : ℕ) {p : ℝ} (hp : 1 ≤ p) :
    (4 : ℝ) ^ (-(1 / p)) * (2 : ℝ) ^ ((1 / 2 + 1 / p) * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) <
      schattenNorm (M_d d) p := by
  have hp0 : 0 < p := lt_of_lt_of_le (by norm_num) hp
  have hge := lemma3_schattenNorm_ge d hp0
  have hgl := glCard_gt_quarter_pow d
  have hrpow :
      ((1 / 4 : ℝ) * (2 : ℝ) ^ (d ^ 2)) ^ (1 / p) < (glCard d : ℝ) ^ (1 / p) :=
    Real.rpow_lt_rpow (by positivity) hgl (by positivity)
  have hmul :
      ((1 / 4 : ℝ) * (2 : ℝ) ^ (d ^ 2)) ^ (1 / p) * (2 : ℝ) ^ (d.choose 2) <
        (glCard d : ℝ) ^ (1 / p) * (2 : ℝ) ^ (d.choose 2) :=
    mul_lt_mul_of_pos_right hrpow (by positivity)
  have hchoose : ((d.choose 2 : ℕ) : ℝ) = (1 / 2 : ℝ) * (d : ℝ) ^ 2 - (1 / 2 : ℝ) * (d : ℝ) := by
    have h2 : 2 * d.choose 2 = d * (d - 1) := by
      rw [Nat.choose_two_right, Nat.mul_div_cancel' (Nat.even_mul_pred_self d).two_dvd]
    cases d with
    | zero => simp
    | succ k =>
      have h2' : (2 : ℝ) * ((Nat.choose (k + 1) 2 : ℕ) : ℝ) = ((k + 1 : ℕ) : ℝ) * (k : ℝ) := by
        exact_mod_cast h2
      push_cast at h2' ⊢
      linarith
  have hlhs :
      ((1 / 4 : ℝ) * (2 : ℝ) ^ (d ^ 2)) ^ (1 / p) * (2 : ℝ) ^ (d.choose 2) =
        (4 : ℝ) ^ (-(1 / p)) * (2 : ℝ) ^ ((1 / 2 + 1 / p) * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) := by
    rw [Real.mul_rpow (by positivity) (by positivity)]
    have h4 : (1 / 4 : ℝ) ^ (1 / p) = (4 : ℝ) ^ (-(1 / p)) := by
      rw [one_div, Real.inv_rpow (by norm_num), Real.rpow_neg (by norm_num)]
    have h2a : ((2 : ℝ) ^ (d ^ 2)) ^ (1 / p) = (2 : ℝ) ^ ((1 / p) * (d : ℝ) ^ 2) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      push_cast
      congr 1
      ring
    have h2b : (2 : ℝ) ^ (d.choose 2) = (2 : ℝ) ^ ((1 / 2 : ℝ) * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) := by
      rw [← Real.rpow_natCast, hchoose]
    rw [h4, h2a, h2b, mul_assoc, ← Real.rpow_add (by norm_num)]
    congr 2
    ring
  rw [← hlhs]
  exact lt_of_lt_of_le hmul hge

lemma mul_succ_le_four_pow {d : ℕ} (hd : 1 ≤ d) : d * (d + 1) ≤ 4 ^ d := by
  induction d with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => norm_num
    | succ m =>
      have hih := ih (by omega)
      have hlin : (m + 2) * (m + 3) ≤ 4 * ((m + 1) * (m + 2)) := by nlinarith
      calc
        (m + 2) * (m + 3) ≤ 4 * ((m + 1) * (m + 2)) := hlin
        _ ≤ 4 * 4 ^ (m + 1) := Nat.mul_le_mul_left 4 hih
        _ = 4 ^ (m + 2) := by ring

/-- **Theorem 2 (Divergence of `‖M_d‖_{S_p} / S_ℝ(M_d)` for all `p ∈ [1, 4/3)`).** -/
theorem theorem2_tendsto_wireSize {p : ℝ} (hp1 : 1 ≤ p) (hp2 : p < 4 / 3) :
    Filter.Tendsto (fun d : ℕ => schattenNorm (M_d d) p / (realWireSize (M_d d) : ℝ))
      Filter.atTop Filter.atTop := by
  rw [Filter.tendsto_atTop_atTop]
  intro B
  have hp0 : 0 < p := lt_of_lt_of_le (by norm_num) hp1
  set ε : ℝ := 1 / p - 3 / 4
  have hε : 0 < ε := by
    have h34 : (3 / 4 : ℝ) < 1 / p := by
      rw [lt_div_iff₀ hp0]
      linarith
    show 0 < 1 / p - 3 / 4
    linarith
  set C0 : ℝ := 8 * (4 : ℝ) ^ (1 / p)
  have hC0 : 0 < C0 := by positivity
  let D : ℕ := max 1 (max (Nat.ceil (4 / ε)) (Nat.ceil (max B 0 * C0)))
  refine ⟨D, fun d hd => ?_⟩
  have hd1 : 1 ≤ d := le_trans (le_max_left _ _) hd
  have hdε : (4 / ε) ≤ (d : ℝ) :=
    le_trans (Nat.le_ceil _) (by exact_mod_cast le_trans (le_trans (le_max_left _ _) (le_max_right _ _)) hd)
  have hdB : max B 0 * C0 ≤ (d : ℝ) :=
    le_trans (Nat.le_ceil _) (by exact_mod_cast le_trans (le_trans (le_max_right _ _) (le_max_right _ _)) hd)
  have hw_pos : (0 : ℝ) < (realWireSize (M_d d) : ℝ) := by
    have h2 := two_le_realWireSize_of_ne_zero (M_d_ne_zero d)
    exact_mod_cast (by omega : 0 < realWireSize (M_d d))
  obtain ⟨_, hw_le1, hw_lt2⟩ := theorem2_upper_bound d
  have hw_lt : (realWireSize (M_d d) : ℝ) <
      8 * ((d : ℝ) + 1) * (2 : ℝ) ^ ((5 / 4 : ℝ) * (d : ℝ) ^ 2) := by
    linarith
  have hsch := theorem2_lower_bound d hp1
  have hratio :
      (C0 * ((d : ℝ) + 1))⁻¹ * (2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) <
        schattenNorm (M_d d) p / (realWireSize (M_d d) : ℝ) := by
    rw [lt_div_iff₀ hw_pos]
    have hprod_eq :
        (C0 * ((d : ℝ) + 1))⁻¹ * (2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) *
            (8 * ((d : ℝ) + 1) * (2 : ℝ) ^ ((5 / 4 : ℝ) * (d : ℝ) ^ 2)) =
          (4 : ℝ) ^ (-(1 / p)) * (2 : ℝ) ^ ((1 / 2 + 1 / p) * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) := by
      have hC_cancel :
          (C0 * ((d : ℝ) + 1))⁻¹ * (8 * ((d : ℝ) + 1)) = (4 : ℝ) ^ (-(1 / p)) := by
        have hd1_pos : (0 : ℝ) < (d : ℝ) + 1 := by positivity
        rw [Real.rpow_neg (by norm_num)]
        simp only [C0]
        field_simp
      calc
        (C0 * ((d : ℝ) + 1))⁻¹ * (2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) *
            (8 * ((d : ℝ) + 1) * (2 : ℝ) ^ ((5 / 4 : ℝ) * (d : ℝ) ^ 2))
            = ((C0 * ((d : ℝ) + 1))⁻¹ * (8 * ((d : ℝ) + 1))) *
                ((2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) *
                  (2 : ℝ) ^ ((5 / 4 : ℝ) * (d : ℝ) ^ 2)) := by ring
        _ = (4 : ℝ) ^ (-(1 / p)) *
              (2 : ℝ) ^ ((ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) + (5 / 4 : ℝ) * (d : ℝ) ^ 2) := by
            rw [hC_cancel, ← Real.rpow_add (by norm_num)]
        _ = (4 : ℝ) ^ (-(1 / p)) * (2 : ℝ) ^ ((1 / 2 + 1 / p) * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) := by
            congr 2
            simp only [ε]
            ring
    calc
      (C0 * ((d : ℝ) + 1))⁻¹ * (2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) *
          (realWireSize (M_d d) : ℝ)
          < (C0 * ((d : ℝ) + 1))⁻¹ * (2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) *
              (8 * ((d : ℝ) + 1) * (2 : ℝ) ^ ((5 / 4 : ℝ) * (d : ℝ) ^ 2)) :=
            mul_lt_mul_of_pos_left hw_lt (by positivity)
      _ = (4 : ℝ) ^ (-(1 / p)) * (2 : ℝ) ^ ((1 / 2 + 1 / p) * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) :=
            hprod_eq
      _ < schattenNorm (M_d d) p := hsch
  have hexp : (2 * d : ℝ) ≤ ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ) := by
    have hεd : (4 : ℝ) ≤ ε * (d : ℝ) := by
      have := mul_le_mul_of_nonneg_left hdε hε.le
      rwa [mul_div_cancel₀ _ hε.ne'] at this
    nlinarith
  have h4pow : ((d : ℝ) * ((d : ℝ) + 1)) ≤ (2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) := by
    have hnat : ((d : ℝ) * ((d : ℝ) + 1)) ≤ (4 : ℝ) ^ d := by
      exact_mod_cast mul_succ_le_four_pow hd1
    have h2eq : (4 : ℝ) ^ d = (2 : ℝ) ^ ((2 * d : ℕ) : ℝ) := by
      rw [Real.rpow_natCast, pow_mul]
      norm_num
    have h2le : (2 : ℝ) ^ ((2 * d : ℕ) : ℝ) ≤ (2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) := by
      apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
      push_cast
      exact hexp
    linarith
  have hB_le : B ≤ (C0 * ((d : ℝ) + 1))⁻¹ * (2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) := by
    have h1 : B ≤ (d : ℝ) / C0 := by
      rw [le_div_iff₀ hC0]
      exact le_trans (mul_le_mul_of_nonneg_right (le_max_left B 0) hC0.le) hdB
    have h2 : (d : ℝ) / C0 = (C0 * ((d : ℝ) + 1))⁻¹ * ((d : ℝ) * ((d : ℝ) + 1)) := by
      have hd1_pos : (0 : ℝ) < (d : ℝ) + 1 := by positivity
      field_simp
    have h3 : (C0 * ((d : ℝ) + 1))⁻¹ * ((d : ℝ) * ((d : ℝ) + 1)) ≤
        (C0 * ((d : ℝ) + 1))⁻¹ * (2 : ℝ) ^ (ε * (d : ℝ) ^ 2 - (1 / 2) * (d : ℝ)) :=
      mul_le_mul_of_nonneg_left h4pow (by positivity)
    linarith
  exact le_trans hB_le hratio.le

/-- **Theorem 2 (Divergence of `‖M_d‖_{S_p} / S_{ℝ, 1/2}(M_d)` for all `p ∈ [1, 4/3)`).** -/
theorem theorem2_tendsto_halfVolume {p : ℝ} (hp1 : 1 ≤ p) (hp2 : p < 4 / 3) :
    Filter.Tendsto (fun d : ℕ => schattenNorm (M_d d) p / realHalfVolume (M_d d))
      Filter.atTop Filter.atTop := by
  refine Filter.tendsto_atTop_mono (fun d => ?_) (theorem2_tendsto_wireSize hp1 hp2)
  have hvol_pos : 0 < realHalfVolume (M_d d) :=
    lt_of_lt_of_le (by norm_num) (one_le_realHalfVolume_of_ne_zero (M_d_ne_zero d))
  have hle : realHalfVolume (M_d d) ≤ (realWireSize (M_d d) : ℝ) := by
    have h1 := realHalfVolume_le_half_realWireSize (M_d d)
    have h2 : (0 : ℝ) ≤ (realWireSize (M_d d) : ℝ) := Nat.cast_nonneg _
    linarith
  exact div_le_div_of_nonneg_left (schattenNorm_nonneg (M_d d) p) hvol_pos hle

/-- **Theorem 2 (Refutation for every `p ∈ [1, 4/3)` and every constant `c : ℝ`).** -/
theorem theorem2_refutes_all_p_and_const {p : ℝ} (hp1 : 1 ≤ p) (hp2 : p < 4 / 3) (c : ℝ) :
    ∃ (N : ℕ) (_ : 1 ≤ N) (M : Matrix (Fin N) (Fin N) ℝ),
      IsBooleanMatrix M ∧
        c * (realWireSize M : ℝ) < schattenNorm M p ∧
        c * realHalfVolume M < schattenNorm M p := by
  have ht := Filter.tendsto_atTop_atTop.mp (theorem2_tendsto_wireSize hp1 hp2) (max c 0 + 1)
  obtain ⟨D, hD⟩ := ht
  have hratio := hD D le_rfl
  have hw_pos : (0 : ℝ) < (realWireSize (M_d D) : ℝ) := by
    have h2 := two_le_realWireSize_of_ne_zero (M_d_ne_zero D)
    exact_mod_cast (by omega : 0 < realWireSize (M_d D))
  have hvol_pos : 0 < realHalfVolume (M_d D) :=
    lt_of_lt_of_le (by norm_num) (one_le_realHalfVolume_of_ne_zero (M_d_ne_zero D))
  have hvol_le : realHalfVolume (M_d D) ≤ (realWireSize (M_d D) : ℝ) := by
    linarith [realHalfVolume_le_half_realWireSize (M_d D)]
  have h1 : (max c 0 + 1) * (realWireSize (M_d D) : ℝ) ≤ schattenNorm (M_d D) p :=
    (le_div_iff₀ hw_pos).mp hratio
  have hwire : c * (realWireSize (M_d D) : ℝ) < schattenNorm (M_d D) p := by
    have hlt : c * (realWireSize (M_d D) : ℝ) < (max c 0 + 1) * (realWireSize (M_d D) : ℝ) :=
      mul_lt_mul_of_pos_right (by linarith [le_max_left c 0]) hw_pos
    exact lt_of_lt_of_le hlt h1
  have hhalf : c * realHalfVolume (M_d D) < schattenNorm (M_d D) p := by
    have hle1 : c * realHalfVolume (M_d D) ≤ max c 0 * (realWireSize (M_d D) : ℝ) := by
      calc
        c * realHalfVolume (M_d D) ≤ max c 0 * realHalfVolume (M_d D) :=
          mul_le_mul_of_nonneg_right (le_max_left c 0) hvol_pos.le
        _ ≤ max c 0 * (realWireSize (M_d D) : ℝ) :=
          mul_le_mul_of_nonneg_left hvol_le (le_max_right c 0)
    have hlt2 : max c 0 * (realWireSize (M_d D) : ℝ) < (max c 0 + 1) * (realWireSize (M_d D) : ℝ) :=
      mul_lt_mul_of_pos_right (by linarith) hw_pos
    exact lt_of_le_of_lt hle1 (lt_of_lt_of_le hlt2 h1)
  exact ⟨Npow D, Npow_pos D, M_d D, M_d_isBoolean D, hwire, hhalf⟩

end Theorem2Asymptotic

/-! ## Section 7: Axiom Verification -/

#print axioms lemma2_realHalfVolume_le
#print axioms lemma2_realWireSize_le
#print axioms eigVal_G_eq_sum_subspaces
#print axioms eigVal_G_of_det_ne_zero
#print axioms lemma3_schattenNorm_ge
#print axioms theorem1_concrete_d11
#print axioms refutation_rigidity_tensors_disjointness_vol_r1
#print axioms not_conjecture_rigidity_tensors_disjointness_vol_r1
#print axioms theorem2_tendsto_wireSize
#print axioms theorem2_tendsto_halfVolume
#print axioms theorem2_refutes_all_p_and_const

end OpenMath.RigidityTensorsDisjointnessVolR1
