import Mathlib.Data.ENat.Lattice
import Mathlib.Data.Finset.Card
import Mathlib.Basic.Real.Basic
import Mathlib.Order.ConditionallyCompleteLattice.Basic
import Mathlib.Tactic

/-!
# Shende–Prasad–Markov–Hayes (2002) — `SWAP` Never Shortens `k+2` ROM-Based Reversible Circuits

This file formalizes the complete resolution of the open question from Section V of:

> Vivek V. Shende, Aditya K. Prasad, Igor L. Markov, and John P. Hayes,
> *"Reversible Logic Circuit Synthesis"*, `arXiv:quant-ph/0207001v4` (2002) /
> *IEEE Trans. CAD* 22(6):710–722 (2003), `01_clean.tex` lines 1734–1742:
>
> *"In the case of $k+2$ ROM synthesis, only the two non-ROM wires can be swapped, and one of
> them must be returned to its initial value by the end of the computation. We ran an experiment
> comparing circuit lengths in the 3+2 ROM-based case and found no improvement in circuit sizes
> upon adding the S gate, but we have been unable to prove this in the general case."*

## Formalization Structure

1. **Abstract `k+2` ROM gate libraries (`RomK2Library k`):** Formalizes hypotheses (1)–(4) from
   `PROOF.md` (ROM preservation, presence of writable CNOTs `C_{a→b}` and `C_{b→a}`, involutive
   `S`-conjugation symmetry, and no hidden `b → a` coupling at `x = 0^k`).
2. **All 5 ancilla/target specifications:**
   - **(A)** Dirty ancilla, dirty target (`SpecA h`, including SPMH's `π_f` as `SpecPi f`)
   - **(A')** Symmetric dirty ancilla (`SpecA' h`)
   - **(B)** Clean ancilla `a = 0`, dirty target (`SpecB f`)
   - **(C)** Dirty ancilla, clean target `b = 0` (`SpecC f`)
   - **(D)** Both clean `a = b = 0` (`SpecD f`)
3. **Swap-symmetric additive gate costs (`SwapSymmetricCost L`):** Any `w : G ∪ {S} → ℝ≥0` with
   `w(conj g) = w(g)` and `w(S) ≥ w(C_{a→b}) = w(C_{b→a})`, including unit gate count `w ≡ 1`.
4. **Proof steps:**
   - **Step 1 (`pushSwaps`):** Left-commutation of `S` to the output (`C_CNTS = S^s ∘ P`),
     preserving all `conj`-invariant gate counts and shifting cost by `-s · w(S)`.
   - **Step 2 (Even `s`):** `C' = P` computes the exact same permutation with zero `S` gates.
   - **Step 3 (Odd `s`, Case D):** `C' = conjPure P` satisfies `SpecD f` with zero `S` gates and
     cost `w(C_CNTS) - s · w(S)`.
   - **Step 4 (`cBA_mem_of_specA`, `cBA_mem_of_specB`, `cBA_mem_of_specC`):** On the slice
     `x = 0^k`, any `C_{b→a}`-free pure circuit acts on the `a`-wire as `a ↦ a ⊕ c` independent
     of `b`, forcing at least one `C_{b→a}` gate in `P = S ∘ C_CNTS`.
   - **Step 5 (`elim_odd_swap_of_cBA_mem`):** Substituting `C_{b→a} = C_{a→b} ∘ S ∘ C_{a→b}` and
     canceling the two `S` gates yields `C' = conj A ∘ C_{b→a} ∘ C_{a→b} ∘ B` computing the exact
     same permutation on all `{0,1}^{k+2}`, preserving all gate counts outside `{C_{a→b}, C_{b→a}}`
     (up to `a ↔ b` relabeling), adding `+1` gate in `{C_{a→b}, C_{b→a}}`, removing all `s` `SWAP`s,
     and achieving cost `w(C') = w(C_CNTS) - s · w(S) + w(C_{a→b}) ≤ w(C_CNTS)`.
5. **Concrete SPMH (2002) libraries (`mctLibrary`, `cntLibrary`, `optTLibrary`):**
   Explicit positive-control `MCT`, `CNT` (`OPT`, ≤ 2 controls), and Travaglione et al. `OPT T`
   (≤ 2 controls, ≤ 1 ROM control) libraries with explicit gate classifications, reversibility proofs,
   and exact `ℕ∞` optimal circuit size equalities `optSizeWithSwap L Spec = optSizePure L Spec`.
-/

namespace OpenMath.Spmh2002RomK2Swap

/-! ### 1. Wire States, `SWAP`, Writable `CNOT`s, and Specifications -/

/-- State of a `k+2` ROM-based reversible circuit: `k` read-only ROM wires `x : Fin k → Bool`
and two writable wires `(a, b) : Bool × Bool`. -/
abbrev State (k : ℕ) := (Fin k → Bool) × Bool × Bool

/-- The two writable wires of a `k+2` ROM-based circuit. -/
inductive WritableWire
  | a
  | b
  deriving DecidableEq, Repr

/-- Swapping the two writable wire labels `a ↔ b`. -/
def WritableWire.flip : WritableWire → WritableWire
  | .a => .b
  | .b => .a

@[simp] lemma WritableWire.flip_flip (w : WritableWire) : w.flip.flip = w := by
  cases w <;> rfl

/-- The all-zero ROM input `0^k ∈ {0, 1}^k`. -/
def zeroRom (k : ℕ) : Fin k → Bool := fun _ => false

/-- The `SWAP` gate `S : (x, a, b) ↦ (x, b, a)` on the two writable wires. -/
def swapState {k : ℕ} (s : State k) : State k := (s.1, s.2.2, s.2.1)

/-- The writable `CNOT` gate `C_{a→b} : (x, a, b) ↦ (x, a, b ⊕ a)`. -/
def cnotAB {k : ℕ} (s : State k) : State k := (s.1, s.2.1, xor s.2.2 s.2.1)

/-- The writable `CNOT` gate `C_{b→a} : (x, a, b) ↦ (x, a ⊕ b, b)`. -/
def cnotBA {k : ℕ} (s : State k) : State k := (s.1, xor s.2.1 s.2.2, s.2.2)

/-- The SPMH (2002) oracle permutation `π_f : (x, a, b) ↦ (x, a, b ⊕ f(x))`. -/
def piF {k : ℕ} (f : (Fin k → Bool) → Bool) (s : State k) : State k :=
  (s.1, s.2.1, xor s.2.2 (f s.1))

@[simp] lemma swapState_involutive {k : ℕ} (s : State k) : swapState (swapState s) = s := by
  rcases s with ⟨x, a, b⟩
  rfl

lemma swapState_bijective (k : ℕ) : Function.Bijective (@swapState k) :=
  Function.Involutive.bijective swapState_involutive

@[simp] lemma swapState_zero {k : ℕ} (x : Fin k → Bool) :
    swapState (x, false, false) = (x, false, false) := rfl

lemma swapState_cnotAB_swapState {k : ℕ} (s : State k) :
    swapState (cnotAB (swapState s)) = cnotBA s := by
  rcases s with ⟨x, a, b⟩
  rfl

lemma swapState_cnotBA_swapState {k : ℕ} (s : State k) :
    swapState (cnotBA (swapState s)) = cnotAB s := by
  rcases s with ⟨x, a, b⟩
  rfl

/-- Exact 2-bit algebraic identity `C_{a→b} ∘ S ∘ C_{a→b} = C_{b→a}` (Step 5). -/
lemma cnotAB_swap_cnotAB_eq_cnotBA {k : ℕ} (s : State k) :
    cnotAB (swapState (cnotAB s)) = cnotBA s := by
  rcases s with ⟨x, a, b⟩
  cases a <;> cases b <;> rfl

/-- Equivalent execution-order identity `C_{b→a} ∘ C_{a→b} = S ∘ C_{b→a}`. -/
lemma cnotBA_cnotAB_eq_swap_cnotBA {k : ℕ} (s : State k) :
    cnotBA (cnotAB s) = swapState (cnotBA s) := by
  rcases s with ⟨x, a, b⟩
  cases a <;> cases b <;> rfl

/-- `(A)` Dirty ancilla, dirty target: `F(x, a, b) = (x, a, b ⊕ h(x, a))` for all `x, a, b`. -/
def SpecA {k : ℕ} (h : (Fin k → Bool) → Bool → Bool) (F : State k → State k) : Prop :=
  ∀ x a b, F (x, a, b) = (x, a, xor b (h x a))

/-- SPMH (2002) standard oracle specification `F = π_f` (special case of `SpecA` with `h(x,a)=f(x)`). -/
def SpecPi {k : ℕ} (f : (Fin k → Bool) → Bool) (F : State k → State k) : Prop :=
  ∀ s, F s = piF f s

/-- Swapped oracle specification `F = S ∘ π_f` from the `TARGET.md` algebraic reduction. -/
def SpecSwapPi {k : ℕ} (f : (Fin k → Bool) → Bool) (F : State k → State k) : Prop :=
  ∀ s, F s = swapState (piF f s)

lemma specPi_iff_specA {k : ℕ} (f : (Fin k → Bool) → Bool) (F : State k → State k) :
    SpecPi f F ↔ SpecA (fun x _ => f x) F := by
  constructor
  · intro hF x a b
    exact hF (x, a, b)
  · intro hF ⟨x, a, b⟩
    exact hF x a b

/-- `(A')` Symmetric dirty ancilla: `F(x, a, b) = (x, a ⊕ h(x, b), b)` for all `x, a, b`. -/
def SpecA' {k : ℕ} (h : (Fin k → Bool) → Bool → Bool) (F : State k → State k) : Prop :=
  ∀ x a b, F (x, a, b) = (x, xor a (h x b), b)

/-- `(B)` Clean ancilla (`a = 0`), dirty target: `F(x, 0, b) = (x, 0, b ⊕ f(x))`. -/
def SpecB {k : ℕ} (f : (Fin k → Bool) → Bool) (F : State k → State k) : Prop :=
  ∀ x b, F (x, false, b) = (x, false, xor b (f x))

/-- `(C)` Dirty ancilla, clean target (`b = 0`): `F(x, a, 0) = (x, a, f(x))`. -/
def SpecC {k : ℕ} (f : (Fin k → Bool) → Bool) (F : State k → State k) : Prop :=
  ∀ x a, F (x, a, false) = (x, a, f x)

/-- `(D)` Both ancilla and target clean (`a = b = 0`): `F(x, 0, 0) = (x, 0, f(x))`. -/
def SpecD {k : ℕ} (f : (Fin k → Bool) → Bool) (F : State k → State k) : Prop :=
  ∀ x, F (x, false, false) = (x, false, f x)

/-- Bundled representation of the five ancilla/target conventions `(A)`, `(A')`, `(B)`, `(C)`, `(D)`. -/
inductive CircuitSpec (k : ℕ)
  | specA (h : (Fin k → Bool) → Bool → Bool)
  | specA' (h : (Fin k → Bool) → Bool → Bool)
  | specB (f : (Fin k → Bool) → Bool)
  | specC (f : (Fin k → Bool) → Bool)
  | specD (f : (Fin k → Bool) → Bool)

/-- Satisfaction predicate for a bundled `CircuitSpec`. -/
def CircuitSpec.Satisfies {k : ℕ} : CircuitSpec k → (State k → State k) → Prop
  | .specA h, F => SpecA h F
  | .specA' h, F => SpecA' h F
  | .specB f, F => SpecB f F
  | .specC f, F => SpecC f F
  | .specD f, F => SpecD f F

/-! ### 2. Abstract `k+2` ROM Gate Library and Swap-Symmetric Additive Cost -/

/-- A reversible gate library `𝒢` on `k+2` ROM wires satisfying hypotheses (1)–(4) of `PROOF.md`:
1. ROM preservation (`rom_preserving`),
2. Presence of writable CNOTs `cAB` and `cBA` (`eval_cAB`, `eval_cBA`),
3. Involutive swap symmetry `conj g = S ∘ g ∘ S` (`conj_involutive`, `eval_conj`, `conj_cAB`, `conj_cBA`),
4. No hidden `b → a` coupling at `x = 0^k` for any `g ≠ cBA` (`no_hidden_ba`). -/
structure RomK2Library (k : ℕ) where
  Gate : Type
  [decEq : DecidableEq Gate]
  eval : Gate → State k → State k
  cAB : Gate
  cBA : Gate
  conj : Gate → Gate
  eval_cAB : ∀ s, eval cAB s = cnotAB s
  eval_cBA : ∀ s, eval cBA s = cnotBA s
  conj_involutive : ∀ g, conj (conj g) = g
  conj_cAB : conj cAB = cBA
  conj_cBA : conj cBA = cAB
  rom_preserving : ∀ g s, (eval g s).1 = s.1
  eval_conj : ∀ g s, eval (conj g) s = swapState (eval g (swapState s))
  no_hidden_ba : ∀ g : Gate, g ≠ cBA →
    ∃ c : Bool, ∀ a b : Bool, (eval g (zeroRom k, a, b)).2.1 = xor a c

attribute [instance] RomK2Library.decEq

lemma RomK2Library.cAB_ne_cBA {k : ℕ} (L : RomK2Library k) : L.cAB ≠ L.cBA := by
  intro h
  have hev := congrArg (fun g => (L.eval g (zeroRom k, false, true)).2.1) h
  rw [L.eval_cAB, L.eval_cBA] at hev
  exact Bool.false_ne_true hev

lemma RomK2Library.eval_swap_comm {k : ℕ} (L : RomK2Library k) (g : L.Gate) (s : State k) :
    L.eval g (swapState s) = swapState (L.eval (L.conj g) s) := by
  rw [L.eval_conj, swapState_involutive]

/-- Gates of `𝒢 ∪ {S}`. -/
inductive WithSwap (G : Type)
  | gate (g : G)
  | swap
  deriving DecidableEq, Repr

/-- A pure `𝒢`-circuit (list of gates in execution order: head applied first). -/
abbrev PureCircuit {k : ℕ} (L : RomK2Library k) := List L.Gate

/-- A `(𝒢 ∪ {S})`-circuit (list of gates in execution order: head applied first). -/
abbrev SwapCircuit {k : ℕ} (L : RomK2Library k) := List (WithSwap L.Gate)

/-- Evaluate a pure `𝒢`-circuit in execution order (head applied first). -/
def evalPure {k : ℕ} {L : RomK2Library k} : PureCircuit L → State k → State k
  | [], s => s
  | g :: gs, s => evalPure gs (L.eval g s)

/-- Evaluate a single gate in `𝒢 ∪ {S}`. -/
def evalWithSwapGate {k : ℕ} {L : RomK2Library k} : WithSwap L.Gate → State k → State k
  | .gate g, s => L.eval g s
  | .swap, s => swapState s

/-- Evaluate a `(𝒢 ∪ {S})`-circuit in execution order (head applied first). -/
def evalSwap {k : ℕ} {L : RomK2Library k} : SwapCircuit L → State k → State k
  | [], s => s
  | g :: gs, s => evalSwap gs (evalWithSwapGate g s)

/-- Embed a pure `𝒢`-circuit as a `(𝒢 ∪ {S})`-circuit with zero `S` gates. -/
def embedPure {k : ℕ} {L : RomK2Library k} : PureCircuit L → SwapCircuit L
  | [] => []
  | g :: gs => .gate g :: embedPure gs

/-- Number of `SWAP` gates in a `(𝒢 ∪ {S})`-circuit. -/
def swapCount {G : Type} : List (WithSwap G) → ℕ
  | [] => 0
  | .swap :: cs => swapCount cs + 1
  | .gate _ :: cs => swapCount cs

/-- List of non-`SWAP` gates appearing in a `(𝒢 ∪ {S})`-circuit, in order. -/
def nonSwapGates {G : Type} : List (WithSwap G) → List G
  | [] => []
  | .swap :: cs => nonSwapGates cs
  | .gate g :: cs => g :: nonSwapGates cs

/-- Conjugate every gate of a pure `𝒢`-circuit by `S` (exchanging wire labels `a ↔ b`). -/
def conjPure {k : ℕ} {L : RomK2Library k} : PureCircuit L → PureCircuit L
  | [] => []
  | g :: gs => L.conj g :: conjPure gs

/-- Conjugate every non-`S` gate of a `(𝒢 ∪ {S})`-circuit by `S`, keeping `S` fixed. -/
def conjSwap {k : ℕ} {L : RomK2Library k} : SwapCircuit L → SwapCircuit L
  | [] => []
  | .gate g :: cs => .gate (L.conj g) :: conjSwap cs
  | .swap :: cs => .swap :: conjSwap cs

/-- Swap-symmetric additive gate cost `w : 𝒢 ∪ {S} → ℝ≥0` with `w(conj g) = w(g)` and
`w(S) ≥ w(C_{a→b}) = w(C_{b→a})`. -/
structure SwapSymmetricCost {k : ℕ} (L : RomK2Library k) where
  gateCost : L.Gate → ℝ
  swapWeight : ℝ
  gateCost_nonneg : ∀ g, 0 ≤ gateCost g
  swapWeight_nonneg : 0 ≤ swapWeight
  gateCost_conj : ∀ g, gateCost (L.conj g) = gateCost g
  cAB_le_swap : gateCost L.cAB ≤ swapWeight

lemma SwapSymmetricCost.gateCost_cBA {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L) :
    w.gateCost L.cBA = w.gateCost L.cAB := by
  rw [← L.conj_cAB, w.gateCost_conj]

/-- Unit gate count cost `w ≡ 1`. -/
def unitCost {k : ℕ} (L : RomK2Library k) : SwapSymmetricCost L where
  gateCost := fun _ => 1
  swapWeight := 1
  gateCost_nonneg := fun _ => by norm_num
  swapWeight_nonneg := by norm_num
  gateCost_conj := fun _ => rfl
  cAB_le_swap := le_rfl

/-- Additive cost of a pure `𝒢`-circuit. -/
def pureCost {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L) : PureCircuit L → ℝ
  | [] => 0
  | g :: gs => w.gateCost g + pureCost w gs

/-- Additive cost of a `(𝒢 ∪ {S})`-circuit. -/
def swapCost {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L) : SwapCircuit L → ℝ
  | [] => 0
  | .gate g :: cs => w.gateCost g + swapCost w cs
  | .swap :: cs => w.swapWeight + swapCost w cs

/-! ### 3. Elementary Properties of Evaluation, Counts, Conjugation, and Cost -/

@[simp] lemma evalPure_nil {k : ℕ} {L : RomK2Library k} (s : State k) :
    evalPure (L := L) [] s = s := rfl

@[simp] lemma evalPure_cons {k : ℕ} {L : RomK2Library k} (g : L.Gate) (gs : PureCircuit L)
    (s : State k) : evalPure (g :: gs) s = evalPure gs (L.eval g s) := rfl

lemma evalPure_append {k : ℕ} {L : RomK2Library k} (c₁ c₂ : PureCircuit L) (s : State k) :
    evalPure (c₁ ++ c₂) s = evalPure c₂ (evalPure c₁ s) := by
  induction c₁ generalizing s with
  | nil => rfl
  | cons g gs ih => simp [evalPure, ih]

lemma evalSwap_append {k : ℕ} {L : RomK2Library k} (c₁ c₂ : SwapCircuit L) (s : State k) :
    evalSwap (c₁ ++ c₂) s = evalSwap c₂ (evalSwap c₁ s) := by
  induction c₁ generalizing s with
  | nil => rfl
  | cons g gs ih => simp [evalSwap, ih]

@[simp] lemma evalSwap_embedPure {k : ℕ} {L : RomK2Library k} (c : PureCircuit L) (s : State k) :
    evalSwap (embedPure c) s = evalPure c s := by
  induction c generalizing s with
  | nil => rfl
  | cons g gs ih => exact ih (L.eval g s)

@[simp] lemma length_embedPure {k : ℕ} {L : RomK2Library k} (c : PureCircuit L) :
    (embedPure c).length = c.length := by
  induction c with
  | nil => rfl
  | cons _ gs ih => simp [embedPure, ih]

@[simp] lemma swapCount_embedPure {k : ℕ} {L : RomK2Library k} (c : PureCircuit L) :
    swapCount (embedPure c) = 0 := by
  induction c with
  | nil => rfl
  | cons _ gs ih => exact ih

@[simp] lemma nonSwapGates_embedPure {k : ℕ} {L : RomK2Library k} (c : PureCircuit L) :
    nonSwapGates (embedPure c) = c := by
  induction c with
  | nil => rfl
  | cons _ gs ih => simp [embedPure, nonSwapGates, ih]

lemma length_eq_swapCount_add_nonSwapGates {G : Type} (c : List (WithSwap G)) :
    c.length = swapCount c + (nonSwapGates c).length := by
  induction c with
  | nil => rfl
  | cons g cs ih =>
    cases g <;> simp [swapCount, nonSwapGates, ih] <;> omega

lemma swapCount_le_length {G : Type} (c : List (WithSwap G)) : swapCount c ≤ c.length := by
  have := length_eq_swapCount_add_nonSwapGates c
  omega

@[simp] lemma length_conjPure {k : ℕ} {L : RomK2Library k} (c : PureCircuit L) :
    (conjPure c).length = c.length := by
  induction c with
  | nil => rfl
  | cons _ gs ih => simp [conjPure, ih]

@[simp] lemma length_conjSwap {k : ℕ} {L : RomK2Library k} (c : SwapCircuit L) :
    (conjSwap c).length = c.length := by
  induction c with
  | nil => rfl
  | cons g cs ih => cases g <;> simp [conjSwap, ih]

@[simp] lemma swapCount_conjSwap {k : ℕ} {L : RomK2Library k} (c : SwapCircuit L) :
    swapCount (conjSwap c) = swapCount c := by
  induction c with
  | nil => rfl
  | cons g cs ih =>
    cases g <;> simp [conjSwap, swapCount, ih]

lemma nonSwapGates_conjSwap {k : ℕ} {L : RomK2Library k} (c : SwapCircuit L) :
    nonSwapGates (conjSwap c) = conjPure (nonSwapGates c) := by
  induction c with
  | nil => rfl
  | cons g cs ih =>
    cases g <;> simp [conjSwap, nonSwapGates, conjPure, ih]

lemma evalPure_conjPure {k : ℕ} {L : RomK2Library k} (c : PureCircuit L) (s : State k) :
    evalPure (conjPure c) s = swapState (evalPure c (swapState s)) := by
  induction c generalizing s with
  | nil => simp [conjPure, evalPure]
  | cons g gs ih =>
    simp only [conjPure, evalPure]
    rw [ih, L.eval_conj, swapState_involutive]

lemma evalSwap_conjSwap {k : ℕ} {L : RomK2Library k} (c : SwapCircuit L) (s : State k) :
    evalSwap (conjSwap c) s = swapState (evalSwap c (swapState s)) := by
  induction c generalizing s with
  | nil => simp [conjSwap, evalSwap]
  | cons g cs ih =>
    cases g with
    | gate g =>
      simp only [conjSwap, evalSwap, evalWithSwapGate]
      rw [ih, L.eval_conj, swapState_involutive]
    | swap =>
      simp only [conjSwap, evalSwap, evalWithSwapGate]
      rw [ih, swapState_involutive]

lemma countP_conjPure {k : ℕ} {L : RomK2Library k} (c : PureCircuit L)
    (Q : L.Gate → Bool) (hQ : ∀ g, Q (L.conj g) = Q g) :
    (conjPure c).countP Q = c.countP Q := by
  induction c with
  | nil => rfl
  | cons g gs ih => simp [conjPure, List.countP_cons, hQ, ih]

@[simp] lemma pureCost_append {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L)
    (c₁ c₂ : PureCircuit L) : pureCost w (c₁ ++ c₂) = pureCost w c₁ + pureCost w c₂ := by
  induction c₁ with
  | nil => simp [pureCost]
  | cons g gs ih => simp [pureCost, ih, add_assoc]

@[simp] lemma pureCost_conjPure {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L)
    (c : PureCircuit L) : pureCost w (conjPure c) = pureCost w c := by
  induction c with
  | nil => rfl
  | cons g gs ih => simp [conjPure, pureCost, w.gateCost_conj, ih]

@[simp] lemma swapCost_conjSwap {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L)
    (c : SwapCircuit L) : swapCost w (conjSwap c) = swapCost w c := by
  induction c with
  | nil => rfl
  | cons g cs ih =>
    cases g <;> simp [conjSwap, swapCost, w.gateCost_conj, ih]

@[simp] lemma swapCost_embedPure {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L)
    (c : PureCircuit L) : swapCost w (embedPure c) = pureCost w c := by
  induction c with
  | nil => rfl
  | cons g gs ih => simp [embedPure, swapCost, pureCost, ih]

lemma pureCost_unitCost {k : ℕ} {L : RomK2Library k} (c : PureCircuit L) :
    pureCost (unitCost L) c = (c.length : ℝ) := by
  induction c with
  | nil => simp [pureCost]
  | cons g gs ih =>
    simp only [pureCost, List.length_cons, Nat.cast_add, Nat.cast_one]
    rw [ih]
    change (1 : ℝ) + (gs.length : ℝ) = (gs.length : ℝ) + 1
    ring

lemma swapCost_unitCost {k : ℕ} {L : RomK2Library k} (c : SwapCircuit L) :
    swapCost (unitCost L) c = (c.length : ℝ) := by
  induction c with
  | nil => simp [swapCost]
  | cons g cs ih =>
    cases g <;>
      (simp only [swapCost, List.length_cons, Nat.cast_add, Nat.cast_one];
       rw [ih];
       change (1 : ℝ) + (cs.length : ℝ) = (cs.length : ℝ) + 1;
       ring)

lemma pureCost_nonneg {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L) (c : PureCircuit L) :
    0 ≤ pureCost w c := by
  induction c with
  | nil => simp [pureCost]
  | cons g gs ih => exact add_nonneg (w.gateCost_nonneg g) ih

lemma swapCost_nonneg {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L) (c : SwapCircuit L) :
    0 ≤ swapCost w c := by
  induction c with
  | nil => simp [swapCost]
  | cons g cs ih =>
    cases g with
    | gate g => exact add_nonneg (w.gateCost_nonneg g) ih
    | swap => exact add_nonneg w.swapWeight_nonneg ih

/-! ### 4. Step 1: Pushing All `S` Gates to the Output (`C_CNTS = S^s ∘ P`) -/

/-- `S^n` on `State k`, equal to `id` for even `n` and `S` for odd `n`. -/
def swapPow {k : ℕ} (n : ℕ) (s : State k) : State k :=
  if n % 2 = 0 then s else swapState s

lemma swapPow_succ {k : ℕ} (n : ℕ) (s : State k) :
    swapPow (n + 1) s = swapPow n (swapState s) := by
  unfold swapPow
  by_cases h : n % 2 = 0
  · have h1 : (n + 1) % 2 ≠ 0 := by omega
    simp [h, h1]
  · have h1 : (n + 1) % 2 = 0 := by omega
    simp [h, h1]

lemma swapPow_even {k : ℕ} {n : ℕ} (hn : n % 2 = 0) (s : State k) : swapPow n s = s := by
  simp [swapPow, hn]

lemma swapPow_odd {k : ℕ} {n : ℕ} (hn : n % 2 = 1) (s : State k) : swapPow n s = swapState s := by
  have : n % 2 ≠ 0 := by omega
  simp [swapPow, this]

/-- Commute all `S` gates in `c` to the output side using `G ∘ S = S ∘ conj G`, producing a pure
`𝒢`-circuit `P = pushSwaps c` such that `evalSwap c = S^(swapCount c) ∘ evalPure P`. -/
def pushSwaps {k : ℕ} {L : RomK2Library k} : SwapCircuit L → PureCircuit L
  | [] => []
  | .gate g :: cs => g :: pushSwaps cs
  | .swap :: cs => conjPure (pushSwaps cs)

/-- **Step 1 (Semantics):** `evalSwap c s = S^(swapCount c) (evalPure (pushSwaps c) s)`. -/
theorem evalSwap_eq_swapPow_pushSwaps {k : ℕ} {L : RomK2Library k}
    (c : SwapCircuit L) (s : State k) :
    evalSwap c s = swapPow (swapCount c) (evalPure (pushSwaps c) s) := by
  induction c generalizing s with
  | nil => simp [evalSwap, swapCount, pushSwaps, swapPow]
  | cons g cs ih =>
    cases g with
    | gate g =>
      simp only [evalSwap, evalWithSwapGate, swapCount, pushSwaps, evalPure]
      exact ih (L.eval g s)
    | swap =>
      simp only [evalSwap, evalWithSwapGate, swapCount, pushSwaps]
      rw [ih (swapState s), evalPure_conjPure, swapPow_succ, swapState_involutive]

/-- **Step 1 (Length):** `|pushSwaps c| = |nonSwapGates c| = |c| - swapCount c`. -/
lemma length_pushSwaps {k : ℕ} {L : RomK2Library k} (c : SwapCircuit L) :
    (pushSwaps c).length = (nonSwapGates c).length := by
  induction c with
  | nil => rfl
  | cons g cs ih =>
    cases g <;> simp [pushSwaps, nonSwapGates, ih]

lemma length_pushSwaps_sub {k : ℕ} {L : RomK2Library k} (c : SwapCircuit L) :
    (pushSwaps c).length = c.length - swapCount c := by
  have h := length_eq_swapCount_add_nonSwapGates c
  rw [length_pushSwaps]
  omega

/-- **Step 1 (Gate counts):** `pushSwaps c` preserves every `conj`-invariant gate count. -/
lemma countP_pushSwaps {k : ℕ} {L : RomK2Library k} (c : SwapCircuit L)
    (Q : L.Gate → Bool) (hQ : ∀ g, Q (L.conj g) = Q g) :
    (pushSwaps c).countP Q = (nonSwapGates c).countP Q := by
  induction c with
  | nil => rfl
  | cons g cs ih =>
    cases g with
    | gate g => simp [pushSwaps, nonSwapGates, List.countP_cons, ih]
    | swap => simp [pushSwaps, nonSwapGates, countP_conjPure _ Q hQ, ih]

/-- **Step 1 (Cost):** `w(pushSwaps c) = w(c) - swapCount(c) · w(S)`. -/
lemma pureCost_pushSwaps {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L)
    (c : SwapCircuit L) :
    pureCost w (pushSwaps c) = swapCost w c - (swapCount c : ℝ) * w.swapWeight := by
  induction c with
  | nil => simp [pushSwaps, pureCost, swapCost, swapCount]
  | cons g cs ih =>
    cases g with
    | gate g =>
      simp only [pushSwaps, pureCost, swapCost, swapCount]
      linarith
    | swap =>
      simp only [pushSwaps, pureCost_conjPure, swapCost, swapCount]
      push_cast
      linarith

/-! ### 5. Step 4: The `C_{b→a}`-Forcing Lemma on Slice `x = 0^k` -/

/-- **Forcing Lemma (Slice `x = 0^k`):** Any pure `𝒢`-circuit `P` containing no `C_{b→a}` gate
acts on the `a`-coordinate of `(0^k, a, b)` as `a ↦ a ⊕ c` for a single constant `c : Bool`,
independent of `b`. -/
theorem evalPure_zeroRom_a_of_not_mem_cBA {k : ℕ} {L : RomK2Library k}
    (P : PureCircuit L) (hno : L.cBA ∉ P) :
    ∃ c : Bool, ∀ a b : Bool, (evalPure P (zeroRom k, a, b)).2.1 = xor a c := by
  induction P with
  | nil =>
    exact ⟨false, fun a b => by simp [evalPure]⟩
  | cons g gs ih =>
    have hg : g ≠ L.cBA := fun heq => hno (by simp [heq])
    have hgs : L.cBA ∉ gs := fun hmem => hno (List.mem_cons_of_mem g hmem)
    obtain ⟨c₁, hc₁⟩ := L.no_hidden_ba g hg
    obtain ⟨c₂, hc₂⟩ := ih hgs
    refine ⟨xor c₁ c₂, fun a b => ?_⟩
    simp only [evalPure]
    have hrom : (L.eval g (zeroRom k, a, b)).1 = zeroRom k :=
      L.rom_preserving g (zeroRom k, a, b)
    have hs : L.eval g (zeroRom k, a, b) =
        (zeroRom k, (L.eval g (zeroRom k, a, b)).2.1, (L.eval g (zeroRom k, a, b)).2.2) := by
      cases h : L.eval g (zeroRom k, a, b) with
      | mk x ab =>
        cases ab with
        | mk a' b' =>
          simp only [h] at hrom
          subst hrom
          rfl
    rw [hs, hc₂, hc₁]
    cases a <;> cases c₁ <;> cases c₂ <;> rfl

/-- In Case `(A)`, if `evalPure P = S ∘ F` with `SpecA h F`, then `C_{b→a} ∈ P`. -/
lemma cBA_mem_of_specA {k : ℕ} {L : RomK2Library k}
    {h : (Fin k → Bool) → Bool → Bool} {F : State k → State k}
    (hspec : SpecA h F) (P : PureCircuit L) (hP : ∀ s, evalPure P s = swapState (F s)) :
    L.cBA ∈ P := by
  by_contra hno
  obtain ⟨c, hc⟩ := evalPure_zeroRom_a_of_not_mem_cBA P hno
  have h0 : (evalPure P (zeroRom k, false, false)).2.1 = h (zeroRom k) false := by
    rw [hP, hspec]; simp [swapState]
  have h1 : (evalPure P (zeroRom k, false, true)).2.1 = xor true (h (zeroRom k) false) := by
    rw [hP, hspec]; simp [swapState]
  have hc0 := hc false false
  have hc1 := hc false true
  rw [h0] at hc0
  rw [h1] at hc1
  have heq : h (zeroRom k) false = xor true (h (zeroRom k) false) := hc0.trans hc1.symm
  cases h (zeroRom k) false <;> simp at heq

/-- In Case `(B)`, if `evalPure P = S ∘ F` with `SpecB f F`, then `C_{b→a} ∈ P`. -/
lemma cBA_mem_of_specB {k : ℕ} {L : RomK2Library k}
    {f : (Fin k → Bool) → Bool} {F : State k → State k}
    (hspec : SpecB f F) (P : PureCircuit L) (hP : ∀ s, evalPure P s = swapState (F s)) :
    L.cBA ∈ P := by
  by_contra hno
  obtain ⟨c, hc⟩ := evalPure_zeroRom_a_of_not_mem_cBA P hno
  have h0 : (evalPure P (zeroRom k, false, false)).2.1 = f (zeroRom k) := by
    rw [hP, hspec]; simp [swapState]
  have h1 : (evalPure P (zeroRom k, false, true)).2.1 = xor true (f (zeroRom k)) := by
    rw [hP, hspec]; simp [swapState]
  have hc0 := hc false false
  have hc1 := hc false true
  rw [h0] at hc0
  rw [h1] at hc1
  have heq : f (zeroRom k) = xor true (f (zeroRom k)) := hc0.trans hc1.symm
  cases f (zeroRom k) <;> simp at heq

/-- In Case `(C)`, if `evalPure P = S ∘ F` with `SpecC f F`, then `C_{b→a} ∈ P`. -/
lemma cBA_mem_of_specC {k : ℕ} {L : RomK2Library k}
    {f : (Fin k → Bool) → Bool} {F : State k → State k}
    (hspec : SpecC f F) (P : PureCircuit L) (hP : ∀ s, evalPure P s = swapState (F s)) :
    L.cBA ∈ P := by
  by_contra hno
  obtain ⟨c, hc⟩ := evalPure_zeroRom_a_of_not_mem_cBA P hno
  have h0 : (evalPure P (zeroRom k, false, false)).2.1 = f (zeroRom k) := by
    rw [hP, hspec]; simp [swapState]
  have h1 : (evalPure P (zeroRom k, true, false)).2.1 = f (zeroRom k) := by
    rw [hP, hspec]; simp [swapState]
  have hc0 := hc false false
  have hc1 := hc true false
  rw [h0] at hc0
  rw [h1] at hc1
  have heq : xor false c = xor true c := hc0.symm.trans hc1
  cases c <;> simp at heq

/-! ### 6. Step 5: Exact `SWAP` Elimination via `C_{b→a} = C_{a→b} ∘ S ∘ C_{a→b}` -/

/-- **Step 5 (Exact Odd-SWAP Elimination):** Whenever a pure `𝒢`-circuit `P` contains `C_{b→a}`,
there exists a pure `𝒢`-circuit `C'` computing `S ∘ P` identically on all `{0, 1}^{k+2}`, with:
- `|C'| = |P| + 1`,
- identical `conj`-invariant gate counts outside `{C_{a→b}, C_{b→a}}` and `+1` gate in
  `{C_{a→b}, C_{b→a}}`,
- exact additive cost `w(C') = w(P) + w(C_{a→b})`. -/
theorem elim_odd_swap_of_cBA_mem {k : ℕ} {L : RomK2Library k}
    (P : PureCircuit L) (hmem : L.cBA ∈ P) :
    ∃ C' : PureCircuit L,
      (∀ s, evalPure C' s = swapState (evalPure P s)) ∧
      C'.length = P.length + 1 ∧
      (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
        C'.countP Q = P.countP Q + if Q L.cAB then 1 else 0) ∧
      (∀ w : SwapSymmetricCost L, pureCost w C' = pureCost w P + w.gateCost L.cAB) := by
  obtain ⟨B, A, rfl⟩ := List.mem_iff_append.mp hmem
  refine ⟨B ++ [L.cAB, L.cBA] ++ conjPure A, ?_, ?_, ?_, ?_⟩
  · intro s
    simp only [evalPure_append, evalPure_cons, evalPure_nil, evalPure_conjPure,
      L.eval_cAB, L.eval_cBA]
    rw [cnotBA_cnotAB_eq_swap_cnotBA, swapState_involutive]
  · simp
    omega
  · intro Q hQ
    simp only [List.countP_append, List.countP_cons, List.countP_nil, countP_conjPure _ Q hQ]
    omega
  · intro w
    simp only [pureCost_append, pureCost, pureCost_conjPure]
    ring

/-! ### 7. Main Theorem: Elimination of `SWAP` for All 5 Conventions (A, A', B, C, D) -/

/-- Helper unifying Cases `(A)`, `(B)`, `(C)`: whenever odd `s` forces `C_{b→a} ∈ pushSwaps C`,
there exists a pure `𝒢`-circuit `C'` computing the **exact same permutation on all `{0,1}^{k+2}`**
with the exact length, gate-count, and cost guarantees of `PROOF.md`. -/
private theorem elim_swap_exact_of_forcing {k : ℕ} {L : RomK2Library k}
    (C : SwapCircuit L)
    (hforce : swapCount C % 2 = 1 → L.cBA ∈ pushSwaps C) :
    ∃ C' : PureCircuit L,
      (∀ s, evalPure C' s = evalSwap C s) ∧
      (swapCount C % 2 = 0 →
        C'.length = C.length - swapCount C ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight ∧
          pureCost w C' ≤ swapCost w C)) ∧
      (swapCount C % 2 = 1 →
        C'.length = C.length - swapCount C + 1 ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q + if Q L.cAB then 1 else 0) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight + w.gateCost L.cAB ∧
          pureCost w C' ≤ swapCost w C)) ∧
      C'.length ≤ C.length ∧
      (∀ w : SwapSymmetricCost L, pureCost w C' ≤ swapCost w C) := by
  by_cases hpar : swapCount C % 2 = 0
  · refine ⟨pushSwaps C, ?_, ?_, ?_, ?_, ?_⟩
    · intro s
      rw [evalSwap_eq_swapPow_pushSwaps, swapPow_even hpar]
    · intro _
      refine ⟨length_pushSwaps_sub C, fun Q hQ => countP_pushSwaps C Q hQ, fun w => ?_⟩
      refine ⟨pureCost_pushSwaps w C, ?_⟩
      rw [pureCost_pushSwaps]
      have hsw : (0 : ℝ) ≤ (swapCount C : ℝ) * w.swapWeight :=
        mul_nonneg (Nat.cast_nonneg _) w.swapWeight_nonneg
      linarith
    · intro hodd
      omega
    · rw [length_pushSwaps_sub]
      exact Nat.sub_le _ _
    · intro w
      rw [pureCost_pushSwaps]
      have hsw : (0 : ℝ) ≤ (swapCount C : ℝ) * w.swapWeight :=
        mul_nonneg (Nat.cast_nonneg _) w.swapWeight_nonneg
      linarith
  · have hodd : swapCount C % 2 = 1 := by omega
    have hs1 : 1 ≤ swapCount C := by omega
    have hslen : swapCount C ≤ C.length := swapCount_le_length C
    obtain ⟨C', heval, hlen, hcnt, hcost⟩ := elim_odd_swap_of_cBA_mem (pushSwaps C) (hforce hodd)
    refine ⟨C', ?_, ?_, ?_, ?_, ?_⟩
    · intro s
      rw [heval, evalSwap_eq_swapPow_pushSwaps, swapPow_odd hodd]
    · intro heven
      omega
    · intro _
      refine ⟨?_, ?_, ?_⟩
      · rw [hlen, length_pushSwaps_sub]
      · intro Q hQ
        rw [hcnt Q hQ, countP_pushSwaps C Q hQ]
      · intro w
        have hce : pureCost w C' =
            swapCost w C - (swapCount C : ℝ) * w.swapWeight + w.gateCost L.cAB := by
          rw [hcost w, pureCost_pushSwaps]
        refine ⟨hce, ?_⟩
        have hs1r : (1 : ℝ) ≤ (swapCount C : ℝ) := by exact_mod_cast hs1
        have hmul : w.swapWeight ≤ (swapCount C : ℝ) * w.swapWeight := by
          nlinarith [w.swapWeight_nonneg]
        linarith [w.cAB_le_swap]
    · rw [hlen, length_pushSwaps_sub]
      omega
    · intro w
      have hce : pureCost w C' =
          swapCost w C - (swapCount C : ℝ) * w.swapWeight + w.gateCost L.cAB := by
        rw [hcost w, pureCost_pushSwaps]
      have hs1r : (1 : ℝ) ≤ (swapCount C : ℝ) := by exact_mod_cast hs1
      have hmul : w.swapWeight ≤ (swapCount C : ℝ) * w.swapWeight := by
        nlinarith [w.swapWeight_nonneg]
      linarith [w.cAB_le_swap]

/-- **Main Theorem — Case `(A)` (Dirty ancilla, dirty target):**
Every `(𝒢 ∪ {S})`-circuit satisfying `SpecA h` can be replaced by a pure `𝒢`-circuit `C'`
computing the **exact same permutation on all `{0,1}^{k+2}`**, with zero `S` gates, exact
`conj`-invariant gate-count preservation, and cost `w(C') ≤ w(C)`. -/
theorem swap_elimination_specA {k : ℕ} {L : RomK2Library k}
    (h : (Fin k → Bool) → Bool → Bool) (C : SwapCircuit L) (hspec : SpecA h (evalSwap C)) :
    ∃ C' : PureCircuit L,
      (∀ s, evalPure C' s = evalSwap C s) ∧
      SpecA h (evalPure C') ∧
      (swapCount C % 2 = 0 →
        C'.length = C.length - swapCount C ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight ∧
          pureCost w C' ≤ swapCost w C)) ∧
      (swapCount C % 2 = 1 →
        C'.length = C.length - swapCount C + 1 ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q + if Q L.cAB then 1 else 0) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight + w.gateCost L.cAB ∧
          pureCost w C' ≤ swapCost w C)) ∧
      C'.length ≤ C.length ∧
      (∀ w : SwapSymmetricCost L, pureCost w C' ≤ swapCost w C) := by
  obtain ⟨C', heval, heven, hodd, hlen, hcost⟩ := elim_swap_exact_of_forcing C (fun hpar =>
    cBA_mem_of_specA hspec (pushSwaps C) (fun s => by
      rw [evalSwap_eq_swapPow_pushSwaps, swapPow_odd hpar, swapState_involutive]))
  refine ⟨C', heval, ?_, heven, hodd, hlen, hcost⟩
  intro x a b
  rw [heval, hspec]

/-- **Main Theorem — Case `(A')` (Symmetric dirty ancilla):**
Reduced to Case `(A)` by `S`-conjugation. -/
theorem swap_elimination_specA' {k : ℕ} {L : RomK2Library k}
    (h : (Fin k → Bool) → Bool → Bool) (C : SwapCircuit L) (hspec : SpecA' h (evalSwap C)) :
    ∃ C' : PureCircuit L,
      (∀ s, evalPure C' s = evalSwap C s) ∧
      SpecA' h (evalPure C') ∧
      (swapCount C % 2 = 0 →
        C'.length = C.length - swapCount C ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight ∧
          pureCost w C' ≤ swapCost w C)) ∧
      (swapCount C % 2 = 1 →
        C'.length = C.length - swapCount C + 1 ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q + if Q L.cAB then 1 else 0) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight + w.gateCost L.cAB ∧
          pureCost w C' ≤ swapCost w C)) ∧
      C'.length ≤ C.length ∧
      (∀ w : SwapSymmetricCost L, pureCost w C' ≤ swapCost w C) := by
  have hspecConj : SpecA h (evalSwap (conjSwap C)) := by
    intro x a b
    rw [evalSwap_conjSwap]
    change swapState (evalSwap C (x, b, a)) = (x, a, xor b (h x a))
    rw [hspec]
    rfl
  obtain ⟨C'', heval'', _, heven'', hodd'', hlen'', hcost''⟩ :=
    swap_elimination_specA h (conjSwap C) hspecConj
  refine ⟨conjPure C'', ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro s
    rw [evalPure_conjPure, heval'', evalSwap_conjSwap, swapState_involutive, swapState_involutive]
  · intro x a b
    rw [evalPure_conjPure, heval'', evalSwap_conjSwap, swapState_involutive, swapState_involutive,
      hspec]
  · intro hpar
    rw [← swapCount_conjSwap C] at hpar
    obtain ⟨hl, hc, hw⟩ := heven'' hpar
    refine ⟨?_, ?_, ?_⟩
    · simpa [length_conjPure, length_conjSwap, swapCount_conjSwap] using hl
    · intro Q hQ
      rw [countP_conjPure _ Q hQ, hc Q hQ, nonSwapGates_conjSwap, countP_conjPure _ Q hQ]
    · intro w
      simpa [pureCost_conjPure, swapCost_conjSwap, swapCount_conjSwap] using hw w
  · intro hpar
    rw [← swapCount_conjSwap C] at hpar
    obtain ⟨hl, hc, hw⟩ := hodd'' hpar
    refine ⟨?_, ?_, ?_⟩
    · simpa [length_conjPure, length_conjSwap, swapCount_conjSwap] using hl
    · intro Q hQ
      rw [countP_conjPure _ Q hQ, hc Q hQ, nonSwapGates_conjSwap, countP_conjPure _ Q hQ]
    · intro w
      simpa [pureCost_conjPure, swapCost_conjSwap, swapCount_conjSwap] using hw w
  · simpa [length_conjPure, length_conjSwap] using hlen''
  · intro w
    simpa [pureCost_conjPure, swapCost_conjSwap] using hcost'' w

/-- **Main Theorem — Case `(B)` (Clean ancilla `a = 0`, dirty target):** -/
theorem swap_elimination_specB {k : ℕ} {L : RomK2Library k}
    (f : (Fin k → Bool) → Bool) (C : SwapCircuit L) (hspec : SpecB f (evalSwap C)) :
    ∃ C' : PureCircuit L,
      (∀ s, evalPure C' s = evalSwap C s) ∧
      SpecB f (evalPure C') ∧
      (swapCount C % 2 = 0 →
        C'.length = C.length - swapCount C ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight ∧
          pureCost w C' ≤ swapCost w C)) ∧
      (swapCount C % 2 = 1 →
        C'.length = C.length - swapCount C + 1 ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q + if Q L.cAB then 1 else 0) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight + w.gateCost L.cAB ∧
          pureCost w C' ≤ swapCost w C)) ∧
      C'.length ≤ C.length ∧
      (∀ w : SwapSymmetricCost L, pureCost w C' ≤ swapCost w C) := by
  obtain ⟨C', heval, heven, hodd, hlen, hcost⟩ := elim_swap_exact_of_forcing C (fun hpar =>
    cBA_mem_of_specB hspec (pushSwaps C) (fun s => by
      rw [evalSwap_eq_swapPow_pushSwaps, swapPow_odd hpar, swapState_involutive]))
  refine ⟨C', heval, ?_, heven, hodd, hlen, hcost⟩
  intro x b
  rw [heval, hspec]

/-- **Main Theorem — Case `(C)` (Dirty ancilla, clean target `b = 0`):** -/
theorem swap_elimination_specC {k : ℕ} {L : RomK2Library k}
    (f : (Fin k → Bool) → Bool) (C : SwapCircuit L) (hspec : SpecC f (evalSwap C)) :
    ∃ C' : PureCircuit L,
      (∀ s, evalPure C' s = evalSwap C s) ∧
      SpecC f (evalPure C') ∧
      (swapCount C % 2 = 0 →
        C'.length = C.length - swapCount C ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight ∧
          pureCost w C' ≤ swapCost w C)) ∧
      (swapCount C % 2 = 1 →
        C'.length = C.length - swapCount C + 1 ∧
        (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
          C'.countP Q = (nonSwapGates C).countP Q + if Q L.cAB then 1 else 0) ∧
        (∀ w : SwapSymmetricCost L,
          pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight + w.gateCost L.cAB ∧
          pureCost w C' ≤ swapCost w C)) ∧
      C'.length ≤ C.length ∧
      (∀ w : SwapSymmetricCost L, pureCost w C' ≤ swapCost w C) := by
  obtain ⟨C', heval, heven, hodd, hlen, hcost⟩ := elim_swap_exact_of_forcing C (fun hpar =>
    cBA_mem_of_specC hspec (pushSwaps C) (fun s => by
      rw [evalSwap_eq_swapPow_pushSwaps, swapPow_odd hpar, swapState_involutive]))
  refine ⟨C', heval, ?_, heven, hodd, hlen, hcost⟩
  intro x a
  rw [heval, hspec]

/-- **Main Theorem — Case `(D)` (Both clean `a = b = 0`):**
Removing all `s` `SWAP` gates strictly decreases gate count whenever `s ≥ 1` (and strictly decreases
cost whenever `s ≥ 1` and `w(S) > 0`), with NO extra `CNOT` added. -/
theorem swap_elimination_specD {k : ℕ} {L : RomK2Library k}
    (f : (Fin k → Bool) → Bool) (C : SwapCircuit L) (hspec : SpecD f (evalSwap C)) :
    ∃ C' : PureCircuit L,
      SpecD f (evalPure C') ∧
      C'.length = C.length - swapCount C ∧
      C'.length ≤ C.length ∧
      (0 < swapCount C → C'.length < C.length) ∧
      (∀ Q : L.Gate → Bool, (∀ g, Q (L.conj g) = Q g) →
        C'.countP Q = (nonSwapGates C).countP Q) ∧
      (∀ w : SwapSymmetricCost L,
        pureCost w C' = swapCost w C - (swapCount C : ℝ) * w.swapWeight ∧
        pureCost w C' ≤ swapCost w C ∧
        (0 < swapCount C → 0 < w.swapWeight → pureCost w C' < swapCost w C)) := by
  have hslen := swapCount_le_length C
  by_cases hpar : swapCount C % 2 = 0
  · refine ⟨pushSwaps C, ?_, length_pushSwaps_sub C, ?_, ?_, fun Q hQ => countP_pushSwaps C Q hQ,
      fun w => ?_⟩
    · intro x
      have h := evalSwap_eq_swapPow_pushSwaps C (x, false, false)
      rw [swapPow_even hpar] at h
      rw [← h, hspec]
    · rw [length_pushSwaps_sub]; exact Nat.sub_le _ _
    · intro hpos; rw [length_pushSwaps_sub]; omega
    · refine ⟨pureCost_pushSwaps w C, ?_, ?_⟩
      · rw [pureCost_pushSwaps]
        have hsw : (0 : ℝ) ≤ (swapCount C : ℝ) * w.swapWeight :=
          mul_nonneg (Nat.cast_nonneg _) w.swapWeight_nonneg
        linarith
      · intro hpos hwpos
        rw [pureCost_pushSwaps]
        have hposr : (0 : ℝ) < (swapCount C : ℝ) := by exact_mod_cast hpos
        have hmul : 0 < (swapCount C : ℝ) * w.swapWeight := mul_pos hposr hwpos
        linarith
  · have hodd : swapCount C % 2 = 1 := by omega
    refine ⟨conjPure (pushSwaps C), ?_, ?_, ?_, ?_, ?_, fun w => ?_⟩
    · intro x
      rw [evalPure_conjPure, swapState_zero]
      have h := evalSwap_eq_swapPow_pushSwaps C (x, false, false)
      rw [swapPow_odd hodd] at h
      rw [← h, hspec]
    · rw [length_conjPure, length_pushSwaps_sub]
    · rw [length_conjPure, length_pushSwaps_sub]; exact Nat.sub_le _ _
    · intro hpos; rw [length_conjPure, length_pushSwaps_sub]; omega
    · intro Q hQ
      rw [countP_conjPure _ Q hQ, countP_pushSwaps C Q hQ]
    · refine ⟨by rw [pureCost_conjPure, pureCost_pushSwaps], ?_, ?_⟩
      · rw [pureCost_conjPure, pureCost_pushSwaps]
        have hsw : (0 : ℝ) ≤ (swapCount C : ℝ) * w.swapWeight :=
          mul_nonneg (Nat.cast_nonneg _) w.swapWeight_nonneg
        linarith
      · intro hpos hwpos
        rw [pureCost_conjPure, pureCost_pushSwaps]
        have hposr : (0 : ℝ) < (swapCount C : ℝ) := by exact_mod_cast hpos
        have hmul : 0 < (swapCount C : ℝ) * w.swapWeight := mul_pos hposr hwpos
        linarith

/-- **Unified Main Theorem across all 5 conventions `(A)`, `(A')`, `(B)`, `(C)`, `(D)`:**
For any `k ≥ 0`, any library `L : RomK2Library k`, any specification `spec : CircuitSpec k`,
and any `(𝒢 ∪ {S})`-circuit `C` satisfying `spec`, there exists a pure `𝒢`-circuit `C'`
satisfying `spec` with `|C'| ≤ |C|` and `w(C') ≤ w(C)` for every swap-symmetric additive cost
`w` (with strict gate-count decrease whenever `swapCount C ≥ 2` is even, `swapCount C ≥ 3` is odd,
or `swapCount C ≥ 1` in Case D). -/
theorem swap_elimination_all_specs {k : ℕ} {L : RomK2Library k}
    (spec : CircuitSpec k) (C : SwapCircuit L) (hspec : spec.Satisfies (evalSwap C)) :
    ∃ C' : PureCircuit L,
      spec.Satisfies (evalPure C') ∧
      C'.length ≤ C.length ∧
      (∀ w : SwapSymmetricCost L, pureCost w C' ≤ swapCost w C) ∧
      ((swapCount C % 2 = 0 ∧ 2 ≤ swapCount C) ∨ (swapCount C % 2 = 1 ∧ 3 ≤ swapCount C) →
        C'.length < C.length) := by
  have hslen := swapCount_le_length C
  cases spec with
  | specA h =>
    obtain ⟨C', _, hsat, heven, hodd, hlen, hcost⟩ := swap_elimination_specA h C hspec
    refine ⟨C', hsat, hlen, hcost, ?_⟩
    rintro (⟨hp, h2⟩ | ⟨hp, h3⟩)
    · have hl := (heven hp).1; omega
    · have hl := (hodd hp).1; omega
  | specA' h =>
    obtain ⟨C', _, hsat, heven, hodd, hlen, hcost⟩ := swap_elimination_specA' h C hspec
    refine ⟨C', hsat, hlen, hcost, ?_⟩
    rintro (⟨hp, h2⟩ | ⟨hp, h3⟩)
    · have hl := (heven hp).1; omega
    · have hl := (hodd hp).1; omega
  | specB f =>
    obtain ⟨C', _, hsat, heven, hodd, hlen, hcost⟩ := swap_elimination_specB f C hspec
    refine ⟨C', hsat, hlen, hcost, ?_⟩
    rintro (⟨hp, h2⟩ | ⟨hp, h3⟩)
    · have hl := (heven hp).1; omega
    · have hl := (hodd hp).1; omega
  | specC f =>
    obtain ⟨C', _, hsat, heven, hodd, hlen, hcost⟩ := swap_elimination_specC f C hspec
    refine ⟨C', hsat, hlen, hcost, ?_⟩
    rintro (⟨hp, h2⟩ | ⟨hp, h3⟩)
    · have hl := (heven hp).1; omega
    · have hl := (hodd hp).1; omega
  | specD f =>
    obtain ⟨C', hsat, hl, hlen, hlt, _, hcost⟩ := swap_elimination_specD f C hspec
    refine ⟨C', hsat, hlen, fun w => (hcost w).2.1, ?_⟩
    rintro (⟨_, h2⟩ | ⟨_, h3⟩)
    · exact hlt (by omega)
    · exact hlt (by omega)

/-! ### 8. Optimal Circuit Size Equality and Algebraic Reduction Bound -/

/-- Optimal pure `𝒢`-circuit gate count (`ℕ∞`, equal to `⊤` if unrealizable). -/
noncomputable def optSizePure {k : ℕ} (L : RomK2Library k)
    (Spec : (State k → State k) → Prop) : ℕ∞ :=
  sInf { n : ℕ∞ | ∃ c : PureCircuit L, Spec (evalPure c) ∧ (c.length : ℕ∞) = n }

/-- Optimal `(𝒢 ∪ {S})`-circuit gate count (`ℕ∞`, equal to `⊤` if unrealizable). -/
noncomputable def optSizeWithSwap {k : ℕ} (L : RomK2Library k)
    (Spec : (State k → State k) → Prop) : ℕ∞ :=
  sInf { n : ℕ∞ | ∃ c : SwapCircuit L, Spec (evalSwap c) ∧ (c.length : ℕ∞) = n }

lemma optSizeWithSwap_le_optSizePure {k : ℕ} (L : RomK2Library k)
    (Spec : (State k → State k) → Prop) :
    optSizeWithSwap L Spec ≤ optSizePure L Spec := by
  apply sInf_le_sInf
  rintro n ⟨c, hsat, rfl⟩
  have heq : evalSwap (embedPure c) = evalPure c := funext (evalSwap_embedPure c)
  exact ⟨embedPure c, heq ▸ hsat, by simp⟩

/-- **Exact Optimal Gate-Count Equality:** Adding `SWAP` to any library `L : RomK2Library k`
never decreases the optimal gate count for any of the 5 specifications `(A)`, `(A')`, `(B)`,
`(C)`, `(D)`. -/
theorem optSizeWithSwap_eq_optSizePure {k : ℕ} (L : RomK2Library k) (spec : CircuitSpec k) :
    optSizeWithSwap L spec.Satisfies = optSizePure L spec.Satisfies := by
  apply le_antisymm (optSizeWithSwap_le_optSizePure L spec.Satisfies)
  apply le_sInf
  rintro n ⟨C, hsat, rfl⟩
  obtain ⟨C', hsat', hlen, _, _⟩ := swap_elimination_all_specs spec C hsat
  calc optSizePure L spec.Satisfies
      ≤ (C'.length : ℕ∞) := sInf_le ⟨C', hsat', rfl⟩
    _ ≤ (C.length : ℕ∞) := by exact_mod_cast hlen

/-- Optimal pure `𝒢`-circuit cost in `ℝ` under a swap-symmetric cost `w`. -/
noncomputable def optCostPure {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L)
    (Spec : (State k → State k) → Prop) : ℝ :=
  sInf { r : ℝ | ∃ c : PureCircuit L, Spec (evalPure c) ∧ pureCost w c = r }

/-- Optimal `(𝒢 ∪ {S})`-circuit cost in `ℝ` under a swap-symmetric cost `w`. -/
noncomputable def optCostWithSwap {k : ℕ} {L : RomK2Library k} (w : SwapSymmetricCost L)
    (Spec : (State k → State k) → Prop) : ℝ :=
  sInf { r : ℝ | ∃ c : SwapCircuit L, Spec (evalSwap c) ∧ swapCost w c = r }

/-- **Exact Optimal Additive-Cost Equality:** Whenever `spec` is realizable by some `(𝒢 ∪ {S})`-
circuit, adding `S` never decreases the infimum additive cost under any `w : SwapSymmetricCost L`. -/
theorem optCostWithSwap_eq_optCostPure {k : ℕ} {L : RomK2Library k}
    (w : SwapSymmetricCost L) (spec : CircuitSpec k)
    (hreal : ∃ C : SwapCircuit L, spec.Satisfies (evalSwap C)) :
    optCostWithSwap w spec.Satisfies = optCostPure w spec.Satisfies := by
  have hneS : { r : ℝ | ∃ c : SwapCircuit L, spec.Satisfies (evalSwap c) ∧ swapCost w c = r }.Nonempty := by
    obtain ⟨C, hC⟩ := hreal
    exact ⟨swapCost w C, C, hC, rfl⟩
  have hneP : { r : ℝ | ∃ c : PureCircuit L, spec.Satisfies (evalPure c) ∧ pureCost w c = r }.Nonempty := by
    obtain ⟨C, hC⟩ := hreal
    obtain ⟨C', hC', _, _, _⟩ := swap_elimination_all_specs spec C hC
    exact ⟨pureCost w C', C', hC', rfl⟩
  have hbddS : BddBelow { r : ℝ | ∃ c : SwapCircuit L, spec.Satisfies (evalSwap c) ∧ swapCost w c = r } :=
    ⟨0, by rintro r ⟨c, _, rfl⟩; exact swapCost_nonneg w c⟩
  have hbddP : BddBelow { r : ℝ | ∃ c : PureCircuit L, spec.Satisfies (evalPure c) ∧ pureCost w c = r } :=
    ⟨0, by rintro r ⟨c, _, rfl⟩; exact pureCost_nonneg w c⟩
  apply le_antisymm
  · apply csInf_le_csInf hbddS hneP
    rintro r ⟨c, hsat, rfl⟩
    have heq : evalSwap (embedPure c) = evalPure c := funext (evalSwap_embedPure c)
    exact ⟨embedPure c, heq ▸ hsat, swapCost_embedPure w c⟩
  · apply le_csInf hneS
    rintro r ⟨C, hsat, rfl⟩
    obtain ⟨C', hsat', _, hcost, _⟩ := swap_elimination_all_specs spec C hsat
    exact (csInf_le hbddP ⟨C', hsat', rfl⟩).trans (hcost w)

/-- **Algebraic Reduction Bound (`TARGET.md`):** For every `f : (Fin k → Bool) → Bool`,
`opt_𝒢(π_f) ≤ opt_𝒢(S ∘ π_f) + 1`, refuting `opt_𝒢(S ∘ π_f) ≤ opt_𝒢(π_f) - 2`. -/
theorem optSizePure_piF_le_swapPiF_add_one {k : ℕ} (L : RomK2Library k)
    (f : (Fin k → Bool) → Bool) :
    optSizePure L (SpecPi f) ≤ optSizePure L (SpecSwapPi f) + 1 := by
  have hpoint : ∀ P : PureCircuit L, SpecSwapPi f (evalPure P) →
      optSizePure L (SpecPi f) ≤ (P.length : ℕ∞) + 1 := by
    intro P hP
    have hcBA : L.cBA ∈ P :=
      cBA_mem_of_specA (h := fun x _ => f x) (F := piF f) (fun _ _ _ => rfl) P hP
    obtain ⟨C', heval', hlen', _, _⟩ := elim_odd_swap_of_cBA_mem P hcBA
    have hsat' : SpecPi f (evalPure C') := by
      intro s
      rw [heval', hP, swapState_involutive]
    calc optSizePure L (SpecPi f)
        ≤ (C'.length : ℕ∞) := sInf_le ⟨C', hsat', rfl⟩
      _ = (P.length : ℕ∞) + 1 := by rw [hlen']; push_cast; rfl
  cases hval : optSizePure L (SpecSwapPi f) with
  | top => simp
  | coe m =>
    by_contra hlt
    have hlt' : (m : ℕ∞) + 1 < optSizePure L (SpecPi f) := not_le.mp hlt
    have hbound : ((m + 1 : ℕ) : ℕ∞) ≤ optSizePure L (SpecSwapPi f) := by
      apply le_sInf
      rintro n ⟨P, hP, rfl⟩
      have hP1 : optSizePure L (SpecPi f) ≤ (P.length : ℕ∞) + 1 := hpoint P hP
      have hltP : (m : ℕ∞) + 1 < (P.length : ℕ∞) + 1 := lt_of_lt_of_le hlt' hP1
      have hltNat : m + 1 < P.length + 1 := by exact_mod_cast hltP
      exact_mod_cast (show m + 1 ≤ P.length by omega)
    rw [hval] at hbound
    have hm : m + 1 ≤ m := by exact_mod_cast hbound
    omega

/-! ### 9. Concrete SPMH (2002) Gate Libraries: `MCT`, `CNT` (`OPT`), and `OPT T` -/

/-- A positive-control multiple-control Toffoli (`MCT`) gate on `k+2` ROM wires:
- `romCtrls ⊆ Fin k`: set of distinct positive (1-active) ROM control wires;
- `useOtherWritable`: whether the other writable wire is also a positive control;
- `target`: the writable wire (`a` or `b`) flipped when all controls equal `1`.

Because the target is always a writable wire and controls are a subset of the remaining `k+1` wires,
every `MctGate k` is a well-formed `m`-CNOT gate in the sense of SPMH (2002) Definition `def:cnot`,
with `m = romCtrls.card + (if useOtherWritable then 1 else 0)`. -/
structure MctGate (k : ℕ) where
  romCtrls : Finset (Fin k)
  useOtherWritable : Bool
  target : WritableWire
  deriving DecidableEq

/-- Total number of control lines `m` of an `m`-CNOT gate. -/
def MctGate.numControls {k : ℕ} (g : MctGate k) : ℕ :=
  g.romCtrls.card + if g.useOtherWritable then 1 else 0

/-- Whether all positive controls of `g` are active (`= true`) on state `s`. -/
def MctGate.ctrlActive {k : ℕ} (g : MctGate k) (s : State k) : Bool :=
  decide (∀ i ∈ g.romCtrls, s.1 i = true) &&
    (!g.useOtherWritable || match g.target with | .a => s.2.2 | .b => s.2.1)

/-- Action of a positive-control `MCT` gate on `State k`: leaves all `k` ROM wires and the
non-target writable wire unchanged, and flips the target wire iff all controls are `1`. -/
def MctGate.eval {k : ℕ} (g : MctGate k) (s : State k) : State k :=
  match g.target with
  | .a => (s.1, xor s.2.1 (g.ctrlActive s), s.2.2)
  | .b => (s.1, s.2.1, xor s.2.2 (g.ctrlActive s))

/-- Conjugation of an `MCT` gate by `S` (swapping writable wire labels `a ↔ b`). -/
def MctGate.conj {k : ℕ} (g : MctGate k) : MctGate k :=
  { g with target := g.target.flip }

/-- Writable `C_{a→b}` gate as an `MctGate k`. -/
def MctGate.cAB (k : ℕ) : MctGate k :=
  { romCtrls := ∅, useOtherWritable := true, target := .b }

/-- Writable `C_{b→a}` gate as an `MctGate k`. -/
def MctGate.cBA (k : ℕ) : MctGate k :=
  { romCtrls := ∅, useOtherWritable := true, target := .a }

lemma MctGate.ctrlActive_eval {k : ℕ} (g : MctGate k) (s : State k) :
    g.ctrlActive (g.eval s) = g.ctrlActive s := by
  rcases g with ⟨rc, ow, t⟩
  rcases s with ⟨x, a, b⟩
  cases t <;> rfl

lemma MctGate.eval_involutive {k : ℕ} (g : MctGate k) (s : State k) :
    g.eval (g.eval s) = s := by
  have hc := g.ctrlActive_eval s
  rcases g with ⟨rc, ow, t⟩
  rcases s with ⟨x, a, b⟩
  cases t
  · change (x, xor (xor a (MctGate.ctrlActive _ _)) (MctGate.ctrlActive _ _), b) = (x, a, b)
    rw [hc]
    cases MctGate.ctrlActive { romCtrls := rc, useOtherWritable := ow, target := .a } (x, a, b) <;>
      cases a <;> rfl
  · change (x, a, xor (xor b (MctGate.ctrlActive _ _)) (MctGate.ctrlActive _ _)) = (x, a, b)
    rw [hc]
    cases MctGate.ctrlActive { romCtrls := rc, useOtherWritable := ow, target := .b } (x, a, b) <;>
      cases b <;> rfl

/-- Every `MCT` gate is reversible (a bijection on `State k`). -/
theorem MctGate.eval_bijective {k : ℕ} (g : MctGate k) : Function.Bijective g.eval :=
  Function.Involutive.bijective g.eval_involutive

lemma MctGate.rom_preserving {k : ℕ} (g : MctGate k) (s : State k) :
    (g.eval s).1 = s.1 := by
  rcases g with ⟨rc, ow, t⟩
  cases t <;> rfl

lemma MctGate.eval_cAB {k : ℕ} (s : State k) : (MctGate.cAB k).eval s = cnotAB s := by
  rcases s with ⟨x, a, b⟩
  simp [MctGate.cAB, MctGate.eval, MctGate.ctrlActive, cnotAB]

lemma MctGate.eval_cBA {k : ℕ} (s : State k) : (MctGate.cBA k).eval s = cnotBA s := by
  rcases s with ⟨x, a, b⟩
  simp [MctGate.cBA, MctGate.eval, MctGate.ctrlActive, cnotBA]

lemma MctGate.conj_involutive {k : ℕ} (g : MctGate k) : g.conj.conj = g := by
  rcases g with ⟨rc, ow, t⟩
  simp [MctGate.conj]

lemma MctGate.eval_conj {k : ℕ} (g : MctGate k) (s : State k) :
    g.conj.eval s = swapState (g.eval (swapState s)) := by
  rcases g with ⟨rc, ow, t⟩
  rcases s with ⟨x, a, b⟩
  cases t <;> rfl

lemma MctGate.no_hidden_ba {k : ℕ} (g : MctGate k) (hne : g ≠ MctGate.cBA k) :
    ∃ c : Bool, ∀ a b : Bool, (g.eval (zeroRom k, a, b)).2.1 = xor a c := by
  rcases g with ⟨rc, ow, t⟩
  by_cases hrc : rc.Nonempty
  · refine ⟨false, fun a b => ?_⟩
    obtain ⟨i, hi⟩ := hrc
    have hact : MctGate.ctrlActive { romCtrls := rc, useOtherWritable := ow, target := t }
        (zeroRom k, a, b) = false := by
      have hnot : ¬ (∀ j ∈ rc, zeroRom k j = true) := by
        intro hall
        have := hall i hi
        simp [zeroRom] at this
      simp [MctGate.ctrlActive, hnot]
    cases t <;> simp [MctGate.eval, hact]
  · rw [Finset.not_nonempty_iff_eq_empty] at hrc
    subst hrc
    cases t with
    | b =>
      exact ⟨false, fun a b => by simp [MctGate.eval]⟩
    | a =>
      cases ow with
      | false =>
        exact ⟨true, fun a b => by simp [MctGate.eval, MctGate.ctrlActive]⟩
      | true =>
        exact False.elim (hne rfl)

/-- Concrete `RomK2Library k` for the positive-ROM-control `MCT` library on `k+2` ROM wires. -/
def mctLibrary (k : ℕ) : RomK2Library k where
  Gate := MctGate k
  eval := MctGate.eval
  cAB := MctGate.cAB k
  cBA := MctGate.cBA k
  conj := MctGate.conj
  eval_cAB := MctGate.eval_cAB
  eval_cBA := MctGate.eval_cBA
  conj_involutive := MctGate.conj_involutive
  conj_cAB := rfl
  conj_cBA := rfl
  rom_preserving := MctGate.rom_preserving
  eval_conj := MctGate.eval_conj
  no_hidden_ba := MctGate.no_hidden_ba

/-- A gate of SPMH's unrestricted `CNT` (`OPT`) library on `k+2` ROM wires:
`m`-CNOT with `m ∈ {0, 1, 2}` (`N`, `C`, `T`). -/
abbrev CntGate (k : ℕ) := { g : MctGate k // g.numControls ≤ 2 }

/-- Concrete `RomK2Library k` for SPMH's `CNT` (`OPT`) library on `k+2` ROM wires. -/
def cntLibrary (k : ℕ) : RomK2Library k where
  Gate := CntGate k
  eval := fun g => g.1.eval
  cAB := ⟨MctGate.cAB k, by simp [MctGate.cAB, MctGate.numControls]⟩
  cBA := ⟨MctGate.cBA k, by simp [MctGate.cBA, MctGate.numControls]⟩
  conj := fun g => ⟨g.1.conj, g.2⟩
  eval_cAB := MctGate.eval_cAB
  eval_cBA := MctGate.eval_cBA
  conj_involutive := fun g => Subtype.ext (MctGate.conj_involutive g.1)
  conj_cAB := rfl
  conj_cBA := rfl
  rom_preserving := fun g => MctGate.rom_preserving g.1
  eval_conj := fun g => MctGate.eval_conj g.1
  no_hidden_ba := fun g hne => MctGate.no_hidden_ba g.1 (fun h => hne (Subtype.ext h))

/-- A gate of Travaglione et al.'s / SPMH's restricted 1-ROM-control `OPT T` library on `k+2`
ROM wires: `m`-CNOT with `m ≤ 2` and at most `1` ROM control (excludes `T(x_i, x_j; a/b)`). -/
abbrev OptTGate (k : ℕ) := { g : MctGate k // g.numControls ≤ 2 ∧ g.romCtrls.card ≤ 1 }

/-- Concrete `RomK2Library k` for SPMH's 1-ROM-control `OPT T` library on `k+2` ROM wires. -/
def optTLibrary (k : ℕ) : RomK2Library k where
  Gate := OptTGate k
  eval := fun g => g.1.eval
  cAB := ⟨MctGate.cAB k, by simp [MctGate.cAB, MctGate.numControls]⟩
  cBA := ⟨MctGate.cBA k, by simp [MctGate.cBA, MctGate.numControls]⟩
  conj := fun g => ⟨g.1.conj, g.2⟩
  eval_cAB := MctGate.eval_cAB
  eval_cBA := MctGate.eval_cBA
  conj_involutive := fun g => Subtype.ext (MctGate.conj_involutive g.1)
  conj_cAB := rfl
  conj_cBA := rfl
  rom_preserving := fun g => MctGate.rom_preserving g.1
  eval_conj := fun g => MctGate.eval_conj g.1
  no_hidden_ba := fun g hne => MctGate.no_hidden_ba g.1 (fun h => hne (Subtype.ext h))

/-! #### Explicit Classification of `CNT` and `OPT T` Gates (Primary-Source Fidelity Check) -/

/- Named constructors for all 10 `CNT` gate families on `k+2` ROM wires. -/
namespace CntGate

def notGate {k : ℕ} (t : WritableWire) : CntGate k :=
  ⟨{ romCtrls := ∅, useOtherWritable := false, target := t },
    by simp [MctGate.numControls]⟩

def cnotRom {k : ℕ} (i : Fin k) (t : WritableWire) : CntGate k :=
  ⟨{ romCtrls := {i}, useOtherWritable := false, target := t },
    by simp [MctGate.numControls]⟩

def cnotWritable {k : ℕ} (t : WritableWire) : CntGate k :=
  ⟨{ romCtrls := ∅, useOtherWritable := true, target := t },
    by simp [MctGate.numControls]⟩

def toffoliRomRom {k : ℕ} (i j : Fin k) (hij : i ≠ j) (t : WritableWire) : CntGate k :=
  ⟨{ romCtrls := {i, j}, useOtherWritable := false, target := t },
    by simp [MctGate.numControls, Finset.card_pair hij]⟩

def toffoliRomWritable {k : ℕ} (i : Fin k) (t : WritableWire) : CntGate k :=
  ⟨{ romCtrls := {i}, useOtherWritable := true, target := t },
    by simp [MctGate.numControls]⟩

/-- Every gate in `cntLibrary k` is exactly one of SPMH's `N(t)`, `C(x_i; t)`, `C(a; b)`/`C(b; a)`,
`T(x_i, x_j; t)` (`i ≠ j`), or `T(x_i, a; b)`/`T(x_i, b; a)`. -/
theorem classification {k : ℕ} (g : CntGate k) :
    (∃ t, g = notGate t) ∨
    (∃ i t, g = cnotRom i t) ∨
    (∃ t, g = cnotWritable t) ∨
    (∃ i j, ∃ hij : i ≠ j, ∃ t, g = toffoliRomRom i j hij t) ∨
    (∃ i t, g = toffoliRomWritable i t) := by
  rcases g with ⟨⟨rc, ow, t⟩, hle⟩
  unfold MctGate.numControls at hle
  cases ow with
  | false =>
    simp only [Bool.false_eq_true, ↓reduceIte, add_zero] at hle
    have hcard : rc.card = 0 ∨ rc.card = 1 ∨ rc.card = 2 := by omega
    rcases hcard with h0 | h1 | h2
    · left
      have hrc : rc = ∅ := Finset.card_eq_zero.mp h0
      subst hrc
      exact ⟨t, rfl⟩
    · right; left
      obtain ⟨i, rfl⟩ := Finset.card_eq_one.mp h1
      exact ⟨i, t, rfl⟩
    · right; right; right; left
      obtain ⟨i, j, hij, rfl⟩ := Finset.card_eq_two.mp h2
      exact ⟨i, j, hij, t, rfl⟩
  | true =>
    simp only [↓reduceIte] at hle
    have hcard : rc.card = 0 ∨ rc.card = 1 := by omega
    rcases hcard with h0 | h1
    · right; right; left
      have hrc : rc = ∅ := Finset.card_eq_zero.mp h0
      subst hrc
      exact ⟨t, rfl⟩
    · right; right; right; right
      obtain ⟨i, rfl⟩ := Finset.card_eq_one.mp h1
      exact ⟨i, t, rfl⟩

end CntGate

/-- Every gate in `optTLibrary k` is exactly one of the 8 1-ROM-control gate families
(`N(t)`, `C(x_i; t)`, `C(a; b)`/`C(b; a)`, `T(x_i, a; b)`/`T(x_i, b; a)`). -/
theorem OptTGate.classification {k : ℕ} (g : OptTGate k) :
    (∃ t, g.1 = (CntGate.notGate t).1) ∨
    (∃ i t, g.1 = (CntGate.cnotRom i t).1) ∨
    (∃ t, g.1 = (CntGate.cnotWritable t).1) ∨
    (∃ i t, g.1 = (CntGate.toffoliRomWritable i t).1) := by
  rcases g with ⟨⟨rc, ow, t⟩, _, hrc1⟩
  dsimp at hrc1
  have hcard : rc.card = 0 ∨ rc.card = 1 := by omega
  rcases hcard with h0 | h1
  · have hrc : rc = ∅ := Finset.card_eq_zero.mp h0
    subst hrc
    cases ow with
    | false => exact Or.inl ⟨t, rfl⟩
    | true => exact Or.inr (Or.inr (Or.inl ⟨t, rfl⟩))
  · obtain ⟨i, rfl⟩ := Finset.card_eq_one.mp h1
    cases ow with
    | false => exact Or.inr (Or.inl ⟨i, t, rfl⟩)
    | true => exact Or.inr (Or.inr (Or.inr ⟨i, t, rfl⟩))

/-! ### 10. Direct Corollaries Settling SPMH (2002) Section V -/

/-- **SPMH (2002) Section V Settlement — Unrestricted `CNT` (`OPT`) Library:**
For every `k ≥ 0` and every total Boolean function `f : (Fin k → Bool) → Bool`, adding the `S`
(SWAP) gate to `CNT` never decreases the optimal gate count for `k+2` ROM-based synthesis of
`π_f : (x, a, b) ↦ (x, a, b ⊕ f(x))`. -/
theorem spmh_cnt_swap_never_decreases_size (k : ℕ) (f : (Fin k → Bool) → Bool) :
    optSizeWithSwap (cntLibrary k) (SpecPi f) = optSizePure (cntLibrary k) (SpecPi f) := by
  have heq : SpecPi f = (CircuitSpec.specA (fun x _ => f x)).Satisfies := by
    funext F
    exact propext (specPi_iff_specA f F)
  rw [heq]
  exact optSizeWithSwap_eq_optSizePure (cntLibrary k) (.specA (fun x _ => f x))

/-- **SPMH (2002) Section V Settlement — Restricted 1-ROM-Control `OPT T` Library:**
For every `k ≥ 0` and every total Boolean function `f : (Fin k → Bool) → Bool`, adding `S` to
`OPT T` never decreases the optimal gate count for `k+2` ROM-based synthesis of `π_f`. -/
theorem spmh_optT_swap_never_decreases_size (k : ℕ) (f : (Fin k → Bool) → Bool) :
    optSizeWithSwap (optTLibrary k) (SpecPi f) = optSizePure (optTLibrary k) (SpecPi f) := by
  have heq : SpecPi f = (CircuitSpec.specA (fun x _ => f x)).Satisfies := by
    funext F
    exact propext (specPi_iff_specA f F)
  rw [heq]
  exact optSizeWithSwap_eq_optSizePure (optTLibrary k) (.specA (fun x _ => f x))

/-- **Generalized `MCT` Settlement:**
For every `k ≥ 0` and every total Boolean function `f : (Fin k → Bool) → Bool`, adding `S` to
arbitrary positive-ROM-control `MCT` never decreases the optimal gate count for `k+2` ROM-based
synthesis of `π_f`. -/
theorem spmh_mct_swap_never_decreases_size (k : ℕ) (f : (Fin k → Bool) → Bool) :
    optSizeWithSwap (mctLibrary k) (SpecPi f) = optSizePure (mctLibrary k) (SpecPi f) := by
  have heq : SpecPi f = (CircuitSpec.specA (fun x _ => f x)).Satisfies := by
    funext F
    exact propext (specPi_iff_specA f F)
  rw [heq]
  exact optSizeWithSwap_eq_optSizePure (mctLibrary k) (.specA (fun x _ => f x))

/-- **Concrete Constructive Settlement (`CNT` / `OPT T` / `MCT`, All 5 Conventions, Any Cost):**
For every `k ≥ 0`, every `spec : CircuitSpec k`, and every `CNTS` circuit `C` in `cntLibrary k`
satisfying `spec`, there is a pure `CNT` circuit `C'` satisfying `spec` with `|C'| ≤ |C|` and
`w(C') ≤ w(C)` for every swap-symmetric additive gate cost `w`. -/
theorem spmh_cnt_all_specs_swap_elimination (k : ℕ) (spec : CircuitSpec k)
    (C : SwapCircuit (cntLibrary k)) (hspec : spec.Satisfies (evalSwap C)) :
    ∃ C' : PureCircuit (cntLibrary k),
      spec.Satisfies (evalPure C') ∧
      C'.length ≤ C.length ∧
      (∀ w : SwapSymmetricCost (cntLibrary k), pureCost w C' ≤ swapCost w C) := by
  obtain ⟨C', hsat, hlen, hcost, _⟩ := swap_elimination_all_specs spec C hspec
  exact ⟨C', hsat, hlen, hcost⟩

/-- Every `CNTS` circuit in `mctLibrary k` (and hence `cntLibrary k` and `optTLibrary k`) computes
a bijection (reversible function) on `State k`. -/
theorem evalSwap_mct_bijective {k : ℕ} (C : SwapCircuit (mctLibrary k)) :
    Function.Bijective (evalSwap C) := by
  induction C with
  | nil => exact Function.bijective_id
  | cons g cs ih =>
    have hg : Function.Bijective (evalWithSwapGate (L := mctLibrary k) g) := by
      cases g with
      | gate g => exact MctGate.eval_bijective g
      | swap => exact swapState_bijective k
    exact ih.comp hg

end OpenMath.Spmh2002RomK2Swap
