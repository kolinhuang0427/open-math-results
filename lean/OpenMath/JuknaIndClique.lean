import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Combinatorics.SimpleGraph.Maps
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic

/-!
# Jukna (2012) Induced `k`-Clique Family `G_{m, k}`: Exact Clique Number,
Monotone Projection Equivalence, NP-Completeness Reduction, and Disjoint-Clique Pair Collision

Primary source:
Stasys Jukna, *"Clique problem, cutting plane proofs and communication complexity"*,
`arXiv:1203.5414v2` (2012) / *Information Processing Letters* 112(20):772–777 (2012),
§1 (Theorem 2, ll. 185–198) and §5 (ll. 617–620 & 635–637).

For integers `m ≥ k ≥ 3` and `K = k.choose 2`, we formalize the explicit simple graph
`G_{m, k} = juknaGraph m k` on vertex set
`V_{m, k} = { (i, j, u, v) : i < j ∈ Fin k, u ≠ v ∈ Fin m }`,
where two vertices `(i, j, u, v)` and `(i', j', u', v')` are adjacent iff `(i, j) ≠ (i', j')`
and there exists an injective map `π : {i, j, i', j'} → Fin m` sending
`i ↦ u`, `j ↦ v`, `i' ↦ u'`, `j' ↦ v'`.

## Main Results

* `OpenMath.JuknaIndClique.card_gVert`:
  `|V_{m, k}| = k.choose 2 * (m * (m - 1))`.
* `OpenMath.JuknaIndClique.juknaGraph_star_free`:
  `G_{m, k}` is star-free (has no universal vertex).
* `OpenMath.JuknaIndClique.lemma1_cliqueNum_eq`:
  Exact clique number `ω(G_{m, k}) = k.choose 2` for `k ≤ m` (together with `CliqueFree (K + 1)`).
* `OpenMath.JuknaIndClique.theorem1_monotone_projection_equiv`:
  For `m ≥ k ≥ 3` and any `H : SimpleGraph (Fin m)`, the induced subgraph `G_{m, k}[S(H)]`
  contains a `k.choose 2`-clique iff `H` contains a `k`-clique (where `S(H)` is the pure
  edge-variable monotone projection `{ x ∈ V_{m, k} | H.Adj x.u x.v }`).
* `OpenMath.JuknaIndClique.corollary1_reduction_clique_iff` and
  `OpenMath.JuknaIndClique.corollary1_end_to_end_reduction`:
  For `a₀ ≥ 3` and `1 ≤ t ≤ a₀`, the padded graph `H = reductionGraph H' t` on `2 * a₀`
  vertices has an `a₀`-clique iff `H'` has a `t`-clique, and hence
  `G_{2a₀, a₀}[S(H)]` has an `a₀.choose 2`-clique iff `H'` has a `t`-clique.
* `OpenMath.JuknaIndClique.corollary2_disjoint_clique_pair_collision`:
  For any disjoint cliques `A, B` in `G_{m, k}` with `|A| + |B| > k.choose 2`, their projected
  pair sets `I_A, I_B` satisfy `|I_A| = |A|`, `|I_B| = |B|`, `(I_A ∩ I_B).Nonempty`,
  threshold separation `|univ \ I_B| < |I_A|`, and every common pair `p ∈ I_A ∩ I_B` uniquely
  determines `x ∈ A` and `y ∈ B` with `x ≠ y` and `¬ Adj x y`.
-/

namespace OpenMath.JuknaIndClique

/-! ### 1. Vertex Set `GVert m k`, Pair Projection, and Exact Cardinality -/

/-- An ordered pair `(i, j)` of indices in `Fin k` with `i < j`. -/
abbrev IndexPair (k : ℕ) := { p : Fin k × Fin k // p.1 < p.2 }

/-- A vertex `(i, j, u, v)` of `G_{m, k}`: `i < j` in `Fin k` and distinct `u, v ∈ Fin m`. -/
@[ext]
structure GVert (m k : ℕ) where
  i : Fin k
  j : Fin k
  hij : i < j
  u : Fin m
  v : Fin m
  huv : u ≠ v
deriving DecidableEq

/-- Projection of a vertex `(i, j, u, v)` onto its ordered index pair `(i, j)`. -/
def GVert.pair {m k : ℕ} (x : GVert m k) : IndexPair k :=
  ⟨(x.i, x.j), x.hij⟩

/-- Equivalence between `GVert m k` and `IndexPair k × { q : Fin m × Fin m // q.1 ≠ q.2 }`. -/
def gVertEquiv (m k : ℕ) :
    GVert m k ≃ IndexPair k × { q : Fin m × Fin m // q.1 ≠ q.2 } where
  toFun x := (⟨(x.i, x.j), x.hij⟩, ⟨(x.u, x.v), x.huv⟩)
  invFun pq := ⟨pq.1.1.1, pq.1.1.2, pq.1.2, pq.2.1.1, pq.2.1.2, pq.2.2⟩
  left_inv _ := rfl
  right_inv _ := rfl

instance (m k : ℕ) : Fintype (GVert m k) :=
  Fintype.ofEquiv _ (gVertEquiv m k).symm

lemma card_indexPair (k : ℕ) : Fintype.card (IndexPair k) = k.choose 2 := by
  rw [Fintype.card_subtype]
  set A : Finset (Fin k × Fin k) := Finset.univ.filter (fun p => p.1 < p.2)
  set B : Finset (Fin k × Fin k) := Finset.univ.filter (fun p => p.2 < p.1)
  have hdisj : Disjoint A B := by
    rw [Finset.disjoint_left]
    intro p hpA hpB
    have h1 : p.1 < p.2 := (Finset.mem_filter.mp hpA).2
    have h2 : p.2 < p.1 := (Finset.mem_filter.mp hpB).2
    exact lt_asymm h1 h2
  have hunion : A ∪ B = (Finset.univ : Finset (Fin k)).offDiag := by
    ext ⟨a, b⟩
    simp only [A, B, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and,
      Finset.mem_offDiag]
    exact ne_iff_lt_or_gt.symm
  have hB_eq : B = A.image Prod.swap := by
    ext ⟨a, b⟩
    simp only [A, B, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, Prod.exists]
    constructor
    · intro hba
      exact ⟨b, a, hba, rfl⟩
    · rintro ⟨c, d, hcd, hswap⟩
      have h1 : d = a := congrArg Prod.fst hswap
      have h2 : c = b := congrArg Prod.snd hswap
      subst h1; subst h2
      exact hcd
  have hcardB : B.card = A.card := by
    rw [hB_eq, Finset.card_image_of_injective _ Prod.swap_injective]
  have hsum : 2 * A.card = k * (k - 1) := by
    calc
      2 * A.card = A.card + B.card := by omega
      _ = (A ∪ B).card := (Finset.card_union_of_disjoint hdisj).symm
      _ = (Finset.univ : Finset (Fin k)).offDiag.card := by rw [hunion]
      _ = k * k - k := by rw [Finset.offDiag_card, Finset.card_fin]
      _ = k * (k - 1) := (Nat.mul_sub_one k k).symm
  rw [Nat.choose_two_right, ← hsum]
  omega

lemma card_distinctPair (m : ℕ) :
    Fintype.card { q : Fin m × Fin m // q.1 ≠ q.2 } = m * (m - 1) := by
  rw [Fintype.card_subtype]
  have hfilt : Finset.univ.filter (fun q : Fin m × Fin m => q.1 ≠ q.2) =
      (Finset.univ : Finset (Fin m)).offDiag := by
    ext ⟨a, b⟩
    simp [Finset.mem_offDiag]
  rw [hfilt, Finset.offDiag_card, Finset.card_fin, ← Nat.mul_sub_one]

/-- Exact vertex count `|V_{m, k}| = k.choose 2 * (m * (m - 1))`. -/
theorem card_gVert (m k : ℕ) :
    Fintype.card (GVert m k) = k.choose 2 * (m * (m - 1)) := by
  rw [Fintype.card_congr (gVertEquiv m k), Fintype.card_prod, card_indexPair, card_distinctPair]

lemma card_gVert_le_half (m k : ℕ) :
    2 * Fintype.card (GVert m k) ≤ k ^ 2 * m ^ 2 := by
  rw [card_gVert]
  have hchoose : 2 * k.choose 2 = k * (k - 1) := by
    rw [Nat.choose_two_right]
    have heven : 2 ∣ k * (k - 1) := by
      rcases Nat.even_or_odd k with ⟨r, rfl⟩ | ⟨r, rfl⟩
      · exact ⟨r * (r + r - 1), by ring⟩
      · refine ⟨(2 * r + 1) * r, ?_⟩
        rw [Nat.add_sub_cancel]
        ring
    exact Nat.mul_div_cancel' heven
  have h1 : k * (k - 1) ≤ k ^ 2 := by
    rw [sq]
    exact Nat.mul_le_mul_left k (Nat.sub_le k 1)
  have h2 : m * (m - 1) ≤ m ^ 2 := by
    rw [sq]
    exact Nat.mul_le_mul_left m (Nat.sub_le m 1)
  calc
    2 * (k.choose 2 * (m * (m - 1))) = (2 * k.choose 2) * (m * (m - 1)) := by ring
    _ = k * (k - 1) * (m * (m - 1)) := by rw [hchoose]
    _ ≤ k ^ 2 * m ^ 2 := Nat.mul_le_mul h1 h2

lemma card_gVert_six_three : Fintype.card (GVert 6 3) = 90 := by
  rw [card_gVert]
  decide

/-! ### 2. Adjacency via Partial Injections and Construction of `juknaGraph m k` -/

/-- Exact partial-injection compatibility condition from `PROOF.md` §1:
there exists an injective function `π : {x.i, x.j, y.i, y.j} → Fin m` mapping
`x.i ↦ x.u`, `x.j ↦ x.v`, `y.i ↦ y.u`, and `y.j ↦ y.v`. -/
def PartialInjCompat {m k : ℕ} (x y : GVert m k) : Prop :=
  ∃ π : ({x.i, x.j, y.i, y.j} : Finset (Fin k)) → Fin m,
    Function.Injective π ∧
    π ⟨x.i, by simp⟩ = x.u ∧
    π ⟨x.j, by simp⟩ = x.v ∧
    π ⟨y.i, by simp⟩ = y.u ∧
    π ⟨y.j, by simp⟩ = y.v

/-- Pairwise biconditional characterization of `PartialInjCompat`. -/
lemma partialInjCompat_iff {m k : ℕ} (x y : GVert m k) :
    PartialInjCompat x y ↔
      (x.i = y.i ↔ x.u = y.u) ∧
      (x.i = y.j ↔ x.u = y.v) ∧
      (x.j = y.i ↔ x.v = y.u) ∧
      (x.j = y.j ↔ x.v = y.v) := by
  constructor
  · rintro ⟨π, hπ, hxi, hxj, hyi, hyj⟩
    refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
    · intro h; rw [← hxi, ← hyi]; congr 1; exact Subtype.ext h
    · intro h
      have hs : (⟨x.i, by simp⟩ : ({x.i, x.j, y.i, y.j} : Finset (Fin k))) = ⟨y.i, by simp⟩ :=
        hπ (by rw [hxi, hyi, h])
      exact congrArg Subtype.val hs
    · intro h; rw [← hxi, ← hyj]; congr 1; exact Subtype.ext h
    · intro h
      have hs : (⟨x.i, by simp⟩ : ({x.i, x.j, y.i, y.j} : Finset (Fin k))) = ⟨y.j, by simp⟩ :=
        hπ (by rw [hxi, hyj, h])
      exact congrArg Subtype.val hs
    · intro h; rw [← hxj, ← hyi]; congr 1; exact Subtype.ext h
    · intro h
      have hs : (⟨x.j, by simp⟩ : ({x.i, x.j, y.i, y.j} : Finset (Fin k))) = ⟨y.i, by simp⟩ :=
        hπ (by rw [hxj, hyi, h])
      exact congrArg Subtype.val hs
    · intro h; rw [← hxj, ← hyj]; congr 1; exact Subtype.ext h
    · intro h
      have hs : (⟨x.j, by simp⟩ : ({x.i, x.j, y.i, y.j} : Finset (Fin k))) = ⟨y.j, by simp⟩ :=
        hπ (by rw [hxj, hyj, h])
      exact congrArg Subtype.val hs
  · rintro ⟨hii, hij', hji, hjj⟩
    let π : ({x.i, x.j, y.i, y.j} : Finset (Fin k)) → Fin m := fun z =>
      if z.1 = x.i then x.u
      else if z.1 = x.j then x.v
      else if z.1 = y.i then y.u
      else y.v
    have hxi : π ⟨x.i, by simp⟩ = x.u := by simp [π]
    have hxj : π ⟨x.j, by simp⟩ = x.v := by simp [π, ne_of_gt x.hij]
    have hyi : π ⟨y.i, by simp⟩ = y.u := by
      simp only [π]
      split_ifs with h1 h2
      · exact hii.mp h1.symm
      · exact hji.mp h2.symm
      · rfl
    have hyj : π ⟨y.j, by simp⟩ = y.v := by
      simp only [π]
      split_ifs with h1 h2 h3
      · exact hij'.mp h1.symm
      · exact hjj.mp h2.symm
      · exact absurd h3 (ne_of_gt y.hij)
      · rfl
    have hcases : ∀ z : ({x.i, x.j, y.i, y.j} : Finset (Fin k)),
        (z.1 = x.i ∧ π z = x.u) ∨ (z.1 = x.j ∧ π z = x.v) ∨
        (z.1 = y.i ∧ π z = y.u) ∨ (z.1 = y.j ∧ π z = y.v) := by
      intro z
      have hz := z.2
      simp only [Finset.mem_insert, Finset.mem_singleton] at hz
      rcases hz with h | h | h | h
      · left; refine ⟨h, ?_⟩; rw [show z = ⟨x.i, by simp⟩ from Subtype.ext h]; exact hxi
      · right; left; refine ⟨h, ?_⟩; rw [show z = ⟨x.j, by simp⟩ from Subtype.ext h]; exact hxj
      · right; right; left; refine ⟨h, ?_⟩
        rw [show z = ⟨y.i, by simp⟩ from Subtype.ext h]; exact hyi
      · right; right; right; refine ⟨h, ?_⟩
        rw [show z = ⟨y.j, by simp⟩ from Subtype.ext h]; exact hyj
    refine ⟨π, ?_, hxi, hxj, hyi, hyj⟩
    intro z₁ z₂ hπeq
    apply Subtype.ext
    rcases hcases z₁ with ⟨h1, hv1⟩ | ⟨h1, hv1⟩ | ⟨h1, hv1⟩ | ⟨h1, hv1⟩ <;>
      rcases hcases z₂ with ⟨h2, hv2⟩ | ⟨h2, hv2⟩ | ⟨h2, hv2⟩ | ⟨h2, hv2⟩
    · exact h1.trans h2.symm
    · exact absurd (hv1.symm.trans (hπeq.trans hv2)) x.huv
    · exact h1.trans ((hii.mpr (hv1.symm.trans (hπeq.trans hv2))).trans h2.symm)
    · exact h1.trans ((hij'.mpr (hv1.symm.trans (hπeq.trans hv2))).trans h2.symm)
    · exact absurd (hv2.symm.trans (hπeq.symm.trans hv1)) x.huv
    · exact h1.trans h2.symm
    · exact h1.trans ((hji.mpr (hv1.symm.trans (hπeq.trans hv2))).trans h2.symm)
    · exact h1.trans ((hjj.mpr (hv1.symm.trans (hπeq.trans hv2))).trans h2.symm)
    · exact h1.trans ((hii.mpr (hv2.symm.trans (hπeq.symm.trans hv1))).symm.trans h2.symm)
    · exact h1.trans ((hji.mpr (hv2.symm.trans (hπeq.symm.trans hv1))).symm.trans h2.symm)
    · exact h1.trans h2.symm
    · exact absurd (hv1.symm.trans (hπeq.trans hv2)) y.huv
    · exact h1.trans ((hij'.mpr (hv2.symm.trans (hπeq.symm.trans hv1))).symm.trans h2.symm)
    · exact h1.trans ((hjj.mpr (hv2.symm.trans (hπeq.symm.trans hv1))).symm.trans h2.symm)
    · exact absurd (hv2.symm.trans (hπeq.symm.trans hv1)) y.huv
    · exact h1.trans h2.symm

lemma partialInjCompat_symm {m k : ℕ} {x y : GVert m k} (h : PartialInjCompat x y) :
    PartialInjCompat y x := by
  rw [partialInjCompat_iff] at h ⊢
  rcases h with ⟨h1, h2, h3, h4⟩
  exact ⟨⟨fun e => (h1.mp e.symm).symm, fun e => (h1.mpr e.symm).symm⟩,
    ⟨fun e => (h3.mp e.symm).symm, fun e => (h3.mpr e.symm).symm⟩,
    ⟨fun e => (h2.mp e.symm).symm, fun e => (h2.mpr e.symm).symm⟩,
    ⟨fun e => (h4.mp e.symm).symm, fun e => (h4.mpr e.symm).symm⟩⟩

/-- The explicit simple graph `G_{m, k}` of `PROOF.md` §1. -/
def juknaGraph (m k : ℕ) : SimpleGraph (GVert m k) where
  Adj x y := x.pair ≠ y.pair ∧ PartialInjCompat x y
  symm := ⟨fun _ _ h => ⟨h.1.symm, partialInjCompat_symm h.2⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

/-- Star-freeness: `G_{m, k}` has no universal vertex (every `(i, j, u, v)` is non-adjacent
to the distinct vertex `(i, j, v, u)`). -/
theorem juknaGraph_star_free (m k : ℕ) :
    ∀ x : GVert m k, ∃ y : GVert m k, y ≠ x ∧ ¬ (juknaGraph m k).Adj x y := by
  intro x
  refine ⟨⟨x.i, x.j, x.hij, x.v, x.u, x.huv.symm⟩, ?_, ?_⟩
  · intro heq
    have hu : x.v = x.u := congrArg GVert.u heq
    exact x.huv hu.symm
  · intro hadj
    exact hadj.1 rfl

/-! ### 3. Lemma 1: Exact Clique Number `ω(G_{m, k}) = k.choose 2` -/

/-- Pair projection `GVert.pair` is injective on every clique of `G_{m, k}`. -/
lemma pair_injOn_of_isClique {m k : ℕ} {Q : Finset (GVert m k)}
    (hQ : (juknaGraph m k).IsClique (Q : Set (GVert m k))) :
    Set.InjOn GVert.pair (Q : Set (GVert m k)) := by
  intro x hx y hy hpair
  by_contra hne
  exact (hQ hx hy hne).1 hpair

lemma card_image_pair_of_isClique {m k : ℕ} {Q : Finset (GVert m k)}
    (hQ : (juknaGraph m k).IsClique (Q : Set (GVert m k))) :
    (Q.image GVert.pair).card = Q.card :=
  Finset.card_image_of_injOn (pair_injOn_of_isClique hQ)

/-- Every clique of `G_{m, k}` has size at most `k.choose 2`. -/
lemma card_le_choose_two_of_isClique {m k : ℕ} {Q : Finset (GVert m k)}
    (hQ : (juknaGraph m k).IsClique (Q : Set (GVert m k))) :
    Q.card ≤ k.choose 2 := by
  calc
    Q.card = (Q.image GVert.pair).card := (card_image_pair_of_isClique hQ).symm
    _ ≤ Fintype.card (IndexPair k) := Finset.card_le_univ _
    _ = k.choose 2 := card_indexPair k

/-- `G_{m, k}` is `(k.choose 2 + 1)`-clique-free. -/
theorem juknaGraph_cliqueFree (m k : ℕ) :
    (juknaGraph m k).CliqueFree (k.choose 2 + 1) := by
  intro Q hQ
  have hle := card_le_choose_two_of_isClique hQ.isClique
  have hcard := hQ.card_eq
  omega

/-- Explicit `k.choose 2`-clique `Q₀ = { (i, j, i, j) : i < j }` in `G_{m, k}` for `k ≤ m`. -/
lemma exists_isNClique_choose_two {m k : ℕ} (hkm : k ≤ m) :
    ∃ Q : Finset (GVert m k), (juknaGraph m k).IsNClique (k.choose 2) Q := by
  let emb : IndexPair k → GVert m k := fun p =>
    ⟨p.1.1, p.1.2, p.2, Fin.castLE hkm p.1.1, Fin.castLE hkm p.1.2,
      fun h => ne_of_lt p.2 (Fin.castLE_injective hkm h)⟩
  have hemb_pair : ∀ p, (emb p).pair = p := fun _ => rfl
  have hemb_inj : Function.Injective emb := fun p q h => by
    have := congrArg GVert.pair h
    simpa [hemb_pair] using this
  refine ⟨Finset.univ.image emb, ?_⟩
  rw [SimpleGraph.isNClique_iff]
  refine ⟨?_, ?_⟩
  · intro x hx y hy hne
    rcases Finset.mem_image.mp (Finset.mem_coe.mp hx) with ⟨p, _, rfl⟩
    rcases Finset.mem_image.mp (Finset.mem_coe.mp hy) with ⟨q, _, rfl⟩
    refine ⟨fun hpq => hne (congrArg emb hpq), ?_⟩
    refine ⟨fun z => Fin.castLE hkm z.1, ?_, rfl, rfl, rfl, rfl⟩
    intro z₁ z₂ hz
    exact Subtype.ext (Fin.castLE_injective hkm hz)
  · rw [Finset.card_image_of_injective _ hemb_inj, Finset.card_univ, card_indexPair]

/-- **Lemma 1 (Exact Clique Number):** For `k ≤ m`, `ω(G_{m, k}) = k.choose 2`. -/
theorem lemma1_cliqueNum_eq {m k : ℕ} (hkm : k ≤ m) :
    (juknaGraph m k).cliqueNum = k.choose 2 := by
  have hbdd : BddAbove { n : ℕ | ∃ Q : Finset (GVert m k), (juknaGraph m k).IsNClique n Q } :=
    ⟨k.choose 2, fun n ⟨Q, hQ⟩ => hQ.card_eq ▸ card_le_choose_two_of_isClique hQ.isClique⟩
  refine le_antisymm ?_ ?_
  · exact csSup_le' fun n ⟨Q, hQ⟩ => hQ.card_eq ▸ card_le_choose_two_of_isClique hQ.isClique
  · exact le_csSup hbdd (exists_isNClique_choose_two hkm)

/-! ### 4. Theorem 1: Monotone Projection Equivalence -/

/-- The induced vertex subset `S(H) = { (i, j, u, v) ∈ V_{m, k} : H.Adj u v }`. -/
def inducedVerts {m k : ℕ} (H : SimpleGraph (Fin m)) : Set (GVert m k) :=
  { x : GVert m k | H.Adj x.u x.v }

/-- `S(H)` depends monotonically on the graph `H`. -/
lemma inducedVerts_mono {m k : ℕ} {H₁ H₂ : SimpleGraph (Fin m)} (h : H₁ ≤ H₂) :
    inducedVerts (k := k) H₁ ⊆ inducedVerts H₂ :=
  fun _ hx => h hx

/-- Pure variable-identification projection: membership of `(i, j, u, v)` in `S(H)` depends only
on the single unordered edge variable `{u, v}` of `H`. -/
lemma inducedVerts_mem_iff_edgeSet {m k : ℕ} (H : SimpleGraph (Fin m)) (x : GVert m k) :
    x ∈ inducedVerts H ↔ s(x.u, x.v) ∈ H.edgeSet :=
  Iff.rfl

/-- Cliques of size `n` in the induced subgraph `G.induce S` correspond to cliques of size `n`
in `G` whose vertices lie in `S`. -/
lemma exists_isNClique_induce_iff {V : Type*} [DecidableEq V]
    (G : SimpleGraph V) (S : Set V) (n : ℕ) :
    (∃ Q : Finset S, (G.induce S).IsNClique n Q) ↔
      (∃ Q : Finset V, (↑Q : Set V) ⊆ S ∧ G.IsNClique n Q) := by
  constructor
  · rintro ⟨Q, hQ⟩
    refine ⟨Q.map (Function.Embedding.subtype (· ∈ S)), ?_, ?_⟩
    · intro x hx
      rcases Finset.mem_map.mp (Finset.mem_coe.mp hx) with ⟨y, _, rfl⟩
      exact y.2
    · rw [SimpleGraph.isNClique_iff] at hQ ⊢
      refine ⟨?_, by rw [Finset.card_map, hQ.2]⟩
      intro x hx y hy hne
      rcases Finset.mem_map.mp (Finset.mem_coe.mp hx) with ⟨x', hx', rfl⟩
      rcases Finset.mem_map.mp (Finset.mem_coe.mp hy) with ⟨y', hy', rfl⟩
      have hne' : x' ≠ y' := fun h => hne (congrArg (Subtype.val : S → V) h)
      exact (SimpleGraph.induce_adj).mp (hQ.1 hx' hy' hne')
  · rintro ⟨Q, hQS, hQ⟩
    let emb : { v : V // v ∈ Q } ↪ S :=
      ⟨fun x => ⟨x.1, hQS x.2⟩, fun ⟨a, ha⟩ ⟨b, hb⟩ h => by
        cases h
        rfl⟩
    refine ⟨Q.attach.map emb, ?_⟩
    rw [SimpleGraph.isNClique_iff] at hQ ⊢
    refine ⟨?_, by rw [Finset.card_map, Finset.card_attach, hQ.2]⟩
    intro x hx y hy hne
    rcases Finset.mem_map.mp (Finset.mem_coe.mp hx) with ⟨x', _, rfl⟩
    rcases Finset.mem_map.mp (Finset.mem_coe.mp hy) with ⟨y', _, rfl⟩
    have hne' : x'.1 ≠ y'.1 := fun h => hne (Subtype.ext h)
    exact (SimpleGraph.induce_adj).mpr (hQ.1 x'.2 y'.2 hne')

/-- The vertex label assigned by `x = (i, j, u, v)` to index `r ∈ {i, j}`. -/
private def valOf {m k : ℕ} (x : GVert m k) (r : Fin k) : Fin m :=
  if r = x.i then x.u else x.v

/-- Any two vertices in a clique of `G_{m, k}` agree on every shared index `r`. -/
private lemma valOf_eq_of_isClique {m k : ℕ} {Q : Finset (GVert m k)}
    (hQ : (juknaGraph m k).IsClique (Q : Set (GVert m k)))
    {x y : GVert m k} (hx : x ∈ Q) (hy : y ∈ Q) {r : Fin k}
    (hrx : r = x.i ∨ r = x.j) (hry : r = y.i ∨ r = y.j) :
    valOf x r = valOf y r := by
  by_cases hxy : x = y
  · subst hxy; rfl
  · have hcompat := (partialInjCompat_iff x y).mp (hQ hx hy hxy).2
    rcases hcompat with ⟨hii, hij', hji, hjj⟩
    rcases hrx with rfl | rfl <;> rcases hry with h | h
    · have hx' : valOf x x.i = x.u := by simp [valOf]
      have hy' : valOf y x.i = y.u := by simp [valOf, h]
      rw [hx', hy']; exact hii.mp h
    · have hx' : valOf x x.i = x.u := by simp [valOf]
      have hy' : valOf y x.i = y.v := by simp [valOf, h, ne_of_gt y.hij]
      rw [hx', hy']; exact hij'.mp h
    · have hx' : valOf x x.j = x.v := by simp [valOf, ne_of_gt x.hij]
      have hy' : valOf y x.j = y.u := by simp [valOf, h]
      rw [hx', hy']; exact hji.mp h
    · have hx' : valOf x x.j = x.v := by simp [valOf, ne_of_gt x.hij]
      have hy' : valOf y x.j = y.v := by simp [valOf, h, ne_of_gt y.hij]
      rw [hx', hy']; exact hjj.mp h

/-- **Theorem 1 (Monotone Projection Equivalence):**
For `m ≥ k ≥ 3` and any `m`-vertex simple graph `H : SimpleGraph (Fin m)`, the induced
subgraph `G_{m, k}[S(H)]` contains a `k.choose 2`-clique if and only if `H` contains a
`k`-clique. -/
theorem theorem1_monotone_projection_equiv {m k : ℕ} (hk : 3 ≤ k) (_hkm : k ≤ m)
    (H : SimpleGraph (Fin m)) :
    (∃ Q : Finset (inducedVerts (k := k) H),
        ((juknaGraph m k).induce (inducedVerts H)).IsNClique (k.choose 2) Q) ↔
      ∃ W : Finset (Fin m), H.IsNClique k W := by
  rw [exists_isNClique_induce_iff]
  constructor
  · rintro ⟨Q, hQsub, hQ⟩
    rw [SimpleGraph.isNClique_iff] at hQ
    rcases hQ with ⟨hQclique, hQcard⟩
    have himg_card : (Q.image GVert.pair).card = Fintype.card (IndexPair k) := by
      rw [card_image_pair_of_isClique hQclique, hQcard, card_indexPair]
    have himg_univ : Q.image GVert.pair = Finset.univ :=
      Finset.eq_univ_of_card _ himg_card
    have hex_pair : ∀ p : IndexPair k, ∃ x ∈ Q, x.pair = p := fun p => by
      have hp : p ∈ Q.image GVert.pair := by rw [himg_univ]; exact Finset.mem_univ p
      exact Finset.mem_image.mp hp
    -- Every `r : Fin k` belongs to at least one pair in `Q` (since `k ≥ 3`).
    have hex_idx : ∀ r : Fin k, ∃ x ∈ Q, r = x.i ∨ r = x.j := by
      intro r
      by_cases hr0 : r.1 = 0
      · let s : Fin k := ⟨1, by omega⟩
        have hrs : r < s := by
          change r.1 < 1
          omega
        rcases hex_pair ⟨(r, s), hrs⟩ with ⟨x, hxQ, hxp⟩
        refine ⟨x, hxQ, Or.inl ?_⟩
        exact (congrArg (fun p : IndexPair k => p.1.1) hxp).symm
      · let s : Fin k := ⟨0, by omega⟩
        have hsr : s < r := by
          change 0 < r.1
          omega
        rcases hex_pair ⟨(s, r), hsr⟩ with ⟨x, hxQ, hxp⟩
        refine ⟨x, hxQ, Or.inr ?_⟩
        exact (congrArg (fun p : IndexPair k => p.1.2) hxp).symm
    let w : Fin k → Fin m := fun r => valOf (Classical.choose (hex_idx r)) r
    have hw_eq : ∀ {x : GVert m k}, x ∈ Q → ∀ r : Fin k, (r = x.i ∨ r = x.j) →
        w r = valOf x r := by
      intro x hxQ r hrx
      have hch := Classical.choose_spec (hex_idx r)
      exact valOf_eq_of_isClique hQclique hch.1 hxQ hch.2 hrx
    have hw_pair : ∀ {r s : Fin k}, r < s → w r ≠ w s ∧ H.Adj (w r) (w s) := by
      intro r s hrs
      rcases hex_pair ⟨(r, s), hrs⟩ with ⟨x, hxQ, hxp⟩
      have hxi : x.i = r := congrArg (fun p : IndexPair k => p.1.1) hxp
      have hxj : x.j = s := congrArg (fun p : IndexPair k => p.1.2) hxp
      have hwr : w r = x.u := by
        rw [hw_eq hxQ r (Or.inl hxi.symm)]
        simp [valOf, hxi]
      have hws : w s = x.v := by
        rw [hw_eq hxQ s (Or.inr hxj.symm)]
        simp [valOf, hxi, ne_of_gt hrs]
      rw [hwr, hws]
      exact ⟨x.huv, hQsub hxQ⟩
    have hw_inj : Function.Injective w := by
      intro r s hEq
      rcases lt_trichotomy r s with hlt | heq | hgt
      · exact absurd hEq (hw_pair hlt).1
      · exact heq
      · exact absurd hEq.symm (hw_pair hgt).1
    refine ⟨Finset.univ.image w, ?_⟩
    rw [SimpleGraph.isNClique_iff]
    refine ⟨?_, by rw [Finset.card_image_of_injective _ hw_inj, Finset.card_univ, Fintype.card_fin]⟩
    intro a ha b hb hne
    rcases Finset.mem_image.mp (Finset.mem_coe.mp ha) with ⟨r, _, rfl⟩
    rcases Finset.mem_image.mp (Finset.mem_coe.mp hb) with ⟨s, _, rfl⟩
    rcases lt_trichotomy r s with hlt | rfl | hgt
    · exact (hw_pair hlt).2
    · exact absurd rfl hne
    · exact H.symm.symm _ _ (hw_pair hgt).2
  · rintro ⟨W, hW⟩
    rw [SimpleGraph.isNClique_iff] at hW
    rcases hW with ⟨hWclique, hWcard⟩
    let e : W ≃ Fin k := W.equivFinOfCardEq hWcard
    let w : Fin k → Fin m := fun r => (e.symm r).1
    have hw_mem : ∀ r : Fin k, w r ∈ W := fun r => (e.symm r).2
    have hw_inj : Function.Injective w := fun r s h =>
      e.symm.injective (Subtype.ext h)
    let emb : IndexPair k → GVert m k := fun p =>
      ⟨p.1.1, p.1.2, p.2, w p.1.1, w p.1.2, fun h => ne_of_lt p.2 (hw_inj h)⟩
    have hemb_pair : ∀ p, (emb p).pair = p := fun _ => rfl
    have hemb_inj : Function.Injective emb := fun p q h => by
      have := congrArg GVert.pair h
      simpa [hemb_pair] using this
    refine ⟨Finset.univ.image emb, ?_, ?_⟩
    · intro x hx
      rcases Finset.mem_image.mp (Finset.mem_coe.mp hx) with ⟨p, _, rfl⟩
      exact hWclique (hw_mem p.1.1) (hw_mem p.1.2) (fun h => ne_of_lt p.2 (hw_inj h))
    · rw [SimpleGraph.isNClique_iff]
      refine ⟨?_, by rw [Finset.card_image_of_injective _ hemb_inj, Finset.card_univ, card_indexPair]⟩
      intro x hx y hy hne
      rcases Finset.mem_image.mp (Finset.mem_coe.mp hx) with ⟨p, _, rfl⟩
      rcases Finset.mem_image.mp (Finset.mem_coe.mp hy) with ⟨q, _, rfl⟩
      refine ⟨fun hpq => hne (congrArg emb hpq), ?_⟩
      refine ⟨fun z => w z.1, ?_, rfl, rfl, rfl, rfl⟩
      intro z₁ z₂ hz
      exact Subtype.ext (hw_inj hz)

/-! ### 5. Corollary 1: Graph Reduction `(H', t) ↦ H` and Strict Monotonicity of `N(2a, a)` -/

/-- Padded `2 * a₀`-vertex graph `H` from `PROOF.md` §3:
- Block 1 (`0 ≤ v < a₀`): copy of `H'`,
- Block 2 (`a₀ ≤ v < 2 * a₀ - t`): `a₀ - t` universal vertices adjacent to all of Block 1
  and each other,
- Block 3 (`2 * a₀ - t ≤ v < 2 * a₀`): `t` isolated vertices. -/
def reductionGraph {a₀ : ℕ} (H' : SimpleGraph (Fin a₀)) (t : ℕ) :
    SimpleGraph (Fin (2 * a₀)) where
  Adj u v :=
    u ≠ v ∧ u.1 < 2 * a₀ - t ∧ v.1 < 2 * a₀ - t ∧
      (∀ (hu : u.1 < a₀) (hv : v.1 < a₀), H'.Adj ⟨u.1, hu⟩ ⟨v.1, hv⟩)
  symm := ⟨fun _ _ h => ⟨h.1.symm, h.2.2.1, h.2.1, fun hv hu => H'.symm.symm _ _ (h.2.2.2 hu hv)⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

/-- **Corollary 1 (Graph Reduction):** For `a₀ ≥ 3`, `1 ≤ t ≤ a₀`, and any `H' : SimpleGraph (Fin a₀)`,
`reductionGraph H' t` has an `a₀`-clique if and only if `H'` has a `t`-clique. -/
theorem corollary1_reduction_clique_iff {a₀ t : ℕ} (ha : 3 ≤ a₀) (_ht1 : 1 ≤ t) (hta : t ≤ a₀)
    (H' : SimpleGraph (Fin a₀)) :
    (∃ W : Finset (Fin (2 * a₀)), (reductionGraph H' t).IsNClique a₀ W) ↔
      ∃ C : Finset (Fin a₀), H'.IsNClique t C := by
  let U : Finset (Fin (2 * a₀)) :=
    Finset.univ.filter (fun v : Fin (2 * a₀) => a₀ ≤ v.1 ∧ v.1 < 2 * a₀ - t)
  have hU_card : U.card = a₀ - t := by
    let f : Fin (a₀ - t) → Fin (2 * a₀) := fun j => ⟨a₀ + j.1, by omega⟩
    have hf_inj : Function.Injective f := fun x y h => by
      apply Fin.ext
      have := congrArg Fin.val h
      dsimp [f] at this
      omega
    have hU_eq : U = Finset.univ.image f := by
      ext v
      simp only [U, f, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
      constructor
      · intro hv
        refine ⟨⟨v.1 - a₀, by omega⟩, ?_⟩
        apply Fin.ext
        dsimp
        omega
      · rintro ⟨j, rfl⟩
        have hj := j.isLt
        dsimp [f]
        exact ⟨by omega, by omega⟩
    rw [hU_eq, Finset.card_image_of_injective _ hf_inj, Finset.card_univ, Fintype.card_fin]
  constructor
  · rintro ⟨W, hW⟩
    rw [SimpleGraph.isNClique_iff] at hW
    rcases hW with ⟨hWclique, hWcard⟩
    -- Since `a₀ ≥ 3 ≥ 2`, every vertex in `W` has a neighbor in `W`, so cannot be isolated.
    have hW_lt : ∀ v ∈ W, v.1 < 2 * a₀ - t := by
      intro v hv
      have hex : ∃ w ∈ W, w ≠ v := by
        by_contra hno
        push Not at hno
        have hsub : W ⊆ {v} := fun w hw => Finset.mem_singleton.mpr (hno w hw)
        have := Finset.card_le_card hsub
        rw [Finset.card_singleton, hWcard] at this
        omega
      rcases hex with ⟨w, hw, hne⟩
      exact (hWclique hv hw hne.symm).2.1
    let W₁ : Finset (Fin (2 * a₀)) := W.filter (fun v => v.1 < a₀)
    let W₂ : Finset (Fin (2 * a₀)) := W.filter (fun v => ¬ v.1 < a₀)
    have hW_split : W₁.card + W₂.card = W.card :=
      Finset.card_filter_add_card_filter_not (p := fun v : Fin (2 * a₀) => v.1 < a₀)
    have hW₂_sub : W₂ ⊆ U := by
      intro v hv
      rcases Finset.mem_filter.mp hv with ⟨hvW, hvge⟩
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ v, ⟨by omega, hW_lt v hvW⟩⟩
    have hW₂_le : W₂.card ≤ a₀ - t := by
      rw [← hU_card]
      exact Finset.card_le_card hW₂_sub
    have hW₁_ge : t ≤ W₁.card := by omega
    let proj : Fin (2 * a₀) → Fin a₀ := fun v =>
      if hv : v.1 < a₀ then ⟨v.1, hv⟩ else ⟨0, by omega⟩
    have hproj_inj : Set.InjOn proj (W₁ : Set (Fin (2 * a₀))) := by
      intro u hu v hv heq
      have hu' : u.1 < a₀ := (Finset.mem_filter.mp hu).2
      have hv' : v.1 < a₀ := (Finset.mem_filter.mp hv).2
      have heq' : (⟨u.1, hu'⟩ : Fin a₀) = ⟨v.1, hv'⟩ := by
        simpa [proj, hu', hv'] using heq
      exact Fin.ext (congrArg (Fin.val : Fin a₀ → ℕ) heq')
    let C₀ : Finset (Fin a₀) := W₁.image proj
    have hC₀_card : t ≤ C₀.card := by
      rw [Finset.card_image_of_injOn hproj_inj]
      exact hW₁_ge
    obtain ⟨C, hCsub, hCcard⟩ := Finset.exists_subset_card_eq hC₀_card
    refine ⟨C, ?_⟩
    rw [SimpleGraph.isNClique_iff]
    refine ⟨?_, hCcard⟩
    intro x hx y hy hne
    rcases Finset.mem_image.mp (hCsub hx) with ⟨u, huW₁, rfl⟩
    rcases Finset.mem_image.mp (hCsub hy) with ⟨v, hvW₁, rfl⟩
    have huW : u ∈ W := (Finset.mem_filter.mp huW₁).1
    have hvW : v ∈ W := (Finset.mem_filter.mp hvW₁).1
    have hu' : u.1 < a₀ := (Finset.mem_filter.mp huW₁).2
    have hv' : v.1 < a₀ := (Finset.mem_filter.mp hvW₁).2
    have huv : u ≠ v := fun h => hne (by subst h; rfl)
    have hadj := (hWclique huW hvW huv).2.2.2 hu' hv'
    have hpu : proj u = ⟨u.1, hu'⟩ := by simp [proj, hu']
    have hpv : proj v = ⟨v.1, hv'⟩ := by simp [proj, hv']
    rw [hpu, hpv]
    exact hadj
  · rintro ⟨C, hC⟩
    rw [SimpleGraph.isNClique_iff] at hC
    rcases hC with ⟨hCclique, hCcard⟩
    let lift : Fin a₀ → Fin (2 * a₀) := fun x => ⟨x.1, by omega⟩
    have hlift_inj : Function.Injective lift := fun x y h =>
      Fin.ext (congrArg (Fin.val : Fin (2 * a₀) → ℕ) h)
    let C' : Finset (Fin (2 * a₀)) := C.image lift
    have hC'_card : C'.card = t := by
      rw [Finset.card_image_of_injOn hlift_inj.injOn, hCcard]
    have hdisj : Disjoint C' U := by
      rw [Finset.disjoint_left]
      intro v hvC' hvU
      rcases Finset.mem_image.mp hvC' with ⟨x, _, rfl⟩
      have hge : a₀ ≤ x.1 := (Finset.mem_filter.mp hvU).2.1
      omega
    refine ⟨C' ∪ U, ?_⟩
    rw [SimpleGraph.isNClique_iff]
    refine ⟨?_, ?_⟩
    · intro u hu v hv hne
      have hlt_bound : ∀ w ∈ C' ∪ U, w.1 < 2 * a₀ - t := by
        intro w hw
        rcases Finset.mem_union.mp hw with hwC' | hwU
        · rcases Finset.mem_image.mp hwC' with ⟨x, _, rfl⟩
          dsimp [lift]
          omega
        · exact (Finset.mem_filter.mp hwU).2.2
      refine ⟨hne, hlt_bound u hu, hlt_bound v hv, ?_⟩
      intro hu_lt hv_lt
      have huC' : u ∈ C' := by
        rcases Finset.mem_union.mp (Finset.mem_coe.mp hu) with h | h
        · exact h
        · exact absurd (Finset.mem_filter.mp h).2.1 (by omega)
      have hvC' : v ∈ C' := by
        rcases Finset.mem_union.mp (Finset.mem_coe.mp hv) with h | h
        · exact h
        · exact absurd (Finset.mem_filter.mp h).2.1 (by omega)
      rcases Finset.mem_image.mp huC' with ⟨x, hxC, rfl⟩
      rcases Finset.mem_image.mp hvC' with ⟨y, hyC, rfl⟩
      have hxy : x ≠ y := fun h => hne (by subst h; rfl)
      have hEqx : (⟨(lift x).1, hu_lt⟩ : Fin a₀) = x := Fin.ext rfl
      have hEqy : (⟨(lift y).1, hv_lt⟩ : Fin a₀) = y := Fin.ext rfl
      rw [hEqx, hEqy]
      exact hCclique hxC hyC hxy
    · rw [Finset.card_union_of_disjoint hdisj, hC'_card, hU_card]
      omega

/-- **Corollary 1 (End-to-End Reduction to Induced Clique on `G_{2a₀, a₀}`):**
For `a₀ ≥ 3` and `1 ≤ t ≤ a₀`, `G_{2a₀, a₀}[S(reductionGraph H' t)]` has an `a₀.choose 2`-clique
if and only if `H'` has a `t`-clique. -/
theorem corollary1_end_to_end_reduction {a₀ t : ℕ} (ha : 3 ≤ a₀) (ht1 : 1 ≤ t) (hta : t ≤ a₀)
    (H' : SimpleGraph (Fin a₀)) :
    (∃ Q : Finset (inducedVerts (k := a₀) (reductionGraph H' t)),
        ((juknaGraph (2 * a₀) a₀).induce (inducedVerts (reductionGraph H' t))).IsNClique
          (a₀.choose 2) Q) ↔
      ∃ C : Finset (Fin a₀), H'.IsNClique t C :=
  (theorem1_monotone_projection_equiv ha (by omega) (reductionGraph H' t)).trans
    (corollary1_reduction_clique_iff ha ht1 hta H')

/-- The block sizes `N(2a, a) = |V_{2a, a}|` are strictly increasing for `a ≥ 3`. -/
lemma card_gVert_double_strictMono :
    StrictMono (fun a : ℕ => Fintype.card (GVert (2 * (a + 3)) (a + 3))) := by
  refine strictMono_nat_of_lt_succ fun a => ?_
  simp only [card_gVert]
  have h1 : (a + 3).choose 2 < (a + 1 + 3).choose 2 := by
    have heq : (a + 1 + 3).choose 2 = (a + 3).choose 1 + (a + 3).choose 2 := by
      rw [show a + 1 + 3 = (a + 3) + 1 by omega]
      exact Nat.choose_succ_succ (a + 3) 1
    rw [heq, Nat.choose_one_right]
    omega
  have h2 : 2 * (a + 3) * (2 * (a + 3) - 1) ≤ 2 * (a + 1 + 3) * (2 * (a + 1 + 3) - 1) := by
    apply Nat.mul_le_mul <;> omega
  have hpos : 0 < 2 * (a + 3) * (2 * (a + 3) - 1) := Nat.mul_pos (by omega) (by omega)
  calc
    (a + 3).choose 2 * (2 * (a + 3) * (2 * (a + 3) - 1))
        < (a + 1 + 3).choose 2 * (2 * (a + 3) * (2 * (a + 3) - 1)) :=
          Nat.mul_lt_mul_of_pos_right h1 hpos
    _ ≤ (a + 1 + 3).choose 2 * (2 * (a + 1 + 3) * (2 * (a + 1 + 3) - 1)) :=
          Nat.mul_le_mul_left _ h2

/-! ### 6. Corollary 2: Core Disjoint-Clique Pair-Collision Lemma -/

/-- **Corollary 2 (Core Disjoint-Clique Pair-Collision Lemma):**
Let `A, B ⊆ V_{m, k}` be disjoint cliques of `G_{m, k}` with `|A| + |B| > k.choose 2`.
Let `I_A = A.image GVert.pair` and `I_B = B.image GVert.pair`. Then:
1. `|I_A| = |A|` and `|I_B| = |B|`;
2. `I_A ∩ I_B` is nonempty;
3. Setting `a = |I_A|`, we have `1 ≤ a ≤ k.choose 2` and `|univ \ I_B| < a`
   (the exact threshold separation `Th_a^K(p_{I_A}) = 1`, `Th_a^K(q_{I_B}) = 0`);
4. Every common pair `p ∈ I_A ∩ I_B` determines a unique vertex `x ∈ A` with `x.pair = p`
   and a unique vertex `y ∈ B` with `y.pair = p`, and these vertices satisfy `x ≠ y` and
   `¬ (juknaGraph m k).Adj x y`. -/
theorem corollary2_disjoint_clique_pair_collision {m k : ℕ}
    {A B : Finset (GVert m k)}
    (hdisj : Disjoint A B)
    (hA : (juknaGraph m k).IsClique (A : Set (GVert m k)))
    (hB : (juknaGraph m k).IsClique (B : Set (GVert m k)))
    (hsum : k.choose 2 < A.card + B.card) :
    let IA := A.image GVert.pair
    let IB := B.image GVert.pair
    IA.card = A.card ∧
    IB.card = B.card ∧
    (IA ∩ IB).Nonempty ∧
    (1 ≤ IA.card ∧ IA.card ≤ k.choose 2 ∧ (Finset.univ \ IB).card < IA.card) ∧
    ∀ p ∈ IA ∩ IB,
      (∃! x : GVert m k, x ∈ A ∧ x.pair = p) ∧
      (∃! y : GVert m k, y ∈ B ∧ y.pair = p) ∧
      (∀ x ∈ A, ∀ y ∈ B, x.pair = p → y.pair = p → x ≠ y ∧ ¬ (juknaGraph m k).Adj x y) := by
  intro IA IB
  have hIA_card : IA.card = A.card := card_image_pair_of_isClique hA
  have hIB_card : IB.card = B.card := card_image_pair_of_isClique hB
  have hA_le : A.card ≤ k.choose 2 := card_le_choose_two_of_isClique hA
  have hB_le : B.card ≤ k.choose 2 := card_le_choose_two_of_isClique hB
  have hunion_le : (IA ∪ IB).card ≤ k.choose 2 := by
    calc
      (IA ∪ IB).card ≤ Fintype.card (IndexPair k) := Finset.card_le_univ _
      _ = k.choose 2 := card_indexPair k
  have hinter_pos : 0 < (IA ∩ IB).card := by
    have hinc := Finset.card_inter_add_card_union IA IB
    omega
  have hinter_ne : (IA ∩ IB).Nonempty := Finset.card_pos.mp hinter_pos
  have hcomp_lt : (Finset.univ \ IB).card < IA.card := by
    have hsdiff : (Finset.univ \ IB).card = Fintype.card (IndexPair k) - IB.card := by
      rw [Finset.card_sdiff_of_subset (Finset.subset_univ IB), Finset.card_univ]
    rw [hsdiff, card_indexPair]
    omega
  refine ⟨hIA_card, hIB_card, hinter_ne, ⟨by omega, by omega, hcomp_lt⟩, ?_⟩
  intro p hp
  rcases Finset.mem_inter.mp hp with ⟨hpA, hpB⟩
  rcases Finset.mem_image.mp hpA with ⟨x₀, hx₀A, hx₀p⟩
  rcases Finset.mem_image.mp hpB with ⟨y₀, hy₀B, hy₀p⟩
  refine ⟨⟨x₀, ⟨hx₀A, hx₀p⟩, ?_⟩, ⟨y₀, ⟨hy₀B, hy₀p⟩, ?_⟩, ?_⟩
  · rintro x ⟨hxA, hxp⟩
    exact pair_injOn_of_isClique hA hxA hx₀A (hxp.trans hx₀p.symm)
  · rintro y ⟨hyB, hyp⟩
    exact pair_injOn_of_isClique hB hyB hy₀B (hyp.trans hy₀p.symm)
  · intro x hxA y hyB hxp hyp
    have hne : x ≠ y := fun h => by
      subst h
      exact Finset.disjoint_left.mp hdisj hxA hyB
    have hnotadj : ¬ (juknaGraph m k).Adj x y := fun hadj =>
      hadj.1 (hxp.trans hyp.symm)
    exact ⟨hne, hnotadj⟩

/-- Direct existence of a valid Clique-Game non-edge answer `(x, y) ∈ A × B` from any pair
of disjoint cliques `A, B` with `|A| + |B| > ω(G_{m, k})`. -/
theorem corollary2_exists_cross_nonedge {m k : ℕ}
    {A B : Finset (GVert m k)}
    (hdisj : Disjoint A B)
    (hA : (juknaGraph m k).IsClique (A : Set (GVert m k)))
    (hB : (juknaGraph m k).IsClique (B : Set (GVert m k)))
    (hsum : k.choose 2 < A.card + B.card) :
    ∃ x ∈ A, ∃ y ∈ B, x ≠ y ∧ ¬ (juknaGraph m k).Adj x y := by
  have hcol := corollary2_disjoint_clique_pair_collision hdisj hA hB hsum
  rcases hcol.2.2.1 with ⟨p, hp⟩
  rcases hcol.2.2.2.2 p hp with ⟨⟨x, ⟨hxA, hxp⟩, _⟩, ⟨y, ⟨hyB, hyp⟩, _⟩, hnonedge⟩
  exact ⟨x, hxA, y, hyB, hnonedge x hxA y hyB hxp hyp⟩

#print axioms card_gVert
#print axioms juknaGraph_star_free
#print axioms lemma1_cliqueNum_eq
#print axioms theorem1_monotone_projection_equiv
#print axioms corollary1_reduction_clique_iff
#print axioms corollary1_end_to_end_reduction
#print axioms corollary2_disjoint_clique_pair_collision
#print axioms corollary2_exists_cross_nonedge

end OpenMath.JuknaIndClique
