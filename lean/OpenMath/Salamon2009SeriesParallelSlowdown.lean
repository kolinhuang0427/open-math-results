import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.Archimedean.Basic
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Salamon–Galpin (2009): Refutation of the `4/3` Series-Parallel Slowdown Conjecture

100% unconditional Lean 4 formalization of the refutation in
`targets/salamon-0904.4512-series-parallel-slowdown/COUNTEREXAMPLE.md`, resolving the 17-year-old
open conjecture from:

> András Z. Salamon and Vashti Galpin,
> *"Bounds on series-parallel slowdown"*,
> `arXiv:0904.4512v1` (`bosp.tex`, Section 6, Conjecture `factorfourthree`, `L686–690`).

## Structure of this formalization
- **Section 1:** Exact `ActivityNetwork` (irreflexive, transitive DAG), `IsExtension`, `IsChain`,
  `IsAntichain`, polymorphic `makespanOn` / `makespan` (matching `bosp.tex` `L250–329`),
  inductive SP grammar `SPExpr` / `IsSPOn` / `IsSP` (`bosp.tex` `L399–428`), `exprMakespan`
  (`makespanOn_eq_exprMakespan`), and forbidden induced `N` (`HasInducedN`, `IsNFreeOn`, `IsNFree`).
- **Section 2:** Complete from-scratch proof of Seinsche's Theorem (`seinsche_on`, `P_4`-free graph
  dichotomy) and the full Valdes–Tarjan–Lawler (1982) equivalence `isSPOn_iff_isNFreeOn` /
  `isSP_iff_isNFree`, yielding hereditary SP subnetworks and the weakly-connected top-level series
  decomposition `connected_series_split_on` (`bosp.tex` Lemma `connected`).
- **Section 3:** Explicit zig-zag activity network family `Z_net m` on `Fin (2 * m)` with strictly
  positive workload `Z_workload m` (`t(a_i) = m + 1 - i`, `t(b_i) = i`), proving
  `Z_makespan : makespan (Z_net m) (Z_workload m) = m + 1`, `Z_not_isNFree` / `Z_not_isSP` (`m ≥ 2`),
  and the explicit SP extension `H0_net m` (`A_m · B_m`) achieving `makespan (H0_net m) (Z_workload m) = 2 * m`.
- **Section 4:** Complete strong-induction lower bound `zigzag_interval_lower_bound` over all
  contiguous intervals `I = [L, R]` (`M_bound m L R ≤ makespanOn H I (Z_workload m)`), proving
  `zigzag_sp_lower_bound : 2 * m ≤ makespan H (Z_workload m)` for every SP / N-free extension `H` of `Z_net m`.
- **Section 5:** Main refutation theorems over arbitrary linearly ordered fields `K` (including `ℚ` and `ℝ`):
  - `minimal_Z3_counterexample` (`6` vertices, `T(Z_3) = 4`, every SP/N-free extension has `T(H) ≥ 6`,
    attained by `H0_net 3`, giving ratio `3/2 > 4/3`),
  - `zigzag_exact_sp_makespan` (full infinite family `Z_m`, `m ≥ 1`),
  - `refute_salamon_galpin_factorfourthree` (for every linearly ordered field `K`) &
    `refute_salamon_galpin_factorfourthree_rat` (for `ℚ`),
  - `refute_any_constant_below_two` (for every Archimedean linearly ordered field `K`) &
    `refute_any_constant_below_two_rat` (for `ℚ`),
  - Anti-vacuity sanity checks (`sanity_sp_network_ratio_one`, `sanity_Z2_satisfies_four_thirds`,
    `sanity_Z_makespan_lt_sp_lower_bound`, `exists_nonempty_chain_eq_makespanOn`), and
    `#print axioms` audit on every main theorem.
-/

namespace OpenMath.Salamon2009SeriesParallelSlowdown

/-! ## Section 1: Exact Activity Networks, Makespan, SP Grammar, and N-Freeness -/

section ActivityNetworksAndSP

/-- An activity-on-node network (`bosp.tex` L250–261): a transitively closed directed acyclic graph
(strict partial order) on vertex set `V`. -/
structure ActivityNetwork (V : Type) where
  rel : V → V → Prop
  irrefl : ∀ v, ¬ rel v v
  trans : ∀ {u v w}, rel u v → rel v w → rel u w

lemma ActivityNetwork.asymm {V : Type} (G : ActivityNetwork V) {u v : V}
    (h : G.rel u v) : ¬ G.rel v u :=
  fun h' => G.irrefl u (G.trans h h')

/-- `H` is an extension of `G` (`bosp.tex` L294–295): same vertex set `V` and `E_G ⊆ E_H`. -/
def IsExtension {V : Type} (G H : ActivityNetwork V) : Prop :=
  ∀ u v : V, G.rel u v → H.rel u v

lemma IsExtension.refl {V : Type} (G : ActivityNetwork V) : IsExtension G G :=
  fun _ _ h => h

/-- A chain in `G` (`bosp.tex` L293): a finite subset linearly ordered by `G.rel`. -/
def IsChain {V : Type} (G : ActivityNetwork V) (C : Finset V) : Prop :=
  ∀ u ∈ C, ∀ v ∈ C, u ≠ v → G.rel u v ∨ G.rel v u

/-- An antichain in `G` (`bosp.tex` L292): no two vertices are comparable. -/
def IsAntichain {V : Type} (G : ActivityNetwork V) (A : Finset V) : Prop :=
  ∀ u ∈ A, ∀ v ∈ A, ¬ G.rel u v

lemma isChain_empty {V : Type} (G : ActivityNetwork V) : IsChain G ∅ := by
  intro u hu; exact absurd hu (Finset.notMem_empty u)

lemma isChain_singleton {V : Type} (G : ActivityNetwork V) (v : V) : IsChain G {v} := by
  intro a ha b hb hne
  simp only [Finset.mem_singleton] at ha hb
  exact absurd (ha.trans hb.symm) hne

lemma isChain_mono_subset {V : Type} {G : ActivityNetwork V} {C₁ C₂ : Finset V}
    (hsub : C₁ ⊆ C₂) (hC₂ : IsChain G C₂) : IsChain G C₁ :=
  fun u hu v hv hne => hC₂ u (hsub hu) v (hsub hv) hne

lemma isChain_mono_ext {V : Type} {G H : ActivityNetwork V} (hext : IsExtension G H)
    {C : Finset V} (hC : IsChain G C) : IsChain H C :=
  fun u hu v hv hne => (hC u hu v hv hne).imp (hext u v) (hext v u)

/-- Makespan of `G` restricted to vertex subset `S` under workload `t : V → R`
(`bosp.tex` L306–317): maximum total workload over all chains `C ⊆ S`. -/
noncomputable def makespanOn {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) (S : Finset V) (t : V → R) : R := by
  classical
  exact (S.powerset.filter (fun C => IsChain G C)).sup'
    ⟨∅, by simp [isChain_empty]⟩ (fun C => C.sum t)

/-- Makespan `T(G, t)` of a finite activity network `G` (`bosp.tex` L315–317). -/
noncomputable def makespan {V : Type} [Fintype V] [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) (t : V → R) : R :=
  makespanOn G Finset.univ t

lemma le_makespanOn_of_chain {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) {S C : Finset V} (t : V → R)
    (hsub : C ⊆ S) (hC : IsChain G C) :
    C.sum t ≤ makespanOn G S t := by
  classical
  unfold makespanOn
  exact Finset.le_sup' (f := fun C => C.sum t)
    (Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hsub, hC⟩)

lemma le_makespan_of_chain {V : Type} [Fintype V] [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) {C : Finset V} (t : V → R) (hC : IsChain G C) :
    C.sum t ≤ makespan G t :=
  le_makespanOn_of_chain G t (Finset.subset_univ C) hC

lemma makespanOn_le_iff {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) (S : Finset V) (t : V → R) (M : R) :
    makespanOn G S t ≤ M ↔ ∀ C ⊆ S, IsChain G C → C.sum t ≤ M := by
  constructor
  · intro h C hsub hC
    exact le_trans (le_makespanOn_of_chain G t hsub hC) h
  · intro h
    classical
    unfold makespanOn
    exact Finset.sup'_le _ _ fun C hmem => by
      rcases Finset.mem_filter.mp hmem with ⟨hpow, hC⟩
      exact h C (Finset.mem_powerset.mp hpow) hC

lemma makespan_le_iff {V : Type} [Fintype V] [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) (t : V → R) (M : R) :
    makespan G t ≤ M ↔ ∀ C : Finset V, IsChain G C → C.sum t ≤ M := by
  simpa [makespan] using makespanOn_le_iff G Finset.univ t M

lemma exists_chain_eq_makespanOn {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) (S : Finset V) (t : V → R) :
    ∃ C ⊆ S, IsChain G C ∧ C.sum t = makespanOn G S t := by
  classical
  unfold makespanOn
  obtain ⟨C, hmem, heq⟩ :=
    Finset.exists_mem_eq_sup' (s := S.powerset.filter (fun C => IsChain G C))
      ⟨∅, by simp [isChain_empty]⟩ (fun C : Finset V => C.sum t)
  rcases Finset.mem_filter.mp hmem with ⟨hpow, hC⟩
  exact ⟨C, Finset.mem_powerset.mp hpow, hC, heq.symm⟩

lemma singleton_le_makespanOn {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) {S : Finset V} (t : V → R) {v : V} (hv : v ∈ S) :
    t v ≤ makespanOn G S t := by
  simpa using le_makespanOn_of_chain G t (Finset.singleton_subset_iff.mpr hv) (isChain_singleton G v)

/-- On any nonempty subset with strictly positive workloads, `makespanOn` is attained by a
**nonempty** chain (confirming inclusion of `∅` in the supremum never changes `T(G, t)`). -/
lemma exists_nonempty_chain_eq_makespanOn {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) {S : Finset V} (hS : S.Nonempty)
    (t : V → R) (ht : ∀ v ∈ S, (0 : R) < t v) :
    ∃ C ⊆ S, C.Nonempty ∧ IsChain G C ∧ C.sum t = makespanOn G S t := by
  rcases exists_chain_eq_makespanOn G S t with ⟨C, hsub, hC, heq⟩
  rcases C.eq_empty_or_nonempty with rfl | hne
  · rcases hS with ⟨v₀, hv₀⟩
    have hpos : (0 : R) < t v₀ := ht v₀ hv₀
    have hle : t v₀ ≤ makespanOn G S t := singleton_le_makespanOn G t hv₀
    rw [← heq, Finset.sum_empty] at hle
    exact absurd (lt_of_lt_of_le hpos hle) (lt_irrefl 0)
  · exact ⟨C, hsub, hne, hC, heq⟩

lemma makespanOn_mono_subset {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) {S₁ S₂ : Finset V} (hsub : S₁ ⊆ S₂) (t : V → R) :
    makespanOn G S₁ t ≤ makespanOn G S₂ t :=
  (makespanOn_le_iff G S₁ t _).mpr fun _ hCsub hC =>
    le_makespanOn_of_chain G t (hCsub.trans hsub) hC

lemma makespanOn_mono_ext {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    {G H : ActivityNetwork V} (hext : IsExtension G H) (S : Finset V) (t : V → R) :
    makespanOn G S t ≤ makespanOn H S t :=
  (makespanOn_le_iff G S t _).mpr fun _ hCsub hC =>
    le_makespanOn_of_chain H t hCsub (isChain_mono_ext hext hC)

lemma makespan_mono_ext {V : Type} [Fintype V] [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    {G H : ActivityNetwork V} (hext : IsExtension G H) (t : V → R) :
    makespan G t ≤ makespan H t :=
  makespanOn_mono_ext hext Finset.univ t

private lemma finset_nat_cast_sum {V : Type} [DecidableEq V]
    (K : Type*) [Semiring K] (C : Finset V) (t : V → ℕ) :
    ((C.sum t : ℕ) : K) = C.sum (fun v => (t v : K)) := by
  induction C using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, Nat.cast_add, ih]

/-- Lifting `ℕ`-valued makespan to any linearly ordered field `K` (e.g., `ℚ` or `ℝ`). -/
lemma makespanOn_cast {V : Type} [DecidableEq V]
    (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (G : ActivityNetwork V) (S : Finset V) (t : V → ℕ) :
    makespanOn G S (fun v => (t v : K)) = ((makespanOn G S t : ℕ) : K) := by
  apply le_antisymm
  · rw [makespanOn_le_iff]
    intro C hsub hC
    rw [← finset_nat_cast_sum K C t]
    exact Nat.cast_le.mpr (le_makespanOn_of_chain G t hsub hC)
  · rcases exists_chain_eq_makespanOn G S t with ⟨C, hsub, hC, heq⟩
    rw [← heq, finset_nat_cast_sum K C t]
    exact le_makespanOn_of_chain G (fun v => (t v : K)) hsub hC

lemma makespan_cast {V : Type} [Fintype V] [DecidableEq V]
    (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (G : ActivityNetwork V) (t : V → ℕ) :
    makespan G (fun v => (t v : K)) = ((makespan G t : ℕ) : K) :=
  makespanOn_cast K G Finset.univ t

/-- Makespan of a series composition `S = X ⊔ Y` (`∀ x ∈ X, ∀ y ∈ Y, G.rel x y`)
satisfies `makespanOn G X t + makespanOn G Y t ≤ makespanOn G S t`, and equality holds
when workloads are non-negative. -/
lemma makespanOn_series_ge {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R] [IsOrderedAddMonoid R]
    (G : ActivityNetwork V) {S X Y : Finset V}
    (hdisj : Disjoint X Y) (hunion : X ∪ Y = S)
    (hser : ∀ x ∈ X, ∀ y ∈ Y, G.rel x y) (t : V → R) :
    makespanOn G X t + makespanOn G Y t ≤ makespanOn G S t := by
  rcases exists_chain_eq_makespanOn G X t with ⟨CX, hCXsub, hCX, heqX⟩
  rcases exists_chain_eq_makespanOn G Y t with ⟨CY, hCYsub, hCY, heqY⟩
  have hdisjC : Disjoint CX CY := Disjoint.mono hCXsub hCYsub hdisj
  have hsubU : CX ∪ CY ⊆ S := by
    rw [← hunion]
    exact Finset.union_subset_union hCXsub hCYsub
  have hchainU : IsChain G (CX ∪ CY) := by
    intro u hu v hv hne
    rcases Finset.mem_union.mp hu with huX | huY <;>
    rcases Finset.mem_union.mp hv with hvX | hvY
    · exact hCX u huX v hvX hne
    · exact Or.inl (hser u (hCXsub huX) v (hCYsub hvY))
    · exact Or.inr (hser v (hCXsub hvX) u (hCYsub huY))
    · exact hCY u huY v hvY hne
  rw [← heqX, ← heqY, ← Finset.sum_union hdisjC]
  exact le_makespanOn_of_chain G t hsubU hchainU

lemma makespanOn_series_eq {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R] [IsOrderedAddMonoid R]
    (G : ActivityNetwork V) {S X Y : Finset V}
    (hdisj : Disjoint X Y) (hunion : X ∪ Y = S)
    (hser : ∀ x ∈ X, ∀ y ∈ Y, G.rel x y) (t : V → R) :
    makespanOn G S t = makespanOn G X t + makespanOn G Y t := by
  apply le_antisymm
  · rw [makespanOn_le_iff]
    intro C hCsub hC
    have hsplit : C = (C ∩ X) ∪ (C ∩ Y) := by
      ext v
      simp only [Finset.mem_union, Finset.mem_inter]
      constructor
      · intro hv
        have hvS : v ∈ X ∪ Y := hunion ▸ hCsub hv
        rcases Finset.mem_union.mp hvS with hvX | hvY
        · exact Or.inl ⟨hv, hvX⟩
        · exact Or.inr ⟨hv, hvY⟩
      · rintro (⟨hv, _⟩ | ⟨hv, _⟩) <;> exact hv
    have hdisjC : Disjoint (C ∩ X) (C ∩ Y) :=
      Disjoint.mono Finset.inter_subset_right Finset.inter_subset_right hdisj
    rw [hsplit, Finset.sum_union hdisjC]
    exact add_le_add
      (le_makespanOn_of_chain G t Finset.inter_subset_right
        (isChain_mono_subset Finset.inter_subset_left hC))
      (le_makespanOn_of_chain G t Finset.inter_subset_right
        (isChain_mono_subset Finset.inter_subset_left hC))
  · exact makespanOn_series_ge G hdisj hunion hser t

/-- Makespan of a parallel composition `S = X ⊔ Y` (no edges between `X` and `Y`). -/
lemma makespanOn_parallel_eq {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R]
    (G : ActivityNetwork V) {S X Y : Finset V}
    (hunion : X ∪ Y = S)
    (hpar : ∀ x ∈ X, ∀ y ∈ Y, ¬ G.rel x y ∧ ¬ G.rel y x) (t : V → R) :
    makespanOn G S t = max (makespanOn G X t) (makespanOn G Y t) := by
  apply le_antisymm
  · rw [makespanOn_le_iff]
    intro C hCsub hC
    by_cases hX : ∀ v ∈ C, v ∈ X
    · exact le_trans (le_makespanOn_of_chain G t hX hC) (le_max_left _ _)
    · push Not at hX
      rcases hX with ⟨y₀, hy₀C, hy₀nX⟩
      have hy₀Y : y₀ ∈ Y := by
        have := hunion ▸ hCsub hy₀C
        rcases Finset.mem_union.mp this with h | h
        · exact absurd h hy₀nX
        · exact h
      have hY : ∀ v ∈ C, v ∈ Y := by
        intro v hvC
        have hvXY : v ∈ X ∪ Y := hunion ▸ hCsub hvC
        rcases Finset.mem_union.mp hvXY with hvX | hvY
        · have hne : v ≠ y₀ := fun heq => hy₀nX (heq ▸ hvX)
          rcases hC v hvC y₀ hy₀C hne with h1 | h2
          · exact absurd h1 (hpar v hvX y₀ hy₀Y).1
          · exact absurd h2 (hpar v hvX y₀ hy₀Y).2
        · exact hvY
      exact le_trans (le_makespanOn_of_chain G t hY hC) (le_max_right _ _)
  · exact max_le
      (makespanOn_mono_subset G (hunion ▸ Finset.subset_union_left) t)
      (makespanOn_mono_subset G (hunion ▸ Finset.subset_union_right) t)

/-- Series-parallel grammar (`bosp.tex` L399–412): `g ::= a | (g + g) | (g · g)`. -/
inductive SPExpr (V : Type) : Type
  | leaf (v : V)
  | par (e₁ e₂ : SPExpr V)
  | ser (e₁ e₂ : SPExpr V)

/-- Vertex set occurring in an SP expression. -/
def SPExpr.verts {V : Type} [DecidableEq V] : SPExpr V → Finset V
  | .leaf v => {v}
  | .par e₁ e₂ => e₁.verts ∪ e₂.verts
  | .ser e₁ e₂ => e₁.verts ∪ e₂.verts

/-- Validity (`bosp.tex` L402): each activity appears at most once (disjoint sub-expressions). -/
def SPExpr.Valid {V : Type} [DecidableEq V] : SPExpr V → Prop
  | .leaf _ => True
  | .par e₁ e₂ => e₁.Valid ∧ e₂.Valid ∧ Disjoint e₁.verts e₂.verts
  | .ser e₁ e₂ => e₁.Valid ∧ e₂.Valid ∧ Disjoint e₁.verts e₂.verts

/-- Precedence relation generated by an SP expression (`bosp.tex` L409–412). -/
def SPExpr.exprRel {V : Type} [DecidableEq V] : SPExpr V → V → V → Prop
  | .leaf _, _, _ => False
  | .par e₁ e₂, u, v => e₁.exprRel u v ∨ e₂.exprRel u v
  | .ser e₁ e₂, u, v => e₁.exprRel u v ∨ e₂.exprRel u v ∨ (u ∈ e₁.verts ∧ v ∈ e₂.verts)

lemma SPExpr.exprRel_mem_verts {V : Type} [DecidableEq V] :
    ∀ {e : SPExpr V} {u v : V}, e.exprRel u v → u ∈ e.verts ∧ v ∈ e.verts
  | .leaf _, _, _, h => False.elim h
  | .par _ _, _, _, Or.inl h =>
      let ⟨hu, hv⟩ := exprRel_mem_verts h
      ⟨Finset.mem_union_left _ hu, Finset.mem_union_left _ hv⟩
  | .par _ _, _, _, Or.inr h =>
      let ⟨hu, hv⟩ := exprRel_mem_verts h
      ⟨Finset.mem_union_right _ hu, Finset.mem_union_right _ hv⟩
  | .ser _ _, _, _, Or.inl h =>
      let ⟨hu, hv⟩ := exprRel_mem_verts h
      ⟨Finset.mem_union_left _ hu, Finset.mem_union_left _ hv⟩
  | .ser _ _, _, _, Or.inr (Or.inl h) =>
      let ⟨hu, hv⟩ := exprRel_mem_verts h
      ⟨Finset.mem_union_right _ hu, Finset.mem_union_right _ hv⟩
  | .ser _ _, _, _, Or.inr (Or.inr ⟨hu, hv⟩) =>
      ⟨Finset.mem_union_left _ hu, Finset.mem_union_right _ hv⟩

/-- Max-plus makespan formula for an SP expression (`bosp.tex` Proposition L422–425). -/
def SPExpr.exprMakespan {V : Type} {R : Type*} [Add R] [Max R] (t : V → R) : SPExpr V → R
  | .leaf v => t v
  | .par e₁ e₂ => max (e₁.exprMakespan t) (e₂.exprMakespan t)
  | .ser e₁ e₂ => e₁.exprMakespan t + e₂.exprMakespan t

/-- `G` restricted to `S` is series-parallel (generated by a valid SP expression on `S`). -/
def IsSPOn {V : Type} [DecidableEq V] (G : ActivityNetwork V) (S : Finset V) : Prop :=
  ∃ e : SPExpr V, e.Valid ∧ e.verts = S ∧ ∀ u ∈ S, ∀ v ∈ S, G.rel u v ↔ e.exprRel u v

/-- `G` is series-parallel (`bosp.tex` Definition L399–404). -/
def IsSP {V : Type} [Fintype V] [DecidableEq V] (G : ActivityNetwork V) : Prop :=
  IsSPOn G Finset.univ

/-- Exact max-plus makespan theorem (`bosp.tex` Proposition L422–425): for any valid SP expression
representing `G` on `S`, `makespanOn G S t = e.exprMakespan t` when workloads are non-negative. -/
theorem makespanOn_eq_exprMakespan {V : Type} [DecidableEq V]
    {R : Type*} [AddCommMonoid R] [LinearOrder R] [IsOrderedAddMonoid R]
    (G : ActivityNetwork V) (t : V → R) (ht : ∀ v, (0 : R) ≤ t v)
    (e : SPExpr V) (hval : e.Valid)
    (hrel : ∀ u ∈ e.verts, ∀ v ∈ e.verts, G.rel u v ↔ e.exprRel u v) :
    makespanOn G e.verts t = e.exprMakespan t := by
  induction e with
  | leaf v =>
    change makespanOn G {v} t = t v
    apply le_antisymm
    · rw [makespanOn_le_iff]
      intro C hsub _
      rcases Finset.subset_singleton_iff.mp hsub with rfl | rfl
      · simpa using ht v
      · simp
    · exact singleton_le_makespanOn G t (Finset.mem_singleton_self v)
  | par e₁ e₂ ih₁ ih₂ =>
    rcases hval with ⟨hv₁, hv₂, hdisj⟩
    have hpar : ∀ x ∈ e₁.verts, ∀ y ∈ e₂.verts, ¬ G.rel x y ∧ ¬ G.rel y x := by
      intro x hx y hy
      have hxU : x ∈ (SPExpr.par e₁ e₂).verts := Finset.mem_union_left _ hx
      have hyU : y ∈ (SPExpr.par e₁ e₂).verts := Finset.mem_union_right _ hy
      constructor
      · intro hxy
        rcases (hrel x hxU y hyU).mp hxy with h1 | h2
        · exact Finset.disjoint_left.mp hdisj (SPExpr.exprRel_mem_verts h1).2 hy
        · exact Finset.disjoint_left.mp hdisj hx (SPExpr.exprRel_mem_verts h2).1
      · intro hyx
        rcases (hrel y hyU x hxU).mp hyx with h1 | h2
        · exact Finset.disjoint_left.mp hdisj (SPExpr.exprRel_mem_verts h1).1 hy
        · exact Finset.disjoint_left.mp hdisj hx (SPExpr.exprRel_mem_verts h2).2
    have hrel₁ : ∀ u ∈ e₁.verts, ∀ v ∈ e₁.verts, G.rel u v ↔ e₁.exprRel u v := by
      intro u hu v hv
      rw [hrel u (Finset.mem_union_left _ hu) v (Finset.mem_union_left _ hv)]
      simp only [SPExpr.exprRel, or_iff_left_iff_imp]
      intro h2
      exact absurd (SPExpr.exprRel_mem_verts h2).1 (Finset.disjoint_left.mp hdisj hu)
    have hrel₂ : ∀ u ∈ e₂.verts, ∀ v ∈ e₂.verts, G.rel u v ↔ e₂.exprRel u v := by
      intro u hu v hv
      rw [hrel u (Finset.mem_union_right _ hu) v (Finset.mem_union_right _ hv)]
      simp only [SPExpr.exprRel, or_iff_right_iff_imp]
      intro h1
      exact absurd hu (Finset.disjoint_left.mp hdisj (SPExpr.exprRel_mem_verts h1).1)
    change makespanOn G (e₁.verts ∪ e₂.verts) t = max (e₁.exprMakespan t) (e₂.exprMakespan t)
    rw [makespanOn_parallel_eq G rfl hpar t, ih₁ hv₁ hrel₁, ih₂ hv₂ hrel₂]
  | ser e₁ e₂ ih₁ ih₂ =>
    rcases hval with ⟨hv₁, hv₂, hdisj⟩
    have hser : ∀ x ∈ e₁.verts, ∀ y ∈ e₂.verts, G.rel x y := by
      intro x hx y hy
      exact (hrel x (Finset.mem_union_left _ hx) y (Finset.mem_union_right _ hy)).mpr
        (Or.inr (Or.inr ⟨hx, hy⟩))
    have hrel₁ : ∀ u ∈ e₁.verts, ∀ v ∈ e₁.verts, G.rel u v ↔ e₁.exprRel u v := by
      intro u hu v hv
      rw [hrel u (Finset.mem_union_left _ hu) v (Finset.mem_union_left _ hv)]
      simp only [SPExpr.exprRel]
      constructor
      · rintro (h1 | h2 | ⟨_, hv2⟩)
        · exact h1
        · exact absurd (SPExpr.exprRel_mem_verts h2).1 (Finset.disjoint_left.mp hdisj hu)
        · exact absurd hv2 (Finset.disjoint_left.mp hdisj hv)
      · exact Or.inl
    have hrel₂ : ∀ u ∈ e₂.verts, ∀ v ∈ e₂.verts, G.rel u v ↔ e₂.exprRel u v := by
      intro u hu v hv
      rw [hrel u (Finset.mem_union_right _ hu) v (Finset.mem_union_right _ hv)]
      simp only [SPExpr.exprRel]
      constructor
      · rintro (h1 | h2 | ⟨hu1, _⟩)
        · exact absurd hu (Finset.disjoint_left.mp hdisj (SPExpr.exprRel_mem_verts h1).1)
        · exact h2
        · exact absurd hu (Finset.disjoint_left.mp hdisj hu1)
      · exact fun h2 => Or.inr (Or.inl h2)
    change makespanOn G (e₁.verts ∪ e₂.verts) t = e₁.exprMakespan t + e₂.exprMakespan t
    rw [makespanOn_series_eq G hdisj rfl hser t, ih₁ hv₁ hrel₁, ih₂ hv₂ hrel₂]

/-- Induced `N` subposet inside `S` (`bosp.tex` L413–414, L702–703): four distinct vertices
`a, b, c, d ∈ S` with edges `a → c`, `a → d`, `b → d` and no other comparability among them. -/
def HasInducedNOn {V : Type} (G : ActivityNetwork V) (S : Finset V) : Prop :=
  ∃ a ∈ S, ∃ b ∈ S, ∃ c ∈ S, ∃ d ∈ S,
    a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
    G.rel a c ∧ G.rel a d ∧ G.rel b d ∧
    ¬ G.rel a b ∧ ¬ G.rel b a ∧
    ¬ G.rel b c ∧ ¬ G.rel c b ∧
    ¬ G.rel c d ∧ ¬ G.rel d c

def IsNFreeOn {V : Type} (G : ActivityNetwork V) (S : Finset V) : Prop :=
  ¬ HasInducedNOn G S

def HasInducedN {V : Type} [Fintype V] (G : ActivityNetwork V) : Prop :=
  HasInducedNOn G Finset.univ

def IsNFree {V : Type} [Fintype V] (G : ActivityNetwork V) : Prop :=
  IsNFreeOn G Finset.univ

lemma isNFreeOn_mono_subset {V : Type} {G : ActivityNetwork V} {S₁ S₂ : Finset V}
    (hsub : S₁ ⊆ S₂) (h : IsNFreeOn G S₂) : IsNFreeOn G S₁ := by
  rintro ⟨a, ha, b, hb, c, hc, d, hd, rest⟩
  exact h ⟨a, hsub ha, b, hsub hb, c, hsub hc, d, hsub hd, rest⟩

/-- Direction 1 of Valdes–Tarjan–Lawler: every SP network is N-free. -/
theorem isSPOn_imp_isNFreeOn {V : Type} [DecidableEq V]
    (G : ActivityNetwork V) (S : Finset V) (hsp : IsSPOn G S) : IsNFreeOn G S := by
  rcases hsp with ⟨e, hval, rfl, hrel⟩
  induction e with
  | leaf v =>
    rintro ⟨a, ha, b, hb, _, _, _, _, hab, _⟩
    simp only [SPExpr.verts, Finset.mem_singleton] at ha hb
    exact hab (ha.trans hb.symm)
  | par e₁ e₂ ih₁ ih₂ =>
    rcases hval with ⟨hv₁, hv₂, hdisj⟩
    have hrel₁ : ∀ u ∈ e₁.verts, ∀ v ∈ e₁.verts, G.rel u v ↔ e₁.exprRel u v := by
      intro u hu v hv
      rw [hrel u (Finset.mem_union_left _ hu) v (Finset.mem_union_left _ hv)]
      simp only [SPExpr.exprRel, or_iff_left_iff_imp]
      intro h2; exact absurd (SPExpr.exprRel_mem_verts h2).1 (Finset.disjoint_left.mp hdisj hu)
    have hrel₂ : ∀ u ∈ e₂.verts, ∀ v ∈ e₂.verts, G.rel u v ↔ e₂.exprRel u v := by
      intro u hu v hv
      rw [hrel u (Finset.mem_union_right _ hu) v (Finset.mem_union_right _ hv)]
      simp only [SPExpr.exprRel, or_iff_right_iff_imp]
      intro h1; exact absurd hu (Finset.disjoint_left.mp hdisj (SPExpr.exprRel_mem_verts h1).1)
    rintro ⟨a, ha, b, hb, c, hc, d, hd, hab, hac, had, hbc, hbd, hcd,
      hRac, hRad, hRbd, hnab, hnba, hnbc, hncb, hncd, hndc⟩
    have hsame : ∀ {u v}, u ∈ e₁.verts ∪ e₂.verts → v ∈ e₁.verts ∪ e₂.verts →
        G.rel u v → (u ∈ e₁.verts ↔ v ∈ e₁.verts) ∧ (u ∈ e₂.verts ↔ v ∈ e₂.verts) := by
      intro u v hu hv huv
      rcases (hrel u hu v hv).mp huv with h1 | h2
      · obtain ⟨hu1, hv1⟩ := SPExpr.exprRel_mem_verts h1
        exact ⟨⟨fun _ => hv1, fun _ => hu1⟩,
          ⟨fun hu2 => absurd hu2 (Finset.disjoint_left.mp hdisj hu1),
           fun hv2 => absurd hv2 (Finset.disjoint_left.mp hdisj hv1)⟩⟩
      · obtain ⟨hu2, hv2⟩ := SPExpr.exprRel_mem_verts h2
        exact ⟨⟨fun hu1 => absurd hu2 (Finset.disjoint_left.mp hdisj hu1),
                fun hv1 => absurd hv2 (Finset.disjoint_left.mp hdisj hv1)⟩,
          ⟨fun _ => hv2, fun _ => hu2⟩⟩
    have h_ac := hsame ha hc hRac
    have h_ad := hsame ha hd hRad
    have h_bd := hsame hb hd hRbd
    rcases Finset.mem_union.mp ha with ha1 | ha2
    · exact ih₁ hv₁ hrel₁ ⟨a, ha1, b, h_bd.1.mpr (h_ad.1.mp ha1), c, h_ac.1.mp ha1,
        d, h_ad.1.mp ha1, hab, hac, had, hbc, hbd, hcd, hRac, hRad, hRbd,
        hnab, hnba, hnbc, hncb, hncd, hndc⟩
    · exact ih₂ hv₂ hrel₂ ⟨a, ha2, b, h_bd.2.mpr (h_ad.2.mp ha2), c, h_ac.2.mp ha2,
        d, h_ad.2.mp ha2, hab, hac, had, hbc, hbd, hcd, hRac, hRad, hRbd,
        hnab, hnba, hnbc, hncb, hncd, hndc⟩
  | ser e₁ e₂ ih₁ ih₂ =>
    rcases hval with ⟨hv₁, hv₂, hdisj⟩
    have hrel₁ : ∀ u ∈ e₁.verts, ∀ v ∈ e₁.verts, G.rel u v ↔ e₁.exprRel u v := by
      intro u hu v hv
      rw [hrel u (Finset.mem_union_left _ hu) v (Finset.mem_union_left _ hv)]
      simp only [SPExpr.exprRel]
      constructor
      · rintro (h1 | h2 | ⟨_, hv2⟩)
        · exact h1
        · exact absurd (SPExpr.exprRel_mem_verts h2).1 (Finset.disjoint_left.mp hdisj hu)
        · exact absurd hv2 (Finset.disjoint_left.mp hdisj hv)
      · exact Or.inl
    have hrel₂ : ∀ u ∈ e₂.verts, ∀ v ∈ e₂.verts, G.rel u v ↔ e₂.exprRel u v := by
      intro u hu v hv
      rw [hrel u (Finset.mem_union_right _ hu) v (Finset.mem_union_right _ hv)]
      simp only [SPExpr.exprRel]
      constructor
      · rintro (h1 | h2 | ⟨hu1, _⟩)
        · exact absurd hu (Finset.disjoint_left.mp hdisj (SPExpr.exprRel_mem_verts h1).1)
        · exact h2
        · exact absurd hu (Finset.disjoint_left.mp hdisj hu1)
      · exact fun h2 => Or.inr (Or.inl h2)
    have hser : ∀ x ∈ e₁.verts, ∀ y ∈ e₂.verts, G.rel x y := fun x hx y hy =>
      (hrel x (Finset.mem_union_left _ hx) y (Finset.mem_union_right _ hy)).mpr
        (Or.inr (Or.inr ⟨hx, hy⟩))
    have hnoBack : ∀ y ∈ e₂.verts, ∀ x ∈ e₁.verts, ¬ G.rel y x := fun y hy x hx =>
      G.asymm (hser x hx y hy)
    rintro ⟨a, ha, b, hb, c, hc, d, hd, hab, hac, had, hbc, hbd, hcd,
      hRac, hRad, hRbd, hnab, hnba, hnbc, hncb, hncd, hndc⟩
    rcases Finset.mem_union.mp ha with ha1 | ha2
    · have hb1 : b ∈ e₁.verts := by
        rcases Finset.mem_union.mp hb with hb1 | hb2
        · exact hb1
        · exact absurd (hser a ha1 b hb2) hnab
      have hc1 : c ∈ e₁.verts := by
        rcases Finset.mem_union.mp hc with hc1 | hc2
        · exact hc1
        · exact absurd (hser b hb1 c hc2) hnbc
      have hd1 : d ∈ e₁.verts := by
        rcases Finset.mem_union.mp hd with hd1 | hd2
        · exact hd1
        · exact absurd (hser c hc1 d hd2) hncd
      exact ih₁ hv₁ hrel₁ ⟨a, ha1, b, hb1, c, hc1, d, hd1,
        hab, hac, had, hbc, hbd, hcd, hRac, hRad, hRbd, hnab, hnba, hnbc, hncb, hncd, hndc⟩
    · have hc2 : c ∈ e₂.verts := by
        rcases Finset.mem_union.mp hc with hc1 | hc2
        · exact absurd hRac (hnoBack a ha2 c hc1)
        · exact hc2
      have hd2 : d ∈ e₂.verts := by
        rcases Finset.mem_union.mp hd with hd1 | hd2
        · exact absurd hRad (hnoBack a ha2 d hd1)
        · exact hd2
      have hb2 : b ∈ e₂.verts := by
        rcases Finset.mem_union.mp hb with hb1 | hb2
        · exact absurd (hser b hb1 c hc2) hnbc
        · exact hb2
      exact ih₂ hv₂ hrel₂ ⟨a, ha2, b, hb2, c, hc2, d, hd2,
        hab, hac, had, hbc, hbd, hcd, hRac, hRad, hRbd, hnab, hnba, hnbc, hncb, hncd, hndc⟩

end ActivityNetworksAndSP

/-! ## Section 2: Seinsche's Theorem (`P_4`-Free Dichotomy) & Valdes–Tarjan–Lawler Equivalence -/

section SeinscheAndVTL

/-- Symmetric, irreflexive binary relation on `V` (undirected graph without requiring `Fintype`). -/
structure SymIrrefl (V : Type) where
  adj : V → V → Prop
  symm : ∀ {u v}, adj u v → adj v u
  irrefl : ∀ u, ¬ adj u u

/-- Complement graph `Γᶜ` of `Γ : SymIrrefl V`. -/
def SymIrrefl.compl {V : Type} (Γ : SymIrrefl V) : SymIrrefl V where
  adj u v := u ≠ v ∧ ¬ Γ.adj u v
  symm := fun ⟨hne, hna⟩ => ⟨hne.symm, fun h => hna (Γ.symm h)⟩
  irrefl := fun _ ⟨hne, _⟩ => hne rfl

lemma SymIrrefl.compl_compl_adj {V : Type} (Γ : SymIrrefl V) {u v : V} :
    Γ.compl.compl.adj u v ↔ Γ.adj u v := by
  simp only [SymIrrefl.compl]
  constructor
  · rintro ⟨hne, h⟩
    by_contra hna
    exact h ⟨hne, hna⟩
  · intro h
    refine ⟨fun heq => Γ.irrefl u (heq ▸ h), fun ⟨_, hna⟩ => hna h⟩

/-- Undirected reachability inside `S : Finset V`. -/
inductive ReachOn {V : Type} (Γ : SymIrrefl V) (S : Finset V) : V → V → Prop
  | refl {u : V} (hu : u ∈ S) : ReachOn Γ S u u
  | step {u w v : V} (hu : u ∈ S) (hw : w ∈ S) (hadj : Γ.adj u w)
      (hrest : ReachOn Γ S w v) : ReachOn Γ S u v

lemma ReachOn.mem_left {V : Type} {Γ : SymIrrefl V} {S : Finset V} {u v : V}
    (h : ReachOn Γ S u v) : u ∈ S := by
  cases h with
  | refl hu => exact hu
  | step hu _ _ _ => exact hu

lemma ReachOn.mem_right {V : Type} {Γ : SymIrrefl V} {S : Finset V} {u v : V}
    (h : ReachOn Γ S u v) : v ∈ S := by
  induction h with
  | refl hu => exact hu
  | step _ _ _ _ ih => exact ih

lemma ReachOn.trans {V : Type} {Γ : SymIrrefl V} {S : Finset V} {u v w : V}
    (h₁ : ReachOn Γ S u v) (h₂ : ReachOn Γ S v w) : ReachOn Γ S u w := by
  induction h₁ with
  | refl _ => exact h₂
  | step hu hw hadj _ ih => exact ReachOn.step hu hw hadj (ih h₂)

lemma ReachOn.symm {V : Type} {Γ : SymIrrefl V} {S : Finset V} {u v : V}
    (h : ReachOn Γ S u v) : ReachOn Γ S v u := by
  induction h with
  | refl hu => exact ReachOn.refl hu
  | step hu hw hadj _ ih =>
      exact ih.trans (ReachOn.step hw hu (Γ.symm hadj) (ReachOn.refl hu))

lemma ReachOn.congr_adj {V : Type} {Γ₁ Γ₂ : SymIrrefl V} {S : Finset V}
    (hiff : ∀ u v, Γ₁.adj u v ↔ Γ₂.adj u v) {u v : V}
    (h : ReachOn Γ₁ S u v) : ReachOn Γ₂ S u v := by
  induction h with
  | refl hu => exact ReachOn.refl hu
  | step hu hw hadj _ ih => exact ReachOn.step hu hw ((hiff _ _).mp hadj) ih

lemma ReachOn.mono_adj {V : Type} {Γ₁ Γ₂ : SymIrrefl V} {S : Finset V}
    (himp : ∀ u v, Γ₁.adj u v → Γ₂.adj u v) {u v : V}
    (h : ReachOn Γ₁ S u v) : ReachOn Γ₂ S u v := by
  induction h with
  | refl hu => exact ReachOn.refl hu
  | step hu hw hadj _ ih => exact ReachOn.step hu hw (himp _ _ hadj) ih

/-- Connectedness of `Γ` restricted to `S`. -/
def ConnectedOn {V : Type} (Γ : SymIrrefl V) (S : Finset V) : Prop :=
  ∀ u ∈ S, ∀ v ∈ S, ReachOn Γ S u v

/-- Induced `P_4` (`w - x - y - z`) inside `S`. -/
def HasInducedP4On {V : Type} (Γ : SymIrrefl V) (S : Finset V) : Prop :=
  ∃ w ∈ S, ∃ x ∈ S, ∃ y ∈ S, ∃ z ∈ S,
    w ≠ x ∧ w ≠ y ∧ w ≠ z ∧ x ≠ y ∧ x ≠ z ∧ y ≠ z ∧
    Γ.adj w x ∧ Γ.adj x y ∧ Γ.adj y z ∧
    ¬ Γ.adj w y ∧ ¬ Γ.adj w z ∧ ¬ Γ.adj x z

def P4FreeOn {V : Type} (Γ : SymIrrefl V) (S : Finset V) : Prop :=
  ¬ HasInducedP4On Γ S

lemma p4FreeOn_mono_subset {V : Type} {Γ : SymIrrefl V} {S₁ S₂ : Finset V}
    (hsub : S₁ ⊆ S₂) (h : P4FreeOn Γ S₂) : P4FreeOn Γ S₁ := by
  rintro ⟨w, hw, x, hx, y, hy, z, hz, rest⟩
  exact h ⟨w, hsub hw, x, hsub hx, y, hsub hy, z, hsub hz, rest⟩

/-- `P_4` is self-complementary: `w - x - y - z` in `Γ` ↔ `y - w - z - x` in `Γᶜ`. -/
lemma p4FreeOn_compl {V : Type} {Γ : SymIrrefl V} {S : Finset V}
    (h : P4FreeOn Γ S) : P4FreeOn Γ.compl S := by
  rintro ⟨w, hw, x, hx, y, hy, z, hz, hwx, hwy, hwz, hxy, hxz, hyz,
    hawx, haxy, hayz, hnwy, hnwz, hnxz⟩
  -- In `Γ.compl`, non-edges of `Γ.compl` between distinct vertices are edges of `Γ`:
  have hGwy : Γ.adj w y := by
    by_contra hna; exact hnwy ⟨hwy, hna⟩
  have hGwz : Γ.adj w z := by
    by_contra hna; exact hnwz ⟨hwz, hna⟩
  have hGxz : Γ.adj x z := by
    by_contra hna; exact hnxz ⟨hxz, hna⟩
  -- So `y - w - z - x` is an induced `P_4` in `Γ`!
  exact h ⟨y, hy, w, hw, z, hz, x, hx,
    hwy.symm, hyz, hxy.symm, hwz, hwx, hxz.symm,
    Γ.symm hGwy, hGwz, Γ.symm hGxz,
    hayz.2, fun h' => haxy.2 (Γ.symm h'), hawx.2⟩

/-- Walk boundary lemma: along any walk in `S` from a vertex satisfying `P` to one failing `P`,
there is an adjacent pair `(u, v)` in `S` with `P u` and `¬ P v`. -/
private lemma walk_cross_pred {V : Type} {Γ : SymIrrefl V} {S : Finset V}
    (P : V → Prop) {a b : V} (hwalk : ReachOn Γ S a b) (ha : P a) (hb : ¬ P b) :
    ∃ u ∈ S, ∃ v ∈ S, Γ.adj u v ∧ P u ∧ ¬ P v := by
  induction hwalk with
  | refl _ => exact absurd ha hb
  | @step u w _ hu hw hadj _ ih =>
    by_cases hPw : P w
    · exact ih hPw hb
    · exact ⟨u, hu, w, hw, hadj, ha, hPw⟩

/-- Key step of Seinsche's Theorem: if `Γ` is `P_4`-free on `S`, `x ∈ S`, `S' = S.erase x` is
nonempty, and `Γ` is disconnected on `S'`, then either `Γ` is disconnected on `S` or `Γᶜ` is
disconnected on `S`. -/
private lemma seinsche_step_on {V : Type} [DecidableEq V]
    (Γ : SymIrrefl V) {S : Finset V} {x : V} (hx : x ∈ S)
    (hS'ne : (S.erase x).Nonempty) (hp4 : P4FreeOn Γ S)
    (hdisc : ¬ ConnectedOn Γ (S.erase x)) :
    ¬ ConnectedOn Γ S ∨ ¬ ConnectedOn Γ.compl S := by
  by_cases hconn : ConnectedOn Γ S
  · right
    set S' := S.erase x
    by_cases hall : ∀ v ∈ S', Γ.adj x v
    · -- `x` is isolated in `Γᶜ` on `S`: cannot reach any `v₀ ∈ S'`!
      rcases hS'ne with ⟨v₀, hv₀⟩
      intro hconnC
      have hwalk := hconnC x hx v₀ (Finset.mem_of_mem_erase hv₀)
      have hv₀ne : x ≠ v₀ := (Finset.mem_erase.mp hv₀).1.symm
      cases hwalk with
      | refl => exact hv₀ne rfl
      | step _ hw hadj _ =>
        have hw' : _ ∈ S' := Finset.mem_erase.mpr ⟨hadj.1.symm, hw⟩
        exact hadj.2 (hall _ hw')
    · -- There is `u ∈ S'` non-adjacent to `x`. Derive a `P_4` contradiction!
      push Not at hall
      rcases hall with ⟨u, huS', hnux⟩
      classical
      let C : Finset V := S'.filter (fun v => ReachOn Γ S' u v)
      let D : Finset V := S' \ C
      have huC : u ∈ C := Finset.mem_filter.mpr ⟨huS', ReachOn.refl huS'⟩
      have hCsub : C ⊆ S' := Finset.filter_subset _ _
      have hDsub : D ⊆ S' := Finset.sdiff_subset
      have hDne : D.Nonempty := by
        by_contra hDemp
        rw [Finset.not_nonempty_iff_eq_empty] at hDemp
        apply hdisc
        intro a ha b hb
        have haC : a ∈ C := by
          by_contra ha_not
          have : a ∈ D := Finset.mem_sdiff.mpr ⟨ha, ha_not⟩
          rw [hDemp] at this; exact Finset.notMem_empty a this
        have hbC : b ∈ C := by
          by_contra hb_not
          have : b ∈ D := Finset.mem_sdiff.mpr ⟨hb, hb_not⟩
          rw [hDemp] at this; exact Finset.notMem_empty b this
        exact ((Finset.mem_filter.mp haC).2.symm).trans (Finset.mem_filter.mp hbC).2
      have hnoCD : ∀ c ∈ C, ∀ d ∈ D, ¬ Γ.adj c d := by
        intro c hc d hd hcd
        have hdS' : d ∈ S' := hDsub hd
        have hdC : d ∈ C := Finset.mem_filter.mpr
          ⟨hdS', (Finset.mem_filter.mp hc).2.trans (ReachOn.step (hCsub hc) hdS' hcd (ReachOn.refl hdS'))⟩
        exact (Finset.mem_sdiff.mp hd).2 hdC
      -- Find `d ∈ D` adjacent to `x` by walking in `S` from `d₀ ∈ D` to `x`.
      rcases hDne with ⟨d₀, hd₀D⟩
      have hwalk_dx : ReachOn Γ S d₀ x := hconn d₀ (Finset.mem_of_mem_erase (hDsub hd₀D)) x hx
      have hxnD : x ∉ D := fun hxD => (Finset.mem_erase.mp (hDsub hxD)).1 rfl
      obtain ⟨d, _, w₁, hw₁S, hdw₁, hdD, hw₁nD⟩ := walk_cross_pred (· ∈ D) hwalk_dx hd₀D hxnD
      have hw₁x : w₁ = x := by
        by_contra hne
        have hw₁S' : w₁ ∈ S' := Finset.mem_erase.mpr ⟨hne, hw₁S⟩
        have hw₁C : w₁ ∈ C := by
          by_contra hw₁nC; exact hw₁nD (Finset.mem_sdiff.mpr ⟨hw₁S', hw₁nC⟩)
        exact hnoCD w₁ hw₁C d hdD (Γ.symm hdw₁)
      rw [hw₁x] at hdw₁
      -- Find `c₀ ∈ C` adjacent to `x` by walking in `S` from `u ∈ C` to `x`.
      have hwalk_ux : ReachOn Γ S u x := hconn u (Finset.mem_of_mem_erase huS') x hx
      have hxnC : x ∉ C := fun hxC => (Finset.mem_erase.mp (hCsub hxC)).1 rfl
      obtain ⟨c₀, _, w₂, hw₂S, hc₀w₂, hc₀C, hw₂nC⟩ := walk_cross_pred (· ∈ C) hwalk_ux huC hxnC
      have hw₂x : w₂ = x := by
        by_contra hne
        have hw₂S' : w₂ ∈ S' := Finset.mem_erase.mpr ⟨hne, hw₂S⟩
        have hw₂D : w₂ ∈ D := Finset.mem_sdiff.mpr ⟨hw₂S', hw₂nC⟩
        exact hnoCD c₀ hc₀C w₂ hw₂D hc₀w₂
      rw [hw₂x] at hc₀w₂
      -- Walk inside `S'` from `c₀` (adjacent to `x`) to `u` (not adjacent to `x`)!
      have hwalk_c₀u : ReachOn Γ S' c₀ u := (Finset.mem_filter.mp hc₀C).2.symm
      have hcrossC : ∃ c₁ ∈ C, ∃ c₂ ∈ C, Γ.adj c₁ c₂ ∧ Γ.adj x c₁ ∧ ¬ Γ.adj x c₂ := by
        have hgo : ∀ {a b : V}, ReachOn Γ S' a b → a ∈ C → Γ.adj x a → ¬ Γ.adj x b →
            ∃ c₁ ∈ C, ∃ c₂ ∈ C, Γ.adj c₁ c₂ ∧ Γ.adj x c₁ ∧ ¬ Γ.adj x c₂ := by
          intro a b hw
          induction hw with
          | refl _ => intro _ hxa hnb; exact absurd hxa hnb
          | @step a' b' _ ha hb hab _ ih =>
            intro haC hxa hnb
            have hbC : b' ∈ C := Finset.mem_filter.mpr
              ⟨hb, (Finset.mem_filter.mp haC).2.trans (ReachOn.step ha hb hab (ReachOn.refl hb))⟩
            by_cases hxb : Γ.adj x b'
            · exact ih hbC hxb hnb
            · exact ⟨a', haC, b', hbC, hab, hxa, hxb⟩
        exact hgo hwalk_c₀u hc₀C (Γ.symm hc₀w₂) hnux
      rcases hcrossC with ⟨c₁, hc₁C, c₂, hc₂C, hc₁c₂', hxc₁', hnxc₂'⟩
      -- Exhibit induced `P_4`: `d - x - c₁ - c₂` inside `S`!
      have hdS : d ∈ S := Finset.mem_of_mem_erase (hDsub hdD)
      have hc₁S : c₁ ∈ S := Finset.mem_of_mem_erase (hCsub hc₁C)
      have hc₂S : c₂ ∈ S := Finset.mem_of_mem_erase (hCsub hc₂C)
      have hdx_ne : d ≠ x := (Finset.mem_erase.mp (hDsub hdD)).1
      have hxc₁_ne : x ≠ c₁ := (Finset.mem_erase.mp (hCsub hc₁C)).1.symm
      have hxc₂_ne : x ≠ c₂ := (Finset.mem_erase.mp (hCsub hc₂C)).1.symm
      have hdc₁_ne : d ≠ c₁ := fun h => (Finset.mem_sdiff.mp hdD).2 (h ▸ hc₁C)
      have hdc₂_ne : d ≠ c₂ := fun h => (Finset.mem_sdiff.mp hdD).2 (h ▸ hc₂C)
      have hc₁c₂_ne : c₁ ≠ c₂ := fun h => Γ.irrefl c₁ (h ▸ hc₁c₂')
      exact False.elim (hp4 ⟨d, hdS, x, hx, c₁, hc₁S, c₂, hc₂S,
        hdx_ne, hdc₁_ne, hdc₂_ne, hxc₁_ne, hxc₂_ne, hc₁c₂_ne,
        hdw₁, hxc₁', hc₁c₂',
        fun h => hnoCD c₁ hc₁C d hdD (Γ.symm h),
        fun h => hnoCD c₂ hc₂C d hdD (Γ.symm h),
        hnxc₂'⟩)
  · exact Or.inl hconn

/-- **Seinsche's Theorem (1974):** Every finite `P_4`-free graph on `|S| ≥ 2` vertices is
either disconnected or has a disconnected complement. -/
theorem seinsche_on {V : Type} [DecidableEq V]
    (Γ : SymIrrefl V) : ∀ (n : ℕ) (S : Finset V), S.card = n → 2 ≤ n → P4FreeOn Γ S →
    ¬ ConnectedOn Γ S ∨ ¬ ConnectedOn Γ.compl S := by
  intro n
  induction n with
  | zero => intro _ _ h2; omega
  | succ k ih =>
    intro S hcard h2 hp4
    by_cases hk2 : k = 1
    · -- Base case `|S| = 2`: `S = {a, b}` with `a ≠ b`.
      subst hk2
      obtain ⟨a, b, hab, rfl⟩ := Finset.card_eq_two.mp hcard
      by_cases hadj : Γ.adj a b
      · right
        intro hconnC
        have hw := hconnC a (by simp) b (by simp)
        cases hw with
        | refl => exact hab rfl
        | step _ hw hstep _ =>
          simp only [Finset.mem_insert, Finset.mem_singleton] at hw
          rcases hw with rfl | rfl
          · exact hstep.1 rfl
          · exact hstep.2 hadj
      · left
        intro hconn
        have hw := hconn a (by simp) b (by simp)
        cases hw with
        | refl => exact hab rfl
        | step _ hw hstep _ =>
          simp only [Finset.mem_insert, Finset.mem_singleton] at hw
          rcases hw with heq | heq
          · rw [heq] at hstep; exact Γ.irrefl a hstep
          · rw [heq] at hstep; exact hadj hstep
    · -- Inductive step `|S| = k + 1 ≥ 3`: remove any `x ∈ S`!
      have hk_ge2 : 2 ≤ k := by omega
      have hSne : S.Nonempty := Finset.card_pos.mp (by omega)
      rcases hSne with ⟨x, hx⟩
      have hS'card : (S.erase x).card = k := by rw [Finset.card_erase_of_mem hx, hcard]; omega
      have hS'ne : (S.erase x).Nonempty := Finset.card_pos.mp (by omega)
      have hp4' : P4FreeOn Γ (S.erase x) := p4FreeOn_mono_subset (Finset.erase_subset x S) hp4
      rcases ih (S.erase x) hS'card hk_ge2 hp4' with hdisc | hdiscC
      · exact seinsche_step_on Γ hx hS'ne hp4 hdisc
      · have hstep := seinsche_step_on Γ.compl hx hS'ne (p4FreeOn_compl hp4) hdiscC
        rcases hstep with hC | hCC
        · exact Or.inr hC
        · left
          intro hconn
          exact hCC (fun u hu v hv => (hconn u hu v hv).congr_adj (fun _ _ => Γ.compl_compl_adj.symm))

/-- Undirected comparability graph `compGraph G` of an activity network `G`. -/
def compGraph {V : Type} (G : ActivityNetwork V) : SymIrrefl V where
  adj u v := G.rel u v ∨ G.rel v u
  symm := fun h => h.symm
  irrefl := fun u h => h.elim (G.irrefl u) (G.irrefl u)

/-- Every induced `P_4` in `compGraph G` is an induced `N` in `G`: hence `IsNFreeOn G S → P4FreeOn (compGraph G) S`. -/
lemma isNFreeOn_imp_p4FreeOn {V : Type} {G : ActivityNetwork V} {S : Finset V}
    (hnf : IsNFreeOn G S) : P4FreeOn (compGraph G) S := by
  rintro ⟨w, hw, x, hx, y, hy, z, hz, hwx, hwy, hwz, hxy, hxz, hyz,
    hawx, haxy, hayz, hnwy, hnwz, hnxz⟩
  have hnw_y : ¬ G.rel w y ∧ ¬ G.rel y w := ⟨fun h => hnwy (Or.inl h), fun h => hnwy (Or.inr h)⟩
  have hnw_z : ¬ G.rel w z ∧ ¬ G.rel z w := ⟨fun h => hnwz (Or.inl h), fun h => hnwz (Or.inr h)⟩
  have hnx_z : ¬ G.rel x z ∧ ¬ G.rel z x := ⟨fun h => hnxz (Or.inl h), fun h => hnxz (Or.inr h)⟩
  rcases hawx with hwx' | hxw'
  · -- `w → x`: transitivity forces `y → x` and `y → z`, giving induced `N` `(y, w, z, x)`!
    have hyx' : G.rel y x := haxy.elim (fun hxy' => absurd (G.trans hwx' hxy') hnw_y.1) id
    have hyz' : G.rel y z := hayz.elim id (fun hzy' => absurd (G.trans hzy' hyx') hnx_z.2)
    exact hnf ⟨y, hy, w, hw, z, hz, x, hx,
      hwy.symm, hyz, hxy.symm, hwz, hwx, hxz.symm,
      hyz', hyx', hwx',
      hnw_y.2, hnw_y.1, hnw_z.1, hnw_z.2, hnx_z.2, hnx_z.1⟩
  · -- `x → w`: transitivity forces `x → y` and `z → y`, giving induced `N` `(x, z, w, y)`!
    have hxy' : G.rel x y := haxy.elim id (fun hyx' => absurd (G.trans hyx' hxw') hnw_y.2)
    have hzy' : G.rel z y := hayz.elim (fun hyz' => absurd (G.trans hxy' hyz') hnx_z.1) id
    exact hnf ⟨x, hx, z, hz, w, hw, y, hy,
      hxz, hwx.symm, hxy, hwz.symm, hyz.symm, hwy,
      hxw', hxy', hzy',
      hnx_z.1, hnx_z.2, hnw_z.2, hnw_z.1, hnw_y.1, hnw_y.2⟩

/-- **Top-level parallel split** for any disconnected subset `S`. -/
lemma disconnected_parallel_split_on {V : Type} [DecidableEq V]
    (G : ActivityNetwork V) {S : Finset V} (hdisc : ¬ ConnectedOn (compGraph G) S) :
    ∃ X Y : Finset V, X.Nonempty ∧ Y.Nonempty ∧ Disjoint X Y ∧ X ∪ Y = S ∧
      ∀ x ∈ X, ∀ y ∈ Y, ¬ G.rel x y ∧ ¬ G.rel y x := by
  classical
  have hex : ∃ a ∈ S, ∃ b ∈ S, ¬ ReachOn (compGraph G) S a b := by
    by_contra h; push Not at h; exact hdisc h
  rcases hex with ⟨a, ha, b, hb, hnab⟩
  let X : Finset V := S.filter (fun v => ReachOn (compGraph G) S a v)
  let Y : Finset V := S \ X
  refine ⟨X, Y, ⟨a, Finset.mem_filter.mpr ⟨ha, ReachOn.refl ha⟩⟩,
    ⟨b, Finset.mem_sdiff.mpr ⟨hb, fun hbX => hnab (Finset.mem_filter.mp hbX).2⟩⟩,
    Finset.disjoint_sdiff, Finset.union_sdiff_of_subset (Finset.filter_subset _ _), ?_⟩
  intro x hx y hy
  have hxS : x ∈ S := (Finset.mem_filter.mp hx).1
  have hyS : y ∈ S := (Finset.mem_sdiff.mp hy).1
  have hy_notX : y ∉ X := (Finset.mem_sdiff.mp hy).2
  constructor
  · intro hxy
    exact hy_notX (Finset.mem_filter.mpr
      ⟨hyS, (Finset.mem_filter.mp hx).2.trans (ReachOn.step hxS hyS (Or.inl hxy) (ReachOn.refl hyS))⟩)
  · intro hyx
    exact hy_notX (Finset.mem_filter.mpr
      ⟨hyS, (Finset.mem_filter.mp hx).2.trans (ReachOn.step hxS hyS (Or.inr hyx) (ReachOn.refl hyS))⟩)

/-- **Top-level series split (`bosp.tex` Lemma `connected`):** every weakly connected N-free
activity network on `|S| ≥ 2` vertices partitions into nonempty `X ⊔ Y = S` with `X × Y ⊆ E`. -/
theorem connected_series_split_on {V : Type} [DecidableEq V]
    (G : ActivityNetwork V) {S : Finset V} (hcard : 2 ≤ S.card)
    (hnf : IsNFreeOn G S) (hconn : ConnectedOn (compGraph G) S) :
    ∃ X Y : Finset V, X.Nonempty ∧ Y.Nonempty ∧ Disjoint X Y ∧ X ∪ Y = S ∧
      ∀ x ∈ X, ∀ y ∈ Y, G.rel x y := by
  classical
  have hp4 : P4FreeOn (compGraph G) S := isNFreeOn_imp_p4FreeOn hnf
  have hdiscC : ¬ ConnectedOn (compGraph G).compl S := by
    rcases seinsche_on (compGraph G) S.card S rfl hcard hp4 with h1 | h2
    · exact absurd hconn h1
    · exact h2
  have hex : ∃ a ∈ S, ∃ b ∈ S, ¬ ReachOn (compGraph G).compl S a b := by
    by_contra h; push Not at h; exact hdiscC h
  rcases hex with ⟨a₀, ha₀, b₀, hb₀, hnab⟩
  -- `A` is the connected component of `a₀` in the incomparability graph `(compGraph G).compl`,
  -- and `B = S \ A` is nonempty; every `a ∈ A` and `b ∈ B` are comparable in `G`!
  let A : Finset V := S.filter (fun v => ReachOn (compGraph G).compl S a₀ v)
  let B : Finset V := S \ A
  have hAne : A.Nonempty := ⟨a₀, Finset.mem_filter.mpr ⟨ha₀, ReachOn.refl ha₀⟩⟩
  have hBne : B.Nonempty := ⟨b₀, Finset.mem_sdiff.mpr ⟨hb₀, fun hbA => hnab (Finset.mem_filter.mp hbA).2⟩⟩
  have hAsub : A ⊆ S := Finset.filter_subset _ _
  have hBsub : B ⊆ S := Finset.sdiff_subset
  have hcompAB : ∀ a ∈ A, ∀ b ∈ B, G.rel a b ∨ G.rel b a := by
    intro a ha b hb
    have haS : a ∈ S := hAsub ha
    have hbS : b ∈ S := hBsub hb
    have hne : a ≠ b := fun heq => (Finset.mem_sdiff.mp hb).2 (heq ▸ ha)
    by_contra hinc
    have hadjC : (compGraph G).compl.adj a b := ⟨hne, hinc⟩
    have hbA : b ∈ A := Finset.mem_filter.mpr
      ⟨hbS, (Finset.mem_filter.mp ha).2.trans (ReachOn.step haS hbS hadjC (ReachOn.refl hbS))⟩
    exact (Finset.mem_sdiff.mp hb).2 hbA
  -- Key uniformity: because `A` is connected in the incomparability graph, each `b ∈ B` has the
  -- SAME orientation (`a < b` or `b < a`) relative to ALL `a ∈ A`!
  have hunif : ∀ b ∈ B, (∀ a ∈ A, G.rel a b) ∨ (∀ a ∈ A, G.rel b a) := by
    intro b hb
    have hstep_pres : ∀ {u v : V}, ReachOn (compGraph G).compl S u v → u ∈ A →
        (G.rel u b → G.rel v b) ∧ (G.rel b u → G.rel b v) := by
      intro u v hwalk
      induction hwalk with
      | refl _ => intro _; exact ⟨id, id⟩
      | step hu hw hadj hrest ih =>
        intro huA
        have hwA : _ ∈ A := Finset.mem_filter.mpr
          ⟨hw, (Finset.mem_filter.mp huA).2.trans (ReachOn.step hu hw hadj (ReachOn.refl hw))⟩
        have hstep := ih hwA
        constructor
        · intro hub
          apply hstep.1
          rcases hcompAB _ hwA b hb with hwb | hbw
          · exact hwb
          · exact absurd (Or.inl (G.trans hub hbw)) hadj.2
        · intro hbu
          apply hstep.2
          rcases hcompAB _ hwA b hb with hwb | hbw
          · exact absurd (Or.inr (G.trans hwb hbu)) hadj.2
          · exact hbw
    have ha₀A : a₀ ∈ A := Finset.mem_filter.mpr ⟨ha₀, ReachOn.refl ha₀⟩
    rcases hcompAB a₀ ha₀A b hb with ha₀b | hba₀
    · left
      intro a ha
      exact (hstep_pres (Finset.mem_filter.mp ha).2 ha₀A).1 ha₀b
    · right
      intro a ha
      exact (hstep_pres (Finset.mem_filter.mp ha).2 ha₀A).2 hba₀
  let Bpos : Finset V := B.filter (fun b => ∀ a ∈ A, G.rel a b)
  let Bneg : Finset V := B \ Bpos
  have hBneg : ∀ b ∈ Bneg, ∀ a ∈ A, G.rel b a := by
    intro b hb
    rcases Finset.mem_sdiff.mp hb with ⟨hbB, hnot⟩
    rcases hunif b hbB with hpos | hneg
    · exact absurd (Finset.mem_filter.mpr ⟨hbB, hpos⟩) hnot
    · exact hneg
  by_cases hpos_ne : Bpos.Nonempty
  · -- Take `X = Bneg ∪ A`, `Y = Bpos`!
    refine ⟨Bneg ∪ A, Bpos, hAne.mono Finset.subset_union_right, hpos_ne, ?_, ?_, ?_⟩
    · rw [Finset.disjoint_union_left]
      exact ⟨Finset.sdiff_disjoint,
        Disjoint.mono_right (Finset.filter_subset _ _) Finset.disjoint_sdiff⟩
    · ext v
      simp only [Finset.mem_union, Finset.mem_sdiff, Finset.mem_filter, A, B, Bpos, Bneg]
      tauto
    · intro x hx y hy
      have hypos : ∀ a ∈ A, G.rel a y := (Finset.mem_filter.mp hy).2
      rcases Finset.mem_union.mp hx with hxneg | hxA
      · exact G.trans (hBneg x hxneg a₀ (Finset.mem_filter.mpr ⟨ha₀, ReachOn.refl ha₀⟩))
          (hypos a₀ (Finset.mem_filter.mpr ⟨ha₀, ReachOn.refl ha₀⟩))
      · exact hypos x hxA
  · -- `Bpos = ∅`, so `Bneg = B` is nonempty; take `X = B`, `Y = A`!
    rw [Finset.not_nonempty_iff_eq_empty] at hpos_ne
    refine ⟨B, A, hBne, hAne, Finset.sdiff_disjoint,
      by rw [Finset.union_comm]; exact Finset.union_sdiff_of_subset hAsub, ?_⟩
    intro x hx y hy
    have hxneg : x ∈ Bneg := Finset.mem_sdiff.mpr ⟨hx, by rw [hpos_ne]; exact Finset.notMem_empty x⟩
    exact hBneg x hxneg y hy

/-- Direction 2 of Valdes–Tarjan–Lawler: every finite nonempty N-free network is SP. -/
theorem isNFreeOn_imp_isSPOn {V : Type} [DecidableEq V]
    (G : ActivityNetwork V) :
    ∀ (n : ℕ) (S : Finset V), S.card = n → S.Nonempty → IsNFreeOn G S → IsSPOn G S := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro S hcard hSne hnf
    by_cases h1 : n = 1
    · subst h1
      obtain ⟨v, rfl⟩ := Finset.card_eq_one.mp hcard
      refine ⟨SPExpr.leaf v, trivial, rfl, ?_⟩
      intro u hu w hw
      simp only [Finset.mem_singleton] at hu hw
      rw [hu, hw]
      exact ⟨fun h => G.irrefl v h, False.elim⟩
    · have hge2 : 2 ≤ S.card := by
        have hpos : 0 < S.card := Finset.card_pos.mpr hSne
        omega
      by_cases hconn : ConnectedOn (compGraph G) S
      · -- Series decomposition!
        rcases connected_series_split_on G hge2 hnf hconn with
          ⟨X, Y, hXne, hYne, hdisj, hunion, hser⟩
        have hXsub : X ⊆ S := hunion ▸ Finset.subset_union_left
        have hYsub : Y ⊆ S := hunion ▸ Finset.subset_union_right
        have hsum : X.card + Y.card = n := by
          rw [← Finset.card_union_of_disjoint hdisj, hunion, hcard]
        have hXlt : X.card < n := by have := Finset.card_pos.mpr hYne; omega
        have hYlt : Y.card < n := by have := Finset.card_pos.mpr hXne; omega
        rcases ih X.card hXlt X rfl hXne (isNFreeOn_mono_subset hXsub hnf) with
          ⟨e₁, hv₁, he₁v, hrel₁⟩
        rcases ih Y.card hYlt Y rfl hYne (isNFreeOn_mono_subset hYsub hnf) with
          ⟨e₂, hv₂, he₂v, hrel₂⟩
        refine ⟨SPExpr.ser e₁ e₂, ⟨hv₁, hv₂, by rw [he₁v, he₂v]; exact hdisj⟩,
          by simp [SPExpr.verts, he₁v, he₂v, hunion], ?_⟩
        intro u hu v hv
        rw [← hunion] at hu hv
        rcases Finset.mem_union.mp hu with huX | huY <;>
        rcases Finset.mem_union.mp hv with hvX | hvY
        · simp only [SPExpr.exprRel, he₁v, he₂v]
          constructor
          · intro huv; exact Or.inl ((hrel₁ u huX v hvX).mp huv)
          · rintro (h1 | h2 | ⟨_, hvY'⟩)
            · exact (hrel₁ u huX v hvX).mpr h1
            · exact absurd (he₂v ▸ (SPExpr.exprRel_mem_verts h2).1)
                (Finset.disjoint_left.mp hdisj huX)
            · exact absurd hvY' (Finset.disjoint_left.mp hdisj hvX)
        · simp only [SPExpr.exprRel, he₁v, he₂v]
          exact ⟨fun _ => Or.inr (Or.inr ⟨huX, hvY⟩), fun _ => hser u huX v hvY⟩
        · simp only [SPExpr.exprRel, he₁v, he₂v]
          constructor
          · intro huv; exact absurd huv (G.asymm (hser v hvX u huY))
          · rintro (h1 | h2 | ⟨huX', _⟩)
            · exact absurd huY (Finset.disjoint_left.mp hdisj (he₁v ▸ (SPExpr.exprRel_mem_verts h1).1))
            · exact absurd (he₂v ▸ (SPExpr.exprRel_mem_verts h2).2)
                (Finset.disjoint_left.mp hdisj hvX)
            · exact absurd huY (Finset.disjoint_left.mp hdisj huX')
        · simp only [SPExpr.exprRel, he₁v, he₂v]
          constructor
          · intro huv; exact Or.inr (Or.inl ((hrel₂ u huY v hvY).mp huv))
          · rintro (h1 | h2 | ⟨huX', _⟩)
            · exact absurd huY (Finset.disjoint_left.mp hdisj (he₁v ▸ (SPExpr.exprRel_mem_verts h1).1))
            · exact (hrel₂ u huY v hvY).mpr h2
            · exact absurd huY (Finset.disjoint_left.mp hdisj huX')
      · -- Parallel decomposition!
        rcases disconnected_parallel_split_on G hconn with
          ⟨X, Y, hXne, hYne, hdisj, hunion, hpar⟩
        have hXsub : X ⊆ S := hunion ▸ Finset.subset_union_left
        have hYsub : Y ⊆ S := hunion ▸ Finset.subset_union_right
        have hsum : X.card + Y.card = n := by
          rw [← Finset.card_union_of_disjoint hdisj, hunion, hcard]
        have hXlt : X.card < n := by have := Finset.card_pos.mpr hYne; omega
        have hYlt : Y.card < n := by have := Finset.card_pos.mpr hXne; omega
        rcases ih X.card hXlt X rfl hXne (isNFreeOn_mono_subset hXsub hnf) with
          ⟨e₁, hv₁, he₁v, hrel₁⟩
        rcases ih Y.card hYlt Y rfl hYne (isNFreeOn_mono_subset hYsub hnf) with
          ⟨e₂, hv₂, he₂v, hrel₂⟩
        refine ⟨SPExpr.par e₁ e₂, ⟨hv₁, hv₂, by rw [he₁v, he₂v]; exact hdisj⟩,
          by simp [SPExpr.verts, he₁v, he₂v, hunion], ?_⟩
        intro u hu v hv
        rw [← hunion] at hu hv
        rcases Finset.mem_union.mp hu with huX | huY <;>
        rcases Finset.mem_union.mp hv with hvX | hvY
        · simp only [SPExpr.exprRel]
          constructor
          · intro huv; exact Or.inl ((hrel₁ u huX v hvX).mp huv)
          · rintro (h1 | h2)
            · exact (hrel₁ u huX v hvX).mpr h1
            · exact absurd (he₂v ▸ (SPExpr.exprRel_mem_verts h2).1)
                (Finset.disjoint_left.mp hdisj huX)
        · simp only [SPExpr.exprRel]
          constructor
          · intro huv; exact absurd huv (hpar u huX v hvY).1
          · rintro (h1 | h2)
            · exact absurd hvY (Finset.disjoint_left.mp hdisj (he₁v ▸ (SPExpr.exprRel_mem_verts h1).2))
            · exact absurd (he₂v ▸ (SPExpr.exprRel_mem_verts h2).1)
                (Finset.disjoint_left.mp hdisj huX)
        · simp only [SPExpr.exprRel]
          constructor
          · intro huv; exact absurd huv (hpar v hvX u huY).2
          · rintro (h1 | h2)
            · exact absurd huY (Finset.disjoint_left.mp hdisj (he₁v ▸ (SPExpr.exprRel_mem_verts h1).1))
            · exact absurd (he₂v ▸ (SPExpr.exprRel_mem_verts h2).2)
                (Finset.disjoint_left.mp hdisj hvX)
        · simp only [SPExpr.exprRel]
          constructor
          · intro huv; exact Or.inr ((hrel₂ u huY v hvY).mp huv)
          · rintro (h1 | h2)
            · exact absurd huY (Finset.disjoint_left.mp hdisj (he₁v ▸ (SPExpr.exprRel_mem_verts h1).1))
            · exact (hrel₂ u huY v hvY).mpr h2

/-- **Valdes–Tarjan–Lawler Equivalence (`bosp.tex` L413–414):**
On every finite nonempty vertex set, an activity network is series-parallel (`IsSP`)
if and only if it is N-free (`IsNFree`). -/
theorem isSPOn_iff_isNFreeOn {V : Type} [DecidableEq V]
    (G : ActivityNetwork V) {S : Finset V} (hSne : S.Nonempty) :
    IsSPOn G S ↔ IsNFreeOn G S :=
  ⟨isSPOn_imp_isNFreeOn G S, isNFreeOn_imp_isSPOn G S.card S rfl hSne⟩

theorem isSP_iff_isNFree {V : Type} [Fintype V] [DecidableEq V] [Nonempty V]
    (G : ActivityNetwork V) : IsSP G ↔ IsNFree G :=
  isSPOn_iff_isNFreeOn G Finset.univ_nonempty

end SeinscheAndVTL

/-! ## Section 3: Zig-Zag Activity Network `Z_m`, Workload `t_m`, and Upper-Bound Extension `H_0` -/

section ZigZagNetwork

/-- Precedence relation of the zig-zag network `Z_m` on `Fin (2 * m)` in alternating path order
`0 = a_1, 1 = b_1, 2 = a_2, 3 = b_2, …, 2m - 2 = a_m, 2m - 1 = b_m` (`COUNTEREXAMPLE.md` §1):
edges `(a_i, b_i)` (`2k → 2k + 1`) and `(a_{i+1}, b_i)` (`2k + 2 → 2k + 1`). -/
def Z_rel (m : ℕ) (u v : Fin (2 * m)) : Prop :=
  u.1 % 2 = 0 ∧ (v.1 = u.1 + 1 ∨ u.1 = v.1 + 1)

/-- The zig-zag activity network `Z_m = (V_m, E_m)` on `2m` vertices. -/
def Z_net (m : ℕ) : ActivityNetwork (Fin (2 * m)) where
  rel := Z_rel m
  irrefl := fun u ⟨_, h⟩ => by omega
  trans := fun ⟨hu, huv⟩ ⟨hv, _⟩ => by omega

/-- Strictly positive integer workload `t_m`: `t_m(a_i) = m + 1 - i` (even `2k ↦ m - k`),
`t_m(b_i) = i` (odd `2k + 1 ↦ k + 1`). -/
def Z_workload (m : ℕ) (v : Fin (2 * m)) : ℕ :=
  if v.1 % 2 = 0 then m - v.1 / 2 else v.1 / 2 + 1

lemma Z_workload_pos (m : ℕ) (v : Fin (2 * m)) : 0 < Z_workload m v := by
  unfold Z_workload
  split_ifs <;> omega

lemma Z_workload_le_m (m : ℕ) (v : Fin (2 * m)) : Z_workload m v ≤ m := by
  unfold Z_workload
  split_ifs <;> omega

/-- Exact makespan of `Z_m`: `T(Z_m, t_m) = m + 1` for every `m ≥ 1` (`COUNTEREXAMPLE.md` L24–27). -/
theorem Z_makespan (m : ℕ) (hm : 1 ≤ m) :
    makespan (Z_net m) (Z_workload m) = m + 1 := by
  apply le_antisymm
  · rw [makespan_le_iff]
    intro C hC
    -- Every chain in `Z_m` has at most one even vertex and at most one odd vertex, so `|C| ≤ 2`.
    have hcard_le : C.card ≤ 2 := by
      by_contra hgt
      have h3 : 3 ≤ C.card := by omega
      obtain ⟨u, hu, v, hv, w, hw, huv, huw, hvw⟩ := Finset.two_lt_card.mp (by omega : 2 < C.card)
      have hcmp : ∀ a ∈ C, ∀ b ∈ C, a ≠ b → a.1 % 2 ≠ b.1 % 2 := by
        intro a ha b hb hab
        rcases hC a ha b hb hab with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> omega
      have h1 := hcmp u hu v hv huv
      have h2 := hcmp u hu w hw huw
      have h3' := hcmp v hv w hw hvw
      omega
    rcases Nat.eq_zero_or_pos C.card with h0 | hpos
    · rw [Finset.card_eq_zero.mp h0]; simp
    · by_cases h1 : C.card = 1
      · obtain ⟨u, rfl⟩ := Finset.card_eq_one.mp h1
        simp only [Finset.sum_singleton]
        have := Z_workload_le_m m u; omega
      · have h2 : C.card = 2 := by omega
        obtain ⟨u, v, huv, rfl⟩ := Finset.card_eq_two.mp h2
        rw [Finset.sum_pair huv]
        rcases hC u (by simp) v (by simp) huv with ⟨hu0, hdiff⟩ | ⟨hv0, hdiff⟩
        · unfold Z_workload; simp only [hu0, ↓reduceIte]
          have hv1 : v.1 % 2 ≠ 0 := by omega
          simp only [hv1, ↓reduceIte]
          omega
        · unfold Z_workload; simp only [hv0, ↓reduceIte]
          have hu1 : u.1 % 2 ≠ 0 := by omega
          simp only [hu1, ↓reduceIte]
          omega
  · -- Witness chain `{a_1, b_1} = {0, 1}` achieving `m + 1`.
    let v0 : Fin (2 * m) := ⟨0, by omega⟩
    let v1 : Fin (2 * m) := ⟨1, by omega⟩
    have hne : v0 ≠ v1 := by intro h; have := congrArg Fin.val h; dsimp [v0, v1] at this; omega
    have hchain : IsChain (Z_net m) {v0, v1} := by
      intro a ha b hb hab
      simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
      rcases ha with rfl | rfl <;> rcases hb with rfl | rfl
      · exact absurd rfl hab
      · exact Or.inl ⟨by simp [v0], Or.inl (by simp [v0, v1])⟩
      · exact Or.inr ⟨by simp [v0], Or.inl (by simp [v0, v1])⟩
      · exact absurd rfl hab
    have hle := le_makespan_of_chain (Z_net m) (Z_workload m) hchain
    rw [Finset.sum_pair hne] at hle
    have hw0 : Z_workload m v0 = m := by simp [Z_workload, v0]
    have hw1 : Z_workload m v1 = 1 := by simp [Z_workload, v1]
    omega

/-- For every `m ≥ 2`, `Z_m` contains an induced `N` (`a_2 → b_2, a_2 → b_1, a_1 → b_1`) and is
therefore NOT series-parallel. -/
theorem Z_not_isNFree (m : ℕ) (hm : 2 ≤ m) : ¬ IsNFree (Z_net m) := by
  intro hnf
  let a : Fin (2 * m) := ⟨2, by omega⟩
  let b : Fin (2 * m) := ⟨0, by omega⟩
  let c : Fin (2 * m) := ⟨3, by omega⟩
  let d : Fin (2 * m) := ⟨1, by omega⟩
  exact hnf ⟨a, Finset.mem_univ _, b, Finset.mem_univ _, c, Finset.mem_univ _, d, Finset.mem_univ _,
    fun h => by have := congrArg Fin.val h; dsimp [a, b] at this; omega,
    fun h => by have := congrArg Fin.val h; dsimp [a, c] at this; omega,
    fun h => by have := congrArg Fin.val h; dsimp [a, d] at this; omega,
    fun h => by have := congrArg Fin.val h; dsimp [b, c] at this; omega,
    fun h => by have := congrArg Fin.val h; dsimp [b, d] at this; omega,
    fun h => by have := congrArg Fin.val h; dsimp [c, d] at this; omega,
    ⟨by dsimp [a], Or.inl (by dsimp [a, c])⟩,
    ⟨by dsimp [a], Or.inr (by dsimp [a, d])⟩,
    ⟨by dsimp [b], Or.inl (by dsimp [b, d])⟩,
    fun h => by dsimp [Z_net, Z_rel, a, b] at h; omega,
    fun h => by dsimp [Z_net, Z_rel, a, b] at h; omega,
    fun h => by dsimp [Z_net, Z_rel, b, c] at h; omega,
    fun h => by dsimp [Z_net, Z_rel, b, c] at h; omega,
    fun h => by dsimp [Z_net, Z_rel, c, d] at h; omega,
    fun h => by dsimp [Z_net, Z_rel, c, d] at h; omega⟩

theorem Z_not_isSP (m : ℕ) (hm : 2 ≤ m) : ¬ IsSP (Z_net m) := by
  have : Nonempty (Fin (2 * m)) := ⟨⟨0, by omega⟩⟩
  rw [isSP_iff_isNFree]
  exact Z_not_isNFree m hm

/-- Explicit SP extension `H_0 = A_m · B_m` (`COUNTEREXAMPLE.md` L28–29):
all even vertices (`A_m`) precede all odd vertices (`B_m`). -/
def H0_net (m : ℕ) : ActivityNetwork (Fin (2 * m)) where
  rel u v := u.1 % 2 = 0 ∧ v.1 % 2 = 1
  irrefl := fun _ ⟨h0, h1⟩ => by omega
  trans := fun ⟨_, h1⟩ ⟨h0, _⟩ => by omega

lemma H0_isExtension (m : ℕ) : IsExtension (Z_net m) (H0_net m) := by
  intro u v ⟨hu0, hdiff⟩
  exact ⟨hu0, by omega⟩

lemma H0_isNFree (m : ℕ) : IsNFree (H0_net m) := by
  rintro ⟨a, _, b, _, c, _, d, _, _, _, _, _, _, _, ⟨_, hc1⟩, _, ⟨hb0, _⟩, _, _, hnbc, _⟩
  exact hnbc ⟨hb0, hc1⟩

lemma H0_isSP (m : ℕ) (hm : 1 ≤ m) : IsSP (H0_net m) := by
  have : Nonempty (Fin (2 * m)) := ⟨⟨0, by omega⟩⟩
  exact (isSP_iff_isNFree (H0_net m)).mpr (H0_isNFree m)

/-- Exact makespan of `H_0 = A_m · B_m`: `T(H_0, t_m) = 2m` for every `m ≥ 1`. -/
theorem H0_makespan (m : ℕ) (hm : 1 ≤ m) :
    makespan (H0_net m) (Z_workload m) = 2 * m := by
  apply le_antisymm
  · rw [makespan_le_iff]
    intro C hC
    have hcard_le : C.card ≤ 2 := by
      by_contra hgt
      obtain ⟨u, hu, v, hv, w, hw, huv, huw, hvw⟩ := Finset.two_lt_card.mp (by omega : 2 < C.card)
      have hcmp : ∀ a ∈ C, ∀ b ∈ C, a ≠ b → a.1 % 2 ≠ b.1 % 2 := by
        intro a ha b hb hab
        rcases hC a ha b hb hab with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> omega
      have h1 := hcmp u hu v hv huv
      have h2 := hcmp u hu w hw huw
      have h3 := hcmp v hv w hw hvw
      omega
    have hsum_le : C.sum (Z_workload m) ≤ C.card * m := by
      clear hC hcard_le
      induction C using Finset.induction_on with
      | empty => simp
      | insert a s ha ih =>
        rw [Finset.sum_insert ha, Finset.card_insert_of_notMem ha]
        calc Z_workload m a + s.sum (Z_workload m)
            ≤ m + s.card * m := Nat.add_le_add (Z_workload_le_m m a) ih
          _ = (s.card + 1) * m := by ring
    calc C.sum (Z_workload m)
        ≤ C.card * m := hsum_le
      _ ≤ 2 * m := Nat.mul_le_mul_right m hcard_le
  · -- Witness chain `{a_1, b_m} = {0, 2m - 1}` achieving `m + m = 2m`.
    let v0 : Fin (2 * m) := ⟨0, by omega⟩
    let vEnd : Fin (2 * m) := ⟨2 * m - 1, by omega⟩
    have hne : v0 ≠ vEnd := by intro h; have := congrArg Fin.val h; dsimp [v0, vEnd] at this; omega
    have hchain : IsChain (H0_net m) {v0, vEnd} := by
      intro a ha b hb hab
      simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
      rcases ha with rfl | rfl <;> rcases hb with rfl | rfl
      · exact absurd rfl hab
      · exact Or.inl ⟨rfl, by dsimp [vEnd]; omega⟩
      · exact Or.inr ⟨rfl, by dsimp [vEnd]; omega⟩
      · exact absurd rfl hab
    have hle := le_makespan_of_chain (H0_net m) (Z_workload m) hchain
    rw [Finset.sum_pair hne] at hle
    have hw0 : Z_workload m v0 = m := by simp [Z_workload, v0]
    have hwEnd : Z_workload m vEnd = m := by
      unfold Z_workload
      have hodd : vEnd.1 % 2 ≠ 0 := by dsimp [vEnd]; omega
      simp only [hodd, ↓reduceIte]
      dsimp [vEnd]; omega
    omega

end ZigZagNetwork

/-! ## Section 4: Exact Inductive Lower Bound `M(I) ≤ T(H|_I, t_m)` Over All Contiguous Intervals -/

section InductiveLowerBound

/-- Contiguous path-interval `I = [L, R] ⊆ Fin (2 * m)`. -/
def intervalFinset (m L R : ℕ) : Finset (Fin (2 * m)) :=
  Finset.univ.filter (fun v => L ≤ v.1 ∧ v.1 ≤ R)

/-- Leftmost even index in `[L, R]` (`a_p`), and rightmost odd index in `[L, R]` (`b_q`). -/
def pIdx (L : ℕ) : ℕ := if L % 2 = 0 then L else L + 1
def qIdx (R : ℕ) : ℕ := if R % 2 = 1 then R else R - 1

/-- Target lower bound `M(I)` (`COUNTEREXAMPLE.md` §2):
for `L = R`, `t_m(v_L)`; for `L < R`, `t_m(a_p) + t_m(b_q)`. -/
def M_bound (m L R : ℕ) : ℕ :=
  if L = R then
    if L % 2 = 0 then m - L / 2 else L / 2 + 1
  else
    (m - pIdx L / 2) + (qIdx R / 2 + 1)

/-- Every contiguous interval `I = [L, R]` (`L ≤ R < 2m`) is weakly connected in `Z_m`, and hence
in every extension `H` of `Z_m`. -/
private lemma interval_connected_in_ext {m L R : ℕ} (hLR : L ≤ R) (hR : R < 2 * m)
    {H : ActivityNetwork (Fin (2 * m))} (hext : IsExtension (Z_net m) H) :
    ConnectedOn (compGraph H) (intervalFinset m L R) := by
  have hstep : ∀ (k : ℕ) (hkL : L ≤ k) (hkR : k + 1 ≤ R),
      (compGraph H).adj ⟨k, by omega⟩ ⟨k + 1, by omega⟩ := by
    intro k hkL hkR
    by_cases hev : k % 2 = 0
    · exact Or.inl (hext _ _ ⟨hev, Or.inl rfl⟩)
    · exact Or.inr (hext _ _ ⟨by dsimp; omega, Or.inr rfl⟩)
  have hreach_from_L : ∀ d : ℕ, ∀ (v : Fin (2 * m)),
      v ∈ intervalFinset m L R → v.1 - L = d →
      ReachOn (compGraph H) (intervalFinset m L R) ⟨L, by omega⟩ v := by
    intro d
    induction d with
    | zero =>
      intro v hv h0
      have hvL : v = ⟨L, by omega⟩ := by
        have := (Finset.mem_filter.mp hv).2
        exact Fin.ext (by dsimp; omega)
      rw [hvL] at hv ⊢
      exact ReachOn.refl hv
    | succ d ih =>
      intro v hv hsd
      have hvB := (Finset.mem_filter.mp hv).2
      let prev : Fin (2 * m) := ⟨v.1 - 1, by omega⟩
      have hprev_mem : prev ∈ intervalFinset m L R :=
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, by dsimp [prev]; omega, by dsimp [prev]; omega⟩
      have hwalk1 := ih prev hprev_mem (by dsimp [prev]; omega)
      have hadj : (compGraph H).adj prev v := by
        have h := hstep (v.1 - 1) (by omega) (by omega)
        have hv_eq : (⟨(v.1 - 1) + 1, by omega⟩ : Fin (2 * m)) = v := Fin.ext (by dsimp; omega)
        rw [hv_eq] at h
        exact h
      exact hwalk1.trans (ReachOn.step hprev_mem hv hadj (ReachOn.refl hv))
  intro u hu v hv
  exact (hreach_from_L (u.1 - L) u hu rfl).symm.trans (hreach_from_L (v.1 - L) v hv rfl)

/-- **Key Inductive Lemma (`COUNTEREXAMPLE.md` §2):**
For every `m ≥ 1`, every N-free (equivalently SP) extension `H` of `Z_m`, and every non-empty
contiguous interval `I = [L, R]` (`L ≤ R < 2m`),
`M_bound m L R ≤ makespanOn H I (Z_workload m)`. -/
theorem zigzag_interval_lower_bound (m : ℕ)
    (H : ActivityNetwork (Fin (2 * m)))
    (hext : IsExtension (Z_net m) H) (hnf : IsNFree H) :
    ∀ (d L R : ℕ), R - L = d → L ≤ R → R < 2 * m →
      M_bound m L R ≤ makespanOn H (intervalFinset m L R) (Z_workload m) := by
  intro d
  induction d using Nat.strongRecOn with
  | ind d ih =>
    intro L R hd hLR hR
    set I := intervalFinset m L R
    by_cases hEq : L = R
    · -- Base case `|I| = 1`: `v_L ∈ I`.
      let vL : Fin (2 * m) := ⟨L, by omega⟩
      have hvL : vL ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, le_rfl, hLR⟩
      have hle := singleton_le_makespanOn H (Z_workload m) hvL
      unfold M_bound Z_workload at hle ⊢
      dsimp only [vL] at hle
      simp only [hEq, ↓reduceIte] at hle ⊢
      exact hle
    · -- Inductive step `L < R`, so `|I| ≥ 2`.
      have hLltR : L < R := by omega
      have hIcard : 2 ≤ I.card := by
        let vL : Fin (2 * m) := ⟨L, by omega⟩
        let vR : Fin (2 * m) := ⟨R, by omega⟩
        have hvL : vL ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, le_rfl, hLR⟩
        have hvR : vR ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, hLR, le_rfl⟩
        have hne : vL ≠ vR := fun h => by have := congrArg Fin.val h; dsimp [vL, vR] at this; omega
        have hsub : ({vL, vR} : Finset (Fin (2 * m))) ⊆ I := by
          intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
          rcases hx with rfl | rfl <;> assumption
        calc 2 = ({vL, vR} : Finset (Fin (2 * m))).card := (Finset.card_pair hne).symm
          _ ≤ I.card := Finset.card_le_card hsub
      have hconnI : ConnectedOn (compGraph H) I := interval_connected_in_ext hLR hR hext
      have hnfI : IsNFreeOn H I := isNFreeOn_mono_subset (Finset.subset_univ I) hnf
      rcases connected_series_split_on H hIcard hnfI hconnI with
        ⟨X, Y, hXne, hYne, hdisj, hunion, hser⟩
      have hmk_sum : makespanOn H X (Z_workload m) + makespanOn H Y (Z_workload m) ≤
          makespanOn H I (Z_workload m) :=
        makespanOn_series_ge H hdisj hunion hser (Z_workload m)
      -- No edge of `Z_m` goes from `Y` to `X`!
      have hnoYX : ∀ y ∈ Y, ∀ x ∈ X, ¬ Z_rel m y x := fun y hy x hx hzyx =>
        H.asymm (hser x hx y hy) (hext y x hzyx)
      -- Helper: membership dichotomy `v ∈ I → v ∈ X ∨ v ∈ Y`.
      have hmemXY : ∀ v ∈ I, v ∈ X ∨ v ∈ Y := fun v hv =>
        Finset.mem_union.mp (hunion.symm ▸ hv)
      -- Define `p = pIdx L` (leftmost even in `I`) and `q = qIdx R` (rightmost odd in `I`).
      let p := pIdx L
      let q := qIdx R
      have hp_ev : p % 2 = 0 := by dsimp [p, pIdx]; split_ifs <;> omega
      have hq_odd : q % 2 = 1 := by dsimp [q, qIdx]; split_ifs <;> omega
      have hp_bounds : L ≤ p ∧ p ≤ R ∧ p ≤ L + 1 := by dsimp [p, pIdx]; split_ifs <;> omega
      have hq_bounds : L ≤ q ∧ q ≤ R ∧ R ≤ q + 1 := by dsimp [q, qIdx]; split_ifs <;> omega
      let vp : Fin (2 * m) := ⟨p, by omega⟩
      let vq : Fin (2 * m) := ⟨q, by omega⟩
      have hvpI : vp ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, hp_bounds.1, hp_bounds.2.1⟩
      have hvqI : vq ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, hq_bounds.1, hq_bounds.2.1⟩
      have hM_eq : M_bound m L R = Z_workload m vp + Z_workload m vq := by
        unfold M_bound Z_workload
        have hq_ne : q % 2 ≠ 0 := by omega
        simp only [hEq, ↓reduceIte, vp, vq, hp_ev, hq_ne]
        rfl
      -- Case split on `(vp ∈ X / Y)` and `(vq ∈ X / Y)` (`COUNTEREXAMPLE.md` Cases 1–4)!
      rcases hmemXY vp hvpI with hvpX | hvpY <;> rcases hmemXY vq hvqI with hvqX | hvqY
      · -- **Case 3: `a_p ∈ X` and `b_q ∈ X`.**
        -- Show `Y_odd := Y.filter (fun v => v.1 % 2 = 1)` is nonempty!
        let Yodd : Finset (Fin (2 * m)) := Y.filter (fun v => v.1 % 2 = 1)
        have hYodd_ne : Yodd.Nonempty := by
          rcases hYne with ⟨y₀, hy₀Y⟩
          have hy₀I : y₀ ∈ I := hunion ▸ Finset.mem_union_right X hy₀Y
          have hy₀B := (Finset.mem_filter.mp hy₀I).2
          by_cases hodd : y₀.1 % 2 = 1
          · exact ⟨y₀, Finset.mem_filter.mpr ⟨hy₀Y, hodd⟩⟩
          · -- `y₀` is even; it has an outgoing `Z_m`-edge to `y₀ + 1` or `y₀ - 1` inside `I`!
            by_cases hlt : y₀.1 + 1 ≤ R
            · let y₁ : Fin (2 * m) := ⟨y₀.1 + 1, by omega⟩
              have hy₁I : y₁ ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by dsimp [y₁]; omega, hlt⟩
              have hy₁Y : y₁ ∈ Y := by
                rcases hmemXY y₁ hy₁I with hy₁X | hy₁Y
                · exact absurd ⟨by omega, Or.inl rfl⟩ (hnoYX y₀ hy₀Y y₁ hy₁X)
                · exact hy₁Y
              exact ⟨y₁, Finset.mem_filter.mpr ⟨hy₁Y, by dsimp [y₁]; omega⟩⟩
            · let y₁ : Fin (2 * m) := ⟨y₀.1 - 1, by omega⟩
              have hy₁I : y₁ ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by dsimp [y₁]; omega, by dsimp [y₁]; omega⟩
              have hy₁Y : y₁ ∈ Y := by
                rcases hmemXY y₁ hy₁I with hy₁X | hy₁Y
                · exact absurd ⟨by omega, Or.inr (by dsimp [y₁]; omega)⟩ (hnoYX y₀ hy₀Y y₁ hy₁X)
                · exact hy₁Y
              exact ⟨y₁, Finset.mem_filter.mpr ⟨hy₁Y, by dsimp [y₁]; omega⟩⟩
        -- Let `vr` be the maximum element of `Yodd` (`r = vr.1`).
        let vr : Fin (2 * m) := Yodd.max' hYodd_ne
        have hvr_mem : vr ∈ Yodd := Finset.max'_mem Yodd hYodd_ne
        have hvrY : vr ∈ Y := (Finset.mem_filter.mp hvr_mem).1
        have hvr_odd : vr.1 % 2 = 1 := (Finset.mem_filter.mp hvr_mem).2
        have hvrI : vr ∈ I := hunion ▸ Finset.mem_union_right X hvrY
        have hvrB := (Finset.mem_filter.mp hvrI).2
        have hvr_max : ∀ v ∈ Y, v.1 % 2 = 1 → v.1 ≤ vr.1 := fun v hv hodd =>
          Finset.le_max' Yodd v (Finset.mem_filter.mpr ⟨hv, hodd⟩)
        have hr_lt_q : vr.1 < q := by
          have hne : vr ≠ vq := fun heq => Finset.disjoint_left.mp hdisj hvqX (heq ▸ hvrY)
          have hle : vr.1 ≤ q := by dsimp [q, qIdx]; split_ifs <;> omega
          have hval_ne : vr.1 ≠ q := fun h => hne (Fin.ext h)
          omega
        -- Helper: any interval `[A, q]` with `vr.1 < A ≤ q` lies completely inside `X`!
        have hsubX_above_r : ∀ A : ℕ, L ≤ A → vr.1 < A → A ≤ q →
            intervalFinset m A q ⊆ X := by
          intro A hLA hrA hAq v hv
          have hvB := (Finset.mem_filter.mp hv).2
          have hvI : v ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by omega, by omega⟩
          rcases hmemXY v hvI with hvX | hvY
          · exact hvX
          · by_cases hv_odd : v.1 % 2 = 1
            · have := hvr_max v hvY hv_odd; omega
            · -- `v` is even and `v ≤ q` (odd), so `v + 1 ≤ q` is odd and `> vr.1`, hence in `X`!
              let v1 : Fin (2 * m) := ⟨v.1 + 1, by omega⟩
              have hv1I : v1 ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by dsimp [v1]; omega, by dsimp [v1]; omega⟩
              have hv1X : v1 ∈ X := by
                rcases hmemXY v1 hv1I with hX | hY
                · exact hX
                · have := hvr_max v1 hY (by dsimp [v1]; omega); dsimp [v1] at this; omega
              exact absurd ⟨by omega, Or.inl rfl⟩ (hnoYX v hvY v1 hv1X)
        by_cases hr_lt_p : vr.1 < p
        · -- Subcase 3a (`r < p`): `[p, q] ⊂ I` lies entirely inside `X`!
          have hp_le_q : p ≤ q := by omega
          have hlt_d : q - p < d := by omega
          have hsubX : intervalFinset m p q ⊆ X := hsubX_above_r p hp_bounds.1 hr_lt_p hp_le_q
          have hIH := ih (q - p) hlt_d p q rfl hp_le_q (by omega)
          have hM_pq : M_bound m L R = M_bound m p q := by
            have hpne : p ≠ q := by omega
            have h1 : M_bound m L R = (m - p / 2) + (q / 2 + 1) := by
              unfold M_bound; simp only [hEq, ↓reduceIte]; rfl
            have h2 : M_bound m p q = (m - p / 2) + (q / 2 + 1) := by
              unfold M_bound pIdx qIdx; simp only [hpne, hp_ev, hq_odd, ↓reduceIte]
            rw [h1, h2]
          have hle1 : M_bound m p q ≤ makespanOn H X (Z_workload m) :=
            le_trans hIH (makespanOn_mono_subset H hsubX (Z_workload m))
          omega
        · -- Subcase 3b (`p ≤ r < q`): `[r + 1, q] ⊂ I` lies in `X` and `vr ∈ Y`!
          have hr1_le_q : vr.1 + 1 ≤ q := by omega
          have hlt_d : q - (vr.1 + 1) < d := by omega
          have hsubX : intervalFinset m (vr.1 + 1) q ⊆ X :=
            hsubX_above_r (vr.1 + 1) (by omega) (by omega) hr1_le_q
          have hIH := ih (q - (vr.1 + 1)) hlt_d (vr.1 + 1) q rfl hr1_le_q (by omega)
          have hleX : M_bound m (vr.1 + 1) q ≤ makespanOn H X (Z_workload m) :=
            le_trans hIH (makespanOn_mono_subset H hsubX (Z_workload m))
          have hleY : Z_workload m vr ≤ makespanOn H Y (Z_workload m) :=
            singleton_le_makespanOn H (Z_workload m) hvrY
          have hr1_ev : (vr.1 + 1) % 2 = 0 := by omega
          have hr1_ne_q : vr.1 + 1 ≠ q := by omega
          have hM_sub : M_bound m (vr.1 + 1) q = (m - (vr.1 + 1) / 2) + (q / 2 + 1) := by
            unfold M_bound pIdx qIdx
            simp only [hr1_ne_q, hr1_ev, hq_odd, ↓reduceIte]
          have hwr : Z_workload m vr = vr.1 / 2 + 1 := by
            unfold Z_workload
            have hne0 : vr.1 % 2 ≠ 0 := by omega
            simp only [hne0, ↓reduceIte]
          have hM_LR : M_bound m L R = (m - p / 2) + (q / 2 + 1) := by
            unfold M_bound; simp only [hEq, ↓reduceIte]; rfl
          omega
      · -- **Case 1: `a_p ∈ X` and `b_q ∈ Y`.**
        have hleX := singleton_le_makespanOn H (Z_workload m) hvpX
        have hleY := singleton_le_makespanOn H (Z_workload m) hvqY
        rw [hM_eq]
        exact le_trans (add_le_add hleX hleY) hmk_sum
      · -- **Case 2: `a_p ∈ Y` and `b_q ∈ X`.**
        have hleX := singleton_le_makespanOn H (Z_workload m) hvqX
        have hleY := singleton_le_makespanOn H (Z_workload m) hvpY
        rw [hM_eq, add_comm]
        exact le_trans (add_le_add hleX hleY) hmk_sum
      · -- **Case 4: `a_p ∈ Y` and `b_q ∈ Y`.**
        -- Show `Xeven := X.filter (fun v => v.1 % 2 = 0)` is nonempty!
        let Xeven : Finset (Fin (2 * m)) := X.filter (fun v => v.1 % 2 = 0)
        have hXeven_ne : Xeven.Nonempty := by
          rcases hXne with ⟨x₀, hx₀X⟩
          have hx₀I : x₀ ∈ I := hunion ▸ Finset.mem_union_left Y hx₀X
          have hx₀B := (Finset.mem_filter.mp hx₀I).2
          by_cases hev : x₀.1 % 2 = 0
          · exact ⟨x₀, Finset.mem_filter.mpr ⟨hx₀X, hev⟩⟩
          · -- `x₀` is odd; it has an incoming `Z_m`-edge from `x₀ - 1` or `x₀ + 1` inside `I`!
            by_cases hgt : L ≤ x₀.1 - 1 ∧ 1 ≤ x₀.1
            · let x₁ : Fin (2 * m) := ⟨x₀.1 - 1, by omega⟩
              have hx₁I : x₁ ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by dsimp [x₁]; omega, by dsimp [x₁]; omega⟩
              have hx₁X : x₁ ∈ X := by
                rcases hmemXY x₁ hx₁I with hx₁X | hx₁Y
                · exact hx₁X
                · exact absurd ⟨by dsimp [x₁]; omega, Or.inl (by dsimp [x₁]; omega)⟩ (hnoYX x₁ hx₁Y x₀ hx₀X)
              exact ⟨x₁, Finset.mem_filter.mpr ⟨hx₁X, by dsimp [x₁]; omega⟩⟩
            · let x₁ : Fin (2 * m) := ⟨x₀.1 + 1, by omega⟩
              have hx₁I : x₁ ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by dsimp [x₁]; omega, by dsimp [x₁]; omega⟩
              have hx₁X : x₁ ∈ X := by
                rcases hmemXY x₁ hx₁I with hx₁X | hx₁Y
                · exact hx₁X
                · exact absurd ⟨by dsimp [x₁]; omega, Or.inr rfl⟩ (hnoYX x₁ hx₁Y x₀ hx₀X)
              exact ⟨x₁, Finset.mem_filter.mpr ⟨hx₁X, by dsimp [x₁]; omega⟩⟩
        -- Let `vs` be the minimum element of `Xeven` (`s = vs.1`).
        let vs : Fin (2 * m) := Xeven.min' hXeven_ne
        have hvs_mem : vs ∈ Xeven := Finset.min'_mem Xeven hXeven_ne
        have hvsX : vs ∈ X := (Finset.mem_filter.mp hvs_mem).1
        have hvs_ev : vs.1 % 2 = 0 := (Finset.mem_filter.mp hvs_mem).2
        have hvsI : vs ∈ I := hunion ▸ Finset.mem_union_left Y hvsX
        have hvsB := (Finset.mem_filter.mp hvsI).2
        have hvs_min : ∀ v ∈ X, v.1 % 2 = 0 → vs.1 ≤ v.1 := fun v hv hev =>
          Finset.min'_le Xeven v (Finset.mem_filter.mpr ⟨hv, hev⟩)
        have hp_lt_s : p < vs.1 := by
          have hne : vp ≠ vs := fun heq => Finset.disjoint_left.mp hdisj hvsX (heq ▸ hvpY)
          have hle : p ≤ vs.1 := by dsimp [p, pIdx]; split_ifs <;> omega
          have hval_ne : p ≠ vs.1 := fun h => hne (Fin.ext h)
          omega
        -- Helper: any interval `[p, B]` with `p ≤ B < vs.1` lies completely inside `Y`!
        have hsubY_below_s : ∀ B : ℕ, p ≤ B → B < vs.1 → B ≤ R →
            intervalFinset m p B ⊆ Y := by
          intro B hpB hBs hBR v hv
          have hvB := (Finset.mem_filter.mp hv).2
          have hvI : v ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by omega, by omega⟩
          rcases hmemXY v hvI with hvX | hvY
          · by_cases hv_ev : v.1 % 2 = 0
            · have := hvs_min v hvX hv_ev; omega
            · -- `v` is odd and `p ≤ v` (even `p`), so `v - 1 ≥ p` is even and `< vs.1`, hence in `Y`!
              let v1 : Fin (2 * m) := ⟨v.1 - 1, by omega⟩
              have hv1I : v1 ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, by dsimp [v1]; omega, by dsimp [v1]; omega⟩
              have hv1Y : v1 ∈ Y := by
                rcases hmemXY v1 hv1I with hX | hY
                · have := hvs_min v1 hX (by dsimp [v1]; omega); dsimp [v1] at this; omega
                · exact hY
              exact absurd ⟨by dsimp [v1]; omega, Or.inl (by dsimp [v1]; omega)⟩ (hnoYX v1 hv1Y v hvX)
          · exact hvY
        by_cases hq_lt_s : q < vs.1
        · -- Subcase 4a (`q < s`): `[p, q] ⊂ I` lies entirely inside `Y`!
          have hp_le_q : p ≤ q := by omega
          have hlt_d : q - p < d := by omega
          have hsubY : intervalFinset m p q ⊆ Y := hsubY_below_s q hp_le_q hq_lt_s hq_bounds.2.1
          have hIH := ih (q - p) hlt_d p q rfl hp_le_q (by omega)
          have hM_pq : M_bound m L R = M_bound m p q := by
            have hpne : p ≠ q := by omega
            have h1 : M_bound m L R = (m - p / 2) + (q / 2 + 1) := by
              unfold M_bound; simp only [hEq, ↓reduceIte]; rfl
            have h2 : M_bound m p q = (m - p / 2) + (q / 2 + 1) := by
              unfold M_bound pIdx qIdx; simp only [hpne, hp_ev, hq_odd, ↓reduceIte]
            rw [h1, h2]
          have hle1 : M_bound m p q ≤ makespanOn H Y (Z_workload m) :=
            le_trans hIH (makespanOn_mono_subset H hsubY (Z_workload m))
          omega
        · -- Subcase 4b (`p < s ≤ q`): `[p, s - 1] ⊂ I` lies in `Y` and `vs ∈ X`!
          have hp_le_s1 : p ≤ vs.1 - 1 := by omega
          have hlt_d : (vs.1 - 1) - p < d := by omega
          have hsubY : intervalFinset m p (vs.1 - 1) ⊆ Y :=
            hsubY_below_s (vs.1 - 1) hp_le_s1 (by omega) (by omega)
          have hIH := ih ((vs.1 - 1) - p) hlt_d p (vs.1 - 1) rfl hp_le_s1 (by omega)
          have hleY : M_bound m p (vs.1 - 1) ≤ makespanOn H Y (Z_workload m) :=
            le_trans hIH (makespanOn_mono_subset H hsubY (Z_workload m))
          have hleX : Z_workload m vs ≤ makespanOn H X (Z_workload m) :=
            singleton_le_makespanOn H (Z_workload m) hvsX
          have hs1_odd : (vs.1 - 1) % 2 = 1 := by omega
          have hp_ne_s1 : p ≠ vs.1 - 1 := by omega
          have hM_sub : M_bound m p (vs.1 - 1) = (m - p / 2) + ((vs.1 - 1) / 2 + 1) := by
            unfold M_bound pIdx qIdx
            simp only [hp_ne_s1, hp_ev, hs1_odd, ↓reduceIte]
          have hws : Z_workload m vs = m - vs.1 / 2 := by
            unfold Z_workload; simp only [hvs_ev, ↓reduceIte]
          have hM_LR : M_bound m L R = (m - p / 2) + (q / 2 + 1) := by
            unfold M_bound; simp only [hEq, ↓reduceIte]; rfl
          omega

/-- **Full Lower Bound on `Z_m`:** Every N-free (equivalently SP) extension `H` of `Z_m` (`m ≥ 1`)
has makespan at least `2m`. -/
theorem zigzag_nfree_lower_bound (m : ℕ) (hm : 1 ≤ m)
    (H : ActivityNetwork (Fin (2 * m)))
    (hext : IsExtension (Z_net m) H) (hnf : IsNFree H) :
    2 * m ≤ makespan H (Z_workload m) := by
  have hfull : intervalFinset m 0 (2 * m - 1) = Finset.univ := by
    ext v
    simp only [intervalFinset, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
    omega
  have hbound := zigzag_interval_lower_bound m H hext hnf (2 * m - 1) 0 (2 * m - 1)
    (by omega) (by omega) (by omega)
  rw [hfull] at hbound
  have hM : M_bound m 0 (2 * m - 1) = 2 * m := by
    have h0ne : (0 : ℕ) ≠ 2 * m - 1 := by omega
    have hodd : (2 * m - 1) % 2 = 1 := by omega
    unfold M_bound pIdx qIdx
    simp only [h0ne, hodd, Nat.zero_mod, ↓reduceIte]
    omega
  rw [hM] at hbound
  exact hbound

theorem zigzag_sp_lower_bound (m : ℕ) (hm : 1 ≤ m)
    (H : ActivityNetwork (Fin (2 * m)))
    (hext : IsExtension (Z_net m) H) (hsp : IsSP H) :
    2 * m ≤ makespan H (Z_workload m) :=
  zigzag_nfree_lower_bound m hm H hext (isSPOn_imp_isNFreeOn H Finset.univ hsp)

end InductiveLowerBound

/-! ## Section 5: Main Refutation Theorems, `c < 2` Barrier, Anti-Vacuity Checks & Axiom Audit -/

section MainRefutations

/-- **Full Infinite Family Theorem (`COUNTEREXAMPLE.md`, Theorem & §1–2):**
For every `m ≥ 1`, `Z_m` on `2m` vertices has strictly positive workload `t_m`, exact makespan `m + 1`,
every SP (and every N-free) extension `H ⊇ Z_m` satisfies `T(H, t_m) ≥ 2m`, and `H_0 = A_m · B_m`
is an explicit SP extension attaining `T(H_0, t_m) = 2m`. -/
theorem zigzag_exact_sp_makespan (m : ℕ) (hm : 1 ≤ m) :
    Fintype.card (Fin (2 * m)) = 2 * m ∧
    (∀ v : Fin (2 * m), 0 < Z_workload m v) ∧
    makespan (Z_net m) (Z_workload m) = m + 1 ∧
    (∀ H : ActivityNetwork (Fin (2 * m)),
      IsExtension (Z_net m) H → (IsSP H ∨ IsNFree H) → 2 * m ≤ makespan H (Z_workload m)) ∧
    (IsExtension (Z_net m) (H0_net m) ∧ IsSP (H0_net m) ∧ IsNFree (H0_net m) ∧
      makespan (H0_net m) (Z_workload m) = 2 * m) := by
  refine ⟨Fintype.card_fin (2 * m), Z_workload_pos m, Z_makespan m hm, ?_,
    H0_isExtension m, H0_isSP m hm, H0_isNFree m, H0_makespan m hm⟩
  rintro H hext (hsp | hnf)
  · exact zigzag_sp_lower_bound m hm H hext hsp
  · exact zigzag_nfree_lower_bound m hm H hext hnf

/-- **Minimal 6-Vertex Counterexample `Z_3` (`COUNTEREXAMPLE.md`, Theorem item 1):**
On `6` vertices with `t_3 = (3, 1, 2, 2, 1, 3) > 0`, `Z_3` is non-SP with `T(Z_3, t_3) = 4`,
every SP (and every N-free) extension `H` satisfies `T(H, t_3) ≥ 6` (ratio `≥ 3/2 > 4/3` over
every linearly ordered field `K`), and `H_0 = A_3 · B_3` attains equality `6`. -/
theorem minimal_Z3_counterexample
    (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K] :
    Fintype.card (Fin (2 * 3)) = 6 ∧
    (∀ v : Fin (2 * 3), (0 : K) < (Z_workload 3 v : K)) ∧
    ¬ IsSP (Z_net 3) ∧
    ¬ IsNFree (Z_net 3) ∧
    makespan (Z_net 3) (fun v => (Z_workload 3 v : K)) = (4 : K) ∧
    (∀ H : ActivityNetwork (Fin (2 * 3)),
      IsExtension (Z_net 3) H → (IsSP H ∨ IsNFree H) →
      (4 : K) / 3 <
        makespan H (fun v => (Z_workload 3 v : K)) /
        makespan (Z_net 3) (fun v => (Z_workload 3 v : K))) ∧
    (IsExtension (Z_net 3) (H0_net 3) ∧ IsSP (H0_net 3) ∧
      makespan (H0_net 3) (fun v => (Z_workload 3 v : K)) /
      makespan (Z_net 3) (fun v => (Z_workload 3 v : K)) = (3 : K) / 2) := by
  have hZ4 : makespan (Z_net 3) (fun v => (Z_workload 3 v : K)) = (4 : K) := by
    rw [makespan_cast K, Z_makespan 3 (by omega)]; norm_num
  have hH6 : makespan (H0_net 3) (fun v => (Z_workload 3 v : K)) = (6 : K) := by
    rw [makespan_cast K, H0_makespan 3 (by omega)]; norm_num
  refine ⟨by simp, fun v => Nat.cast_pos.mpr (Z_workload_pos 3 v),
    Z_not_isSP 3 (by omega), Z_not_isNFree 3 (by omega), hZ4, ?_,
    H0_isExtension 3, H0_isSP 3 (by omega), ?_⟩
  · intro H hext hH
    have h6 : (6 : K) ≤ makespan H (fun v => (Z_workload 3 v : K)) := by
      rw [makespan_cast K]
      have hnat : 6 ≤ makespan H (Z_workload 3) := by
        rcases hH with hsp | hnf
        · exact zigzag_sp_lower_bound 3 (by omega) H hext hsp
        · exact zigzag_nfree_lower_bound 3 (by omega) H hext hnf
      exact_mod_cast hnat
    rw [hZ4]
    linarith
  · rw [hH6, hZ4]; norm_num

/-- **Direct Refutation of Conjecture `factorfourthree` (`arXiv:0904.4512v1`, `bosp.tex` L686–690)**
over ANY linearly ordered field `K` (including `ℚ` and `ℝ`), for BOTH `IsSP` and `IsNFree`. -/
theorem refute_salamon_galpin_factorfourthree
    (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K] :
    ¬ (∀ (V : Type) [Fintype V] [DecidableEq V] [Nonempty V]
        (G : ActivityNetwork V) (t : V → K),
        (∀ v : V, (0 : K) < t v) →
        ∃ H : ActivityNetwork V,
          IsExtension G H ∧ (IsSP H ∨ IsNFree H) ∧
          makespan H t / makespan G t ≤ (4 : K) / 3) := by
  intro hconj
  have hZ3 := minimal_Z3_counterexample K
  obtain ⟨H, hext, hsp, hle⟩ :=
    hconj (Fin (2 * 3)) (Z_net 3) (fun v => (Z_workload 3 v : K)) hZ3.2.1
  have hlt := hZ3.2.2.2.2.2.1 H hext hsp
  exact not_lt_of_ge hle hlt

/-- Concrete specialization of `refute_salamon_galpin_factorfourthree` to `ℚ`. -/
theorem refute_salamon_galpin_factorfourthree_rat :
    ¬ (∀ (V : Type) [Fintype V] [DecidableEq V] [Nonempty V]
        (G : ActivityNetwork V) (t : V → ℚ),
        (∀ v : V, (0 : ℚ) < t v) →
        ∃ H : ActivityNetwork V,
          IsExtension G H ∧ IsSP H ∧
          makespan H t / makespan G t ≤ (4 : ℚ) / 3) := by
  intro hconj
  exact refute_salamon_galpin_factorfourthree ℚ (fun V _ _ _ G t ht => by
    obtain ⟨H, hext, hsp, hle⟩ := hconj V G t ht
    exact ⟨H, hext, Or.inl hsp, hle⟩)

/-- **Tight Barrier Below `2` (`COUNTEREXAMPLE.md`, Theorem item 2):**
Over EVERY Archimedean linearly ordered field `K` (including `ℚ` and `ℝ`), NO constant `c < 2`
can bound the worst-case series-parallel slowdown even when the workload is known. -/
theorem refute_any_constant_below_two
    (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K] [Archimedean K]
    (c : K) (hc : c < 2) :
    ¬ (∀ (V : Type) [Fintype V] [DecidableEq V] [Nonempty V]
        (G : ActivityNetwork V) (t : V → K),
        (∀ v : V, (0 : K) < t v) →
        ∃ H : ActivityNetwork V,
          IsExtension G H ∧ (IsSP H ∨ IsNFree H) ∧
          makespan H t / makespan G t ≤ c) := by
  intro hconj
  have hpos : (0 : K) < 2 - c := sub_pos.mpr hc
  obtain ⟨k, hk⟩ := exists_nat_gt (c / (2 - c))
  let m : ℕ := max 1 k
  have hm1 : 1 ≤ m := le_max_left 1 k
  have : Nonempty (Fin (2 * m)) := ⟨⟨0, by omega⟩⟩
  obtain ⟨H, hext, hH, hle⟩ :=
    hconj (Fin (2 * m)) (Z_net m) (fun v => (Z_workload m v : K))
      (fun v => Nat.cast_pos.mpr (Z_workload_pos m v))
  have hZ : makespan (Z_net m) (fun v => (Z_workload m v : K)) = (m : K) + 1 := by
    rw [makespan_cast K, Z_makespan m hm1]; push_cast; ring
  have hH_ge : (2 : K) * m ≤ makespan H (fun v => (Z_workload m v : K)) := by
    rw [makespan_cast K]
    have hnat : 2 * m ≤ makespan H (Z_workload m) := by
      rcases hH with hsp | hnf
      · exact zigzag_sp_lower_bound m hm1 H hext hsp
      · exact zigzag_nfree_lower_bound m hm1 H hext hnf
    exact_mod_cast hnat
  have hm1_pos : (0 : K) < (m : K) + 1 := by positivity
  have hratio_ge : (2 : K) * m / ((m : K) + 1) ≤
      makespan H (fun v => (Z_workload m v : K)) /
      makespan (Z_net m) (fun v => (Z_workload m v : K)) := by
    rw [hZ]
    exact div_le_div_of_nonneg_right hH_ge (le_of_lt hm1_pos)
  have hbound : (2 : K) * m / ((m : K) + 1) ≤ c := le_trans hratio_ge hle
  have hmul : (2 : K) * m ≤ c * ((m : K) + 1) := (div_le_iff₀ hm1_pos).mp hbound
  have hkm : (k : K) ≤ (m : K) := Nat.cast_le.mpr (le_max_right 1 k)
  have hlt_c : c < (2 - c) * (m : K) := by
    have h1 : c / (2 - c) < (m : K) := lt_of_lt_of_le hk hkm
    have h2 : c < (m : K) * (2 - c) := (div_lt_iff₀ hpos).mp h1
    linarith
  linarith

theorem refute_any_constant_below_two_rat (c : ℚ) (hc : c < 2) :
    ¬ (∀ (V : Type) [Fintype V] [DecidableEq V] [Nonempty V]
        (G : ActivityNetwork V) (t : V → ℚ),
        (∀ v : V, (0 : ℚ) < t v) →
        ∃ H : ActivityNetwork V,
          IsExtension G H ∧ IsSP H ∧
          makespan H t / makespan G t ≤ c) := by
  intro hconj
  exact refute_any_constant_below_two ℚ c hc (fun V _ _ _ G t ht => by
    obtain ⟨H, hext, hsp, hle⟩ := hconj V G t ht
    exact ⟨H, hext, Or.inl hsp, hle⟩)

/-! ### Anti-Vacuity Sanity Checks -/

/-- **Sanity Check 1:** Any already-SP network trivially has an SP extension (itself) of ratio `1`. -/
theorem sanity_sp_network_ratio_one
    {V : Type} [Fintype V] [DecidableEq V] [Nonempty V]
    (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (G : ActivityNetwork V) (hsp : IsSP G) (t : V → K) (ht : ∀ v, (0 : K) < t v) :
    ∃ H : ActivityNetwork V,
      IsExtension G H ∧ IsSP H ∧ makespan H t / makespan G t = 1 := by
  refine ⟨G, IsExtension.refl G, hsp, ?_⟩
  obtain ⟨v₀⟩ := ‹Nonempty V›
  have hpos : (0 : K) < makespan G t :=
    lt_of_lt_of_le (ht v₀) (singleton_le_makespanOn G t (Finset.mem_univ v₀))
  exact div_self (ne_of_gt hpos)

/-- **Sanity Check 2:** At `m = 2` (`4` vertices, the `N` network), `Z_2` DOES admit an SP extension
(`H0_net 2`) achieving ratio `4/3 ≤ 4/3` (matching `bosp.tex` Theorem `fournode`), whereas `m = 3`
(`6` vertices) breaks `4/3`. -/
theorem sanity_Z2_satisfies_four_thirds :
    ∃ H : ActivityNetwork (Fin (2 * 2)),
      IsExtension (Z_net 2) H ∧ IsSP H ∧
      makespan H (fun v => (Z_workload 2 v : ℚ)) /
      makespan (Z_net 2) (fun v => (Z_workload 2 v : ℚ)) = (4 : ℚ) / 3 := by
  refine ⟨H0_net 2, H0_isExtension 2, H0_isSP 2 (by omega), ?_⟩
  rw [makespan_cast ℚ, makespan_cast ℚ, H0_makespan 2 (by omega), Z_makespan 2 (by omega)]
  norm_num

/-- **Sanity Check 3:** Strict slowdown separation `T(Z_m, t_m) = m + 1 < 2m = T(H_0, t_m)`
for every `m ≥ 2`. -/
theorem sanity_Z_makespan_lt_sp_lower_bound (m : ℕ) (hm : 2 ≤ m) :
    makespan (Z_net m) (Z_workload m) < makespan (H0_net m) (Z_workload m) := by
  rw [Z_makespan m (by omega), H0_makespan m (by omega)]
  omega

end MainRefutations

#print axioms exists_nonempty_chain_eq_makespanOn
#print axioms makespanOn_eq_exprMakespan
#print axioms seinsche_on
#print axioms connected_series_split_on
#print axioms isSP_iff_isNFree
#print axioms Z_makespan
#print axioms Z_not_isSP
#print axioms H0_makespan
#print axioms zigzag_interval_lower_bound
#print axioms zigzag_sp_lower_bound
#print axioms zigzag_exact_sp_makespan
#print axioms minimal_Z3_counterexample
#print axioms refute_salamon_galpin_factorfourthree
#print axioms refute_salamon_galpin_factorfourthree_rat
#print axioms refute_any_constant_below_two
#print axioms refute_any_constant_below_two_rat
#print axioms sanity_sp_network_ratio_one
#print axioms sanity_Z2_satisfies_four_thirds
#print axioms sanity_Z_makespan_lt_sp_lower_bound

end OpenMath.Salamon2009SeriesParallelSlowdown
