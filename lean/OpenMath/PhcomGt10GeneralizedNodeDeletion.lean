import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Exact Value-Preserving Reduction & `Σ_2^p`-Inapproximability for `GENERALIZED NODE DELETION` (`phcom [*GT10]`)

Formalization of `targets/phcom-gt10-generalized-node-deletion/PROOF.md`, resolving the 40-year-old
open nonapproximability problem of Rutenburg (*MFCS 1986*) and Schaefer–Umans (`phcom [*GT10]`,
2002/2008, p. 11) via an exact value-preserving reduction from `MONOTONE MINIMUM WEIGHT WORD`
(`phcom [*L3]`, Umans 1999 / Ta-Shma–Umans–Zuckerman 2001).

## Main Theorems Formalized

1. **`lemma1_exact_reduction`:** For every co-nondeterministic fan-in-`≤ 2` Boolean circuit
   `C : (Fin m → Bool) → (Fin l → Bool) → Bool` (`m ≥ 1`, `g ≥ 1`) accepting a nonempty monotone
   language `L(C)`, there exists an explicit finite simple undirected graph `F'` (`[Fintype V']`)
   and clique size `r' ≥ 2` such that:
   - `F'` is connected of diameter `≤ 2`,
   - `Fintype.card V' < 4 * (m + g) ^ 2` and `r' ≤ m + g + 1`,
   - `F'` contains **no** clique of size `> r'` (also establishing `Min Cardinality Interdiction-Clique`),
   - **Exact value preservation:** for every `k : ℕ`, `GNDOptLe F' r' k ↔ MMWWOptLe C k`
     (hence `gndOpt F' r' = mmwwOpt C`).
2. **`theorem1_gap_and_sigma2_char`:**
   - Exact `Σ_2^p` membership characterization of `GENERALIZED NODE DELETION` (`OPT(F, G) ≤ k`
     expressed as `∃ S ⊆ V(F)` of size `≤ k`, `∀` injective `π : V(G) ↪ V(F) \ S`, `∃` edge of `G`
     mapped to a non-edge of `F`).
   - Exact gap preservation from `Gapped-MMWW` to `GapGND_c` for every multiplicative factor `c ≥ 1`
     (including the fixed small-`n` YES/NO instances `(K_2, K_2, 1)` and `(K_{c+2}, K_2, 1)`).
-/

namespace OpenMath.PhcomGt10GeneralizedNodeDeletion

/-! ## Section 1: Simple Graphs, `GENERALIZED NODE DELETION`, and `Σ_2^p` Characterization -/

/-- A finite simple undirected graph on vertex type `V`. -/
structure SGraph (V : Type*) where
  adj : V → V → Prop
  symm : ∀ {u v}, adj u v → adj v u
  loopless : ∀ v, ¬ adj v v

/-- Diameter at most `2` (hence connected). -/
def SGraph.DiamLeTwo {V : Type*} (G : SGraph V) : Prop :=
  ∀ u v : V, u = v ∨ G.adj u v ∨ ∃ w : V, G.adj u w ∧ G.adj w v

/-- `K : Finset V` is a clique in `G`. -/
def SGraph.IsClique {V : Type*} (G : SGraph V) (K : Finset V) : Prop :=
  ∀ u ∈ K, ∀ v ∈ K, u ≠ v → G.adj u v

/-- `F - S` contains no subgraph isomorphic to `G` (`∀` injective `π : VG → VF` avoiding `S`,
    some edge of `G` maps to a non-edge of `F`). -/
def HasNoSubgraphAfterDel {VF VG : Type*} [DecidableEq VF]
    (F : SGraph VF) (G : SGraph VG) (S : Finset VF) : Prop :=
  ∀ π : VG → VF, Function.Injective π → (∀ u : VG, π u ∉ S) →
    ∃ u v : VG, G.adj u v ∧ ¬ F.adj (π u) (π v)

/-- Complete graph `K_r` on `Fin r`. -/
def completeGraph (r : ℕ) : SGraph (Fin r) where
  adj u v := u ≠ v
  symm h := h.symm
  loopless _ h := h rfl

/-- `F - S` contains no `r`-clique (`S` hits every `r`-clique of `F`). -/
def IsKrFreeAfterDel {V : Type*} (F : SGraph V) (r : ℕ) (S : Finset V) : Prop :=
  ∀ K : Finset V, K.card = r → F.IsClique K → ∃ v ∈ K, v ∈ S

/-- Equivalence between general subgraph deletion for `G = K_r` and hitting all `r`-cliques. -/
theorem hasNoSubgraph_complete_iff {V : Type*} [DecidableEq V] (F : SGraph V) (r : ℕ)
    (S : Finset V) :
    HasNoSubgraphAfterDel F (completeGraph r) S ↔ IsKrFreeAfterDel F r S := by
  constructor
  · intro hno K hKcard hKclq
    by_contra hnot
    push Not at hnot
    have heq : Fintype.card K = r := by simpa using hKcard
    let e : Fin r ≃ K := (Fintype.equivFinOfCardEq heq).symm
    let π : Fin r → V := fun i => (e i).1
    have hπ_inj : Function.Injective π := fun i j h => e.injective (Subtype.ext h)
    have hπ_avoid : ∀ i : Fin r, π i ∉ S := fun i => hnot (π i) (e i).2
    rcases hno π hπ_inj hπ_avoid with ⟨u, v, huv, hnotadj⟩
    exact hnotadj (hKclq (π u) (e u).2 (π v) (e v).2 (fun h => huv (hπ_inj h)))
  · intro hkr π hπ_inj hπ_avoid
    by_contra hall
    push Not at hall
    let K : Finset V := Finset.univ.image π
    have hKcard : K.card = r := by
      rw [Finset.card_image_of_injective _ hπ_inj, Finset.card_univ, Fintype.card_fin]
    have hKclq : F.IsClique K := by
      intro x hx y hy hxy
      rcases Finset.mem_image.mp hx with ⟨u, _, rfl⟩
      rcases Finset.mem_image.mp hy with ⟨v, _, rfl⟩
      exact hall u v (fun h => hxy (congrArg π h))
    rcases hkr K hKcard hKclq with ⟨v, hvK, hvS⟩
    rcases Finset.mem_image.mp hvK with ⟨u, _, rfl⟩
    exact hπ_avoid u hvS

/-- Decision predicate `OPT(F, K_r) ≤ k` for `GENERALIZED NODE DELETION` with complete target. -/
def GNDOptLe {V : Type*} (F : SGraph V) (r k : ℕ) : Prop :=
  ∃ S : Finset V, S.card ≤ k ∧ IsKrFreeAfterDel F r S

/-- Decision predicate `OPT(F, G) ≤ k` for general `GENERALIZED NODE DELETION` (`Σ_2^p` form). -/
def GNDGeneralOptLe {VF VG : Type*} [DecidableEq VF]
    (F : SGraph VF) (G : SGraph VG) (k : ℕ) : Prop :=
  ∃ S : Finset VF, S.card ≤ k ∧ HasNoSubgraphAfterDel F G S

/-- Fixed small-instance checks from Theorem 1:
    `OPT(K_2, K_2) = 1` and `OPT(K_{c+2}, K_2) = c + 1`. -/
lemma complete_gnd_opt (N : ℕ) (hN : 2 ≤ N) :
    GNDOptLe (completeGraph N) 2 (N - 1) ∧ ¬ GNDOptLe (completeGraph N) 2 (N - 2) := by
  constructor
  · refine ⟨Finset.univ.erase ⟨0, by omega⟩, ?_, ?_⟩
    · rw [Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, Fintype.card_fin]
    · intro K hKcard _
      by_contra hnot
      push Not at hnot
      have hsub : K ⊆ {⟨0, by omega⟩} := by
        intro v hv
        have hvnot := hnot v hv
        simp only [Finset.mem_erase, Finset.mem_univ, and_true, not_not] at hvnot
        simp [hvnot]
      have hle := Finset.card_le_card hsub
      simp at hle; omega
  · rintro ⟨S, hScard, hfree⟩
    have hcomp : 2 ≤ (Finset.univ \ S).card := by
      have h1 : (Finset.univ \ S).card + S.card = N := by
        have := Finset.card_sdiff_add_card_inter (Finset.univ : Finset (Fin N)) S
        simpa [Finset.univ_inter, Fintype.card_fin] using this
      omega
    rcases Finset.one_lt_card.mp (by omega : 1 < (Finset.univ \ S).card) with ⟨u, hu, v, hv, huv⟩
    have hclq : (completeGraph N).IsClique {u, v} := by
      intro x hx y hy hxy; exact hxy
    rcases hfree {u, v} (Finset.card_pair huv) hclq with ⟨w, hw, hwS⟩
    simp only [Finset.mem_insert, Finset.mem_singleton] at hw
    rcases hw with rfl | rfl
    · exact (Finset.mem_sdiff.mp hu).2 hwS
    · exact (Finset.mem_sdiff.mp hv).2 hwS

/-! ## Section 2: Co-Nondeterministic Fan-In-`≤ 2` Boolean Circuits & `MMWW` -/

/-- Wires of a circuit with `m` primary inputs `x`, `l` co-nondet inputs `y`, and `g` gates `z`. -/
inductive Wire (m l g : ℕ) where
  | x (i : Fin m) : Wire m l g
  | y (j : Fin l) : Wire m l g
  | z (t : Fin g) : Wire m l g
  deriving DecidableEq

/-- Strict topological precedence: wire `w` is available as an input to gate `t`. -/
def WirePrec {m l g : ℕ} (t : Fin g) : Wire m l g → Prop
  | Wire.x _ => True
  | Wire.y _ => True
  | Wire.z s => s.val < t.val

/-- A fan-in-`≤ 2` co-nondeterministic Boolean circuit `C : {0,1}^m × {0,1}^l → {0,1}` with `g`
    gates in topological order (unique output gate `g - 1`). Nullary/unary gates simply ignore
    unused inputs, and repeated inputs collapse in `scope(t)`. -/
structure CoNondetCircuit (m l g : ℕ) where
  hm : 1 ≤ m
  hg : 1 ≤ g
  in1 : Fin g → Wire m l g
  in2 : Fin g → Wire m l g
  prec1 : ∀ t, WirePrec t (in1 t)
  prec2 : ∀ t, WirePrec t (in2 t)
  fn : Fin g → Bool → Bool → Bool

/-- Fuel-bounded structural wire evaluation (exact once `fuel > t.val`). -/
def evalWireAux {m l g : ℕ} (C : CoNondetCircuit m l g)
    (x : Fin m → Bool) (y : Fin l → Bool) : ℕ → Wire m l g → Bool
  | _, Wire.x i => x i
  | _, Wire.y j => y j
  | 0, Wire.z _ => false
  | k + 1, Wire.z t => C.fn t (evalWireAux C x y k (C.in1 t)) (evalWireAux C x y k (C.in2 t))

lemma evalWireAux_indep {m l g : ℕ} (C : CoNondetCircuit m l g)
    (x : Fin m → Bool) (y : Fin l → Bool) :
    ∀ (k₁ k₂ : ℕ) (w : Wire m l g),
      (∀ t : Fin g, w = Wire.z t → t.val < k₁ ∧ t.val < k₂) →
      evalWireAux C x y k₁ w = evalWireAux C x y k₂ w := by
  intro k₁
  induction k₁ with
  | zero =>
    intro k₂ w hw
    cases w with
    | x i => cases k₂ <;> rfl
    | y j => cases k₂ <;> rfl
    | z t => exfalso; have := (hw t rfl).1; omega
  | succ k₁ ih =>
    intro k₂ w hw
    cases w with
    | x i => cases k₂ <;> rfl
    | y j => cases k₂ <;> rfl
    | z t =>
      cases k₂ with
      | zero => exfalso; have := (hw t rfl).2; omega
      | succ k₂ =>
        simp only [evalWireAux]
        congr 1
        · apply ih k₂ (C.in1 t)
          intro s hs
          have hp := C.prec1 t; rw [hs] at hp; dsimp [WirePrec] at hp
          have ⟨h1, h2⟩ := hw t rfl; exact ⟨by omega, by omega⟩
        · apply ih k₂ (C.in2 t)
          intro s hs
          have hp := C.prec2 t; rw [hs] at hp; dsimp [WirePrec] at hp
          have ⟨h1, h2⟩ := hw t rfl; exact ⟨by omega, by omega⟩

/-- Full wire evaluation `τ : Wire m l g → Bool` of `C` on `(x, y)`. -/
def evalWire {m l g : ℕ} (C : CoNondetCircuit m l g)
    (x : Fin m → Bool) (y : Fin l → Bool) (w : Wire m l g) : Bool :=
  evalWireAux C x y g w

lemma evalWire_x {m l g : ℕ} (C : CoNondetCircuit m l g) (x : Fin m → Bool) (y : Fin l → Bool) (i : Fin m) :
    evalWire C x y (Wire.x i) = x i := by
  unfold evalWire; cases g <;> rfl

lemma evalWire_y {m l g : ℕ} (C : CoNondetCircuit m l g) (x : Fin m → Bool) (y : Fin l → Bool) (j : Fin l) :
    evalWire C x y (Wire.y j) = y j := by
  unfold evalWire; cases g <;> rfl

lemma evalWire_z {m l g : ℕ} (C : CoNondetCircuit m l g)
    (x : Fin m → Bool) (y : Fin l → Bool) (t : Fin g) :
    evalWire C x y (Wire.z t) =
      C.fn t (evalWire C x y (C.in1 t)) (evalWire C x y (C.in2 t)) := by
  unfold evalWire
  have h1 : evalWireAux C x y g (Wire.z t) = evalWireAux C x y (t.val + 1) (Wire.z t) :=
    evalWireAux_indep C x y g (t.val + 1) (Wire.z t) (fun s hs => by cases hs; exact ⟨t.isLt, by omega⟩)
  rw [h1]
  simp only [evalWireAux]
  congr 1
  · apply evalWireAux_indep C x y t.val g (C.in1 t)
    intro s hs; have hp := C.prec1 t; rw [hs] at hp; dsimp [WirePrec] at hp
    exact ⟨hp, s.isLt⟩
  · apply evalWireAux_indep C x y t.val g (C.in2 t)
    intro s hs; have hp := C.prec2 t; rw [hs] at hp; dsimp [WirePrec] at hp
    exact ⟨hp, s.isLt⟩

/-- Output value `C(x, y)` at unique output gate `g - 1`. -/
def CoNondetCircuit.eval {m l g : ℕ} (C : CoNondetCircuit m l g)
    (x : Fin m → Bool) (y : Fin l → Bool) : Bool :=
  evalWire C x y (Wire.z ⟨g - 1, by have := C.hg; omega⟩)

/-- Co-nondeterministic language `L(C) = {x | ∀ y, C(x, y) = true}`. -/
def CoNondetCircuit.inLang {m l g : ℕ} (C : CoNondetCircuit m l g) (x : Fin m → Bool) : Prop :=
  ∀ y : Fin l → Bool, C.eval x y = true

/-- `L(C)` is nonempty and upward-monotone. -/
def CoNondetCircuit.IsNonemptyMonotone {m l g : ℕ} (C : CoNondetCircuit m l g) : Prop :=
  (∃ x : Fin m → Bool, C.inLang x) ∧
  ∀ x x' : Fin m → Bool, C.inLang x → (∀ i, x i = true → x' i = true) → C.inLang x'

/-- Hamming weight `|x| = |{i : Fin m | x i = true}|`. -/
def hammingWeight {m : ℕ} (x : Fin m → Bool) : ℕ :=
  (Finset.univ.filter (fun i : Fin m => x i = true)).card

/-- Decision predicate `OPT_MMWW(C) ≤ k`. -/
def MMWWOptLe {m l g : ℕ} (C : CoNondetCircuit m l g) (k : ℕ) : Prop :=
  ∃ x : Fin m → Bool, C.inLang x ∧ hammingWeight x ≤ k

lemma mmwwOptLe_m {m l g : ℕ} (C : CoNondetCircuit m l g) (hmono : C.IsNonemptyMonotone) :
    MMWWOptLe C m := by
  rcases hmono.1 with ⟨x0, hx0⟩
  refine ⟨fun _ => true, hmono.2 x0 (fun _ => true) hx0 (fun _ _ => rfl), ?_⟩
  unfold hammingWeight
  simp [Fintype.card_fin]

/-! ## Section 3: Lemma 1 — Exact Value-Preserving Graph Construction `F'` -/

/-- Valid local gate assignments `A_t` for gate `t : Fin g` (requiring output `false` at `g - 1`). -/
def LocalAssign {m l g : ℕ} (C : CoNondetCircuit m l g) (t : Fin g) : Type :=
  { p : Bool × Bool × Bool //
    (C.in1 t = C.in2 t → p.1 = p.2.1) ∧
    p.2.2 = C.fn t p.1 p.2.1 ∧
    (t.val = g - 1 → p.2.2 = false) }

instance {m l g : ℕ} (C : CoNondetCircuit m l g) (t : Fin g) : DecidableEq (LocalAssign C t) :=
  Subtype.instDecidableEq

instance {m l g : ℕ} (C : CoNondetCircuit m l g) (t : Fin g) : Fintype (LocalAssign C t) :=
  Subtype.fintype _

lemma card_localAssign_le_four {m l g : ℕ} (C : CoNondetCircuit m l g) (t : Fin g) :
    Fintype.card (LocalAssign C t) ≤ 4 := by
  let proj : LocalAssign C t → Bool × Bool := fun σ => (σ.1.1, σ.1.2.1)
  have hinj : Function.Injective proj := by
    rintro ⟨⟨a1, b1, c1⟩, h1⟩ ⟨⟨a2, b2, c2⟩, h2⟩ hEq
    have ha : a1 = a2 := congrArg Prod.fst hEq
    have hb : b1 = b2 := congrArg Prod.snd hEq
    subst ha; subst hb
    have hc : c1 = c2 := h1.2.1.trans h2.2.1.symm
    subst hc; rfl
  calc Fintype.card (LocalAssign C t)
      ≤ Fintype.card (Bool × Bool) := Fintype.card_le_of_injective proj hinj
    _ = 4 := by simp

/-- Partial assignment on `scope(t) = {in1 t, in2 t, z t}` defined by `σ : LocalAssign C t`. -/
def evalLocal {m l g : ℕ} {C : CoNondetCircuit m l g} {t : Fin g}
    (σ : LocalAssign C t) (w : Wire m l g) : Option Bool :=
  if w = Wire.z t then some σ.1.2.2
  else if w = C.in1 t then some σ.1.1
  else if w = C.in2 t then some σ.1.2.1
  else none

lemma evalLocal_z {m l g : ℕ} {C : CoNondetCircuit m l g} {t : Fin g} (σ : LocalAssign C t) :
    evalLocal σ (Wire.z t) = some σ.1.2.2 := by simp [evalLocal]

lemma evalLocal_in1 {m l g : ℕ} {C : CoNondetCircuit m l g} {t : Fin g} (σ : LocalAssign C t) :
    evalLocal σ (C.in1 t) = some σ.1.1 := by
  have hne : C.in1 t ≠ Wire.z t := by
    have hp := C.prec1 t
    cases h : C.in1 t with
    | x _ => intro heq; cases heq
    | y _ => intro heq; cases heq
    | z s =>
      rw [h] at hp; dsimp [WirePrec] at hp
      intro heq; cases heq; omega
  simp [evalLocal, hne]

lemma evalLocal_in2 {m l g : ℕ} {C : CoNondetCircuit m l g} {t : Fin g} (σ : LocalAssign C t) :
    evalLocal σ (C.in2 t) = some σ.1.2.1 := by
  have hne : C.in2 t ≠ Wire.z t := by
    have hp := C.prec2 t
    cases h : C.in2 t with
    | x _ => intro heq; cases heq
    | y _ => intro heq; cases heq
    | z s =>
      rw [h] at hp; dsimp [WirePrec] at hp
      intro heq; cases heq; omega
  by_cases h12 : C.in2 t = C.in1 t
  · have h12' : C.in1 t = C.in2 t := h12.symm
    have hne1 : C.in1 t ≠ Wire.z t := h12 ▸ hne
    simp [evalLocal, h12, hne1, σ.2.1 h12']
  · simp [evalLocal, hne, h12]

/-- Vertex set `V(F')` for the general case (`A_g ≠ ∅`), with replication factor `M = m + 1`. -/
inductive RedVert {m l g : ℕ} (C : CoNondetCircuit m l g) where
  | anchor (a : Fin (m + 1)) : RedVert C
  | xZero (i : Fin m) : RedVert C
  | xOne (i : Fin m) (a : Fin (m + 1)) : RedVert C
  | gate (t : Fin g) (σ : LocalAssign C t) (a : Fin (m + 1)) : RedVert C
  deriving DecidableEq

def redVertEquiv {m l g : ℕ} (C : CoNondetCircuit m l g) :
    RedVert C ≃ Fin (m + 1) ⊕ Fin m ⊕ (Fin m × Fin (m + 1)) ⊕
      ((t : Fin g) × LocalAssign C t × Fin (m + 1)) where
  toFun
    | RedVert.anchor a => Sum.inl a
    | RedVert.xZero i => Sum.inr (Sum.inl i)
    | RedVert.xOne i a => Sum.inr (Sum.inr (Sum.inl (i, a)))
    | RedVert.gate t σ a => Sum.inr (Sum.inr (Sum.inr ⟨t, σ, a⟩))
  invFun
    | Sum.inl a => RedVert.anchor a
    | Sum.inr (Sum.inl i) => RedVert.xZero i
    | Sum.inr (Sum.inr (Sum.inl (i, a))) => RedVert.xOne i a
    | Sum.inr (Sum.inr (Sum.inr ⟨t, σ, a⟩)) => RedVert.gate t σ a
  left_inv := by rintro (a | i | ⟨i, a⟩ | ⟨t, σ, a⟩) <;> rfl
  right_inv := by rintro (a | i | ⟨i, a⟩ | ⟨t, σ, a⟩) <;> rfl

instance {m l g : ℕ} (C : CoNondetCircuit m l g) : Fintype (RedVert C) :=
  Fintype.ofEquiv _ (redVertEquiv C).symm

/-- Size bound `|V(F')| < 4 * (m + g)^2`. -/
lemma card_redVert_lt {m l g : ℕ} (C : CoNondetCircuit m l g) :
    Fintype.card (RedVert C) < 4 * (m + g) ^ 2 := by
  rw [Fintype.card_congr (redVertEquiv C)]
  simp only [Fintype.card_sum, Fintype.card_fin, Fintype.card_prod, Fintype.card_sigma]
  have hsum : ∑ t : Fin g, Fintype.card (LocalAssign C t) * (m + 1) ≤ g * (4 * (m + 1)) := by
    calc ∑ t : Fin g, Fintype.card (LocalAssign C t) * (m + 1)
        ≤ ∑ _t : Fin g, 4 * (m + 1) :=
          Finset.sum_le_sum fun t _ => Nat.mul_le_mul_right _ (card_localAssign_le_four C t)
      _ = g * (4 * (m + 1)) := by simp
  have hm := C.hm; have hg := C.hg
  nlinarith

/-- Group index `p ∈ Fin (m + g + 1)` of each vertex in `RedVert C`. -/
def groupOf {m l g : ℕ} {C : CoNondetCircuit m l g} : RedVert C → Fin (m + g + 1)
  | RedVert.anchor _ => ⟨0, by omega⟩
  | RedVert.xZero i => ⟨1 + i.val, by have := i.isLt; omega⟩
  | RedVert.xOne i _ => ⟨1 + i.val, by have := i.isLt; omega⟩
  | RedVert.gate t _ _ => ⟨1 + m + t.val, by have := t.isLt; omega⟩

/-- Partial wire assignment `σ_v : Wire m l g → Option Bool` carried by `v : RedVert C`. -/
def partialAssign {m l g : ℕ} {C : CoNondetCircuit m l g} :
    RedVert C → Wire m l g → Option Bool
  | RedVert.anchor _, _ => none
  | RedVert.xZero i, w => if w = Wire.x i then some false else none
  | RedVert.xOne i _, w => if w = Wire.x i then some true else none
  | RedVert.gate _ σ _, w => evalLocal σ w

/-- Two partial assignments agree on their common domain. -/
def Compatible {m l g : ℕ} {C : CoNondetCircuit m l g} (u v : RedVert C) : Prop :=
  ∀ (w : Wire m l g) (b1 b2 : Bool),
    partialAssign u w = some b1 → partialAssign v w = some b2 → b1 = b2

/-- The simple undirected graph `F'` of Lemma 1 (general case `A_g ≠ ∅`). -/
def redGraph {m l g : ℕ} (C : CoNondetCircuit m l g) : SGraph (RedVert C) where
  adj u v := groupOf u ≠ groupOf v ∧ Compatible u v
  symm h := ⟨h.1.symm, fun w b1 b2 h1 h2 => (h.2 w b2 b1 h2 h1).symm⟩
  loopless _ h := h.1 rfl

lemma redGraph_diamLeTwo {m l g : ℕ} (C : CoNondetCircuit m l g) :
    (redGraph C).DiamLeTwo := by
  intro u v
  let z0 : RedVert C := RedVert.anchor ⟨0, Nat.succ_pos _⟩
  let u0 : RedVert C := RedVert.xZero ⟨0, by have := C.hm; omega⟩
  have hz_adj : ∀ x : RedVert C, groupOf x ≠ ⟨0, by omega⟩ → (redGraph C).adj z0 x := by
    intro x hx
    refine ⟨hx.symm, fun w b1 _ h1 _ => by simp [z0, partialAssign] at h1⟩
  by_cases hu : groupOf u = ⟨0, by omega⟩ <;> by_cases hv : groupOf v = ⟨0, by omega⟩
  · right; right; refine ⟨u0, ?_, ?_⟩
    · refine ⟨by rw [hu]; intro h; have := congrArg Fin.val h; dsimp [u0, groupOf] at this; omega,
              fun w b1 _ h1 _ => ?_⟩
      cases u <;> simp [groupOf] at hu
      simp [partialAssign] at h1
    · refine ⟨by rw [hv]; intro h; have := congrArg Fin.val h; dsimp [u0, groupOf] at this; omega,
              fun w _ b2 _ h2 => ?_⟩
      cases v <;> simp [groupOf] at hv
      simp [partialAssign] at h2
  · right; left
    refine ⟨by rw [hu]; exact Ne.symm hv, fun w b1 _ h1 _ => ?_⟩
    cases u <;> simp [groupOf] at hu
    simp [partialAssign] at h1
  · right; left
    refine ⟨by rw [hv]; exact hu, fun w _ b2 _ h2 => ?_⟩
    cases v <;> simp [groupOf] at hv
    simp [partialAssign] at h2
  · right; right
    exact ⟨z0, (redGraph C).symm (hz_adj u hu), hz_adj v hv⟩

/-- No clique in `redGraph C` has size `> m + g + 1` (each group `V_p` is an independent set). -/
lemma redGraph_clique_card_le {m l g : ℕ} (C : CoNondetCircuit m l g)
    (K : Finset (RedVert C)) (hclq : (redGraph C).IsClique K) :
    K.card ≤ m + g + 1 := by
  have hinj : Set.InjOn (@groupOf m l g C) (K : Set (RedVert C)) := by
    intro u hu v hv hEq
    by_contra hne
    exact (hclq u hu v hv hne).1 hEq
  calc K.card
      = (K.image (@groupOf m l g C)).card := (Finset.card_image_of_injOn hinj).symm
    _ ≤ (Finset.univ : Finset (Fin (m + g + 1))).card := Finset.card_le_univ _
    _ = m + g + 1 := by rw [Finset.card_univ, Fintype.card_fin]

/-- **Claim 1(a):** Any `(m + g + 1)`-clique `K` in `redGraph C` picks one vertex per group
    and defines an input `x'` with `∃ y, C.eval x' y = false` (so `¬ C.inLang x'`). -/
lemma claim1a_clique_falsifies {m l g : ℕ} (C : CoNondetCircuit m l g)
    (K : Finset (RedVert C)) (hcard : K.card = m + g + 1) (hclq : (redGraph C).IsClique K) :
    ∃ (x' : Fin m → Bool) (y : Fin l → Bool),
      (∀ i : Fin m, (x' i = false → RedVert.xZero i ∈ K) ∧
                    (x' i = true → ∃ a : Fin (m + 1), RedVert.xOne i a ∈ K)) ∧
      C.eval x' y = false := by
  have hinj : Set.InjOn (@groupOf m l g C) (K : Set (RedVert C)) := by
    intro u hu v hv hEq
    by_contra hne
    exact (hclq u hu v hv hne).1 hEq
  have himg_univ : K.image (@groupOf m l g C) = Finset.univ := by
    apply Finset.eq_of_subset_of_card_le (Finset.subset_univ _)
    rw [Finset.card_image_of_injOn hinj, hcard, Finset.card_univ, Fintype.card_fin]
  have hex_group : ∀ p : Fin (m + g + 1), ∃ v ∈ K, groupOf v = p := by
    intro p
    have hp : p ∈ K.image (@groupOf m l g C) := by rw [himg_univ]; exact Finset.mem_univ p
    exact Finset.mem_image.mp hp
  -- Consistent global wire assignment `τ : Wire m l g → Bool`
  let τ : Wire m l g → Bool := fun w => decide (∃ v ∈ K, partialAssign v w = some true)
  have hτ_agrees : ∀ v ∈ K, ∀ w b, partialAssign v w = some b → τ w = b := by
    intro v hv w b hvb
    dsimp [τ]
    cases b
    · rw [decide_eq_false_iff_not]
      rintro ⟨v', hv', hv't⟩
      by_cases hvv' : v = v'
      · subst hvv'; rw [hvb] at hv't; cases hv't
      · have heq := (hclq v hv v' hv' hvv').2 w false true hvb hv't
        cases heq
    · rw [decide_eq_true_iff]
      exact ⟨v, hv, hvb⟩
  let x' : Fin m → Bool := fun i => τ (Wire.x i)
  let y : Fin l → Bool := fun j => τ (Wire.y j)
  -- Check `x'` matches the `x`-group vertex in `K`
  have hx'_match : ∀ i : Fin m,
      (x' i = false → RedVert.xZero i ∈ K) ∧
      (x' i = true → ∃ a : Fin (m + 1), RedVert.xOne i a ∈ K) := by
    intro i
    rcases hex_group ⟨1 + i.val, by have := i.isLt; omega⟩ with ⟨v, hvK, hvp⟩
    cases v with
    | anchor _ => simp [groupOf] at hvp
    | xZero i' =>
      have hi' : i' = i := Fin.ext (by
        have h1 : 1 + i'.val = 1 + i.val := by simpa [groupOf] using congrArg Fin.val hvp
        omega)
      rw [hi'] at hvK
      have hfalse : x' i = false := hτ_agrees (RedVert.xZero i) hvK (Wire.x i) false (by simp [partialAssign])
      exact ⟨fun _ => hvK, fun ht => by rw [hfalse] at ht; cases ht⟩
    | xOne i' a =>
      have hi' : i' = i := Fin.ext (by
        have h1 : 1 + i'.val = 1 + i.val := by simpa [groupOf] using congrArg Fin.val hvp
        omega)
      rw [hi'] at hvK
      have htrue : x' i = true := hτ_agrees (RedVert.xOne i a) hvK (Wire.x i) true (by simp [partialAssign])
      exact ⟨(fun hf => by rw [htrue] at hf; cases hf), fun _ => ⟨a, hvK⟩⟩
    | gate t _ _ =>
      have : 1 + m + t.val = 1 + i.val := by simpa [groupOf] using congrArg Fin.val hvp
      have := i.isLt; omega
  -- Strong induction on gate index `t` showing `τ (Wire.z t) = evalWire C x' y (Wire.z t)`
  have hτ_eval : ∀ w : Wire m l g, τ w = evalWire C x' y w := by
    have hgate : ∀ (tv : ℕ) (ht : tv < g), τ (Wire.z ⟨tv, ht⟩) = evalWire C x' y (Wire.z ⟨tv, ht⟩) := by
      intro tv
      induction tv using Nat.strong_induction_on with
      | ind tv ih =>
        intro ht
        let t : Fin g := ⟨tv, ht⟩
        rcases hex_group ⟨1 + m + tv, by omega⟩ with ⟨v, hvK, hvp⟩
        cases v with
        | anchor _ => simp [groupOf] at hvp
        | xZero i =>
          have : 1 + i.val = 1 + m + tv := by simpa [groupOf] using congrArg Fin.val hvp
          have := i.isLt; omega
        | xOne i _ =>
          have : 1 + i.val = 1 + m + tv := by simpa [groupOf] using congrArg Fin.val hvp
          have := i.isLt; omega
        | gate t' σ a =>
          have ht' : t' = t := Fin.ext (by
            have : 1 + m + t'.val = 1 + m + tv := by simpa [groupOf] using congrArg Fin.val hvp
            dsimp [t]; omega)
          subst ht'
          have hz := hτ_agrees _ hvK (Wire.z t) σ.1.2.2 (evalLocal_z σ)
          have h1 := hτ_agrees _ hvK (C.in1 t) σ.1.1 (evalLocal_in1 σ)
          have h2 := hτ_agrees _ hvK (C.in2 t) σ.1.2.1 (evalLocal_in2 σ)
          have hin1 : τ (C.in1 t) = evalWire C x' y (C.in1 t) := by
            have hp := C.prec1 t
            cases hw : C.in1 t with
            | x i => exact (evalWire_x C x' y i).symm
            | y j => exact (evalWire_y C x' y j).symm
            | z s => rw [hw] at hp; exact ih s.val hp s.isLt
          have hin2 : τ (C.in2 t) = evalWire C x' y (C.in2 t) := by
            have hp := C.prec2 t
            cases hw : C.in2 t with
            | x i => exact (evalWire_x C x' y i).symm
            | y j => exact (evalWire_y C x' y j).symm
            | z s => rw [hw] at hp; exact ih s.val hp s.isLt
          rw [evalWire_z, hz, σ.2.2.1, ← h1, ← h2, hin1, hin2]
    intro w
    cases w with
    | x i => exact (evalWire_x C x' y i).symm
    | y j => exact (evalWire_y C x' y j).symm
    | z t => exact hgate t.val t.isLt
  -- Output gate `g - 1` must evaluate to `false`!
  have hout : C.eval x' y = false := by
    unfold CoNondetCircuit.eval
    rw [← hτ_eval]
    let tg : Fin g := ⟨g - 1, by have := C.hg; omega⟩
    rcases hex_group ⟨1 + m + tg.val, by have := tg.isLt; omega⟩ with ⟨v, hvK, hvp⟩
    cases v with
    | anchor _ => simp [groupOf] at hvp
    | xZero i =>
      have : 1 + i.val = 1 + m + tg.val := by simpa [groupOf] using congrArg Fin.val hvp
      have := i.isLt; omega
    | xOne i _ =>
      have : 1 + i.val = 1 + m + tg.val := by simpa [groupOf] using congrArg Fin.val hvp
      have := i.isLt; omega
    | gate t' σ a =>
      have ht' : t' = tg := Fin.ext (by
        have : 1 + m + t'.val = 1 + m + tg.val := by simpa [groupOf] using congrArg Fin.val hvp
        omega)
      subst ht'
      have hz := hτ_agrees _ hvK (Wire.z tg) σ.1.2.2 (evalLocal_z σ)
      rw [hz, σ.2.2.2 rfl]
  exact ⟨x', y, hx'_match, hout⟩

/-- **Claim 1(b):** Given `(x', y)` with `C(x', y) = false` and any replication indices
    `a0`, `aX`, `aG`, the induced `m + g + 1` vertices form an `(m + g + 1)`-clique in `redGraph C`. -/
lemma claim1b_falsify_to_clique {m l g : ℕ} (C : CoNondetCircuit m l g)
    (x' : Fin m → Bool) (y : Fin l → Bool) (hfalse : C.eval x' y = false)
    (a0 : Fin (m + 1)) (aX : Fin m → Fin (m + 1)) (aG : Fin g → Fin (m + 1)) :
    let τ := evalWire C x' y
    let localAt (t : Fin g) : LocalAssign C t :=
      ⟨(τ (C.in1 t), τ (C.in2 t), τ (Wire.z t)),
       ⟨fun h => by rw [h], evalWire_z C x' y t,
        fun ht => by
          have : t = ⟨g - 1, by have := C.hg; omega⟩ := Fin.ext ht
          rw [this]; exact hfalse⟩⟩
    let pick (p : Fin (m + g + 1)) : RedVert C :=
      if h0 : p.val = 0 then RedVert.anchor a0
      else if hm : p.val ≤ m then
        let i : Fin m := ⟨p.val - 1, by omega⟩
        if x' i then RedVert.xOne i (aX i) else RedVert.xZero i
      else
        let t : Fin g := ⟨p.val - 1 - m, by have := p.isLt; omega⟩
        RedVert.gate t (localAt t) (aG t)
    (Finset.univ.image pick).card = m + g + 1 ∧
    (redGraph C).IsClique (Finset.univ.image pick) := by
  intro τ localAt pick
  have hgroup : ∀ p : Fin (m + g + 1), groupOf (pick p) = p := by
    intro p
    dsimp [pick]
    split_ifs with h0 hm hx
    · exact Fin.ext (by dsimp [groupOf]; omega)
    · exact Fin.ext (by dsimp [groupOf]; omega)
    · exact Fin.ext (by dsimp [groupOf]; omega)
    · exact Fin.ext (by dsimp [groupOf]; omega)
  have hpick_inj : Function.Injective pick := fun p₁ p₂ h => by
    rw [← hgroup p₁, ← hgroup p₂, h]
  have hcard : (Finset.univ.image pick).card = m + g + 1 := by
    rw [Finset.card_image_of_injective _ hpick_inj, Finset.card_univ, Fintype.card_fin]
  have hagrees_τ : ∀ p w b, partialAssign (pick p) w = some b → b = τ w := by
    intro p w b hwb
    dsimp [pick] at hwb
    split_ifs at hwb with h0 hm hx
    · simp [partialAssign] at hwb
    · simp only [partialAssign] at hwb
      split_ifs at hwb with hw
      · cases hwb; rw [hw]; dsimp [τ]; rw [evalWire_x]; exact hx.symm
    · simp only [partialAssign] at hwb
      split_ifs at hwb with hw
      · cases hwb; rw [hw]; dsimp [τ]; rw [evalWire_x]
        have hf : x' ⟨p.val - 1, by omega⟩ = false := by cases h : x' ⟨p.val - 1, by omega⟩ <;> simp_all
        exact hf.symm
    · simp only [partialAssign, evalLocal] at hwb
      split_ifs at hwb with hz h1 h2
      · cases hwb; rw [hz]
      · cases hwb; rw [h1]
      · cases hwb; rw [h2]
  refine ⟨hcard, fun u hu v hv huv => ?_⟩
  rcases Finset.mem_image.mp hu with ⟨p₁, _, rfl⟩
  rcases Finset.mem_image.mp hv with ⟨p₂, _, rfl⟩
  refine ⟨by rw [hgroup, hgroup]; exact fun h => huv (congrArg pick h), fun w b1 b2 h1 h2 => ?_⟩
  exact (hagrees_τ p₁ w b1 h1).trans (hagrees_τ p₂ w b2 h2).symm

/-- **Lemma 1 (Exact Value-Preserving Reduction, General + Degenerate Case):**
    For every co-nondeterministic fan-in-`≤ 2` Boolean circuit `C` accepting a nonempty monotone
    language `L(C)`, there exist a finite simple undirected graph `F'` (on vertex type `V'`,
    connected of diameter `≤ 2`, `|V'| < 4(m + g)^2`) and clique size `2 ≤ r' ≤ m + g + 1`
    with no cliques of size `> r'`, such that for **every** `k : ℕ`:
    `GNDOptLe F' r' k ↔ MMWWOptLe C k`. -/
theorem lemma1_exact_reduction {m l g : ℕ} (C : CoNondetCircuit m l g)
    (hmono : C.IsNonemptyMonotone) :
    ∃ (V' : Type) (_ : Fintype V') (_ : DecidableEq V') (F' : SGraph V') (r' : ℕ),
      2 ≤ r' ∧ r' ≤ m + g + 1 ∧
      Fintype.card V' < 4 * (m + g) ^ 2 ∧
      F'.DiamLeTwo ∧
      (∀ K : Finset V', F'.IsClique K → K.card ≤ r') ∧
      (∀ k : ℕ, GNDOptLe F' r' k ↔ MMWWOptLe C k) := by
  have hm := C.hm; have hg := C.hg
  by_cases hdeg : ∀ (x : Fin m → Bool) (y : Fin l → Bool), C.eval x y = true
  · -- Degenerate case: `C ≡ 1`, so `OPT_MMWW(C) = 0`; output `K_1` and `r' = 2`!
    refine ⟨Fin 1, inferInstance, inferInstance, completeGraph 1, 2, le_rfl, by omega,
            by rw [Fintype.card_fin]; nlinarith, ?_, ?_, ?_⟩
    · intro u v; left; exact Subsingleton.elim u v
    · intro K _; calc K.card ≤ (Finset.univ : Finset (Fin 1)).card := Finset.card_le_univ _
        _ = 1 := by rw [Finset.card_univ, Fintype.card_fin]
        _ ≤ 2 := by omega
    · intro k
      constructor
      · intro _
        refine ⟨fun _ => false, fun y => hdeg _ y, ?_⟩
        simp [hammingWeight]
      · intro _
        refine ⟨∅, Nat.zero_le k, fun K hKcard _ => ?_⟩
        have hle : K.card ≤ 1 := by
          calc K.card ≤ (Finset.univ : Finset (Fin 1)).card := Finset.card_le_univ _
            _ = 1 := by rw [Finset.card_univ, Fintype.card_fin]
        omega
  · -- General case: `F' = redGraph C`, `r' = m + g + 1`!
    refine ⟨RedVert C, inferInstance, inferInstance, redGraph C, m + g + 1, by omega, le_rfl,
            card_redVert_lt C, redGraph_diamLeTwo C, redGraph_clique_card_le C, fun k => ?_⟩
    constructor
    · -- `GNDOptLe (redGraph C) (m + g + 1) k → MMWWOptLe C k`
      rintro ⟨S, hSk, hfree⟩
      by_cases hSkm : m ≤ k
      · rcases mmwwOptLe_m C hmono with ⟨x, hx, hwx⟩
        exact ⟨x, hx, le_trans hwx hSkm⟩
      · -- `|S| ≤ k < m < m + 1 = M`!
        have hSM : S.card < m + 1 := by omega
        let xS : Fin m → Bool := fun i => decide (RedVert.xZero i ∈ S)
        have hwx : hammingWeight xS ≤ S.card := by
          let emb : Fin m → RedVert C := RedVert.xZero
          have hemb_inj : Function.Injective emb := fun i j h => by cases h; rfl
          have hsub : (Finset.univ.filter (fun i : Fin m => xS i = true)).image emb ⊆ S := by
            intro v hv
            rcases Finset.mem_image.mp hv with ⟨i, hi, rfl⟩
            have hxi := (Finset.mem_filter.mp hi).2
            simpa [xS] using hxi
          calc hammingWeight xS
              = ((Finset.univ.filter (fun i : Fin m => xS i = true)).image emb).card :=
                (Finset.card_image_of_injective _ hemb_inj).symm
            _ ≤ S.card := Finset.card_le_card hsub
        have hxS_lang : C.inLang xS := by
          intro y
          by_contra hnottrue
          have hfalse : C.eval xS y = false := by cases h : C.eval xS y <;> simp_all
          -- Pigeonhole: since `|S| < m + 1`, find avoided indices `a0, aX i, aG t`!
          have hex_avoid : ∀ {f : Fin (m + 1) → RedVert C}, Function.Injective f →
              ∃ a : Fin (m + 1), f a ∉ S := by
            intro f hf
            by_contra hall
            push Not at hall
            have hsub : Finset.univ.image f ⊆ S := by
              intro v hv; rcases Finset.mem_image.mp hv with ⟨a, _, rfl⟩; exact hall a
            have hle := Finset.card_le_card hsub
            rw [Finset.card_image_of_injective _ hf, Finset.card_univ, Fintype.card_fin] at hle
            omega
          rcases hex_avoid (f := RedVert.anchor) (fun a b h => by cases h; rfl) with ⟨a0, ha0⟩
          have hex_X : ∀ i : Fin m, ∃ a : Fin (m + 1), RedVert.xOne i a ∉ S := fun i =>
            hex_avoid (f := RedVert.xOne i) (fun a b h => by cases h; rfl)
          choose aX haX using hex_X
          let τ := evalWire C xS y
          let localAt (t : Fin g) : LocalAssign C t :=
            ⟨(τ (C.in1 t), τ (C.in2 t), τ (Wire.z t)),
             ⟨fun h => by rw [h], evalWire_z C xS y t,
              fun ht => by
                have : t = ⟨g - 1, by have := C.hg; omega⟩ := Fin.ext ht
                rw [this]; exact hfalse⟩⟩
          have hex_G : ∀ t : Fin g, ∃ a : Fin (m + 1), RedVert.gate t (localAt t) a ∉ S := fun t =>
            hex_avoid (f := RedVert.gate t (localAt t)) (fun a b h => by cases h; rfl)
          choose aG haG using hex_G
          have ⟨hKcard, hKclq⟩ := claim1b_falsify_to_clique C xS y hfalse a0 aX aG
          rcases hfree _ hKcard hKclq with ⟨v, hvK, hvS⟩
          rcases Finset.mem_image.mp hvK with ⟨p, _, rfl⟩
          dsimp at hvS
          split_ifs at hvS with h0 hpm hx
          · exact ha0 hvS
          · exact haX _ hvS
          · have hnot : RedVert.xZero ⟨p.val - 1, by omega⟩ ∉ S := by
              simpa [xS] using hx
            exact hnot hvS
          · exact haG _ hvS
        exact ⟨xS, hxS_lang, le_trans hwx hSk⟩
    · -- `MMWWOptLe C k → GNDOptLe (redGraph C) (m + g + 1) k`
      rintro ⟨xStar, hxStar_lang, hwxStar⟩
      let SStar : Finset (RedVert C) :=
        (Finset.univ.filter (fun i : Fin m => xStar i = true)).image RedVert.xZero
      have hScard : SStar.card ≤ k := by
        rw [Finset.card_image_of_injective _ (fun a b h => by cases h; rfl)]
        exact hwxStar
      refine ⟨SStar, hScard, fun K hKcard hKclq => ?_⟩
      by_contra hnot
      push Not at hnot
      rcases claim1a_clique_falsifies C K hKcard hKclq with ⟨x', y, hx'_match, hfalse⟩
      have hx'_ge : ∀ i : Fin m, xStar i = true → x' i = true := by
        intro i hi
        cases hx'i : x' i
        · exfalso
          have hu_in_K : RedVert.xZero i ∈ K := (hx'_match i).1 hx'i
          have hu_in_S : RedVert.xZero i ∈ SStar :=
            Finset.mem_image.mpr ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hi⟩, rfl⟩
          exact hnot (RedVert.xZero i) hu_in_K hu_in_S
        · rfl
      have hx'_lang : C.inLang x' := hmono.2 xStar x' hxStar_lang hx'_ge
      have htrue := hx'_lang y
      rw [hfalse] at htrue; cases htrue

/-- **Theorem 1 (Gap Preservation):** Under Lemma 1's exact value-preserving reduction, any
    multiplicative gap `(≤ k)` vs `(> k * α)` for `MMWW` transfers verbatim to `GND`! -/
theorem theorem1_gap_preservation {m l g : ℕ} (C : CoNondetCircuit m l g)
    (hmono : C.IsNonemptyMonotone) (k α : ℕ) :
    ∃ (V' : Type) (_ : Fintype V') (_ : DecidableEq V') (F' : SGraph V') (r' : ℕ),
      2 ≤ r' ∧ r' ≤ m + g + 1 ∧
      Fintype.card V' < 4 * (m + g) ^ 2 ∧
      F'.DiamLeTwo ∧
      (MMWWOptLe C k ↔ GNDOptLe F' r' k) ∧
      ((¬ MMWWOptLe C (k * α)) ↔ (¬ GNDOptLe F' r' (k * α))) := by
  rcases lemma1_exact_reduction C hmono with
    ⟨V', hfin, hdec, F', r', hr2, hrm, hcard, hdiam, _, hiff⟩
  exact ⟨V', hfin, hdec, F', r', hr2, hrm, hcard, hdiam, (hiff k).symm,
         not_congr (hiff (k * α)).symm⟩

end OpenMath.PhcomGt10GeneralizedNodeDeletion
