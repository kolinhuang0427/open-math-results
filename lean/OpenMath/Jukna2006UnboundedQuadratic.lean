import Mathlib.Combinatorics.SimpleGraph.Basic
import Mathlib.Combinatorics.SimpleGraph.Finite
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Finset.Card
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Order.Lattice.Nat
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FinCases

/-!
# Negative Resolution of Jukna's Unbounded Fan-In Quadratic Complexity Problems (2005/2006)

This file provides a complete, self-contained, axiom-free Lean 4 formalization of the proof in
`targets/jukna-tr05-021-unbounded-quadratic/PROOF.md`, completely settling:

1. **Stasys Jukna (*SIAM J. Comput.* 36(1):83–98, 2006 / `ECCC TR05-021 rev 2`, §8 Problem 8.1):**
   Does there exist $n$-vertex graphs $G$ of maximal degree $d$ with $L_*(f_G) = o(\tau(G)/d)$ or
   $C_*(f_G) = o(\sqrt{\tau(G)/d})$? **Answer: NO.**
2. **Stasys Jukna (Original `ECCC TR05-021`, Feb 2005, §7 Problem 21):**
   Does there exist a graph $G$ with $L_*(f_G) = o(|E|/d^2)$ or $C_*(f_G) = o(\sqrt{|E|}/d)$?
   **Answer: NO.**

Main results formalized:
- `lemma1_induced_matching_bound`: For every finite simple graph $G$ with $|E| \ge 1$ and maximum
  degree $d = \Delta(G) \ge 1$, the closed neighborhood union of any inclusion-maximal induced
  matching is a vertex cover of size $\le 2 d |M|$, proving
  $m(G) \ge \lceil \tau(G)/(2d) \rceil \ge \tau(G)/(2d) \ge |E|/(2d^2)$.
- `lemma2_matching_circuit_size`: Self-contained gate-elimination proof showing exact unbounded
  fan-in monotone circuit gate count $C_*(f_{M_1}) = 1$ and $C_*(f_{M_k}) = k + 1$ for all $k \ge 2$
  over $\{\bigvee, \bigwedge, 0, 1\}$.
- `theorem3_unbounded_quadratic_lb`: Unconditional lower bounds for every finite simple graph $G$
  with $|E| \ge 1$:
  $L_*(f_G) \ge C_*(f_G) \ge \max(1, \tau(G)/(2d)) \ge \max(1, |E|/(2d^2))$,
  $C_*(f_G) \ge \frac{1}{\sqrt{2}}\sqrt{\tau(G)/d} \ge \frac{1}{\sqrt{2}}\sqrt{|E|}/d$,
  and strict $C_*(f_G) > \sqrt{\tau(G)/d}$ (resp. $> \sqrt{|E|}/d$) whenever $\tau(G) > 2d$
  (resp. $|E| > 2d^2$).
- `corollary4_single_level_ratio`: Explicit single-level $\Sigma_3$ formula upper bound
  $L_*^1(f_G) \le 2\tau(G) + 1$ and bounded-degree gap $L_*^1(f_G) / L_*(f_G) \le 4d + 1$.
- `refutation_problem8_1` & `refutation_problem21`: Exact negations of the asymptotic $o(\cdot)$
  statements of Problem 8.1 and Problem 21.
-/

namespace OpenMath.Jukna2006UnboundedQuadratic

open Classical
open scoped BigOperators
noncomputable section

/-! ## §1. Graph Parameters and Quadratic Boolean Functions -/

/-- The quadratic Boolean function $f_G(x) = \bigvee_{uv \in E(G)} (x_u \land x_v)$. -/
def quadFunc {V : Type*} (G : SimpleGraph V) : (V → Bool) → Bool :=
  fun x => decide (∃ u v : V, G.Adj u v ∧ x u = true ∧ x v = true)

lemma quadFunc_eq_true_iff {V : Type*} (G : SimpleGraph V) (x : V → Bool) :
    quadFunc G x = true ↔ ∃ u v : V, G.Adj u v ∧ x u = true ∧ x v = true := by
  unfold quadFunc
  simp

/-- A vertex cover `S ⊆ V` of `G` intersects every edge of `G`. -/
def IsVertexCover {V : Type*} (G : SimpleGraph V) (S : Finset V) : Prop :=
  ∀ u v : V, G.Adj u v → u ∈ S ∨ v ∈ S

/-- Minimum vertex cover number $\tau(G)$. -/
def vertexCoverNum {V : Type*} [Fintype V] (G : SimpleGraph V) : ℕ :=
  sInf { k : ℕ | ∃ S : Finset V, IsVertexCover G S ∧ S.card = k }

lemma vertexCoverNum_exists {V : Type*} [Fintype V] (G : SimpleGraph V) :
    ∃ S : Finset V, IsVertexCover G S ∧ S.card = vertexCoverNum G := by
  have hne : { k : ℕ | ∃ S : Finset V, IsVertexCover G S ∧ S.card = k }.Nonempty :=
    ⟨Fintype.card V, Finset.univ, fun u _ _ => Or.inl (Finset.mem_univ u), Finset.card_univ⟩
  exact Nat.sInf_mem hne

lemma vertexCoverNum_le {V : Type*} [Fintype V] (G : SimpleGraph V) {S : Finset V}
    (hS : IsVertexCover G S) : vertexCoverNum G ≤ S.card :=
  Nat.sInf_le ⟨S, hS, rfl⟩

/-- Maximum degree $d = \Delta(G) = \max_{v \in V} |N_G(v)|$. -/
def maxDegree {V : Type*} [Fintype V] (G : SimpleGraph V) : ℕ :=
  Finset.univ.sup fun v : V => (G.neighborFinset v).card

lemma card_neighborFinset_le_maxDegree {V : Type*} [Fintype V] (G : SimpleGraph V) (v : V) :
    (G.neighborFinset v).card ≤ maxDegree G :=
  Finset.le_sup (f := fun u : V => (G.neighborFinset u).card) (Finset.mem_univ v)

lemma maxDegree_pos_of_edgeFinset_nonempty {V : Type*} [Fintype V] (G : SimpleGraph V)
    (hE : G.edgeFinset.Nonempty) : 1 ≤ maxDegree G := by
  rcases hE with ⟨e, he⟩
  refine Sym2.ind (fun u v => fun huv => ?_) e he
  have hadj : G.Adj u v := (SimpleGraph.mem_edgeFinset).mp huv
  have hmem : v ∈ G.neighborFinset u := (SimpleGraph.mem_neighborFinset G u v).mpr hadj
  have hpos : 1 ≤ (G.neighborFinset u).card := Finset.card_pos.mpr ⟨v, hmem⟩
  exact le_trans hpos (card_neighborFinset_le_maxDegree G u)

/-- Vertices covered by a set of edges `M ⊆ Sym2 V`. -/
def matchingVerts {V : Type*} [Fintype V] (M : Finset (Sym2 V)) : Finset V :=
  Finset.univ.filter fun v => ∃ e ∈ M, v ∈ e

/-- `M` is an induced matching of `G`: every edge of `M` is an edge of `G`, edges of `M` are
pairwise vertex-disjoint, and every edge of `G` with both endpoints in `V(M)` lies in `M`. -/
def IsInducedMatching {V : Type*} [Fintype V] (G : SimpleGraph V) (M : Finset (Sym2 V)) : Prop :=
  (∀ e ∈ M, e ∈ G.edgeFinset) ∧
  (∀ e₁ ∈ M, ∀ e₂ ∈ M, e₁ ≠ e₂ → ∀ v : V, v ∈ e₁ → v ∉ e₂) ∧
  (∀ u v : V, G.Adj u v → u ∈ matchingVerts M → v ∈ matchingVerts M → s(u, v) ∈ M)

/-- Inclusion-maximal induced matching in `G`. -/
def IsMaximalInducedMatching {V : Type*} [Fintype V] (G : SimpleGraph V) (M : Finset (Sym2 V)) :
    Prop :=
  IsInducedMatching G M ∧
    ∀ u v : V, G.Adj u v → s(u, v) ∉ M → ¬ IsInducedMatching G (insert s(u, v) M)

/-- Induced matching number $m(G) = \max \{ |M| : M \text{ is an induced matching of } G \}$. -/
def inducedMatchingNum {V : Type*} [Fintype V] (G : SimpleGraph V) : ℕ :=
  (Finset.univ.filter (IsInducedMatching G)).sup Finset.card

lemma empty_isInducedMatching {V : Type*} [Fintype V] (G : SimpleGraph V) :
    IsInducedMatching G ∅ :=
  ⟨fun _ h => (Finset.notMem_empty _ h).elim,
   fun _ h => (Finset.notMem_empty _ h).elim,
   fun _ _ _ hu => by simp [matchingVerts] at hu⟩

lemma card_le_inducedMatchingNum {V : Type*} [Fintype V] (G : SimpleGraph V)
    {M : Finset (Sym2 V)} (hM : IsInducedMatching G M) :
    M.card ≤ inducedMatchingNum G :=
  Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ M, hM⟩)

lemma inducedMatchingNum_exists {V : Type*} [Fintype V] (G : SimpleGraph V) :
    ∃ M : Finset (Sym2 V), IsInducedMatching G M ∧ M.card = inducedMatchingNum G := by
  have hne : (Finset.univ.filter (IsInducedMatching G)).Nonempty :=
    ⟨∅, Finset.mem_filter.mpr ⟨Finset.mem_univ _, empty_isInducedMatching G⟩⟩
  obtain ⟨M, hM_mem, hM_max⟩ := Finset.exists_max_image _ Finset.card hne
  refine ⟨M, (Finset.mem_filter.mp hM_mem).2, le_antisymm (card_le_inducedMatchingNum G (Finset.mem_filter.mp hM_mem).2) ?_⟩
  exact Finset.sup_le fun M' hM' => hM_max M' hM'

lemma maxCard_isMaximalInducedMatching {V : Type*} [Fintype V] (G : SimpleGraph V)
    {M : Finset (Sym2 V)} (hM : IsInducedMatching G M) (hmax : M.card = inducedMatchingNum G) :
    IsMaximalInducedMatching G M := by
  refine ⟨hM, fun u v _ hnot hIns => ?_⟩
  have hle := card_le_inducedMatchingNum G hIns
  rw [Finset.card_insert_of_notMem hnot, hmax] at hle
  omega

lemma inducedMatchingNum_pos_of_edgeFinset_nonempty {V : Type*} [Fintype V] (G : SimpleGraph V)
    (hE : G.edgeFinset.Nonempty) : 1 ≤ inducedMatchingNum G := by
  rcases hE with ⟨e, he⟩
  refine Sym2.ind (fun u v => fun huv => ?_) e he
  have hadj : G.Adj u v := (SimpleGraph.mem_edgeFinset).mp huv
  have hsing : IsInducedMatching G {s(u, v)} := by
    refine ⟨?_, ?_, ?_⟩
    · intro e' he'
      simp only [Finset.mem_singleton] at he'
      rwa [he']
    · intro e₁ h1 e₂ h2 hne
      simp only [Finset.mem_singleton] at h1 h2
      exact (hne (h1.trans h2.symm)).elim
    · intro a b hab ha hb
      simp only [matchingVerts, Finset.mem_filter, Finset.mem_univ, true_and,
        Finset.mem_singleton, exists_eq_left, Sym2.mem_iff] at ha hb
      simp only [Finset.mem_singleton]
      rcases ha with rfl | rfl <;> rcases hb with rfl | rfl
      · exact (G.loopless.irrefl _ hab).elim
      · rfl
      · exact Sym2.eq_swap
      · exact (G.loopless.irrefl _ hab).elim
  have hle := card_le_inducedMatchingNum G hsing
  simpa using hle

/-! ## §2. Lemma 1: Induced Matching vs. Vertex Cover -/

/-- Helper: every edge of `G` has cardinality 2 as a subset of `V`, so `|V(M)| ≤ 2 |M|`. -/
lemma card_matchingVerts_le {V : Type*} [Fintype V] (G : SimpleGraph V)
    {M : Finset (Sym2 V)} (hM : ∀ e ∈ M, e ∈ G.edgeFinset) :
    (matchingVerts M).card ≤ 2 * M.card := by
  have hsub : matchingVerts M ⊆ M.biUnion (fun e => Finset.univ.filter fun v : V => v ∈ e) := by
    intro v hv
    simp only [matchingVerts, Finset.mem_filter, Finset.mem_univ, true_and] at hv
    rcases hv with ⟨e, he, hve⟩
    exact Finset.mem_biUnion.mpr ⟨e, he, Finset.mem_filter.mpr ⟨Finset.mem_univ v, hve⟩⟩
  calc (matchingVerts M).card
      ≤ (M.biUnion (fun e => Finset.univ.filter fun v : V => v ∈ e)).card :=
        Finset.card_le_card hsub
    _ ≤ ∑ e ∈ M, (Finset.univ.filter fun v : V => v ∈ e).card := Finset.card_biUnion_le
    _ ≤ ∑ _e ∈ M, 2 := by
        refine Finset.sum_le_sum fun e he => ?_
        refine Sym2.ind (fun u v => fun huv => ?_) e (hM e he)
        have hsub2 : (Finset.univ.filter fun w : V => w ∈ s(u, v)) ⊆ {u, v} := by
          intro w hw
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Sym2.mem_iff] at hw
          simp [hw]
        exact le_trans (Finset.card_le_card hsub2) Finset.card_le_two
    _ = 2 * M.card := by simp [mul_comm]

/-- Helper: $|E(G)| \le \Delta(G) \cdot \tau(G)$. -/
lemma card_edgeFinset_le_maxDegree_mul_tau {V : Type*} [Fintype V] (G : SimpleGraph V) :
    G.edgeFinset.card ≤ maxDegree G * vertexCoverNum G := by
  obtain ⟨C, hC_cov, hC_card⟩ := vertexCoverNum_exists G
  have hsub : G.edgeFinset ⊆ C.biUnion (fun v => (G.neighborFinset v).image fun w => s(v, w)) := by
    intro e he
    refine Sym2.ind (fun u v => fun huv => ?_) e he
    have hadj : G.Adj u v := (SimpleGraph.mem_edgeFinset).mp huv
    rcases hC_cov u v hadj with hu | hv
    · exact Finset.mem_biUnion.mpr
        ⟨u, hu, Finset.mem_image.mpr ⟨v, (SimpleGraph.mem_neighborFinset G u v).mpr hadj, rfl⟩⟩
    · exact Finset.mem_biUnion.mpr
        ⟨v, hv, Finset.mem_image.mpr
          ⟨u, (SimpleGraph.mem_neighborFinset G v u).mpr hadj.symm, Sym2.eq_swap⟩⟩
  calc G.edgeFinset.card
      ≤ (C.biUnion (fun v => (G.neighborFinset v).image fun w => s(v, w))).card :=
        Finset.card_le_card hsub
    _ ≤ ∑ v ∈ C, ((G.neighborFinset v).image fun w => s(v, w)).card := Finset.card_biUnion_le
    _ ≤ ∑ v ∈ C, (G.neighborFinset v).card := Finset.sum_le_sum fun _ _ => Finset.card_image_le
    _ ≤ ∑ _v ∈ C, maxDegree G := Finset.sum_le_sum fun v _ => card_neighborFinset_le_maxDegree G v
    _ = maxDegree G * vertexCoverNum G := by simp [hC_card, mul_comm]

/-- **Lemma 1 (Closed-Neighborhood Cover):** For any inclusion-maximal induced matching `M` of `G`,
$S = \bigcup_{w \in V(M)} N_G(w)$ is a vertex cover of `G` with $|S| \le 2 \Delta(G) |M|$. -/
lemma maximal_induced_matching_cover {V : Type*} [Fintype V] (G : SimpleGraph V)
    {M : Finset (Sym2 V)} (hmax : IsMaximalInducedMatching G M) :
    let S := (matchingVerts M).biUnion fun w => G.neighborFinset w
    IsVertexCover G S ∧ S.card ≤ 2 * maxDegree G * M.card := by
  intro S
  have hM := hmax.1
  -- Step 1: `V(M) ⊆ S`
  have hVM_sub : matchingVerts M ⊆ S := by
    intro w hw
    simp only [matchingVerts, Finset.mem_filter, Finset.mem_univ, true_and] at hw
    rcases hw with ⟨e, he, hwe⟩
    have hedge : e ∈ G.edgeFinset := hM.1 e he
    refine Sym2.ind (fun u v => fun hwe' he' hedge' => ?_) e hwe he hedge
    have hadj : G.Adj u v := (SimpleGraph.mem_edgeFinset).mp hedge'
    simp only [Sym2.mem_iff] at hwe'
    rcases hwe' with rfl | rfl
    · refine Finset.mem_biUnion.mpr ⟨v, ?_, (SimpleGraph.mem_neighborFinset G v w).mpr hadj.symm⟩
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ v, s(w, v), he', Sym2.mem_iff.mpr (Or.inr rfl)⟩
    · refine Finset.mem_biUnion.mpr ⟨u, ?_, (SimpleGraph.mem_neighborFinset G u w).mpr hadj⟩
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ u, s(u, w), he', Sym2.mem_iff.mpr (Or.inl rfl)⟩
  -- Step 2: `S` is a vertex cover of `G`
  have hcov : IsVertexCover G S := by
    intro x y hxy
    by_contra hneither
    push Not at hneither
    rcases hneither with ⟨hxS, hyS⟩
    have hxM : x ∉ matchingVerts M := fun h => hxS (hVM_sub h)
    have hyM : y ∉ matchingVerts M := fun h => hyS (hVM_sub h)
    have hno_x : ∀ w ∈ matchingVerts M, ¬ G.Adj x w := fun w hw hadj =>
      hxS (Finset.mem_biUnion.mpr ⟨w, hw, (SimpleGraph.mem_neighborFinset G w x).mpr hadj.symm⟩)
    have hno_y : ∀ w ∈ matchingVerts M, ¬ G.Adj y w := fun w hw hadj =>
      hyS (Finset.mem_biUnion.mpr ⟨w, hw, (SimpleGraph.mem_neighborFinset G w y).mpr hadj.symm⟩)
    have hnotM : s(x, y) ∉ M := fun h =>
      hxM (Finset.mem_filter.mpr ⟨Finset.mem_univ x, s(x, y), h, Sym2.mem_iff.mpr (Or.inl rfl)⟩)
    have hins : IsInducedMatching G (insert s(x, y) M) := by
      refine ⟨?_, ?_, ?_⟩
      · intro e he
        rcases Finset.mem_insert.mp he with rfl | heM
        · exact (SimpleGraph.mem_edgeFinset).mpr hxy
        · exact hM.1 e heM
      · intro e₁ h1 e₂ h2 hne v hv1 hv2
        rcases Finset.mem_insert.mp h1 with rfl | h1M <;>
        rcases Finset.mem_insert.mp h2 with rfl | h2M
        · exact (hne rfl).elim
        · have hvM : v ∈ matchingVerts M :=
            Finset.mem_filter.mpr ⟨Finset.mem_univ v, e₂, h2M, hv2⟩
          rcases Sym2.mem_iff.mp hv1 with rfl | rfl
          · exact hxM hvM
          · exact hyM hvM
        · have hvM : v ∈ matchingVerts M :=
            Finset.mem_filter.mpr ⟨Finset.mem_univ v, e₁, h1M, hv1⟩
          rcases Sym2.mem_iff.mp hv2 with rfl | rfl
          · exact hxM hvM
          · exact hyM hvM
        · exact hM.2.1 e₁ h1M e₂ h2M hne v hv1 hv2
      · intro a b hab ha hb
        have hmem_ins : ∀ z : V, z ∈ matchingVerts (insert s(x, y) M) →
            z = x ∨ z = y ∨ z ∈ matchingVerts M := by
          intro z hz
          simp only [matchingVerts, Finset.mem_filter, Finset.mem_univ, true_and,
            Finset.mem_insert] at hz
          rcases hz with ⟨e, rfl | heM, hze⟩
          · rcases Sym2.mem_iff.mp hze with rfl | rfl
            · exact Or.inl rfl
            · exact Or.inr (Or.inl rfl)
          · exact Or.inr (Or.inr (Finset.mem_filter.mpr ⟨Finset.mem_univ z, e, heM, hze⟩))
        rcases hmem_ins a ha with rfl | rfl | haM <;>
        rcases hmem_ins b hb with rfl | rfl | hbM
        · exact (G.loopless.irrefl _ hab).elim
        · exact Finset.mem_insert_self _ _
        · exact (hno_x b hbM hab).elim
        · rw [Sym2.eq_swap]; exact Finset.mem_insert_self _ _
        · exact (G.loopless.irrefl _ hab).elim
        · exact (hno_y b hbM hab).elim
        · exact (hno_x a haM hab.symm).elim
        · exact (hno_y a haM hab.symm).elim
        · exact Finset.mem_insert_of_mem (hM.2.2 a b hab haM hbM)
    exact hmax.2 x y hxy hnotM hins
  -- Step 3: `|S| ≤ 2 d |M|`
  have hcard : S.card ≤ 2 * maxDegree G * M.card := by
    calc S.card
        ≤ ∑ w ∈ matchingVerts M, (G.neighborFinset w).card := Finset.card_biUnion_le
      _ ≤ ∑ _w ∈ matchingVerts M, maxDegree G :=
          Finset.sum_le_sum fun w _ => card_neighborFinset_le_maxDegree G w
      _ = (matchingVerts M).card * maxDegree G := by simp
      _ ≤ (2 * M.card) * maxDegree G :=
          Nat.mul_le_mul_right _ (card_matchingVerts_le G hM.1)
      _ = 2 * maxDegree G * M.card := by ring
  exact ⟨hcov, hcard⟩

/-- **Lemma 1 (`PROOF.md` Lemma 1):** For every finite simple graph `G` with `|E(G)| ≥ 1` and
maximum degree `d = maxDegree G ≥ 1`:
- `τ(G) ≤ 2 d m(G)` and `|E(G)| ≤ 2 d² m(G)`;
- `m(G) ≥ ⌈τ(G)/(2d)⌉ ≥ τ(G)/(2d) ≥ |E(G)|/(2d²)`. -/
theorem lemma1_induced_matching_bound {V : Type*} [Fintype V] (G : SimpleGraph V)
    (hE : G.edgeFinset.Nonempty) :
    1 ≤ maxDegree G ∧
    vertexCoverNum G ≤ 2 * maxDegree G * inducedMatchingNum G ∧
    G.edgeFinset.card ≤ 2 * (maxDegree G) ^ 2 * inducedMatchingNum G ∧
    Nat.ceil ((vertexCoverNum G : ℝ) / (2 * (maxDegree G : ℝ))) ≤ inducedMatchingNum G ∧
    (G.edgeFinset.card : ℝ) / (2 * (maxDegree G : ℝ) ^ 2) ≤
      (vertexCoverNum G : ℝ) / (2 * (maxDegree G : ℝ)) ∧
    (vertexCoverNum G : ℝ) / (2 * (maxDegree G : ℝ)) ≤ (inducedMatchingNum G : ℝ) := by
  have hd : 1 ≤ maxDegree G := maxDegree_pos_of_edgeFinset_nonempty G hE
  obtain ⟨M, hM, hMcard⟩ := inducedMatchingNum_exists G
  have hmax := maxCard_isMaximalInducedMatching G hM hMcard
  obtain ⟨hcov, hScard⟩ := maximal_induced_matching_cover G hmax
  have htau_le : vertexCoverNum G ≤ 2 * maxDegree G * inducedMatchingNum G := by
    rw [← hMcard]
    exact le_trans (vertexCoverNum_le G hcov) hScard
  have hedge_le : G.edgeFinset.card ≤ 2 * (maxDegree G) ^ 2 * inducedMatchingNum G := by
    calc G.edgeFinset.card
        ≤ maxDegree G * vertexCoverNum G := card_edgeFinset_le_maxDegree_mul_tau G
      _ ≤ maxDegree G * (2 * maxDegree G * inducedMatchingNum G) :=
          Nat.mul_le_mul_left _ htau_le
      _ = 2 * (maxDegree G) ^ 2 * inducedMatchingNum G := by ring
  have hd_pos : (0 : ℝ) < (maxDegree G : ℝ) := by exact_mod_cast hd
  have hreal1 : (vertexCoverNum G : ℝ) / (2 * (maxDegree G : ℝ)) ≤ (inducedMatchingNum G : ℝ) := by
    rw [div_le_iff₀ (by positivity)]
    have hcast : (vertexCoverNum G : ℝ) ≤ (2 * maxDegree G * inducedMatchingNum G : ℕ) := by
      exact_mod_cast htau_le
    push_cast at hcast
    linarith
  have hceil : Nat.ceil ((vertexCoverNum G : ℝ) / (2 * (maxDegree G : ℝ))) ≤ inducedMatchingNum G :=
    Nat.ceil_le.mpr hreal1
  have hreal0 : (G.edgeFinset.card : ℝ) / (2 * (maxDegree G : ℝ) ^ 2) ≤
      (vertexCoverNum G : ℝ) / (2 * (maxDegree G : ℝ)) := by
    have hcast : (G.edgeFinset.card : ℝ) ≤ (maxDegree G : ℝ) * (vertexCoverNum G : ℝ) := by
      exact_mod_cast card_edgeFinset_le_maxDegree_mul_tau G
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  exact ⟨hd, htau_le, hedge_le, hceil, hreal0, hreal1⟩

/-! ## §3. Unbounded Fan-In Monotone Circuits, Formulas, and Single-Level $\Sigma_3$ Formulas -/

/-- Monotone unbounded fan-in gate types: $\bigvee$ (`or`) and $\bigwedge$ (`and`). -/
inductive GateOp : Type
  | or
  | and
  deriving DecidableEq

/-- A wire into gate index `m` (or the output): constant `0`/`1`, input variable `v`, or an earlier
gate `idx : Fin m`. -/
inductive Wire (V : Type*) (m : ℕ) : Type _
  | const (b : Bool)
  | var (v : V)
  | gate (idx : Fin m)
  deriving DecidableEq

/-- Definition of gate `i` in topological order: an operation and an arbitrary finite list of
incoming wires from constants, variables, or earlier gates `Fin i`. -/
structure GateDef (V : Type*) (i : ℕ) where
  op : GateOp
  inputs : List (Wire V i)

/-- An unbounded fan-in monotone circuit over $\{\bigvee, \bigwedge, 0, 1\}$ with `s` gates (its
size = total number of gates, per Jukna *SICOMP* 2006 p. 3–4). -/
structure MonCircuit (V : Type*) (s : ℕ) where
  gates : ∀ i : Fin s, GateDef V i.val
  output : Wire V s

/-- Evaluate a wire given a vector of values of the first `m` gates. -/
def evalWire {V : Type*} {m : ℕ} (x : V → Bool) (gval : Fin m → Bool) : Wire V m → Bool
  | Wire.const b => b
  | Wire.var v => x v
  | Wire.gate idx => gval idx

/-- Evaluate gate `i` of `C` on input `x` by well-founded recursion on `i.val`. -/
def evalGate {V : Type*} {s : ℕ} (C : MonCircuit V s) (x : V → Bool) : Fin s → Bool :=
  fun i =>
    let rec go : (n : ℕ) → (hn : n < s) → Bool := fun n hn =>
      let g := C.gates ⟨n, hn⟩
      let gval : Fin n → Bool := fun j => go j.val (Nat.lt_trans j.isLt hn)
      match g.op with
      | GateOp.or => g.inputs.any (evalWire x gval)
      | GateOp.and => g.inputs.all (evalWire x gval)
    go i.val i.isLt

lemma evalGate_eq {V : Type*} {s : ℕ} (C : MonCircuit V s) (x : V → Bool) (i : Fin s) :
    evalGate C x i =
      match (C.gates i).op with
      | GateOp.or => (C.gates i).inputs.any (evalWire x fun j : Fin i.val =>
          evalGate C x ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩)
      | GateOp.and => (C.gates i).inputs.all (evalWire x fun j : Fin i.val =>
          evalGate C x ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩) := by
  unfold evalGate
  cases i with
  | mk n hn =>
    dsimp only
    rw [evalGate.go.eq_1]

/-- Evaluate the output of a monotone unbounded fan-in circuit `C` on input `x`. -/
def evalCircuit {V : Type*} {s : ℕ} (C : MonCircuit V s) (x : V → Bool) : Bool :=
  evalWire x (evalGate C x) C.output

/-- `C` computes the Boolean function `f : (V → Bool) → Bool`. -/
def Computes {V : Type*} {s : ℕ} (C : MonCircuit V s) (f : (V → Bool) → Bool) : Prop :=
  ∀ x : V → Bool, evalCircuit C x = f x

/-- Number of times gate `j : Fin s` is read as an input by gate `i` or by the designated output. -/
def gateFanout {V : Type*} {s : ℕ} (C : MonCircuit V s) (j : Fin s) : ℕ :=
  (∑ i : Fin s,
    if h : j.val < i.val then
      (C.gates i).inputs.count (Wire.gate ⟨j.val, h⟩)
    else 0) +
  (if C.output = Wire.gate j then 1 else 0)

/-- A monotone unbounded fan-in formula is a monotone circuit where every gate has fan-out `≤ 1`
(and if a gate is the designated output, its fan-out into other gates is `0`). Note: Jukna *SICOMP*
2006 p. 4 explicitly counts the number of gates `s`, not leaves. -/
def IsFormula {V : Type*} {s : ℕ} (C : MonCircuit V s) : Prop :=
  ∀ j : Fin s, gateFanout C j ≤ 1

/-- Single-level monotone $\Sigma_3$ formula (`L_*^1`, Jukna *SICOMP* 2006 p. 4): a monotone formula
whose gates admit a $\Sigma_3$ layering (`level 0` = $\bigvee$ of vars/consts, `level 1` = $\bigwedge$
of vars/consts/`level 0`, `level 2` = $\bigvee$ of vars/consts/`level 0`/`level 1`). -/
def IsSigma3Formula {V : Type*} {s : ℕ} (C : MonCircuit V s) : Prop :=
  IsFormula C ∧
  ∃ lvl : Fin s → Fin 3,
    ∀ i : Fin s,
      (lvl i = 0 → (C.gates i).op = GateOp.or ∧
        ∀ w ∈ (C.gates i).inputs, match w with | Wire.gate _ => False | _ => True) ∧
      (lvl i = 1 → (C.gates i).op = GateOp.and ∧
        ∀ w ∈ (C.gates i).inputs, match w with
          | Wire.gate j => lvl ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩ = 0
          | _ => True) ∧
      (lvl i = 2 → (C.gates i).op = GateOp.or ∧
        ∀ w ∈ (C.gates i).inputs, match w with
          | Wire.gate j => lvl ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩ = 0 ∨
              lvl ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩ = 1
          | _ => True)

/-- Minimum gate count $C_*(f)$ of a monotone unbounded fan-in circuit computing `f`. -/
def CStar {V : Type*} (f : (V → Bool) → Bool) : ℕ :=
  sInf { s : ℕ | ∃ C : MonCircuit V s, Computes C f }

/-- Minimum gate count $L_*(f)$ of a monotone unbounded fan-in formula computing `f`. -/
def LStar {V : Type*} (f : (V → Bool) → Bool) : ℕ :=
  sInf { s : ℕ | ∃ C : MonCircuit V s, IsFormula C ∧ Computes C f }

/-- Minimum gate count $L_*^1(f)$ of a monotone single-level $\Sigma_3$ formula computing `f`. -/
def LStar1 {V : Type*} (f : (V → Bool) → Bool) : ℕ :=
  sInf { s : ℕ | ∃ C : MonCircuit V s, IsSigma3Formula C ∧ Computes C f }

lemma CStar_le_LStar {V : Type*} (f : (V → Bool) → Bool)
    (hne : { s : ℕ | ∃ C : MonCircuit V s, IsFormula C ∧ Computes C f }.Nonempty) :
    CStar f ≤ LStar f := by
  obtain ⟨C, _, hcomp⟩ := Nat.sInf_mem hne
  exact Nat.sInf_le ⟨C, hcomp⟩

lemma LStar_le_LStar1 {V : Type*} (f : (V → Bool) → Bool)
    (hne : { s : ℕ | ∃ C : MonCircuit V s, IsSigma3Formula C ∧ Computes C f }.Nonempty) :
    LStar f ≤ LStar1 f := by
  obtain ⟨C, hsig, hcomp⟩ := Nat.sInf_mem hne
  exact Nat.sInf_le ⟨C, hsig.1, hcomp⟩

/-! ### Restriction, Cleaning, and Universal Gate Elimination -/

/-- Substitute a partial assignment `ρ : V → Option Bool` into a wire. -/
def restrictWire {V : Type*} {m : ℕ} (ρ : V → Option Bool) : Wire V m → Wire V m
  | Wire.const b => Wire.const b
  | Wire.var v => match ρ v with | some b => Wire.const b | none => Wire.var v
  | Wire.gate idx => Wire.gate idx

/-- Substitute a partial assignment `ρ` into an input assignment `x`. -/
def applyRestrict {V : Type*} (ρ : V → Option Bool) (x : V → Bool) : V → Bool :=
  fun v => match ρ v with | some b => b | none => x v

/-- Restrict circuit `C` under partial assignment `ρ` (preserving gate count `s`). -/
def restrictCircuit {V : Type*} {s : ℕ} (C : MonCircuit V s) (ρ : V → Option Bool) :
    MonCircuit V s where
  gates := fun i => { op := (C.gates i).op, inputs := (C.gates i).inputs.map (restrictWire ρ) }
  output := restrictWire ρ C.output

@[simp] lemma restrictCircuit_gates {V : Type*} {s : ℕ} (C : MonCircuit V s) (ρ : V → Option Bool)
    (i : Fin s) :
    (restrictCircuit C ρ).gates i =
      { op := (C.gates i).op, inputs := (C.gates i).inputs.map (restrictWire ρ) } := rfl

@[simp] lemma restrictCircuit_output {V : Type*} {s : ℕ} (C : MonCircuit V s) (ρ : V → Option Bool) :
    (restrictCircuit C ρ).output = restrictWire ρ C.output := rfl

lemma evalWire_restrict {V : Type*} {m : ℕ} (ρ : V → Option Bool) (x : V → Bool)
    (gval : Fin m → Bool) (w : Wire V m) :
    evalWire x gval (restrictWire ρ w) = evalWire (applyRestrict ρ x) gval w := by
  cases w with
  | const b => rfl
  | var v =>
    dsimp only [restrictWire, applyRestrict, evalWire]
    cases ρ v <;> rfl
  | gate idx => rfl

lemma evalGate_restrict {V : Type*} {s : ℕ} (C : MonCircuit V s) (ρ : V → Option Bool)
    (x : V → Bool) (i : Fin s) :
    evalGate (restrictCircuit C ρ) x i = evalGate C (applyRestrict ρ x) i := by
  induction n : i.val using Nat.strong_induction_on generalizing i with
  | _ n ih =>
    rw [evalGate_eq, evalGate_eq]
    simp only [restrictCircuit_gates]
    have hfun : ∀ w : Wire V i.val,
        evalWire x (fun j : Fin i.val =>
            evalGate (restrictCircuit C ρ) x ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩)
          (restrictWire ρ w) =
        evalWire (applyRestrict ρ x) (fun j : Fin i.val =>
            evalGate C (applyRestrict ρ x) ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩) w := by
      intro w
      rw [evalWire_restrict]
      cases w with
      | const _ => rfl
      | var _ => rfl
      | gate j =>
        exact ih j.val (n ▸ j.isLt) ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩ rfl
    cases (C.gates i).op <;> simp [List.any_map, List.all_map, Function.comp_def, hfun]

lemma evalCircuit_restrict {V : Type*} {s : ℕ} (C : MonCircuit V s) (ρ : V → Option Bool)
    (x : V → Bool) :
    evalCircuit (restrictCircuit C ρ) x = evalCircuit C (applyRestrict ρ x) := by
  unfold evalCircuit
  rw [restrictCircuit_output, evalWire_restrict]
  cases C.output with
  | const _ => rfl
  | var _ => rfl
  | gate j => exact evalGate_restrict C ρ x j

/-- Lift a wire from index bound `m` to any larger bound `n` (`m ≤ n`). -/
def liftWire {V : Type*} {m n : ℕ} (h : m ≤ n) : Wire V m → Wire V n
  | Wire.const b => Wire.const b
  | Wire.var v => Wire.var v
  | Wire.gate idx => Wire.gate ⟨idx.val, Nat.lt_of_lt_of_le idx.isLt h⟩

/-- Substitute each variable `v : V` by a depth-0 wire `proj v : Wire W 0` (either a variable in `W`
or a constant `Bool`), preserving gate count `s`. -/
def substWire {V W : Type*} {m : ℕ} (proj : V → Wire W 0) : Wire V m → Wire W m
  | Wire.const b => Wire.const b
  | Wire.var v => liftWire (Nat.zero_le m) (proj v)
  | Wire.gate idx => Wire.gate idx

def substVarsCircuit {V W : Type*} {s : ℕ} (proj : V → Wire W 0) (C : MonCircuit V s) :
    MonCircuit W s where
  gates := fun i => { op := (C.gates i).op, inputs := (C.gates i).inputs.map (substWire proj) }
  output := substWire proj C.output

@[simp] lemma substVarsCircuit_gates {V W : Type*} {s : ℕ} (proj : V → Wire W 0)
    (C : MonCircuit V s) (i : Fin s) :
    (substVarsCircuit proj C).gates i =
      { op := (C.gates i).op, inputs := (C.gates i).inputs.map (substWire proj) } := rfl

@[simp] lemma substVarsCircuit_output {V W : Type*} {s : ℕ} (proj : V → Wire W 0)
    (C : MonCircuit V s) :
    (substVarsCircuit proj C).output = substWire proj C.output := rfl

lemma evalWire_liftWire_zero {W : Type*} {m : ℕ} (y : W → Bool) (gval : Fin m → Bool)
    (w : Wire W 0) :
    evalWire y gval (liftWire (Nat.zero_le m) w) = evalWire y Fin.elim0 w := by
  cases w with
  | const _ => rfl
  | var _ => rfl
  | gate idx => exact Fin.elim0 idx

lemma evalGate_substVars {V W : Type*} {s : ℕ} (proj : V → Wire W 0) (C : MonCircuit V s)
    (y : W → Bool) (i : Fin s) :
    evalGate (substVarsCircuit proj C) y i =
      evalGate C (fun v => evalWire y Fin.elim0 (proj v)) i := by
  induction n : i.val using Nat.strong_induction_on generalizing i with
  | _ n ih =>
    rw [evalGate_eq, evalGate_eq]
    simp only [substVarsCircuit_gates]
    have hfun : ∀ w : Wire V i.val,
        evalWire y (fun j : Fin i.val =>
            evalGate (substVarsCircuit proj C) y ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩)
          (substWire proj w) =
        evalWire (fun v => evalWire y Fin.elim0 (proj v)) (fun j : Fin i.val =>
            evalGate C (fun v => evalWire y Fin.elim0 (proj v)) ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩) w := by
      intro w
      cases w with
      | const _ => rfl
      | var v => exact evalWire_liftWire_zero y _ (proj v)
      | gate j => exact ih j.val (n ▸ j.isLt) ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩ rfl
    cases (C.gates i).op <;> simp [List.any_map, List.all_map, Function.comp_def, hfun]

lemma evalCircuit_substVars {V W : Type*} {s : ℕ} (proj : V → Wire W 0) (C : MonCircuit V s)
    (y : W → Bool) :
    evalCircuit (substVarsCircuit proj C) y =
      evalCircuit C (fun v => evalWire y Fin.elim0 (proj v)) := by
  unfold evalCircuit
  rw [substVarsCircuit_output]
  cases C.output with
  | const _ => rfl
  | var v => exact evalWire_liftWire_zero y _ (proj v)
  | gate j => exact evalGate_substVars proj C y j

/-- Neutral constant for a gate operation: `false` for `or`, `true` for `and`. -/
def neutralConst : GateOp → Bool
  | GateOp.or => false
  | GateOp.and => true

/-- Absorbing constant for a gate operation: `true` for `or`, `false` for `and`. -/
def absorbConst : GateOp → Bool
  | GateOp.or => true
  | GateOp.and => false

/-- Deduplicate wires and drop neutral constants at every gate (same size `s`, identical semantics). -/
def cleanCircuit {V : Type*} {s : ℕ} (C : MonCircuit V s) : MonCircuit V s where
  gates := fun i =>
    let g := C.gates i
    { op := g.op
      inputs := g.inputs.dedup.filter fun w => decide (w ≠ Wire.const (neutralConst g.op)) }
  output := C.output

@[simp] lemma cleanCircuit_gates {V : Type*} {s : ℕ} (C : MonCircuit V s) (i : Fin s) :
    (cleanCircuit C).gates i =
      { op := (C.gates i).op
        inputs := (C.gates i).inputs.dedup.filter fun w =>
          decide (w ≠ Wire.const (neutralConst (C.gates i).op)) } := rfl

@[simp] lemma cleanCircuit_output {V : Type*} {s : ℕ} (C : MonCircuit V s) :
    (cleanCircuit C).output = C.output := rfl

lemma evalGate_clean {V : Type*} {s : ℕ} (C : MonCircuit V s) (x : V → Bool) (i : Fin s) :
    evalGate (cleanCircuit C) x i = evalGate C x i := by
  induction n : i.val using Nat.strong_induction_on generalizing i with
  | _ n ih =>
    rw [evalGate_eq, evalGate_eq]
    simp only [cleanCircuit_gates]
    have hwire : ∀ w : Wire V i.val,
        evalWire x (fun j : Fin i.val =>
            evalGate (cleanCircuit C) x ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩) w =
        evalWire x (fun j : Fin i.val =>
            evalGate C x ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩) w := by
      intro w
      cases w with
      | const _ => rfl
      | var _ => rfl
      | gate j => exact ih j.val (n ▸ j.isLt) ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩ rfl
    cases hop : (C.gates i).op
    · -- `or`: neutral is `false`
      apply Bool.eq_iff_iff.mpr
      simp only [List.any_eq_true, List.mem_filter, List.mem_dedup, neutralConst, hwire]
      constructor
      · rintro ⟨w, ⟨hw, _⟩, hval⟩; exact ⟨w, hw, hval⟩
      · rintro ⟨w, hw, hval⟩
        refine ⟨w, ⟨hw, decide_eq_true fun hEq => ?_⟩, hval⟩
        rw [hEq] at hval; simp [evalWire] at hval
    · -- `and`: neutral is `true`
      apply Bool.eq_iff_iff.mpr
      simp only [List.all_eq_true, List.mem_filter, List.mem_dedup, neutralConst, hwire]
      constructor
      · intro hall w hw
        by_cases hEq : w = Wire.const true
        · rw [hEq]; rfl
        · exact hall w ⟨hw, decide_eq_true hEq⟩
      · intro hall w hw
        exact hall w hw.1

lemma evalCircuit_clean {V : Type*} {s : ℕ} (C : MonCircuit V s) (x : V → Bool) :
    evalCircuit (cleanCircuit C) x = evalCircuit C x := by
  unfold evalCircuit
  rw [cleanCircuit_output]
  cases C.output with
  | const _ => rfl
  | var _ => rfl
  | gate j => exact evalGate_clean C x j

/-- Rewire a wire of bound `m` after deleting gate `k` (`k < m`), substituting `repl : Wire V k`
for gate `k` and shifting gate indices `> k` down by 1. -/
def elimWireGt {V : Type*} {k m : ℕ} (repl : Wire V k) (hkm : k < m) :
    Wire V m → Wire V (m - 1)
  | Wire.const b => Wire.const b
  | Wire.var v => Wire.var v
  | Wire.gate idx =>
    if hlt : idx.val < k then
      Wire.gate ⟨idx.val, by omega⟩
    else if heq : idx.val = k then
      liftWire (by omega) repl
    else
      Wire.gate ⟨idx.val - 1, by omega⟩

/-- Delete gate `i₀ : Fin (s + 1)` from `C : MonCircuit V (s + 1)`, replacing every wire pointing
to `i₀` by `repl : Wire V i₀.val`, yielding a circuit of size `s`. -/
def elimGate {V : Type*} {s : ℕ} (C : MonCircuit V (s + 1)) (i₀ : Fin (s + 1))
    (repl : Wire V i₀.val) : MonCircuit V s where
  gates := fun j =>
    if hlt : j.val < i₀.val then
      C.gates ⟨j.val, by omega⟩
    else
      let g := C.gates ⟨j.val + 1, by omega⟩
      { op := g.op
        inputs := g.inputs.map (elimWireGt repl (by omega : i₀.val < j.val + 1)) }
  output := elimWireGt repl i₀.isLt C.output

@[simp] lemma elimGate_gates {V : Type*} {s : ℕ} (C : MonCircuit V (s + 1)) (i₀ : Fin (s + 1))
    (repl : Wire V i₀.val) (j : Fin s) :
    (elimGate C i₀ repl).gates j =
      if hlt : j.val < i₀.val then
        C.gates ⟨j.val, by omega⟩
      else
        let g := C.gates ⟨j.val + 1, by omega⟩
        { op := g.op
          inputs := g.inputs.map (elimWireGt repl (by omega : i₀.val < j.val + 1)) } := rfl

@[simp] lemma elimGate_output {V : Type*} {s : ℕ} (C : MonCircuit V (s + 1)) (i₀ : Fin (s + 1))
    (repl : Wire V i₀.val) :
    (elimGate C i₀ repl).output = elimWireGt repl i₀.isLt C.output := rfl

/-- Index map `Fin s → Fin (s + 1)` skipping `i₀`: `j ↦ if j < i₀ then j else j + 1`. -/
def skipIdx {s : ℕ} (i₀ : Fin (s + 1)) (j : Fin s) : Fin (s + 1) :=
  if j.val < i₀.val then ⟨j.val, by omega⟩ else ⟨j.val + 1, by omega⟩

lemma evalWire_elimWireGt {V : Type*} {s : ℕ} (C : MonCircuit V (s + 1)) (i₀ : Fin (s + 1))
    (repl : Wire V i₀.val) (x : V → Bool)
    (hrepl : evalWire x (fun r : Fin i₀.val =>
        evalGate C x ⟨r.val, Nat.lt_trans r.isLt i₀.isLt⟩) repl = evalGate C x i₀)
    {m : ℕ} (hkm : i₀.val < m) (hm : m ≤ s + 1)
    (gval : Fin (m - 1) → Bool)
    (hgval : ∀ r : Fin (m - 1), gval r = evalGate C x (skipIdx i₀ ⟨r.val, by omega⟩))
    (w : Wire V m) :
    evalWire x gval (elimWireGt repl hkm w) =
    evalWire x (fun r : Fin m => evalGate C x ⟨r.val, Nat.lt_of_lt_of_le r.isLt hm⟩) w := by
  cases w with
  | const b => rfl
  | var v => rfl
  | gate idx =>
    unfold elimWireGt
    by_cases hlt : idx.val < i₀.val
    · simp only [hlt, ↓reduceDIte, evalWire]
      rw [hgval ⟨idx.val, by omega⟩]
      unfold skipIdx; simp [hlt]
    · by_cases heq : idx.val = i₀.val
      · simp only [hlt, ↓reduceDIte]
        simp only [heq, ↓reduceDIte]
        have hidx_eq : (⟨idx.val, Nat.lt_of_lt_of_le idx.isLt hm⟩ : Fin (s + 1)) = i₀ :=
          Fin.ext heq
        rw [evalWire, hidx_eq, ← hrepl]
        cases repl with
        | const b => rfl
        | var v => rfl
        | gate r =>
          simp only [liftWire, evalWire]
          rw [hgval ⟨r.val, by omega⟩]
          unfold skipIdx; simp [r.isLt]
      · simp only [hlt, heq, ↓reduceDIte, evalWire]
        rw [hgval ⟨idx.val - 1, by omega⟩]
        unfold skipIdx
        have hnot : ¬ (idx.val - 1 < i₀.val) := by omega
        simp only [hnot, ↓reduceIte]
        congr 1; exact Fin.ext (by dsimp; omega)

lemma evalGate_elimGate {V : Type*} {s : ℕ} (C : MonCircuit V (s + 1)) (i₀ : Fin (s + 1))
    (repl : Wire V i₀.val) (x : V → Bool)
    (hrepl : evalWire x (fun r : Fin i₀.val =>
        evalGate C x ⟨r.val, Nat.lt_trans r.isLt i₀.isLt⟩) repl = evalGate C x i₀) :
    ∀ j : Fin s, evalGate (elimGate C i₀ repl) x j = evalGate C x (skipIdx i₀ j) := by
  intro j
  induction n : j.val using Nat.strong_induction_on generalizing j with
  | _ n ih =>
    rw [evalGate_eq, evalGate_eq]
    simp only [elimGate_gates]
    by_cases hlt : j.val < i₀.val
    · have hskip : skipIdx i₀ j = ⟨j.val, by omega⟩ := by unfold skipIdx; simp [hlt]
      rw [hskip]
      simp only [hlt, ↓reduceDIte]
      have hwire : ∀ w : Wire V j.val,
          evalWire x (fun r : Fin j.val =>
              evalGate (elimGate C i₀ repl) x ⟨r.val, Nat.lt_trans r.isLt j.isLt⟩) w =
          evalWire x (fun r : Fin j.val =>
              evalGate C x ⟨r.val, Nat.lt_trans r.isLt (by omega)⟩) w := by
        intro w
        cases w with
        | const _ => rfl
        | var _ => rfl
        | gate r =>
          dsimp only [evalWire]
          rw [ih r.val (n ▸ r.isLt) ⟨r.val, Nat.lt_trans r.isLt j.isLt⟩ rfl]
          unfold skipIdx
          have hrlt : r.val < i₀.val := Nat.lt_trans r.isLt hlt
          simp [hrlt]
      have hfun := funext hwire
      cases (C.gates ⟨j.val, by omega⟩).op <;> simp only [hfun]
    · have hskip : skipIdx i₀ j = ⟨j.val + 1, by omega⟩ := by unfold skipIdx; simp [hlt]
      rw [hskip]
      simp only [hlt, ↓reduceDIte]
      have hwire : ∀ w : Wire V (j.val + 1),
          evalWire x (fun r : Fin j.val =>
              evalGate (elimGate C i₀ repl) x ⟨r.val, Nat.lt_trans r.isLt j.isLt⟩)
            (elimWireGt repl (by omega : i₀.val < j.val + 1) w) =
          evalWire x (fun r : Fin (j.val + 1) =>
              evalGate C x ⟨r.val, Nat.lt_trans r.isLt (by omega)⟩) w :=
        fun w => evalWire_elimWireGt (m := j.val + 1) C i₀ repl x hrepl (by omega) (by omega)
          (fun r : Fin j.val => evalGate (elimGate C i₀ repl) x ⟨r.val, Nat.lt_trans r.isLt j.isLt⟩)
          (fun r => ih r.val (n ▸ r.isLt) ⟨r.val, Nat.lt_trans r.isLt j.isLt⟩ rfl) w
      cases (C.gates ⟨j.val + 1, by omega⟩).op <;>
        simp [List.any_map, List.all_map, Function.comp_def, hwire]

lemma evalCircuit_elimGate {V : Type*} {s : ℕ} (C : MonCircuit V (s + 1)) (i₀ : Fin (s + 1))
    (repl : Wire V i₀.val) (x : V → Bool)
    (hrepl : evalWire x (fun r : Fin i₀.val =>
        evalGate C x ⟨r.val, Nat.lt_trans r.isLt i₀.isLt⟩) repl = evalGate C x i₀) :
    evalCircuit (elimGate C i₀ repl) x = evalCircuit C x := by
  unfold evalCircuit
  rw [elimGate_output]
  exact evalWire_elimWireGt C i₀ repl x hrepl i₀.isLt le_rfl
    (evalGate (elimGate C i₀ repl) x)
    (fun r => evalGate_elimGate C i₀ repl x hrepl r) C.output

/-- Special case: deleting the last gate `Fin.last s` when `C.output ≠ Wire.gate (Fin.last s)`
preserves `evalCircuit C x` regardless of the replacement wire! -/
lemma evalCircuit_dropLast {V : Type*} {s : ℕ} (C : MonCircuit V (s + 1))
    (hout : C.output ≠ Wire.gate (Fin.last s)) (x : V → Bool) :
    evalCircuit (elimGate C (Fin.last s) (Wire.const false)) x = evalCircuit C x := by
  have hgates : ∀ j : Fin s,
      evalGate (elimGate C (Fin.last s) (Wire.const false)) x j =
      evalGate C x j.castSucc := by
    intro j
    induction n : j.val using Nat.strong_induction_on generalizing j with
    | _ n ih =>
      have hjlt : j.val < (Fin.last s).val := j.isLt
      rw [evalGate_eq, evalGate_eq]
      simp only [elimGate_gates, hjlt, ↓reduceDIte]
      have hwire : ∀ w : Wire V j.val,
          evalWire x (fun r : Fin j.val =>
              evalGate (elimGate C (Fin.last s) (Wire.const false)) x
                ⟨r.val, Nat.lt_trans r.isLt j.isLt⟩) w =
          evalWire x (fun r : Fin j.val =>
              evalGate C x ⟨r.val, Nat.lt_trans r.isLt (Nat.lt_succ_of_lt j.isLt)⟩) w := by
        intro w
        cases w with
        | const _ => rfl
        | var _ => rfl
        | gate r =>
          exact ih r.val (n ▸ r.isLt) ⟨r.val, Nat.lt_trans r.isLt j.isLt⟩ rfl
      have hfun := funext hwire
      rw [hfun]
      rfl
  unfold evalCircuit
  rw [elimGate_output]
  cases hout_eq : C.output with
  | const b => rfl
  | var v => rfl
  | gate idx =>
    unfold elimWireGt
    have hlt_s : idx.val < (Fin.last s).val := by
      have hne : idx ≠ Fin.last s := fun h => hout (by rw [hout_eq, h])
      have hval : idx.val ≠ s := fun h => hne (Fin.ext h)
      simp only [Fin.last]
      omega
    simp only [hlt_s, ↓reduceDIte, evalWire]
    exact hgates ⟨idx.val, hlt_s⟩

/-- A Boolean function `f` is nontrivial (neither constant nor a single input variable). -/
def IsNontrivialFunc {V : Type*} (f : (V → Bool) → Bool) : Prop :=
  (∀ b : Bool, ∃ x : V → Bool, f x ≠ b) ∧
  (∀ v : V, ∃ x : V → Bool, f x ≠ x v)

/-- A simplified circuit: `s ≥ 1`, `output = Wire.gate (Fin.last _)`, and every gate has
duplicate-free inputs of length `≥ 2` containing NO constant wires. -/
def IsSimplified {V : Type*} {s : ℕ} (C : MonCircuit V s) : Prop :=
  (∃ h : 0 < s, C.output = Wire.gate ⟨s - 1, Nat.sub_lt h (by decide)⟩) ∧
  (∀ i : Fin s,
    (C.gates i).inputs.Nodup ∧
    2 ≤ (C.gates i).inputs.length ∧
    ∀ w ∈ (C.gates i).inputs, ∀ b : Bool, w ≠ Wire.const b)

/-- **Circuit Simplification Claim (`PROOF.md` Lemma 2):** Every monotone circuit of size `s`
computing a nontrivial function `f` can be simplified to a circuit of size `s' ≤ s` (`1 ≤ s'`)
with no constants, distinct wires per gate, fan-in `≥ 2` at every gate, and output at the last gate. -/
lemma simplify_circuit {V : Type*} {f : (V → Bool) → Bool} (hnt : IsNontrivialFunc f) :
    ∀ {s : ℕ} (C : MonCircuit V s), Computes C f →
      ∃ s' : ℕ, s' ≤ s ∧ ∃ C' : MonCircuit V s', Computes C' f ∧ IsSimplified C' := by
  intro s
  induction s using Nat.strong_induction_on with
  | _ s ih =>
    intro C hcomp
    -- Step 0: clean duplicate wires and neutral constants (preserves size `s` and semantics)
    let C1 := cleanCircuit C
    have hcomp1 : Computes C1 f := fun x => by rw [evalCircuit_clean, hcomp]
    have hnodup1 : ∀ i : Fin s, (C1.gates i).inputs.Nodup := fun i =>
      List.Nodup.filter _ (List.nodup_dedup _)
    have hno_neut : ∀ i : Fin s, Wire.const (neutralConst (C1.gates i).op) ∉ (C1.gates i).inputs := by
      intro i hmem
      dsimp only [C1, cleanCircuit] at hmem
      simp [List.mem_filter] at hmem
    -- Step 1: Cannot have `s = 0` because `f` is nontrivial
    cases s with
    | zero =>
      exfalso
      cases hout : C1.output with
      | const b =>
        obtain ⟨x, hx⟩ := hnt.1 b
        have := hcomp1 x; unfold evalCircuit at this; rw [hout] at this; exact hx this.symm
      | var v =>
        obtain ⟨x, hx⟩ := hnt.2 v
        have := hcomp1 x; unfold evalCircuit at this; rw [hout] at this; exact hx this.symm
      | gate idx => exact Fin.elim0 idx
    | succ s0 =>
      -- Step 2: Check if any gate has an absorbing constant wire
      by_cases habs : ∃ i₀ : Fin (s0 + 1), Wire.const (absorbConst (C1.gates i₀).op) ∈ (C1.gates i₀).inputs
      · rcases habs with ⟨i₀, hi₀⟩
        let C2 := elimGate C1 i₀ (Wire.const (absorbConst (C1.gates i₀).op))
        have hcomp2 : Computes C2 f := fun x => by
          rw [evalCircuit_elimGate C1 i₀ _ x, hcomp1]
          rw [evalGate_eq]
          cases hop : (C1.gates i₀).op
          · rw [hop] at hi₀; simp [absorbConst, evalWire] at hi₀ ⊢; exact ⟨Wire.const true, hi₀, rfl⟩
          · rw [hop] at hi₀; simp [absorbConst, evalWire] at hi₀ ⊢; exact ⟨Wire.const false, hi₀, rfl⟩
        obtain ⟨s', hs', C', hC', hsimp⟩ := ih s0 (Nat.lt_succ_self s0) C2 hcomp2
        exact ⟨s', Nat.le_succ_of_le hs', C', hC', hsimp⟩
      · push Not at habs
        -- Step 3: Check if any gate has fan-in `0` (`inputs = []`)
        by_cases hzero : ∃ i₀ : Fin (s0 + 1), (C1.gates i₀).inputs = []
        · rcases hzero with ⟨i₀, hi₀⟩
          let C2 := elimGate C1 i₀ (Wire.const (neutralConst (C1.gates i₀).op))
          have hcomp2 : Computes C2 f := fun x => by
            rw [evalCircuit_elimGate C1 i₀ _ x, hcomp1]
            rw [evalGate_eq, hi₀]
            cases (C1.gates i₀).op <;> rfl
          obtain ⟨s', hs', C', hC', hsimp⟩ := ih s0 (Nat.lt_succ_self s0) C2 hcomp2
          exact ⟨s', Nat.le_succ_of_le hs', C', hC', hsimp⟩
        · push Not at hzero
          -- Step 4: Check if any gate has fan-in `1` (`inputs = [w]`)
          by_cases hone : ∃ i₀ : Fin (s0 + 1), (C1.gates i₀).inputs.length = 1
          · rcases hone with ⟨i₀, hi₀⟩
            rcases List.length_eq_one_iff.mp hi₀ with ⟨w, hw⟩
            let C2 := elimGate C1 i₀ w
            have hcomp2 : Computes C2 f := fun x => by
              rw [evalCircuit_elimGate C1 i₀ w x, hcomp1]
              rw [evalGate_eq, hw]
              cases (C1.gates i₀).op <;> simp
            obtain ⟨s', hs', C', hC', hsimp⟩ := ih s0 (Nat.lt_succ_self s0) C2 hcomp2
            exact ⟨s', Nat.le_succ_of_le hs', C', hC', hsimp⟩
          · push Not at hone
            -- Step 5: Check if `C1.output = Wire.gate (Fin.last s0)`
            by_cases hout : C1.output = Wire.gate (Fin.last s0)
            · refine ⟨s0 + 1, le_rfl, C1, hcomp1, ⟨Nat.succ_pos s0, hout⟩, fun i => ?_⟩
              refine ⟨hnodup1 i, ?_, ?_⟩
              · have hne0 : (C1.gates i).inputs.length ≠ 0 := fun h =>
                  hzero i (List.eq_nil_of_length_eq_zero h)
                have hne1 : (C1.gates i).inputs.length ≠ 1 := hone i
                omega
              · intro w hw b hEq
                subst hEq
                cases hop : (C1.gates i).op <;> cases b
                · exact hno_neut i (by simpa [hop, neutralConst] using hw)
                · exact habs i (by simpa [hop, absorbConst] using hw)
                · exact habs i (by simpa [hop, absorbConst] using hw)
                · exact hno_neut i (by simpa [hop, neutralConst] using hw)
            · -- Drop unused last gate `Fin.last s0`
              let C2 := elimGate C1 (Fin.last s0) (Wire.const false)
              have hcomp2 : Computes C2 f := fun x => by
                rw [evalCircuit_dropLast C1 hout x, hcomp1]
              obtain ⟨s', hs', C', hC', hsimp⟩ := ih s0 (Nat.lt_succ_self s0) C2 hcomp2
              exact ⟨s', Nat.le_succ_of_le hs', C', hC', hsimp⟩

/-! ## §4. Lemma 2: Exact Unbounded Fan-In Circuit Size for Matchings `M_k` -/

/-- The `k`-matching function $f_{M_k}(x) = \bigvee_{i \in \mathrm{Fin}\, k} (x(i, 0) \land x(i, 1))$. -/
def matchingFunc (k : ℕ) : (Fin k × Bool → Bool) → Bool :=
  fun x => decide (∃ i : Fin k, x (i, false) = true ∧ x (i, true) = true)

lemma matchingFunc_eq_true_iff (k : ℕ) (x : Fin k × Bool → Bool) :
    matchingFunc k x = true ↔ ∃ i : Fin k, x (i, false) = true ∧ x (i, true) = true := by
  unfold matchingFunc; simp

/-- Helper: `matchingFunc k` is nontrivial for every `k ≥ 1`. -/
lemma matchingFunc_nontrivial {k : ℕ} (hk : 1 ≤ k) : IsNontrivialFunc (matchingFunc k) := by
  refine ⟨fun b => ?_, fun ⟨i, side⟩ => ?_⟩
  · cases b
    · refine ⟨fun _ => true, ?_⟩
      rw [ne_eq, Bool.not_eq_false, matchingFunc_eq_true_iff]
      exact ⟨⟨0, hk⟩, rfl, rfl⟩
    · refine ⟨fun _ => false, ?_⟩
      simp [matchingFunc_eq_true_iff]
  · -- Set `(i, side) = true` and all other variables `false`: `f(x) = false ≠ true = x (i, side)`
    refine ⟨fun p => decide (p = (i, side)), ?_⟩
    have hfx : matchingFunc k (fun p => decide (p = (i, side))) = false := by
      rw [Bool.eq_false_iff, ne_eq, matchingFunc_eq_true_iff]
      rintro ⟨j, h0, h1⟩
      simp only [decide_eq_true_eq, Prod.mk.injEq] at h0 h1
      cases side <;> simp_all
    simp [hfx]

/-- Upper bound for `k = 1`: 1 gate computes `f_{M_1}`. -/
lemma matchingFunc_one_upper : ∃ C : MonCircuit (Fin 1 × Bool) 1, Computes C (matchingFunc 1) := by
  refine ⟨{
    gates := fun _ => { op := GateOp.and, inputs := [Wire.var (0, false), Wire.var (0, true)] }
    output := Wire.gate 0
  }, fun x => ?_⟩
  dsimp only [evalCircuit, evalWire]
  rw [evalGate_eq]
  simp only [List.all_cons, List.all_nil, Bool.and_true, evalWire]
  apply Bool.eq_iff_iff.mpr
  rw [matchingFunc_eq_true_iff, Bool.and_eq_true]
  constructor
  · intro h; exact ⟨0, h⟩
  · rintro ⟨i, hi⟩; fin_cases i; exact hi

/-- Upper bound for `k ≥ 2`: `k + 1` gates (`k` AND gates + `1` top OR gate) compute `f_{M_k}`. -/
lemma matchingFunc_upper (k : ℕ) :
    ∃ C : MonCircuit (Fin k × Bool) (k + 1), Computes C (matchingFunc k) := by
  refine ⟨{
    gates := fun idx =>
      if h : idx.val < k then
        { op := GateOp.and
          inputs := [Wire.var (⟨idx.val, h⟩, false), Wire.var (⟨idx.val, h⟩, true)] }
      else
        { op := GateOp.or
          inputs := (List.finRange k).map fun i => Wire.gate ⟨i.val, by omega⟩ }
    output := Wire.gate (Fin.last k)
  }, fun x => ?_⟩
  dsimp only [evalCircuit, evalWire]
  rw [evalGate_eq]
  have hnot : ¬ ((Fin.last k).val < k) := by simp [Fin.last]
  simp only [hnot, ↓reduceDIte, List.any_map, Function.comp_def, evalWire]
  apply Bool.eq_iff_iff.mpr
  rw [matchingFunc_eq_true_iff, List.any_eq_true]
  constructor
  · rintro ⟨i, _, hi⟩
    rw [evalGate_eq] at hi
    simp only [i.isLt, ↓reduceDIte, List.all_cons, List.all_nil, Bool.and_true,
      Bool.and_eq_true, evalWire] at hi
    exact ⟨i, hi⟩
  · rintro ⟨i, hi⟩
    refine ⟨i, List.mem_finRange i, ?_⟩
    rw [evalGate_eq]
    simp only [i.isLt, ↓reduceDIte, List.all_cons, List.all_nil, Bool.and_true,
      Bool.and_eq_true, evalWire]
    exact hi

/-- Base case `k = 1`: every circuit computing `f_{M_1}` has size `≥ 1`. -/
lemma matchingFunc_one_lb {s : ℕ} (C : MonCircuit (Fin 1 × Bool) s)
    (hcomp : Computes C (matchingFunc 1)) : 1 ≤ s := by
  obtain ⟨s', hs', _, _, ⟨hpos, _⟩, _⟩ := simplify_circuit (matchingFunc_nontrivial le_rfl) C hcomp
  omega

/-- Base case `k = 2`: every circuit computing `f_{M_2}` has size `≥ 3` (`PROOF.md` Lemma 2). -/
lemma matchingFunc_two_lb {s : ℕ} (C : MonCircuit (Fin 2 × Bool) s)
    (hcomp : Computes C (matchingFunc 2)) : 3 ≤ s := by
  by_contra hlt
  push Not at hlt
  obtain ⟨s', hs', C', hcomp', ⟨hpos, hout⟩, hgates⟩ :=
    simplify_circuit (matchingFunc_nontrivial (by decide)) C hcomp
  have hs'_cases : s' = 1 ∨ s' = 2 := by omega
  -- Helper: a single gate (only variable inputs, fan-in ≥ 2) cannot compute `f_{M_2}`
  have hno_single : ∀ (op : GateOp) (vs : List (Fin 2 × Bool)),
      2 ≤ vs.length →
      (∀ x : Fin 2 × Bool → Bool,
        (match op with | GateOp.or => vs.any x | GateOp.and => vs.all x) = matchingFunc 2 x) →
      False := by
    intro op vs hlen heq
    cases op
    · -- `or` of `≥ 2` variables: set first variable `v` to `true` and all others to `false`
      rcases List.exists_mem_of_length_pos (by omega : 0 < vs.length) with ⟨v, hv⟩
      let x : Fin 2 × Bool → Bool := fun p => decide (p = v)
      have hlhs : vs.any x = true := List.any_eq_true.mpr ⟨v, hv, by simp [x]⟩
      have hrhs : matchingFunc 2 x = false := by
        rw [Bool.eq_false_iff, ne_eq, matchingFunc_eq_true_iff]
        rintro ⟨j, h0, h1⟩
        simp only [x, decide_eq_true_eq] at h0 h1
        have : (j, false) = (j, true) := h0.trans h1.symm
        simp at this
      have h := heq x
      simp only [hlhs, hrhs] at h
      cases h
    · -- `and` of `≥ 2` variables: pick any `v ∈ vs`; at least one of the two 1-pair inputs has `v = false`!
      rcases List.exists_mem_of_length_pos (by omega : 0 < vs.length) with ⟨⟨j, side⟩, hv⟩
      -- Pick the OTHER pair `j' ≠ j`: `x(p) = decide (p.1 = j')` satisfies `f_{M_2}(x) = true` and `x(j, side) = false`
      let j' : Fin 2 := if j = 0 then 1 else 0
      have hne : j ≠ j' := by fin_cases j <;> decide
      let x : Fin 2 × Bool → Bool := fun p => decide (p.1 = j')
      have hlhs : vs.all x = false := by
        rw [Bool.eq_false_iff, ne_eq, List.all_eq_true]
        intro hall
        have htrue := hall (j, side) hv
        simp only [x, decide_eq_true_eq] at htrue
        exact hne htrue
      have hrhs : matchingFunc 2 x = true :=
        (matchingFunc_eq_true_iff 2 x).mpr ⟨j', by simp [x], by simp [x]⟩
      have h := heq x
      simp only [hlhs, hrhs] at h
      cases h
  rcases hs'_cases with rfl | rfl
  · -- Case `s' = 1`: gate 0 can only read variables (no constants, no earlier gates)
    have h0 := hgates 0
    have hvars : ∀ w ∈ (C'.gates 0).inputs, ∃ v : Fin 2 × Bool, w = Wire.var v := by
      intro w hw
      cases w with
      | const b => exact (h0.2.2 _ hw b rfl).elim
      | var v => exact ⟨v, rfl⟩
      | gate idx => exact Fin.elim0 idx
    let vs : List (Fin 2 × Bool) := (C'.gates 0).inputs.filterMap fun w =>
      match w with | Wire.var v => some v | _ => none
    have hmap : vs.map Wire.var = (C'.gates 0).inputs := by
      dsimp only [vs]
      generalize (C'.gates 0).inputs = l at hvars ⊢
      induction l with
      | nil => rfl
      | cons hd tl ihL =>
        obtain ⟨v, rfl⟩ := hvars hd (List.mem_cons_self ..)
        rw [List.filterMap_cons]
        dsimp only
        rw [List.map_cons]
        congr 1
        exact ihL fun w hw => hvars w (List.mem_cons_of_mem _ hw)
    have hlen : 2 ≤ vs.length := by
      have : vs.length = (C'.gates 0).inputs.length := by
        rw [← hmap, List.length_map]
      omega
    refine hno_single (C'.gates 0).op vs hlen fun x => ?_
    have hcx := hcomp' x
    have hout0 : C'.output = Wire.gate 0 := hout
    unfold evalCircuit at hcx
    rw [hout0, evalWire, evalGate_eq] at hcx
    rw [← hmap] at hcx
    cases hop : (C'.gates 0).op <;> simp only [hop, List.any_map, List.all_map] at hcx ⊢ <;>
      exact hcx
  · -- Case `s' = 2`: gate 1 is output, gate 0 is the only earlier gate
    have h1 := hgates 1
    have hout1 : C'.output = Wire.gate 1 := hout
    -- Does gate 1 read a variable `w = Wire.var v`?
    by_cases hhas_var : ∃ v : Fin 2 × Bool, Wire.var v ∈ (C'.gates 1).inputs
    · rcases hhas_var with ⟨⟨j, side⟩, hv⟩
      cases hop : (C'.gates 1).op
      · -- `g₂` is an `or`-gate reading variable `(j, side)`: set `(j, side) = true`, rest `false`
        let x : Fin 2 × Bool → Bool := fun p => decide (p = (j, side))
        have hcx := hcomp' x
        unfold evalCircuit at hcx
        rw [hout1, evalWire, evalGate_eq, hop] at hcx
        dsimp only at hcx
        have hrhs : matchingFunc 2 x = false := by
          rw [Bool.eq_false_iff, ne_eq, matchingFunc_eq_true_iff]
          rintro ⟨j', h0, h1'⟩
          simp only [x, decide_eq_true_eq] at h0 h1'
          have : (j', false) = (j', true) := h0.trans h1'.symm
          simp at this
        rw [hrhs, Bool.eq_false_iff, ne_eq, List.any_eq_true] at hcx
        exact hcx ⟨Wire.var (j, side), hv, by simp [evalWire, x]⟩
      · -- `g₂` is an `and`-gate reading variable `(j, side)`: pick the OTHER pair `j' ≠ j`
        let j' : Fin 2 := if j = 0 then 1 else 0
        have hne : j ≠ j' := by fin_cases j <;> decide
        let x : Fin 2 × Bool → Bool := fun p => decide (p.1 = j')
        have hcx := hcomp' x
        unfold evalCircuit at hcx
        rw [hout1, evalWire, evalGate_eq, hop] at hcx
        dsimp only at hcx
        have hrhs : matchingFunc 2 x = true :=
          (matchingFunc_eq_true_iff 2 x).mpr ⟨j', by simp [x], by simp [x]⟩
        rw [hrhs, List.all_eq_true] at hcx
        have htrue := hcx (Wire.var (j, side)) hv
        simp only [evalWire, x, decide_eq_true_eq] at htrue
        exact hne htrue
    · -- Impossible! Gate 1 has `Nodup`, `length ≥ 2`, no constants, and ONLY 1 earlier gate (`Fin 1`)!
      push Not at hhas_var
      let g0Wire : Wire (Fin 2 × Bool) (1 : Fin 2).val := Wire.gate ⟨0, by decide⟩
      have hall_g0 : ∀ w ∈ (C'.gates 1).inputs, w = g0Wire := by
        intro w hw
        cases w with
        | const b => exact (h1.2.2 _ hw b rfl).elim
        | var v => exact (hhas_var v hw).elim
        | gate idx =>
          dsimp only [g0Wire]
          congr 1
          exact Fin.ext (by have := idx.isLt; omega)
      have hlen_le1 : (C'.gates 1).inputs.length ≤ 1 := by
        have hsub : (C'.gates 1).inputs.toFinset ⊆ {g0Wire} := by
          intro w hw
          simp only [List.mem_toFinset] at hw
          simp [hall_g0 w hw]
        have hcard := Finset.card_le_card hsub
        rw [List.toFinset_card_of_nodup h1.1, Finset.card_singleton] at hcard
        exact hcard
      have := h1.2.1
      omega

/-- **Lemma 2 (`PROOF.md` Lemma 2):** Exact gate count for `f_{M_k}`:
$C_*(f_{M_1}) = 1$ and $C_*(f_{M_k}) = k + 1$ for all $k \ge 2$. -/
theorem lemma2_matching_circuit_size (k : ℕ) (hk : 1 ≤ k) :
    CStar (matchingFunc k) = if k = 1 then 1 else k + 1 := by
  -- Lower bound by induction on `k ≥ 2`
  have hlb : ∀ m : ℕ, 2 ≤ m → ∀ {s : ℕ} (C : MonCircuit (Fin m × Bool) s),
      Computes C (matchingFunc m) → m + 1 ≤ s := by
    intro m
    induction m with
    | zero => intro h; omega
    | succ m' ih =>
      intro hm s C hcomp
      by_cases hm2 : m' + 1 = 2
      · have hm'1 : m' = 1 := by omega
        subst hm'1
        exact matchingFunc_two_lb C hcomp
      · have hm'_ge2 : 2 ≤ m' := by omega
        obtain ⟨s', hs', C', hcomp', ⟨hpos, _⟩, hgates⟩ :=
          simplify_circuit (matchingFunc_nontrivial (by omega)) C hcomp
        cases s' with
        | zero => omega
        | succ s0 =>
          -- Examine the first gate `g₀ = C'.gates 0`: all its inputs are variables, and fan-in ≥ 2!
          have h0 := hgates 0
          rcases List.exists_mem_of_length_pos (by omega : 0 < (C'.gates 0).inputs.length) with ⟨w0, hw0⟩
          have hv : ∃ (i0 : Fin (m' + 1)) (side : Bool), w0 = Wire.var (i0, side) := by
            cases w0 with
            | const b => exact (h0.2.2 _ hw0 b rfl).elim
            | var p => exact ⟨p.1, p.2, rfl⟩
            | gate idx => exact Fin.elim0 idx
          rcases hv with ⟨i0, side, rfl⟩
          -- Define restriction `ρ` killing pair `i0` and forcing gate 0 to a constant!
          let bKill : Bool := match (C'.gates 0).op with | GateOp.or => true | GateOp.and => false
          let ρ : Fin (m' + 1) × Bool → Option Bool := fun p =>
            if p.1 = i0 then
              if p.2 = side then some bKill else some false
            else none
          -- Under `ρ`, gate 0 evaluates to constant `bKill`!
          have hg0_const : ∀ x : Fin (m' + 1) × Bool → Bool,
              evalGate (restrictCircuit C' ρ) x 0 = bKill := by
            intro x
            rw [evalGate_eq]
            simp only [restrictCircuit_gates]
            have hmem : Wire.const bKill ∈ (C'.gates 0).inputs.map (restrictWire ρ) := by
              refine List.mem_map.mpr ⟨Wire.var (i0, side), hw0, ?_⟩
              simp [restrictWire, ρ]
            cases hop : (C'.gates 0).op
            · simp only [hop, bKill] at hmem ⊢
              exact List.any_eq_true.mpr ⟨Wire.const true, hmem, rfl⟩
            · simp only [hop, bKill] at hmem ⊢
              rw [Bool.eq_false_iff, ne_eq, List.all_eq_true]
              intro hall; have := hall (Wire.const false) hmem; cases this
          -- Eliminate gate 0 -> circuit `C_red` of size `s0` on `Fin (m' + 1) × Bool`
          let C_red : MonCircuit (Fin (m' + 1) × Bool) s0 :=
            elimGate (restrictCircuit C' ρ) 0 (Wire.const bKill)
          -- Map remaining `m'` pairs via `Fin.succAbove i0 : Fin m' → Fin (m' + 1)`
          -- Pull `C_red` back to `Fin m' × Bool` by collapsing `i0` to a constant (already fixed by `ρ`!)
          let toSmall : Fin (m' + 1) × Bool → Option (Fin m' × Bool) := fun ⟨j, s⟩ =>
            if hne : j = i0 then none
            else
              if hlt : j.val < i0.val then some (⟨j.val, by omega⟩, s)
              else some (⟨j.val - 1, by omega⟩, s)
          let projVar : Fin (m' + 1) × Bool → Wire (Fin m' × Bool) 0 := fun p =>
            match toSmall p with
            | some q => Wire.var q
            | none => Wire.const (if p.2 = side then bKill else false)
          let C_small : MonCircuit (Fin m' × Bool) s0 := substVarsCircuit projVar C_red
          -- Extend any `y : Fin m' × Bool → Bool` to `yExt : Fin (m' + 1) × Bool → Bool`
          let yExt (y : Fin m' × Bool → Bool) : Fin (m' + 1) × Bool → Bool := fun p =>
            match toSmall p with
            | some q => y q
            | none => if p.2 = side then bKill else false
          have heval_small : ∀ y : Fin m' × Bool → Bool,
              evalCircuit C_small y = evalCircuit C_red (yExt y) := by
            intro y
            rw [evalCircuit_substVars]
            congr 1
            funext p
            dsimp only [projVar, yExt]
            cases toSmall p <;> rfl
          have hcomp_small : Computes C_small (matchingFunc m') := by
            intro y
            rw [heval_small y]
            have hred : evalCircuit C_red (yExt y) = evalCircuit (restrictCircuit C' ρ) (yExt y) :=
              evalCircuit_elimGate (restrictCircuit C' ρ) 0 (Wire.const bKill) (yExt y)
                (by rw [hg0_const]; rfl)
            rw [hred, evalCircuit_restrict, hcomp']
            -- Show `matchingFunc (m' + 1) (applyRestrict ρ (yExt y)) = matchingFunc m' y`
            apply Bool.eq_iff_iff.mpr
            rw [matchingFunc_eq_true_iff, matchingFunc_eq_true_iff]
            constructor
            · rintro ⟨j, hj0, hj1⟩
              by_cases hjeq : j = i0
              · subst hjeq
                simp only [applyRestrict, ρ, ↓reduceIte] at hj0 hj1
                cases side <;> simp at hj0 hj1
              · have hts0 : toSmall (j, false) = some (⟨if j.val < i0.val then j.val else j.val - 1, by
                    split_ifs <;> omega⟩, false) := by
                  unfold toSmall
                  simp only [hjeq, ↓reduceDIte]
                  split_ifs <;> rfl
                have hts1 : toSmall (j, true) = some (⟨if j.val < i0.val then j.val else j.val - 1, by
                    split_ifs <;> omega⟩, true) := by
                  unfold toSmall
                  simp only [hjeq, ↓reduceDIte]
                  split_ifs <;> rfl
                simp only [applyRestrict, ρ, hjeq, ↓reduceIte, yExt, hts0, hts1] at hj0 hj1
                exact ⟨⟨if j.val < i0.val then j.val else j.val - 1, by split_ifs <;> omega⟩, hj0, hj1⟩
            · rintro ⟨r, hr0, hr1⟩
              let j : Fin (m' + 1) := i0.succAbove r
              have hne : j ≠ i0 := Fin.succAbove_ne i0 r
              have hts : ∀ s : Bool, toSmall (j, s) = some (r, s) := by
                intro s
                unfold toSmall
                simp only [hne, ↓reduceDIte]
                by_cases hlt : r.castSucc < i0
                · have hjval : j.val = r.val := by
                    dsimp [j]; rw [Fin.succAbove_of_castSucc_lt _ _ hlt]; rfl
                  have hjlt : j.val < i0.val := by rw [hjval]; exact hlt
                  simp only [hjlt, ↓reduceDIte, Option.some.injEq, Prod.mk.injEq, and_true]
                  exact Fin.ext hjval
                · have hge : i0 ≤ r.castSucc := le_of_not_gt hlt
                  have hjval : j.val = r.val + 1 := by
                    dsimp [j]; rw [Fin.succAbove_of_le_castSucc _ _ hge]; rfl
                  have hjnot : ¬ (j.val < i0.val) := by
                    have : i0.val ≤ r.val := hge
                    omega
                  simp only [hjnot, ↓reduceDIte, Option.some.injEq, Prod.mk.injEq, and_true]
                  exact Fin.ext (by dsimp; omega)
              refine ⟨j, ?_, ?_⟩
              · simp [applyRestrict, ρ, hne, yExt, hts false, hr0]
              · simp [applyRestrict, ρ, hne, yExt, hts true, hr1]
          have hih := ih hm'_ge2 C_small hcomp_small
          omega
  -- Combine upper and lower bounds for `k = 1` and `k ≥ 2`
  by_cases hk1 : k = 1
  · subst hk1
    simp only [↓reduceIte]
    apply le_antisymm
    · obtain ⟨C, hC⟩ := matchingFunc_one_upper
      exact Nat.sInf_le ⟨C, hC⟩
    · refine le_csInf ?_ ?_
      · obtain ⟨C, hC⟩ := matchingFunc_one_upper; exact ⟨1, C, hC⟩
      · rintro s ⟨C, hC⟩; exact matchingFunc_one_lb C hC
  · simp only [hk1, ↓reduceIte]
    have hk2 : 2 ≤ k := by omega
    apply le_antisymm
    · obtain ⟨C, hC⟩ := matchingFunc_upper k
      exact Nat.sInf_le ⟨C, hC⟩
    · refine le_csInf ?_ ?_
      · obtain ⟨C, hC⟩ := matchingFunc_upper k; exact ⟨k + 1, C, hC⟩
      · rintro s ⟨C, hC⟩; exact hlb k hk2 C hC

/-! ## §5. Explicit Single-Level $\Sigma_3$ Formula Upper Bound ($L_*^1(f_G) \le 2\tau(G) + 1$) -/

private lemma nodup_count_le_one {α : Type*} [DecidableEq α] {l : List α} (h : l.Nodup) (a : α) :
    l.count a ≤ 1 := by
  induction l with
  | nil => simp
  | cons hd tl ih =>
    rcases List.nodup_cons.mp h with ⟨hnot, htl⟩
    rw [List.count_cons]
    by_cases heq : hd = a
    · subst heq
      have h0 : tl.count hd = 0 := List.count_eq_zero.mpr hnot
      simp [h0]
    · have hne : (hd == a) = false := beq_false_of_ne heq
      simp [hne, ih htl]

/-- **Single-Level $\Sigma_3$ Formula Upper Bound (`SICOMP` 2006 eq. (1.2)):**
For every finite simple graph `G` with vertex cover `S`, the explicit $\Sigma_3$ formula
$\bigvee_{u \in S} (x_u \land \bigvee_{v \in N_G(u)} x_v)$ uses `2 |S| + 1` gates and has
fan-out `≤ 1` at every gate. Hence `L_*^1(f_G) ≤ 2 τ(G) + 1`. -/
lemma single_level_formula_upper {V : Type*} [Fintype V] (G : SimpleGraph V) :
    ∃ C : MonCircuit V (2 * vertexCoverNum G + 1), IsSigma3Formula C ∧ Computes C (quadFunc G) := by
  obtain ⟨S, hScov, hScard⟩ := vertexCoverNum_exists G
  let k := vertexCoverNum G
  have hcard : S.card = k := hScard
  let e : Fin k ≃ ↥S := (Fintype.equivFinOfCardEq (by rw [Fintype.card_coe]; exact hcard)).symm
  -- Gate layout (`2k + 1` gates):
  -- - `0 .. k-1`:     `g_j = ⋁_{v ∈ N_G(e j)} x_v` (level 0, OR)
  -- - `k .. 2k-1`:    `h_j = x_{e j} ∧ g_j`         (level 1, AND)
  -- - `2k`:           `out = ⋁_{j < k} h_j`         (level 2, OR)
  let C : MonCircuit V (2 * k + 1) :=
    { gates := fun idx =>
        if h1 : idx.val < k then
          let u : V := (e ⟨idx.val, h1⟩).val
          { op := GateOp.or
            inputs := (G.neighborFinset u).toList.map Wire.var }
        else if h2 : idx.val < 2 * k then
          let u : V := (e ⟨idx.val - k, by omega⟩).val
          { op := GateOp.and
            inputs := [Wire.var u, Wire.gate ⟨idx.val - k, by omega⟩] }
        else
          { op := GateOp.or
            inputs := (List.finRange k).map fun j => Wire.gate ⟨k + j.val, by omega⟩ }
      output := Wire.gate (Fin.last (2 * k)) }
  have hC_g0 : ∀ j : Fin k,
      C.gates ⟨j.val, by omega⟩ =
        { op := GateOp.or, inputs := (G.neighborFinset (e j).val).toList.map Wire.var } := by
    intro j
    dsimp only [C]
    simp only [j.isLt, ↓reduceDIte]
  have hC_g1 : ∀ j : Fin k,
      C.gates ⟨k + j.val, by omega⟩ =
        { op := GateOp.and, inputs := [Wire.var (e j).val, Wire.gate ⟨j.val, by dsimp; omega⟩] } := by
    intro j
    dsimp only [C]
    have hnot : ¬ (k + j.val < k) := by omega
    have hlt : k + j.val < 2 * k := by omega
    simp only [hnot, hlt, ↓reduceDIte]
    have hsub : (⟨k + j.val - k, by omega⟩ : Fin k) = j := Fin.ext (by dsimp; omega)
    have hsub' : (⟨k + j.val - k, by omega⟩ : Fin (k + j.val)) = ⟨j.val, by omega⟩ :=
      Fin.ext (by dsimp; omega)
    rw [hsub, hsub']
  have hC_g2 :
      C.gates (Fin.last (2 * k)) =
        { op := GateOp.or, inputs := (List.finRange k).map fun j => Wire.gate ⟨k + j.val, by simp [Fin.last]; omega⟩ } := by
    dsimp only [C]
    have hn1 : ¬ ((Fin.last (2 * k)).val < k) := by simp [Fin.last]; omega
    have hn2 : ¬ ((Fin.last (2 * k)).val < 2 * k) := by simp [Fin.last]
    simp only [hn1, hn2, ↓reduceDIte]
  have hC_out : C.output = Wire.gate (Fin.last (2 * k)) := rfl
  -- Helper: evaluate gates of `C`
  have hg0 : ∀ (x : V → Bool) (j : Fin k),
      evalGate C x ⟨j.val, by omega⟩ =
        decide (∃ v : V, G.Adj (e j).val v ∧ x v = true) := by
    intro x j
    rw [evalGate_eq, hC_g0 j]
    simp only [List.any_map, Function.comp_def, evalWire]
    apply Bool.eq_iff_iff.mpr
    simp only [List.any_eq_true, Finset.mem_toList, SimpleGraph.mem_neighborFinset, decide_eq_true_eq]
  have hg1 : ∀ (x : V → Bool) (j : Fin k),
      evalGate C x ⟨k + j.val, by omega⟩ =
        (x (e j).val && decide (∃ v : V, G.Adj (e j).val v ∧ x v = true)) := by
    intro x j
    rw [evalGate_eq, hC_g1 j]
    simp only [List.all_cons, List.all_nil, Bool.and_true, evalWire]
    congr 1
    exact hg0 x j
  -- 1. `Computes C (quadFunc G)`
  have hcomp : Computes C (quadFunc G) := by
    intro x
    unfold evalCircuit
    rw [hC_out, evalWire, evalGate_eq, hC_g2]
    simp only [List.any_map, Function.comp_def, evalWire]
    apply Bool.eq_iff_iff.mpr
    rw [quadFunc_eq_true_iff, List.any_eq_true]
    constructor
    · rintro ⟨j, _, hj⟩
      rw [hg1 x j, Bool.and_eq_true, decide_eq_true_eq] at hj
      rcases hj with ⟨hx1, v, hadj, hx2⟩
      exact ⟨(e j).val, v, hadj, hx1, hx2⟩
    · rintro ⟨u, v, hadj, hxu, hxv⟩
      rcases hScov u v hadj with hu | hv
      · refine ⟨e.symm ⟨u, hu⟩, List.mem_finRange _, ?_⟩
        rw [hg1 x (e.symm ⟨u, hu⟩)]
        simp only [Equiv.apply_symm_apply, Bool.and_eq_true, decide_eq_true_eq]
        exact ⟨hxu, v, hadj, hxv⟩
      · refine ⟨e.symm ⟨v, hv⟩, List.mem_finRange _, ?_⟩
        rw [hg1 x (e.symm ⟨v, hv⟩)]
        simp only [Equiv.apply_symm_apply, Bool.and_eq_true, decide_eq_true_eq]
        exact ⟨hxv, u, hadj.symm, hxu⟩
  -- 2. `IsFormula C`: every gate has fan-out `≤ 1`
  have hform : IsFormula C := by
    intro j
    unfold gateFanout
    by_cases hj1 : j.val < k
    · -- Gate `j < k` is read ONLY ONCE by gate `k + j`, and is NOT `output`
      have hout_ne : C.output ≠ Wire.gate j := by
        rw [hC_out]; intro h; injection h with hf
        have := congrArg Fin.val hf; simp [Fin.last] at this; omega
      simp only [hout_ne, ↓reduceIte, add_zero]
      let target : Fin (2 * k + 1) := ⟨k + j.val, by omega⟩
      have hother : ∀ i : Fin (2 * k + 1), i ≠ target →
          (if h : j.val < i.val then (C.gates i).inputs.count (Wire.gate ⟨j.val, h⟩) else 0) = 0 := by
        intro i hi
        split_ifs with hji
        · dsimp only [C]
          by_cases hi1 : i.val < k
          · simp only [hi1, ↓reduceDIte]
            exact List.count_eq_zero.mpr (by simp)
          · by_cases hi2 : i.val < 2 * k
            · simp only [hi1, hi2, ↓reduceDIte]
              have hne_sub : i.val - k ≠ j.val := by
                intro hEq; apply hi; exact Fin.ext (by dsimp [target]; omega)
              refine List.count_eq_zero.mpr ?_
              simp only [List.mem_cons, List.not_mem_nil, or_false, not_or]
              refine ⟨by simp, fun h => hne_sub ?_⟩
              injection h with hf; exact (congrArg Fin.val hf).symm
            · simp only [hi1, hi2, ↓reduceDIte]
              refine List.count_eq_zero.mpr ?_
              intro hmem
              rcases List.mem_map.mp hmem with ⟨r, _, hr⟩
              injection hr with hf
              have := congrArg Fin.val hf; dsimp at this; omega
        · rfl
      rw [Finset.sum_eq_single target (fun i _ hi => hother i hi) (fun h => (h (Finset.mem_univ _)).elim)]
      have hlt_t : j.val < target.val := by dsimp [target]; omega
      simp only [hlt_t, ↓reduceDIte]
      dsimp only [C, target]
      have hn1 : ¬ (k + j.val < k) := by omega
      have h2 : k + j.val < 2 * k := by omega
      simp only [hn1, h2, ↓reduceDIte]
      simp
    · by_cases hj2 : j.val < 2 * k
      · -- Gate `k ≤ j < 2k` is read ONLY ONCE by gate `2k`, and is NOT `output`
        have hout_ne : C.output ≠ Wire.gate j := by
          rw [hC_out]; intro h; injection h with hf
          have := congrArg Fin.val hf; simp [Fin.last] at this; omega
        simp only [hout_ne, ↓reduceIte, add_zero]
        let target : Fin (2 * k + 1) := Fin.last (2 * k)
        have hother : ∀ i : Fin (2 * k + 1), i ≠ target →
            (if h : j.val < i.val then (C.gates i).inputs.count (Wire.gate ⟨j.val, h⟩) else 0) = 0 := by
          intro i hi
          split_ifs with hji
          · dsimp only [C]
            have hi1 : ¬ (i.val < k) := by omega
            have hi2 : i.val < 2 * k := by
              have hne : i.val ≠ 2 * k := fun h => hi (Fin.ext h)
              omega
            simp only [hi1, hi2, ↓reduceDIte]
            refine List.count_eq_zero.mpr ?_
            simp only [List.mem_cons, List.not_mem_nil, or_false, not_or]
            refine ⟨by simp, fun h => ?_⟩
            injection h with hf
            have := congrArg Fin.val hf; dsimp at this; omega
          · rfl
        rw [Finset.sum_eq_single target (fun i _ hi => hother i hi) (fun h => (h (Finset.mem_univ _)).elim)]
        have hlt_t : j.val < target.val := by dsimp [target, Fin.last]; omega
        simp only [hlt_t, ↓reduceDIte]
        dsimp only [C, target]
        have hn1 : ¬ ((Fin.last (2 * k)).val < k) := by simp [Fin.last]; omega
        have hn2 : ¬ ((Fin.last (2 * k)).val < 2 * k) := by simp [Fin.last]
        simp only [hn1, hn2, ↓reduceDIte]
        have hnodup : ((List.finRange k).map fun r : Fin k =>
            (Wire.gate ⟨k + r.val, by omega⟩ : Wire V (Fin.last (2 * k)).val)).Nodup := by
          refine List.Nodup.map ?_ (List.nodup_finRange k)
          intro a b h
          injection h with hf
          have := congrArg Fin.val hf; dsimp at this
          exact Fin.ext (by omega)
        exact nodup_count_le_one hnodup _
      · -- Gate `j = 2k = output`: read by NO later gate, read ONCE by `output`
        have hzero : ∀ i : Fin (2 * k + 1),
            (if h : j.val < i.val then (C.gates i).inputs.count (Wire.gate ⟨j.val, h⟩) else 0) = 0 := by
          intro i
          have hnot : ¬ (j.val < i.val) := by omega
          simp [hnot]
        rw [Finset.sum_eq_zero fun i _ => hzero i, zero_add]
        split_ifs <;> omega
  -- 3. `IsSigma3Formula C`
  have hsig : IsSigma3Formula C := by
    refine ⟨hform, fun i => if i.val < k then 0 else if i.val < 2 * k then 1 else 2, fun i => ?_⟩
    refine ⟨fun hl0 => ?_, fun hl1 => ?_, fun hl2 => ?_⟩
    · have hi1 : i.val < k := by
        by_contra hn
        dsimp only at hl0
        simp only [hn, ↓reduceIte] at hl0
        split_ifs at hl0 <;> simp at hl0
      refine ⟨?_, fun w hw => ?_⟩
      · simp [C, hi1]
      · simp only [C, hi1, ↓reduceDIte] at hw
        rcases List.mem_map.mp hw with ⟨v, _, rfl⟩
        trivial
    · have hi1 : ¬ (i.val < k) := by intro h; dsimp only at hl1; simp [h] at hl1
      have hi2 : i.val < 2 * k := by by_contra hn; dsimp only at hl1; simp [hi1, hn] at hl1
      refine ⟨?_, fun w hw => ?_⟩
      · simp [C, hi1, hi2]
      · simp only [C, hi1, hi2, ↓reduceDIte, List.mem_cons, List.not_mem_nil, or_false] at hw
        rcases hw with rfl | rfl
        · trivial
        · have : i.val - k < k := by omega
          dsimp only; simp [this]
    · have hi1 : ¬ (i.val < k) := by intro h; dsimp only at hl2; simp [h] at hl2
      have hi2 : ¬ (i.val < 2 * k) := by intro h; dsimp only at hl2; simp [hi1, h] at hl2
      refine ⟨?_, fun w hw => ?_⟩
      · simp [C, hi1, hi2]
      · simp only [C, hi1, hi2, ↓reduceDIte] at hw
        rcases List.mem_map.mp hw with ⟨r, _, rfl⟩
        right
        have hn1 : ¬ (k + r.val < k) := by omega
        have h2 : k + r.val < 2 * k := by omega
        dsimp only; simp [hn1, h2]
  exact ⟨C, hsig, hcomp⟩

lemma LStar1_quadFunc_le {V : Type*} [Fintype V] (G : SimpleGraph V) :
    LStar1 (quadFunc G) ≤ 2 * vertexCoverNum G + 1 := by
  obtain ⟨C, hsig, hcomp⟩ := single_level_formula_upper G
  exact Nat.sInf_le ⟨C, hsig, hcomp⟩

/-! ## §6. Theorem 3 (Main Theorem) & Corollary 4 (Single-Level Gap) -/

/-- Monotone projection from `f_G` to `f_{M_m}` for any induced matching `M` of cardinality `m`:
setting variables outside `V(M)` to `0` preserves circuit size, so `C_*(f_{M_m}) ≤ C_*(f_G)`. -/
lemma CStar_matching_le_quadFunc {V : Type*} [Fintype V] (G : SimpleGraph V)
    {M : Finset (Sym2 V)} (hM : IsInducedMatching G M) :
    CStar (matchingFunc M.card) ≤ CStar (quadFunc G) := by
  -- Extract ordered endpoints `(u_i, v_i)` for each edge in `M`
  let m := M.card
  let eM : Fin m ≃ ↥M := (Fintype.equivFinOfCardEq (by rw [Fintype.card_coe])).symm
  have hends : ∀ i : Fin m, ∃ u v : V, s(u, v) = (eM i).val ∧ G.Adj u v := by
    intro i
    have hedge : (eM i).val ∈ G.edgeFinset := hM.1 _ (eM i).property
    refine Sym2.ind
      (fun u v => fun (hedge' : s(u, v) ∈ G.edgeFinset) =>
        ⟨u, v, rfl, (SimpleGraph.mem_edgeFinset).mp hedge'⟩)
      (eM i).val hedge
  choose uOf vOf hEdgeEq hAdjOf using hends
  let emb : Fin m × Bool → V := fun ⟨i, b⟩ => if b then vOf i else uOf i
  have hemb_inj : Function.Injective emb := by
    rintro ⟨i1, b1⟩ ⟨i2, b2⟩ heq
    have hmem1 : emb (i1, b1) ∈ (eM i1).val := by
      rw [← hEdgeEq i1]; cases b1 <;> simp [emb]
    have hmem2 : emb (i2, b2) ∈ (eM i2).val := by
      rw [← hEdgeEq i2]; cases b2 <;> simp [emb]
    have hi : i1 = i2 := by
      by_contra hne
      have he_ne : (eM i1).val ≠ (eM i2).val := fun h => hne (eM.injective (Subtype.ext h))
      exact hM.2.1 _ (eM i1).property _ (eM i2).property he_ne (emb (i1, b1)) hmem1 (heq ▸ hmem2)
    subst hi
    have hne_uv : uOf i1 ≠ vOf i1 := (hAdjOf i1).ne
    cases b1 <;> cases b2 <;> simp [emb] at heq ⊢
    · exact (hne_uv heq).elim
    · exact (hne_uv heq.symm).elim
  -- Every circuit `C` computing `quadFunc G` yields a circuit of the same size computing `matchingFunc m`
  have hne_G : { s : ℕ | ∃ C : MonCircuit V s, Computes C (quadFunc G) }.Nonempty := by
    obtain ⟨C, _, hcomp⟩ := single_level_formula_upper G
    exact ⟨_, C, hcomp⟩
  refine le_csInf hne_G ?_
  rintro s ⟨C, hcomp⟩
  -- For each `v : V`, either `v = emb p` for a unique `p : Fin m × Bool`, or `v ∉ range emb` (fix to `false`)
  let proj : V → Wire (Fin m × Bool) 0 := fun v =>
    if h : ∃ p : Fin m × Bool, emb p = v then Wire.var (Classical.choose h) else Wire.const false
  let C' : MonCircuit (Fin m × Bool) s := substVarsCircuit proj C
  let extX (x : Fin m × Bool → Bool) : V → Bool := fun v =>
    if h : ∃ p : Fin m × Bool, emb p = v then x (Classical.choose h) else false
  have heval_C' : ∀ x : Fin m × Bool → Bool, evalCircuit C' x = evalCircuit C (extX x) := by
    intro x
    rw [evalCircuit_substVars]
    congr 1
    funext v
    dsimp only [proj, extX]
    split_ifs <;> rfl
  have hcomp' : Computes C' (matchingFunc m) := by
    intro x
    rw [heval_C' x, hcomp]
    apply Bool.eq_iff_iff.mpr
    rw [quadFunc_eq_true_iff, matchingFunc_eq_true_iff]
    have hext_emb : ∀ p : Fin m × Bool, extX x (emb p) = x p := by
      intro p
      have hex : ∃ q, emb q = emb p := ⟨p, rfl⟩
      dsimp only [extX]
      simp only [hex, ↓reduceDIte]
      exact congrArg x (hemb_inj (Classical.choose_spec hex))
    constructor
    · rintro ⟨a, b, hab, ha, hb⟩
      have ha_ex : ∃ p, emb p = a := by
        by_contra hn; dsimp only [extX] at ha; simp only [hn, ↓reduceDIte] at ha; cases ha
      have hb_ex : ∃ q, emb q = b := by
        by_contra hn; dsimp only [extX] at hb; simp only [hn, ↓reduceDIte] at hb; cases hb
      rcases ha_ex with ⟨⟨pi, pb⟩, rfl⟩
      rcases hb_ex with ⟨⟨qi, qb⟩, rfl⟩
      rw [hext_emb (pi, pb)] at ha
      rw [hext_emb (qi, qb)] at hb
      -- Both `emb (pi, pb)` and `emb (qi, qb)` lie in `matchingVerts M`, so by inducedness `s(emb _, emb _) ∈ M`!
      have hpM : emb (pi, pb) ∈ matchingVerts M := by
        refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, (eM pi).val, (eM pi).property, ?_⟩
        rw [← hEdgeEq pi]; cases pb <;> simp [emb]
      have hqM : emb (qi, qb) ∈ matchingVerts M := by
        refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, (eM qi).val, (eM qi).property, ?_⟩
        rw [← hEdgeEq qi]; cases qb <;> simp [emb]
      have hedgeM : s(emb (pi, pb), emb (qi, qb)) ∈ M := hM.2.2 _ _ hab hpM hqM
      -- Since `emb (pi, pb) ∈ s(emb _, emb _) ∈ M` and `∈ (eM pi).val ∈ M`, disjointness forces equality!
      have heq_edge : s(emb (pi, pb), emb (qi, qb)) = (eM pi).val := by
        by_contra hne
        have hp1 : emb (pi, pb) ∈ (eM pi).val := by rw [← hEdgeEq pi]; cases pb <;> simp [emb]
        exact hM.2.1 _ hedgeM _ (eM pi).property hne (emb (pi, pb)) (Sym2.mem_iff.mpr (Or.inl rfl)) hp1
      have hq_in : emb (qi, qb) ∈ (eM pi).val := heq_edge ▸ Sym2.mem_iff.mpr (Or.inr rfl)
      have hq_eq : pi = qi := by
        by_contra hne
        have he_ne : (eM pi).val ≠ (eM qi).val := fun h => hne (eM.injective (Subtype.ext h))
        have hq2 : emb (qi, qb) ∈ (eM qi).val := by rw [← hEdgeEq qi]; cases qb <;> simp [emb]
        exact hM.2.1 _ (eM pi).property _ (eM qi).property he_ne (emb (qi, qb)) hq_in hq2
      subst hq_eq
      have hb_ne : pb ≠ qb := by
        intro hEq
        subst hEq
        exact G.loopless.irrefl _ hab
      refine ⟨pi, ?_, ?_⟩
      · cases pb <;> cases qb
        · exact (hb_ne rfl).elim
        · exact ha
        · exact hb
        · exact (hb_ne rfl).elim
      · cases pb <;> cases qb
        · exact (hb_ne rfl).elim
        · exact hb
        · exact ha
        · exact (hb_ne rfl).elim
    · rintro ⟨i, hi0, hi1⟩
      refine ⟨emb (i, false), emb (i, true), ?_, ?_, ?_⟩
      · exact hAdjOf i
      · exact (hext_emb (i, false)).trans hi0
      · exact (hext_emb (i, true)).trans hi1
  exact Nat.sInf_le ⟨C', hcomp'⟩

/-- **Theorem 3 (`PROOF.md` Theorem 3):** Unconditional lower bounds for every finite simple graph
`G` with `|E(G)| ≥ 1` and maximum degree `d = maxDegree G ≥ 1`:
1. `L_*(f_G) ≥ C_*(f_G) ≥ max(1, τ(G)/(2d)) ≥ max(1, |E(G)|/(2d²))`;
2. `C_*(f_G) ≥ (1 / √2) √(τ(G)/d) ≥ (1 / √2) (√|E(G)| / d)` unconditionally;
3. Whenever `τ(G) > 2d` (resp. `|E(G)| > 2d²`), strictly `C_*(f_G) > √(τ(G)/d)`
   (resp. `C_*(f_G) > √|E(G)| / d`). -/
theorem theorem3_unbounded_quadratic_lb {V : Type*} [Fintype V] (G : SimpleGraph V)
    (hE : G.edgeFinset.Nonempty) :
    let d : ℝ := maxDegree G
    let tau : ℝ := vertexCoverNum G
    let eCard : ℝ := G.edgeFinset.card
    (CStar (quadFunc G) : ℝ) ≤ (LStar (quadFunc G) : ℝ) ∧
    max (1 : ℝ) (tau / (2 * d)) ≤ (CStar (quadFunc G) : ℝ) ∧
    max (1 : ℝ) (eCard / (2 * d ^ 2)) ≤ max (1 : ℝ) (tau / (2 * d)) ∧
    (1 / Real.sqrt 2) * Real.sqrt (tau / d) ≤ (CStar (quadFunc G) : ℝ) ∧
    (1 / Real.sqrt 2) * (Real.sqrt eCard / d) ≤ (1 / Real.sqrt 2) * Real.sqrt (tau / d) ∧
    (2 * maxDegree G < vertexCoverNum G → Real.sqrt (tau / d) < (CStar (quadFunc G) : ℝ)) ∧
    (2 * (maxDegree G) ^ 2 < G.edgeFinset.card → Real.sqrt eCard / d < (CStar (quadFunc G) : ℝ)) := by
  intro d tau eCard
  obtain ⟨hd, htau_le, hedge_le, _, hreal0, hreal1⟩ := lemma1_induced_matching_bound G hE
  obtain ⟨M, hM, hMcard⟩ := inducedMatchingNum_exists G
  have hm_pos : 1 ≤ inducedMatchingNum G := inducedMatchingNum_pos_of_edgeFinset_nonempty G hE
  have hC_ge_Mm : CStar (matchingFunc (inducedMatchingNum G)) ≤ CStar (quadFunc G) := by
    rw [← hMcard]; exact CStar_matching_le_quadFunc G hM
  rw [lemma2_matching_circuit_size (inducedMatchingNum G) hm_pos] at hC_ge_Mm
  have hL_ge_C : CStar (quadFunc G) ≤ LStar (quadFunc G) := by
    apply CStar_le_LStar
    obtain ⟨C, hsig, hcomp⟩ := single_level_formula_upper G
    exact ⟨_, C, hsig.1, hcomp⟩
  have hd_pos : (0 : ℝ) < d := by dsimp only [d]; exact_mod_cast (by omega : 0 < maxDegree G)
  have hC_ge1 : (1 : ℝ) ≤ (CStar (quadFunc G) : ℝ) := by
    have hnat : 1 ≤ CStar (quadFunc G) := by
      split_ifs at hC_ge_Mm <;> omega
    exact_mod_cast hnat
  have hC_ge_tau : tau / (2 * d) ≤ (CStar (quadFunc G) : ℝ) := by
    by_cases hm1 : inducedMatchingNum G = 1
    · have hle1 : tau / (2 * d) ≤ 1 := by
        simpa [hm1, d, tau] using hreal1
      exact le_trans hle1 hC_ge1
    · simp only [hm1, ↓reduceIte] at hC_ge_Mm
      have hcast : (inducedMatchingNum G : ℝ) + 1 ≤ (CStar (quadFunc G) : ℝ) := by
        exact_mod_cast hC_ge_Mm
      linarith
  have hmax_le : max (1 : ℝ) (tau / (2 * d)) ≤ (CStar (quadFunc G) : ℝ) :=
    max_le hC_ge1 hC_ge_tau
  have hmax_mono : max (1 : ℝ) (eCard / (2 * d ^ 2)) ≤ max (1 : ℝ) (tau / (2 * d)) :=
    max_le_max_left 1 hreal0
  -- Strict `u / 2 + 1 > √u` when `u > 2` (and `1 ≥ √u / √2` when `u ≤ 2`)
  have hstrict_tau : 2 * maxDegree G < vertexCoverNum G → Real.sqrt (tau / d) < (CStar (quadFunc G) : ℝ) := by
    intro hgt
    have hm2 : 2 ≤ inducedMatchingNum G := by
      by_contra hlt
      have hm1 : inducedMatchingNum G = 1 := by omega
      rw [hm1, mul_one] at htau_le
      omega
    have hm_ne1 : inducedMatchingNum G ≠ 1 := by omega
    simp only [hm_ne1, ↓reduceIte] at hC_ge_Mm
    have hC_ge_plus : tau / (2 * d) + 1 ≤ (CStar (quadFunc G) : ℝ) := by
      have hcast : (inducedMatchingNum G : ℝ) + 1 ≤ (CStar (quadFunc G) : ℝ) := by
        exact_mod_cast hC_ge_Mm
      linarith
    set u : ℝ := tau / d
    have hu_nn : 0 ≤ u := by positivity
    have hlt_sq : (Real.sqrt u) ^ 2 < (u / 2 + 1) ^ 2 := by
      rw [Real.sq_sqrt hu_nn]
      nlinarith
    have hsqrt_lt : Real.sqrt u < u / 2 + 1 := by
      nlinarith [Real.sqrt_nonneg u, sq_nonneg (u / 2 + 1 - Real.sqrt u)]
    have hu2 : u / 2 = tau / (2 * d) := by dsimp [u]; ring
    linarith
  have hsqrt_tau : (1 / Real.sqrt 2) * Real.sqrt (tau / d) ≤ (CStar (quadFunc G) : ℝ) := by
    by_cases hgt : 2 * maxDegree G < vertexCoverNum G
    · have hs := hstrict_tau hgt
      have hle1 : (1 / Real.sqrt 2 : ℝ) ≤ 1 := by
        rw [div_le_one (Real.sqrt_pos.mpr (by norm_num))]
        have : (1 : ℝ) ^ 2 ≤ (Real.sqrt 2) ^ 2 := by rw [Real.sq_sqrt (by norm_num)]; norm_num
        nlinarith [Real.sqrt_nonneg 2]
      have hmul : (1 / Real.sqrt 2) * Real.sqrt (tau / d) ≤ 1 * Real.sqrt (tau / d) :=
        mul_le_mul_of_nonneg_right hle1 (Real.sqrt_nonneg _)
      linarith
    · push Not at hgt
      have hu_le2 : tau / d ≤ 2 := by
        rw [div_le_iff₀ hd_pos]
        have hcast : (vertexCoverNum G : ℝ) ≤ (2 * maxDegree G : ℕ) := by exact_mod_cast hgt
        push_cast at hcast
        linarith
      have hsq : Real.sqrt (tau / d) ≤ Real.sqrt 2 := Real.sqrt_le_sqrt hu_le2
      have hdiv : (1 / Real.sqrt 2) * Real.sqrt (tau / d) ≤ 1 := by
        have hpos2 : (0 : ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
        rw [one_div, inv_mul_le_iff₀ hpos2, mul_one]
        exact hsq
      exact le_trans hdiv hC_ge1
  have hsqrt_edge_le : Real.sqrt eCard / d ≤ Real.sqrt (tau / d) := by
    have h1 : Real.sqrt eCard / d = Real.sqrt (eCard / d ^ 2) := by
      rw [Real.sqrt_div (by positivity), Real.sqrt_sq (le_of_lt hd_pos)]
    rw [h1]
    apply Real.sqrt_le_sqrt
    have hcast : eCard ≤ d * tau := by
      dsimp only [eCard, d, tau]
      exact_mod_cast card_edgeFinset_le_maxDegree_mul_tau G
    rw [div_le_div_iff₀ (by positivity) hd_pos]
    nlinarith
  have hsqrt_edge_mul : (1 / Real.sqrt 2) * (Real.sqrt eCard / d) ≤
      (1 / Real.sqrt 2) * Real.sqrt (tau / d) :=
    mul_le_mul_of_nonneg_left hsqrt_edge_le (by positivity)
  have hstrict_edge : 2 * (maxDegree G) ^ 2 < G.edgeFinset.card →
      Real.sqrt eCard / d < (CStar (quadFunc G) : ℝ) := by
    intro hgt
    have htau_gt : 2 * maxDegree G < vertexCoverNum G := by
      have hle := card_edgeFinset_le_maxDegree_mul_tau G
      nlinarith
    exact lt_of_le_of_lt hsqrt_edge_le (hstrict_tau htau_gt)
  exact ⟨by exact_mod_cast hL_ge_C, hmax_le, hmax_mono, hsqrt_tau, hsqrt_edge_mul,
    hstrict_tau, hstrict_edge⟩

/-- **Corollary 4 (`PROOF.md` Corollary 4):** For every finite simple graph `G` with `|E(G)| ≥ 1`
and maximum degree `d = maxDegree G ≥ 1`:
$$L_*^1(f_G) \le 2\tau(G) + 1 \qquad\text{and}\qquad \frac{L_*^1(f_G)}{L_*(f_G)} \le 4d + 1.$$ -/
theorem corollary4_single_level_ratio {V : Type*} [Fintype V] (G : SimpleGraph V)
    (hE : G.edgeFinset.Nonempty) :
    LStar1 (quadFunc G) ≤ 2 * vertexCoverNum G + 1 ∧
    (LStar1 (quadFunc G) : ℝ) / (LStar (quadFunc G) : ℝ) ≤ 4 * (maxDegree G : ℝ) + 1 := by
  have hup := LStar1_quadFunc_le G
  refine ⟨hup, ?_⟩
  obtain ⟨hL_ge_C, hmax_le, _, _, _, _, _⟩ := theorem3_unbounded_quadratic_lb G hE
  have hd : 1 ≤ maxDegree G := maxDegree_pos_of_edgeFinset_nonempty G hE
  have hd_pos : (0 : ℝ) < (maxDegree G : ℝ) := by exact_mod_cast hd
  have hL_ge1 : (1 : ℝ) ≤ (LStar (quadFunc G) : ℝ) :=
    le_trans (le_max_left _ _) (le_trans hmax_le hL_ge_C)
  have hL_ge_tau : (vertexCoverNum G : ℝ) / (2 * (maxDegree G : ℝ)) ≤ (LStar (quadFunc G) : ℝ) :=
    le_trans (le_max_right _ _) (le_trans hmax_le hL_ge_C)
  have hL_pos : (0 : ℝ) < (LStar (quadFunc G) : ℝ) := by linarith
  have hup_r : (LStar1 (quadFunc G) : ℝ) ≤ 2 * (vertexCoverNum G : ℝ) + 1 := by
    exact_mod_cast hup
  rw [div_le_iff₀ hL_pos]
  by_cases hcase : (vertexCoverNum G : ℝ) ≤ 2 * (maxDegree G : ℝ)
  · nlinarith
  · push Not at hcase
    have hmul : (vertexCoverNum G : ℝ) ≤ 2 * (maxDegree G : ℝ) * (LStar (quadFunc G) : ℝ) := by
      rw [div_le_iff₀ (by positivity)] at hL_ge_tau
      linarith
    nlinarith

/-! ## §7. Exact Negations of Problem 8.1 (`SICOMP` 2006) & Problem 21 (`TR05-021`) -/

/-- **Negative Resolution of Jukna Problem 8.1 (`SICOMP` 2006 §8, p. 17):**
No sequence of nonempty finite simple graphs `(G_k)` can satisfy either:
1. $L_*(f_{G_k}) = o(\tau(G_k)/\Delta(G_k))$, or
2. $C_*(f_{G_k}) = o(\sqrt{\tau(G_k)/\Delta(G_k)})$! -/
theorem refutation_problem8_1 :
    (¬ ∃ (V : ℕ → Type) (_ : ∀ k, Fintype (V k)) (G : ∀ k, SimpleGraph (V k)),
        (∀ k, (G k).edgeFinset.Nonempty) ∧
        ∀ ε : ℝ, 0 < ε → ∃ k : ℕ,
          (LStar (quadFunc (G k)) : ℝ) <
            ε * ((vertexCoverNum (G k) : ℝ) / (maxDegree (G k) : ℝ))) ∧
    (¬ ∃ (V : ℕ → Type) (_ : ∀ k, Fintype (V k)) (G : ∀ k, SimpleGraph (V k)),
        (∀ k, (G k).edgeFinset.Nonempty) ∧
        ∀ ε : ℝ, 0 < ε → ∃ k : ℕ,
          (CStar (quadFunc (G k)) : ℝ) <
            ε * Real.sqrt ((vertexCoverNum (G k) : ℝ) / (maxDegree (G k) : ℝ))) := by
  constructor
  · rintro ⟨V, hfin, G, hE, ho⟩
    obtain ⟨k, hk⟩ := ho (1 / 2) (by norm_num)
    let _ := hfin k
    obtain ⟨hL_ge_C, hmax_le, _, _, _, _, _⟩ := theorem3_unbounded_quadratic_lb (G k) (hE k)
    have htau_div : (vertexCoverNum (G k) : ℝ) / (2 * (maxDegree (G k) : ℝ)) ≤
        (LStar (quadFunc (G k)) : ℝ) :=
      le_trans (le_max_right _ _) (le_trans hmax_le hL_ge_C)
    have heq : (1 / 2 : ℝ) * ((vertexCoverNum (G k) : ℝ) / (maxDegree (G k) : ℝ)) =
        (vertexCoverNum (G k) : ℝ) / (2 * (maxDegree (G k) : ℝ)) := by ring
    linarith
  · rintro ⟨V, hfin, G, hE, ho⟩
    obtain ⟨k, hk⟩ := ho (1 / Real.sqrt 2) (by positivity)
    let _ := hfin k
    obtain ⟨_, _, _, hsqrt, _, _, _⟩ := theorem3_unbounded_quadratic_lb (G k) (hE k)
    linarith

/-- **Negative Resolution of Jukna Problem 21 (Original `ECCC TR05-021` §7, p. 15):**
No sequence of nonempty finite simple graphs `(G_k)` can satisfy either:
1. $L_*(f_{G_k}) = o(|E(G_k)|/\Delta(G_k)^2)$, or
2. $C_*(f_{G_k}) = o(\sqrt{|E(G_k)|}/\Delta(G_k))$! -/
theorem refutation_problem21 :
    (¬ ∃ (V : ℕ → Type) (_ : ∀ k, Fintype (V k)) (G : ∀ k, SimpleGraph (V k)),
        (∀ k, (G k).edgeFinset.Nonempty) ∧
        ∀ ε : ℝ, 0 < ε → ∃ k : ℕ,
          (LStar (quadFunc (G k)) : ℝ) <
            ε * ((G k).edgeFinset.card : ℝ) / ((maxDegree (G k) : ℝ) ^ 2)) ∧
    (¬ ∃ (V : ℕ → Type) (_ : ∀ k, Fintype (V k)) (G : ∀ k, SimpleGraph (V k)),
        (∀ k, (G k).edgeFinset.Nonempty) ∧
        ∀ ε : ℝ, 0 < ε → ∃ k : ℕ,
          (CStar (quadFunc (G k)) : ℝ) <
            ε * (Real.sqrt ((G k).edgeFinset.card : ℝ) / (maxDegree (G k) : ℝ))) := by
  constructor
  · rintro ⟨V, hfin, G, hE, ho⟩
    obtain ⟨k, hk⟩ := ho (1 / 2) (by norm_num)
    let _ := hfin k
    obtain ⟨hL_ge_C, hmax_le, hmax_mono, _, _, _, _⟩ := theorem3_unbounded_quadratic_lb (G k) (hE k)
    have hedge_div : ((G k).edgeFinset.card : ℝ) / (2 * (maxDegree (G k) : ℝ) ^ 2) ≤
        (LStar (quadFunc (G k)) : ℝ) :=
      le_trans (le_max_right _ _) (le_trans hmax_mono (le_trans hmax_le hL_ge_C))
    have heq : (1 / 2 : ℝ) * ((G k).edgeFinset.card : ℝ) / ((maxDegree (G k) : ℝ) ^ 2) =
        ((G k).edgeFinset.card : ℝ) / (2 * (maxDegree (G k) : ℝ) ^ 2) := by ring
    linarith
  · rintro ⟨V, hfin, G, hE, ho⟩
    obtain ⟨k, hk⟩ := ho (1 / Real.sqrt 2) (by positivity)
    let _ := hfin k
    obtain ⟨_, _, _, hsqrt1, hsqrt2, _, _⟩ := theorem3_unbounded_quadratic_lb (G k) (hE k)
    linarith

end

#print axioms lemma1_induced_matching_bound
#print axioms lemma2_matching_circuit_size
#print axioms single_level_formula_upper
#print axioms theorem3_unbounded_quadratic_lb
#print axioms corollary4_single_level_ratio
#print axioms refutation_problem8_1
#print axioms refutation_problem21

end OpenMath.Jukna2006UnboundedQuadratic
