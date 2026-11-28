import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

/-!
# Depth-Three Gate Lower Bounds and Exact Dimension Threshold for $k$-OV

Complete, self-contained formalization of
`targets/chukhin-2611.06231-ov-const-depth/PROOF.md`, completely settling the **$h = 3$ case** of
**Question 9.2** (`\label{ques:fixed-k-greater-depth}`, `sections/open_problems.tex` L21–26) of
Nikolai Chukhin, *"Exhaustive Search Is Hard to Beat in Constant Depth for Hyperclique and
Orthogonal Vectors"*, `arXiv:2611.06231v1` / `ECCC TR26-342` (2026-11-04).

All circuit definitions follow Section 3 (`sections/preliminaries.tex` L8–31) verbatim: concrete
finite directed acyclic graphs (`DeMorganCircuit V`) of unbounded fan-in `AND`/`OR` gates with
literal and constant inputs, exact path-length depth, exact non-input gate size `G(C) = C.numGates`,
projections (`IsProjection`), and De Morgan duality (`DeMorganCircuit.dual`).

## Main Theorems

1. **Lemma 1 (`lemma1_cnf_minterms`):** Every (not necessarily monotone) CNF formula over a finite
   variable set `V` in which every clause has at most `w` distinct positive variables has at most
   `w ^ s` minterms of size `s`.
2. **Lemma 2 (`lemma2_htable_sigma3_lb`):** Every depth-$\le 3$ top-`OR` De Morgan circuit `C`
   computing `Htable a b t` (`a, b ≥ 1, t ≥ 2, 1 ≤ w ≤ b`) satisfies
   `min (t ^ (w + 1)) ⌈(b / w)^a⌉ + 1 ≤ C.numGates`.
3. **Lemma 3 (`lemma3_sigma3_projection`):** For all `k ≥ 2, n ≥ 1, t ≥ 1, d ≥ k * t`,
   `Htable k n t ≤_proj k-OV_{n, d}`.
4. **Lemma 4 (`lemma4_pi3_projection`):** For all `k ≥ 2, a ≥ 1, t ≥ 1, n ≥ a * t, d ≥ k(1 + ⌈log₂ a⌉)`,
   `¬ Htable a k t ≤_proj k-OV_{n, d}`.
5. **Theorem 1 (`theorem1_part1_sigma3`, `theorem1_part2_pi3`, `theorem1_part3_all_depth3`,
   `theorem1_question_9_2_h3`):**
   - Part 1 ($\Sigma_3$): For `d ≥ 2k`, `t = min(n, ⌊d/k⌋) ≥ 2`, `w = ⌊(k log₂ n) / log₂ t⌋ ≤ n`,
     every depth-$\le 3$ top-`OR` circuit computing `kOV k n d` satisfies `(n / w)^k < G(C)`.
   - Part 2 ($\Pi_3$): With `a = k ⌈k log₂ n⌉` and `d₀ = k(1 + ⌈log₂ a⌉)`, for `n ≥ 2a` and
     `d ≥ d₀`, every depth-$\le 3$ top-`AND` circuit computing `kOV k n d` satisfies
     `⌊n / a⌋^k < G(C)`.
   - Part 3 (All depth-$\le 3$ circuits, settling $h = 3$ of Question 9.2): For `n ≥ 2a` and
     `d ≥ d₀`, every depth-$\le 3$ De Morgan circuit computing `kOV k n d` satisfies
     `⌊n / a⌋^k < G(C)`. Consequently, for every `k ≥ 2`, `ε > 0`, and `c > 0`, there exists `N₀`
     such that for all `n ≥ N₀` and `d ≥ ⌈c log₂ n⌉`, every depth-$\le 3$ De Morgan circuit
     computing `kOV k n d` has `G(C) > n^{k - ε}` gates.
6. **Theorem 2 (`theorem2_pi3_upper_bound`, `theorem2_sigma4_upper_bound`):**
   Explicit depth-$\le 3$ top-`AND` circuit `pi3Circuit k n d` with
   `G(C_Π₃) ≤ 1 + k^{k^d} + k n (2^d - d - 1)` and explicit depth-$\le 4$ top-`OR` circuit
   `sigma4Circuit k n d` with `G(C_4) ≤ 1 + k^d + k(2^d - 1) + k n (2^d - d - 1)`, both proved
   exact equal to `kOV k n d` for all `k ≥ 2, n ≥ 1, d ≥ 1`.
-/

namespace OpenMath.Chukhin261106231OvConstDepth

/-! ## Section 1: Concrete Boolean Functions `kOV` and `Htable` -/

/-- The `k`-Orthogonal Vectors function `k-OV_{n, d}` (`sections/preliminaries.tex` L8–10):
returns `true` iff there exists a tuple `(j_1, ..., j_k) ∈ [n]^k` such that at every coordinate
`q ∈ [d]`, the coordinatewise product `∏_{i=1}^k A_i[j_i][q]` is `0` (i.e., some `A_i[j_i][q] = false`). -/
def kOV (k n d : ℕ) (A : Fin k → Fin n → Fin d → Bool) : Bool :=
  decide (∃ j : Fin k → Fin n, ∀ q : Fin d, ∃ i : Fin k, A i (j i) q = false)

/-- Input variable index type for `k-OV_{n, d}` (`k * n * d` Boolean variables). -/
abbrev kOVVar (k n d : ℕ) := Fin k × Fin n × Fin d

/-- Flat-input form of `kOV` for circuits over `kOVVar k n d`. -/
def kOVFlat (k n d : ℕ) (x : kOVVar k n d → Bool) : Bool :=
  kOV k n d (fun i j q => x (i, j, q))

lemma kOV_eq_true_iff (k n d : ℕ) (A : Fin k → Fin n → Fin d → Bool) :
    kOV k n d A = true ↔ ∃ j : Fin k → Fin n, ∀ q : Fin d, ∃ i : Fin k, A i (j i) q = false := by
  simp [kOV]

/-- The table function `H_{a, b, t}` (`PROOF.md` §1 L28):
`H_{a, b, t}(x) = ⋀_{u ∈ [a]} ⋁_{j ∈ [b]} ⋀_{r ∈ [t]} x_{u, j, r}`. -/
def Htable (a b t : ℕ) (x : Fin a → Fin b → Fin t → Bool) : Bool :=
  decide (∀ u : Fin a, ∃ j : Fin b, ∀ r : Fin t, x u j r = true)

/-- Input variable index type for `H_{a, b, t}` (`a * b * t` Boolean variables). -/
abbrev HVar (a b t : ℕ) := Fin a × Fin b × Fin t

/-- Flat-input form of `Htable` for circuits over `HVar a b t`. -/
def HtableFlat (a b t : ℕ) (x : HVar a b t → Bool) : Bool :=
  Htable a b t (fun u j r => x (u, j, r))

lemma Htable_eq_true_iff (a b t : ℕ) (x : Fin a → Fin b → Fin t → Bool) :
    Htable a b t x = true ↔ ∀ u : Fin a, ∃ j : Fin b, ∀ r : Fin t, x u j r = true := by
  simp [Htable]

/-! ## Section 2: Concrete Finite DAG Model of Depth-$h$ De Morgan Circuits -/

/-- Gate operation in a De Morgan circuit: unbounded fan-in `AND` or `OR`. -/
inductive GateKind : Type
  | and
  | or
  deriving DecidableEq, Repr

/-- Opposite gate kind for De Morgan duality. -/
def GateKind.flip : GateKind → GateKind
  | .and => .or
  | .or => .and

/-- A wire feeding a gate or acting as the circuit's output: constant, literal, or gate output. -/
inductive Wire (V : Type*) (m : ℕ) : Type _
  | const (b : Bool)
  | lit (v : V) (pos : Bool)
  | gate (g : Fin m)
  deriving DecidableEq

/-- A single non-input gate node in a De Morgan circuit DAG. -/
structure GateNode (V : Type*) (m : ℕ) : Type _ where
  kind : GateKind
  inputs : List (Wire V m)

/-- A concrete finite DAG De Morgan circuit over variable set `V` (`sections/preliminaries.tex` L17–20).
Every finite DAG admits a topological numbering `0, ..., numGates - 1` of its non-input gates so that
every gate-to-gate wire points from a strictly smaller index `g' < g`.
The gate size `G(C)` is `C.numGates`. -/
structure DeMorganCircuit (V : Type*) : Type _ where
  numGates : ℕ
  gates : Fin numGates → GateNode V numGates
  out : Wire V numGates
  acyclic : ∀ (g : Fin numGates) (w : Wire V numGates),
    w ∈ (gates g).inputs → ∀ g' : Fin numGates, w = Wire.gate g' → g'.val < g.val

namespace DeMorganCircuit

/-- Evaluate a wire given an assignment `x` and gate values `val`. -/
def evalWireAux {V : Type*} {m : ℕ} (x : V → Bool) (val : Fin m → Bool) : Wire V m → Bool
  | .const b => b
  | .lit v pos => if pos then x v else !(x v)
  | .gate g => val g

/-- Single synchronous evaluation step for gate `g` given gate values `val`. -/
def evalGateStep {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) (val : Fin C.numGates → Bool)
    (g : Fin C.numGates) : Bool :=
  match (C.gates g).kind with
  | .and => (C.gates g).inputs.all (evalWireAux x val)
  | .or => (C.gates g).inputs.any (evalWireAux x val)

/-- Iterated gate evaluation for `fuel` steps (exact for all gates `g` with `g.val < fuel`). -/
def evalGatesFuel {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) : ℕ → Fin C.numGates → Bool
  | 0 => fun _ => false
  | fuel + 1 => evalGateStep C x (evalGatesFuel C x fuel)

/-- Exact Boolean value computed at every gate of `C` on input `x`. -/
def evalGates {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) : Fin C.numGates → Bool :=
  evalGatesFuel C x C.numGates

/-- Exact Boolean value computed at any wire of `C` on input `x`. -/
def evalWire {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) (w : Wire V C.numGates) : Bool :=
  evalWireAux x (evalGates C x) w

/-- Boolean function computed by the circuit `C`. -/
def eval {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) : Bool :=
  evalWire C x C.out

lemma evalGatesFuel_eq {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) :
    ∀ (k : ℕ) (g : Fin C.numGates) (fuel : ℕ), g.val < k → g.val < fuel →
      evalGatesFuel C x fuel g = evalGatesFuel C x (g.val + 1) g := by
  intro k
  induction k with
  | zero => intro g _ h; omega
  | succ k ih =>
    intro g fuel hgk hgf
    obtain ⟨f', rfl⟩ : ∃ f', fuel = f' + 1 := ⟨fuel - 1, by omega⟩
    simp only [evalGatesFuel, evalGateStep]
    have hwire : ∀ w ∈ (C.gates g).inputs,
        evalWireAux x (evalGatesFuel C x f') w = evalWireAux x (evalGatesFuel C x g.val) w := by
      intro w hw
      cases w with
      | const b => rfl
      | lit v pos => rfl
      | gate g' =>
        have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
        have h1 := ih g' f' (by omega) (by omega)
        have h2 := ih g' g.val (by omega) (by omega)
        simp only [evalWireAux, h1, h2]
    cases (C.gates g).kind
    · refine Bool.eq_iff_iff.mpr ?_
      simp only [List.all_eq_true]
      exact ⟨fun hp w hw => by rw [← hwire w hw]; exact hp w hw,
             fun hq w hw => by rw [hwire w hw]; exact hq w hw⟩
    · refine Bool.eq_iff_iff.mpr ?_
      simp only [List.any_eq_true]
      exact ⟨fun ⟨w, hw, hp⟩ => ⟨w, hw, by rw [← hwire w hw]; exact hp⟩,
             fun ⟨w, hw, hq⟩ => ⟨w, hw, by rw [hwire w hw]; exact hq⟩⟩

/-- Exact fixpoint unfolding of `evalGates`. -/
lemma evalGates_eq {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) (g : Fin C.numGates) :
    evalGates C x g = evalGateStep C x (evalGates C x) g := by
  unfold evalGates
  rw [evalGatesFuel_eq C x C.numGates g C.numGates g.isLt g.isLt]
  simp only [evalGatesFuel, evalGateStep]
  have hwire : ∀ w ∈ (C.gates g).inputs,
      evalWireAux x (evalGatesFuel C x g.val) w = evalWireAux x (evalGatesFuel C x C.numGates) w := by
    intro w hw
    cases w with
    | const b => rfl
    | lit v pos => rfl
    | gate g' =>
      have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
      have h1 := evalGatesFuel_eq C x C.numGates g' g.val g'.isLt hlt
      have h2 := evalGatesFuel_eq C x C.numGates g' C.numGates g'.isLt g'.isLt
      simp only [evalWireAux, h1, h2]
  cases (C.gates g).kind
  · refine Bool.eq_iff_iff.mpr ?_
    simp only [List.all_eq_true]
    exact ⟨fun hp w hw => by rw [← hwire w hw]; exact hp w hw,
           fun hq w hw => by rw [hwire w hw]; exact hq w hw⟩
  · refine Bool.eq_iff_iff.mpr ?_
    simp only [List.any_eq_true]
    exact ⟨fun ⟨w, hw, hp⟩ => ⟨w, hw, by rw [← hwire w hw]; exact hp⟩,
           fun ⟨w, hw, hq⟩ => ⟨w, hw, by rw [hwire w hw]; exact hq⟩⟩

lemma evalGates_and_iff {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) (g : Fin C.numGates)
    (hk : (C.gates g).kind = .and) :
    evalGates C x g = true ↔ ∀ w ∈ (C.gates g).inputs, evalWire C x w = true := by
  rw [evalGates_eq, evalGateStep, hk]
  simp only [List.all_eq_true, evalWire]

lemma evalGates_or_iff {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) (g : Fin C.numGates)
    (hk : (C.gates g).kind = .or) :
    evalGates C x g = true ↔ ∃ w ∈ (C.gates g).inputs, evalWire C x w = true := by
  rw [evalGates_eq, evalGateStep, hk]
  simp only [List.any_eq_true, evalWire]

/-- Maximum of a list of natural numbers (0 on empty list). -/
def listMax : List ℕ → ℕ
  | [] => 0
  | a :: l => max a (listMax l)

lemma le_listMax {l : List ℕ} {a : ℕ} (ha : a ∈ l) : a ≤ listMax l := by
  induction l with
  | nil => cases ha
  | cons x xs ih =>
    simp only [List.mem_cons] at ha
    rcases ha with rfl | hxs
    · exact le_max_left _ _
    · exact le_trans (ih hxs) (le_max_right _ _)

lemma listMax_le {l : List ℕ} {b : ℕ} (h : ∀ a ∈ l, a ≤ b) : listMax l ≤ b := by
  induction l with
  | nil => simp [listMax]
  | cons x xs ih =>
    simp only [listMax]
    exact max_le (h x (List.mem_cons_self ..)) (ih fun a ha => h a (List.mem_cons_of_mem _ ha))

lemma listMax_map_congr {α : Type*} {l : List α} {f g : α → ℕ} (h : ∀ a ∈ l, f a = g a) :
    listMax (l.map f) = listMax (l.map g) := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons, listMax, h x (List.mem_cons_self ..),
      ih fun a ha => h a (List.mem_cons_of_mem _ ha)]

/-- Wire depth given gate depths `d`. -/
def wireDepthAux {V : Type*} {m : ℕ} (d : Fin m → ℕ) : Wire V m → ℕ
  | .const _ => 0
  | .lit _ _ => 0
  | .gate g => d g

/-- Gate depth step: `1 + max_{w ∈ inputs} wireDepth w`. -/
def gateDepthStep {V : Type*} (C : DeMorganCircuit V) (d : Fin C.numGates → ℕ)
    (g : Fin C.numGates) : ℕ :=
  1 + listMax ((C.gates g).inputs.map (wireDepthAux d))

/-- Fuel-based exact gate depth computation. -/
def gateDepthFuel {V : Type*} (C : DeMorganCircuit V) : ℕ → Fin C.numGates → ℕ
  | 0 => fun _ => 0
  | fuel + 1 => gateDepthStep C (gateDepthFuel C fuel)

/-- Depth of gate `g`: exact maximum number of gates on any path from an input to `g`. -/
def gateDepth {V : Type*} (C : DeMorganCircuit V) : Fin C.numGates → ℕ :=
  gateDepthFuel C C.numGates

/-- Depth of wire `w`. -/
def wireDepth {V : Type*} (C : DeMorganCircuit V) (w : Wire V C.numGates) : ℕ :=
  wireDepthAux (gateDepth C) w

/-- Depth of circuit `C`: maximum number of gates on any input-to-output path. -/
def depth {V : Type*} (C : DeMorganCircuit V) : ℕ :=
  wireDepth C C.out

lemma gateDepthFuel_eq {V : Type*} (C : DeMorganCircuit V) :
    ∀ (k : ℕ) (g : Fin C.numGates) (fuel : ℕ), g.val < k → g.val < fuel →
      gateDepthFuel C fuel g = gateDepthFuel C (g.val + 1) g := by
  intro k
  induction k with
  | zero => intro g _ h; omega
  | succ k ih =>
    intro g fuel hgk hgf
    obtain ⟨f', rfl⟩ : ∃ f', fuel = f' + 1 := ⟨fuel - 1, by omega⟩
    simp only [gateDepthFuel, gateDepthStep]
    congr 1
    refine listMax_map_congr fun w hw => ?_
    cases w with
    | const _ => rfl
    | lit _ _ => rfl
    | gate g' =>
      have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
      have h1 := ih g' f' (by omega) (by omega)
      have h2 := ih g' g.val (by omega) (by omega)
      simp only [wireDepthAux, h1, h2]

lemma gateDepth_eq {V : Type*} (C : DeMorganCircuit V) (g : Fin C.numGates) :
    gateDepth C g = 1 + listMax ((C.gates g).inputs.map (wireDepth C)) := by
  unfold gateDepth
  rw [gateDepthFuel_eq C C.numGates g C.numGates g.isLt g.isLt]
  simp only [gateDepthFuel, gateDepthStep]
  congr 1
  refine listMax_map_congr fun w hw => ?_
  cases w with
  | const _ => rfl
  | lit _ _ => rfl
  | gate g' =>
    have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
    have h1 := gateDepthFuel_eq C C.numGates g' g.val g'.isLt hlt
    have h2 := gateDepthFuel_eq C C.numGates g' C.numGates g'.isLt g'.isLt
    simp only [wireDepth, wireDepthAux, gateDepth, h1, h2]

lemma gateDepth_pos {V : Type*} (C : DeMorganCircuit V) (g : Fin C.numGates) :
    1 ≤ gateDepth C g := by
  rw [gateDepth_eq]; omega

lemma wireDepth_lt_gateDepth {V : Type*} (C : DeMorganCircuit V) {g : Fin C.numGates}
    {w : Wire V C.numGates} (hw : w ∈ (C.gates g).inputs) :
    wireDepth C w < gateDepth C g := by
  rw [gateDepth_eq]
  have hle : wireDepth C w ≤ listMax ((C.gates g).inputs.map (wireDepth C)) :=
    le_listMax (List.mem_map_of_mem hw)
  omega

/-- Predicate asserting that `C`'s output is a gate of kind `k` (e.g., `.or` for $\Sigma_h$, `.and` for $\Pi_h$). -/
def hasTopKind {V : Type*} (C : DeMorganCircuit V) (k : GateKind) : Prop :=
  ∃ g : Fin C.numGates, C.out = Wire.gate g ∧ (C.gates g).kind = k

/-! ### De Morgan Duality (`sections/preliminaries.tex` L31) -/

def dualWire {V : Type*} {m : ℕ} : Wire V m → Wire V m
  | .const b => .const (!b)
  | .lit v pos => .lit v (!pos)
  | .gate g => .gate g

/-- De Morgan dual circuit: swaps `AND`/`OR` gates and negates all input literals and constants,
computing `¬ C(x)` with the exact same `numGates`, `depth`, and opposite top gate kind. -/
def dual {V : Type*} (C : DeMorganCircuit V) : DeMorganCircuit V where
  numGates := C.numGates
  gates g := ⟨(C.gates g).kind.flip, (C.gates g).inputs.map dualWire⟩
  out := dualWire C.out
  acyclic g w hw g' hwg' := by
    rcases List.mem_map.mp hw with ⟨w₀, hw₀, rfl⟩
    cases w₀ with
    | const _ => cases hwg'
    | lit _ _ => cases hwg'
    | gate g₀ =>
      dsimp only [dualWire] at hwg'
      injection hwg' with h; subst h
      exact C.acyclic g (Wire.gate g₀) hw₀ g₀ rfl

lemma dual_numGates {V : Type*} (C : DeMorganCircuit V) : C.dual.numGates = C.numGates := rfl

lemma dual_gateDepth {V : Type*} (C : DeMorganCircuit V) (g : Fin C.numGates) :
    C.dual.gateDepth g = C.gateDepth g := by
  have haux : ∀ (k : ℕ) (g : Fin C.numGates), g.val < k → C.dual.gateDepth g = C.gateDepth g := by
    intro k
    induction k with
    | zero => intro g h; omega
    | succ k ih =>
      intro g hgk
      calc C.dual.gateDepth g
          = 1 + listMax ((C.dual.gates g).inputs.map C.dual.wireDepth) := gateDepth_eq C.dual g
        _ = 1 + listMax ((C.gates g).inputs.map C.wireDepth) := by
            congr 1
            dsimp only [dual]
            rw [List.map_map]
            refine listMax_map_congr fun w hw => ?_
            cases w with
            | const _ => rfl
            | lit _ _ => rfl
            | gate g' =>
              have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
              exact ih g' (by omega)
        _ = C.gateDepth g := (gateDepth_eq C g).symm
  exact haux C.numGates g g.isLt

lemma dual_depth {V : Type*} (C : DeMorganCircuit V) : C.dual.depth = C.depth := by
  unfold depth wireDepth
  change wireDepthAux C.dual.gateDepth (dualWire C.out) = wireDepthAux C.gateDepth C.out
  cases h : C.out with
  | const _ => rfl
  | lit _ _ => rfl
  | gate g => exact dual_gateDepth C g

lemma dual_hasTopKind {V : Type*} (C : DeMorganCircuit V) {k : GateKind}
    (h : C.hasTopKind k) : C.dual.hasTopKind k.flip := by
  rcases h with ⟨g, hout, hkind⟩
  exact ⟨g, by simp [dual, hout, dualWire], by simp [dual, hkind]⟩

lemma dual_eval {V : Type*} (C : DeMorganCircuit V) (x : V → Bool) :
    C.dual.eval x = !(C.eval x) := by
  have hgates : ∀ (k : ℕ) (g : Fin C.numGates), g.val < k →
      C.dual.evalGates x g = !(C.evalGates x g) := by
    intro k
    induction k with
    | zero => intro g h; omega
    | succ k ih =>
      intro g hgk
      have hwire : ∀ w ∈ (C.gates g).inputs,
          C.dual.evalWire x (dualWire w) = !(C.evalWire x w) := by
        intro w hw
        cases w with
        | const b => rfl
        | lit v pos => cases pos <;> simp [dualWire, evalWire, evalWireAux]
        | gate g' =>
          have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
          exact ih g' (by omega)
      cases hk : (C.gates g).kind
      · have hkd : (C.dual.gates g).kind = .or := by simp [dual, hk, GateKind.flip]
        have h1 : C.dual.evalGates x g = true ↔
            ∃ w ∈ (C.gates g).inputs.map dualWire, C.dual.evalWire x w = true :=
          evalGates_or_iff C.dual x g hkd
        have h2 : (!C.evalGates x g) = true ↔
            ¬ ∀ w ∈ (C.gates g).inputs, C.evalWire x w = true := by
          rw [Bool.not_eq_true', Bool.eq_false_iff]
          exact not_congr (evalGates_and_iff C x g hk)
        refine Bool.eq_iff_iff.mpr (h1.trans (Iff.trans ?_ h2.symm))
        simp only [List.mem_map, not_forall]
        constructor
        · rintro ⟨w', ⟨w, hw, rfl⟩, htrue⟩
          refine ⟨w, hw, ?_⟩
          have hw' : C.dual.evalWire x (dualWire w) = !(C.evalWire x w) := hwire w hw
          intro hct
          rw [hct] at hw'
          have : true = false := htrue.symm.trans hw'
          cases this
        · rintro ⟨w, hw, hne⟩
          refine ⟨dualWire w, ⟨w, hw, rfl⟩, ?_⟩
          have hw' : C.dual.evalWire x (dualWire w) = !(C.evalWire x w) := hwire w hw
          have hf : C.evalWire x w = false := Bool.eq_false_iff.mpr hne
          rw [hf] at hw'
          exact hw'
      · have hkd : (C.dual.gates g).kind = .and := by simp [dual, hk, GateKind.flip]
        have h1 : C.dual.evalGates x g = true ↔
            ∀ w ∈ (C.gates g).inputs.map dualWire, C.dual.evalWire x w = true :=
          evalGates_and_iff C.dual x g hkd
        have h2 : (!C.evalGates x g) = true ↔
            ¬ ∃ w ∈ (C.gates g).inputs, C.evalWire x w = true := by
          rw [Bool.not_eq_true', Bool.eq_false_iff]
          exact not_congr (evalGates_or_iff C x g hk)
        refine Bool.eq_iff_iff.mpr (h1.trans (Iff.trans ?_ h2.symm))
        simp only [List.mem_map, not_exists]
        constructor
        · rintro hall w ⟨hw, htrue⟩
          have hd : C.dual.evalWire x (dualWire w) = true := hall (dualWire w) ⟨w, hw, rfl⟩
          have hw' : C.dual.evalWire x (dualWire w) = !(C.evalWire x w) := hwire w hw
          rw [htrue] at hw'
          have : true = false := hd.symm.trans hw'
          cases this
        · rintro hno w' ⟨w, hw, rfl⟩
          have hw' : C.dual.evalWire x (dualWire w) = !(C.evalWire x w) := hwire w hw
          have hf : C.evalWire x w = false := Bool.eq_false_iff.mpr (fun ht => hno w ⟨hw, ht⟩)
          rw [hf] at hw'
          exact hw'
  unfold eval evalWire
  change evalWireAux x (C.dual.evalGates x) (dualWire C.out) = !(evalWireAux x (C.evalGates x) C.out)
  cases hout : C.out with
  | const b => rfl
  | lit v pos => cases pos <;> simp [dualWire, evalWireAux]
  | gate g => exact hgates C.numGates g g.isLt

/-! ### Projections and Projection Substitution (`sections/preliminaries.tex` L29–30) -/

end DeMorganCircuit

/-- An atomic projection target: a constant or a literal of `V₁`. -/
inductive ProjAtom (V₁ : Type*) : Type _
  | const (b : Bool)
  | lit (v : V₁) (pos : Bool)

/-- A projection map `ρ : {0,1}^{V₁} → {0,1}^{V₂}` mapping every coordinate of `V₂` to a literal
of `V₁` or a constant (`sections/preliminaries.tex` L29). -/
abbrev Projection (V₁ V₂ : Type*) := V₂ → ProjAtom V₁

def evalProjAtom {V₁ : Type*} (x : V₁ → Bool) : ProjAtom V₁ → Bool
  | .const b => b
  | .lit v pos => if pos then x v else !(x v)

def evalProj {V₁ V₂ : Type*} (ρ : Projection V₁ V₂) (x : V₁ → Bool) : V₂ → Bool :=
  fun v₂ => evalProjAtom x (ρ v₂)

/-- `f ≤_proj g`: there exists a projection `ρ` such that `f(x) = g(ρ(x))` for all `x`. -/
def IsProjection {V₁ V₂ : Type*} (f : (V₁ → Bool) → Bool) (g : (V₂ → Bool) → Bool) : Prop :=
  ∃ ρ : Projection V₁ V₂, ∀ x : V₁ → Bool, f x = g (evalProj ρ x)

namespace DeMorganCircuit

def substWire {V₁ V₂ : Type*} {m : ℕ} (ρ : Projection V₁ V₂) : Wire V₂ m → Wire V₁ m
  | .const b => .const b
  | .gate g => .gate g
  | .lit v₂ pos =>
    match ρ v₂ with
    | .const b => .const (if pos then b else !b)
    | .lit v₁ p₁ => .lit v₁ (if pos then p₁ else !p₁)

/-- Substitute a projection `ρ` into a De Morgan circuit `C`, preserving `numGates`, `depth`,
and output gate kind (`sections/preliminaries.tex` L30). -/
def substProj {V₁ V₂ : Type*} (C : DeMorganCircuit V₂) (ρ : Projection V₁ V₂) :
    DeMorganCircuit V₁ where
  numGates := C.numGates
  gates g := ⟨(C.gates g).kind, (C.gates g).inputs.map (substWire ρ)⟩
  out := substWire ρ C.out
  acyclic g w hw g' hwg' := by
    rcases List.mem_map.mp hw with ⟨w₀, hw₀, rfl⟩
    cases w₀ with
    | const _ => cases hwg'
    | lit v₂ pos =>
      dsimp only [substWire] at hwg'
      cases hr : ρ v₂ <;> simp only [hr] at hwg' <;> cases hwg'
    | gate g₀ =>
      dsimp only [substWire] at hwg'
      injection hwg' with h; subst h
      exact C.acyclic g (Wire.gate g₀) hw₀ g₀ rfl

lemma substProj_numGates {V₁ V₂ : Type*} (C : DeMorganCircuit V₂) (ρ : Projection V₁ V₂) :
    (C.substProj ρ).numGates = C.numGates := rfl

lemma substProj_gateDepth {V₁ V₂ : Type*} (C : DeMorganCircuit V₂) (ρ : Projection V₁ V₂)
    (g : Fin C.numGates) : (C.substProj ρ).gateDepth g = C.gateDepth g := by
  have haux : ∀ (k : ℕ) (g : Fin C.numGates), g.val < k →
      (C.substProj ρ).gateDepth g = C.gateDepth g := by
    intro k
    induction k with
    | zero => intro g h; omega
    | succ k ih =>
      intro g hgk
      calc (C.substProj ρ).gateDepth g
          = 1 + listMax (((C.substProj ρ).gates g).inputs.map (C.substProj ρ).wireDepth) :=
              gateDepth_eq (C.substProj ρ) g
        _ = 1 + listMax ((C.gates g).inputs.map C.wireDepth) := by
            congr 1
            dsimp only [substProj]
            rw [List.map_map]
            refine listMax_map_congr fun w hw => ?_
            cases w with
            | const _ => rfl
            | lit v₂ pos =>
              dsimp only [Function.comp_apply, substWire]
              cases ρ v₂ <;> rfl
            | gate g' =>
              have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
              exact ih g' (by omega)
        _ = C.gateDepth g := (gateDepth_eq C g).symm
  exact haux C.numGates g g.isLt

lemma substProj_depth {V₁ V₂ : Type*} (C : DeMorganCircuit V₂) (ρ : Projection V₁ V₂) :
    (C.substProj ρ).depth = C.depth := by
  unfold depth wireDepth
  change wireDepthAux (C.substProj ρ).gateDepth (substWire ρ C.out) = wireDepthAux C.gateDepth C.out
  cases h : C.out with
  | const _ => rfl
  | lit v₂ pos =>
    dsimp only [substWire]
    cases ρ v₂ <;> rfl
  | gate g => exact substProj_gateDepth C ρ g

lemma substProj_hasTopKind {V₁ V₂ : Type*} (C : DeMorganCircuit V₂) (ρ : Projection V₁ V₂)
    {k : GateKind} (h : C.hasTopKind k) : (C.substProj ρ).hasTopKind k := by
  rcases h with ⟨g, hout, hkind⟩
  exact ⟨g, by simp [substProj, hout, substWire], by simp [substProj, hkind]⟩

lemma substProj_eval {V₁ V₂ : Type*} (C : DeMorganCircuit V₂) (ρ : Projection V₁ V₂)
    (x : V₁ → Bool) : (C.substProj ρ).eval x = C.eval (evalProj ρ x) := by
  have hlit : ∀ (v₂ : V₂) (pos : Bool),
      (C.substProj ρ).evalWire x (substWire ρ (Wire.lit v₂ pos)) =
        C.evalWire (evalProj ρ x) (Wire.lit v₂ pos) := by
    intro v₂ pos
    dsimp only [substWire, evalWire, evalWireAux, evalProj]
    cases hr : ρ v₂ with
    | const b => cases pos <;> simp [evalProjAtom]
    | lit v₁ p₁ => cases pos <;> cases p₁ <;> simp [evalProjAtom]
  have hgates : ∀ (k : ℕ) (g : Fin C.numGates), g.val < k →
      (C.substProj ρ).evalGates x g = C.evalGates (evalProj ρ x) g := by
    intro k
    induction k with
    | zero => intro g h; omega
    | succ k ih =>
      intro g hgk
      have hwire : ∀ w ∈ (C.gates g).inputs,
          (C.substProj ρ).evalWire x (substWire ρ w) = C.evalWire (evalProj ρ x) w := by
        intro w hw
        cases w with
        | const b => rfl
        | lit v₂ pos => exact hlit v₂ pos
        | gate g' =>
          have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
          exact ih g' (by omega)
      cases hk : (C.gates g).kind
      · have h1 : (C.substProj ρ).evalGates x g = true ↔
            ∀ w ∈ (C.gates g).inputs.map (substWire ρ), (C.substProj ρ).evalWire x w = true :=
          evalGates_and_iff (C.substProj ρ) x g (by simp [substProj, hk])
        have h2 : C.evalGates (evalProj ρ x) g = true ↔
            ∀ w ∈ (C.gates g).inputs, C.evalWire (evalProj ρ x) w = true :=
          evalGates_and_iff C (evalProj ρ x) g hk
        refine Bool.eq_iff_iff.mpr (h1.trans (Iff.trans ?_ h2.symm))
        simp only [List.mem_map]
        constructor
        · intro hall w hw
          exact (hwire w hw).symm.trans (hall (substWire ρ w) ⟨w, hw, rfl⟩)
        · rintro hall w' ⟨w, hw, rfl⟩
          exact (hwire w hw).trans (hall w hw)
      · have h1 : (C.substProj ρ).evalGates x g = true ↔
            ∃ w ∈ (C.gates g).inputs.map (substWire ρ), (C.substProj ρ).evalWire x w = true :=
          evalGates_or_iff (C.substProj ρ) x g (by simp [substProj, hk])
        have h2 : C.evalGates (evalProj ρ x) g = true ↔
            ∃ w ∈ (C.gates g).inputs, C.evalWire (evalProj ρ x) w = true :=
          evalGates_or_iff C (evalProj ρ x) g hk
        refine Bool.eq_iff_iff.mpr (h1.trans (Iff.trans ?_ h2.symm))
        simp only [List.mem_map]
        constructor
        · rintro ⟨w', ⟨w, hw, rfl⟩, htrue⟩
          exact ⟨w, hw, (hwire w hw).symm.trans htrue⟩
        · rintro ⟨w, hw, htrue⟩
          exact ⟨substWire ρ w, ⟨w, hw, rfl⟩, (hwire w hw).trans htrue⟩
  unfold eval
  change (C.substProj ρ).evalWire x (substWire ρ C.out) = C.evalWire (evalProj ρ x) C.out
  cases hout : C.out with
  | const b => rfl
  | lit v₂ pos => exact hlit v₂ pos
  | gate g => exact hgates C.numGates g g.isLt

end DeMorganCircuit

/-! ## Section 3: Lemma 1 — Counting Minterms of a Non-Monotone CNF -/

section Lemma1

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Indicator Boolean assignment `1_U : V → Bool` (`PROOF.md` L67). -/
def indicator (U : Finset V) : V → Bool :=
  fun v => decide (v ∈ U)

/-- A minterm `U ⊆ V` of a Boolean function `f : (V → Bool) → Bool` (`PROOF.md` L67):
`f(1_U) = 1` and `f(1_W) = 0` for every proper subset `W ⊂ U`. -/
def IsMinterm (f : (V → Bool) → Bool) (U : Finset V) : Prop :=
  f (indicator U) = true ∧ ∀ W : Finset V, W ⊂ U → f (indicator W) = false

instance (f : (V → Bool) → Bool) (U : Finset V) : Decidable (IsMinterm f U) := by
  unfold IsMinterm; infer_instance

/-- A clause over `V` is a list of `(variable, polarity)` literals. -/
abbrev Clause (V : Type*) := List (V × Bool)

/-- A CNF formula over `V` is a list of clauses. -/
abbrev CNF (V : Type*) := List (Clause V)

def evalClause (c : Clause V) (x : V → Bool) : Bool :=
  c.any (fun l => if l.2 then x l.1 else !(x l.1))

def evalCNF (F : CNF V) (x : V → Bool) : Bool :=
  F.all (fun c => evalClause c x)

/-- Distinct variables occurring positively in clause `c`. -/
def posVars (c : Clause V) : Finset V :=
  (c.filter (fun l => l.2 = true)).toFinset.image Prod.fst

omit [Fintype V] in
lemma mem_posVars_iff (c : Clause V) (v : V) :
    v ∈ posVars c ↔ (v, true) ∈ c := by
  simp only [posVars, Finset.mem_image, List.mem_toFinset, List.mem_filter, Prod.exists,
    decide_eq_true_eq]
  constructor
  · rintro ⟨a, b, ⟨hmem, hb⟩, rfl⟩
    subst hb; exact hmem
  · intro hmem
    exact ⟨v, true, ⟨hmem, rfl⟩, rfl⟩

/-- **Lemma 1 (Counting Minterms of a CNF, `PROOF.md` L69–77):**
Let `F` be a CNF formula over finite `V` in which every clause contains at most `w` distinct
positive literals. Then for every `s : ℕ`, `F` has at most `w ^ s` minterms of size `s`. -/
theorem lemma1_cnf_minterms (F : CNF V) (w s : ℕ)
    (hw : ∀ c ∈ F, (posVars c).card ≤ w) :
    (Finset.univ.filter (fun U : Finset V => U.card = s ∧ IsMinterm (evalCNF F) U)).card ≤ w ^ s := by
  classical
  have hdown : ∀ (d : ℕ) (W : Finset V), W.card + d = s →
      (Finset.univ.filter (fun U : Finset V => U.card = s ∧ W ⊆ U ∧ IsMinterm (evalCNF F) U)).card ≤
        w ^ d := by
    intro d
    induction d with
    | zero =>
      intro W hW
      have hsub : Finset.univ.filter
          (fun U : Finset V => U.card = s ∧ W ⊆ U ∧ IsMinterm (evalCNF F) U) ⊆ {W} := by
        intro U hU
        simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hU
        rw [Finset.mem_singleton]
        exact (Finset.eq_of_subset_of_card_le hU.2.1 (by omega)).symm
      calc _ ≤ ({W} : Finset (Finset V)).card := Finset.card_le_card hsub
        _ = 1 := Finset.card_singleton W
        _ = w ^ 0 := rfl
    | succ d ih =>
      intro W hW
      let S := Finset.univ.filter
        (fun U : Finset V => U.card = s ∧ W ⊆ U ∧ IsMinterm (evalCNF F) U)
      by_cases hne : S.Nonempty
      · rcases hne with ⟨U₀, hU₀⟩
        simp only [S, Finset.mem_filter, Finset.mem_univ, true_and] at hU₀
        have hss : W ⊂ U₀ := Finset.ssubset_iff_subset_ne.mpr
          ⟨hU₀.2.1, fun eq => by rw [eq] at hW; omega⟩
        have hFW : evalCNF F (indicator W) = false := hU₀.2.2.2 W hss
        have hcl : ∃ c ∈ F, evalClause c (indicator W) = false := by
          unfold evalCNF at hFW
          rw [List.all_eq_false] at hFW
          rcases hFW with ⟨c, hcF, hcf⟩
          exact ⟨c, hcF, Bool.eq_false_iff.mpr hcf⟩
        rcases hcl with ⟨c, hcF, hcW⟩
        -- Every positive literal of `c` lies outside `W`, and every negative literal lies inside `W`
        have hpos_notMem : ∀ v ∈ posVars c, v ∉ W := by
          intro v hv hvW
          have hmem : (v, true) ∈ c := (mem_posVars_iff c v).mp hv
          have ht : evalClause c (indicator W) = true := by
            unfold evalClause
            rw [List.any_eq_true]
            exact ⟨(v, true), hmem, by simp [indicator, hvW]⟩
          rw [hcW] at ht; cases ht
        have hneg_mem : ∀ v : V, (v, false) ∈ c → v ∈ W := by
          intro v hmem
          by_contra hvW
          have ht : evalClause c (indicator W) = true := by
            unfold evalClause
            rw [List.any_eq_true]
            exact ⟨(v, false), hmem, by simp [indicator, hvW]⟩
          rw [hcW] at ht; cases ht
        -- Every `U ∈ S` must contain at least one `v ∈ posVars c`
        have hcover : S ⊆ (posVars c).biUnion (fun v =>
            Finset.univ.filter (fun U : Finset V =>
              U.card = s ∧ insert v W ⊆ U ∧ IsMinterm (evalCNF F) U)) := by
          intro U hU
          simp only [S, Finset.mem_filter, Finset.mem_univ, true_and] at hU
          have hcU : evalClause c (indicator U) = true := by
            have hFU := hU.2.2.1
            unfold evalCNF at hFU
            rw [List.all_eq_true] at hFU
            exact hFU c hcF
          unfold evalClause at hcU
          rw [List.any_eq_true] at hcU
          rcases hcU with ⟨⟨v, pos⟩, hmem, hsat⟩
          cases pos
          · exfalso
            have hvW : v ∈ W := hneg_mem v hmem
            have hvU : v ∈ U := hU.2.1 hvW
            simp [indicator, hvU] at hsat
          · simp only [↓reduceIte, indicator, decide_eq_true_eq] at hsat
            rw [Finset.mem_biUnion]
            refine ⟨v, (mem_posVars_iff c v).mpr hmem, ?_⟩
            simp only [Finset.mem_filter, Finset.mem_univ, true_and]
            exact ⟨hU.1, Finset.insert_subset_iff.mpr ⟨hsat, hU.2.1⟩, hU.2.2⟩
        calc S.card
            ≤ ((posVars c).biUnion (fun v =>
                Finset.univ.filter (fun U : Finset V =>
                  U.card = s ∧ insert v W ⊆ U ∧ IsMinterm (evalCNF F) U))).card :=
              Finset.card_le_card hcover
          _ ≤ ∑ v ∈ posVars c, (Finset.univ.filter (fun U : Finset V =>
                U.card = s ∧ insert v W ⊆ U ∧ IsMinterm (evalCNF F) U)).card :=
              Finset.card_biUnion_le
          _ ≤ ∑ _v ∈ posVars c, w ^ d := by
              refine Finset.sum_le_sum fun v hv => ih (insert v W) ?_
              rw [Finset.card_insert_of_notMem (hpos_notMem v hv)]
              omega
          _ = (posVars c).card * w ^ d := by simp
          _ ≤ w * w ^ d := Nat.mul_le_mul_right _ (hw c hcF)
          _ = w ^ (d + 1) := by rw [pow_succ']
      · rw [Finset.not_nonempty_iff_eq_empty] at hne
        change S.card ≤ w ^ (d + 1)
        rw [hne]; simp
  have h0 := hdown s ∅ (by simp)
  simpa using h0

end Lemma1

/-! ## Section 4: Lemma 2 — Tight Top-`OR` Gate Lower Bound for $H_{a, b, t}$ -/

section Lemma2

/-- Flattened non-`OR` wire inputs reachable from gate `g` along `OR`-gate paths (`PROOF.md` L85). -/
def collectOrFuel {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) :
    ℕ → Fin C.numGates → Finset (Wire V C.numGates)
  | 0, _ => ∅
  | fuel + 1, g =>
    (C.gates g).inputs.toFinset.biUnion fun w =>
      match w with
      | .gate g' =>
        if (C.gates g').kind = .or then collectOrFuel C fuel g' else {Wire.gate g'}
      | _ => {w}

def collectOrInputs {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) (g : Fin C.numGates) :
    Finset (Wire V C.numGates) :=
  collectOrFuel C C.numGates g

lemma collectOrFuel_eq {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) :
    ∀ (k : ℕ) (g : Fin C.numGates) (fuel : ℕ), g.val < k → g.val < fuel →
      collectOrFuel C fuel g = collectOrFuel C (g.val + 1) g := by
  intro k
  induction k with
  | zero => intro g _ h; omega
  | succ k ih =>
    intro g fuel hgk hgf
    obtain ⟨f', rfl⟩ : ∃ f', fuel = f' + 1 := ⟨fuel - 1, by omega⟩
    simp only [collectOrFuel]
    refine Finset.biUnion_congr rfl fun w hw => ?_
    rw [List.mem_toFinset] at hw
    cases w with
    | const _ => rfl
    | lit _ _ => rfl
    | gate g' =>
      have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
      dsimp only
      split_ifs
      · rw [ih g' f' (by omega) (by omega), ih g' g.val (by omega) (by omega)]
      · rfl

lemma collectOrInputs_eq {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) (g : Fin C.numGates) :
    collectOrInputs C g =
      (C.gates g).inputs.toFinset.biUnion fun w =>
        match w with
        | .gate g' => if (C.gates g').kind = .or then collectOrInputs C g' else {Wire.gate g'}
        | _ => {w} := by
  unfold collectOrInputs
  rw [collectOrFuel_eq C C.numGates g C.numGates g.isLt g.isLt]
  simp only [collectOrFuel]
  refine Finset.biUnion_congr rfl fun w hw => ?_
  rw [List.mem_toFinset] at hw
  cases w with
  | const _ => rfl
  | lit _ _ => rfl
  | gate g' =>
    have hlt : g'.val < g.val := C.acyclic g (Wire.gate g') hw g' rfl
    dsimp only
    split_ifs
    · rw [collectOrFuel_eq C C.numGates g' g.val g'.isLt hlt,
          collectOrFuel_eq C C.numGates g' C.numGates g'.isLt g'.isLt]
    · rfl

lemma collectOrInputs_props {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) :
    ∀ (k : ℕ) (g : Fin C.numGates), g.val < k → (C.gates g).kind = .or →
      (∀ x, C.evalGates x g = true ↔ ∃ w ∈ collectOrInputs C g, C.evalWire x w = true) ∧
      (∀ w ∈ collectOrInputs C g,
        C.wireDepth w < C.gateDepth g ∧
        (∀ g', w = Wire.gate g' → g'.val < g.val ∧ (C.gates g').kind = .and)) := by
  intro k
  induction k with
  | zero => intro g h; omega
  | succ k ih =>
    intro g hgk hkor
    constructor
    · intro x
      rw [C.evalGates_or_iff x g hkor, collectOrInputs_eq]
      simp only [Finset.mem_biUnion, List.mem_toFinset]
      constructor
      · rintro ⟨w, hw, htw⟩
        cases w with
        | const b => exact ⟨.const b, ⟨.const b, hw, Finset.mem_singleton_self _⟩, htw⟩
        | lit v pos => exact ⟨.lit v pos, ⟨.lit v pos, hw, Finset.mem_singleton_self _⟩, htw⟩
        | gate g' =>
          have hlt : g'.val < g.val := C.acyclic g (.gate g') hw g' rfl
          by_cases hk' : (C.gates g').kind = .or
          · have hsub := (ih g' (by omega) hk').1 x
            rw [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux] at htw
            rcases hsub.mp htw with ⟨w', hw', htw'⟩
            exact ⟨w', ⟨.gate g', hw, by simp [hk', hw']⟩, htw'⟩
          · exact ⟨.gate g', ⟨.gate g', hw, by simp [hk']⟩, htw⟩
      · rintro ⟨w', ⟨w, hw, hw'⟩, htw'⟩
        cases w with
        | const b =>
          rw [Finset.mem_singleton] at hw'; subst hw'; exact ⟨.const b, hw, htw'⟩
        | lit v pos =>
          rw [Finset.mem_singleton] at hw'; subst hw'; exact ⟨.lit v pos, hw, htw'⟩
        | gate g' =>
          have hlt : g'.val < g.val := C.acyclic g (.gate g') hw g' rfl
          by_cases hk' : (C.gates g').kind = .or
          · simp only [hk', ↓reduceIte] at hw'
            have hsub := (ih g' (by omega) hk').1 x
            exact ⟨.gate g', hw, hsub.mpr ⟨w', hw', htw'⟩⟩
          · simp only [hk', ↓reduceIte, Finset.mem_singleton] at hw'
            subst hw'; exact ⟨.gate g', hw, htw'⟩
    · intro w' hw'
      rw [collectOrInputs_eq, Finset.mem_biUnion] at hw'
      rcases hw' with ⟨w, hw, hw'⟩
      rw [List.mem_toFinset] at hw
      have hwd : C.wireDepth w < C.gateDepth g := C.wireDepth_lt_gateDepth hw
      cases w with
      | const b =>
        rw [Finset.mem_singleton] at hw'; subst hw'
        exact ⟨hwd, fun _ h => by cases h⟩
      | lit v pos =>
        rw [Finset.mem_singleton] at hw'; subst hw'
        exact ⟨hwd, fun _ h => by cases h⟩
      | gate g' =>
        have hlt : g'.val < g.val := C.acyclic g (.gate g') hw g' rfl
        by_cases hk' : (C.gates g').kind = .or
        · simp only [hk', ↓reduceIte] at hw'
          rcases (ih g' (by omega) hk').2 w' hw' with ⟨hwd', hg'⟩
          refine ⟨lt_trans hwd' hwd, fun g'' heq => ?_⟩
          rcases hg' g'' heq with ⟨hlt'', hk''⟩
          exact ⟨lt_trans hlt'' hlt, hk''⟩
        · simp only [hk', ↓reduceIte, Finset.mem_singleton] at hw'
          subst hw'
          refine ⟨hwd, fun g'' heq => ?_⟩
          cases heq
          refine ⟨hlt, ?_⟩
          cases hkg : (C.gates g').kind
          · rfl
          · exact (hk' hkg).elim

/-- Flattened non-`AND` wire inputs reachable from gate `u` along `AND`-gate paths (`PROOF.md` L90). -/
def collectAndFuel {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) :
    ℕ → Fin C.numGates → Finset (Wire V C.numGates)
  | 0, _ => ∅
  | fuel + 1, u =>
    (C.gates u).inputs.toFinset.biUnion fun w =>
      match w with
      | .gate u' =>
        if (C.gates u').kind = .and then collectAndFuel C fuel u' else {Wire.gate u'}
      | _ => {w}

def collectAndInputs {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) (u : Fin C.numGates) :
    Finset (Wire V C.numGates) :=
  collectAndFuel C C.numGates u

lemma collectAndFuel_eq {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) :
    ∀ (k : ℕ) (u : Fin C.numGates) (fuel : ℕ), u.val < k → u.val < fuel →
      collectAndFuel C fuel u = collectAndFuel C (u.val + 1) u := by
  intro k
  induction k with
  | zero => intro u _ h; omega
  | succ k ih =>
    intro u fuel huk huf
    obtain ⟨f', rfl⟩ : ∃ f', fuel = f' + 1 := ⟨fuel - 1, by omega⟩
    simp only [collectAndFuel]
    refine Finset.biUnion_congr rfl fun w hw => ?_
    rw [List.mem_toFinset] at hw
    cases w with
    | const _ => rfl
    | lit _ _ => rfl
    | gate u' =>
      have hlt : u'.val < u.val := C.acyclic u (Wire.gate u') hw u' rfl
      dsimp only
      split_ifs
      · rw [ih u' f' (by omega) (by omega), ih u' u.val (by omega) (by omega)]
      · rfl

lemma collectAndInputs_eq {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) (u : Fin C.numGates) :
    collectAndInputs C u =
      (C.gates u).inputs.toFinset.biUnion fun w =>
        match w with
        | .gate u' => if (C.gates u').kind = .and then collectAndInputs C u' else {Wire.gate u'}
        | _ => {w} := by
  unfold collectAndInputs
  rw [collectAndFuel_eq C C.numGates u C.numGates u.isLt u.isLt]
  simp only [collectAndFuel]
  refine Finset.biUnion_congr rfl fun w hw => ?_
  rw [List.mem_toFinset] at hw
  cases w with
  | const _ => rfl
  | lit _ _ => rfl
  | gate u' =>
    have hlt : u'.val < u.val := C.acyclic u (Wire.gate u') hw u' rfl
    dsimp only
    split_ifs
    · rw [collectAndFuel_eq C C.numGates u' u.val u'.isLt hlt,
          collectAndFuel_eq C C.numGates u' C.numGates u'.isLt u'.isLt]
    · rfl

lemma collectAndInputs_props {V : Type*} [DecidableEq V] (C : DeMorganCircuit V) :
    ∀ (k : ℕ) (u : Fin C.numGates), u.val < k → (C.gates u).kind = .and →
      (∀ x, C.evalGates x u = true ↔ ∀ w ∈ collectAndInputs C u, C.evalWire x w = true) ∧
      (∀ w ∈ collectAndInputs C u,
        C.wireDepth w < C.gateDepth u ∧
        (∀ c, w = Wire.gate c → c.val < u.val ∧ (C.gates c).kind = .or)) := by
  intro k
  induction k with
  | zero => intro u h; omega
  | succ k ih =>
    intro u huk hkand
    constructor
    · intro x
      rw [C.evalGates_and_iff x u hkand, collectAndInputs_eq]
      simp only [Finset.mem_biUnion, List.mem_toFinset]
      constructor
      · rintro hall w' ⟨w, hw, hw'⟩
        have htw := hall w hw
        cases w with
        | const b => rw [Finset.mem_singleton] at hw'; subst hw'; exact htw
        | lit v pos => rw [Finset.mem_singleton] at hw'; subst hw'; exact htw
        | gate u' =>
          have hlt : u'.val < u.val := C.acyclic u (.gate u') hw u' rfl
          by_cases hk' : (C.gates u').kind = .and
          · simp only [hk', ↓reduceIte] at hw'
            exact ((ih u' (by omega) hk').1 x).mp htw w' hw'
          · simp only [hk', ↓reduceIte, Finset.mem_singleton] at hw'
            subst hw'; exact htw
      · intro hall w hw
        cases w with
        | const b => exact hall (.const b) ⟨.const b, hw, Finset.mem_singleton_self _⟩
        | lit v pos => exact hall (.lit v pos) ⟨.lit v pos, hw, Finset.mem_singleton_self _⟩
        | gate u' =>
          have hlt : u'.val < u.val := C.acyclic u (.gate u') hw u' rfl
          by_cases hk' : (C.gates u').kind = .and
          · exact ((ih u' (by omega) hk').1 x).mpr fun w' hw' =>
              hall w' ⟨.gate u', hw, by simp [hk', hw']⟩
          · exact hall (.gate u') ⟨.gate u', hw, by simp [hk']⟩
    · intro w' hw'
      rw [collectAndInputs_eq, Finset.mem_biUnion] at hw'
      rcases hw' with ⟨w, hw, hw'⟩
      rw [List.mem_toFinset] at hw
      have hwd : C.wireDepth w < C.gateDepth u := C.wireDepth_lt_gateDepth hw
      cases w with
      | const b =>
        rw [Finset.mem_singleton] at hw'; subst hw'
        exact ⟨hwd, fun _ h => by cases h⟩
      | lit v pos =>
        rw [Finset.mem_singleton] at hw'; subst hw'
        exact ⟨hwd, fun _ h => by cases h⟩
      | gate u' =>
        have hlt : u'.val < u.val := C.acyclic u (.gate u') hw u' rfl
        by_cases hk' : (C.gates u').kind = .and
        · simp only [hk', ↓reduceIte] at hw'
          rcases (ih u' (by omega) hk').2 w' hw' with ⟨hwd', hc'⟩
          refine ⟨lt_trans hwd' hwd, fun c heq => ?_⟩
          rcases hc' c heq with ⟨hlt', hk''⟩
          exact ⟨lt_trans hlt' hlt, hk''⟩
        · simp only [hk', ↓reduceIte, Finset.mem_singleton] at hw'
          subst hw'
          refine ⟨hwd, fun c heq => ?_⟩
          cases heq
          refine ⟨hlt, ?_⟩
          cases hkg : (C.gates u').kind
          · exact (hk' hkg).elim
          · rfl

/-- Space of table restrictions `τ : Fin a → Fin b → Fin t` (`PROOF.md` L98):
for each entry `(u, j)`, variable `(u, j, τ u j)` remains free and all other `(u, j, r)` are set to `1`. -/
abbrev TableRestr (a b t : ℕ) := Fin a → Fin b → Fin t

/-- Apply restriction `τ` to an assignment `y : Fin a × Fin b → Bool`. -/
def applyRestr {a b t : ℕ} (τ : TableRestr a b t) (y : Fin a × Fin b → Bool) :
    HVar a b t → Bool :=
  fun ⟨u, j, r⟩ => if r = τ u j then y (u, j) else true

/-- `H_{a, b, 1}(y) = ⋀_{u ∈ [a]} ⋁_{j ∈ [b]} y_{u, j}`. -/
def Htable1 (a b : ℕ) (y : Fin a × Fin b → Bool) : Bool :=
  decide (∀ u : Fin a, ∃ j : Fin b, y (u, j) = true)

lemma Htable_applyRestr {a b t : ℕ} (τ : TableRestr a b t) (y : Fin a × Fin b → Bool) :
    HtableFlat a b t (applyRestr τ y) = Htable1 a b y := by
  unfold HtableFlat Htable Htable1 applyRestr
  refine decide_eq_decide.mpr ?_
  constructor
  · intro h u
    rcases h u with ⟨j, hj⟩
    exact ⟨j, by simpa using hj (τ u j)⟩
  · intro h u
    rcases h u with ⟨j, hj⟩
    refine ⟨j, fun r => ?_⟩
    by_cases hr : r = τ u j
    · simp [hr, hj]
    · simp [hr]

/-- Distinct positive input variables wired into gate `c`. -/
def gatePosVars {V : Type*} [Fintype V] [DecidableEq V] (C : DeMorganCircuit V)
    (c : Fin C.numGates) : Finset V :=
  Finset.univ.filter (fun v : V => Wire.lit v true ∈ (C.gates c).inputs)

/-- A restriction `τ` fails to kill gate `c` (leaves all positive variables of `c` free). -/
def restrLeavesAllPosFree {a b t : ℕ} (C : DeMorganCircuit (HVar a b t))
    (c : Fin C.numGates) (τ : TableRestr a b t) : Prop :=
  ∀ v ∈ gatePosVars C c, v.2.2 = τ v.1 v.2.1

instance {a b t : ℕ} (C : DeMorganCircuit (HVar a b t)) (c : Fin C.numGates)
    (τ : TableRestr a b t) : Decidable (restrLeavesAllPosFree C c τ) := by
  unfold restrLeavesAllPosFree; infer_instance

/-- Exact integer counting bound (`PROOF.md` L101–104):
for any gate `c` with `w + 1 ≤ (gatePosVars C c).card`, the number of restrictions `τ` leaving all
positive variables of `c` free satisfies `|bad(c)| * t^(w+1) ≤ t^(a*b)`. -/
lemma badRestr_card_mul_le {a b t w : ℕ} (C : DeMorganCircuit (HVar a b t))
    (c : Fin C.numGates) (hheavy : w + 1 ≤ (gatePosVars C c).card) :
    (Finset.univ.filter (fun τ : TableRestr a b t => restrLeavesAllPosFree C c τ)).card *
      t ^ (w + 1) ≤ t ^ (a * b) := by
  let P := gatePosVars C c
  let π : HVar a b t → Fin a × Fin b := fun v => (v.1, v.2.1)
  let bad := Finset.univ.filter (fun τ : TableRestr a b t => restrLeavesAllPosFree C c τ)
  by_cases hinj : Set.InjOn π (P : Set (HVar a b t))
  · -- All positive variables lie in distinct `(u, j)` entries
    let S : Finset (Fin a × Fin b) := P.image π
    have hScard : S.card = P.card := Finset.card_image_of_injOn hinj
    have hSle : S.card ≤ a * b := by
      calc S.card ≤ (Finset.univ : Finset (Fin a × Fin b)).card := Finset.card_le_univ S
        _ = a * b := by simp
    -- Restricting `τ` to `(Fin a × Fin b) \ S` is injective on `bad`
    let f : TableRestr a b t → ({p : Fin a × Fin b // p ∉ S} → Fin t) :=
      fun τ p => τ p.1.1 p.1.2
    have hfinj : Set.InjOn f (bad : Set (TableRestr a b t)) := by
      intro τ₁ h₁ τ₂ h₂ heq
      simp only [Finset.mem_coe, bad, Finset.mem_filter, Finset.mem_univ, true_and] at h₁ h₂
      funext u j
      by_cases hmem : (u, j) ∈ S
      · rcases Finset.mem_image.mp hmem with ⟨v, hvP, hvπ⟩
        have hu : v.1 = u := congrArg Prod.fst hvπ
        have hj : v.2.1 = j := congrArg Prod.snd hvπ
        have h1 := h₁ v hvP
        have h2 := h₂ v hvP
        rw [hu, hj] at h1 h2
        exact h1.symm.trans h2
      · exact congrFun heq ⟨(u, j), hmem⟩
    have hbad_le : bad.card ≤ t ^ (a * b - S.card) := by
      calc bad.card = (bad.image f).card := (Finset.card_image_of_injOn hfinj).symm
        _ ≤ (Finset.univ : Finset ({p : Fin a × Fin b // p ∉ S} → Fin t)).card :=
            Finset.card_le_univ _
        _ = t ^ Fintype.card {p : Fin a × Fin b // p ∉ S} := by simp
        _ = t ^ (a * b - S.card) := by
            congr 1
            rw [Fintype.card_subtype_compl, Fintype.card_coe, Fintype.card_prod,
              Fintype.card_fin, Fintype.card_fin]
    have hSle_w : w + 1 ≤ S.card := by rw [hScard]; exact hheavy
    have hpow : t ^ (w + 1) ≤ t ^ S.card := by
      by_cases ht0 : t = 0
      · subst ht0
        rw [zero_pow (by omega), zero_pow (by omega)]
      · exact Nat.pow_le_pow_right (by omega) hSle_w
    calc bad.card * t ^ (w + 1)
        ≤ t ^ (a * b - S.card) * t ^ S.card := Nat.mul_le_mul hbad_le hpow
      _ = t ^ (a * b - S.card + S.card) := (pow_add t _ _).symm
      _ = t ^ (a * b) := by rw [Nat.sub_add_cancel hSle]
  · -- Two distinct positive variables share the same `(u, j)` entry, so `bad = ∅`
    have hempty : bad = ∅ := by
      rw [Finset.eq_empty_iff_forall_notMem]
      intro τ hτ
      simp only [bad, Finset.mem_filter, Finset.mem_univ, true_and] at hτ
      apply hinj
      intro v₁ hv₁ v₂ hv₂ hπ
      have h1 := hτ v₁ hv₁
      have h2 := hτ v₂ hv₂
      dsimp only [π] at hπ
      rcases Prod.mk.inj hπ with ⟨hu, hj⟩
      have hr : v₁.2.2 = v₂.2.2 := by rw [h1, h2, hu, hj]
      rcases v₁ with ⟨u₁, j₁, r₁⟩
      rcases v₂ with ⟨u₂, j₂, r₂⟩
      dsimp only at hu hj hr
      subst hu; subst hj; subst hr; rfl
    change bad.card * t ^ (w + 1) ≤ t ^ (a * b)
    rw [hempty]; simp

/-- Restrict a depth-1 `OR` gate `c` (whose inputs are constants and literals) under `τ` to a
single clause over `Fin a × Fin b` (assuming `c` is not forced identically `true` by `τ`). -/
def restrDepth1OrToClause {a b t : ℕ} (C : DeMorganCircuit (HVar a b t))
    (τ : TableRestr a b t) (c : Fin C.numGates) : Clause (Fin a × Fin b) :=
  (C.gates c).inputs.filterMap fun w =>
    match w with
    | .lit v pos => if v.2.2 = τ v.1 v.2.1 then some ((v.1, v.2.1), pos) else none
    | _ => none

/-- Restrict any wire `w` (a literal, constant, or depth-1 `OR` gate) under `τ` into `0` or `1`
clauses over `Fin a × Fin b`. -/
def restrWireToClauses {a b t : ℕ} (C : DeMorganCircuit (HVar a b t))
    (τ : TableRestr a b t) (w : Wire (HVar a b t) C.numGates) : CNF (Fin a × Fin b) :=
  match w with
  | .const true => []
  | .const false => [[]]
  | .lit v true => if v.2.2 = τ v.1 v.2.1 then [[((v.1, v.2.1), true)]] else []
  | .lit v false => if v.2.2 = τ v.1 v.2.1 then [[((v.1, v.2.1), false)]] else [[]]
  | .gate c =>
    if Wire.const true ∈ (C.gates c).inputs ∨ ¬ restrLeavesAllPosFree C c τ then []
    else [restrDepth1OrToClause C τ c]

lemma evalClause_restrDepth1Or {a b t : ℕ} (C : DeMorganCircuit (HVar a b t))
    (τ : TableRestr a b t) (c : Fin C.numGates)
    (hdepth : C.gateDepth c = 1) (hkor : (C.gates c).kind = .or)
    (hnotConst : Wire.const true ∉ (C.gates c).inputs)
    (hfree : restrLeavesAllPosFree C c τ) (y : Fin a × Fin b → Bool) :
    evalClause (restrDepth1OrToClause C τ c) y = C.evalGates (applyRestr τ y) c := by
  refine Bool.eq_iff_iff.mpr ?_
  rw [C.evalGates_or_iff (applyRestr τ y) c hkor]
  unfold evalClause restrDepth1OrToClause
  rw [List.any_eq_true]
  simp only [List.mem_filterMap]
  constructor
  · rintro ⟨l, ⟨w, hw, hfm⟩, hsat⟩
    cases w with
    | const _ => cases hfm
    | gate _ => cases hfm
    | lit v pos =>
      dsimp only at hfm
      by_cases hr : v.2.2 = τ v.1 v.2.1
      · simp only [hr, ↓reduceIte, Option.some.injEq] at hfm
        subst hfm
        refine ⟨.lit v pos, hw, ?_⟩
        simp only [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux, applyRestr, hr, ↓reduceIte]
        exact hsat
      · simp [hr] at hfm
  · rintro ⟨w, hw, htw⟩
    have hwd : C.wireDepth w < 1 := by
      have := C.wireDepth_lt_gateDepth hw; omega
    cases w with
    | gate g' =>
      have hgpos := C.gateDepth_pos g'
      simp only [DeMorganCircuit.wireDepth, DeMorganCircuit.wireDepthAux] at hwd
      omega
    | const b =>
      cases b
      · simp [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux] at htw
      · exact (hnotConst hw).elim
    | lit v pos =>
      cases pos
      · simp only [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux, applyRestr] at htw
        by_cases hr : v.2.2 = τ v.1 v.2.1
        · simp only [hr, ↓reduceIte] at htw
          exact ⟨((v.1, v.2.1), false), ⟨.lit v false, hw, by simp [hr]⟩, htw⟩
        · simp [hr] at htw
      · have hr : v.2.2 = τ v.1 v.2.1 :=
          hfree v (by simp [gatePosVars, hw])
        simp only [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux, applyRestr, hr,
          ↓reduceIte] at htw
        exact ⟨((v.1, v.2.1), true), ⟨.lit v true, hw, by simp [hr]⟩, by simp [htw]⟩

lemma posVars_restrDepth1Or_card_le {a b t : ℕ} (C : DeMorganCircuit (HVar a b t))
    (τ : TableRestr a b t) (c : Fin C.numGates) :
    (posVars (restrDepth1OrToClause C τ c)).card ≤ (gatePosVars C c).card := by
  have hsub : posVars (restrDepth1OrToClause C τ c) ⊆
      (gatePosVars C c).image (fun v => (v.1, v.2.1)) := by
    intro p hp
    rw [mem_posVars_iff] at hp
    unfold restrDepth1OrToClause at hp
    rw [List.mem_filterMap] at hp
    rcases hp with ⟨w, hw, hfm⟩
    cases w with
    | const _ => cases hfm
    | gate _ => cases hfm
    | lit v pos =>
      dsimp only at hfm
      by_cases hr : v.2.2 = τ v.1 v.2.1
      · simp only [hr, ↓reduceIte, Option.some.injEq] at hfm
        cases hfm
        exact Finset.mem_image.mpr ⟨v, by simp [gatePosVars, hw], rfl⟩
      · simp [hr] at hfm
  exact le_trans (Finset.card_le_card hsub) Finset.card_image_le

/-- **Lemma 2 (Tight Top-`OR` Gate Lower Bound for $H_{a, b, t}$, `PROOF.md` L79–112):**
For all integers `a ≥ 1`, `b ≥ 1`, `t ≥ 2`, `1 ≤ w ≤ b`, every depth-$\le 3$ top-`OR` De Morgan
circuit `C` computing `Htable a b t` satisfies:
1. Exact integer form: `t ^ (w + 1) + 1 ≤ C.numGates ∨ (1 ≤ C.numGates ∧ b ^ a ≤ (C.numGates - 1) * w ^ a)`.
2. Ceiling form (`PROOF.md` L81): `min (t ^ (w + 1)) (Nat.ceil (((b : ℝ) / w) ^ a)) + 1 ≤ C.numGates`. -/
theorem lemma2_htable_sigma3_lb_nat {a b t w : ℕ} (ha : 1 ≤ a) (hb : 1 ≤ b) (ht : 2 ≤ t)
    (hw1 : 1 ≤ w) (C : DeMorganCircuit (HVar a b t))
    (hdepth : C.depth ≤ 3) (htop : C.hasTopKind .or)
    (heval : ∀ x : HVar a b t → Bool, C.eval x = HtableFlat a b t x) :
    t ^ (w + 1) + 1 ≤ C.numGates ∨
      (1 ≤ C.numGates ∧ b ^ a ≤ (C.numGates - 1) * w ^ a) := by
  classical
  have _ := hb
  rcases htop with ⟨g_out, hout, hkor_out⟩
  have hdepth_out : C.gateDepth g_out ≤ 3 := by
    have := hdepth
    unfold DeMorganCircuit.depth DeMorganCircuit.wireDepth at this
    rw [hout] at this
    exact this
  have hOrProps := collectOrInputs_props C C.numGates g_out g_out.isLt hkor_out
  -- Evaluate `HtableFlat` at all-false and at single-1 inputs (`t ≥ 2`)
  have hH_false : HtableFlat a b t (fun _ => false) = false := by
    unfold HtableFlat Htable
    rw [decide_eq_false_iff_not]
    intro h
    rcases h ⟨0, ha⟩ with ⟨j, hj⟩
    have := hj ⟨0, by omega⟩
    cases this
  have hH_single : ∀ v₀ : HVar a b t, HtableFlat a b t (indicator {v₀}) = false := by
    intro ⟨u₀, j₀, r₀⟩
    unfold HtableFlat Htable
    rw [decide_eq_false_iff_not]
    intro h
    rcases h u₀ with ⟨j, hj⟩
    by_cases hjj : j = j₀
    · subst hjj
      let r₁ : Fin t := ⟨(r₀.val + 1) % t, Nat.mod_lt _ (by omega)⟩
      have hrne : r₁ ≠ r₀ := by
        intro eq
        have hv : (r₀.val + 1) % t = r₀.val := congrArg Fin.val eq
        have hlt := r₀.isLt
        by_cases hlast : r₀.val + 1 < t
        · rw [Nat.mod_eq_of_lt hlast] at hv; omega
        · have : r₀.val + 1 = t := by omega
          rw [this, Nat.mod_self] at hv; omega
      have h1 := hj r₁
      simp [indicator, hrne] at h1
    · have h1 := hj r₀
      simp [indicator, hjj] at h1
  -- No `.const true`, `.lit _ false`, or `.lit _ true` can appear in `collectOrInputs C g_out`
  have hno_const_true : Wire.const true ∉ collectOrInputs C g_out := by
    intro hmem
    have h1 : C.eval (fun _ => false) = true := by
      unfold DeMorganCircuit.eval DeMorganCircuit.evalWire
      rw [hout]; dsimp only [DeMorganCircuit.evalWireAux]
      exact (hOrProps.1 _).mpr ⟨.const true, hmem, rfl⟩
    rw [heval, hH_false] at h1; cases h1
  have hno_lit : ∀ v pos, Wire.lit v pos ∉ collectOrInputs C g_out := by
    intro v pos hmem
    cases pos
    · have h1 : C.eval (fun _ => false) = true := by
        unfold DeMorganCircuit.eval DeMorganCircuit.evalWire
        rw [hout]; dsimp only [DeMorganCircuit.evalWireAux]
        exact (hOrProps.1 _).mpr ⟨.lit v false, hmem, rfl⟩
      rw [heval, hH_false] at h1; cases h1
    · have h1 : C.eval (indicator {v}) = true := by
        unfold DeMorganCircuit.eval DeMorganCircuit.evalWire
        rw [hout]; dsimp only [DeMorganCircuit.evalWireAux]
        exact (hOrProps.1 _).mpr ⟨.lit v true, hmem, by simp [DeMorganCircuit.evalWire,
          DeMorganCircuit.evalWireAux, indicator]⟩
      rw [heval, hH_single v] at h1; cases h1
  -- Define `U_set` (level-2 AND gates) and `C_bot` (level-1 OR gates)
  let U_set : Finset (Fin C.numGates) :=
    Finset.univ.filter (fun u => Wire.gate u ∈ collectOrInputs C g_out)
  have hU_props : ∀ u ∈ U_set,
      u.val < g_out.val ∧ (C.gates u).kind = .and ∧ C.gateDepth u ≤ 2 := by
    intro u hu
    simp only [U_set, Finset.mem_filter, Finset.mem_univ, true_and] at hu
    rcases hOrProps.2 (.gate u) hu with ⟨hwd, hg⟩
    rcases hg u rfl with ⟨hlt, hkind⟩
    exact ⟨hlt, hkind, by
      simp only [DeMorganCircuit.wireDepth, DeMorganCircuit.wireDepthAux] at hwd; omega⟩
  have hU_eval : ∀ x, C.eval x = true ↔ ∃ u ∈ U_set, C.evalGates x u = true := by
    intro x
    unfold DeMorganCircuit.eval DeMorganCircuit.evalWire
    rw [hout]; dsimp only [DeMorganCircuit.evalWireAux]
    rw [hOrProps.1 x]
    constructor
    · rintro ⟨w, hw, htw⟩
      cases w with
      | const b =>
        cases b
        · simp [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux] at htw
        · exact (hno_const_true hw).elim
      | lit v pos => exact (hno_lit v pos hw).elim
      | gate u => exact ⟨u, by simp [U_set, hw], htw⟩
    · rintro ⟨u, hu, htu⟩
      simp only [U_set, Finset.mem_filter, Finset.mem_univ, true_and] at hu
      exact ⟨.gate u, hu, htu⟩
  let C_bot : Finset (Fin C.numGates) :=
    U_set.biUnion fun u => Finset.univ.filter (fun c => Wire.gate c ∈ collectAndInputs C u)
  have hC_props : ∀ c ∈ C_bot,
      c.val < g_out.val ∧ (C.gates c).kind = .or ∧ C.gateDepth c = 1 := by
    intro c hc
    rw [Finset.mem_biUnion] at hc
    rcases hc with ⟨u, hu, hcu⟩
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hcu
    rcases hU_props u hu with ⟨hult, hukind, hudepth⟩
    have hAnd := collectAndInputs_props C C.numGates u u.isLt hukind
    rcases hAnd.2 (.gate c) hcu with ⟨hwd, hcg⟩
    rcases hcg c rfl with ⟨hclt, hckind⟩
    have hcpos := C.gateDepth_pos c
    simp only [DeMorganCircuit.wireDepth, DeMorganCircuit.wireDepthAux] at hwd
    exact ⟨lt_trans hclt hult, hckind, by omega⟩
  -- Gate budget: `1 + U_set.card + C_bot.card ≤ C.numGates`
  have hbudget : 1 + U_set.card + C_bot.card ≤ C.numGates := by
    have h1 : g_out ∉ U_set := fun h => (lt_irrefl _) (hU_props g_out h).1
    have h2 : g_out ∉ C_bot := fun h => (lt_irrefl _) (hC_props g_out h).1
    have hdisj : Disjoint U_set C_bot := by
      rw [Finset.disjoint_left]
      intro g hgU hgC
      have h1' := (hU_props g hgU).2.1
      have h2' := (hC_props g hgC).2.1
      rw [h1'] at h2'; cases h2'
    have hcard : ({g_out} ∪ (U_set ∪ C_bot)).card = 1 + U_set.card + C_bot.card := by
      rw [Finset.singleton_union, Finset.card_insert_of_notMem,
          Finset.card_union_of_disjoint hdisj]
      · omega
      · simp [h1, h2]
    calc 1 + U_set.card + C_bot.card
        = ({g_out} ∪ (U_set ∪ C_bot)).card := hcard.symm
      _ ≤ (Finset.univ : Finset (Fin C.numGates)).card := Finset.card_le_univ _
      _ = C.numGates := Fintype.card_fin C.numGates
  -- Case split on `t ^ (w + 1) ≤ C_bot.card`
  by_cases hCbig : t ^ (w + 1) ≤ C_bot.card
  · left; omega
  · right
    refine ⟨by omega, ?_⟩
    have hClt : C_bot.card < t ^ (w + 1) := by omega
    -- Existence of restriction `τ` killing every heavy clause in `C_bot`
    let heavyC := C_bot.filter (fun c => w + 1 ≤ (gatePosVars C c).card)
    let allBad := heavyC.biUnion fun c =>
      Finset.univ.filter (fun τ : TableRestr a b t => restrLeavesAllPosFree C c τ)
    have hallBad_lt : allBad.card < (Finset.univ : Finset (TableRestr a b t)).card := by
      have hmul : allBad.card * t ^ (w + 1) <
          (Finset.univ : Finset (TableRestr a b t)).card * t ^ (w + 1) := by
        have hcard_univ : (Finset.univ : Finset (TableRestr a b t)).card = t ^ (a * b) := by
          simp only [TableRestr, Finset.card_univ, Fintype.card_fun, Fintype.card_fin]
          rw [← pow_mul, mul_comm]
        rw [hcard_univ]
        calc allBad.card * t ^ (w + 1)
            ≤ (∑ c ∈ heavyC, (Finset.univ.filter
                (fun τ : TableRestr a b t => restrLeavesAllPosFree C c τ)).card) * t ^ (w + 1) :=
              Nat.mul_le_mul_right _ Finset.card_biUnion_le
          _ = ∑ c ∈ heavyC, (Finset.univ.filter
                (fun τ : TableRestr a b t => restrLeavesAllPosFree C c τ)).card * t ^ (w + 1) :=
              Finset.sum_mul ..
          _ ≤ ∑ _c ∈ heavyC, t ^ (a * b) := by
              refine Finset.sum_le_sum fun c hc => ?_
              simp only [heavyC, Finset.mem_filter] at hc
              exact badRestr_card_mul_le C c hc.2
          _ = heavyC.card * t ^ (a * b) := by simp
          _ ≤ C_bot.card * t ^ (a * b) :=
              Nat.mul_le_mul_right _ (Finset.card_filter_le _ _)
          _ < t ^ (w + 1) * t ^ (a * b) :=
              Nat.mul_lt_mul_of_pos_right hClt (Nat.pow_pos (by omega : 0 < t))
          _ = t ^ (a * b) * t ^ (w + 1) := Nat.mul_comm _ _
      exact Nat.lt_of_mul_lt_mul_right hmul
    have hex_tau : ∃ τ : TableRestr a b t, τ ∉ allBad := by
      by_contra hall
      push Not at hall
      have heq : allBad = Finset.univ := Finset.eq_univ_iff_forall.mpr hall
      rw [heq] at hallBad_lt
      exact lt_irrefl _ hallBad_lt
    rcases hex_tau with ⟨τ, hτ⟩
    have hτ_kills : ∀ c ∈ C_bot, w + 1 ≤ (gatePosVars C c).card → ¬ restrLeavesAllPosFree C c τ := by
      intro c hc hheavy hfree
      apply hτ
      rw [Finset.mem_biUnion]
      exact ⟨c, Finset.mem_filter.mpr ⟨hc, hheavy⟩, by simp [hfree]⟩
    -- Build restricted CNF `F_u` for each `u ∈ U_set`
    let F_u : Fin C.numGates → CNF (Fin a × Fin b) := fun u =>
      (collectAndInputs C u).toList.flatMap (restrWireToClauses C τ)
    have hF_eval : ∀ u ∈ U_set, ∀ y : Fin a × Fin b → Bool,
        evalCNF (F_u u) y = C.evalGates (applyRestr τ y) u := by
      intro u hu y
      have hukind := (hU_props u hu).2.1
      have hAnd := collectAndInputs_props C C.numGates u u.isLt hukind
      refine Bool.eq_iff_iff.mpr ?_
      rw [hAnd.1 (applyRestr τ y)]
      unfold evalCNF F_u
      simp only [List.all_eq_true, List.mem_flatMap, Finset.mem_toList]
      have hwire_iff : ∀ wi ∈ collectAndInputs C u,
          (∀ cl ∈ restrWireToClauses C τ wi, evalClause cl y = true) ↔
            C.evalWire (applyRestr τ y) wi = true := by
        intro wi hwi
        cases wi with
        | const b =>
          cases b <;> simp [restrWireToClauses, evalClause, DeMorganCircuit.evalWire,
            DeMorganCircuit.evalWireAux]
        | lit v pos =>
          cases pos
          · dsimp only [restrWireToClauses, DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux,
              applyRestr]
            by_cases hr : v.2.2 = τ v.1 v.2.1 <;> simp [hr, evalClause]
          · dsimp only [restrWireToClauses, DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux,
              applyRestr]
            by_cases hr : v.2.2 = τ v.1 v.2.1 <;> simp [hr, evalClause]
        | gate c =>
          have hcC : c ∈ C_bot := Finset.mem_biUnion.mpr ⟨u, hu, by simp [hwi]⟩
          rcases hC_props c hcC with ⟨_, hckind, hcdepth⟩
          dsimp only [restrWireToClauses, DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux]
          by_cases hkill : Wire.const true ∈ (C.gates c).inputs ∨ ¬ restrLeavesAllPosFree C c τ
          · simp only [hkill, ↓reduceIte, List.not_mem_nil, false_implies, implies_true, true_iff]
            rw [C.evalGates_or_iff (applyRestr τ y) c hckind]
            rcases hkill with hct | hnf
            · exact ⟨.const true, hct, rfl⟩
            · unfold restrLeavesAllPosFree at hnf
              push Not at hnf
              rcases hnf with ⟨v, hvP, hvne⟩
              simp only [gatePosVars, Finset.mem_filter, Finset.mem_univ, true_and] at hvP
              exact ⟨.lit v true, hvP, by simp [DeMorganCircuit.evalWire,
                DeMorganCircuit.evalWireAux, applyRestr, hvne]⟩
          · push Not at hkill
            have hkill' : ¬ (Wire.const true ∈ (C.gates c).inputs ∨ ¬ restrLeavesAllPosFree C c τ) := by
              tauto
            simp only [hkill', ↓reduceIte, List.mem_singleton, forall_eq]
            rw [evalClause_restrDepth1Or C τ c hcdepth hckind hkill.1 hkill.2 y]
      constructor
      · intro hall wi hwi
        exact (hwire_iff wi hwi).mp fun cl hcl => hall cl ⟨wi, hwi, hcl⟩
      · rintro hall cl ⟨wi, hwi, hcl⟩
        exact (hwire_iff wi hwi).mpr (hall wi hwi) cl hcl
    have hF_width : ∀ u ∈ U_set, ∀ cl ∈ F_u u, (posVars cl).card ≤ w := by
      intro u hu cl hcl
      simp only [F_u, List.mem_flatMap, Finset.mem_toList] at hcl
      rcases hcl with ⟨wi, hwi, hcl⟩
      cases wi with
      | const b =>
        cases b
        · simp only [restrWireToClauses, List.mem_singleton] at hcl; subst hcl
          simp [posVars]
        · simp [restrWireToClauses] at hcl
      | lit v pos =>
        cases pos
        · simp only [restrWireToClauses] at hcl
          split_ifs at hcl <;> simp only [List.mem_singleton] at hcl <;> subst hcl <;> simp [posVars]
        · simp only [restrWireToClauses] at hcl
          split_ifs at hcl with hr
          · simp only [List.mem_singleton] at hcl; subst hcl
            have hcard : (posVars [((v.1, v.2.1), true)]).card = 1 := by simp [posVars]
            omega
          · simp at hcl
      | gate c =>
        have hcC : c ∈ C_bot := Finset.mem_biUnion.mpr ⟨u, hu, by simp [hwi]⟩
        simp only [restrWireToClauses] at hcl
        split_ifs at hcl with hkill
        · simp at hcl
        · simp only [List.mem_singleton] at hcl; subst hcl
          have hfree : restrLeavesAllPosFree C c τ := by tauto
          have hle_w : (gatePosVars C c).card ≤ w := by
            by_contra hgt
            exact hτ_kills c hcC (by omega) hfree
          exact le_trans (posVars_restrDepth1Or_card_le C τ c) hle_w
    -- Cover the `b^a` canonical size-`a` minterms of `Htable1 a b`
    let mkMinterm : (Fin a → Fin b) → Finset (Fin a × Fin b) :=
      fun f => Finset.univ.image (fun u : Fin a => (u, f u))
    let M : Finset (Finset (Fin a × Fin b)) := Finset.univ.image mkMinterm
    have hmk_inj : Function.Injective mkMinterm := by
      intro f₁ f₂ heq
      funext u
      have hmem : (u, f₁ u) ∈ mkMinterm f₂ := by
        rw [← heq]; exact Finset.mem_image.mpr ⟨u, Finset.mem_univ u, rfl⟩
      rcases Finset.mem_image.mp hmem with ⟨u', _, hu'⟩
      have hu : u' = u := congrArg Prod.fst hu'
      have hj : f₂ u' = f₁ u := congrArg Prod.snd hu'
      rw [hu] at hj; exact hj.symm
    have hM_card : M.card = b ^ a := by
      rw [Finset.card_image_of_injective _ hmk_inj, Finset.card_univ, Fintype.card_fun,
        Fintype.card_fin, Fintype.card_fin]
    have hM_cover : M ⊆ U_set.biUnion (fun u =>
        Finset.univ.filter (fun S : Finset (Fin a × Fin b) =>
          S.card = a ∧ IsMinterm (evalCNF (F_u u)) S)) := by
      intro S hS
      rcases Finset.mem_image.mp hS with ⟨f, _, rfl⟩
      have hScard : (mkMinterm f).card = a := by
        rw [Finset.card_image_of_injective _ (fun u₁ u₂ h => congrArg Prod.fst h),
          Finset.card_univ, Fintype.card_fin]
      have hH1_true : Htable1 a b (indicator (mkMinterm f)) = true := by
        unfold Htable1
        rw [decide_eq_true_iff]
        intro u
        exact ⟨f u, by simp [indicator, mkMinterm]⟩
      have hC_true : C.eval (applyRestr τ (indicator (mkMinterm f))) = true := by
        rw [heval, Htable_applyRestr, hH1_true]
      rcases (hU_eval _).mp hC_true with ⟨u, hu, htu⟩
      rw [Finset.mem_biUnion]
      refine ⟨u, hu, ?_⟩
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      refine ⟨hScard, ?_, ?_⟩
      · rw [hF_eval u hu]; exact htu
      · intro W hWss
        -- Some row `u₀` has `(u₀, f u₀) ∉ W`, so row `u₀` has no `1` under `indicator W`
        have hex : ∃ u₀ : Fin a, (u₀, f u₀) ∉ W := by
          by_contra hall
          push Not at hall
          have hsub : mkMinterm f ⊆ W := by
            intro p hp
            rcases Finset.mem_image.mp hp with ⟨u₀, _, rfl⟩
            exact hall u₀
          exact hWss.2 hsub
        rcases hex with ⟨u₀, hu₀⟩
        have hH1_false : Htable1 a b (indicator W) = false := by
          unfold Htable1
          rw [decide_eq_false_iff_not]
          intro hall
          rcases hall u₀ with ⟨j, hj⟩
          simp only [indicator, decide_eq_true_eq] at hj
          have hmemS : (u₀, j) ∈ mkMinterm f := hWss.1 hj
          rcases Finset.mem_image.mp hmemS with ⟨u₁, _, hu₁⟩
          have hu_eq : u₁ = u₀ := congrArg Prod.fst hu₁
          have hj_eq : f u₁ = j := congrArg Prod.snd hu₁
          rw [hu_eq] at hj_eq
          subst hj_eq
          exact hu₀ hj
        rw [hF_eval u hu]
        by_contra hne
        have htu' : C.evalGates (applyRestr τ (indicator W)) u = true := by
          cases hv : C.evalGates (applyRestr τ (indicator W)) u <;> simp_all
        have hC' : C.eval (applyRestr τ (indicator W)) = true :=
          (hU_eval _).mpr ⟨u, hu, htu'⟩
        rw [heval, Htable_applyRestr, hH1_false] at hC'
        cases hC'
    have hU_lb : b ^ a ≤ U_set.card * w ^ a := by
      calc b ^ a = M.card := hM_card.symm
        _ ≤ (U_set.biUnion (fun u => Finset.univ.filter (fun S : Finset (Fin a × Fin b) =>
              S.card = a ∧ IsMinterm (evalCNF (F_u u)) S))).card :=
            Finset.card_le_card hM_cover
        _ ≤ ∑ u ∈ U_set, (Finset.univ.filter (fun S : Finset (Fin a × Fin b) =>
              S.card = a ∧ IsMinterm (evalCNF (F_u u)) S)).card :=
            Finset.card_biUnion_le
        _ ≤ ∑ _u ∈ U_set, w ^ a :=
            Finset.sum_le_sum fun u hu => lemma1_cnf_minterms (F_u u) w a (hF_width u hu)
        _ = U_set.card * w ^ a := by simp
    exact le_trans hU_lb (Nat.mul_le_mul_right _ (by omega))

/-- **Lemma 2 (Ceiling & Strict Real Form, `PROOF.md` L81):**
`min (t ^ (w + 1)) ⌈(b / w)^a⌉ + 1 ≤ C.numGates` and `min (t^(w+1)) ((b/w)^a) < C.numGates`. -/
theorem lemma2_htable_sigma3_lb {a b t w : ℕ} (ha : 1 ≤ a) (hb : 1 ≤ b) (ht : 2 ≤ t)
    (hw1 : 1 ≤ w) (C : DeMorganCircuit (HVar a b t))
    (hdepth : C.depth ≤ 3) (htop : C.hasTopKind .or)
    (heval : ∀ x : HVar a b t → Bool, C.eval x = HtableFlat a b t x) :
    min (t ^ (w + 1)) (Nat.ceil (((b : ℝ) / (w : ℝ)) ^ a)) + 1 ≤ C.numGates ∧
    min ((t : ℝ) ^ (w + 1)) (((b : ℝ) / (w : ℝ)) ^ a) < (C.numGates : ℝ) := by
  have hnat := lemma2_htable_sigma3_lb_nat ha hb ht hw1 C hdepth htop heval
  have hwpos : (0 : ℝ) < (w : ℝ) := by exact_mod_cast (by omega : 0 < w)
  have h1 : min (t ^ (w + 1)) (Nat.ceil (((b : ℝ) / (w : ℝ)) ^ a)) + 1 ≤ C.numGates := by
    rcases hnat with h | ⟨hpos, hba⟩
    · exact le_trans (Nat.add_le_add_right (min_le_left _ _) 1) h
    · have hceil : Nat.ceil (((b : ℝ) / (w : ℝ)) ^ a) ≤ C.numGates - 1 := by
        rw [Nat.ceil_le]
        rw [div_pow, div_le_iff₀ (pow_pos hwpos a)]
        exact_mod_cast hba
      have hle : min (t ^ (w + 1)) (Nat.ceil (((b : ℝ) / (w : ℝ)) ^ a)) ≤ C.numGates - 1 :=
        le_trans (min_le_right _ _) hceil
      omega
  refine ⟨h1, ?_⟩
  have h1r : ((min (t ^ (w + 1)) (Nat.ceil (((b : ℝ) / (w : ℝ)) ^ a)) : ℕ) : ℝ) + 1 ≤
      (C.numGates : ℝ) := by exact_mod_cast h1
  have hmin : min ((t : ℝ) ^ (w + 1)) (((b : ℝ) / (w : ℝ)) ^ a) ≤
      ((min (t ^ (w + 1)) (Nat.ceil (((b : ℝ) / (w : ℝ)) ^ a)) : ℕ) : ℝ) := by
    rw [Nat.cast_min]
    exact min_le_min (by norm_cast) (Nat.le_ceil _)
  linarith

end Lemma2

/-! ## Section 5: Lemmas 3 & 4 — Direct Projections into $k$-$\mathrm{OV}_{n, d}$ -/

/-- **Lemma 3 (Projection for $\Sigma_3$, `PROOF.md` L120–129):**
For all integers `k ≥ 2`, `n ≥ 1`, `t ≥ 1`, and `d ≥ k * t`,
`HtableFlat k n t ≤_proj kOVFlat k n d`. -/
theorem lemma3_sigma3_projection {k n t d : ℕ} (hk : 2 ≤ k) (hn : 1 ≤ n) (ht : 1 ≤ t)
    (hd : k * t ≤ d) :
    IsProjection (HtableFlat k n t) (kOVFlat k n d) := by
  have _ := hn
  let ρ : Projection (HVar k n t) (kOVVar k n d) := fun ⟨i, j, q⟩ =>
    if hq : q.val < k * t then
      let p : Fin k := ⟨q.val / t, (Nat.div_lt_iff_lt_mul (by omega)).mpr (by simpa [mul_comm] using hq)⟩
      let r : Fin t := ⟨q.val % t, Nat.mod_lt _ (by omega)⟩
      if p = i then ProjAtom.lit (i, j, r) false else ProjAtom.const true
    else
      ProjAtom.const false
  refine ⟨ρ, fun x => ?_⟩
  unfold HtableFlat Htable kOVFlat kOV
  refine decide_eq_decide.mpr ?_
  constructor
  · intro h
    choose j hj using h
    refine ⟨j, fun q => ?_⟩
    by_cases hq : q.val < k * t
    · let p : Fin k := ⟨q.val / t, (Nat.div_lt_iff_lt_mul (by omega)).mpr (by simpa [mul_comm] using hq)⟩
      let r : Fin t := ⟨q.val % t, Nat.mod_lt _ (by omega)⟩
      refine ⟨p, ?_⟩
      dsimp only [evalProj, ρ, p]
      simp only [hq, ↓reduceDIte, ↓reduceIte, evalProjAtom, Bool.false_eq_true, Bool.not_eq_false']
      exact hj p r
    · refine ⟨⟨0, by omega⟩, ?_⟩
      simp [evalProj, ρ, hq, evalProjAtom]
  · rintro ⟨j, hj⟩ i
    refine ⟨j i, fun r => ?_⟩
    have hqlt : i.val * t + r.val < k * t := by
      have hi := i.isLt; have hr := r.isLt
      calc i.val * t + r.val < i.val * t + t := by omega
        _ = (i.val + 1) * t := by ring
        _ ≤ k * t := Nat.mul_le_mul_right t (by omega)
    let q : Fin d := ⟨i.val * t + r.val, by omega⟩
    rcases hj q with ⟨i', hi'⟩
    have hdiv : q.val / t = i.val := by
      dsimp only [q]
      rw [mul_comm, Nat.mul_add_div (by omega : 0 < t), Nat.div_eq_of_lt r.isLt, add_zero]
    have hmod : q.val % t = r.val := by
      dsimp only [q]
      rw [mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt r.isLt]
    have hqlt' : q.val < k * t := hqlt
    simp only [evalProj, ρ, hqlt', ↓reduceDIte] at hi'
    by_cases heq : (⟨q.val / t, by rw [hdiv]; exact i.isLt⟩ : Fin k) = i'
    · have hii : i = i' := (Fin.ext hdiv).symm.trans heq
      subst hii
      simp only [heq, ↓reduceIte, evalProjAtom, Bool.false_eq_true, Bool.not_eq_false'] at hi'
      have hr_eq : (⟨q.val % t, Nat.mod_lt _ (by omega)⟩ : Fin t) = r := Fin.ext hmod
      rwa [hr_eq] at hi'
    · simp [heq, evalProjAtom] at hi'

/-- Cyclic successor `(p + 1) mod k` on `Fin k`. -/
def cycSucc {k : ℕ} (hk : 1 ≤ k) (p : Fin k) : Fin k :=
  ⟨(p.val + 1) % k, Nat.mod_lt _ hk⟩

lemma cycSucc_ne {k : ℕ} (hk : 2 ≤ k) (p : Fin k) : cycSucc (by omega) p ≠ p := by
  intro eq
  have hv : (p.val + 1) % k = p.val := congrArg Fin.val eq
  have hlt := p.isLt
  by_cases hlast : p.val + 1 < k
  · rw [Nat.mod_eq_of_lt hlast] at hv; omega
  · have : p.val + 1 = k := by omega
    rw [this, Nat.mod_self] at hv; omega

/-- Cyclic implication on `Fin k` forces a Boolean function to be constant. -/
lemma cyclic_imp_eq {k : ℕ} (hk : 1 ≤ k) (f : Fin k → Bool)
    (hstep : ∀ p : Fin k, f p = true → f (cycSucc hk p) = true) (p₁ p₂ : Fin k) :
    f p₁ = f p₂ := by
  have hiter : ∀ (s : ℕ) (p : Fin k), f p = true →
      f ⟨(p.val + s) % k, Nat.mod_lt _ hk⟩ = true := by
    intro s
    induction s with
    | zero =>
      intro p hp
      have heq : (⟨(p.val + 0) % k, Nat.mod_lt _ hk⟩ : Fin k) = p :=
        Fin.ext (by simp [Nat.mod_eq_of_lt p.isLt])
      rwa [heq]
    | succ s ih =>
      intro p hp
      have h1 := hstep ⟨(p.val + s) % k, Nat.mod_lt _ hk⟩ (ih p hp)
      have heq : cycSucc hk ⟨(p.val + s) % k, Nat.mod_lt _ hk⟩ =
          ⟨(p.val + (s + 1)) % k, Nat.mod_lt _ hk⟩ := by
        apply Fin.ext
        dsimp only [cycSucc]
        rw [Nat.mod_add_mod, add_assoc]
      rwa [heq] at h1
  have himp : ∀ a b : Fin k, f a = true → f b = true := by
    intro a b ha
    have h1 := hiter (b.val + k - a.val) a ha
    have hval : (a.val + (b.val + k - a.val)) % k = b.val := by
      have ha' := a.isLt; have hb' := b.isLt
      have : a.val + (b.val + k - a.val) = b.val + k := by omega
      rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt hb']
    have heq : (⟨(a.val + (b.val + k - a.val)) % k, Nat.mod_lt _ hk⟩ : Fin k) = b := Fin.ext hval
    rwa [heq] at h1
  cases h1 : f p₁ <;> cases h2 : f p₂
  · rfl
  · have := himp p₂ p₁ h2; rw [h1] at this; cases this
  · have := himp p₁ p₂ h1; rw [h2] at this; cases this
  · rfl

/-- Exact equality `Nat.clog 2 a = Nat.ceil (Real.logb 2 a)` for all `a ≥ 1`. -/
lemma natClog2_eq_ceil_logb {a : ℕ} (ha : 1 ≤ a) :
    Nat.clog 2 a = Nat.ceil (Real.logb 2 (a : ℝ)) := by
  apply le_antisymm
  · apply Nat.clog_le_iff_le_pow (by omega : 1 < 2) |>.mpr
    have hlog : Real.logb 2 (a : ℝ) ≤ (Nat.ceil (Real.logb 2 (a : ℝ)) : ℝ) := Nat.le_ceil _
    have hpow : (a : ℝ) ≤ (2 : ℝ) ^ (Nat.ceil (Real.logb 2 (a : ℝ)) : ℝ) := by
      have ha_pos : (0 : ℝ) < (a : ℝ) := by exact_mod_cast (by omega : 0 < a)
      calc (a : ℝ) = (2 : ℝ) ^ Real.logb 2 (a : ℝ) :=
            (Real.rpow_logb (by norm_num : (0 : ℝ) < 2) (by norm_num : (2 : ℝ) ≠ 1) ha_pos).symm
        _ ≤ (2 : ℝ) ^ (Nat.ceil (Real.logb 2 (a : ℝ)) : ℝ) :=
            Real.rpow_le_rpow_of_exponent_le (by norm_num) hlog
    rw [Real.rpow_natCast] at hpow
    exact_mod_cast hpow
  · rw [Nat.ceil_le]
    have ha_le : a ≤ 2 ^ Nat.clog 2 a := Nat.le_pow_clog (by omega : 1 < 2) a
    have ha_pos : (0 : ℝ) < (a : ℝ) := by exact_mod_cast (by omega : 0 < a)
    have h1 : Real.logb 2 (a : ℝ) ≤ Real.logb 2 ((2 : ℝ) ^ (Nat.clog 2 a : ℝ)) := by
      apply Real.logb_le_logb_of_le (by norm_num) ha_pos
      rw [Real.rpow_natCast]
      exact_mod_cast ha_le
    rwa [Real.logb_rpow (by norm_num : (0 : ℝ) < 2) (by norm_num : (2 : ℝ) ≠ 1)] at h1

/-- **Lemma 4 (Projection for $\Pi_3$ at Doubly-Logarithmic Dimension, `PROOF.md` L131–154):**
For all integers `k ≥ 2`, `a ≥ 1`, `t ≥ 1`, `n ≥ a * t`, and `d ≥ k * (1 + Nat.clog 2 a)`,
`(fun x => !(HtableFlat a k t x)) ≤_proj kOVFlat k n d`. -/
theorem lemma4_pi3_projection {k a t n d : ℕ} (hk : 2 ≤ k) (ha : 1 ≤ a) (ht : 1 ≤ t)
    (hn : a * t ≤ n) (hd : k * (1 + Nat.clog 2 a) ≤ d) :
    IsProjection (fun x : HVar a k t → Bool => !(HtableFlat a k t x)) (kOVFlat k n d) := by
  let m : ℕ := Nat.clog 2 a
  have hdm : k * (1 + m) ≤ d := hd
  have ha_pow : a ≤ 2 ^ m := Nat.le_pow_clog (by omega : 1 < 2) a
  -- Map list index `j : Fin n` to `(u, r) : Fin a × Fin t` (repeating `(0, 0)` on padding `j ≥ a * t`)
  let decodeU : Fin n → Fin a := fun j =>
    if h : j.val < a * t then
      ⟨j.val / t, (Nat.div_lt_iff_lt_mul (by omega)).mpr (by simpa [mul_comm] using h)⟩
    else ⟨0, ha⟩
  let decodeR : Fin n → Fin t := fun j =>
    if j.val < a * t then ⟨j.val % t, Nat.mod_lt _ (by omega)⟩ else ⟨0, ht⟩
  let ρ : Projection (HVar a k t) (kOVVar k n d) := fun ⟨i, j, q⟩ =>
    let u := decodeU j
    let r := decodeR j
    if h1 : q.val < k * m then
      have hmpos : 0 < m := by
        by_contra hm0
        have : m = 0 := by omega
        rw [this, mul_zero] at h1; omega
      let p : Fin k := ⟨q.val / m, (Nat.div_lt_iff_lt_mul hmpos).mpr (by simpa [mul_comm] using h1)⟩
      let b : ℕ := q.val % m
      if i = p then ProjAtom.const (Nat.testBit u.val b)
      else if i = cycSucc (by omega) p then ProjAtom.const (!(Nat.testBit u.val b))
      else ProjAtom.const true
    else if h2 : q.val < k * m + k then
      let p : Fin k := ⟨q.val - k * m, by omega⟩
      if i = p then ProjAtom.lit (u, i, r) true else ProjAtom.const true
    else
      ProjAtom.const false
  refine ⟨ρ, fun x => ?_⟩
  unfold HtableFlat Htable kOVFlat kOV
  refine Bool.eq_iff_iff.mpr ?_
  rw [Bool.not_eq_true', decide_eq_false_iff_not, decide_eq_true_iff]
  push Not
  constructor
  · rintro ⟨u, hu⟩
    -- For each `i : Fin k`, pick `r i : Fin t` with `x (u, i, r i) = false`
    have hex_r : ∀ i : Fin k, ∃ r : Fin t, x (u, i, r) = false := fun i => by
      rcases hu i with ⟨r, hr⟩
      exact ⟨r, Bool.eq_false_iff.mpr hr⟩
    choose r hr using hex_r
    let j : Fin k → Fin n := fun i =>
      ⟨u.val * t + (r i).val, by
        have hu' := u.isLt; have hr' := (r i).isLt
        have : u.val * t + (r i).val < a * t := by
          calc u.val * t + (r i).val < u.val * t + t := by omega
            _ = (u.val + 1) * t := by ring
            _ ≤ a * t := Nat.mul_le_mul_right t (by omega)
        omega⟩
    have hdecU : ∀ i : Fin k, decodeU (j i) = u := by
      intro i
      have hlt : (j i).val < a * t := by
        have hu' := u.isLt; have hr' := (r i).isLt
        dsimp only [j]
        calc u.val * t + (r i).val < u.val * t + t := by omega
          _ = (u.val + 1) * t := by ring
          _ ≤ a * t := Nat.mul_le_mul_right t (by omega)
      simp only [decodeU, hlt, ↓reduceDIte]
      apply Fin.ext
      dsimp only [j]
      rw [mul_comm, Nat.mul_add_div (by omega : 0 < t), Nat.div_eq_of_lt (r i).isLt, add_zero]
    have hdecR : ∀ i : Fin k, decodeR (j i) = r i := by
      intro i
      have hlt : (j i).val < a * t := by
        have hu' := u.isLt; have hr' := (r i).isLt
        dsimp only [j]
        calc u.val * t + (r i).val < u.val * t + t := by omega
          _ = (u.val + 1) * t := by ring
          _ ≤ a * t := Nat.mul_le_mul_right t (by omega)
      simp only [decodeR, hlt, ↓reduceIte]
      apply Fin.ext
      dsimp only [j]
      rw [mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt (r i).isLt]
    refine ⟨j, fun q => ?_⟩
    by_cases h1 : q.val < k * m
    · have hmpos : 0 < m := by
        by_contra hm0
        have hm_eq : m = 0 := by omega
        rw [hm_eq, mul_zero] at h1
        omega
      let p : Fin k := ⟨q.val / m, (Nat.div_lt_iff_lt_mul hmpos).mpr (by simpa [mul_comm] using h1)⟩
      let b : ℕ := q.val % m
      cases hb : Nat.testBit u.val b
      · refine ⟨p, ?_⟩
        dsimp only [evalProj, ρ, p, b]
        simp only [h1, ↓reduceDIte, ↓reduceIte, hdecU, evalProjAtom]
        exact hb
      · refine ⟨cycSucc (by omega) p, ?_⟩
        have hne : cycSucc (by omega) p ≠ p := cycSucc_ne hk p
        dsimp only [p] at hne
        dsimp only [evalProj, ρ, p, b]
        simp only [h1, ↓reduceDIte, hne, ↓reduceIte, hdecU, evalProjAtom]
        rw [hb]; rfl
    · by_cases h2 : q.val < k * m + k
      · let p : Fin k := ⟨q.val - k * m, by omega⟩
        refine ⟨p, ?_⟩
        dsimp only [evalProj, ρ, p]
        simp only [h1, h2, ↓reduceDIte, ↓reduceIte, hdecU, hdecR, evalProjAtom]
        exact hr p
      · refine ⟨⟨0, by omega⟩, ?_⟩
        simp [evalProj, ρ, h1, h2, evalProjAtom]
  · rintro ⟨j, hj⟩
    let u : Fin k → Fin a := fun i => decodeU (j i)
    let r : Fin k → Fin t := fun i => decodeR (j i)
    -- Step 1: Agreement block forces `u i = u 0` for all `i : Fin k`
    have hu_eq : ∀ i : Fin k, u i = u ⟨0, by omega⟩ := by
      intro i
      apply Fin.ext
      apply Nat.eq_of_testBit_eq
      intro b
      by_cases hbm : b < m
      · apply cyclic_imp_eq (by omega : 1 ≤ k) (fun p => Nat.testBit (u p).val b)
        intro p hp
        have hqlt : p.val * m + b < k * m := by
          have hp' := p.isLt
          calc p.val * m + b < p.val * m + m := by omega
            _ = (p.val + 1) * m := by ring
            _ ≤ k * m := Nat.mul_le_mul_right m (by omega)
        have hqd : p.val * m + b < d := by
          have : k * m + k = k * (1 + m) := by ring
          omega
        let q : Fin d := ⟨p.val * m + b, hqd⟩
        rcases hj q with ⟨i', hi'⟩
        have hmpos : 0 < m := by omega
        have hdiv : q.val / m = p.val := by
          dsimp only [q]
          rw [mul_comm, Nat.mul_add_div hmpos, Nat.div_eq_of_lt hbm, add_zero]
        have hmod : q.val % m = b := by
          dsimp only [q]
          rw [mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hbm]
        have hqlt' : q.val < k * m := hqlt
        have hp_eq : (⟨q.val / m, (Nat.div_lt_iff_lt_mul hmpos).mpr (by simpa [mul_comm] using hqlt')⟩ :
            Fin k) = p := Fin.ext hdiv
        simp only [evalProj, ρ, hqlt', ↓reduceDIte, hp_eq, hmod] at hi'
        by_cases h1' : i' = p
        · subst h1'
          simp only [↓reduceIte, evalProjAtom] at hi'
          change Nat.testBit (u i').val b = false at hi'
          rw [hp] at hi'; cases hi'
        · by_cases h2' : i' = cycSucc (by omega) p
          · subst h2'
            simp only [h1', ↓reduceIte, evalProjAtom, Bool.not_eq_false'] at hi'
            exact hi'
          · simp [h1', h2', evalProjAtom] at hi'
      · have h1 : Nat.testBit (u i).val b = false :=
          Nat.testBit_lt_two_pow (lt_of_lt_of_le (lt_of_lt_of_le (u i).isLt ha_pow)
            (Nat.pow_le_pow_right (by omega) (by omega)))
        have h2 : Nat.testBit (u ⟨0, by omega⟩).val b = false :=
          Nat.testBit_lt_two_pow (lt_of_lt_of_le (lt_of_lt_of_le (u ⟨0, by omega⟩).isLt ha_pow)
            (Nat.pow_le_pow_right (by omega) (by omega)))
        rw [h1, h2]
    -- Step 2: Zero-check block gives `x (u 0, p, r p) = false` for every `p : Fin k`
    refine ⟨u ⟨0, by omega⟩, fun p => ?_⟩
    have hq1 : ¬ (k * m + p.val < k * m) := by omega
    have hq2 : k * m + p.val < k * m + k := by have := p.isLt; omega
    have hqd : k * m + p.val < d := by
      have : k * m + k = k * (1 + m) := by ring
      omega
    let q : Fin d := ⟨k * m + p.val, hqd⟩
    rcases hj q with ⟨i', hi'⟩
    have hq1' : ¬ (q.val < k * m) := hq1
    have hq2' : q.val < k * m + k := hq2
    have hsub : (⟨q.val - k * m, by dsimp [q]; omega⟩ : Fin k) = p :=
      Fin.ext (by dsimp [q]; omega)
    simp only [evalProj, ρ, hq1', hq2', ↓reduceDIte, hsub] at hi'
    by_cases h1' : i' = p
    · subst h1'
      simp only [↓reduceIte, evalProjAtom] at hi'
      refine ⟨r i', ?_⟩
      change x (u i', i', r i') = false at hi'
      rw [hu_eq i'] at hi'
      simp [hi']
    · simp [h1', evalProjAtom] at hi'

/-! ## Section 6: Theorem 1 — Depth-3 Gate Lower Bounds & $h = 3$ of Question 9.2 -/

/-- Bernoulli's inequality in the form `2 < (k / (k - 1))^k` for all `k ≥ 2` (`PROOF.md` L163). -/
lemma bernoulli_k_over_k_sub_one {k : ℕ} (hk : 2 ≤ k) :
    (2 : ℝ) < ((k : ℝ) / ((k : ℝ) - 1)) ^ k := by
  have hk1 : (0 : ℝ) < (k : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    linarith
  have hdiv : (k : ℝ) / ((k : ℝ) - 1) = 1 + 1 / ((k : ℝ) - 1) := by
    field_simp [ne_of_gt hk1]; ring
  rw [hdiv]
  have hnn : (0 : ℝ) ≤ 1 / ((k : ℝ) - 1) := by positivity
  have hbern : 1 + (k : ℝ) * (1 / ((k : ℝ) - 1)) ≤ (1 + 1 / ((k : ℝ) - 1)) ^ k :=
    one_add_mul_le_pow (by linarith) k
  have hgt : (2 : ℝ) < 1 + (k : ℝ) * (1 / ((k : ℝ) - 1)) := by
    have h1 : (1 : ℝ) < (k : ℝ) / ((k : ℝ) - 1) := by
      rw [one_lt_div hk1]; linarith
    calc (2 : ℝ) = 1 + 1 := by norm_num
      _ < 1 + (k : ℝ) / ((k : ℝ) - 1) := by linarith
      _ = 1 + (k : ℝ) * (1 / ((k : ℝ) - 1)) := by ring
  exact lt_of_lt_of_le hgt hbern

/-- **Theorem 1, Part 1 ($\Sigma_3$ Gate Lower Bound, `PROOF.md` L37–38, L158–160):**
For `k ≥ 2, n ≥ 2, d ≥ 2 * k`, `t = min n (d / k) ≥ 2`, `w = ⌊(k log₂ n) / log₂ t⌋ ≤ n`,
every depth-$\le 3$ top-`OR` De Morgan circuit `C` computing `kOVFlat k n d` satisfies
`(n / w)^k < G(C)`. -/
theorem theorem1_part1_sigma3 {k n d : ℕ} (hk : 2 ≤ k) (hn : 2 ≤ n) (hd : 2 * k ≤ d)
    (C : DeMorganCircuit (kOVVar k n d))
    (hdepth : C.depth ≤ 3) (htop : C.hasTopKind .or)
    (heval : ∀ x, C.eval x = kOVFlat k n d x)
    (hw_le : Nat.floor (((k : ℝ) * Real.logb 2 (n : ℝ)) /
        Real.logb 2 ((min n (d / k) : ℕ) : ℝ)) ≤ n) :
    let t : ℕ := min n (d / k)
    let w : ℕ := Nat.floor (((k : ℝ) * Real.logb 2 (n : ℝ)) / Real.logb 2 (t : ℝ))
    ((n : ℝ) / (w : ℝ)) ^ k < (C.numGates : ℝ) := by
  dsimp only
  let t : ℕ := min n (d / k)
  let w : ℕ := Nat.floor (((k : ℝ) * Real.logb 2 (n : ℝ)) / Real.logb 2 (t : ℝ))
  have ht2 : 2 ≤ t := by
    have hdk : 2 ≤ d / k := (Nat.le_div_iff_mul_le (by omega)).mpr hd
    exact le_min hn hdk
  have htn : t ≤ n := min_le_left _ _
  have hkt_le : k * t ≤ d := by
    have : t ≤ d / k := min_le_right _ _
    calc k * t ≤ k * (d / k) := Nat.mul_le_mul_left k this
      _ ≤ d := Nat.mul_div_le d k
  have hlogt_pos : 0 < Real.logb 2 (t : ℝ) :=
    Real.logb_pos (by norm_num : (1 : ℝ) < 2) (by exact_mod_cast (by omega : 1 < t))
  have hlogt_le_logn : Real.logb 2 (t : ℝ) ≤ Real.logb 2 (n : ℝ) :=
    Real.logb_le_logb_of_le (by norm_num) (by exact_mod_cast (by omega : 0 < t))
      (by exact_mod_cast htn)
  have hratio_ge : (2 : ℝ) ≤ ((k : ℝ) * Real.logb 2 (n : ℝ)) / Real.logb 2 (t : ℝ) := by
    rw [le_div_iff₀ hlogt_pos]
    have hk2 : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    nlinarith
  have hw2 : 2 ≤ w := Nat.le_floor hratio_ge
  have hw1 : 1 ≤ w := by omega
  have _ := hw_le
  -- Substitute Lemma 3 projection into `C`
  rcases lemma3_sigma3_projection (k := k) (n := n) (t := t) (d := d) hk (by omega) (by omega) hkt_le with ⟨ρ, hρ⟩
  let C' := C.substProj ρ
  have hC'_eval : ∀ x, C'.eval x = HtableFlat k n t x := fun x => by
    rw [DeMorganCircuit.substProj_eval, heval, ← hρ x]
  have hlb := (lemma2_htable_sigma3_lb (by omega : 1 ≤ k) (by omega : 1 ≤ n) ht2 hw1 C'
    (by rw [DeMorganCircuit.substProj_depth]; exact hdepth)
    (DeMorganCircuit.substProj_hasTopKind C ρ htop) hC'_eval).2
  rw [DeMorganCircuit.substProj_numGates] at hlb
  -- Show `(n / w)^k ≤ t^(w + 1)`
  have htw_gt : (n : ℝ) ^ k < (t : ℝ) ^ (w + 1) := by
    have hlt_w : ((k : ℝ) * Real.logb 2 (n : ℝ)) / Real.logb 2 (t : ℝ) < ((w + 1 : ℕ) : ℝ) := by
      push_cast; exact Nat.lt_floor_add_one _
    have hmul : (k : ℝ) * Real.logb 2 (n : ℝ) < ((w + 1 : ℕ) : ℝ) * Real.logb 2 (t : ℝ) :=
      (div_lt_iff₀ hlogt_pos).mp hlt_w
    have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (by omega : 0 < n)
    have ht_pos : (0 : ℝ) < (t : ℝ) := by exact_mod_cast (by omega : 0 < t)
    have hpow : (2 : ℝ) ^ ((k : ℝ) * Real.logb 2 (n : ℝ)) <
        (2 : ℝ) ^ (((w + 1 : ℕ) : ℝ) * Real.logb 2 (t : ℝ)) :=
      Real.rpow_lt_rpow_of_exponent_lt (by norm_num) hmul
    have hlhs : (2 : ℝ) ^ ((k : ℝ) * Real.logb 2 (n : ℝ)) = (n : ℝ) ^ k := by
      rw [mul_comm, Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2),
        Real.rpow_logb (by norm_num) (by norm_num) hn_pos, Real.rpow_natCast]
    have hrhs : (2 : ℝ) ^ (((w + 1 : ℕ) : ℝ) * Real.logb 2 (t : ℝ)) = (t : ℝ) ^ (w + 1) := by
      rw [mul_comm, Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2),
        Real.rpow_logb (by norm_num) (by norm_num) ht_pos, Real.rpow_natCast]
    rwa [hlhs, hrhs] at hpow
  have hnw_le : ((n : ℝ) / (w : ℝ)) ^ k ≤ (n : ℝ) ^ k := by
    apply pow_le_pow_left₀ (by positivity)
    exact div_le_self (by positivity) (by exact_mod_cast hw1)
  exact lt_of_le_of_lt (le_min (le_of_lt (lt_of_le_of_lt hnw_le htw_gt)) le_rfl) hlb

/-- **Theorem 1, Part 1 (Constant-Dimension `t = 2` Corollary, `PROOF.md` L40, L160):**
For every `d ≥ 2 * k` and `w₀ = ⌊k log₂ n⌋ ≤ n`, every depth-$\le 3$ top-`OR` circuit computing
`kOVFlat k n d` satisfies `(n / w₀)^k < G(C)`. -/
theorem theorem1_part1_sigma3_const_dim {k n d : ℕ} (hk : 2 ≤ k) (hn : 2 ≤ n) (hd : 2 * k ≤ d)
    (C : DeMorganCircuit (kOVVar k n d))
    (hdepth : C.depth ≤ 3) (htop : C.hasTopKind .or)
    (heval : ∀ x, C.eval x = kOVFlat k n d x)
    (hw_le : Nat.floor ((k : ℝ) * Real.logb 2 (n : ℝ)) ≤ n) :
    ((n : ℝ) / (Nat.floor ((k : ℝ) * Real.logb 2 (n : ℝ)) : ℝ)) ^ k < (C.numGates : ℝ) := by
  let w : ℕ := Nat.floor ((k : ℝ) * Real.logb 2 (n : ℝ))
  have hlogn_ge : (1 : ℝ) ≤ Real.logb 2 (n : ℝ) := by
    have : Real.logb 2 2 ≤ Real.logb 2 (n : ℝ) :=
      Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by exact_mod_cast hn)
    simpa [Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2)] using this
  have _ := hw_le
  have hw2 : 2 ≤ w := Nat.le_floor (by
    push_cast
    have hk2 : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    nlinarith)
  rcases lemma3_sigma3_projection (k := k) (n := n) (t := 2) (d := d) hk (by omega) (by omega) (by omega) with ⟨ρ, hρ⟩
  let C' := C.substProj ρ
  have hC'_eval : ∀ x, C'.eval x = HtableFlat k n 2 x := fun x => by
    rw [DeMorganCircuit.substProj_eval, heval, ← hρ x]
  have hlb := (lemma2_htable_sigma3_lb (by omega : 1 ≤ k) (by omega : 1 ≤ n) le_rfl (by omega : 1 ≤ w)
    C' (by rw [DeMorganCircuit.substProj_depth]; exact hdepth)
    (DeMorganCircuit.substProj_hasTopKind C ρ htop) hC'_eval).2
  rw [DeMorganCircuit.substProj_numGates] at hlb
  have h2w_gt : (n : ℝ) ^ k < (2 : ℝ) ^ (w + 1) := by
    have hlt_w : (k : ℝ) * Real.logb 2 (n : ℝ) < ((w + 1 : ℕ) : ℝ) := by
      push_cast; exact Nat.lt_floor_add_one _
    have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (by omega : 0 < n)
    have hpow : (2 : ℝ) ^ ((k : ℝ) * Real.logb 2 (n : ℝ)) < (2 : ℝ) ^ ((w + 1 : ℕ) : ℝ) :=
      Real.rpow_lt_rpow_of_exponent_lt (by norm_num) hlt_w
    have hlhs : (2 : ℝ) ^ ((k : ℝ) * Real.logb 2 (n : ℝ)) = (n : ℝ) ^ k := by
      rw [mul_comm, Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2),
        Real.rpow_logb (by norm_num) (by norm_num) hn_pos, Real.rpow_natCast]
    rw [hlhs, Real.rpow_natCast] at hpow
    exact hpow
  have hnw_le : ((n : ℝ) / (w : ℝ)) ^ k ≤ (n : ℝ) ^ k := by
    apply pow_le_pow_left₀ (by positivity)
    exact div_le_self (by positivity) (by exact_mod_cast (by omega : 1 ≤ w))
  exact lt_of_le_of_lt (le_min (le_of_lt (lt_of_le_of_lt hnw_le h2w_gt)) le_rfl) hlb

/-- **Theorem 1, Part 2 ($\Pi_3$ Gate Lower Bound at Doubly-Logarithmic Dimension, `PROOF.md` L42–45, L162–167):**
With `a = k * ⌈k log₂ n⌉` and `d₀ = k * (1 + ⌈log₂ a⌉)`, whenever `2 * a ≤ n` and `d₀ ≤ d`,
every depth-$\le 3$ top-`AND` circuit computing `kOVFlat k n d` satisfies `⌊n / a⌋^k < G(C)`. -/
theorem theorem1_part2_pi3 {k n d : ℕ} (hk : 2 ≤ k) (hn : 2 ≤ n)
    (C : DeMorganCircuit (kOVVar k n d))
    (hdepth : C.depth ≤ 3) (htop : C.hasTopKind .and)
    (heval : ∀ x, C.eval x = kOVFlat k n d x)
    (hn_ge : 2 * (k * Nat.ceil ((k : ℝ) * Real.logb 2 (n : ℝ))) ≤ n)
    (hd_ge : k * (1 + Nat.ceil (Real.logb 2 ((k * Nat.ceil ((k : ℝ) * Real.logb 2 (n : ℝ)) : ℕ) : ℝ))) ≤ d) :
    (n / (k * Nat.ceil ((k : ℝ) * Real.logb 2 (n : ℝ)))) ^ k < C.numGates := by
  let c_log : ℕ := Nat.ceil ((k : ℝ) * Real.logb 2 (n : ℝ))
  let a : ℕ := k * c_log
  let t : ℕ := n / a
  have hlogn_ge : (1 : ℝ) ≤ Real.logb 2 (n : ℝ) := by
    have : Real.logb 2 2 ≤ Real.logb 2 (n : ℝ) :=
      Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by exact_mod_cast hn)
    simpa [Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2)] using this
  have hclog_ge : 2 ≤ c_log := by
    have hk2 : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    have h2 : (2 : ℝ) ≤ (k : ℝ) * Real.logb 2 (n : ℝ) := by nlinarith
    have hle : (2 : ℝ) ≤ (c_log : ℝ) := le_trans h2 (Nat.le_ceil _)
    exact_mod_cast hle
  have ha4 : 4 ≤ a := by
    calc 4 = 2 * 2 := rfl
      _ ≤ k * c_log := Nat.mul_le_mul hk hclog_ge
  have ht2 : 2 ≤ t := (Nat.le_div_iff_mul_le (by omega : 0 < a)).mpr (by simpa [mul_comm] using hn_ge)
  have hat_le : a * t ≤ n := Nat.mul_div_le n a
  have ht_lt_n : t < n := Nat.div_lt_self (by omega) (by omega : 1 < a)
  have hd_clog : k * (1 + Nat.clog 2 a) ≤ d := by
    rw [natClog2_eq_ceil_logb (by omega : 1 ≤ a)]
    exact hd_ge
  -- Substitute Lemma 4 projection and take De Morgan dual
  rcases lemma4_pi3_projection hk (by omega : 1 ≤ a) (by omega : 1 ≤ t) hat_le hd_clog with ⟨ρ, hρ⟩
  let C₁ := C.substProj ρ
  let C₂ := C₁.dual
  have hC₂_eval : ∀ x, C₂.eval x = HtableFlat a k t x := fun x => by
    rw [DeMorganCircuit.dual_eval, DeMorganCircuit.substProj_eval, heval, ← hρ x, Bool.not_not]
  have hC₂_depth : C₂.depth ≤ 3 := by
    rw [DeMorganCircuit.dual_depth, DeMorganCircuit.substProj_depth]; exact hdepth
  have hC₂_top : C₂.hasTopKind .or :=
    DeMorganCircuit.dual_hasTopKind C₁ (DeMorganCircuit.substProj_hasTopKind C ρ htop)
  have hlb := (lemma2_htable_sigma3_lb (by omega : 1 ≤ a) (by omega : 1 ≤ k) ht2
    (by omega : 1 ≤ k - 1) C₂ hC₂_depth hC₂_top hC₂_eval).2
  rw [DeMorganCircuit.dual_numGates, DeMorganCircuit.substProj_numGates] at hlb
  have hksub : k - 1 + 1 = k := by omega
  rw [hksub] at hlb
  -- Compare `t^k < n^k < (k / (k - 1))^a` using Bernoulli's inequality
  have hbern := bernoulli_k_over_k_sub_one hk
  have hpow_a : (n : ℝ) ^ k < ((k : ℝ) / ((k - 1 : ℕ) : ℝ)) ^ a := by
    have hcast : ((k - 1 : ℕ) : ℝ) = (k : ℝ) - 1 := by
      rw [Nat.cast_sub (by omega : 1 ≤ k), Nat.cast_one]
    rw [hcast]
    have h1 : (2 : ℝ) ^ c_log < (((k : ℝ) / ((k : ℝ) - 1)) ^ k) ^ c_log :=
      pow_lt_pow_left₀ hbern (by norm_num) (by omega : c_log ≠ 0)
    rw [← pow_mul] at h1
    have h2 : (n : ℝ) ^ k ≤ (2 : ℝ) ^ c_log := by
      have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (by omega : 0 < n)
      have hceil : (k : ℝ) * Real.logb 2 (n : ℝ) ≤ (c_log : ℝ) := Nat.le_ceil _
      have hp : (2 : ℝ) ^ ((k : ℝ) * Real.logb 2 (n : ℝ)) ≤ (2 : ℝ) ^ (c_log : ℝ) :=
        Real.rpow_le_rpow_of_exponent_le (by norm_num) hceil
      have hlhs : (2 : ℝ) ^ ((k : ℝ) * Real.logb 2 (n : ℝ)) = (n : ℝ) ^ k := by
        rw [mul_comm, Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2),
          Real.rpow_logb (by norm_num) (by norm_num) hn_pos, Real.rpow_natCast]
      rw [hlhs, Real.rpow_natCast] at hp
      exact hp
    exact lt_of_le_of_lt h2 h1
  have htk_lt : (t : ℝ) ^ k < (n : ℝ) ^ k :=
    pow_lt_pow_left₀ (by exact_mod_cast ht_lt_n) (by positivity) (by omega : k ≠ 0)
  have hstrict : (t : ℝ) ^ k < (C.numGates : ℝ) :=
    lt_of_le_of_lt (le_min le_rfl (le_of_lt (lt_trans htk_lt hpow_a))) hlb
  exact_mod_cast hstrict

/-- No depth-`0` circuit (constant or single literal) can compute `k-OV_{n, d}` for `k ≥ 2, n ≥ 2, d ≥ 1`
(`PROOF.md` L169). -/
lemma kOV_not_depth_zero {k n d : ℕ} (hk : 2 ≤ k) (hn : 2 ≤ n) (hd : 1 ≤ d)
    (C : DeMorganCircuit (kOVVar k n d))
    (heval : ∀ x, C.eval x = kOVFlat k n d x) :
    ∃ g : Fin C.numGates, C.out = Wire.gate g := by
  have h_all_true : kOVFlat k n d (fun _ => true) = false := by
    unfold kOVFlat kOV
    rw [decide_eq_false_iff_not]
    rintro ⟨j, hj⟩
    rcases hj ⟨0, hd⟩ with ⟨i, hi⟩
    cases hi
  have h_all_false : kOVFlat k n d (fun _ => false) = true := by
    unfold kOVFlat kOV
    rw [decide_eq_true_iff]
    exact ⟨fun _ => ⟨0, by omega⟩, fun _ => ⟨⟨0, by omega⟩, rfl⟩⟩
  cases hout : C.out with
  | gate g => exact ⟨g, rfl⟩
  | const b =>
    cases b
    · have := heval (fun _ => false)
      simp [DeMorganCircuit.eval, DeMorganCircuit.evalWire, hout, DeMorganCircuit.evalWireAux,
        h_all_false] at this
    · have := heval (fun _ => true)
      simp [DeMorganCircuit.eval, DeMorganCircuit.evalWire, hout, DeMorganCircuit.evalWireAux,
        h_all_true] at this
  | lit v pos =>
    cases pos
    · rcases v with ⟨i₀, j₀, q₀⟩
      let j₁ : Fin n := ⟨(j₀.val + 1) % n, Nat.mod_lt _ (by omega)⟩
      have hjne : j₁ ≠ j₀ := by
        intro eq
        have hv : (j₀.val + 1) % n = j₀.val := congrArg Fin.val eq
        have hlt := j₀.isLt
        by_cases hlast : j₀.val + 1 < n
        · rw [Nat.mod_eq_of_lt hlast] at hv; omega
        · have : j₀.val + 1 = n := by omega
          rw [this, Nat.mod_self] at hv; omega
      let x : kOVVar k n d → Bool := fun p => decide (p.2.1 ≠ j₁)
      have hx_ov : kOVFlat k n d x = true := by
        unfold kOVFlat kOV
        rw [decide_eq_true_iff]
        exact ⟨fun _ => j₁, fun _ => ⟨⟨0, by omega⟩, by simp [x]⟩⟩
      have hthis := heval x
      rw [hx_ov] at hthis
      simp [DeMorganCircuit.eval, DeMorganCircuit.evalWire, hout, DeMorganCircuit.evalWireAux,
        x, hjne.symm] at hthis
    · have := heval (fun _ => true)
      simp [DeMorganCircuit.eval, DeMorganCircuit.evalWire, hout, DeMorganCircuit.evalWireAux,
        h_all_true] at this

/-- **Theorem 1, Part 3 (All Depth-$\le 3$ Circuits, `PROOF.md` L46–47, L169–172):**
For EVERY `k ≥ 2`, `n ≥ 2` with `n ≥ 2a` (`a = k ⌈k log₂ n⌉`), and EVERY dimension
`d ≥ d₀(k, n) = k(1 + ⌈log₂ a⌉)`, EVERY depth-$\le 3$ De Morgan circuit `C` computing
`kOVFlat k n d` satisfies `⌊n / a⌋^k < C.numGates`. -/
theorem theorem1_part3_all_depth3 {k n d : ℕ} (hk : 2 ≤ k) (hn : 2 ≤ n)
    (C : DeMorganCircuit (kOVVar k n d))
    (hdepth : C.depth ≤ 3)
    (heval : ∀ x, C.eval x = kOVFlat k n d x)
    (hn_ge : 2 * (k * Nat.ceil ((k : ℝ) * Real.logb 2 (n : ℝ))) ≤ n)
    (hd_ge : k * (1 + Nat.ceil (Real.logb 2 ((k * Nat.ceil ((k : ℝ) * Real.logb 2 (n : ℝ)) : ℕ) : ℝ))) ≤ d) :
    (n / (k * Nat.ceil ((k : ℝ) * Real.logb 2 (n : ℝ)))) ^ k < C.numGates := by
  let c_log : ℕ := Nat.ceil ((k : ℝ) * Real.logb 2 (n : ℝ))
  let a : ℕ := k * c_log
  have hlogn_ge : (1 : ℝ) ≤ Real.logb 2 (n : ℝ) := by
    have : Real.logb 2 2 ≤ Real.logb 2 (n : ℝ) :=
      Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by exact_mod_cast hn)
    simpa [Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2)] using this
  have hclog_ge : 2 ≤ c_log := by
    have hk2 : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    have h2 : (2 : ℝ) ≤ (k : ℝ) * Real.logb 2 (n : ℝ) := by nlinarith
    exact_mod_cast (le_trans h2 (Nat.le_ceil _))
  have ha4 : 4 ≤ a := by
    calc 4 = 2 * 2 := rfl
      _ ≤ k * c_log := Nat.mul_le_mul hk hclog_ge
  have hloga_ge : (2 : ℝ) ≤ Real.logb 2 (a : ℝ) := by
    have h4 : Real.logb 2 ((2 : ℝ) ^ (2 : ℕ)) ≤ Real.logb 2 (a : ℝ) :=
      Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by exact_mod_cast ha4)
    simpa [Real.logb_pow, Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2)] using h4
  have hceil_a : 2 ≤ Nat.ceil (Real.logb 2 (a : ℝ)) := by
    exact_mod_cast (le_trans hloga_ge (Nat.le_ceil _))
  have hd2k : 2 * k ≤ d := by
    have h3 : 2 * k ≤ k * (1 + Nat.ceil (Real.logb 2 (a : ℝ))) := by
      calc 2 * k = k * 2 := mul_comm 2 k
        _ ≤ k * (1 + Nat.ceil (Real.logb 2 (a : ℝ))) := Nat.mul_le_mul_left k (by omega)
    exact le_trans h3 hd_ge
  rcases kOV_not_depth_zero hk hn (by omega : 1 ≤ d) C heval with ⟨g, hout⟩
  cases hkind : (C.gates g).kind
  · -- Top `AND` gate -> Theorem 1 Part 2
    exact theorem1_part2_pi3 hk hn C hdepth ⟨g, hout, hkind⟩ heval hn_ge hd_ge
  · -- Top `OR` gate -> Theorem 1 Part 1 (`t = 2`)
    let w₀ : ℕ := Nat.floor ((k : ℝ) * Real.logb 2 (n : ℝ))
    have hw0_le_clog : w₀ ≤ c_log := Nat.floor_le_ceil _
    have hw0_le_a : w₀ ≤ a := le_trans hw0_le_clog (Nat.le_mul_of_pos_left c_log (by omega))
    have hw0_pos : 1 ≤ w₀ := Nat.le_floor (by
      push_cast
      have hk2 : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
      nlinarith)
    have h2a_le_n : 2 * a ≤ n := hn_ge
    have hsig := theorem1_part1_sigma3_const_dim hk hn hd2k C hdepth ⟨g, hout, hkind⟩ heval
      (le_trans hw0_le_a (by omega))
    have hdiv_le : ((n / a : ℕ) : ℝ) ≤ (n : ℝ) / (w₀ : ℝ) := by
      calc ((n / a : ℕ) : ℝ) ≤ (n : ℝ) / (a : ℝ) := Nat.cast_div_le
        _ ≤ (n : ℝ) / (w₀ : ℝ) :=
          div_le_div_of_nonneg_left (by positivity) (by exact_mod_cast (by omega : 0 < w₀))
            (by exact_mod_cast hw0_le_a)
    have hpow_le : (((n / a : ℕ) ^ k : ℕ) : ℝ) ≤ ((n : ℝ) / (w₀ : ℝ)) ^ k := by
      rw [Nat.cast_pow]
      exact pow_le_pow_left₀ (by positivity) hdiv_le k
    exact_mod_cast (lt_of_le_of_lt hpow_le hsig)

/-- Elementary subpolynomial bound on `log x`: for every `x > 0` and `α > 0`,
`Real.log x ≤ x ^ α / α`. -/
lemma log_le_rpow_div_self {x α : ℝ} (hx : 0 < x) (hα : 0 < α) :
    Real.log x ≤ x ^ α / α := by
  have h1 : Real.log (x ^ α) ≤ x ^ α := by
    have := Real.log_le_sub_one_of_pos (Real.rpow_pos_of_pos hx α)
    linarith
  rw [Real.log_rpow hx] at h1
  exact (le_div_iff₀' hα).mpr h1

/-- Elementary subpolynomial bound on `log₂ x`: for every `x > 0` and `α > 0`,
`Real.logb 2 x ≤ 2 * (x ^ α / α)`. -/
lemma logb2_le_two_mul_rpow_div {x α : ℝ} (hx : 0 < x) (hα : 0 < α) :
    Real.logb 2 x ≤ 2 * (x ^ α / α) := by
  have hlog2_ge : (1 : ℝ) / 2 ≤ Real.log 2 := by
    have h1 : (1 : ℝ) / 2 ≤ Real.exp (-(1 / 2 : ℝ)) := by
      linarith [Real.add_one_le_exp (-(1 / 2 : ℝ))]
    rw [Real.exp_neg] at h1
    have hexp : Real.exp ((1 : ℝ) / 2) ≤ 2 := by
      have hpos : 0 < Real.exp ((1 : ℝ) / 2) := Real.exp_pos _
      have hmul := mul_le_mul_of_nonneg_right h1 (le_of_lt hpos)
      rw [inv_mul_cancel₀ (ne_of_gt hpos)] at hmul
      linarith
    have := Real.log_le_log (Real.exp_pos _) hexp
    rwa [Real.log_exp] at this
  have hlog2_pos : (0 : ℝ) < Real.log 2 := by linarith
  rw [Real.logb, div_le_iff₀ hlog2_pos]
  have h1 := log_le_rpow_div_self hx hα
  have hnn : 0 ≤ x ^ α / α := by positivity
  nlinarith

/-- **Theorem 1 (Asymptotic Resolution of the $h = 3$ Case of Question 9.2, `PROOF.md` L48, L172):**
For EVERY fixed `k ≥ 2`, EVERY `ε > 0`, and EVERY `c > 0`, there exists `N₀ : ℕ` such that for
ALL `n ≥ N₀`, ALL dimensions `d ≥ ⌈c log₂ n⌉`, and ALL depth-$\le 3$ De Morgan circuits `C`
computing `kOVFlat k n d`, `G(C) > n^{k - ε}`. -/
theorem theorem1_question_9_2_h3 {k : ℕ} (hk : 2 ≤ k) {ε c : ℝ} (hε : 0 < ε) (hc : 0 < c) :
    ∃ N₀ : ℕ, ∀ (n d : ℕ), N₀ ≤ n → Nat.ceil (c * Real.logb 2 (n : ℝ)) ≤ d →
      ∀ (C : DeMorganCircuit (kOVVar k n d)), C.depth ≤ 3 →
        (∀ x, C.eval x = kOVFlat k n d x) →
        (n : ℝ) ^ ((k : ℝ) - ε) < (C.numGates : ℝ) := by
  -- Choose `α := min (ε / (2 * k)) (1 / 4) > 0`
  let α : ℝ := min (ε / (2 * (k : ℝ))) (1 / 4)
  have hk_pos : (0 : ℝ) < (k : ℝ) := by exact_mod_cast (by omega : 0 < k)
  have hα_pos : 0 < α := lt_min (by positivity) (by norm_num)
  have hα_le1 : α ≤ ε / (2 * (k : ℝ)) := min_le_left _ _
  have hα_le2 : α ≤ 1 / 4 := min_le_right _ _
  -- Linear upper constant `A_const` so `a(n) ≤ A_const * n^α` for all `n ≥ 2`
  let A_const : ℝ := (k : ℝ) * ((k : ℝ) * (2 / α) + 1)
  have hA_pos : 0 < A_const := by positivity
  -- Constant `B_const` so `d₀(k, n) ≤ c * log₂ n` once `log₂ n ≥ B_const`
  let C_log : ℝ := (k : ℝ) * ((k : ℝ) + 1)
  have hClog_pos : 0 < C_log := by positivity
  let M_dim : ℝ := (2 * (k : ℝ) * (2 + 4 * Real.sqrt C_log) / c + 1) ^ 2
  have hMdim_pos : 0 < M_dim := by positivity
  let N₁ : ℕ := max 4 (Nat.ceil ((4 * A_const) ^ (1 / α)) + 1)
  let N₂ : ℕ := Nat.ceil ((2 : ℝ) ^ M_dim) + 1
  refine ⟨max N₁ N₂, fun n d hn hd C hdepth heval => ?_⟩
  have hn4 : 4 ≤ n := le_trans (le_max_left _ _) (le_trans (le_max_left _ _) hn)
  have hn2 : 2 ≤ n := by omega
  have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (by omega : 0 < n)
  have hlogn_ge1 : (1 : ℝ) ≤ Real.logb 2 (n : ℝ) := by
    have : Real.logb 2 2 ≤ Real.logb 2 (n : ℝ) :=
      Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by exact_mod_cast hn2)
    simpa [Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2)] using this
  let c_log : ℕ := Nat.ceil ((k : ℝ) * Real.logb 2 (n : ℝ))
  let a : ℕ := k * c_log
  -- Bound `a ≤ A_const * n^α` and `a ≤ C_log * log₂ n`
  have ha_le_clog : (a : ℝ) ≤ C_log * Real.logb 2 (n : ℝ) := by
    have hcl : (c_log : ℝ) ≤ (k : ℝ) * Real.logb 2 (n : ℝ) + 1 :=
      le_of_lt (Nat.ceil_lt_add_one (by positivity))
    push_cast [a, C_log]
    nlinarith
  have ha_le_rpow : (a : ℝ) ≤ A_const * (n : ℝ) ^ α := by
    have hln : Real.logb 2 (n : ℝ) ≤ 2 * ((n : ℝ) ^ α / α) := logb2_le_two_mul_rpow_div hn_pos hα_pos
    have hcl : (c_log : ℝ) ≤ (k : ℝ) * Real.logb 2 (n : ℝ) + 1 :=
      le_of_lt (Nat.ceil_lt_add_one (by positivity))
    have hna_ge1 : (1 : ℝ) ≤ (n : ℝ) ^ α :=
      Real.one_le_rpow (by exact_mod_cast (by omega : 1 ≤ n)) (le_of_lt hα_pos)
    have hcl2 : (c_log : ℝ) ≤ ((k : ℝ) * (2 / α) + 1) * (n : ℝ) ^ α := by
      have : (k : ℝ) * Real.logb 2 (n : ℝ) ≤ (k : ℝ) * (2 / α) * (n : ℝ) ^ α := by
        have := mul_le_mul_of_nonneg_left hln (le_of_lt hk_pos)
        linarith [show (k : ℝ) * (2 * ((n : ℝ) ^ α / α)) = (k : ℝ) * (2 / α) * (n : ℝ) ^ α by ring]
      linarith
    push_cast [a, A_const]
    nlinarith
  -- Step 1: `4 * A_const ≤ n^α`, hence `2 * a ≤ n^(2α)` and `2 * a ≤ n`
  have h4A_le : 4 * A_const ≤ (n : ℝ) ^ α := by
    have hN1 : (4 * A_const) ^ (1 / α) ≤ (n : ℝ) := by
      have h1 : Nat.ceil ((4 * A_const) ^ (1 / α)) ≤ n := by
        have := le_trans (le_max_left N₁ N₂) hn
        have := le_trans (le_max_right 4 _) this
        omega
      exact le_trans (Nat.le_ceil _) (by exact_mod_cast h1)
    have hpow := Real.rpow_le_rpow (by positivity) hN1 (le_of_lt hα_pos)
    rw [← Real.rpow_mul (by positivity : (0 : ℝ) ≤ 4 * A_const), one_div_mul_cancel (ne_of_gt hα_pos),
      Real.rpow_one] at hpow
    exact hpow
  have h2a_le_rpow : (2 : ℝ) * (a : ℝ) ≤ (n : ℝ) ^ (2 * α) := by
    have h2α : (n : ℝ) ^ (2 * α) = (n : ℝ) ^ α * (n : ℝ) ^ α := by
      rw [two_mul, Real.rpow_add hn_pos]
    rw [h2α]
    have h1 : (2 : ℝ) * (a : ℝ) ≤ 2 * (A_const * (n : ℝ) ^ α) := by linarith
    have h2 : 2 * (A_const * (n : ℝ) ^ α) ≤ (4 * A_const) * (n : ℝ) ^ α := by
      have : 0 ≤ (n : ℝ) ^ α := by positivity
      nlinarith
    exact le_trans (le_trans h1 h2) (mul_le_mul_of_nonneg_right h4A_le (by positivity))
  have h2a_le_n : 2 * a ≤ n := by
    have h1 : (n : ℝ) ^ (2 * α) ≤ (n : ℝ) ^ (1 : ℝ) :=
      Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast (by omega : 1 ≤ n)) (by linarith)
    rw [Real.rpow_one] at h1
    have h2 : (2 : ℝ) * (a : ℝ) ≤ (n : ℝ) := le_trans h2a_le_rpow h1
    exact_mod_cast h2
  -- Step 2: `d₀(k, n) ≤ ⌈c log₂ n⌉ ≤ d`
  have hd0_le_d : k * (1 + Nat.ceil (Real.logb 2 (a : ℝ))) ≤ d := by
    have hlogn_ge_M : M_dim ≤ Real.logb 2 (n : ℝ) := by
      have hN2 : (2 : ℝ) ^ M_dim ≤ (n : ℝ) := by
        have h1 : Nat.ceil ((2 : ℝ) ^ M_dim) ≤ n := by
          have := le_trans (le_max_right N₁ N₂) hn; omega
        exact le_trans (Nat.le_ceil _) (by exact_mod_cast h1)
      have hlb := Real.logb_le_logb_of_le (b := 2) (by norm_num)
        (Real.rpow_pos_of_pos (by norm_num) M_dim) hN2
      rwa [Real.logb_rpow (by norm_num : (0 : ℝ) < 2) (by norm_num : (2 : ℝ) ≠ 1)] at hlb
    have ha_pos : (0 : ℝ) < (a : ℝ) := by
      have hc1 : 1 ≤ c_log := by
        have h1 : ((1 : ℕ) : ℝ) ≤ (k : ℝ) * Real.logb 2 (n : ℝ) := by
          push_cast
          have hk1 : (1 : ℝ) ≤ (k : ℝ) := by exact_mod_cast (by omega : 1 ≤ k)
          nlinarith
        exact_mod_cast (le_trans h1 (Nat.le_ceil _))
      exact_mod_cast (Nat.mul_pos (by omega : 0 < k) (by omega : 0 < c_log))
    have hloga_le : Real.logb 2 (a : ℝ) ≤ 4 * Real.sqrt C_log * Real.sqrt (Real.logb 2 (n : ℝ)) := by
      have h1 : Real.logb 2 (a : ℝ) ≤ 2 * ((a : ℝ) ^ ((1 : ℝ) / 2) / ((1 : ℝ) / 2)) :=
        logb2_le_two_mul_rpow_div ha_pos (by norm_num)
      rw [← Real.sqrt_eq_rpow] at h1
      have h2 : (a : ℝ) ^ ((1 : ℝ) / 2) ≤ (C_log * Real.logb 2 (n : ℝ)) ^ ((1 : ℝ) / 2) :=
        Real.rpow_le_rpow (by positivity) ha_le_clog (by norm_num)
      rw [← Real.sqrt_eq_rpow, ← Real.sqrt_eq_rpow, Real.sqrt_mul (le_of_lt hClog_pos)] at h2
      linarith
    have hsqrt_ge : 2 * (k : ℝ) * (2 + 4 * Real.sqrt C_log) / c + 1 ≤
        Real.sqrt (Real.logb 2 (n : ℝ)) := by
      have h1 := Real.sqrt_le_sqrt hlogn_ge_M
      rwa [Real.sqrt_sq (by positivity : 0 ≤ 2 * (k : ℝ) * (2 + 4 * Real.sqrt C_log) / c + 1)] at h1
    have hsqrt_pos : (1 : ℝ) ≤ Real.sqrt (Real.logb 2 (n : ℝ)) := by
      have := Real.sqrt_le_sqrt hlogn_ge1; simpa using this
    have hd0_real : ((k * (1 + Nat.ceil (Real.logb 2 (a : ℝ))) : ℕ) : ℝ) ≤
        c * Real.logb 2 (n : ℝ) := by
      have hca : (Nat.ceil (Real.logb 2 (a : ℝ)) : ℝ) ≤ Real.logb 2 (a : ℝ) + 1 := by
        have hnn : 0 ≤ Real.logb 2 (a : ℝ) := Real.logb_nonneg (by norm_num) (by
          have : 1 ≤ a := by
            have : 1 ≤ c_log := by
              have h1 : (1 : ℝ) ≤ (k : ℝ) * Real.logb 2 (n : ℝ) := by
                have hk1 : (1 : ℝ) ≤ (k : ℝ) := by exact_mod_cast (by omega : 1 ≤ k)
                nlinarith
              exact_mod_cast (le_trans h1 (Nat.le_ceil _))
            exact Nat.mul_pos (by omega) (by omega)
          exact_mod_cast this)
        exact le_of_lt (Nat.ceil_lt_add_one hnn)
      have hsq : Real.sqrt (Real.logb 2 (n : ℝ)) * Real.sqrt (Real.logb 2 (n : ℝ)) =
          Real.logb 2 (n : ℝ) := Real.mul_self_sqrt (by linarith)
      have hstep : (k : ℝ) * (2 + 4 * Real.sqrt C_log) * Real.sqrt (Real.logb 2 (n : ℝ)) ≤
          c * Real.logb 2 (n : ℝ) := by
        have h3 : 2 * (k : ℝ) * (2 + 4 * Real.sqrt C_log) ≤
            c * Real.sqrt (Real.logb 2 (n : ℝ)) := by
          have := (div_le_iff₀ hc).mp (show 2 * (k : ℝ) * (2 + 4 * Real.sqrt C_log) / c ≤
            Real.sqrt (Real.logb 2 (n : ℝ)) by linarith)
          linarith
        have h4 : (k : ℝ) * (2 + 4 * Real.sqrt C_log) ≤ c * Real.sqrt (Real.logb 2 (n : ℝ)) := by
          have : 0 ≤ (k : ℝ) * (2 + 4 * Real.sqrt C_log) := by positivity
          linarith
        calc (k : ℝ) * (2 + 4 * Real.sqrt C_log) * Real.sqrt (Real.logb 2 (n : ℝ))
            ≤ (c * Real.sqrt (Real.logb 2 (n : ℝ))) * Real.sqrt (Real.logb 2 (n : ℝ)) :=
              mul_le_mul_of_nonneg_right h4 (Real.sqrt_nonneg _)
          _ = c * (Real.sqrt (Real.logb 2 (n : ℝ)) * Real.sqrt (Real.logb 2 (n : ℝ))) := by ring
          _ = c * Real.logb 2 (n : ℝ) := by rw [hsq]
      push_cast
      have h2le : (2 : ℝ) ≤ 2 * Real.sqrt (Real.logb 2 (n : ℝ)) := by linarith
      nlinarith
    have hd0_le_ceil : k * (1 + Nat.ceil (Real.logb 2 (a : ℝ))) ≤
        Nat.ceil (c * Real.logb 2 (n : ℝ)) := by
      have : ((k * (1 + Nat.ceil (Real.logb 2 (a : ℝ))) : ℕ) : ℝ) ≤
          (Nat.ceil (c * Real.logb 2 (n : ℝ)) : ℝ) :=
        le_trans hd0_real (Nat.le_ceil _)
      exact_mod_cast this
    exact le_trans hd0_le_ceil hd
  -- Step 3: Apply Theorem 1 Part 3 and compare `n^(k - ε) ≤ ⌊n / a⌋^k < G(C)`
  have hpart3 := theorem1_part3_all_depth3 hk hn2 C hdepth heval h2a_le_n hd0_le_d
  have hfloor_ge : (n : ℝ) ^ (1 - ε / (k : ℝ)) ≤ ((n / a : ℕ) : ℝ) := by
    have ha_pos : (0 : ℝ) < (a : ℝ) := by
      have : 1 ≤ c_log := by
        have h1 : (1 : ℝ) ≤ (k : ℝ) * Real.logb 2 (n : ℝ) := by
          have hk1 : (1 : ℝ) ≤ (k : ℝ) := by exact_mod_cast (by omega : 1 ≤ k)
          nlinarith
        exact_mod_cast (le_trans h1 (Nat.le_ceil _))
      exact_mod_cast (Nat.mul_pos (by omega : 0 < k) (by omega : 0 < c_log))
    have hdiv_ge : (2 : ℝ) * (n : ℝ) ^ (1 - 2 * α) ≤ (n : ℝ) / (a : ℝ) := by
      rw [le_div_iff₀ ha_pos]
      have hmul : (n : ℝ) ^ (1 - 2 * α) * ((2 : ℝ) * (a : ℝ)) ≤
          (n : ℝ) ^ (1 - 2 * α) * (n : ℝ) ^ (2 * α) :=
        mul_le_mul_of_nonneg_left h2a_le_rpow (by positivity)
      rw [← Real.rpow_add hn_pos, sub_add_cancel, Real.rpow_one] at hmul
      linarith
    have hsub1 : (n : ℝ) / (a : ℝ) - 1 < ((n / a : ℕ) : ℝ) := by
      have hrem : n < a * (n / a + 1) := by
        have := Nat.lt_div_mul_add (a := n) (b := a) (by
          have : 0 < (a : ℝ) := ha_pos; exact_mod_cast this)
        linarith
      have hremr : (n : ℝ) < (a : ℝ) * (((n / a : ℕ) : ℝ) + 1) := by exact_mod_cast hrem
      have h1 : (n : ℝ) / (a : ℝ) < ((n / a : ℕ) : ℝ) + 1 := (div_lt_iff₀' ha_pos).mpr hremr
      linarith
    have hpow_ge1 : (1 : ℝ) ≤ (n : ℝ) ^ (1 - 2 * α) :=
      Real.one_le_rpow (by exact_mod_cast (by omega : 1 ≤ n)) (by linarith)
    have hexp_le : (n : ℝ) ^ (1 - ε / (k : ℝ)) ≤ (n : ℝ) ^ (1 - 2 * α) := by
      apply Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast (by omega : 1 ≤ n))
      have : 2 * α ≤ ε / (k : ℝ) := by
        have := mul_le_mul_of_nonneg_left hα_le1 (by norm_num : (0 : ℝ) ≤ 2)
        have hsimp : 2 * (ε / (2 * (k : ℝ))) = ε / (k : ℝ) := by field_simp [ne_of_gt hk_pos]
        linarith
      linarith
    linarith
  have hpow_k : (n : ℝ) ^ ((k : ℝ) - ε) ≤ (((n / a : ℕ) ^ k : ℕ) : ℝ) := by
    have h1 : ((n : ℝ) ^ (1 - ε / (k : ℝ))) ^ k ≤ ((n / a : ℕ) : ℝ) ^ k :=
      pow_le_pow_left₀ (by positivity) hfloor_ge k
    have h2 : ((n : ℝ) ^ (1 - ε / (k : ℝ))) ^ k = (n : ℝ) ^ ((k : ℝ) - ε) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (le_of_lt hn_pos)]
      congr 1
      field_simp [ne_of_gt hk_pos]
    rw [h2, ← Nat.cast_pow] at h1
    exact h1
  exact lt_of_le_of_lt hpow_k (by exact_mod_cast hpart3)

/-! ## Section 7: Theorem 2 — Explicit Matching $\Pi_3$ and $\Sigma_4$ Upper Bounds -/

section Theorem2

/-- Subsets of `Fin d` of size at least `2` (the subsets requiring bottom `AND` gates). -/
abbrev SubGe2 (d : ℕ) := { S : Finset (Fin d) // 2 ≤ S.card }

/-- Nonempty subsets of `Fin d` (the subsets requiring level-2 `OR` gates in `C_4`). -/
abbrev NonemptySub (d : ℕ) := { S : Finset (Fin d) // S.Nonempty }

lemma card_nonemptySub (d : ℕ) : Fintype.card (NonemptySub d) = 2 ^ d - 1 := by
  have h1 : (Finset.univ.filter (fun S : Finset (Fin d) => S.Nonempty)).card = 2 ^ d - 1 := by
    have hcompl : Finset.univ.filter (fun S : Finset (Fin d) => S.Nonempty) =
        (Finset.univ : Finset (Finset (Fin d))) \ {∅} := by
      ext S
      simp [Finset.nonempty_iff_ne_empty]
    rw [hcompl, Finset.card_sdiff_of_subset (Finset.subset_univ _), Finset.card_univ,
      Fintype.card_finset, Fintype.card_fin, Finset.card_singleton]
  simpa [Fintype.card_subtype] using h1

lemma card_subGe2 (d : ℕ) : Fintype.card (SubGe2 d) = 2 ^ d - d - 1 := by
  let U : Finset (Finset (Fin d)) := Finset.univ
  let S0 : Finset (Finset (Fin d)) := {∅}
  let S1 : Finset (Finset (Fin d)) := Finset.univ.image (fun q : Fin d => ({q} : Finset (Fin d)))
  let S2 : Finset (Finset (Fin d)) := U.filter (fun S => 2 ≤ S.card)
  have hdisj01 : Disjoint S0 S1 := by
    rw [Finset.disjoint_left]
    intro S h0 h1
    rw [Finset.mem_singleton] at h0; subst h0
    rcases Finset.mem_image.mp h1 with ⟨q, _, hq⟩
    exact Finset.singleton_ne_empty q hq
  have hdisj01_2 : Disjoint (S0 ∪ S1) S2 := by
    rw [Finset.disjoint_left]
    intro S h01 h2
    simp only [S2, Finset.mem_filter] at h2
    rcases Finset.mem_union.mp h01 with h0 | h1
    · rw [Finset.mem_singleton] at h0; subst h0; simp at h2
    · rcases Finset.mem_image.mp h1 with ⟨q, _, rfl⟩; simp at h2
  have hunion : (S0 ∪ S1) ∪ S2 = U := by
    ext S
    simp only [U, S0, S1, S2, Finset.mem_union, Finset.mem_singleton, Finset.mem_image,
      Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
    by_cases h0 : S.card = 0
    · left; left; exact Finset.card_eq_zero.mp h0
    · by_cases h1 : S.card = 1
      · left; right
        rcases Finset.card_eq_one.mp h1 with ⟨q, rfl⟩
        exact ⟨q, rfl⟩
      · right; omega
  have hcardU : U.card = 2 ^ d := by simp [U]
  have hcard0 : S0.card = 1 := Finset.card_singleton _
  have hcard1 : S1.card = d := by
    rw [Finset.card_image_of_injective _ Finset.singleton_injective, Finset.card_univ, Fintype.card_fin]
  have hsum : S0.card + S1.card + S2.card = U.card := by
    rw [← hunion, Finset.card_union_of_disjoint hdisj01_2, Finset.card_union_of_disjoint hdisj01]
  have hS2 : S2.card = 2 ^ d - d - 1 := by omega
  simpa [Fintype.card_subtype, S2, U] using hS2

/-- Fiber `f⁻¹(i) = { q : Fin d | f q = i }` for a coordinate assignment `f : Fin d → Fin k`. -/
def coordFiber {k d : ℕ} (f : Fin d → Fin k) (i : Fin k) : Finset (Fin d) :=
  Finset.univ.filter (fun q : Fin d => f q = i)

/-- **Coordinate-Assignment Claim (`PROOF.md` L182–185):**
`kOVFlat k n d A = true` iff there exists `f : Fin d → Fin k` such that for every `i : Fin k`,
there exists `j : Fin n` with `A (i, j, q) = false` for all `q ∈ coordFiber f i`. -/
lemma kOV_coord_assignment_iff {k n d : ℕ} (A : kOVVar k n d → Bool) :
    kOVFlat k n d A = true ↔
      ∃ f : Fin d → Fin k, ∀ i : Fin k, ∃ j : Fin n, ∀ q ∈ coordFiber f i, A (i, j, q) = false := by
  unfold kOVFlat kOV
  rw [decide_eq_true_iff]
  constructor
  · rintro ⟨j, hj⟩
    choose f hf using hj
    refine ⟨f, fun i => ⟨j i, fun q hq => ?_⟩⟩
    simp only [coordFiber, Finset.mem_filter, Finset.mem_univ, true_and] at hq
    rw [← hq]; exact hf q
  · rintro ⟨f, hf⟩
    choose j hj using hf
    refine ⟨j, fun q => ⟨f q, hj (f q) q (by simp [coordFiber])⟩⟩

/-- Distributivity of `∃ f, ∀ i` into `∀ g, ∃ f` (`PROOF.md` L192). -/
lemma exists_forall_iff_forall_exists {α β : Type*} (P : α → β → Prop) :
    (∃ f : α, ∀ i : β, P f i) ↔ (∀ g : α → β, ∃ f : α, P f (g f)) := by
  constructor
  · rintro ⟨f, hf⟩ g; exact ⟨f, hf (g f)⟩
  · intro hall
    by_contra hno
    push Not at hno
    choose g hg using hno
    rcases hall g with ⟨f, hf⟩
    exact hg f hf

/-- Wire representing `B_{i, j, S} = ⋀_{q ∈ S} ¬ A(i, j, q)` using the bottom-layer indexing
`eBot : (Fin k × Fin n × SubGe2 d) ≃ Fin N₁` (0 gates for `|S| ≤ 1`, 1 shared gate for `|S| ≥ 2`). -/
noncomputable def wireB {k n d N₁ N : ℕ} (hN : N₁ ≤ N)
    (eBot : (Fin k × Fin n × SubGe2 d) ≃ Fin N₁)
    (i : Fin k) (j : Fin n) (S : Finset (Fin d)) : Wire (kOVVar k n d) N :=
  if h2 : 2 ≤ S.card then
    let idx := eBot (i, j, ⟨S, h2⟩)
    Wire.gate ⟨idx.val, lt_of_lt_of_le idx.isLt hN⟩
  else if h1 : S.card = 1 then
    let q : Fin d := Classical.choose (Finset.card_eq_one.mp h1)
    Wire.lit (i, j, q) false
  else
    Wire.const true

private lemma wireB_eq_gate {k n d N₁ N : ℕ} {hN : N₁ ≤ N}
    {eBot : (Fin k × Fin n × SubGe2 d) ≃ Fin N₁}
    {i : Fin k} {j : Fin n} {S : Finset (Fin d)} {g' : Fin N}
    (h : wireB hN eBot i j S = Wire.gate g') : g'.val < N₁ := by
  unfold wireB at h
  by_cases h2 : 2 ≤ S.card
  · simp only [h2, ↓reduceDIte] at h
    injection h with h'; subst h'
    exact (eBot (i, j, ⟨S, h2⟩)).isLt
  · simp only [h2, ↓reduceDIte] at h
    by_cases h1 : S.card = 1
    · simp only [h1, ↓reduceDIte] at h; cases h
    · simp only [h1, ↓reduceDIte] at h; cases h

private lemma wireB_wireDepth_le_one {k n d N₁ : ℕ} (C : DeMorganCircuit (kOVVar k n d))
    (hN : N₁ ≤ C.numGates) (eBot : (Fin k × Fin n × SubGe2 d) ≃ Fin N₁)
    (hdepth1 : ∀ g : Fin C.numGates, g.val < N₁ → C.gateDepth g = 1)
    (i : Fin k) (j : Fin n) (S : Finset (Fin d)) :
    C.wireDepth (wireB hN eBot i j S) ≤ 1 := by
  unfold wireB
  by_cases h2 : 2 ≤ S.card
  · simp only [h2, ↓reduceDIte]
    change C.gateDepth ⟨(eBot (i, j, ⟨S, h2⟩)).val, _⟩ ≤ 1
    rw [hdepth1 _ (eBot (i, j, ⟨S, h2⟩)).isLt]
  · simp only [h2, ↓reduceDIte]
    by_cases h1 : S.card = 1
    · simp only [h1, ↓reduceDIte, DeMorganCircuit.wireDepth, DeMorganCircuit.wireDepthAux]
      omega
    · simp only [h1, ↓reduceDIte, DeMorganCircuit.wireDepth, DeMorganCircuit.wireDepthAux]
      omega

private def botCount (k n d : ℕ) : ℕ := k * n * (2 ^ d - d - 1)
private def pi3MidCount (k d : ℕ) : ℕ := k ^ (k ^ d)
private def sigma4MidCount (k d : ℕ) : ℕ := k * (2 ^ d - 1)
private def sigma4TopMidCount (k d : ℕ) : ℕ := k ^ d

private noncomputable def eBotEquiv (k n d : ℕ) :
    (Fin k × Fin n × SubGe2 d) ≃ Fin (botCount k n d) :=
  Fintype.equivFinOfCardEq (by simp [botCount, card_subGe2, mul_assoc])

private noncomputable def eGEquiv (k d : ℕ) :
    ((Fin d → Fin k) → Fin k) ≃ Fin (pi3MidCount k d) :=
  Fintype.equivFinOfCardEq (by simp [pi3MidCount])

private noncomputable def eEEquiv (k d : ℕ) :
    (Fin k × NonemptySub d) ≃ Fin (sigma4MidCount k d) :=
  Fintype.equivFinOfCardEq (by simp [sigma4MidCount, card_nonemptySub])

private noncomputable def eFEquiv (k d : ℕ) :
    (Fin d → Fin k) ≃ Fin (sigma4TopMidCount k d) :=
  Fintype.equivFinOfCardEq (by simp [sigma4TopMidCount])

/-- Explicit depth-$\le 3$ $\Pi_3$ circuit `C_{Π₃}` computing `k-OV_{n, d}` with
`G(C_{Π₃}) = 1 + k^{k^d} + k n (2^d - d - 1)` (`PROOF.md` Theorem 2(1) L191–196). -/
noncomputable def pi3Circuit (k n d : ℕ) : DeMorganCircuit (kOVVar k n d) where
  numGates := botCount k n d + pi3MidCount k d + 1
  gates := fun g =>
    if h1 : g.val < botCount k n d then
      let ⟨i, j, S⟩ := (eBotEquiv k n d).symm ⟨g.val, h1⟩
      ⟨GateKind.and, S.val.toList.map (fun q => Wire.lit (i, j, q) false)⟩
    else if h2 : g.val < botCount k n d + pi3MidCount k d then
      let gfn := (eGEquiv k d).symm ⟨g.val - botCount k n d, by omega⟩
      let ins : List (Wire (kOVVar k n d) (botCount k n d + pi3MidCount k d + 1)) :=
        (Finset.univ : Finset (Fin d → Fin k)).toList.flatMap fun f =>
          (Finset.univ : Finset (Fin n)).toList.map fun j =>
            wireB (by omega : botCount k n d ≤ botCount k n d + pi3MidCount k d + 1)
              (eBotEquiv k n d) (gfn f) j (coordFiber f (gfn f))
      ⟨GateKind.or, ins⟩
    else
      let ins : List (Wire (kOVVar k n d) (botCount k n d + pi3MidCount k d + 1)) :=
        (List.finRange (pi3MidCount k d)).map fun idx =>
          Wire.gate ⟨botCount k n d + idx.val, by have := idx.isLt; omega⟩
      ⟨GateKind.and, ins⟩
  out := Wire.gate ⟨botCount k n d + pi3MidCount k d, by omega⟩
  acyclic := fun g w hw g' hwg' => by
    by_cases h1 : g.val < botCount k n d
    · simp only [h1, ↓reduceDIte, List.mem_map] at hw
      rcases hw with ⟨q, _, rfl⟩
      cases hwg'
    · by_cases h2 : g.val < botCount k n d + pi3MidCount k d
      · simp only [h1, h2, ↓reduceDIte, List.mem_flatMap, List.mem_map] at hw
        rcases hw with ⟨f, _, j, _, rfl⟩
        have hlt := wireB_eq_gate hwg'
        omega
      · simp only [h1, h2, ↓reduceDIte, List.mem_map] at hw
        rcases hw with ⟨idx, _, rfl⟩
        injection hwg' with h; subst h
        dsimp only
        have := idx.isLt
        omega

private lemma pi3Circuit_gates_bot {k n d : ℕ} (g : Fin (pi3Circuit k n d).numGates)
    (h1 : g.val < botCount k n d) :
    (pi3Circuit k n d).gates g =
      let ⟨i, j, S⟩ := (eBotEquiv k n d).symm ⟨g.val, h1⟩
      ⟨GateKind.and, S.val.toList.map (fun q => Wire.lit (i, j, q) false)⟩ := by
  let g' : Fin (botCount k n d + pi3MidCount k d + 1) := ⟨g.val, g.isLt⟩
  have h1' : g'.val < botCount k n d := h1
  change (if h : g'.val < botCount k n d then _ else _) = _
  simp only [h1', ↓reduceDIte]
  rfl

private lemma pi3Circuit_gates_mid {k n d : ℕ} (g : Fin (pi3Circuit k n d).numGates)
    (h1 : ¬ g.val < botCount k n d) (h2 : g.val < botCount k n d + pi3MidCount k d) :
    (pi3Circuit k n d).gates g =
      let gfn := (eGEquiv k d).symm ⟨g.val - botCount k n d, by omega⟩
      ⟨GateKind.or,
        (Finset.univ : Finset (Fin d → Fin k)).toList.flatMap fun f =>
          (Finset.univ : Finset (Fin n)).toList.map fun j =>
            wireB (by omega : botCount k n d ≤ (pi3Circuit k n d).numGates)
              (eBotEquiv k n d) (gfn f) j (coordFiber f (gfn f))⟩ := by
  let g' : Fin (botCount k n d + pi3MidCount k d + 1) := ⟨g.val, g.isLt⟩
  have h1' : ¬ g'.val < botCount k n d := h1
  have h2' : g'.val < botCount k n d + pi3MidCount k d := h2
  change (if h : g'.val < botCount k n d then _
    else if h' : g'.val < botCount k n d + pi3MidCount k d then _ else _) = _
  simp only [h1', h2', ↓reduceDIte]
  rfl

private lemma pi3Circuit_gates_top (k n d : ℕ) :
    (pi3Circuit k n d).gates ⟨botCount k n d + pi3MidCount k d,
        by change _ < botCount k n d + pi3MidCount k d + 1; omega⟩ =
      ⟨GateKind.and,
        (List.finRange (pi3MidCount k d)).map fun idx =>
          Wire.gate ⟨botCount k n d + idx.val,
            by change _ < botCount k n d + pi3MidCount k d + 1; have := idx.isLt; omega⟩⟩ := by
  let g' : Fin (botCount k n d + pi3MidCount k d + 1) :=
    ⟨botCount k n d + pi3MidCount k d, by omega⟩
  have h1 : ¬ g'.val < botCount k n d := by dsimp [g']; omega
  have h2 : ¬ g'.val < botCount k n d + pi3MidCount k d := by dsimp [g']; omega
  change (if h : g'.val < botCount k n d then _
    else if h' : g'.val < botCount k n d + pi3MidCount k d then _ else _) = _
  simp only [h1, h2, ↓reduceDIte]
  rfl

/-- **Theorem 2, Part 1 ($\Pi_3$ Upper Bound, `PROOF.md` L52–53, L191–196):**
For ALL integers `k ≥ 2`, `n ≥ 1`, `d ≥ 1`, `pi3Circuit k n d` is a depth-$\le 3$ top-`AND`
De Morgan circuit computing `kOVFlat k n d` with gate size
`G(C_{Π₃}) ≤ 1 + k ^ (k ^ d) + k * n * (2 ^ d - d - 1)`. -/
theorem theorem2_pi3_upper_bound {k n d : ℕ} (hk : 2 ≤ k) (hn : 1 ≤ n) (hd : 1 ≤ d) :
    let C := pi3Circuit k n d
    C.depth ≤ 3 ∧
    C.hasTopKind .and ∧
    C.numGates ≤ 1 + k ^ (k ^ d) + k * n * (2 ^ d - d - 1) ∧
    ∀ A : kOVVar k n d → Bool, C.eval A = kOVFlat k n d A := by
  have _ := hk
  have _ := hn
  have _ := hd
  dsimp only
  let C := pi3Circuit k n d
  have hnum : C.numGates = botCount k n d + pi3MidCount k d + 1 := rfl
  have hdepth1 : ∀ g : Fin C.numGates, g.val < botCount k n d → C.gateDepth g = 1 := by
    intro g hg
    rw [DeMorganCircuit.gateDepth_eq]
    have h0 : DeMorganCircuit.listMax ((C.gates g).inputs.map C.wireDepth) = 0 := by
      apply Nat.eq_zero_of_le_zero
      apply DeMorganCircuit.listMax_le
      intro x hx
      rw [List.mem_map] at hx
      rcases hx with ⟨w, hw, rfl⟩
      rw [pi3Circuit_gates_bot g hg] at hw
      rcases List.mem_map.mp hw with ⟨q, _, rfl⟩
      rfl
    rw [h0]
  have hdepth2 : ∀ g : Fin C.numGates,
      botCount k n d ≤ g.val → g.val < botCount k n d + pi3MidCount k d → C.gateDepth g ≤ 2 := by
    intro g hg1 hg2
    rw [DeMorganCircuit.gateDepth_eq]
    have hle1 : DeMorganCircuit.listMax ((C.gates g).inputs.map C.wireDepth) ≤ 1 := by
      apply DeMorganCircuit.listMax_le
      intro x hx
      rw [List.mem_map] at hx
      rcases hx with ⟨w, hw, rfl⟩
      rw [pi3Circuit_gates_mid g (by omega) hg2] at hw
      simp only [List.mem_flatMap, List.mem_map] at hw
      rcases hw with ⟨f, _, j, _, rfl⟩
      exact wireB_wireDepth_le_one C (by omega) (eBotEquiv k n d) hdepth1 _ j _
    omega
  have htop_lt : botCount k n d + pi3MidCount k d < C.numGates := by omega
  have hdepth3 : C.depth ≤ 3 := by
    unfold DeMorganCircuit.depth DeMorganCircuit.wireDepth
    change C.gateDepth ⟨botCount k n d + pi3MidCount k d, htop_lt⟩ ≤ 3
    rw [DeMorganCircuit.gateDepth_eq]
    have hle2 : DeMorganCircuit.listMax
        ((C.gates ⟨botCount k n d + pi3MidCount k d, htop_lt⟩).inputs.map C.wireDepth) ≤ 2 := by
      apply DeMorganCircuit.listMax_le
      intro x hx
      rw [List.mem_map] at hx
      rcases hx with ⟨w, hw, rfl⟩
      rw [pi3Circuit_gates_top] at hw
      rcases List.mem_map.mp hw with ⟨idx, _, rfl⟩
      exact hdepth2 _ (by dsimp only; omega) (by dsimp only; have := idx.isLt; omega)
    omega
  have htop : C.hasTopKind .and := by
    refine ⟨⟨botCount k n d + pi3MidCount k d, htop_lt⟩, rfl, ?_⟩
    rw [pi3Circuit_gates_top]
  have hcard : C.numGates ≤ 1 + k ^ (k ^ d) + k * n * (2 ^ d - d - 1) := by
    change botCount k n d + pi3MidCount k d + 1 ≤ 1 + pi3MidCount k d + botCount k n d
    omega
  refine ⟨hdepth3, htop, hcard, fun A => ?_⟩
  -- Evaluation of layer 1 (`wireB`)
  have heval1 : ∀ (i : Fin k) (j : Fin n) (S : Finset (Fin d)),
      C.evalWire A (wireB (by omega : botCount k n d ≤ C.numGates) (eBotEquiv k n d) i j S) = true ↔
        ∀ q ∈ S, A (i, j, q) = false := by
    intro i j S
    unfold wireB
    by_cases h2 : 2 ≤ S.card
    · simp only [h2, ↓reduceDIte]
      let idx := eBotEquiv k n d (i, j, ⟨S, h2⟩)
      have hlt : idx.val < botCount k n d := idx.isLt
      let g : Fin C.numGates := ⟨idx.val, lt_of_lt_of_le hlt (by omega)⟩
      have hgate : C.gates g = ⟨GateKind.and, S.toList.map (fun q => Wire.lit (i, j, q) false)⟩ := by
        rw [pi3Circuit_gates_bot g hlt]
        have hsymm : (eBotEquiv k n d).symm ⟨idx.val, hlt⟩ = (i, j, ⟨S, h2⟩) := by
          have : (⟨idx.val, hlt⟩ : Fin (botCount k n d)) = idx := Fin.ext rfl
          rw [this]; exact (eBotEquiv k n d).symm_apply_apply _
        rw [hsymm]
      have hkind : (C.gates g).kind = .and := by rw [hgate]
      change C.evalGates A g = true ↔ _
      rw [C.evalGates_and_iff A g hkind, hgate]
      simp only [List.mem_map, Finset.mem_toList]
      constructor
      · intro hall q hq
        have hq' := hall (Wire.lit (i, j, q) false) ⟨q, hq, rfl⟩
        simpa [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux] using hq'
      · rintro hall w ⟨q, hq, rfl⟩
        simp [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux, hall q hq]
    · simp only [h2, ↓reduceDIte]
      by_cases h1 : S.card = 1
      · simp only [h1, ↓reduceDIte]
        set q := Classical.choose (Finset.card_eq_one.mp h1)
        have hspec : S = {q} := Classical.choose_spec (Finset.card_eq_one.mp h1)
        simp only [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux, Bool.false_eq_true,
          ↓reduceIte, Bool.not_eq_true']
        constructor
        · intro h q' hq'
          rw [hspec, Finset.mem_singleton] at hq'; subst hq'; exact h
        · intro h
          exact h q (by rw [hspec]; exact Finset.mem_singleton_self q)
      · simp only [h1, ↓reduceDIte]
        have hS0 : S = ∅ := Finset.card_eq_zero.mp (by omega)
        subst hS0
        simp [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux]
  -- Evaluation of layer 2 (`D_g`)
  have heval2 : ∀ idx : Fin (pi3MidCount k d),
      C.evalGates A ⟨botCount k n d + idx.val, by have := idx.isLt; omega⟩ = true ↔
        ∃ f : Fin d → Fin k, ∃ j : Fin n,
          ∀ q ∈ coordFiber f ((eGEquiv k d).symm idx f),
            A ((eGEquiv k d).symm idx f, j, q) = false := by
    intro idx
    let g : Fin C.numGates := ⟨botCount k n d + idx.val, by have := idx.isLt; omega⟩
    have hgate : C.gates g =
        ⟨GateKind.or,
          (Finset.univ : Finset (Fin d → Fin k)).toList.flatMap fun f =>
            (Finset.univ : Finset (Fin n)).toList.map fun j =>
              wireB (by omega : botCount k n d ≤ C.numGates) (eBotEquiv k n d)
                ((eGEquiv k d).symm idx f) j (coordFiber f ((eGEquiv k d).symm idx f))⟩ := by
      rw [pi3Circuit_gates_mid g (by dsimp [g]; omega) (by dsimp [g]; have := idx.isLt; omega)]
      have hsub : (⟨g.val - botCount k n d, by dsimp [g]; have := idx.isLt; omega⟩ :
          Fin (pi3MidCount k d)) = idx := Fin.ext (by dsimp [g]; omega)
      rw [hsub]
    have hkind : (C.gates g).kind = .or := by rw [hgate]
    change C.evalGates A g = true ↔ _
    rw [C.evalGates_or_iff A g hkind, hgate]
    simp only [List.mem_flatMap, List.mem_map, Finset.mem_toList, Finset.mem_univ, true_and]
    constructor
    · rintro ⟨w, ⟨f, j, rfl⟩, hw⟩
      exact ⟨f, j, (heval1 ((eGEquiv k d).symm idx f) j (coordFiber f ((eGEquiv k d).symm idx f))).mp hw⟩
    · rintro ⟨f, j, hj⟩
      exact ⟨wireB (by omega) (eBotEquiv k n d) ((eGEquiv k d).symm idx f) j
          (coordFiber f ((eGEquiv k d).symm idx f)),
        ⟨f, j, rfl⟩, (heval1 _ _ _).mpr hj⟩
  -- Evaluation of layer 3 (output `AND`)
  refine Bool.eq_iff_iff.mpr ?_
  rw [kOV_coord_assignment_iff A, exists_forall_iff_forall_exists]
  have hkind : (C.gates ⟨botCount k n d + pi3MidCount k d, htop_lt⟩).kind = .and := by
    rw [pi3Circuit_gates_top]
  change C.evalGates A ⟨botCount k n d + pi3MidCount k d, htop_lt⟩ = true ↔ _
  rw [C.evalGates_and_iff A _ hkind, pi3Circuit_gates_top]
  simp only [List.mem_map, List.mem_finRange, true_and]
  constructor
  · intro hall g
    have hidx := hall (Wire.gate ⟨botCount k n d + (eGEquiv k d g).val,
      by have := (eGEquiv k d g).isLt; omega⟩) ⟨eGEquiv k d g, rfl⟩
    have h2 := (heval2 (eGEquiv k d g)).mp hidx
    simpa only [Equiv.symm_apply_apply] using h2
  · rintro hall w ⟨idx, rfl⟩
    exact (heval2 idx).mpr (hall ((eGEquiv k d).symm idx))

private noncomputable def sigma4WireL3 {k n d N : ℕ}
    (hN : botCount k n d + sigma4MidCount k d ≤ N) (f : Fin d → Fin k) (i : Fin k) :
    Wire (kOVVar k n d) N :=
  let S := coordFiber f i
  if hne : S.Nonempty then
    let idx := eEEquiv k d (i, ⟨S, hne⟩)
    Wire.gate ⟨botCount k n d + idx.val, by have := idx.isLt; omega⟩
  else
    Wire.const true

private lemma sigma4WireL3_eq_gate {k n d N : ℕ}
    {hN : botCount k n d + sigma4MidCount k d ≤ N} {f : Fin d → Fin k} {i : Fin k} {g' : Fin N}
    (h : sigma4WireL3 (n := n) hN f i = Wire.gate g') :
    g'.val < botCount k n d + sigma4MidCount k d := by
  unfold sigma4WireL3 at h
  by_cases hne : (coordFiber f i).Nonempty
  · simp only [hne, ↓reduceDIte] at h
    injection h with h'; subst h'
    dsimp only
    have := (eEEquiv k d (i, ⟨coordFiber f i, hne⟩)).isLt
    omega
  · simp only [hne, ↓reduceDIte] at h; cases h

private lemma sigma4WireL3_wireDepth_le_two {k n d : ℕ}
    (C : DeMorganCircuit (kOVVar k n d))
    (hN : botCount k n d + sigma4MidCount k d ≤ C.numGates)
    (hdepth2 : ∀ g : Fin C.numGates,
      botCount k n d ≤ g.val → g.val < botCount k n d + sigma4MidCount k d → C.gateDepth g ≤ 2)
    (f : Fin d → Fin k) (i : Fin k) :
    C.wireDepth (sigma4WireL3 hN f i) ≤ 2 := by
  unfold sigma4WireL3
  by_cases hne : (coordFiber f i).Nonempty
  · simp only [hne, ↓reduceDIte]
    exact hdepth2 _ (by dsimp only; omega)
      (by dsimp only; have := (eEEquiv k d (i, ⟨coordFiber f i, hne⟩)).isLt; omega)
  · simp only [hne, ↓reduceDIte, DeMorganCircuit.wireDepth, DeMorganCircuit.wireDepthAux]
    omega

/-- Explicit depth-$\le 4$ $\Sigma_4$ circuit `C_4` computing `k-OV_{n, d}` with
`G(C_4) = 1 + k^d + k(2^d - 1) + k n (2^d - d - 1)` (`PROOF.md` Theorem 2(2) L199–201). -/
noncomputable def sigma4Circuit (k n d : ℕ) : DeMorganCircuit (kOVVar k n d) where
  numGates := botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1
  gates := fun g =>
    if h1 : g.val < botCount k n d then
      let ⟨i, j, S⟩ := (eBotEquiv k n d).symm ⟨g.val, h1⟩
      ⟨GateKind.and, S.val.toList.map (fun q => Wire.lit (i, j, q) false)⟩
    else if h2 : g.val < botCount k n d + sigma4MidCount k d then
      let ⟨i, S⟩ := (eEEquiv k d).symm ⟨g.val - botCount k n d, by omega⟩
      let ins : List (Wire (kOVVar k n d)
          (botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1)) :=
        (Finset.univ : Finset (Fin n)).toList.map fun j =>
          wireB (by omega : botCount k n d ≤
              botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1)
            (eBotEquiv k n d) i j S.val
      ⟨GateKind.or, ins⟩
    else if h3 : g.val < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d then
      let f := (eFEquiv k d).symm ⟨g.val - (botCount k n d + sigma4MidCount k d), by omega⟩
      let ins := (Finset.univ : Finset (Fin k)).toList.map fun i =>
        sigma4WireL3 (n := n) (by omega) f i
      ⟨GateKind.and, ins⟩
    else
      let ins := (List.finRange (sigma4TopMidCount k d)).map fun idx =>
        Wire.gate ⟨botCount k n d + sigma4MidCount k d + idx.val, by have := idx.isLt; omega⟩
      ⟨GateKind.or, ins⟩
  out := Wire.gate ⟨botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d, by omega⟩
  acyclic := fun g w hw g' hwg' => by
    by_cases h1 : g.val < botCount k n d
    · simp only [h1, ↓reduceDIte, List.mem_map] at hw
      rcases hw with ⟨q, _, rfl⟩; cases hwg'
    · by_cases h2 : g.val < botCount k n d + sigma4MidCount k d
      · simp only [h1, h2, ↓reduceDIte, List.mem_map] at hw
        rcases hw with ⟨j, _, rfl⟩
        have hlt := wireB_eq_gate hwg'
        omega
      · by_cases h3 : g.val < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d
        · simp only [h1, h2, h3, ↓reduceDIte, List.mem_map] at hw
          rcases hw with ⟨i, _, rfl⟩
          have hlt := sigma4WireL3_eq_gate hwg'
          omega
        · simp only [h1, h2, h3, ↓reduceDIte, List.mem_map] at hw
          rcases hw with ⟨idx, _, rfl⟩
          injection hwg' with h; subst h
          dsimp only
          have := idx.isLt
          omega

private lemma sigma4Circuit_gates_bot {k n d : ℕ} (g : Fin (sigma4Circuit k n d).numGates)
    (h1 : g.val < botCount k n d) :
    (sigma4Circuit k n d).gates g =
      let ⟨i, j, S⟩ := (eBotEquiv k n d).symm ⟨g.val, h1⟩
      ⟨GateKind.and, S.val.toList.map (fun q => Wire.lit (i, j, q) false)⟩ := by
  let g' : Fin (botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1) := ⟨g.val, g.isLt⟩
  have h1' : g'.val < botCount k n d := h1
  change (if h : g'.val < botCount k n d then _ else _) = _
  simp only [h1', ↓reduceDIte]
  rfl

private lemma sigma4Circuit_gates_l2 {k n d : ℕ} (g : Fin (sigma4Circuit k n d).numGates)
    (h1 : ¬ g.val < botCount k n d) (h2 : g.val < botCount k n d + sigma4MidCount k d) :
    (sigma4Circuit k n d).gates g =
      let ⟨i, S⟩ := (eEEquiv k d).symm ⟨g.val - botCount k n d, by omega⟩
      ⟨GateKind.or,
        (Finset.univ : Finset (Fin n)).toList.map fun j =>
          wireB (by omega : botCount k n d ≤ (sigma4Circuit k n d).numGates)
            (eBotEquiv k n d) i j S.val⟩ := by
  let g' : Fin (botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1) := ⟨g.val, g.isLt⟩
  have h1' : ¬ g'.val < botCount k n d := h1
  have h2' : g'.val < botCount k n d + sigma4MidCount k d := h2
  change (if h : g'.val < botCount k n d then _
    else if h' : g'.val < botCount k n d + sigma4MidCount k d then _ else _) = _
  simp only [h1', h2', ↓reduceDIte]
  rfl

private lemma sigma4Circuit_gates_l3 {k n d : ℕ} (g : Fin (sigma4Circuit k n d).numGates)
    (h1 : ¬ g.val < botCount k n d)
    (h2 : ¬ g.val < botCount k n d + sigma4MidCount k d)
    (h3 : g.val < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d) :
    (sigma4Circuit k n d).gates g =
      let f := (eFEquiv k d).symm ⟨g.val - (botCount k n d + sigma4MidCount k d), by omega⟩
      ⟨GateKind.and, (Finset.univ : Finset (Fin k)).toList.map fun i =>
        sigma4WireL3 (by omega : botCount k n d + sigma4MidCount k d ≤ (sigma4Circuit k n d).numGates) f i⟩ := by
  let g' : Fin (botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1) := ⟨g.val, g.isLt⟩
  have h1' : ¬ g'.val < botCount k n d := h1
  have h2' : ¬ g'.val < botCount k n d + sigma4MidCount k d := h2
  have h3' : g'.val < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d := h3
  change (if ha : g'.val < botCount k n d then _
    else if hb : g'.val < botCount k n d + sigma4MidCount k d then _
    else if hc : g'.val < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d then _ else _) = _
  simp only [h1', h2', h3', ↓reduceDIte]
  rfl

private lemma sigma4Circuit_gates_top (k n d : ℕ) :
    (sigma4Circuit k n d).gates
        ⟨botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d,
          by change _ < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1; omega⟩ =
      ⟨GateKind.or,
        (List.finRange (sigma4TopMidCount k d)).map fun idx =>
          Wire.gate ⟨botCount k n d + sigma4MidCount k d + idx.val,
            by change _ < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1; have := idx.isLt; omega⟩⟩ := by
  let g' : Fin (botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1) :=
    ⟨botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d, by omega⟩
  have h1 : ¬ g'.val < botCount k n d := by dsimp [g']; omega
  have h2 : ¬ g'.val < botCount k n d + sigma4MidCount k d := by dsimp [g']; omega
  have h3 : ¬ g'.val < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d := by
    dsimp [g']; omega
  change (if ha : g'.val < botCount k n d then _
    else if hb : g'.val < botCount k n d + sigma4MidCount k d then _
    else if hc : g'.val < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d then _ else _) = _
  simp only [h1, h2, h3, ↓reduceDIte]
  rfl

/-- **Theorem 2, Part 2 ($\Sigma_4$ Upper Bound, `PROOF.md` L57–58, L199–201):**
For ALL integers `k ≥ 2`, `n ≥ 1`, `d ≥ 1`, `sigma4Circuit k n d` is a depth-$\le 4$ top-`OR`
De Morgan circuit computing `kOVFlat k n d` with gate size
`G(C_4) ≤ 1 + k ^ d + k * (2 ^ d - 1) + k * n * (2 ^ d - d - 1)`. -/
theorem theorem2_sigma4_upper_bound {k n d : ℕ} (hk : 2 ≤ k) (hn : 1 ≤ n) (hd : 1 ≤ d) :
    let C := sigma4Circuit k n d
    C.depth ≤ 4 ∧
    C.hasTopKind .or ∧
    C.numGates ≤ 1 + k ^ d + k * (2 ^ d - 1) + k * n * (2 ^ d - d - 1) ∧
    ∀ A : kOVVar k n d → Bool, C.eval A = kOVFlat k n d A := by
  have _ := hk
  have _ := hd
  dsimp only
  let C := sigma4Circuit k n d
  have hnum : C.numGates = botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1 := rfl
  have hdepth1 : ∀ g : Fin C.numGates, g.val < botCount k n d → C.gateDepth g = 1 := by
    intro g hg
    rw [DeMorganCircuit.gateDepth_eq]
    have h0 : DeMorganCircuit.listMax ((C.gates g).inputs.map C.wireDepth) = 0 := by
      apply Nat.eq_zero_of_le_zero
      apply DeMorganCircuit.listMax_le
      intro x hx
      rw [List.mem_map] at hx; rcases hx with ⟨w, hw, rfl⟩
      rw [sigma4Circuit_gates_bot g hg] at hw
      rcases List.mem_map.mp hw with ⟨q, _, rfl⟩; rfl
    rw [h0]
  have hdepth2 : ∀ g : Fin C.numGates,
      botCount k n d ≤ g.val → g.val < botCount k n d + sigma4MidCount k d → C.gateDepth g ≤ 2 := by
    intro g hg1 hg2
    rw [DeMorganCircuit.gateDepth_eq]
    have hle1 : DeMorganCircuit.listMax ((C.gates g).inputs.map C.wireDepth) ≤ 1 := by
      apply DeMorganCircuit.listMax_le
      intro x hx
      rw [List.mem_map] at hx; rcases hx with ⟨w, hw, rfl⟩
      rw [sigma4Circuit_gates_l2 g (by omega) hg2] at hw
      rcases List.mem_map.mp hw with ⟨j, _, rfl⟩
      exact wireB_wireDepth_le_one C (by omega) (eBotEquiv k n d) hdepth1 _ j _
    omega
  have hdepth3 : ∀ g : Fin C.numGates,
      botCount k n d + sigma4MidCount k d ≤ g.val →
      g.val < botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d →
      C.gateDepth g ≤ 3 := by
    intro g hg1 hg2
    rw [DeMorganCircuit.gateDepth_eq]
    have hle2 : DeMorganCircuit.listMax ((C.gates g).inputs.map C.wireDepth) ≤ 2 := by
      apply DeMorganCircuit.listMax_le
      intro x hx
      rw [List.mem_map] at hx; rcases hx with ⟨w, hw, rfl⟩
      rw [sigma4Circuit_gates_l3 g (by omega) (by omega) hg2] at hw
      rcases List.mem_map.mp hw with ⟨i, _, rfl⟩
      exact sigma4WireL3_wireDepth_le_two C (by omega) hdepth2 _ i
    omega
  have htop_lt : botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d < C.numGates := by omega
  have hdepth4 : C.depth ≤ 4 := by
    unfold DeMorganCircuit.depth DeMorganCircuit.wireDepth
    change C.gateDepth ⟨botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d, htop_lt⟩ ≤ 4
    rw [DeMorganCircuit.gateDepth_eq]
    have hle3 : DeMorganCircuit.listMax
        ((C.gates ⟨botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d, htop_lt⟩).inputs.map
          C.wireDepth) ≤ 3 := by
      apply DeMorganCircuit.listMax_le
      intro x hx
      rw [List.mem_map] at hx; rcases hx with ⟨w, hw, rfl⟩
      rw [sigma4Circuit_gates_top] at hw
      rcases List.mem_map.mp hw with ⟨idx, _, rfl⟩
      exact hdepth3 _ (by dsimp only; omega) (by dsimp only; have := idx.isLt; omega)
    omega
  have htop : C.hasTopKind .or := by
    refine ⟨⟨botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d, htop_lt⟩, rfl, ?_⟩
    rw [sigma4Circuit_gates_top]
  have hcard : C.numGates ≤ 1 + k ^ d + k * (2 ^ d - 1) + k * n * (2 ^ d - d - 1) := by
    change botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d + 1 ≤
      1 + sigma4TopMidCount k d + sigma4MidCount k d + botCount k n d
    omega
  refine ⟨hdepth4, htop, hcard, fun A => ?_⟩
  -- Evaluation of layer 1 (`wireB`)
  have heval1 : ∀ (i : Fin k) (j : Fin n) (S : Finset (Fin d)),
      C.evalWire A (wireB (by omega : botCount k n d ≤ C.numGates) (eBotEquiv k n d) i j S) = true ↔
        ∀ q ∈ S, A (i, j, q) = false := by
    intro i j S
    unfold wireB
    by_cases h2 : 2 ≤ S.card
    · simp only [h2, ↓reduceDIte]
      let idx := eBotEquiv k n d (i, j, ⟨S, h2⟩)
      have hlt : idx.val < botCount k n d := idx.isLt
      let g : Fin C.numGates := ⟨idx.val, lt_of_lt_of_le hlt (by omega)⟩
      have hgate : C.gates g = ⟨GateKind.and, S.toList.map (fun q => Wire.lit (i, j, q) false)⟩ := by
        rw [sigma4Circuit_gates_bot g hlt]
        have hsymm : (eBotEquiv k n d).symm ⟨idx.val, hlt⟩ = (i, j, ⟨S, h2⟩) := by
          have : (⟨idx.val, hlt⟩ : Fin (botCount k n d)) = idx := Fin.ext rfl
          rw [this]; exact (eBotEquiv k n d).symm_apply_apply _
        rw [hsymm]
      have hkind : (C.gates g).kind = .and := by rw [hgate]
      change C.evalGates A g = true ↔ _
      rw [C.evalGates_and_iff A g hkind, hgate]
      simp only [List.mem_map, Finset.mem_toList]
      constructor
      · intro hall q hq
        have hq' := hall (Wire.lit (i, j, q) false) ⟨q, hq, rfl⟩
        simpa [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux] using hq'
      · rintro hall w ⟨q, hq, rfl⟩
        simp [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux, hall q hq]
    · simp only [h2, ↓reduceDIte]
      by_cases h1 : S.card = 1
      · simp only [h1, ↓reduceDIte]
        set q := Classical.choose (Finset.card_eq_one.mp h1)
        have hspec : S = {q} := Classical.choose_spec (Finset.card_eq_one.mp h1)
        simp only [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux, Bool.false_eq_true,
          ↓reduceIte, Bool.not_eq_true']
        constructor
        · intro h q' hq'; rw [hspec, Finset.mem_singleton] at hq'; subst hq'; exact h
        · intro h; exact h q (by rw [hspec]; exact Finset.mem_singleton_self q)
      · simp only [h1, ↓reduceDIte]
        have hS0 : S = ∅ := Finset.card_eq_zero.mp (by omega)
        subst hS0
        simp [DeMorganCircuit.evalWire, DeMorganCircuit.evalWireAux]
  -- Evaluation of layer 2 (`E_{i, S}`)
  have heval2 : ∀ (i : Fin k) (S : NonemptySub d),
      C.evalGates A ⟨botCount k n d + (eEEquiv k d (i, S)).val,
        by have := (eEEquiv k d (i, S)).isLt; omega⟩ = true ↔
        ∃ j : Fin n, ∀ q ∈ S.val, A (i, j, q) = false := by
    intro i S
    let idx := eEEquiv k d (i, S)
    let g : Fin C.numGates := ⟨botCount k n d + idx.val, by have := idx.isLt; omega⟩
    have hgate : C.gates g =
        ⟨GateKind.or,
          (Finset.univ : Finset (Fin n)).toList.map fun j =>
            wireB (by omega : botCount k n d ≤ C.numGates) (eBotEquiv k n d) i j S.val⟩ := by
      rw [sigma4Circuit_gates_l2 g (by dsimp [g]; omega) (by dsimp [g]; have := idx.isLt; omega)]
      have hsub : (eEEquiv k d).symm ⟨g.val - botCount k n d, by dsimp [g]; have := idx.isLt; omega⟩ = (i, S) := by
        have : (⟨g.val - botCount k n d, by dsimp [g]; have := idx.isLt; omega⟩ :
            Fin (sigma4MidCount k d)) = idx := Fin.ext (by dsimp [g]; omega)
        rw [this]; exact (eEEquiv k d).symm_apply_apply _
      rw [hsub]
    have hkind : (C.gates g).kind = .or := by rw [hgate]
    change C.evalGates A g = true ↔ _
    rw [C.evalGates_or_iff A g hkind, hgate]
    simp only [List.mem_map, Finset.mem_toList, Finset.mem_univ, true_and]
    constructor
    · rintro ⟨w, ⟨j, rfl⟩, hw⟩; exact ⟨j, (heval1 i j S.val).mp hw⟩
    · rintro ⟨j, hj⟩
      exact ⟨wireB (by omega) (eBotEquiv k n d) i j S.val, ⟨j, rfl⟩, (heval1 i j S.val).mpr hj⟩
  -- Evaluation of layer 3 (`A_f`)
  have heval3 : ∀ idx : Fin (sigma4TopMidCount k d),
      C.evalGates A ⟨botCount k n d + sigma4MidCount k d + idx.val,
        by have := idx.isLt; omega⟩ = true ↔
        ∀ i : Fin k, ∃ j : Fin n, ∀ q ∈ coordFiber ((eFEquiv k d).symm idx) i,
          A (i, j, q) = false := by
    intro idx
    let g : Fin C.numGates :=
      ⟨botCount k n d + sigma4MidCount k d + idx.val, by have := idx.isLt; omega⟩
    have hgate : C.gates g =
        ⟨GateKind.and,
          (Finset.univ : Finset (Fin k)).toList.map fun i =>
            sigma4WireL3 (by omega : botCount k n d + sigma4MidCount k d ≤ C.numGates)
              ((eFEquiv k d).symm idx) i⟩ := by
      rw [sigma4Circuit_gates_l3 g (by dsimp [g]; omega) (by dsimp [g]; omega)
        (by dsimp [g]; have := idx.isLt; omega)]
      have hsub : (⟨g.val - (botCount k n d + sigma4MidCount k d),
          by dsimp [g]; have := idx.isLt; omega⟩ : Fin (sigma4TopMidCount k d)) = idx :=
        Fin.ext (by dsimp [g]; omega)
      rw [hsub]
    have hkind : (C.gates g).kind = .and := by rw [hgate]
    change C.evalGates A g = true ↔ _
    rw [C.evalGates_and_iff A g hkind, hgate]
    simp only [List.mem_map, Finset.mem_toList, Finset.mem_univ, true_and]
    constructor
    · intro hall i
      have hw := hall (sigma4WireL3 (by omega : botCount k n d + sigma4MidCount k d ≤ C.numGates)
        ((eFEquiv k d).symm idx) i) ⟨i, rfl⟩
      unfold sigma4WireL3 at hw
      by_cases hne : (coordFiber ((eFEquiv k d).symm idx) i).Nonempty
      · simp only [hne, ↓reduceDIte] at hw
        exact (heval2 i ⟨coordFiber ((eFEquiv k d).symm idx) i, hne⟩).mp hw
      · rw [Finset.not_nonempty_iff_eq_empty] at hne
        exact ⟨⟨0, hn⟩, fun q hq => by rw [hne] at hq; cases hq⟩
    · rintro hall w ⟨i, rfl⟩
      unfold sigma4WireL3
      by_cases hne : (coordFiber ((eFEquiv k d).symm idx) i).Nonempty
      · simp only [hne, ↓reduceDIte]
        exact (heval2 i ⟨coordFiber ((eFEquiv k d).symm idx) i, hne⟩).mpr (hall i)
      · simp only [hne, ↓reduceDIte]; rfl
  -- Evaluation of layer 4 (output `OR`)
  refine Bool.eq_iff_iff.mpr ?_
  rw [kOV_coord_assignment_iff A]
  have hkind : (C.gates ⟨botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d, htop_lt⟩).kind = .or := by
    rw [sigma4Circuit_gates_top]
  change C.evalGates A ⟨botCount k n d + sigma4MidCount k d + sigma4TopMidCount k d, htop_lt⟩ = true ↔ _
  rw [C.evalGates_or_iff A _ hkind, sigma4Circuit_gates_top]
  simp only [List.mem_map, List.mem_finRange, true_and]
  constructor
  · rintro ⟨w, ⟨idx, rfl⟩, hw⟩
    exact ⟨(eFEquiv k d).symm idx, (heval3 idx).mp hw⟩
  · rintro ⟨f, hf⟩
    refine ⟨Wire.gate ⟨botCount k n d + sigma4MidCount k d + (eFEquiv k d f).val,
      by have := (eFEquiv k d f).isLt; omega⟩, ⟨eFEquiv k d f, rfl⟩, ?_⟩
    exact (heval3 (eFEquiv k d f)).mpr (by simpa only [Equiv.symm_apply_apply] using hf)

end Theorem2

end OpenMath.Chukhin261106231OvConstDepth

#print axioms OpenMath.Chukhin261106231OvConstDepth.lemma1_cnf_minterms
#print axioms OpenMath.Chukhin261106231OvConstDepth.lemma2_htable_sigma3_lb_nat
#print axioms OpenMath.Chukhin261106231OvConstDepth.lemma2_htable_sigma3_lb
#print axioms OpenMath.Chukhin261106231OvConstDepth.lemma3_sigma3_projection
#print axioms OpenMath.Chukhin261106231OvConstDepth.lemma4_pi3_projection
#print axioms OpenMath.Chukhin261106231OvConstDepth.theorem1_part1_sigma3
#print axioms OpenMath.Chukhin261106231OvConstDepth.theorem1_part1_sigma3_const_dim
#print axioms OpenMath.Chukhin261106231OvConstDepth.theorem1_part2_pi3
#print axioms OpenMath.Chukhin261106231OvConstDepth.theorem1_part3_all_depth3
#print axioms OpenMath.Chukhin261106231OvConstDepth.theorem1_question_9_2_h3
#print axioms OpenMath.Chukhin261106231OvConstDepth.theorem2_pi3_upper_bound
#print axioms OpenMath.Chukhin261106231OvConstDepth.theorem2_sigma4_upper_bound
