import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Algebra.MvPolynomial.Basic
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.RingTheory.Localization.FractionRing
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases

/-!
# Unconditional Refutation of the 'Determinant of Immanants' Conjecture (Agrawal–Saha–Saptharishi–Saxena 2011)

This file provides a complete, self-contained, zero-custom-axiom Lean 4 formalization of the proof in
`targets/agrawal-1111.0582-det-immanants-jacobian/PROOF.md`, unconditionally refuting
`Conjecture \ref{conj:minor-conjecture}` from:

> Manindra Agrawal, Chandan Saha, Ramprasad Saptharishi, and Nitin Saxena,
> *"Jacobian hits circuits: Hitting-sets, lower bounds for depth-$D$ occur-$k$ formulas &
> depth-$3$ transcendence degree-$k$ circuits"*, `arXiv:1111.0582v1` (Nov 2011) /
> *STOC 2012* (`10.1145/2213977.2214033`) / *SIAM J. Comput.* 45(4):1533–1562 (2016),
> Section 6 (`jacobian.tex` L1198–1209) & Appendix C (`jacobian.tex` L1895–1907).

Main results formalized:
- `lemma1_jacobi_complementary_minor`: Jacobi's Complementary Minor Identity
  `M.det * (R.submatrix I I).det = principalMinor M I` for any `M * R = 1` over any commutative ring.
- `pderiv_principalMinor`: Exact symbolic diagonal derivative
  `∂ M_I / ∂ x_{y,y} = M_{I ∪ {y}}` for `y ∉ I` over any commutative ring.
- `theorem1_trdeg_le` & `theorem1_algebraic_dependent`: Global transcendence degree bound
  `trdeg_F F[M(S_t)] ≤ k^2 + 1` over every field `F`, forcing algebraic dependence whenever
  `m = ∏ |S_r| > k^2 + 1`.
- `theorem2_jacobian_factorization` & `theorem2_jacobian_rank_le`: Exact characteristic-free
  rank factorization `J_{y_m}(M(S_t)) = det(M) • (U * V)` over `F(x_{ij})` of rank at most
  `W(S_t) = 1 + k^2 - ∑ |S_r|(|S_r| - 1)`.
- `theorem2_jacobian_det_zero_int` & `theorem2_jacobian_det_zero_any_ring_and_projection`:
  Whenever `m > W(S_t)`, `det J_{y_m}(M'(S_t)) = 0` identically in `ℤ[x_{ij}]` AND over EVERY
  commutative ring `R` and EVERY entrywise constant projection `M'` of `M` (including `c = 0`).
- `counterexample_3_4_4_4` (`k = 15, m = 192 > W = 184`, all `n ≥ 207`),
  `counterexample_3_3_3_3_3` (`k = 15, m = 243 > k^2 + 1 = 226 > W = 196`, all `n ≥ 258`),
  `counterexample_2_2_4_16_256` (`k = 280, m = 65536 > W = 12865`, all `n ≥ 65816`),
  and `refutation_minor_conjecture`.
-/

namespace OpenMath.Agrawal2011DetImmanants

open Classical
open scoped BigOperators
noncomputable section

/-! ## §1. Symbolic Matrices, Projections, Principal Minors, Partitions, and Jacobians -/

/-- The generic `n × n` symbolic matrix `M = (x_{i,j})` over `R[x_{i,j}]`. -/
def symbolicMatrix (R : Type*) [CommRing R] (n : ℕ) :
    Matrix (Fin n) (Fin n) (MvPolynomial (Fin n × Fin n) R) :=
  Matrix.of fun i j => MvPolynomial.X (i, j)

/-- A projection entrywise map setting entries with `ρ (i, j) = some a` to constant `C a` and
leaving entries with `ρ (i, j) = none` as the indeterminate `X (i, j)`. -/
def projEntry {R : Type*} [CommRing R] {n : ℕ} (ρ : Fin n × Fin n → Option R)
    (p : Fin n × Fin n) : MvPolynomial (Fin n × Fin n) R :=
  match ρ p with
  | some a => MvPolynomial.C a
  | none => MvPolynomial.X p

/-- The projected matrix `M'` obtained from `M = (x_{i,j})` by setting entries specified by `ρ`
to constants in `R`. In particular, `projMatrix (fun _ => none) = symbolicMatrix R n` (`c = 0`). -/
def projMatrix {R : Type*} [CommRing R] {n : ℕ} (ρ : Fin n × Fin n → Option R) :
    Matrix (Fin n) (Fin n) (MvPolynomial (Fin n × Fin n) R) :=
  Matrix.of fun i j => projEntry ρ (i, j)

lemma projMatrix_none (R : Type*) [CommRing R] (n : ℕ) :
    projMatrix (R := R) (n := n) (fun _ => none) = symbolicMatrix R n := rfl

lemma projMatrix_eq_map_aeval {R : Type*} [CommRing R] {n : ℕ} (ρ : Fin n × Fin n → Option R) :
    projMatrix ρ = (symbolicMatrix R n).map (MvPolynomial.aeval (projEntry ρ)) := by
  ext i j
  simp [projMatrix, symbolicMatrix]

/-- The principal minor `M_I := det(A_{[n] \ I, [n] \ I})` obtained by deleting rows and columns
indexed by pivot set `I ⊆ Fin n`. -/
def principalMinor {A : Type*} [CommRing A] {n : ℕ} (M : Matrix (Fin n) (Fin n) A)
    (I : Finset (Fin n)) : A :=
  (M.submatrix (fun i : {x : Fin n // x ∉ I} => i.val)
    (fun j : {x : Fin n // x ∉ I} => j.val)).det

lemma map_principalMinor {A B : Type*} [CommRing A] [CommRing B] {n : ℕ}
    (φ : A →+* B) (M : Matrix (Fin n) (Fin n) A) (I : Finset (Fin n)) :
    φ (principalMinor M I) = principalMinor (M.map φ) I := by
  unfold principalMinor
  rw [RingHom.map_det]
  rfl

/-- A partition `S_1, ..., S_t` of a subset `X_k = ⋃_r S_r ⊆ Fin n` into `t` pairwise disjoint
nonempty blocks. -/
structure BlockPartition (n t : ℕ) where
  blocks : Fin t → Finset (Fin n)
  nonempty : ∀ r : Fin t, (blocks r).Nonempty
  pairwiseDisjoint : Pairwise fun r₁ r₂ => Disjoint (blocks r₁) (blocks r₂)

namespace BlockPartition

/-- The union `X_k = ⋃_{r=1}^t S_r ⊆ Fin n`. -/
def support {n t : ℕ} (P : BlockPartition n t) : Finset (Fin n) :=
  Finset.univ.biUnion P.blocks

/-- The total number of partitioned diagonal variables `k = |X_k| = ∑_r |S_r|`. -/
def totalSize {n t : ℕ} (P : BlockPartition n t) : ℕ :=
  P.support.card

lemma totalSize_eq_sum {n t : ℕ} (P : BlockPartition n t) :
    P.totalSize = ∑ r : Fin t, (P.blocks r).card := by
  unfold totalSize support
  exact Finset.card_biUnion fun r₁ _ r₂ _ hne => P.pairwiseDisjoint hne

/-- The set of pivot `t`-tuples `B ∈ S_1 × ... × S_t`. -/
abbrev PivotTuple {n t : ℕ} (P : BlockPartition n t) : Type :=
  ∀ r : Fin t, {x : Fin n // x ∈ P.blocks r}

lemma card_pivotTuple {n t : ℕ} (P : BlockPartition n t) :
    Fintype.card P.PivotTuple = ∏ r : Fin t, (P.blocks r).card := by
  simp [PivotTuple, Fintype.card_pi, Fintype.card_coe]

/-- The `t`-element pivot subset of `Fin n` corresponding to a tuple `b ∈ S_1 × ... × S_t`. -/
def pivotSet {n t : ℕ} (P : BlockPartition n t) (b : P.PivotTuple) : Finset (Fin n) :=
  Finset.univ.image fun r : Fin t => (b r).val

lemma pivotSet_subset_support {n t : ℕ} (P : BlockPartition n t) (b : P.PivotTuple) :
    P.pivotSet b ⊆ P.support := by
  intro x hx
  rcases Finset.mem_image.mp hx with ⟨r, _, rfl⟩
  exact Finset.mem_biUnion.mpr ⟨r, Finset.mem_univ r, (b r).property⟩

lemma pivotTuple_val_injective {n t : ℕ} (P : BlockPartition n t) (b : P.PivotTuple) :
    Function.Injective (fun r : Fin t => (b r).val) := by
  intro r₁ r₂ hEq
  dsimp only at hEq
  by_contra hne
  exact Finset.disjoint_left.mp (P.pairwiseDisjoint hne) (b r₁).property (hEq ▸ (b r₂).property)

lemma card_pivotSet {n t : ℕ} (P : BlockPartition n t) (b : P.PivotTuple) :
    (P.pivotSet b).card = t := by
  unfold pivotSet
  rw [Finset.card_image_of_injective _ (P.pivotTuple_val_injective b), Finset.card_univ,
    Fintype.card_fin]

/-- Ordered pairs `(p, q) ∈ X_k × X_k` that can co-occur in a single pivot tuple `b ∈ S_1 × ... × S_t`:
either `p = q`, or `p` and `q` lie in distinct blocks `S_a ≠ S_b`. -/
def pairSet {n t : ℕ} (P : BlockPartition n t) : Finset (Fin n × Fin n) :=
  (P.support ×ˢ P.support).filter fun pq =>
    pq.1 = pq.2 ∨ ∃ r₁ r₂ : Fin t, r₁ ≠ r₂ ∧ pq.1 ∈ P.blocks r₁ ∧ pq.2 ∈ P.blocks r₂

/-- The rank upper bound `W(S_t) = 1 + |P| = 1 + k^2 - ∑_r |S_r|(|S_r| - 1)`. -/
def rankBound {n t : ℕ} (P : BlockPartition n t) : ℕ :=
  1 + P.pairSet.card

lemma mem_pairSet_of_mem_pivotSet {n t : ℕ} (P : BlockPartition n t) (b : P.PivotTuple)
    {p q : Fin n} (hp : p ∈ P.pivotSet b) (hq : q ∈ P.pivotSet b) :
    (p, q) ∈ P.pairSet := by
  refine Finset.mem_filter.mpr ⟨Finset.mem_product.mpr
    ⟨P.pivotSet_subset_support b hp, P.pivotSet_subset_support b hq⟩, ?_⟩
  rcases Finset.mem_image.mp hp with ⟨r₁, _, rfl⟩
  rcases Finset.mem_image.mp hq with ⟨r₂, _, rfl⟩
  by_cases hEq : r₁ = r₂
  · subst hEq; exact Or.inl rfl
  · exact Or.inr ⟨r₁, r₂, hEq, (b r₁).property, (b r₂).property⟩

lemma rankBound_add_sameBlock {n t : ℕ} (P : BlockPartition n t) :
    P.rankBound + ∑ r : Fin t, (P.blocks r).card * ((P.blocks r).card - 1) =
      1 + P.totalSize ^ 2 := by
  let sameOff : Finset (Fin n × Fin n) :=
    Finset.univ.biUnion fun r : Fin t =>
      (P.blocks r ×ˢ P.blocks r).filter fun pq => pq.1 ≠ pq.2
  have hdisj : Disjoint P.pairSet sameOff := by
    rw [Finset.disjoint_left]
    intro pq h1 h2
    rcases Finset.mem_filter.mp h1 with ⟨_, hcond⟩
    rcases Finset.mem_biUnion.mp h2 with ⟨r, _, hr⟩
    rcases Finset.mem_filter.mp hr with ⟨hprod, hne⟩
    rcases Finset.mem_product.mp hprod with ⟨hp, hq⟩
    rcases hcond with hEq | ⟨r₁, r₂, hrne, hp1, hq2⟩
    · exact hne hEq
    · have h1r : r₁ = r := by
        by_contra h
        exact Finset.disjoint_left.mp (P.pairwiseDisjoint h) hp1 hp
      have h2r : r₂ = r := by
        by_contra h
        exact Finset.disjoint_left.mp (P.pairwiseDisjoint h) hq2 hq
      exact hrne (h1r.trans h2r.symm)
  have hunion : P.pairSet ∪ sameOff = P.support ×ˢ P.support := by
    ext ⟨p, q⟩
    simp only [Finset.mem_union, Finset.mem_product]
    constructor
    · rintro (h1 | h2)
      · exact Finset.mem_product.mp (Finset.mem_filter.mp h1).1
      · rcases Finset.mem_biUnion.mp h2 with ⟨r, _, hr⟩
        rcases Finset.mem_product.mp (Finset.mem_filter.mp hr).1 with ⟨hp, hq⟩
        exact ⟨Finset.mem_biUnion.mpr ⟨r, Finset.mem_univ r, hp⟩,
               Finset.mem_biUnion.mpr ⟨r, Finset.mem_univ r, hq⟩⟩
    · rintro ⟨hp, hq⟩
      rcases Finset.mem_biUnion.mp hp with ⟨r₁, _, hp1⟩
      rcases Finset.mem_biUnion.mp hq with ⟨r₂, _, hq2⟩
      by_cases hEq : p = q
      · exact Or.inl (Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hp, hq⟩, Or.inl hEq⟩)
      · by_cases hr : r₁ = r₂
        · subst hr
          exact Or.inr (Finset.mem_biUnion.mpr ⟨r₁, Finset.mem_univ r₁,
            Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hp1, hq2⟩, hEq⟩⟩)
        · exact Or.inl (Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hp, hq⟩,
            Or.inr ⟨r₁, r₂, hr, hp1, hq2⟩⟩)
  have hsame_card : sameOff.card = ∑ r : Fin t, (P.blocks r).card * ((P.blocks r).card - 1) := by
    have hpw : ∀ r₁ ∈ (Finset.univ : Finset (Fin t)), ∀ r₂ ∈ (Finset.univ : Finset (Fin t)),
        r₁ ≠ r₂ → Disjoint
          ((P.blocks r₁ ×ˢ P.blocks r₁).filter fun pq => pq.1 ≠ pq.2)
          ((P.blocks r₂ ×ˢ P.blocks r₂).filter fun pq => pq.1 ≠ pq.2) := by
      intro r₁ _ r₂ _ hne
      rw [Finset.disjoint_left]
      intro pq h1 h2
      have hp1 : pq.1 ∈ P.blocks r₁ := (Finset.mem_product.mp (Finset.mem_filter.mp h1).1).1
      have hp2 : pq.1 ∈ P.blocks r₂ := (Finset.mem_product.mp (Finset.mem_filter.mp h2).1).1
      exact Finset.disjoint_left.mp (P.pairwiseDisjoint hne) hp1 hp2
    rw [Finset.card_biUnion hpw]
    refine Finset.sum_congr rfl fun r _ => ?_
    let S := P.blocks r
    let diag : Finset (Fin n × Fin n) := S.image fun x => (x, x)
    have hdiag_card : diag.card = S.card := by
      refine Finset.card_image_of_injective S fun a b h => (Prod.mk.inj h).1
    have hdisj_d : Disjoint ((S ×ˢ S).filter fun pq => pq.1 ≠ pq.2) diag := by
      rw [Finset.disjoint_left]
      intro pq h1 h2
      rcases Finset.mem_image.mp h2 with ⟨x, _, rfl⟩
      exact (Finset.mem_filter.mp h1).2 rfl
    have hunion_d : ((S ×ˢ S).filter fun pq => pq.1 ≠ pq.2) ∪ diag = S ×ˢ S := by
      ext ⟨a, b⟩
      simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_product, diag, Finset.mem_image]
      constructor
      · rintro (⟨h, _⟩ | ⟨x, hx, hEq⟩)
        · exact h
        · rcases Prod.mk.inj hEq with ⟨rfl, rfl⟩; exact ⟨hx, hx⟩
      · rintro ⟨ha, hb⟩
        by_cases hEq : a = b
        · subst hEq; exact Or.inr ⟨a, ha, rfl⟩
        · exact Or.inl ⟨⟨ha, hb⟩, hEq⟩
    have hsum_d : ((S ×ˢ S).filter fun pq => pq.1 ≠ pq.2).card + S.card = S.card * S.card := by
      calc ((S ×ˢ S).filter fun pq => pq.1 ≠ pq.2).card + S.card
          = ((S ×ˢ S).filter fun pq => pq.1 ≠ pq.2).card + diag.card := by rw [hdiag_card]
        _ = (((S ×ˢ S).filter fun pq => pq.1 ≠ pq.2) ∪ diag).card :=
            (Finset.card_union_of_disjoint hdisj_d).symm
        _ = (S ×ˢ S).card := by rw [hunion_d]
        _ = S.card * S.card := Finset.card_product S S
    have hmul : S.card * (S.card - 1) + S.card = S.card * S.card := by
      cases hc : S.card with
      | zero => simp
      | succ c => simp [Nat.mul_succ]
    dsimp only [S] at hsum_d hmul
    omega
  have hcard_tot : P.pairSet.card + sameOff.card = P.totalSize ^ 2 := by
    calc P.pairSet.card + sameOff.card
        = (P.pairSet ∪ sameOff).card := (Finset.card_union_of_disjoint hdisj).symm
      _ = (P.support ×ˢ P.support).card := by rw [hunion]
      _ = P.support.card * P.support.card := Finset.card_product _ _
      _ = P.totalSize ^ 2 := by unfold totalSize; ring
  unfold rankBound
  rw [← hsame_card]
  omega

lemma rankBound_eq_sub {n t : ℕ} (P : BlockPartition n t) :
    P.rankBound = 1 + P.totalSize ^ 2 - ∑ r : Fin t, (P.blocks r).card * ((P.blocks r).card - 1) := by
  have h := P.rankBound_add_sameBlock
  omega

end BlockPartition

/-- The family `M(S_t) = { M_B : B ∈ S_1 × ... × S_t }` of `t`-th order principal minors of `A`. -/
def minorFamily {A : Type*} [CommRing A] {n t : ℕ} (M : Matrix (Fin n) (Fin n) A)
    (P : BlockPartition n t) : P.PivotTuple → A :=
  fun b => principalMinor M (P.pivotSet b)

/-- The Jacobian matrix `(∂ M_B / ∂ x_{y,y})_{B ∈ S_1 × ... × S_t, y ∈ Y}` with respect to the
diagonal variables indexed by `Y ⊆ Fin n`. -/
def jacobianMatrix {R : Type*} [CommRing R] {n t : ℕ}
    (A : Matrix (Fin n) (Fin n) (MvPolynomial (Fin n × Fin n) R))
    (P : BlockPartition n t) (Y : Finset (Fin n)) :
    Matrix P.PivotTuple {y : Fin n // y ∈ Y} (MvPolynomial (Fin n × Fin n) R) :=
  Matrix.of fun b y => MvPolynomial.pderiv (y.val, y.val) (principalMinor A (P.pivotSet b))

/-- The `m × m` Jacobian determinant `J_{y_m}(M(S_t))` with respect to a set `Y` of `m` diagonal
variables (ordered via any bijection `eY : P.PivotTuple ≃ {y // y ∈ Y}`). -/
def jacobianMinor {R : Type*} [CommRing R] {n t : ℕ}
    (A : Matrix (Fin n) (Fin n) (MvPolynomial (Fin n × Fin n) R))
    (P : BlockPartition n t) (Y : Finset (Fin n))
    (eY : P.PivotTuple ≃ {y : Fin n // y ∈ Y}) :
    MvPolynomial (Fin n × Fin n) R :=
  ((jacobianMatrix A P Y).submatrix id eY).det

/-! ## §2. Partial Derivative of a Principal Minor (`∂ M_I / ∂ x_{y,y} = M_{I ∪ {y}}`) -/

/-- Helper: if `pderiv v (f i) = 0` for all `i ∈ s`, then `pderiv v (∏ i ∈ s, f i) = 0`. -/
lemma pderiv_prod_eq_zero {R σ α : Type*} [CommRing R] {v : σ} {s : Finset α}
    {f : α → MvPolynomial σ R} (h : ∀ i ∈ s, MvPolynomial.pderiv v (f i) = 0) :
    MvPolynomial.pderiv v (∏ i ∈ s, f i) = 0 := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.prod_insert ha, MvPolynomial.pderiv_mul]
    rw [h a (Finset.mem_insert_self a s),
      ih (fun i hi => h i (Finset.mem_insert_of_mem hi))]
    simp

/-- Helper: if `pderiv v (A i j) = 0` for every entry `(i, j)`, then `pderiv v A.det = 0`. -/
lemma pderiv_det_eq_zero {R σ α : Type*} [CommRing R] [Fintype α] [DecidableEq α]
    {v : σ} {A : Matrix α α (MvPolynomial σ R)}
    (h : ∀ i j : α, MvPolynomial.pderiv v (A i j) = 0) :
    MvPolynomial.pderiv v A.det = 0 := by
  rw [Matrix.det_apply, map_sum]
  refine Finset.sum_eq_zero fun π _ => ?_
  rw [Units.smul_def, map_zsmul]
  have hprod : MvPolynomial.pderiv v (∏ i : α, A (π i) i) = 0 :=
    pderiv_prod_eq_zero fun i _ => h (π i) i
  rw [hprod, smul_zero]

/-- Exact symbolic derivative identity (`PROOF.md` §3):
for every commutative ring `R`, `I ⊆ Fin n`, and `y ∉ I`,
`∂ / ∂ x_{y,y} (principalMinor (symbolicMatrix R n) I) = principalMinor (symbolicMatrix R n) (insert y I)`. -/
theorem pderiv_principalMinor (R : Type*) [CommRing R] {n : ℕ}
    (I : Finset (Fin n)) {y : Fin n} (hy : y ∉ I) :
    MvPolynomial.pderiv (y, y) (principalMinor (symbolicMatrix R n) I) =
      principalMinor (symbolicMatrix R n) (insert y I) := by
  let Ic := {x : Fin n // x ∉ I}
  let Icy := {x : Fin n // x ∉ insert y I}
  let y₀ : Ic := ⟨y, hy⟩
  let m := Fintype.card Icy
  let e' : Fin m ≃ Icy := (Fintype.equivFin Icy).symm
  -- Equivalence `Fin (m + 1) ≃ Ic` sending `0 ↦ y₀` and `r.succ ↦ e' r`
  have hmem_of_Icy : ∀ z : Icy, z.val ∉ I := fun z h => z.property (Finset.mem_insert_of_mem h)
  have hne_of_Icy : ∀ z : Icy, z.val ≠ y := fun z h =>
    z.property (by rw [h]; exact Finset.mem_insert_self y I)
  let toIc : Fin (m + 1) → Ic :=
    Fin.cases y₀ fun r => ⟨(e' r).val, hmem_of_Icy (e' r)⟩
  let fromIc : Ic → Fin (m + 1) := fun z =>
    if h : z.val = y then 0
    else (e'.symm ⟨z.val, fun hm => by
      rcases Finset.mem_insert.mp hm with rfl | hI
      · exact h rfl
      · exact z.property hI⟩).succ
  let e : Fin (m + 1) ≃ Ic :=
    { toFun := toIc
      invFun := fromIc
      left_inv := fun idx => by
        refine Fin.cases ?_ (fun r => ?_) idx
        · simp [toIc, fromIc, y₀]
        · have hne : (e' r).val ≠ y := hne_of_Icy (e' r)
          simp only [toIc, fromIc, Fin.cases_succ, hne, ↓reduceDIte]
          congr 1
          exact e'.symm_apply_apply r
      right_inv := fun z => by
        dsimp only [toIc, fromIc]
        split_ifs with h
        · exact Subtype.ext h.symm
        · exact Subtype.ext (by simp [e'.apply_symm_apply]) }
  -- Reindex `M_{Ic, Ic}` to `A : Matrix (Fin (m + 1)) (Fin (m + 1)) _`
  let M_Ic : Matrix Ic Ic (MvPolynomial (Fin n × Fin n) R) :=
    (symbolicMatrix R n).submatrix Subtype.val Subtype.val
  let A : Matrix (Fin (m + 1)) (Fin (m + 1)) (MvPolynomial (Fin n × Fin n) R) :=
    M_Ic.submatrix e e
  have hdet_eq : principalMinor (symbolicMatrix R n) I = A.det :=
    (Matrix.det_submatrix_equiv_self e M_Ic).symm
  have hsub_eq : principalMinor (symbolicMatrix R n) (insert y I) =
      (A.submatrix Fin.succ Fin.succ).det := by
    have hmat : A.submatrix Fin.succ Fin.succ =
        ((symbolicMatrix R n).submatrix (fun i : Icy => i.val) (fun j : Icy => j.val)).submatrix e' e' := by
      ext r c
      simp [A, M_Ic, e, toIc, symbolicMatrix]
    rw [hmat, Matrix.det_submatrix_equiv_self e']
    rfl
  rw [hdet_eq, hsub_eq, Matrix.det_succ_row_zero A, map_sum, Fin.sum_univ_succ]
  -- Term `j = 0`: `(-1)^0 * A 0 0 * det(A.submatrix Fin.succ Fin.succ)`
  have hA00 : A 0 0 = MvPolynomial.X (y, y) := by
    simp [A, M_Ic, e, toIc, y₀, symbolicMatrix]
  have hsub_zero : ∀ i j : Fin m,
      MvPolynomial.pderiv (y, y) ((A.submatrix Fin.succ Fin.succ) i j) = 0 := by
    intro i j
    have hne : ((e i.succ).val, (e j.succ).val) ≠ (y, y) := fun h =>
      hne_of_Icy (e' i) (Prod.mk.inj h).1
    exact MvPolynomial.pderiv_X_of_ne hne
  have hterm0 : MvPolynomial.pderiv (y, y)
      ((-1 : MvPolynomial (Fin n × Fin n) R) ^ (0 : Fin (m + 1)).val * A 0 0 *
        (A.submatrix Fin.succ (0 : Fin (m + 1)).succAbove).det) =
      (A.submatrix Fin.succ Fin.succ).det := by
    simp only [Fin.val_zero, pow_zero, one_mul, Fin.succAbove_zero, hA00,
      MvPolynomial.pderiv_mul, MvPolynomial.pderiv_X_self,
      pderiv_det_eq_zero hsub_zero, mul_zero, add_zero]
  -- Terms `j = r.succ`: both `A 0 r.succ` and every entry of `A.submatrix Fin.succ r.succ.succAbove` avoid `(y, y)`!
  have hrest : ∀ r : Fin m,
      MvPolynomial.pderiv (y, y)
        ((-1 : MvPolynomial (Fin n × Fin n) R) ^ r.succ.val * A 0 r.succ *
          (A.submatrix Fin.succ r.succ.succAbove).det) = 0 := by
    intro r
    have hA0r : MvPolynomial.pderiv (y, y) (A 0 r.succ) = 0 := by
      have hne : ((e 0).val, (e r.succ).val) ≠ (y, y) := fun h =>
        hne_of_Icy (e' r) (Prod.mk.inj h).2
      exact MvPolynomial.pderiv_X_of_ne hne
    have hmin : MvPolynomial.pderiv (y, y) (A.submatrix Fin.succ r.succ.succAbove).det = 0 := by
      refine pderiv_det_eq_zero fun i j => ?_
      have hne : ((e i.succ).val, (e (r.succ.succAbove j)).val) ≠ (y, y) := fun h =>
        hne_of_Icy (e' i) (Prod.mk.inj h).1
      exact MvPolynomial.pderiv_X_of_ne hne
    have hsign : MvPolynomial.pderiv (y, y)
        ((-1 : MvPolynomial (Fin n × Fin n) R) ^ r.succ.val) = 0 := by
      have hC : ((-1 : MvPolynomial (Fin n × Fin n) R) ^ r.succ.val) =
          MvPolynomial.C ((-1 : R) ^ r.succ.val) := by
        simp [map_pow]
      rw [hC, MvPolynomial.pderiv_C]
    rw [MvPolynomial.pderiv_mul, MvPolynomial.pderiv_mul, hsign, hA0r, hmin]
    simp
  rw [hterm0, Finset.sum_eq_zero fun r _ => hrest r, add_zero]

/-! ## §3. Lemma 1: Jacobi Complementary Minor Identity -/

/-- **Lemma 1 (`PROOF.md` Lemma 1, Jacobi Complementary Minor Identity):**
For any commutative ring `A`, any `M, R : Matrix (Fin n) (Fin n) A` with `M * R = 1`, and any
subset `I ⊆ Fin n`,
`M.det * (R.submatrix I I).det = principalMinor M I`. -/
theorem lemma1_jacobi_complementary_minor {A : Type*} [CommRing A] {n : ℕ}
    (M R : Matrix (Fin n) (Fin n) A) (hMR : M * R = 1) (I : Finset (Fin n)) :
    M.det * (R.submatrix (fun i : {x : Fin n // x ∈ I} => i.val)
      (fun j : {x : Fin n // x ∈ I} => j.val)).det = principalMinor M I := by
  let e : {x : Fin n // x ∈ I} ⊕ {x : Fin n // x ∉ I} ≃ Fin n := Equiv.sumCompl (· ∈ I)
  let M₁₁ : Matrix {x // x ∈ I} {x // x ∈ I} A := M.submatrix Subtype.val Subtype.val
  let M₁₂ : Matrix {x // x ∈ I} {x // x ∉ I} A := M.submatrix Subtype.val Subtype.val
  let M₂₁ : Matrix {x // x ∉ I} {x // x ∈ I} A := M.submatrix Subtype.val Subtype.val
  let M₂₂ : Matrix {x // x ∉ I} {x // x ∉ I} A := M.submatrix Subtype.val Subtype.val
  let R₁₁ : Matrix {x // x ∈ I} {x // x ∈ I} A := R.submatrix Subtype.val Subtype.val
  let R₁₂ : Matrix {x // x ∈ I} {x // x ∉ I} A := R.submatrix Subtype.val Subtype.val
  let R₂₁ : Matrix {x // x ∉ I} {x // x ∈ I} A := R.submatrix Subtype.val Subtype.val
  let R₂₂ : Matrix {x // x ∉ I} {x // x ∉ I} A := R.submatrix Subtype.val Subtype.val
  have hMblk : M.submatrix e e = Matrix.fromBlocks M₁₁ M₁₂ M₂₁ M₂₂ := by
    ext (i | i) (j | j) <;> rfl
  have hRblk : R.submatrix e e = Matrix.fromBlocks R₁₁ R₁₂ R₂₁ R₂₂ := by
    ext (i | i) (j | j) <;> rfl
  have hprod_blk : Matrix.fromBlocks M₁₁ M₁₂ M₂₁ M₂₂ * Matrix.fromBlocks R₁₁ R₁₂ R₂₁ R₂₂ = 1 := by
    rw [← hMblk, ← hRblk, Matrix.submatrix_mul_equiv, hMR]
    ext a b
    simp [Matrix.one_apply]
  rw [Matrix.fromBlocks_multiply] at hprod_blk
  have h11 : M₁₁ * R₁₁ + M₁₂ * R₂₁ = 1 := by
    ext i j
    have h := congrFun (congrFun hprod_blk (Sum.inl i)) (Sum.inl j)
    simpa [Matrix.fromBlocks, Matrix.one_apply] using h
  have h21 : M₂₁ * R₁₁ + M₂₂ * R₂₁ = 0 := by
    ext i j
    have h := congrFun (congrFun hprod_blk (Sum.inr i)) (Sum.inl j)
    simpa [Matrix.fromBlocks, Matrix.one_apply] using h
  let T := Matrix.fromBlocks R₁₁ (0 : Matrix {x // x ∈ I} {x // x ∉ I} A) R₂₁ 1
  have hMT : M.submatrix e e * T = Matrix.fromBlocks 1 M₁₂ 0 M₂₂ := by
    rw [hMblk]
    dsimp only [T]
    rw [Matrix.fromBlocks_multiply, h11, h21, Matrix.mul_zero, Matrix.mul_one,
      Matrix.mul_zero, Matrix.mul_one, zero_add, zero_add]
  have hdet := congrArg Matrix.det hMT
  rw [Matrix.det_mul, Matrix.det_submatrix_equiv_self e,
    Matrix.det_fromBlocks_zero₁₂, Matrix.det_fromBlocks_zero₂₁,
    Matrix.det_one, Matrix.det_one, mul_one, one_mul] at hdet
  exact hdet

/-! ## §4. Bordered Determinant Identity & Non-Vanishing of Symbolic Principal Minors -/

/-- Bordered matrix `[[A, u], [vᵀ, d]]` indexed by `α ⊕ Unit`. -/
def borderedMatrix {K α : Type*} (A : Matrix α α K) (u v : α → K) (d : K) :
    Matrix (α ⊕ Unit) (α ⊕ Unit) K :=
  Matrix.fromBlocks A (Matrix.of fun i _ => u i) (Matrix.of fun _ j => v j) (Matrix.of fun _ _ => d)

/-- Bordered-determinant expansion (`PROOF.md` §3):
for any field `K` and invertible `A : Matrix α α K` (`A.det ≠ 0`),
`det [[A, u], [vᵀ, d]] = d * det A - ∑ p, ∑ q, (adjugate A) p q * v p * u q`. -/
lemma bordered_det_eq {K α : Type*} [Field K] [Fintype α] [DecidableEq α]
    (A : Matrix α α K) (hA : A.det ≠ 0) (u v : α → K) (d : K) :
    (borderedMatrix A u v d).det =
      d * A.det - ∑ p : α, ∑ q : α, A.adjugate p q * v p * u q := by
  have hunit : IsUnit A.det := isUnit_iff_ne_zero.mpr hA
  let _ : Invertible A := Matrix.invertibleOfIsUnitDet A hunit
  unfold borderedMatrix
  rw [Matrix.det_fromBlocks₁₁, Matrix.det_unique (n := Unit)]
  simp only [Matrix.sub_apply, Matrix.of_apply, Matrix.mul_apply]
  rw [mul_sub, mul_comm A.det d]
  congr 1
  have hinv : (⅟A : Matrix α α K) = A.det⁻¹ • A.adjugate := by
    rw [Matrix.invOf_eq_nonsing_inv, Matrix.inv_def, Ring.inverse_eq_inv']
  rw [hinv]
  simp only [Matrix.smul_apply, smul_eq_mul, Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun p _ => Finset.sum_congr rfl fun q _ => ?_
  calc A.det * (v p * (A.det⁻¹ * A.adjugate p q) * u q)
      = (A.det * A.det⁻¹) * (A.adjugate p q * v p * u q) := by ring
    _ = A.adjugate p q * v p * u q := by rw [mul_inv_cancel₀ hA, one_mul]

/-- Specializing `M = (x_{i,j})` to the identity matrix `I_n` evaluates every principal minor to `1`,
proving `principalMinor (symbolicMatrix R n) I ≠ 0` and `(symbolicMatrix R n).det ≠ 0` over any
nontrivial commutative ring `R`. -/
lemma principalMinor_symbolicMatrix_ne_zero (R : Type*) [CommRing R] [Nontrivial R]
    {n : ℕ} (I : Finset (Fin n)) :
    principalMinor (symbolicMatrix R n) I ≠ 0 := by
  let evalId : MvPolynomial (Fin n × Fin n) R →+* R :=
    MvPolynomial.eval fun p => if p.1 = p.2 then 1 else 0
  have heval : evalId (principalMinor (symbolicMatrix R n) I) = 1 := by
    rw [map_principalMinor]
    unfold principalMinor
    have h1 : ((symbolicMatrix R n).map evalId).submatrix
        (fun i : {x : Fin n // x ∉ I} => i.val) (fun j : {x : Fin n // x ∉ I} => j.val) = 1 := by
      ext i j
      simp only [Matrix.submatrix_apply, Matrix.map_apply, symbolicMatrix, Matrix.of_apply,
        evalId, MvPolynomial.eval_X, Matrix.one_apply, Subtype.ext_iff]
    rw [h1, Matrix.det_one]
  intro h0
  rw [h0, map_zero] at heval
  exact zero_ne_one heval

lemma det_symbolicMatrix_ne_zero (R : Type*) [CommRing R] [Nontrivial R] (n : ℕ) :
    (symbolicMatrix R n).det ≠ 0 := by
  have h := principalMinor_symbolicMatrix_ne_zero R (n := n) ∅
  have heq : principalMinor (symbolicMatrix R n) ∅ = (symbolicMatrix R n).det := by
    let e : {x : Fin n // x ∉ (∅ : Finset (Fin n))} ≃ Fin n :=
      { toFun := Subtype.val
        invFun := fun i => ⟨i, Finset.notMem_empty i⟩
        left_inv := fun _ => rfl
        right_inv := fun _ => rfl }
    exact Matrix.det_submatrix_equiv_self e (symbolicMatrix R n)
  rwa [← heq]

/-! ## §5. Theorem 1: Global Transcendence Degree Obstruction (`trdeg ≤ k² + 1`) -/

/-- **Theorem 1 (Containment & Transcendence Degree Obstruction, `PROOF.md` Theorem 1):**
Over any field `F`, the `F`-subalgebra generated by the `m = ∏ |S_r|` principal minors
`M(S_t)` embeds into an `F`-subalgebra of `F(x_{ij})` generated by at most `k² + 1` elements
(namely `det(M)` and `{R_{i,j} : i, j ∈ X_k}` where `R = M⁻¹`). Consequently,
`trdeg_F F[M(S_t)] ≤ k² + 1`. -/
theorem theorem1_trdeg_le (F : Type*) [Field F] {n t : ℕ} (P : BlockPartition n t) :
    Algebra.trdeg F
      (Algebra.adjoin F (Set.range (minorFamily (symbolicMatrix F n) P))) ≤
        ((P.totalSize ^ 2 + 1 : ℕ) : Cardinal) := by
  let Poly := MvPolynomial (Fin n × Fin n) F
  let K := FractionRing Poly
  let ι : Poly →ₐ[F] K := IsScalarTower.toAlgHom F Poly K
  have hι_inj : Function.Injective ι := IsFractionRing.injective Poly K
  let M_K : Matrix (Fin n) (Fin n) K := (symbolicMatrix F n).map ι.toRingHom
  have hdet_ne : M_K.det ≠ 0 := by
    have hmap : M_K.det = ι (symbolicMatrix F n).det := (RingHom.map_det ι.toRingHom _).symm
    rw [hmap]
    exact fun h0 => det_symbolicMatrix_ne_zero F n (hι_inj (by rw [h0, map_zero]))
  let R : Matrix (Fin n) (Fin n) K := M_K⁻¹
  have hMR : M_K * R = 1 := Matrix.mul_nonsing_inv M_K (isUnit_iff_ne_zero.mpr hdet_ne)
  -- Explicit generating set `G = {det(M)} ∪ {R_{i,j} : i, j ∈ X_k}` of cardinality `≤ k² + 1`
  let G : Finset K := insert M_K.det ((P.support ×ˢ P.support).image fun pq => R pq.1 pq.2)
  have hG_card : G.card ≤ P.totalSize ^ 2 + 1 := by
    calc G.card
        ≤ ((P.support ×ˢ P.support).image fun pq => R pq.1 pq.2).card + 1 :=
          Finset.card_insert_le _ _
      _ ≤ (P.support ×ˢ P.support).card + 1 := Nat.add_le_add_right Finset.card_image_le 1
      _ = P.totalSize ^ 2 + 1 := by
          rw [Finset.card_product]; unfold BlockPartition.totalSize; ring
  let A_G : Subalgebra F K := Algebra.adjoin F (G : Set K)
  -- Every minor `ι (M_B)` lies in `A_G` by Lemma 1!
  have hmem_AG : ∀ b : P.PivotTuple, ι (minorFamily (symbolicMatrix F n) P b) ∈ A_G := by
    intro b
    have hjac := lemma1_jacobi_complementary_minor M_K R hMR (P.pivotSet b)
    have hminor_eq : ι (minorFamily (symbolicMatrix F n) P b) =
        M_K.det * (R.submatrix (fun i : {x // x ∈ P.pivotSet b} => i.val)
          (fun j : {x // x ∈ P.pivotSet b} => j.val)).det := by
      unfold minorFamily
      change ι.toRingHom (principalMinor (symbolicMatrix F n) (P.pivotSet b)) = _
      rw [map_principalMinor ι.toRingHom (symbolicMatrix F n) (P.pivotSet b), ← hjac]
    rw [hminor_eq]
    refine Subalgebra.mul_mem A_G
      (Algebra.subset_adjoin (Finset.mem_coe.mpr (Finset.mem_insert_self _ _))) ?_
    rw [Matrix.det_apply]
    refine Subalgebra.sum_mem A_G fun π _ => ?_
    refine Subalgebra.zsmul_mem A_G ?_ _
    refine Subalgebra.prod_mem A_G fun i _ => ?_
    refine Algebra.subset_adjoin (Finset.mem_coe.mpr (Finset.mem_insert_of_mem ?_))
    exact Finset.mem_image.mpr ⟨((π i).val, i.val),
      Finset.mem_product.mpr ⟨P.pivotSet_subset_support b (π i).property,
        P.pivotSet_subset_support b i.property⟩, rfl⟩
  -- Build injective `F`-algebra hom `Algebra.adjoin F (range minorFamily) →ₐ[F] A_G`
  let S_min : Subalgebra F Poly := Algebra.adjoin F (Set.range (minorFamily (symbolicMatrix F n) P))
  have hmap_le : S_min.map ι ≤ A_G := by
    rw [Subalgebra.map_le, Algebra.adjoin_le_iff]
    rintro _ ⟨b, rfl⟩
    exact hmem_AG b
  let emb : S_min →ₐ[F] A_G :=
    (Subalgebra.inclusion hmap_le).comp (ι.subalgebraMap S_min)
  have hemb_inj : Function.Injective emb := by
    intro x y hxy
    have hval : ι x.val = ι y.val := congrArg Subtype.val hxy
    exact Subtype.ext (hι_inj hval)
  -- Surjective `F`-algebra hom `MvPolynomial G F →ₐ[F] A_G`
  let surj : MvPolynomial {g : K // g ∈ G} F →ₐ[F] A_G :=
    MvPolynomial.aeval fun g => (⟨g.val, Algebra.subset_adjoin g.property⟩ : A_G)
  have hsurj : Function.Surjective surj := by
    intro y
    have hrange : (surj.range.map A_G.val) = A_G := by
      apply le_antisymm
      · rintro _ ⟨a, _, rfl⟩; exact a.property
      · rw [Algebra.adjoin_le_iff]
        intro g hg
        refine ⟨⟨g, Algebra.subset_adjoin hg⟩, ?_, rfl⟩
        exact ⟨MvPolynomial.X ⟨g, hg⟩, by simp [surj]⟩
    have hy : y.val ∈ surj.range.map A_G.val := by rw [hrange]; exact y.property
    rcases hy with ⟨z, ⟨p, hp⟩, hzy⟩
    exact ⟨p, hp.trans (Subtype.ext hzy)⟩
  have hle1 : Algebra.trdeg F S_min ≤ Algebra.trdeg F A_G :=
    trdeg_le_of_injective emb hemb_inj
  have hle2 : Algebra.trdeg F A_G ≤ Algebra.trdeg F (MvPolynomial {g : K // g ∈ G} F) :=
    trdeg_le_of_surjective surj hsurj
  have htr_poly : Algebra.trdeg F (MvPolynomial {g : K // g ∈ G} F) = (G.card : Cardinal) := by
    rw [MvPolynomial.trdeg_of_isDomain, Cardinal.lift_id, Cardinal.mk_fintype, Fintype.card_coe]
  calc Algebra.trdeg F S_min
      ≤ Algebra.trdeg F A_G := hle1
    _ ≤ Algebra.trdeg F (MvPolynomial {g : K // g ∈ G} F) := hle2
    _ = (G.card : Cardinal) := htr_poly
    _ ≤ ((P.totalSize ^ 2 + 1 : ℕ) : Cardinal) := by exact_mod_cast hG_card

/-- **Theorem 1 Corollary (Algebraic Dependence, `PROOF.md` Theorem 1):**
Over every field `F`, whenever `m = ∏ |S_r| > k² + 1`, the `m` principal minors
`M(S_t)` are algebraically dependent over `F`. -/
theorem theorem1_algebraic_dependent (F : Type*) [Field F] {n t : ℕ} (P : BlockPartition n t)
    (hm : P.totalSize ^ 2 + 1 < Fintype.card P.PivotTuple) :
    ¬ AlgebraicIndependent F (minorFamily (symbolicMatrix F n) P) := by
  intro hind
  let S_min := Algebra.adjoin F (Set.range (minorFamily (symbolicMatrix F n) P))
  let famInS : P.PivotTuple → S_min := fun b =>
    ⟨minorFamily (symbolicMatrix F n) P b, Algebra.subset_adjoin ⟨b, rfl⟩⟩
  have hindS : AlgebraicIndependent F famInS :=
    AlgebraicIndependent.of_comp S_min.val hind
  have hcard_le := hindS.lift_cardinalMk_le_trdeg
  rw [Cardinal.mk_fintype, Cardinal.lift_natCast, Cardinal.lift_id'] at hcard_le
  have hle_nat : (Fintype.card P.PivotTuple : Cardinal) ≤ ((P.totalSize ^ 2 + 1 : ℕ) : Cardinal) :=
    le_trans hcard_le (theorem1_trdeg_le F P)
  have hnat : Fintype.card P.PivotTuple ≤ P.totalSize ^ 2 + 1 := by exact_mod_cast hle_nat
  omega

/-! ## §6. Theorem 2: Exact Rank Factorization `J = det(M) • (U * V)` & Identical Vanishing -/

/-- **Theorem 2 Part 1 (Exact Characteristic-Free Rank Factorization & Rank Bound, `PROOF.md` Theorem 2):**
For every field `F`, every partition `P : BlockPartition n t`, and every `Y ⊆ Fin n` disjoint
from `P.support`, over `K = FractionRing (MvPolynomial (Fin n × Fin n) F)` there exist explicit
matrices `U` (`m × W`) and `V` (`W × m`) with `W = P.rankBound = 1 + k² - ∑ |S_r|(|S_r|-1)` such
that:
1. `(jacobianMatrix (symbolicMatrix F n) P Y).map ι = M_K.det • (U * V)`;
2. `((jacobianMatrix (symbolicMatrix F n) P Y).map ι).rank ≤ P.rankBound`. -/
theorem theorem2_jacobian_rank_le (F : Type*) [Field F] {n t : ℕ}
    (P : BlockPartition n t) (Y : Finset (Fin n)) (hdisj : Disjoint P.support Y) :
    let Poly := MvPolynomial (Fin n × Fin n) F
    let K := FractionRing Poly
    let ι : Poly →+* K := algebraMap Poly K
    let M_K := (symbolicMatrix F n).map ι
    (∃ (U : Matrix P.PivotTuple (Unit ⊕ {pq : Fin n × Fin n // pq ∈ P.pairSet}) K)
       (V : Matrix (Unit ⊕ {pq : Fin n × Fin n // pq ∈ P.pairSet}) {y : Fin n // y ∈ Y} K),
       (jacobianMatrix (symbolicMatrix F n) P Y).map ι = M_K.det • (U * V)) ∧
    ((jacobianMatrix (symbolicMatrix F n) P Y).map ι).rank ≤ P.rankBound := by
  intro Poly K ι M_K
  have hι_inj : Function.Injective ι := IsFractionRing.injective Poly K
  have hdet_ne : M_K.det ≠ 0 := by
    have hmap : M_K.det = ι (symbolicMatrix F n).det := (RingHom.map_det ι _).symm
    rw [hmap]
    exact fun h0 => det_symbolicMatrix_ne_zero F n (hι_inj (by rw [h0, map_zero]))
  let R : Matrix (Fin n) (Fin n) K := M_K⁻¹
  have hMR : M_K * R = 1 := Matrix.mul_nonsing_inv M_K (isUnit_iff_ne_zero.mpr hdet_ne)
  -- Explicit rank-`W` factors `U` and `V` (`PROOF.md` §3)
  let Rsub (b : P.PivotTuple) : Matrix {x : Fin n // x ∈ P.pivotSet b} {x : Fin n // x ∈ P.pivotSet b} K :=
    R.submatrix Subtype.val Subtype.val
  let U : Matrix P.PivotTuple (Unit ⊕ {pq : Fin n × Fin n // pq ∈ P.pairSet}) K :=
    Matrix.of fun b col =>
      match col with
      | Sum.inl () => (Rsub b).det
      | Sum.inr pq =>
          if h : pq.val.1 ∈ P.pivotSet b ∧ pq.val.2 ∈ P.pivotSet b then
            -((Rsub b).adjugate ⟨pq.val.1, h.1⟩ ⟨pq.val.2, h.2⟩)
          else 0
  let V : Matrix (Unit ⊕ {pq : Fin n × Fin n // pq ∈ P.pairSet}) {y : Fin n // y ∈ Y} K :=
    Matrix.of fun row y =>
      match row with
      | Sum.inl () => R y.val y.val
      | Sum.inr pq => R y.val pq.val.1 * R pq.val.2 y.val
  -- Verify entrywise equality `J_{b, y} = det(M) * (U * V)_{b, y}`
  have hfac : (jacobianMatrix (symbolicMatrix F n) P Y).map ι = M_K.det • (U * V) := by
    ext b y
    have hy_not : y.val ∉ P.pivotSet b := fun h =>
      Finset.disjoint_left.mp hdisj (P.pivotSet_subset_support b h) y.property
    -- Step 1: `J_{b, y} = ι (M_{B ∪ {y}}) = det(M) * det(R_{B ∪ {y}, B ∪ {y}})`
    have hJ : ((jacobianMatrix (symbolicMatrix F n) P Y).map ι) b y =
        M_K.det * (R.submatrix (fun i : {x : Fin n // x ∈ insert y.val (P.pivotSet b)} => i.val)
          (fun j : {x : Fin n // x ∈ insert y.val (P.pivotSet b)} => j.val)).det := by
      simp only [Matrix.map_apply, jacobianMatrix, Matrix.of_apply]
      rw [pderiv_principalMinor F (P.pivotSet b) hy_not, map_principalMinor ι]
      exact (lemma1_jacobi_complementary_minor M_K R hMR (insert y.val (P.pivotSet b))).symm
    rw [hJ]
    simp only [Matrix.smul_apply, smul_eq_mul]
    congr 1
    -- Step 2: `(Rsub b).det ≠ 0` by Lemma 1 + non-vanishing of `principalMinor (symbolicMatrix F n) B`
    have hRsub_ne : (Rsub b).det ≠ 0 := by
      have hjac := lemma1_jacobi_complementary_minor M_K R hMR (P.pivotSet b)
      have hmin_ne : principalMinor M_K (P.pivotSet b) ≠ 0 := by
        rw [← map_principalMinor ι]
        exact fun h0 => principalMinor_symbolicMatrix_ne_zero F (P.pivotSet b)
          (hι_inj (by rw [h0, map_zero]))
      intro h0
      rw [h0, mul_zero] at hjac
      exact hmin_ne hjac.symm
    -- Step 3: Reindex `B ∪ {y}` via `e : B ⊕ Unit ≃ insert y B` to match `borderedMatrix`
    let B := P.pivotSet b
    let e : {x : Fin n // x ∈ B} ⊕ Unit ≃ {x : Fin n // x ∈ insert y.val B} :=
      { toFun := fun s => match s with
          | Sum.inl x => ⟨x.val, Finset.mem_insert_of_mem x.property⟩
          | Sum.inr () => ⟨y.val, Finset.mem_insert_self y.val B⟩
        invFun := fun z =>
          if h : z.val = y.val then Sum.inr ()
          else Sum.inl ⟨z.val, (Finset.mem_insert.mp z.property).resolve_left h⟩
        left_inv := fun s => by
          cases s with
          | inl x =>
            have hne : x.val ≠ y.val := fun h => hy_not (h ▸ x.property)
            simp [hne]
          | inr u => cases u; simp
        right_inv := fun z => by
          dsimp only
          split_ifs with h
          · exact Subtype.ext h.symm
          · rfl }
    have hblk_eq :
        (R.submatrix (fun i : {x : Fin n // x ∈ insert y.val B} => i.val)
          (fun j : {x : Fin n // x ∈ insert y.val B} => j.val)).submatrix e e =
        borderedMatrix (Rsub b) (fun q => R q.val y.val) (fun p => R y.val p.val) (R y.val y.val) := by
      ext (i | i) (j | j) <;> rfl
    have hborder :
        (R.submatrix (fun i : {x : Fin n // x ∈ insert y.val B} => i.val)
          (fun j : {x : Fin n // x ∈ insert y.val B} => j.val)).det =
        R y.val y.val * (Rsub b).det -
          ∑ p : {x : Fin n // x ∈ B}, ∑ q : {x : Fin n // x ∈ B},
            (Rsub b).adjugate p q * R y.val p.val * R q.val y.val := by
      rw [← Matrix.det_submatrix_equiv_self e, hblk_eq]
      exact bordered_det_eq (Rsub b) hRsub_ne _ _ _
    rw [hborder]
    -- Step 4: Match `(U * V) b y` with the bordered-determinant expansion
    rw [Matrix.mul_apply, Fintype.sum_sum_type, Finset.univ_unique (α := Unit), Finset.sum_singleton]
    simp only [U, V, Matrix.of_apply]
    rw [mul_comm (Rsub b).det (R y.val y.val), sub_eq_add_neg]
    congr 1
    -- Collapse the sum over `pq ∈ P.pairSet` to `p, q ∈ B`
    let fPair : {x : Fin n // x ∈ B} × {x : Fin n // x ∈ B} →
        {pq : Fin n × Fin n // pq ∈ P.pairSet} :=
      fun pq => ⟨(pq.1.val, pq.2.val), P.mem_pairSet_of_mem_pivotSet b pq.1.property pq.2.property⟩
    have hfPair_inj : Function.Injective fPair := by
      rintro ⟨⟨p₁, _⟩, ⟨q₁, _⟩⟩ ⟨⟨p₂, _⟩, ⟨q₂, _⟩⟩ h
      have hval := congrArg Subtype.val h
      rcases Prod.mk.inj hval with ⟨rfl, rfl⟩
      rfl
    have hsum_pair :
        ∑ pq : {pq : Fin n × Fin n // pq ∈ P.pairSet},
            (if h : pq.val.1 ∈ B ∧ pq.val.2 ∈ B then
              -((Rsub b).adjugate ⟨pq.val.1, h.1⟩ ⟨pq.val.2, h.2⟩) else 0) *
            (R y.val pq.val.1 * R pq.val.2 y.val) =
        ∑ pq : {x : Fin n // x ∈ B} × {x : Fin n // x ∈ B},
            (-((Rsub b).adjugate pq.1 pq.2)) * (R y.val pq.1.val * R pq.2.val y.val) := by
      have hsub :
          (Finset.univ : Finset ({x : Fin n // x ∈ B} × {x : Fin n // x ∈ B})).image fPair ⊆
            Finset.univ := Finset.subset_univ _
      rw [← Finset.sum_subset hsub]
      · rw [Finset.sum_image (fun a _ c _ h => hfPair_inj h)]
        refine Finset.sum_congr rfl fun pq _ => ?_
        have hmem : (fPair pq).val.1 ∈ B ∧ (fPair pq).val.2 ∈ B := ⟨pq.1.property, pq.2.property⟩
        simp only [hmem]
        rfl
      · intro pq _ hnot
        have hnotB : ¬ (pq.val.1 ∈ B ∧ pq.val.2 ∈ B) := by
          intro h
          apply hnot
          exact Finset.mem_image.mpr ⟨(⟨pq.val.1, h.1⟩, ⟨pq.val.2, h.2⟩), Finset.mem_univ _, rfl⟩
        simp only [hnotB, ↓reduceDIte, zero_mul]
    rw [hsum_pair, Fintype.sum_prod_type, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun q _ => by ring
  refine ⟨⟨U, V, hfac⟩, ?_⟩
  rw [hfac, Matrix.rank_smul_of_mem_nonZeroDivisors _ (mem_nonZeroDivisors_of_ne_zero hdet_ne)]
  calc (U * V).rank
      ≤ U.rank := Matrix.rank_mul_le_left U V
    _ ≤ Fintype.card (Unit ⊕ {pq : Fin n × Fin n // pq ∈ P.pairSet}) := Matrix.rank_le_card_width U
    _ = P.rankBound := by
        simp [Fintype.card_sum, Fintype.card_coe, BlockPartition.rankBound]

/-- **Theorem 2 Part 2 (Identical Vanishing Over Every Field):**
Whenever `P.rankBound < Fintype.card P.PivotTuple` (i.e. `W(S_t) < m`), the `m × m` Jacobian
determinant `J_{y_m}(M(S_t))` vanishes identically in `F[x_{ij}]` for every field `F`, every
disjoint set `Y` of `m` diagonal variables, and every ordering `eY`. -/
theorem theorem2_jacobian_det_zero_field (F : Type*) [Field F] {n t : ℕ}
    (P : BlockPartition n t) (Y : Finset (Fin n)) (hdisj : Disjoint P.support Y)
    (eY : P.PivotTuple ≃ {y : Fin n // y ∈ Y})
    (hm : P.rankBound < Fintype.card P.PivotTuple) :
    jacobianMinor (symbolicMatrix F n) P Y eY = 0 := by
  let Poly := MvPolynomial (Fin n × Fin n) F
  let K := FractionRing Poly
  let ι : Poly →+* K := algebraMap Poly K
  have hι_inj : Function.Injective ι := IsFractionRing.injective Poly K
  have hrank : ((jacobianMatrix (symbolicMatrix F n) P Y).map ι).rank ≤ P.rankBound :=
    (theorem2_jacobian_rank_le F P Y hdisj).2
  by_contra hne
  have hdetK : (((jacobianMatrix (symbolicMatrix F n) P Y).submatrix id eY).map ι).det ≠ 0 := by
    have hmap : (((jacobianMatrix (symbolicMatrix F n) P Y).submatrix id eY).map ι).det =
        ι (jacobianMinor (symbolicMatrix F n) P Y eY) :=
      (RingHom.map_det ι _).symm
    rw [hmap]
    exact fun h0 => hne (hι_inj (by rw [h0, map_zero]))
  have hfull : (((jacobianMatrix (symbolicMatrix F n) P Y).submatrix id eY).map ι).rank =
      Fintype.card P.PivotTuple :=
    Matrix.rank_of_det_ne_zero hdetK
  have hsub_rank : (((jacobianMatrix (symbolicMatrix F n) P Y).submatrix id eY).map ι).rank =
      ((jacobianMatrix (symbolicMatrix F n) P Y).map ι).rank := by
    have hcomm : ((jacobianMatrix (symbolicMatrix F n) P Y).submatrix id eY).map ι =
        ((jacobianMatrix (symbolicMatrix F n) P Y).map ι).submatrix (Equiv.refl _) eY := rfl
    rw [hcomm, Matrix.rank_submatrix]
  omega

/-- Helper: mapping coefficients along any ring homomorphism `φ : R →+* S` commutes with
`jacobianMinor` on the generic symbolic matrix. -/
lemma map_jacobianMinor_symbolic {R S : Type*} [CommRing R] [CommRing S] (φ : R →+* S)
    {n t : ℕ} (P : BlockPartition n t) (Y : Finset (Fin n))
    (eY : P.PivotTuple ≃ {y : Fin n // y ∈ Y}) :
    MvPolynomial.map φ (jacobianMinor (symbolicMatrix R n) P Y eY) =
      jacobianMinor (symbolicMatrix S n) P Y eY := by
  unfold jacobianMinor
  rw [RingHom.map_det]
  congr 1
  apply Matrix.ext
  intro b c
  simp only [RingHom.mapMatrix_apply, Matrix.map_apply, Matrix.submatrix_apply, id_eq,
    jacobianMatrix, Matrix.of_apply]
  rw [← MvPolynomial.pderiv_map, map_principalMinor]
  have hmat : (symbolicMatrix R n).map (MvPolynomial.map φ) = symbolicMatrix S n := by
    ext i j; simp [symbolicMatrix]
  rw [hmat]

/-- **Theorem 2 Part 3 (Identical Vanishing in `ℤ[x_{ij}]`, `PROOF.md` Theorem 2):**
Whenever `P.rankBound < Fintype.card P.PivotTuple` (i.e. `W(S_t) < m`), the formal integer
polynomial `det(J_{y_m}(M(S_t))) ∈ ℤ[x_{ij}]` is identically zero. -/
theorem theorem2_jacobian_det_zero_int {n t : ℕ}
    (P : BlockPartition n t) (Y : Finset (Fin n)) (hdisj : Disjoint P.support Y)
    (eY : P.PivotTuple ≃ {y : Fin n // y ∈ Y})
    (hm : P.rankBound < Fintype.card P.PivotTuple) :
    jacobianMinor (symbolicMatrix ℤ n) P Y eY = 0 := by
  have hQ : jacobianMinor (symbolicMatrix ℚ n) P Y eY = 0 :=
    theorem2_jacobian_det_zero_field ℚ P Y hdisj eY hm
  have hmap : MvPolynomial.map (Int.castRingHom ℚ) (jacobianMinor (symbolicMatrix ℤ n) P Y eY) = 0 := by
    rw [map_jacobianMinor_symbolic (Int.castRingHom ℚ) P Y eY, hQ]
  exact MvPolynomial.map_injective (Int.castRingHom ℚ) Int.cast_injective (by rw [hmap, map_zero])

/-- Helper: `pderiv (y, y)` commutes with `aeval (projEntry ρ)` whenever `ρ (y, y) = none`. -/
lemma pderiv_aeval_proj {R : Type*} [CommRing R] {n : ℕ}
    (ρ : Fin n × Fin n → Option R) (y : Fin n) (hnone : ρ (y, y) = none)
    (f : MvPolynomial (Fin n × Fin n) R) :
    MvPolynomial.pderiv (y, y) (MvPolynomial.aeval (projEntry ρ) f) =
      MvPolynomial.aeval (projEntry ρ) (MvPolynomial.pderiv (y, y) f) := by
  induction f using MvPolynomial.induction_on with
  | C a =>
    simp
  | add p q ihp ihq =>
    simp only [map_add, ihp, ihq]
  | mul_X p v ihp =>
    rw [map_mul, MvPolynomial.pderiv_mul, MvPolynomial.pderiv_mul, map_add, map_mul, map_mul,
      MvPolynomial.aeval_X, ihp]
    by_cases hv : v = (y, y)
    · subst hv
      have hproj : projEntry ρ (y, y) = MvPolynomial.X (y, y) := by
        unfold projEntry; rw [hnone]
      rw [hproj, MvPolynomial.pderiv_X_self, map_one]
    · have hzero : MvPolynomial.pderiv (y, y) (projEntry ρ v) = 0 := by
        unfold projEntry
        cases ρ v with
        | some a => exact MvPolynomial.pderiv_C
        | none => exact MvPolynomial.pderiv_X_of_ne hv
      rw [hzero, MvPolynomial.pderiv_X_of_ne hv, map_zero]

/-- Helper: if `ρ (y, y) = some a`, then `pderiv (y, y) (projEntry ρ p) = 0` for EVERY `p`. -/
lemma pderiv_projEntry_of_isSome {R : Type*} [CommRing R] {n : ℕ}
    (ρ : Fin n × Fin n → Option R) (y : Fin n) {a : R} (hsome : ρ (y, y) = some a)
    (p : Fin n × Fin n) :
    MvPolynomial.pderiv (y, y) (projEntry ρ p) = 0 := by
  by_cases hp : p = (y, y)
  · subst hp
    unfold projEntry; rw [hsome]; exact MvPolynomial.pderiv_C
  · unfold projEntry
    cases ρ p with
    | some c => exact MvPolynomial.pderiv_C
    | none => exact MvPolynomial.pderiv_X_of_ne hp

/-- **Theorem 2 Part 4 (Uniform Refutation Over Every Commutative Ring & Every Projection `M'`):**
For EVERY commutative ring `R`, EVERY partition `P` with `W(S_t) < m`, EVERY disjoint set `Y` of
`m` diagonal variables, EVERY ordering `eY`, and EVERY entrywise constant projection `ρ` (whether
`c = 0` or any number of entries set to constants in `R`),
`jacobianMinor (projMatrix ρ) P Y eY = 0` identically in `R[x_{ij}]`. -/
theorem theorem2_jacobian_det_zero_any_ring_and_projection (R : Type*) [CommRing R] {n t : ℕ}
    (P : BlockPartition n t) (Y : Finset (Fin n)) (hdisj : Disjoint P.support Y)
    (eY : P.PivotTuple ≃ {y : Fin n // y ∈ Y})
    (hm : P.rankBound < Fintype.card P.PivotTuple)
    (ρ : Fin n × Fin n → Option R) :
    jacobianMinor (projMatrix ρ) P Y eY = 0 := by
  by_cases hfix : ∃ y : {y : Fin n // y ∈ Y}, ∃ a : R, ρ (y.val, y.val) = some a
  · -- Case 1: some diagonal variable `y ∈ Y` was projected to a constant `a`; column `eY.symm y` is 0!
    rcases hfix with ⟨y, a, hsome⟩
    unfold jacobianMinor
    refine Matrix.det_eq_zero_of_column_eq_zero (eY.symm y) fun b => ?_
    simp only [Matrix.submatrix_apply, id_eq, Equiv.apply_symm_apply, jacobianMatrix,
      Matrix.of_apply, principalMinor]
    refine pderiv_det_eq_zero fun i j => ?_
    exact pderiv_projEntry_of_isSome ρ y.val hsome (i.val, j.val)
  · -- Case 2: every `y ∈ Y` remains unprojected (`ρ (y, y) = none`), so `aeval (projEntry ρ)` commutes with `J`!
    push Not at hfix
    have hnone : ∀ y : {y : Fin n // y ∈ Y}, ρ (y.val, y.val) = none := by
      intro y
      cases hρ : ρ (y.val, y.val) with
      | none => rfl
      | some a => exact (hfix y a hρ).elim
    have hsymR : jacobianMinor (symbolicMatrix R n) P Y eY = 0 := by
      rw [← map_jacobianMinor_symbolic (Int.castRingHom R) P Y eY,
        theorem2_jacobian_det_zero_int P Y hdisj eY hm, map_zero]
    let ψ : MvPolynomial (Fin n × Fin n) R →+* MvPolynomial (Fin n × Fin n) R :=
      (MvPolynomial.aeval (projEntry ρ)).toRingHom
    have hproj_eq : jacobianMinor (projMatrix ρ) P Y eY =
        ψ (jacobianMinor (symbolicMatrix R n) P Y eY) := by
      unfold jacobianMinor
      rw [RingHom.map_det ψ]
      congr 1
      apply Matrix.ext
      intro b c
      simp only [RingHom.mapMatrix_apply, Matrix.map_apply, Matrix.submatrix_apply, id_eq,
        jacobianMatrix, Matrix.of_apply]
      have hpm : projMatrix ρ = (symbolicMatrix R n).map ψ := projMatrix_eq_map_aeval ρ
      rw [hpm, ← map_principalMinor ψ]
      exact pderiv_aeval_proj ρ (eY c).val (hnone (eY c)) _
    rw [hproj_eq, hsymR, map_zero]

/-! ## §7. Contiguous Block Partitions & Explicit Counterexample Families (`PROOF.md` §4) -/

/-- Starting index `∑_{i < r} sizes i` of block `r` in a contiguous partition. -/
def blockOffset {t : ℕ} (sizes : Fin t → ℕ) (r : Fin t) : ℕ :=
  ∑ i ∈ Finset.univ.filter fun i : Fin t => i.val < r.val, sizes i

lemma blockOffset_add_le_of_lt {t : ℕ} (sizes : Fin t → ℕ) {r₁ r₂ : Fin t} (hlt : r₁.val < r₂.val) :
    blockOffset sizes r₁ + sizes r₁ ≤ blockOffset sizes r₂ := by
  unfold blockOffset
  have hnot : r₁ ∉ Finset.univ.filter fun i : Fin t => i.val < r₁.val := by simp
  have hsub : insert r₁ (Finset.univ.filter fun i : Fin t => i.val < r₁.val) ⊆
      Finset.univ.filter fun i : Fin t => i.val < r₂.val := by
    intro i hi
    rcases Finset.mem_insert.mp hi with rfl | hmem
    · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hlt⟩
    · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, Nat.lt_trans (Finset.mem_filter.mp hmem).2 hlt⟩
  calc (∑ i ∈ Finset.univ.filter fun i : Fin t => i.val < r₁.val, sizes i) + sizes r₁
      = ∑ i ∈ insert r₁ (Finset.univ.filter fun i : Fin t => i.val < r₁.val), sizes i := by
          rw [Finset.sum_insert hnot, add_comm]
    _ ≤ ∑ i ∈ Finset.univ.filter fun i : Fin t => i.val < r₂.val, sizes i :=
          Finset.sum_le_sum_of_subset hsub

lemma blockOffset_add_le_sum {t : ℕ} (sizes : Fin t → ℕ) (r : Fin t) :
    blockOffset sizes r + sizes r ≤ ∑ i : Fin t, sizes i := by
  unfold blockOffset
  have hnot : r ∉ Finset.univ.filter fun i : Fin t => i.val < r.val := by simp
  calc (∑ i ∈ Finset.univ.filter fun i : Fin t => i.val < r.val, sizes i) + sizes r
      = ∑ i ∈ insert r (Finset.univ.filter fun i : Fin t => i.val < r.val), sizes i := by
          rw [Finset.sum_insert hnot, add_comm]
    _ ≤ ∑ i : Fin t, sizes i := Finset.sum_le_sum_of_subset (Finset.subset_univ _)

/-- Construct a `BlockPartition n t` with contiguous blocks of prescribed positive sizes `sizes r`
whenever `∑ r, sizes r ≤ n`. -/
def mkContiguousPartition {t : ℕ} (sizes : Fin t → ℕ) (hpos : ∀ r, 0 < sizes r)
    (n : ℕ) (hn : ∑ r : Fin t, sizes r ≤ n) : BlockPartition n t where
  blocks := fun r =>
    (Finset.univ : Finset (Fin (sizes r))).image fun j =>
      ⟨blockOffset sizes r + j.val,
        Nat.lt_of_lt_of_le (Nat.add_lt_add_left j.isLt _)
          (le_trans (blockOffset_add_le_sum sizes r) hn)⟩
  nonempty := fun r =>
    ⟨_, Finset.mem_image.mpr ⟨⟨0, hpos r⟩, Finset.mem_univ _, rfl⟩⟩
  pairwiseDisjoint := fun r₁ r₂ hne => by
    dsimp only
    rw [Finset.disjoint_left]
    intro x hx₁ hx₂
    rcases Finset.mem_image.mp hx₁ with ⟨j₁, _, rfl⟩
    rcases Finset.mem_image.mp hx₂ with ⟨j₂, _, hEq⟩
    have hval : blockOffset sizes r₂ + j₂.val = blockOffset sizes r₁ + j₁.val :=
      congrArg Fin.val hEq
    rcases Nat.lt_or_gt_of_ne (fun h => hne (Fin.ext h)) with hlt | hgt
    · have hle := blockOffset_add_le_of_lt sizes hlt
      have := j₁.isLt
      omega
    · have hle := blockOffset_add_le_of_lt sizes hgt
      have := j₂.isLt
      omega

lemma mkContiguousPartition_block_card {t : ℕ} (sizes : Fin t → ℕ) (hpos : ∀ r, 0 < sizes r)
    (n : ℕ) (hn : ∑ r : Fin t, sizes r ≤ n) (r : Fin t) :
    ((mkContiguousPartition sizes hpos n hn).blocks r).card = sizes r := by
  dsimp only [mkContiguousPartition]
  rw [Finset.card_image_of_injective]
  · simp
  · intro a b h
    have hval := congrArg Fin.val h
    dsimp only at hval
    exact Fin.ext (by omega)

lemma mkContiguousPartition_totalSize {t : ℕ} (sizes : Fin t → ℕ) (hpos : ∀ r, 0 < sizes r)
    (n : ℕ) (hn : ∑ r : Fin t, sizes r ≤ n) :
    (mkContiguousPartition sizes hpos n hn).totalSize = ∑ r : Fin t, sizes r := by
  rw [BlockPartition.totalSize_eq_sum]
  exact Finset.sum_congr rfl fun r _ => mkContiguousPartition_block_card sizes hpos n hn r

lemma mkContiguousPartition_card_pivotTuple {t : ℕ} (sizes : Fin t → ℕ) (hpos : ∀ r, 0 < sizes r)
    (n : ℕ) (hn : ∑ r : Fin t, sizes r ≤ n) :
    Fintype.card (mkContiguousPartition sizes hpos n hn).PivotTuple = ∏ r : Fin t, sizes r := by
  rw [BlockPartition.card_pivotTuple]
  exact Finset.prod_congr rfl fun r _ => mkContiguousPartition_block_card sizes hpos n hn r

lemma mkContiguousPartition_rankBound {t : ℕ} (sizes : Fin t → ℕ) (hpos : ∀ r, 0 < sizes r)
    (n : ℕ) (hn : ∑ r : Fin t, sizes r ≤ n) :
    (mkContiguousPartition sizes hpos n hn).rankBound =
      1 + (∑ r : Fin t, sizes r) ^ 2 - ∑ r : Fin t, sizes r * (sizes r - 1) := by
  rw [BlockPartition.rankBound_eq_sub, mkContiguousPartition_totalSize]
  congr 1
  exact Finset.sum_congr rfl fun r _ => by rw [mkContiguousPartition_block_card]

/-- Helper: whenever `P.totalSize + m ≤ n` for a contiguous partition, there exists a disjoint
set `Y ⊆ Fin n` of size `m` together with an equivalence `P.PivotTuple ≃ {y // y ∈ Y}`. -/
lemma mkContiguousPartition_exists_disjoint_Y {t : ℕ} (sizes : Fin t → ℕ) (hpos : ∀ r, 0 < sizes r)
    (n : ℕ) (hn : (∑ r : Fin t, sizes r) + (∏ r : Fin t, sizes r) ≤ n) :
    let P := mkContiguousPartition sizes hpos n (le_trans (Nat.le_add_right _ _) hn)
    ∃ (Y : Finset (Fin n)), Disjoint P.support Y ∧ Nonempty (P.PivotTuple ≃ {y : Fin n // y ∈ Y}) := by
  intro P
  let k := ∑ r : Fin t, sizes r
  let m := ∏ r : Fin t, sizes r
  let Y : Finset (Fin n) :=
    (Finset.univ : Finset (Fin m)).image fun j =>
      ⟨k + j.val, Nat.lt_of_lt_of_le (Nat.add_lt_add_left j.isLt k) hn⟩
  have hYcard : Y.card = m := by
    rw [Finset.card_image_of_injective]
    · simp
    · intro a b h
      have hval := congrArg Fin.val h
      dsimp only at hval
      exact Fin.ext (by omega)
  have hdisj : Disjoint P.support Y := by
    rw [Finset.disjoint_left]
    intro x hxP hxY
    rcases Finset.mem_biUnion.mp hxP with ⟨r, _, hxr⟩
    rcases Finset.mem_image.mp hxr with ⟨j₁, _, rfl⟩
    rcases Finset.mem_image.mp hxY with ⟨j₂, _, hEq⟩
    have hval : k + j₂.val = blockOffset sizes r + j₁.val := congrArg Fin.val hEq
    have hle : blockOffset sizes r + sizes r ≤ k := blockOffset_add_le_sum sizes r
    have := j₁.isLt
    omega
  have hcardEq : Fintype.card P.PivotTuple = Fintype.card {y : Fin n // y ∈ Y} := by
    rw [mkContiguousPartition_card_pivotTuple, Fintype.card_coe, hYcard]
  exact ⟨Y, hdisj, ⟨Fintype.equivOfCardEq hcardEq⟩⟩

/-- **Counterexample 1 (`PROOF.md` §4, smallest explicit `W < m` witness):**
`t = 4`, block sizes `(3, 4, 4, 4)` (`k = 15`, `m = 192 > W = 184`). For every commutative ring `R`,
every `n ≥ 207`, every disjoint `Y` of size `192` (at least one exists), every ordering `eY`, and
every entrywise constant projection `ρ` (including `c = 0`), `J_{y_m}(M'(S_4)) = 0` identically. -/
theorem counterexample_3_4_4_4 (n : ℕ) (hn : 207 ≤ n) :
    ∃ (P : BlockPartition n 4),
      P.totalSize = 15 ∧
      Fintype.card P.PivotTuple = 192 ∧
      P.rankBound = 184 ∧
      (∃ (Y : Finset (Fin n)), Disjoint P.support Y ∧ Nonempty (P.PivotTuple ≃ {y : Fin n // y ∈ Y})) ∧
      (∀ (R : Type) [CommRing R] (Y : Finset (Fin n)) (_ : Disjoint P.support Y)
         (eY : P.PivotTuple ≃ {y : Fin n // y ∈ Y}) (ρ : Fin n × Fin n → Option R),
         jacobianMinor (projMatrix ρ) P Y eY = 0) := by
  let sizes : Fin 4 → ℕ := ![3, 4, 4, 4]
  have hpos : ∀ r : Fin 4, 0 < sizes r := by intro r; fin_cases r <;> decide
  have hsum : ∑ r : Fin 4, sizes r = 15 := by decide
  have hprod : ∏ r : Fin 4, sizes r = 192 := by decide
  have hoff : ∑ r : Fin 4, sizes r * (sizes r - 1) = 42 := by decide
  have hn_km : (∑ r : Fin 4, sizes r) + (∏ r : Fin 4, sizes r) ≤ n := by omega
  let P := mkContiguousPartition sizes hpos n (le_trans (Nat.le_add_right _ _) hn_km)
  have hk : P.totalSize = 15 := by rw [mkContiguousPartition_totalSize, hsum]
  have hm : Fintype.card P.PivotTuple = 192 := by rw [mkContiguousPartition_card_pivotTuple, hprod]
  have hW : P.rankBound = 184 := by
    rw [mkContiguousPartition_rankBound, hsum, hoff]
    norm_num
  refine ⟨P, hk, hm, hW, mkContiguousPartition_exists_disjoint_Y sizes hpos n hn_km, ?_⟩
  intro R _ Y hdisj eY ρ
  exact theorem2_jacobian_det_zero_any_ring_and_projection R P Y hdisj eY (by omega) ρ

/-- **Counterexample 2 (`PROOF.md` §4, equal-block witness hitting BOTH Theorem 1 & Theorem 2):**
`t = 5`, block sizes `(3, 3, 3, 3, 3)` (`k = 15`, `m = 243 > k² + 1 = 226 > W = 196`).
For every `n ≥ 258`:
1. Over EVERY field `F`, the `243` principal minors `M(S_5)` are algebraically dependent (`trdeg ≤ 226 < 243`).
2. Over EVERY commutative ring `R`, every disjoint `Y` of size `243`, every `eY`, and every projection `ρ`,
   `J_{y_m}(M'(S_5)) = 0` identically. -/
theorem counterexample_3_3_3_3_3 (n : ℕ) (hn : 258 ≤ n) :
    ∃ (P : BlockPartition n 5),
      P.totalSize = 15 ∧
      Fintype.card P.PivotTuple = 243 ∧
      P.rankBound = 196 ∧
      (∀ (F : Type) [Field F], ¬ AlgebraicIndependent F (minorFamily (symbolicMatrix F n) P)) ∧
      (∃ (Y : Finset (Fin n)), Disjoint P.support Y ∧ Nonempty (P.PivotTuple ≃ {y : Fin n // y ∈ Y})) ∧
      (∀ (R : Type) [CommRing R] (Y : Finset (Fin n)) (_ : Disjoint P.support Y)
         (eY : P.PivotTuple ≃ {y : Fin n // y ∈ Y}) (ρ : Fin n × Fin n → Option R),
         jacobianMinor (projMatrix ρ) P Y eY = 0) := by
  let sizes : Fin 5 → ℕ := ![3, 3, 3, 3, 3]
  have hpos : ∀ r : Fin 5, 0 < sizes r := by intro r; fin_cases r <;> decide
  have hsum : ∑ r : Fin 5, sizes r = 15 := by decide
  have hprod : ∏ r : Fin 5, sizes r = 243 := by decide
  have hoff : ∑ r : Fin 5, sizes r * (sizes r - 1) = 30 := by decide
  have hn_km : (∑ r : Fin 5, sizes r) + (∏ r : Fin 5, sizes r) ≤ n := by omega
  let P := mkContiguousPartition sizes hpos n (le_trans (Nat.le_add_right _ _) hn_km)
  have hk : P.totalSize = 15 := by rw [mkContiguousPartition_totalSize, hsum]
  have hm : Fintype.card P.PivotTuple = 243 := by rw [mkContiguousPartition_card_pivotTuple, hprod]
  have hW : P.rankBound = 196 := by
    rw [mkContiguousPartition_rankBound, hsum, hoff]
    norm_num
  refine ⟨P, hk, hm, hW, ?_, mkContiguousPartition_exists_disjoint_Y sizes hpos n hn_km, ?_⟩
  · intro F _
    exact theorem1_algebraic_dependent F P (by rw [hk, hm]; norm_num)
  · intro R _ Y hdisj eY ρ
    exact theorem2_jacobian_det_zero_any_ring_and_projection R P Y hdisj eY (by omega) ρ

/-- **Counterexample 3 (`PROOF.md` §4, paper's doubly-exponential block schedule `jacobian.tex` L1215–1217):**
`t = 5`, block sizes `(2, 2, 4, 16, 256)` (`k = 280`, `m = 65536 > W = 12865`).
For every `n ≥ 65816`, every commutative ring `R`, every disjoint `Y` of size `65536`, every `eY`,
and every projection `ρ`, `J_{y_m}(M'(S_5)) = 0` identically. -/
theorem counterexample_2_2_4_16_256 (n : ℕ) (hn : 65816 ≤ n) :
    ∃ (P : BlockPartition n 5),
      P.totalSize = 280 ∧
      Fintype.card P.PivotTuple = 65536 ∧
      P.rankBound = 12865 ∧
      (∃ (Y : Finset (Fin n)), Disjoint P.support Y ∧ Nonempty (P.PivotTuple ≃ {y : Fin n // y ∈ Y})) ∧
      (∀ (R : Type) [CommRing R] (Y : Finset (Fin n)) (_ : Disjoint P.support Y)
         (eY : P.PivotTuple ≃ {y : Fin n // y ∈ Y}) (ρ : Fin n × Fin n → Option R),
         jacobianMinor (projMatrix ρ) P Y eY = 0) := by
  let sizes : Fin 5 → ℕ := ![2, 2, 4, 16, 256]
  have hpos : ∀ r : Fin 5, 0 < sizes r := by intro r; fin_cases r <;> decide
  have hsum : ∑ r : Fin 5, sizes r = 280 := by decide
  have hprod : ∏ r : Fin 5, sizes r = 65536 := by decide
  have hoff : ∑ r : Fin 5, sizes r * (sizes r - 1) = 65536 := by decide
  have hn_km : (∑ r : Fin 5, sizes r) + (∏ r : Fin 5, sizes r) ≤ n := by omega
  let P := mkContiguousPartition sizes hpos n (le_trans (Nat.le_add_right _ _) hn_km)
  have hk : P.totalSize = 280 := by rw [mkContiguousPartition_totalSize, hsum]
  have hm : Fintype.card P.PivotTuple = 65536 := by rw [mkContiguousPartition_card_pivotTuple, hprod]
  have hW : P.rankBound = 12865 := by
    rw [mkContiguousPartition_rankBound, hsum, hoff]
    norm_num
  refine ⟨P, hk, hm, hW, mkContiguousPartition_exists_disjoint_Y sizes hpos n hn_km, ?_⟩
  intro R _ Y hdisj eY ρ
  exact theorem2_jacobian_det_zero_any_ring_and_projection R P Y hdisj eY (by omega) ρ

/-- **Unconditional Refutation of `Conjecture \ref{conj:minor-conjecture}` (`arXiv:1111.0582v1`):**
Over every commutative ring `R` (including every field of characteristic `0` or `p > 0`), the
conjecture that `J_{y_m}(M'(S_t)) ≠ 0` for all sufficiently large `n`, all block partitions `S_t`,
and all disjoint diagonal variable sets `y_m` of size `m = ∏ |S_r|` is **FALSE** (even at `c = 0`,
unprojected `M' = M`, and under every projection `M'`!). -/
theorem refutation_minor_conjecture (R : Type) [CommRing R] :
    ¬ (∃ N₀ : ℕ, ∀ (n : ℕ), N₀ ≤ n →
        ∀ (t : ℕ) (P : BlockPartition n t) (Y : Finset (Fin n)),
          Disjoint P.support Y →
          ∀ (eY : P.PivotTuple ≃ {y : Fin n // y ∈ Y}),
            jacobianMinor (symbolicMatrix R n) P Y eY ≠ 0) := by
  rintro ⟨N₀, hconj⟩
  let n := max N₀ 207
  obtain ⟨P, _, _, _, ⟨Y, hdisj, ⟨eY⟩⟩, hzero⟩ := counterexample_3_4_4_4 n (le_max_right N₀ 207)
  have h0 : jacobianMinor (symbolicMatrix R n) P Y eY = 0 := by
    rw [← projMatrix_none R n]
    exact hzero R Y hdisj eY (fun _ => none)
  exact hconj n (le_max_left N₀ 207) 4 P Y hdisj eY h0

end

#print axioms pderiv_principalMinor
#print axioms lemma1_jacobi_complementary_minor
#print axioms theorem1_trdeg_le
#print axioms theorem1_algebraic_dependent
#print axioms theorem2_jacobian_rank_le
#print axioms theorem2_jacobian_det_zero_int
#print axioms theorem2_jacobian_det_zero_any_ring_and_projection
#print axioms counterexample_3_4_4_4
#print axioms counterexample_3_3_3_3_3
#print axioms counterexample_2_2_4_16_256
#print axioms refutation_minor_conjecture

end OpenMath.Agrawal2011DetImmanants
