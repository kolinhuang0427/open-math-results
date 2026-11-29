import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Order.Lattice.Nat
import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Algebra.Algebra.ZMod
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Combinatorics.SimpleGraph.Basic
import Mathlib.RingTheory.RootsOfUnity.Complex
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push

open scoped Matrix

/-!
# Settlement of Section 9 Open Problems of Jukna & Schnitger (2009/2011)

This file provides a complete, self-contained Lean 4 formalization of the settlement of
Open Problems 9.3, 9.4, and 9.5 (plus Proposition 4 on the single-row Fourier LP relaxation)
from Stasys Jukna and Georg Schnitger, *"Min-Rank Conjecture for Log-Depth Circuits"*
(`ECCC TR09-008`, 2009; `arXiv:1005.1009v1`, 2010; *JCSS* 77(6):1023–1038, 2011).

## Main Results

1. **Core Definitions & Cayley Graph Equivalence (`§1`):**
   Partial matrices `PartMat F m n`, completions, canonical completion `canonMat`,
   `minRank`, `mrRow`, `mrCol`, consistent operators, solutions (`IsSolution`, Observation 1.3),
   `opt`, forbidden sets `K_row` / `K_A`, `cayleyCliqueNum`, and Theorem 5.2 (`thm5_2_cayley`).

2. **Problem 9.5 — Affirmative (`§2`):**
   - `lemma1_1_field` & `lemma1_1_F2`: star-free odd-sum characterization of full row min-rank.
   - `remark1_1_fiber_equidist`: exact uniform fiber size `q^(n - r)` over every finite field `𝔽_q`.
   - `theorem1_fiber_F2`, `theorem1_problem_9_5`, `theorem1_unconditional_mrRow`:
     exact `2^(n - r)` fibers, `opt(A) = 2^(n - r)`, and unconditional `opt(A) ≤ 2^(n - mrRow(A))`.

3. **Problem 9.4 — Negative (`§3`):**
   - `lemma2_1_triangleFree_clique4`: `cl(G_{A(H)}) = 4` identically for every nonempty
     triangle-free graph `H`.
   - Self-contained Turán theorem (`turan_ordEdges`), `rk_{𝔽_2}(J_k - I_k)` clique bound,
     rank-`≤ r` matrix count `≤ 2^(2nr)`, and finite `G(n, p)` probabilistic method.
   - `lemma2_2_triangleFree_minRank` & `theorem2_problem_9_4`: for every `n ≥ 40^5`, there is a
     triangle-free `H_n` with `cl(G_{A(H_n)}) = 4` and `mr(A(H_n)) > n^(1/5) / 40`, hence for
     every `R ≥ 1` there exists `A` with `mr(A) ≥ R` and `cl(G_A) = 4`.

4. **Problem 9.3 — Gap Bounds (`§4`):**
   - `lemma3_1_graphMat_mr`: `mrCol(A(H)) = mrRow(A(H)) ≤ ω(H)` (`= 2` on nonempty triangle-free `H`).
   - `lemma3_2_upper_bound`: `mrCol(A) ≤ 1 → mr(A) ≤ 1`, hence gap `≤ n / 2` whenever `mr(A) ≥ 2`.
   - `lemma3_2_haemers_bridge`: `minrk_{𝔽_2}(Hᶜ) ≤ mr(A(H)) + 1`.
   - `theorem3_1_poly_gap`: gap `> n^(1/5) / 80` at minimal `mrCol = mrRow = 2` (`n ≥ 40^5`).
   - `theorem3_2_sqrt_log_gap`: self-contained `G(n, 1/2)` gap `> √n / (8 log₂ n)` (`n ≥ 64`).
   - `theorem3_3_conditional_near_linear`: conditional on the directed `G_{n, 1/√2}` Haemers
     minrank bound of Golovnev–Regev–Weinstein (`arXiv:1607.04842`, Thm. 2) passed as an explicit
     hypothesis (zero external axioms), near-linear `Ω(n / log² n)` gap via `Hᶜ ⊆ D` coupling.

5. **Proposition 4 — Single-Row Fourier LP Collapse (`§5`):**
   - `fourierLP_le_two_pow_div_opt`: `LP(A) ≤ 2^n / opt(A)` via Parseval and `1_{K_i}` expansion.
   - `prop4_fourier_lp_collapse`: `mr = r` and `LP = r + 1` for both `I_r` and `(I_r | *^T)` (`r ≥ 1`).
-/

namespace OpenMath.JuknaSchnitgerMinRank

/-! ## Section 1: Partial Matrices, Min-Rank, Solutions, and Cayley Graph -/

/-- An `m × n` partial matrix over `F` where `none` represents `*` and `some v` represents `v`. -/
abbrev PartMat (F : Type*) (m n : ℕ) := Fin m → Fin n → Option F

/-- A matrix `M` over `F` is a completion of `A` if it agrees with `A` on all non-star entries. -/
def IsCompletion {F : Type*} {m n : ℕ} (A : PartMat F m n) (M : Matrix (Fin m) (Fin n) F) : Prop :=
  ∀ i j v, A i j = some v → M i j = v

/-- Canonical completion of `A` replacing every `*` (`none`) with `0`. -/
def canonMat {F : Type*} [Zero F] {m n : ℕ} (A : PartMat F m n) : Matrix (Fin m) (Fin n) F :=
  fun i j => (A i j).getD 0

lemma canonMat_isCompletion {F : Type*} [Zero F] {m n : ℕ} (A : PartMat F m n) :
    IsCompletion A (canonMat A) := by
  intro i j v h
  simp [canonMat, h]

/-- Min-rank of a partial matrix `A` over a field `F`. -/
noncomputable def minRank {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) : ℕ :=
  sInf { k : ℕ | ∃ M, IsCompletion A M ∧ M.rank = k }

lemma minRank_le {F : Type*} [Field F] {m n : ℕ} {A : PartMat F m n}
    {M : Matrix (Fin m) (Fin n) F} (hM : IsCompletion A M) : minRank A ≤ M.rank :=
  Nat.sInf_le ⟨M, hM, rfl⟩

lemma le_minRank {F : Type*} [Field F] {m n : ℕ} {A : PartMat F m n} {k : ℕ}
    (hlb : ∀ M, IsCompletion A M → k ≤ M.rank) : k ≤ minRank A :=
  le_csInf ⟨(canonMat A).rank, canonMat A, canonMat_isCompletion A, rfl⟩
    (by rintro _ ⟨M, hM, rfl⟩; exact hlb M hM)

lemma exists_minRank_completion {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) :
    ∃ M, IsCompletion A M ∧ M.rank = minRank A :=
  Nat.sInf_mem (s := { k : ℕ | ∃ M, IsCompletion A M ∧ M.rank = k })
    ⟨(canonMat A).rank, canonMat A, canonMat_isCompletion A, rfl⟩

lemma minRank_le_rows {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) : minRank A ≤ m := by
  refine le_trans (minRank_le (canonMat_isCompletion A)) ?_
  simpa using (canonMat A).rank_le_card_height

lemma minRank_le_cols {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) : minRank A ≤ n := by
  refine le_trans (minRank_le (canonMat_isCompletion A)) ?_
  simpa using (canonMat A).rank_le_card_width

/-- Subadditivity of `Matrix.rank` over any field. -/
lemma matrix_rank_add_le {F : Type*} [Field F] {m n : Type*} [Fintype m] [Fintype n]
    (A B : Matrix m n F) : (A + B).rank ≤ A.rank + B.rank := by
  rw [Matrix.rank_eq_finrank_span_row, Matrix.rank_eq_finrank_span_row,
      Matrix.rank_eq_finrank_span_row]
  have hle : Submodule.span F (Set.range (A + B).row) ≤
      Submodule.span F (Set.range A.row) ⊔ Submodule.span F (Set.range B.row) := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    have hrow : (A + B).row i = A.row i + B.row i := rfl
    rw [hrow]
    exact Submodule.add_mem _
      (Submodule.mem_sup_left (Submodule.subset_span ⟨i, rfl⟩))
      (Submodule.mem_sup_right (Submodule.subset_span ⟨i, rfl⟩))
  have hgrass := Submodule.finrank_sup_add_finrank_inf_eq
    (Submodule.span F (Set.range A.row)) (Submodule.span F (Set.range B.row))
  have hmono := Submodule.finrank_mono hle
  omega

/-- Full row rank iff rows are linearly independent. -/
lemma matrix_rank_eq_rows_iff {F : Type*} [Field F] {r n : ℕ} (M : Matrix (Fin r) (Fin n) F) :
    M.rank = r ↔ LinearIndependent F M.row := by
  rw [Matrix.rank_eq_finrank_span_row]
  constructor
  · intro hr
    rw [Fintype.linearIndependent_iff]
    by_contra hnot
    push Not at hnot
    rcases hnot with ⟨c, hsum, i₀, hi₀⟩
    have hmem : M.row i₀ ∈ Submodule.span F (Set.range (fun i : (Finset.univ.erase i₀) => M.row i.val)) := by
      have hsplit := Finset.add_sum_erase Finset.univ (fun i => c i • M.row i) (Finset.mem_univ i₀)
      rw [hsum] at hsplit
      have heq : M.row i₀ = ∑ i : (Finset.univ.erase i₀), (-(c i₀)⁻¹ * c i.val) • M.row i.val := by
        have h1 : c i₀ • M.row i₀ = -(∑ i ∈ Finset.univ.erase i₀, c i • M.row i) := eq_neg_of_add_eq_zero_left hsplit
        have h2 := congrArg (fun v => (c i₀)⁻¹ • v) h1
        rw [smul_smul, inv_mul_cancel₀ hi₀, one_smul, smul_neg, Finset.smul_sum] at h2
        rw [h2, ← Finset.sum_neg_distrib, ← Finset.sum_attach (Finset.univ.erase i₀)]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [smul_smul, neg_mul, neg_smul]
      rw [heq]
      exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩)
    have hle : Submodule.span F (Set.range M.row) ≤
        Submodule.span F (Set.range (fun i : (Finset.univ.erase i₀) => M.row i.val)) := by
      rw [Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      by_cases hi : i = i₀
      · subst hi; exact hmem
      · exact Submodule.subset_span ⟨⟨i, Finset.mem_erase.mpr ⟨hi, Finset.mem_univ i⟩⟩, rfl⟩
    have hcard : Module.finrank F
        (Submodule.span F (Set.range (fun i : (Finset.univ.erase i₀) => M.row i.val))) ≤ r - 1 := by
      have h := finrank_range_le_card (R := F) (fun i : (Finset.univ.erase i₀) => M.row i.val)
      dsimp [Set.finrank] at h
      rw [Fintype.card_coe, Finset.card_erase_of_mem (Finset.mem_univ i₀), Finset.card_univ,
          Fintype.card_fin] at h
      exact h
    have hmono := Submodule.finrank_mono hle
    have hrpos : 0 < r := Fin.pos i₀
    omega
  · intro hind
    have h := finrank_span_eq_card hind
    simpa using h

/-- A row subset `R` of `A` is independent if every completion of `A` makes rows `R` linearly
independent over `F`. -/
def RowsIndep {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) (R : Finset (Fin m)) : Prop :=
  ∀ M, IsCompletion A M → LinearIndependent F (fun i : R => M i.val)

/-- A column subset `J` of `A` is independent if every completion of `A` makes columns `J`
linearly independent over `F`. -/
def ColsIndep {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) (J : Finset (Fin n)) : Prop :=
  ∀ M, IsCompletion A M → LinearIndependent F (fun j : J => Mᵀ j.val)

/-- Row min-rank `mr_row(A)`: maximum cardinality of an independent set of rows of `A`. -/
noncomputable def mrRow {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) : ℕ := by
  classical
  exact (Finset.univ.filter (RowsIndep A)).sup Finset.card

/-- Column min-rank `mr_col(A)`: maximum cardinality of an independent set of columns of `A`. -/
noncomputable def mrCol {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) : ℕ := by
  classical
  exact (Finset.univ.filter (ColsIndep A)).sup Finset.card

lemma exists_rowsIndep_card_mrRow {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) :
    ∃ R : Finset (Fin m), RowsIndep A R ∧ R.card = mrRow A := by
  classical
  have hempty : (∅ : Finset (Fin m)) ∈ Finset.univ.filter (RowsIndep A) := by
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, RowsIndep]
    intro M _
    rw [Fintype.linearIndependent_iff]
    intro g _ i
    exact (Finset.notMem_empty i.val i.property).elim
  obtain ⟨R, hRmem, hRmax⟩ := Finset.exists_mem_eq_sup _ ⟨∅, hempty⟩ Finset.card
  exact ⟨R, (Finset.mem_filter.mp hRmem).2, hRmax.symm⟩

lemma mrRow_ge_of_rowsIndep {F : Type*} [Field F] {m n : ℕ} {A : PartMat F m n}
    {R : Finset (Fin m)} (hR : RowsIndep A R) : R.card ≤ mrRow A := by
  classical
  exact Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ R, hR⟩)

lemma mrCol_ge_of_colsIndep {F : Type*} [Field F] {m n : ℕ} {A : PartMat F m n}
    {J : Finset (Fin n)} (hJ : ColsIndep A J) : J.card ≤ mrCol A := by
  classical
  exact Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ J, hJ⟩)

lemma mrCol_le_of_forall_not_colsIndep {F : Type*} [Field F] {m n : ℕ} {A : PartMat F m n} {k : ℕ}
    (h : ∀ J : Finset (Fin n), ColsIndep A J → J.card ≤ k) : mrCol A ≤ k := by
  classical
  exact Finset.sup_le fun J hJ => h J (Finset.mem_filter.mp hJ).2

lemma mrRow_eq_mrCol_transpose {F : Type*} [Field F] {m n : ℕ} (A : PartMat F m n) :
    mrRow A = mrCol (fun j i => A i j) := by
  classical
  unfold mrRow mrCol
  congr 1
  ext R
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, RowsIndep, ColsIndep]
  constructor
  · intro h M hM
    exact h Mᵀ (fun i j v hv => hM j i v hv)
  · intro h M hM
    exact h Mᵀ (fun j i v hv => hM i j v hv)

/-- An operator `G : F^n → F^m` is consistent with `A` if `G x i` depends only on the star
coordinates `{j | A i j = none}` of row `i`. -/
def IsConsistent {F : Type*} {m n : ℕ} (A : PartMat F m n) (G : (Fin n → F) → (Fin m → F)) : Prop :=
  ∀ i x y, (∀ j, A i j = none → x j = y j) → G x i = G y i

/-- A subset `L ⊆ F^n` is a solution for `A` if `M x = G x` on `L` for some completion `M` of `A`
and consistent operator `G`. -/
def IsSolution {F : Type*} [CommRing F] {m n : ℕ} (A : PartMat F m n)
    (L : Finset (Fin n → F)) : Prop :=
  ∃ M G, IsCompletion A M ∧ IsConsistent A G ∧ ∀ x ∈ L, M.mulVec x = G x

/-- **Observation 1.3 (Canonical completions):** `L` is a solution for `A` iff `(canonMat A) x = G' x`
on `L` for some consistent `G'`. -/
lemma isSolution_iff_canon {F : Type*} [CommRing F] {m n : ℕ} (A : PartMat F m n)
    (L : Finset (Fin n → F)) :
    IsSolution A L ↔ ∃ G, IsConsistent A G ∧ ∀ x ∈ L, (canonMat A).mulVec x = G x := by
  constructor
  · rintro ⟨M, G, hM, hG, hL⟩
    let G' : (Fin n → F) → (Fin m → F) := fun x i =>
      G x i - ∑ j : Fin n, (M i j - canonMat A i j) * x j
    refine ⟨G', ?_, ?_⟩
    · intro i x y hxy
      dsimp only [G']
      rw [hG i x y hxy]
      congr 1
      refine Finset.sum_congr rfl fun j _ => ?_
      cases hA : A i j with
      | none => rw [hxy j hA]
      | some v =>
        rw [hM i j v hA, canonMat_isCompletion A i j v hA, sub_self, zero_mul, zero_mul]
    · intro x hx
      funext i
      have hi := congrFun (hL x hx) i
      simp only [Matrix.mulVec, dotProduct] at hi ⊢
      dsimp only [G']
      rw [← hi]
      have hsub : (∑ j : Fin n, M i j * x j) - (∑ j : Fin n, (M i j - canonMat A i j) * x j) =
          ∑ j : Fin n, canonMat A i j * x j := by
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun j _ => ?_
        ring
      exact hsub.symm
  · rintro ⟨G, hG, hL⟩
    exact ⟨canonMat A, G, canonMat_isCompletion A, hG, hL⟩

/-- Maximum solution size `opt(A)` over `𝔽_2`. -/
noncomputable def opt {m n : ℕ} (A : PartMat (ZMod 2) m n) : ℕ := by
  classical
  exact (Finset.univ.filter (IsSolution A)).sup Finset.card

lemma opt_ge_of_isSolution {m n : ℕ} {A : PartMat (ZMod 2) m n} {L : Finset (Fin n → ZMod 2)}
    (hL : IsSolution A L) : L.card ≤ opt A := by
  classical
  exact Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ L, hL⟩)

lemma opt_le_of_forall_isSolution {m n : ℕ} {A : PartMat (ZMod 2) m n} {k : ℕ}
    (h : ∀ L : Finset (Fin n → ZMod 2), IsSolution A L → L.card ≤ k) : opt A ≤ k := by
  classical
  exact Finset.sup_le fun L hL => h L (Finset.mem_filter.mp hL).2

/-- Row-`i` forbidden set `K_i` of the Cayley graph `G_A` (`PROOF.md` §1). -/
def inKRow {m n : ℕ} (A : PartMat (ZMod 2) m n) (i : Fin m) (x : Fin n → ZMod 2) : Prop :=
  (∀ j, A i j = none → x j = 0) ∧ (∑ j : Fin n, canonMat A i j * x j) = 1

/-- Generating set `K_A = ⋃_i K_i` of the Cayley graph `G_A`. -/
def inKA {m n : ℕ} (A : PartMat (ZMod 2) m n) (x : Fin n → ZMod 2) : Prop :=
  ∃ i : Fin m, inKRow A i x

/-- Clique predicate in the Cayley graph `G_A` on `(𝔽_2^n, +)`. -/
def IsCayleyClique {m n : ℕ} (A : PartMat (ZMod 2) m n) (C : Finset (Fin n → ZMod 2)) : Prop :=
  ∀ x ∈ C, ∀ y ∈ C, x ≠ y → inKA A (x + y)

/-- Clique number `cl(G_A) = ω(G_A)` of the Cayley graph `G_A`. -/
noncomputable def cayleyCliqueNum {m n : ℕ} (A : PartMat (ZMod 2) m n) : ℕ := by
  classical
  exact (Finset.univ.filter (IsCayleyClique A)).sup Finset.card

/-- Helper: in `ZMod 2`, `x + y = 0 ↔ x = y`. -/
lemma zmod2_add_eq_zero_iff (a b : ZMod 2) : a + b = 0 ↔ a = b := by
  revert a b; decide

lemma zmod2_eq_zero_or_one (a : ZMod 2) : a = 0 ∨ a = 1 := by
  revert a; decide

lemma zmod2_add_self (a : ZMod 2) : a + a = 0 := by
  revert a; decide

lemma zmod2_sub_eq_add (a b : ZMod 2) : a - b = a + b := by
  revert a b; decide

/-- **Theorem 5.2 (Cayley Graph Equivalence):** `L` is a solution for `A` iff `(L + L) ∩ K_A = ∅`. -/
theorem thm5_2_cayley {m n : ℕ} (A : PartMat (ZMod 2) m n) (L : Finset (Fin n → ZMod 2)) :
    IsSolution A L ↔ ∀ x ∈ L, ∀ y ∈ L, ¬ inKA A (x + y) := by
  classical
  rw [isSolution_iff_canon]
  constructor
  · rintro ⟨G, hG, hL⟩ x hx y hy ⟨i, hS, hdot⟩
    have hxyS : ∀ j, A i j = none → x j = y j := fun j hj =>
      (zmod2_add_eq_zero_iff (x j) (y j)).mp (hS j hj)
    have hGx := congrFun (hL x hx) i
    have hGy := congrFun (hL y hy) i
    have hGeq : G x i = G y i := hG i x y hxyS
    simp only [Matrix.mulVec, dotProduct] at hGx hGy
    have hsum : (∑ j : Fin n, canonMat A i j * (x + y) j) = 0 := by
      calc (∑ j : Fin n, canonMat A i j * (x + y) j)
          = (∑ j : Fin n, canonMat A i j * x j) + (∑ j : Fin n, canonMat A i j * y j) := by
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun j _ => ?_
            simp [mul_add]
        _ = G x i + G y i := by rw [hGx, hGy]
        _ = G x i + G x i := by rw [hGeq]
        _ = 0 := zmod2_add_self _
    rw [hsum] at hdot
    exact zero_ne_one hdot
  · intro hind
    let G : (Fin n → ZMod 2) → (Fin m → ZMod 2) := fun z i =>
      if h : ∃ x ∈ L, ∀ j, A i j = none → x j = z j then
        (canonMat A).mulVec (Classical.choose h) i
      else 0
    refine ⟨G, ?_, ?_⟩
    · intro i z₁ z₂ hz
      have hiff : (∃ x ∈ L, ∀ j, A i j = none → x j = z₁ j) ↔
          (∃ x ∈ L, ∀ j, A i j = none → x j = z₂ j) := by
        constructor <;> rintro ⟨x, hx, hxz⟩ <;> refine ⟨x, hx, fun j hj => ?_⟩
        · rw [hxz j hj, hz j hj]
        · rw [hxz j hj, ← hz j hj]
      by_cases h1 : ∃ x ∈ L, ∀ j, A i j = none → x j = z₁ j
      · have h2 : ∃ x ∈ L, ∀ j, A i j = none → x j = z₂ j := hiff.mp h1
        simp only [G, h1, h2, ↓reduceDIte]
        let x₁ := Classical.choose h1
        let x₂ := Classical.choose h2
        have hx₁ : x₁ ∈ L ∧ ∀ j, A i j = none → x₁ j = z₁ j := Classical.choose_spec h1
        have hx₂ : x₂ ∈ L ∧ ∀ j, A i j = none → x₂ j = z₂ j := Classical.choose_spec h2
        have hnot := hind x₁ hx₁.1 x₂ hx₂.1
        have hS : ∀ j, A i j = none → (x₁ + x₂) j = 0 := fun j hj => by
          change x₁ j + x₂ j = 0
          rw [zmod2_add_eq_zero_iff, hx₁.2 j hj, hx₂.2 j hj, hz j hj]
        have hdot0 : (∑ j : Fin n, canonMat A i j * (x₁ + x₂) j) = 0 := by
          rcases zmod2_eq_zero_or_one (∑ j : Fin n, canonMat A i j * (x₁ + x₂) j) with h0 | h1'
          · exact h0
          · exact (hnot ⟨i, hS, h1'⟩).elim
        simp only [Matrix.mulVec, dotProduct]
        rw [← zmod2_add_eq_zero_iff]
        rw [← Finset.sum_add_distrib]
        simpa [mul_add] using hdot0
      · have h2 : ¬ ∃ x ∈ L, ∀ j, A i j = none → x j = z₂ j := fun hh => h1 (hiff.mpr hh)
        simp only [G, h1, h2, ↓reduceDIte]
    · intro x hx
      funext i
      have hex : ∃ y ∈ L, ∀ j, A i j = none → y j = x j := ⟨x, hx, fun _ _ => rfl⟩
      simp only [G, hex, ↓reduceDIte]
      let y := Classical.choose hex
      have hy : y ∈ L ∧ ∀ j, A i j = none → y j = x j := Classical.choose_spec hex
      have hnot := hind x hx y hy.1
      have hS : ∀ j, A i j = none → (x + y) j = 0 := fun j hj => by
        change x j + y j = 0
        rw [zmod2_add_eq_zero_iff, hy.2 j hj]
      have hdot0 : (∑ j : Fin n, canonMat A i j * (x + y) j) = 0 := by
        rcases zmod2_eq_zero_or_one (∑ j : Fin n, canonMat A i j * (x + y) j) with h0 | h1'
        · exact h0
        · exact (hnot ⟨i, hS, h1'⟩).elim
      simp only [Matrix.mulVec, dotProduct]
      rw [← zmod2_add_eq_zero_iff, ← Finset.sum_add_distrib]
      simpa [mul_add] using hdot0

/-! ## Section 2: Lemma 1.1, Theorem 1, & Remark 1.1 (Problem 9.5) -/

/-- **Lemma 1.1 (Field Version):** An `r × n` partial matrix `A` over a field `F` satisfies
`minRank A = r` iff for every nonzero `c : Fin r → F`, there exists a column `j` with no `*`
in `supp(c)` such that `∑ i, c i * canonMat A i j ≠ 0`. -/
theorem lemma1_1_field {F : Type*} [Field F] [DecidableEq F] {r n : ℕ} (A : PartMat F r n) :
    minRank A = r ↔
      ∀ c : Fin r → F, c ≠ 0 →
        ∃ j : Fin n, (∀ i, c i ≠ 0 → A i j ≠ none) ∧ (∑ i : Fin r, c i * canonMat A i j) ≠ 0 := by
  constructor
  · intro hmr c hc
    by_contra hall
    push Not at hall
    -- Build a completion `M` of `A` with `∑ i, c i • M i = 0` column by column
    let M : Matrix (Fin r) (Fin n) F := fun i j =>
      if hstar : ∃ i₀ : Fin r, c i₀ ≠ 0 ∧ A i₀ j = none then
        let i_star := Classical.choose hstar
        if i = i_star then
          -(c i_star)⁻¹ * ∑ i' ∈ Finset.univ.erase i_star, c i' * canonMat A i' j
        else canonMat A i j
      else canonMat A i j
    have hM_comp : IsCompletion A M := by
      intro i j v hA
      simp only [M]
      split_ifs with hstar heq
      · subst heq
        have hnone := (Classical.choose_spec hstar).2
        rw [hA] at hnone
        cases hnone
      · exact canonMat_isCompletion A i j v hA
      · exact canonMat_isCompletion A i j v hA
    have hdep : ∑ i : Fin r, c i • M.row i = 0 := by
      funext j
      simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul, Matrix.row_apply]
      by_cases hstar : ∃ i₀ : Fin r, c i₀ ≠ 0 ∧ A i₀ j = none
      · let i_star := Classical.choose hstar
        have hci : c i_star ≠ 0 := (Classical.choose_spec hstar).1
        rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ i_star)]
        have hhead : c i_star * M i_star j =
            -(∑ i' ∈ Finset.univ.erase i_star, c i' * canonMat A i' j) := by
          have hMi : M i_star j =
              -(c i_star)⁻¹ * ∑ i' ∈ Finset.univ.erase i_star, c i' * canonMat A i' j := by
            simp [M, hstar, i_star]
          rw [hMi, ← mul_assoc, mul_neg, mul_inv_cancel₀ hci, neg_one_mul]
        have htail : (∑ i ∈ Finset.univ.erase i_star, c i * M i j) =
            ∑ i ∈ Finset.univ.erase i_star, c i * canonMat A i j := by
          refine Finset.sum_congr rfl fun i hi => ?_
          have hne : i ≠ Classical.choose hstar := (Finset.mem_erase.mp hi).1
          have hMi : M i j = canonMat A i j := by
            simp [M, hstar, hne]
          rw [hMi]
        rw [hhead, htail, neg_add_cancel]
      · have hno : ∀ i, c i ≠ 0 → A i j ≠ none := fun i hci hnone => hstar ⟨i, hci, hnone⟩
        have hzero := hall j hno
        have hcol : ∀ i, c i * M i j = c i * canonMat A i j := fun i => by
          simp [M, hstar]
        simp_rw [hcol]
        exact hzero
    have hnotInd : ¬ LinearIndependent F M.row := by
      intro hind
      have hc0 := (Fintype.linearIndependent_iff.mp hind) c hdep
      exact hc (funext hc0)
    have hrk_lt : M.rank < r := by
      have hle : M.rank ≤ r := by simpa using M.rank_le_card_height
      have hne : M.rank ≠ r := fun heq => hnotInd ((matrix_rank_eq_rows_iff M).mp heq)
      omega
    have hmin_le : minRank A ≤ M.rank := minRank_le hM_comp
    omega
  · intro hodd
    apply le_antisymm (minRank_le_rows A)
    apply le_minRank
    intro M hM
    suffices LinearIndependent F M.row by
      rw [(matrix_rank_eq_rows_iff M).mpr this]
    rw [Fintype.linearIndependent_iff]
    intro c hsum
    by_contra hnot
    have hc : c ≠ 0 := fun h0 => hnot (fun i => by rw [h0]; rfl)
    obtain ⟨j, hnostar, hne0⟩ := hodd c hc
    have hj := congrFun hsum j
    simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul, Matrix.row_apply] at hj
    have heq : (∑ i : Fin r, c i * M i j) = ∑ i : Fin r, c i * canonMat A i j := by
      refine Finset.sum_congr rfl fun i _ => ?_
      by_cases hci : c i = 0
      · simp [hci]
      · cases hA : A i j with
        | none => exact (hnostar i hci hA).elim
        | some v => rw [hM i j v hA, canonMat_isCompletion A i j v hA]
    rw [heq] at hj
    exact hne0 hj

/-- **Lemma 1.1 (`𝔽_2` Subset Formulation):** `minRank A = r` iff every nonempty `I ⊆ [r]`
has a star-free column `j` with `∑_{i ∈ I} a_{i, j} = 1` in `ZMod 2`. -/
theorem lemma1_1_F2 {r n : ℕ} (A : PartMat (ZMod 2) r n) :
    minRank A = r ↔
      ∀ I : Finset (Fin r), I.Nonempty →
        ∃ j : Fin n, (∀ i ∈ I, A i j ≠ none) ∧ (∑ i ∈ I, canonMat A i j) = 1 := by
  rw [lemma1_1_field]
  constructor
  · intro h I hI
    let c : Fin r → ZMod 2 := fun i => if i ∈ I then 1 else 0
    have hc : c ≠ 0 := by
      obtain ⟨i₀, hi₀⟩ := hI
      intro h0
      have := congrFun h0 i₀
      simp [c, hi₀] at this
    obtain ⟨j, hns, hne⟩ := h c hc
    refine ⟨j, fun i hi => hns i (by simp [c, hi]), ?_⟩
    have hsum : (∑ i : Fin r, c i * canonMat A i j) = ∑ i ∈ I, canonMat A i j := by
      simp [c]
    rw [hsum] at hne
    rcases zmod2_eq_zero_or_one (∑ i ∈ I, canonMat A i j) with h0 | h1
    · exact (hne h0).elim
    · exact h1
  · intro h c hc
    let I : Finset (Fin r) := Finset.univ.filter (fun i => c i ≠ 0)
    have hI : I.Nonempty := by
      by_contra hempty
      rw [Finset.not_nonempty_iff_eq_empty] at hempty
      apply hc
      funext i
      by_contra hci
      have : i ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ i, hci⟩
      rw [hempty] at this
      exact Finset.notMem_empty i this
    obtain ⟨j, hns, h1⟩ := h I hI
    refine ⟨j, fun i hci => hns i (Finset.mem_filter.mpr ⟨Finset.mem_univ i, hci⟩), ?_⟩
    have hsum : (∑ i : Fin r, c i * canonMat A i j) = ∑ i ∈ I, canonMat A i j := by
      have hite : (∑ i : Fin r, c i * canonMat A i j) =
          ∑ i : Fin r, if c i ≠ 0 then canonMat A i j else 0 := by
        refine Finset.sum_congr rfl fun i _ => ?_
        by_cases hci : c i = 0
        · simp [hci]
        · have hci1 : c i = 1 := (zmod2_eq_zero_or_one (c i)).resolve_left hci
          simp [hci1]
      rw [hite, ← Finset.sum_filter]
    rw [hsum, h1]
    exact one_ne_zero

/-- Construct a nontrivial additive character `χ : F → ℂ` on any finite field `F`
(using a `ZMod p`-linear functional with `φ 1 = 1` and a primitive `p`-th root of unity). -/
lemma exists_nontrivial_addChar {F : Type*} [Field F] [Fintype F] :
    ∃ χ : F → ℂ, (∀ a b, χ (a + b) = χ a * χ b) ∧ χ 0 = 1 ∧ χ 1 ≠ 1 := by
  classical
  let p := ringChar F
  have hp : Nat.Prime p := CharP.prime_ringChar F
  have : Fact p.Prime := ⟨hp⟩
  let : Algebra (ZMod p) F := ZMod.algebra F p
  let b := Module.Basis.ofVectorSpace (ZMod p) F
  have h1ne : (1 : F) ≠ 0 := one_ne_zero
  -- Since `1 ≠ 0`, some basis coordinate `k₀` of `1` is nonzero
  have hex : ∃ k₀, b.repr 1 k₀ ≠ 0 := by
    by_contra hall
    push Not at hall
    have hrep : b.repr 1 = 0 := by ext k; exact hall k
    exact h1ne ((map_eq_zero_iff b.repr b.repr.injective).mp hrep)
  obtain ⟨k₀, hk₀⟩ := hex
  let φ : F →ₗ[ZMod p] ZMod p := (b.repr 1 k₀)⁻¹ • b.coord k₀
  have hφ1 : φ 1 = 1 := by
    simp [φ, inv_mul_cancel₀ hk₀]
  have hprim : IsPrimitiveRoot (Complex.exp (2 * Real.pi * Complex.I / p)) p :=
    Complex.isPrimitiveRoot_exp p hp.ne_zero
  let ζ : ℂ := Complex.exp (2 * Real.pi * Complex.I / p)
  have hζp : ζ ^ p = 1 := hprim.pow_eq_one
  have hζne : ζ ≠ 1 := hprim.ne_one hp.one_lt
  refine ⟨fun a => ζ ^ (φ a).val, ?_, ?_, ?_⟩
  · intro a b'
    dsimp only
    rw [map_add, ← pow_add]
    have hmod : (φ a + φ b').val = ((φ a).val + (φ b').val) % p := ZMod.val_add (φ a) (φ b')
    rw [hmod]
    have hdiv := Nat.div_add_mod ((φ a).val + (φ b').val) p
    set q := ((φ a).val + (φ b').val) / p
    set rem := ((φ a).val + (φ b').val) % p
    have hpow : ζ ^ (p * q + rem) = ζ ^ rem := by
      rw [pow_add, pow_mul, hζp, one_pow, one_mul]
    rw [← hdiv, hpow]
  · simp
  · dsimp only
    rw [hφ1]
    have hval1 : (1 : ZMod p).val = 1 := ZMod.val_one p
    rw [hval1, pow_one]
    exact hζne

/-- **Remark 1.1 (Exact Equidistribution over Every Finite Field `𝔽_q`):**
If `A : PartMat F r n` has `minRank A = r` over a finite field `F` of size `q`, then for every
consistent `G` and every `b : Fin r → F`, the fiber `{x | M' x - G x = b}` has size `q^(n - r)`. -/
theorem remark1_1_fiber_equidist {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    {r n : ℕ} (A : PartMat F r n) (hmr : minRank A = r)
    (G : (Fin n → F) → (Fin r → F)) (hG : IsConsistent A G) (b : Fin r → F) :
    (Finset.univ.filter (fun x : Fin n → F => (canonMat A).mulVec x - G x = b)).card =
      (Fintype.card F) ^ (n - r) := by
  obtain ⟨χ, hχ_add, hχ_zero, hχ_one⟩ := exists_nontrivial_addChar (F := F)
  have hr_le_n : r ≤ n := hmr ▸ minRank_le_cols A
  let q := Fintype.card F
  have hq_pos : 0 < q := Fintype.card_pos
  -- Orthogonality: `∑ c, χ (∑ i, c i * y i) = if y = 0 then q^r else 0`
  have horth : ∀ y : Fin r → F,
      (∑ c : Fin r → F, χ (∑ i : Fin r, c i * y i)) = if y = 0 then (q ^ r : ℂ) else 0 := by
    intro y
    by_cases hy : y = 0
    · subst hy
      simp only [Pi.zero_apply, mul_zero, Finset.sum_const_zero, hχ_zero, Finset.sum_const,
        Finset.card_univ, Fintype.card_fun, Fintype.card_fin, nsmul_eq_mul, mul_one, ↓reduceIte]
      push_cast; rfl
    · simp only [hy, ↓reduceIte]
      have hex : ∃ i₀, y i₀ ≠ 0 := by
        by_contra hall; push Not at hall; exact hy (funext hall)
      obtain ⟨i₀, hi₀⟩ := hex
      let c₀ : Fin r → F := Pi.single i₀ (y i₀)⁻¹
      set S := ∑ c : Fin r → F, χ (∑ i : Fin r, c i * y i)
      have hshift : S = χ 1 * S := by
        calc S = ∑ c : Fin r → F, χ (∑ i : Fin r, (c + c₀) i * y i) := by
              exact (Equiv.sum_comp (Equiv.addRight c₀) _).symm
          _ = ∑ c : Fin r → F, χ 1 * χ (∑ i : Fin r, c i * y i) := by
              refine Finset.sum_congr rfl fun c _ => ?_
              have harg : (∑ i : Fin r, (c + c₀) i * y i) = 1 + ∑ i : Fin r, c i * y i := by
                have hsplit : (∑ i : Fin r, (c + c₀) i * y i) =
                    (∑ i : Fin r, c i * y i) + ∑ i : Fin r, c₀ i * y i := by
                  rw [← Finset.sum_add_distrib]
                  refine Finset.sum_congr rfl fun i _ => by simp [add_mul]
                have hc₀ : (∑ i : Fin r, c₀ i * y i) = 1 := by
                  rw [Finset.sum_eq_single i₀]
                  · simp [c₀, inv_mul_cancel₀ hi₀]
                  · intro i _ hi; simp [c₀, Pi.single_eq_of_ne hi]
                  · intro h; exact (h (Finset.mem_univ i₀)).elim
                rw [hsplit, hc₀, add_comm]
              rw [harg, hχ_add]
          _ = χ 1 * S := by rw [← Finset.mul_sum]
      have hmul : (χ 1 - 1) * S = 0 := by linear_combination -hshift
      exact (mul_eq_zero.mp hmul).resolve_left (sub_ne_zero.mpr hχ_one)
  -- Express `q^r * |fiber|` as double sum and swap order
  let fib := Finset.univ.filter (fun x : Fin n → F => (canonMat A).mulVec x - G x = b)
  have hdouble : (q ^ r : ℂ) * (fib.card : ℂ) =
      ∑ c : Fin r → F, ∑ x : Fin n → F,
        χ (∑ i : Fin r, c i * ((canonMat A).mulVec x i - G x i - b i)) := by
    rw [Finset.sum_comm]
    have hinner : ∀ x : Fin n → F,
        (∑ c : Fin r → F, χ (∑ i : Fin r, c i * ((canonMat A).mulVec x i - G x i - b i))) =
        if (canonMat A).mulVec x - G x = b then (q ^ r : ℂ) else 0 := by
      intro x
      have h := horth (fun i => (canonMat A).mulVec x i - G x i - b i)
      have heq : (fun i => (canonMat A).mulVec x i - G x i - b i) = 0 ↔
          (canonMat A).mulVec x - G x = b := by
        constructor
        · intro h0; funext i; have := congrFun h0 i; exact sub_eq_zero.mp this
        · intro hb; funext i; have := congrFun hb i; exact sub_eq_zero.mpr this
      simpa [heq] using h
    simp_rw [hinner]
    rw [← Finset.sum_filter]
    simp [fib, Finset.sum_const, nsmul_eq_mul, mul_comm]
  -- Every nonzero `c` sum vanishes via Lemma 1.1
  have hvanish : ∀ c : Fin r → F, c ≠ 0 →
      (∑ x : Fin n → F, χ (∑ i : Fin r, c i * ((canonMat A).mulVec x i - G x i - b i))) = 0 := by
    intro c hc
    obtain ⟨j, hnostar, hγne⟩ := (lemma1_1_field A).mp hmr c hc
    set γ := ∑ i : Fin r, c i * canonMat A i j
    let e_shift : Fin n → F := Pi.single j γ⁻¹
    set S := ∑ x : Fin n → F, χ (∑ i : Fin r, c i * ((canonMat A).mulVec x i - G x i - b i))
    have hshift : S = χ 1 * S := by
      calc S = ∑ x : Fin n → F,
              χ (∑ i : Fin r, c i * ((canonMat A).mulVec (x + e_shift) i - G (x + e_shift) i - b i)) :=
            (Equiv.sum_comp (Equiv.addRight e_shift) _).symm
        _ = ∑ x : Fin n → F,
              χ 1 * χ (∑ i : Fin r, c i * ((canonMat A).mulVec x i - G x i - b i)) := by
            refine Finset.sum_congr rfl fun x _ => ?_
            have harg :
                (∑ i : Fin r, c i * ((canonMat A).mulVec (x + e_shift) i - G (x + e_shift) i - b i)) =
                1 + ∑ i : Fin r, c i * ((canonMat A).mulVec x i - G x i - b i) := by
              have hGeq : ∀ i : Fin r, c i ≠ 0 → G (x + e_shift) i = G x i := by
                intro i hci
                apply hG i (x + e_shift) x
                intro j' hj'
                have hne : j' ≠ j := fun heq => hnostar i hci (heq ▸ hj')
                change x j' + e_shift j' = x j'
                simp [e_shift, Pi.single_eq_of_ne hne]
              have hMeq : ∀ i : Fin r,
                  (canonMat A).mulVec (x + e_shift) i =
                  (canonMat A).mulVec x i + canonMat A i j * γ⁻¹ := by
                intro i
                simp only [Matrix.mulVec, dotProduct, Pi.add_apply, mul_add, Finset.sum_add_distrib]
                congr 1
                rw [Finset.sum_eq_single j]
                · simp [e_shift]
                · intro j' _ hj'; simp [e_shift, Pi.single_eq_of_ne hj']
                · intro h; exact (h (Finset.mem_univ j)).elim
              have hterm : ∀ i : Fin r,
                  c i * ((canonMat A).mulVec (x + e_shift) i - G (x + e_shift) i - b i) =
                  c i * canonMat A i j * γ⁻¹ +
                  c i * ((canonMat A).mulVec x i - G x i - b i) := by
                intro i
                by_cases hci : c i = 0
                · simp [hci]
                · rw [hGeq i hci, hMeq i]; ring
              simp_rw [hterm]
              rw [Finset.sum_add_distrib, ← Finset.sum_mul, mul_inv_cancel₀ hγne]
            rw [harg, hχ_add]
        _ = χ 1 * S := by rw [← Finset.mul_sum]
    have hmul : (χ 1 - 1) * S = 0 := by linear_combination -hshift
    exact (mul_eq_zero.mp hmul).resolve_left (sub_ne_zero.mpr hχ_one)
  -- Evaluate the RHS at `c = 0`
  rw [Finset.sum_eq_single (0 : Fin r → F)] at hdouble
  · have hc0 : (∑ x : Fin n → F,
        χ (∑ i : Fin r, (0 : Fin r → F) i * ((canonMat A).mulVec x i - G x i - b i))) = (q ^ n : ℂ) := by
      simp only [Pi.zero_apply, zero_mul, Finset.sum_const_zero, hχ_zero, Finset.sum_const,
        Finset.card_univ, Fintype.card_fun, Fintype.card_fin, nsmul_eq_mul, mul_one]
      push_cast; rfl
    rw [hc0] at hdouble
    have hnat : q ^ r * fib.card = q ^ n := by
      exact_mod_cast hdouble
    have hpow : q ^ n = q ^ r * q ^ (n - r) := by
      rw [← pow_add, Nat.add_sub_cancel' hr_le_n]
    rw [hpow] at hnat
    exact Nat.eq_of_mul_eq_mul_left (pow_pos hq_pos r) hnat
  · intro c _ hc; exact hvanish c hc
  · intro h; exact (h (Finset.mem_univ 0)).elim

/-- **Theorem 1 (Exact `2^(n - r)` Equidistribution over `𝔽_2`):** -/
theorem theorem1_fiber_F2 {r n : ℕ} (A : PartMat (ZMod 2) r n) (hmr : minRank A = r)
    (G : (Fin n → ZMod 2) → (Fin r → ZMod 2)) (hG : IsConsistent A G) (b : Fin r → ZMod 2) :
    (Finset.univ.filter (fun x : Fin n → ZMod 2 => (canonMat A).mulVec x + G x = b)).card =
      2 ^ (n - r) := by
  have h := remark1_1_fiber_equidist A hmr G hG b
  have hneg : ∀ x : Fin n → ZMod 2, (canonMat A).mulVec x - G x = (canonMat A).mulVec x + G x := by
    intro x; funext i
    exact zmod2_sub_eq_add _ _
  simpa [hneg, ZMod.card] using h

/-- **Theorem 1 (Affirmative Settlement of Problem 9.5):** Every `r × n` `(0, 1, *)`-matrix `A`
with `minRank A = r` satisfies `opt(A) = 2^(n - r)`. -/
theorem theorem1_problem_9_5 {r n : ℕ} (A : PartMat (ZMod 2) r n) (hmr : minRank A = r) :
    opt A = 2 ^ (n - r) := by
  apply le_antisymm
  · apply opt_le_of_forall_isSolution
    intro L hL
    rw [isSolution_iff_canon] at hL
    rcases hL with ⟨G, hG, hEq⟩
    let Lfull := Finset.univ.filter (fun x : Fin n → ZMod 2 => (canonMat A).mulVec x + G x = 0)
    have hsub : L ⊆ Lfull := by
      intro x hx
      refine Finset.mem_filter.mpr ⟨Finset.mem_univ x, ?_⟩
      funext i
      have hi := congrFun (hEq x hx) i
      change (canonMat A).mulVec x i + G x i = 0
      rw [hi, zmod2_add_self]
    have hcard := theorem1_fiber_F2 A hmr G hG 0
    exact le_trans (Finset.card_le_card hsub) (le_of_eq hcard)
  · let Lker := Finset.univ.filter (fun x : Fin n → ZMod 2 => (canonMat A).mulVec x + 0 = 0)
    have hcons0 : IsConsistent A (fun _ => (0 : Fin r → ZMod 2)) := fun _ _ _ _ => rfl
    have hcard : Lker.card = 2 ^ (n - r) := theorem1_fiber_F2 A hmr (fun _ => 0) hcons0 0
    have hsol : IsSolution A Lker := by
      rw [isSolution_iff_canon]
      refine ⟨fun _ => 0, hcons0, fun x hx => ?_⟩
      have := (Finset.mem_filter.mp hx).2
      simpa using this
    rw [← hcard]
    exact opt_ge_of_isSolution hsol

/-- **Theorem 1 (Unconditional Row Min-Rank Bound):** For every `m × n` `(0, 1, *)`-matrix `A`
(with no star-monotone restriction), `opt(A) ≤ 2^(n - mrRow A)`. -/
theorem theorem1_unconditional_mrRow {m n : ℕ} (A : PartMat (ZMod 2) m n) :
    opt A ≤ 2 ^ (n - mrRow A) := by
  obtain ⟨R, hRind, hRcard⟩ := exists_rowsIndep_card_mrRow A
  let r := R.card
  let eR : Fin r ≃ R := (Fintype.equivFinOfCardEq (by rw [Fintype.card_coe])).symm
  let A' : PartMat (ZMod 2) r n := fun i j => A (eR i).val j
  have hmr' : minRank A' = r := by
    apply le_antisymm (minRank_le_rows A')
    apply le_minRank
    intro M' hM'
    -- Extend `M'` to a full completion `M` of `A`
    let M : Matrix (Fin m) (Fin n) (ZMod 2) := fun i j =>
      if hi : i ∈ R then M' (eR.symm ⟨i, hi⟩) j else canonMat A i j
    have hM : IsCompletion A M := by
      intro i j v hA
      simp only [M]
      split_ifs with hi
      · apply hM' (eR.symm ⟨i, hi⟩) j v
        simpa [A'] using hA
      · exact canonMat_isCompletion A i j v hA
    have hind : LinearIndependent (ZMod 2) M'.row := by
      rw [Fintype.linearIndependent_iff]
      intro c hsum
      have hindR := Fintype.linearIndependent_iff.mp (hRind M hM)
      have hsumR : ∑ i : R, c (eR.symm i) • M i.val = 0 := by
        rw [← Equiv.sum_comp eR]
        convert hsum using 1
        refine Finset.sum_congr rfl fun i _ => ?_
        congr 1
        · simp
        · funext j; simp [M, Matrix.row_apply]
      intro i
      have := hindR (fun j => c (eR.symm j)) hsumR (eR i)
      simpa using this
    rw [(matrix_rank_eq_rows_iff M').mpr hind]
  have hopt_le : opt A ≤ opt A' := by
    apply opt_le_of_forall_isSolution
    intro L hL
    rw [isSolution_iff_canon] at hL
    rcases hL with ⟨G, hG, hEq⟩
    have hL' : IsSolution A' L := by
      rw [isSolution_iff_canon]
      refine ⟨fun x i => G x (eR i).val, fun i x y hxy => hG (eR i).val x y hxy, fun x hx => ?_⟩
      funext i
      exact congrFun (hEq x hx) (eR i).val
    exact opt_ge_of_isSolution hL'
  rw [← hRcard]
  exact le_trans hopt_le (le_of_eq (theorem1_problem_9_5 A' hmr'))

/-! ## Section 3: Graph Partial Matrices `A(H)`, Lemma 2.1, Lemma 2.2, & Theorem 2 (Problem 9.4) -/

/-- The symmetric `n × n` partial matrix `A(H)` of a simple graph `H`: `0` on the diagonal,
`1` on edges, and `*` (`none`) on non-edges (`PROOF.md` §3). -/
def graphMat {n : ℕ} (H : SimpleGraph (Fin n)) [DecidableRel H.Adj] : PartMat (ZMod 2) n n :=
  fun u v => if u = v then some 0 else if H.Adj u v then some 1 else none

/-- Triangle-freeness of a simple graph `H`. -/
def TriangleFree {n : ℕ} (H : SimpleGraph (Fin n)) : Prop :=
  ∀ u v w : Fin n, H.Adj u v → H.Adj v w → ¬ H.Adj u w

lemma inKRow_graphMat_iff {n : ℕ} (H : SimpleGraph (Fin n)) [DecidableRel H.Adj]
    (v : Fin n) (x : Fin n → ZMod 2) :
    inKRow (graphMat H) v x ↔
      (∀ u : Fin n, u ≠ v → ¬ H.Adj v u → x u = 0) ∧
      (∑ u : Fin n, if H.Adj v u then x u else 0) = 1 := by
  unfold inKRow
  constructor
  · rintro ⟨hS, hdot⟩
    refine ⟨fun u huv hna => hS u (by simp [graphMat, huv.symm, hna]), ?_⟩
    convert hdot using 1
    refine Finset.sum_congr rfl fun u _ => ?_
    by_cases huv : v = u
    · subst huv; simp [graphMat, canonMat]
    · by_cases ha : H.Adj v u <;> simp [graphMat, canonMat, huv, ha]
  · rintro ⟨hS, hdot⟩
    refine ⟨fun u hu => ?_, ?_⟩
    · by_cases hvu : v = u
      · simp [graphMat, hvu] at hu
      · by_cases ha : H.Adj v u
        · simp [graphMat, hvu, ha] at hu
        · exact hS u (Ne.symm hvu) ha
    · convert hdot using 1
      refine Finset.sum_congr rfl fun u _ => ?_
      by_cases huv : v = u
      · subst huv; simp [graphMat, canonMat]
      · by_cases ha : H.Adj v u <;> simp [graphMat, canonMat, huv, ha]

/-- Helper for Lemma 2.1 Step 3 Case 1: two vertices coincide. -/
lemma lemma2_1_case1 {n : ℕ} {H : SimpleGraph (Fin n)} [DecidableRel H.Adj]
    (htf : TriangleFree H) {a b c : Fin n → ZMod 2} {v w : Fin n}
    (ha : inKRow (graphMat H) v a) (hb : inKRow (graphMat H) v b) (hc : inKRow (graphMat H) w c)
    (hsum : a + b + c = 0) (hav : a v = 1) (hbv : b v = 1) (hcw : c w = 1) : False := by
  rw [inKRow_graphMat_iff] at ha hb hc
  by_cases hvw : w = v
  · subst w
    have htot : (∑ u : Fin n, if H.Adj v u then a u + b u + c u else 0) = 0 := by
      refine Finset.sum_eq_zero fun u _ => ?_
      have hu : a u + b u + c u = 0 := congrFun hsum u
      simp [hu]
    have hsplit : (∑ u : Fin n, if H.Adj v u then a u + b u + c u else 0) =
        (∑ u : Fin n, if H.Adj v u then a u else 0) +
        (∑ u : Fin n, if H.Adj v u then b u else 0) +
        (∑ u : Fin n, if H.Adj v u then c u else 0) := by
      rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun u _ => by split_ifs <;> simp
    rw [hsplit, ha.2, hb.2, hc.2] at htot
    exact (by decide : (1 : ZMod 2) + 1 + 1 ≠ 0) htot
  · have hcv : c v = 0 := by
      have hv := congrFun hsum v
      change a v + b v + c v = 0 at hv
      rw [hav, hbv, zmod2_add_self, zero_add] at hv
      exact hv
    have hadj : H.Adj v w := by
      by_contra hna
      have haw : a w = 0 := ha.1 w hvw hna
      have hbw : b w = 0 := hb.1 w hvw hna
      have hw := congrFun hsum w
      change a w + b w + c w = 0 at hw
      rw [haw, hbw, hcw] at hw
      exact (by decide : (0 : ZMod 2) + 0 + 1 ≠ 0) hw
    have hc_nbr0 : (∑ u : Fin n, if H.Adj w u then c u else 0) = 0 := by
      refine Finset.sum_eq_zero fun u _ => ?_
      split_ifs with hwu
      · by_cases huv : u = v
        · subst huv; exact hcv
        · have hna : ¬ H.Adj v u := fun hvu => htf v w u hadj hwu hvu
          have hau : a u = 0 := ha.1 u huv hna
          have hbu : b u = 0 := hb.1 u huv hna
          have hu := congrFun hsum u
          change a u + b u + c u = 0 at hu
          rw [hau, hbu] at hu
          simpa using hu
      · rfl
    rw [hc_nbr0] at hc
    exact zero_ne_one hc.2

/-- Helper for Lemma 2.1 Step 3 Case 2: canonical configuration of distinct `v₁, v₂, v₃`. -/
lemma lemma2_1_case2_canon {n : ℕ} {H : SimpleGraph (Fin n)} [DecidableRel H.Adj]
    (htf : TriangleFree H) {a b c : Fin n → ZMod 2} {v₁ v₂ v₃ : Fin n}
    (h12 : v₁ ≠ v₂) (h23 : v₂ ≠ v₃) (h13 : v₁ ≠ v₃)
    (ha : inKRow (graphMat H) v₁ a) (hb : inKRow (graphMat H) v₂ b) (hc : inKRow (graphMat H) v₃ c)
    (hsum : a + b + c = 0)
    (ha1 : a v₁ = 1) (hb2 : b v₂ = 1) (hc3 : c v₃ = 1)
    (hb1 : b v₁ = 1) (ha2 : a v₂ = 1) (hb3 : b v₃ = 1) : False := by
  rw [inKRow_graphMat_iff] at ha hb hc
  have hc1 : c v₁ = 0 := by
    have h := congrFun hsum v₁; change a v₁ + b v₁ + c v₁ = 0 at h
    rw [ha1, hb1, zmod2_add_self, zero_add] at h; exact h
  have hc2 : c v₂ = 0 := by
    have h := congrFun hsum v₂; change a v₂ + b v₂ + c v₂ = 0 at h
    rw [ha2, hb2, zmod2_add_self, zero_add] at h; exact h
  have ha3 : a v₃ = 0 := by
    have h := congrFun hsum v₃; change a v₃ + b v₃ + c v₃ = 0 at h
    rw [hb3, hc3, add_assoc, zmod2_add_self, add_zero] at h; exact h
  have hadj12 : H.Adj v₁ v₂ := by
    by_contra hna; exact one_ne_zero (ha2 ▸ ha.1 v₂ h12.symm hna)
  have hadj23 : H.Adj v₂ v₃ := by
    by_contra hna; exact one_ne_zero (hb3 ▸ hb.1 v₃ h23.symm hna)
  -- Pointwise identity over all `u : Fin n`
  have hpt : ∀ u : Fin n,
      (if H.Adj v₁ u then a u else 0) =
      (if u = v₂ then (1 : ZMod 2) else 0) + (if H.Adj v₃ u then c u else 0) := by
    intro u
    by_cases hu2 : u = v₂
    · subst hu2; simp [hadj12, ha2, hc2]
    · by_cases hu1 : u = v₁
      · subst hu1; simp [h12, hc1]
      · by_cases hu3 : u = v₃
        · subst hu3; simp [h23.symm, ha3]
        · simp only [hu2, ↓reduceIte, zero_add]
          have hsu : a u + b u + c u = 0 := congrFun hsum u
          by_cases ha1u : H.Adj v₁ u
          · have hnb2u : ¬ H.Adj v₂ u := fun h2u => htf v₁ v₂ u hadj12 h2u ha1u
            have hbu : b u = 0 := hb.1 u hu2 hnb2u
            have hca : c u = a u := by
              rw [hbu, add_zero] at hsu; exact (zmod2_add_eq_zero_iff (a u) (c u)).mp hsu |>.symm
            by_cases hau : a u = 0
            · simp [ha1u, hau, hca]
            · have hau1 : a u = 1 := (zmod2_eq_zero_or_one (a u)).resolve_left hau
              have hcu1 : c u = 1 := hca.trans hau1
              have ha3u : H.Adj v₃ u := by
                by_contra hna; exact one_ne_zero (hcu1 ▸ hc.1 u hu3 hna)
              simp [ha1u, ha3u, hca]
          · have hau : a u = 0 := ha.1 u hu1 ha1u
            simp only [ha1u, ↓reduceIte]
            by_cases ha3u : H.Adj v₃ u
            · have hnb2u : ¬ H.Adj v₂ u := fun h2u => htf v₂ v₃ u hadj23 ha3u h2u
              have hbu : b u = 0 := hb.1 u hu2 hnb2u
              have hcu : c u = 0 := by rw [hau, hbu] at hsu; simpa using hsu
              simp [ha3u, hcu]
            · simp [ha3u]
  have hsum_eq : (∑ u : Fin n, if H.Adj v₁ u then a u else 0) =
      (∑ u : Fin n, if u = v₂ then (1 : ZMod 2) else 0) +
      (∑ u : Fin n, if H.Adj v₃ u then c u else 0) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun u _ => hpt u
  rw [ha.2, hc.2] at hsum_eq
  simp only [Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte] at hsum_eq
  exact (by decide : (1 : ZMod 2) ≠ 1 + 1) hsum_eq

/-- **Lemma 2.1 (Universal Clique Ceiling for Triangle-Free Graphs):**
For every triangle-free graph `H` with at least one edge, `cl(G_{A(H)}) = 4`. -/
theorem lemma2_1_triangleFree_clique4 {n : ℕ} (H : SimpleGraph (Fin n)) [DecidableRel H.Adj]
    (htf : TriangleFree H) (hedge : ∃ u v : Fin n, H.Adj u v) :
    cayleyCliqueNum (graphMat H) = 4 := by
  classical
  apply le_antisymm
  · -- Upper bound `≤ 4`
    unfold cayleyCliqueNum
    apply Finset.sup_le
    intro C hC
    have hcl : IsCayleyClique (graphMat H) C := (Finset.mem_filter.mp hC).2
    by_contra hgt
    have hge5 : 5 ≤ C.card := by omega
    -- Choose vertex `v(x, y)` witnessing `x + y ∈ K_{v(x, y)}` symmetrically for `x ≠ y`
    let wit : (Fin n → ZMod 2) → (Fin n → ZMod 2) → Fin n := fun x y =>
      if h : inKA (graphMat H) (x + y) then Classical.choose h else ⟨0, by
        obtain ⟨u, _, _⟩ := hedge; exact Fin.pos u⟩
    have hwit_symm : ∀ x y, wit x y = wit y x := fun x y => by
      simp only [wit, add_comm]
    have hwit_spec : ∀ x ∈ C, ∀ y ∈ C, x ≠ y → inKRow (graphMat H) (wit x y) (x + y) := by
      intro x hx y hy hxy
      have hka := hcl x hx y hy hxy
      simpa [wit, hka] using Classical.choose_spec hka
    let φ : (Fin n → ZMod 2) → (Fin n → ZMod 2) → ZMod 2 := fun x y => (x + y) (wit x y)
    have hφ_symm : ∀ x y, φ x y = φ y x := fun x y => by
      simp only [φ, hwit_symm, add_comm]
    -- Step 1: Universal triangle parity identity `φ(x,y) + φ(y,z) + φ(x,z) = 1`
    have hwt : ∀ v a, inKRow (graphMat H) v a → (∑ u : Fin n, a u) = a v + 1 := by
      intro v a ha
      rw [inKRow_graphMat_iff] at ha
      rw [← ha.2, ← Finset.add_sum_erase Finset.univ a (Finset.mem_univ v)]
      congr 1
      have h1 : (∑ u ∈ Finset.univ.erase v, a u) =
          ∑ u ∈ Finset.univ.erase v, if H.Adj v u then a u else 0 := by
        refine Finset.sum_congr rfl fun u hu => ?_
        have huv : u ≠ v := (Finset.mem_erase.mp hu).1
        by_cases hna : H.Adj v u
        · simp [hna]
        · simp [hna, ha.1 u huv hna]
      rw [h1, ← Finset.add_sum_erase Finset.univ (fun u => if H.Adj v u then a u else 0) (Finset.mem_univ v)]
      simp
    have htri : ∀ x ∈ C, ∀ y ∈ C, ∀ z ∈ C, x ≠ y → y ≠ z → x ≠ z →
        φ x y + φ y z + φ x z = 1 := by
      intro x hx y hy z hz hxy hyz hxz
      have ha := hwt _ _ (hwit_spec x hx y hy hxy)
      have hb := hwt _ _ (hwit_spec y hy z hz hyz)
      have hc := hwt _ _ (hwit_spec x hx z hz hxz)
      have hzero : (∑ u : Fin n, (x + y) u) + (∑ u : Fin n, (y + z) u) +
          (∑ u : Fin n, (x + z) u) = 0 := by
        rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
        refine Finset.sum_eq_zero fun u _ => ?_
        change (x u + y u) + (y u + z u) + (x u + z u) = 0
        have h1 : (x u + y u) + (y u + z u) + (x u + z u) = (x u + x u) + (y u + y u) + (z u + z u) := by ring
        rw [h1, zmod2_add_self (x u), zmod2_add_self (y u), zmod2_add_self (z u)]; decide
      rw [ha, hb, hc] at hzero
      change (φ x y + 1) + (φ y z + 1) + (φ x z + 1) = 0 at hzero
      have h1 : (φ x y + 1) + (φ y z + 1) + (φ x z + 1) = (φ x y + φ y z + φ x z) + 1 := by
        have h3 : (1 : ZMod 2) + 1 + 1 = 1 := by decide
        linear_combination h3
      rw [h1] at hzero
      exact (zmod2_add_eq_zero_iff _ _).mp hzero
    -- Step 2: Pigeonhole extraction of 3 elements with `φ(x,y) = φ(y,z) = φ(x,z) = 1`
    have hCne : C.Nonempty := Finset.card_pos.mp (by omega)
    obtain ⟨x₀, hx₀⟩ := hCne
    let g : (Fin n → ZMod 2) → ZMod 2 := fun x => if x = x₀ then 0 else 1 + φ x₀ x
    have hφ_eq : ∀ x ∈ C, ∀ y ∈ C, x ≠ y → (φ x y = 1 ↔ g x = g y) := by
      intro x hx y hy hxy
      by_cases hx0 : x = x₀
      · subst hx0
        have hy0 : y ≠ x := hxy.symm
        simp only [g, ↓reduceIte, hy0]
        constructor
        · intro h1; rw [h1]; decide
        · intro h0; rcases zmod2_eq_zero_or_one (φ x y) with h | h
          · rw [h] at h0; exact absurd h0 (by decide)
          · exact h
      · by_cases hy0 : y = x₀
        · subst hy0
          simp only [g, ↓reduceIte, hx0]
          rw [hφ_symm x y]
          constructor
          · intro h1; rw [h1]; decide
          · intro h0; rcases zmod2_eq_zero_or_one (φ y x) with h | h
            · rw [h] at h0; exact absurd h0 (by decide)
            · exact h
        · simp only [g, hx0, hy0, ↓reduceIte]
          have ht := htri x₀ hx₀ x hx y hy (Ne.symm hx0) hxy (Ne.symm hy0)
          rw [hφ_symm x₀ y] at ht
          have ht' : φ x₀ x + φ x₀ y + φ x y = 1 := by
            rw [hφ_symm x₀ y]; linear_combination ht
          rcases zmod2_eq_zero_or_one (φ x₀ x) with h1 | h1 <;>
          rcases zmod2_eq_zero_or_one (φ x₀ y) with h2 | h2 <;>
          rcases zmod2_eq_zero_or_one (φ x y) with h3 | h3 <;>
          simp [h1, h2, h3] at ht' ⊢
    let C0 := C.filter (fun x => g x = 0)
    let C1 := C.filter (fun x => g x = 1)
    have hpart : C0.card + C1.card = C.card := by
      have hdisj : Disjoint C0 C1 := by
        rw [Finset.disjoint_left]; intro x h0 h1
        have hx0' := (Finset.mem_filter.mp h0).2
        have hx1' := (Finset.mem_filter.mp h1).2
        rw [hx0'] at hx1'
        exact zero_ne_one hx1'
      have hunion : C0 ∪ C1 = C := by
        ext x; simp only [C0, C1, Finset.mem_union, Finset.mem_filter]
        constructor
        · rintro (⟨hx, _⟩ | ⟨hx, _⟩) <;> exact hx
        · intro hx; rcases zmod2_eq_zero_or_one (g x) with h | h <;> [exact Or.inl ⟨hx, h⟩; exact Or.inr ⟨hx, h⟩]
      rw [← Finset.card_union_of_disjoint hdisj, hunion]
    have hex3 : ∃ S : Finset (Fin n → ZMod 2), S ⊆ C ∧ 3 ≤ S.card ∧ ∀ x ∈ S, ∀ y ∈ S, g x = g y := by
      by_cases h0 : 3 ≤ C0.card
      · exact ⟨C0, Finset.filter_subset _ _, h0, fun x hx y hy =>
          (Finset.mem_filter.mp hx).2.trans (Finset.mem_filter.mp hy).2.symm⟩
      · exact ⟨C1, Finset.filter_subset _ _, by omega, fun x hx y hy =>
          (Finset.mem_filter.mp hx).2.trans (Finset.mem_filter.mp hy).2.symm⟩
    obtain ⟨S, hSC, hS3, hSg⟩ := hex3
    obtain ⟨x, hxS⟩ := Finset.card_pos.mp (by omega : 0 < S.card)
    have hS1 : 2 ≤ (S.erase x).card := by rw [Finset.card_erase_of_mem hxS]; omega
    obtain ⟨y, hyS'⟩ := Finset.card_pos.mp (by omega : 0 < (S.erase x).card)
    have hS2 : 1 ≤ ((S.erase x).erase y).card := by rw [Finset.card_erase_of_mem hyS']; omega
    obtain ⟨z, hzS''⟩ := Finset.card_pos.mp (by omega : 0 < ((S.erase x).erase y).card)
    have hyS : y ∈ S := Finset.mem_of_mem_erase hyS'
    have hzS' : z ∈ S.erase x := Finset.mem_of_mem_erase hzS''
    have hzS : z ∈ S := Finset.mem_of_mem_erase hzS'
    have hxy : x ≠ y := (Finset.mem_erase.mp hyS').1.symm
    have hxz : x ≠ z := (Finset.mem_erase.mp hzS').1.symm
    have hyz : y ≠ z := (Finset.mem_erase.mp hzS'').1.symm
    -- Extract the all-1 triple `(a, b, c)`
    let a := x + y; let b := y + z; let c := x + z
    let v₁ := wit x y; let v₂ := wit y z; let v₃ := wit x z
    have haK : inKRow (graphMat H) v₁ a := hwit_spec x (hSC hxS) y (hSC hyS) hxy
    have hbK : inKRow (graphMat H) v₂ b := hwit_spec y (hSC hyS) z (hSC hzS) hyz
    have hcK : inKRow (graphMat H) v₃ c := hwit_spec x (hSC hxS) z (hSC hzS) hxz
    have ha1 : a v₁ = 1 := (hφ_eq x (hSC hxS) y (hSC hyS) hxy).mpr (hSg x hxS y hyS)
    have hb2 : b v₂ = 1 := (hφ_eq y (hSC hyS) z (hSC hzS) hyz).mpr (hSg y hyS z hzS)
    have hc3 : c v₃ = 1 := (hφ_eq x (hSC hxS) z (hSC hzS) hxz).mpr (hSg x hxS z hzS)
    have habc : a + b + c = 0 := by
      funext u; change (x u + y u) + (y u + z u) + (x u + z u) = 0
      have h1 : (x u + y u) + (y u + z u) + (x u + z u) = (x u + x u) + (y u + y u) + (z u + z u) := by ring
      rw [h1, zmod2_add_self (x u), zmod2_add_self (y u), zmod2_add_self (z u)]; decide
    -- Step 3: Case split on whether `v₁, v₂, v₃` are distinct
    by_cases h12 : v₁ = v₂
    · exact lemma2_1_case1 htf haK (h12 ▸ hbK) hcK habc ha1 (h12 ▸ hb2) hc3
    · by_cases h23 : v₂ = v₃
      · exact lemma2_1_case1 htf hbK (h23 ▸ hcK) haK (by rw [← habc]; abel) hb2 (h23 ▸ hc3) ha1
      · by_cases h13 : v₁ = v₃
        · exact lemma2_1_case1 htf haK (h13 ▸ hcK) hbK (by rw [← habc]; abel) ha1 (h13 ▸ hc3) hb2
        · -- All three distinct: check column sums of the 3×3 matrix `B`
          have hcol1 : b v₁ + c v₁ = 1 := by
            have h := congrFun habc v₁; change a v₁ + b v₁ + c v₁ = 0 at h
            rw [ha1] at h; rcases zmod2_eq_zero_or_one (b v₁) with hb' | hb' <;>
              rcases zmod2_eq_zero_or_one (c v₁) with hc' | hc' <;> simp [hb', hc'] at h ⊢
            exact absurd h (by decide)
          have hcol2 : a v₂ + c v₂ = 1 := by
            have h := congrFun habc v₂; change a v₂ + b v₂ + c v₂ = 0 at h
            rw [hb2] at h; rcases zmod2_eq_zero_or_one (a v₂) with ha' | ha' <;>
              rcases zmod2_eq_zero_or_one (c v₂) with hc' | hc' <;> simp [ha', hc'] at h ⊢
            exact absurd h (by decide)
          have hcol3 : a v₃ + b v₃ = 1 := by
            have h := congrFun habc v₃; change a v₃ + b v₃ + c v₃ = 0 at h
            rw [hc3] at h; rcases zmod2_eq_zero_or_one (a v₃) with ha' | ha' <;>
              rcases zmod2_eq_zero_or_one (b v₃) with hb' | hb' <;> simp [ha', hb'] at h ⊢
            exact absurd h (by decide)
          have hadj_of_one : ∀ u w f, inKRow (graphMat H) u f → w ≠ u → f w = 1 → H.Adj u w := by
            intro u w f hf hwu hfw
            rw [inKRow_graphMat_iff] at hf
            by_contra hna; exact one_ne_zero (hfw ▸ hf.1 w hwu hna)
          -- Exhaust the 2×2×2 choices for `(b v₁, a v₂, b v₃)`
          rcases zmod2_eq_zero_or_one (b v₁) with hb1 | hb1 <;>
          rcases zmod2_eq_zero_or_one (a v₂) with ha2 | ha2 <;>
          rcases zmod2_eq_zero_or_one (b v₃) with hb3 | hb3
          · -- `b v₁ = 0, a v₂ = 0, b v₃ = 0` → `c v₁ = 1, c v₂ = 1, a v₃ = 1`
            have hc1 : c v₁ = 1 := by rw [hb1, zero_add] at hcol1; exact hcol1
            have hc2 : c v₂ = 1 := by rw [ha2, zero_add] at hcol2; exact hcol2
            have ha3 : a v₃ = 1 := by rw [hb3, add_zero] at hcol3; exact hcol3
            exact lemma2_1_case2_canon htf h13 (Ne.symm h23) h12 haK hcK hbK
              (by rw [← habc]; abel) ha1 hc3 hb2 hc1 ha3 hc2
          · -- `b v₁ = 0, a v₂ = 0, b v₃ = 1` → `c v₁ = 1, c v₂ = 1, b v₃ = 1`
            have hc1 : c v₁ = 1 := by rw [hb1, zero_add] at hcol1; exact hcol1
            have hc2 : c v₂ = 1 := by rw [ha2, zero_add] at hcol2; exact hcol2
            exact lemma2_1_case2_canon htf h23 (Ne.symm h13) (Ne.symm h12) hbK hcK haK
              (by rw [← habc]; abel) hb2 hc3 ha1 hc2 hb3 hc1
          · -- `b v₁ = 0, a v₂ = 1, b v₃ = 0` → `c v₁ = 1, a v₂ = 1, a v₃ = 1`
            have hc1 : c v₁ = 1 := by rw [hb1, zero_add] at hcol1; exact hcol1
            have ha3 : a v₃ = 1 := by rw [hb3, add_zero] at hcol3; exact hcol3
            exact lemma2_1_case2_canon htf (Ne.symm h13) h12 (Ne.symm h23) hcK haK hbK
              (by rw [← habc]; abel) hc3 ha1 hb2 ha3 hc1 ha2
          · -- `b v₁ = 0, a v₂ = 1, b v₃ = 1` → `c v₁ = 1, a v₂ = 1, b v₃ = 1`: triangle `{v₁, v₂, v₃}`!
            have hc1 : c v₁ = 1 := by rw [hb1, zero_add] at hcol1; exact hcol1
            exact htf v₁ v₂ v₃ (hadj_of_one v₁ v₂ a haK (Ne.symm h12) ha2)
              (hadj_of_one v₂ v₃ b hbK (Ne.symm h23) hb3)
              ((hadj_of_one v₃ v₁ c hcK h13 hc1).symm)
          · -- `b v₁ = 1, a v₂ = 0, b v₃ = 0` → `b v₁ = 1, c v₂ = 1, a v₃ = 1`: triangle `{v₁, v₂, v₃}`!
            have hc2 : c v₂ = 1 := by rw [ha2, zero_add] at hcol2; exact hcol2
            have ha3 : a v₃ = 1 := by rw [hb3, add_zero] at hcol3; exact hcol3
            exact htf v₁ v₂ v₃ ((hadj_of_one v₂ v₁ b hbK h12 hb1).symm)
              ((hadj_of_one v₃ v₂ c hcK h23 hc2).symm)
              (hadj_of_one v₁ v₃ a haK (Ne.symm h13) ha3)
          · -- `b v₁ = 1, a v₂ = 0, b v₃ = 1` → `b v₁ = 1, c v₂ = 1, b v₃ = 1`
            have hc2 : c v₂ = 1 := by rw [ha2, zero_add] at hcol2; exact hcol2
            exact lemma2_1_case2_canon htf (Ne.symm h23) (Ne.symm h12) (Ne.symm h13) hcK hbK haK
              (by rw [← habc]; abel) hc3 hb2 ha1 hb3 hc2 hb1
          · -- `b v₁ = 1, a v₂ = 1, b v₃ = 0` → `b v₁ = 1, a v₂ = 1, a v₃ = 1`
            have ha3 : a v₃ = 1 := by rw [hb3, add_zero] at hcol3; exact hcol3
            exact lemma2_1_case2_canon htf (Ne.symm h12) h13 h23 hbK haK hcK
              (by rw [← habc]; abel) hb2 ha1 hc3 ha2 hb1 ha3
          · -- `b v₁ = 1, a v₂ = 1, b v₃ = 1` (canonical!)
            exact lemma2_1_case2_canon htf h12 h23 h13 haK hbK hcK habc ha1 hb2 hc3 hb1 ha2 hb3
  · -- Lower bound `≥ 4`: `{0, e_u, e_v, e_u + e_v}` for any edge `{u, v}`
    obtain ⟨u, v, huv⟩ := hedge
    have hne : u ≠ v := H.ne_of_adj huv
    let eu : Fin n → ZMod 2 := Pi.single u 1
    let ev : Fin n → ZMod 2 := Pi.single v 1
    let euv : Fin n → ZMod 2 := eu + ev
    let C4 : Finset (Fin n → ZMod 2) := {0, eu, ev, euv}
    have heu_ne0 : eu ≠ 0 := fun h => (one_ne_zero : (1 : ZMod 2) ≠ 0) (by simpa [eu] using congrFun h u)
    have hev_ne0 : ev ≠ 0 := fun h => (one_ne_zero : (1 : ZMod 2) ≠ 0) (by simpa [ev] using congrFun h v)
    have heuv_ne0 : euv ≠ 0 := fun h => by
      have := congrFun h u; simp [euv, eu, ev, Pi.single_eq_of_ne hne] at this
    have heu_ne_ev : eu ≠ ev := fun h => by
      have := congrFun h u; simp [eu, ev, Pi.single_eq_of_ne hne] at this
    have heu_ne_euv : eu ≠ euv := fun h => by
      have := congrFun h v; simp [euv, eu, ev, Pi.single_eq_of_ne hne.symm] at this
    have hev_ne_euv : ev ≠ euv := fun h => by
      have := congrFun h u; simp [euv, eu, ev, Pi.single_eq_of_ne hne] at this
    have hcard4 : C4.card = 4 := by
      simp [C4, heu_ne0.symm, hev_ne0.symm, heuv_ne0.symm, heu_ne_ev, heu_ne_euv, hev_ne_euv]
    have heuK : inKA (graphMat H) eu := by
      refine ⟨v, (inKRow_graphMat_iff H v eu).mpr ⟨fun w _ hna => ?_, ?_⟩⟩
      · have hwu : w ≠ u := fun h => hna (h ▸ huv.symm)
        simp [eu, Pi.single_eq_of_ne hwu]
      · rw [Finset.sum_eq_single u]
        · simp [eu, huv.symm]
        · intro w _ hwu; simp [eu, Pi.single_eq_of_ne hwu]
        · intro h; exact (h (Finset.mem_univ u)).elim
    have hevK : inKA (graphMat H) ev := by
      refine ⟨u, (inKRow_graphMat_iff H u ev).mpr ⟨fun w _ hna => ?_, ?_⟩⟩
      · have hwv : w ≠ v := fun h => hna (h ▸ huv)
        simp [ev, Pi.single_eq_of_ne hwv]
      · rw [Finset.sum_eq_single v]
        · simp [ev, huv]
        · intro w _ hwv; simp [ev, Pi.single_eq_of_ne hwv]
        · intro h; exact (h (Finset.mem_univ v)).elim
    have heuvK : inKA (graphMat H) euv := by
      refine ⟨v, (inKRow_graphMat_iff H v euv).mpr ⟨fun w hwv hna => ?_, ?_⟩⟩
      · have hwu : w ≠ u := fun h => hna (h ▸ huv.symm)
        change eu w + ev w = 0
        simp [eu, ev, Pi.single_eq_of_ne hwu, Pi.single_eq_of_ne hwv]
      · rw [Finset.sum_eq_single u]
        · simp [euv, eu, ev, huv.symm, Pi.single_eq_of_ne hne]
        · intro w _ hwu
          by_cases hwv : w = v
          · subst hwv; simp
          · simp [euv, eu, ev, Pi.single_eq_of_ne hwu, Pi.single_eq_of_ne hwv]
        · intro h; exact (h (Finset.mem_univ u)).elim
    have hcl4 : IsCayleyClique (graphMat H) C4 := by
      intro x hx y hy hxy
      have hsum_add : ∀ a : Fin n → ZMod 2, a + a = 0 := fun a => funext fun i => zmod2_add_self (a i)
      simp only [C4, Finset.mem_insert, Finset.mem_singleton] at hx hy
      rcases hx with rfl | rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl | rfl
      · exact (hxy rfl).elim
      · simpa using heuK
      · simpa using hevK
      · simpa using heuvK
      · simpa using heuK
      · exact (hxy rfl).elim
      · exact heuvK
      · have : eu + euv = ev := by
          simp only [euv, ← add_assoc, hsum_add, zero_add]
        rwa [this]
      · simpa using hevK
      · simpa [euv, add_comm] using heuvK
      · exact (hxy rfl).elim
      · have : ev + euv = eu := by
          simp only [euv, add_comm eu ev, ← add_assoc, hsum_add, zero_add]
        rwa [this]
      · simpa using heuvK
      · have : euv + eu = ev := by
          simp only [euv, add_comm eu ev, add_assoc, hsum_add, add_zero]
        rwa [this]
      · have : euv + ev = eu := by
          simp only [euv, add_assoc, hsum_add, add_zero]
        rwa [this]
      · exact (hxy rfl).elim
    rw [← hcard4]
    exact Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ C4, hcl4⟩)

/-! ### Self-Contained Turán Bound, `rk(J_k - I_k)`, Matrix Count, & Finite `G(n, p)` -/

/-- Self-contained Turán's Theorem for ordered adjacent pairs: if a simple graph `G` has no
`(r + 2)`-clique inside `S`, then `(r + 1) * |{(u, v) ∈ S² | G.Adj u v}| ≤ r * |S|²`. -/
lemma turan_ordEdges {V : Type*} [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] :
    ∀ (r : ℕ) (S : Finset V),
      (∀ Q : Finset V, Q ⊆ S → (∀ u ∈ Q, ∀ v ∈ Q, u ≠ v → G.Adj u v) → Q.card ≤ r + 1) →
      (r + 1) * ((S ×ˢ S).filter (fun p => G.Adj p.1 p.2)).card ≤ r * S.card ^ 2
  | 0, S, hcl => by
    have hempty : ((S ×ˢ S).filter (fun p => G.Adj p.1 p.2)) = ∅ := by
      rw [Finset.eq_empty_iff_forall_notMem]
      rintro ⟨u, v⟩ hp
      have hmem := Finset.mem_filter.mp hp
      have huv := Finset.mem_product.mp hmem.1
      have hne : u ≠ v := G.ne_of_adj hmem.2
      have hle := hcl {u, v} (by intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx; rcases hx with rfl | rfl <;> [exact huv.1; exact huv.2]) (by
        intro x hx y hy hxy
        simp only [Finset.mem_insert, Finset.mem_singleton] at hx hy
        rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
        · exact (hxy rfl).elim
        · exact hmem.2
        · exact hmem.2.symm
        · exact (hxy rfl).elim)
      rw [Finset.card_pair hne] at hle
      omega
    rw [hempty, Finset.card_empty]
    omega
  | r + 1, S, hcl => by
    by_cases hSne : S.Nonempty
    · let deg : V → ℕ := fun u => (S.filter (fun w => G.Adj u w)).card
      obtain ⟨v, hvS, hvmax⟩ := Finset.exists_max_image S deg hSne
      set Δ := deg v
      let A := S.filter (fun w => G.Adj v w)
      let B := S \ A
      have hA_sub : A ⊆ S := Finset.filter_subset _ _
      have hA_card : A.card = Δ := rfl
      have hB_card : B.card = S.card - Δ := Finset.card_sdiff_of_subset hA_sub
      have hΔ_le : Δ ≤ S.card := Finset.card_le_card hA_sub
      -- Induced subgraph on `A` has no `(r + 2)`-clique
      have hA_cl : ∀ Q : Finset V, Q ⊆ A →
          (∀ u ∈ Q, ∀ w ∈ Q, u ≠ w → G.Adj u w) → Q.card ≤ r + 1 := by
        intro Q hQA hQcl
        have hvnotQ : v ∉ Q := fun hvQ => G.irrefl (Finset.mem_filter.mp (hQA hvQ)).2
        have hsub : insert v Q ⊆ S := Finset.insert_subset hvS (Finset.Subset.trans hQA hA_sub)
        have hins : ∀ u ∈ insert v Q, ∀ w ∈ insert v Q, u ≠ w → G.Adj u w := by
          intro u hu w hw huw
          rcases Finset.mem_insert.mp hu with rfl | huQ <;> rcases Finset.mem_insert.mp hw with rfl | hwQ
          · exact (huw rfl).elim
          · exact (Finset.mem_filter.mp (hQA hwQ)).2
          · exact (Finset.mem_filter.mp (hQA huQ)).2.symm
          · exact hQcl u huQ w hwQ huw
        have hle := hcl (insert v Q) hsub hins
        rw [Finset.card_insert_of_notMem hvnotQ] at hle
        omega
      have hIH := turan_ordEdges G r A hA_cl
      -- Bound ordered edges outside `A × A` by `2 * |B| * Δ`
      let E_S := (S ×ˢ S).filter (fun p => G.Adj p.1 p.2)
      let E_A := (A ×ˢ A).filter (fun p => G.Adj p.1 p.2)
      let E_B1 := (B ×ˢ S).filter (fun p => G.Adj p.1 p.2)
      let E_B2 := (S ×ˢ B).filter (fun p => G.Adj p.1 p.2)
      have hcover : E_S ⊆ E_A ∪ (E_B1 ∪ E_B2) := by
        rintro ⟨u, w⟩ hp
        have hmem := Finset.mem_filter.mp hp
        have huw := Finset.mem_product.mp hmem.1
        by_cases huA : u ∈ A
        · by_cases hwA : w ∈ A
          · exact Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨huA, hwA⟩, hmem.2⟩)
          · exact Finset.mem_union_right _ (Finset.mem_union_right _
              (Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨huw.1, Finset.mem_sdiff.mpr ⟨huw.2, hwA⟩⟩, hmem.2⟩))
        · exact Finset.mem_union_right _ (Finset.mem_union_left _
            (Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨Finset.mem_sdiff.mpr ⟨huw.1, huA⟩, huw.2⟩, hmem.2⟩))
      have hEB1 : E_B1.card ≤ B.card * Δ := by
        have heq : E_B1.card = ∑ u ∈ B, deg u := by
          rw [Finset.card_filter, Finset.sum_product]
          refine Finset.sum_congr rfl fun u _ => ?_
          dsimp only [deg]
          rw [Finset.card_filter]
        rw [heq]
        calc ∑ u ∈ B, deg u ≤ ∑ _u ∈ B, Δ :=
              Finset.sum_le_sum fun u hu => hvmax u (Finset.mem_sdiff.mp hu).1
          _ = B.card * Δ := by simp
      have hEB2 : E_B2.card = E_B1.card := by
        refine Finset.card_bij (fun p _ => (p.2, p.1)) ?_ ?_ ?_
        · rintro ⟨u, w⟩ hp
          have hm := Finset.mem_filter.mp hp
          have hp' := Finset.mem_product.mp hm.1
          exact Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hp'.2, hp'.1⟩, hm.2.symm⟩
        · rintro ⟨u₁, w₁⟩ _ ⟨u₂, w₂⟩ _ h; cases h; rfl
        · rintro ⟨u, w⟩ hp
          have hm := Finset.mem_filter.mp hp
          have hp' := Finset.mem_product.mp hm.1
          exact ⟨(w, u), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hp'.2, hp'.1⟩, hm.2.symm⟩, rfl⟩
      have hES_le : E_S.card ≤ E_A.card + 2 * (S.card - Δ) * Δ := by
        have h1 := Finset.card_le_card hcover
        have h2 := Finset.card_union_le E_A (E_B1 ∪ E_B2)
        have h3 := Finset.card_union_le E_B1 E_B2
        rw [hB_card] at hEB1
        have h2mul : 2 * (S.card - Δ) * Δ = (S.card - Δ) * Δ + (S.card - Δ) * Δ := by ring
        omega
      -- Combine via `((r+1)|S| - (r+2)Δ)² ≥ 0`
      have hpoly : (r + 2) * (r * Δ ^ 2 + 2 * (r + 1) * (S.card - Δ) * Δ) ≤
          (r + 1) * (r + 1) * S.card ^ 2 := by
        zify [hΔ_le]
        nlinarith [sq_nonneg (((r : ℤ) + 1) * (S.card : ℤ) - ((r : ℤ) + 2) * (Δ : ℤ))]
      have hstep : (r + 1) * ((r + 2) * E_S.card) ≤ (r + 1) * ((r + 1) * S.card ^ 2) := by
        calc (r + 1) * ((r + 2) * E_S.card)
            = (r + 2) * ((r + 1) * E_S.card) := by ring
          _ ≤ (r + 2) * ((r + 1) * E_A.card + (r + 1) * (2 * (S.card - Δ) * Δ)) := by
              apply Nat.mul_le_mul_left; rw [← Nat.mul_add]; exact Nat.mul_le_mul_left _ hES_le
          _ ≤ (r + 2) * (r * Δ ^ 2 + 2 * (r + 1) * (S.card - Δ) * Δ) := by
              apply Nat.mul_le_mul_left
              have h1 : (r + 1) * (2 * (S.card - Δ) * Δ) = 2 * (r + 1) * (S.card - Δ) * Δ := by ring
              rw [h1]; exact Nat.add_le_add_right (by simpa [hA_card] using hIH) _
          _ ≤ (r + 1) * (r + 1) * S.card ^ 2 := hpoly
          _ = (r + 1) * ((r + 1) * S.card ^ 2) := by ring
      exact Nat.le_of_mul_le_mul_left hstep (Nat.succ_pos r)
    · have hSe : S = ∅ := Finset.not_nonempty_iff_eq_empty.mp hSne
      subst hSe; simp

/-- Ordered pairs `(u, v)` with `u < v` indexing undirected edges on `Fin n`. -/
abbrev PairIdx (n : ℕ) := { p : Fin n × Fin n // p.1 < p.2 }

lemma card_PairIdx (n : ℕ) : 2 * Fintype.card (PairIdx n) = n * (n - 1) := by
  have hdisj : Disjoint
      (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2))
      (Finset.univ.filter (fun p : Fin n × Fin n => p.2 < p.1)) := by
    rw [Finset.disjoint_left]; intro p h1 h2
    exact lt_asymm (Finset.mem_filter.mp h1).2 (Finset.mem_filter.mp h2).2
  have hswap : (Finset.univ.filter (fun p : Fin n × Fin n => p.2 < p.1)).card =
      (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2)).card := by
    refine Finset.card_bij (fun p _ => (p.2, p.1)) ?_ ?_ ?_
    · intro p hp; simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hp ⊢; exact hp
    · rintro ⟨a₁, b₁⟩ _ ⟨a₂, b₂⟩ _ h; cases h; rfl
    · intro q hq; refine ⟨(q.2, q.1), ?_, rfl⟩
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hq ⊢; exact hq
  have hdiag : (Finset.univ.filter (fun p : Fin n × Fin n => p.1 = p.2)).card = n := by
    have hbij : (Finset.univ.filter (fun p : Fin n × Fin n => p.1 = p.2)).card =
        (Finset.univ : Finset (Fin n)).card := by
      refine Finset.card_bij (fun p _ => p.1) (fun _ _ => Finset.mem_univ _) ?_ ?_
      · rintro ⟨a₁, b₁⟩ h₁ ⟨a₂, b₂⟩ h₂ h
        have e1 : a₁ = b₁ := (Finset.mem_filter.mp h₁).2
        have e2 : a₂ = b₂ := (Finset.mem_filter.mp h₂).2
        dsimp at h; subst h; subst e1; subst e2; rfl
      · intro a _; exact ⟨(a, a), Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl⟩, rfl⟩
    simpa using hbij
  have htot : (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2)).card +
      (Finset.univ.filter (fun p : Fin n × Fin n => p.2 < p.1)).card +
      (Finset.univ.filter (fun p : Fin n × Fin n => p.1 = p.2)).card = n * n := by
    have hu : (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2) ∪
        Finset.univ.filter (fun p : Fin n × Fin n => p.2 < p.1)) ∪
        Finset.univ.filter (fun p : Fin n × Fin n => p.1 = p.2) = Finset.univ := by
      ext ⟨a, b⟩; simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
      rcases lt_trichotomy a b with h | h | h
      · exact Or.inl (Or.inl h)
      · exact Or.inr h
      · exact Or.inl (Or.inr h)
    have hd2 : Disjoint
        (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2) ∪
         Finset.univ.filter (fun p : Fin n × Fin n => p.2 < p.1))
        (Finset.univ.filter (fun p : Fin n × Fin n => p.1 = p.2)) := by
      rw [Finset.disjoint_left]; rintro ⟨a, b⟩ h1 h2
      have hab : a = b := (Finset.mem_filter.mp h2).2
      rcases Finset.mem_union.mp h1 with h | h <;>
        [exact lt_irrefl a (hab ▸ (Finset.mem_filter.mp h).2);
         exact lt_irrefl a (hab ▸ (Finset.mem_filter.mp h).2)]
    rw [← Finset.card_union_of_disjoint hdisj, ← Finset.card_union_of_disjoint hd2, hu,
        Finset.card_univ, Fintype.card_prod, Fintype.card_fin]
  have hcoe : Fintype.card (PairIdx n) =
      (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2)).card := by
    rw [Fintype.card_subtype]
  rw [hcoe]
  rw [hswap, hdiag] at htot
  cases n with
  | zero => simp at htot ⊢
  | succ m =>
    have hmul : (m + 1) * (m + 1) = (m + 1) * m + (m + 1) := by ring
    simp only [Nat.add_sub_cancel]
    omega

/-- Construct a `SimpleGraph (Fin n)` from its edge indicator `G : PairIdx n → Bool`. -/
def toSimpleGraph {n : ℕ} (G : PairIdx n → Bool) : SimpleGraph (Fin n) where
  Adj u v := if h : u < v then G ⟨(u, v), h⟩ = true
             else if h' : v < u then G ⟨(v, u), h'⟩ = true
             else False
  symm := ⟨by
    intro u v huv
    by_cases h1 : u < v
    · have h2 : ¬ v < u := lt_asymm h1
      simp only [h1, h2, ↓reduceDIte] at huv ⊢; exact huv
    · by_cases h2 : v < u
      · simp only [h1, h2, ↓reduceDIte] at huv ⊢; exact huv
      · simp only [h1, h2, ↓reduceDIte] at huv⟩
  loopless := ⟨fun u hu => by simp at hu⟩

instance {n : ℕ} (G : PairIdx n → Bool) : DecidableRel (toSimpleGraph G).Adj := by
  intro u v
  unfold toSimpleGraph
  dsimp only
  split_ifs <;> infer_instance

/-- The graph `E₁(M)` of symmetric `1`-entries of a matrix `M : Matrix (Fin n) (Fin n) (ZMod 2)`. -/
def E1Graph {n : ℕ} (M : Matrix (Fin n) (Fin n) (ZMod 2)) : SimpleGraph (Fin n) where
  Adj u v := u ≠ v ∧ M u v = 1 ∧ M v u = 1
  symm := ⟨fun _ _ h => ⟨h.1.symm, h.2.2, h.2.1⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

instance {n : ℕ} (M : Matrix (Fin n) (Fin n) (ZMod 2)) : DecidableRel (E1Graph M).Adj :=
  fun _ _ => inferInstanceAs (Decidable (_ ∧ _ ∧ _))

/-- `Z(M)`: unordered pairs in `PairIdx n` NOT in `E₁(M)`. -/
def Zset {n : ℕ} (M : Matrix (Fin n) (Fin n) (ZMod 2)) : Finset (PairIdx n) :=
  Finset.univ.filter (fun e => ¬ (E1Graph M).Adj e.val.1 e.val.2)

/-- **Clique bound `ω(E₁(M)) ≤ rank(M) + 1`** for any zero-diagonal `M` over `𝔽_2` (`PROOF.md` §3). -/
lemma clique_bound_E1 {n : ℕ} (M : Matrix (Fin n) (Fin n) (ZMod 2))
    (hdiag : ∀ u, M u u = 0) (Q : Finset (Fin n))
    (hcl : ∀ u ∈ Q, ∀ v ∈ Q, u ≠ v → (E1Graph M).Adj u v) :
    Q.card ≤ M.rank + 1 := by
  -- Helper: any even-size subset `Q'` of `Q` gives `Q'.card ≤ M.rank`
  have heven : ∀ Q' : Finset (Fin n), Q' ⊆ Q → Even Q'.card → Q'.card ≤ M.rank := by
    intro Q' hQ' ⟨t, ht⟩
    -- The `Q' × Q'` submatrix is `J - I`, whose rows are linearly independent since `|Q'|` is even
    have hind : LinearIndependent (ZMod 2) (fun u : Q' => M u.val) := by
      rw [Fintype.linearIndependent_iff]
      intro c hsum
      have htot : ∀ v : Q', ∑ u : Q', (if u = v then (0 : ZMod 2) else 1) * c u = 0 := by
        intro v
        have hv := congrFun hsum v.val
        simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at hv
        calc ∑ u : Q', (if u = v then (0 : ZMod 2) else 1) * c u
            = ∑ u : Q', c u * M u.val v.val := by
              refine Finset.sum_congr rfl fun u _ => ?_
              by_cases huv : u = v
              · subst huv; simp [hdiag u.val]
              · have hne : u.val ≠ v.val := fun h => huv (Subtype.ext h)
                have hadj := hcl u.val (hQ' u.property) v.val (hQ' v.property) hne
                simp [huv, hadj.2.1]
          _ = 0 := hv
      set S := ∑ u : Q', c u
      have hc_eq : ∀ v : Q', c v = S := by
        intro v
        have h1 : (∑ u : Q', (if u = v then (0 : ZMod 2) else 1) * c u) + c v = S := by
          have hite : (∑ u : Q', if u = v then c u else 0) = c v := by simp
          rw [← hite, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun u _ => by by_cases h : u = v <;> simp [h]
        rw [htot v, zero_add] at h1
        exact h1
      have hS0 : S = 0 := by
        have hcard2 : ((Q'.card : ℕ) : ZMod 2) = 0 := by
          rw [ht]; push_cast; exact zmod2_add_self _
        calc S = ∑ v : Q', c v := rfl
          _ = ∑ _v : Q', S := Finset.sum_congr rfl fun v _ => hc_eq v
          _ = ((Q'.card : ℕ) : ZMod 2) * S := by simp
          _ = 0 := by rw [hcard2, zero_mul]
      intro v; rw [hc_eq v, hS0]
    rw [Matrix.rank_eq_finrank_span_row]
    have hle : Submodule.span (ZMod 2) (Set.range (fun u : Q' => M u.val)) ≤
        Submodule.span (ZMod 2) (Set.range M.row) := by
      rw [Submodule.span_le]; rintro _ ⟨u, rfl⟩; exact Submodule.subset_span ⟨u.val, rfl⟩
    have hcard := finrank_span_eq_card hind
    rw [Fintype.card_coe] at hcard
    rw [← hcard]
    exact Submodule.finrank_mono hle
  rcases Nat.even_or_odd Q.card with hev | ⟨t, hodd⟩
  · exact le_trans (heven Q (Finset.Subset.refl Q) hev) (Nat.le_succ _)
  · obtain ⟨u₀, hu₀⟩ := Finset.card_pos.mp (by omega : 0 < Q.card)
    have hev' : Even (Q.erase u₀).card := ⟨t, by rw [Finset.card_erase_of_mem hu₀]; omega⟩
    have hle := heven (Q.erase u₀) (Finset.erase_subset _ _) hev'
    rw [Finset.card_erase_of_mem hu₀] at hle
    omega

/-- **Turán non-edge bound `(3)`:** If `M` has zero diagonal, `M.rank ≤ r`, and `2(r + 1) ≤ n`,
then `n^2 ≤ 4 * (r + 1) * (Zset M).card`. -/
lemma Zset_card_lower_bound {n r : ℕ} (M : Matrix (Fin n) (Fin n) (ZMod 2))
    (hdiag : ∀ u, M u u = 0) (hrk : M.rank ≤ r) (hn : 2 * (r + 1) ≤ n) :
    n ^ 2 ≤ 4 * (r + 1) * (Zset M).card := by
  have hturan := turan_ordEdges (E1Graph M) r Finset.univ (fun Q _ hcl =>
    le_trans (clique_bound_E1 M hdiag Q hcl) (Nat.add_le_add_right hrk 1))
  simp only [Finset.card_univ, Fintype.card_fin] at hturan
  -- Relate `ordEdges` to `PairIdx` and `Zset M`
  let E1_pairs := Finset.univ.filter (fun e : PairIdx n => (E1Graph M).Adj e.val.1 e.val.2)
  have hord : ((Finset.univ ×ˢ Finset.univ : Finset (Fin n × Fin n)).filter
      (fun p => (E1Graph M).Adj p.1 p.2)).card = 2 * E1_pairs.card := by
    let P_lt := Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2 ∧ (E1Graph M).Adj p.1 p.2)
    let P_gt := Finset.univ.filter (fun p : Fin n × Fin n => p.2 < p.1 ∧ (E1Graph M).Adj p.1 p.2)
    have hdisj : Disjoint P_lt P_gt := by
      rw [Finset.disjoint_left]; intro p h1 h2
      exact lt_asymm (Finset.mem_filter.mp h1).2.1 (Finset.mem_filter.mp h2).2.1
    have hu : P_lt ∪ P_gt = (Finset.univ ×ˢ Finset.univ).filter (fun p => (E1Graph M).Adj p.1 p.2) := by
      ext ⟨a, b⟩
      simp only [P_lt, P_gt, Finset.mem_union, Finset.mem_filter, Finset.mem_univ,
        Finset.mem_product, true_and]
      constructor
      · rintro (⟨_, h⟩ | ⟨_, h⟩) <;> exact h
      · intro h; rcases lt_or_gt_of_ne h.1 with hlt | hgt
        · exact Or.inl ⟨hlt, h⟩
        · exact Or.inr ⟨hgt, h⟩
    have hlt_eq : P_lt.card = E1_pairs.card := by
      refine Finset.card_bij (fun p hp => ⟨p, (Finset.mem_filter.mp hp).2.1⟩) ?_ ?_ ?_
      · intro p hp; exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hp).2.2⟩
      · intro p₁ _ p₂ _ h; exact congrArg Subtype.val h
      · intro e he; exact ⟨e.val, Finset.mem_filter.mpr ⟨Finset.mem_univ _, e.property,
          (Finset.mem_filter.mp he).2⟩, rfl⟩
    have hgt_eq : P_gt.card = P_lt.card := by
      refine Finset.card_bij (fun p _ => (p.2, p.1)) ?_ ?_ ?_
      · intro p hp; have h := (Finset.mem_filter.mp hp).2
        exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, h.1, h.2.symm⟩
      · rintro ⟨a₁, b₁⟩ _ ⟨a₂, b₂⟩ _ h; cases h; rfl
      · intro q hq; have h := (Finset.mem_filter.mp hq).2
        exact ⟨(q.2, q.1), Finset.mem_filter.mpr ⟨Finset.mem_univ _, h.1, h.2.symm⟩, rfl⟩
    rw [← hu, Finset.card_union_of_disjoint hdisj, hgt_eq, hlt_eq]
    omega
  have hsum_pairs : E1_pairs.card + (Zset M).card = Fintype.card (PairIdx n) := by
    simpa [E1_pairs, Zset] using Finset.card_filter_add_card_filter_not
      (s := (Finset.univ : Finset (PairIdx n))) (p := fun e => (E1Graph M).Adj e.val.1 e.val.2)
  have htot := card_PairIdx n
  rw [hord] at hturan
  -- Now: `2 * (r + 1) * E1 ≤ r * n^2` and `2 * (E1 + Z) = n * (n - 1)`
  have hn1 : n * (n - 1) + n = n ^ 2 := by
    cases n with
    | zero => simp
    | succ m => simp only [Nat.add_sub_cancel]; ring
  nlinarith

/-- Rank-`≤ r` factorization count: at most `2 ^ (2 * n * r)` matrices in `𝔽_2^{n × n}` have rank `≤ r`. -/
lemma card_rank_le_matrices (n r : ℕ) :
    (Finset.univ.filter (fun M : Matrix (Fin n) (Fin n) (ZMod 2) => M.rank ≤ r)).card ≤
      2 ^ (2 * n * r) := by
  classical
  let φ : Matrix (Fin n) (Fin r) (ZMod 2) × Matrix (Fin r) (Fin n) (ZMod 2) →
      Matrix (Fin n) (Fin n) (ZMod 2) := fun UV => UV.1 * UV.2
  have hsub : Finset.univ.filter (fun M : Matrix (Fin n) (Fin n) (ZMod 2) => M.rank ≤ r) ⊆
      Finset.univ.image φ := by
    intro M hM
    have hrk : M.rank ≤ r := (Finset.mem_filter.mp hM).2
    rw [Matrix.rank_eq_finrank_span_row] at hrk
    set W := Submodule.span (ZMod 2) (Set.range M.row)
    let b := Module.finBasis (ZMod 2) W
    have hcard : Module.finrank (ZMod 2) W ≤ r := hrk
    let V : Matrix (Fin r) (Fin n) (ZMod 2) := fun k j =>
      if hk : k.val < Module.finrank (ZMod 2) W then (b ⟨k.val, hk⟩).val j else 0
    let U : Matrix (Fin n) (Fin r) (ZMod 2) := fun i k =>
      if hk : k.val < Module.finrank (ZMod 2) W then
        b.repr ⟨M.row i, Submodule.subset_span ⟨i, rfl⟩⟩ ⟨k.val, hk⟩
      else 0
    refine Finset.mem_image.mpr ⟨(U, V), Finset.mem_univ _, ?_⟩
    ext i j
    simp only [φ, Matrix.mul_apply, U, V]
    have hrep := b.sum_repr ⟨M.row i, Submodule.subset_span ⟨i, rfl⟩⟩
    have hij := congrFun (congrArg Subtype.val hrep) j
    simp only [Submodule.coe_sum, SetLike.val_smul, Finset.sum_apply,
      Pi.smul_apply, smul_eq_mul] at hij
    change _ = M.row i j
    rw [← hij]
    -- Match the sum over `Fin r` with the sum over `Fin (finrank W)`
    let emb : Fin (Module.finrank (ZMod 2) W) ↪ Fin r :=
      ⟨fun t => ⟨t.val, lt_of_lt_of_le t.isLt hcard⟩,
       fun _ _ h => Fin.ext (by simpa using congrArg Fin.val h)⟩
    have hsum : (∑ k : Fin r, (if hk : k.val < Module.finrank (ZMod 2) W then
          b.repr ⟨M.row i, Submodule.subset_span ⟨i, rfl⟩⟩ ⟨k.val, hk⟩ else 0) *
          (if hk : k.val < Module.finrank (ZMod 2) W then (b ⟨k.val, hk⟩).val j else 0)) =
        ∑ k ∈ Finset.univ.map emb, (if hk : k.val < Module.finrank (ZMod 2) W then
          b.repr ⟨M.row i, Submodule.subset_span ⟨i, rfl⟩⟩ ⟨k.val, hk⟩ else 0) *
          (if hk : k.val < Module.finrank (ZMod 2) W then (b ⟨k.val, hk⟩).val j else 0) := by
      symm
      apply Finset.sum_subset (Finset.subset_univ _)
      intro k _ hk
      have hge : ¬ k.val < Module.finrank (ZMod 2) W := fun hlt =>
        hk (Finset.mem_map.mpr ⟨⟨k.val, hlt⟩, Finset.mem_univ _, by ext; rfl⟩)
      simp [hge]
    rw [hsum, Finset.sum_map]
    refine Finset.sum_congr rfl fun t _ => ?_
    change (if hk : t.val < Module.finrank (ZMod 2) W then
        b.repr ⟨M.row i, Submodule.subset_span ⟨i, rfl⟩⟩ ⟨t.val, hk⟩ else 0) *
      (if hk : t.val < Module.finrank (ZMod 2) W then (b ⟨t.val, hk⟩).val j else 0) = _
    simp [t.isLt]
  calc (Finset.univ.filter (fun M : Matrix (Fin n) (Fin n) (ZMod 2) => M.rank ≤ r)).card
      ≤ (Finset.univ.image φ).card := Finset.card_le_card hsub
    _ ≤ (Finset.univ : Finset (Matrix (Fin n) (Fin r) (ZMod 2) ×
          Matrix (Fin r) (Fin n) (ZMod 2))).card := Finset.card_image_le
    _ = 2 ^ (2 * n * r) := by
        rw [Finset.card_univ, Fintype.card_prod]
        have hc1 : Fintype.card (Matrix (Fin n) (Fin r) (ZMod 2)) = 2 ^ (n * r) := by
          rw [Fintype.card_congr (Matrix.of (m := Fin n) (n := Fin r) (α := ZMod 2)).symm]
          simp only [Fintype.card_fun, Fintype.card_fin, ZMod.card, ← pow_mul]
          rw [mul_comm]
        have hc2 : Fintype.card (Matrix (Fin r) (Fin n) (ZMod 2)) = 2 ^ (n * r) := by
          rw [Fintype.card_congr (Matrix.of (m := Fin r) (n := Fin n) (α := ZMod 2)).symm]
          simp only [Fintype.card_fun, Fintype.card_fin, ZMod.card, ← pow_mul]
        rw [hc1, hc2, ← pow_add]
        congr 1; ring

/-! ### Finite `G(n, p)` Product-Weight Probability Toolbox -/

/-- Exact product weight `w_p(G) = ∏_e p^{[G e]} (1 - p)^{[¬ G e]}` on `PairIdx n → Bool`. -/
def graphWeight {n : ℕ} (p : ℝ) (G : PairIdx n → Bool) : ℝ :=
  ∏ e : PairIdx n, if G e then p else 1 - p

lemma graphWeight_nonneg {n : ℕ} {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (G : PairIdx n → Bool) :
    0 ≤ graphWeight p G :=
  Finset.prod_nonneg fun e _ => by cases G e <;> simp <;> linarith

/-- Master expectation identity on `G(n, p)` for products over an edge subset `S`. -/
lemma expect_prod_subset {n : ℕ} (p : ℝ) (S : Finset (PairIdx n)) (a b : PairIdx n → ℝ) :
    (∑ G : PairIdx n → Bool, graphWeight p G * ∏ e ∈ S, if G e then a e else b e) =
      ∏ e ∈ S, (p * a e + (1 - p) * b e) := by
  have hrew : ∀ G : PairIdx n → Bool,
      graphWeight p G * (∏ e ∈ S, if G e then a e else b e) =
      ∏ e : PairIdx n,
        if G e then p * (if e ∈ S then a e else 1) else (1 - p) * (if e ∈ S then b e else 1) := by
    intro G
    unfold graphWeight
    have hpad : (∏ e ∈ S, if G e then a e else b e) =
        ∏ e : PairIdx n, if e ∈ S then (if G e then a e else b e) else 1 := by
      rw [← Finset.prod_filter]
      simp
    rw [hpad, ← Finset.prod_mul_distrib]
    refine Finset.prod_congr rfl fun e _ => ?_
    by_cases he : e ∈ S <;> cases G e <;> simp [he]
  simp_rw [hrew]
  rw [← Fintype.prod_sum (fun e (val : Bool) =>
      if val then p * (if e ∈ S then a e else 1) else (1 - p) * (if e ∈ S then b e else 1))]
  have hfactor : ∀ e : PairIdx n,
      (∑ val : Bool, if val then p * (if e ∈ S then a e else 1) else (1 - p) * (if e ∈ S then b e else 1)) =
      if e ∈ S then p * a e + (1 - p) * b e else 1 := by
    intro e
    simp only [Fintype.sum_bool, ↓reduceIte, Bool.false_eq_true]
    by_cases he : e ∈ S <;> simp [he]
  simp_rw [hfactor]
  rw [← Finset.prod_filter]
  simp

lemma sum_graphWeight_eq_one {n : ℕ} (p : ℝ) :
    (∑ G : PairIdx n → Bool, graphWeight p G) = 1 := by
  simpa using expect_prod_subset (n := n) p ∅ (fun _ => 1) (fun _ => 1)

lemma markov_finite {Ω : Type*} [Fintype Ω] (w f : Ω → ℝ) (hw : ∀ x, 0 ≤ w x)
    (hf : ∀ x, 0 ≤ f x) {t : ℝ} (ht : 0 < t) :
    ∑ x ∈ Finset.univ.filter (fun x => t ≤ f x), w x ≤ (∑ x : Ω, w x * f x) / t := by
  rw [le_div_iff₀ ht, Finset.sum_mul]
  calc ∑ x ∈ Finset.univ.filter (fun x => t ≤ f x), w x * t
      ≤ ∑ x ∈ Finset.univ.filter (fun x => t ≤ f x), w x * f x :=
        Finset.sum_le_sum fun x hx => mul_le_mul_of_nonneg_left (Finset.mem_filter.mp hx).2 (hw x)
    _ ≤ ∑ x : Ω, w x * f x :=
        Finset.sum_le_univ_sum_of_nonneg fun x => mul_nonneg (hw x) (hf x)

lemma union_bound_finite {Ω ι : Type*} [Fintype Ω] [DecidableEq Ω] (w : Ω → ℝ)
    (hw : ∀ x, 0 ≤ w x) (I : Finset ι) (P : ι → Ω → Prop) [∀ i, DecidablePred (P i)] :
    ∑ x ∈ Finset.univ.filter (fun x => ∃ i ∈ I, P i x), w x ≤
      ∑ i ∈ I, ∑ x ∈ Finset.univ.filter (fun x => P i x), w x := by
  classical
  have h1 : ∀ x : Ω, (if ∃ i ∈ I, P i x then w x else 0) ≤
      ∑ i ∈ I, if P i x then w x else 0 := by
    intro x
    split_ifs with hex
    · obtain ⟨i₀, hi₀I, hi₀P⟩ := hex
      calc w x = (if P i₀ x then w x else 0) := by simp [hi₀P]
        _ ≤ ∑ i ∈ I, if P i x then w x else 0 :=
            Finset.single_le_sum (f := fun i => if P i x then w x else 0)
              (fun i _ => by split_ifs <;> [exact hw x; exact le_rfl]) hi₀I
    · exact Finset.sum_nonneg fun i _ => by split_ifs <;> [exact hw x; exact le_rfl]
  calc ∑ x ∈ Finset.univ.filter (fun x => ∃ i ∈ I, P i x), w x
      = ∑ x : Ω, if ∃ i ∈ I, P i x then w x else 0 := by rw [Finset.sum_filter]
    _ ≤ ∑ x : Ω, ∑ i ∈ I, if P i x then w x else 0 := Finset.sum_le_sum fun x _ => h1 x
    _ = ∑ i ∈ I, ∑ x : Ω, if P i x then w x else 0 := Finset.sum_comm
    _ = ∑ i ∈ I, ∑ x ∈ Finset.univ.filter (fun x => P i x), w x := by
        refine Finset.sum_congr rfl fun i _ => (Finset.sum_filter _ _).symm

lemma sum_union_le_nonneg {Ω : Type*} [DecidableEq Ω] {s t : Finset Ω} {w : Ω → ℝ}
    (hw : ∀ x, 0 ≤ w x) : ∑ x ∈ s ∪ t, w x ≤ ∑ x ∈ s, w x + ∑ x ∈ t, w x := by
  have h := Finset.sum_union_inter (s₁ := s) (s₂ := t) (f := w)
  have hnonneg : 0 ≤ ∑ x ∈ s ∩ t, w x := Finset.sum_nonneg fun x _ => hw x
  linarith

/-- Number of ordered triples `(u, v, w)` with `u < v < w` in `Fin n` is `n.choose 3`. -/
abbrev TriIdx (n : ℕ) := { t : Fin n × Fin n × Fin n // t.1 < t.2.1 ∧ t.2.1 < t.2.2 }

lemma card_TriIdx_le (n : ℕ) : (Fintype.card (TriIdx n) : ℝ) ≤ (n : ℝ) ^ 3 / 6 := by
  have h6 : 6 * Fintype.card (TriIdx n) ≤ n ^ 3 := by
    -- Map each `(u, v, w)` with `u < v < w` injectively to 6 distinct triples in `(Fin n)^3`
    let perms : Fin 6 → TriIdx n → Fin n × Fin n × Fin n := fun k t =>
      match k.val with
      | 0 => (t.val.1, t.val.2.1, t.val.2.2)
      | 1 => (t.val.1, t.val.2.2, t.val.2.1)
      | 2 => (t.val.2.1, t.val.1, t.val.2.2)
      | 3 => (t.val.2.1, t.val.2.2, t.val.1)
      | 4 => (t.val.2.2, t.val.1, t.val.2.1)
      | _ => (t.val.2.2, t.val.2.1, t.val.1)
    have hinj : Function.Injective (fun p : Fin 6 × TriIdx n => perms p.1 p.2) := by
      rintro ⟨k₁, ⟨⟨a₁, b₁, c₁⟩, hab₁, hbc₁⟩⟩ ⟨k₂, ⟨⟨a₂, b₂, c₂⟩, hab₂, hbc₂⟩⟩ heq
      dsimp only at hab₁ hbc₁ hab₂ hbc₂
      have hab₁' : a₁.val < b₁.val := hab₁
      have hbc₁' : b₁.val < c₁.val := hbc₁
      have hab₂' : a₂.val < b₂.val := hab₂
      have hbc₂' : b₂.val < c₂.val := hbc₂
      fin_cases k₁ <;> fin_cases k₂ <;>
        simp only [perms, Prod.mk.injEq] at heq <;>
        rcases heq with ⟨h1, h2, h3⟩ <;>
        (try (subst h1; subst h2; subst h3; rfl)) <;>
        (exfalso
         have hv1 := congrArg Fin.val h1
         have hv2 := congrArg Fin.val h2
         have hv3 := congrArg Fin.val h3
         omega)
    have hcard := Fintype.card_le_of_injective _ hinj
    simp only [Fintype.card_prod, Fintype.card_fin] at hcard
    nlinarith
  have h6r : (6 : ℝ) * (Fintype.card (TriIdx n) : ℝ) ≤ (n : ℝ) ^ 3 := by exact_mod_cast h6
  linarith

/-- **Lemma 2.2 (Polynomial Min-Rank on Triangle-Free Graphs):**
For every `n ≥ 40 ^ 5`, there exists a triangle-free graph `H` on `Fin n` with at least one edge
such that `minRank (graphMat H) > n^(1/5) / 40`. -/
theorem lemma2_2_triangleFree_minRank (n : ℕ) (hn : 40 ^ 5 ≤ n) :
    ∃ H : SimpleGraph (Fin n), ∃ (_ : DecidableRel H.Adj),
      TriangleFree H ∧ (∃ u v : Fin n, H.Adj u v) ∧
      (1 / 40 : ℝ) * (n : ℝ) ^ ((1 : ℝ) / 5) < (minRank (graphMat H) : ℝ) := by
  classical
  have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
  let x : ℝ := (n : ℝ) ^ ((1 : ℝ) / 5)
  have hx_ge : (40 : ℝ) ≤ x := by
    have h1 : ((40 : ℝ) ^ (5 : ℝ)) ^ ((1 : ℝ) / 5) = 40 := by
      rw [← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 40)]; norm_num
    rw [← h1]
    apply Real.rpow_le_rpow (by positivity) _ (by norm_num)
    rw [show (5 : ℝ) = ((5 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
    have h40 : ((40 : ℝ) ^ (5 : ℕ)) ≤ (n : ℝ) := by exact_mod_cast hn
    exact h40
  have hx5 : x ^ 5 = (n : ℝ) := by
    rw [← Real.rpow_natCast x 5, ← Real.rpow_mul (le_of_lt hn_pos)]
    norm_num
  have hx_pos : 0 < x := by linarith
  let p : ℝ := x ^ (-3 : ℤ)
  have hp_pos : 0 < p := by positivity
  have hp_eq : p = 1 / x ^ 3 := by simp [p, zpow_neg]
  have hp_lt1 : p < 1 := by
    rw [hp_eq, div_lt_one (by positivity)]
    have hx2 : 1 < x ^ 2 := by nlinarith
    nlinarith
  have hp_le1 : p ≤ 1 := le_of_lt hp_lt1
  let r : ℕ := Nat.floor (x / 40)
  have hr_ge1 : 1 ≤ r := Nat.le_floor (by linarith)
  have hr_le : (r : ℝ) ≤ x / 40 := Nat.floor_le (by linarith)
  have hr_gt : x / 40 < (r : ℝ) + 1 := Nat.lt_floor_add_one (x / 40)
  have h2r_le_n : 2 * (r + 1) ≤ n := by
    have hreal : (2 * (r + 1) : ℝ) ≤ (n : ℝ) := by
      have hr1 : (1 : ℝ) ≤ (r : ℝ) := by exact_mod_cast hr_ge1
      have h1 : (2 * (r + 1) : ℝ) ≤ x / 10 := by linarith
      have hx2 : x ≤ x ^ 2 := by nlinarith
      have hx3 : x ^ 2 ≤ x ^ 3 := by nlinarith
      have hx4 : x ^ 3 ≤ x ^ 4 := by nlinarith
      nlinarith [hx5]
    exact_mod_cast hreal
  -- Triangle count `T(G)` in `G(n, p)`
  let triEdges (t : TriIdx n) : Finset (PairIdx n) :=
    {⟨(t.val.1, t.val.2.1), t.property.1⟩,
     ⟨(t.val.2.1, t.val.2.2), t.property.2⟩,
     ⟨(t.val.1, t.val.2.2), lt_trans t.property.1 t.property.2⟩}
  have htriEdges_card : ∀ t : TriIdx n, (triEdges t).card = 3 := by
    intro ⟨⟨a, b, c⟩, hab, hbc⟩
    dsimp only at hab hbc
    have hab' : a.val < b.val := hab
    have hbc' : b.val < c.val := hbc
    have h1 : (⟨(a, b), hab⟩ : PairIdx n) ≠ ⟨(b, c), hbc⟩ := by
      intro h; have := congrArg (fun e => e.val.1.val) h; dsimp at this; omega
    have h2 : (⟨(a, b), hab⟩ : PairIdx n) ≠ ⟨(a, c), lt_trans hab hbc⟩ := by
      intro h; have := congrArg (fun e => e.val.2.val) h; dsimp at this; omega
    have h3 : (⟨(b, c), hbc⟩ : PairIdx n) ≠ ⟨(a, c), lt_trans hab hbc⟩ := by
      intro h; have := congrArg (fun e => e.val.1.val) h; dsimp at this; omega
    simp [triEdges, h1, h2, h3]
  let isTri (t : TriIdx n) (G : PairIdx n → Bool) : Prop := ∀ e ∈ triEdges t, G e = true
  let Tcount (G : PairIdx n → Bool) : ℕ := (Finset.univ.filter (fun t : TriIdx n => isTri t G)).card
  -- Event 1: `Tcount G ≥ x^6` has probability `≤ 1/6`
  have hET : (∑ G : PairIdx n → Bool, graphWeight p G * (Tcount G : ℝ)) ≤ x ^ 6 / 6 := by
    have hsum : (∑ G : PairIdx n → Bool, graphWeight p G * (Tcount G : ℝ)) =
        ∑ t : TriIdx n, ∑ G : PairIdx n → Bool,
          graphWeight p G * (∏ e ∈ triEdges t, if G e then (1 : ℝ) else 0) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun G _ => ?_
      rw [← Finset.mul_sum]
      congr 1
      have hT : (Tcount G : ℝ) = ∑ t : TriIdx n, if isTri t G then (1 : ℝ) else 0 := by
        dsimp only [Tcount]
        rw [Finset.card_filter, Nat.cast_sum]
        simp
      rw [hT]
      refine Finset.sum_congr rfl fun t _ => ?_
      by_cases ht : isTri t G
      · simp only [ht, ↓reduceIte]
        exact (Finset.prod_eq_one fun e he => by simp [ht e he]).symm
      · simp only [ht, ↓reduceIte]
        have hex : ∃ e ∈ triEdges t, G e = false := by
          unfold isTri at ht; push Not at ht
          obtain ⟨e, he, hne⟩ := ht
          exact ⟨e, he, Bool.eq_false_iff.mpr hne⟩
        obtain ⟨e₀, he₀, hG0⟩ := hex
        exact (Finset.prod_eq_zero he₀ (by simp [hG0])).symm
    rw [hsum]
    have hinner : ∀ t : TriIdx n,
        (∑ G : PairIdx n → Bool, graphWeight p G * (∏ e ∈ triEdges t, if G e then (1 : ℝ) else 0)) =
        p ^ 3 := by
      intro t
      rw [expect_prod_subset]
      simp [htriEdges_card t]
    simp_rw [hinner]
    simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    have hcard := card_TriIdx_le n
    have hp3 : (n : ℝ) ^ 3 / 6 * p ^ 3 = x ^ 6 / 6 := by
      rw [← hx5, hp_eq]; field_simp
    rw [← hp3]
    exact mul_le_mul_of_nonneg_right hcard (by positivity)
  have hProbT : ∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool => x ^ 6 ≤ (Tcount G : ℝ)),
      graphWeight p G ≤ 1 / 6 := by
    have hm := markov_finite (graphWeight p) (fun G => (Tcount G : ℝ))
      (graphWeight_nonneg (le_of_lt hp_pos) hp_le1) (fun _ => Nat.cast_nonneg _) (by positivity : 0 < x ^ 6)
    have hdiv : (∑ G, graphWeight p G * (Tcount G : ℝ)) / x ^ 6 ≤ 1 / 6 := by
      rw [div_le_iff₀ (by positivity)]
      linarith
    exact le_trans hm hdiv
  -- Event 2: `∃ M` zero-diagonal rank `≤ r` with `|E(G) ∩ Z(M)| ≤ x^6` has probability `< 1/6`
  let MatSet := Finset.univ.filter (fun M : Matrix (Fin n) (Fin n) (ZMod 2) =>
    (∀ u, M u u = 0) ∧ M.rank ≤ r)
  let Xmat (M : Matrix (Fin n) (Fin n) (ZMod 2)) (G : PairIdx n → Bool) : ℕ :=
    ((Zset M).filter (fun e => G e = true)).card
  have hln2 : Real.log 2 < 7 / 10 := by linarith [Real.log_two_lt_d9]
  have hexp1 : (27 / 10 : ℝ) < Real.exp 1 := by linarith [Real.exp_one_gt_d9]
  have hProbM_each : ∀ M ∈ MatSet,
      ∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool => (Xmat M G : ℝ) ≤ x ^ 6),
        graphWeight p G ≤ Real.exp (-(3 / 4) * x ^ 6) := by
    intro M hM
    have hMspec := (Finset.mem_filter.mp hM).2
    have hZ_nat := Zset_card_lower_bound M hMspec.1 hMspec.2 h2r_le_n
    have hZ_real : 5 * x ^ 9 ≤ ((Zset M).card : ℝ) := by
      have h1 : (n : ℝ) ^ 2 ≤ 4 * ((r : ℝ) + 1) * ((Zset M).card : ℝ) := by exact_mod_cast hZ_nat
      have hr1 : (r : ℝ) + 1 ≤ x / 20 := by
        have : (1 : ℝ) ≤ (r : ℝ) := by exact_mod_cast hr_ge1
        linarith
      have h2 : 4 * ((r : ℝ) + 1) * ((Zset M).card : ℝ) ≤ (x / 5) * ((Zset M).card : ℝ) := by
        nlinarith [Nat.cast_nonneg (α := ℝ) (Zset M).card]
      have h3 : (n : ℝ) ^ 2 = x ^ 10 := by rw [← hx5]; ring
      nlinarith
    set μM : ℝ := ((Zset M).card : ℝ) * p
    have hμM : 5 * x ^ 6 ≤ μM := by
      have : 5 * x ^ 9 * p = 5 * x ^ 6 := by rw [hp_eq]; field_simp
      rw [← this]
      exact mul_le_mul_of_nonneg_right hZ_real (le_of_lt hp_pos)
    -- Markov on `2^(-X_M)`: `X_M ≤ x^6 → 2^(-μM/2) ≤ 2^(-X_M)`
    have hsub_ev : Finset.univ.filter (fun G : PairIdx n → Bool => (Xmat M G : ℝ) ≤ x ^ 6) ⊆
        Finset.univ.filter (fun G : PairIdx n → Bool =>
          (2 : ℝ) ^ (-(μM / 2)) ≤ (2 : ℝ) ^ (-(Xmat M G : ℝ))) := by
      intro G hG
      refine Finset.mem_filter.mpr ⟨Finset.mem_univ G, ?_⟩
      have hle : (Xmat M G : ℝ) ≤ x ^ 6 := (Finset.mem_filter.mp hG).2
      apply Real.rpow_le_rpow_of_exponent_le (by norm_num : (1 : ℝ) ≤ 2)
      linarith
    have hmark := markov_finite (graphWeight p) (fun G => (2 : ℝ) ^ (-(Xmat M G : ℝ)))
      (graphWeight_nonneg (le_of_lt hp_pos) hp_le1) (fun _ => by positivity) (by positivity : 0 < (2 : ℝ) ^ (-(μM / 2)))
    have hMGF : (∑ G : PairIdx n → Bool, graphWeight p G * (2 : ℝ) ^ (-(Xmat M G : ℝ))) =
        (1 - p / 2) ^ (Zset M).card := by
      have hprod : ∀ G : PairIdx n → Bool,
          (2 : ℝ) ^ (-(Xmat M G : ℝ)) = ∏ e ∈ Zset M, if G e then (1 / 2 : ℝ) else 1 := by
        intro G
        have h1 : (∏ e ∈ Zset M, if G e then (1 / 2 : ℝ) else 1) = (1 / 2 : ℝ) ^ Xmat M G := by
          rw [← Finset.prod_filter]
          simp [Xmat]
        rw [h1, one_div, inv_pow, ← Real.rpow_natCast, Real.rpow_neg (by norm_num)]
      simp_rw [hprod]
      rw [expect_prod_subset]
      have hfac : p * (1 / 2 : ℝ) + (1 - p) * 1 = 1 - p / 2 := by ring
      simp only [hfac, Finset.prod_const]
    have hexp_bd : (1 - p / 2) ^ (Zset M).card / (2 : ℝ) ^ (-(μM / 2)) ≤
        Real.exp (-(3 / 4) * x ^ 6) := by
      have h1 : 1 - p / 2 ≤ Real.exp (-p / 2) := by
        have := Real.add_one_le_exp (-p / 2); linarith
      have h2 : (1 - p / 2) ^ (Zset M).card ≤ Real.exp (-(μM / 2)) := by
        calc (1 - p / 2) ^ (Zset M).card
            ≤ (Real.exp (-p / 2)) ^ (Zset M).card :=
              pow_le_pow_left₀ (by linarith) h1 _
          _ = Real.exp (((Zset M).card : ℝ) * (-p / 2)) := by rw [← Real.exp_nat_mul]
          _ = Real.exp (-(μM / 2)) := by congr 1; simp [μM]; ring
      have h3 : (2 : ℝ) ^ (-(μM / 2)) = Real.exp (-(Real.log 2 * (μM / 2))) := by
        rw [Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 2)]; congr 1; ring
      rw [h3, div_le_iff₀ (Real.exp_pos _), ← Real.exp_add]
      refine le_trans h2 (Real.exp_le_exp.mpr ?_)
      have hμ_pos : 0 < μM / 2 := by
        have hx6pos : 0 < x ^ 6 := by positivity
        linarith only [hμM, hx6pos]
      have hmul : Real.log 2 * (μM / 2) < (7 / 10) * (μM / 2) :=
        mul_lt_mul_of_pos_right hln2 hμ_pos
      linarith only [hμM, hmul]
    calc ∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool => (Xmat M G : ℝ) ≤ x ^ 6), graphWeight p G
        ≤ ∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool =>
            (2 : ℝ) ^ (-(μM / 2)) ≤ (2 : ℝ) ^ (-(Xmat M G : ℝ))), graphWeight p G :=
          Finset.sum_le_sum_of_subset_of_nonneg hsub_ev (fun G _ _ => graphWeight_nonneg (le_of_lt hp_pos) hp_le1 G)
      _ ≤ (∑ G, graphWeight p G * (2 : ℝ) ^ (-(Xmat M G : ℝ))) / (2 : ℝ) ^ (-(μM / 2)) := hmark
      _ = (1 - p / 2) ^ (Zset M).card / (2 : ℝ) ^ (-(μM / 2)) := by rw [hMGF]
      _ ≤ Real.exp (-(3 / 4) * x ^ 6) := hexp_bd
  have hProbM : ∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool =>
      ∃ M ∈ MatSet, (Xmat M G : ℝ) ≤ x ^ 6), graphWeight p G < 1 / 6 := by
    have hub := union_bound_finite (graphWeight p) (graphWeight_nonneg (le_of_lt hp_pos) hp_le1)
      MatSet (fun M G => (Xmat M G : ℝ) ≤ x ^ 6)
    have hsum_le : (∑ M ∈ MatSet, ∑ G ∈ Finset.univ.filter (fun G => (Xmat M G : ℝ) ≤ x ^ 6),
        graphWeight p G) ≤ (MatSet.card : ℝ) * Real.exp (-(3 / 4) * x ^ 6) := by
      calc _ ≤ ∑ _M ∈ MatSet, Real.exp (-(3 / 4) * x ^ 6) := Finset.sum_le_sum hProbM_each
        _ = (MatSet.card : ℝ) * Real.exp (-(3 / 4) * x ^ 6) := by simp
    have hMat_card : (MatSet.card : ℝ) ≤ Real.exp ((7 / 200) * x ^ 6) := by
      have h1 : MatSet.card ≤ 2 ^ (2 * n * r) := by
        refine le_trans (Finset.card_le_card ?_) (card_rank_le_matrices n r)
        intro M hM; exact Finset.mem_filter.mpr ⟨Finset.mem_univ M, (Finset.mem_filter.mp hM).2.2⟩
      have h2 : (MatSet.card : ℝ) ≤ (2 : ℝ) ^ ((2 * n * r : ℕ) : ℝ) := by
        rw [Real.rpow_natCast]; exact_mod_cast h1
      rw [Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 2)] at h2
      refine le_trans h2 (Real.exp_le_exp.mpr ?_)
      have hnr : ((2 * n * r : ℕ) : ℝ) ≤ (1 / 20) * x ^ 6 := by
        push_cast; rw [← hx5]; nlinarith
      nlinarith [Real.log_pos (by norm_num : (1 : ℝ) < 2)]
    have hprod_lt : (MatSet.card : ℝ) * Real.exp (-(3 / 4) * x ^ 6) < 1 / 6 := by
      calc (MatSet.card : ℝ) * Real.exp (-(3 / 4) * x ^ 6)
          ≤ Real.exp ((7 / 200) * x ^ 6) * Real.exp (-(3 / 4) * x ^ 6) :=
            mul_le_mul_of_nonneg_right hMat_card (le_of_lt (Real.exp_pos _))
        _ = Real.exp (-(143 / 200) * x ^ 6) := by rw [← Real.exp_add]; congr 1; ring
        _ ≤ Real.exp (-2) := by
            apply Real.exp_le_exp.mpr
            have hx6 : (40 : ℝ) ^ 6 ≤ x ^ 6 := pow_le_pow_left₀ (by norm_num) hx_ge 6
            linarith only [hx6]
        _ < 1 / 6 := by
            rw [Real.exp_neg, inv_lt_comm₀ (Real.exp_pos 2) (by norm_num : (0 : ℝ) < 1 / 6)]
            have he2 : Real.exp 2 = Real.exp 1 * Real.exp 1 := by
              rw [← Real.exp_add]; norm_num
            rw [he2]
            have h6 : (6 : ℝ) < Real.exp 1 * Real.exp 1 := by nlinarith only [hexp1]
            linarith only [h6]
    exact lt_of_le_of_lt (le_trans hub hsum_le) hprod_lt
  -- Conclude existence of good `G₀`
  have hex_good : ∃ G₀ : PairIdx n → Bool,
      (Tcount G₀ : ℝ) < x ^ 6 ∧ ∀ M ∈ MatSet, x ^ 6 < (Xmat M G₀ : ℝ) := by
    by_contra hall
    push Not at hall
    have h1 : (1 : ℝ) ≤ (∑ G ∈ Finset.univ.filter (fun G => x ^ 6 ≤ (Tcount G : ℝ)), graphWeight p G) +
        ∑ G ∈ Finset.univ.filter (fun G => ∃ M ∈ MatSet, (Xmat M G : ℝ) ≤ x ^ 6), graphWeight p G := by
      rw [← sum_graphWeight_eq_one (n := n) p, Finset.sum_filter, Finset.sum_filter, ← Finset.sum_add_distrib]
      refine Finset.sum_le_sum fun G _ => ?_
      have hnn := graphWeight_nonneg (le_of_lt hp_pos) hp_le1 G
      split_ifs with h1 h2 h2
      · linarith
      · linarith
      · linarith
      · exact (h2 (hall G (lt_of_not_ge h1))).elim
    linarith
  obtain ⟨G₀, hT_lt, hX_gt⟩ := hex_good
  -- Delete one edge from each triangle of `G₀`: keep edges not chosen as deleted
  let delEdges : Finset (PairIdx n) :=
    (Finset.univ.filter (fun t : TriIdx n => isTri t G₀)).image
      (fun t => ⟨(t.val.1, t.val.2.1), t.property.1⟩)
  have hdel_card : delEdges.card ≤ Tcount G₀ := Finset.card_image_le
  let G : PairIdx n → Bool := fun e => G₀ e && !decide (e ∈ delEdges)
  let H : SimpleGraph (Fin n) := toSimpleGraph G
  refine ⟨H, inferInstance, ?_, ?_, ?_⟩
  · -- `H` is triangle-free
    intro u v w huv hvw huw
    -- Sort `{u, v, w}` into `a < b < c`
    have hsort : ∃ t : TriIdx n,
        G ⟨(t.val.1, t.val.2.1), t.property.1⟩ = true ∧
        G ⟨(t.val.2.1, t.val.2.2), t.property.2⟩ = true ∧
        G ⟨(t.val.1, t.val.2.2), lt_trans t.property.1 t.property.2⟩ = true := by
      have hadj_lt : ∀ a b : Fin n, (h : a < b) → H.Adj a b → G ⟨(a, b), h⟩ = true := by
        intro a b h hab; simpa [H, toSimpleGraph, h] using hab
      have h12 := H.ne_of_adj huv; have h23 := H.ne_of_adj hvw; have h13 := H.ne_of_adj huw
      rcases lt_or_gt_of_ne h12 with h1 | h1 <;>
      rcases lt_or_gt_of_ne h23 with h2 | h2 <;>
      rcases lt_or_gt_of_ne h13 with h3 | h3
      · exact ⟨⟨(u, v, w), h1, h2⟩, hadj_lt _ _ h1 huv, hadj_lt _ _ h2 hvw, hadj_lt _ _ (lt_trans h1 h2) huw⟩
      · exact (lt_asymm (lt_trans h1 h2) h3).elim
      · exact ⟨⟨(u, w, v), h3, h2⟩, hadj_lt _ _ h3 huw, hadj_lt _ _ h2 hvw.symm, hadj_lt _ _ (lt_trans h3 h2) huv⟩
      · exact ⟨⟨(w, u, v), h3, h1⟩, hadj_lt _ _ h3 huw.symm, hadj_lt _ _ h1 huv, hadj_lt _ _ (lt_trans h3 h1) hvw.symm⟩
      · exact ⟨⟨(v, u, w), h1, h3⟩, hadj_lt _ _ h1 huv.symm, hadj_lt _ _ h3 huw, hadj_lt _ _ (lt_trans h1 h3) hvw⟩
      · exact ⟨⟨(v, w, u), h2, h3⟩, hadj_lt _ _ h2 hvw, hadj_lt _ _ h3 huw.symm, hadj_lt _ _ (lt_trans h2 h3) huv.symm⟩
      · exact (lt_asymm (lt_trans h2 h1) h3).elim
      · exact ⟨⟨(w, v, u), h2, h1⟩, hadj_lt _ _ h2 hvw.symm, hadj_lt _ _ h1 huv.symm, hadj_lt _ _ (lt_trans h2 h1) huw.symm⟩
    obtain ⟨t, hG1, hG2, hG3⟩ := hsort
    have hG0_of_G : ∀ e, G e = true → G₀ e = true ∧ e ∉ delEdges := fun e he => by
      simp [G] at he; exact he
    have ht0 : isTri t G₀ := by
      intro e he
      simp only [triEdges, Finset.mem_insert, Finset.mem_singleton] at he
      rcases he with rfl | rfl | rfl
      · exact (hG0_of_G _ hG1).1
      · exact (hG0_of_G _ hG2).1
      · exact (hG0_of_G _ hG3).1
    have hdel : (⟨(t.val.1, t.val.2.1), t.property.1⟩ : PairIdx n) ∈ delEdges :=
      Finset.mem_image.mpr ⟨t, Finset.mem_filter.mpr ⟨Finset.mem_univ t, ht0⟩, rfl⟩
    exact (hG0_of_G _ hG1).2 hdel
  · -- `H` has at least one edge (using `M = 0 ∈ MatSet`)
    have h0mem : (0 : Matrix (Fin n) (Fin n) (ZMod 2)) ∈ MatSet := by
      refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ => rfl, ?_⟩
      simp [Matrix.rank_zero]
    have hX0 := hX_gt 0 h0mem
    have hdiff : ((Zset (0 : Matrix (Fin n) (Fin n) (ZMod 2))).filter (fun e => G e = true)).card > 0 := by
      have hsub : ((Zset (0 : Matrix (Fin n) (Fin n) (ZMod 2))).filter (fun e => G₀ e = true)) \ delEdges ⊆
          (Zset (0 : Matrix (Fin n) (Fin n) (ZMod 2))).filter (fun e => G e = true) := by
        intro e he
        have hs := Finset.mem_sdiff.mp he
        have hf := Finset.mem_filter.mp hs.1
        exact Finset.mem_filter.mpr ⟨hf.1, by simp [G, hf.2, hs.2]⟩
      have hcard_le := Finset.card_le_card hsub
      have hsdiff := Finset.le_card_sdiff delEdges
        ((Zset (0 : Matrix (Fin n) (Fin n) (ZMod 2))).filter (fun e => G₀ e = true))
      have hlt_nat : Tcount G₀ < Xmat 0 G₀ := by
        have : (Tcount G₀ : ℝ) < (Xmat 0 G₀ : ℝ) := lt_trans hT_lt hX0
        exact_mod_cast this
      dsimp only [Xmat] at hlt_nat
      omega
    obtain ⟨e, he⟩ := Finset.card_pos.mp hdiff
    have hGe : G e = true := (Finset.mem_filter.mp he).2
    exact ⟨e.val.1, e.val.2, by simp [H, toSimpleGraph, e.property, hGe]⟩
  · -- `minRank (graphMat H) ≥ r + 1 > x / 40`
    have hmr_ge : r + 1 ≤ minRank (graphMat H) := by
      apply le_minRank
      intro M hM
      by_contra hlt
      have hrk : M.rank ≤ r := by omega
      have hdiag : ∀ u, M u u = 0 := fun u => hM u u 0 (by simp [graphMat])
      have hMmem : M ∈ MatSet := Finset.mem_filter.mpr ⟨Finset.mem_univ M, hdiag, hrk⟩
      have hXM := hX_gt M hMmem
      have hlt_nat : Tcount G₀ < Xmat M G₀ := by
        have : (Tcount G₀ : ℝ) < (Xmat M G₀ : ℝ) := lt_trans hT_lt hXM
        exact_mod_cast this
      have hpos : 0 < ((Zset M).filter (fun e => G e = true)).card := by
        have hsub : ((Zset M).filter (fun e => G₀ e = true)) \ delEdges ⊆
            (Zset M).filter (fun e => G e = true) := by
          intro e he
          have hs := Finset.mem_sdiff.mp he
          have hf := Finset.mem_filter.mp hs.1
          exact Finset.mem_filter.mpr ⟨hf.1, by simp [G, hf.2, hs.2]⟩
        have h1 := Finset.card_le_card hsub
        have h2 := Finset.le_card_sdiff delEdges ((Zset M).filter (fun e => G₀ e = true))
        dsimp only [Xmat] at hlt_nat
        omega
      obtain ⟨e, he⟩ := Finset.card_pos.mp hpos
      have heZ : ¬ (E1Graph M).Adj e.val.1 e.val.2 := (Finset.mem_filter.mp (Finset.mem_filter.mp he).1).2
      have hGe : G e = true := (Finset.mem_filter.mp he).2
      have hadj : H.Adj e.val.1 e.val.2 := by simp [H, toSimpleGraph, e.property, hGe]
      have hne : e.val.1 ≠ e.val.2 := ne_of_lt e.property
      have h1 : M e.val.1 e.val.2 = 1 := hM _ _ 1 (by simp [graphMat, hne, hadj])
      have h2 : M e.val.2 e.val.1 = 1 := hM _ _ 1 (by simp [graphMat, hne.symm, hadj.symm])
      exact heZ ⟨hne, h1, h2⟩
    have hreal : ((r + 1 : ℕ) : ℝ) ≤ (minRank (graphMat H) : ℝ) := by exact_mod_cast hmr_ge
    push_cast at hreal
    linarith

/-- **Theorem 2 (Complete Negative Settlement of Problem 9.4):**
For every `n ≥ 40^5`, there exists `A_n` with `cl(G_{A_n}) = 4` and `mr(A_n) > n^(1/5)/40`.
Consequently, for every `R ≥ 1`, there exists `A` with `mr(A) ≥ R` and `cl(G_A) = 4`. -/
theorem theorem2_problem_9_4 :
    (∀ n : ℕ, 40 ^ 5 ≤ n →
      ∃ A : PartMat (ZMod 2) n n,
        cayleyCliqueNum A = 4 ∧ (1 / 40 : ℝ) * (n : ℝ) ^ ((1 : ℝ) / 5) < (minRank A : ℝ)) ∧
    (∀ R : ℕ, 1 ≤ R →
      ∃ (n : ℕ) (A : PartMat (ZMod 2) n n), R ≤ minRank A ∧ cayleyCliqueNum A = 4) := by
  constructor
  · intro n hn
    obtain ⟨H, inst, htf, hedge, hmr⟩ := lemma2_2_triangleFree_minRank n hn
    exact ⟨graphMat H, lemma2_1_triangleFree_clique4 H htf hedge, hmr⟩
  · intro R hR
    let n := (40 * R) ^ 5
    have hn : 40 ^ 5 ≤ n := Nat.pow_le_pow_left (by omega) 5
    obtain ⟨H, inst, htf, hedge, hmr⟩ := lemma2_2_triangleFree_minRank n hn
    refine ⟨n, graphMat H, ?_, lemma2_1_triangleFree_clique4 H htf hedge⟩
    have hpow : (n : ℝ) ^ ((1 : ℝ) / 5) = (40 * R : ℝ) := by
      have : (n : ℝ) = ((40 * R : ℝ) ^ (5 : ℝ)) := by
        rw [show (5 : ℝ) = ((5 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
        simp only [n, Nat.cast_pow, Nat.cast_mul, Nat.cast_ofNat]
      rw [this, ← Real.rpow_mul (by positivity)]; norm_num
    rw [hpow] at hmr
    have hlt : (R : ℝ) < (minRank (graphMat H) : ℝ) := by linarith
    have hlt_nat : R < minRank (graphMat H) := by exact_mod_cast hlt
    omega

/-! ## Section 4: Lemmas 3.1–3.2 & Theorem 3 (Problem 9.3) -/

/-- Clique number `ω(H)` of a simple graph `H` on `Fin n`. -/
def cliqueNum {n : ℕ} (H : SimpleGraph (Fin n)) [DecidableRel H.Adj] : ℕ :=
  (Finset.univ.filter (fun Q : Finset (Fin n) =>
    ∀ u ∈ Q, ∀ v ∈ Q, u ≠ v → H.Adj u v)).sup Finset.card

/-- **Lemma 3.1 (Row and Column Min-Rank of `A(H)`):**
`mrCol (A(H)) = mrRow (A(H)) ≤ ω(H)`, with equality `= 2` when `H` is triangle-free with an edge. -/
theorem lemma3_1_graphMat_mr {n : ℕ} (H : SimpleGraph (Fin n)) [DecidableRel H.Adj] :
    mrCol (graphMat H) = mrRow (graphMat H) ∧
    mrCol (graphMat H) ≤ cliqueNum H ∧
    (TriangleFree H → (∃ u v : Fin n, H.Adj u v) →
      mrCol (graphMat H) = 2 ∧ mrRow (graphMat H) = 2) := by
  have hsym : (fun j i => graphMat H i j) = graphMat H := by
    funext j i
    by_cases h : i = j
    · subst h; simp [graphMat]
    · simp [graphMat, h, Ne.symm h, H.adj_comm]
  have heq : mrCol (graphMat H) = mrRow (graphMat H) := by
    rw [mrRow_eq_mrCol_transpose, hsym]
  have hle : mrCol (graphMat H) ≤ cliqueNum H := by
    apply mrCol_le_of_forall_not_colsIndep
    intro J hJ
    -- Every independent column set `J` must be a clique in `H`
    have hcl : ∀ u ∈ J, ∀ v ∈ J, u ≠ v → H.Adj u v := by
      intro u hu v hv huv
      by_contra hna
      -- Complete columns `u` and `v` identically
      let M : Matrix (Fin n) (Fin n) (ZMod 2) := fun w j =>
        if w = j then 0
        else if (w = u ∧ j = v) ∨ (w = v ∧ j = u) then 0
        else 1
      have hM : IsCompletion (graphMat H) M := by
        intro w j val hA
        by_cases hwj : w = j
        · subst hwj; simp [graphMat] at hA; subst hA; simp [M]
        · by_cases hadj : H.Adj w j
          · simp [graphMat, hwj, hadj] at hA; subst hA
            have hne1 : ¬ (w = u ∧ j = v) := fun ⟨h1, h2⟩ => hna (h1 ▸ h2 ▸ hadj)
            have hne2 : ¬ (w = v ∧ j = u) := fun ⟨h1, h2⟩ => hna ((h1 ▸ h2 ▸ hadj).symm)
            simp [M, hwj, hne1, hne2]
          · simp [graphMat, hwj, hadj] at hA
      have hsame : Mᵀ u = Mᵀ v := by
        funext w
        change M w u = M w v
        by_cases hwu : w = u
        · subst hwu; simp [M, huv]
        · by_cases hwv : w = v
          · subst hwv; simp [M, huv.symm]
          · simp [M, hwu, hwv]
      have hind := Fintype.linearIndependent_iff.mp (hJ M hM)
      let c : J → ZMod 2 := fun j => if j.val = u ∨ j.val = v then 1 else 0
      have hsum : ∑ j : J, c j • Mᵀ j.val = 0 := by
        have hsub : {⟨u, hu⟩, ⟨v, hv⟩} ⊆ (Finset.univ : Finset J) := Finset.subset_univ _
        rw [← Finset.sum_subset hsub]
        · have hneJ : (⟨u, hu⟩ : J) ≠ ⟨v, hv⟩ := fun h => huv (congrArg Subtype.val h)
          rw [Finset.sum_pair hneJ]
          simp only [c, true_or, or_true, ↓reduceIte, one_smul, hsame]
          funext w; exact zmod2_add_self _
        · intro j _ hj
          have h1 : j.val ≠ u := fun h => hj (Finset.mem_insert.mpr (Or.inl (Subtype.ext h)))
          have h2 : j.val ≠ v := fun h => hj (Finset.mem_insert_of_mem (Finset.mem_singleton.mpr (Subtype.ext h)))
          simp [c, h1, h2]
      have h0 := hind c hsum ⟨u, hu⟩
      simp [c] at h0
    exact Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ J, hcl⟩)
  refine ⟨heq, hle, ?_⟩
  intro htf ⟨u, v, huv⟩
  have hcl_le2 : cliqueNum H ≤ 2 := by
    unfold cliqueNum
    apply Finset.sup_le
    intro Q hQ
    have hcl := (Finset.mem_filter.mp hQ).2
    by_contra hgt
    have h3 : 3 ≤ Q.card := by omega
    obtain ⟨a, ha⟩ := Finset.card_pos.mp (by omega : 0 < Q.card)
    have h2 : 2 ≤ (Q.erase a).card := by rw [Finset.card_erase_of_mem ha]; omega
    obtain ⟨b, hb'⟩ := Finset.card_pos.mp (by omega : 0 < (Q.erase a).card)
    have h1 : 1 ≤ ((Q.erase a).erase b).card := by rw [Finset.card_erase_of_mem hb']; omega
    obtain ⟨c, hc''⟩ := Finset.card_pos.mp (by omega : 0 < ((Q.erase a).erase b).card)
    have hb := Finset.mem_of_mem_erase hb'
    have hc' := Finset.mem_of_mem_erase hc''
    have hc := Finset.mem_of_mem_erase hc'
    exact htf a b c (hcl a ha b hb (Finset.mem_erase.mp hb').1.symm)
      (hcl b hb c hc (Finset.mem_erase.mp hc'').1.symm)
      (hcl a ha c hc (Finset.mem_erase.mp hc').1.symm)
  have hge2 : 2 ≤ mrCol (graphMat H) := by
    have hne : u ≠ v := H.ne_of_adj huv
    have hind : ColsIndep (graphMat H) {u, v} := by
      intro M hM
      rw [Fintype.linearIndependent_iff]
      intro c hsum
      have huu : M u u = 0 := hM u u 0 (by simp [graphMat])
      have hvv : M v v = 0 := hM v v 0 (by simp [graphMat])
      have huv1 : M u v = 1 := hM u v 1 (by simp [graphMat, hne, huv])
      have hvu1 : M v u = 1 := hM v u 1 (by simp [graphMat, hne.symm, huv.symm])
      have hpair : ∀ x : Fin n,
          c ⟨u, Finset.mem_insert_self _ _⟩ * M x u +
          c ⟨v, Finset.mem_insert_of_mem (Finset.mem_singleton_self _)⟩ * M x v = 0 := by
        intro x
        have hx := congrFun hsum x
        simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul,
          Matrix.transpose_apply] at hx
        have huniv : (Finset.univ : Finset ({w // w ∈ ({u, v} : Finset (Fin n))})) =
            {⟨u, Finset.mem_insert_self _ _⟩, ⟨v, Finset.mem_insert_of_mem (Finset.mem_singleton_self _)⟩} := by
          ext ⟨w, hw⟩; simp only [Finset.mem_univ, Finset.mem_insert, Finset.mem_singleton,
            Subtype.mk.injEq, true_iff]
          exact Finset.mem_insert.mp hw |>.imp id Finset.mem_singleton.mp
        have hne' : (⟨u, Finset.mem_insert_self _ _⟩ : {w // w ∈ ({u, v} : Finset (Fin n))}) ≠
            ⟨v, Finset.mem_insert_of_mem (Finset.mem_singleton_self _)⟩ := fun h => hne (congrArg Subtype.val h)
        rw [huniv, Finset.sum_pair hne'] at hx
        exact hx
      have hcv : c ⟨v, Finset.mem_insert_of_mem (Finset.mem_singleton_self _)⟩ = 0 := by
        have := hpair u; rw [huu, huv1] at this; simpa using this
      have hcu : c ⟨u, Finset.mem_insert_self _ _⟩ = 0 := by
        have := hpair v; rw [hvv, hvu1] at this; simpa using this
      intro ⟨w, hw⟩
      rcases Finset.mem_insert.mp hw with rfl | hw'
      · exact hcu
      · rcases Finset.mem_singleton.mp hw' with rfl; exact hcv
    have hle' := mrCol_ge_of_colsIndep hind
    rwa [Finset.card_pair hne] at hle'
  omega

/-- **Lemma 3.2(1) (Universal `n / 2` Gap Ceiling):**
If `mrCol A ≤ 1`, then `minRank A ≤ 1`. Consequently, whenever `minRank A ≥ 2`,
`max (mrCol A) (mrRow A) ≥ 2` and `minRank A / max (mrCol A) (mrRow A) ≤ n / 2`. -/
theorem lemma3_2_upper_bound {m n : ℕ} (A : PartMat (ZMod 2) m n) :
    (mrCol A ≤ 1 → minRank A ≤ 1) ∧
    (2 ≤ minRank A →
      2 ≤ max (mrCol A) (mrRow A) ∧
      (minRank A : ℝ) / (max (mrCol A) (mrRow A) : ℝ) ≤ (n : ℝ) / 2) := by
  have hcol1 : mrCol A ≤ 1 → minRank A ≤ 1 := by
    intro hle1
    let C1 : Finset (Fin n) := Finset.univ.filter (fun j => ∃ i : Fin m, A i j = some 1)
    -- No row can have both a `0` and a `1` inside `C1`
    have hno_mixed : ∀ i : Fin m, ∀ u ∈ C1, ∀ v ∈ C1, ¬ (A i u = some 1 ∧ A i v = some 0) := by
      rintro i u hu v hv ⟨hau, hav⟩
      have huv : u ≠ v := fun h => by
        rw [h, hav] at hau
        exact zero_ne_one (Option.some.inj hau)
      have hu1 := (Finset.mem_filter.mp hu).2
      have hv1 := (Finset.mem_filter.mp hv).2
      have hind : ColsIndep A {u, v} := by
        intro M hM
        rw [Fintype.linearIndependent_iff]
        intro c hsum
        have hpair : ∀ r : Fin m,
            c ⟨u, Finset.mem_insert_self _ _⟩ * M r u +
            c ⟨v, Finset.mem_insert_of_mem (Finset.mem_singleton_self _)⟩ * M r v = 0 := by
          intro r
          have hr := congrFun hsum r
          simp only [Finset.sum_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul,
            Matrix.transpose_apply] at hr
          have huniv : (Finset.univ : Finset ({w // w ∈ ({u, v} : Finset (Fin n))})) =
              {⟨u, Finset.mem_insert_self _ _⟩, ⟨v, Finset.mem_insert_of_mem (Finset.mem_singleton_self _)⟩} := by
            ext ⟨w, hw⟩; simp only [Finset.mem_univ, Finset.mem_insert, Finset.mem_singleton,
              Subtype.mk.injEq, true_iff]
            exact Finset.mem_insert.mp hw |>.imp id Finset.mem_singleton.mp
          have hne' : (⟨u, Finset.mem_insert_self _ _⟩ : {w // w ∈ ({u, v} : Finset (Fin n))}) ≠
              ⟨v, Finset.mem_insert_of_mem (Finset.mem_singleton_self _)⟩ := fun h => huv (congrArg Subtype.val h)
          rw [huniv, Finset.sum_pair hne'] at hr
          exact hr
        have hcu : c ⟨u, Finset.mem_insert_self _ _⟩ = 0 := by
          have := hpair i; rw [hM i u 1 hau, hM i v 0 hav] at this; simpa using this
        have hcv : c ⟨v, Finset.mem_insert_of_mem (Finset.mem_singleton_self _)⟩ = 0 := by
          obtain ⟨iv, hiv⟩ := hv1
          have := hpair iv; rw [hcu, zero_mul, zero_add, hM iv v 1 hiv, mul_one] at this; exact this
        intro ⟨w, hw⟩
        rcases Finset.mem_insert.mp hw with rfl | hw'
        · exact hcu
        · rcases Finset.mem_singleton.mp hw' with rfl; exact hcv
      have h2 := mrCol_ge_of_colsIndep hind
      rw [Finset.card_pair huv] at h2
      omega
    -- Construct rank-≤ 1 completion `M`: every row is either `0` or `1_{C1}`
    classical
    let M : Matrix (Fin m) (Fin n) (ZMod 2) := fun i j =>
      if (∃ u ∈ C1, A i u = some 1) ∧ j ∈ C1 then 1 else 0
    have hM : IsCompletion A M := by
      intro i j val hA
      rcases zmod2_eq_zero_or_one val with rfl | rfl
      · simp only [M]
        split_ifs with h
        · exfalso; obtain ⟨⟨u, hu, hau⟩, hj⟩ := h
          exact hno_mixed i u hu j hj ⟨hau, hA⟩
        · rfl
      · have hjC1 : j ∈ C1 := Finset.mem_filter.mpr ⟨Finset.mem_univ j, i, hA⟩
        simp only [M, hjC1, and_true]
        have hex : ∃ u ∈ C1, A i u = some 1 := ⟨j, hjC1, hA⟩
        simp [hex]
    have hrk : M.rank ≤ 1 := by
      rw [Matrix.rank_eq_finrank_span_row]
      let v1 : Unit → Fin n → ZMod 2 := fun _ j => if j ∈ C1 then 1 else 0
      have hle : Submodule.span (ZMod 2) (Set.range M.row) ≤
          Submodule.span (ZMod 2) (Set.range v1) := by
        rw [Submodule.span_le]
        rintro _ ⟨i, rfl⟩
        by_cases hex : ∃ u ∈ C1, A i u = some 1
        · refine Submodule.subset_span ⟨(), ?_⟩
          funext j; change (if j ∈ C1 then (1 : ZMod 2) else 0) = M i j; simp [M, hex]
        · have h0 : M.row i = 0 := by funext j; change M i j = 0; simp [M, hex]
          rw [h0]; exact Submodule.zero_mem _
      have hcard := finrank_range_le_card (R := ZMod 2) v1
      dsimp [Set.finrank] at hcard
      exact le_trans (Submodule.finrank_mono hle) hcard
    exact le_trans (minRank_le hM) hrk
  refine ⟨hcol1, ?_⟩
  intro hge2
  have hcol_ge2 : 2 ≤ mrCol A := by
    by_contra hlt; exact absurd (hcol1 (by omega)) (by omega)
  have hmax : 2 ≤ max (mrCol A) (mrRow A) := le_trans hcol_ge2 (le_max_left _ _)
  refine ⟨hmax, ?_⟩
  have hmr_le : (minRank A : ℝ) ≤ (n : ℝ) := by exact_mod_cast minRank_le_cols A
  have hmax_r : (2 : ℝ) ≤ (max (mrCol A) (mrRow A) : ℝ) := by exact_mod_cast hmax
  calc (minRank A : ℝ) / (max (mrCol A) (mrRow A) : ℝ)
      ≤ (n : ℝ) / (max (mrCol A) (mrRow A) : ℝ) :=
        div_le_div_of_nonneg_right hmr_le (by linarith)
    _ ≤ (n : ℝ) / 2 :=
        div_le_div_of_nonneg_left (Nat.cast_nonneg n) (by norm_num) hmax_r

/-- Standard Haemers `𝔽_2`-minrank of an undirected graph `G`: minimum rank of `M'` with `1` on the
diagonal and `0` on non-edges of `G`. -/
noncomputable def haemerMinRank {n : ℕ} (G : SimpleGraph (Fin n)) : ℕ :=
  sInf { k : ℕ | ∃ M' : Matrix (Fin n) (Fin n) (ZMod 2),
    (∀ u, M' u u = 1) ∧ (∀ u v, u ≠ v → ¬ G.Adj u v → M' u v = 0) ∧ M'.rank = k }

/-- **Lemma 3.2(2) (Haemers Min-Rank Bridge):** For every graph `H`,
`minrk_{𝔽_2}(Hᶜ) ≤ mr(A(H)) + 1`. -/
theorem lemma3_2_haemers_bridge {n : ℕ} (H : SimpleGraph (Fin n)) [DecidableRel H.Adj] :
    haemerMinRank Hᶜ ≤ minRank (graphMat H) + 1 := by
  obtain ⟨M, hM, hrk⟩ := exists_minRank_completion (graphMat H)
  let J : Matrix (Fin n) (Fin n) (ZMod 2) := fun _ _ => 1
  let M' : Matrix (Fin n) (Fin n) (ZMod 2) := M + J
  have hdiag : ∀ u, M' u u = 1 := fun u => by
    have h0 := hM u u 0 (by simp [graphMat])
    change M u u + J u u = 1
    simp [J, h0]
  have hnonedge : ∀ u v, u ≠ v → ¬ Hᶜ.Adj u v → M' u v = 0 := by
    intro u v huv hna
    have hadj : H.Adj u v := by
      by_contra hnot; exact hna ⟨huv, hnot⟩
    have h1 := hM u v 1 (by simp [graphMat, huv, hadj])
    change M u v + J u v = 0
    rw [h1]
    exact zmod2_add_self 1
  have hJrk : J.rank ≤ 1 := by
    rw [Matrix.rank_eq_finrank_span_row]
    let v1 : Unit → Fin n → ZMod 2 := fun _ _ => 1
    have hle : Submodule.span (ZMod 2) (Set.range J.row) ≤ Submodule.span (ZMod 2) (Set.range v1) := by
      rw [Submodule.span_le]; rintro _ ⟨i, rfl⟩; exact Submodule.subset_span ⟨(), rfl⟩
    have hcard := finrank_range_le_card (R := ZMod 2) v1
    dsimp [Set.finrank] at hcard
    exact le_trans (Submodule.finrank_mono hle) hcard
  have hle : haemerMinRank Hᶜ ≤ M'.rank := Nat.sInf_le ⟨M', hdiag, hnonedge, rfl⟩
  have hadd : M'.rank ≤ M.rank + J.rank := matrix_rank_add_le M J
  omega

/-- **Theorem 3(1) (Polynomial Gap `Ω(n^{1/5})` at Minimal `mrCol = mrRow = 2`):** -/
theorem theorem3_1_poly_gap (n : ℕ) (hn : 40 ^ 5 ≤ n) :
    ∃ H : SimpleGraph (Fin n), ∃ (_ : DecidableRel H.Adj),
      mrCol (graphMat H) = 2 ∧ mrRow (graphMat H) = 2 ∧
      (1 / 80 : ℝ) * (n : ℝ) ^ ((1 : ℝ) / 5) <
        (minRank (graphMat H) : ℝ) / (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) := by
  obtain ⟨H, inst, htf, hedge, hmr⟩ := lemma2_2_triangleFree_minRank n hn
  have h31 := (lemma3_1_graphMat_mr H).2.2 htf hedge
  refine ⟨H, inst, h31.1, h31.2, ?_⟩
  rw [h31.1, h31.2, max_self]
  push_cast
  linarith

/-- Factorial inequality `36 * 2 ^ k ≤ (k !) ^ 2` for all `k ≥ 4` (`PROOF.md` §4). -/
lemma factorial_sq_ge_36_mul_two_pow : ∀ k : ℕ, 4 ≤ k → 36 * 2 ^ k ≤ (Nat.factorial k) ^ 2 := by
  intro k hk
  induction k, hk using Nat.le_induction with
  | base => decide
  | succ m hm ih =>
    rw [pow_succ, Nat.factorial_succ, mul_pow]
    have hm1 : 25 ≤ (m + 1) ^ 2 := by nlinarith
    nlinarith

/-- **Theorem 3(2) (Self-Contained `Ω(√n / log₂ n)` Gap via `G(n, 1/2)`):**
For every `n ≥ 64`, there exists an `n`-vertex graph `H` with `mrCol = mrRow ≤ 2 log₂ n`
and `mr(A(H)) > √n / 4`, yielding gap `> √n / (8 log₂ n)`. -/
theorem theorem3_2_sqrt_log_gap (n : ℕ) (hn : 64 ≤ n) :
    ∃ H : SimpleGraph (Fin n), ∃ (_ : DecidableRel H.Adj),
      2 ≤ max (mrCol (graphMat H)) (mrRow (graphMat H)) ∧
      (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) ≤ 2 * Real.logb 2 (n : ℝ) ∧
      Real.sqrt (n : ℝ) / 4 < (minRank (graphMat H) : ℝ) ∧
      Real.sqrt (n : ℝ) / (8 * Real.logb 2 (n : ℝ)) <
        (minRank (graphMat H) : ℝ) / (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) := by
  classical
  have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num : (1 : ℝ) < 2)
  have hlogb_ge6 : (6 : ℝ) ≤ Real.logb 2 (n : ℝ) := by
    rw [Real.logb, le_div_iff₀ hlog2_pos]
    have h64 : (2 : ℝ) ^ (6 : ℕ) ≤ (n : ℝ) := by norm_num; exact_mod_cast hn
    have hlog := Real.log_le_log (by positivity) h64
    rw [Real.log_pow] at hlog
    push_cast at hlog
    linarith
  -- Event 1 (`ω(H) ≥ k` with `k = ⌊2 log₂ n⌋ + 1`)
  let k : ℕ := Nat.floor (2 * Real.logb 2 (n : ℝ)) + 1
  have hk_ge13 : 13 ≤ k := by
    have : 12 ≤ Nat.floor (2 * Real.logb 2 (n : ℝ)) := Nat.le_floor (by norm_num; linarith)
    omega
  have hk_gt : 2 * Real.logb 2 (n : ℝ) < (k : ℝ) := by
    have := Nat.lt_floor_add_one (2 * Real.logb 2 (n : ℝ))
    simpa [k] using this
  have h2k_gt : (n : ℝ) < (2 : ℝ) ^ ((k : ℝ) / 2) := by
    rw [Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 2)]
    rw [← Real.exp_log hn_pos]
    apply Real.exp_lt_exp.mpr
    have h1 : Real.log (n : ℝ) = Real.logb 2 (n : ℝ) * Real.log 2 := by
      rw [Real.logb, div_mul_cancel₀ _ (ne_of_gt hlog2_pos)]
    rw [h1]
    nlinarith
  let Qset := Finset.univ.filter (fun Q : Finset (Fin n) => Q.card = k)
  let qEdges (Q : Finset (Fin n)) : Finset (PairIdx n) :=
    Finset.univ.filter (fun e => e.val.1 ∈ Q ∧ e.val.2 ∈ Q)
  have hqEdges_card : ∀ Q ∈ Qset, 2 * (qEdges Q).card = k * (k - 1) := by
    intro Q hQ
    have hQk : Q.card = k := (Finset.mem_filter.mp hQ).2
    let P_lt := Finset.univ.filter (fun p : Fin n × Fin n => p.1 ∈ Q ∧ p.2 ∈ Q ∧ p.1 < p.2)
    have h1 : (qEdges Q).card = P_lt.card := by
      refine Finset.card_bij (fun e _ => e.val) ?_ ?_ ?_
      · intro e he; have h := (Finset.mem_filter.mp he).2
        exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, h.1, h.2, e.property⟩
      · intro e₁ _ e₂ _ h; exact Subtype.ext h
      · intro p hp; have h := (Finset.mem_filter.mp hp).2
        exact ⟨⟨p, h.2.2⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, h.1, h.2.1⟩, rfl⟩
    let P_gt := Finset.univ.filter (fun p : Fin n × Fin n => p.1 ∈ Q ∧ p.2 ∈ Q ∧ p.2 < p.1)
    let P_eq := Finset.univ.filter (fun p : Fin n × Fin n => p.1 ∈ Q ∧ p.2 ∈ Q ∧ p.1 = p.2)
    have hswap : P_gt.card = P_lt.card := by
      refine Finset.card_bij (fun p _ => (p.2, p.1)) ?_ ?_ ?_
      · intro p hp; have h := (Finset.mem_filter.mp hp).2
        exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, h.2.1, h.1, h.2.2⟩
      · rintro ⟨a₁, b₁⟩ _ ⟨a₂, b₂⟩ _ h; cases h; rfl
      · intro q hq; have h := (Finset.mem_filter.mp hq).2
        exact ⟨(q.2, q.1), Finset.mem_filter.mpr ⟨Finset.mem_univ _, h.2.1, h.1, h.2.2⟩, rfl⟩
    have hdiag : P_eq.card = k := by
      rw [← hQk]
      refine Finset.card_bij (fun p _ => p.1) (fun p hp => (Finset.mem_filter.mp hp).2.1) ?_ ?_
      · rintro ⟨a₁, b₁⟩ h₁ ⟨a₂, b₂⟩ h₂ h
        have e1 : a₁ = b₁ := (Finset.mem_filter.mp h₁).2.2.2
        have e2 : a₂ = b₂ := (Finset.mem_filter.mp h₂).2.2.2
        dsimp at h; subst h; subst e1; subst e2; rfl
      · intro a ha; exact ⟨(a, a), Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha, ha, rfl⟩, rfl⟩
    have hd1 : Disjoint P_lt P_gt := by
      rw [Finset.disjoint_left]; intro p h1 h2
      exact lt_asymm (Finset.mem_filter.mp h1).2.2.2 (Finset.mem_filter.mp h2).2.2.2
    have hd2 : Disjoint (P_lt ∪ P_gt) P_eq := by
      rw [Finset.disjoint_left]; rintro ⟨a, b⟩ h1 h2
      have hab : a = b := (Finset.mem_filter.mp h2).2.2.2
      rcases Finset.mem_union.mp h1 with h | h <;>
        [exact lt_irrefl a (hab ▸ (Finset.mem_filter.mp h).2.2.2);
         exact lt_irrefl a (hab ▸ (Finset.mem_filter.mp h).2.2.2)]
    have hu : (P_lt ∪ P_gt) ∪ P_eq = Q ×ˢ Q := by
      ext ⟨a, b⟩
      simp only [P_lt, P_gt, P_eq, Finset.mem_union, Finset.mem_filter, Finset.mem_univ,
        Finset.mem_product, true_and]
      constructor
      · rintro ((⟨h1, h2, _⟩ | ⟨h1, h2, _⟩) | ⟨h1, h2, _⟩) <;> exact ⟨h1, h2⟩
      · rintro ⟨h1, h2⟩; rcases lt_trichotomy a b with h | h | h
        · exact Or.inl (Or.inl ⟨h1, h2, h⟩)
        · exact Or.inr ⟨h1, h2, h⟩
        · exact Or.inl (Or.inr ⟨h1, h2, h⟩)
    have htot : P_lt.card + P_gt.card + P_eq.card = k * k := by
      rw [← Finset.card_union_of_disjoint hd1, ← Finset.card_union_of_disjoint hd2, hu,
          Finset.card_product, hQk]
    rw [hswap, hdiag] at htot
    have hkk : k * k = k * (k - 1) + k := by
      cases k with
      | zero => omega
      | succ m => simp only [Nat.add_sub_cancel]; ring
    omega
  have hQset_card : Qset.card = Nat.choose n k := by
    simp [Qset]
  have hProbCl : ∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool =>
      ∃ Q ∈ Qset, ∀ e ∈ qEdges Q, G e = true), graphWeight (1 / 2) G < 1 / 6 := by
    have hub := union_bound_finite (graphWeight (1 / 2))
      (graphWeight_nonneg (by norm_num) (by norm_num)) Qset (fun Q G => ∀ e ∈ qEdges Q, G e = true)
    have heach : ∀ Q ∈ Qset,
        (∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool => ∀ e ∈ qEdges Q, G e = true),
          graphWeight (1 / 2) G) = (1 / 2 : ℝ) ^ (qEdges Q).card := by
      intro Q _
      have h1 := expect_prod_subset (n := n) (1 / 2) (qEdges Q) (fun _ => 1) (fun _ => 0)
      have hrew : (∑ G : PairIdx n → Bool, graphWeight (1 / 2) G *
          ∏ e ∈ qEdges Q, if G e then (1 : ℝ) else 0) =
          ∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool => ∀ e ∈ qEdges Q, G e = true),
            graphWeight (1 / 2) G := by
        rw [Finset.sum_filter]
        refine Finset.sum_congr rfl fun G _ => ?_
        split_ifs with hQ
        · rw [Finset.prod_eq_one fun e he => by simp [hQ e he], mul_one]
        · push Not at hQ
          obtain ⟨e₀, he₀, hne⟩ := hQ
          rw [Finset.prod_eq_zero he₀ (by simp [Bool.eq_false_iff.mpr hne]), mul_zero]
      rw [← hrew, h1]
      simp
    have hsum_eq : (∑ Q ∈ Qset, ∑ G ∈ Finset.univ.filter (fun G => ∀ e ∈ qEdges Q, G e = true),
        graphWeight (1 / 2) G) = (Nat.choose n k : ℝ) * (1 / 2 : ℝ) ^ (k * (k - 1) / 2) := by
      have hcard_eq : ∀ Q ∈ Qset, (qEdges Q).card = k * (k - 1) / 2 := fun Q hQ => by
        have := hqEdges_card Q hQ; omega
      calc _ = ∑ Q ∈ Qset, (1 / 2 : ℝ) ^ (k * (k - 1) / 2) :=
            Finset.sum_congr rfl fun Q hQ => by rw [heach Q hQ, hcard_eq Q hQ]
        _ = (Qset.card : ℝ) * (1 / 2 : ℝ) ^ (k * (k - 1) / 2) := by simp
        _ = (Nat.choose n k : ℝ) * (1 / 2 : ℝ) ^ (k * (k - 1) / 2) := by rw [hQset_card]
    have hchoose : (Nat.choose n k : ℝ) ≤ (n : ℝ) ^ k / (Nat.factorial k : ℝ) := by
      have hnat : Nat.choose n k * Nat.factorial k ≤ n ^ k := by
        rw [mul_comm, ← Nat.descFactorial_eq_factorial_mul_choose]
        exact Nat.descFactorial_le_pow n k
      have hreal : (Nat.choose n k : ℝ) * (Nat.factorial k : ℝ) ≤ (n : ℝ) ^ k := by exact_mod_cast hnat
      exact (le_div_iff₀ (Nat.cast_pos.mpr (Nat.factorial_pos k))).mpr hreal
    have hbound : (Nat.choose n k : ℝ) * (1 / 2 : ℝ) ^ (k * (k - 1) / 2) < 1 / 6 := by
      have h2pow_eq : (2 : ℝ) ^ (k * (k - 1) / 2) * (2 : ℝ) ^ ((k : ℝ) / 2) =
          ((2 : ℝ) ^ ((k : ℝ) / 2)) ^ k := by
        have hdiv : ((k * (k - 1) / 2 : ℕ) : ℝ) = ((k : ℝ) * ((k : ℝ) - 1)) / 2 := by
          have heven : 2 ∣ k * (k - 1) := Nat.even_mul_pred_self k |>.two_dvd
          have h1 : (2 : ℝ) * ((k * (k - 1) / 2 : ℕ) : ℝ) = ((k * (k - 1) : ℕ) : ℝ) := by
            exact_mod_cast Nat.mul_div_cancel' heven
          have h2 : ((k * (k - 1) : ℕ) : ℝ) = (k : ℝ) * ((k : ℝ) - 1) := by
            rw [Nat.cast_mul, Nat.cast_sub (by omega : 1 ≤ k), Nat.cast_one]
          linarith
        rw [← Real.rpow_natCast (2 : ℝ) (k * (k - 1) / 2), ← Real.rpow_add (by norm_num),
            ← Real.rpow_natCast ((2 : ℝ) ^ ((k : ℝ) / 2)) k, ← Real.rpow_mul (by norm_num), hdiv]
        congr 1; ring
      have hnk_lt : (n : ℝ) ^ k < ((2 : ℝ) ^ ((k : ℝ) / 2)) ^ k :=
        pow_lt_pow_left₀ h2k_gt (le_of_lt hn_pos) (by omega)
      have hfac := factorial_sq_ge_36_mul_two_pow k (by omega)
      have hfac_r : 6 * (2 : ℝ) ^ ((k : ℝ) / 2) ≤ (Nat.factorial k : ℝ) := by
        have hsq : (6 * (2 : ℝ) ^ ((k : ℝ) / 2)) ^ 2 ≤ ((Nat.factorial k : ℝ)) ^ 2 := by
          have h1 : (6 * (2 : ℝ) ^ ((k : ℝ) / 2)) ^ 2 = 36 * (2 : ℝ) ^ k := by
            rw [mul_pow, ← Real.rpow_natCast ((2 : ℝ) ^ ((k : ℝ) / 2)) 2,
                ← Real.rpow_mul (by norm_num)]
            norm_num
          rw [h1]
          exact_mod_cast hfac
        nlinarith [Real.rpow_nonneg (by norm_num : (0 : ℝ) ≤ 2) ((k : ℝ) / 2),
          Nat.cast_nonneg (α := ℝ) (Nat.factorial k)]
      calc (Nat.choose n k : ℝ) * (1 / 2 : ℝ) ^ (k * (k - 1) / 2)
          ≤ ((n : ℝ) ^ k / (Nat.factorial k : ℝ)) * (1 / 2 : ℝ) ^ (k * (k - 1) / 2) :=
            mul_le_mul_of_nonneg_right hchoose (by positivity)
        _ < (((2 : ℝ) ^ ((k : ℝ) / 2)) ^ k / (Nat.factorial k : ℝ)) * (1 / 2 : ℝ) ^ (k * (k - 1) / 2) := by
            apply mul_lt_mul_of_pos_right _ (by positivity)
            exact div_lt_div_of_pos_right hnk_lt (Nat.cast_pos.mpr (Nat.factorial_pos k))
        _ = (2 : ℝ) ^ ((k : ℝ) / 2) / (Nat.factorial k : ℝ) := by
            rw [← h2pow_eq]; field_simp; rw [← mul_pow]; norm_num
        _ ≤ 1 / 6 := by
            rw [div_le_div_iff₀ (Nat.cast_pos.mpr (Nat.factorial_pos k)) (by norm_num)]
            linarith
    exact lt_of_le_of_lt (le_trans hub (le_of_eq hsum_eq)) hbound
  -- Event 2 (`minRank (graphMat H) ≤ r` with `r = ⌊√n / 4⌋`)
  let r : ℕ := Nat.floor (Real.sqrt (n : ℝ) / 4)
  have hsqrt_ge8 : (8 : ℝ) ≤ Real.sqrt (n : ℝ) := by
    have : (64 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
    calc (8 : ℝ) = Real.sqrt (8 ^ 2) := (Real.sqrt_sq (by norm_num)).symm
      _ = Real.sqrt 64 := by norm_num
      _ ≤ Real.sqrt (n : ℝ) := Real.sqrt_le_sqrt this
  have hr_ge2 : 2 ≤ r := Nat.le_floor (by linarith)
  have hr_le : (r : ℝ) ≤ Real.sqrt (n : ℝ) / 4 := Nat.floor_le (by positivity)
  have hr_gt : Real.sqrt (n : ℝ) / 4 < (r : ℝ) + 1 := Nat.lt_floor_add_one _
  have h2r_le_n : 2 * (r + 1) ≤ n := by
    have hreal : (2 * (r + 1) : ℝ) ≤ (n : ℝ) := by
      have hr2 : (2 : ℝ) ≤ (r : ℝ) := by exact_mod_cast hr_ge2
      have h1 : (r : ℝ) + 1 ≤ (3 / 2) * (r : ℝ) := by linarith
      have hsq : Real.sqrt (n : ℝ) ^ 2 = (n : ℝ) := Real.sq_sqrt (le_of_lt hn_pos)
      nlinarith
    exact_mod_cast hreal
  let MatSet := Finset.univ.filter (fun M : Matrix (Fin n) (Fin n) (ZMod 2) =>
    (∀ u, M u u = 0) ∧ M.rank ≤ r)
  have hProbM : ∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool =>
      ∃ M ∈ MatSet, ∀ e ∈ Zset M, G e = false), graphWeight (1 / 2) G < 1 / 6 := by
    have hub := union_bound_finite (graphWeight (1 / 2))
      (graphWeight_nonneg (by norm_num) (by norm_num)) MatSet (fun M G => ∀ e ∈ Zset M, G e = false)
    have heach : ∀ M ∈ MatSet,
        (∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool => ∀ e ∈ Zset M, G e = false),
          graphWeight (1 / 2) G) ≤ (1 / 2 : ℝ) ^ (2 * n * r + 3) := by
      intro M hM
      have hMspec := (Finset.mem_filter.mp hM).2
      have hZ_nat := Zset_card_lower_bound M hMspec.1 hMspec.2 h2r_le_n
      have hZ_ge : 2 * n * r + 3 ≤ (Zset M).card := by
        have h1 : (n : ℝ) ^ 2 ≤ 4 * ((r : ℝ) + 1) * ((Zset M).card : ℝ) := by exact_mod_cast hZ_nat
        have hr2 : (2 : ℝ) ≤ (r : ℝ) := by exact_mod_cast hr_ge2
        have hr1 : (r : ℝ) + 1 ≤ (3 / 2) * (r : ℝ) := by linarith
        have hsq : Real.sqrt (n : ℝ) ^ 2 = (n : ℝ) := Real.sq_sqrt (le_of_lt hn_pos)
        have hZ_r : (2 / 3 : ℝ) * (n : ℝ) * Real.sqrt (n : ℝ) ≤ ((Zset M).card : ℝ) := by
          have h2 : 4 * ((r : ℝ) + 1) ≤ (3 / 2) * Real.sqrt (n : ℝ) := by linarith
          have h3 : (n : ℝ) ^ 2 ≤ (3 / 2) * Real.sqrt (n : ℝ) * ((Zset M).card : ℝ) := by
            nlinarith [Nat.cast_nonneg (α := ℝ) (Zset M).card]
          have h4 : (n : ℝ) ^ 2 = ((n : ℝ) * Real.sqrt (n : ℝ)) * Real.sqrt (n : ℝ) := by
            calc (n : ℝ) ^ 2 = (n : ℝ) * (n : ℝ) := sq (n : ℝ)
              _ = (n : ℝ) * (Real.sqrt (n : ℝ) * Real.sqrt (n : ℝ)) := by
                  rw [Real.mul_self_sqrt (le_of_lt hn_pos)]
              _ = ((n : ℝ) * Real.sqrt (n : ℝ)) * Real.sqrt (n : ℝ) := by ring
          nlinarith [Real.sqrt_pos.mpr hn_pos]
        have hnr : ((2 * n * r + 3 : ℕ) : ℝ) ≤ (2 / 3 : ℝ) * (n : ℝ) * Real.sqrt (n : ℝ) := by
          push_cast
          have : (64 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
          nlinarith
        exact_mod_cast (le_trans hnr hZ_r)
      have h1 := expect_prod_subset (n := n) (1 / 2) (Zset M) (fun _ => 0) (fun _ => 1)
      have hrew : (∑ G : PairIdx n → Bool, graphWeight (1 / 2) G *
          ∏ e ∈ Zset M, if G e then (0 : ℝ) else 1) =
          ∑ G ∈ Finset.univ.filter (fun G : PairIdx n → Bool => ∀ e ∈ Zset M, G e = false),
            graphWeight (1 / 2) G := by
        rw [Finset.sum_filter]
        refine Finset.sum_congr rfl fun G _ => ?_
        split_ifs with hZ
        · rw [Finset.prod_eq_one fun e he => by simp [hZ e he], mul_one]
        · push Not at hZ
          obtain ⟨e₀, he₀, hne⟩ := hZ
          rw [Finset.prod_eq_zero he₀ (by cases h : G e₀ <;> simp_all), mul_zero]
      rw [← hrew, h1]
      simp only [mul_zero, mul_one, zero_add, Finset.prod_const]
      norm_num
      exact pow_le_pow_of_le_one (by norm_num) (by norm_num) hZ_ge
    have hMat_card : MatSet.card ≤ 2 ^ (2 * n * r) := by
      refine le_trans (Finset.card_le_card ?_) (card_rank_le_matrices n r)
      intro M hM; exact Finset.mem_filter.mpr ⟨Finset.mem_univ M, (Finset.mem_filter.mp hM).2.2⟩
    calc ∑ G ∈ Finset.univ.filter (fun G => ∃ M ∈ MatSet, ∀ e ∈ Zset M, G e = false),
            graphWeight (1 / 2) G
        ≤ ∑ M ∈ MatSet, ∑ G ∈ Finset.univ.filter (fun G => ∀ e ∈ Zset M, G e = false),
            graphWeight (1 / 2) G := hub
      _ ≤ ∑ _M ∈ MatSet, (1 / 2 : ℝ) ^ (2 * n * r + 3) := Finset.sum_le_sum heach
      _ = (MatSet.card : ℝ) * (1 / 2 : ℝ) ^ (2 * n * r + 3) := by simp
      _ ≤ ((2 ^ (2 * n * r) : ℕ) : ℝ) * (1 / 2 : ℝ) ^ (2 * n * r + 3) :=
          mul_le_mul_of_nonneg_right (by exact_mod_cast hMat_card) (by positivity)
      _ = 1 / 8 := by
          push_cast; rw [pow_add, one_div, inv_pow, ← mul_assoc, mul_inv_cancel₀ (by positivity)]
          norm_num
      _ < 1 / 6 := by norm_num
  -- Extract good graph `G₀` avoiding both bad events
  have hex_good : ∃ G₀ : PairIdx n → Bool,
      (∀ Q ∈ Qset, ∃ e ∈ qEdges Q, G₀ e = false) ∧
      (∀ M ∈ MatSet, ∃ e ∈ Zset M, G₀ e = true) := by
    by_contra hall
    push Not at hall
    have h1 : (1 : ℝ) ≤
        (∑ G ∈ Finset.univ.filter (fun G => ∃ Q ∈ Qset, ∀ e ∈ qEdges Q, G e = true), graphWeight (1 / 2) G) +
        (∑ G ∈ Finset.univ.filter (fun G => ∃ M ∈ MatSet, ∀ e ∈ Zset M, G e = false), graphWeight (1 / 2) G) := by
      calc (1 : ℝ) = ∑ G : PairIdx n → Bool, graphWeight (1 / 2) G :=
            (sum_graphWeight_eq_one (n := n) (1 / 2)).symm
        _ ≤ _ := by
          rw [Finset.sum_filter, Finset.sum_filter, ← Finset.sum_add_distrib]
          refine Finset.sum_le_sum fun G _ => ?_
          have hnn := graphWeight_nonneg (p := (1 / 2 : ℝ)) (by norm_num) (by norm_num) G
          split_ifs with h1 h2 h2
          · linarith
          · linarith
          · linarith
          · push Not at h1
            have h1' : ∀ Q ∈ Qset, ∃ e ∈ qEdges Q, G e = false := fun Q hQ => by
              obtain ⟨e, he, hne⟩ := h1 Q hQ; exact ⟨e, he, Bool.eq_false_iff.mpr hne⟩
            obtain ⟨M, hM, hZM⟩ := hall G h1'
            exact (h2 ⟨M, hM, fun e he => Bool.eq_false_iff.mpr (hZM e he)⟩).elim
    linarith
  obtain ⟨G₀, hnoCl, hnoMat⟩ := hex_good
  let H := toSimpleGraph G₀
  have hω_le : cliqueNum H ≤ k - 1 := by
    unfold cliqueNum
    apply Finset.sup_le
    intro Q hQ
    have hcl := (Finset.mem_filter.mp hQ).2
    by_contra hgt
    have hk_le : k ≤ Q.card := by omega
    obtain ⟨Q', hQ'sub, hQ'card⟩ := Finset.exists_subset_card_eq hk_le
    have hQ'mem : Q' ∈ Qset := Finset.mem_filter.mpr ⟨Finset.mem_univ Q', hQ'card⟩
    obtain ⟨e, he, hGe⟩ := hnoCl Q' hQ'mem
    have heQ := (Finset.mem_filter.mp he).2
    have hadj := hcl e.val.1 (hQ'sub heQ.1) e.val.2 (hQ'sub heQ.2) (ne_of_lt e.property)
    simp [H, toSimpleGraph, e.property, hGe] at hadj
  have hmr_ge : r + 1 ≤ minRank (graphMat H) := by
    apply le_minRank
    intro M hM
    by_contra hlt
    have hrk : M.rank ≤ r := by omega
    have hdiag : ∀ u, M u u = 0 := fun u => hM u u 0 (by simp [graphMat])
    obtain ⟨e, heZ, hGe⟩ := hnoMat M (Finset.mem_filter.mpr ⟨Finset.mem_univ M, hdiag, hrk⟩)
    have hnotE1 : ¬ (E1Graph M).Adj e.val.1 e.val.2 := (Finset.mem_filter.mp heZ).2
    have hadj : H.Adj e.val.1 e.val.2 := by simp [H, toSimpleGraph, e.property, hGe]
    have hne : e.val.1 ≠ e.val.2 := ne_of_lt e.property
    exact hnotE1 ⟨hne, hM _ _ 1 (by simp [graphMat, hne, hadj]),
      hM _ _ 1 (by simp [graphMat, hne.symm, hadj.symm])⟩
  have hmr_ge2 : 2 ≤ minRank (graphMat H) := by omega
  have hden_ge2 : 2 ≤ max (mrCol (graphMat H)) (mrRow (graphMat H)) :=
    (lemma3_2_upper_bound (graphMat H)).2 hmr_ge2 |>.1
  have hden_le : (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) ≤ 2 * Real.logb 2 (n : ℝ) := by
    have h31 := lemma3_1_graphMat_mr H
    have hmax_le : max (mrCol (graphMat H)) (mrRow (graphMat H)) ≤ k - 1 := by omega
    have hk1 : ((k - 1 : ℕ) : ℝ) ≤ 2 * Real.logb 2 (n : ℝ) := by
      simp only [k, Nat.add_sub_cancel]
      exact Nat.floor_le (by linarith)
    exact le_trans (by exact_mod_cast hmax_le) hk1
  have hmr_gt : Real.sqrt (n : ℝ) / 4 < (minRank (graphMat H) : ℝ) := by
    have : ((r + 1 : ℕ) : ℝ) ≤ (minRank (graphMat H) : ℝ) := by exact_mod_cast hmr_ge
    push_cast at this
    linarith
  refine ⟨H, inferInstance, hden_ge2, hden_le, hmr_gt, ?_⟩
  have hden_pos : (0 : ℝ) < (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) := by
    have : (2 : ℝ) ≤ (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) := by exact_mod_cast hden_ge2
    linarith
  calc Real.sqrt (n : ℝ) / (8 * Real.logb 2 (n : ℝ))
      = (Real.sqrt (n : ℝ) / 4) / (2 * Real.logb 2 (n : ℝ)) := by ring
    _ < (minRank (graphMat H) : ℝ) / (2 * Real.logb 2 (n : ℝ)) :=
        div_lt_div_of_pos_right hmr_gt (by linarith)
    _ ≤ (minRank (graphMat H) : ℝ) / (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) :=
        div_le_div_of_nonneg_left (Nat.cast_nonneg _) hden_pos hden_le

/-- Directed Haemers `𝔽_2`-minrank of a directed graph `D : Fin n → Fin n → Prop`. -/
noncomputable def directedMinRank {n : ℕ} (D : Fin n → Fin n → Prop) : ℕ :=
  sInf { k : ℕ | ∃ M' : Matrix (Fin n) (Fin n) (ZMod 2),
    (∀ u, M' u u = 1) ∧ (∀ u v, u ≠ v → ¬ D u v → M' u v = 0) ∧ M'.rank = k }

/-- Directed-to-undirected coupling: if `Hᶜ` is the mutual-arc subgraph of `D`, then
`directedMinRank D ≤ haemerMinRank Hᶜ`. -/
lemma directedMinRank_le_haemerMinRank {n : ℕ} (D : Fin n → Fin n → Prop)
    (H : SimpleGraph (Fin n)) (hcoup : ∀ u v : Fin n, u ≠ v → (Hᶜ.Adj u v ↔ D u v ∧ D v u)) :
    directedMinRank D ≤ haemerMinRank Hᶜ := by
  apply le_csInf
  · refine ⟨(1 : Matrix (Fin n) (Fin n) (ZMod 2)).rank, 1, fun u => by simp,
      fun u v huv _ => by simp [huv], rfl⟩
  · rintro _ ⟨M', hdiag, hnon, rfl⟩
    refine Nat.sInf_le ⟨M', hdiag, ?_, rfl⟩
    intro u v huv hnotD
    apply hnon u v huv
    intro hHc
    exact hnotD ((hcoup u v huv).mp hHc).1

/-- **Theorem 3(3) (Conditional Near-Linear `Ω(n / log² n)` Gap):**
Given any directed graph `D` and its mutual-arc complement `H` satisfying `ω(H) ≤ 2 log₂ n`
and a directed Haemers minrank lower bound `directedMinRank D ≥ B` (`B ≥ 3`, as supplied w.h.p.
for `D ∼ G_{n, 1/√2}` by Golovnev–Regev–Weinstein `arXiv:1607.04842`, Thm. 2 with
`B = Ω(n / log n)`), the matrix `A(H)` satisfies `gap ≥ (B - 1) / (2 log₂ n)`. -/
theorem theorem3_3_conditional_near_linear {n : ℕ} (_hn : 2 ≤ n)
    (D : Fin n → Fin n → Prop) (H : SimpleGraph (Fin n)) [DecidableRel H.Adj]
    (hcoup : ∀ u v : Fin n, u ≠ v → (Hᶜ.Adj u v ↔ D u v ∧ D v u))
    (hω : (cliqueNum H : ℝ) ≤ 2 * Real.logb 2 (n : ℝ))
    {B : ℕ} (hB3 : 3 ≤ B) (hGRW : B ≤ directedMinRank D) :
    2 ≤ max (mrCol (graphMat H)) (mrRow (graphMat H)) ∧
    ((B : ℝ) - 1) / (2 * Real.logb 2 (n : ℝ)) ≤
      (minRank (graphMat H) : ℝ) / (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) := by
  have hmr_ge : B - 1 ≤ minRank (graphMat H) := by
    have h1 := directedMinRank_le_haemerMinRank D H hcoup
    have h2 := lemma3_2_haemers_bridge H
    omega
  have hmr_ge2 : 2 ≤ minRank (graphMat H) := by omega
  have hden_ge2 : 2 ≤ max (mrCol (graphMat H)) (mrRow (graphMat H)) :=
    (lemma3_2_upper_bound (graphMat H)).2 hmr_ge2 |>.1
  have h31 := lemma3_1_graphMat_mr H
  have hden_le : (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) ≤ 2 * Real.logb 2 (n : ℝ) := by
    have h1 : max (mrCol (graphMat H)) (mrRow (graphMat H)) ≤ cliqueNum H := by omega
    exact le_trans (by exact_mod_cast h1) hω
  have hden_pos : (0 : ℝ) < (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) := by
    have : (2 : ℝ) ≤ (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) := by exact_mod_cast hden_ge2
    linarith
  have hlog_pos : 0 < 2 * Real.logb 2 (n : ℝ) := by linarith
  have hB_le : (B : ℝ) - 1 ≤ (minRank (graphMat H) : ℝ) := by
    have : ((B - 1 : ℕ) : ℝ) ≤ (minRank (graphMat H) : ℝ) := by exact_mod_cast hmr_ge
    rwa [Nat.cast_sub (by omega : 1 ≤ B), Nat.cast_one] at this
  refine ⟨hden_ge2, ?_⟩
  calc ((B : ℝ) - 1) / (2 * Real.logb 2 (n : ℝ))
      ≤ (minRank (graphMat H) : ℝ) / (2 * Real.logb 2 (n : ℝ)) :=
        div_le_div_of_nonneg_right hB_le (le_of_lt hlog_pos)
    _ ≤ (minRank (graphMat H) : ℝ) / (max (mrCol (graphMat H)) (mrRow (graphMat H)) : ℝ) :=
        div_le_div_of_nonneg_left (Nat.cast_nonneg _) hden_pos hden_le

/-! ## Section 5: Proposition 4 — Collapse of the Single-Row Fourier LP Relaxation -/

/-- Row star-subspace `W_i = span_{𝔽_2}{e_j : A_{i,j} = *}` (`PROOF.md` §5). -/
def starSubspace {m n : ℕ} (A : PartMat (ZMod 2) m n) (i : Fin m) : Finset (Fin n → ZMod 2) :=
  Finset.univ.filter (fun u => ∀ j : Fin n, A i j ≠ none → u j = 0)

/-- Feasibility for the single-row-average Fourier LP relaxation (`PROOF.md` §5). -/
def IsLPFeasible {m n : ℕ} (A : PartMat (ZMod 2) m n) (μ : (Fin n → ZMod 2) → ℝ) : Prop :=
  (∀ u, 0 ≤ μ u) ∧
  μ 0 = 1 ∧
  ∀ i : Fin m, ∑ u ∈ starSubspace A i, μ u = ∑ u ∈ starSubspace A i, μ (canonMat A i + u)

/-- Optimal value `LP(A)` of the single-row Fourier linear program. -/
noncomputable def fourierLP {m n : ℕ} (A : PartMat (ZMod 2) m n) : ℝ :=
  sInf { v : ℝ | ∃ μ, IsLPFeasible A μ ∧ ∑ u : Fin n → ZMod 2, μ u = v }

/-- Real sign character `(-1)^a` for `a : ZMod 2`. -/
def signF2 (a : ZMod 2) : ℝ := if a = 0 then 1 else -1

lemma signF2_add (a b : ZMod 2) : signF2 (a + b) = signF2 a * signF2 b := by
  rcases zmod2_eq_zero_or_one a with rfl | rfl <;>
  rcases zmod2_eq_zero_or_one b with rfl | rfl <;>
  simp [signF2, zmod2_add_self]

lemma signF2_zero : signF2 0 = 1 := rfl
lemma signF2_one : signF2 1 = -1 := by simp [signF2]

/-- Inner product in `𝔽_2^n`. -/
def dotF2 {n : ℕ} (u x : Fin n → ZMod 2) : ZMod 2 := ∑ j : Fin n, u j * x j

lemma dotF2_add_left {n : ℕ} (u v x : Fin n → ZMod 2) :
    dotF2 (u + v) x = dotF2 u x + dotF2 v x := by
  simp only [dotF2, Pi.add_apply, add_mul, Finset.sum_add_distrib]

lemma dotF2_add_right {n : ℕ} (u x y : Fin n → ZMod 2) :
    dotF2 u (x + y) = dotF2 u x + dotF2 u y := by
  simp only [dotF2, Pi.add_apply, mul_add, Finset.sum_add_distrib]

lemma sum_signF2_dotF2 {n : ℕ} (z : Fin n → ZMod 2) :
    (∑ u : Fin n → ZMod 2, signF2 (dotF2 u z)) = if z = 0 then (2 ^ n : ℝ) else 0 := by
  by_cases hz : z = 0
  · subst hz
    simp only [dotF2, Pi.zero_apply, mul_zero, Finset.sum_const_zero, signF2_zero, Finset.sum_const,
      Finset.card_univ, Fintype.card_fun, Fintype.card_fin, ZMod.card, nsmul_eq_mul, mul_one,
      ↓reduceIte]
    push_cast; rfl
  · simp only [hz, ↓reduceIte]
    have hex : ∃ j₀, z j₀ ≠ 0 := by by_contra h; push Not at h; exact hz (funext h)
    obtain ⟨j₀, hj₀⟩ := hex
    have hj1 : z j₀ = 1 := (zmod2_eq_zero_or_one (z j₀)).resolve_left hj₀
    let e : Fin n → ZMod 2 := Pi.single j₀ 1
    set S := ∑ u : Fin n → ZMod 2, signF2 (dotF2 u z)
    have hshift : S = -S := by
      calc S = ∑ u : Fin n → ZMod 2, signF2 (dotF2 (u + e) z) :=
            (Equiv.sum_comp (Equiv.addRight e) _).symm
        _ = ∑ u : Fin n → ZMod 2, -signF2 (dotF2 u z) := by
            refine Finset.sum_congr rfl fun u _ => ?_
            have hez : dotF2 e z = 1 := by
              rw [dotF2, Finset.sum_eq_single j₀]
              · simp [e, hj1]
              · intro j _ hj; simp [e, Pi.single_eq_of_ne hj]
              · intro h; exact (h (Finset.mem_univ j₀)).elim
            rw [dotF2_add_left, hez, signF2_add, signF2_one]; ring
        _ = -S := by rw [Finset.sum_neg_distrib]
    linarith

lemma sum_signF2_starSubspace {m n : ℕ} (A : PartMat (ZMod 2) m n) (i : Fin m)
    (z : Fin n → ZMod 2) :
    (∑ u ∈ starSubspace A i, signF2 (dotF2 u z)) =
      if ∀ j : Fin n, A i j = none → z j = 0 then ((starSubspace A i).card : ℝ) else 0 := by
  split_ifs with hS
  · have hall : ∀ u ∈ starSubspace A i, signF2 (dotF2 u z) = 1 := by
      intro u hu
      have hu0 := (Finset.mem_filter.mp hu).2
      have hdot : dotF2 u z = 0 := by
        refine Finset.sum_eq_zero fun j _ => ?_
        cases hA : A i j with
        | none => rw [hS j hA, mul_zero]
        | some v => rw [hu0 j (by simp [hA]), zero_mul]
      rw [hdot, signF2_zero]
    rw [Finset.sum_congr rfl hall]
    simp
  · push Not at hS
    obtain ⟨j₀, hjA, hjz⟩ := hS
    have hj1 : z j₀ = 1 := (zmod2_eq_zero_or_one (z j₀)).resolve_left hjz
    let e : Fin n → ZMod 2 := Pi.single j₀ 1
    set S := ∑ u ∈ starSubspace A i, signF2 (dotF2 u z)
    have hmem_add : ∀ u ∈ starSubspace A i, u + e ∈ starSubspace A i := by
      intro u hu
      refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun j hne => ?_⟩
      have hne_j : j ≠ j₀ := fun h => hne (h ▸ hjA)
      change u j + e j = 0
      rw [(Finset.mem_filter.mp hu).2 j hne]
      simp [e, Pi.single_eq_of_ne hne_j]
    have hshift : S = -S := by
      have hbij : S = ∑ u ∈ starSubspace A i, signF2 (dotF2 (u + e) z) := by
        refine (Finset.sum_bij (fun u _ => u + e) hmem_add ?_ ?_ (fun _ _ => rfl)).symm
        · intro u₁ _ u₂ _ h; exact add_right_cancel h
        · intro u hu; refine ⟨u + e, hmem_add u hu, ?_⟩
          funext j; change (u j + e j) + e j = u j
          rw [add_assoc, zmod2_add_self, add_zero]
      calc S = ∑ u ∈ starSubspace A i, signF2 (dotF2 (u + e) z) := hbij
        _ = ∑ u ∈ starSubspace A i, -signF2 (dotF2 u z) := by
            refine Finset.sum_congr rfl fun u _ => ?_
            have hez : dotF2 e z = 1 := by
              rw [dotF2, Finset.sum_eq_single j₀]
              · simp [e, hj1]
              · intro j _ hj; simp [e, Pi.single_eq_of_ne hj]
              · intro h; exact (h (Finset.mem_univ j₀)).elim
            rw [dotF2_add_left, hez, signF2_add, signF2_one]; ring
        _ = -S := by rw [Finset.sum_neg_distrib]
    linarith

/-- **LP Relaxation Soundness (`PROOF.md` §5):** For every `m × n` `(0, 1, *)`-matrix `A`,
`opt(A) ≥ 1` and `fourierLP A ≤ 2^n / opt(A)`. -/
theorem fourierLP_le_two_pow_div_opt {m n : ℕ} (A : PartMat (ZMod 2) m n) :
    1 ≤ opt A ∧ fourierLP A ≤ (2 ^ n : ℝ) / (opt A : ℝ) := by
  classical
  have h0_sol : IsSolution A {0} := by
    rw [thm5_2_cayley]
    intro x hx y hy ⟨i, _, hdot⟩
    rcases Finset.mem_singleton.mp hx with rfl
    rcases Finset.mem_singleton.mp hy with rfl
    simp at hdot
  have hopt_pos : 1 ≤ opt A := by
    have h := opt_ge_of_isSolution h0_sol
    simpa using h
  -- Obtain a solution `L` attaining `L.card = opt A`
  have hex_sol : ({0} : Finset (Fin n → ZMod 2)) ∈ Finset.univ.filter (IsSolution A) :=
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, h0_sol⟩
  obtain ⟨L, hLmem, hLmax⟩ := Finset.exists_mem_eq_sup _ ⟨{0}, hex_sol⟩ Finset.card
  have hLsol : IsSolution A L := (Finset.mem_filter.mp hLmem).2
  have hLcard : L.card = opt A := hLmax.symm
  have hLpos : (0 : ℝ) < (L.card : ℝ) := by exact_mod_cast (show 0 < L.card by omega)
  -- Construct feasible `μ(u) = (∑_{x ∈ L} (-1)^{⟨u,x⟩})² / |L|²`
  let fhat : (Fin n → ZMod 2) → ℝ := fun u => ∑ x ∈ L, signF2 (dotF2 u x)
  let μ : (Fin n → ZMod 2) → ℝ := fun u => (fhat u) ^ 2 / (L.card : ℝ) ^ 2
  have hfeas : IsLPFeasible A μ := by
    refine ⟨fun u => by positivity, ?_, ?_⟩
    · have hf0 : fhat 0 = (L.card : ℝ) := by
        simp [fhat, dotF2, signF2_zero]
      simp only [μ, hf0]
      exact div_self (by positivity)
    · intro i
      have hsq : ∀ u : Fin n → ZMod 2,
          (fhat u) ^ 2 = ∑ x ∈ L, ∑ y ∈ L, signF2 (dotF2 u (x + y)) := by
        intro u
        rw [sq, Finset.sum_mul]
        refine Finset.sum_congr rfl fun x _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun y _ => ?_
        rw [dotF2_add_right, signF2_add]
      have hdiff0 : (∑ u ∈ starSubspace A i, ((fhat u) ^ 2 - (fhat (canonMat A i + u)) ^ 2)) = 0 := by
        have hrew : ∀ u : Fin n → ZMod 2,
            (fhat u) ^ 2 - (fhat (canonMat A i + u)) ^ 2 =
            ∑ x ∈ L, ∑ y ∈ L, (signF2 (dotF2 u (x + y)) - signF2 (dotF2 (canonMat A i + u) (x + y))) := by
          intro u; rw [hsq u, hsq (canonMat A i + u), ← Finset.sum_sub_distrib]
          refine Finset.sum_congr rfl fun x _ => (Finset.sum_sub_distrib _ _).symm
        simp_rw [hrew]
        rw [Finset.sum_comm]
        refine Finset.sum_eq_zero fun x hx => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_eq_zero fun y hy => ?_
        rw [Finset.sum_sub_distrib]
        have hfact : (∑ u ∈ starSubspace A i, signF2 (dotF2 (canonMat A i + u) (x + y))) =
            signF2 (dotF2 (canonMat A i) (x + y)) *
              ∑ u ∈ starSubspace A i, signF2 (dotF2 u (x + y)) := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun u _ => by rw [dotF2_add_left, signF2_add]
        rw [hfact, sum_signF2_starSubspace]
        split_ifs with hS
        · have hnotK := (thm5_2_cayley A L).mp hLsol x hx y hy
          have hdot0 : dotF2 (canonMat A i) (x + y) = 0 := by
            rcases zmod2_eq_zero_or_one (dotF2 (canonMat A i) (x + y)) with h0 | h1
            · exact h0
            · exact (hnotK ⟨i, hS, h1⟩).elim
          rw [hdot0, signF2_zero, one_mul, sub_self]
        · ring
      have heq_sq : (∑ u ∈ starSubspace A i, (fhat u) ^ 2) =
          ∑ u ∈ starSubspace A i, (fhat (canonMat A i + u)) ^ 2 := by
        rw [Finset.sum_sub_distrib] at hdiff0; linarith
      simp only [μ, ← Finset.sum_div, heq_sq]
  have hparseval : (∑ u : Fin n → ZMod 2, μ u) = (2 ^ n : ℝ) / (L.card : ℝ) := by
    have hsq : ∀ u : Fin n → ZMod 2,
        (fhat u) ^ 2 = ∑ x ∈ L, ∑ y ∈ L, signF2 (dotF2 u (x + y)) := by
      intro u; rw [sq, Finset.sum_mul]
      refine Finset.sum_congr rfl fun x _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun y _ => by rw [dotF2_add_right, signF2_add]
    have hsum_sq : (∑ u : Fin n → ZMod 2, (fhat u) ^ 2) = (2 ^ n : ℝ) * (L.card : ℝ) := by
      simp_rw [hsq]
      rw [Finset.sum_comm]
      have hinner : ∀ x ∈ L, (∑ u : Fin n → ZMod 2, ∑ y ∈ L, signF2 (dotF2 u (x + y))) = (2 ^ n : ℝ) := by
        intro x hx
        rw [Finset.sum_comm]
        have hdiag : ∀ y ∈ L, (∑ u : Fin n → ZMod 2, signF2 (dotF2 u (x + y))) =
            if y = x then (2 ^ n : ℝ) else 0 := by
          intro y _
          rw [sum_signF2_dotF2]
          have heq : x + y = 0 ↔ y = x := by
            constructor
            · intro h; funext j; exact ((zmod2_add_eq_zero_iff (x j) (y j)).mp (congrFun h j)).symm
            · intro h; subst y; funext j; exact zmod2_add_self (x j)
          simp [heq]
        rw [Finset.sum_congr rfl hdiag]
        simp [hx]
      rw [Finset.sum_congr rfl hinner]
      simp [mul_comm]
    simp only [μ, ← Finset.sum_div, hsum_sq]
    field_simp [ne_of_gt hLpos]
  have hbdd : BddBelow { v : ℝ | ∃ μ', IsLPFeasible A μ' ∧ ∑ u : Fin n → ZMod 2, μ' u = v } := by
    refine ⟨0, ?_⟩
    rintro v ⟨μ', hμ', rfl⟩
    exact Finset.sum_nonneg fun u _ => hμ'.1 u
  refine ⟨hopt_pos, ?_⟩
  rw [← hLcard, ← hparseval]
  exact csInf_le hbdd ⟨μ, hfeas, rfl⟩

/-- The `r × r` identity partial matrix `I_r`. -/
def idPartMat (r : ℕ) : PartMat (ZMod 2) r r :=
  fun i j => if i = j then some 1 else some 0

/-- The `r × (r + 1)` augmented matrix `(I_r | *^T)`. -/
def idStarPartMat (r : ℕ) : PartMat (ZMod 2) r (r + 1) :=
  fun i j => if j.val < r then if i.val = j.val then some 1 else some 0 else none

/-- **Proposition 4 (Collapse of the Single-Row Fourier LP Relaxation):**
For every `r ≥ 1`, both `I_r` and `(I_r | *^T)` have `minRank = r` and `fourierLP = r + 1`. -/
theorem prop4_fourier_lp_collapse (r : ℕ) (_hr : 1 ≤ r) :
    minRank (idPartMat r) = r ∧
    fourierLP (idPartMat r) = (r : ℝ) + 1 ∧
    minRank (idStarPartMat r) = r ∧
    fourierLP (idStarPartMat r) = (r : ℝ) + 1 := by
  -- Part A: `I_r`
  have hmr_id : minRank (idPartMat r) = r := by
    rw [lemma1_1_F2]
    intro I hI
    obtain ⟨i₀, hi₀⟩ := hI
    refine ⟨i₀, fun i _ => by by_cases h : i = i₀ <;> simp [idPartMat, h], ?_⟩
    rw [Finset.sum_eq_single i₀]
    · simp [canonMat, idPartMat]
    · intro i _ hne; simp [canonMat, idPartMat, hne]
    · intro h; exact (h hi₀).elim
  have hlp_id : fourierLP (idPartMat r) = (r : ℝ) + 1 := by
    have hW : ∀ i : Fin r, starSubspace (idPartMat r) i = {0} := by
      intro i; ext u
      simp only [starSubspace, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
      constructor
      · intro hu; funext j; exact hu j (by by_cases h : i = j <;> simp [idPartMat, h])
      · rintro rfl j _; rfl
    have hcanon : ∀ i : Fin r, canonMat (idPartMat r) i = Pi.single i 1 := by
      intro i; funext j; by_cases h : i = j
      · subst h; simp [canonMat, idPartMat]
      · simp [canonMat, idPartMat, h]
    let μ₀ : (Fin r → ZMod 2) → ℝ := fun u =>
      if u = 0 ∨ ∃ i : Fin r, u = Pi.single i 1 then 1 else 0
    have hfeas₀ : IsLPFeasible (idPartMat r) μ₀ := by
      refine ⟨fun u => by dsimp only [μ₀]; split_ifs <;> norm_num, by simp [μ₀], fun i => ?_⟩
      simp only [hW i, Finset.sum_singleton, add_zero, hcanon i]
      have h1 : μ₀ 0 = 1 := by simp [μ₀]
      have h2 : μ₀ (Pi.single i 1) = 1 := by
        dsimp only [μ₀]
        split_ifs with h
        · rfl
        · exact absurd (Or.inr ⟨i, rfl⟩) h
      rw [h1, h2]
    let S_supp : Finset (Fin r → ZMod 2) := insert 0 (Finset.univ.image (fun i : Fin r => Pi.single i 1))
    have h0_notin : (0 : Fin r → ZMod 2) ∉ Finset.univ.image (fun i : Fin r => Pi.single i 1) := by
      intro h; rcases Finset.mem_image.mp h with ⟨i, _, hi⟩
      have := congrFun hi i; simp at this
    have hinj : Function.Injective (fun i : Fin r => (Pi.single i 1 : Fin r → ZMod 2)) := by
      intro i j hij
      by_contra hne
      have := congrFun hij i; simp [Pi.single_eq_of_ne hne] at this
    have hS_card : S_supp.card = r + 1 := by
      rw [Finset.card_insert_of_notMem h0_notin, Finset.card_image_of_injective _ hinj,
          Finset.card_univ, Fintype.card_fin]
    have hsum₀ : (∑ u : Fin r → ZMod 2, μ₀ u) = (r : ℝ) + 1 := by
      have hrew : (∑ u : Fin r → ZMod 2, μ₀ u) = ∑ u ∈ S_supp, (1 : ℝ) := by
        rw [← Finset.sum_filter]
        have hfilt : Finset.univ.filter (fun u : Fin r → ZMod 2 => u = 0 ∨ ∃ i : Fin r, u = Pi.single i 1) =
            S_supp := by
          ext u; simp only [Finset.mem_filter, Finset.mem_univ, true_and, S_supp, Finset.mem_insert,
            Finset.mem_image]; tauto
        simpa [μ₀] using congrArg (fun s => ∑ _u ∈ s, (1 : ℝ)) hfilt
      rw [hrew, Finset.sum_const, nsmul_eq_mul, mul_one, hS_card]
      push_cast; rfl
    have hlb : ∀ v ∈ { v : ℝ | ∃ μ, IsLPFeasible (idPartMat r) μ ∧ ∑ u, μ u = v },
        (r : ℝ) + 1 ≤ v := by
      rintro v ⟨μ, hμ, rfl⟩
      calc (r : ℝ) + 1 = ∑ u ∈ S_supp, (1 : ℝ) := by rw [Finset.sum_const, nsmul_eq_mul, mul_one, hS_card]; push_cast; rfl
        _ ≤ ∑ u ∈ S_supp, μ u := by
            refine Finset.sum_le_sum fun u hu => ?_
            rcases Finset.mem_insert.mp hu with rfl | hu'
            · exact le_of_eq hμ.2.1.symm
            · rcases Finset.mem_image.mp hu' with ⟨i, _, rfl⟩
              have hi := hμ.2.2 i
              simp only [hW i, Finset.sum_singleton, add_zero, hcanon i, hμ.2.1] at hi
              exact le_of_eq hi
        _ ≤ ∑ u : Fin r → ZMod 2, μ u :=
            Finset.sum_le_univ_sum_of_nonneg hμ.1
    apply le_antisymm
    · exact csInf_le ⟨(r : ℝ) + 1, hlb⟩ ⟨μ₀, hfeas₀, hsum₀⟩
    · exact le_csInf ⟨(r : ℝ) + 1, μ₀, hfeas₀, hsum₀⟩ hlb
  -- Part B: `(I_r | *^T)`
  have hmr_star : minRank (idStarPartMat r) = r := by
    rw [lemma1_1_F2]
    intro I hI
    obtain ⟨i₀, hi₀⟩ := hI
    let j₀ : Fin (r + 1) := ⟨i₀.val, by omega⟩
    refine ⟨j₀, fun i _ => by by_cases h : i.val = j₀.val <;> simp [idStarPartMat, j₀, i₀.isLt, h], ?_⟩
    rw [Finset.sum_eq_single i₀]
    · simp [canonMat, idStarPartMat, j₀, i₀.isLt]
    · intro i _ hne
      have hval : i.val ≠ i₀.val := fun h => hne (Fin.ext h)
      simp [canonMat, idStarPartMat, j₀, i₀.isLt, hval]
    · intro h; exact (h hi₀).elim
  have hlp_star : fourierLP (idStarPartMat r) = (r : ℝ) + 1 := by
    let e_last : Fin (r + 1) → ZMod 2 := Pi.single ⟨r, by omega⟩ 1
    let e_i (i : Fin r) : Fin (r + 1) → ZMod 2 := Pi.single ⟨i.val, by omega⟩ 1
    have hW : ∀ i : Fin r, starSubspace (idStarPartMat r) i = {0, e_last} := by
      intro i; ext u
      simp only [starSubspace, Finset.mem_filter, Finset.mem_univ, true_and,
        Finset.mem_insert, Finset.mem_singleton]
      constructor
      · intro hu
        have hlt : ∀ j : Fin (r + 1), j.val < r → u j = 0 := fun j hj =>
          hu j (by by_cases h : i.val = j.val <;> simp [idStarPartMat, hj, h])
        rcases zmod2_eq_zero_or_one (u ⟨r, by omega⟩) with h0 | h1
        · left; funext j
          by_cases hj : j.val < r
          · exact hlt j hj
          · have : j = ⟨r, by omega⟩ := Fin.ext (by dsimp; omega)
            rw [this, h0]; rfl
        · right; funext j
          by_cases hj : j.val < r
          · have hne : j ≠ ⟨r, by omega⟩ := fun h => by
              have hv : j.val = r := congrArg Fin.val h; omega
            rw [hlt j hj]; simp [e_last, Pi.single_eq_of_ne hne]
          · have : j = ⟨r, by omega⟩ := Fin.ext (by dsimp; omega)
            rw [this, h1]; simp [e_last]
      · rintro (rfl | rfl) j hne
        · rfl
        · have hjlt : j.val < r := by
            by_contra hge; simp [idStarPartMat, hge] at hne
          have hne' : j ≠ ⟨r, by omega⟩ := fun h => by
            have hv : j.val = r := congrArg Fin.val h; omega
          simp [e_last, Pi.single_eq_of_ne hne']
    have hcanon : ∀ i : Fin r, canonMat (idStarPartMat r) i = e_i i := by
      intro i; funext j
      by_cases hj : j.val < r
      · by_cases hij : i.val = j.val
        · have heq : j = ⟨i.val, by omega⟩ := Fin.ext hij.symm
          rw [heq]; simp [canonMat, idStarPartMat, e_i, i.isLt]
        · have hne : j ≠ ⟨i.val, by omega⟩ := fun h => hij (congrArg Fin.val h).symm
          simp [canonMat, idStarPartMat, e_i, hj, hij, Pi.single_eq_of_ne hne]
      · have hne : j ≠ ⟨i.val, by omega⟩ := fun h => hj (by rw [h]; exact i.isLt)
        simp [canonMat, idStarPartMat, e_i, hj, Pi.single_eq_of_ne hne]
    have h0_ne_elast : (0 : Fin (r + 1) → ZMod 2) ≠ e_last := fun h => by
      have := congrFun h ⟨r, by omega⟩; simp [e_last] at this
    -- Feasible witness `μ₀`: `1` on `{0} ∪ {e_i | i : Fin r}`, `0` elsewhere
    let μ₀ : (Fin (r + 1) → ZMod 2) → ℝ := fun u =>
      if u = 0 ∨ ∃ i : Fin r, u = e_i i then 1 else 0
    have he_last_not : ∀ i : Fin r, e_last ≠ e_i i := by
      intro i h; have := congrFun h ⟨r, by omega⟩
      have hne : (⟨r, by omega⟩ : Fin (r + 1)) ≠ ⟨i.val, by omega⟩ := fun h' => by
        have := congrArg Fin.val h'; dsimp at this; omega
      simp [e_last, e_i, Pi.single_eq_of_ne hne] at this
    have he_add_not0 : ∀ i : Fin r, e_i i + e_last ≠ 0 := by
      intro i h; have := congrFun h ⟨r, by omega⟩
      have hne : (⟨r, by omega⟩ : Fin (r + 1)) ≠ ⟨i.val, by omega⟩ := fun h' => by
        have := congrArg Fin.val h'; dsimp at this; omega
      change e_i i ⟨r, by omega⟩ + e_last ⟨r, by omega⟩ = 0 at this
      simp [e_last, e_i, Pi.single_eq_of_ne hne] at this
    have he_add_not_ei : ∀ i j : Fin r, e_i i + e_last ≠ e_i j := by
      intro i j h; have := congrFun h ⟨r, by omega⟩
      have hnei : (⟨r, by omega⟩ : Fin (r + 1)) ≠ ⟨i.val, by omega⟩ := fun h' => by
        have := congrArg Fin.val h'; dsimp at this; omega
      have hnej : (⟨r, by omega⟩ : Fin (r + 1)) ≠ ⟨j.val, by omega⟩ := fun h' => by
        have := congrArg Fin.val h'; dsimp at this; omega
      change e_i i ⟨r, by omega⟩ + e_last ⟨r, by omega⟩ = e_i j ⟨r, by omega⟩ at this
      simp [e_last, e_i, Pi.single_eq_of_ne hnei, Pi.single_eq_of_ne hnej] at this
    have hfeas₀ : IsLPFeasible (idStarPartMat r) μ₀ := by
      refine ⟨fun u => by dsimp only [μ₀]; split_ifs <;> norm_num, by simp [μ₀], fun i => ?_⟩
      rw [hW i, hcanon i, Finset.sum_pair h0_ne_elast, Finset.sum_pair h0_ne_elast]
      have h1 : μ₀ 0 = 1 := by simp [μ₀]
      have h2 : μ₀ e_last = 0 := by simp [μ₀, h0_ne_elast.symm, he_last_not]
      have h3 : μ₀ (e_i i + 0) = 1 := by
        rw [add_zero]; dsimp only [μ₀]; split_ifs with h
        · rfl
        · exact absurd (Or.inr ⟨i, rfl⟩) h
      have h4 : μ₀ (e_i i + e_last) = 0 := by simp [μ₀, he_add_not0 i, he_add_not_ei i]
      rw [h1, h2, h3, h4]
    let S_supp : Finset (Fin (r + 1) → ZMod 2) := insert 0 (Finset.univ.image e_i)
    have h0_notin : (0 : Fin (r + 1) → ZMod 2) ∉ Finset.univ.image e_i := by
      intro h; rcases Finset.mem_image.mp h with ⟨i, _, hi⟩
      have := congrFun hi ⟨i.val, by omega⟩; simp [e_i] at this
    have hinj : Function.Injective e_i := by
      intro i j hij
      by_contra hne
      have hne' : (⟨i.val, by omega⟩ : Fin (r + 1)) ≠ ⟨j.val, by omega⟩ := fun h =>
        hne (Fin.ext (by simpa using congrArg Fin.val h))
      have := congrFun hij ⟨i.val, by omega⟩; simp [e_i, Pi.single_eq_of_ne hne'] at this
    have hS_card : S_supp.card = r + 1 := by
      rw [Finset.card_insert_of_notMem h0_notin, Finset.card_image_of_injective _ hinj,
          Finset.card_univ, Fintype.card_fin]
    have hsum₀ : (∑ u : Fin (r + 1) → ZMod 2, μ₀ u) = (r : ℝ) + 1 := by
      have hrew : (∑ u : Fin (r + 1) → ZMod 2, μ₀ u) = ∑ u ∈ S_supp, (1 : ℝ) := by
        rw [← Finset.sum_filter]
        have hfilt : Finset.univ.filter (fun u : Fin (r + 1) → ZMod 2 => u = 0 ∨ ∃ i : Fin r, u = e_i i) =
            S_supp := by
          ext u; simp only [Finset.mem_filter, Finset.mem_univ, true_and, S_supp, Finset.mem_insert,
            Finset.mem_image]; tauto
        simpa [μ₀] using congrArg (fun s => ∑ _u ∈ s, (1 : ℝ)) hfilt
      rw [hrew, Finset.sum_const, nsmul_eq_mul, mul_one, hS_card]; push_cast; rfl
    -- Lower bound: `{0}` and the `r` pairs `{e_i, e_i + e_last}` are pairwise disjoint
    have hlb : ∀ v ∈ { v : ℝ | ∃ μ, IsLPFeasible (idStarPartMat r) μ ∧ ∑ u, μ u = v },
        (r : ℝ) + 1 ≤ v := by
      rintro v ⟨μ, hμ, rfl⟩
      let B : Fin r → Finset (Fin (r + 1) → ZMod 2) := fun i => {e_i i, e_i i + e_last}
      have hB_pair : ∀ i : Fin r, e_i i ≠ e_i i + e_last := fun i h =>
        h0_ne_elast (by have := congrArg (fun v => v + e_i i) h; funext j; have := congrFun this j
                        change e_i i j + e_i i j = (e_i i j + e_last j) + e_i i j at this
                        rw [zmod2_add_self, add_comm (e_i i j), add_assoc, zmod2_add_self, add_zero] at this
                        exact this)
      have hB_disj : ∀ i₁ i₂ : Fin r, i₁ ≠ i₂ → Disjoint (B i₁) (B i₂) := by
        intro i₁ i₂ hne
        rw [Finset.disjoint_left]
        intro u hu₁ hu₂
        simp only [B, Finset.mem_insert, Finset.mem_singleton] at hu₁ hu₂
        rcases hu₁ with rfl | rfl <;> rcases hu₂ with h | h
        · exact hne (hinj h)
        · exact he_add_not_ei i₂ i₁ h.symm
        · exact he_add_not_ei i₁ i₂ h
        · have heq : e_i i₁ = e_i i₂ := add_right_cancel h
          exact hne (hinj heq)
      have h0_disj : ∀ i : Fin r, (0 : Fin (r + 1) → ZMod 2) ∉ B i := by
        intro i h0
        simp only [B, Finset.mem_insert, Finset.mem_singleton] at h0
        rcases h0 with h | h
        · exact h0_notin (Finset.mem_image.mpr ⟨i, Finset.mem_univ i, h.symm⟩)
        · exact he_add_not0 i h.symm
      have hB_sum : ∀ i : Fin r, 1 ≤ ∑ u ∈ B i, μ u := by
        intro i
        have hi := hμ.2.2 i
        rw [hW i, hcanon i, Finset.sum_pair h0_ne_elast, Finset.sum_pair h0_ne_elast, add_zero,
            hμ.2.1] at hi
        rw [Finset.sum_pair (hB_pair i), ← hi]
        linarith [hμ.1 e_last]
      have hbi : ∑ u ∈ insert 0 (Finset.univ.biUnion B), μ u =
          μ 0 + ∑ i : Fin r, ∑ u ∈ B i, μ u := by
        have h0not : (0 : Fin (r + 1) → ZMod 2) ∉ Finset.univ.biUnion B := by
          intro h; rcases Finset.mem_biUnion.mp h with ⟨i, _, hi⟩; exact h0_disj i hi
        rw [Finset.sum_insert h0not, Finset.sum_biUnion (fun i₁ _ i₂ _ hne => hB_disj i₁ i₂ hne)]
      calc (r : ℝ) + 1 = 1 + ∑ _i : Fin r, (1 : ℝ) := by simp; ring
        _ ≤ μ 0 + ∑ i : Fin r, ∑ u ∈ B i, μ u := by
            rw [hμ.2.1]; exact add_le_add le_rfl (Finset.sum_le_sum fun i _ => hB_sum i)
        _ = ∑ u ∈ insert 0 (Finset.univ.biUnion B), μ u := hbi.symm
        _ ≤ ∑ u : Fin (r + 1) → ZMod 2, μ u := Finset.sum_le_univ_sum_of_nonneg hμ.1
    apply le_antisymm
    · exact csInf_le ⟨(r : ℝ) + 1, hlb⟩ ⟨μ₀, hfeas₀, hsum₀⟩
    · exact le_csInf ⟨(r : ℝ) + 1, μ₀, hfeas₀, hsum₀⟩ hlb
  exact ⟨hmr_id, hlp_id, hmr_star, hlp_star⟩

end OpenMath.JuknaSchnitgerMinRank

#print axioms OpenMath.JuknaSchnitgerMinRank.thm5_2_cayley
#print axioms OpenMath.JuknaSchnitgerMinRank.lemma1_1_field
#print axioms OpenMath.JuknaSchnitgerMinRank.lemma1_1_F2
#print axioms OpenMath.JuknaSchnitgerMinRank.remark1_1_fiber_equidist
#print axioms OpenMath.JuknaSchnitgerMinRank.theorem1_fiber_F2
#print axioms OpenMath.JuknaSchnitgerMinRank.theorem1_problem_9_5
#print axioms OpenMath.JuknaSchnitgerMinRank.theorem1_unconditional_mrRow
#print axioms OpenMath.JuknaSchnitgerMinRank.lemma2_1_triangleFree_clique4
#print axioms OpenMath.JuknaSchnitgerMinRank.lemma2_2_triangleFree_minRank
#print axioms OpenMath.JuknaSchnitgerMinRank.theorem2_problem_9_4
#print axioms OpenMath.JuknaSchnitgerMinRank.lemma3_1_graphMat_mr
#print axioms OpenMath.JuknaSchnitgerMinRank.lemma3_2_upper_bound
#print axioms OpenMath.JuknaSchnitgerMinRank.lemma3_2_haemers_bridge
#print axioms OpenMath.JuknaSchnitgerMinRank.theorem3_1_poly_gap
#print axioms OpenMath.JuknaSchnitgerMinRank.theorem3_2_sqrt_log_gap
#print axioms OpenMath.JuknaSchnitgerMinRank.theorem3_3_conditional_near_linear
#print axioms OpenMath.JuknaSchnitgerMinRank.fourierLP_le_two_pow_div_opt
#print axioms OpenMath.JuknaSchnitgerMinRank.prop4_fourier_lp_collapse
