import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Sloan–Szörényi–Turán (2005): Minimal-Volume $(r-1)$-Biclique Partitions of $K_r$

100% unconditional Lean 4 formalization of the complete characterization in
`targets/sloan-tr05-023-biclique-min-volume/PROOF.md`, resolving the 21-year-old open problem from:

> Robert H. Sloan, Balázs Szörényi, and György Turán,
> *"On $k$-term DNF with the largest number of prime implicants"*,
> `ECCC TR05-023` (February 8, 2005), Section 7 (*Partitions of complete graphs into complete
> bipartite graphs*), pp. 13–14; journal Version of Record in *SIAM Journal on Discrete Mathematics*
> **21**(4):987–998 (2008), `DOI:10.1137/050632026`.

## Structure of this formalization
- **Section 1:** Exact definitions of nonempty disjoint bicliques (`Biclique`, `Biclique.ValidOn`,
  `Biclique.Covers`, `Biclique.SameUnordered`), $n$-biclique partitions of $K_V$
  (`BicliquePartition`), vertex degree `BicliquePartition.deg`, partition volume
  `BicliquePartition.vol`, target minimum `Vmin r`, tournaments on a finite vertex set
  (`TournamentOn`, `IsAlmostRegular`), star-tournament partitions (`IsStarTournamentPartition`),
  and unified pair/degree double-counting lemmas.
- **Section 2:** Self-contained from-scratch proof of the **Graham–Pollak Theorem** (`graham_pollak`)
  via elementary Gaussian elimination over `ℚ` (`exists_nontrivial_homog_sol`) and Tverberg's
  quadratic identity.
- **Section 3:** Explicit circulant/antipodal almost-regular tournament construction (`Step 1`),
  proving `exists_almostRegular_tournament` and `exists_min_volume_partition` (tightness of
  `Vmin r` for every `r ≥ 1`).
- **Section 4:** Elementary integer chord inequality (`Lemma 2`: `chord_ineq` + strictness
  `chord_ineq_eq_iff` + discrete convexity `discrete_convexity_step`), Graham–Pollak star/non-star
  decomposition (`Lemma 1`), and exact characterization of `m = 0` (`Step 3`).
- **Section 5:** Strict suboptimality of every partition with $m \ge 1$ non-stars for all $r \ge 4$
  (`Step 4`, `Case 4a` $k = 0$ and `Case 4b` $1 \le m \le r - 2$ via pointwise non-star cross-term
  cancellation `nonstar_cross_nonneg`).
- **Section 6:** Main theorems (`sloan_min_volume_lower_bound`, `sloan_min_volume_achieved`,
  `sloan_min_volume_iff`, `sloan_r1_unique`, `sloan_r2_unique`,
  `sloan_r_ge_4_unique_u_star_and_tournament`, plus `Fin r` specializations), anti-vacuity sanity
  checks (small `Vmin` values, Laborde's `K_4` witness from `TR05-023` p. 13, `K_4` non-star
  partition with volume `1 > 7/8`, recursive star chain with volume `1` for all `r ≥ 1`, and
  `r = 3` dual `(u*, T)` witness), and `#print axioms` audit on every main theorem.
-/

namespace OpenMath.Sloan2005BicliqueMinVolume

/-! ## Section 1: Biclique Partitions, Volume, Tournaments, & Double-Counting -/

section CoreDefinitions

/-- A complete bipartite subgraph `(A, B)` on vertex type `α`. -/
structure Biclique (α : Type*) where
  A : Finset α
  B : Finset α

/-- `G = (A, B)` is a valid nonempty complete bipartite subgraph of `K_V`. -/
def Biclique.ValidOn {α : Type*} [DecidableEq α] (V : Finset α) (G : Biclique α) : Prop :=
  G.A ⊆ V ∧ G.B ⊆ V ∧ Disjoint G.A G.B ∧ G.A.Nonempty ∧ G.B.Nonempty

/-- `G` covers the unordered edge `{u, v}`. -/
def Biclique.Covers {α : Type*} [DecidableEq α] (G : Biclique α) (u v : α) : Prop :=
  (u ∈ G.A ∧ v ∈ G.B) ∨ (u ∈ G.B ∧ v ∈ G.A)

instance {α : Type*} [DecidableEq α] (G : Biclique α) (u v : α) : Decidable (G.Covers u v) := by
  unfold Biclique.Covers; infer_instance

/-- Vertex `v` belongs to the vertex set `A ∪ B` of biclique `G`. -/
def Biclique.Contains {α : Type*} [DecidableEq α] (G : Biclique α) (v : α) : Prop :=
  v ∈ G.A ∨ v ∈ G.B

instance {α : Type*} [DecidableEq α] (G : Biclique α) (v : α) : Decidable (G.Contains v) := by
  unfold Biclique.Contains; infer_instance

/-- Equality of complete bipartite subgraphs ignoring the ordering of the two sides `(A, B)`. -/
def Biclique.SameUnordered {α : Type*} (G₁ G₂ : Biclique α) : Prop :=
  (G₁.A = G₂.A ∧ G₁.B = G₂.B) ∨ (G₁.A = G₂.B ∧ G₁.B = G₂.A)

lemma Biclique.sameUnordered_refl {α : Type*} (G : Biclique α) : G.SameUnordered G :=
  Or.inl ⟨rfl, rfl⟩

lemma Biclique.sameUnordered_symm {α : Type*} {G₁ G₂ : Biclique α} (h : G₁.SameUnordered G₂) :
    G₂.SameUnordered G₁ := by
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · exact Or.inl ⟨h1.symm, h2.symm⟩
  · exact Or.inr ⟨h2.symm, h1.symm⟩

lemma Biclique.sameUnordered_trans {α : Type*} {G₁ G₂ G₃ : Biclique α}
    (h₁₂ : G₁.SameUnordered G₂) (h₂₃ : G₂.SameUnordered G₃) : G₁.SameUnordered G₃ := by
  rcases h₁₂ with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rcases h₂₃ with ⟨h3, h4⟩ | ⟨h3, h4⟩
  · exact Or.inl ⟨h1.trans h3, h2.trans h4⟩
  · exact Or.inr ⟨h1.trans h3, h2.trans h4⟩
  · exact Or.inr ⟨h1.trans h4, h2.trans h3⟩
  · exact Or.inl ⟨h1.trans h4, h2.trans h3⟩

lemma Biclique.sameUnordered_contains_iff {α : Type*} [DecidableEq α] {G₁ G₂ : Biclique α}
    (h : G₁.SameUnordered G₂) (v : α) : G₁.Contains v ↔ G₂.Contains v := by
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · simp [Biclique.Contains, h1, h2]
  · simp [Biclique.Contains, h1, h2, or_comm]

lemma Biclique.sameUnordered_covers_iff {α : Type*} [DecidableEq α] {G₁ G₂ : Biclique α}
    (h : G₁.SameUnordered G₂) (u v : α) : G₁.Covers u v ↔ G₂.Covers u v := by
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · simp [Biclique.Covers, h1, h2]
  · simp [Biclique.Covers, h1, h2, or_comm]

lemma Biclique.covers_symm {α : Type*} [DecidableEq α] {G : Biclique α} {u v : α} :
    G.Covers u v ↔ G.Covers v u := by
  unfold Biclique.Covers
  tauto

/-- A star biclique has at least one side of size `1`. -/
def Biclique.IsStar {α : Type*} (G : Biclique α) : Prop :=
  G.A.card = 1 ∨ G.B.card = 1

/-- A non-star biclique has both sides of size at least `2`. -/
def Biclique.IsNonStar {α : Type*} (G : Biclique α) : Prop :=
  2 ≤ G.A.card ∧ 2 ≤ G.B.card

instance {α : Type*} (G : Biclique α) : Decidable G.IsStar := by
  unfold Biclique.IsStar; infer_instance

instance {α : Type*} (G : Biclique α) : Decidable G.IsNonStar := by
  unfold Biclique.IsNonStar; infer_instance

lemma Biclique.isNonStar_iff_not_isStar {α : Type*} [DecidableEq α] {V : Finset α} {G : Biclique α}
    (hval : G.ValidOn V) : G.IsNonStar ↔ ¬ G.IsStar := by
  have hA : 1 ≤ G.A.card := Finset.card_pos.mpr hval.2.2.2.1
  have hB : 1 ≤ G.B.card := Finset.card_pos.mpr hval.2.2.2.2
  unfold Biclique.IsNonStar Biclique.IsStar
  omega

/-- A partition of `E(K_V)` into `n` pairwise edge-disjoint nonempty complete bipartite subgraphs
(`ECCC TR05-023` §7, pp. 13–14). -/
structure BicliquePartition {α : Type*} [DecidableEq α] (V : Finset α) (n : ℕ) where
  parts : Fin n → Biclique α
  valid : ∀ i, (parts i).ValidOn V
  exact_cover : ∀ u ∈ V, ∀ v ∈ V, u ≠ v → ∃! i : Fin n, (parts i).Covers u v

/-- Vertex degree `d_G(v)` w.r.to partition `P`: number of bicliques containing `v`. -/
def BicliquePartition.deg {α : Type*} [DecidableEq α] {V : Finset α} {n : ℕ}
    (P : BicliquePartition V n) (v : α) : ℕ :=
  (Finset.univ.filter fun i : Fin n => (P.parts i).Contains v).card

/-- Volume `vol(G) = ∑_{v ∈ V} 2^{-d_G(v)}` over `ℚ` (`ECCC TR05-023` §7, p. 13). -/
def BicliquePartition.vol {α : Type*} [DecidableEq α] {V : Finset α} {n : ℕ}
    (P : BicliquePartition V n) : ℚ :=
  ∑ v ∈ V, ((2 : ℚ)⁻¹) ^ (P.deg v)

/-- Cast the index-count `n` of a `BicliquePartition V n` along an equality `n₁ = n₂`. -/
def BicliquePartition.castN {α : Type*} [DecidableEq α] {V : Finset α} {n₁ n₂ : ℕ}
    (h : n₁ = n₂) (P : BicliquePartition V n₁) : BicliquePartition V n₂ where
  parts := fun i => P.parts (Fin.cast h.symm i)
  valid := fun i => P.valid (Fin.cast h.symm i)
  exact_cover := fun u hu v hv huv => by
    obtain ⟨i, hi, hu'⟩ := P.exact_cover u hu v hv huv
    refine ⟨Fin.cast h i, by simpa using hi, fun j hj => ?_⟩
    have := hu' (Fin.cast h.symm j) hj
    exact Fin.ext (by simpa using congrArg Fin.val this)

lemma BicliquePartition.castN_deg {α : Type*} [DecidableEq α] {V : Finset α} {n₁ n₂ : ℕ}
    (h : n₁ = n₂) (P : BicliquePartition V n₁) (v : α) :
    (P.castN h).deg v = P.deg v := by
  unfold BicliquePartition.deg BicliquePartition.castN
  refine Finset.card_bij (fun i _ => Fin.cast h.symm i) ?_ ?_ ?_
  · intro i hi; exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hi).2⟩
  · intro i₁ _ i₂ _ heq; exact Fin.ext (by simpa using congrArg Fin.val heq)
  · intro j hj
    exact ⟨Fin.cast h j, Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simpa using (Finset.mem_filter.mp hj).2⟩,
      by simp⟩

lemma BicliquePartition.castN_vol {α : Type*} [DecidableEq α] {V : Finset α} {n₁ n₂ : ℕ}
    (h : n₁ = n₂) (P : BicliquePartition V n₁) :
    (P.castN h).vol = P.vol := by
  unfold BicliquePartition.vol
  exact Finset.sum_congr rfl fun v _ => by rw [P.castN_deg h v]

/-- Exact minimum volume `V_min(r)` over all `(r - 1)`-biclique partitions of `K_r` (`PROOF.md L9–12`). -/
def Vmin (r : ℕ) : ℚ :=
  if r % 2 = 0 then
    ((r : ℚ) - 1) * ((2 : ℚ)⁻¹) ^ (r / 2) + ((2 : ℚ)⁻¹) ^ (r - 1)
  else
    (3 * ((r : ℚ) - 1) / 2) * ((2 : ℚ)⁻¹) ^ ((r + 1) / 2) + ((2 : ℚ)⁻¹) ^ (r - 1)

lemma Vmin_even (t : ℕ) :
    Vmin (2 * t) = ((2 * (t : ℚ) - 1) * ((2 : ℚ)⁻¹) ^ t) + ((2 : ℚ)⁻¹) ^ (2 * t - 1) := by
  unfold Vmin
  have hmod : (2 * t) % 2 = 0 := Nat.mul_mod_right 2 t
  have hdiv : (2 * t) / 2 = t := Nat.mul_div_right t (by omega)
  simp only [hmod, ↓reduceIte, hdiv]
  push_cast
  ring

lemma Vmin_odd (t : ℕ) :
    Vmin (2 * t + 1) = (3 * (t : ℚ)) * ((2 : ℚ)⁻¹) ^ (t + 1) + ((2 : ℚ)⁻¹) ^ (2 * t) := by
  unfold Vmin
  have hmod : (2 * t + 1) % 2 ≠ 0 := by omega
  have hdiv : (2 * t + 1 + 1) / 2 = t + 1 := by omega
  have hsub : 2 * t + 1 - 1 = 2 * t := by omega
  simp only [hmod, ↓reduceIte, hdiv, hsub]
  push_cast
  ring

lemma Vmin_odd_alt (t : ℕ) :
    Vmin (2 * t + 1) = (3 * (t : ℚ) / 2) * ((2 : ℚ)⁻¹) ^ t + ((2 : ℚ)⁻¹) ^ (2 * t) := by
  rw [Vmin_odd, pow_succ]
  ring

/-- A tournament (complete asymmetric orientation of `K_S`) on a finite vertex set `S`. -/
structure TournamentOn {α : Type*} [DecidableEq α] (S : Finset α) where
  adj : α → α → Prop
  dec : DecidableRel adj
  irrefl : ∀ v ∈ S, ¬ adj v v
  asym : ∀ v ∈ S, ∀ w ∈ S, adj v w → ¬ adj w v
  total : ∀ v ∈ S, ∀ w ∈ S, v ≠ w → adj v w ∨ adj w v

attribute [instance] TournamentOn.dec

/-- Out-neighborhood `N_T^+(v)` of `v` in tournament `T` on `S`. -/
def TournamentOn.outNeighbors {α : Type*} [DecidableEq α] {S : Finset α}
    (T : TournamentOn S) (v : α) : Finset α :=
  S.filter (fun w => T.adj v w)

/-- In-degree `deg_T^-(v)` of `v` in tournament `T` on `S`. -/
def TournamentOn.inDeg {α : Type*} [DecidableEq α] {S : Finset α}
    (T : TournamentOn S) (v : α) : ℕ :=
  (S.filter (fun w => T.adj w v)).card

/-- Out-degree `deg_T^+(v)` of `v` in tournament `T` on `S`. -/
def TournamentOn.outDeg {α : Type*} [DecidableEq α] {S : Finset α}
    (T : TournamentOn S) (v : α) : ℕ :=
  (T.outNeighbors v).card

/-- A tournament `T` on `S` (`|S| = n = r - 1`) is *almost-regular* iff every vertex has
in-degree in `{⌊(n - 1)/2⌋, ⌈(n - 1)/2⌉} = {(n - 1)/2, n/2}` (`PROOF.md L22`). -/
def IsAlmostRegular {α : Type*} [DecidableEq α] {S : Finset α} (T : TournamentOn S) : Prop :=
  ∀ v ∈ S, T.inDeg v = (S.card - 1) / 2 ∨ T.inDeg v = S.card / 2

/-- An `(r - 1)`-biclique partition `P` of `K_V` is an *(almost-regular) star-tournament partition*
iff there exist a universal leaf `u* ∈ V`, an almost-regular tournament `T` on `V \ {u*}`, and a
bijection matching the `r - 1` bicliques (up to swapping sides) with
`G_v = ({v}, N_T^+(v) ∪ {u*})` for `v ∈ V \ {u*}` (`PROOF.md L21–25`). -/
def IsStarTournamentPartition {α : Type*} [DecidableEq α] {V : Finset α}
    (P : BicliquePartition V (V.card - 1)) : Prop :=
  ∃ (u_star : α) (_ : u_star ∈ V) (T : TournamentOn (V.erase u_star)),
    IsAlmostRegular T ∧
    ∃ (σ : {v : α // v ∈ V.erase u_star} ≃ Fin (V.card - 1)),
      ∀ v : {v : α // v ∈ V.erase u_star},
        (P.parts (σ v)).SameUnordered ⟨{v.1}, insert u_star (T.outNeighbors v.1)⟩

/-! ### Elementary Counting & Partition Double-Counting Lemmas -/

lemma card_offDiag_eq {α : Type*} [DecidableEq α] (U : Finset α) :
    U.offDiag.card = U.card * (U.card - 1) := by
  rw [Finset.offDiag_card]
  cases h : U.card with
  | zero => simp
  | succ n =>
    simp only [Nat.add_sub_cancel]
    rw [Nat.mul_succ]
    omega

/-- Unified pair-sum partition identity: summing `f` over any `E ⊆ V.offDiag` splits cleanly
across the `n` bicliques of `P`. -/
lemma BicliquePartition.sum_pairs_eq {α : Type*} [DecidableEq α] {V : Finset α} {n : ℕ}
    (P : BicliquePartition V n) {E : Finset (α × α)}
    (hE : ∀ p ∈ E, p.1 ∈ V ∧ p.2 ∈ V ∧ p.1 ≠ p.2) {β : Type*} [AddCommMonoid β]
    (f : α × α → β) :
    ∑ p ∈ E, f p =
      ∑ i : Fin n, ∑ p ∈ E.filter (fun p => (P.parts i).Covers p.1 p.2), f p := by
  have h1 : ∀ i : Fin n,
      ∑ p ∈ E.filter (fun p => (P.parts i).Covers p.1 p.2), f p =
      ∑ p ∈ E, if (P.parts i).Covers p.1 p.2 then f p else 0 := fun i =>
    Finset.sum_filter _ _
  simp_rw [h1]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun p hp => ?_
  obtain ⟨h1V, h2V, hne⟩ := hE p hp
  obtain ⟨i₀, hi₀, huniq⟩ := P.exact_cover p.1 h1V p.2 h2V hne
  symm
  rw [Finset.sum_eq_single i₀]
  · simp [hi₀]
  · intro j _ hjne
    have hnc : ¬ (P.parts j).Covers p.1 p.2 := fun hc => hjne (huniq j hc)
    simp [hnc]
  · intro hmem; exact absurd (Finset.mem_univ i₀) hmem

lemma BicliquePartition.card_pairs_eq {α : Type*} [DecidableEq α] {V : Finset α} {n : ℕ}
    (P : BicliquePartition V n) {E : Finset (α × α)}
    (hE : ∀ p ∈ E, p.1 ∈ V ∧ p.2 ∈ V ∧ p.1 ≠ p.2) :
    E.card = ∑ i : Fin n, (E.filter (fun p => (P.parts i).Covers p.1 p.2)).card := by
  simpa using P.sum_pairs_eq hE (fun _ => (1 : ℕ))

/-- Exact ordered-edge count inside any subset `U ⊆ V`:
`2 * ∑ i, |A_i ∩ U| * |B_i ∩ U| = |U| * (|U| - 1)`. -/
lemma BicliquePartition.edge_count_subset {α : Type*} [DecidableEq α] {V : Finset α} {n : ℕ}
    (P : BicliquePartition V n) {U : Finset α} (hUV : U ⊆ V) :
    2 * ∑ i : Fin n, ((P.parts i).A ∩ U).card * ((P.parts i).B ∩ U).card =
      U.card * (U.card - 1) := by
  have hE : ∀ p ∈ U.offDiag, p.1 ∈ V ∧ p.2 ∈ V ∧ p.1 ≠ p.2 := fun p hp => by
    rcases Finset.mem_offDiag.mp hp with ⟨h1, h2, hne⟩
    exact ⟨hUV h1, hUV h2, hne⟩
  have hcard := P.card_pairs_eq hE
  rw [card_offDiag_eq] at hcard
  rw [hcard, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hdisjG : Disjoint (P.parts i).A (P.parts i).B := (P.valid i).2.2.1
  have hfilt : U.offDiag.filter (fun p => (P.parts i).Covers p.1 p.2) =
      (((P.parts i).A ∩ U) ×ˢ ((P.parts i).B ∩ U)) ∪
      (((P.parts i).B ∩ U) ×ˢ ((P.parts i).A ∩ U)) := by
    ext ⟨u, v⟩
    simp only [Finset.mem_filter, Finset.mem_offDiag, Finset.mem_union,
      Finset.mem_product, Finset.mem_inter]
    unfold Biclique.Covers
    constructor
    · rintro ⟨⟨huU, hvU, _⟩, ⟨huA, hvB⟩ | ⟨huB, hvA⟩⟩
      · exact Or.inl ⟨⟨huA, huU⟩, ⟨hvB, hvU⟩⟩
      · exact Or.inr ⟨⟨huB, huU⟩, ⟨hvA, hvU⟩⟩
    · rintro (⟨⟨huA, huU⟩, ⟨hvB, hvU⟩⟩ | ⟨⟨huB, huU⟩, ⟨hvA, hvU⟩⟩)
      · exact ⟨⟨huU, hvU, fun heq => Finset.disjoint_left.mp hdisjG huA (heq ▸ hvB)⟩, Or.inl ⟨huA, hvB⟩⟩
      · exact ⟨⟨huU, hvU, fun heq => Finset.disjoint_left.mp hdisjG hvA (heq ▸ huB)⟩, Or.inr ⟨huB, hvA⟩⟩
  have hdisjP : Disjoint
      (((P.parts i).A ∩ U) ×ˢ ((P.parts i).B ∩ U))
      (((P.parts i).B ∩ U) ×ˢ ((P.parts i).A ∩ U)) := by
    rw [Finset.disjoint_left]
    rintro ⟨u, v⟩ h1 h2
    rcases Finset.mem_product.mp h1 with ⟨hu1, _⟩
    rcases Finset.mem_product.mp h2 with ⟨hu2, _⟩
    exact Finset.disjoint_left.mp hdisjG (Finset.mem_inter.mp hu1).1 (Finset.mem_inter.mp hu2).1
  rw [hfilt, Finset.card_union_of_disjoint hdisjP, Finset.card_product, Finset.card_product]
  ring

/-- Exact cross-edge count between any disjoint `S, C ⊆ V`:
`∑ i, (|A_i ∩ S| * |B_i ∩ C| + |B_i ∩ S| * |A_i ∩ C|) = |S| * |C|`. -/
lemma BicliquePartition.cross_count_disjoint {α : Type*} [DecidableEq α] {V : Finset α} {n : ℕ}
    (P : BicliquePartition V n) {S C : Finset α} (hSV : S ⊆ V) (hCV : C ⊆ V)
    (hSC : Disjoint S C) :
    ∑ i : Fin n,
      (((P.parts i).A ∩ S).card * ((P.parts i).B ∩ C).card +
       ((P.parts i).B ∩ S).card * ((P.parts i).A ∩ C).card) = S.card * C.card := by
  have hE : ∀ p ∈ S ×ˢ C, p.1 ∈ V ∧ p.2 ∈ V ∧ p.1 ≠ p.2 := fun p hp => by
    rcases Finset.mem_product.mp hp with ⟨h1, h2⟩
    exact ⟨hSV h1, hCV h2, fun heq => Finset.disjoint_left.mp hSC h1 (heq ▸ h2)⟩
  have hcard := P.card_pairs_eq hE
  rw [Finset.card_product] at hcard
  rw [hcard]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hdisjG : Disjoint (P.parts i).A (P.parts i).B := (P.valid i).2.2.1
  have hfilt : (S ×ˢ C).filter (fun p => (P.parts i).Covers p.1 p.2) =
      (((P.parts i).A ∩ S) ×ˢ ((P.parts i).B ∩ C)) ∪
      (((P.parts i).B ∩ S) ×ˢ ((P.parts i).A ∩ C)) := by
    ext ⟨u, v⟩
    simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_union, Finset.mem_inter]
    unfold Biclique.Covers
    tauto
  have hdisjP : Disjoint
      (((P.parts i).A ∩ S) ×ˢ ((P.parts i).B ∩ C))
      (((P.parts i).B ∩ S) ×ˢ ((P.parts i).A ∩ C)) := by
    rw [Finset.disjoint_left]
    rintro ⟨u, v⟩ h1 h2
    rcases Finset.mem_product.mp h1 with ⟨hu1, _⟩
    rcases Finset.mem_product.mp h2 with ⟨hu2, _⟩
    exact Finset.disjoint_left.mp hdisjG (Finset.mem_inter.mp hu1).1 (Finset.mem_inter.mp hu2).1
  rw [hfilt, Finset.card_union_of_disjoint hdisjP, Finset.card_product, Finset.card_product]

/-- Exact vertex-degree sum on any subset `U`:
`∑_{v ∈ U} d_G(v) = ∑ i, (|A_i ∩ U| + |B_i ∩ U|)`. -/
lemma BicliquePartition.sum_deg_subset {α : Type*} [DecidableEq α] {V : Finset α} {n : ℕ}
    (P : BicliquePartition V n) (U : Finset α) :
    ∑ v ∈ U, P.deg v = ∑ i : Fin n, (((P.parts i).A ∩ U).card + ((P.parts i).B ∩ U).card) := by
  have hdeg : ∀ v, P.deg v = ∑ i : Fin n, if (P.parts i).Contains v then 1 else 0 := fun v => by
    unfold BicliquePartition.deg
    rw [Finset.card_eq_sum_ones, Finset.sum_filter]
  simp_rw [hdeg]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_filter, ← Finset.card_eq_sum_ones]
  have hdisjG : Disjoint (P.parts i).A (P.parts i).B := (P.valid i).2.2.1
  have heq : U.filter (fun v => (P.parts i).Contains v) =
      ((P.parts i).A ∩ U) ∪ ((P.parts i).B ∩ U) := by
    ext v
    simp only [Finset.mem_filter, Finset.mem_union, Finset.mem_inter]
    unfold Biclique.Contains
    tauto
  have hdisjU : Disjoint ((P.parts i).A ∩ U) ((P.parts i).B ∩ U) :=
    Finset.disjoint_left.mpr fun v h1 h2 =>
      Finset.disjoint_left.mp hdisjG (Finset.mem_inter.mp h1).1 (Finset.mem_inter.mp h2).1
  rw [heq, Finset.card_union_of_disjoint hdisjU]

/-- Tournament in-degree sum identity: `2 * ∑_{v ∈ S} deg_T^-(v) = |S| * (|S| - 1)`. -/
lemma TournamentOn.two_mul_sum_inDeg {α : Type*} [DecidableEq α] {S : Finset α}
    (T : TournamentOn S) :
    2 * ∑ v ∈ S, T.inDeg v = S.card * (S.card - 1) := by
  have hE1 : ∑ v ∈ S, T.inDeg v = (S.offDiag.filter fun p => T.adj p.1 p.2).card := by
    have h1 : (S.offDiag.filter fun p => T.adj p.1 p.2).card =
        ∑ p ∈ S ×ˢ S, if T.adj p.1 p.2 then 1 else 0 := by
      have hsub : S.offDiag.filter (fun p => T.adj p.1 p.2) =
          (S ×ˢ S).filter (fun p => T.adj p.1 p.2) := by
        ext ⟨u, v⟩
        simp only [Finset.mem_filter, Finset.mem_offDiag, Finset.mem_product]
        constructor
        · rintro ⟨⟨hu, hv, _⟩, hadj⟩; exact ⟨⟨hu, hv⟩, hadj⟩
        · rintro ⟨⟨hu, hv⟩, hadj⟩
          exact ⟨⟨hu, hv, fun heq => T.irrefl u hu (heq ▸ hadj)⟩, hadj⟩
      rw [hsub, Finset.card_eq_sum_ones, Finset.sum_filter]
    rw [h1, Finset.sum_product_right]
    refine Finset.sum_congr rfl fun v _ => ?_
    unfold TournamentOn.inDeg
    rw [Finset.card_eq_sum_ones, Finset.sum_filter]
  have hswap : (S.offDiag.filter fun p => T.adj p.1 p.2).card =
      (S.offDiag.filter fun p => T.adj p.2 p.1).card := by
    refine Finset.card_bij (fun p _ => (p.2, p.1)) ?_ ?_ ?_
    · rintro ⟨u, v⟩ hp
      simp only [Finset.mem_filter, Finset.mem_offDiag] at hp ⊢
      exact ⟨⟨hp.1.2.1, hp.1.1, hp.1.2.2.symm⟩, hp.2⟩
    · rintro ⟨u₁, v₁⟩ _ ⟨u₂, v₂⟩ _ h
      injection h with h1 h2; subst h1; subst h2; rfl
    · rintro ⟨u, v⟩ hp
      simp only [Finset.mem_filter, Finset.mem_offDiag] at hp ⊢
      exact ⟨(v, u), ⟨⟨hp.1.2.1, hp.1.1, hp.1.2.2.symm⟩, hp.2⟩, rfl⟩
  have hunion : (S.offDiag.filter fun p => T.adj p.1 p.2) ∪
      (S.offDiag.filter fun p => T.adj p.2 p.1) = S.offDiag := by
    ext ⟨u, v⟩
    simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_offDiag]
    constructor
    · rintro (⟨h, _⟩ | ⟨h, _⟩) <;> exact h
    · rintro ⟨hu, hv, hne⟩
      rcases T.total u hu v hv hne with h | h
      · exact Or.inl ⟨⟨hu, hv, hne⟩, h⟩
      · exact Or.inr ⟨⟨hu, hv, hne⟩, h⟩
  have hdisj : Disjoint
      (S.offDiag.filter fun p => T.adj p.1 p.2)
      (S.offDiag.filter fun p => T.adj p.2 p.1) := by
    rw [Finset.disjoint_left]
    rintro ⟨u, v⟩ h1 h2
    simp only [Finset.mem_filter, Finset.mem_offDiag] at h1 h2
    exact T.asym u h1.1.1 v h1.1.2.1 h1.2 h2.2
  have hcard : S.offDiag.card = 2 * (S.offDiag.filter fun p => T.adj p.1 p.2).card := by
    calc S.offDiag.card
        = ((S.offDiag.filter fun p => T.adj p.1 p.2) ∪
           (S.offDiag.filter fun p => T.adj p.2 p.1)).card := congrArg Finset.card hunion.symm
      _ = (S.offDiag.filter fun p => T.adj p.1 p.2).card +
          (S.offDiag.filter fun p => T.adj p.2 p.1).card := Finset.card_union_of_disjoint hdisj
      _ = 2 * (S.offDiag.filter fun p => T.adj p.1 p.2).card := by rw [← hswap]; ring
  rw [hE1, ← card_offDiag_eq S, hcard]

end CoreDefinitions

/-! ## Section 2: From-Scratch Proof of the Graham–Pollak Theorem -/

section GrahamPollak

/-- Elementary Gaussian elimination over `ℚ`: every homogeneous linear system with `m < |S|`
equations in `|S|` unknowns has a nonzero solution on `S`. -/
theorem exists_nontrivial_homog_sol {α : Type*} [DecidableEq α] :
    ∀ (m : ℕ) (S : Finset α), m < S.card →
      ∀ (M : Fin m → α → ℚ),
        ∃ x : α → ℚ, (∃ v ∈ S, x v ≠ 0) ∧ ∀ i : Fin m, ∑ v ∈ S, M i v * x v = 0 := by
  intro m
  induction m with
  | zero =>
    intro S hS _
    obtain ⟨v₀, hv₀⟩ := Finset.card_pos.mp hS
    refine ⟨fun v => if v = v₀ then 1 else 0, ⟨v₀, hv₀, by simp⟩, fun i => Fin.elim0 i⟩
  | succ m ih =>
    intro S hS M
    by_cases hrow0 : ∀ v ∈ S, M 0 v = 0
    · obtain ⟨x, ⟨v₀, hv₀, hx₀⟩, hsol⟩ := ih S (by omega) (fun i => M i.succ)
      refine ⟨x, ⟨v₀, hv₀, hx₀⟩, fun i => ?_⟩
      refine Fin.cases ?_ (fun j => hsol j) i
      exact Finset.sum_eq_zero fun v hv => by simp [hrow0 v hv]
    · push Not at hrow0
      obtain ⟨p, hpS, hpne⟩ := hrow0
      let S' := S.erase p
      have hS'_card : m < S'.card := by
        dsimp only [S']
        have := Finset.card_erase_of_mem hpS
        omega
      let M' : Fin m → α → ℚ := fun j v => M j.succ v - (M j.succ p / M 0 p) * M 0 v
      obtain ⟨x', ⟨v₀, hv₀S', hx'₀⟩, hsol'⟩ := ih S' hS'_card M'
      let x : α → ℚ := fun v =>
        if v = p then -(M 0 p)⁻¹ * ∑ u ∈ S', M 0 u * x' u else x' v
      have hx_on_S' : ∀ v ∈ S', x v = x' v := fun v hv => by
        have hne : v ≠ p := (Finset.mem_erase.mp hv).1
        dsimp [x]; simp only [hne, ↓reduceIte]
      have hxp : x p = -(M 0 p)⁻¹ * ∑ u ∈ S', M 0 u * x' u := by
        dsimp [x]; simp
      refine ⟨x, ⟨v₀, Finset.mem_of_mem_erase hv₀S', by rw [hx_on_S' v₀ hv₀S']; exact hx'₀⟩, ?_⟩
      intro i
      rw [← Finset.add_sum_erase S _ hpS]
      have hsum_eq : ∑ u ∈ S', M i u * x u = ∑ u ∈ S', M i u * x' u :=
        Finset.sum_congr rfl fun u hu => by rw [hx_on_S' u hu]
      rw [show S.erase p = S' from rfl, hsum_eq, hxp]
      refine Fin.cases ?_ (fun j => ?_) i
      · have hcancel : M 0 p * (-(M 0 p)⁻¹ * ∑ u ∈ S', M 0 u * x' u) =
            -(∑ u ∈ S', M 0 u * x' u) := by
          field_simp [hpne]
        rw [hcancel, neg_add_cancel]
      · have hrew : ∑ u ∈ S', M' j u * x' u =
            (∑ u ∈ S', M j.succ u * x' u) -
            (M j.succ p / M 0 p) * (∑ u ∈ S', M 0 u * x' u) := by
          dsimp [M']
          simp_rw [sub_mul, mul_assoc, Finset.sum_sub_distrib, ← Finset.mul_sum]
        have hzero := hsol' j
        rw [hrew] at hzero
        have hmul : M j.succ p * (-(M 0 p)⁻¹ * ∑ u ∈ S', M 0 u * x' u) =
            -((M j.succ p / M 0 p) * ∑ u ∈ S', M 0 u * x' u) := by
          field_simp [hpne]
        rw [hmul]
        linarith

/-- **Graham–Pollak Theorem (1971), proved from scratch via Tverberg's 1982 identity:**
Every partition of the edges of `K_V` (`|V| ≥ 1`) into `n` complete bipartite graphs satisfies
`|V| - 1 ≤ n`. -/
theorem graham_pollak {α : Type*} [DecidableEq α] {V : Finset α} {n : ℕ}
    (P : BicliquePartition V n) (hV : 1 ≤ V.card) : V.card - 1 ≤ n := by
  by_contra hlt
  have hm : n + 1 < V.card := by omega
  let M : Fin (n + 1) → α → ℚ := fun k v =>
    Fin.cases 1 (fun i => if v ∈ (P.parts i).A then 1 else 0) k
  obtain ⟨x, ⟨v₀, hv₀, hx₀⟩, hsol⟩ := exists_nontrivial_homog_sol (n + 1) V hm M
  have hsumV : ∑ v ∈ V, x v = 0 := by
    have h0 := hsol 0
    simpa [M] using h0
  have hsumA : ∀ i : Fin n, ∑ v ∈ (P.parts i).A, x v = 0 := fun i => by
    have hi := hsol i.succ
    dsimp [M] at hi
    simp only [ite_mul, one_mul, zero_mul, ← Finset.sum_filter] at hi
    have hfilt : V.filter (fun v => v ∈ (P.parts i).A) = (P.parts i).A := by
      ext v
      simp only [Finset.mem_filter, and_iff_right_iff_imp]
      exact fun hv => (P.valid i).1 hv
    rwa [hfilt] at hi
  have hsq_expand : (∑ v ∈ V, x v) * (∑ v ∈ V, x v) =
      (∑ v ∈ V, x v * x v) + ∑ p ∈ V.offDiag, x p.1 * x p.2 := by
    rw [Finset.sum_mul_sum, ← Finset.sum_product']
    have hpart := (Finset.sum_filter_add_sum_filter_not (V ×ˢ V) (fun p => p.1 = p.2)
      (fun p => x p.1 * x p.2)).symm
    rw [hpart]
    congr 1
    · refine Finset.sum_bij (fun p _ => p.1) ?_ ?_ ?_ ?_
      · rintro ⟨u, v⟩ hp; exact (Finset.mem_product.mp (Finset.mem_filter.mp hp).1).1
      · rintro ⟨u₁, v₁⟩ h1 ⟨u₂, v₂⟩ h2 heq
        have hv1 : u₁ = v₁ := (Finset.mem_filter.mp h1).2
        have hv2 : u₂ = v₂ := (Finset.mem_filter.mp h2).2
        dsimp at heq; subst heq; subst hv1; subst hv2; rfl
      · intro u hu
        exact ⟨(u, u), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hu, hu⟩, rfl⟩, rfl⟩
      · rintro ⟨u, v⟩ hp
        have hv : u = v := (Finset.mem_filter.mp hp).2
        dsimp; rw [hv]
    · congr 1
      ext ⟨u, v⟩
      simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_offDiag]
      tauto
  have hoff_zero : ∑ p ∈ V.offDiag, x p.1 * x p.2 = 0 := by
    have hE : ∀ p ∈ V.offDiag, p.1 ∈ V ∧ p.2 ∈ V ∧ p.1 ≠ p.2 := fun p hp =>
      Finset.mem_offDiag.mp hp
    rw [P.sum_pairs_eq hE (fun p => x p.1 * x p.2)]
    refine Finset.sum_eq_zero fun i _ => ?_
    have hdisjG : Disjoint (P.parts i).A (P.parts i).B := (P.valid i).2.2.1
    have hA_sub : (P.parts i).A ⊆ V := (P.valid i).1
    have hB_sub : (P.parts i).B ⊆ V := (P.valid i).2.1
    have hfilt : V.offDiag.filter (fun p => (P.parts i).Covers p.1 p.2) =
        ((P.parts i).A ×ˢ (P.parts i).B) ∪ ((P.parts i).B ×ˢ (P.parts i).A) := by
      ext ⟨u, v⟩
      simp only [Finset.mem_filter, Finset.mem_offDiag, Finset.mem_union, Finset.mem_product]
      unfold Biclique.Covers
      constructor
      · rintro ⟨_, h⟩; exact h
      · rintro (⟨huA, hvB⟩ | ⟨huB, hvA⟩)
        · exact ⟨⟨hA_sub huA, hB_sub hvB, fun heq => Finset.disjoint_left.mp hdisjG huA (heq ▸ hvB)⟩,
            Or.inl ⟨huA, hvB⟩⟩
        · exact ⟨⟨hB_sub huB, hA_sub hvA, fun heq => Finset.disjoint_left.mp hdisjG hvA (heq ▸ huB)⟩,
            Or.inr ⟨huB, hvA⟩⟩
    have hdisjP : Disjoint ((P.parts i).A ×ˢ (P.parts i).B) ((P.parts i).B ×ˢ (P.parts i).A) := by
      rw [Finset.disjoint_left]
      rintro ⟨u, v⟩ h1 h2
      exact Finset.disjoint_left.mp hdisjG (Finset.mem_product.mp h1).1 (Finset.mem_product.mp h2).1
    rw [hfilt, Finset.sum_union hdisjP, Finset.sum_product, Finset.sum_product,
      ← Finset.sum_mul_sum, ← Finset.sum_mul_sum, hsumA i]
    ring
  have hsum_sq_zero : ∑ v ∈ V, x v * x v = 0 := by
    rw [hsumV, hoff_zero] at hsq_expand
    linarith
  have hnonneg : ∀ v ∈ V, (0 : ℚ) ≤ x v * x v := fun v _ => mul_self_nonneg (x v)
  have hv0_sq : x v₀ * x v₀ = 0 :=
    (Finset.sum_eq_zero_iff_of_nonneg hnonneg).mp hsum_sq_zero v₀ hv₀
  exact hx₀ (mul_self_eq_zero.mp hv0_sq)

end GrahamPollak

/-! ## Section 3: Lemma 2 (Chord Inequality) & Step 1 (Explicit Construction) -/

section ChordInequalityAndConstruction

lemma two_pow_gt_linear (n : ℕ) (hn : 1 ≤ n) :
    (1 : ℚ) + (n : ℚ) / 2 < (2 : ℚ) ^ n := by
  induction n with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => norm_num
    | succ m =>
      have hih := ih (by omega)
      have hm0 : (0 : ℚ) ≤ (m : ℚ) := Nat.cast_nonneg m
      rw [pow_succ]
      push_cast at hih ⊢
      linarith

/-- **Lemma 2 (`PROOF.md` §4, Exact Integer Chord Inequality):**
For all `q d : ℕ`, `2^{-d} ≥ 2^{-q} (1 - (d - q)/2)`. -/
lemma chord_ineq (q d : ℕ) :
    ((2 : ℚ)⁻¹) ^ q * (1 - ((d : ℚ) - (q : ℚ)) / 2) ≤ ((2 : ℚ)⁻¹) ^ d := by
  have h2q : (0 : ℚ) < (2 : ℚ) ^ q := by positivity
  suffices h : 1 - ((d : ℚ) - (q : ℚ)) / 2 ≤ (2 : ℚ) ^ q * ((2 : ℚ)⁻¹) ^ d by
    have hmul := mul_le_mul_of_nonneg_left h (le_of_lt (inv_pos.mpr h2q))
    rw [← inv_pow] at hmul
    calc ((2 : ℚ)⁻¹) ^ q * (1 - ((d : ℚ) - (q : ℚ)) / 2)
        ≤ ((2 : ℚ)⁻¹) ^ q * ((2 : ℚ) ^ q * ((2 : ℚ)⁻¹) ^ d) := hmul
      _ = ((2 : ℚ)⁻¹ ^ q * (2 : ℚ) ^ q) * ((2 : ℚ)⁻¹) ^ d := by ring
      _ = ((2 : ℚ)⁻¹) ^ d := by rw [inv_pow, inv_mul_cancel₀ (ne_of_gt h2q), one_mul]
  by_cases hle : d ≤ q
  · obtain ⟨n, rfl⟩ : ∃ n, q = d + n := ⟨q - d, by omega⟩
    rw [pow_add, mul_assoc, mul_comm ((2 : ℚ) ^ n), ← mul_assoc, inv_pow,
      mul_inv_cancel₀ (by positivity : (2 : ℚ) ^ d ≠ 0), one_mul]
    cases n with
    | zero => push_cast; norm_num
    | succ k =>
      have hgt := two_pow_gt_linear (k + 1) (by omega)
      push_cast at hgt ⊢
      linarith
  · by_cases h1 : d = q + 1
    · subst h1
      rw [pow_succ, ← mul_assoc, inv_pow, mul_inv_cancel₀ (ne_of_gt h2q)]
      push_cast; norm_num
    · have hge : q + 2 ≤ d := by omega
      have hpos : (0 : ℚ) < (2 : ℚ) ^ q * ((2 : ℚ)⁻¹) ^ d := by positivity
      have hle0 : 1 - ((d : ℚ) - (q : ℚ)) / 2 ≤ 0 := by
        have : (q : ℚ) + 2 ≤ (d : ℚ) := by exact_mod_cast hge
        linarith
      linarith

/-- Strict inequality in Lemma 2 whenever `d ∉ {q, q + 1}` (hence equality iff `d = q ∨ d = q + 1`). -/
lemma chord_ineq_strict (q d : ℕ) (h0 : d ≠ q) (h1 : d ≠ q + 1) :
    ((2 : ℚ)⁻¹) ^ q * (1 - ((d : ℚ) - (q : ℚ)) / 2) < ((2 : ℚ)⁻¹) ^ d := by
  have h2q : (0 : ℚ) < (2 : ℚ) ^ q := by positivity
  suffices h : 1 - ((d : ℚ) - (q : ℚ)) / 2 < (2 : ℚ) ^ q * ((2 : ℚ)⁻¹) ^ d by
    have hmul := mul_lt_mul_of_pos_left h (inv_pos.mpr h2q)
    rw [← inv_pow] at hmul
    calc ((2 : ℚ)⁻¹) ^ q * (1 - ((d : ℚ) - (q : ℚ)) / 2)
        < ((2 : ℚ)⁻¹) ^ q * ((2 : ℚ) ^ q * ((2 : ℚ)⁻¹) ^ d) := hmul
      _ = ((2 : ℚ)⁻¹ ^ q * (2 : ℚ) ^ q) * ((2 : ℚ)⁻¹) ^ d := by ring
      _ = ((2 : ℚ)⁻¹) ^ d := by rw [inv_pow, inv_mul_cancel₀ (ne_of_gt h2q), one_mul]
  by_cases hle : d ≤ q
  · obtain ⟨n, rfl⟩ : ∃ n, q = d + n := ⟨q - d, by omega⟩
    have hn : 1 ≤ n := by omega
    rw [pow_add, mul_assoc, mul_comm ((2 : ℚ) ^ n), ← mul_assoc, inv_pow,
      mul_inv_cancel₀ (by positivity : (2 : ℚ) ^ d ≠ 0), one_mul]
    have hgt := two_pow_gt_linear n hn
    push_cast at hgt ⊢
    linarith
  · have hge : q + 2 ≤ d := by omega
    have hpos : (0 : ℚ) < (2 : ℚ) ^ q * ((2 : ℚ)⁻¹) ^ d := by positivity
    have hle0 : 1 - ((d : ℚ) - (q : ℚ)) / 2 ≤ 0 := by
      have : (q : ℚ) + 2 ≤ (d : ℚ) := by exact_mod_cast hge
      linarith
    linarith

lemma chord_ineq_eq_iff (q d : ℕ) :
    ((2 : ℚ)⁻¹) ^ q * (1 - ((d : ℚ) - (q : ℚ)) / 2) = ((2 : ℚ)⁻¹) ^ d ↔ d = q ∨ d = q + 1 := by
  constructor
  · intro heq
    by_contra hne
    push Not at hne
    exact ne_of_lt (chord_ineq_strict q d hne.1 hne.2) heq
  · rintro (rfl | rfl)
    · ring
    · rw [pow_succ]; push_cast; ring

/-- Strict discrete convexity of `d ↦ 2^{-d}` (`PROOF.md L61–63`). -/
lemma discrete_convexity_step {a b : ℕ} (h : a + 2 ≤ b) :
    ((2 : ℚ)⁻¹) ^ (a + 1) + ((2 : ℚ)⁻¹) ^ (b - 1) < ((2 : ℚ)⁻¹) ^ a + ((2 : ℚ)⁻¹) ^ b := by
  obtain ⟨k, rfl⟩ : ∃ k, b = a + 2 + k := ⟨b - a - 2, by omega⟩
  have hsub : a + 2 + k - 1 = a + 1 + k := by omega
  rw [hsub]
  have hpos : (0 : ℚ) < ((2 : ℚ)⁻¹) ^ a := by positivity
  have hpow_all : ∀ n : ℕ, ((2 : ℚ)⁻¹) ^ (n + 1) ≤ (1 : ℚ) / 2 := by
    intro n
    induction n with
    | zero => norm_num
    | succ m ih =>
      rw [pow_succ]
      linarith [show (0 : ℚ) ≤ ((2 : ℚ)⁻¹) ^ (m + 1) by positivity]
  have hpow := hpow_all k
  have h1 : ((2 : ℚ)⁻¹) ^ (a + 1) = ((2 : ℚ)⁻¹) ^ a * (1 / 2) := by rw [pow_succ]; ring
  have h2 : ((2 : ℚ)⁻¹) ^ (a + 1 + k) = ((2 : ℚ)⁻¹) ^ a * ((2 : ℚ)⁻¹) ^ (k + 1) := by
    rw [show a + 1 + k = a + (k + 1) by omega, pow_add]
  have h3 : ((2 : ℚ)⁻¹) ^ (a + 2 + k) = ((2 : ℚ)⁻¹) ^ a * (((2 : ℚ)⁻¹) ^ (k + 1) * (1 / 2)) := by
    rw [show a + 2 + k = a + (k + 1) + 1 by omega, pow_succ, pow_add]; ring
  rw [h1, h2, h3]
  have hstrict : (1 : ℚ) / 2 + ((2 : ℚ)⁻¹) ^ (k + 1) < 1 + ((2 : ℚ)⁻¹) ^ (k + 1) * (1 / 2) := by
    linarith
  nlinarith

/-- Build a star-tournament `(r - 1)`-biclique partition from any universal leaf `u* ∈ V` and any
tournament `T` on `V \ {u*}`. -/
noncomputable def starTournamentPartition {α : Type*} [DecidableEq α] {V : Finset α}
    (u_star : α) (hu : u_star ∈ V) (T : TournamentOn (V.erase u_star)) :
    BicliquePartition V (V.card - 1) := by
  let S := V.erase u_star
  have hScard : S.card = V.card - 1 := Finset.card_erase_of_mem hu
  let e : Fin (V.card - 1) ≃ {v : α // v ∈ S} :=
    (Fintype.equivFinOfCardEq (by rw [Fintype.card_coe, hScard])).symm
  refine
    { parts := fun i => ⟨{(e i).1}, insert u_star (T.outNeighbors (e i).1)⟩
      valid := fun i => ?_
      exact_cover := fun u huV v hvV huv => ?_ }
  · have hviV : (e i).1 ∈ V := Finset.mem_of_mem_erase (e i).2
    have hvne : (e i).1 ≠ u_star := (Finset.mem_erase.mp (e i).2).1
    refine ⟨Finset.singleton_subset_iff.mpr hviV, ?_, ?_, Finset.singleton_nonempty _,
      Finset.insert_nonempty _ _⟩
    · intro w hw
      rcases Finset.mem_insert.mp hw with rfl | hwN
      · exact hu
      · exact Finset.mem_of_mem_erase (Finset.mem_filter.mp hwN).1
    · rw [Finset.disjoint_singleton_left]
      intro hmem
      rcases Finset.mem_insert.mp hmem with heq | hN
      · exact hvne heq
      · exact T.irrefl (e i).1 (e i).2 (Finset.mem_filter.mp hN).2
  · by_cases hu_eq : u = u_star
    · subst hu_eq
      have hvS : v ∈ S := Finset.mem_erase.mpr ⟨huv.symm, hvV⟩
      refine ⟨e.symm ⟨v, hvS⟩, ?_, ?_⟩
      · dsimp only [Biclique.Covers]
        right
        simp
      · intro j hj
        apply e.injective
        apply Subtype.ext
        rcases hj with ⟨h1, h2⟩ | ⟨h1, h2⟩
        · have heq : u = (e j).1 := Finset.mem_singleton.mp h1
          exact absurd heq.symm (Finset.mem_erase.mp (e j).2).1
        · simp only [Equiv.apply_symm_apply]
          exact (Finset.mem_singleton.mp h2).symm
    · by_cases hv_eq : v = u_star
      · subst hv_eq
        have huS : u ∈ S := Finset.mem_erase.mpr ⟨hu_eq, huV⟩
        refine ⟨e.symm ⟨u, huS⟩, ?_, ?_⟩
        · dsimp only [Biclique.Covers]
          left
          simp
        · intro j hj
          apply e.injective
          apply Subtype.ext
          rcases hj with ⟨h1, _⟩ | ⟨_, h2⟩
          · simp only [Equiv.apply_symm_apply]
            exact (Finset.mem_singleton.mp h1).symm
          · have heq : v = (e j).1 := Finset.mem_singleton.mp h2
            exact absurd heq.symm (Finset.mem_erase.mp (e j).2).1
      · have huS : u ∈ S := Finset.mem_erase.mpr ⟨hu_eq, huV⟩
        have hvS : v ∈ S := Finset.mem_erase.mpr ⟨hv_eq, hvV⟩
        rcases T.total u huS v hvS huv with hadj | hadj
        · refine ⟨e.symm ⟨u, huS⟩, ?_, ?_⟩
          · dsimp only [Biclique.Covers]
            left
            refine ⟨by simp, ?_⟩
            simp only [Equiv.apply_symm_apply]
            exact Finset.mem_insert_of_mem (Finset.mem_filter.mpr ⟨hvS, hadj⟩)
          · intro j hj
            apply e.injective
            apply Subtype.ext
            rcases hj with ⟨h1, _⟩ | ⟨h1, h2⟩
            · simp only [Equiv.apply_symm_apply]
              exact (Finset.mem_singleton.mp h1).symm
            · have heq : v = (e j).1 := Finset.mem_singleton.mp h2
              rw [← heq] at h1
              rcases Finset.mem_insert.mp h1 with hcontr | hN
              · exact absurd hcontr hu_eq
              · exact absurd (Finset.mem_filter.mp hN).2 (T.asym u huS v hvS hadj)
        · refine ⟨e.symm ⟨v, hvS⟩, ?_, ?_⟩
          · dsimp only [Biclique.Covers]
            right
            refine ⟨?_, by simp⟩
            simp only [Equiv.apply_symm_apply]
            exact Finset.mem_insert_of_mem (Finset.mem_filter.mpr ⟨huS, hadj⟩)
          · intro j hj
            apply e.injective
            apply Subtype.ext
            rcases hj with ⟨h1, h2⟩ | ⟨_, h2⟩
            · have heq : u = (e j).1 := Finset.mem_singleton.mp h1
              rw [← heq] at h2
              rcases Finset.mem_insert.mp h2 with hcontr | hN
              · exact absurd hcontr hv_eq
              · exact absurd (Finset.mem_filter.mp hN).2 (T.asym v hvS u huS hadj)
            · simp only [Equiv.apply_symm_apply]
              exact (Finset.mem_singleton.mp h2).symm

/-- Exact vertex degrees and volume of any star-tournament partition. -/
lemma starTournamentPartition_deg_and_vol {α : Type*} [DecidableEq α] {V : Finset α}
    (P : BicliquePartition V (V.card - 1))
    (u_star : α) (hu : u_star ∈ V) (T : TournamentOn (V.erase u_star))
    (σ : {v : α // v ∈ V.erase u_star} ≃ Fin (V.card - 1))
    (hmatch : ∀ v : {v : α // v ∈ V.erase u_star},
      (P.parts (σ v)).SameUnordered ⟨{v.1}, insert u_star (T.outNeighbors v.1)⟩) :
    P.deg u_star = V.card - 1 ∧
    (∀ v ∈ V.erase u_star, P.deg v = 1 + T.inDeg v) ∧
    (IsAlmostRegular T → P.vol = Vmin V.card) := by
  have hdeg_u : P.deg u_star = V.card - 1 := by
    unfold BicliquePartition.deg
    have hall : Finset.univ.filter (fun i : Fin (V.card - 1) => (P.parts i).Contains u_star) =
        Finset.univ := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
      have hm := hmatch (σ.symm i)
      rw [Equiv.apply_symm_apply] at hm
      rw [Biclique.sameUnordered_contains_iff hm]
      right; exact Finset.mem_insert_self u_star _
    rw [hall, Finset.card_univ, Fintype.card_fin]
  have hdeg_v : ∀ v ∈ V.erase u_star, P.deg v = 1 + T.inDeg v := by
    intro v hv
    unfold BicliquePartition.deg TournamentOn.inDeg
    have hbij : (Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).Contains v).card =
        (insert v ((V.erase u_star).filter fun w => T.adj w v)).card := by
      refine Finset.card_bij (fun i _ => (σ.symm i).1) ?_ ?_ ?_
      · intro i hi
        have hcont : (P.parts i).Contains v := (Finset.mem_filter.mp hi).2
        have hm := hmatch (σ.symm i)
        rw [Equiv.apply_symm_apply] at hm
        rw [Biclique.sameUnordered_contains_iff hm] at hcont
        rcases hcont with h1 | h2
        · exact Finset.mem_insert.mpr (Or.inl (Finset.mem_singleton.mp h1).symm)
        · rcases Finset.mem_insert.mp h2 with hcontr | hN
          · exact absurd hcontr (Finset.mem_erase.mp hv).1
          · exact Finset.mem_insert_of_mem
              (Finset.mem_filter.mpr ⟨(σ.symm i).2, (Finset.mem_filter.mp hN).2⟩)
      · intro i₁ _ i₂ _ heq
        exact σ.symm.injective (Subtype.ext heq)
      · intro w hw
        rcases Finset.mem_insert.mp hw with rfl | hwN
        · refine ⟨σ ⟨w, hv⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩, by simp⟩
          rw [Biclique.sameUnordered_contains_iff (hmatch ⟨w, hv⟩)]
          left; exact Finset.mem_singleton_self w
        · rcases Finset.mem_filter.mp hwN with ⟨hwS, hadj⟩
          refine ⟨σ ⟨w, hwS⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩, by simp⟩
          rw [Biclique.sameUnordered_contains_iff (hmatch ⟨w, hwS⟩)]
          right
          exact Finset.mem_insert_of_mem (Finset.mem_filter.mpr ⟨hv, hadj⟩)
    rw [hbij, Finset.card_insert_of_notMem]
    · omega
    · intro hmem
      exact T.irrefl v hv (Finset.mem_filter.mp hmem).2
  refine ⟨hdeg_u, hdeg_v, fun halm => ?_⟩
  have hScard : (V.erase u_star).card = V.card - 1 := Finset.card_erase_of_mem hu
  have hvol_split : P.vol = ((2 : ℚ)⁻¹) ^ (V.card - 1) +
      ∑ v ∈ V.erase u_star, ((2 : ℚ)⁻¹) ^ (P.deg v) := by
    unfold BicliquePartition.vol
    rw [← Finset.add_sum_erase V _ hu, hdeg_u]
  rw [hvol_split]
  by_cases heven : V.card % 2 = 0
  · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t := ⟨V.card / 2, by omega⟩
    have ht_pos : 1 ≤ t := by
      have : 1 ≤ V.card := Finset.card_pos.mpr ⟨u_star, hu⟩
      omega
    have hall_deg : ∀ v ∈ V.erase u_star, P.deg v = t := fun v hv => by
      have h1 := hdeg_v v hv
      have h2 := halm v hv
      rw [hScard, ht] at h2
      omega
    have hsum : ∑ v ∈ V.erase u_star, ((2 : ℚ)⁻¹) ^ (P.deg v) =
        ((2 * (t : ℚ) - 1) * ((2 : ℚ)⁻¹) ^ t) := by
      rw [Finset.sum_congr rfl fun v hv => by rw [hall_deg v hv]]
      rw [Finset.sum_const, nsmul_eq_mul, hScard, ht]
      have hcast : ((2 * t - 1 : ℕ) : ℚ) = 2 * (t : ℚ) - 1 := by
        rw [Nat.cast_sub (by omega)]; push_cast; ring
      rw [hcast]
    rw [hsum, ht, Vmin_even]
    ring
  · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t + 1 := ⟨V.card / 2, by omega⟩
    have hsum_deg_nat : 2 * ∑ v ∈ V.erase u_star, P.deg v = (2 * t) * (2 * t + 1) := by
      have h1 : ∑ v ∈ V.erase u_star, P.deg v =
          ∑ v ∈ V.erase u_star, (1 + T.inDeg v) :=
        Finset.sum_congr rfl fun v hv => hdeg_v v hv
      rw [h1, Finset.sum_add_distrib, Finset.sum_const, Nat.nsmul_eq_mul, mul_one,
        mul_add, T.two_mul_sum_inDeg, hScard, ht]
      have hsub : 2 * t + 1 - 1 = 2 * t := by omega
      rw [hsub]
      cases t with
      | zero => simp
      | succ k =>
        have : 2 * (k + 1) - 1 = 2 * k + 1 := by omega
        rw [this]; ring
    have hsum_deg_q : ∑ v ∈ V.erase u_star, (P.deg v : ℚ) = (t : ℚ) * (2 * (t : ℚ) + 1) := by
      have hq : (2 : ℚ) * ∑ v ∈ V.erase u_star, (P.deg v : ℚ) =
          (2 * (t : ℚ)) * (2 * (t : ℚ) + 1) := by
        exact_mod_cast hsum_deg_nat
      linarith
    have hchord_eq : ∀ v ∈ V.erase u_star,
        ((2 : ℚ)⁻¹) ^ (P.deg v) = ((2 : ℚ)⁻¹) ^ t * (1 - ((P.deg v : ℚ) - (t : ℚ)) / 2) := by
      intro v hv
      symm
      rw [chord_ineq_eq_iff]
      have h1 := hdeg_v v hv
      have h2 := halm v hv
      rw [hScard, ht] at h2
      cases t with
      | zero =>
        exfalso
        have hcard0 : (V.erase u_star).card = 0 := by omega
        exact Finset.notMem_empty v (Finset.card_eq_zero.mp hcard0 ▸ hv)
      | succ k => omega
    rw [Finset.sum_congr rfl hchord_eq, ← Finset.mul_sum]
    have halg : ∑ v ∈ V.erase u_star, (1 - ((P.deg v : ℚ) - (t : ℚ)) / 2) =
        3 * (t : ℚ) / 2 := by
      simp_rw [sub_div, Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, nsmul_eq_mul,
        mul_one, hScard, ht]
      have hsub : 2 * t + 1 - 1 = 2 * t := by omega
      rw [hsub, hsum_deg_q]
      push_cast
      ring
    rw [halg, ht, Vmin_odd_alt]
    have hsub : 2 * t + 1 - 1 = 2 * t := by omega
    rw [hsub]
    ring

/-- Explicit circulant/antipodal almost-regular tournament on `Fin n` (`PROOF.md` Step 1, `L38–40`). -/
def circulantAdj (n : ℕ) (i j : Fin n) : Prop :=
  if n % 2 = 1 then
    0 < (j.val + n - i.val) % n ∧ (j.val + n - i.val) % n ≤ n / 2
  else
    (0 < (j.val + n - i.val) % n ∧ (j.val + n - i.val) % n < n / 2) ∨
    ((j.val + n - i.val) % n = n / 2 ∧ i.val < n / 2)

instance (n : ℕ) : DecidableRel (circulantAdj n) := fun i j => by
  unfold circulantAdj; infer_instance

private lemma mod_diff_self (n a : ℕ) (ha : a < n) : (a + n - a) % n = 0 := by
  have h1 : a + n - a = n := by omega
  rw [h1, Nat.mod_self]

private lemma mod_diff_add_rev (n a b : ℕ) (ha : a < n) (hb : b < n) (hne : a ≠ b) :
    (b + n - a) % n + (a + n - b) % n = n ∧ 0 < (b + n - a) % n ∧ (b + n - a) % n < n := by
  by_cases hab : a < b
  · have h1 : (b + n - a) % n = b - a := by
      have : b + n - a = (b - a) + n := by omega
      rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
    have h2 : (a + n - b) % n = n + a - b := by
      have : a + n - b = n + a - b := by omega
      rw [this, Nat.mod_eq_of_lt (by omega)]
    omega
  · have hba : b < a := by omega
    have h1 : (b + n - a) % n = n + b - a := by
      have : b + n - a = n + b - a := by omega
      rw [this, Nat.mod_eq_of_lt (by omega)]
    have h2 : (a + n - b) % n = a - b := by
      have : a + n - b = (a - b) + n := by omega
      rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
    omega

private lemma mod_diff_eq_iff (n i j s : ℕ) (hi : i < n) (hj : j < n) (hs : s < n) :
    (j + n - i) % n = s ↔ i = (j + n - s) % n := by
  constructor
  · intro h
    by_cases hij : i ≤ j
    · have h1 : (j + n - i) % n = j - i := by
        have : j + n - i = (j - i) + n := by omega
        rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
      rw [h1] at h
      have h2 : j + n - s = i + n := by omega
      rw [h2, Nat.add_mod_right, Nat.mod_eq_of_lt hi]
    · have h1 : (j + n - i) % n = j + n - i := Nat.mod_eq_of_lt (by omega)
      rw [h1] at h
      have h2 : j + n - s = i := by omega
      rw [h2, Nat.mod_eq_of_lt hi]
  · intro h
    subst h
    by_cases hsj : s ≤ j
    · have h1 : (j + n - s) % n = j - s := by
        have : j + n - s = (j - s) + n := by omega
        rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
      rw [h1]
      have h2 : j + n - (j - s) = s + n := by omega
      rw [h2, Nat.add_mod_right, Nat.mod_eq_of_lt hs]
    · have h1 : (j + n - s) % n = j + n - s := Nat.mod_eq_of_lt (by omega)
      rw [h1]
      have h2 : j + n - (j + n - s) = s := by omega
      rw [h2, Nat.mod_eq_of_lt hs]

/-- Explicit circulant/antipodal tournament on `Fin n`. -/
def circulantTournament (n : ℕ) : TournamentOn (Finset.univ : Finset (Fin n)) where
  adj := circulantAdj n
  dec := inferInstance
  irrefl := fun v _ => by
    unfold circulantAdj
    rw [mod_diff_self n v.val v.isLt]
    split_ifs
    · simp
    · simp; omega
  asym := fun v _ w _ hvw hwf => by
    have hne : v.val ≠ w.val := by
      intro heq
      unfold circulantAdj at hvw
      rw [heq, mod_diff_self n w.val w.isLt] at hvw
      split_ifs at hvw
      · simp at hvw
      · simp at hvw; omega
    obtain ⟨hsum, _, _⟩ := mod_diff_add_rev n v.val w.val v.isLt w.isLt hne
    unfold circulantAdj at hvw hwf
    split_ifs at hvw hwf with hodd
    · omega
    · rcases hvw with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rcases hwf with ⟨h3, h4⟩ | ⟨h3, h4⟩
      · omega
      · omega
      · omega
      · have hmod := (mod_diff_eq_iff n v.val w.val (n / 2) v.isLt w.isLt (by omega)).mp h1
        have heq : v.val = (w.val + n - n / 2) % n := hmod
        have hlt_n2 : w.val + n - n / 2 = w.val + n / 2 := by omega
        rw [hlt_n2] at heq
        have hwn : w.val + n / 2 < n := by omega
        rw [Nat.mod_eq_of_lt hwn] at heq
        omega
  total := fun v _ w _ hne => by
    have hvne : v.val ≠ w.val := fun h => hne (Fin.ext h)
    obtain ⟨hsum, hpos, hlt⟩ := mod_diff_add_rev n v.val w.val v.isLt w.isLt hvne
    unfold circulantAdj
    split_ifs with hodd
    · by_cases hle : (w.val + n - v.val) % n ≤ n / 2
      · exact Or.inl ⟨hpos, hle⟩
      · exact Or.inr ⟨by omega, by omega⟩
    · by_cases hlt2 : (w.val + n - v.val) % n < n / 2
      · exact Or.inl (Or.inl ⟨hpos, hlt2⟩)
      · by_cases heq2 : (w.val + n - v.val) % n = n / 2
        · have hrev2 : (v.val + n - w.val) % n = n / 2 := by omega
          by_cases hv : v.val < n / 2
          · exact Or.inl (Or.inr ⟨heq2, hv⟩)
          · have hmod := (mod_diff_eq_iff n v.val w.val (n / 2) v.isLt w.isLt (by omega)).mp heq2
            have hwlt : w.val < n / 2 := by
              by_contra hwge
              have h1 : w.val + n - n / 2 = (w.val - n / 2) + n := by omega
              rw [h1, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)] at hmod
              omega
            exact Or.inr (Or.inr ⟨hrev2, hwlt⟩)
        · exact Or.inr (Or.inl ⟨by omega, by omega⟩)

/-- `circulantTournament n` is almost-regular for every `n : ℕ`. -/
theorem circulantTournament_isAlmostRegular (n : ℕ) :
    IsAlmostRegular (circulantTournament n) := by
  by_cases hn0 : n = 0
  · subst hn0
    intro j _
    exact Fin.elim0 j
  · intro j _
    have hcard_univ : (Finset.univ : Finset (Fin n)).card = n := by simp
    rw [hcard_univ]
    have hn_pos : 0 < n := by omega
    have hcount_range : ∀ k ≤ n,
        (Finset.univ.filter fun i : Fin n =>
          0 < (j.val + n - i.val) % n ∧ (j.val + n - i.val) % n < k).card =
        k - 1 := by
      intro k hk
      have hbij : (Finset.univ.filter fun i : Fin n =>
          0 < (j.val + n - i.val) % n ∧ (j.val + n - i.val) % n < k).card =
          (Finset.Ico 1 k).card := by
        refine Finset.card_bij (fun i _ => (j.val + n - i.val) % n) ?_ ?_ ?_
        · intro i hi
          rcases (Finset.mem_filter.mp hi).2 with ⟨h1, h2⟩
          exact Finset.mem_Ico.mpr ⟨h1, h2⟩
        · intro i₁ _ i₂ _ heq
          have hs : (j.val + n - i₁.val) % n < n := Nat.mod_lt _ hn_pos
          have h1 := (mod_diff_eq_iff n i₁.val j.val _ i₁.isLt j.isLt hs).mp rfl
          have h2 := (mod_diff_eq_iff n i₂.val j.val _ i₂.isLt j.isLt hs).mp heq.symm
          exact Fin.ext (h1.trans h2.symm)
        · intro s hs
          rcases Finset.mem_Ico.mp hs with ⟨h1, h2⟩
          have hsn : s < n := by omega
          let i₀ : Fin n := ⟨(j.val + n - s) % n, Nat.mod_lt _ hn_pos⟩
          have hmod : (j.val + n - i₀.val) % n = s :=
            (mod_diff_eq_iff n i₀.val j.val s i₀.isLt j.isLt hsn).mpr rfl
          exact ⟨i₀, Finset.mem_filter.mpr ⟨Finset.mem_univ _, by rw [hmod]; exact ⟨h1, h2⟩⟩, hmod⟩
      rw [hbij, Nat.card_Ico]
    unfold TournamentOn.inDeg circulantTournament circulantAdj
    dsimp only
    by_cases hodd : n % 2 = 1
    · left
      simp only [hodd, ↓reduceIte]
      have hlt_eq : ∀ i : Fin n,
          (0 < (j.val + n - i.val) % n ∧ (j.val + n - i.val) % n ≤ n / 2) ↔
          (0 < (j.val + n - i.val) % n ∧ (j.val + n - i.val) % n < n / 2 + 1) := fun i => by omega
      simp_rw [hlt_eq]
      rw [hcount_range (n / 2 + 1) (by omega)]
      omega
    · simp only [hodd, ↓reduceIte]
      have heven : n % 2 = 0 := by omega
      have hdisj : Disjoint
          (Finset.univ.filter fun i : Fin n =>
            0 < (j.val + n - i.val) % n ∧ (j.val + n - i.val) % n < n / 2)
          (Finset.univ.filter fun i : Fin n =>
            (j.val + n - i.val) % n = n / 2 ∧ i.val < n / 2) := by
        rw [Finset.disjoint_left]
        intro i h1 h2
        have a := (Finset.mem_filter.mp h1).2.2
        have b := (Finset.mem_filter.mp h2).2.1
        omega
      have hunion : (Finset.univ.filter fun i : Fin n =>
          (0 < (j.val + n - i.val) % n ∧ (j.val + n - i.val) % n < n / 2) ∨
          ((j.val + n - i.val) % n = n / 2 ∧ i.val < n / 2)) =
          (Finset.univ.filter fun i : Fin n =>
            0 < (j.val + n - i.val) % n ∧ (j.val + n - i.val) % n < n / 2) ∪
          (Finset.univ.filter fun i : Fin n =>
            (j.val + n - i.val) % n = n / 2 ∧ i.val < n / 2) := by
        ext i; simp only [Finset.mem_filter, Finset.mem_union, Finset.mem_univ, true_and]
      rw [hunion, Finset.card_union_of_disjoint hdisj, hcount_range (n / 2) (by omega)]
      by_cases hj : j.val < n / 2
      · left
        have hemp : (Finset.univ.filter fun i : Fin n =>
            (j.val + n - i.val) % n = n / 2 ∧ i.val < n / 2) = ∅ := by
          ext i
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty, iff_false,
            not_and]
          intro hmod hilt
          have h1 := (mod_diff_eq_iff n i.val j.val (n / 2) i.isLt j.isLt (by omega)).mp hmod
          have h2 : j.val + n - n / 2 = j.val + n / 2 := by omega
          rw [h2, Nat.mod_eq_of_lt (by omega)] at h1
          omega
        rw [hemp, Finset.card_empty]
        omega
      · right
        let i₀ : Fin n := ⟨j.val - n / 2, by omega⟩
        have hsing : (Finset.univ.filter fun i : Fin n =>
            (j.val + n - i.val) % n = n / 2 ∧ i.val < n / 2) = {i₀} := by
          ext i
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
          constructor
          · rintro ⟨hmod, _⟩
            have h1 := (mod_diff_eq_iff n i.val j.val (n / 2) i.isLt j.isLt (by omega)).mp hmod
            have h2 : j.val + n - n / 2 = (j.val - n / 2) + n := by omega
            rw [h2, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)] at h1
            exact Fin.ext h1
          · rintro rfl
            refine ⟨?_, by dsimp [i₀]; omega⟩
            have h1 : j.val + n - (j.val - n / 2) = n / 2 + n := by omega
            dsimp [i₀]
            rw [h1, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
        rw [hsing, Finset.card_singleton]
        omega

/-- Transport an almost-regular tournament from `Fin |S|` to any `S : Finset α`. -/
theorem exists_almostRegular_tournament {α : Type*} [DecidableEq α] (S : Finset α) :
    ∃ T : TournamentOn S, IsAlmostRegular T := by
  let e : {v : α // v ∈ S} ≃ Fin S.card := Fintype.equivFinOfCardEq (Fintype.card_coe S)
  let T₀ := circulantTournament S.card
  let T : TournamentOn S :=
    { adj := fun u v =>
        if hu : u ∈ S then
          if hv : v ∈ S then T₀.adj (e ⟨u, hu⟩) (e ⟨v, hv⟩) else False
        else False
      dec := fun _ _ => inferInstance
      irrefl := fun v hv => by
        simp only [hv, ↓reduceDIte]
        exact T₀.irrefl (e ⟨v, hv⟩) (Finset.mem_univ _)
      asym := fun u hu v hv h1 h2 => by
        simp only [hu, hv, ↓reduceDIte] at h1 h2
        exact T₀.asym _ (Finset.mem_univ _) _ (Finset.mem_univ _) h1 h2
      total := fun u hu v hv hne => by
        simp only [hu, hv, ↓reduceDIte]
        exact T₀.total _ (Finset.mem_univ _) _ (Finset.mem_univ _)
          (fun heq => hne (congrArg Subtype.val (e.injective heq))) }
  refine ⟨T, fun v hv => ?_⟩
  have hdeg : T.inDeg v = T₀.inDeg (e ⟨v, hv⟩) := by
    unfold TournamentOn.inDeg
    refine Finset.card_bij (fun w hw => e ⟨w, (Finset.mem_filter.mp hw).1⟩) ?_ ?_ ?_
    · intro w hw
      rcases Finset.mem_filter.mp hw with ⟨hwS, hadj⟩
      simp only [T, hwS, hv, ↓reduceDIte] at hadj
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hadj⟩
    · intro w₁ hw₁ w₂ hw₂ heq
      exact congrArg Subtype.val (e.injective heq)
    · intro i hi
      have hadj := (Finset.mem_filter.mp hi).2
      let w := e.symm i
      refine ⟨w.1, Finset.mem_filter.mpr ⟨w.2, ?_⟩, by simp [w]⟩
      simp only [T, w.2, hv, ↓reduceDIte]
      simpa [w] using hadj
  rw [hdeg]
  have halm := circulantTournament_isAlmostRegular S.card (e ⟨v, hv⟩) (Finset.mem_univ _)
  simpa using halm

/-- **Step 1 (Tightness for Every `r ≥ 1`):** For every nonempty finite vertex set `V`, there exists
an almost-regular star-tournament `(|V| - 1)`-biclique partition of `K_V` achieving `Vmin |V|`. -/
theorem exists_min_volume_partition {α : Type*} [DecidableEq α] {V : Finset α}
    (hV : 1 ≤ V.card) :
    ∃ P : BicliquePartition V (V.card - 1),
      IsStarTournamentPartition P ∧ P.vol = Vmin V.card := by
  obtain ⟨u_star, hu⟩ := Finset.card_pos.mp hV
  obtain ⟨T, halm⟩ := exists_almostRegular_tournament (V.erase u_star)
  let P := starTournamentPartition u_star hu T
  have hScard : (V.erase u_star).card = V.card - 1 := Finset.card_erase_of_mem hu
  let σ : {v : α // v ∈ V.erase u_star} ≃ Fin (V.card - 1) :=
    Fintype.equivFinOfCardEq (by rw [Fintype.card_coe, hScard])
  have hmatch : ∀ v : {v : α // v ∈ V.erase u_star},
      (P.parts (σ v)).SameUnordered ⟨{v.1}, insert u_star (T.outNeighbors v.1)⟩ := fun v => by
    dsimp [P, starTournamentPartition, σ]
    simp only [Equiv.symm_apply_apply]
    exact Biclique.sameUnordered_refl _
  have hvol := (starTournamentPartition_deg_and_vol P u_star hu T σ hmatch).2.2 halm
  exact ⟨P, ⟨u_star, hu, T, halm, σ, hmatch⟩, hvol⟩

end ChordInequalityAndConstruction

/-! ## Section 4: Lemma 1 (Star/Non-Star Decomposition via Graham–Pollak) & Step 3 (`m = 0`) -/

section StarDecompositionAndMZero

/-- Extract a designated `(center, leaves)` pair for any star biclique `G`. -/
private lemma star_has_center_leaves {α : Type*} [DecidableEq α] {G : Biclique α}
    (hstar : G.IsStar) :
    ∃ c : α, ∃ L : Finset α, G.SameUnordered ⟨{c}, L⟩ := by
  rcases hstar with hA | hB
  · obtain ⟨c, hc⟩ := Finset.card_eq_one.mp hA
    exact ⟨c, G.B, Or.inl ⟨hc, rfl⟩⟩
  · obtain ⟨c, hc⟩ := Finset.card_eq_one.mp hB
    exact ⟨c, G.A, Or.inr ⟨rfl, hc⟩⟩

/-- **Lemma 1 (`PROOF.md` §2, Star/Non-Star Structure via Graham–Pollak):**
For any `(|V| - 1)`-biclique partition `P` of `K_V` (`|V| ≥ 1`), splitting `Fin (|V| - 1)` into
`I_star` (`k`) and `I_nonstar` (`m = |V| - 1 - k`) with designated star centers `center i` and
`C = I_star.image center`, `S = V \ C`:
1. `S.card = m + 1` and `C.card = k` (all stars have pairwise distinct centers);
2. for every non-star `j ∈ I_nonstar`, both `(A_j ∩ S).Nonempty` and `(B_j ∩ S).Nonempty`. -/
lemma star_nonstar_decomp {α : Type*} [DecidableEq α] {V : Finset α}
    (hV : 1 ≤ V.card) (P : BicliquePartition V (V.card - 1)) :
    let I_star := Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsStar
    let I_nonstar := Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsNonStar
    ∃ (center : Fin (V.card - 1) → α) (leaves : Fin (V.card - 1) → Finset α),
      (∀ i ∈ I_star,
        center i ∈ V ∧
        leaves i ⊆ V ∧
        center i ∉ leaves i ∧
        (leaves i).Nonempty ∧
        (P.parts i).SameUnordered ⟨{center i}, leaves i⟩) ∧
      (let C := I_star.image center
       let S := V \ C
       C ⊆ V ∧
       S.card = I_nonstar.card + 1 ∧
       C.card = I_star.card ∧
       (∀ i₁ ∈ I_star, ∀ i₂ ∈ I_star, center i₁ = center i₂ → i₁ = i₂) ∧
       (∀ j ∈ I_nonstar, 1 ≤ ((P.parts j).A ∩ S).card ∧ 1 ≤ ((P.parts j).B ∩ S).card)) := by
  intro I_star I_nonstar
  have hpart_disj : Disjoint I_star I_nonstar := by
    rw [Finset.disjoint_left]
    intro i h1 h2
    exact ((Biclique.isNonStar_iff_not_isStar (P.valid i)).mp (Finset.mem_filter.mp h2).2)
      (Finset.mem_filter.mp h1).2
  have hpart_union : I_star ∪ I_nonstar = Finset.univ := by
    ext i
    simp only [I_star, I_nonstar, Finset.mem_union, Finset.mem_filter, Finset.mem_univ,
      true_and, iff_true]
    by_cases hs : (P.parts i).IsStar
    · exact Or.inl hs
    · exact Or.inr ((Biclique.isNonStar_iff_not_isStar (P.valid i)).mpr hs)
  have hkm : I_star.card + I_nonstar.card = V.card - 1 := by
    rw [← Finset.card_union_of_disjoint hpart_disj, hpart_union, Finset.card_univ, Fintype.card_fin]
  obtain ⟨v_def, _⟩ := Finset.card_pos.mp hV
  let pick : ∀ i : Fin (V.card - 1), α × Finset α := fun i =>
    if h : (P.parts i).IsStar then
      let c := Classical.choose (star_has_center_leaves h)
      let L := Classical.choose (Classical.choose_spec (star_has_center_leaves h))
      (c, L)
    else (v_def, ∅)
  let center : Fin (V.card - 1) → α := fun i => (pick i).1
  let leaves : Fin (V.card - 1) → Finset α := fun i => (pick i).2
  have hstar_spec : ∀ i ∈ I_star,
      center i ∈ V ∧ leaves i ⊆ V ∧ center i ∉ leaves i ∧ (leaves i).Nonempty ∧
      (P.parts i).SameUnordered ⟨{center i}, leaves i⟩ := by
    intro i hi
    have hst : (P.parts i).IsStar := (Finset.mem_filter.mp hi).2
    have hsame : (P.parts i).SameUnordered ⟨{center i}, leaves i⟩ := by
      dsimp [center, leaves, pick]
      simp only [hst, ↓reduceDIte]
      exact Classical.choose_spec (Classical.choose_spec (star_has_center_leaves hst))
    have hval := P.valid i
    rcases hsame with ⟨hA, hB⟩ | ⟨hA, hB⟩
    · dsimp only at hA hB
      refine ⟨hval.1 (by rw [hA]; exact Finset.mem_singleton_self _),
        by rw [← hB]; exact hval.2.1,
        fun hmem => Finset.disjoint_left.mp hval.2.2.1
          (by rw [hA]; exact Finset.mem_singleton_self _) (by rw [hB]; exact hmem),
        by rw [← hB]; exact hval.2.2.2.2,
        Or.inl ⟨hA, hB⟩⟩
    · dsimp only at hA hB
      refine ⟨hval.2.1 (by rw [hB]; exact Finset.mem_singleton_self _),
        by rw [← hA]; exact hval.1,
        fun hmem => Finset.disjoint_left.mp hval.2.2.1
          (by rw [hA]; exact hmem) (by rw [hB]; exact Finset.mem_singleton_self _),
        by rw [← hA]; exact hval.2.2.2.1,
        Or.inr ⟨hA, hB⟩⟩
  let C := I_star.image center
  let S := V \ C
  have hCV : C ⊆ V := by
    intro v hv
    rcases Finset.mem_image.mp hv with ⟨i, hi, rfl⟩
    exact (hstar_spec i hi).1
  have hC_le : C.card ≤ I_star.card := Finset.card_image_le
  have hS_card_eq : S.card = V.card - C.card := Finset.card_sdiff_of_subset hCV
  have hS_ge : I_nonstar.card + 1 ≤ S.card := by omega
  let J := I_nonstar.filter fun j =>
    ((P.parts j).A ∩ S).Nonempty ∧ ((P.parts j).B ∩ S).Nonempty
  have hJ_le : J.card ≤ I_nonstar.card := Finset.card_filter_le _ _
  -- Build a restricted `BicliquePartition S J.card` from `J`:
  let eJ : Fin J.card ≃ {j : Fin (V.card - 1) // j ∈ J} :=
    (Fintype.equivFinOfCardEq (Fintype.card_coe J)).symm
  let PS : BicliquePartition S J.card :=
    { parts := fun t => ⟨(P.parts (eJ t).1).A ∩ S, (P.parts (eJ t).1).B ∩ S⟩
      valid := fun t => by
        have hJt : (eJ t).1 ∈ J := (eJ t).2
        have hne := (Finset.mem_filter.mp hJt).2
        refine ⟨Finset.inter_subset_right, Finset.inter_subset_right, ?_, hne.1, hne.2⟩
        exact Finset.disjoint_left.mpr fun v h1 h2 =>
          Finset.disjoint_left.mp (P.valid (eJ t).1).2.2.1
            (Finset.mem_inter.mp h1).1 (Finset.mem_inter.mp h2).1
      exact_cover := fun u huS v hvS huv => by
        have huV : u ∈ V := (Finset.mem_sdiff.mp huS).1
        have hvV : v ∈ V := (Finset.mem_sdiff.mp hvS).1
        obtain ⟨i₀, hi₀, huniq⟩ := P.exact_cover u huV v hvV huv
        have hi₀_not_star : i₀ ∉ I_star := by
          intro hst
          have hsame := (hstar_spec i₀ hst).2.2.2.2
          rw [Biclique.sameUnordered_covers_iff hsame] at hi₀
          rcases hi₀ with ⟨h1, _⟩ | ⟨_, h2⟩
          · have heq : u = center i₀ := Finset.mem_singleton.mp h1
            exact (Finset.mem_sdiff.mp huS).2 (Finset.mem_image.mpr ⟨i₀, hst, heq.symm⟩)
          · have heq : v = center i₀ := Finset.mem_singleton.mp h2
            exact (Finset.mem_sdiff.mp hvS).2 (Finset.mem_image.mpr ⟨i₀, hst, heq.symm⟩)
        have hi₀_nonstar : i₀ ∈ I_nonstar := by
          have : i₀ ∈ I_star ∪ I_nonstar := hpart_union ▸ Finset.mem_univ i₀
          rcases Finset.mem_union.mp this with h1 | h2
          · exact absurd h1 hi₀_not_star
          · exact h2
        have hi₀_J : i₀ ∈ J := by
          refine Finset.mem_filter.mpr ⟨hi₀_nonstar, ?_⟩
          rcases hi₀ with ⟨huA, hvB⟩ | ⟨huB, hvA⟩
          · exact ⟨⟨u, Finset.mem_inter.mpr ⟨huA, huS⟩⟩, ⟨v, Finset.mem_inter.mpr ⟨hvB, hvS⟩⟩⟩
          · exact ⟨⟨v, Finset.mem_inter.mpr ⟨hvA, hvS⟩⟩, ⟨u, Finset.mem_inter.mpr ⟨huB, huS⟩⟩⟩
        refine ⟨eJ.symm ⟨i₀, hi₀_J⟩, ?_, ?_⟩
        · dsimp only [Biclique.Covers]
          simp only [Equiv.apply_symm_apply, Finset.mem_inter]
          rcases hi₀ with ⟨huA, hvB⟩ | ⟨huB, hvA⟩
          · exact Or.inl ⟨⟨huA, huS⟩, ⟨hvB, hvS⟩⟩
          · exact Or.inr ⟨⟨huB, huS⟩, ⟨hvA, hvS⟩⟩
        · intro t ht
          apply eJ.injective
          apply Subtype.ext
          simp only [Equiv.apply_symm_apply]
          refine huniq (eJ t).1 ?_
          rcases ht with ⟨h1, h2⟩ | ⟨h1, h2⟩
          · exact Or.inl ⟨(Finset.mem_inter.mp h1).1, (Finset.mem_inter.mp h2).1⟩
          · exact Or.inr ⟨(Finset.mem_inter.mp h1).1, (Finset.mem_inter.mp h2).1⟩ }
  have hgp : S.card - 1 ≤ J.card := graham_pollak PS (by omega)
  have hS_eq : S.card = I_nonstar.card + 1 := by omega
  have hC_eq : C.card = I_star.card := by omega
  have hJ_eq_card : J.card = I_nonstar.card := by omega
  have hJ_eq : J = I_nonstar := Finset.eq_of_subset_of_card_le (Finset.filter_subset _ _) (by omega)
  have hinj : ∀ i₁ ∈ I_star, ∀ i₂ ∈ I_star, center i₁ = center i₂ → i₁ = i₂ := by
    have hcard_eq : (I_star.image center).card = I_star.card := hC_eq
    exact Finset.injOn_of_card_image_eq hcard_eq
  refine ⟨center, leaves, hstar_spec, hCV, hS_eq, hC_eq, hinj, fun j hj => ?_⟩
  have hjJ : j ∈ J := hJ_eq ▸ hj
  have hne := (Finset.mem_filter.mp hjJ).2
  exact ⟨Finset.card_pos.mpr hne.1, Finset.card_pos.mpr hne.2⟩

/-- **Step 3 (`PROOF.md` §3, Exact `m = 0` Lower Bound & Equality Characterization):**
If every biclique of `P` is a star (`I_nonstar = ∅`), then `Vmin |V| ≤ P.vol`, with equality
`P.vol = Vmin |V|` if and only if `IsStarTournamentPartition P`. -/
theorem m_zero_lower_bound_and_iff {α : Type*} [DecidableEq α] {V : Finset α}
    (hV : 1 ≤ V.card) (P : BicliquePartition V (V.card - 1))
    (hall_star : ∀ i : Fin (V.card - 1), (P.parts i).IsStar) :
    Vmin V.card ≤ P.vol ∧ (P.vol = Vmin V.card ↔ IsStarTournamentPartition P) := by
  obtain ⟨center, leaves, hstar_spec, hCV, hS_eq, hC_eq, hinj, _⟩ := star_nonstar_decomp hV P
  have hmem_Istar : ∀ i : Fin (V.card - 1),
      i ∈ Finset.univ.filter (fun i : Fin (V.card - 1) => (P.parts i).IsStar) :=
    fun i => Finset.mem_filter.mpr ⟨Finset.mem_univ i, hall_star i⟩
  have hI_nonstar_eq : (Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsNonStar) =
      ∅ := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty, iff_false]
    exact fun h => ((Biclique.isNonStar_iff_not_isStar (P.valid i)).mp h) (hall_star i)
  let C := (Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsStar).image center
  let S := V \ C
  have hS_card1 : S.card = 1 := by
    rw [hS_eq, hI_nonstar_eq, Finset.card_empty]
  obtain ⟨u_star, hSu⟩ := Finset.card_eq_one.mp hS_card1
  have huV : u_star ∈ V := (Finset.mem_sdiff.mp (hSu ▸ Finset.mem_singleton_self u_star)).1
  have huNotC : u_star ∉ C := (Finset.mem_sdiff.mp (hSu ▸ Finset.mem_singleton_self u_star)).2
  have hC_eq_erase : C = V.erase u_star := by
    ext v
    simp only [Finset.mem_erase]
    constructor
    · intro hvC
      exact ⟨fun heq => huNotC (heq ▸ hvC), hCV hvC⟩
    · rintro ⟨hne, hvV⟩
      by_contra hnotC
      have hvS : v ∈ S := Finset.mem_sdiff.mpr ⟨hvV, hnotC⟩
      rw [hSu, Finset.mem_singleton] at hvS
      exact hne hvS
  -- Bijection `σ : {v // v ∈ V.erase u_star} ≃ Fin (V.card - 1)` with `center (σ v) = v.1`:
  have hcenter_mem : ∀ i : Fin (V.card - 1), center i ∈ V.erase u_star := fun i => by
    rw [← hC_eq_erase]
    exact Finset.mem_image.mpr ⟨i, hmem_Istar i, rfl⟩
  have hcenter_inj : Function.Injective (fun i : Fin (V.card - 1) =>
      (⟨center i, hcenter_mem i⟩ : {v : α // v ∈ V.erase u_star})) := fun i₁ i₂ heq =>
    hinj i₁ (hmem_Istar i₁) i₂ (hmem_Istar i₂)
      (congrArg Subtype.val heq)
  have hcenter_surj : Function.Surjective (fun i : Fin (V.card - 1) =>
      (⟨center i, hcenter_mem i⟩ : {v : α // v ∈ V.erase u_star})) := by
    rintro ⟨v, hv⟩
    rw [← hC_eq_erase] at hv
    rcases Finset.mem_image.mp hv with ⟨i, _, rfl⟩
    exact ⟨i, rfl⟩
  let σ : {v : α // v ∈ V.erase u_star} ≃ Fin (V.card - 1) :=
    (Equiv.ofBijective _ ⟨hcenter_inj, hcenter_surj⟩).symm
  have hcenter_σ : ∀ v : {v : α // v ∈ V.erase u_star}, center (σ v) = v.1 := fun v => by
    have h := Equiv.apply_symm_apply (Equiv.ofBijective _ ⟨hcenter_inj, hcenter_surj⟩) v
    exact congrArg Subtype.val h
  -- Every star `σ v` covers `{u_star, v}`, so `u_star ∈ leaves (σ v)`:
  have hu_in_leaves : ∀ v : {v : α // v ∈ V.erase u_star}, u_star ∈ leaves (σ v) := fun v => by
    have hvV : v.1 ∈ V := Finset.mem_of_mem_erase v.2
    have hne : u_star ≠ v.1 := (Finset.mem_erase.mp v.2).1.symm
    obtain ⟨i₀, hi₀, _⟩ := P.exact_cover u_star huV v.1 hvV hne
    have hsame := (hstar_spec i₀ (hmem_Istar i₀)).2.2.2.2
    rw [Biclique.sameUnordered_covers_iff hsame] at hi₀
    rcases hi₀ with ⟨h1, _⟩ | ⟨h1, h2⟩
    · have heq : u_star = center i₀ := Finset.mem_singleton.mp h1
      exact absurd (Finset.mem_image.mpr ⟨i₀, hmem_Istar i₀, heq.symm⟩) huNotC
    · have heq : v.1 = center i₀ := Finset.mem_singleton.mp h2
      have hi₀_eq : i₀ = σ v := by
        apply hcenter_inj
        apply Subtype.ext
        dsimp only
        rw [hcenter_σ, heq]
      rwa [← hi₀_eq]
  -- Define the induced tournament `T` on `V.erase u_star`:
  let T : TournamentOn (V.erase u_star) :=
    { adj := fun u w => if hu' : u ∈ V.erase u_star then w ∈ leaves (σ ⟨u, hu'⟩) else False
      dec := fun _ _ => inferInstance
      irrefl := fun v hv => by
        simp only [hv, ↓reduceDIte]
        have hnot := (hstar_spec (σ ⟨v, hv⟩) (hmem_Istar _)).2.2.1
        rwa [hcenter_σ] at hnot
      asym := fun u hu' w hw' huw hwu => by
        simp only [hu', hw', ↓reduceDIte] at huw hwu
        have hcov₁ : (P.parts (σ ⟨u, hu'⟩)).Covers u w := by
          rw [Biclique.sameUnordered_covers_iff
            (hstar_spec _ (hmem_Istar _)).2.2.2.2]
          left; exact ⟨by rw [hcenter_σ]; exact Finset.mem_singleton_self u, huw⟩
        have hcov₂ : (P.parts (σ ⟨w, hw'⟩)).Covers u w := by
          rw [Biclique.sameUnordered_covers_iff
            (hstar_spec _ (hmem_Istar _)).2.2.2.2]
          right; exact ⟨hwu, by rw [hcenter_σ]; exact Finset.mem_singleton_self w⟩
        have hne : u ≠ w := by
          rintro rfl
          have hnot := (hstar_spec (σ ⟨u, hu'⟩) (hmem_Istar _)).2.2.1
          rw [hcenter_σ] at hnot; exact hnot huw
        obtain ⟨_, _, huniq⟩ := P.exact_cover u (Finset.mem_of_mem_erase hu')
          w (Finset.mem_of_mem_erase hw') hne
        have heq_σ : σ ⟨u, hu'⟩ = σ ⟨w, hw'⟩ := (huniq _ hcov₁).trans (huniq _ hcov₂).symm
        exact hne (congrArg Subtype.val (σ.injective heq_σ))
      total := fun u hu' w hw' hne => by
        simp only [hu', hw', ↓reduceDIte]
        obtain ⟨i₀, hi₀, _⟩ := P.exact_cover u (Finset.mem_of_mem_erase hu')
          w (Finset.mem_of_mem_erase hw') hne
        have hsame := (hstar_spec i₀ (hmem_Istar i₀)).2.2.2.2
        rw [Biclique.sameUnordered_covers_iff hsame] at hi₀
        rcases hi₀ with ⟨h1, h2⟩ | ⟨h1, h2⟩
        · have heq : u = center i₀ := Finset.mem_singleton.mp h1
          have hi₀_eq : i₀ = σ ⟨u, hu'⟩ :=
            hcenter_inj (Subtype.ext (by dsimp only; rw [hcenter_σ]; exact heq.symm))
          exact Or.inl (hi₀_eq ▸ h2)
        · have heq : w = center i₀ := Finset.mem_singleton.mp h2
          have hi₀_eq : i₀ = σ ⟨w, hw'⟩ :=
            hcenter_inj (Subtype.ext (by dsimp only; rw [hcenter_σ]; exact heq.symm))
          exact Or.inr (hi₀_eq ▸ h1) }
  have hleaves_eq : ∀ v : {v : α // v ∈ V.erase u_star},
      leaves (σ v) = insert u_star (T.outNeighbors v.1) := fun v => by
    ext w
    simp only [Finset.mem_insert, TournamentOn.outNeighbors, Finset.mem_filter]
    constructor
    · intro hw
      by_cases hwu : w = u_star
      · exact Or.inl hwu
      · right
        have hwV : w ∈ V := (hstar_spec (σ v) (hmem_Istar _)).2.1 hw
        exact ⟨Finset.mem_erase.mpr ⟨hwu, hwV⟩, by simp only [T, v.2, ↓reduceDIte]; exact hw⟩
    · rintro (rfl | ⟨_, hadj⟩)
      · exact hu_in_leaves v
      · simp only [T, v.2, ↓reduceDIte] at hadj; exact hadj
  have hmatch : ∀ v : {v : α // v ∈ V.erase u_star},
      (P.parts (σ v)).SameUnordered ⟨{v.1}, insert u_star (T.outNeighbors v.1)⟩ := fun v => by
    have hs := (hstar_spec (σ v) (hmem_Istar _)).2.2.2.2
    rw [hcenter_σ v, hleaves_eq v] at hs
    exact hs
  obtain ⟨hdeg_u, hdeg_v, _⟩ := starTournamentPartition_deg_and_vol P u_star huV T σ hmatch
  have hScard : (V.erase u_star).card = V.card - 1 := Finset.card_erase_of_mem huV
  have hvol_split : P.vol = ((2 : ℚ)⁻¹) ^ (V.card - 1) +
      ∑ v ∈ V.erase u_star, ((2 : ℚ)⁻¹) ^ (P.deg v) := by
    unfold BicliquePartition.vol
    rw [← Finset.add_sum_erase V _ huV, hdeg_u]
  -- Exact sum of degrees on `V.erase u_star`:
  have hsum_deg_nat : 2 * ∑ v ∈ V.erase u_star, P.deg v = V.card * (V.card - 1) := by
    have h1 : ∑ v ∈ V.erase u_star, P.deg v = ∑ v ∈ V.erase u_star, (1 + T.inDeg v) :=
      Finset.sum_congr rfl fun v hv => hdeg_v v hv
    rw [h1, Finset.sum_add_distrib, Finset.sum_const, Nat.nsmul_eq_mul, mul_one, mul_add,
      T.two_mul_sum_inDeg, hScard]
    have hnat : ∀ n : ℕ, 1 ≤ n → 2 * (n - 1) + (n - 1) * (n - 1 - 1) = n * (n - 1) := fun n hn => by
      cases n with
      | zero => omega
      | succ r' =>
        cases r' with
        | zero => simp
        | succ r'' =>
          have h1' : r'' + 1 + 1 - 1 = r'' + 1 := by omega
          have h2' : r'' + 1 - 1 = r'' := by omega
          rw [h1', h2']; ring
    exact hnat V.card hV
  have hsum_deg_q : ∑ v ∈ V.erase u_star, (P.deg v : ℚ) =
      (V.card : ℚ) * ((V.card : ℚ) - 1) / 2 := by
    have hq : (2 : ℚ) * ∑ v ∈ V.erase u_star, (P.deg v : ℚ) =
        (V.card : ℚ) * ((V.card : ℚ) - 1) := by
      have hcast : ((V.card - 1 : ℕ) : ℚ) = (V.card : ℚ) - 1 := by
        rw [Nat.cast_sub hV]; simp
      have := congrArg (Nat.cast (R := ℚ)) hsum_deg_nat
      push_cast at this
      rwa [hcast] at this
    linarith
  -- Apply `chord_ineq` uniformly with `q = V.card / 2`!
  let q := V.card / 2
  have hchord_sum :
      ∑ v ∈ V.erase u_star, ((2 : ℚ)⁻¹) ^ q * (1 - ((P.deg v : ℚ) - (q : ℚ)) / 2) ≤
      ∑ v ∈ V.erase u_star, ((2 : ℚ)⁻¹) ^ (P.deg v) :=
    Finset.sum_le_sum fun v _ => chord_ineq q (P.deg v)
  have hrhs_eval : ((2 : ℚ)⁻¹) ^ (V.card - 1) +
      ∑ v ∈ V.erase u_star, ((2 : ℚ)⁻¹) ^ q * (1 - ((P.deg v : ℚ) - (q : ℚ)) / 2) =
      Vmin V.card := by
    rw [← Finset.mul_sum]
    simp_rw [sub_div, Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, nsmul_eq_mul,
      mul_one, hScard, hsum_deg_q]
    have hcast : ((V.card - 1 : ℕ) : ℚ) = (V.card : ℚ) - 1 := by
      rw [Nat.cast_sub hV]; simp
    rw [hcast]
    by_cases heven : V.card % 2 = 0
    · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t := ⟨V.card / 2, by omega⟩
      have hqt : q = t := by dsimp [q]; omega
      rw [hqt, ht, Vmin_even]
      push_cast
      ring
    · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t + 1 := ⟨V.card / 2, by omega⟩
      have hqt : q = t := by dsimp [q]; omega
      have hsub : 2 * t + 1 - 1 = 2 * t := by omega
      rw [hqt, ht, hsub, Vmin_odd_alt]
      push_cast
      ring
  have hlb : Vmin V.card ≤ P.vol := by rw [hvol_split, ← hrhs_eval]; linarith
  refine ⟨hlb, ⟨fun heq => ?_, fun hst => ?_⟩⟩
  · -- Equality implies every `v ∈ V.erase u_star` achieves equality in `chord_ineq q`:
    have hsum_eq :
        ∑ v ∈ V.erase u_star, ((2 : ℚ)⁻¹) ^ q * (1 - ((P.deg v : ℚ) - (q : ℚ)) / 2) =
        ∑ v ∈ V.erase u_star, ((2 : ℚ)⁻¹) ^ (P.deg v) := by
      linarith
    have hall_eq := (Finset.sum_eq_sum_iff_of_le (fun v _ => chord_ineq q (P.deg v))).mp hsum_eq
    have halm : IsAlmostRegular T := by
      intro v hv
      have hdv : P.deg v = q ∨ P.deg v = q + 1 := (chord_ineq_eq_iff q (P.deg v)).mp (hall_eq v hv)
      by_cases heven : V.card % 2 = 0
      · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t := ⟨V.card / 2, by omega⟩
        have hqt : q = t := by dsimp [q]; omega
        have hge_all : ∀ w ∈ V.erase u_star, t ≤ P.deg w := fun w hw => by
          have := (chord_ineq_eq_iff q (P.deg w)).mp (hall_eq w hw)
          omega
        have hsum_t : ∑ w ∈ V.erase u_star, t = ∑ w ∈ V.erase u_star, P.deg w := by
          rw [Finset.sum_const, Nat.nsmul_eq_mul, hScard]
          have h2 := hsum_deg_nat
          have hmul : 2 * ((V.card - 1) * t) = V.card * (V.card - 1) := by
            rw [ht]; ring
          omega
        have hdw_eq := (Finset.sum_eq_sum_iff_of_le hge_all).mp hsum_t v hv
        have h1 := hdeg_v v hv
        left; rw [hScard, ht]; omega
      · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t + 1 := ⟨V.card / 2, by omega⟩
        have hqt : q = t := by dsimp [q]; omega
        have h1 := hdeg_v v hv
        cases t with
        | zero =>
          exfalso
          have hcard0 : (V.erase u_star).card = 0 := by omega
          exact Finset.notMem_empty v (Finset.card_eq_zero.mp hcard0 ▸ hv)
        | succ k =>
          rw [hScard, ht]
          rcases hdv with h0 | h0
          · left; omega
          · right; omega
    exact ⟨u_star, huV, T, halm, σ, hmatch⟩
  · rcases hst with ⟨u', hu', T', halm', σ', hmatch'⟩
    exact (starTournamentPartition_deg_and_vol P u' hu' T' σ' hmatch').2.2 halm'

end StarDecompositionAndMZero

/-! ## Section 5: Step 4 — Strict Suboptimality of Every Partition with `m ≥ 1` (`r ≥ 4`) -/

section NonStarStrictSuboptimality

/-- Key pointwise cancellation lemma for every non-star `H_j` (`PROOF.md` §4, Case 4b):
combining all four cases `I_0, I_A, I_B, I_{00}` into a single universal inequality. -/
lemma nonstar_cross_nonneg (p q x y : ℕ) (hp : 1 ≤ p) (hq : 1 ≤ q)
    (hA : 2 ≤ p + x) (hB : 2 ≤ q + y) :
    4 * ((x : ℚ) + (y : ℚ) - (x : ℚ) * (y : ℚ)) ≤
      2 * ((p : ℚ) - 1) * ((q : ℚ) - 1) + 2 * ((p : ℚ) * (y : ℚ) + (q : ℚ) * (x : ℚ)) := by
  have hpq : (1 : ℚ) ≤ (p : ℚ) := by exact_mod_cast hp
  have hqq : (1 : ℚ) ≤ (q : ℚ) := by exact_mod_cast hq
  have hAq : (2 : ℚ) ≤ (p : ℚ) + (x : ℚ) := by exact_mod_cast hA
  have hBq : (2 : ℚ) ≤ (q : ℚ) + (y : ℚ) := by exact_mod_cast hB
  rcases x with _ | x' <;> rcases y with _ | y' <;> push_cast at hAq hBq ⊢ <;> nlinarith

lemma two_inv_pow_le_quarter (t : ℕ) (ht : 2 ≤ t) : ((2 : ℚ)⁻¹) ^ t ≤ 1 / 4 := by
  obtain ⟨k, rfl⟩ : ∃ k, t = k + 2 := ⟨t - 2, by omega⟩
  rw [pow_add]
  have h1_all : ∀ n : ℕ, ((2 : ℚ)⁻¹) ^ n ≤ 1 := fun n => by
    induction n with
    | zero => norm_num
    | succ m ih =>
      rw [pow_succ]
      linarith [show (0 : ℚ) ≤ ((2 : ℚ)⁻¹) ^ m by positivity]
  have h1 : ((2 : ℚ)⁻¹) ^ k ≤ 1 := h1_all k
  have h2 : ((2 : ℚ)⁻¹) ^ 2 = 1 / 4 := by norm_num
  rw [h2]
  linarith

/-- **Case 4a (`PROOF.md` §4, `m = r - 1`, `k = 0`, no stars):**
If `|V| ≥ 4` and every biclique is a non-star, then `Vmin |V| < P.vol` strictly. -/
theorem case4a_strict_lower_bound {α : Type*} [DecidableEq α] {V : Finset α}
    (hV : 4 ≤ V.card) (P : BicliquePartition V (V.card - 1))
    (hall_nonstar : ∀ i : Fin (V.card - 1), (P.parts i).IsNonStar) :
    Vmin V.card < P.vol := by
  have hdeg_le : 2 * ∑ v ∈ V, P.deg v ≤ V.card * (V.card - 1) := by
    rw [P.sum_deg_subset V, ← P.edge_count_subset (Finset.Subset.refl V), Finset.mul_sum,
      Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    have hA_eq : (P.parts i).A ∩ V = (P.parts i).A := Finset.inter_eq_left.mpr (P.valid i).1
    have hB_eq : (P.parts i).B ∩ V = (P.parts i).B := Finset.inter_eq_left.mpr (P.valid i).2.1
    rw [hA_eq, hB_eq]
    have hns := hall_nonstar i
    nlinarith [hns.1, hns.2]
  have hdeg_q : ∑ v ∈ V, (P.deg v : ℚ) ≤ (V.card : ℚ) * ((V.card : ℚ) - 1) / 2 := by
    have hq : (2 : ℚ) * ∑ v ∈ V, (P.deg v : ℚ) ≤ (V.card : ℚ) * ((V.card : ℚ) - 1) := by
      have hcast : ((V.card - 1 : ℕ) : ℚ) = (V.card : ℚ) - 1 := by
        rw [Nat.cast_sub (by omega)]; simp
      have := (Nat.cast_le (α := ℚ)).mpr hdeg_le
      push_cast at this
      rwa [hcast] at this
    linarith
  by_cases heven : V.card % 2 = 0
  · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t := ⟨V.card / 2, by omega⟩
    have ht2 : 2 ≤ t := by omega
    have hchord : ((2 : ℚ)⁻¹) ^ (t - 1) *
        ∑ v ∈ V, (1 - ((P.deg v : ℚ) - ((t - 1 : ℕ) : ℚ)) / 2) ≤ P.vol := by
      unfold BicliquePartition.vol
      rw [Finset.mul_sum]
      exact Finset.sum_le_sum fun v _ => chord_ineq (t - 1) (P.deg v)
    have hcast_t : ((t - 1 : ℕ) : ℚ) = (t : ℚ) - 1 := by rw [Nat.cast_sub (by omega)]; simp
    have hsum_ge : 3 * (t : ℚ) / 2 ≤ ∑ v ∈ V, (1 - ((P.deg v : ℚ) - ((t - 1 : ℕ) : ℚ)) / 2) := by
      simp_rw [hcast_t, sub_div, Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const,
        nsmul_eq_mul, mul_one]
      have hVcard_q : (V.card : ℚ) = 2 * (t : ℚ) := by exact_mod_cast ht
      rw [hVcard_q] at hdeg_q ⊢
      linarith
    have hpos : (0 : ℚ) < ((2 : ℚ)⁻¹) ^ (t - 1) := by positivity
    have hvol_ge : ((2 : ℚ)⁻¹) ^ (t - 1) * (3 * (t : ℚ) / 2) ≤ P.vol :=
      le_trans (mul_le_mul_of_nonneg_left hsum_ge (le_of_lt hpos)) hchord
    have hVmin : Vmin V.card = ((2 : ℚ)⁻¹) ^ (t - 1) *
        ((2 * (t : ℚ) - 1) / 2 + ((2 : ℚ)⁻¹) ^ t) := by
      have h1 : ((2 : ℚ)⁻¹) ^ t = ((2 : ℚ)⁻¹) ^ (t - 1) * (1 / 2) := by
        rw [show (1 / 2 : ℚ) = (2 : ℚ)⁻¹ by norm_num, ← pow_succ]
        congr 1; omega
      have h2 : ((2 : ℚ)⁻¹) ^ (2 * t - 1) = ((2 : ℚ)⁻¹) ^ (t - 1) * ((2 : ℚ)⁻¹) ^ t := by
        rw [← pow_add]; congr 1; omega
      calc Vmin V.card = Vmin (2 * t) := by rw [ht]
        _ = (2 * (t : ℚ) - 1) * ((2 : ℚ)⁻¹) ^ t + ((2 : ℚ)⁻¹) ^ (2 * t - 1) := Vmin_even t
        _ = (2 * (t : ℚ) - 1) * (((2 : ℚ)⁻¹) ^ (t - 1) * (1 / 2)) +
            ((2 : ℚ)⁻¹) ^ (t - 1) * ((2 : ℚ)⁻¹) ^ t :=
              congrArg₂ (· + ·) (congrArg _ h1) h2
        _ = ((2 : ℚ)⁻¹) ^ (t - 1) * ((2 * (t : ℚ) - 1) / 2 + ((2 : ℚ)⁻¹) ^ t) := by ring
    have hstrict : (2 * (t : ℚ) - 1) / 2 + ((2 : ℚ)⁻¹) ^ t < 3 * (t : ℚ) / 2 := by
      have hq := two_inv_pow_le_quarter t ht2
      have htq : (2 : ℚ) ≤ (t : ℚ) := by exact_mod_cast ht2
      linarith
    rw [hVmin]
    exact lt_of_lt_of_le (mul_lt_mul_of_pos_left hstrict hpos) hvol_ge
  · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t + 1 := ⟨V.card / 2, by omega⟩
    have ht2 : 2 ≤ t := by omega
    have hchord : ((2 : ℚ)⁻¹) ^ t *
        ∑ v ∈ V, (1 - ((P.deg v : ℚ) - (t : ℚ)) / 2) ≤ P.vol := by
      unfold BicliquePartition.vol
      rw [Finset.mul_sum]
      exact Finset.sum_le_sum fun v _ => chord_ineq t (P.deg v)
    have hsum_ge : 2 * (t : ℚ) + 1 ≤ ∑ v ∈ V, (1 - ((P.deg v : ℚ) - (t : ℚ)) / 2) := by
      simp_rw [sub_div, Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const,
        nsmul_eq_mul, mul_one]
      have hVcard_q : (V.card : ℚ) = 2 * (t : ℚ) + 1 := by exact_mod_cast ht
      rw [hVcard_q] at hdeg_q ⊢
      linarith
    have hpos : (0 : ℚ) < ((2 : ℚ)⁻¹) ^ t := by positivity
    have hvol_ge : ((2 : ℚ)⁻¹) ^ t * (2 * (t : ℚ) + 1) ≤ P.vol :=
      le_trans (mul_le_mul_of_nonneg_left hsum_ge (le_of_lt hpos)) hchord
    have hVmin : Vmin V.card = ((2 : ℚ)⁻¹) ^ t *
        (3 * (t : ℚ) / 2 + ((2 : ℚ)⁻¹) ^ t) := by
      rw [ht, Vmin_odd_alt]
      have h2 : ((2 : ℚ)⁻¹) ^ (2 * t) = ((2 : ℚ)⁻¹) ^ t * ((2 : ℚ)⁻¹) ^ t := by
        rw [← pow_add]; congr 1; omega
      rw [h2]; ring
    have hstrict : 3 * (t : ℚ) / 2 + ((2 : ℚ)⁻¹) ^ t < 2 * (t : ℚ) + 1 := by
      have hq := two_inv_pow_le_quarter t ht2
      have htq : (2 : ℚ) ≤ (t : ℚ) := by exact_mod_cast ht2
      linarith
    rw [hVmin]
    exact lt_of_lt_of_le (mul_lt_mul_of_pos_left hstrict hpos) hvol_ge

/-- **Case 4b (`PROOF.md` §4, `1 ≤ m ≤ r - 2`, `k ≥ 1`, `r ≥ 4`):**
Any partition with both stars and non-stars satisfies `Vmin |V| < P.vol` strictly. -/
theorem case4b_strict_lower_bound {α : Type*} [DecidableEq α] {V : Finset α}
    (hV : 4 ≤ V.card) (P : BicliquePartition V (V.card - 1))
    (hk_pos : 1 ≤ (Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsStar).card)
    (hm_pos : 1 ≤ (Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsNonStar).card) :
    Vmin V.card < P.vol := by
  let I_star := Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsStar
  let I_nonstar := Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsNonStar
  have hpart_disj : Disjoint I_star I_nonstar := by
    rw [Finset.disjoint_left]
    intro i h1 h2
    exact ((Biclique.isNonStar_iff_not_isStar (P.valid i)).mp (Finset.mem_filter.mp h2).2)
      (Finset.mem_filter.mp h1).2
  have hpart_union : I_star ∪ I_nonstar = Finset.univ := by
    ext i
    simp only [I_star, I_nonstar, Finset.mem_union, Finset.mem_filter, Finset.mem_univ,
      true_and, iff_true]
    by_cases hs : (P.parts i).IsStar
    · exact Or.inl hs
    · exact Or.inr ((Biclique.isNonStar_iff_not_isStar (P.valid i)).mpr hs)
  have hsplit : ∀ (f : Fin (V.card - 1) → ℕ),
      ∑ i : Fin (V.card - 1), f i = ∑ i ∈ I_star, f i + ∑ j ∈ I_nonstar, f j := fun f => by
    rw [← Finset.sum_union hpart_disj, hpart_union]
  set k := I_star.card
  set m := I_nonstar.card
  have hkm : k + m = V.card - 1 := by
    dsimp only [k, m]
    rw [← Finset.card_union_of_disjoint hpart_disj, hpart_union, Finset.card_univ, Fintype.card_fin]
  obtain ⟨center, leaves, hstar_spec, hCV, hS_eq, hC_eq, _, hnonstar_pq⟩ :=
    star_nonstar_decomp (by omega : 1 ≤ V.card) P
  let C := I_star.image center
  let S := V \ C
  have hSV : S ⊆ V := Finset.sdiff_subset
  have hCS_disj : Disjoint C S := Finset.disjoint_sdiff
  have hCS_union : C ∪ S = V := Finset.union_sdiff_of_subset hCV
  have hC_card : C.card = k := hC_eq
  have hS_card : S.card = m + 1 := hS_eq
  -- Helper notation for each biclique `j`:
  let p : Fin (V.card - 1) → ℕ := fun j => ((P.parts j).A ∩ S).card
  let q_ : Fin (V.card - 1) → ℕ := fun j => ((P.parts j).B ∩ S).card
  let x : Fin (V.card - 1) → ℕ := fun j => ((P.parts j).A ∩ C).card
  let y : Fin (V.card - 1) → ℕ := fun j => ((P.parts j).B ∩ C).card
  -- For every star `i ∈ I_star`, compute its `C`-incidences, `S`-incidences, and pair counts:
  have hstar_C_inc : ∀ i ∈ I_star, x i + y i = 1 + (leaves i ∩ C).card := fun i hi => by
    have hciC : center i ∈ C := Finset.mem_image.mpr ⟨i, hi, rfl⟩
    have hsing : ({center i} : Finset α) ∩ C = {center i} :=
      Finset.inter_eq_left.mpr (Finset.singleton_subset_iff.mpr hciC)
    rcases (hstar_spec i hi).2.2.2.2 with ⟨hA, hB⟩ | ⟨hA, hB⟩
    · dsimp [x, y]; rw [hA, hB, hsing, Finset.card_singleton]
    · dsimp [x, y]; rw [hA, hB, hsing, Finset.card_singleton, add_comm]
  have hstar_C_prod : ∀ i ∈ I_star, x i * y i = (leaves i ∩ C).card := fun i hi => by
    have hciC : center i ∈ C := Finset.mem_image.mpr ⟨i, hi, rfl⟩
    have hsing : ({center i} : Finset α) ∩ C = {center i} :=
      Finset.inter_eq_left.mpr (Finset.singleton_subset_iff.mpr hciC)
    rcases (hstar_spec i hi).2.2.2.2 with ⟨hA, hB⟩ | ⟨hA, hB⟩
    · dsimp [x, y]; rw [hA, hB, hsing, Finset.card_singleton, one_mul]
    · dsimp [x, y]; rw [hA, hB, hsing, Finset.card_singleton, mul_one]
  have hstar_S_inc : ∀ i ∈ I_star, p i + q_ i = (leaves i ∩ S).card := fun i hi => by
    have hciNotS : center i ∉ S := fun h =>
      (Finset.mem_sdiff.mp h).2 (Finset.mem_image.mpr ⟨i, hi, rfl⟩)
    have hemp : ({center i} : Finset α) ∩ S = ∅ := by
      ext v; simp only [Finset.mem_inter, Finset.mem_singleton, Finset.notMem_empty, iff_false]
      rintro ⟨rfl, hvS⟩; exact hciNotS hvS
    rcases (hstar_spec i hi).2.2.2.2 with ⟨hA, hB⟩ | ⟨hA, hB⟩
    · dsimp [p, q_]; rw [hA, hB, hemp, Finset.card_empty, zero_add]
    · dsimp [p, q_]; rw [hA, hB, hemp, Finset.card_empty, add_zero]
  have hstar_S_prod : ∀ i ∈ I_star, p i * q_ i = 0 := fun i hi => by
    have hciNotS : center i ∉ S := fun h =>
      (Finset.mem_sdiff.mp h).2 (Finset.mem_image.mpr ⟨i, hi, rfl⟩)
    have hemp : ({center i} : Finset α) ∩ S = ∅ := by
      ext v; simp only [Finset.mem_inter, Finset.mem_singleton, Finset.notMem_empty, iff_false]
      rintro ⟨rfl, hvS⟩; exact hciNotS hvS
    rcases (hstar_spec i hi).2.2.2.2 with ⟨hA, hB⟩ | ⟨hA, hB⟩
    · dsimp [p, q_]; rw [hA, hemp, Finset.card_empty, zero_mul]
    · dsimp [p, q_]; rw [hB, hemp, Finset.card_empty, mul_zero]
  have hstar_SC_cross : ∀ i ∈ I_star, p i * y i + q_ i * x i = (leaves i ∩ S).card := fun i hi => by
    have hciC : center i ∈ C := Finset.mem_image.mpr ⟨i, hi, rfl⟩
    have hciNotS : center i ∉ S := fun h => (Finset.mem_sdiff.mp h).2 hciC
    have hsing : ({center i} : Finset α) ∩ C = {center i} :=
      Finset.inter_eq_left.mpr (Finset.singleton_subset_iff.mpr hciC)
    have hemp : ({center i} : Finset α) ∩ S = ∅ := by
      ext v; simp only [Finset.mem_inter, Finset.mem_singleton, Finset.notMem_empty, iff_false]
      rintro ⟨rfl, hvS⟩; exact hciNotS hvS
    rcases (hstar_spec i hi).2.2.2.2 with ⟨hA, hB⟩ | ⟨hA, hB⟩
    · dsimp [p, q_, x, y]; rw [hA, hB, hemp, hsing, Finset.card_empty, Finset.card_singleton]; ring
    · dsimp [p, q_, x, y]; rw [hA, hB, hemp, hsing, Finset.card_empty, Finset.card_singleton]; ring
  -- 1. Exact degree sum on `C` (in `ℚ`):
  have hdegC_exact : (2 : ℚ) * ∑ v ∈ C, (P.deg v : ℚ) =
      (k : ℚ) * ((k : ℚ) + 1) +
      2 * ∑ j ∈ I_nonstar, ((x j : ℚ) + (y j : ℚ) - (x j : ℚ) * (y j : ℚ)) := by
    have hsumC : ∑ v ∈ C, P.deg v =
        (k + ∑ i ∈ I_star, (leaves i ∩ C).card) + ∑ j ∈ I_nonstar, (x j + y j) := by
      rw [P.sum_deg_subset C, hsplit]
      congr 1
      change ∑ i ∈ I_star, (x i + y i) = _
      rw [Finset.sum_congr rfl hstar_C_inc, Finset.sum_add_distrib, Finset.sum_const,
        Nat.nsmul_eq_mul, mul_one]
    have hedgeC : 2 * (∑ i ∈ I_star, (leaves i ∩ C).card + ∑ j ∈ I_nonstar, x j * y j) =
        k * (k - 1) := by
      have he := P.edge_count_subset hCV
      rw [hC_card, hsplit] at he
      have hrew : ∑ i ∈ I_star, ((P.parts i).A ∩ C).card * ((P.parts i).B ∩ C).card =
          ∑ i ∈ I_star, (leaves i ∩ C).card := Finset.sum_congr rfl hstar_C_prod
      rw [hrew] at he
      exact he
    have hq1 : ∑ v ∈ C, (P.deg v : ℚ) =
        ((k : ℚ) + ∑ i ∈ I_star, ((leaves i ∩ C).card : ℚ)) +
        ∑ j ∈ I_nonstar, ((x j : ℚ) + (y j : ℚ)) := by
      exact_mod_cast hsumC
    have hq2 : (2 : ℚ) * (∑ i ∈ I_star, ((leaves i ∩ C).card : ℚ) +
        ∑ j ∈ I_nonstar, (x j : ℚ) * (y j : ℚ)) = (k : ℚ) * ((k : ℚ) - 1) := by
      have hcast : ((k - 1 : ℕ) : ℚ) = (k : ℚ) - 1 := by rw [Nat.cast_sub hk_pos]; simp
      have := congrArg (Nat.cast (R := ℚ)) hedgeC
      push_cast at this
      rwa [hcast] at this
    have hk_alg : (k : ℚ) * ((k : ℚ) - 1) + 2 * (k : ℚ) = (k : ℚ) * ((k : ℚ) + 1) := by ring
    rw [hq1]
    simp_rw [Finset.sum_sub_distrib, Finset.sum_add_distrib]
    linarith
  -- 2. Exact degree sum on `S` (in `ℚ`):
  have hdegS_exact : (2 : ℚ) * ∑ u ∈ S, (P.deg u : ℚ) =
      ((m : ℚ) + 1) * ((m : ℚ) + 2) - 2 + 2 * (k : ℚ) * ((m : ℚ) + 1) -
      2 * ∑ j ∈ I_nonstar, (((p j : ℚ) - 1) * ((q_ j : ℚ) - 1) +
        ((p j : ℚ) * (y j : ℚ) + (q_ j : ℚ) * (x j : ℚ))) := by
    have hsumS : ∑ u ∈ S, P.deg u =
        (∑ i ∈ I_star, (leaves i ∩ S).card) + ∑ j ∈ I_nonstar, (p j + q_ j) := by
      rw [P.sum_deg_subset S, hsplit]
      congr 1
      exact Finset.sum_congr rfl hstar_S_inc
    have hedgeS : 2 * ∑ j ∈ I_nonstar, p j * q_ j = (m + 1) * m := by
      have he := P.edge_count_subset hSV
      rw [hS_card, Nat.add_sub_cancel, hsplit] at he
      have h0 : ∑ i ∈ I_star, ((P.parts i).A ∩ S).card * ((P.parts i).B ∩ S).card = 0 :=
        Finset.sum_eq_zero hstar_S_prod
      rw [h0, zero_add] at he
      exact he
    have hcross : (∑ i ∈ I_star, (leaves i ∩ S).card) +
        ∑ j ∈ I_nonstar, (p j * y j + q_ j * x j) = (m + 1) * k := by
      have hc := P.cross_count_disjoint hSV hCV hCS_disj.symm
      rw [hS_card, hC_card, hsplit] at hc
      have hrew : ∑ i ∈ I_star,
          (((P.parts i).A ∩ S).card * ((P.parts i).B ∩ C).card +
           ((P.parts i).B ∩ S).card * ((P.parts i).A ∩ C).card) =
          ∑ i ∈ I_star, (leaves i ∩ S).card := Finset.sum_congr rfl hstar_SC_cross
      rw [hrew] at hc
      exact hc
    have hqS : ∑ u ∈ S, (P.deg u : ℚ) =
        (∑ i ∈ I_star, ((leaves i ∩ S).card : ℚ)) +
        ∑ j ∈ I_nonstar, ((p j : ℚ) + (q_ j : ℚ)) := by
      exact_mod_cast hsumS
    have hqE : (2 : ℚ) * ∑ j ∈ I_nonstar, (p j : ℚ) * (q_ j : ℚ) = ((m : ℚ) + 1) * (m : ℚ) := by
      exact_mod_cast hedgeS
    have hqC : (∑ i ∈ I_star, ((leaves i ∩ S).card : ℚ)) +
        ∑ j ∈ I_nonstar, ((p j : ℚ) * (y j : ℚ) + (q_ j : ℚ) * (x j : ℚ)) =
        ((m : ℚ) + 1) * (k : ℚ) := by
      exact_mod_cast hcross
    have hpq_id : ∑ j ∈ I_nonstar, ((p j : ℚ) + (q_ j : ℚ)) =
        (∑ j ∈ I_nonstar, (p j : ℚ) * (q_ j : ℚ)) + (m : ℚ) -
        ∑ j ∈ I_nonstar, ((p j : ℚ) - 1) * ((q_ j : ℚ) - 1) := by
      have hterm : ∀ j ∈ I_nonstar, ((p j : ℚ) + (q_ j : ℚ)) =
          (p j : ℚ) * (q_ j : ℚ) + 1 - ((p j : ℚ) - 1) * ((q_ j : ℚ) - 1) := fun j _ => by ring
      rw [Finset.sum_congr rfl hterm]
      simp_rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul,
        mul_one]
      rfl
    have hm_alg : ((m : ℚ) + 1) * (m : ℚ) + 2 * (m : ℚ) + 2 * (((m : ℚ) + 1) * (k : ℚ)) =
        ((m : ℚ) + 1) * ((m : ℚ) + 2) - 2 + 2 * (k : ℚ) * ((m : ℚ) + 1) := by ring
    rw [hqS, hpq_id]
    simp_rw [Finset.sum_add_distrib] at hqC ⊢
    linarith
  -- 3. Combined cross-term cancellation (from `nonstar_cross_nonneg`):
  have hcross_cancel :
      4 * ∑ j ∈ I_nonstar, ((x j : ℚ) + (y j : ℚ) - (x j : ℚ) * (y j : ℚ)) ≤
      2 * ∑ j ∈ I_nonstar, (((p j : ℚ) - 1) * ((q_ j : ℚ) - 1) +
        ((p j : ℚ) * (y j : ℚ) + (q_ j : ℚ) * (x j : ℚ))) := by
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_le_sum fun j hj => ?_
    have hns : (P.parts j).IsNonStar := (Finset.mem_filter.mp hj).2
    have hpq_j := hnonstar_pq j hj
    have hA_split : p j + x j = (P.parts j).A.card := by
      dsimp [p, x]
      have hdisj : Disjoint ((P.parts j).A ∩ S) ((P.parts j).A ∩ C) :=
        Finset.disjoint_left.mpr fun v h1 h2 =>
          Finset.disjoint_left.mp hCS_disj (Finset.mem_inter.mp h2).2 (Finset.mem_inter.mp h1).2
      have hunion : ((P.parts j).A ∩ S) ∪ ((P.parts j).A ∩ C) = (P.parts j).A := by
        ext v; simp only [Finset.mem_union, Finset.mem_inter]
        constructor
        · rintro (⟨h, _⟩ | ⟨h, _⟩) <;> exact h
        · intro hvA
          have hvV : v ∈ C ∪ S := hCS_union.symm ▸ (P.valid j).1 hvA
          rcases Finset.mem_union.mp hvV with hC | hS
          · exact Or.inr ⟨hvA, hC⟩
          · exact Or.inl ⟨hvA, hS⟩
      rw [← Finset.card_union_of_disjoint hdisj, hunion]
    have hB_split : q_ j + y j = (P.parts j).B.card := by
      dsimp [q_, y]
      have hdisj : Disjoint ((P.parts j).B ∩ S) ((P.parts j).B ∩ C) :=
        Finset.disjoint_left.mpr fun v h1 h2 =>
          Finset.disjoint_left.mp hCS_disj (Finset.mem_inter.mp h2).2 (Finset.mem_inter.mp h1).2
      have hunion : ((P.parts j).B ∩ S) ∪ ((P.parts j).B ∩ C) = (P.parts j).B := by
        ext v; simp only [Finset.mem_union, Finset.mem_inter]
        constructor
        · rintro (⟨h, _⟩ | ⟨h, _⟩) <;> exact h
        · intro hvB
          have hvV : v ∈ C ∪ S := hCS_union.symm ▸ (P.valid j).2.1 hvB
          rcases Finset.mem_union.mp hvV with hC | hS
          · exact Or.inr ⟨hvB, hC⟩
          · exact Or.inl ⟨hvB, hS⟩
      rw [← Finset.card_union_of_disjoint hdisj, hunion]
    rcases hns with ⟨hA2, hB2⟩
    have hne := nonstar_cross_nonneg (p j) (q_ j) (x j) (y j) hpq_j.1 hpq_j.2
      (by omega : 2 ≤ p j + x j) (by omega : 2 ≤ q_ j + y j)
    linarith
  -- 4. Master 2-chord polynomial lower bound for ANY `q0 : ℕ` (`PROOF.md L116`):
  have hmaster : ∀ q0 : ℕ,
      (-(m : ℚ) ^ 2 - 2 * (m : ℚ) * (q0 : ℚ) + 2 * (m : ℚ) * (V.card : ℚ) - 3 * (m : ℚ) +
        4 * (q0 : ℚ) * (V.card : ℚ) - 2 * (q0 : ℚ) - 2 * (V.card : ℚ) ^ 2 +
        8 * (V.card : ℚ)) / 8 ≤ (2 : ℚ) ^ q0 * P.vol := by
    intro q0
    have h2q0 : (0 : ℚ) < (2 : ℚ) ^ q0 := by positivity
    have hvol_split : P.vol = (∑ v ∈ C, ((2 : ℚ)⁻¹) ^ (P.deg v)) +
        (∑ u ∈ S, ((2 : ℚ)⁻¹) ^ (P.deg u)) := by
      unfold BicliquePartition.vol
      have hV_sum : ∑ v ∈ V, ((2 : ℚ)⁻¹) ^ (P.deg v) =
          ∑ v ∈ C ∪ S, ((2 : ℚ)⁻¹) ^ (P.deg v) := by
        congr 1; exact hCS_union.symm
      rw [hV_sum, Finset.sum_union hCS_disj]
    have hC_bound : ((2 : ℚ)⁻¹) ^ q0 *
        ∑ v ∈ C, (1 - ((P.deg v : ℚ) - (q0 : ℚ)) / 2) ≤
        ∑ v ∈ C, ((2 : ℚ)⁻¹) ^ (P.deg v) := by
      rw [Finset.mul_sum]; exact Finset.sum_le_sum fun v _ => chord_ineq q0 (P.deg v)
    have hS_bound : ((2 : ℚ)⁻¹) ^ (q0 + 1) *
        ∑ u ∈ S, (1 - ((P.deg u : ℚ) - ((q0 + 1 : ℕ) : ℚ)) / 2) ≤
        ∑ u ∈ S, ((2 : ℚ)⁻¹) ^ (P.deg u) := by
      rw [Finset.mul_sum]; exact Finset.sum_le_sum fun u _ => chord_ineq (q0 + 1) (P.deg u)
    have hC_mul : ∑ v ∈ C, (1 - ((P.deg v : ℚ) - (q0 : ℚ)) / 2) ≤
        (2 : ℚ) ^ q0 * ∑ v ∈ C, ((2 : ℚ)⁻¹) ^ (P.deg v) := by
      have hm := mul_le_mul_of_nonneg_left hC_bound (le_of_lt h2q0)
      rw [← mul_assoc, inv_pow, mul_inv_cancel₀ (ne_of_gt h2q0), one_mul] at hm
      exact hm
    have hS_mul : (1 / 2 : ℚ) * ∑ u ∈ S, (1 - ((P.deg u : ℚ) - ((q0 + 1 : ℕ) : ℚ)) / 2) ≤
        (2 : ℚ) ^ q0 * ∑ u ∈ S, ((2 : ℚ)⁻¹) ^ (P.deg u) := by
      have hm := mul_le_mul_of_nonneg_left hS_bound (le_of_lt h2q0)
      have hpow : (2 : ℚ) ^ q0 * ((2 : ℚ)⁻¹) ^ (q0 + 1) = 1 / 2 := by
        rw [pow_succ, ← mul_assoc, inv_pow, mul_inv_cancel₀ (ne_of_gt h2q0)]; norm_num
      rw [← mul_assoc, hpow] at hm
      exact hm
    have hC_eval : ∑ v ∈ C, (1 - ((P.deg v : ℚ) - (q0 : ℚ)) / 2) =
        (k : ℚ) * (1 + (q0 : ℚ) / 2) - (∑ v ∈ C, (P.deg v : ℚ)) / 2 := by
      simp_rw [sub_div, Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, nsmul_eq_mul,
        mul_one, hC_card]
      ring
    have hS_eval : ∑ u ∈ S, (1 - ((P.deg u : ℚ) - ((q0 + 1 : ℕ) : ℚ)) / 2) =
        ((m : ℚ) + 1) * (1 + ((q0 : ℚ) + 1) / 2) - (∑ u ∈ S, (P.deg u : ℚ)) / 2 := by
      simp_rw [sub_div, Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, nsmul_eq_mul,
        mul_one, hS_card]
      push_cast
      ring
    have hkm_q : (k : ℚ) = (V.card : ℚ) - 1 - (m : ℚ) := by
      have hcast : ((V.card - 1 : ℕ) : ℚ) = (V.card : ℚ) - 1 := by
        rw [Nat.cast_sub (by omega)]; simp
      have := congrArg (Nat.cast (R := ℚ)) hkm
      push_cast at this
      linarith
    rw [hvol_split, mul_add]
    rw [hC_eval] at hC_mul
    rw [hS_eval] at hS_mul
    have hlin : (k : ℚ) * (1 + (q0 : ℚ) / 2) +
        (1 / 2 : ℚ) * (((m : ℚ) + 1) * (1 + ((q0 : ℚ) + 1) / 2)) -
        (1 / 4 : ℚ) * ((k : ℚ) * ((k : ℚ) + 1)) -
        (1 / 8 : ℚ) * (((m : ℚ) + 1) * ((m : ℚ) + 2) - 2 + 2 * (k : ℚ) * ((m : ℚ) + 1)) ≤
        (2 : ℚ) ^ q0 * ∑ v ∈ C, ((2 : ℚ)⁻¹) ^ (P.deg v) +
        (2 : ℚ) ^ q0 * ∑ u ∈ S, ((2 : ℚ)⁻¹) ^ (P.deg u) := by
      linarith [hC_mul, hS_mul, hdegC_exact, hdegS_exact, hcross_cancel]
    have hpoly : (-(m : ℚ) ^ 2 - 2 * (m : ℚ) * (q0 : ℚ) + 2 * (m : ℚ) * (V.card : ℚ) -
        3 * (m : ℚ) + 4 * (q0 : ℚ) * (V.card : ℚ) - 2 * (q0 : ℚ) - 2 * (V.card : ℚ) ^ 2 +
        8 * (V.card : ℚ)) / 8 =
        (k : ℚ) * (1 + (q0 : ℚ) / 2) +
        (1 / 2 : ℚ) * (((m : ℚ) + 1) * (1 + ((q0 : ℚ) + 1) / 2)) -
        (1 / 4 : ℚ) * ((k : ℚ) * ((k : ℚ) + 1)) -
        (1 / 8 : ℚ) * (((m : ℚ) + 1) * ((m : ℚ) + 2) - 2 + 2 * (k : ℚ) * ((m : ℚ) + 1)) := by
      rw [hkm_q]; ring
    linarith
  -- 5. Evaluate the three subcases (`PROOF.md L118–129`):
  by_cases heven : V.card % 2 = 0
  · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t := ⟨V.card / 2, by omega⟩
    have ht2 : 2 ≤ t := by omega
    have hm_le : m ≤ 2 * t - 2 := by omega
    have h0 := hmaster (t - 1)
    have hcast_t : ((t - 1 : ℕ) : ℚ) = (t : ℚ) - 1 := by rw [Nat.cast_sub (by omega)]; simp
    have hVcard_q : (V.card : ℚ) = 2 * (t : ℚ) := by exact_mod_cast ht
    rw [hcast_t, hVcard_q] at h0
    have hfactor :
        ((m : ℚ) - 1) * (2 * (t : ℚ) - 2 - (m : ℚ)) + 8 * (t : ℚ) =
        -(m : ℚ) ^ 2 - 2 * (m : ℚ) * ((t : ℚ) - 1) + 2 * (m : ℚ) * (2 * (t : ℚ)) -
          3 * (m : ℚ) + 4 * ((t : ℚ) - 1) * (2 * (t : ℚ)) - 2 * ((t : ℚ) - 1) -
          2 * (2 * (t : ℚ)) ^ 2 + 8 * (2 * (t : ℚ)) := by
      ring
    have hprod_nn : (0 : ℚ) ≤ ((m : ℚ) - 1) * (2 * (t : ℚ) - 2 - (m : ℚ)) := by
      have h1 : (1 : ℚ) ≤ (m : ℚ) := by exact_mod_cast hm_pos
      have h2 : (m : ℚ) ≤ 2 * (t : ℚ) - 2 := by
        have := (Nat.cast_le (α := ℚ)).mpr hm_le
        rw [Nat.cast_sub (by omega)] at this
        push_cast at this
        exact this
      nlinarith
    have hge_t : (t : ℚ) ≤ (2 : ℚ) ^ (t - 1) * P.vol := by linarith
    have hVmin_mul : (2 : ℚ) ^ (t - 1) * Vmin V.card =
        (2 * (t : ℚ) - 1) / 2 + ((2 : ℚ)⁻¹) ^ t := by
      rw [ht, Vmin_even]
      have h1 : (2 : ℚ) ^ (t - 1) * ((2 : ℚ)⁻¹) ^ t = 1 / 2 := by
        have ht_eq : ((2 : ℚ)⁻¹) ^ t = ((2 : ℚ)⁻¹) ^ (t - 1) * (2 : ℚ)⁻¹ := by
          rw [← pow_succ]; congr 1; omega
        rw [ht_eq, ← mul_assoc, inv_pow,
          mul_inv_cancel₀ (by positivity : (2 : ℚ) ^ (t - 1) ≠ 0)]; norm_num
      have h2 : (2 : ℚ) ^ (t - 1) * ((2 : ℚ)⁻¹) ^ (2 * t - 1) = ((2 : ℚ)⁻¹) ^ t := by
        rw [show 2 * t - 1 = (t - 1) + t by omega, pow_add, ← mul_assoc, inv_pow,
          mul_inv_cancel₀ (by positivity : (2 : ℚ) ^ (t - 1) ≠ 0), one_mul]
      rw [mul_add, mul_left_comm, h1, h2]; ring
    have hstrict : (2 : ℚ) ^ (t - 1) * Vmin V.card < (2 : ℚ) ^ (t - 1) * P.vol := by
      have hq := two_inv_pow_le_quarter t ht2
      linarith
    exact lt_of_mul_lt_mul_left hstrict (by positivity : (0 : ℚ) ≤ (2 : ℚ) ^ (t - 1))
  · obtain ⟨t, ht⟩ : ∃ t, V.card = 2 * t + 1 := ⟨V.card / 2, by omega⟩
    have ht2 : 2 ≤ t := by omega
    have hVcard_q : (V.card : ℚ) = 2 * (t : ℚ) + 1 := by exact_mod_cast ht
    by_cases hm_top : m = 2 * t - 1
    · -- Subcase `r = 2t + 1, m = 2t - 1 (k = 1), q0 = t - 1`:
      have h0 := hmaster (t - 1)
      have hcast_t : ((t - 1 : ℕ) : ℚ) = (t : ℚ) - 1 := by rw [Nat.cast_sub (by omega)]; simp
      have hcast_m : (m : ℚ) = 2 * (t : ℚ) - 1 := by
        rw [hm_top, Nat.cast_sub (by omega)]; push_cast; ring
      rw [hcast_t, hVcard_q, hcast_m] at h0
      have hge : (3 * (t : ℚ) + 1) / 4 ≤ (2 : ℚ) ^ (t - 1) * P.vol := by
        have hid : (-(2 * (t : ℚ) - 1) ^ 2 - 2 * (2 * (t : ℚ) - 1) * ((t : ℚ) - 1) +
            2 * (2 * (t : ℚ) - 1) * (2 * (t : ℚ) + 1) - 3 * (2 * (t : ℚ) - 1) +
            4 * ((t : ℚ) - 1) * (2 * (t : ℚ) + 1) - 2 * ((t : ℚ) - 1) -
            2 * (2 * (t : ℚ) + 1) ^ 2 + 8 * (2 * (t : ℚ) + 1)) / 8 =
            (3 * (t : ℚ) + 1) / 4 := by
          ring
        linarith
      have hVmin_mul : (2 : ℚ) ^ (t - 1) * Vmin V.card =
          3 * (t : ℚ) / 4 + ((2 : ℚ)⁻¹) ^ (t + 1) := by
        rw [ht, Vmin_odd_alt]
        have h1 : (2 : ℚ) ^ (t - 1) * ((2 : ℚ)⁻¹) ^ t = 1 / 2 := by
          have ht_eq : ((2 : ℚ)⁻¹) ^ t = ((2 : ℚ)⁻¹) ^ (t - 1) * (2 : ℚ)⁻¹ := by
            rw [← pow_succ]; congr 1; omega
          rw [ht_eq, ← mul_assoc, inv_pow,
            mul_inv_cancel₀ (by positivity : (2 : ℚ) ^ (t - 1) ≠ 0)]; norm_num
        have h2 : (2 : ℚ) ^ (t - 1) * ((2 : ℚ)⁻¹) ^ (2 * t) = ((2 : ℚ)⁻¹) ^ (t + 1) := by
          rw [show 2 * t = (t - 1) + (t + 1) by omega, pow_add, ← mul_assoc, inv_pow,
            mul_inv_cancel₀ (by positivity : (2 : ℚ) ^ (t - 1) ≠ 0), one_mul]
        rw [mul_add, mul_left_comm, h1, h2]; ring
      have hstrict : (2 : ℚ) ^ (t - 1) * Vmin V.card < (2 : ℚ) ^ (t - 1) * P.vol := by
        have hq : ((2 : ℚ)⁻¹) ^ (t + 1) ≤ 1 / 8 := by
          rw [pow_succ]; linarith [two_inv_pow_le_quarter t ht2]
        linarith
      exact lt_of_mul_lt_mul_left hstrict (by positivity : (0 : ℚ) ≤ (2 : ℚ) ^ (t - 1))
    · -- Subcase `r = 2t + 1, 1 ≤ m ≤ 2t - 2, q0 = t`:
      have hm_le : m ≤ 2 * t - 2 := by omega
      have h0 := hmaster t
      rw [hVcard_q] at h0
      have hfactor :
          ((m : ℚ) - 1) * (2 * (t : ℚ) - 2 - (m : ℚ)) + 12 * (t : ℚ) + 4 =
          -(m : ℚ) ^ 2 - 2 * (m : ℚ) * (t : ℚ) + 2 * (m : ℚ) * (2 * (t : ℚ) + 1) -
            3 * (m : ℚ) + 4 * (t : ℚ) * (2 * (t : ℚ) + 1) - 2 * (t : ℚ) -
            2 * (2 * (t : ℚ) + 1) ^ 2 + 8 * (2 * (t : ℚ) + 1) := by
        ring
      have hprod_nn : (0 : ℚ) ≤ ((m : ℚ) - 1) * (2 * (t : ℚ) - 2 - (m : ℚ)) := by
        have h1 : (1 : ℚ) ≤ (m : ℚ) := by exact_mod_cast hm_pos
        have h2 : (m : ℚ) ≤ 2 * (t : ℚ) - 2 := by
          have := (Nat.cast_le (α := ℚ)).mpr hm_le
          rw [Nat.cast_sub (by omega)] at this
          push_cast at this
          exact this
        nlinarith
      have hge : (3 * (t : ℚ) + 1) / 2 ≤ (2 : ℚ) ^ t * P.vol := by linarith
      have hVmin_mul : (2 : ℚ) ^ t * Vmin V.card =
          3 * (t : ℚ) / 2 + ((2 : ℚ)⁻¹) ^ t := by
        rw [ht, Vmin_odd_alt]
        have h1 : (2 : ℚ) ^ t * ((2 : ℚ)⁻¹) ^ t = 1 := by
          rw [inv_pow, mul_inv_cancel₀ (by positivity : (2 : ℚ) ^ t ≠ 0)]
        have h2 : (2 : ℚ) ^ t * ((2 : ℚ)⁻¹) ^ (2 * t) = ((2 : ℚ)⁻¹) ^ t := by
          rw [show 2 * t = t + t by omega, pow_add, ← mul_assoc, inv_pow,
            mul_inv_cancel₀ (by positivity : (2 : ℚ) ^ t ≠ 0), one_mul]
        rw [mul_add, mul_left_comm, h1, h2]; ring
      have hstrict : (2 : ℚ) ^ t * Vmin V.card < (2 : ℚ) ^ t * P.vol := by
        have hq := two_inv_pow_le_quarter t ht2
        linarith
      exact lt_of_mul_lt_mul_left hstrict (by positivity : (0 : ℚ) ≤ (2 : ℚ) ^ t)

/-- Combined Step 4: for any `|V| ≥ 4` and any partition with at least one non-star biclique,
`Vmin |V| < P.vol` strictly. -/
theorem nonstar_strict_lower_bound {α : Type*} [DecidableEq α] {V : Finset α}
    (hV : 4 ≤ V.card) (P : BicliquePartition V (V.card - 1))
    (hnonstar : ∃ j : Fin (V.card - 1), (P.parts j).IsNonStar) :
    Vmin V.card < P.vol := by
  let I_star := Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsStar
  let I_nonstar := Finset.univ.filter fun i : Fin (V.card - 1) => (P.parts i).IsNonStar
  have hm_pos : 1 ≤ I_nonstar.card := by
    obtain ⟨j, hj⟩ := hnonstar
    exact Finset.card_pos.mpr ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ j, hj⟩⟩
  by_cases hk0 : I_star.card = 0
  · refine case4a_strict_lower_bound hV P fun i => ?_
    rw [Biclique.isNonStar_iff_not_isStar (P.valid i)]
    intro hst
    have hpos : 0 < I_star.card :=
      Finset.card_pos.mpr ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ i, hst⟩⟩
    omega
  · exact case4b_strict_lower_bound hV P (by dsimp only [I_star] at hk0; omega) hm_pos

end NonStarStrictSuboptimality

/-! ## Section 6: Main Theorems, Uniqueness Notes, Anti-Vacuity Sanity Checks & Axiom Audit -/

section MainTheoremsAndSanity

/-- **Main Theorem Part 1 (Universal Lower Bound, all `r ≥ 1`):**
Every `(|V| - 1)`-biclique partition `P` of `K_V` (`|V| ≥ 1`) satisfies `Vmin |V| ≤ P.vol`. -/
theorem sloan_min_volume_lower_bound {α : Type*} [DecidableEq α] {V : Finset α}
    (hV : 1 ≤ V.card) (P : BicliquePartition V (V.card - 1)) :
    Vmin V.card ≤ P.vol := by
  by_cases hall_star : ∀ i : Fin (V.card - 1), (P.parts i).IsStar
  · exact (m_zero_lower_bound_and_iff hV P hall_star).1
  · push Not at hall_star
    obtain ⟨j, hj⟩ := hall_star
    have hj_ns : (P.parts j).IsNonStar := (Biclique.isNonStar_iff_not_isStar (P.valid j)).mpr hj
    have hV4 : 4 ≤ V.card := by
      have hdisj := (P.valid j).2.2.1
      have hsub : (P.parts j).A ∪ (P.parts j).B ⊆ V :=
        Finset.union_subset (P.valid j).1 (P.valid j).2.1
      have hcard := Finset.card_le_card hsub
      rw [Finset.card_union_of_disjoint hdisj] at hcard
      rcases hj_ns with ⟨hA2, hB2⟩
      omega
    exact le_of_lt (nonstar_strict_lower_bound hV4 P ⟨j, hj_ns⟩)

/-- **Main Theorem Part 2 (Tightness, all `r ≥ 1`):**
For every `r ≥ 1`, there exists an `(r - 1)`-biclique partition of `K_r` (`Fin r`) achieving
volume `Vmin r`. -/
theorem sloan_min_volume_achieved (r : ℕ) (hr : 1 ≤ r) :
    ∃ P : BicliquePartition (Finset.univ : Finset (Fin r)) (r - 1),
      P.vol = Vmin r := by
  have hcard : (Finset.univ : Finset (Fin r)).card = r := by simp
  obtain ⟨P, _, hvol⟩ := exists_min_volume_partition (V := (Finset.univ : Finset (Fin r))) (by omega)
  refine ⟨P.castN (by rw [hcard]), ?_⟩
  rw [BicliquePartition.castN_vol, hvol, hcard]

/-- **Main Theorem Part 3 (Exact `iff` Characterization for all `|V| ≥ 3`, indeed all `|V| ≥ 1`):**
An `(|V| - 1)`-biclique partition `P` of `K_V` achieves `P.vol = Vmin |V|` **if and only if**
`P` is an almost-regular star-tournament partition (`IsStarTournamentPartition P`). -/
theorem sloan_min_volume_iff {α : Type*} [DecidableEq α] {V : Finset α}
    (hV : 3 ≤ V.card) (P : BicliquePartition V (V.card - 1)) :
    P.vol = Vmin V.card ↔ IsStarTournamentPartition P := by
  by_cases hall_star : ∀ i : Fin (V.card - 1), (P.parts i).IsStar
  · exact (m_zero_lower_bound_and_iff (by omega) P hall_star).2
  · push Not at hall_star
    obtain ⟨j, hj⟩ := hall_star
    have hj_ns : (P.parts j).IsNonStar := (Biclique.isNonStar_iff_not_isStar (P.valid j)).mpr hj
    have hV4 : 4 ≤ V.card := by
      have hdisj := (P.valid j).2.2.1
      have hsub : (P.parts j).A ∪ (P.parts j).B ⊆ V :=
        Finset.union_subset (P.valid j).1 (P.valid j).2.1
      have hcard := Finset.card_le_card hsub
      rw [Finset.card_union_of_disjoint hdisj] at hcard
      rcases hj_ns with ⟨hA2, hB2⟩
      omega
    have hlt : Vmin V.card < P.vol := nonstar_strict_lower_bound hV4 P ⟨j, hj_ns⟩
    constructor
    · intro heq; exact absurd heq (ne_of_gt hlt)
    · rintro ⟨u', hu', T', halm', σ', hmatch'⟩
      have heq := (starTournamentPartition_deg_and_vol P u' hu' T' σ' hmatch').2.2 halm'
      exact absurd heq (ne_of_gt hlt)

/-- Main characterization specialized verbatim to `K_r` on `Fin r` (`r ≥ 3`). -/
theorem sloan_min_volume_fin_iff (r : ℕ) (hr : 3 ≤ r)
    (P : BicliquePartition (Finset.univ : Finset (Fin r)) (r - 1)) :
    Vmin r ≤ P.vol ∧
    (P.vol = Vmin r ↔
      ∃ (u_star : Fin r) (T : TournamentOn ((Finset.univ : Finset (Fin r)).erase u_star)),
        IsAlmostRegular T ∧
        ∃ (σ : {v : Fin r // v ∈ (Finset.univ : Finset (Fin r)).erase u_star} ≃ Fin (r - 1)),
          ∀ v, (P.parts (σ v)).SameUnordered ⟨{v.1}, insert u_star (T.outNeighbors v.1)⟩) := by
  have hcard : (Finset.univ : Finset (Fin r)).card = r := by simp
  have hcast : r - 1 = (Finset.univ : Finset (Fin r)).card - 1 := by rw [hcard]
  let P' := P.castN hcast
  have hvol_eq : P'.vol = P.vol := P.castN_vol hcast
  have hlb := sloan_min_volume_lower_bound (by omega : 1 ≤ (Finset.univ : Finset (Fin r)).card) P'
  have hiff := sloan_min_volume_iff (by omega : 3 ≤ (Finset.univ : Finset (Fin r)).card) P'
  rw [hvol_eq, hcard] at hlb hiff
  refine ⟨hlb, ?_⟩
  rw [hiff]
  unfold IsStarTournamentPartition
  let eFin : Fin ((Finset.univ : Finset (Fin r)).card - 1) ≃ Fin (r - 1) :=
    { toFun := Fin.cast hcast.symm
      invFun := Fin.cast hcast
      left_inv := fun _ => Fin.ext rfl
      right_inv := fun _ => Fin.ext rfl }
  constructor
  · rintro ⟨u_star, _, T, halm, σ, hm⟩
    exact ⟨u_star, T, halm, σ.trans eFin, fun v => hm v⟩
  · rintro ⟨u_star, T, halm, σ, hm⟩
    refine ⟨u_star, Finset.mem_univ u_star, T, halm, σ.trans eFin.symm, fun v => ?_⟩
    change (P.parts (Fin.cast hcast.symm (Fin.cast hcast (σ v)))).SameUnordered _
    have heq : Fin.cast hcast.symm (Fin.cast hcast (σ v)) = σ v := Fin.ext rfl
    rw [heq]
    exact hm v

/-- **Base Case `r = 1` Uniqueness (`PROOF.md L20, L34`):**
Every `0`-biclique partition of `K_1` has empty biclique family and volume `1 = Vmin 1`. -/
theorem sloan_r1_unique (P : BicliquePartition (Finset.univ : Finset (Fin 1)) 0) :
    P.vol = 1 ∧ Vmin 1 = 1 ∧ (∀ _ : Fin 0, False) := by
  refine ⟨?_, by unfold Vmin; norm_num, fun i => Fin.elim0 i⟩
  unfold BicliquePartition.vol BicliquePartition.deg
  simp

/-- **Base Case `r = 2` Uniqueness (`PROOF.md L20, L34`):**
Every `1`-biclique partition of `K_2` consists uniquely of `K_{1,1}` (`({0}, {1})`) and has
volume `1 = Vmin 2`. -/
theorem sloan_r2_unique (P : BicliquePartition (Finset.univ : Finset (Fin 2)) 1) :
    P.vol = 1 ∧ Vmin 2 = 1 ∧ (P.parts 0).SameUnordered ⟨{0}, {1}⟩ := by
  have hcov : (P.parts 0).Covers 0 1 := by
    obtain ⟨i, hi, _⟩ := P.exact_cover 0 (Finset.mem_univ _) 1 (Finset.mem_univ _) (by decide)
    have : i = 0 := Subsingleton.elim i 0
    rwa [← this]
  have hdisj := (P.valid 0).2.2.1
  have hsame : (P.parts 0).SameUnordered ⟨{0}, {1}⟩ := by
    rcases hcov with ⟨h0A, h1B⟩ | ⟨h0B, h1A⟩
    · have h1nA : (1 : Fin 2) ∉ (P.parts 0).A := fun h => Finset.disjoint_left.mp hdisj h h1B
      have h0nB : (0 : Fin 2) ∉ (P.parts 0).B := fun h => Finset.disjoint_left.mp hdisj h0A h
      left
      constructor
      · ext x; fin_cases x
        · simp [h0A]
        · simp [h1nA]
      · ext x; fin_cases x
        · simp [h0nB]
        · simp [h1B]
    · have h0nA : (0 : Fin 2) ∉ (P.parts 0).A := fun h => Finset.disjoint_left.mp hdisj h h0B
      have h1nB : (1 : Fin 2) ∉ (P.parts 0).B := fun h => Finset.disjoint_left.mp hdisj h1A h
      right
      constructor
      · ext x; fin_cases x
        · simp [h0nA]
        · simp [h1A]
      · ext x; fin_cases x
        · simp [h0B]
        · simp [h1nB]
  have hdeg : ∀ v : Fin 2, P.deg v = 1 := fun v => by
    unfold BicliquePartition.deg
    have hcont : (P.parts 0).Contains v := by
      rw [Biclique.sameUnordered_contains_iff hsame]
      fin_cases v
      · left; simp
      · right; simp
    have hall : (Finset.univ.filter fun i : Fin 1 => (P.parts i).Contains v) = {0} := by
      ext i; fin_cases i; simp [hcont]
    rw [hall, Finset.card_singleton]
  refine ⟨?_, by unfold Vmin; norm_num, hsame⟩
  unfold BicliquePartition.vol
  simp [hdeg]

/-- **Uniqueness Note for `r ≥ 4` (`PROOF.md L28`):**
In any minimal-volume `(|V| - 1)`-biclique partition of `K_V` with `|V| ≥ 4`, NO biclique is
`K_{1,1}` (every biclique has one side of size `1` and the other of size `≥ 2`), and the universal
leaf `u*` and tournament `T` are uniquely determined by `P`. -/
theorem sloan_r_ge_4_unique_u_star_and_tournament {α : Type*} [DecidableEq α] {V : Finset α}
    (hV : 4 ≤ V.card) (P : BicliquePartition V (V.card - 1)) (hmin : P.vol = Vmin V.card) :
    (∀ i : Fin (V.card - 1), 2 ≤ (P.parts i).A.card ∨ 2 ≤ (P.parts i).B.card) ∧
    (∀ (u₁ : α) (_ : u₁ ∈ V) (T₁ : TournamentOn (V.erase u₁))
       (_ : IsAlmostRegular T₁)
       (σ₁ : {v : α // v ∈ V.erase u₁} ≃ Fin (V.card - 1))
       (_ : ∀ v, (P.parts (σ₁ v)).SameUnordered ⟨{v.1}, insert u₁ (T₁.outNeighbors v.1)⟩)
       (u₂ : α) (_ : u₂ ∈ V) (T₂ : TournamentOn (V.erase u₂))
       (_ : IsAlmostRegular T₂)
       (σ₂ : {v : α // v ∈ V.erase u₂} ≃ Fin (V.card - 1))
       (_ : ∀ v, (P.parts (σ₂ v)).SameUnordered ⟨{v.1}, insert u₂ (T₂.outNeighbors v.1)⟩),
       u₁ = u₂ ∧ ∀ v ∈ V.erase u₁, ∀ w ∈ V.erase u₁, T₁.adj v w ↔ T₂.adj v w) := by
  have hleaf_ge2 : ∀ (u : α) (hu : u ∈ V) (T : TournamentOn (V.erase u))
      (_ : IsAlmostRegular T) (v : α) (hv : v ∈ V.erase u),
      2 ≤ (insert u (T.outNeighbors v)).card := by
    intro u hu T halm v hv
    have hnot : u ∉ T.outNeighbors v := fun hm =>
      (Finset.mem_erase.mp (Finset.mem_filter.mp hm).1).1 rfl
    rw [Finset.card_insert_of_notMem hnot]
    have hScard : (V.erase u).card = V.card - 1 := Finset.card_erase_of_mem hu
    -- `inDeg v + outDeg v = |V \ {u}| - 1 = V.card - 2`:
    have hio : T.inDeg v + T.outDeg v = (V.erase u).card - 1 := by
      unfold TournamentOn.inDeg TournamentOn.outDeg TournamentOn.outNeighbors
      have hdisj : Disjoint ((V.erase u).filter fun w => T.adj w v)
          ((V.erase u).filter fun w => T.adj v w) :=
        Finset.disjoint_left.mpr fun w h1 h2 =>
          T.asym w (Finset.mem_filter.mp h1).1 v hv
            (Finset.mem_filter.mp h1).2 (Finset.mem_filter.mp h2).2
      have hunion : ((V.erase u).filter fun w => T.adj w v) ∪
          ((V.erase u).filter fun w => T.adj v w) = (V.erase u).erase v := by
        ext w
        simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_erase]
        constructor
        · rintro (⟨hw, h⟩ | ⟨hw, h⟩)
          · exact ⟨fun heq => T.irrefl v hv (heq ▸ h), hw⟩
          · exact ⟨fun heq => T.irrefl v hv (heq ▸ h), hw⟩
        · rintro ⟨hne, hw⟩
          rcases T.total w (Finset.mem_erase.mpr hw) v hv hne with h | h
          · exact Or.inl ⟨hw, h⟩
          · exact Or.inr ⟨hw, h⟩
      rw [← Finset.card_union_of_disjoint hdisj, hunion, Finset.card_erase_of_mem hv]
    have hin := halm v hv
    unfold TournamentOn.outDeg at hio
    omega
  constructor
  · intro i
    obtain ⟨u_star, hu, T, halm, σ, hmatch⟩ := (sloan_min_volume_iff (by omega) P).mp hmin
    have hm := hmatch (σ.symm i)
    rw [Equiv.apply_symm_apply] at hm
    have hge2 := hleaf_ge2 u_star hu T halm (σ.symm i).1 (σ.symm i).2
    rcases hm with ⟨_, hB⟩ | ⟨hA, _⟩
    · right; rw [hB]; exact hge2
    · left; rw [hA]; exact hge2
  · intro u₁ hu₁ T₁ halm₁ σ₁ hmatch₁ u₂ hu₂ T₂ halm₂ σ₂ hmatch₂
    have hd1 := starTournamentPartition_deg_and_vol P u₁ hu₁ T₁ σ₁ hmatch₁
    have hd2 := starTournamentPartition_deg_and_vol P u₂ hu₂ T₂ σ₂ hmatch₂
    have hu_eq : u₁ = u₂ := by
      by_contra hne
      have hu2_in : u₂ ∈ V.erase u₁ := Finset.mem_erase.mpr ⟨Ne.symm hne, hu₂⟩
      have hdeg_u2_1 := hd1.2.1 u₂ hu2_in
      have hdeg_u2_2 := hd2.1
      have hin := halm₁ u₂ hu2_in
      have hScard : (V.erase u₁).card = V.card - 1 := Finset.card_erase_of_mem hu₁
      omega
    subst hu_eq
    refine ⟨rfl, fun v hv w hw => ?_⟩
    -- Since no star is `K_{1,1}`, `σ₁ ⟨v, hv⟩ = σ₂ ⟨v, hv⟩`:
    have hσ_eq : σ₁ ⟨v, hv⟩ = σ₂ ⟨v, hv⟩ := by
      let i := σ₁ ⟨v, hv⟩
      let w' := σ₂.symm i
      have hm1 : (P.parts i).SameUnordered ⟨{v}, insert u₁ (T₁.outNeighbors v)⟩ := hmatch₁ ⟨v, hv⟩
      have hm2 : (P.parts i).SameUnordered ⟨{w'.1}, insert u₁ (T₂.outNeighbors w'.1)⟩ := by
        simpa [w'] using hmatch₂ w'
      have hsame := Biclique.sameUnordered_trans (Biclique.sameUnordered_symm hm1) hm2
      have hge1 := hleaf_ge2 u₁ hu₁ T₁ halm₁ v hv
      have hge2 := hleaf_ge2 u₁ hu₁ T₂ halm₂ w'.1 w'.2
      have hvw' : v = w'.1 := by
        rcases hsame with ⟨hA, _⟩ | ⟨hA, _⟩
        · dsimp only at hA
          exact Finset.singleton_injective hA
        · dsimp only at hA
          have hcard := congrArg Finset.card hA
          rw [Finset.card_singleton] at hcard
          omega
      have hsub : (⟨v, hv⟩ : {x // x ∈ V.erase u₁}) = w' := Subtype.ext hvw'
      calc σ₁ ⟨v, hv⟩ = i := rfl
        _ = σ₂ w' := (Equiv.apply_symm_apply σ₂ i).symm
        _ = σ₂ ⟨v, hv⟩ := by rw [← hsub]
    have hsame := Biclique.sameUnordered_trans
      (Biclique.sameUnordered_symm (hmatch₁ ⟨v, hv⟩)) (hσ_eq ▸ hmatch₂ ⟨v, hv⟩)
    have hge2 := hleaf_ge2 u₁ hu₁ T₂ halm₂ v hv
    have hL_eq : insert u₁ (T₁.outNeighbors v) = insert u₁ (T₂.outNeighbors v) := by
      rcases hsame with ⟨_, hB⟩ | ⟨hA, _⟩
      · dsimp only at hB; exact hB
      · dsimp only at hA
        have hcard := congrArg Finset.card hA
        rw [Finset.card_singleton] at hcard
        omega
    have hwne : w ≠ u₁ := (Finset.mem_erase.mp hw).1
    have hmem : w ∈ insert u₁ (T₁.outNeighbors v) ↔ w ∈ insert u₁ (T₂.outNeighbors v) := by
      rw [hL_eq]
    simp only [Finset.mem_insert, hwne, false_or, TournamentOn.outNeighbors, Finset.mem_filter,
      hw, true_and] at hmem
    exact hmem

/-! ### Anti-Vacuity Sanity Checks -/

/-- **Sanity Check 1:** Exact values of `Vmin r` for `r = 1..6` (`PROOF.md`, `verify.py`). -/
theorem sanity_Vmin_small :
    Vmin 1 = 1 ∧ Vmin 2 = 1 ∧ Vmin 3 = 1 ∧
    Vmin 4 = 7 / 8 ∧ Vmin 5 = 13 / 16 ∧ Vmin 6 = 21 / 32 := by
  unfold Vmin
  norm_num

private lemma existsUnique_of_fin_decide {n : ℕ} {P : Fin n → Prop} [DecidablePred P]
    (h : (Finset.univ.filter P).card = 1) : ∃! i : Fin n, P i := by
  obtain ⟨i, hi⟩ := Finset.card_eq_one.mp h
  refine ⟨i, (Finset.mem_filter.mp (hi ▸ Finset.mem_singleton_self i)).2, fun j hj => ?_⟩
  exact Finset.mem_singleton.mp (hi ▸ Finset.mem_filter.mpr ⟨Finset.mem_univ j, hj⟩)

/-- **Sanity Check 2 (`ECCC TR05-023` p. 13 Laborde `K_4` witness):**
`({0},{2,3}), ({1},{0,3}), ({2},{1,3})` is a valid `3`-biclique partition of `K_4`, satisfies
`IsStarTournamentPartition`, and achieves `vol = 7 / 8 = Vmin 4`. -/
def labordeK4 : BicliquePartition (Finset.univ : Finset (Fin 4)) 3 where
  parts := fun i => match i with
    | ⟨0, _⟩ => ⟨{0}, {2, 3}⟩
    | ⟨1, _⟩ => ⟨{1}, {0, 3}⟩
    | ⟨2, _⟩ => ⟨{2}, {1, 3}⟩
  valid := fun i => by
    fin_cases i <;>
      exact ⟨Finset.subset_univ _, Finset.subset_univ _,
        Finset.disjoint_left.mpr (by decide),
        Finset.card_pos.mp (by decide),
        Finset.card_pos.mp (by decide)⟩
  exact_cover := fun u _ v _ huv => by
    fin_cases u <;> fin_cases v
    all_goals first
      | exact absurd rfl huv
      | exact existsUnique_of_fin_decide (by decide)

theorem sanity_laborde_K4 :
    labordeK4.vol = 7 / 8 ∧
    labordeK4.vol = Vmin 4 ∧
    IsStarTournamentPartition (labordeK4.castN (by decide)) := by
  have hdeg : labordeK4.deg 0 = 2 ∧ labordeK4.deg 1 = 2 ∧
      labordeK4.deg 2 = 2 ∧ labordeK4.deg 3 = 3 := by decide
  have hvol : labordeK4.vol = 7 / 8 := by
    unfold BicliquePartition.vol
    rw [Fin.sum_univ_four, hdeg.1, hdeg.2.1, hdeg.2.2.1, hdeg.2.2.2]
    norm_num
  have hV4 : Vmin 4 = 7 / 8 := by unfold Vmin; norm_num
  refine ⟨hvol, hvol.trans hV4.symm, ?_⟩
  refine (sloan_min_volume_iff (V := (Finset.univ : Finset (Fin 4))) (by decide)
    (labordeK4.castN (by decide))).mp ?_
  have hc : (Finset.univ : Finset (Fin 4)).card = 4 := by decide
  rw [BicliquePartition.castN_vol, hvol, hc, hV4]

/-- **Sanity Check 3 (Non-star `K_4` partition strictly exceeds `Vmin 4 = 7/8`):**
`({0,1},{2,3}), ({0},{1}), ({2},{3})` (`m = 1, k = 2`) is a valid `3`-biclique partition of `K_4`
with volume `1 > 7 / 8 = Vmin 4`, witnessing non-vacuity of `m ≥ 1` and strict suboptimality. -/
def nonStarK4 : BicliquePartition (Finset.univ : Finset (Fin 4)) 3 where
  parts := fun i => match i with
    | ⟨0, _⟩ => ⟨{0, 1}, {2, 3}⟩
    | ⟨1, _⟩ => ⟨{0}, {1}⟩
    | ⟨2, _⟩ => ⟨{2}, {3}⟩
  valid := fun i => by
    fin_cases i <;>
      exact ⟨Finset.subset_univ _, Finset.subset_univ _,
        Finset.disjoint_left.mpr (by decide),
        Finset.card_pos.mp (by decide),
        Finset.card_pos.mp (by decide)⟩
  exact_cover := fun u _ v _ huv => by
    fin_cases u <;> fin_cases v
    all_goals first
      | exact absurd rfl huv
      | exact existsUnique_of_fin_decide (by decide)

theorem sanity_nonStar_K4 :
    (nonStarK4.parts 0).IsNonStar ∧
    nonStarK4.vol = 1 ∧
    Vmin 4 < nonStarK4.vol ∧
    ¬ IsStarTournamentPartition (nonStarK4.castN (by decide)) := by
  have hns : (nonStarK4.parts 0).IsNonStar := by decide
  have hdeg : nonStarK4.deg 0 = 2 ∧ nonStarK4.deg 1 = 2 ∧
      nonStarK4.deg 2 = 2 ∧ nonStarK4.deg 3 = 2 := by decide
  have hvol : nonStarK4.vol = 1 := by
    unfold BicliquePartition.vol
    rw [Fin.sum_univ_four, hdeg.1, hdeg.2.1, hdeg.2.2.1, hdeg.2.2.2]
    norm_num
  have hV4 : Vmin 4 = 7 / 8 := by unfold Vmin; norm_num
  refine ⟨hns, hvol, by linarith, fun hst => ?_⟩
  have heq := (sloan_min_volume_iff (V := (Finset.univ : Finset (Fin 4))) (by decide)
    (nonStarK4.castN (by decide))).mpr hst
  have hc : (Finset.univ : Finset (Fin 4)).card = 4 := by decide
  rw [BicliquePartition.castN_vol, hc] at heq
  linarith

/-- **Sanity Check 4 (Recursive star chain — `TR05-023` Corollary 17 `vol = 1` direction):**
For every `r ≥ 1`, the transitive star chain `({i}, {j : i < j})` (`i < r - 1`) is a valid
`(r - 1)`-biclique partition of `K_r` with volume `1` (strictly exceeding `Vmin r` for `r ≥ 4`). -/
def recursiveStarChain (r : ℕ) : BicliquePartition (Finset.univ : Finset (Fin r)) (r - 1) where
  parts := fun i =>
    ⟨{(⟨i.val, by omega⟩ : Fin r)}, Finset.univ.filter fun j : Fin r => i.val < j.val⟩
  valid := fun i => by
    have hi := i.isLt
    refine ⟨Finset.subset_univ _, Finset.subset_univ _, ?_, Finset.singleton_nonempty _, ?_⟩
    · rw [Finset.disjoint_singleton_left]
      simp
    · exact ⟨(⟨r - 1, by omega⟩ : Fin r), Finset.mem_filter.mpr ⟨Finset.mem_univ _, by omega⟩⟩
  exact_cover := fun u _ v _ huv => by
    by_cases hlt : u.val < v.val
    · refine ⟨(⟨u.val, by omega⟩ : Fin (r - 1)),
        Or.inl ⟨by simp, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hlt⟩⟩, ?_⟩
      intro j hj
      rcases hj with ⟨h1, _⟩ | ⟨h1, h2⟩
      · exact Fin.ext (congrArg Fin.val (Finset.mem_singleton.mp h1)).symm
      · have hjeq := congrArg Fin.val (Finset.mem_singleton.mp h2)
        dsimp only at hjeq
        have hju := (Finset.mem_filter.mp h1).2
        omega
    · have hgt : v.val < u.val := by
        have : u.val ≠ v.val := fun h => huv (Fin.ext h)
        omega
      refine ⟨(⟨v.val, by omega⟩ : Fin (r - 1)),
        Or.inr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, hgt⟩, by simp⟩, ?_⟩
      intro j hj
      rcases hj with ⟨h1, h2⟩ | ⟨_, h2⟩
      · have hjeq := congrArg Fin.val (Finset.mem_singleton.mp h1)
        dsimp only at hjeq
        have hjv := (Finset.mem_filter.mp h2).2
        omega
      · exact Fin.ext (congrArg Fin.val (Finset.mem_singleton.mp h2)).symm

theorem sanity_recursiveStarChain_vol (r : ℕ) (hr : 1 ≤ r) :
    (recursiveStarChain r).vol = 1 := by
  have hdeg : ∀ v : Fin r, (recursiveStarChain r).deg v = min (v.val + 1) (r - 1) := fun v => by
    unfold BicliquePartition.deg recursiveStarChain
    by_cases hv : v.val < r - 1
    · have hfilt : (Finset.univ.filter fun i : Fin (r - 1) =>
          (⟨{(⟨i.val, by omega⟩ : Fin r)}, Finset.univ.filter fun j : Fin r => i.val < j.val⟩ :
            Biclique (Fin r)).Contains v) =
          Finset.univ.filter fun i : Fin (r - 1) => i.val ≤ v.val := by
        ext i
        simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        unfold Biclique.Contains
        simp only [Finset.mem_singleton, Finset.mem_filter, Finset.mem_univ, true_and, Fin.ext_iff]
        omega
      rw [hfilt]
      have hbij : (Finset.univ.filter fun i : Fin (r - 1) => i.val ≤ v.val).card =
          (Finset.range (v.val + 1)).card := by
        refine Finset.card_bij (fun i _ => i.val) ?_ ?_ ?_
        · intro i hi; exact Finset.mem_range.mpr (by have := (Finset.mem_filter.mp hi).2; omega)
        · intro i₁ _ i₂ _ h; exact Fin.ext h
        · intro k hk
          have hk' : k ≤ v.val := by have := Finset.mem_range.mp hk; omega
          exact ⟨(⟨k, by omega⟩ : Fin (r - 1)), Finset.mem_filter.mpr ⟨Finset.mem_univ _, hk'⟩, rfl⟩
      rw [hbij, Finset.card_range]
      omega
    · have hv_eq : v.val = r - 1 := by omega
      have hall : (Finset.univ.filter fun i : Fin (r - 1) =>
          (⟨{(⟨i.val, by omega⟩ : Fin r)}, Finset.univ.filter fun j : Fin r => i.val < j.val⟩ :
            Biclique (Fin r)).Contains v) = Finset.univ := by
        ext i
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
        right; exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by omega⟩
      rw [hall, Finset.card_univ, Fintype.card_fin]
      omega
  unfold BicliquePartition.vol
  have hsum : ∀ n : ℕ, ∑ v : Fin (n + 1), ((2 : ℚ)⁻¹) ^ (min (v.val + 1) n) = 1 := by
    intro n
    induction n with
    | zero => simp
    | succ m ih =>
      rw [Fin.sum_univ_succ]
      have h0 : min ((0 : Fin (m + 2)).val + 1) (m + 1) = 1 := by simp
      rw [h0]
      have hrest : ∑ i : Fin (m + 1), ((2 : ℚ)⁻¹) ^ min (i.succ.val + 1) (m + 1) =
          (1 / 2 : ℚ) * ∑ i : Fin (m + 1), ((2 : ℚ)⁻¹) ^ min (i.val + 1) m := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        have hmin : min (i.succ.val + 1) (m + 1) = min (i.val + 1) m + 1 := by
          simp only [Fin.val_succ]; omega
        rw [hmin, pow_succ]; ring
      rw [hrest, ih]
      norm_num
  obtain ⟨n, rfl⟩ : ∃ n, r = n + 1 := ⟨r - 1, by omega⟩
  simpa [hdeg] using hsum n

/-- **Sanity Check 5 (`r = 3` non-uniqueness of `(u*, T)`, `PROOF.md L28`):**
At `r = 3`, `recursiveStarChain 3` (`({0},{1,2}), ({1},{2})`) achieves `Vmin 3 = 1` and admits
TWO distinct universal leaves `u* = 2` and `u* = 1`. -/
theorem sanity_r3_two_universal_leaves :
    (recursiveStarChain 3).vol = Vmin 3 ∧
    ∃ (T₁ : TournamentOn ((Finset.univ : Finset (Fin 3)).erase 2))
      (T₂ : TournamentOn ((Finset.univ : Finset (Fin 3)).erase 1)),
      IsAlmostRegular T₁ ∧ IsAlmostRegular T₂ ∧
      (∃ σ₁ : {v : Fin 3 // v ∈ (Finset.univ : Finset (Fin 3)).erase 2} ≃ Fin 2,
        ∀ v, ((recursiveStarChain 3).parts (σ₁ v)).SameUnordered
          ⟨{v.1}, insert 2 (T₁.outNeighbors v.1)⟩) ∧
      (∃ σ₂ : {v : Fin 3 // v ∈ (Finset.univ : Finset (Fin 3)).erase 1} ≃ Fin 2,
        ∀ v, ((recursiveStarChain 3).parts (σ₂ v)).SameUnordered
          ⟨{v.1}, insert 1 (T₂.outNeighbors v.1)⟩) := by
  refine ⟨by rw [sanity_recursiveStarChain_vol 3 (by omega)]; unfold Vmin; norm_num, ?_⟩
  let T₁ : TournamentOn ((Finset.univ : Finset (Fin 3)).erase 2) :=
    { adj := fun u v => u = 0 ∧ v = 1
      dec := fun _ _ => inferInstance
      irrefl := by decide
      asym := by decide
      total := by decide }
  let T₂ : TournamentOn ((Finset.univ : Finset (Fin 3)).erase 1) :=
    { adj := fun u v => u = 0 ∧ v = 2
      dec := fun _ _ => inferInstance
      irrefl := by decide
      asym := by decide
      total := by decide }
  have halm₁ : IsAlmostRegular T₁ := by
    intro v hv
    fin_cases v
    · left; decide
    · right; decide
    · simp at hv
  have halm₂ : IsAlmostRegular T₂ := by
    intro v hv
    fin_cases v
    · left; decide
    · simp at hv
    · right; decide
  refine ⟨T₁, T₂, halm₁, halm₂, ?_, ?_⟩
  · let σ₁ : {v : Fin 3 // v ∈ (Finset.univ : Finset (Fin 3)).erase 2} ≃ Fin 2 :=
      { toFun := fun v => if v.1 = 0 then 0 else 1
        invFun := fun i => if i = 0 then ⟨0, by decide⟩ else ⟨1, by decide⟩
        left_inv := by rintro ⟨v, hv⟩; fin_cases v <;> simp at hv ⊢
        right_inv := by intro i; fin_cases i <;> simp }
    refine ⟨σ₁, fun ⟨v, hv⟩ => ?_⟩
    fin_cases v <;> simp at hv
    · left
      simp only [σ₁, Equiv.coe_fn_mk, recursiveStarChain, T₁, TournamentOn.outNeighbors]
      constructor <;> (ext x; fin_cases x <;> simp [Fin.ext_iff])
    · left
      simp only [σ₁, Equiv.coe_fn_mk, recursiveStarChain, T₁, TournamentOn.outNeighbors]
      constructor <;> (ext x; fin_cases x <;> simp [Fin.ext_iff])
  · let σ₂ : {v : Fin 3 // v ∈ (Finset.univ : Finset (Fin 3)).erase 1} ≃ Fin 2 :=
      { toFun := fun v => if v.1 = 0 then 0 else 1
        invFun := fun i => if i = 0 then ⟨0, by decide⟩ else ⟨2, by decide⟩
        left_inv := by rintro ⟨v, hv⟩; fin_cases v <;> simp at hv ⊢
        right_inv := by intro i; fin_cases i <;> simp }
    refine ⟨σ₂, fun ⟨v, hv⟩ => ?_⟩
    fin_cases v <;> simp at hv
    · left
      simp only [σ₂, Equiv.coe_fn_mk, recursiveStarChain, T₂, TournamentOn.outNeighbors]
      constructor <;> (ext x; fin_cases x <;> simp [Fin.ext_iff])
    · right
      simp only [σ₂, Equiv.coe_fn_mk, recursiveStarChain, T₂, TournamentOn.outNeighbors]
      constructor <;> (ext x; fin_cases x <;> simp [Fin.ext_iff])

end MainTheoremsAndSanity

#print axioms exists_nontrivial_homog_sol
#print axioms graham_pollak
#print axioms chord_ineq
#print axioms chord_ineq_strict
#print axioms chord_ineq_eq_iff
#print axioms discrete_convexity_step
#print axioms circulantTournament_isAlmostRegular
#print axioms exists_almostRegular_tournament
#print axioms exists_min_volume_partition
#print axioms star_nonstar_decomp
#print axioms m_zero_lower_bound_and_iff
#print axioms case4a_strict_lower_bound
#print axioms case4b_strict_lower_bound
#print axioms nonstar_strict_lower_bound
#print axioms sloan_min_volume_lower_bound
#print axioms sloan_min_volume_achieved
#print axioms sloan_min_volume_iff
#print axioms sloan_min_volume_fin_iff
#print axioms sloan_r1_unique
#print axioms sloan_r2_unique
#print axioms sloan_r_ge_4_unique_u_star_and_tournament
#print axioms sanity_Vmin_small
#print axioms sanity_laborde_K4
#print axioms sanity_nonStar_K4
#print axioms sanity_recursiveStarChain_vol
#print axioms sanity_r3_two_universal_leaves

end OpenMath.Sloan2005BicliqueMinVolume
