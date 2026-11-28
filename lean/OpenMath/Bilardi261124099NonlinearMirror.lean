import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

/-!
# Disproof of Mirror-Protocol Information-Exchange Invariance for Non-Linear Bijections

Formalization of `targets/bilardi-2611.24099-nonlinear-mirror/COUNTEREXAMPLE.md`, settling
`arXiv:2611.24099v1` (Gianfranco Bilardi & Carlo Fantozzi, *A Characterization of Rings Where a
Linear Transformation and Its Inverse and Transpose Have the Same Information Exchange*, 2026-11-18),
Section 6 (lines 686–687) under the exact model of Section 2.2 (Definitions 1–3 and Proposition 2).

## Main Results

1. **Interactive Mirror-Protocol Model (`ProtocolTree`, `ProtocolTree.Valid`, `infoExchange`,
   `minLeaves`):** Faithful formalization of deterministic two-party binary communication trees
   under mirror protocols (Definitions 1–3 of §2.2), where `P₁` holds `x₁` and outputs `(f(x₁, x₂)).1`,
   `P₂` holds `x₂` and outputs `(f(x₁, x₂)).2`, `T.maxBits` is the worst-case number of exchanged bits
   over all input instances (Definition 1), and `infoExchange f` is the minimum of `T.maxBits` over
   all valid protocol trees `T` (Definition 2).
2. **Explicit Cubic `𝔽₂`-Bijection Separating Interactive Information Exchange
   (`bilardi_interactive_mirror_separation`):**
   An explicit non-linear, non-affine cubic `𝔽₂`-polynomial bijection
   `fEquiv : Fin 4 × Fin 4 ≃ Fin 4 × Fin 4` (verified equal to its algebraic normal form `fANF`)
   such that:
   - `infoExchange fEquiv = 3` and `minLeaves fEquiv = 8` (witnessed by an explicit depth-3,
     8-leaf protocol tree `protoF` and verified tight via an inductive subgrid DP certificate),
   - `infoExchange fEquiv.symm = 4` and `minLeaves fEquiv.symm = 9` (witnessed by an explicit
     depth-4, 9-leaf protocol tree `protoFInv` and verified tight via an inductive subgrid DP
     certificate),
   - In particular, every valid protocol tree `T` for `fEquiv.symm` satisfies
     `4 ≤ T.maxBits ∧ 4 ≤ T.depth ∧ 9 ≤ T.activeLeaves ∧ 9 ≤ T.leaves`, disproving mirror-protocol
     invariance of information exchange for non-linear bijections (`3 < 4` and `8 < 9`).
3. **Unbounded Separation for One-Round Simultaneous Protocols (`bilardi_simultaneous_separation`):**
   In the one-round simultaneous protocol model (`SimultaneousProtocol`, `simExchange`) of
   Proposition 2 (§2.2), an explicit infinite family of bijections
   `gEquiv n hn : (Fin n → Bool) × (Fin n → Bool) ≃ (Fin n → Bool) × (Fin n → Bool)` for all
   `n ≥ 2` satisfies:
   - `simExchange (gEquiv n hn) = n + 1`,
   - `simExchange (gEquiv n hn).symm = 2 * n`,
   exhibiting an unbounded `(n - 1)`-bit mirror-protocol gap.
-/

namespace OpenMath.Bilardi261124099NonlinearMirror

/-! ## Section 1: Two-Party Deterministic Interactive & Simultaneous Protocols (§2.2 Defs 1–3) -/

/-- A deterministic two-party binary communication protocol tree (`arXiv:2611.24099v1` §2.2
Definitions 1–3). At each internal node either `P₁` sends `1` bit depending on `x₁ : X₁` or `P₂`
sends `1` bit depending on `x₂ : X₂`; at each leaf `P₁` outputs `out₁ x₁` and `P₂` outputs
`out₂ x₂`. -/
inductive ProtocolTree (X₁ X₂ Y₁ Y₂ : Type*) where
  | leaf (out₁ : X₁ → Y₁) (out₂ : X₂ → Y₂) : ProtocolTree X₁ X₂ Y₁ Y₂
  | send₁ (bit : X₁ → Bool) (tFalse tTrue : ProtocolTree X₁ X₂ Y₁ Y₂) : ProtocolTree X₁ X₂ Y₁ Y₂
  | send₂ (bit : X₂ → Bool) (tFalse tTrue : ProtocolTree X₁ X₂ Y₁ Y₂) : ProtocolTree X₁ X₂ Y₁ Y₂

namespace ProtocolTree

variable {X₁ X₂ Y₁ Y₂ : Type*}

/-- Output produced by protocol tree `T` on input pair `(x₁, x₂)`. -/
def run : ProtocolTree X₁ X₂ Y₁ Y₂ → X₁ × X₂ → Y₁ × Y₂
  | leaf out₁ out₂, (x₁, x₂) => (out₁ x₁, out₂ x₂)
  | send₁ bit t₀ t₁, (x₁, x₂) => if bit x₁ then t₁.run (x₁, x₂) else t₀.run (x₁, x₂)
  | send₂ bit t₀ t₁, (x₁, x₂) => if bit x₂ then t₁.run (x₁, x₂) else t₀.run (x₁, x₂)

/-- Number of bits exchanged between `P₁` and `P₂` on input instance `(x₁, x₂)`. -/
def bitsOn : ProtocolTree X₁ X₂ Y₁ Y₂ → X₁ × X₂ → ℕ
  | leaf _ _, _ => 0
  | send₁ bit t₀ t₁, (x₁, x₂) => 1 + if bit x₁ then t₁.bitsOn (x₁, x₂) else t₀.bitsOn (x₁, x₂)
  | send₂ bit t₀ t₁, (x₁, x₂) => 1 + if bit x₂ then t₁.bitsOn (x₁, x₂) else t₀.bitsOn (x₁, x₂)

/-- Syntactic depth (maximum root-to-leaf path length) of `T`. -/
def depth : ProtocolTree X₁ X₂ Y₁ Y₂ → ℕ
  | leaf _ _ => 0
  | send₁ _ t₀ t₁ => 1 + max t₀.depth t₁.depth
  | send₂ _ t₀ t₁ => 1 + max t₀.depth t₁.depth

/-- Syntactic leaf count of `T`. -/
def leaves : ProtocolTree X₁ X₂ Y₁ Y₂ → ℕ
  | leaf _ _ => 1
  | send₁ _ t₀ t₁ => t₀.leaves + t₁.leaves
  | send₂ _ t₀ t₁ => t₀.leaves + t₁.leaves

/-- Correctness of `T` for `f` on a combinatorial rectangle `U × V`. -/
def ValidOn (f : X₁ × X₂ → Y₁ × Y₂) (T : ProtocolTree X₁ X₂ Y₁ Y₂)
    (U : Set X₁) (V : Set X₂) : Prop :=
  ∀ x₁ ∈ U, ∀ x₂ ∈ V, T.run (x₁, x₂) = f (x₁, x₂)

/-- Global correctness of `T` for computing `f` under the I/O partition `(X₁, Y₁)` vs `(X₂, Y₂)`. -/
def Valid (f : X₁ × X₂ → Y₁ × Y₂) (T : ProtocolTree X₁ X₂ Y₁ Y₂) : Prop :=
  ∀ x : X₁ × X₂, T.run x = f x

lemma valid_iff_validOn_univ (f : X₁ × X₂ → Y₁ × Y₂) (T : ProtocolTree X₁ X₂ Y₁ Y₂) :
    T.Valid f ↔ T.ValidOn f Set.univ Set.univ := by
  constructor
  · intro h x₁ _ x₂ _; exact h (x₁, x₂)
  · intro h ⟨x₁, x₂⟩; exact h x₁ trivial x₂ trivial

lemma bitsOn_le_depth (T : ProtocolTree X₁ X₂ Y₁ Y₂) (x : X₁ × X₂) :
    T.bitsOn x ≤ T.depth := by
  induction T with
  | leaf _ _ => exact le_rfl
  | send₁ bit t₀ t₁ ih₀ ih₁ =>
    rcases x with ⟨x₁, x₂⟩
    simp only [bitsOn, depth]
    split_ifs
    · exact Nat.add_le_add_left (le_trans ih₁ (le_max_right _ _)) 1
    · exact Nat.add_le_add_left (le_trans ih₀ (le_max_left _ _)) 1
  | send₂ bit t₀ t₁ ih₀ ih₁ =>
    rcases x with ⟨x₁, x₂⟩
    simp only [bitsOn, depth]
    split_ifs
    · exact Nat.add_le_add_left (le_trans ih₁ (le_max_right _ _)) 1
    · exact Nat.add_le_add_left (le_trans ih₀ (le_max_left _ _)) 1

/-- Worst-case number of exchanged bits on subrectangle `U × V`. -/
def maxBitsOn (T : ProtocolTree X₁ X₂ Y₁ Y₂) (U : Finset X₁) (V : Finset X₂) : ℕ :=
  (U ×ˢ V).sup T.bitsOn

/-- Definition 1 (`arXiv:2611.24099v1` §2.2 L133–135): the information exchange `I^A` of protocol
`T`, defined as the maximum over all input instances `(x₁, x₂)` of the number of exchanged bits. -/
def maxBits [Fintype X₁] [Fintype X₂] (T : ProtocolTree X₁ X₂ Y₁ Y₂) : ℕ :=
  T.maxBitsOn Finset.univ Finset.univ

lemma maxBitsOn_le_depth (T : ProtocolTree X₁ X₂ Y₁ Y₂) (U : Finset X₁) (V : Finset X₂) :
    T.maxBitsOn U V ≤ T.depth := by
  unfold maxBitsOn
  exact Finset.sup_le fun p _ => T.bitsOn_le_depth p

lemma maxBits_le_depth [Fintype X₁] [Fintype X₂] (T : ProtocolTree X₁ X₂ Y₁ Y₂) :
    T.maxBits ≤ T.depth :=
  T.maxBitsOn_le_depth Finset.univ Finset.univ

/-- Number of reachable (nonempty) leaves of `T` when inputs are restricted to `U × V`. -/
def activeLeavesOn : ProtocolTree X₁ X₂ Y₁ Y₂ → Finset X₁ → Finset X₂ → ℕ
  | leaf _ _, U, V => if U.Nonempty ∧ V.Nonempty then 1 else 0
  | send₁ bit t₀ t₁, U, V =>
      t₀.activeLeavesOn (U.filter (fun x => !bit x)) V +
      t₁.activeLeavesOn (U.filter (fun x => bit x)) V
  | send₂ bit t₀ t₁, U, V =>
      t₀.activeLeavesOn U (V.filter (fun y => !bit y)) +
      t₁.activeLeavesOn U (V.filter (fun y => bit y))

/-- Number of reachable leaves of `T` on the full domain `X₁ × X₂`. -/
def activeLeaves [Fintype X₁] [Fintype X₂] (T : ProtocolTree X₁ X₂ Y₁ Y₂) : ℕ :=
  T.activeLeavesOn Finset.univ Finset.univ

lemma activeLeavesOn_le_leaves (T : ProtocolTree X₁ X₂ Y₁ Y₂) (U : Finset X₁) (V : Finset X₂) :
    T.activeLeavesOn U V ≤ T.leaves := by
  induction T generalizing U V with
  | leaf _ _ =>
    unfold activeLeavesOn leaves
    split_ifs <;> omega
  | send₁ bit t₀ t₁ ih₀ ih₁ =>
    unfold activeLeavesOn leaves
    exact Nat.add_le_add (ih₀ _ _) (ih₁ _ _)
  | send₂ bit t₀ t₁ ih₀ ih₁ =>
    unfold activeLeavesOn leaves
    exact Nat.add_le_add (ih₀ _ _) (ih₁ _ _)

lemma activeLeaves_le_leaves [Fintype X₁] [Fintype X₂] (T : ProtocolTree X₁ X₂ Y₁ Y₂) :
    T.activeLeaves ≤ T.leaves :=
  T.activeLeavesOn_le_leaves Finset.univ Finset.univ

lemma activeLeavesOn_pos_of_nonempty (T : ProtocolTree X₁ X₂ Y₁ Y₂)
    {U : Finset X₁} {V : Finset X₂} (hU : U.Nonempty) (hV : V.Nonempty) :
    1 ≤ T.activeLeavesOn U V := by
  induction T generalizing U V with
  | leaf _ _ =>
    simp [activeLeavesOn, hU, hV]
  | send₁ bit t₀ t₁ ih₀ ih₁ =>
    unfold activeLeavesOn
    rcases hU with ⟨a, ha⟩
    cases hb : bit a
    · have h0 : (U.filter (fun x => !bit x)).Nonempty :=
        ⟨a, Finset.mem_filter.mpr ⟨ha, by simp [hb]⟩⟩
      exact le_trans (ih₀ h0 hV) (Nat.le_add_right _ _)
    · have h1 : (U.filter (fun x => bit x)).Nonempty :=
        ⟨a, Finset.mem_filter.mpr ⟨ha, hb⟩⟩
      exact le_trans (ih₁ h1 hV) (Nat.le_add_left _ _)
  | send₂ bit t₀ t₁ ih₀ ih₁ =>
    unfold activeLeavesOn
    rcases hV with ⟨b, hb⟩
    cases hbb : bit b
    · have h0 : (V.filter (fun y => !bit y)).Nonempty :=
        ⟨b, Finset.mem_filter.mpr ⟨hb, by simp [hbb]⟩⟩
      exact le_trans (ih₀ hU h0) (Nat.le_add_right _ _)
    · have h1 : (V.filter (fun y => bit y)).Nonempty :=
        ⟨b, Finset.mem_filter.mpr ⟨hb, hbb⟩⟩
      exact le_trans (ih₁ hU h1) (Nat.le_add_left _ _)

lemma activeLeavesOn_eq_zero_of_empty_left (T : ProtocolTree X₁ X₂ Y₁ Y₂) (V : Finset X₂) :
    T.activeLeavesOn ∅ V = 0 := by
  induction T generalizing V with
  | leaf _ _ => simp [activeLeavesOn]
  | send₁ bit t₀ t₁ ih₀ ih₁ => simp [activeLeavesOn, ih₀, ih₁]
  | send₂ bit t₀ t₁ ih₀ ih₁ => simp [activeLeavesOn, ih₀, ih₁]

lemma activeLeavesOn_eq_zero_of_empty_right (T : ProtocolTree X₁ X₂ Y₁ Y₂) (U : Finset X₁) :
    T.activeLeavesOn U ∅ = 0 := by
  induction T generalizing U with
  | leaf _ _ => simp [activeLeavesOn]
  | send₁ bit t₀ t₁ ih₀ ih₁ => simp [activeLeavesOn, ih₀, ih₁]
  | send₂ bit t₀ t₁ ih₀ ih₁ => simp [activeLeavesOn, ih₀, ih₁]

end ProtocolTree

/-- Definition 2 (`arXiv:2611.24099v1` §2.2 L137–139): the interactive information exchange
`I^f_{V₁, V₂}` of `f`, defined as the minimum of `T.maxBits` over all valid deterministic
binary protocol trees `T` solving `f`. -/
noncomputable def infoExchange {X₁ X₂ Y₁ Y₂ : Type*} [Fintype X₁] [Fintype X₂]
    (f : X₁ × X₂ → Y₁ × Y₂) : ℕ :=
  sInf { d : ℕ | ∃ T : ProtocolTree X₁ X₂ Y₁ Y₂, T.Valid f ∧ T.maxBits = d }

/-- Minimum number of reachable leaves `L_tree(f)` over all valid binary protocol trees `T` for `f`. -/
noncomputable def minLeaves {X₁ X₂ Y₁ Y₂ : Type*} [Fintype X₁] [Fintype X₂]
    (f : X₁ × X₂ → Y₁ × Y₂) : ℕ :=
  sInf { k : ℕ | ∃ T : ProtocolTree X₁ X₂ Y₁ Y₂, T.Valid f ∧ T.activeLeaves = k }

lemma infoExchange_eq_of_bounds {X₁ X₂ Y₁ Y₂ : Type*} [Fintype X₁] [Fintype X₂]
    {f : X₁ × X₂ → Y₁ × Y₂} {d : ℕ}
    (hub : ∃ T : ProtocolTree X₁ X₂ Y₁ Y₂, T.Valid f ∧ T.maxBits = d)
    (hlb : ∀ T : ProtocolTree X₁ X₂ Y₁ Y₂, T.Valid f → d ≤ T.maxBits) :
    infoExchange f = d := by
  apply le_antisymm
  · exact Nat.sInf_le hub
  · exact le_csInf ⟨d, hub⟩ (by rintro k ⟨T, hV, rfl⟩; exact hlb T hV)

lemma minLeaves_eq_of_bounds {X₁ X₂ Y₁ Y₂ : Type*} [Fintype X₁] [Fintype X₂]
    {f : X₁ × X₂ → Y₁ × Y₂} {k : ℕ}
    (hub : ∃ T : ProtocolTree X₁ X₂ Y₁ Y₂, T.Valid f ∧ T.activeLeaves = k)
    (hlb : ∀ T : ProtocolTree X₁ X₂ Y₁ Y₂, T.Valid f → k ≤ T.activeLeaves) :
    minLeaves f = k := by
  apply le_antisymm
  · exact Nat.sInf_le hub
  · exact le_csInf ⟨k, hub⟩ (by rintro m ⟨T, hV, rfl⟩; exact hlb T hV)

/-- A one-round (simultaneous / non-interactive) two-party protocol (`arXiv:2611.24099v1` §2.2
Proposition 2): `P₁` sends a deterministic `bits₁`-bit message `msg₁ x₁` and simultaneously `P₂`
sends a deterministic `bits₂`-bit message `msg₂ x₂`, after which each party computes its output. -/
structure SimultaneousProtocol (X₁ X₂ Y₁ Y₂ : Type*) where
  bits₁ : ℕ
  bits₂ : ℕ
  msg₁ : X₁ → (Fin bits₁ → Bool)
  msg₂ : X₂ → (Fin bits₂ → Bool)
  out₁ : X₁ → (Fin bits₂ → Bool) → Y₁
  out₂ : X₂ → (Fin bits₁ → Bool) → Y₂

namespace SimultaneousProtocol

variable {X₁ X₂ Y₁ Y₂ : Type*}

/-- Correctness of a one-round simultaneous protocol for `f`. -/
def Valid (f : X₁ × X₂ → Y₁ × Y₂) (P : SimultaneousProtocol X₁ X₂ Y₁ Y₂) : Prop :=
  ∀ x₁ x₂, P.out₁ x₁ (P.msg₂ x₂) = (f (x₁, x₂)).1 ∧ P.out₂ x₂ (P.msg₁ x₁) = (f (x₁, x₂)).2

/-- Total number of bits exchanged by a one-round simultaneous protocol. -/
def cost (P : SimultaneousProtocol X₁ X₂ Y₁ Y₂) : ℕ :=
  P.bits₁ + P.bits₂

end SimultaneousProtocol

/-- Minimum total bit cost `S^f_{V₁, V₂}` of a valid one-round simultaneous protocol for `f`. -/
noncomputable def simExchange {X₁ X₂ Y₁ Y₂ : Type*} (f : X₁ × X₂ → Y₁ × Y₂) : ℕ :=
  sInf { c : ℕ | ∃ P : SimultaneousProtocol X₁ X₂ Y₁ Y₂, P.Valid f ∧ P.cost = c }

lemma simExchange_eq_of_bounds {X₁ X₂ Y₁ Y₂ : Type*} {f : X₁ × X₂ → Y₁ × Y₂} {c : ℕ}
    (hub : ∃ P : SimultaneousProtocol X₁ X₂ Y₁ Y₂, P.Valid f ∧ P.cost = c)
    (hlb : ∀ P : SimultaneousProtocol X₁ X₂ Y₁ Y₂, P.Valid f → c ≤ P.cost) :
    simExchange f = c := by
  apply le_antisymm
  · exact Nat.sInf_le hub
  · exact le_csInf ⟨c, hub⟩ (by rintro m ⟨P, hV, rfl⟩; exact hlb P hV)

/-! ## Section 2: Exact Subgrid Lower-Bound Certificate Engine on `Fin 4 × Fin 4` -/

/-- Explicit 4-bit mask representing a subset of `Fin 4` for fast pure-kernel verification. -/
@[ext]
structure Mask4 where
  b0 : Bool
  b1 : Bool
  b2 : Bool
  b3 : Bool
  deriving DecidableEq

namespace Mask4

def empty : Mask4 := ⟨false, false, false, false⟩
def full : Mask4 := ⟨true, true, true, true⟩

def mem (u : Mask4) : Fin 4 → Bool
  | ⟨0, _⟩ => u.b0
  | ⟨1, _⟩ => u.b1
  | ⟨2, _⟩ => u.b2
  | ⟨3, _⟩ => u.b3

def isEmpty (u : Mask4) : Bool := !u.b0 && !u.b1 && !u.b2 && !u.b3

def filter (u : Mask4) (p : Fin 4 → Bool) : Mask4 :=
  ⟨u.b0 && p 0, u.b1 && p 1, u.b2 && p 2, u.b3 && p 3⟩

def isSubmask (u₀ u : Mask4) : Bool :=
  (!u₀.b0 || u.b0) && (!u₀.b1 || u.b1) && (!u₀.b2 || u.b2) && (!u₀.b3 || u.b3)

def sdiff (u u₀ : Mask4) : Mask4 :=
  ⟨u.b0 && !u₀.b0, u.b1 && !u₀.b1, u.b2 && !u₀.b2, u.b3 && !u₀.b3⟩

def toFinset (u : Mask4) : Finset (Fin 4) :=
  Finset.univ.filter (fun i => u.mem i = true)

def toSet (u : Mask4) : Set (Fin 4) :=
  { i : Fin 4 | u.mem i = true }

lemma mem_toFinset (u : Mask4) (i : Fin 4) : i ∈ u.toFinset ↔ u.mem i = true := by
  simp [toFinset]

lemma mem_toSet (u : Mask4) (i : Fin 4) : i ∈ u.toSet ↔ u.mem i = true :=
  Iff.rfl

lemma toFinset_full : full.toFinset = Finset.univ := by
  ext i
  rw [mem_toFinset]
  simp only [Finset.mem_univ, iff_true]
  fin_cases i <;> rfl

lemma toSet_full : full.toSet = Set.univ := by
  ext i
  rw [mem_toSet]
  simp only [Set.mem_univ, iff_true]
  fin_cases i <;> rfl

lemma isEmpty_iff_toFinset_eq_empty (u : Mask4) : u.isEmpty = true ↔ u.toFinset = ∅ := by
  rcases u with ⟨b0, b1, b2, b3⟩
  constructor
  · intro h
    ext i
    simp only [mem_toFinset, Finset.notMem_empty, iff_false]
    fin_cases i <;> cases b0 <;> cases b1 <;> cases b2 <;> cases b3 <;> simp_all [isEmpty, mem]
  · intro h
    have h0 : (0 : Fin 4) ∉ (⟨b0, b1, b2, b3⟩ : Mask4).toFinset := by rw [h]; simp
    have h1 : (1 : Fin 4) ∉ (⟨b0, b1, b2, b3⟩ : Mask4).toFinset := by rw [h]; simp
    have h2 : (2 : Fin 4) ∉ (⟨b0, b1, b2, b3⟩ : Mask4).toFinset := by rw [h]; simp
    have h3 : (3 : Fin 4) ∉ (⟨b0, b1, b2, b3⟩ : Mask4).toFinset := by rw [h]; simp
    simp only [mem_toFinset, mem] at h0 h1 h2 h3
    cases b0 <;> cases b1 <;> cases b2 <;> cases b3 <;> simp_all [isEmpty]

lemma nonempty_iff_not_isEmpty (u : Mask4) : u.toFinset.Nonempty ↔ u.isEmpty = false := by
  rw [Finset.nonempty_iff_ne_empty, Bool.eq_false_iff]
  exact not_congr (isEmpty_iff_toFinset_eq_empty u).symm

lemma toFinset_filter (u : Mask4) (p : Fin 4 → Bool) :
    (u.filter p).toFinset = u.toFinset.filter (fun i => p i = true) := by
  ext i
  simp only [mem_toFinset, Finset.mem_filter]
  fin_cases i <;> simp [filter, mem]

lemma toSet_filter (u : Mask4) (p : Fin 4 → Bool) :
    (u.filter p).toSet = { i | i ∈ u.toSet ∧ p i = true } := by
  ext i
  simp only [mem_toSet, Set.mem_ofPred_eq]
  fin_cases i <;> simp [filter, mem]

lemma filter_not_isSubmask (u : Mask4) (p : Fin 4 → Bool) :
    (u.filter (fun i => !p i)).isSubmask u = true := by
  rcases u with ⟨b0, b1, b2, b3⟩
  have h : ∀ (b c : Bool), (!(b && !c) || b) = true := by decide
  simp only [filter, isSubmask, h, Bool.and_self]

lemma filter_eq_sdiff_filter_not (u : Mask4) (p : Fin 4 → Bool) :
    u.filter p = u.sdiff (u.filter (fun i => !p i)) := by
  rcases u with ⟨b0, b1, b2, b3⟩
  have h : ∀ (b c : Bool), (b && c) = (b && !(b && !c)) := by decide
  ext <;> dsimp only [filter, sdiff] <;> exact h _ _

lemma eq_of_filter_not_isEmpty {u : Mask4} {p : Fin 4 → Bool}
    (h : (u.filter (fun i => !p i)).isEmpty = true) :
    u.filter p = u := by
  rcases u with ⟨b0, b1, b2, b3⟩
  simp only [filter, isEmpty, Bool.and_eq_true, Bool.not_eq_true'] at h
  have aux : ∀ (b c : Bool), (b && !c) = false → (b && c) = b := by decide
  ext <;> dsimp only [filter]
  · exact aux b0 (p 0) h.1.1.1
  · exact aux b1 (p 1) h.1.1.2
  · exact aux b2 (p 2) h.1.2
  · exact aux b3 (p 3) h.2

lemma eq_of_filter_isEmpty {u : Mask4} {p : Fin 4 → Bool}
    (h : (u.filter p).isEmpty = true) :
    u.filter (fun i => !p i) = u := by
  rcases u with ⟨b0, b1, b2, b3⟩
  simp only [filter, isEmpty, Bool.and_eq_true, Bool.not_eq_true'] at h
  have aux : ∀ (b c : Bool), (b && c) = false → (b && !c) = b := by decide
  ext <;> dsimp only [filter]
  · exact aux b0 (p 0) h.1.1.1
  · exact aux b1 (p 1) h.1.1.2
  · exact aux b2 (p 2) h.1.2
  · exact aux b3 (p 3) h.2

/-- Depth-4 decision-tree lookup over `Mask4` (only 4 boolean branches in kernel reduction). -/
def lookup16 {α : Type*}
    (a0 a1 a2 a3 a4 a5 a6 a7 a8 a9 a10 a11 a12 a13 a14 a15 : α) (m : Mask4) : α :=
  if m.b3 then
    if m.b2 then
      if m.b1 then (if m.b0 then a15 else a14) else (if m.b0 then a13 else a12)
    else
      if m.b1 then (if m.b0 then a11 else a10) else (if m.b0 then a9 else a8)
  else
    if m.b2 then
      if m.b1 then (if m.b0 then a7 else a6) else (if m.b0 then a5 else a4)
    else
      if m.b1 then (if m.b0 then a3 else a2) else (if m.b0 then a1 else a0)

/-- Universal quantifier over all 16 masks `Mask4` as a computable `Bool`. -/
def all (P : Mask4 → Bool) : Bool :=
  [false, true].all fun b0 =>
  [false, true].all fun b1 =>
  [false, true].all fun b2 =>
  [false, true].all fun b3 =>
    P ⟨b0, b1, b2, b3⟩

lemma all_iff (P : Mask4 → Bool) : all P = true ↔ ∀ u : Mask4, P u = true := by
  constructor
  · intro h ⟨b0, b1, b2, b3⟩
    simp only [all, List.all_cons, List.all_nil, Bool.and_true, Bool.and_eq_true] at h
    cases b0 <;> cases b1 <;> cases b2 <;> cases b3 <;> tauto
  · intro h
    simp [all, h]

/-- Universal quantifier over `Fin 4` as a computable `Bool`. -/
def allFin4 (P : Fin 4 → Bool) : Bool :=
  P 0 && P 1 && P 2 && P 3

lemma allFin4_iff (P : Fin 4 → Bool) : allFin4 P = true ↔ ∀ i : Fin 4, P i = true := by
  constructor
  · intro h i
    simp only [allFin4, Bool.and_eq_true] at h
    fin_cases i <;> tauto
  · intro h
    simp [allFin4, h]

end Mask4

/-- Local output determination on subgrid `u × v` (`COUNTEREXAMPLE.md` L18–20):
for every `a ∈ u`, `(f(a, b)).1` is independent of `b ∈ v`; and for every `b ∈ v`,
`(f(a, b)).2` is independent of `a ∈ u`. -/
def isMonoRect (f : Fin 4 × Fin 4 → Fin 4 × Fin 4) (u v : Mask4) : Bool :=
  (Mask4.allFin4 fun a =>
    if u.mem a then
      Mask4.allFin4 fun b₁ => Mask4.allFin4 fun b₂ =>
        if v.mem b₁ && v.mem b₂ then decide ((f (a, b₁)).1 = (f (a, b₂)).1) else true
    else true) &&
  (Mask4.allFin4 fun b =>
    if v.mem b then
      Mask4.allFin4 fun a₁ => Mask4.allFin4 fun a₂ =>
        if u.mem a₁ && u.mem a₂ then decide ((f (a₁, b)).2 = (f (a₂, b)).2) else true
    else true)

lemma isMonoRect_of_validOn_leaf {f : Fin 4 × Fin 4 → Fin 4 × Fin 4}
    {out₁ out₂ : Fin 4 → Fin 4} {u v : Mask4}
    (h : (ProtocolTree.leaf out₁ out₂).ValidOn f u.toSet v.toSet) :
    isMonoRect f u v = true := by
  unfold isMonoRect
  rw [Bool.and_eq_true, Mask4.allFin4_iff, Mask4.allFin4_iff]
  constructor
  · intro a
    by_cases ha : u.mem a = true
    · simp only [ha, ↓reduceIte, Mask4.allFin4_iff]
      intro b₁ b₂
      by_cases hb : v.mem b₁ = true ∧ v.mem b₂ = true
      · simp only [hb.1, hb.2, Bool.and_self, ↓reduceIte, decide_eq_true_eq]
        have h1 := congrArg Prod.fst (h a ha b₁ hb.1)
        have h2 := congrArg Prod.fst (h a ha b₂ hb.2)
        exact h1.symm.trans h2
      · have hbf : (v.mem b₁ && v.mem b₂) = false := by
          cases h1 : v.mem b₁ <;> cases h2 : v.mem b₂ <;> simp_all
        simp [hbf]
    · have haf : u.mem a = false := Bool.eq_false_iff.mpr ha
      simp [haf]
  · intro b
    by_cases hb : v.mem b = true
    · simp only [hb, ↓reduceIte, Mask4.allFin4_iff]
      intro a₁ a₂
      by_cases ha : u.mem a₁ = true ∧ u.mem a₂ = true
      · simp only [ha.1, ha.2, Bool.and_self, ↓reduceIte, decide_eq_true_eq]
        have h1 := congrArg Prod.snd (h a₁ ha.1 b hb)
        have h2 := congrArg Prod.snd (h a₂ ha.2 b hb)
        exact h1.symm.trans h2
      · have haf : (u.mem a₁ && u.mem a₂) = false := by
          cases h1 : u.mem a₁ <;> cases h2 : u.mem a₂ <;> simp_all
        simp [haf]
    · have hbf : v.mem b = false := Bool.eq_false_iff.mpr hb
      simp [hbf]

/-- Computable verifier checking that `D` (depth) and `L` (leaves) satisfy the inductive
subgrid DP lower-bound inequalities over all `16 × 16` subrectangles and all nontrivial splits. -/
def certValid (f : Fin 4 × Fin 4 → Fin 4 × Fin 4) (D L : Mask4 → Mask4 → ℕ) : Bool :=
  Mask4.all fun u => Mask4.all fun v =>
    if u.isEmpty || v.isEmpty then
      decide (D u v = 0) && decide (L u v = 0)
    else if isMonoRect f u v then
      decide (D u v = 0) && decide (L u v ≤ 1)
    else
      (Mask4.all fun u₀ =>
        if u₀.isSubmask u && !u₀.isEmpty && !(u.sdiff u₀).isEmpty then
          decide (D u v ≤ 1 + max (D u₀ v) (D (u.sdiff u₀) v)) &&
          decide (L u v ≤ L u₀ v + L (u.sdiff u₀) v)
        else true) &&
      (Mask4.all fun v₀ =>
        if v₀.isSubmask v && !v₀.isEmpty && !(v.sdiff v₀).isEmpty then
          decide (D u v ≤ 1 + max (D u v₀) (D u (v.sdiff v₀))) &&
          decide (L u v ≤ L u v₀ + L u (v.sdiff v₀))
        else true)

private lemma maxBitsOn_send₁_ge_left {bit : Fin 4 → Bool}
    {t₀ t₁ : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4)}
    {u v : Mask4} (hu₀ : (u.filter (fun i => !bit i)).toFinset.Nonempty) (hv : v.toFinset.Nonempty) :
    1 + t₀.maxBitsOn (u.filter (fun i => !bit i)).toFinset v.toFinset ≤
      (ProtocolTree.send₁ bit t₀ t₁).maxBitsOn u.toFinset v.toFinset := by
  have hne : ((u.filter (fun i => !bit i)).toFinset ×ˢ v.toFinset).Nonempty := hu₀.product hv
  obtain ⟨⟨a, b⟩, hab, hsup⟩ := Finset.exists_mem_eq_sup _ hne t₀.bitsOn
  have ha : a ∈ u.toFinset ∧ bit a = false := by
    have hmem := (Finset.mem_product.mp hab).1
    rw [Mask4.toFinset_filter, Finset.mem_filter] at hmem
    exact ⟨hmem.1, by simpa using hmem.2⟩
  have hb : b ∈ v.toFinset := (Finset.mem_product.mp hab).2
  have hle : (ProtocolTree.send₁ bit t₀ t₁).bitsOn (a, b) ≤
      (ProtocolTree.send₁ bit t₀ t₁).maxBitsOn u.toFinset v.toFinset :=
    Finset.le_sup (f := (ProtocolTree.send₁ bit t₀ t₁).bitsOn) (Finset.mem_product.mpr ⟨ha.1, hb⟩)
  rw [show t₀.maxBitsOn (u.filter (fun i => !bit i)).toFinset v.toFinset = t₀.bitsOn (a, b) from hsup]
  simpa only [ProtocolTree.bitsOn, ha.2, Bool.false_eq_true, ↓reduceIte] using hle

private lemma maxBitsOn_send₁_ge_right {bit : Fin 4 → Bool}
    {t₀ t₁ : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4)}
    {u v : Mask4} (hu₁ : (u.filter bit).toFinset.Nonempty) (hv : v.toFinset.Nonempty) :
    1 + t₁.maxBitsOn (u.filter bit).toFinset v.toFinset ≤
      (ProtocolTree.send₁ bit t₀ t₁).maxBitsOn u.toFinset v.toFinset := by
  have hne : ((u.filter bit).toFinset ×ˢ v.toFinset).Nonempty := hu₁.product hv
  obtain ⟨⟨a, b⟩, hab, hsup⟩ := Finset.exists_mem_eq_sup _ hne t₁.bitsOn
  have ha : a ∈ u.toFinset ∧ bit a = true := by
    have hmem := (Finset.mem_product.mp hab).1
    rw [Mask4.toFinset_filter, Finset.mem_filter] at hmem
    exact hmem
  have hb : b ∈ v.toFinset := (Finset.mem_product.mp hab).2
  have hle : (ProtocolTree.send₁ bit t₀ t₁).bitsOn (a, b) ≤
      (ProtocolTree.send₁ bit t₀ t₁).maxBitsOn u.toFinset v.toFinset :=
    Finset.le_sup (f := (ProtocolTree.send₁ bit t₀ t₁).bitsOn) (Finset.mem_product.mpr ⟨ha.1, hb⟩)
  rw [show t₁.maxBitsOn (u.filter bit).toFinset v.toFinset = t₁.bitsOn (a, b) from hsup]
  simpa only [ProtocolTree.bitsOn, ha.2, ↓reduceIte] using hle

private lemma maxBitsOn_send₂_ge_left {bit : Fin 4 → Bool}
    {t₀ t₁ : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4)}
    {u v : Mask4} (hu : u.toFinset.Nonempty) (hv₀ : (v.filter (fun j => !bit j)).toFinset.Nonempty) :
    1 + t₀.maxBitsOn u.toFinset (v.filter (fun j => !bit j)).toFinset ≤
      (ProtocolTree.send₂ bit t₀ t₁).maxBitsOn u.toFinset v.toFinset := by
  have hne : (u.toFinset ×ˢ (v.filter (fun j => !bit j)).toFinset).Nonempty := hu.product hv₀
  obtain ⟨⟨a, b⟩, hab, hsup⟩ := Finset.exists_mem_eq_sup _ hne t₀.bitsOn
  have ha : a ∈ u.toFinset := (Finset.mem_product.mp hab).1
  have hb : b ∈ v.toFinset ∧ bit b = false := by
    have hmem := (Finset.mem_product.mp hab).2
    rw [Mask4.toFinset_filter, Finset.mem_filter] at hmem
    exact ⟨hmem.1, by simpa using hmem.2⟩
  have hle : (ProtocolTree.send₂ bit t₀ t₁).bitsOn (a, b) ≤
      (ProtocolTree.send₂ bit t₀ t₁).maxBitsOn u.toFinset v.toFinset :=
    Finset.le_sup (f := (ProtocolTree.send₂ bit t₀ t₁).bitsOn) (Finset.mem_product.mpr ⟨ha, hb.1⟩)
  rw [show t₀.maxBitsOn u.toFinset (v.filter (fun j => !bit j)).toFinset = t₀.bitsOn (a, b) from hsup]
  simpa only [ProtocolTree.bitsOn, hb.2, Bool.false_eq_true, ↓reduceIte] using hle

private lemma maxBitsOn_send₂_ge_right {bit : Fin 4 → Bool}
    {t₀ t₁ : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4)}
    {u v : Mask4} (hu : u.toFinset.Nonempty) (hv₁ : (v.filter bit).toFinset.Nonempty) :
    1 + t₁.maxBitsOn u.toFinset (v.filter bit).toFinset ≤
      (ProtocolTree.send₂ bit t₀ t₁).maxBitsOn u.toFinset v.toFinset := by
  have hne : (u.toFinset ×ˢ (v.filter bit).toFinset).Nonempty := hu.product hv₁
  obtain ⟨⟨a, b⟩, hab, hsup⟩ := Finset.exists_mem_eq_sup _ hne t₁.bitsOn
  have ha : a ∈ u.toFinset := (Finset.mem_product.mp hab).1
  have hb : b ∈ v.toFinset ∧ bit b = true := by
    have hmem := (Finset.mem_product.mp hab).2
    rw [Mask4.toFinset_filter, Finset.mem_filter] at hmem
    exact hmem
  have hle : (ProtocolTree.send₂ bit t₀ t₁).bitsOn (a, b) ≤
      (ProtocolTree.send₂ bit t₀ t₁).maxBitsOn u.toFinset v.toFinset :=
    Finset.le_sup (f := (ProtocolTree.send₂ bit t₀ t₁).bitsOn) (Finset.mem_product.mpr ⟨ha, hb.1⟩)
  rw [show t₁.maxBitsOn u.toFinset (v.filter bit).toFinset = t₁.bitsOn (a, b) from hsup]
  simpa only [ProtocolTree.bitsOn, hb.2, ↓reduceIte] using hle

private lemma bool_false_of_or_ne_true {a b : Bool} (h : (a || b) ≠ true) :
    a = false ∧ b = false := by
  cases a <;> cases b <;> simp_all

/-- **Soundness of the Subgrid DP Lower-Bound Certificate:**
If `certValid f D L = true`, then for EVERY deterministic protocol tree `T` valid for `f` on
`u × v`, `D u v ≤ T.maxBitsOn u v` and `L u v ≤ T.activeLeavesOn u v`. -/
theorem certValid_sound (f : Fin 4 × Fin 4 → Fin 4 × Fin 4) (D L : Mask4 → Mask4 → ℕ)
    (hcert : certValid f D L = true)
    (T : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4)) :
    ∀ (u v : Mask4), T.ValidOn f u.toSet v.toSet →
      D u v ≤ T.maxBitsOn u.toFinset v.toFinset ∧
      L u v ≤ T.activeLeavesOn u.toFinset v.toFinset := by
  have hcert' : ∀ u v : Mask4,
      (if u.isEmpty || v.isEmpty then
        decide (D u v = 0) && decide (L u v = 0)
      else if isMonoRect f u v then
        decide (D u v = 0) && decide (L u v ≤ 1)
      else
        (Mask4.all fun u₀ =>
          if u₀.isSubmask u && !u₀.isEmpty && !(u.sdiff u₀).isEmpty then
            decide (D u v ≤ 1 + max (D u₀ v) (D (u.sdiff u₀) v)) &&
            decide (L u v ≤ L u₀ v + L (u.sdiff u₀) v)
          else true) &&
        (Mask4.all fun v₀ =>
          if v₀.isSubmask v && !v₀.isEmpty && !(v.sdiff v₀).isEmpty then
            decide (D u v ≤ 1 + max (D u v₀) (D u (v.sdiff v₀))) &&
            decide (L u v ≤ L u v₀ + L u (v.sdiff v₀))
          else true)) = true := by
    intro u v
    exact (Mask4.all_iff _).mp ((Mask4.all_iff _).mp hcert u) v
  induction T with
  | leaf out₁ out₂ =>
    intro u v hV
    have hc := hcert' u v
    by_cases hemp : (u.isEmpty || v.isEmpty) = true
    · simp only [hemp, ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq] at hc
      omega
    · rcases bool_false_of_or_ne_true hemp with ⟨hu_f, hv_f⟩
      have hu_ne : u.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty u).mpr hu_f
      have hv_ne : v.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty v).mpr hv_f
      have hmono : isMonoRect f u v = true := isMonoRect_of_validOn_leaf hV
      split_ifs at hc
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
      simp only [ProtocolTree.activeLeavesOn, hu_ne, hv_ne, and_self, ↓reduceIte]
      omega
  | send₁ bit t₀ t₁ ih₀ ih₁ =>
    intro u v hV
    have hc := hcert' u v
    by_cases hemp : (u.isEmpty || v.isEmpty) = true
    · simp only [hemp, ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq] at hc
      omega
    · rcases bool_false_of_or_ne_true hemp with ⟨hu_f, hv_f⟩
      have hu_ne : u.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty u).mpr hu_f
      have hv_ne : v.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty v).mpr hv_f
      by_cases hmono : isMonoRect f u v = true
      · split_ifs at hc
        simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
        have hpos := (ProtocolTree.send₁ bit t₀ t₁).activeLeavesOn_pos_of_nonempty hu_ne hv_ne
        omega
      · split_ifs at hc
        simp only [Bool.and_eq_true] at hc
        let u₀ := u.filter (fun i => !bit i)
        let u₁ := u.filter bit
        have hV₀ : t₀.ValidOn f u₀.toSet v.toSet := by
          intro a ha b hb
          rw [Mask4.toSet_filter] at ha
          have hba : bit a = false := by simpa using ha.2
          have hrun := hV a ha.1 b hb
          simpa [ProtocolTree.run, hba] using hrun
        have hV₁ : t₁.ValidOn f u₁.toSet v.toSet := by
          intro a ha b hb
          rw [Mask4.toSet_filter] at ha
          have hrun := hV a ha.1 b hb
          simpa [ProtocolTree.run, ha.2] using hrun
        have hih₀ := ih₀ u₀ v hV₀
        have hih₁ := ih₁ u₁ v hV₁
        have hleaf_eq : (ProtocolTree.send₁ bit t₀ t₁).activeLeavesOn u.toFinset v.toFinset =
            t₀.activeLeavesOn u₀.toFinset v.toFinset + t₁.activeLeavesOn u₁.toFinset v.toFinset := by
          simp [ProtocolTree.activeLeavesOn, u₀, u₁, Mask4.toFinset_filter]
        cases h0e : u₀.isEmpty
        · cases h1e : u₁.isEmpty
          · have hu₀_ne : u₀.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty u₀).mpr h0e
            have hu₁_ne : u₁.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty u₁).mpr h1e
            have hmb₀ := maxBitsOn_send₁_ge_left (t₀ := t₀) (t₁ := t₁) hu₀_ne hv_ne
            have hmb₁ := maxBitsOn_send₁_ge_right (t₀ := t₀) (t₁ := t₁) hu₁_ne hv_ne
            change 1 + t₀.maxBitsOn u₀.toFinset v.toFinset ≤ _ at hmb₀
            change 1 + t₁.maxBitsOn u₁.toFinset v.toFinset ≤ _ at hmb₁
            have hsub : u₀.isSubmask u = true := Mask4.filter_not_isSubmask u bit
            have hsdiff : u.sdiff u₀ = u₁ := (Mask4.filter_eq_sdiff_filter_not u bit).symm
            have hcond : (u₀.isSubmask u = true ∧ (!u₀.isEmpty) = true) ∧
                (!(u.sdiff u₀).isEmpty) = true :=
              ⟨⟨hsub, by simp [h0e]⟩, by simp [hsdiff, h1e]⟩
            have hrow := (Mask4.all_iff _).mp hc.1 u₀
            split_ifs at hrow
            simp only [Bool.and_eq_true, decide_eq_true_eq, hsdiff] at hrow
            rw [hleaf_eq]
            exact ⟨by omega, by omega⟩
          · have hu₀_eq : u₀ = u := Mask4.eq_of_filter_isEmpty h1e
            have hu₀_ne : u₀.toFinset.Nonempty := by rw [hu₀_eq]; exact hu_ne
            have hmb₀ := maxBitsOn_send₁_ge_left (t₀ := t₀) (t₁ := t₁) hu₀_ne hv_ne
            change 1 + t₀.maxBitsOn u₀.toFinset v.toFinset ≤ _ at hmb₀
            rw [hu₀_eq] at hih₀ hmb₀ hleaf_eq
            rw [hleaf_eq]
            exact ⟨by omega, by omega⟩
        · have hu₁_eq : u₁ = u := Mask4.eq_of_filter_not_isEmpty h0e
          have hu₁_ne : u₁.toFinset.Nonempty := by rw [hu₁_eq]; exact hu_ne
          have hmb₁ := maxBitsOn_send₁_ge_right (t₀ := t₀) (t₁ := t₁) hu₁_ne hv_ne
          change 1 + t₁.maxBitsOn u₁.toFinset v.toFinset ≤ _ at hmb₁
          rw [hu₁_eq] at hih₁ hmb₁ hleaf_eq
          rw [hleaf_eq]
          exact ⟨by omega, by omega⟩
  | send₂ bit t₀ t₁ ih₀ ih₁ =>
    intro u v hV
    have hc := hcert' u v
    by_cases hemp : (u.isEmpty || v.isEmpty) = true
    · simp only [hemp, ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq] at hc
      omega
    · rcases bool_false_of_or_ne_true hemp with ⟨hu_f, hv_f⟩
      have hu_ne : u.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty u).mpr hu_f
      have hv_ne : v.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty v).mpr hv_f
      by_cases hmono : isMonoRect f u v = true
      · split_ifs at hc
        simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
        have hpos := (ProtocolTree.send₂ bit t₀ t₁).activeLeavesOn_pos_of_nonempty hu_ne hv_ne
        omega
      · split_ifs at hc
        simp only [Bool.and_eq_true] at hc
        let v₀ := v.filter (fun j => !bit j)
        let v₁ := v.filter bit
        have hV₀ : t₀.ValidOn f u.toSet v₀.toSet := by
          intro a ha b hb
          rw [Mask4.toSet_filter] at hb
          have hbb : bit b = false := by simpa using hb.2
          have hrun := hV a ha b hb.1
          simpa [ProtocolTree.run, hbb] using hrun
        have hV₁ : t₁.ValidOn f u.toSet v₁.toSet := by
          intro a ha b hb
          rw [Mask4.toSet_filter] at hb
          have hrun := hV a ha b hb.1
          simpa [ProtocolTree.run, hb.2] using hrun
        have hih₀ := ih₀ u v₀ hV₀
        have hih₁ := ih₁ u v₁ hV₁
        have hleaf_eq : (ProtocolTree.send₂ bit t₀ t₁).activeLeavesOn u.toFinset v.toFinset =
            t₀.activeLeavesOn u.toFinset v₀.toFinset + t₁.activeLeavesOn u.toFinset v₁.toFinset := by
          simp [ProtocolTree.activeLeavesOn, v₀, v₁, Mask4.toFinset_filter]
        cases h0e : v₀.isEmpty
        · cases h1e : v₁.isEmpty
          · have hv₀_ne : v₀.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty v₀).mpr h0e
            have hv₁_ne : v₁.toFinset.Nonempty := (Mask4.nonempty_iff_not_isEmpty v₁).mpr h1e
            have hmb₀ := maxBitsOn_send₂_ge_left (t₀ := t₀) (t₁ := t₁) hu_ne hv₀_ne
            have hmb₁ := maxBitsOn_send₂_ge_right (t₀ := t₀) (t₁ := t₁) hu_ne hv₁_ne
            change 1 + t₀.maxBitsOn u.toFinset v₀.toFinset ≤ _ at hmb₀
            change 1 + t₁.maxBitsOn u.toFinset v₁.toFinset ≤ _ at hmb₁
            have hsub : v₀.isSubmask v = true := Mask4.filter_not_isSubmask v bit
            have hsdiff : v.sdiff v₀ = v₁ := (Mask4.filter_eq_sdiff_filter_not v bit).symm
            have hcond : (v₀.isSubmask v = true ∧ (!v₀.isEmpty) = true) ∧
                (!(v.sdiff v₀).isEmpty) = true :=
              ⟨⟨hsub, by simp [h0e]⟩, by simp [hsdiff, h1e]⟩
            have hcol := (Mask4.all_iff _).mp hc.2 v₀
            split_ifs at hcol
            simp only [Bool.and_eq_true, decide_eq_true_eq, hsdiff] at hcol
            rw [hleaf_eq]
            exact ⟨by omega, by omega⟩
          · have hv₀_eq : v₀ = v := Mask4.eq_of_filter_isEmpty h1e
            have hv₀_ne : v₀.toFinset.Nonempty := by rw [hv₀_eq]; exact hv_ne
            have hmb₀ := maxBitsOn_send₂_ge_left (t₀ := t₀) (t₁ := t₁) hu_ne hv₀_ne
            change 1 + t₀.maxBitsOn u.toFinset v₀.toFinset ≤ _ at hmb₀
            rw [hv₀_eq] at hih₀ hmb₀ hleaf_eq
            rw [hleaf_eq]
            exact ⟨by omega, by omega⟩
        · have hv₁_eq : v₁ = v := Mask4.eq_of_filter_not_isEmpty h0e
          have hv₁_ne : v₁.toFinset.Nonempty := by rw [hv₁_eq]; exact hv_ne
          have hmb₁ := maxBitsOn_send₂_ge_right (t₀ := t₀) (t₁ := t₁) hu_ne hv₁_ne
          change 1 + t₁.maxBitsOn u.toFinset v₁.toFinset ≤ _ at hmb₁
          rw [hv₁_eq] at hih₁ hmb₁ hleaf_eq
          rw [hleaf_eq]
          exact ⟨by omega, by omega⟩

/-! ## Section 3: Explicit Cubic `𝔽₂`-Bijection Separating Interactive Information Exchange -/

/-- Explicit `4 × 4` bijection `f : Fin 4 × Fin 4 → Fin 4 × Fin 4` (`COUNTEREXAMPLE.md` §2 L30–35). -/
def fFun : Fin 4 × Fin 4 → Fin 4 × Fin 4
  | (0, 0) => (2, 1)
  | (0, 1) => (1, 3)
  | (0, 2) => (2, 3)
  | (0, 3) => (2, 2)
  | (1, 0) => (0, 1)
  | (1, 1) => (1, 1)
  | (1, 2) => (1, 0)
  | (1, 3) => (1, 2)
  | (2, 0) => (3, 3)
  | (2, 1) => (0, 0)
  | (2, 2) => (0, 2)
  | (2, 3) => (3, 0)
  | (3, 0) => (0, 3)
  | (3, 1) => (3, 1)
  | (3, 2) => (3, 2)
  | (3, 3) => (2, 0)

/-- Explicit inverse table `f⁻¹ : Fin 4 × Fin 4 → Fin 4 × Fin 4` (`COUNTEREXAMPLE.md` §2.1 L49–54). -/
def fInvFun : Fin 4 × Fin 4 → Fin 4 × Fin 4
  | (0, 0) => (2, 1)
  | (0, 1) => (1, 0)
  | (0, 2) => (2, 2)
  | (0, 3) => (3, 0)
  | (1, 0) => (1, 2)
  | (1, 1) => (1, 1)
  | (1, 2) => (1, 3)
  | (1, 3) => (0, 1)
  | (2, 0) => (3, 3)
  | (2, 1) => (0, 0)
  | (2, 2) => (0, 3)
  | (2, 3) => (0, 2)
  | (3, 0) => (2, 3)
  | (3, 1) => (3, 1)
  | (3, 2) => (3, 2)
  | (3, 3) => (2, 0)

/-- The bijection `fEquiv : Fin 4 × Fin 4 ≃ Fin 4 × Fin 4`. -/
def fEquiv : Fin 4 × Fin 4 ≃ Fin 4 × Fin 4 where
  toFun := fFun
  invFun := fInvFun
  left_inv := by decide
  right_inv := by decide

/-- Bitwise `𝔽₂²` encoding of `Fin 4` (`2 * b₁ + b₀`). -/
def fin4Hi (x : Fin 4) : Bool := decide (2 ≤ x.val)
def fin4Lo (x : Fin 4) : Bool := decide (x.val % 2 = 1)
def ofBits2 (b₁ b₀ : Bool) : Fin 4 :=
  ⟨(if b₁ then 2 else 0) + (if b₀ then 1 else 0), by cases b₁ <;> cases b₀ <;> decide⟩

/-- Explicit cubic `𝔽₂`-polynomial ANF formulas from `COUNTEREXAMPLE.md` L39–42. -/
def fANF (p : Fin 4 × Fin 4) : Fin 4 × Fin 4 :=
  let x1 := fin4Hi p.1
  let x0 := fin4Lo p.1
  let y1 := fin4Hi p.2
  let y0 := fin4Lo p.2
  let z1 := xor true (xor y0 (xor (y1 && y0) (xor x0 (xor (x0 && y0)
    (xor (x0 && y1 && y0) (xor (x1 && y1) (xor (x1 && y1 && y0) (x1 && x0 && y0))))))))
  let z0 := xor y0 (xor (y1 && y0) (xor (x0 && y1) (xor x1
    (xor (x1 && y1) (xor (x1 && y1 && y0) (xor (x1 && x0) (x1 && x0 && y1)))))))
  let u1 := xor y0 (xor y1 (xor (y1 && y0) (xor (x0 && y0) (xor (x0 && y1)
    (xor x1 (xor (x1 && y1) (xor (x1 && y1 && y0) (xor (x1 && x0 && y0) (x1 && x0 && y1)))))))))
  let u0 := xor true (xor (y1 && y0) (xor (x0 && y1) (xor (x0 && y1 && y0)
    (xor (x1 && y0) (xor (x1 && y1) (xor (x1 && x0 && y0) (x1 && x0 && y1)))))))
  (ofBits2 z1 z0, ofBits2 u1 u0)

lemma fANF_eq_fEquiv : ∀ p : Fin 4 × Fin 4, fANF p = fEquiv p := by decide

/-- Bitwise `𝔽₂⁴` addition on `Fin 4 × Fin 4`. -/
def fin4Xor (a b : Fin 4) : Fin 4 :=
  ofBits2 (xor (fin4Hi a) (fin4Hi b)) (xor (fin4Lo a) (fin4Lo b))

def pairXor (p q : Fin 4 × Fin 4) : Fin 4 × Fin 4 :=
  (fin4Xor p.1 q.1, fin4Xor p.2 q.2)

/-- `fEquiv` is non-linear (and in fact non-affine) over `𝔽₂`. -/
lemma fEquiv_not_affine :
    ¬ (∀ p q : Fin 4 × Fin 4,
        pairXor (fEquiv (pairXor p q)) (fEquiv (0, 0)) = pairXor (fEquiv p) (fEquiv q)) := by
  decide

/-- Explicit depth-3, 8-leaf binary protocol tree for `fEquiv` (`COUNTEREXAMPLE.md` §3 L61–77). -/
def protoF : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4) :=
  .send₁ (fun w₁ => decide (w₁ = 0 ∨ w₁ = 1))
    -- Branch w₁ ∈ {2, 3}
    (.send₂ (fun w₂ => decide (w₂ = 0 ∨ w₂ = 3))
      -- w₂ ∈ {1, 2}
      (.send₁ (fun w₁ => decide (w₁ = 2))
        (.leaf (fun _ => 3) (fun w₂ => if w₂ = 1 then 1 else 2))
        (.leaf (fun _ => 0) (fun w₂ => if w₂ = 1 then 0 else 2)))
      -- w₂ ∈ {0, 3}
      (.send₂ (fun w₂ => decide (w₂ = 0))
        (.leaf (fun w₁ => if w₁ = 2 then 3 else 2) (fun _ => 0))
        (.leaf (fun w₁ => if w₁ = 2 then 3 else 0) (fun _ => 3))))
    -- Branch w₁ ∈ {0, 1}
    (.send₁ (fun w₁ => decide (w₁ = 1))
      -- w₁ = 0
      (.send₂ (fun w₂ => decide (w₂ = 1))
        (.leaf (fun _ => 2) (fun w₂ => match w₂ with | 0 => 1 | 2 => 3 | _ => 2))
        (.leaf (fun _ => 1) (fun _ => 3)))
      -- w₁ = 1
      (.send₂ (fun w₂ => decide (w₂ = 0))
        (.leaf (fun _ => 1) (fun w₂ => match w₂ with | 1 => 1 | 2 => 0 | _ => 2))
        (.leaf (fun _ => 0) (fun _ => 1))))

lemma protoF_valid : protoF.Valid fEquiv := by
  unfold ProtocolTree.Valid; decide
lemma protoF_depth : protoF.depth = 3 := rfl
lemma protoF_leaves : protoF.leaves = 8 := rfl
lemma protoF_maxBits : protoF.maxBits = 3 := by decide
lemma protoF_activeLeaves : protoF.activeLeaves = 8 := by decide

/-- Explicit depth-4, 9-leaf binary protocol tree for `fEquiv.symm` (optimal in both depth & leaves). -/
def protoFInv : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4) :=
  .send₁ (fun W₁ => decide (W₁ = 0))
    -- Branch W₁ ∈ {1, 2, 3}
    (.send₁ (fun W₁ => decide (W₁ = 1))
      -- Branch W₁ ∈ {2, 3}
      (.send₁ (fun W₁ => decide (W₁ = 2))
        -- W₁ = 3
        (.send₂ (fun W₂ => decide (W₂ = 0 ∨ W₂ = 3))
          (.leaf (fun _ => 3) (fun W₂ => if W₂ = 1 then 1 else 2))
          (.leaf (fun _ => 2) (fun W₂ => if W₂ = 0 then 3 else 0)))
        -- W₁ = 2
        (.send₂ (fun W₂ => decide (W₂ = 0))
          (.leaf (fun _ => 0) (fun W₂ => match W₂ with | 1 => 0 | 2 => 3 | _ => 2))
          (.leaf (fun _ => 3) (fun _ => 3))))
      -- Branch W₁ = 1
      (.send₂ (fun W₂ => decide (W₂ = 3))
        (.leaf (fun _ => 1) (fun W₂ => match W₂ with | 0 => 2 | 1 => 1 | _ => 3))
        (.leaf (fun _ => 0) (fun _ => 1))))
    -- Branch W₁ = 0
    (.send₂ (fun W₂ => decide (W₂ = 1))
      -- W₂ ∈ {0, 2, 3}
      (.send₂ (fun W₂ => decide (W₂ = 3))
        (.leaf (fun _ => 2) (fun W₂ => if W₂ = 0 then 1 else 2))
        (.leaf (fun _ => 3) (fun _ => 0)))
      -- W₂ = 1
      (.leaf (fun _ => 1) (fun _ => 0)))

lemma protoFInv_valid : protoFInv.Valid fEquiv.symm := by
  unfold ProtocolTree.Valid; decide
lemma protoFInv_depth : protoFInv.depth = 4 := rfl
lemma protoFInv_leaves : protoFInv.leaves = 9 := rfl
lemma protoFInv_maxBits : protoFInv.maxBits = 4 := by decide
lemma protoFInv_activeLeaves : protoFInv.activeLeaves = 9 := by decide

/-- Exact subgrid minimum-depth table for `fEquiv` (`dpDepthF Mask4.full Mask4.full = 3`). -/
def dpDepthF (u v : Mask4) : ℕ :=
  Mask4.lookup16
    (Mask4.lookup16 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 v)
    (Mask4.lookup16 0 0 0 1 0 0 1 1 0 0 1 1 0 0 1 1 v)
    (Mask4.lookup16 0 0 0 1 0 1 0 1 0 1 0 1 0 1 0 1 v)
    (Mask4.lookup16 0 0 1 2 1 2 2 2 0 1 2 2 1 2 2 2 v)
    (Mask4.lookup16 0 0 0 1 0 1 0 1 0 0 1 1 1 1 1 1 v)
    (Mask4.lookup16 0 1 1 2 1 2 2 2 1 1 2 2 2 2 2 2 v)
    (Mask4.lookup16 0 1 1 2 1 2 1 2 1 2 2 2 2 2 2 2 v)
    (Mask4.lookup16 0 1 2 3 2 3 2 3 1 2 3 3 2 3 3 3 v)
    (Mask4.lookup16 0 0 0 1 0 1 0 1 0 1 1 2 1 2 1 2 v)
    (Mask4.lookup16 0 1 1 2 1 2 2 2 1 2 2 3 2 3 2 3 v)
    (Mask4.lookup16 0 1 0 2 1 2 1 2 1 2 2 3 2 3 2 3 v)
    (Mask4.lookup16 0 1 1 2 2 3 2 3 1 2 2 3 2 3 3 3 v)
    (Mask4.lookup16 0 0 1 2 0 1 1 2 0 1 2 2 1 2 2 2 v)
    (Mask4.lookup16 0 1 2 3 1 2 2 3 1 2 3 3 2 3 3 3 v)
    (Mask4.lookup16 0 1 1 2 1 2 2 3 1 2 2 3 2 3 3 3 v)
    (Mask4.lookup16 0 1 2 3 2 3 3 3 1 2 3 3 2 3 3 3 v) u

/-- Exact subgrid minimum-leaf-count table for `fEquiv` (`dpLeavesF Mask4.full Mask4.full = 8`). -/
def dpLeavesF (u v : Mask4) : ℕ :=
  Mask4.lookup16
    (Mask4.lookup16 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 v)
    (Mask4.lookup16 0 1 1 2 1 1 2 2 1 1 2 2 1 1 2 2 v)
    (Mask4.lookup16 0 1 1 2 1 2 1 2 1 2 1 2 1 2 1 2 v)
    (Mask4.lookup16 0 1 2 3 2 3 3 4 1 2 3 4 2 3 3 4 v)
    (Mask4.lookup16 0 1 1 2 1 2 1 2 1 1 2 2 2 2 2 2 v)
    (Mask4.lookup16 0 2 2 4 2 3 3 4 2 2 4 4 3 3 4 4 v)
    (Mask4.lookup16 0 2 2 4 2 4 2 4 2 3 3 4 3 4 3 4 v)
    (Mask4.lookup16 0 2 3 5 3 5 4 6 2 3 5 6 4 5 5 6 v)
    (Mask4.lookup16 0 1 1 2 1 2 1 2 1 2 2 3 2 3 2 3 v)
    (Mask4.lookup16 0 2 2 4 2 3 3 4 2 3 4 5 3 4 4 5 v)
    (Mask4.lookup16 0 2 1 3 2 4 2 4 2 4 3 5 3 5 3 5 v)
    (Mask4.lookup16 0 2 2 4 3 5 4 6 2 4 4 6 4 6 5 7 v)
    (Mask4.lookup16 0 1 2 3 1 2 2 3 1 2 3 4 2 3 3 4 v)
    (Mask4.lookup16 0 2 3 5 2 3 4 5 2 3 5 6 3 4 5 6 v)
    (Mask4.lookup16 0 2 2 4 2 4 3 5 2 4 4 6 3 5 4 6 v)
    (Mask4.lookup16 0 2 3 5 3 5 5 7 2 4 5 7 4 6 6 8 v) u

/-- Exact subgrid minimum-depth table for `fEquiv.symm` (`dpDepthFInv Mask4.full Mask4.full = 4`). -/
def dpDepthFInv (u v : Mask4) : ℕ :=
  Mask4.lookup16
    (Mask4.lookup16 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 v)
    (Mask4.lookup16 0 0 0 1 0 0 1 1 0 1 1 2 1 1 2 2 v)
    (Mask4.lookup16 0 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 v)
    (Mask4.lookup16 0 1 1 2 1 1 2 2 1 2 2 3 2 2 3 3 v)
    (Mask4.lookup16 0 0 0 1 0 1 0 1 0 1 0 1 0 1 0 1 v)
    (Mask4.lookup16 0 1 0 2 1 2 2 2 1 2 2 3 2 2 3 3 v)
    (Mask4.lookup16 0 1 1 2 0 2 1 2 1 2 2 2 2 2 2 2 v)
    (Mask4.lookup16 0 2 1 3 1 2 2 3 2 3 3 3 3 3 3 3 v)
    (Mask4.lookup16 0 0 0 1 0 1 0 1 0 0 1 1 1 1 1 1 v)
    (Mask4.lookup16 0 1 1 2 0 2 2 2 0 2 2 3 1 2 2 3 v)
    (Mask4.lookup16 0 1 0 2 1 2 1 2 1 2 2 2 2 2 2 2 v)
    (Mask4.lookup16 0 2 1 3 1 2 2 3 1 3 2 3 2 3 3 3 v)
    (Mask4.lookup16 0 0 1 2 1 2 1 2 1 2 2 2 2 2 2 2 v)
    (Mask4.lookup16 0 1 1 2 1 2 2 3 1 2 2 3 2 3 3 3 v)
    (Mask4.lookup16 0 1 1 2 1 2 2 3 2 3 3 3 3 3 3 3 v)
    (Mask4.lookup16 0 2 1 3 1 3 2 3 2 3 3 4 3 3 3 4 v) u

/-- Exact subgrid minimum-leaf-count table for `fEquiv.symm` (`dpLeavesFInv Mask4.full Mask4.full = 9`). -/
def dpLeavesFInv (u v : Mask4) : ℕ :=
  Mask4.lookup16
    (Mask4.lookup16 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 v)
    (Mask4.lookup16 0 1 1 2 1 1 2 2 1 2 2 3 2 2 3 3 v)
    (Mask4.lookup16 0 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 v)
    (Mask4.lookup16 0 2 2 3 2 2 3 3 2 4 4 5 4 4 5 5 v)
    (Mask4.lookup16 0 1 1 2 1 2 1 2 1 2 1 2 1 2 1 2 v)
    (Mask4.lookup16 0 2 1 3 2 3 3 4 2 4 3 5 3 4 4 5 v)
    (Mask4.lookup16 0 2 2 3 1 3 2 3 2 4 3 4 3 4 3 4 v)
    (Mask4.lookup16 0 3 2 4 2 4 4 5 3 6 5 7 5 6 6 7 v)
    (Mask4.lookup16 0 1 1 2 1 2 1 2 1 1 2 2 2 2 2 2 v)
    (Mask4.lookup16 0 2 2 4 1 3 3 4 1 3 3 5 2 4 4 5 v)
    (Mask4.lookup16 0 2 1 3 2 3 2 3 2 3 3 4 4 4 4 4 v)
    (Mask4.lookup16 0 3 2 5 2 4 4 5 2 5 4 7 4 6 6 7 v)
    (Mask4.lookup16 0 1 2 3 2 3 2 3 2 3 3 4 3 4 3 4 v)
    (Mask4.lookup16 0 2 2 4 2 4 4 5 2 4 4 6 3 5 5 7 v)
    (Mask4.lookup16 0 2 2 4 2 4 3 4 3 5 4 6 5 6 5 6 v)
    (Mask4.lookup16 0 3 2 5 2 5 4 6 3 6 5 8 5 7 7 9 v) u

lemma certValid_fEquiv : certValid fEquiv dpDepthF dpLeavesF = true := by decide
lemma certValid_fEquiv_symm : certValid fEquiv.symm dpDepthFInv dpLeavesFInv = true := by decide

lemma fEquiv_lower_bounds (T : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4)) (hV : T.Valid fEquiv) :
    3 ≤ T.maxBits ∧ 3 ≤ T.depth ∧ 8 ≤ T.activeLeaves ∧ 8 ≤ T.leaves := by
  have h := certValid_sound fEquiv dpDepthF dpLeavesF certValid_fEquiv T Mask4.full Mask4.full
    (by rw [Mask4.toSet_full, ← ProtocolTree.valid_iff_validOn_univ]; exact hV)
  rw [Mask4.toFinset_full] at h
  change 3 ≤ T.maxBits ∧ 8 ≤ T.activeLeaves at h
  exact ⟨h.1, le_trans h.1 T.maxBits_le_depth, h.2, le_trans h.2 T.activeLeaves_le_leaves⟩

lemma fEquiv_symm_lower_bounds (T : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4))
    (hV : T.Valid fEquiv.symm) :
    4 ≤ T.maxBits ∧ 4 ≤ T.depth ∧ 9 ≤ T.activeLeaves ∧ 9 ≤ T.leaves := by
  have h := certValid_sound fEquiv.symm dpDepthFInv dpLeavesFInv certValid_fEquiv_symm T
    Mask4.full Mask4.full
    (by rw [Mask4.toSet_full, ← ProtocolTree.valid_iff_validOn_univ]; exact hV)
  rw [Mask4.toFinset_full] at h
  change 4 ≤ T.maxBits ∧ 9 ≤ T.activeLeaves at h
  exact ⟨h.1, le_trans h.1 T.maxBits_le_depth, h.2, le_trans h.2 T.activeLeaves_le_leaves⟩

/-- **Main Theorem 1 (Disproof of Mirror-Protocol Information-Exchange Invariance for Non-Linear
Bijections, `arXiv:2611.24099v1` §6 L686–687):**
The explicit non-affine cubic `𝔽₂`-polynomial bijection `fEquiv : Fin 4 × Fin 4 ≃ Fin 4 × Fin 4`
strictly separates interactive information exchange and minimum protocol-tree leaf count from its
mirror inverse `fEquiv.symm`:
- `infoExchange fEquiv = 3` and `minLeaves fEquiv = 8` (witnessed by `protoF` of depth `3` and
  `8` leaves),
- `infoExchange fEquiv.symm = 4` and `minLeaves fEquiv.symm = 9` (every valid protocol tree for
  `fEquiv.symm` exchanges `≥ 4` worst-case bits, has depth `≥ 4`, and has `≥ 9` reachable leaves). -/
theorem bilardi_interactive_mirror_separation :
    (∀ p, fANF p = fEquiv p) ∧
    (¬ ∀ p q, pairXor (fEquiv (pairXor p q)) (fEquiv (0, 0)) = pairXor (fEquiv p) (fEquiv q)) ∧
    infoExchange fEquiv = 3 ∧
    minLeaves fEquiv = 8 ∧
    infoExchange fEquiv.symm = 4 ∧
    minLeaves fEquiv.symm = 9 ∧
    (∃ T : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4),
      T.Valid fEquiv ∧ T.maxBits = 3 ∧ T.depth = 3 ∧ T.activeLeaves = 8 ∧ T.leaves = 8) ∧
    (∀ T : ProtocolTree (Fin 4) (Fin 4) (Fin 4) (Fin 4),
      T.Valid fEquiv.symm → 4 ≤ T.maxBits ∧ 4 ≤ T.depth ∧ 9 ≤ T.activeLeaves ∧ 9 ≤ T.leaves) := by
  refine ⟨fANF_eq_fEquiv, fEquiv_not_affine, ?_, ?_, ?_, ?_, ?_, fEquiv_symm_lower_bounds⟩
  · exact infoExchange_eq_of_bounds ⟨protoF, protoF_valid, protoF_maxBits⟩
      (fun T hV => (fEquiv_lower_bounds T hV).1)
  · exact minLeaves_eq_of_bounds ⟨protoF, protoF_valid, protoF_activeLeaves⟩
      (fun T hV => (fEquiv_lower_bounds T hV).2.2.1)
  · exact infoExchange_eq_of_bounds ⟨protoFInv, protoFInv_valid, protoFInv_maxBits⟩
      (fun T hV => (fEquiv_symm_lower_bounds T hV).1)
  · exact minLeaves_eq_of_bounds ⟨protoFInv, protoFInv_valid, protoFInv_activeLeaves⟩
      (fun T hV => (fEquiv_symm_lower_bounds T hV).2.2.1)
  · exact ⟨protoF, protoF_valid, protoF_maxBits, protoF_depth, protoF_activeLeaves, protoF_leaves⟩

/-! ## Section 4: Infinite Family Separating One-Round Simultaneous Information Exchange (§5) -/

/-- `n`-bit vectors `𝔽₂ⁿ` represented as `Fin n → Bool`. -/
abbrev BitVecN (n : ℕ) := Fin n → Bool

def vecZero (n : ℕ) : BitVecN n := fun _ => false

def vecXor {n : ℕ} (x y : BitVecN n) : BitVecN n := fun i => xor (x i) (y i)

def vecBasis {n : ℕ} (k : Fin n) : BitVecN n := fun i => decide (i = k)

def b2z (b : Bool) : ZMod 2 := if b then 1 else 0

def z2b (z : ZMod 2) : Bool := decide (z = 1)

/-- Inner product `⟨x, y⟩_{𝔽₂}` over `𝔽₂ⁿ`. -/
def dot2 {n : ℕ} (x y : BitVecN n) : Bool :=
  z2b (∑ i : Fin n, b2z (x i) * b2z (y i))

lemma b2z_xor (a b : Bool) : b2z (xor a b) = b2z a + b2z b := by
  cases a <;> cases b <;> decide

lemma b2z_z2b (z : ZMod 2) : b2z (z2b z) = z := by
  fin_cases z <;> rfl

lemma z2b_b2z (b : Bool) : z2b (b2z b) = b := by
  cases b <;> decide

lemma z2b_add (z₁ z₂ : ZMod 2) : z2b (z₁ + z₂) = xor (z2b z₁) (z2b z₂) := by
  fin_cases z₁ <;> fin_cases z₂ <;> rfl

lemma zmod2_add_self (z : ZMod 2) : z + z = 0 := by
  fin_cases z <;> rfl

@[simp] lemma vecXor_zero_left {n : ℕ} (x : BitVecN n) : vecXor (vecZero n) x = x := by
  funext i; simp [vecXor, vecZero]

@[simp] lemma vecXor_zero_right {n : ℕ} (x : BitVecN n) : vecXor x (vecZero n) = x := by
  funext i; simp [vecXor, vecZero]

@[simp] lemma vecXor_self {n : ℕ} (x : BitVecN n) : vecXor x x = vecZero n := by
  funext i; simp [vecXor, vecZero]

lemma vecXor_cancel_right {n : ℕ} (x y : BitVecN n) : vecXor (vecXor x y) y = x := by
  funext i; dsimp only [vecXor]; cases x i <;> cases y i <;> rfl

lemma vecXor_eq_zero_iff {n : ℕ} {x y : BitVecN n} : vecXor x y = vecZero n ↔ x = y := by
  constructor
  · intro h; funext i
    have hi := congrFun h i
    dsimp [vecXor, vecZero] at hi
    cases hx : x i <;> cases hy : y i <;> simp_all
  · rintro rfl; exact vecXor_self x

lemma dot2_zero_left {n : ℕ} (y : BitVecN n) : dot2 (vecZero n) y = false := by
  simp [dot2, vecZero, b2z, z2b]

lemma dot2_xor_left {n : ℕ} (x x' y : BitVecN n) :
    dot2 (vecXor x x') y = xor (dot2 x y) (dot2 x' y) := by
  unfold dot2
  rw [← z2b_add, ← Finset.sum_add_distrib]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  dsimp only [vecXor]
  rw [b2z_xor, add_mul]

lemma dot2_basis_right {n : ℕ} (x : BitVecN n) (k : Fin n) :
    dot2 x (vecBasis k) = x k := by
  unfold dot2
  rw [Finset.sum_eq_single k]
  · simp only [vecBasis, decide_true]
    change z2b (b2z (x k) * 1) = x k
    rw [mul_one, z2b_b2z]
  · intro i _ hi
    simp [vecBasis, hi, b2z]
  · intro hk; exact (hk (Finset.mem_univ k)).elim

lemma b2z_dot2 {n : ℕ} (x y : BitVecN n) :
    b2z (dot2 x y) = ∑ i : Fin n, b2z (x i) * b2z (y i) :=
  b2z_z2b _

private lemma firstOne_nonempty {n : ℕ} {W₂ : BitVecN n} (h : W₂ ≠ vecZero n) :
    (Finset.univ.filter (fun i : Fin n => W₂ i = true)).Nonempty := by
  by_contra hemp
  rw [Finset.not_nonempty_iff_eq_empty] at hemp
  apply h
  funext i
  have hnot : i ∉ Finset.univ.filter (fun i : Fin n => W₂ i = true) := by rw [hemp]; simp
  simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hnot
  exact Bool.eq_false_iff.mpr hnot

/-- Lowest-index nonzero coordinate `j(W₂)` of a nonzero vector `W₂ ∈ 𝔽₂ⁿ \ {0}`
(`COUNTEREXAMPLE.md` §5 L115). -/
def firstOne {n : ℕ} (W₂ : BitVecN n) (h : W₂ ≠ vecZero n) : Fin n :=
  (Finset.univ.filter (fun i : Fin n => W₂ i = true)).min' (firstOne_nonempty h)

lemma firstOne_true {n : ℕ} {W₂ : BitVecN n} (h : W₂ ≠ vecZero n) :
    W₂ (firstOne W₂ h) = true := by
  have hmem := Finset.min'_mem (Finset.univ.filter (fun i : Fin n => W₂ i = true)) (firstOne_nonempty h)
  exact (Finset.mem_filter.mp hmem).2

lemma firstOne_zero_false_of_ne {n : ℕ} (hn : 1 ≤ n) {W₂ : BitVecN n} (h : W₂ ≠ vecZero n)
    (hne : firstOne W₂ h ≠ ⟨0, hn⟩) :
    W₂ ⟨0, hn⟩ = false := by
  cases h0 : W₂ ⟨0, hn⟩
  · rfl
  · exfalso
    have hle : firstOne W₂ h ≤ (⟨0, hn⟩ : Fin n) :=
      Finset.min'_le _ (⟨0, hn⟩ : Fin n) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h0⟩)
    apply hne
    exact Fin.ext (Nat.eq_zero_of_le_zero hle)

/-- Linear bijection inverse `L_{W₂}^{-1}` (`COUNTEREXAMPLE.md` §5 L116–117). -/
def LInv {n : ℕ} (hn : 1 ≤ n) (W₂ y : BitVecN n) : BitVecN n :=
  if h0 : W₂ = vecZero n then y
  else
    let i0 : Fin n := ⟨0, hn⟩
    let j : Fin n := firstOne W₂ h0
    fun i =>
      if i = i0 then dot2 y W₂
      else if i = j then y i0
      else y i

/-- Explicit inverse `L_{W₂}` of `L_{W₂}^{-1}` (`COUNTEREXAMPLE.md` §5 L119). -/
def LFwd {n : ℕ} (hn : 1 ≤ n) (W₂ z : BitVecN n) : BitVecN n :=
  if h0 : W₂ = vecZero n then z
  else
    let i0 : Fin n := ⟨0, hn⟩
    let j : Fin n := firstOne W₂ h0
    if j = i0 then
      fun i => if i = i0 then dot2 z W₂ else z i
    else
      fun i =>
        if i = i0 then z j
        else if i = j then xor (xor (z i0) (z j)) (dot2 z W₂)
        else z i

lemma LInv_zero {n : ℕ} (hn : 1 ≤ n) (W₂ : BitVecN n) :
    LInv hn W₂ (vecZero n) = vecZero n := by
  unfold LInv
  by_cases h0 : W₂ = vecZero n
  · simp [h0]
  · simp only [h0, ↓reduceDIte]
    funext i
    split_ifs <;> simp [dot2_zero_left, vecZero]

lemma LFwd_zero {n : ℕ} (hn : 1 ≤ n) (W₂ : BitVecN n) :
    LFwd hn W₂ (vecZero n) = vecZero n := by
  unfold LFwd
  by_cases h0 : W₂ = vecZero n
  · simp [h0]
  · simp only [h0, ↓reduceDIte]
    by_cases hj : firstOne W₂ h0 = ⟨0, hn⟩
    · simp only [hj, ↓reduceIte]
      funext i; split_ifs <;> simp [dot2_zero_left, vecZero]
    · simp only [hj, ↓reduceIte]
      funext i; split_ifs <;> simp [dot2_zero_left, vecZero]

lemma LInv_first_of_ne_zero {n : ℕ} (hn : 1 ≤ n) {W₂ : BitVecN n} (h0 : W₂ ≠ vecZero n)
    (y : BitVecN n) :
    LInv hn W₂ y ⟨0, hn⟩ = dot2 y W₂ := by
  simp [LInv, h0]

lemma LInv_LFwd {n : ℕ} (hn : 1 ≤ n) (W₂ z : BitVecN n) :
    LInv hn W₂ (LFwd hn W₂ z) = z := by
  unfold LInv LFwd
  by_cases h0 : W₂ = vecZero n
  · simp [h0]
  · simp only [h0, ↓reduceDIte]
    set i0 : Fin n := ⟨0, hn⟩
    set j : Fin n := firstOne W₂ h0
    have hj_true : W₂ j = true := firstOne_true h0
    by_cases hji : j = i0
    · simp only [hji, ↓reduceIte]
      funext i
      by_cases hi : i = i0
      · subst hi
        simp only [↓reduceIte]
        have hsum : b2z (dot2 (fun k => if k = i0 then dot2 z W₂ else z k) W₂) = b2z (z i0) := by
          rw [b2z_dot2, ← Finset.add_sum_erase _ _ (Finset.mem_univ i0)]
          have hi0_true : W₂ i0 = true := hji ▸ hj_true
          have hrest : ∑ k ∈ Finset.univ.erase i0,
                b2z (if k = i0 then dot2 z W₂ else z k) * b2z (W₂ k) =
              ∑ k ∈ Finset.univ.erase i0, b2z (z k) * b2z (W₂ k) := by
            refine Finset.sum_congr rfl fun k hk => ?_
            have hne : k ≠ i0 := (Finset.mem_erase.mp hk).1
            simp [hne]
          rw [hrest]
          simp only [↓reduceIte]
          rw [b2z_dot2, ← Finset.add_sum_erase _ _ (Finset.mem_univ i0)]
          simp only [b2z, hi0_true, ↓reduceIte, mul_one]
          rw [add_assoc, zmod2_add_self, add_zero]
        have := congrArg z2b hsum
        simpa [z2b_b2z] using this
      · simp [hi]
    · simp only [hji, ↓reduceIte]
      have hi0_false : W₂ i0 = false := firstOne_zero_false_of_ne hn h0 hji
      let y : BitVecN n := fun k =>
        if k = i0 then z j
        else if k = j then xor (xor (z i0) (z j)) (dot2 z W₂)
        else z k
      funext i
      by_cases hi : i = i0
      · subst hi
        simp only [↓reduceIte]
        have hsum : b2z (dot2 y W₂) = b2z (z i0) := by
          rw [b2z_dot2, ← Finset.add_sum_erase _ _ (Finset.mem_univ i0)]
          have hj_mem : j ∈ Finset.univ.erase i0 := Finset.mem_erase.mpr ⟨hji, Finset.mem_univ j⟩
          rw [← Finset.add_sum_erase _ _ hj_mem]
          have hrest : ∑ k ∈ (Finset.univ.erase i0).erase j, b2z (y k) * b2z (W₂ k) =
              ∑ k ∈ (Finset.univ.erase i0).erase j, b2z (z k) * b2z (W₂ k) := by
            refine Finset.sum_congr rfl fun k hk => ?_
            have hne_j : k ≠ j := (Finset.mem_erase.mp hk).1
            have hne_i : k ≠ i0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hk).2).1
            simp [y, hne_i, hne_j]
          have hdotz : b2z (dot2 z W₂) =
              b2z (z j) + ∑ k ∈ (Finset.univ.erase i0).erase j, b2z (z k) * b2z (W₂ k) := by
            rw [b2z_dot2, ← Finset.add_sum_erase _ _ (Finset.mem_univ i0),
                ← Finset.add_sum_erase _ _ hj_mem]
            simp [hi0_false, hj_true, b2z]
          have hyj : b2z (y j) = b2z (z i0) + b2z (z j) + b2z (dot2 z W₂) := by
            simp only [y, hji, ↓reduceIte, b2z_xor]
          rw [hrest, hyj, hdotz]
          simp only [hi0_false, hj_true, b2z, Bool.false_eq_true, ↓reduceIte, mul_zero, zero_add,
            mul_one]
          set S := ∑ k ∈ (Finset.univ.erase i0).erase j, b2z (z k) * b2z (W₂ k)
          calc b2z (z i0) + b2z (z j) + (b2z (z j) + S) + S
              = b2z (z i0) + (b2z (z j) + b2z (z j)) + (S + S) := by ring
            _ = b2z (z i0) := by rw [zmod2_add_self, zmod2_add_self, add_zero, add_zero]
        have := congrArg z2b hsum
        simpa only [z2b_b2z] using this
      · by_cases hij : i = j
        · subst hij
          simp [hji]
        · simp [hi, hij]

lemma LFwd_LInv {n : ℕ} (hn : 1 ≤ n) (W₂ y : BitVecN n) :
    LFwd hn W₂ (LInv hn W₂ y) = y := by
  unfold LFwd LInv
  by_cases h0 : W₂ = vecZero n
  · simp [h0]
  · simp only [h0, ↓reduceDIte]
    set i0 : Fin n := ⟨0, hn⟩
    set j : Fin n := firstOne W₂ h0
    have hj_true : W₂ j = true := firstOne_true h0
    by_cases hji : j = i0
    · simp only [hji, ↓reduceIte]
      funext i
      by_cases hi : i = i0
      · subst hi
        simp only [↓reduceIte]
        have hsum : b2z (dot2 (fun k => if k = i0 then dot2 y W₂ else if k = i0 then y i0 else y k) W₂) =
            b2z (y i0) := by
          rw [b2z_dot2, ← Finset.add_sum_erase _ _ (Finset.mem_univ i0)]
          have hi0_true : W₂ i0 = true := hji ▸ hj_true
          have hrest : ∑ k ∈ Finset.univ.erase i0,
                b2z (if k = i0 then dot2 y W₂ else if k = i0 then y i0 else y k) * b2z (W₂ k) =
              ∑ k ∈ Finset.univ.erase i0, b2z (y k) * b2z (W₂ k) := by
            refine Finset.sum_congr rfl fun k hk => ?_
            have hne : k ≠ i0 := (Finset.mem_erase.mp hk).1
            simp [hne]
          rw [hrest]
          simp only [↓reduceIte]
          rw [b2z_dot2, ← Finset.add_sum_erase _ _ (Finset.mem_univ i0)]
          simp only [b2z, hi0_true, ↓reduceIte, mul_one]
          rw [add_assoc, zmod2_add_self, add_zero]
        have := congrArg z2b hsum
        simpa [z2b_b2z] using this
      · simp [hi]
    · simp only [hji, ↓reduceIte]
      have hi0_false : W₂ i0 = false := firstOne_zero_false_of_ne hn h0 hji
      let z : BitVecN n := fun k =>
        if k = i0 then dot2 y W₂
        else if k = j then y i0
        else y k
      funext i
      by_cases hi : i = i0
      · subst hi
        simp
      · by_cases hij : i = j
        · subst hij
          simp only [hji, ↓reduceIte]
          have hsum : b2z (xor (xor (z i0) (z j)) (dot2 z W₂)) = b2z (y j) := by
            have hj_mem : j ∈ Finset.univ.erase i0 := Finset.mem_erase.mpr ⟨hji, Finset.mem_univ j⟩
            have hrest : ∑ k ∈ (Finset.univ.erase i0).erase j, b2z (z k) * b2z (W₂ k) =
                ∑ k ∈ (Finset.univ.erase i0).erase j, b2z (y k) * b2z (W₂ k) := by
              refine Finset.sum_congr rfl fun k hk => ?_
              have hne_j : k ≠ j := (Finset.mem_erase.mp hk).1
              have hne_i : k ≠ i0 := (Finset.mem_erase.mp (Finset.mem_erase.mp hk).2).1
              simp [z, hne_i, hne_j]
            have hdotz : b2z (dot2 z W₂) =
                b2z (y i0) + ∑ k ∈ (Finset.univ.erase i0).erase j, b2z (y k) * b2z (W₂ k) := by
              rw [b2z_dot2, ← Finset.add_sum_erase _ _ (Finset.mem_univ i0),
                  ← Finset.add_sum_erase _ _ hj_mem, hrest]
              simp [z, hji, hi0_false, hj_true, b2z]
            have hdoty : b2z (dot2 y W₂) =
                b2z (y j) + ∑ k ∈ (Finset.univ.erase i0).erase j, b2z (y k) * b2z (W₂ k) := by
              rw [b2z_dot2, ← Finset.add_sum_erase _ _ (Finset.mem_univ i0),
                  ← Finset.add_sum_erase _ _ hj_mem]
              simp [hi0_false, hj_true, b2z]
            rw [b2z_xor, b2z_xor, hdotz]
            have hzi : b2z (z i0) = b2z (dot2 y W₂) := by simp [z]
            have hzj : b2z (z j) = b2z (y i0) := by simp [z, hji]
            rw [hzi, hzj, hdoty]
            set S := ∑ k ∈ (Finset.univ.erase i0).erase j, b2z (y k) * b2z (W₂ k)
            calc b2z (y j) + S + b2z (y i0) + (b2z (y i0) + S)
                = b2z (y j) + (b2z (y i0) + b2z (y i0)) + (S + S) := by ring
              _ = b2z (y j) := by rw [zmod2_add_self, zmod2_add_self, add_zero, add_zero]
          have hres : xor (xor (z i0) (z j)) (dot2 z W₂) = y j := by
            simpa only [z2b_b2z] using congrArg z2b hsum
          simpa only [z, ↓reduceIte, hji] using hres
        · simp [hi, hij]

/-- Explicit forward map `g_n(w₁, w₂) = (W₁, W₂)` (`COUNTEREXAMPLE.md` §5 L122). -/
def gFun {n : ℕ} (hn : 1 ≤ n) (p : BitVecN n × BitVecN n) : BitVecN n × BitVecN n :=
  let i0 : Fin n := ⟨0, hn⟩
  let W₂ := vecXor p.2 (if p.1 i0 then vecBasis i0 else vecZero n)
  let W₁ := vecXor (LFwd hn W₂ p.1) W₂
  (W₁, W₂)

/-- Explicit inverse map `g_n⁻¹(W₁, W₂) = (w₁, w₂)` (`COUNTEREXAMPLE.md` §5 L124). -/
def gInvFun {n : ℕ} (hn : 1 ≤ n) (p : BitVecN n × BitVecN n) : BitVecN n × BitVecN n :=
  let i0 : Fin n := ⟨0, hn⟩
  let w₁ := LInv hn p.2 (vecXor p.1 p.2)
  let w₂ := vecXor p.2 (if w₁ i0 then vecBasis i0 else vecZero n)
  (w₁, w₂)

/-- Explicit bijection `gEquiv n : 𝔽₂ⁿ × 𝔽₂ⁿ ≃ 𝔽₂ⁿ × 𝔽₂ⁿ` for every `n ≥ 2` (in fact `n ≥ 1`). -/
def gEquiv (n : ℕ) (hn : 1 ≤ n) : BitVecN n × BitVecN n ≃ BitVecN n × BitVecN n where
  toFun := gFun hn
  invFun := gInvFun hn
  left_inv := by
    rintro ⟨w₁, w₂⟩
    dsimp only [gFun, gInvFun]
    rw [vecXor_cancel_right, LInv_LFwd, vecXor_cancel_right]
  right_inv := by
    rintro ⟨W₁, W₂⟩
    dsimp only [gFun, gInvFun]
    rw [vecXor_cancel_right, LFwd_LInv, vecXor_cancel_right]

/-- Optimal `(n + 1)`-bit one-round simultaneous protocol for `g_n`. -/
def simProtoG (n : ℕ) (hn : 1 ≤ n) :
    SimultaneousProtocol (BitVecN n) (BitVecN n) (BitVecN n) (BitVecN n) where
  bits₁ := 1
  bits₂ := n
  msg₁ w₁ _ := w₁ ⟨0, hn⟩
  msg₂ w₂ := w₂
  out₁ w₁ w₂ := (gFun hn (w₁, w₂)).1
  out₂ w₂ b := vecXor w₂ (if b ⟨0, Nat.zero_lt_one⟩ then vecBasis ⟨0, hn⟩ else vecZero n)

lemma simProtoG_valid (n : ℕ) (hn : 1 ≤ n) : (simProtoG n hn).Valid (gEquiv n hn) := by
  intro w₁ w₂
  exact ⟨rfl, rfl⟩

/-- Trivial `2n`-bit one-round simultaneous protocol for `g_n⁻¹`. -/
def simProtoGInv (n : ℕ) (hn : 1 ≤ n) :
    SimultaneousProtocol (BitVecN n) (BitVecN n) (BitVecN n) (BitVecN n) where
  bits₁ := n
  bits₂ := n
  msg₁ W₁ := W₁
  msg₂ W₂ := W₂
  out₁ W₁ W₂ := (gInvFun hn (W₁, W₂)).1
  out₂ W₂ W₁ := (gInvFun hn (W₁, W₂)).2

lemma simProtoGInv_valid (n : ℕ) (hn : 1 ≤ n) : (simProtoGInv n hn).Valid (gEquiv n hn).symm := by
  intro W₁ W₂
  exact ⟨rfl, rfl⟩

lemma card_bitVecN_le_of_inj {n b : ℕ} {f : BitVecN n → (Fin b → Bool)} (hf : Function.Injective f) :
    n ≤ b := by
  have hcard := Fintype.card_le_of_injective f hf
  simp only [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at hcard
  exact (Nat.pow_le_pow_iff_right (by omega : 1 < 2)).mp hcard

lemma gEquiv_sim_lower_bound (n : ℕ) (hn : 1 ≤ n)
    (P : SimultaneousProtocol (BitVecN n) (BitVecN n) (BitVecN n) (BitVecN n))
    (hV : P.Valid (gEquiv n hn)) :
    n + 1 ≤ P.cost := by
  let i0 : Fin n := ⟨0, hn⟩
  have hb₁ : 1 ≤ P.bits₁ := by
    by_contra hlt
    have h0 : P.bits₁ = 0 := by omega
    have hmsg_eq : P.msg₁ (vecZero n) = P.msg₁ (vecBasis i0) := by
      funext k; exact (Nat.not_lt_zero k.val (h0 ▸ k.isLt)).elim
    have h1 := (hV (vecZero n) (vecZero n)).2
    have h2 := (hV (vecBasis i0) (vecZero n)).2
    rw [hmsg_eq] at h1
    have hW2_eq : (gEquiv n hn (vecZero n, vecZero n)).2 = (gEquiv n hn (vecBasis i0, vecZero n)).2 :=
      h1.symm.trans h2
    have hi0 := congrFun hW2_eq i0
    simp [gEquiv, gFun, vecZero, vecBasis, i0] at hi0
  have hb₂ : n ≤ P.bits₂ := by
    apply card_bitVecN_le_of_inj (f := P.msg₂)
    intro w₂ w₂' hmsg
    have h1 := (hV (vecZero n) w₂).1
    have h2 := (hV (vecZero n) w₂').1
    rw [hmsg] at h1
    have hW1_eq : (gEquiv n hn (vecZero n, w₂)).1 = (gEquiv n hn (vecZero n, w₂')).1 :=
      h1.symm.trans h2
    simpa [gEquiv, gFun, vecZero, LFwd_zero] using hW1_eq
  unfold SimultaneousProtocol.cost
  omega

lemma gEquiv_symm_sim_lower_bound (n : ℕ) (hn : 1 ≤ n)
    (P : SimultaneousProtocol (BitVecN n) (BitVecN n) (BitVecN n) (BitVecN n))
    (hV : P.Valid (gEquiv n hn).symm) :
    2 * n ≤ P.cost := by
  let i0 : Fin n := ⟨0, hn⟩
  have hb₁ : n ≤ P.bits₁ := by
    apply card_bitVecN_le_of_inj (f := P.msg₁)
    intro W₁ W₁' hmsg
    by_contra hne
    have hex : ∃ k : Fin n, W₁ k ≠ W₁' k := by
      by_contra hall
      push Not at hall
      exact hne (funext hall)
    rcases hex with ⟨k, hk⟩
    let W₂ : BitVecN n := vecBasis k
    have hW₂_ne : W₂ ≠ vecZero n := by
      intro heq
      have := congrFun heq k
      simp [W₂, vecBasis, vecZero] at this
    have h1 := (hV W₁ W₂).2
    have h2 := (hV W₁' W₂).2
    rw [hmsg] at h1
    have hw2_eq : ((gEquiv n hn).symm (W₁, W₂)).2 = ((gEquiv n hn).symm (W₁', W₂)).2 :=
      h1.symm.trans h2
    have hdiff : dot2 (vecXor W₁ W₂) W₂ ≠ dot2 (vecXor W₁' W₂) W₂ := by
      rw [dot2_xor_left, dot2_xor_left]
      dsimp only [W₂]
      rw [dot2_basis_right W₁ k, dot2_basis_right W₁' k]
      cases h1k : W₁ k <;> cases h2k : W₁' k <;> cases hd : dot2 (vecBasis k) (vecBasis k) <;>
        simp_all
    have hi0 := congrFun hw2_eq i0
    simp only [gEquiv, Equiv.coe_fn_symm_mk, gInvFun, vecXor,
      LInv_first_of_ne_zero hn hW₂_ne] at hi0
    cases hb1 : dot2 (vecXor W₁ W₂) W₂ <;> cases hb2 : dot2 (vecXor W₁' W₂) W₂
    · exact hdiff (hb1.trans hb2.symm)
    · rw [hb1, hb2] at hi0; simp [vecBasis, vecZero, i0] at hi0
    · rw [hb1, hb2] at hi0; simp [vecBasis, vecZero, i0] at hi0
    · exact hdiff (hb1.trans hb2.symm)
  have hb₂ : n ≤ P.bits₂ := by
    apply card_bitVecN_le_of_inj (f := P.msg₂)
    intro W₂ W₂' hmsg
    by_contra hne
    have h1 := (hV W₂ W₂).1
    have h2 := (hV W₂ W₂').1
    rw [hmsg] at h1
    have hw1_eq : ((gEquiv n hn).symm (W₂, W₂)).1 = ((gEquiv n hn).symm (W₂, W₂')).1 :=
      h1.symm.trans h2
    simp only [gEquiv, Equiv.coe_fn_symm_mk, gInvFun, vecXor_self, LInv_zero] at hw1_eq
    have happ := congrArg (LFwd hn W₂') hw1_eq
    rw [LFwd_zero, LFwd_LInv] at happ
    exact hne (vecXor_eq_zero_iff.mp happ.symm)
  unfold SimultaneousProtocol.cost
  omega

/-- **Main Theorem 2 (Unbounded Mirror-Protocol Gap for One-Round Simultaneous Protocols,
`COUNTEREXAMPLE.md` §5; contrasting with Proposition 2 of `arXiv:2611.24099v1` §2.2):**
For every `n ≥ 2`, the explicit bijection `gEquiv n : 𝔽₂ⁿ × 𝔽₂ⁿ ≃ 𝔽₂ⁿ × 𝔽₂ⁿ` has exact one-round
simultaneous information exchange `S(g_n) = n + 1`, whereas its mirror inverse has
`S(g_n⁻¹) = 2 * n`, yielding an unbounded `(n - 1)`-bit separation. -/
theorem bilardi_simultaneous_separation (n : ℕ) (hn : 2 ≤ n) :
    simExchange (gEquiv n (by omega)) = n + 1 ∧
    simExchange (gEquiv n (by omega)).symm = 2 * n ∧
    simExchange (gEquiv n (by omega)) + (n - 1) = simExchange (gEquiv n (by omega)).symm := by
  have hn1 : 1 ≤ n := by omega
  have hfwd : simExchange (gEquiv n hn1) = n + 1 :=
    simExchange_eq_of_bounds
      ⟨simProtoG n hn1, simProtoG_valid n hn1, by simp [simProtoG, SimultaneousProtocol.cost]; omega⟩
      (gEquiv_sim_lower_bound n hn1)
  have hinv : simExchange (gEquiv n hn1).symm = 2 * n :=
    simExchange_eq_of_bounds
      ⟨simProtoGInv n hn1, simProtoGInv_valid n hn1,
        by simp [simProtoGInv, SimultaneousProtocol.cost]; omega⟩
      (gEquiv_symm_sim_lower_bound n hn1)
  exact ⟨hfwd, hinv, by omega⟩

end OpenMath.Bilardi261124099NonlinearMirror

#print axioms OpenMath.Bilardi261124099NonlinearMirror.certValid_sound
#print axioms OpenMath.Bilardi261124099NonlinearMirror.bilardi_interactive_mirror_separation
#print axioms OpenMath.Bilardi261124099NonlinearMirror.bilardi_simultaneous_separation
