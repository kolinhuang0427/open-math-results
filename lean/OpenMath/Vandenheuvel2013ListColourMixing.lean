import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Sigma
import Mathlib.Logic.Relation
import Mathlib.Tactic

/-!
# Bipartite Star-Gadget Reduction for `k`-List-Colour-Mixing (`k ≥ 3`)

Formalization of `targets/vandenheuvel-2013-3-list-colour-mixing/PROOF.md`, resolving the open
problem of Jan van den Heuvel (*The Complexity of Change*, Surveys in Combinatorics 2013 /
`arXiv:1312.2816v1`, Section 3.1) on the complexity class of `k`-List-Colour-Mixing for every
fixed integer `k ≥ 3`.

We formalize the polynomial-size bipartite star-gadget reduction from `Conn(S_3)` (connectivity
of the satisfying-assignment hypercube `G(φ)` of a `3`-CNF formula `φ`, which is
`PSPACE`-complete by Gopalan–Kolaitis–Maneva–Papadimitriou, *SIAM J. Comput.* 2009, Lemma 3.6)
to `3`-List-Colour-Mixing (and hence `k`-List-Colour-Mixing for every `k ≥ 3`) on bipartite
graphs with colour palette `⊆ {0, 1, 2, 3, 4}`.

## Main Theorems Formalized

1. **`raw3CNF_normalize_equiv`:** Any raw `3`-CNF formula (non-empty clauses of length `≤ 3`)
   normalizes to a `Norm3CNF` (clauses of width `1 ≤ k_j ≤ 3` on pairwise distinct variables)
   with at most as many clauses and the exact same set of satisfying assignments (hence the
   exact same solution hypercube `G(φ)`).
2. **`gadgetGraph_properties`:** For every normalized `3`-CNF formula `φ` on `n` variables and
   `m` clauses, the bipartite star-gadget graph `G_φ` with list assignment `L` over `Fin 5`
   satisfies:
   - `Fintype.card (GadgetVert φ) ≤ n + 4 * m`,
   - `(gadgetEdges φ).card ≤ 6 * m`,
   - `(gadgetGraph φ).IsBipartite`,
   - `∀ k ≥ 3, ListBound (gadgetList φ) k` (every vertex list has size `≤ 3 ≤ k`).
3. **`lemma1_exact_support`:** For every assignment `σ : Fin n → Bool`, the fiber `F(σ)` of
   valid `L`-colourings projecting to `σ` is non-empty iff `σ` satisfies `φ`.
4. **`lemma2_clause_to_canonical` & `lemma2_fiber_connected`:** For every satisfying assignment
   `σ ⊨ φ`, each clause gadget can be recoloured to its canonical extension in at most
   `width + 1 ≤ 4` single-vertex steps inside `F(σ)`, so every `α ∈ F(σ)` reaches the canonical
   extension in at most `4 * m` steps, and every non-empty fiber `F(σ)` is connected in
   `C_L(G_φ)` (diameter `≤ 8 * m`).
5. **`lemma3_transition_compatibility`:** Adjacent satisfying assignments `σ ~ σ'` in `G(φ)`
   admit adjacent valid `L`-colourings `α ∈ F(σ)` and `α' ∈ F(σ')` differing solely on `v_i`.
6. **`main_equivalence` & `main_reduction_theorem`:**
   - `Nonempty (ListColouring (gadgetGraph φ) (gadgetList φ)) ↔ Nonempty (SatAssignment φ)`,
   - `IsListMixing (gadgetGraph φ) (gadgetList φ) ↔ (solutionGraph φ).Connected`,
   - `(reconfigGraph (gadgetGraph φ) (gadgetList φ)).NonemptyConnected ↔
      (solutionGraph φ).NonemptyConnected`.
-/

namespace OpenMath.Vandenheuvel2013ListColourMixing

/-! ## Section 1: Simple Graphs, List Colourings, and Reconfiguration Graphs -/

/-- A simple undirected graph on vertex type `V`. -/
structure SGraph (V : Type*) where
  adj : V → V → Prop
  symm : ∀ {u v}, adj u v → adj v u
  loopless : ∀ v, ¬ adj v v

/-- Bipartiteness via a proper `2`-colouring `V → Bool`. -/
def SGraph.IsBipartite {V : Type*} (G : SGraph V) : Prop :=
  ∃ side : V → Bool, ∀ u v, G.adj u v → side u ≠ side v

/-- Reachability (existence of a finite path) in a simple graph. -/
def SGraph.Reachable {V : Type*} (G : SGraph V) : V → V → Prop :=
  Relation.ReflTransGen G.adj

lemma SGraph.reachable_symm {V : Type*} (G : SGraph V) {u v : V}
    (h : G.Reachable u v) : G.Reachable v u := by
  induction h with
  | refl => exact Relation.ReflTransGen.refl
  | tail _ hstep ih => exact Relation.ReflTransGen.head (G.symm hstep) ih

lemma SGraph.reachable_trans {V : Type*} (G : SGraph V) {u v w : V}
    (h1 : G.Reachable u v) (h2 : G.Reachable v w) : G.Reachable u w :=
  Relation.ReflTransGen.trans h1 h2

/-- Connectivity of a simple graph: every pair of vertices is connected by a path.
    Matches van den Heuvel's definition of `L`-list-mixing (`∀ α β, Reachable α β`). -/
def SGraph.Connected {V : Type*} (G : SGraph V) : Prop :=
  ∀ u v : V, G.Reachable u v

/-- Non-empty connectivity of a simple graph (for the non-vacuous convention). -/
def SGraph.NonemptyConnected {V : Type*} (G : SGraph V) : Prop :=
  Nonempty V ∧ G.Connected

/-- A list assignment giving each vertex a finite set of allowed colours from palette `C`. -/
abbrev ListAssignment (V C : Type*) := V → Finset C

/-- Upper bound `|L(w)| ≤ k` for all vertices `w`. -/
def ListBound {V C : Type*} (L : ListAssignment V C) (k : ℕ) : Prop :=
  ∀ w : V, (L w).card ≤ k

/-- A colouring `α : V → C` is a valid `L`-colouring of `G` if every vertex gets a colour from
    its list and adjacent vertices get distinct colours. -/
def IsValidListColouring {V C : Type*} (G : SGraph V) (L : ListAssignment V C)
    (α : V → C) : Prop :=
  (∀ w : V, α w ∈ L w) ∧ (∀ u v : V, G.adj u v → α u ≠ α v)

/-- Type of valid `L`-colourings of `G`. -/
abbrev ListColouring {V C : Type*} (G : SGraph V) (L : ListAssignment V C) :=
  { α : V → C // IsValidListColouring G L α }

/-- Single-vertex recolouring adjacency between two valid `L`-colourings. -/
def RecolourAdj {V C : Type*} {G : SGraph V} {L : ListAssignment V C}
    (α β : ListColouring G L) : Prop :=
  ∃ w : V, α.1 w ≠ β.1 w ∧ ∀ w' : V, w' ≠ w → α.1 w' = β.1 w'

/-- The `L`-colouring reconfiguration graph `C_L(G)`. -/
def reconfigGraph {V C : Type*} (G : SGraph V) (L : ListAssignment V C) :
    SGraph (ListColouring G L) where
  adj := RecolourAdj
  symm := by
    intro α β ⟨w, hne, heq⟩
    exact ⟨w, hne.symm, fun w' hw' => (heq w' hw').symm⟩
  loopless := by
    intro α ⟨w, hne, _⟩
    exact hne rfl

/-- `G` is `L`-list-mixing iff its reconfiguration graph `C_L(G)` is connected. -/
def IsListMixing {V C : Type*} (G : SGraph V) (L : ListAssignment V C) : Prop :=
  (reconfigGraph G L).Connected

/-! ## Section 2: Normalized `3`-CNF Formulas and the Solution Hypercube `G(φ)` -/

/-- A Boolean literal on `n` variables, encoded by its variable index `var : Fin n` and its
    forbidden polarity `forb : Bool` (`false` = positive literal `x_i`, `true` = negative
    literal `¬x_i`). Thus `σ` satisfies `l` iff `σ l.var ≠ l.forb`. -/
structure Lit (n : ℕ) where
  var : Fin n
  forb : Bool
  deriving DecidableEq

/-- A literal `l` is satisfied by assignment `σ : Fin n → Bool` iff `σ l.var ≠ l.forb`. -/
def Lit.SatisfiedBy {n : ℕ} (σ : Fin n → Bool) (l : Lit n) : Prop :=
  σ l.var ≠ l.forb

/-- A normalized `3`-CNF clause: `1 ≤ width ≤ 3` literals on pairwise distinct variables. -/
structure NormClause (n : ℕ) where
  width : ℕ
  width_pos : 1 ≤ width
  width_le : width ≤ 3
  lits : Fin width → Lit n
  distinct_vars : Function.Injective (fun r => (lits r).var)

/-- A normalized `3`-CNF formula on `n` variables and `m` clauses (`m ≥ 0`). -/
abbrev Norm3CNF (n m : ℕ) := Fin m → NormClause n

/-- Satisfaction of a normalized clause by `σ : Fin n → Bool`. -/
def SatisfiesClause {n : ℕ} (σ : Fin n → Bool) (C : NormClause n) : Prop :=
  ∃ r : Fin C.width, (C.lits r).SatisfiedBy σ

/-- Satisfaction of a normalized `3`-CNF formula by `σ : Fin n → Bool`. -/
def Satisfies {n m : ℕ} (φ : Norm3CNF n m) (σ : Fin n → Bool) : Prop :=
  ∀ j : Fin m, SatisfiesClause σ (φ j)

/-- Type of satisfying Boolean assignments of `φ`. -/
abbrev SatAssignment {n m : ℕ} (φ : Norm3CNF n m) :=
  { σ : Fin n → Bool // Satisfies φ σ }

/-- Hypercube adjacency on `{0, 1}^n`: two assignments differ in exactly one coordinate. -/
def HypercubeAdj {n : ℕ} (σ σ' : Fin n → Bool) : Prop :=
  ∃ i : Fin n, σ i ≠ σ' i ∧ ∀ i' : Fin n, i' ≠ i → σ i' = σ' i'

/-- The SAT solution hypercube `G(φ)`. -/
def solutionGraph {n m : ℕ} (φ : Norm3CNF n m) : SGraph (SatAssignment φ) where
  adj σ σ' := HypercubeAdj σ.1 σ'.1
  symm := by
    intro σ σ' ⟨i, hne, heq⟩
    exact ⟨i, hne.symm, fun i' hi' => (heq i' hi').symm⟩
  loopless := by
    intro σ ⟨i, hne, _⟩
    exact hne rfl

/-! ### Section 2.1: Exact Normalization of Raw `3`-CNF Formulas -/

/-- A raw (possibly unnormalized) non-empty `3`-CNF clause of length `1 ≤ len ≤ 3`. -/
structure Raw3Clause (n : ℕ) where
  lits : List (Lit n)
  nonempty : 1 ≤ lits.length
  len_le : lits.length ≤ 3

/-- Satisfaction of a raw clause. -/
def Raw3Clause.SatisfiedBy {n : ℕ} (σ : Fin n → Bool) (C : Raw3Clause n) : Prop :=
  ∃ l ∈ C.lits, l.SatisfiedBy σ

/-- Satisfaction of a raw `3`-CNF formula (list of raw clauses). -/
def SatisfiesRaw {n : ℕ} (ψ : List (Raw3Clause n)) (σ : Fin n → Bool) : Prop :=
  ∀ C ∈ ψ, C.SatisfiedBy σ

/-- Decidable tautology test: a clause contains both `x_i` and `¬x_i` for some `i`. -/
def Raw3Clause.isTautology {n : ℕ} (C : Raw3Clause n) : Bool :=
  C.lits.any fun l₁ => C.lits.any fun l₂ => decide (l₁.var = l₂.var ∧ l₁.forb ≠ l₂.forb)

lemma Raw3Clause.isTautology_eq_true_iff {n : ℕ} (C : Raw3Clause n) :
    C.isTautology = true ↔ ∃ l₁ ∈ C.lits, ∃ l₂ ∈ C.lits, l₁.var = l₂.var ∧ l₁.forb ≠ l₂.forb := by
  simp [Raw3Clause.isTautology]

lemma Raw3Clause.satisfied_of_isTautology {n : ℕ} (C : Raw3Clause n)
    (htaut : C.isTautology = true) (σ : Fin n → Bool) : C.SatisfiedBy σ := by
  rcases (C.isTautology_eq_true_iff).mp htaut with ⟨l₁, hl₁, l₂, hl₂, hvar, hforb⟩
  by_cases h : σ l₁.var = l₁.forb
  · refine ⟨l₂, hl₂, ?_⟩
    rw [Lit.SatisfiedBy, ← hvar, h]
    exact hforb
  · exact ⟨l₁, hl₁, h⟩

/-- Normalize a single non-tautological raw clause by deduplicating literals. -/
def Raw3Clause.toNormClause {n : ℕ} (C : Raw3Clause n) (hnt : C.isTautology = false) :
    NormClause n where
  width := C.lits.dedup.length
  width_pos := by
    have hne : C.lits ≠ [] := by
      intro h; have := C.nonempty; simp [h] at this
    have hne' : C.lits.dedup ≠ [] := by
      intro h
      rcases List.exists_mem_of_ne_nil C.lits hne with ⟨x, hx⟩
      have hx' : x ∈ C.lits.dedup := List.mem_dedup.mpr hx
      simp [h] at hx'
    exact List.length_pos_of_ne_nil hne'
  width_le := le_trans (C.lits.dedup_sublist.length_le) C.len_le
  lits := fun r => C.lits.dedup.get r
  distinct_vars := by
    intro r₁ r₂ hvar
    have hnodup : C.lits.dedup.Nodup := List.nodup_dedup C.lits
    have hmem₁ : C.lits.dedup.get r₁ ∈ C.lits := List.mem_dedup.mp (List.get_mem _ _)
    have hmem₂ : C.lits.dedup.get r₂ ∈ C.lits := List.mem_dedup.mp (List.get_mem _ _)
    have hforb : (C.lits.dedup.get r₁).forb = (C.lits.dedup.get r₂).forb := by
      by_contra hne
      have htaut : C.isTautology = true :=
        (C.isTautology_eq_true_iff).mpr ⟨_, hmem₁, _, hmem₂, hvar, hne⟩
      rw [htaut] at hnt
      cases hnt
    have heq : C.lits.dedup.get r₁ = C.lits.dedup.get r₂ := by
      cases h1 : C.lits.dedup.get r₁
      cases h2 : C.lits.dedup.get r₂
      simp_all
    exact (List.nodup_iff_injective_get.mp hnodup) heq

lemma Raw3Clause.toNormClause_sat_iff {n : ℕ} (C : Raw3Clause n) (hnt : C.isTautology = false)
    (σ : Fin n → Bool) :
    SatisfiesClause σ (C.toNormClause hnt) ↔ C.SatisfiedBy σ := by
  constructor
  · rintro ⟨r, hr⟩
    exact ⟨C.lits.dedup.get r, List.mem_dedup.mp (List.get_mem _ _), hr⟩
  · rintro ⟨l, hl, hsat⟩
    have hl' : l ∈ C.lits.dedup := List.mem_dedup.mpr hl
    rcases List.get_of_mem hl' with ⟨r, hr⟩
    refine ⟨r, ?_⟩
    change (C.lits.dedup.get r).SatisfiedBy σ
    rw [hr]
    exact hsat

/-- Filter out tautologies and normalize every remaining raw clause into a list of `NormClause`. -/
def normalizeRawList {n : ℕ} : List (Raw3Clause n) → List (NormClause n)
  | [] => []
  | C :: rest =>
      match h : C.isTautology with
      | true => normalizeRawList rest
      | false => C.toNormClause h :: normalizeRawList rest

lemma normalizeRawList_length_le {n : ℕ} (ψ : List (Raw3Clause n)) :
    (normalizeRawList ψ).length ≤ ψ.length := by
  induction ψ with
  | nil => simp [normalizeRawList]
  | cons C rest ih =>
      simp only [normalizeRawList]
      split
      · exact Nat.le_succ_of_le ih
      · exact Nat.succ_le_succ ih

lemma normalizeRawList_sat_iff {n : ℕ} (ψ : List (Raw3Clause n)) (σ : Fin n → Bool) :
    (∀ C ∈ normalizeRawList ψ, SatisfiesClause σ C) ↔ SatisfiesRaw ψ σ := by
  induction ψ with
  | nil => simp [normalizeRawList, SatisfiesRaw]
  | cons C rest ih =>
      simp only [normalizeRawList, SatisfiesRaw, List.mem_cons, forall_eq_or_imp]
      split
      · rename_i htaut
        rw [ih]
        exact ⟨fun h => ⟨C.satisfied_of_isTautology htaut σ, h⟩, fun h => h.2⟩
      · rename_i hnt
        simp only [List.mem_cons, forall_eq_or_imp]
        rw [C.toNormClause_sat_iff hnt σ, ih]
        rfl

/-- Exact normalization of any raw `3`-CNF formula into a `Norm3CNF` with `m ≤ ψ.length`
    preserving the set of satisfying assignments identically. -/
theorem raw3CNF_normalize_equiv {n : ℕ} (ψ : List (Raw3Clause n)) :
    ∃ (m : ℕ) (φ : Norm3CNF n m), m ≤ ψ.length ∧ ∀ σ : Fin n → Bool,
      Satisfies φ σ ↔ SatisfiesRaw ψ σ := by
  let L := normalizeRawList ψ
  refine ⟨L.length, fun j => L.get j, normalizeRawList_length_le ψ, ?_⟩
  intro σ
  rw [← normalizeRawList_sat_iff ψ σ]
  constructor
  · intro h C hC
    rcases List.get_of_mem hC with ⟨j, rfl⟩
    exact h j
  · intro h j
    exact h (L.get j) (List.get_mem _ _)

/-! ## Section 3: The Bipartite Star-Gadget Graph `G_φ` and List Assignment `L` -/

/-- Palette encoding of Boolean values `{false, true} ↪ Fin 5` as `{0, 1}`. -/
def boolColor : Bool → Fin 5
  | false => 0
  | true => 1

/-- Palette encoding of clause literal positions `r : Fin w` (`w ≤ 3`) into `{2, 3, 4} ⊆ Fin 5`. -/
def leafColor {w : ℕ} (hw : w ≤ 3) (r : Fin w) : Fin 5 :=
  ⟨r.1 + 2, by omega⟩

lemma boolColor_injective : Function.Injective boolColor := by
  intro a b h
  cases a <;> cases b <;> simp [boolColor] at h ⊢

lemma leafColor_injective {w : ℕ} (hw : w ≤ 3) : Function.Injective (leafColor hw) := by
  intro r₁ r₂ h
  apply Fin.ext
  have hval : r₁.1 + 2 = r₂.1 + 2 := congrArg Fin.val h
  omega

lemma boolColor_ne_leafColor {w : ℕ} (hw : w ≤ 3) (b : Bool) (r : Fin w) :
    boolColor b ≠ leafColor hw r := by
  intro h
  have hval := congrArg Fin.val h
  cases b <;> simp [boolColor, leafColor] at hval

lemma leafColor_ne_boolColor {w : ℕ} (hw : w ≤ 3) (r : Fin w) (b : Bool) :
    leafColor hw r ≠ boolColor b :=
  (boolColor_ne_leafColor hw b r).symm

lemma boolColor_mem_zero_one (b : Bool) : boolColor b ∈ ({0, 1} : Finset (Fin 5)) := by
  cases b <;> simp [boolColor]

/-- Vertices of the bipartite star-gadget graph `G_φ`:
    - `var i`: variable vertex `v_i` (`i ∈ Fin n`),
    - `leaf j r`: clause leaf vertex `u_{j,r}` (`j ∈ Fin m`, `r ∈ Fin (φ j).width`),
    - `center j h`: clause star-center `c_j` (present iff `2 ≤ (φ j).width`). -/
inductive GadgetVert {n m : ℕ} (φ : Norm3CNF n m) : Type
  | var (i : Fin n)
  | leaf (j : Fin m) (r : Fin (φ j).width)
  | center (j : Fin m) (h : 2 ≤ (φ j).width)
  deriving DecidableEq

/-- Explicit equivalence exhibiting finiteness and exact cardinality of `GadgetVert φ`. -/
def gadgetVertEquiv {n m : ℕ} (φ : Norm3CNF n m) :
    GadgetVert φ ≃
      Fin n ⊕ (Σ j : Fin m, Fin (φ j).width) ⊕ { j : Fin m // 2 ≤ (φ j).width } where
  toFun
    | .var i => Sum.inl i
    | .leaf j r => Sum.inr (Sum.inl ⟨j, r⟩)
    | .center j h => Sum.inr (Sum.inr ⟨j, h⟩)
  invFun
    | Sum.inl i => .var i
    | Sum.inr (Sum.inl ⟨j, r⟩) => .leaf j r
    | Sum.inr (Sum.inr ⟨j, h⟩) => .center j h
  left_inv v := by cases v <;> rfl
  right_inv x := by rcases x with i | ⟨j, r⟩ | ⟨j, h⟩ <;> rfl

instance {n m : ℕ} (φ : Norm3CNF n m) : Fintype (GadgetVert φ) :=
  Fintype.ofEquiv _ (gadgetVertEquiv φ).symm

/-- Adjacency relation of the star-gadget graph `G_φ`. -/
def gadgetAdj {n m : ℕ} (φ : Norm3CNF n m) : GadgetVert φ → GadgetVert φ → Prop
  | .var i, .leaf j r => ((φ j).lits r).var = i
  | .leaf j r, .var i => ((φ j).lits r).var = i
  | .leaf j _, .center j' _ => j = j'
  | .center j' _, .leaf j _ => j = j'
  | _, _ => False

instance {n m : ℕ} (φ : Norm3CNF n m) : DecidableRel (gadgetAdj φ) := fun u v => by
  cases u <;> cases v <;> simp only [gadgetAdj] <;> infer_instance

/-- The bipartite star-gadget simple graph `G_φ`. -/
def gadgetGraph {n m : ℕ} (φ : Norm3CNF n m) : SGraph (GadgetVert φ) where
  adj := gadgetAdj φ
  symm := by
    intro u v h
    cases u <;> cases v <;> exact h
  loopless := by
    intro v h
    cases v <;> simp [gadgetAdj] at h

/-- Explicit bipartition of `G_φ`: `A = {v_i} ∪ {c_j}` (`false`), `B = {u_{j,r}}` (`true`). -/
def gadgetSide {n m : ℕ} (φ : Norm3CNF n m) : GadgetVert φ → Bool
  | .var _ => false
  | .center _ _ => false
  | .leaf _ _ => true

lemma gadgetGraph_bipartite {n m : ℕ} (φ : Norm3CNF n m) : (gadgetGraph φ).IsBipartite := by
  refine ⟨gadgetSide φ, ?_⟩
  intro u v h
  cases u <;> cases v <;> simp [gadgetGraph, gadgetAdj, gadgetSide] at h ⊢

/-- Vertex-count bound `|V(G_φ)| ≤ n + 4m`. -/
lemma gadgetVert_card_le {n m : ℕ} (φ : Norm3CNF n m) :
    Fintype.card (GadgetVert φ) ≤ n + 4 * m := by
  rw [Fintype.card_congr (gadgetVertEquiv φ)]
  simp only [Fintype.card_sum, Fintype.card_fin, Fintype.card_sigma]
  have hleaf : (∑ j : Fin m, (φ j).width) ≤ 3 * m := by
    calc
      (∑ j : Fin m, (φ j).width) ≤ ∑ _j : Fin m, 3 :=
        Finset.sum_le_sum fun j _ => (φ j).width_le
      _ = 3 * m := by simp [Nat.mul_comm]
  have hcenter : Fintype.card { j : Fin m // 2 ≤ (φ j).width } ≤ m := by
    simpa [Fintype.card_fin] using Fintype.card_subtype_le (fun j : Fin m => 2 ≤ (φ j).width)
  omega

/-- Undirected edges of `G_φ`, canonically oriented from bipartition side `A` (`false`)
    to bipartition side `B` (`true`). -/
def gadgetEdges {n m : ℕ} (φ : Norm3CNF n m) : Finset (GadgetVert φ × GadgetVert φ) :=
  Finset.univ.filter fun p =>
    gadgetSide φ p.1 = false ∧ gadgetSide φ p.2 = true ∧ gadgetAdj φ p.1 p.2

/-- Every adjacency in `G_φ` appears in `gadgetEdges φ` in a unique orientation. -/
lemma gadgetAdj_iff_mem_gadgetEdges {n m : ℕ} (φ : Norm3CNF n m) (u v : GadgetVert φ) :
    (gadgetGraph φ).adj u v ↔ (u, v) ∈ gadgetEdges φ ∨ (v, u) ∈ gadgetEdges φ := by
  constructor
  · intro h
    cases u <;> cases v <;> simp [gadgetGraph, gadgetAdj] at h
    · exact Or.inl (Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl, rfl, h⟩)
    · exact Or.inr (Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl, rfl, h⟩)
    · exact Or.inr (Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl, rfl, h⟩)
    · exact Or.inl (Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl, rfl, h⟩)
  · rintro (h | h)
    · simp only [gadgetEdges, Finset.mem_filter, Finset.mem_univ, true_and] at h
      exact h.2.2
    · simp only [gadgetEdges, Finset.mem_filter, Finset.mem_univ, true_and] at h
      exact (gadgetGraph φ).symm h.2.2

/-- Edge-count bound `|E(G_φ)| ≤ 6m`. -/
lemma gadgetEdges_card_le {n m : ℕ} (φ : Norm3CNF n m) :
    (gadgetEdges φ).card ≤ 6 * m := by
  let varEdges : Finset (GadgetVert φ × GadgetVert φ) :=
    Finset.univ.image fun (p : Σ j : Fin m, Fin (φ j).width) =>
      (GadgetVert.var ((φ p.1).lits p.2).var, GadgetVert.leaf p.1 p.2)
  let centerEdges : Finset (GadgetVert φ × GadgetVert φ) :=
    Finset.univ.image fun (p : Σ j : { j : Fin m // 2 ≤ (φ j).width }, Fin (φ j.1).width) =>
      (GadgetVert.center p.1.1 p.1.2, GadgetVert.leaf p.1.1 p.2)
  have hsub : gadgetEdges φ ⊆ varEdges ∪ centerEdges := by
    intro ⟨u, v⟩ hp
    simp only [gadgetEdges, Finset.mem_filter, Finset.mem_univ, true_and] at hp
    rcases hp with ⟨hsu, hsv, hadj⟩
    cases u <;> cases v <;> simp [gadgetSide, gadgetAdj] at hsu hsv hadj
    · rename_i i j r
      apply Finset.mem_union_left
      refine Finset.mem_image.mpr ⟨⟨j, r⟩, Finset.mem_univ _, ?_⟩
      simp [hadj]
    · rename_i j' h j r
      subst hadj
      apply Finset.mem_union_right
      exact Finset.mem_image.mpr ⟨⟨⟨j, h⟩, r⟩, Finset.mem_univ _, rfl⟩
  have hvar_le : varEdges.card ≤ 3 * m := by
    calc
      varEdges.card ≤ Fintype.card (Σ j : Fin m, Fin (φ j).width) := Finset.card_image_le
      _ = ∑ j : Fin m, (φ j).width := by simp
      _ ≤ ∑ _j : Fin m, 3 := Finset.sum_le_sum fun j _ => (φ j).width_le
      _ = 3 * m := by simp [Nat.mul_comm]
  have hcenter_le : centerEdges.card ≤ 3 * m := by
    calc
      centerEdges.card ≤ Fintype.card (Σ j : { j : Fin m // 2 ≤ (φ j).width }, Fin (φ j.1).width) :=
        Finset.card_image_le
      _ = ∑ j : { j : Fin m // 2 ≤ (φ j).width }, (φ j.1).width := by simp
      _ ≤ ∑ _j : { j : Fin m // 2 ≤ (φ j).width }, 3 := Finset.sum_le_sum fun j _ => (φ j.1).width_le
      _ = Fintype.card { j : Fin m // 2 ≤ (φ j).width } * 3 := by simp
      _ ≤ m * 3 := by
        apply Nat.mul_le_mul_right
        simpa [Fintype.card_fin] using Fintype.card_subtype_le (fun j : Fin m => 2 ≤ (φ j).width)
      _ = 3 * m := Nat.mul_comm _ _
  calc
    (gadgetEdges φ).card ≤ (varEdges ∪ centerEdges).card := Finset.card_le_card hsub
    _ ≤ varEdges.card + centerEdges.card := Finset.card_union_le _ _
    _ ≤ 3 * m + 3 * m := Nat.add_le_add hvar_le hcenter_le
    _ = 6 * m := by omega

/-- The list assignment `L : V(G_φ) → 2^{Fin 5}` from `PROOF.md` §3.2:
    - `L(v_i) = {0, 1}`,
    - `L(u_{j,r}) = {s_{j,r}}` if `width = 1`, else `{s_{j,r}, r + 2}`,
    - `L(c_j) = {2, ..., width + 1}` (image of `leafColor`). -/
def gadgetList {n m : ℕ} (φ : Norm3CNF n m) : ListAssignment (GadgetVert φ) (Fin 5)
  | .var _ => {0, 1}
  | .leaf j r =>
      if 2 ≤ (φ j).width then
        {boolColor ((φ j).lits r).forb, leafColor (φ j).width_le r}
      else
        {boolColor ((φ j).lits r).forb}
  | .center j _ =>
      Finset.univ.image (fun r : Fin (φ j).width => leafColor (φ j).width_le r)

/-- Every vertex list has size `≤ 3`, hence `≤ k` for every `k ≥ 3`. -/
lemma gadgetList_card_le_three {n m : ℕ} (φ : Norm3CNF n m) :
    ListBound (gadgetList φ) 3 := by
  intro w
  cases w with
  | var i =>
      simp [gadgetList]
  | leaf j r =>
      simp only [gadgetList]
      split
      · exact le_trans (Finset.card_le_two) (by omega)
      · simp
  | center j h =>
      simp only [gadgetList]
      calc
        (Finset.univ.image (fun r : Fin (φ j).width => leafColor (φ j).width_le r)).card
            ≤ (Finset.univ : Finset (Fin (φ j).width)).card := Finset.card_image_le
        _ = (φ j).width := by simp
        _ ≤ 3 := (φ j).width_le

lemma gadgetList_bound_ge_three {n m : ℕ} (φ : Norm3CNF n m) {k : ℕ} (hk : 3 ≤ k) :
    ListBound (gadgetList φ) k :=
  fun w => le_trans (gadgetList_card_le_three φ w) hk

/-- Summary of structural properties of `(G_φ, L)`. -/
theorem gadgetGraph_properties {n m : ℕ} (φ : Norm3CNF n m) :
    Fintype.card (GadgetVert φ) ≤ n + 4 * m ∧
    (gadgetEdges φ).card ≤ 6 * m ∧
    (gadgetGraph φ).IsBipartite ∧
    (∀ k ≥ 3, ListBound (gadgetList φ) k) :=
  ⟨gadgetVert_card_le φ, gadgetEdges_card_le φ, gadgetGraph_bipartite φ,
    fun _ hk => gadgetList_bound_ge_three φ hk⟩

/-! ## Section 4: Fibers, Canonical Extensions, and Lemma 1 (Exact Support) -/

/-- Projection of a valid `L`-colouring of `G_φ` onto `{0, 1}^n` via the variable vertices `v_i`. -/
def proj {n m : ℕ} {φ : Norm3CNF n m}
    (α : ListColouring (gadgetGraph φ) (gadgetList φ)) : Fin n → Bool :=
  fun i => decide (α.1 (.var i) = 1)

lemma boolColor_proj {n m : ℕ} {φ : Norm3CNF n m}
    (α : ListColouring (gadgetGraph φ) (gadgetList φ)) (i : Fin n) :
    boolColor (proj α i) = α.1 (.var i) := by
  have hmem : α.1 (.var i) ∈ ({0, 1} : Finset (Fin 5)) := α.2.1 (.var i)
  simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
  rcases hmem with h0 | h1
  · simp [proj, h0, boolColor]
  · simp [proj, h1, boolColor]

/-- Membership of a colouring `α` in the fiber `F(σ)`. -/
def InFiber {n m : ℕ} {φ : Norm3CNF n m} (σ : Fin n → Bool)
    (α : ListColouring (gadgetGraph φ) (gadgetList φ)) : Prop :=
  proj α = σ

lemma inFiber_iff_vars {n m : ℕ} {φ : Norm3CNF n m} (σ : Fin n → Bool)
    (α : ListColouring (gadgetGraph φ) (gadgetList φ)) :
    InFiber σ α ↔ ∀ i : Fin n, α.1 (.var i) = boolColor (σ i) := by
  constructor
  · intro h i
    rw [← h, boolColor_proj]
  · intro h
    funext i
    apply boolColor_injective
    rw [boolColor_proj, h i]

/-- Canonical extension of `σ : Fin n → Bool` given a witness literal index `r₀ j` for each
    clause `j`. Handles both unit (`width = 1`) and binary/ternary (`width ∈ {2, 3}`) clauses
    uniformly. -/
def canonicalColor {n m : ℕ} (φ : Norm3CNF n m) (σ : Fin n → Bool)
    (r₀ : ∀ j : Fin m, Fin (φ j).width) : GadgetVert φ → Fin 5
  | .var i => boolColor (σ i)
  | .leaf j r =>
      if r = r₀ j then boolColor ((φ j).lits r).forb else leafColor (φ j).width_le r
  | .center j _ => leafColor (φ j).width_le (r₀ j)

lemma canonicalColor_valid {n m : ℕ} (φ : Norm3CNF n m) (σ : Fin n → Bool)
    (r₀ : ∀ j : Fin m, Fin (φ j).width)
    (hr₀ : ∀ j : Fin m, ((φ j).lits (r₀ j)).SatisfiedBy σ) :
    IsValidListColouring (gadgetGraph φ) (gadgetList φ) (canonicalColor φ σ r₀) := by
  constructor
  · intro w
    cases w with
    | var i =>
        exact boolColor_mem_zero_one (σ i)
    | leaf j r =>
        simp only [canonicalColor, gadgetList]
        by_cases hw : 2 ≤ (φ j).width
        · simp only [hw, ↓reduceIte]
          by_cases hr : r = r₀ j
          · simp only [hr, ↓reduceIte]; simp
          · simp only [hr, ↓reduceIte]; simp
        · simp only [hw, ↓reduceIte]
          have h1 : (φ j).width = 1 := by have := (φ j).width_pos; omega
          have hr : r = r₀ j := Fin.ext (by omega)
          simp only [hr, ↓reduceIte]; simp
    | center j h =>
        simp only [canonicalColor, gadgetList]
        exact Finset.mem_image.mpr ⟨r₀ j, Finset.mem_univ _, rfl⟩
  · intro u v hadj
    cases u <;> cases v <;> simp only [gadgetGraph, gadgetAdj] at hadj
    · -- var i — leaf j r
      rename_i i j r
      subst hadj
      simp only [canonicalColor]
      by_cases hr : r = r₀ j
      · simp only [hr, ↓reduceIte]
        intro hcol
        exact hr₀ j (boolColor_injective hcol)
      · simp only [hr, ↓reduceIte]
        exact boolColor_ne_leafColor (φ j).width_le _ _
    · -- leaf j r — var i
      rename_i j r i
      subst hadj
      simp only [canonicalColor]
      by_cases hr : r = r₀ j
      · simp only [hr, ↓reduceIte]
        intro hcol
        exact hr₀ j (boolColor_injective hcol.symm)
      · simp only [hr, ↓reduceIte]
        exact leafColor_ne_boolColor (φ j).width_le _ _
    · -- leaf j r — center j' h
      rename_i j r j' h
      subst hadj
      simp only [canonicalColor]
      by_cases hr : r = r₀ j
      · simp only [hr, ↓reduceIte]
        exact boolColor_ne_leafColor (φ j).width_le _ _
      · simp only [hr, ↓reduceIte]
        intro hcol
        exact hr (leafColor_injective (φ j).width_le hcol)
    · -- center j' h — leaf j r
      rename_i j' h j r
      subst hadj
      simp only [canonicalColor]
      by_cases hr : r = r₀ j
      · simp only [hr, ↓reduceIte]
        exact leafColor_ne_boolColor (φ j).width_le _ _
      · simp only [hr, ↓reduceIte]
        intro hcol
        exact hr (leafColor_injective (φ j).width_le hcol.symm)

/-- Packaged canonical valid `L`-colouring in `F(σ)` for any satisfaction witness `r₀`. -/
def canonicalExt {n m : ℕ} (φ : Norm3CNF n m) (σ : Fin n → Bool)
    (r₀ : ∀ j : Fin m, Fin (φ j).width)
    (hr₀ : ∀ j : Fin m, ((φ j).lits (r₀ j)).SatisfiedBy σ) :
    ListColouring (gadgetGraph φ) (gadgetList φ) :=
  ⟨canonicalColor φ σ r₀, canonicalColor_valid φ σ r₀ hr₀⟩

lemma canonicalExt_inFiber {n m : ℕ} (φ : Norm3CNF n m) (σ : Fin n → Bool)
    (r₀ : ∀ j : Fin m, Fin (φ j).width)
    (hr₀ : ∀ j : Fin m, ((φ j).lits (r₀ j)).SatisfiedBy σ) :
    InFiber σ (canonicalExt φ σ r₀ hr₀) :=
  (inFiber_iff_vars σ _).mpr fun _ => rfl

/-- **Lemma 1 (Exact Support):** The fiber `F(σ)` is non-empty iff `σ ⊨ φ`. -/
theorem lemma1_exact_support {n m : ℕ} (φ : Norm3CNF n m) (σ : Fin n → Bool) :
    (∃ α : ListColouring (gadgetGraph φ) (gadgetList φ), InFiber σ α) ↔ Satisfies φ σ := by
  constructor
  · rintro ⟨α, hα⟩ j
    have hvars := (inFiber_iff_vars σ α).mp hα
    by_cases hw : 2 ≤ (φ j).width
    · have hc : α.1 (.center j hw) ∈ gadgetList φ (.center j hw) := α.2.1 (.center j hw)
      simp only [gadgetList, Finset.mem_image, Finset.mem_univ, true_and] at hc
      rcases hc with ⟨r, hr⟩
      have hleaf_mem : α.1 (.leaf j r) ∈ gadgetList φ (.leaf j r) := α.2.1 (.leaf j r)
      simp only [gadgetList, hw, ↓reduceIte, Finset.mem_insert, Finset.mem_singleton] at hleaf_mem
      have hne_c : α.1 (.leaf j r) ≠ α.1 (.center j hw) :=
        α.2.2 (.leaf j r) (.center j hw) rfl
      have hleaf_eq : α.1 (.leaf j r) = boolColor ((φ j).lits r).forb := by
        rcases hleaf_mem with h1 | h2
        · exact h1
        · exact absurd (h2.trans hr) hne_c
      have hne_v : α.1 (.var ((φ j).lits r).var) ≠ α.1 (.leaf j r) :=
        α.2.2 (.var ((φ j).lits r).var) (.leaf j r) rfl
      refine ⟨r, ?_⟩
      intro heq
      apply hne_v
      rw [hvars, hleaf_eq, heq]
    · let r : Fin (φ j).width := ⟨0, Nat.lt_of_lt_of_le Nat.zero_lt_one (φ j).width_pos⟩
      have hleaf_mem : α.1 (.leaf j r) ∈ gadgetList φ (.leaf j r) := α.2.1 (.leaf j r)
      simp only [gadgetList, hw, ↓reduceIte, Finset.mem_singleton] at hleaf_mem
      have hne_v : α.1 (.var ((φ j).lits r).var) ≠ α.1 (.leaf j r) :=
        α.2.2 (.var ((φ j).lits r).var) (.leaf j r) rfl
      refine ⟨r, ?_⟩
      intro heq
      apply hne_v
      rw [hvars, hleaf_mem, heq]
  · intro hσ
    let r₀ : ∀ j : Fin m, Fin (φ j).width := fun j => Classical.choose (hσ j)
    have hr₀ : ∀ j : Fin m, ((φ j).lits (r₀ j)).SatisfiedBy σ :=
      fun j => Classical.choose_spec (hσ j)
    exact ⟨canonicalExt φ σ r₀ hr₀, canonicalExt_inFiber φ σ r₀ hr₀⟩

/-! ## Section 5: Lemma 2 (Fiber Connectivity with Explicit `≤ 4` Steps per Clause) -/

/-- Reachability inside the fiber `F(σ)` in at most `k` single-vertex recolouring steps. -/
inductive FiberReachableLe {n m : ℕ} {φ : Norm3CNF n m} (σ : Fin n → Bool) :
    ℕ → ListColouring (gadgetGraph φ) (gadgetList φ) →
    ListColouring (gadgetGraph φ) (gadgetList φ) → Prop
  | refl {k α} : InFiber σ α → FiberReachableLe σ k α α
  | step {k α β γ} : FiberReachableLe σ k α β → RecolourAdj β γ → InFiber σ γ →
      FiberReachableLe σ (k + 1) α γ

lemma FiberReachableLe.mono {n m : ℕ} {φ : Norm3CNF n m} {σ : Fin n → Bool}
    {k₁ k₂ : ℕ} {α β : ListColouring (gadgetGraph φ) (gadgetList φ)}
    (h : FiberReachableLe σ k₁ α β) (hle : k₁ ≤ k₂) : FiberReachableLe σ k₂ α β := by
  induction h generalizing k₂ with
  | refl hα => exact FiberReachableLe.refl hα
  | step _ hstep hγ ih =>
      obtain ⟨k₂', rfl⟩ : ∃ k₂', k₂ = k₂' + 1 := ⟨k₂ - 1, by omega⟩
      exact FiberReachableLe.step (ih (by omega)) hstep hγ

lemma FiberReachableLe.trans {n m : ℕ} {φ : Norm3CNF n m} {σ : Fin n → Bool}
    {k₁ k₂ : ℕ} {α β γ : ListColouring (gadgetGraph φ) (gadgetList φ)}
    (h1 : FiberReachableLe σ k₁ α β) (h2 : FiberReachableLe σ k₂ β γ) :
    FiberReachableLe σ (k₁ + k₂) α γ := by
  induction h2 with
  | refl _ => exact h1.mono (Nat.le_add_right _ _)
  | step _ hstep hγ ih =>
      exact FiberReachableLe.step (ih h1) hstep hγ

lemma FiberReachableLe.symm {n m : ℕ} {φ : Norm3CNF n m} {σ : Fin n → Bool}
    {k : ℕ} {α β : ListColouring (gadgetGraph φ) (gadgetList φ)}
    (h : FiberReachableLe σ k α β) : FiberReachableLe σ k β α := by
  induction h with
  | refl hα => exact FiberReachableLe.refl hα
  | @step k α β γ h1 hstep hγ ih =>
      have hβα : FiberReachableLe σ k β α := ih
      have hβ_in : InFiber σ β := by
        cases h1 with
        | refl hα => exact hα
        | step _ _ hβ => exact hβ
      have hstep' : RecolourAdj γ β := (reconfigGraph _ _).symm hstep
      have h1step : FiberReachableLe σ 1 γ β :=
        FiberReachableLe.step (FiberReachableLe.refl hγ) hstep' hβ_in
      simpa [Nat.add_comm] using h1step.trans hβα

lemma FiberReachableLe.toReachable {n m : ℕ} {φ : Norm3CNF n m} {σ : Fin n → Bool}
    {k : ℕ} {α β : ListColouring (gadgetGraph φ) (gadgetList φ)}
    (h : FiberReachableLe σ k α β) :
    (reconfigGraph (gadgetGraph φ) (gadgetList φ)).Reachable α β := by
  induction h with
  | refl _ => exact Relation.ReflTransGen.refl
  | step _ hstep _ ih => exact Relation.ReflTransGen.tail ih hstep

/-- Update a single vertex `w` to colour `c`, producing a new valid `L`-colouring when `c ∈ L(w)`
    and no neighbour of `w` currently has colour `c`. -/
def updateVert {n m : ℕ} {φ : Norm3CNF n m}
    (α : ListColouring (gadgetGraph φ) (gadgetList φ))
    (w : GadgetVert φ) (c : Fin 5)
    (hcL : c ∈ gadgetList φ w)
    (hcAdj : ∀ u : GadgetVert φ, (gadgetGraph φ).adj u w → α.1 u ≠ c) :
    ListColouring (gadgetGraph φ) (gadgetList φ) :=
  ⟨Function.update α.1 w c, by
    constructor
    · intro x
      by_cases hx : x = w
      · subst hx; simpa using hcL
      · simpa [Function.update_of_ne hx] using α.2.1 x
    · intro u v hadj
      by_cases hu : u = w
      · subst hu
        have hv : v ≠ u := fun h => (gadgetGraph φ).loopless u (h ▸ hadj)
        simp only [Function.update_self, Function.update_of_ne hv]
        exact (hcAdj v ((gadgetGraph φ).symm hadj)).symm
      · by_cases hv : v = w
        · subst hv
          simp only [Function.update_of_ne hu, Function.update_self]
          exact hcAdj u hadj
        · simp only [Function.update_of_ne hu, Function.update_of_ne hv]
          exact α.2.2 u v hadj⟩

lemma updateVert_inFiber {n m : ℕ} {φ : Norm3CNF n m} {σ : Fin n → Bool}
    (α : ListColouring (gadgetGraph φ) (gadgetList φ)) (hα : InFiber σ α)
    (w : GadgetVert φ) (hw : ∀ i : Fin n, w ≠ .var i)
    (c : Fin 5) (hcL : c ∈ gadgetList φ w)
    (hcAdj : ∀ u, (gadgetGraph φ).adj u w → α.1 u ≠ c) :
    InFiber σ (updateVert α w c hcL hcAdj) := by
  rw [inFiber_iff_vars] at hα ⊢
  intro i
  have hne : GadgetVert.var i ≠ w := (hw i).symm
  simp only [updateVert, Function.update_of_ne hne]
  exact hα i

lemma updateVert_fiberReachable_one {n m : ℕ} {φ : Norm3CNF n m} {σ : Fin n → Bool}
    (α : ListColouring (gadgetGraph φ) (gadgetList φ)) (hα : InFiber σ α)
    (w : GadgetVert φ) (hw : ∀ i : Fin n, w ≠ .var i)
    (c : Fin 5) (hcL : c ∈ gadgetList φ w)
    (hcAdj : ∀ u, (gadgetGraph φ).adj u w → α.1 u ≠ c) :
    FiberReachableLe σ 1 α (updateVert α w c hcL hcAdj) := by
  have hβ_in := updateVert_inFiber α hα w hw c hcL hcAdj
  by_cases hsame : α.1 w = c
  · have heq : updateVert α w c hcL hcAdj = α := by
      apply Subtype.ext
      funext x
      by_cases hx : x = w
      · subst hx; simp [updateVert, hsame]
      · simp [updateVert, Function.update_of_ne hx]
    rw [heq]
    exact FiberReachableLe.refl hα
  · refine FiberReachableLe.step (FiberReachableLe.refl hα) ?_ hβ_in
    refine ⟨w, ?_, ?_⟩
    · simpa [updateVert] using hsame
    · intro x hx
      simp [updateVert, Function.update_of_ne hx]

/-- Predicate that `w` belongs to clause gadget `j`. -/
def InClause {n m : ℕ} {φ : Norm3CNF n m} (j : Fin m) : GadgetVert φ → Prop
  | .var _ => False
  | .leaf j' _ => j' = j
  | .center j' _ => j' = j

/-- **Lemma 2 (Single-Clause Recolouring, `≤ width + 1 ≤ 4` steps):**
    Given any `α ∈ F(σ)` and any clause `j` with satisfied literal index `r₀ j`,
    we can recolour vertices of clause `j` alone in at most `(φ j).width + 1 ≤ 4` steps
    inside `F(σ)` to match `canonicalExt φ σ r₀` on clause `j` while leaving all other
    vertices untouched. -/
lemma lemma2_clause_to_canonical {n m : ℕ} (φ : Norm3CNF n m) (σ : Fin n → Bool)
    (r₀ : ∀ j : Fin m, Fin (φ j).width)
    (hr₀ : ∀ j : Fin m, ((φ j).lits (r₀ j)).SatisfiedBy σ)
    (α : ListColouring (gadgetGraph φ) (gadgetList φ)) (hα : InFiber σ α)
    (j : Fin m) :
    ∃ β : ListColouring (gadgetGraph φ) (gadgetList φ),
      FiberReachableLe σ ((φ j).width + 1) α β ∧
      InFiber σ β ∧
      (∀ w, InClause j w → β.1 w = canonicalColor φ σ r₀ w) ∧
      (∀ w, ¬ InClause j w → β.1 w = α.1 w) := by
  by_cases hw : 2 ≤ (φ j).width
  · -- Binary or ternary clause (`width ∈ {2, 3}`):
    -- Step 1 (≤ 1 step): set `leaf j (r₀ j)` to `boolColor forb`.
    have hc1L : boolColor ((φ j).lits (r₀ j)).forb ∈ gadgetList φ (.leaf j (r₀ j)) := by
      simp [gadgetList, hw]
    have hc1Adj : ∀ u, (gadgetGraph φ).adj u (.leaf j (r₀ j)) →
        α.1 u ≠ boolColor ((φ j).lits (r₀ j)).forb := by
      intro u hadj
      cases u with
      | var i =>
          have hi : ((φ j).lits (r₀ j)).var = i := hadj
          subst hi
          rw [(inFiber_iff_vars σ α).mp hα]
          intro hcol
          exact hr₀ j (boolColor_injective hcol)
      | leaf _ _ => simp [gadgetGraph, gadgetAdj] at hadj
      | center j' h' =>
          have hmem : α.1 (.center j' h') ∈ gadgetList φ (.center j' h') := α.2.1 _
          simp only [gadgetList, Finset.mem_image, Finset.mem_univ, true_and] at hmem
          rcases hmem with ⟨q, hq⟩
          rw [← hq]
          exact leafColor_ne_boolColor (φ j').width_le q _
    let α₁ := updateVert α (.leaf j (r₀ j)) (boolColor ((φ j).lits (r₀ j)).forb) hc1L hc1Adj
    have hα₁_reach : FiberReachableLe σ 1 α α₁ :=
      updateVert_fiberReachable_one α hα (.leaf j (r₀ j)) (fun _ h => by cases h) _ hc1L hc1Adj
    have hα₁_in : InFiber σ α₁ :=
      updateVert_inFiber α hα (.leaf j (r₀ j)) (fun _ h => by cases h) _ hc1L hc1Adj
    -- Step 2 (≤ 1 step): set `center j hw` to `leafColor (r₀ j)`.
    have hc2L : leafColor (φ j).width_le (r₀ j) ∈ gadgetList φ (.center j hw) := by
      simp only [gadgetList, Finset.mem_image, Finset.mem_univ, true_and]
      exact ⟨r₀ j, rfl⟩
    have hc2Adj : ∀ u, (gadgetGraph φ).adj u (.center j hw) →
        α₁.1 u ≠ leafColor (φ j).width_le (r₀ j) := by
      intro u hadj
      cases u with
      | var _ => simp [gadgetGraph, gadgetAdj] at hadj
      | center _ _ => simp [gadgetGraph, gadgetAdj] at hadj
      | leaf j' r =>
          have hj' : j' = j := hadj
          subst hj'
          by_cases hr : r = r₀ j'
          · subst hr
            simp only [α₁, updateVert, Function.update_self]
            exact boolColor_ne_leafColor (φ j').width_le _ _
          · have hmem : α₁.1 (.leaf j' r) ∈ gadgetList φ (.leaf j' r) := α₁.2.1 _
            simp only [gadgetList, hw, ↓reduceIte, Finset.mem_insert, Finset.mem_singleton] at hmem
            rcases hmem with h1 | h2
            · rw [h1]; exact boolColor_ne_leafColor (φ j').width_le _ _
            · rw [h2]; intro hcol; exact hr (leafColor_injective (φ j').width_le hcol)
    let α₂ := updateVert α₁ (.center j hw) (leafColor (φ j).width_le (r₀ j)) hc2L hc2Adj
    have hα₂_reach : FiberReachableLe σ 2 α α₂ :=
      hα₁_reach.trans
        (updateVert_fiberReachable_one α₁ hα₁_in (.center j hw) (fun _ h => by cases h) _ hc2L hc2Adj)
    have hα₂_in : InFiber σ α₂ :=
      updateVert_inFiber α₁ hα₁_in (.center j hw) (fun _ h => by cases h) _ hc2L hc2Adj
    have hα₂_center : α₂.1 (.center j hw) = leafColor (φ j).width_le (r₀ j) := by
      simp [α₂, updateVert]
    have hα₂_leaf_r0 : α₂.1 (.leaf j (r₀ j)) = boolColor ((φ j).lits (r₀ j)).forb := by
      simp [α₂, α₁, updateVert]
    have hα₂_outside : ∀ w, ¬ InClause j w → α₂.1 w = α.1 w := by
      intro w hout
      have hne1 : w ≠ .center j hw := fun h => hout (h ▸ rfl)
      have hne2 : w ≠ .leaf j (r₀ j) := fun h => hout (h ▸ rfl)
      simp [α₂, α₁, updateVert, Function.update_of_ne hne1, Function.update_of_ne hne2]
    -- Step 3 (≤ width - 1 steps): for every `r ≠ r₀ j`, set `leaf j r` to `leafColor r`.
    have hloop : ∀ t : ℕ, t ≤ (φ j).width →
        ∃ γ : ListColouring (gadgetGraph φ) (gadgetList φ),
          FiberReachableLe σ (t - if (r₀ j).1 < t then 1 else 0) α₂ γ ∧
          InFiber σ γ ∧
          γ.1 (.center j hw) = leafColor (φ j).width_le (r₀ j) ∧
          γ.1 (.leaf j (r₀ j)) = boolColor ((φ j).lits (r₀ j)).forb ∧
          (∀ r : Fin (φ j).width, r.1 < t → r ≠ r₀ j →
            γ.1 (.leaf j r) = leafColor (φ j).width_le r) ∧
          (∀ w, ¬ InClause j w → γ.1 w = α.1 w) := by
      intro t
      induction t with
      | zero =>
          intro _
          refine ⟨α₂, FiberReachableLe.refl hα₂_in, hα₂_in, hα₂_center, hα₂_leaf_r0, ?_, hα₂_outside⟩
          intro r hr; omega
      | succ t ih =>
          intro ht
          rcases ih (by omega) with ⟨γ, hγ_reach, hγ_in, hγ_c, hγ_r0, hγ_lt, hγ_out⟩
          let r : Fin (φ j).width := ⟨t, ht⟩
          by_cases hr : r = r₀ j
          · have hbudget : t + 1 - (if (r₀ j).1 < t + 1 then 1 else 0) =
                t - (if (r₀ j).1 < t then 1 else 0) := by
              have hval : (r₀ j).1 = t := (congrArg Fin.val hr).symm
              rw [hval]; simp
            rw [hbudget]
            refine ⟨γ, hγ_reach, hγ_in, hγ_c, hγ_r0, ?_, hγ_out⟩
            intro q hq hqne
            have hqlt : q.1 < t := by
              by_contra hge
              have hqt : q.1 = t := by omega
              exact hqne (Fin.ext (by rw [hqt]; exact congrArg Fin.val hr))
            exact hγ_lt q hqlt hqne
          · have hbudget : t + 1 - (if (r₀ j).1 < t + 1 then 1 else 0) =
                (t - (if (r₀ j).1 < t then 1 else 0)) + 1 := by
              have hne : (r₀ j).1 ≠ t := fun h => hr (Fin.ext h.symm)
              by_cases hlt : (r₀ j).1 < t
              · have hlt' : (r₀ j).1 < t + 1 := by omega
                simp only [hlt, hlt', ↓reduceIte]; omega
              · have hlt' : ¬ ((r₀ j).1 < t + 1) := by omega
                simp only [hlt, hlt', ↓reduceIte]; omega
            have hc3L : leafColor (φ j).width_le r ∈ gadgetList φ (.leaf j r) := by
              simp [gadgetList, hw]
            have hc3Adj : ∀ u, (gadgetGraph φ).adj u (.leaf j r) →
                γ.1 u ≠ leafColor (φ j).width_le r := by
              intro u hadj
              cases u with
              | var i =>
                  rw [(inFiber_iff_vars σ γ).mp hγ_in]
                  exact boolColor_ne_leafColor (φ j).width_le _ _
              | leaf _ _ => simp [gadgetGraph, gadgetAdj] at hadj
              | center j' h' =>
                  have hj' : j' = j := hadj.symm
                  subst hj'
                  have heq_c : γ.1 (.center j' h') = leafColor (φ j').width_le (r₀ j') := hγ_c
                  rw [heq_c]
                  intro hcol
                  exact hr (leafColor_injective (φ j').width_le hcol).symm
            let γ' := updateVert γ (.leaf j r) (leafColor (φ j).width_le r) hc3L hc3Adj
            have hγ'_step : FiberReachableLe σ 1 γ γ' :=
              updateVert_fiberReachable_one γ hγ_in (.leaf j r) (fun _ h => by cases h) _ hc3L hc3Adj
            have hγ'_in : InFiber σ γ' :=
              updateVert_inFiber γ hγ_in (.leaf j r) (fun _ h => by cases h) _ hc3L hc3Adj
            rw [hbudget]
            refine ⟨γ', hγ_reach.trans hγ'_step, hγ'_in, ?_, ?_, ?_, ?_⟩
            · simp [γ', updateVert, hγ_c]
            · have hne : GadgetVert.leaf j (r₀ j) ≠ GadgetVert.leaf j r := by
                intro h; exact hr (by injection h; symm; assumption)
              simp [γ', updateVert, Function.update_of_ne hne, hγ_r0]
            · intro q hq hqne
              by_cases hqr : q = r
              · subst hqr; simp [γ', updateVert]
              · have hne : GadgetVert.leaf j q ≠ GadgetVert.leaf j r := by
                  intro h; exact hqr (by injection h)
                have hqlt : q.1 < t := by
                  have hne_val : q.1 ≠ t := fun h => hqr (Fin.ext h)
                  omega
                simp [γ', updateVert, Function.update_of_ne hne, hγ_lt q hqlt hqne]
            · intro w hout
              have hne : w ≠ .leaf j r := fun h => hout (h ▸ rfl)
              simp [γ', updateVert, Function.update_of_ne hne, hγ_out w hout]
    rcases hloop (φ j).width (le_refl _) with ⟨γ, hγ_reach, hγ_in, hγ_c, hγ_r0, hγ_lt, hγ_out⟩
    have hlt_w : (r₀ j).1 < (φ j).width := (r₀ j).2
    simp only [hlt_w, ↓reduceIte] at hγ_reach
    have htotal : FiberReachableLe σ ((φ j).width + 1) α γ := by
      have hsum : 2 + ((φ j).width - 1) = (φ j).width + 1 := by omega
      rw [← hsum]
      exact hα₂_reach.trans hγ_reach
    refine ⟨γ, htotal, hγ_in, ?_, hγ_out⟩
    intro w hin
    cases w with
    | var _ => cases hin
    | leaf j' r =>
        have hj' : j' = j := hin
        subst hj'
        simp only [canonicalColor]
        by_cases hr : r = r₀ j'
        · simp only [hr, ↓reduceIte]; exact hγ_r0
        · simp only [hr, ↓reduceIte]; exact hγ_lt r r.2 hr
    | center j' h' =>
        have hj' : j' = j := hin
        subst hj'
        simp only [canonicalColor]
        exact hγ_c
  · -- Unit clause (`width = 1`): already equal to `canonicalColor` in 0 steps!
    refine ⟨α, FiberReachableLe.refl hα, hα, ?_, fun _ _ => rfl⟩
    intro w hin
    have h1 : (φ j).width = 1 := by have := (φ j).width_pos; omega
    cases w with
    | var _ => cases hin
    | center j' h' =>
        have hj' : j' = j := hin
        subst hj'
        omega
    | leaf j' r =>
        have hj' : j' = j := hin
        subst hj'
        have hr : r = r₀ j' := Fin.ext (by omega)
        subst hr
        have hmem : α.1 (.leaf j' (r₀ j')) ∈ gadgetList φ (.leaf j' (r₀ j')) := α.2.1 _
        simp only [gadgetList, hw, ↓reduceIte, Finset.mem_singleton] at hmem
        simp only [canonicalColor, ↓reduceIte]
        exact hmem

/-- Every `α ∈ F(σ)` reaches the canonical extension `canonicalExt φ σ r₀` inside `F(σ)`
    in at most `4 * m` single-vertex recolouring steps. -/
lemma lemma2_reach_canonical {n m : ℕ} (φ : Norm3CNF n m) (σ : Fin n → Bool)
    (r₀ : ∀ j : Fin m, Fin (φ j).width)
    (hr₀ : ∀ j : Fin m, ((φ j).lits (r₀ j)).SatisfiedBy σ)
    (α : ListColouring (gadgetGraph φ) (gadgetList φ)) (hα : InFiber σ α) :
    FiberReachableLe σ (4 * m) α (canonicalExt φ σ r₀ hr₀) := by
  have hprefix : ∀ t : ℕ, t ≤ m →
      ∃ γ : ListColouring (gadgetGraph φ) (gadgetList φ),
        FiberReachableLe σ (4 * t) α γ ∧
        InFiber σ γ ∧
        (∀ j : Fin m, j.1 < t → ∀ w, InClause j w → γ.1 w = canonicalColor φ σ r₀ w) := by
    intro t
    induction t with
    | zero =>
        intro _
        exact ⟨α, FiberReachableLe.refl hα, hα, fun j hj => by omega⟩
    | succ t ih =>
        intro ht
        rcases ih (by omega) with ⟨γ, hγ_reach, hγ_in, hγ_done⟩
        let j : Fin m := ⟨t, ht⟩
        rcases lemma2_clause_to_canonical φ σ r₀ hr₀ γ hγ_in j with
          ⟨γ', hγ'_step, hγ'_in, hγ'_j, hγ'_out⟩
        have hstep4 : FiberReachableLe σ 4 γ γ' :=
          hγ'_step.mono (by have := (φ j).width_le; omega)
        have hcomb : FiberReachableLe σ (4 * (t + 1)) α γ' := by
          have : 4 * (t + 1) = 4 * t + 4 := by omega
          rw [this]
          exact hγ_reach.trans hstep4
        refine ⟨γ', hcomb, hγ'_in, ?_⟩
        intro j' hj' w hw
        by_cases hjj' : j' = j
        · subst hjj'; exact hγ'_j w hw
        · have hj'lt : j'.1 < t := by
            have hne : j'.1 ≠ t := fun h => hjj' (Fin.ext h)
            omega
          have hnot_in : ¬ InClause j w := by
            cases w with
            | var _ => exact id
            | leaf j'' _ => intro h; exact hjj' (hw.symm.trans h)
            | center j'' _ => intro h; exact hjj' (hw.symm.trans h)
          rw [hγ'_out w hnot_in]
          exact hγ_done j' hj'lt w hw
  rcases hprefix m (le_refl m) with ⟨γ, hγ_reach, hγ_in, hγ_done⟩
  have heq : γ = canonicalExt φ σ r₀ hr₀ := by
    apply Subtype.ext
    funext w
    cases w with
    | var i =>
        exact (inFiber_iff_vars σ γ).mp hγ_in i
    | leaf j r =>
        exact hγ_done j j.2 (.leaf j r) rfl
    | center j h =>
        exact hγ_done j j.2 (.center j h) rfl
  rwa [← heq]

/-- **Lemma 2 (Fiber Connectivity):** For every satisfying assignment `σ ⊨ φ`, any two
    valid `L`-colourings `α, β ∈ F(σ)` are connected inside `F(σ)` in at most `8 * m` steps
    (hence `C_L(G_φ)[F(σ)]` is connected). -/
theorem lemma2_fiber_connected {n m : ℕ} (φ : Norm3CNF n m) (σ : Fin n → Bool)
    (hσ : Satisfies φ σ)
    (α β : ListColouring (gadgetGraph φ) (gadgetList φ))
    (hα : InFiber σ α) (hβ : InFiber σ β) :
    FiberReachableLe σ (8 * m) α β := by
  let r₀ : ∀ j : Fin m, Fin (φ j).width := fun j => Classical.choose (hσ j)
  have hr₀ : ∀ j : Fin m, ((φ j).lits (r₀ j)).SatisfiedBy σ :=
    fun j => Classical.choose_spec (hσ j)
  have h1 := lemma2_reach_canonical φ σ r₀ hr₀ α hα
  have h2 := (lemma2_reach_canonical φ σ r₀ hr₀ β hβ).symm
  have hsum : 4 * m + 4 * m = 8 * m := by omega
  rw [← hsum]
  exact h1.trans h2

/-! ## Section 6: Lemma 3 (Transition Compatibility) -/

/-- **Lemma 3 (Transition Compatibility):** If `σ, σ' ⊨ φ` are adjacent in the solution
    hypercube `G(φ)` (differing on a single variable `x_i`), then there exist adjacent valid
    `L`-colourings `α ∈ F(σ)` and `α' ∈ F(σ')` in `C_L(G_φ)` differing solely on `v_i`. -/
theorem lemma3_transition_compatibility {n m : ℕ} (φ : Norm3CNF n m)
    (σ σ' : Fin n → Bool) (hσ : Satisfies φ σ) (hσ' : Satisfies φ σ')
    (hadj : HypercubeAdj σ σ') :
    ∃ (α α' : ListColouring (gadgetGraph φ) (gadgetList φ)),
      InFiber σ α ∧ InFiber σ' α' ∧ RecolourAdj α α' := by
  rcases hadj with ⟨i, hne, hagree⟩
  -- For every clause `j`, there exists a literal index `r_j` satisfied by BOTH `σ` and `σ'`.
  have hcommon : ∀ j : Fin m, ∃ r : Fin (φ j).width,
      ((φ j).lits r).SatisfiedBy σ ∧ ((φ j).lits r).SatisfiedBy σ' := by
    intro j
    rcases hσ j with ⟨r₁, hr₁⟩
    by_cases hv₁ : ((φ j).lits r₁).var = i
    · -- `σ` satisfies literal `r₁` on variable `i`, so `σ'` falsifies `r₁` and must satisfy
      -- some other literal `r₂ ≠ r₁`, whose variable is distinct from `i`.
      rcases hσ' j with ⟨r₂, hr₂⟩
      have hne_r : r₂ ≠ r₁ := by
        intro heq
        subst heq
        have hsat1 : σ i ≠ ((φ j).lits r₂).forb := by simpa [Lit.SatisfiedBy, hv₁] using hr₁
        have hsat2 : σ' i ≠ ((φ j).lits r₂).forb := by simpa [Lit.SatisfiedBy, hv₁] using hr₂
        cases h1 : σ i <;> cases h2 : σ' i <;> cases h3 : ((φ j).lits r₂).forb <;>
          simp_all
      have hv₂ : ((φ j).lits r₂).var ≠ i := by
        intro heq
        exact hne_r ((φ j).distinct_vars (heq.trans hv₁.symm))
      refine ⟨r₂, ?_, hr₂⟩
      simpa [Lit.SatisfiedBy, hagree _ hv₂] using hr₂
    · refine ⟨r₁, hr₁, ?_⟩
      simpa [Lit.SatisfiedBy, ← hagree _ hv₁] using hr₁
  let r : ∀ j : Fin m, Fin (φ j).width := fun j => Classical.choose (hcommon j)
  have hr_σ : ∀ j : Fin m, ((φ j).lits (r j)).SatisfiedBy σ :=
    fun j => (Classical.choose_spec (hcommon j)).1
  have hr_σ' : ∀ j : Fin m, ((φ j).lits (r j)).SatisfiedBy σ' :=
    fun j => (Classical.choose_spec (hcommon j)).2
  let α := canonicalExt φ σ r hr_σ
  let α' := canonicalExt φ σ' r hr_σ'
  refine ⟨α, α', canonicalExt_inFiber φ σ r hr_σ, canonicalExt_inFiber φ σ' r hr_σ', ?_⟩
  refine ⟨.var i, ?_, ?_⟩
  · intro hcol
    exact hne (boolColor_injective hcol)
  · intro w hw
    cases w with
    | var i' =>
        have hi' : i' ≠ i := fun h => hw (congrArg GadgetVert.var h)
        simp [α, α', canonicalExt, canonicalColor, hagree i' hi']
    | leaf j q =>
        rfl
    | center j h =>
        rfl

/-! ## Section 7: Main Equivalence Theorem (`G(φ)` Connected `↔` `C_L(G_φ)` Connected) -/

/-- Exact non-emptiness equivalence: `G_φ` admits an `L`-colouring iff `φ` is satisfiable. -/
theorem main_nonempty_equiv {n m : ℕ} (φ : Norm3CNF n m) :
    Nonempty (ListColouring (gadgetGraph φ) (gadgetList φ)) ↔ Nonempty (SatAssignment φ) := by
  constructor
  · rintro ⟨α⟩
    exact ⟨⟨proj α, (lemma1_exact_support φ (proj α)).mp ⟨α, rfl⟩⟩⟩
  · rintro ⟨⟨σ, hσ⟩⟩
    rcases (lemma1_exact_support φ σ).mpr hσ with ⟨α, _⟩
    exact ⟨α⟩

/-- Projection of a valid `L`-colouring to a `SatAssignment φ`. -/
def projSat {n m : ℕ} {φ : Norm3CNF n m}
    (α : ListColouring (gadgetGraph φ) (gadgetList φ)) : SatAssignment φ :=
  ⟨proj α, (lemma1_exact_support φ (proj α)).mp ⟨α, rfl⟩⟩

/-- Lifting reachability from `G(φ)` to `C_L(G_φ)` via Lemmas 2 and 3. -/
lemma lift_reachable {n m : ℕ} (φ : Norm3CNF n m) {σ₁ σ₂ : SatAssignment φ}
    (hreach : (solutionGraph φ).Reachable σ₁ σ₂)
    {α β : ListColouring (gadgetGraph φ) (gadgetList φ)}
    (hα : InFiber σ₁.1 α) (hβ : InFiber σ₂.1 β) :
    (reconfigGraph (gadgetGraph φ) (gadgetList φ)).Reachable α β := by
  induction hreach generalizing β with
  | refl =>
      exact (lemma2_fiber_connected φ σ₁.1 σ₁.2 α β hα hβ).toReachable
  | @tail σ_mid σ_end _ hadj ih =>
      rcases lemma3_transition_compatibility φ σ_mid.1 σ_end.1 σ_mid.2 σ_end.2 hadj with
        ⟨γ, δ, hγ, hδ, hstep⟩
      have h1 := ih hγ
      have h2 := Relation.ReflTransGen.tail h1 hstep
      have h3 := (lemma2_fiber_connected φ σ_end.1 σ_end.2 δ β hδ hβ).toReachable
      exact (reconfigGraph _ _).reachable_trans h2 h3

/-- Projecting reachability from `C_L(G_φ)` down to `G(φ)`. -/
lemma project_reachable {n m : ℕ} (φ : Norm3CNF n m)
    {α β : ListColouring (gadgetGraph φ) (gadgetList φ)}
    (hreach : (reconfigGraph (gadgetGraph φ) (gadgetList φ)).Reachable α β) :
    (solutionGraph φ).Reachable (projSat α) (projSat β) := by
  induction hreach with
  | refl => exact Relation.ReflTransGen.refl
  | @tail γ δ _ hstep ih =>
      rcases hstep with ⟨w, hne, hagree⟩
      cases w with
      | var i =>
          have hadj : (solutionGraph φ).adj (projSat γ) (projSat δ) := by
            refine ⟨i, ?_, ?_⟩
            · intro heq
              apply hne
              rw [← boolColor_proj γ i, ← boolColor_proj δ i]
              exact congrArg boolColor heq
            · intro i' hi'
              change proj γ i' = proj δ i'
              apply boolColor_injective
              rw [boolColor_proj γ i', boolColor_proj δ i']
              exact hagree (.var i') (fun h => hi' (by injection h))
          exact Relation.ReflTransGen.tail ih hadj
      | leaf j r =>
          have heq : projSat γ = projSat δ := by
            apply Subtype.ext
            funext i
            change proj γ i = proj δ i
            apply boolColor_injective
            rw [boolColor_proj γ i, boolColor_proj δ i]
            exact hagree (.var i) (fun h => by cases h)
          rwa [← heq]
      | center j h =>
          have heq : projSat γ = projSat δ := by
            apply Subtype.ext
            funext i
            change proj γ i = proj δ i
            apply boolColor_injective
            rw [boolColor_proj γ i, boolColor_proj δ i]
            exact hagree (.var i) (fun h => by cases h)
          rwa [← heq]

/-- **Main Connectivity Equivalence:** `G_φ` is `L`-list-mixing iff the SAT solution hypercube
    `G(φ)` is connected. -/
theorem main_connectivity_equiv {n m : ℕ} (φ : Norm3CNF n m) :
    IsListMixing (gadgetGraph φ) (gadgetList φ) ↔ (solutionGraph φ).Connected := by
  constructor
  · intro hmix σ₁ σ₂
    rcases (lemma1_exact_support φ σ₁.1).mpr σ₁.2 with ⟨α, hα⟩
    rcases (lemma1_exact_support φ σ₂.1).mpr σ₂.2 with ⟨β, hβ⟩
    have hreach := project_reachable φ (hmix α β)
    have h1 : projSat α = σ₁ := Subtype.ext hα
    have h2 : projSat β = σ₂ := Subtype.ext hβ
    rwa [h1, h2] at hreach
  · intro hconn α β
    exact lift_reachable φ (hconn (projSat α) (projSat β)) rfl rfl

/-- **Main Non-Empty Connectivity Equivalence:** Holds identically under the non-empty
    connectivity convention (`Nonempty ∧ Connected`). -/
theorem main_nonempty_connected_equiv {n m : ℕ} (φ : Norm3CNF n m) :
    (reconfigGraph (gadgetGraph φ) (gadgetList φ)).NonemptyConnected ↔
      (solutionGraph φ).NonemptyConnected :=
  and_congr (main_nonempty_equiv φ) (main_connectivity_equiv φ)

/-- **Combined Main Reduction Theorem (van den Heuvel 2013, `k`-List-Colour-Mixing for `k ≥ 3`):**
    For every normalized `3`-CNF formula `φ` on `n` variables and `m` clauses, the explicit
    bipartite star-gadget instance `(G_φ, L)` over the `5`-colour palette `Fin 5` satisfies:
    1. Polynomial size: `|V(G_φ)| ≤ n + 4m` and `|E(G_φ)| ≤ 6m`,
    2. Bipartiteness: `G_φ` is bipartite,
    3. List-size bound: `|L(w)| ≤ 3 ≤ k` for every `k ≥ 3` and every `w ∈ V(G_φ)`,
    4. Exact non-emptiness equivalence: `C_L(G_φ)` is non-empty iff `G(φ)` is non-empty,
    5. Exact connectivity equivalence: `G_φ` is `L`-list-mixing iff `G(φ)` is connected,
    6. Exact non-empty connectivity equivalence: `C_L(G_φ)` is non-empty and connected iff
       `G(φ)` is non-empty and connected. -/
theorem main_reduction_theorem {n m : ℕ} (φ : Norm3CNF n m) :
    Fintype.card (GadgetVert φ) ≤ n + 4 * m ∧
    (gadgetEdges φ).card ≤ 6 * m ∧
    (gadgetGraph φ).IsBipartite ∧
    (∀ k ≥ 3, ListBound (gadgetList φ) k) ∧
    (Nonempty (ListColouring (gadgetGraph φ) (gadgetList φ)) ↔ Nonempty (SatAssignment φ)) ∧
    (IsListMixing (gadgetGraph φ) (gadgetList φ) ↔ (solutionGraph φ).Connected) ∧
    ((reconfigGraph (gadgetGraph φ) (gadgetList φ)).NonemptyConnected ↔
      (solutionGraph φ).NonemptyConnected) :=
  ⟨gadgetVert_card_le φ,
   gadgetEdges_card_le φ,
   gadgetGraph_bipartite φ,
   fun _ hk => gadgetList_bound_ge_three φ hk,
   main_nonempty_equiv φ,
   main_connectivity_equiv φ,
   main_nonempty_connected_equiv φ⟩

end OpenMath.Vandenheuvel2013ListColourMixing
